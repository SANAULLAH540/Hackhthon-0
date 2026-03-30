import os
import sys
import time

# Add current directory to path for relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from watchers.base_watcher import BaseWatcher

class GmailWatcher(BaseWatcher):
    def watch(self):
        print(f"Watching Gmail (Simulated)... Outputting tasks to: {self.output_path}")
        try:
            while True:
                time.sleep(10)
        except KeyboardInterrupt:
            print("Gmail Watcher stopped.")

    def create_email_task(self, sender, subject, body):
        task_id = f"EMAIL_{int(time.time())}"
        task_name = f"{task_id}.md"
        task_path = os.path.join(self.output_path, task_name)

        content = f"""---
type: email
source: gmail
from: {sender}
subject: {subject}
priority: medium
status: pending
created: {time.strftime('%Y-%m-%d %H:%M:%S')}
---

# Incoming Email

{body}

## Suggested Actions
- [ ] Analyze email intent
- [ ] Draft a reply
- [ ] Request approval for sending
"""
        with open(task_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created Email Task: {task_path}")
        return task_path

if __name__ == "__main__":
    watcher = GmailWatcher("AI_Employee_Vault/Inbox", "AI_Employee_Vault/Needs_Action")
    watcher.create_email_task("client@example.com", "Pricing Inquiry", "Hello, I am interested in your services. Can you send me a pricing list?")
