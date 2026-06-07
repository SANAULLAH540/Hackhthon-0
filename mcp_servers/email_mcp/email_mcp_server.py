from mcp.server.fastmcp import FastMCP
import os
import sys
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("email")

GMAIL_USER = os.getenv("GMAIL_USER")
GMAIL_PASS = os.getenv("GMAIL_APP_PASSWORD")

@mcp.tool()
async def send_email(to: str, subject: str, body: str) -> str:
    """
    Sends an actual email to the specified recipient using Gmail SMTP.

    Args:
        to: Recipient email address
        subject: Email subject line
        body: Email message content
    """
    if not GMAIL_USER or not GMAIL_PASS:
        return "❌ Error: GMAIL_USER or GMAIL_APP_PASSWORD not set in .env"

    try:
        msg = MIMEText(body)
        msg['Subject'] = subject
        msg['From'] = GMAIL_USER
        msg['To'] = to

        print(f"📦 MCP ACTION: Sending real email to {to}...", file=sys.stderr)
        
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp_server:
           smtp_server.login(GMAIL_USER, GMAIL_PASS)
           smtp_server.sendmail(GMAIL_USER, [to], msg.as_string())
        
        return f"✅ Email successfully sent to {to} via Gmail SMTP."
    except Exception as e:
        return f"❌ Failed to send email: {str(e)}"

@mcp.tool()
async def draft_email(to: str, subject: str, body: str) -> str:
    """
    Drafts an email for later review (Simulated).
    """
    print(f"📦 MCP ACTION: Drafting email for {to}...", file=sys.stderr)
    return f"Draft created for {to} with subject: {subject}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
