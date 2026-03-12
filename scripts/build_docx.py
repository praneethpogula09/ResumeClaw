"""
build_docx.py — Convert tailored resume markdown to .docx

Usage:
    python scripts/build_docx.py                        # reads output/resume_draft.md, saves to output/
    python scripts/build_docx.py --company Google       # saves as output/resume_Google_20260312.docx
    python scripts/build_docx.py --input my_resume.md   # custom input file (output location still output/)

Requirements:
    pip install python-docx markdown
"""

import argparse
import os
import re
import sys
from datetime import datetime

try:
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print("Missing dependency. Run: pip install python-docx")
    sys.exit(1)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")
TEMPLATE_PATH = os.path.join(PROJECT_ROOT, "templates", "resume-template.docx")
DRAFT_PATH = os.path.join(OUTPUT_DIR, "resume_draft.md")


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--company", default="", help="Company name for output filename")
    p.add_argument("--input", default=DRAFT_PATH, help="Input markdown file path")
    p.add_argument("--font", default="Calibri", choices=["Calibri", "Times New Roman"],
                   help="Font family (default: Calibri)")
    return p.parse_args()


def read_markdown(path):
    if not os.path.exists(path):
        print(f"Input file not found: {path}")
        print("Save the tailored resume from chat as 'resume_draft.md' in the output/ folder first.")
        sys.exit(1)
    with open(path, encoding="utf-8") as f:
        return f.read()


def apply_name_style(para, doc):
    run = para.runs[0] if para.runs else para.add_run(para.text)
    run.bold = True
    run.font.size = Pt(18)
    run.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER


def apply_section_style(para):
    run = para.runs[0] if para.runs else para.add_run(para.text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)
    # Add a bottom border via paragraph format
    para.paragraph_format.space_before = Pt(8)
    para.paragraph_format.space_after = Pt(2)


def build_docx(md_text, output_path, font_name="Calibri"):
    # Use template if it exists, otherwise create fresh doc
    if os.path.exists(TEMPLATE_PATH):
        doc = Document(TEMPLATE_PATH)
        # Clear existing content
        for element in doc.element.body[:]:
            doc.element.body.remove(element)
    else:
        doc = Document()

    # Page margins: 0.6 inch top/bottom, 0.7 inch left/right
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    # Default style
    style = doc.styles["Normal"]
    style.font.name = font_name
    style.font.size = Pt(10.5)

    lines = md_text.strip().split("\n")
    first_h1_done = False

    for line in lines:
        line = line.rstrip()

        # H1 — Name
        if line.startswith("# ") and not first_h1_done:
            text = line[2:].strip()
            para = doc.add_paragraph(text)
            apply_name_style(para, doc)
            first_h1_done = True

        # H2 — Section header
        elif line.startswith("## "):
            text = line[3:].strip()
            para = doc.add_paragraph(text.upper())
            apply_section_style(para)

        # H3 — Job title / company
        elif line.startswith("### "):
            text = line[4:].strip()
            para = doc.add_paragraph()
            run = para.add_run(text)
            run.bold = True
            run.font.size = Pt(10.5)
            para.paragraph_format.space_before = Pt(4)
            para.paragraph_format.space_after = Pt(0)

        # Environment line — bold label + normal tool list
        elif line.startswith("**Environment:**"):
            tools_text = line.replace("**Environment:**", "").strip()
            para = doc.add_paragraph()
            label_run = para.add_run("Environment: ")
            label_run.bold = True
            label_run.font.size = Pt(9.5)
            label_run.font.name = font_name
            tools_run = para.add_run(tools_text)
            tools_run.font.size = Pt(9.5)
            tools_run.font.name = font_name
            para.paragraph_format.space_before = Pt(2)
            para.paragraph_format.space_after = Pt(4)

        # Bold line (date ranges, tech stacks under projects)
        elif line.startswith("**") and line.endswith("**"):
            text = line.strip("*")
            para = doc.add_paragraph()
            run = para.add_run(text)
            run.italic = True
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
            para.paragraph_format.space_after = Pt(0)

        # Bullet point
        elif line.startswith("- "):
            text = line[2:].strip()
            # Handle **bold** within bullet
            para = doc.add_paragraph(style="List Bullet")
            _add_inline_bold(para, text)
            para.paragraph_format.space_after = Pt(1)

        # Horizontal rule — skip
        elif line.startswith("---"):
            continue

        # Contact line (italic, centered)
        elif line.startswith("[") or (first_h1_done and "|" in line and "---" not in line):
            para = doc.add_paragraph(line.strip())
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in para.runs:
                run.font.size = Pt(9.5)

        # Empty line
        elif line == "":
            continue

        # Plain paragraph
        else:
            para = doc.add_paragraph()
            _add_inline_bold(para, line)

    doc.save(output_path)
    print(f"Saved: {output_path}")


def _add_inline_bold(para, text):
    """Handle **bold** markers within a line of text."""
    parts = re.split(r"(\*\*.*?\*\*)", text)
    for part in parts:
        if part.startswith("**") and part.endswith("**"):
            run = para.add_run(part[2:-2])
            run.bold = True
        else:
            para.add_run(part)


def main():
    args = parse_args()
    md_text = read_markdown(args.input)

    # Ensure output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    date_str = datetime.now().strftime("%Y%m%d")
    company_part = f"_{args.company}" if args.company else ""
    output_filename = f"resume{company_part}_{date_str}.docx"
    output_path = os.path.join(OUTPUT_DIR, output_filename)

    build_docx(md_text, output_path, font_name=args.font)


if __name__ == "__main__":
    main()
