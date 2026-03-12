"""
create_template.py — Generate the Word template file used by build_docx.py

Run this once to create templates/resume-template.docx

Usage:
    python scripts/create_template.py

Requirements:
    pip install python-docx
"""

import os
import sys

try:
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("Run: pip install python-docx")
    sys.exit(1)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(PROJECT_ROOT, "templates", "resume-template.docx")


def add_bottom_border(para):
    """Add a thin bottom border to a paragraph (used for section headers)."""
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1a1a2e")
    pBdr.append(bottom)
    pPr.append(pBdr)


def main():
    os.makedirs(os.path.join(PROJECT_ROOT, "templates"), exist_ok=True)

    doc = Document()

    # Page margins
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    # Default Normal style
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

    # Heading 1 — Candidate name
    h1 = doc.styles["Heading 1"]
    h1.font.name = "Calibri"
    h1.font.size = Pt(18)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)
    h1.paragraph_format.alignment = 1  # CENTER
    h1.paragraph_format.space_after = Pt(2)

    # Heading 2 — Section headers
    h2 = doc.styles["Heading 2"]
    h2.font.name = "Calibri"
    h2.font.size = Pt(11)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)
    h2.paragraph_format.space_before = Pt(8)
    h2.paragraph_format.space_after = Pt(2)

    # Heading 3 — Job title / company
    h3 = doc.styles["Heading 3"]
    h3.font.name = "Calibri"
    h3.font.size = Pt(10.5)
    h3.font.bold = True
    h3.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    h3.paragraph_format.space_before = Pt(4)
    h3.paragraph_format.space_after = Pt(0)

    # List Bullet style
    try:
        lb = doc.styles["List Bullet"]
        lb.font.name = "Calibri"
        lb.font.size = Pt(10.5)
        lb.paragraph_format.space_after = Pt(1)
        lb.paragraph_format.left_indent = Inches(0.2)
    except KeyError:
        pass

    # Add a sample section so the template isn't empty
    doc.add_paragraph("Your Name", style="Heading 1")
    doc.add_paragraph("email@example.com | LinkedIn | GitHub | City")
    doc.add_paragraph("EXPERIENCE", style="Heading 2")
    doc.add_paragraph("Job Title — Company", style="Heading 3")
    doc.add_paragraph("Jan 2022 – Present")
    p = doc.add_paragraph(style="List Bullet")
    p.add_run("Sample bullet point describing impact.")

    doc.save(OUTPUT_PATH)
    print(f"Template created: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
