# 📊 Dashboard Update Skill

## Purpose
Updates the `Dashboard.md` file to reflect system status and task progress.

## Inputs
- `status_update`: New status message or task entry.
- `category`: Section to update (Pending, Activity, Status).

## Outputs
- Updated `Dashboard.md` file.

## Example Usage
```bash
# Agent updates the Recent Activity section.
sed -i 's/*No pending tasks.*/- New task detected (task_123)/' Dashboard.md
```
