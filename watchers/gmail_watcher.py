import os
import sys
import time
import imaplib
import email
from email.header import decode_header
from dotenv import load_dotenv

# Add current directory to path for relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from watchers.base_watcher import BaseWatcher

# Load environment variables
load_dotenv()

class GmailWatcher(BaseWatcher):
    def __init__(self, watch_path, output_path):
        super().__init__(watch_path, output_path)
        self.user = os.getenv("GMAIL_USER")
        self.password = os.getenv("GMAIL_APP_PASSWORD")
        self.imap_url = 'imap.gmail.com'

    def connect(self):
        try:
            mail = imaplib.IMAP4_SSL(self.imap_url)
            mail.login(self.user, self.password)
            return mail
        except Exception as e:
            print(f"❌ Gmail Connection Error: {e}")
            return None

    def watch(self):
        print(f"👁️ Watching Gmail for: {self.user}")
        while True:
            mail = self.connect()
            if mail:
                try:
                    mail.select("inbox")
                    # Search for unread emails
                    status, messages = mail.search(None, 'UNSEEN')
                    if status == 'OK':
                        # Limit to last 10 emails to avoid flooding
                        email_ids = messages[0].split()
                        recent_emails = email_ids[-10:] if len(email_ids) > 10 else email_ids
                        
                        for num in recent_emails:
                            status, data = mail.fetch(num, '(RFC822)')
                            if status == 'OK':
                                raw_email = data[0][1]
                                msg = email.message_from_bytes(raw_email)
                                
                                subject, encoding = decode_header(msg["Subject"])[0]
                                if isinstance(subject, bytes):
                                    subject = subject.decode(encoding if encoding else "utf-8")
                                
                                sender = msg.get("From")
                                print(f"📥 New Email Detected: {subject} from {sender}")
                                
                                body = ""
                                if msg.is_multipart():
                                    for part in msg.walk():
                                        if part.get_content_type() == "text/plain":
                                            payload = part.get_payload(decode=True)
                                            try:
                                                body = payload.decode('utf-8')
                                            except UnicodeDecodeError:
                                                body = payload.decode('latin-1', errors='replace')
                                            break
                                else:
                                    payload = msg.get_payload(decode=True)
                                    try:
                                        body = payload.decode('utf-8')
                                    except UnicodeDecodeError:
                                        body = payload.decode('latin-1', errors='replace')
                                
                                self.create_email_task(sender, subject, body)
                                # Mark as read is automatic with FETCH in some cases, 
                                # but we can explicitly set the \Seen flag if needed.
                                # mail.store(num, '+FLAGS', '\\Seen')
                finally:
                    mail.logout()
            
            time.sleep(30) # Poll every 30 seconds

    def create_email_task(self, sender, subject, body):
        import uuid
        task_id = f"EMAIL_{uuid.uuid4().hex[:8]}"
        task_name = f"{task_id}.md"
        task_path = os.path.join(self.output_path, task_name)

        content = f"""---
type: email
source: gmail
from: {sender}
subject: {subject}
status: pending
created: {time.strftime('%Y-%m-%d %H:%M:%S')}
---

# Incoming Email: {subject}

From: {sender}

{body}
"""
        with open(task_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"📝 Created Email Task: {task_path}")
        return task_path

if __name__ == "__main__":
    watcher = GmailWatcher("AI_Employee_Vault/Inbox", "AI_Employee_Vault/Needs_Action")
    watcher.watch()
