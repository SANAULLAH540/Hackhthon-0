import os
import sys
import time

# Add current directory to path for relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from watchers.base_watcher import BaseWatcher

class FileSystemWatcher(BaseWatcher):
    def watch(self, iterations=None):
        print(f"Watching directory: {self.watch_path}")
        # Always check for existing files in the inbox
        count = 0
        try:
            while True:
                files = [f for f in os.listdir(self.watch_path) if os.path.isfile(os.path.join(self.watch_path, f))]
                for filename in files:
                    print(f"👁️ Watcher detected: {filename}")
                    self.create_task(filename)
                    # Move the original file to Done immediately to avoid re-processing
                    os.rename(os.path.join(self.watch_path, filename), os.path.join("AI_Employee_Vault/Done", filename))

                if iterations and count >= iterations:
                    break
                count += 1
                time.sleep(2)
        except KeyboardInterrupt:
            print("Watcher stopped.")

    def create_task(self, filename):
        task_id = f"FILE_{int(time.time())}"
        task_name = f"{task_id}.md"
        task_path = os.path.join(self.output_path, task_name)
        content = f"---\ntype: file_task\nstatus: pending\ncreated: {time.strftime('%Y-%m-%d %H:%M:%S')}\noriginal_file: {filename}\n---\n# Task: Process {filename}"
        with open(task_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return task_path

if __name__ == "__main__":
    watcher = FileSystemWatcher("AI_Employee_Vault/Inbox", "AI_Employee_Vault/Needs_Action")
    watcher.watch(iterations=1)
