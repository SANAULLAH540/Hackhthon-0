import xmlrpc.client
import json

class OdooMCP:
    def __init__(self, url, db, username, password):
        self.url = url
        self.db = db
        self.username = username
        self.password = password
        self.common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        self.uid = self.common.authenticate(db, username, password, {})
        self.models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

    def create_invoice(self, partner_id, lines):
        print(f"📦 Odoo MCP: Creating invoice for Partner ID {partner_id}...")
        invoice_id = self.models.execute_kw(self.db, self.uid, self.password, 'account.move', 'create', [{
            'move_type': 'out_invoice',
            'partner_id': partner_id,
            'invoice_line_ids': [(0, 0, line) for line in lines]
        }])
        return invoice_id

    def get_financial_summary(self):
        print("📦 Odoo MCP: Retrieving financial summary...")
        invoices = self.models.execute_kw(self.db, self.uid, self.password, 'account.move', 'search_read', [[['move_type', '=', 'out_invoice']]], {'fields': ['name', 'amount_total', 'payment_state']})
        return invoices

if __name__ == "__main__":
    # Simulated connection details
    print("Odoo MCP Server initialized (Simulated mode).")
