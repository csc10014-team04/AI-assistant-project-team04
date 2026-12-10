"""
FILE: app_paths.py
Resolve read-only bundled resource paths and persistent writable user-data paths
consistently across source execution, Android (p4a), and frozen PC builds (PyInstaller).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

APP_FOLDER_NAME = "UniversityLifeAssistant"


def get_resource_dir() -> Path:
    """Directory containing bundled read-only assets (e.g. assets/logo.png)."""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent


def get_data_dir() -> Path:
    """Persistent writable directory for auth_session.json, chat_history_db.json, .device_key, and logs."""
    override = os.getenv("FE_DATA_DIR", "").strip()
    if override:
        target = Path(override)
        target.mkdir(parents=True, exist_ok=True)
        return target

    if getattr(sys, "frozen", False):
        if sys.platform.startswith("win"):
            base = Path(os.getenv("LOCALAPPDATA") or (Path.home() / "AppData" / "Local"))
        elif sys.platform == "darwin":
            base = Path.home() / "Library" / "Application Support"
        else:
            base = Path(os.getenv("XDG_DATA_HOME") or (Path.home() / ".local" / "share"))
        target = base / APP_FOLDER_NAME
        target.mkdir(parents=True, exist_ok=True)
        return target

    return Path(__file__).resolve().parent


def resource_path(*parts: str) -> Path:
    return get_resource_dir().joinpath(*parts)


def data_path(*parts: str) -> Path:
    return get_data_dir().joinpath(*parts)
