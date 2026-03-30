import os
import time
from watchers.base_watcher import BaseWatcher

class LinkedInWatcher(BaseWatcher):
    def watch(self):
        print(f"Watching LinkedIn Activity (Simulated)...")
        try:
            while True:
                time.sleep(10)
        except KeyboardInterrupt:
            print("LinkedIn Watcher stopped.")

    def create_social_task(self, goal):
        task_id = f"SOCIAL_{int(time.time())}"
        task_name = f"{task_id}.md"
        task_path = os.path.join(self.output_path, task_name)

        content = f"""---
type: social_post
source: linkedin
goal: {goal}
status: pending
created: {time.strftime('%Y-%m-%d %H:%M:%S')}
---

# New Social Media Task

Generate a LinkedIn post based on the business goal: {goal}

## Actions
- [ ] Draft post content
- [ ] Review for tone and alignment
- [ ] Move to Pending_Approval
"""
        with open(task_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created Social Task: {task_path}")
        return task_path
