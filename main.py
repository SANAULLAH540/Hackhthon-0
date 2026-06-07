import subprocess
import time
import os
import sys

# ASCII Art for a professional start
BANNER = """
==================================================
   🚀 PERSONAL AI EMPLOYEE: DEMO MODE 🚀
==================================================
"""

def run_seamless_demo():
    print(BANNER)
    
    # 1. Setup
    inbox = "AI_Employee_Vault/Inbox"
    os.makedirs(inbox, exist_ok=True)
    
    print("Step 1: Initializing System Components...")
    # Start the watcher and orchestrator with UTF-8 encoding environment
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    
    watcher_proc = subprocess.Popen([sys.executable, "watchers/filesystem_watcher.py"], 
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env, encoding="utf-8")
    orch_proc = subprocess.Popen([sys.executable, "orchestrator/orchestrator.py"], 
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env, encoding="utf-8")
    
    time.sleep(2) # Let them warm up
    
    print("Step 2: Dropping a Task into the Inbox...")
    task_file = os.path.join(inbox, "mission_critical.txt")
    with open(task_file, "w") as f:
        f.write("URGENT: Analyze the quarterly projections and draft an email to the board.")
    
    print(f"✅ Created Task: {task_file}")
    print("\nStep 3: Watching Autonomous Flow (Perception -> Reasoning -> Action)\n")
    print("-" * 50)
    
    # Monitor output for a few seconds to show the flow
    start_time = time.time()
    try:
        while time.time() - start_time < 20:
            # Read and print output from orchestrator (the brain)
            line = orch_proc.stdout.readline()
            if line:
                print(f"[BRAIN] {line.strip()}")
            
            # Also check watcher for detection
            w_line = watcher_proc.stdout.readline()
            if w_line:
                print(f"[EYES]  {w_line.strip()}")
                
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        watcher_proc.terminate()
        orch_proc.terminate()

    print("-" * 50)
    print("\nStep 4: Verifying Results...")
    done_tasks = os.listdir("AI_Employee_Vault/Done/Tasks")
    if done_tasks:
        print(f"✅ Success! {len(done_tasks)} tasks processed autonomously.")
        print(f"📄 Latest Plan: AI_Employee_Vault/Plans/plan_{done_tasks[-1]}")
    
    print("\n==================================================")
    print("   ✨ DEMO COMPLETE: READY FOR RECORDING ✨")
    print("==================================================")

if __name__ == "__main__":
    run_seamless_demo()
