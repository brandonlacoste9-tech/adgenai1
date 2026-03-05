import logging
import asyncio
import json
import os
import datetime
from dotenv import load_dotenv
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import ollama
from supabase import create_client, Client

# --- SUPABASE CONFIG ---
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ADMIN_TELEGRAM_ID = os.getenv("ADMIN_TELEGRAM_ID")

supabase: Client = None
if SUPABASE_URL and SUPABASE_KEY:
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Load Environment Variables from .env
load_dotenv()

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

# --- BUSINESS CONFIGURATION ---
BUSINESS_NAME = os.getenv("BUSINESS_NAME", "🏛️ MAXIMUS SOVEREIGN COMMAND")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:latest")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# --- IMPERIAL INTEGRATIONS ---
from arsenal.floguru_qemplois_bridge import FloguruDispatchBridge
from arsenal.bot_concierge import get_recommendation, format_concierge_response
from arsenal.partner_onboarding import partner_onboarding
from rbq_scraper import RBQScraper
dispatch_bridge = FloguruDispatchBridge()
rbq_scraper = RBQScraper()

# The "Imperial Brain"
BUSINESS_PROMPT = os.getenv("BUSINESS_PROMPT", f"You are the official AI Assistant for {BUSINESS_NAME}.")

def log_lead(user, niche="General"):
    """Save user info to the Lead Command Center logic."""
    lead_file = "leads.txt"
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    lead_info = f"[{timestamp}] ID: {user.id} | User: @{user.username} | Name: {user.first_name} {user.last_name or ''} | Niche: {niche}\n"
    
    with open(lead_file, "a", encoding="utf-8") as f:
        f.write(lead_info)
    logger.info(f"New lead captured ({niche}): {user.username}")

async def monitor_leads(application: Application):
    """Poll Supabase for new leads from the Web Hub."""
    if not supabase:
        logger.warning("Supabase client not initialized. Lead monitor disabled.")
        return

    logger.info("📡 Imperial Monitor: Tracking cloud leads...")
    last_checked_id = None

    while True:
        try:
            # Query for the latest PENDING_DISPATCH leads
            query = supabase.table("contact_messages").select("*").order("created_at", desc=True).limit(5)
            response = query.execute()
            
            if response.data:
                for lead in response.data:
                    lead_id = lead.get('id')
                    if last_checked_id == lead_id:
                        break
                    
                    # Handle new lead
                    metadata = lead.get('metadata', {})
                    if metadata.get('status') == 'PENDING_DISPATCH':
                        niche = metadata.get('niche', 'N/A')
                        
                        header = "🚨 **DÉPÊCHE HUB (TRADES)** 🚨"
                        if niche == 'lifestyle':
                            header = "🍷 **CONCIERGERIE ÉLITE (HOSPITALITY)** 🍷"
                            
                        msg = (
                            f"{header}\n\n"
                            f"👤 **Client**: {lead.get('name')}\n"
                            f"📧 **Email**: {lead.get('email')}\n"
                            f"📍 **Niche**: {niche.capitalize()}\n"
                            f"🗺️ **Région**: {metadata.get('region', 'N/A')}\n"
                            f"🛠️ **Service**: {metadata.get('service', 'N/A')}\n"
                            f"📝 **Note**: {lead.get('message')}\n\n"
                            f"⚡ _Agissez maintenant pour déléguer._"
                        )
                        
                        if ADMIN_TELEGRAM_ID:
                            await application.bot.send_message(
                                chat_id=ADMIN_TELEGRAM_ID,
                                text=msg,
                                parse_mode='Markdown'
                            )
                        
                        # Mark as processed in Supabase if needed (optional)
                        # supabase.table("contact_messages").update({"metadata": {**metadata, "status": "NOTIFIED"}}).eq("id", lead_id).execute()
                    
                    if not last_checked_id:
                        break # Only process the latest one on first run
                
                last_checked_id = response.data[0].get('id')

        except Exception as e:
            logger.error(f"Monitor Error: {e}")
        
        await asyncio.sleep(60) # Poll every minute

