
from flask import Flask, request, render_template_string, redirect
import os
import json
import datetime
from imperial_treasury import ImperialTreasury
from zyeute_social_engine import ZyeuteSocialEngine

app = Flask(__name__)
treasury = ImperialTreasury()
social_engine = ZyeuteSocialEngine()

# Load the portal HTML file
def get_portal_html():
    with open('onboarding_portal.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/')
def home():
    return render_template_string(get_portal_html())

@app.route('/apply_onboarding', methods=['POST'])
def apply_onboarding():
    data = request.form
    company = data.get('company')
    name = data.get('name')
    email = data.get('email')
    trade_type = data.get('type')
    rbq = data.get('rbq')

    # 🏛️ Record in Treasury as a Lead/Pending
    treasury.register_partner(company, email, tier="Founding Member")
    
    # 📱 Post to Zyeute Social Social Feed
    social_engine.post_event("NEW_FOUNDER", {"company": company, "type": trade_type})
    
    # 🏛️ Save to Applications Log
    app_log = "imperial_applications.json"
    apps = []
    if os.path.exists(app_log):
        with open(app_log, 'r', encoding='utf-8') as f:
            apps = json.load(f)
    
    application = {
        "timestamp": str(datetime.datetime.now()),
        "company": company,
        "name": name,
        "email": email,
        "type": trade_type,
        "rbq": rbq,
        "status": "Submitted"
    }
    apps.append(application)
    
    with open(app_log, 'w', encoding='utf-8') as f:
        json.dump(apps, f, indent=4)

    print(f"🏛️ NEW IMPERIAL APPLICATION: {company} ({email}) - {trade_type}")

    # Success Page Template
    success_html = """
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <title>BIENVENUE FONDATEUR | Maximus</title>
        <link href="https://fonts.googleapis.com/css2?family=Cinzel&display=swap" rel="stylesheet">
        <style>
            body { background: #0d0d0d; color: #daa520; font-family: 'Cinzel', serif; text-align: center; padding: 100px; }
            .container { border: 1px solid #daa520; padding: 50px; border-radius: 20px; display: inline-block; background: rgba(255,255,255,0.05); }
            h1 { font-size: 3em; margin-bottom: 20px; }
            p { font-size: 1.2em; max-width: 600px; margin: 0 auto; line-height: 1.6; }
            .credits { font-size: 4em; font-weight: bold; margin: 30px 0; color: #fff; text-shadow: 0 0 20px #daa520; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>INSCRIPTION SCELLÉE</h1>
            <p>Bienvenue parmi l'Ordre des 50 Fondateurs, <strong>{{company}}</strong>.</p>
            <div class="credits">60</div>
            <p>CRÉDITS LEADS INITIALES ALLOUÉES</p>
            <p style="margin-top: 20px; color: #fff;">🏛️ VOTRE SUITE ADMINISTRATIVE 🏛️</p>
            <p style="font-size: 0.9em;">Votre compte <strong>MAXIMUS | ReceiptTrac</strong> a été initialisé pour vos rapports RBQ.</p>
            <p style="margin-top: 30px; font-size: 0.8em; opacity: 0.7;">Un Maître de l'Empire vous contactera sous peu pour finaliser votre intégration Q-MÉTIER.</p>
            <a href="/" style="color: #fff; text-decoration: none; display: block; margin-top: 50px; border: 1px solid #fff; padding: 10px; border-radius: 10px;">Retour au Portail</a>
        </div>
    </body>
    </html>
    """
    return render_template_string(success_html, company=company)

if __name__ == '__main__':
    # Default port for Maximus Onboarding Server
    port = 5001
    print(f"🏛️ Maximus Imperial Onboarding Server running on http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
