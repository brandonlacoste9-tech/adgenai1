
import os
import json
import datetime
import uuid

class ImperialTreasury:
    """The financial engine of the Maximus Conglomerate."""
    
    def __init__(self, ledger_path="imperial_ledger.json"):
        self.ledger_path = ledger_path
        self.load_ledger()

    def load_ledger(self):
        if os.path.exists(self.ledger_path):
            with open(self.ledger_path, 'r', encoding='utf-8') as f:
                self.ledger = json.load(f)
        else:
            self.ledger = {
                "partners": {},
                "transactions": [],
                "total_sovereign_credits": 0,
                "revenue_cad": 0.0
            }

    def save_ledger(self):
        with open(self.ledger_path, 'w', encoding='utf-8') as f:
            json.dump(self.ledger, f, indent=4)

    def register_partner(self, name, email, tier="P1"):
        if email not in self.ledger["partners"]:
            self.ledger["partners"][email] = {
                "name": name,
                "tier": tier,
                "credits": 0,
                "status": "Lead",
                "joined_at": str(datetime.datetime.now())
            }
            self.save_ledger()
            return True
        return False

    def issue_invoice(self, email, amount_cad, credit_amount):
        """Generates a professional payment request link (MOCKED for now)."""
        if email not in self.ledger["partners"]:
            return "Partner not registered."
            
        invoice_id = str(uuid.uuid4())[:8].upper()
        # In a real scenario, this would generate a Stripe Link
        payment_link = f"https://buy.maximus.ai/pay/{invoice_id}"
        
        print(f"--- 🏛️ IMPERIAL INVOICE GENERATED [{invoice_id}] ---")
        print(f"Partner: {self.ledger['partners'][email]['name']}")
        print(f"Amount: ${amount_cad} CAD")
        print(f"Sovereign Credits: {credit_amount}")
        print(f"Payment Link: {payment_link}")
        
        return payment_link

    def record_payment(self, email, amount_cad, credit_amount):
        """Records a successful payment and updates credits."""
        if email in self.ledger["partners"]:
            self.ledger["partners"][email]["credits"] += credit_amount
            self.ledger["partners"][email]["status"] = "Imperial Partner"
            
            transaction = {
                "id": str(uuid.uuid4()),
                "timestamp": str(datetime.datetime.now()),
                "email": email,
                "cad": amount_cad,
                "credits": credit_amount
            }
            self.ledger["transactions"].append(transaction)
            self.ledger["revenue_cad"] += amount_cad
            self.ledger["total_sovereign_credits"] += credit_amount
            
            self.save_ledger()
            print(f"✅ Treasury Updated: {credit_amount} Credits added to {email}")
            return True
        return False

if __name__ == "__main__":
    treasury = ImperialTreasury()
    
    # Example: Register Joe Beef and Issue Invoice
    treasury.register_partner("Joe Beef", "contact@joebeef.com", "P1")
    link = treasury.issue_invoice("contact@joebeef.com", 1200.0, 1000)
    
    # Mocking a payment
    treasury.record_payment("contact@joebeef.com", 1200.0, 1000)
    
    # Summary
    print(f"\n🏛️ Total Imperial Revenue: ${treasury.ledger['revenue_cad']} CAD")
    print(f"💎 Total Sovereign Credits Active: {treasury.ledger['total_sovereign_credits']}")
