import os
import time
from abc import ABC, abstractmethod

class BaseWatcher(ABC):
    def __init__(self, watch_path, output_path):
        self.watch_path = os.path.abspath(watch_path)
        self.output_path = os.path.abspath(output_path)
        os.makedirs(self.watch_path, exist_ok=True)
        os.makedirs(self.output_path, exist_ok=True)

    @abstractmethod
    def watch(self):
        pass

    def create_task(self, filename):
        task_name = f"task_{int(time.time())}_{filename}.md"
        task_path = os.path.join(self.output_path, task_name)

        content = f"""---
type: file_task
status: pending
created: {time.strftime('%Y-%m-%d %H:%M:%S')}
original_file: {filename}
---

# Task: Process {filename}

New file detected for processing in the Inbox.

## Actions
- [ ] Review file content
- [ ] Create processing plan
- [ ] Update dashboard status
- [ ] Move task to Done
"""
        with open(task_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created task: {task_path}")
        return task_path
