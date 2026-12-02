-- Run ONCE on a database created before the study program was added. New databases get the column from init.sql.
-- Existing students become CLC and can change it in the app.
ALTER TABLE user_preferences
    ADD COLUMN study_program ENUM('CLC', 'DAI_TRA') NOT NULL DEFAULT 'CLC' AFTER slot_step_minutes;
