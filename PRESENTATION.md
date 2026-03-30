# 🎤 Hackathon 0: Personal AI Employee (Bronze Tier Foundation)

## 📌 Project Overview
"Building Autonomous Digital FTEs"

A local-first, autonomous AI system that monitors inputs, reasons about tasks, and updates a knowledge base using **Claude Code** (Reasoning) and **Obsidian** (Dashboard).

## 🏗️ Core Architecture: Perception → Reasoning → Action

### 1. Perception Layer (The Watcher)
- **Role:** Constant monitoring of the environment.
- **Implementation:** Python-based `FileSystemWatcher`.
- **Action:** Detects files in the `Inbox` and creates structured task markdown files in `Needs_Action`.

### 2. Reasoning Layer (The Orchestrator)
- **Role:** Decision-making and planning.
- **Implementation:** `Orchestrator` script powered by **Claude Code**.
- **Action:** Parses tasks, generates execution plans in `Plans`, and manages the task lifecycle.

### 3. Action Layer (The Execution)
- **Role:** Carrying out the work and updating memory.
- **Implementation:** Automated file movement and status reporting.
- **Action:** Moves files to `Done` and updates the `Dashboard.md` in real-time.

### 4. Knowledge Base (The Dashboard)
- **Role:** Human-readable interface and long-term memory.
- **Implementation:** **Obsidian Vault**.
- **Features:** Real-time activity log, system status, and company handbook.

## 🚀 Final Demonstration Scenario
1. **Drop:** Drop a file (`sample_report.pdf`) into the `Inbox`.
2. **Detect:** Watcher identifies the file and creates a task.
3. **Plan:** Orchestrator/Claude creates a processing plan.
4. **Complete:** Task is executed, file is archived, and Dashboard reflects the new state.

## 🛠️ Technology Stack
- **Claude Code:** Reasoning engine.
- **Obsidian:** UI & Knowledge base.
- **Python 3.13+:** Watchers & Orchestration.
- **Markdown:** Data structure and communication.

## 🔮 Future Roadmap (Silver/Gold Tiers)
- **Multi-channel Perception:** Gmail, Slack, and Discord watchers.
- **External Actions:** API integrations (Google Calendar, Stripe).
- **Advanced Agent Skills:** Complex research and decision-making capabilities.
- **Cloud Deployment:** 24/7 autonomous operation.

---
**Build. Automate. Scale.** 🚀
