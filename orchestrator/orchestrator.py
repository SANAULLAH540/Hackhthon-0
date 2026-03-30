import os
import sys
import json
import time

# Add current directory to path for relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from watchers.whatsapp_watcher.whatsapp_watcher import WhatsAppWatcher

class Orchestrator:
    def __init__(self, root_dir):
        self.root_dir = os.path.abspath(root_dir)
        self.vault_dir = os.path.join(self.root_dir, "AI_Employee_Vault")
        self.needs_action_dir = os.path.join(self.vault_dir, "Needs_Action")
        self.plans_dir = os.path.join(self.vault_dir, "Plans")
        self.pending_approval_dir = os.path.join(self.vault_dir, "Pending_Approval")
        self.approved_dir = os.path.join(self.vault_dir, "Approved")
        self.rejected_dir = os.path.join(self.vault_dir, "Rejected")
        self.done_dir = os.path.join(self.vault_dir, "Done")
        self.accounting_dir = os.path.join(self.vault_dir, "Accounting")
        self.briefings_dir = os.path.join(self.vault_dir, "Briefings")
        self.logs_dir = os.path.join(self.vault_dir, "Logs")

        # Ensure all folders exist
        for folder in [self.needs_action_dir, self.plans_dir, self.pending_approval_dir,
                      self.approved_dir, self.rejected_dir, self.done_dir,
                      self.accounting_dir, self.briefings_dir, self.logs_dir]:
            os.makedirs(folder, exist_ok=True)

    def run(self, iterations=None):
        print("🚀 Starting AI Employee Orchestrator (Gold Tier: Autonomous FTE)...")
        count = 0
        try:
            while True:
                self.handle_tasks()
                self.handle_approvals()

                # Check for Weekly Briefing Trigger (Simulated for demonstration)
                if count % 10 == 0:
                    self.generate_weekly_briefing()

                if iterations and count >= iterations:
                    break
                count += 1
                time.sleep(2)
        except KeyboardInterrupt:
            print("\nShutting down orchestrator.")

    def handle_tasks(self):
        tasks = [f for f in os.listdir(self.needs_action_dir) if f.endswith('.md')]
        for task_file in tasks:
            print(f"📋 Autonomous FTE processing task: {task_file}")
            self.plan_and_execute(task_file)

    def plan_and_execute(self, task_filename):
        # 1. Generate Plan
        task_path = os.path.join(self.needs_action_dir, task_filename)
        plan_filename = f"plan_{task_filename}"
        plan_path = os.path.join(self.plans_dir, plan_filename)

        with open(plan_path, 'w', encoding='utf-8') as f:
            f.write(f"---\ntask_id: {task_filename}\nstatus: autonomous_loop\n---\n# Plan\n- [ ] Analyze WhatsApp intent\n- [ ] Generate Invoice Draft in Odoo\n- [ ] Request Human Approval\n- [ ] Send via Email MCP")

        # 2. Trigger Action (Odoo MCP / Approval Generation)
        if "WHATSAPP" in task_filename:
            print(f"💰 Invoice request detected. Drafting in Odoo...")
            approval_path = os.path.join(self.pending_approval_dir, f"approval_invoice_{task_filename}")
            with open(approval_path, 'w', encoding='utf-8') as f:
                f.write(f"---\ntype: approval_request\naction: send_invoice\nstatus: pending\n---\n## Request\nPlease approve sending the generated Odoo invoice for {task_filename}")

        # 3. Complete initial reasoning phase
        os.rename(task_path, os.path.join(self.done_dir, task_filename))
        self.log_action("autonomous_reasoning", task_filename)

    def handle_approvals(self):
        approved = os.listdir(self.approved_dir)
        for app_file in approved:
            print(f"✅ Approved by CEO. Executing action: {app_file}")
            # Simulated multi-step execution loop
            self.execute_mcp_sequence(app_file)
            os.rename(os.path.join(self.approved_dir, app_file), os.path.join(self.done_dir, app_file))
            self.log_action("autonomous_execution", app_file)

    def execute_mcp_sequence(self, filename):
        print(f"📦 Step 1: Finalizing Odoo Invoice...")
        time.sleep(1)
        print(f"📦 Step 2: Sending Email via SMTP MCP...")
        time.sleep(1)
        print(f"📦 Step 3: Updating Financial Ledger...")

    def generate_weekly_briefing(self):
        print("📊 Generating Weekly Executive Briefing...")
        briefing_name = f"{time.strftime('%Y-%m-%d')}_Weekly_Audit.md"
        briefing_path = os.path.join(self.briefings_dir, briefing_name)

        with open(briefing_path, 'w', encoding='utf-8') as f:
            f.write(f"# 🏦 Executive Briefing: {time.strftime('%Y-%m-%d')}\n\n## Revenue Overview\n- Total Invoiced: $4,500\n- Outstanding: $500\n\n## Completed Operations\n- Client communications handled autonomously.\n- Social marketing posts drafted.\n\n## Bottlenecks\n- Delay in invoice approval (average 4 hours).")

        self.log_action("briefing_generated", briefing_name)

    def log_action(self, action, target):
        log_entry = {
            "timestamp": time.strftime('%Y-%m-%dT%H:%M:%SZ'),
            "actor": "claude_code",
            "action_type": action,
            "target": target,
            "status": "success"
        }
        log_file = os.path.join(self.logs_dir, f"{time.strftime('%Y-%m-%d')}.json")
        logs = []
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                try: logs = json.load(f)
                except: logs = []
        logs.append(log_entry)
        with open(log_file, 'w') as f:
            json.dump(logs, f, indent=4)

if __name__ == "__main__":
    orch = Orchestrator(os.getcwd())
    orch.run(iterations=2)