async def verify_license(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Trigger the RBQ Sovereign Audit from Telegram."""
    user = update.effective_user
    if not context.args:
        await update.message.reply_text("⚖️ **USAGE**: `/verify [LICENSE-NUMBER]`\nExample: `/verify 5614-5774-01`")
        return

    license_id = context.args[0]
    await update.message.reply_text(f"🕵️‍♂️ **AUDIT INITIATED**\nMaximus is querying the RBQ Register for: `{license_id}`...")
    
    # Run the scraper logic
    result = rbq_scraper.run_audit(license_id)
    
    if result and result.get('success'):
        msg = (
            f"✅ **LICENSE VERIFIED**\n\n"
            f"🏢 **Entity**: {result['company_name']}\n"
            f"📜 **Status**: {result['status']}\n"
            f"📅 **Expiry**: {result['expiry']}\n"
            f"🛠️ **Trades**: {', '.join(result['categories'])}\n\n"
            f"🛡️ _Imperial Record Synchronized._"
        )
        await update.message.reply_text(msg, parse_mode='Markdown')
    else:
        await update.message.reply_text("❌ **AUDIT FAILURE**\nLicense not found or registry unreachable.")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Imperial Greeting with Sovereign Menu."""
    user = update.effective_user
    log_lead(user, "User/Visitor")
    
    keyboard = [
        ["🏗️ Hub des Métiers", "🍾 Conciergerie Élite"],
        ["🚀 Triade Stratégique", "💼 Devenir Tasker"],
        ["💎 Vrai Québec (Luxe)", "🏛️ Maximus Empire"],
        ["💰 Nos Tarifs"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        f"👑 Bienvenue au {BUSINESS_NAME}, {user.first_name}!\n\n"
        "Je suis **MAXIMUS**. Propulsé par le **Colony OS: Magnum Opus Kernel**.\n"
        "Je suis le système nerveux central de l'Empire (OuiChat, Clique, BeeChat).\n\n"
        "Comment puis-je servir votre souveraineté aujourd'hui ?",
        reply_markup=reply_markup
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the Imperial Logic."""
    user_text = update.message.text
    user = update.effective_user
    
    # --- Imperial Menu Logic ---
    if user_text == "🏗️ Hub des Métiers":
        await update.message.reply_text(
            "🏗️ **LE HUB DES MÉTIERS (WEST ISLAND)**\n\n"
            "Accédez à notre réseau d'experts vérifiés : Plombiers, Électriciens, Menuisiers.\n"
            "🌐 [Ouvrir le Hub](https://wi-local-link.base44.app/)\n\n"
            "Dites-moi quel métier vous recherchez pour une dépêche immédiate."
        )
        return

    elif user_text == "🍾 Conciergerie Élite":
        await update.message.reply_text(
            "🍾 **CONCIERGERIE ÉLITE DU WEST ISLAND**\n\n"
            "Découvrez les joyaux cachés, les meilleurs restaurants et hôtels.\n"
            "🌐 [Ouvrir le Guide](https://west-island-guide.base44.app/)\n\n"
            "Pour une recommandation d'IA instantanée, utilisez le bouton **💎 Vrai Québec**."
        )
        return

    elif user_text == "💼 Devenir Tasker":
        log_lead(user, "Potential Tasker Initiated")
        response = await partner_onboarding.start_onboarding(user.id)
        await update.message.reply_text(response, parse_mode='Markdown')
        return

    elif user_text == "💰 Nos Tarifs":
        await update.message.reply_text(
            "Le modèle Maximus est simple :\n"
            "• Clients : Gratuit pour demander.\n"
            "• Pros : Système de crédits par mise en relation.\n"
            "Transparence totale. Pas de commissions cachées."
        )
        return

    elif user_text == "🏛️ Maximus Empire":
        await update.message.reply_text(
            "Maximus est le système d'exploitation de la souveraineté numérique québécoise.\n"
            "Nous construisons un futur où vos données et votre travail vous appartiennent.\n"
            "🌐 [En savoir plus](https://floguru.ai)"
        )
        return

    elif user_text == "💎 Vrai Québec (Luxe)":
        log_lead(user, "Luxury/Travel")
        recs = get_recommendation() # Get default top 5
        response = format_concierge_response(recs)
        await update.message.reply_text(response, parse_mode='Markdown')
        return

    elif user_text == "🚀 Triade Stratégique":
        log_lead(user, "Strategic Triad Access")
        await update.message.reply_text(
            "🚀 **LA CLÉ DE LA TRIADE: COLONY OS**\n"
            "Votre suite de commandement pour dominer le marché québécois.\n\n"
            "🐝 **Colony OS: Magnum Opus** (The Core)\n"
            "• Le Noyau Impérial. Architecture en 4 Strates.\n"
            "• Commandement centralisé de tous les segments.\n\n"
            "📜 **ReceiptTrac** (Finance)\n"
            "• Gestion de taxes RBQ autonome par Julien AI.\n"
            "• [Accéder à Zero Entry](https://v0-zero-entry.vercel.app/)\n\n"
            "🍏 **Kaltrac** (Fitness)\n"
            "• Suivi de calories et macros impérial.\n"
            "• [Santé Dashboard](file:///C:/Users/booboo/telegrambot/kaltrac_logistics_dashboard.html)\n\n"
            "⚜️ **Planexa (Scheduling)**\n"
            "• Le Rendez-vous Souverain (French Calendly).\n"
            "• [Booking Management Active]\n\n"
            "👔 **Maximus BPO (Admin)**\n"
            "• Réception, Appels & Messages Souverains.\n"
            "• [Clinics, Legal & Trades Admin Active]\n\n"
            "🔱 **MAX — The Guru (Intelligence)**\n"
            "• L'Intelligence Omnicanale (WhatsApp, Web, SMS).\n"
            "• [HyperHealing Engine Active]\n\n"
            "🏗️ **Colony OS (Media Ops)**\n"
            "• AdGenXAI Blueprint & Content Foundry.\n\n"
            "🛠️ **Q-emplois (General Jobs)**\n"
            "• Le Marché du Travail Souverain.\n"
            "• [Posting & Taking Jobs Active]\n\n"
            "🏗️ **Q-Métier (Expert Trades)**\n"
            "• Lead Dispatch pour Maîtres d'Oeuvre.\n"
            "• [Trade-Specific Silo Active]\n\n"
            "🌎 **Zyeute Social (LATAM Expansion)**\n"
            "• Social Reach for Mexico, Brazil & Argentina.\n"
            "• [Cross-Continental Media Active]\n\n"
            "👑 **Krypttrac (Financial Sovereignty)**\n"
            "• Performance Crypto Portfolio & King-AI Agent.\n\n"
            "🛡️ **Global Shield (Korea)**\n"
            "• Audit AI & Compliance 한국형 SaaS.\n\n"
            "🔥 _L'Empire est éveillé. Le Hive Mind vous guide._",
            parse_mode='Markdown'
        )
        return

    elif user_text == "🎬 AI Media Studios":
        await update.message.reply_text(
            "🎬 **MAXIMUS AI MEDIA CLUSTER**\n\n"
            "⚡ **AdGenAI**: Publicités à haute conversion pour commerces & métiers.\n"
            "🚀 **AdGenXAI**: Forge pour créateurs AI et contenu viral massif.\n"
            "🏺 **Koloni**: Branding de niche et création d'assets communautaires.\n\n"
            "Tous nos partenaires 'Fondateurs' bénéficient de tarifs préférentiels sur la production studio."
        )
        return

    # --- Admin Delegation Logic ---
    if user_text.startswith("!delegate") and str(user.id) == ADMIN_TELEGRAM_ID:
        parts = user_text.split(" ", 2)
        if len(parts) >= 2:
            partner_email = parts[1]
            await update.message.reply_text(f"🚀 **DÉPÊCHE RÉUSSIE**\n\nLe lead est maintenant délégué à : **{partner_email}**.")
            return

    # --- Onboarding Step Logic ---
    onboarding_response = await partner_onboarding.handle_step(user.id, user_text)
    if onboarding_response:
        await update.message.reply_text(onboarding_response, parse_mode='Markdown')
        return

    # --- Natural Language Dispatch Logic ---
    # Try to see if it's a service request using the bridge
    dispatch_result = dispatch_bridge.process_natural_request(user_text)
    
    if isinstance(dispatch_result, dict):
        service = dispatch_result.get('service_type', 'inconnu').upper()
        await update.message.reply_text(
            f"✅ **DÉPÊCHE IMPÉRIALE INITIÉE**\n\n"
            f"J'ai identifié un besoin en : **{service}**.\n"
            "Un de nos experts 'Fondateurs' va être alerté immédiatement.\n"
            "Restez en ligne pour la confirmation."
        )
        log_lead(user, f"Service Request: {service}")
        return

    # --- AI Chat Fallback ---
    logger.info(f"Imperial AI thinking for {user.id}: {user_text}")
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    try:
        response = ollama.chat(model=OLLAMA_MODEL, messages=[
            {'role': 'system', 'content': BUSINESS_PROMPT},
            {'role': 'user', 'content': user_text},
        ])
        
        reply_text = response['message']['content']
        await update.message.reply_text(reply_text)
    except Exception as e:
        logger.error(f"Ollama Error: {e}")
        await update.message.reply_text("Le système est en maintenance impériale. Réessayez dans un instant.")

def main():
    """Start the Maximus Imperial Bot."""
    print(f"--- 🏛️ Starting {BUSINESS_NAME} ---", flush=True)
    
    TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    if not TOKEN:
        print("❌ Error: TELEGRAM_BOT_TOKEN not found!")
        return
    
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("verify", verify_license))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Start the cloud monitor
    loop = asyncio.get_event_loop()
    loop.create_task(monitor_leads(application))

    print("👑 Maximus is LIVE. Operation Quebecois Takeover active!", flush=True)
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
