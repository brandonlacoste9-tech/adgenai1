import json
import os
import datetime
from typing import Dict, Any
from supabase import create_client, Client

# --- SUPABASE CONFIG ---
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = None
if SUPABASE_URL and SUPABASE_KEY:
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

class PartnerOnboarding:
    """Handles the Zero Entry onboarding for new Maximus Hub partners."""
    
    def __init__(self):
        self.pending_partners: Dict[int, Dict[str, Any]] = {} # {user_id: state}

    async def start_onboarding(self, user_id: int):
        self.pending_partners[user_id] = {"step": "specialty", "data": {}}
        return (
            "🚀 **PROGRAMME FONDATEUR MAXIMUS HUB**\n\n"
            "Bienvenue. Commençons votre enrôlement impérial.\n"
            "🛠️ **Étape 1**: Quelle est votre spécialité principale ? (ex: Plomberie, Cuisine Fine, Hôtellerie)"
        )

    async def handle_step(self, user_id: int, text: str):
        if user_id not in self.pending_partners:
            return None
        
        state = self.pending_partners[user_id]
        step = state["step"]
        
        if step == "specialty":
            state["data"]["specialty"] = text
            state["step"] = "region"
            return "📍 **Étape 2**: Dans quelle région opérez-vous ? (ex: West Island, Laval, Montréal)"
            
        elif step == "region":
            state["data"]["region"] = text
            state["step"] = "contact"
            return "📧 **Étape 3**: Quel est votre email professionnel pour recevoir les leads ?"
            
        elif step == "contact":
            state["data"]["email"] = text
            state["step"] = "credential"
            return "📜 **Étape 4 (Vérification)**: Veuillez fournir votre numéro RBQ ou votre site web."
            
        elif step == "credential":
            state["data"]["credential"] = text
            final_data = state["data"]
            
            # Save to Cloud (Supabase)
            if supabase:
                try:
                    supabase.table("user_profiles").insert([{
                        "email": final_data.get("email"),
                        "metadata": {
                            "role": "PARTNER",
                            "specialty": final_data.get("specialty"),
                            "region": final_data.get("region"),
                            "rbq": final_data.get("credential"),
                            "status": "PENDING_VETTING"
                        }
                    }]).execute()
                except Exception as e:
                    print(f"Partner DB Error: {e}")
            
            # Clean up
            if user_id in self.pending_partners:
                self.pending_partners.pop(user_id)
            
            return (
                "✅ **DOSSIER SOUMIS**\n\n"
                "Merci. Votre dossier est maintenant en file d'attente pour la vérification 'Sovereign'.\n"
                "Un admin Maximus vous contactera sous 24h.\n\n"
                "🔥 _Bienvenue dans l'Empire._"
            )

partner_onboarding = PartnerOnboarding()
