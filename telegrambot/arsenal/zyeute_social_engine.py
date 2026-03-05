
import json
import datetime
import random

class ZyeuteSocialEngine:
    """The engine that drives organic social traffic across the Maximus Empire."""
    
    def __init__(self, feed_path="zyeute_feed.json"):
        self.feed_path = feed_path
        self.feed = []
        self.load_feed()

    def load_feed(self):
        try:
            with open(self.feed_path, 'r', encoding='utf-8') as f:
                self.feed = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.feed = []

    def save_feed(self):
        with open(self.feed_path, 'w', encoding='utf-8') as f:
            json.dump(self.feed, f, indent=4)

    def post_event(self, event_type, data):
        """Generates a high-engagement social post for Zyeute."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        
        if event_type == "NEW_FOUNDER":
            company = data.get('company', 'Un nouvel expert')
            trade = data.get('type', 'métier')
            content = f"🔥 BIENVENUE DANS L'ORDRE ! {company} vient de rejoindre les 50 Fondateurs de Q-MÉTIER. L'excellence en {trade} a désormais un nouveau nom. #Souveraineté #Maximus #MTL"
            author = "Maximus_Imperial"
            
        elif event_type == "HOT_VENUE":
            venue = data.get('name', 'Un endroit secret')
            content = f"💎 EXCLUSIF : {venue} affiche complet pour le weekend. Les membres Vrai Québec ont déjà réservé leurs places VIP. Ne dormez pas. #VraiQuebec #Luxe #Nightlife"
            author = "Julien_AI"
            
        elif event_type == "SUCCESS_STORY":
            client = data.get('client', 'Un client satisfait')
            worker = data.get('worker', 'Un expert')
            content = f"✅ SUCCESS : Travail accompli avec brio par {worker} pour {client}. C'est ça, la force du réseau Maximus. 🏛️"
            author = "Zyeute_Pulse"
            
        else:
            return False

        post = {
            "id": random.randint(1000, 9999),
            "author": author,
            "content": content,
            "timestamp": timestamp,
            "likes": random.randint(50, 500),
            "fire_score": random.randint(70, 100)
        }
        
        self.feed.insert(0, post) # Newest first
        self.save_feed()
        print(f"📱 ZYEUTE POSTED: {content}")
        return True

if __name__ == "__main__":
    engine = ZyeuteSocialEngine()
    engine.post_event("NEW_FOUNDER", {"company": "Levine Bros", "type": "Plomberie"})
    engine.post_event("HOT_VENUE", {"name": "Joe Beef"})
