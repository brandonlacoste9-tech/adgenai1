
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_report():
    output_path = r"C:\Users\booboo\.openclaw\workspace\Floguru_Funding_Map.docx"
    doc = docx.Document()
    
    # Stylish Title
    title = doc.add_heading('Floguru: The Funding & Strategy Roadmap', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph('Confidential Strategy Brief - March 2026').alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Market Dominance: The Q-emplois & Task-Uber Ecosystem
    doc.add_heading('1. The Operating System for Quebec Labor', level=1)
    doc.add_paragraph().add_run('Floguru is the "Autonomous Dispatcher" for our existing platforms. ').bold = True
    doc.add_paragraph('Infrastructure: Integrated with Q-emplois and our "TaskRabbit-meets-Uber" platform, Floguru handles the admin, scheduling, and lead-closing for the entire workforce.')
    doc.add_paragraph('The Advantage: While other AI firms require manual input, Floguru is the proactive brain that makes the trades and gig-economy work autonomously in Quebec.')
    
    # Directory Pipelines
    doc.add_heading('2. The "Digital Employee" Referral Source', level=1)
    doc.add_paragraph('Directories like Clutch and Hello Darwin are lead-funnels for Floguru.')
    doc.add_paragraph('Goal: We position Floguru as the premier "Digital Employee" for SMEs and Trades workers, securing government funding and enterprise leads.')
    
    # Funding Table
    doc.add_heading('3. Key Funding Opportunities (Quebec)', level=1)
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Program'
    hdr_cells[1].text = 'Potential Amount'
    hdr_cells[2].text = 'Focus'
    
    opportunities = [
        ('ESSOR Volet 1', '$100,000', 'Digital diagnostics and plans.'),
        ('Momentum Fund', '$10,000', 'Job creation and automation.'),
        ('SCALE AI', '50% Refund', 'Supply chain and logistics.')
    ]
    
    for prog, amt, focus in opportunities:
        row_cells = table.add_row().cells
        row_cells[0].text = prog
        row_cells[1].text = amt
        row_cells[2].text = focus

    # Direct Link Section
    doc.add_paragraph('\n')
    doc.add_heading('4. Immediate Admin Action', level=1)
    doc.add_paragraph('I have identified the Investissement Québec pre-qualification form (ESSOR). Completing this 10-minute form is the first step to unlocking the $100k grant.')
    
    # Footer
    doc.add_section()
    footer = doc.sections[0].footer
    footer_p = footer.paragraphs[0]
    footer_p.text = "Proprietary Strategy for Floguru.com - Admin Assistant Layer"
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.save(output_path)
    print(f"Report successfully saved to {output_path}")

if __name__ == "__main__":
    create_report()
