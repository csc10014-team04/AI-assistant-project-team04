# [pic: lam] p2-5 & p2-4 flexible tasks crud, priority queue & batch scheduling endpoints (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
from datetime import date, datetime

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, model_validator
from sqlalchemy.orm import Session

from database import UTC_TZ, abandon_pending_proposals, active_tasks_stmt, get_db
from models import PrioritySource, Task, TaskStatus, User
from routers.proposals import ProposalOut, proposal_out
from services import proposals as svc
from services.security import get_current_user

router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"])


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    duration_minutes: int = Field(ge=15, le=720)
    priority: int | None = Field(default=None, ge=1, le=3, description="1 = High, 2 = Medium, 3 = Low; defaults to 3 (Low) when omitted")
    description: str | None = Field(default=None, max_length=2000)
    deadline: date | None = Field(default=None, description="Optional due date (YYYY-MM-DD); scheduled blocks must finish on or before this date")


class TaskUpdate(BaseModel):
    priority: int | None = Field(default=None, ge=1, le=3)
    deadline: date | None = Field(default=None, description="Optional due date (YYYY-MM-DD); pass null to clear")


class TaskOut(BaseModel):
    id: int
    title: str
    duration_minutes: int
    priority: int
    priority_source: str
    status: str
    deadline: date | None = None


class ScheduleRequest(BaseModel):
    window_start: date | None = None
    window_end: date | None = None

    @model_validator(mode="after")
    def validate_window_order(self) -> "ScheduleRequest":
        """Input: optional inclusive date bounds. Output: validated request. Edge Cases: reversed bounds."""
        if self.window_start and self.window_end and self.window_end < self.window_start:
            raise ValueError("window_end must not be earlier than window_start")
        return self


class UnscheduledOut(BaseModel):
    task: TaskOut
    reason: str


class ScheduleResponse(BaseModel):
    proposals: list[ProposalOut]  # in priority order
    unscheduled: list[UnscheduledOut]


def task_out(t: Task) -> TaskOut:
    return TaskOut(id=t.id, title=t.title, duration_minutes=t.duration_minutes, priority=t.priority,
                   priority_source=t.priority_source.value, status=t.status.value, deadline=t.deadline)


def _own_task(db: Session, user_id: int, task_id: int) -> Task:
    task = db.scalar(active_tasks_stmt(user_id).where(Task.id == task_id))  # owner + soft-delete filtered
    if task is None:
        raise HTTPException(404, "task not found")
    return task


@router.post("", response_model=TaskOut, status_code=201)
def create_task(body: TaskCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    """create a flexible task. Priority defaults to 3 (Low) when omitted; optional deadline constrains scheduling."""
    if body.priority is not None:
        priority, source = body.priority, PrioritySource.USER
    else:
        priority, source = 3, PrioritySource.DEFAULT
    task = Task(owner_id=user.id, title=body.title.strip(), description=body.description,
                duration_minutes=body.duration_minutes, priority=priority, priority_source=source,
                status=TaskStatus.PENDING, is_queued=True, deadline=body.deadline)
    db.add(task)
    db.commit()
    return task_out(task)


@router.get("", response_model=list[TaskOut])
def list_tasks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    """the user's queued pending tasks in scheduling-queue order (excludes chat drafts & scheduled tasks)."""
    stmt = active_tasks_stmt(user.id).where(Task.is_queued.is_(True), Task.status == TaskStatus.PENDING)
    return [task_out(t) for t in svc.sort_queue(list(db.scalars(stmt).all()))]


@router.patch("/{task_id}", response_model=TaskOut)
def update_task(task_id: int, body: TaskUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    task = _own_task(db, user.id, task_id)
    if body.priority is not None:
        task.priority, task.priority_source = body.priority, PrioritySource.USER
    if "deadline" in body.model_fields_set:
        task.deadline = body.deadline
    db.commit()
    return task_out(task)


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    """soft delete (AGENTS.md section 7)."""
    task = _own_task(db, user.id, task_id)
    task.deleted_at = datetime.now(UTC_TZ).replace(tzinfo=None)
    db.commit()


@router.post("/schedule", response_model=ScheduleResponse)
def schedule(body: ScheduleRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    """
    allocate time to all pending tasks, most important first. Earlier pending proposals are abandoned (a new
    scheduling round is a new topic). Tasks that cannot fit are listed in `unscheduled`, lowest priority last.
    """
    abandon_pending_proposals(db, user.id)
    result = svc.schedule_pending_tasks(db, user.id, datetime.now(UTC_TZ), body.window_start, body.window_end)
    db.commit()
    return ScheduleResponse(
        proposals=[proposal_out(p) for p in result.proposals],
        unscheduled=[UnscheduledOut(task=task_out(t), reason=r) for t, r in result.unscheduled],
    )
