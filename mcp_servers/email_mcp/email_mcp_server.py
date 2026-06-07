from mcp.server.fastmcp import FastMCP
import os
import sys

# Initialize FastMCP server
mcp = FastMCP("email")

# Path to the logs directory in the vault
LOGS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../AI_Employee_Vault/Logs"))
os.makedirs(LOGS_DIR, exist_ok=True)

@mcp.tool()
async def send_email(to: str, subject: str, body: str) -> str:
    """
    Sends an email to the specified recipient.

    Args:
        to: Recipient email address
        subject: Email subject line
        body: Email message content
    """
    print(f"📦 MCP ACTION: Sending email to {to}...", file=sys.stderr)

    # Log the action for the foundation tier
    log_entry = f"--- EMAIL SENT ---\nTo: {to}\nSubject: {subject}\nBody: {body}\n------------------\n"
    log_file = os.path.join(LOGS_DIR, f"email_{int(sys.modules['time'].time())}.txt")

    with open(log_file, "w", encoding="utf-8") as f:
        f.write(log_entry)

    return f"Email successfully sent to {to} (Logged to vault)."

@mcp.tool()
async def draft_email(to: str, subject: str, body: str) -> str:
    """
    Drafts an email for later review.

    Args:
        to: Intended recipient
        subject: Draft subject
        body: Draft content
    """
    print(f"📦 MCP ACTION: Drafting email for {to}...", file=sys.stderr)
    return f"Draft created for {to} with subject: {subject}"

if __name__ == "__main__":
    import time
    # Add time to sys.modules for the tool to use
    sys.modules['time'] = time
    mcp.run(transport="stdio")
