
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path

def create_outreach_drafts():
    output_dir = Path(r"C:\Users\booboo\.openclaw\workspace\Outreach_Drafts")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    venues = [
        ("Joe Beef", "contact@joebeef.com", "Restaurant", "Luxury Concierge & Booking Integration"),
        ("Le Saint-Amour", "delice@saint-amour.com", "Restaurant", "High-End Gastronomy Concierge"),
        ("Maurice Nightclub", "info@hotelmaurice.ca", "Nightlife", "VIP Access & Nightlife Hub"),
        ("New City Gas", "info@newcitygas.com", "Club", "Direct Ticketing & Event Sponsorship"),
        ("Stereo Nightclub", "tickets@stereonightclub.net", "Club", "Underground Loyalty & Members-Only Access"),
        ("Datcha", "patrick.bardatcha@gmail.com", "Club/Bar", "Influencer Pass & Social Integration"),
        ("Quartier des Spectacles", "info@quartierdesspectacles.com", "Culture", "Strategic Cultural Ad Partnership")
    ]

    for name, email, cat, focus in venues:
        doc = docx.Document()
        
        # Title
        title = doc.add_heading(f"Proposition de Partenariat Impérial : {name}", 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Content
        doc.add_paragraph(f"À l'attention de l'équipe de {name},")
        
        if cat == "Restaurant":
            intro = (
                f"Nous vous contactons au nom de MAXIMUS SOVEREIGN COMMAND et de l'écosystème VRAI QUÉBEC. "
                f"Votre établissement est reconnu comme une pierre angulaire de la gastronomie montréalaise/québécoise, "
                f"c'est pourquoi nous l'avons sélectionné comme 'Partenaire P1' pour notre nouvelle interface de conciergerie IA."
            )
        elif cat == "Club" or cat == "Nightlife" or cat == "Club/Bar":
            intro = (
                f"L'écosystème MAXIMUS et la plateforme L'AMBIANCE ont identifié {name} comme un leader incontesté de la vie nocturne au Québec. "
                f"Nous lançons une intégration 'VIP Access' au sein de notre bot de souveraineté numérique et souhaitons vous proposer une visibilité exclusive."
            )
        else:
            intro = (
                f"En tant que plaque tournante de la culture au Québec, {name} représente l'essence même de notre mission chez VRAI QUÉBEC. "
                f"Nous souhaitons intégrer votre programmation directement dans notre OS Impérial pour maximiser votre portée auprès d'une audience locale engagée."
            )
            
        doc.add_paragraph(intro)
        
        doc.add_heading("Pourquoi s'associer à MAXIMUS ?", level=1)
        benefits = [
            "Souveraineté Numérique : Une plateforme 100% québécoise, conforme à la Loi 25.",
            f"Intégration Directe : Votre établissement sera mis en avant dans notre bot Telegram 'Maximus' via l'option {focus}.",
            "Accès au Travail : Connectez vos besoins en personnel directement avec notre réseau de 'Fondateurs' Q-emplois.",
            "Audience de Luxe : Visibilité auprès de milliers d'utilisateurs cherchant l'authenticité québécoise (Vrai Québec)."
        ]
        for benefit in benefits:
            doc.add_paragraph(benefit, style='List Bullet')
            
        doc.add_heading("Prochaines Étapes", level=1)
        doc.add_paragraph(
            "Nous aimerions discuter de la manière dont nous pouvons configurer votre 'Maximus Integration' "
            "pour le mois d'avril. Seriez-vous disponible pour un court appel de présentation ?"
        )
        
        # Footer
        p = doc.add_paragraph("\nCordialement,\n\n")
        p.add_run("L'Équipe de Direction Maximus").bold = True
        doc.add_paragraph("🏛️ MAXIMUS EMPIRE | Souveraineté Digitale Québécoise")
        doc.add_paragraph("🌐 https://floguru.ai | zyeutequebec@gmail.com")
        
        # Save
        filename = f"Outreach_{name.replace(' ', '_').replace('/', '_')}.docx"
        doc.save(output_dir / filename)
        
    print(f"Generated {len(venues)} outreach drafts in {output_dir}")

if __name__ == "__main__":
    create_outreach_drafts()
