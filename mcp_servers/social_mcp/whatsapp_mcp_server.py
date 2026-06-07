from mcp.server.fastmcp import FastMCP
import os
import sys
import time

# Initialize FastMCP server
mcp = FastMCP("whatsapp")

# Path to the logs directory in the vault
LOGS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../AI_Employee_Vault/Logs"))
os.makedirs(LOGS_DIR, exist_ok=True)

@mcp.tool()
async def send_whatsapp_message(to: str, message: str) -> str:
    """
    Sends a WhatsApp message to the specified contact.

    Args:
        to: Contact name or phone number
        message: The message to send
    """
    print(f"📦 MCP ACTION: Sending WhatsApp to {to}...", file=sys.stderr)

    # Log the action for the foundation tier
    log_entry = f"--- WHATSAPP SENT ---\nTo: {to}\nMessage: {message}\n----------------------\n"
    log_file = os.path.join(LOGS_DIR, f"whatsapp_{int(time.time())}.txt")

    with open(log_file, "w", encoding="utf-8") as f:
        f.write(log_entry)

    return f"WhatsApp message sent to {to} (Logged to vault)."

@mcp.tool()
async def get_whatsapp_contacts() -> list[str]:
    """
    Retrieves a list of available WhatsApp contacts.
    """
    return ["Client A", "Client B", "Finance Department"]

if __name__ == "__main__":
    mcp.run(transport="stdio")
