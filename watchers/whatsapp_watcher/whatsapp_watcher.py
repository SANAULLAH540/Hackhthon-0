import os
import sys
import time

# Add current directory to path for relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from watchers.base_watcher import BaseWatcher

class WhatsAppWatcher(BaseWatcher):
    def watch(self):
        print("Watching WhatsApp (Simulated via Playwright logic)...")
        try:
            while True:
                time.sleep(10)
        except KeyboardInterrupt:
            print("WhatsApp Watcher stopped.")

    def create_whatsapp_task(self, sender, message):
        task_id = f"WHATSAPP_{int(time.time())}"
        task_name = f"{task_id}.md"
        task_path = os.path.join(self.output_path, task_name)

        content = f"""---
type: whatsapp_message
source: whatsapp
from: {sender}
status: pending
created: {time.strftime('%Y-%m-%d %H:%M:%S')}
---

# New WhatsApp Message

{message}

## Actions
- [ ] Determine if invoice request
- [ ] Draft invoice in Odoo
- [ ] Notify human for approval
"""
        with open(task_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created WhatsApp Task: {task_path}")
        return task_path

if __name__ == "__main__":
    watcher = WhatsAppWatcher("AI_Employee_Vault/Inbox", "AI_Employee_Vault/Needs_Action")
    watcher.create_whatsapp_task("Client A", "Please send me an invoice for the last 10 units.")
