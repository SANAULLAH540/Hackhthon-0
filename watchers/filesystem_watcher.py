import os
import sys
import time
import uuid

# Add current directory to path for relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from watchers.base_watcher import BaseWatcher

class FileSystemWatcher(BaseWatcher):
    def is_file_stable(self, filepath, wait_time=1.0):
        """Checks if a file has finished being written by monitoring its size."""
        try:
            size1 = os.path.getsize(filepath)
            time.sleep(wait_time)
            size2 = os.path.getsize(filepath)
            return size1 == size2
        except OSError:
            return False

    def watch(self, iterations=None):
        print(f"Watching directory: {self.watch_path}")
        count = 0
        try:
            while True:
                if not os.path.exists(self.watch_path):
                    os.makedirs(self.watch_path, exist_ok=True)
                
                files = [f for f in os.listdir(self.watch_path) if os.path.isfile(os.path.join(self.watch_path, f))]
                for filename in files:
                    filepath = os.path.join(self.watch_path, filename)
                    
                    if not self.is_file_stable(filepath):
                        continue

                    print(f"Watcher detected: {filename}")
                    
                    # Create task with unique ID
                    task_id = f"FILE_{uuid.uuid4().hex[:8]}"
                    task_path = self.create_task(filename, task_id)
                    
                    # Move the original file to Evidence folder (newly organized)
                    vault_root = os.path.dirname(self.watch_path)
                    evidence_dir = os.path.join(vault_root, "Done", "Evidence")
                    os.makedirs(evidence_dir, exist_ok=True)
                    
                    target_path = os.path.join(evidence_dir, f"{task_id}_{filename}")
                    try:
                        os.rename(filepath, target_path)
                    except Exception as e:
                        print(f"Error moving file {filename}: {e}")
                        # If move fails, we might want to delete the task file to avoid orphans
                        if os.path.exists(task_path): os.remove(task_path)

                if iterations and count >= iterations:
                    break
                count += 1
                time.sleep(2)
        except KeyboardInterrupt:
            print("Watcher stopped.")

    def create_task(self, filename, task_id):
        task_name = f"{task_id}.md"
        task_path = os.path.join(self.output_path, task_name)
        content = f"""---
type: file_task
status: pending
id: {task_id}
created: {time.strftime('%Y-%m-%d %H:%M:%S')}
original_file: {filename}
---

# Task: Process {filename}
"""
        with open(task_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return task_path

if __name__ == "__main__":
    watcher = FileSystemWatcher("AI_Employee_Vault/Inbox", "AI_Employee_Vault/Needs_Action")
    watcher.watch(iterations=1)
