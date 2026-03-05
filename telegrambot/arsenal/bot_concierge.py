
import json
from pathlib import Path

# The Hospitality Database (derived from our Imperial Lead Command Center)
HOSPITALITY_VENUES = [
    {"name": "Joe Beef", "cat": "Restaurant", "loc": "Little Burgundy, Montreal", "tier": "Luxury"},
    {"name": "The Holy Love / Le Saint-Amour", "cat": "Restaurant", "loc": "Old Quebec, Quebec City", "tier": "Luxury"},
    {"name": "Bar Big in Japan", "cat": "Bar", "loc": "Plateau Mont-Royal, Montreal", "tier": "Premium"},
    {"name": "Maurice Nightclub", "cat": "Nightlife", "loc": "Grande Allée, Quebec City", "tier": "Luxury"},
    {"name": "New City Gas", "cat": "Club", "loc": "Griffintown, Montreal", "tier": "Elite"},
    {"name": "Bar Le Ritz PDB", "cat": "Music Venue", "loc": "Mile End, Montreal", "tier": "Alternative"},
    {"name": "Fairmount Theatre", "cat": "Cabaret", "loc": "Mile End, Montreal", "tier": "Premium"},
    {"name": "Stereo Nightclub", "cat": "After-Hours", "loc": "Village, Montreal", "tier": "Underground"},
    {"name": "The Cold Room", "cat": "Bar", "loc": "Old Montreal, Montreal", "tier": "Boutique"},
    {"name": "Datcha", "cat": "Club/Bar", "loc": "Plateau Mont-Royal, Montreal", "tier": "Trend"},
    {"name": "Sound System", "cat": "Underground Club", "loc": "Hochelaga, Montreal", "tier": "Niche"},
    {"name": "La Sala Rossa", "cat": "Music Venue", "loc": "Mile End, Montreal", "tier": "Cultured"},
    {"name": "Plaines d'Abraham", "cat": "Festival Venue", "loc": "Quebec City", "tier": "Massive"},
    {"name": "Boulevard Saint-Laurent", "cat": "Street Venue", "loc": "Montreal", "tier": "Iconic"},
    {"name": "Quartier des Spectacles", "cat": "Culture Venue", "loc": "Montreal", "tier": "Global"}
]

def get_recommendation(category=None):
    """Returns recommendations based on category or a general list."""
    if not category:
        return HOSPITALITY_VENUES[:5] # Top 5
    
    filtered = [v for v in HOSPITALITY_VENUES if category.lower() in v['cat'].lower()]
    return filtered if filtered else HOSPITALITY_VENUES[:3]

def format_concierge_response(venues):
    """Formats the list into a professional Imperial message."""
    response = "🏛️ **MAXIMUS LUXURY CONCIERGE** 🏛️\n"
    response += "Voici nos recommandations exclusives pour le Vrai Québec :\n\n"
    
    for v in venues:
        response += f"🔹 **{v['name']}** ({v['tier']})\n"
        response += f"   📍 {v['loc']}\n"
        response += f"   🏷️ {v['cat']}\n\n"
        
    response += "Voulez-vous que je réserve pour vous ? (Dites: 'Réserve [Nom]') 💎"
    return response

if __name__ == "__main__":
    # Test
    recs = get_recommendation("Restaurant")
    print(format_concierge_response(recs))
