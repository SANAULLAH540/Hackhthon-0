import subprocess
import time
import os
import sys
import threading
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def pipe_output(name, stream):
    """Prefixed output piping for professional console look."""
    prefix = f"[{name}] "
    for line in iter(stream.readline, ''):
        if line:
            print(f"{prefix}{line.strip()}")
    stream.close()

def start_master_agent():
    print("="*60)
    print("🤖 PERSONAL AI EMPLOYEE: MASTER CONTROL ONLINE")
    print("="*60)

    # 1. Initialize Vault structure
    vault_dirs = [
        "AI_Employee_Vault/Inbox",
        "AI_Employee_Vault/Needs_Action",
        "AI_Employee_Vault/Done/Tasks",
        "AI_Employee_Vault/Done/Evidence",
        "AI_Employee_Vault/Plans",
        "AI_Employee_Vault/Logs"
    ]
    for d in vault_dirs:
        os.makedirs(d, exist_ok=True)

    # 2. Define components to run
    components = [
        ("EYES-FILES", ["watchers/filesystem_watcher.py"]),
        ("EYES-GMAIL", ["watchers/gmail_watcher.py"]),
        ("BRAIN", ["orchestrator/orchestrator.py"])
    ]

    # Check Gmail credentials
    if not os.getenv("GMAIL_USER") or not os.getenv("GMAIL_APP_PASSWORD"):
        print("⚠️  WARNING: Gmail credentials missing in .env. Gmail watcher will fail.")

    processes = []
    threads = []

    # 3. Start components
    print("\nInitializing autonomous layers...")
    
    # Set environment for UTF-8 support
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"

    for name, script_path in components:
        try:
            full_path = os.path.join(os.getcwd(), script_path[0])
            proc = subprocess.Popen(
                [sys.executable, full_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                env=env,
                encoding='utf-8',
                bufsize=1
            )
            processes.append(proc)
            
            # Start a thread to pipe the output with a prefix
            t = threading.Thread(target=pipe_output, args=(name, proc.stdout), daemon=True)
            t.start()
            threads.append(t)
            
            print(f"✅ {name} Layer Started.")
        except Exception as e:
            print(f"❌ Failed to start {name}: {e}")

    print("\n" + "="*60)
    print("🚀 ALL SYSTEMS ONLINE. MONITORING VAULT & INBOX.")
    print("Press Ctrl+C to gracefully shut down the agent.")
    print("="*60 + "\n")

    # 4. Monitoring & Auto-Restart Loop
    try:
        while True:
            for i, proc in enumerate(processes):
                if proc.poll() is not None:
                    name, script_path = components[i]
                    print(f"⚠️  WARNING: Component {name} stopped. Attempting restart...")
                    
                    # Restart the process
                    full_path = os.path.join(os.getcwd(), script_path[0])
                    new_proc = subprocess.Popen(
                        [sys.executable, full_path],
                        stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT,
                        text=True,
                        env=env,
                        encoding='utf-8',
                        bufsize=1
                    )
                    processes[i] = new_proc
                    threading.Thread(target=pipe_output, args=(name, new_proc.stdout), daemon=True).start()
                    print(f"🔄 {name} Layer Restarted.")
            time.sleep(10)
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down Master Agent...")
        for proc in processes:
            proc.terminate()
        print("👋 Systems Offline. Goodbye.")

if __name__ == "__main__":
    start_master_agent()
