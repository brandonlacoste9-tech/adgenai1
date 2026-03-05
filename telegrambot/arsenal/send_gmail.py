import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

def send_gmail(to_email, subject, body, gmail_user=None, gmail_pass=None):
    """
    Sends a Gmail message using SMTP.
    Requires a Gmail 'App Password'.
    """
    # Use environment variables if not provided
    gmail_user = gmail_user or os.environ.get("GMAIL_USER")
    gmail_pass = gmail_pass or os.environ.get("GMAIL_PASS")

    if not gmail_user or not gmail_pass:
        print("Error: GMAIL_USER and GMAIL_PASS (App Password) must be set.")
        print("Go to: https://myaccount.google.com/apppasswords to generate one.")
        return False

    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = gmail_user
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        # Connect to Gmail SMTP
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(gmail_user, gmail_pass)
        server.send_message(msg)
        server.quit()
        
        print(f"✅ Email successfully sent to {to_email}")
        return True
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        return False

# MISSION CONFIGURATION
MISSION_CONFIG = {
    "q-metier": {
        "subject": "Question : Seriez-vous intéressé par de nouveaux contrats à Montréal ?",
        "leads": [
            ("Pure Plomberie", "info@pureplomberie.com"),
            ("Dr Plummer", "info@drplummer.ca"),
            ("Kinetic Électrique", "info@kineticelectrique.com"),
            ("VoltNox", "info@voltnox.ca"),
            ("Plomberie WI", "info@plomberiewi.com")
        ],
        "template": """Salut, c'est Jean Francois de Emplois Québec. J'habite dans l'West Island depuis 24 ans. J'ai moi-même roulé ma bosse dans les métiers de la construction pis j'viens de lancer une petite business web pour essayer d'aider le monde d'ici à trouver des jobs pis connecter les offres de contrats avec les bonnes personnes. Q-Emplois, c'est fait pour toutes les jobs régulières, pas juste la construction. C'est un peu comme si TaskRabbit pis Uber prenaient une marche ensemble : tu mets une job sur ton cell pis y'a quelqu'un qui la prend. C'est ça l'idée. 

Je me demandais juste de même... ça vous tenterait-tu de recevoir des contacts de clients pour des contrats à Montréal pis dans l'coin ? 

On commence tout juste. Si ça vous tente de checker ça, vous avez des essais gratis pour voir les offres. Si y'en a une qui vous intéresse, vous utilisez juste vos "piasses" d'offre pour l'accepter. Y'a pas d'attrape, c'est juste pour nous aider entre gars de métier.

Si jamais vous cherchez un coup de main pour les appels ou l'agenda, j'ai aussi un adjoint qui peut s'occuper de ça pour vous sur votre cell.

Bref, si ça vous dit de jaser de ça, faites-moi signe. Sinon, pas de trouble !

Bonne journée,

Jean Francois - Équipe Emplois Québec
Montréal, Québec
🌐 https://floguru.ai"""
    },
    "q-emplois": {
        "subject": "Une petite job dans l'West Island ? (Offre Fondateur)",
        "leads": [
            ("Tasker Montreal", "montrealtaskers@gmail.com"), # Placeholder for testing
            ("Student Jobs WI", "westislandstudents@gmail.com") # Placeholder for testing
        ],
        "template": """Salut, c'est Jean Francois de Emplois Québec. J'habite dans l'West Island depuis 24 ans. J'viens de lancer une petite patente web pour essayer d'aider le monde d'ici à trouver des petites jobs de tous les jours. Q-Emplois, c'est pour toutes les jobs régulières : déménagement, ménage, peinture, monter des meubles, ou juste donner un coup de main.

C'est un peu comme un "Uber pour les jobs" : tu vois une job sur ton cell pis tu peux la prendre si ça te tente. C'est simple de même.

On cherche nos 50 premiers "Taskers Fondateurs" dans le coin. Si ça vous dit d'essayer ça, j'vous donne 60 crédits GRATUITS pour commencer (ça vaut une coupe de piasses). Y'a pas d'attrape, c'est juste pour nous aider à faire rouler la patente entre voisins.

Si ça vous dit de jaser de ça ou de checker l'app, faites-moi signe.

Bonne journée,

Jean Francois - Équipe Emplois Québec
Montréal, Québec
🌐 https://floguru.ai"""
    },
    "essor-intent": {
        "subject": "Déclaration d'intérêt - Programme ESSOR - Transformation Numérique (Emplois Québec)",
        "leads": [
            ("Investissement Québec", "essor@invest-quebec.com") # Target address
        ],
        "template": """Madame, Monsieur,

Je vous contacte au nom de l'équipe de Emplois Québec (auparavant Floguru) pour soumettre une déclaration d'intérêt officielle dans le cadre du programme ESSOR. 

Nous déployons actuellement une infrastructure d'IA souveraine pour le marché du travail québécois, un "système d'exploitation impérial" capable d'automatiser la gestion administrative des PME montréalaises tout en protégeant les données locales. Notre projet, MAXIMUS, intègre le recrutement (Q-Emplois), le jumelage intelligent de métiers spécialisés (Q-MÉTIER) et la logistique B2B.

Nous aimerions discuter des volets 1 et 2 pour accélérer notre déploiement à grande échelle et maximiser l'impact économique sur la main-d'œuvre du Québec.

Dans l'attente de votre retour,

Jean Francois - Directeur de Projet
Emplois Québec
🏛️ Digital Sovereignty for Quebec"""
    },
    "essor-partner": {
        "subject": "Partenariat pour la souveraineté numérique de nos métiers (West Island)",
        "leads": [
            ("West Island Chamber", "info@ccoim.ca") # Target address
        ],
        "template": """Bonjour, 

J'habite le West Island depuis 24 ans et nous lançons Emplois Québec pour redonner du pouvoir à nos gens de métier locaux.

On applique présentement pour la subvention ESSOR du Québec pour automatiser la "paperasse" de nos entrepreneurs. Ça permettrait à nos plombiers, électriciens et déménageurs de se concentrer sur leur job pendant que notre IA s'occupe des rendez-vous.

Seriez-vous ouvert à nous fournir une lettre d'appui ou à jaser d'un partenariat ? Ça aiderait gros pour la subvention et ça montrerait qu'on se tient entre nous dans l'West Island.

Faites-moi signe si on peut se jaser ça.

Bonne journée,

Jean Francois 
Emplois Québec"""
    },
    "press-release": {
        "subject": "COMMUNIQUÉ : Emplois Québec – L'IA souveraine qui redonne le pouvoir aux travailleurs locaux",
        "leads": [
            ("Journal de Montréal", "nouvelles@journalmtl.com"),
            ("Le Devoir", "redaction@ledevoir.com"),
            ("Global News MTL", "montreal@globalnews.ca")
        ],
        "template": """À l'attention de la rédaction,

Je m'appelle Jean Francois, je suis un vétéran du West Island et je lance aujourd'hui **Emplois Québec** (https://floguru.ai).

Pendant que les agences gouvernementales s'embourbent dans la bureaucratie, nous avons bâti une solution privée et souveraine pour régler la pénurie de main-d'œuvre et l'efficacité de nos PME. Notre plateforme utilise l'IA pour agir comme adjoint administratif personnel pour chaque plombier, électricien et travailleur autonome du Québec.

Nous offrons présentement 60 crédits gratuits à nos 50 premiers "Taskers Fondateurs" pour relancer l'économie locale, de voisin à voisin.

Nous sommes disponibles pour une entrevue pour expliquer comment la technologie peut réellement servir les Québécois sans passer par les délais habituels.

Cordialement,

Jean Francois
Fondateur, Emplois Québec
🏛️ La Souveraineté Numérique du Québec"""
    }
}

def run_mission(mission_name):
    """Executes a specific outreach mission."""
    if mission_name not in MISSION_CONFIG:
        print(f"❌ Mission '{mission_name}' not found.")
        return

    config = MISSION_CONFIG[mission_name]
    gmail_user = "zyeutequebec@gmail.com"
    gmail_pass = os.environ.get("GMAIL_PASS")

    print(f"🚀 INITIATING MISSION: {mission_name.upper()}")
    
    for name, email in config["leads"]:
        body = str(config["template"]).replace("{name}", name).replace("{Name}", name)
        print(f"--- Sending to {name} ({email}) ---")
        send_gmail(email, config["subject"], body, gmail_user, gmail_pass)

if __name__ == "__main__":
    import sys
    mission = sys.argv[1] if len(sys.argv) > 1 else "q-metier"
    run_mission(mission)
