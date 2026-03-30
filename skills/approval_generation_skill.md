# ✅ Approval Generation Skill

## Purpose
Creates a formal approval request in `/Pending_Approval` for sensitive actions.

## Inputs
- `action_type`: (e.g., send_email, post_social).
- `content`: The draft or data to be approved.
- `metadata`: Recipients, platforms, etc.

## Outputs
- `approval_file`: A markdown file in `/Pending_Approval`.

## Example Usage
```markdown
# Approval Request: Send Email
- To: client@example.com
- Body: [Draft Content]
```
