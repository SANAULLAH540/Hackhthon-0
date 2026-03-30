# Personal AI Employee Foundation Layer

## Setup Instructions

1. **Install Dependencies**
   Ensure you have Python 3.13+ installed.
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Obsidian Vault**
   Open Obsidian and point it to the `AI_Employee_Vault` directory.

3. **Run the Orchestrator**
   ```bash
   python orchestrator/orchestrator.py
   ```

## Workflow
1. Drop any file into `AI_Employee_Vault/Inbox`.
2. The orchestrator detects the file and creates a task in `Needs_Action`.
3. The reasoning engine (simulated/Claude) creates a plan in `Plans`.
4. The task is executed and moved to `Done`.
5. The `Dashboard.md` in Obsidian updates in real-time.

## Project Structure
- `watchers/`: Perception layer scripts.
- `orchestrator/`: Management logic.
- `skills/`: Agent capability definitions.
- `AI_Employee_Vault/`: Obsidian-based UI and memory.
