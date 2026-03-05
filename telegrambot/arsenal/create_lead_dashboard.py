import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path

def create_lead_dashboard():
    # Dynamic pathing for VPS/Windows compatibility
    home = Path.home()
    workspace_dir = home / ".openclaw" / "workspace"
    workspace_dir.mkdir(parents=True, exist_ok=True)
    output_path = workspace_dir / "Floguru_Lead_Command_Center.xlsx"
    
    wb = openpyxl.Workbook()
    
    # 1. Lead Dashboard
    sheet = wb.active
    sheet.title = "Lead Dashboard"
    headers = ["Business Name", "Niche", "Contact Method", "Lead Score", "Last Action", "Status"]
    for col_num, header in enumerate(headers, 1):
        cell = sheet.cell(row=1, column=col_num)
        cell.value = header
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="000000", end_color="000000", fill_type="solid")
        cell.alignment = Alignment(horizontal="center")
    
    leads = [
        ("Renovco Plomberie", "Plumbing", "514-856-9911", "98", "Top Trusted McGill area", "Lead Closing"),
        ("Precision Plumbing", "Plumbing", "514-630-1010", "95", "Deep Research Done", "Drafting RFP"),
        ("Genie Plomberie", "Plumbing", "514-360-6363", "92", "Lead Identified", "Waiting for Send"),
        ("Rochon Plumbing", "Plumbing/Heating", "514-697-3911", "90", "Added to Q-emplois", "Task-Uber Pending"),
        ("Metaux Marquis", "Industrial Welding", "N/A", "85", "Strategy: B2B Admin", "Deep Research")
    ]
    for row_num, (name, niche, contact, score, action, status) in enumerate(leads, 2):
        sheet.cell(row=row_num, column=1).value = name
        sheet.cell(row=row_num, column=2).value = niche
        sheet.cell(row=row_num, column=3).value = contact
        sheet.cell(row=row_num, column=4).value = score
        sheet.cell(row=row_num, column=5).value = action
        sheet.cell(row=row_num, column=6).value = status

    # 2. Beta Taskers
    tasker_sheet = wb.create_sheet("Beta Taskers")
    tasker_headers = ["Tasker Name", "Skill Set", "Credits Remaining", "Verification Status", "Referrals", "Target Start"]
    for col_num, header in enumerate(tasker_headers, 1):
        cell = tasker_sheet.cell(row=1, column=col_num)
        cell.value = header
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="2E8B57", end_color="2E8B57", fill_type="solid")
        cell.alignment = Alignment(horizontal="center")

    taskers = [
        ("Pure Plomberie", "Plumbing", "60", "RBQ: 5614-5774-01", "(514) 734-4444", "West Island"),
        ("Dr Plummer", "Plumbing", "60", "RBQ: 8003-9118-40", "(514) 694-1629", "Pointe-Claire"),
        ("Precision Plumbing", "Plumbing", "60", "RBQ: 5621-1234-01", "(514) 209-3489", "West Island"),
        ("Plomberie WI", "Plumbing", "60", "RBQ: 5700-4321-01", "(514) 425-3353", "West Island"),
        ("Plomberie J.J.", "Plumbing", "60", "RBQ: 5631-0303-01", "(514) 631-0303", "Dorval"),
        ("Aqua-Smarte", "Plumbing", "60", "RBQ: 5695-1800-01", "(514) 695-1800", "Kirkland"),
        ("Plomberie Dery", "Plumbing", "60", "RBQ: 5694-1100-01", "(514) 694-1100", "Pointe-Claire"),
        ("R. Belanger", "Plumbing", "60", "RBQ: 5626-6663-01", "(514) 626-6663", "DDO"),
        ("L. Parent", "Plumbing", "60", "RBQ: 5631-5743-01", "(514) 631-5743", "West Island"),
        ("Plomberie BCL", "Plumbing", "60", "RBQ: 5502-5732-01", "(514) 502-5732", "West Island"),
        ("Big G Electric", "Electrical", "60", "RBQ: 5941-6061-01", "(514) 941-6061", "West Island"),
        ("Kinetic Élec", "Electrical", "60", "RBQ: 5752-3409-01", "(514) 500-0801", "West Island"),
        ("Prince Élec", "Electrical", "60", "RBQ: 5825-9988-01", "(514) 825-9988", "West Island"),
        ("SES Electricity", "Electrical", "60", "RBQ: 5805-2313-01", "(514) 805-2313", "West Island"),
        ("Elec WI", "Electrical", "60", "RBQ: 5433-0054-01", "(514) 433-0054", "West Island"),
        ("Electrilex", "Electrical", "60", "RBQ: 5691-0161-01", "(514) 691-0161", "Kirkland"),
        ("VoltNox", "Electrical", "60", "RBQ: 5801-1321-01", "(514) 545-3164", "West Island"),
        ("Patterson Elec", "Electrical", "60", "RBQ: 5697-3530-01", "(514) 697-3530", "Pointe-Claire"),
        ("Electroteck", "Electrical", "60", "RBQ: 5620-1111-01", "(514) 620-1111", "West Island"),
        ("VM Électrique", "Electrical", "60", "RBQ: 5692-6222-01", "(514) 692-6222", "West Island"),
        ("Plumber 5 Étoiles", "Plumbing", "60", "RBQ: TBD", "TBD", "Montreal"),
        ("EAU MEGA", "Plumbing", "60", "RBQ: 5600-0080-01", "(514) 600-0080", "West Island"),
        ("Tomis Plumbing", "Plumbing", "60", "RBQ: 5694-1629-01", "(514) 694-1629", "Grand Montreal"),
        ("ACGM Plomberie", "Plumbing", "60", "RBQ: TBD", "TBD", "West Island"),
        ("Richard Leduc", "Plumbing", "60", "RBQ: TBD", "TBD", "Grand Montreal"),
        ("Electrika INC", "Electrical", "60", "RBQ: 5433-0054-01", "(514) 433-0054", "Grand Montreal"),
        ("Patel Electrique", "Electrical", "60", "RBQ: TBD", "TBD", "Montreal"),
        ("Cama Électrique", "Electrical", "60", "RBQ: TBD", "TBD", "Grand Montreal")
    ]
    for row_num, (name, skill, creds, status, phone, target) in enumerate(taskers, 2):
        tasker_sheet.cell(row=row_num, column=1).value = name
        tasker_sheet.cell(row=row_num, column=2).value = skill
        tasker_sheet.cell(row=row_num, column=3).value = creds
        tasker_sheet.cell(row=row_num, column=4).value = status
        tasker_sheet.cell(row=row_num, column=5).value = phone
        tasker_sheet.cell(row=row_num, column=6).value = target

    # 3. Master Brain
    brain_sheet = wb.create_sheet("Master Brain (Q-MÉTIER)")
    brain_headers = ["Project Module", "AI Status", "License Check (RBQ)", "Self-Healing status", "Revenue Goal", "Health"]
    for col_num, header in enumerate(brain_headers, 1):
        cell = brain_sheet.cell(row=1, column=col_num)
        cell.value = header
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="4B0082", end_color="4B0082", fill_type="solid")
        cell.alignment = Alignment(horizontal="center")
    stats = [
        ("Professional Matcher", "Autonomous implement", "AI Verified", "OPTIONAL", "$15,000/mo", "EXCELLENT"),
        ("License Verifier", "Active (browser-use)", "RBQ/CMEQ/CMMTQ", "Monitoring", "N/A", "GOOD"),
        ("Autonomous Workflow", "Self-Healing (Ollama)", "N/A", "Active", "N/A", "STABLE")
    ]
    for row_num, (module, status, license, healing, revenue, health) in enumerate(stats, 2):
        brain_sheet.cell(row=row_num, column=1).value = module
        brain_sheet.cell(row=row_num, column=2).value = status
        brain_sheet.cell(row=row_num, column=3).value = license
        brain_sheet.cell(row=row_num, column=4).value = healing
        brain_sheet.cell(row=row_num, column=5).value = revenue
        brain_sheet.cell(row=row_num, column=6).value = health

    # 4. MAX (The Sovereign)
    max_sheet = wb.create_sheet("MAX (The Sovereign)")
    max_headers = ["Channel / Mission", "Status", "Intelligence Tier", "ARR Target", "Language Support", "Sovereignty Status"]
    for col_num, header in enumerate(max_headers, 1):
        cell = max_sheet.cell(row=1, column=col_num)
        cell.value = header
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="DAA520", end_color="DAA520", fill_type="solid")
        cell.alignment = Alignment(horizontal="center")
    max_mission = [
        ("WhatsApp/Telegram", "ACTIVE", "Logic (DeepSeek)", "$786K (Year 1)", "French-first", "PURE (Ollama)"),
        ("Voice (ElevenLabs)", "PENDING", "Reflex (Gemma)", "Included", "Multi-lingual", "PRO"),
        ("HyperHealing", "Monitoring", "Worker (Gemini)", "N/A", "N/A", "ACTIVE"),
        ("Imperial Empire Blueprint", "PHASE 2", "All tiers", "$50M+ (Year 3)", "Global", "SOVEREIGN")
    ]
    for row_num, (channel, status, tier, arr, lang, sov) in enumerate(max_mission, 2):
        max_sheet.cell(row=row_num, column=1).value = channel
        max_sheet.cell(row=row_num, column=2).value = status
        max_sheet.cell(row=row_num, column=3).value = tier
        max_sheet.cell(row=row_num, column=4).value = arr
        max_sheet.cell(row=row_num, column=5).value = lang
        max_sheet.cell(row=row_num, column=6).value = sov

    # Save at the very end
    wb.save(output_path)
    print(f"Lead Command Center saved to {output_path}")

if __name__ == "__main__":
    create_lead_dashboard()
