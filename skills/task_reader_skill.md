# 📑 Task Reader Skill

## Purpose
Reads and parses task markdown files from the `Needs_Action` folder.

## Inputs
- `task_file_path`: Absolute path to the task markdown file.

## Outputs
- `task_metadata`: Dictionary containing frontmatter (status, type, created).
- `task_content`: Main body text of the task.

## Example Usage
```bash
# Agent reads the task file to understand what needs to be done.
cat AI_Employee_Vault/Needs_Action/task_123.md
```
