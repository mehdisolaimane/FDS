from pathlib import Path
import re
from io import BytesIO

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(r"C:\Users\hp\Documents\lenguas\images")
OUT_ASSETS = ROOT / "_docx_assets"
OUT_ASSETS.mkdir(exist_ok=True)

NAVY = "101827"
NAVY_2 = "18243A"
GOLD = "F2B84B"
BLUE = "2F80ED"
MUTED = "6B7280"
LIGHT = "F3F6FA"
BORDER = "D8DEE9"


IMAGE_MAP = {
    "homepage.md": None,
    "LingoPacks_packspage_analysis.md": "packspage.png",
    "LingoPacks_signuppage_analysis.md": "signuppages.png",
    "dashboardpage.png analysis.md": "dashboardpage.png",
    "packtestcoursdocumentexamen.png analysis.md": "packtestcoursdocumentexamen.png",
}


def maybe_fix_mojibake(text: str) -> str:
    if "Ã" not in text and "Â" not in text and "â" not in text:
        return text
    try:
        repaired = text.encode("latin1").decode("utf-8")
        if repaired.count("�") <= text.count("�"):
            return repaired
    except UnicodeError:
        pass
    return text


def set_cell_shading(cell, fill: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_border(cell, color=BORDER, size="8"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right"):
        tag = "w:{}".format(edge)
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), size)
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def set_paragraph_spacing(paragraph, before=0, after=6, line=1.08):
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(before)
    fmt.space_after = Pt(after)
    fmt.line_spacing = line


def add_run_with_inline_marks(paragraph, text, bold=False, italic=False, color=None):
    pieces = re.split(r"(`[^`]+`|\*\*[^*]+\*\*)", text)
    for piece in pieces:
        if not piece:
            continue
        is_code = piece.startswith("`") and piece.endswith("`")
        is_bold = piece.startswith("**") and piece.endswith("**")
        clean = piece[1:-1] if is_code else piece[2:-2] if is_bold else piece
        run = paragraph.add_run(clean)
        run.bold = bold or is_bold
        run.italic = italic
        run.font.name = "Aptos Mono" if is_code else "Aptos"
        run.font.size = Pt(9.5 if is_code else 10.5)
        run.font.color.rgb = RGBColor.from_string(color or (NAVY if not is_code else BLUE))


def add_bottom_border(paragraph, color=GOLD):
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "12")
    bottom.set(qn("w:space"), "6")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_paragraph_shading(paragraph, fill: str):
    p_pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    p_pr.append(shd)


def create_placeholder_visual(title: str) -> Path:
    path = OUT_ASSETS / "homepage_visual.png"
    width, height = 1600, 900
    img = Image.new("RGB", (width, height), f"#{NAVY}")
    draw = ImageDraw.Draw(img)
    for i in range(0, width, 24):
        tone = int(20 + i / width * 35)
        draw.line([(i, 0), (i - 500, height)], fill=(tone, tone + 15, tone + 38), width=8)
    draw.rounded_rectangle((110, 115, 1490, 785), radius=36, fill=(255, 255, 255), outline=(216, 222, 233), width=4)
    draw.rounded_rectangle((165, 175, 1435, 260), radius=20, fill=(16, 24, 39))
    draw.ellipse((205, 195, 250, 240), fill=(242, 184, 75))
    draw.text((275, 195), "LingoPacks", fill=(255, 255, 255))
    draw.rounded_rectangle((210, 335, 705, 610), radius=28, fill=(243, 246, 250))
    draw.rounded_rectangle((800, 335, 1390, 610), radius=28, fill=(243, 246, 250))
    draw.text((245, 370), "Page d'accueil", fill=(16, 24, 39))
    draw.text((245, 430), "Hero, statistiques,\nmethodologie et footer", fill=(82, 94, 116))
    for idx, label in enumerate(["FR", "GB", "ES"]):
        x = 880 + idx * 150
        draw.ellipse((x, 415, x + 95, 510), fill=(242, 184, 75) if idx == 0 else (47, 128, 237))
        draw.text((x + 32, 450), label, fill=(255, 255, 255))
    draw.text((165, 710), title, fill=(16, 24, 39))
    img.save(path)
    return path


def configure_styles(doc: Document):
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Aptos"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor.from_string(NAVY)

    for name, size, color in [
        ("Title", 30, NAVY),
        ("Heading 1", 18, NAVY),
        ("Heading 2", 13, NAVY_2),
        ("Heading 3", 11.5, NAVY_2),
    ]:
        style = styles[name]
        style.font.name = "Aptos Display" if name == "Title" else "Aptos"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)


def add_cover(doc: Document, title: str, source_name: str, image_path: Path | None):
    section = doc.sections[0]
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)

    label = doc.add_paragraph()
    label.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = label.add_run("LINGOPACKS UI ANALYSIS")
    run.bold = True
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor.from_string(GOLD)
    set_paragraph_spacing(label, after=4)

    p = doc.add_paragraph()
    p.style = "Title"
    p.add_run(title)
    set_paragraph_spacing(p, after=4)

    meta = doc.add_paragraph()
    add_run_with_inline_marks(meta, f"Source Markdown: `{source_name}`", color=MUTED)
    set_paragraph_spacing(meta, after=10)
    add_bottom_border(meta)

    if image_path and image_path.exists():
        doc.add_picture(str(image_path), width=Inches(6.9))
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_run_with_inline_marks(cap, f"Capture associee: `{image_path.name}`", color=MUTED)
        set_paragraph_spacing(cap, after=4)

    scope = doc.add_paragraph()
    scope.paragraph_format.left_indent = Inches(0.14)
    scope.paragraph_format.right_indent = Inches(0.14)
    set_paragraph_spacing(scope, before=6, after=6, line=1.05)
    add_paragraph_shading(scope, LIGHT)
    lead = scope.add_run("Scope: ")
    lead.bold = True
    lead.font.name = "Aptos"
    lead.font.size = Pt(10)
    lead.font.color.rgb = RGBColor.from_string(NAVY)
    add_run_with_inline_marks(scope, "Specific capture-based observations, inferred flows, and implementation assumptions. Details are kept concise for project documentation.", color=NAVY)

    doc.add_page_break()


def add_code_block(doc: Document, lines):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.left_indent = Inches(0.18)
    paragraph.paragraph_format.right_indent = Inches(0.18)
    set_paragraph_spacing(paragraph, before=3, after=8, line=1.0)
    add_paragraph_shading(paragraph, "F8FAFC")
    compacted = []
    for line in lines:
        compacted.append(line[:105] + " ..." if len(line) > 108 else line)
    run = paragraph.add_run("\n".join(compacted).strip())
    run.font.name = "Aptos Mono"
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string(NAVY_2)


def add_markdown_body(doc: Document, text: str):
    in_code = False
    code_lines = []
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.strip().startswith("```"):
            if in_code:
                add_code_block(doc, code_lines)
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if not line.strip():
            continue

        heading = re.match(r"^(#{1,4})\s+(.*)$", line)
        if heading:
            level = len(heading.group(1))
            content = heading.group(2).strip()
            p = doc.add_paragraph()
            p.style = "Heading 1" if level == 1 else "Heading 2" if level == 2 else "Heading 3"
            add_run_with_inline_marks(p, content, bold=True)
            set_paragraph_spacing(p, before=10 if level <= 2 else 6, after=4)
            if level == 1:
                add_bottom_border(p)
            continue

        bullet = re.match(r"^\s*-\s+(.*)$", line)
        if bullet:
            p = doc.add_paragraph(style="List Bullet")
            add_run_with_inline_marks(p, bullet.group(1).strip())
            set_paragraph_spacing(p, after=3)
            continue

        numbered = re.match(r"^\s*\d+\.\s+(.*)$", line)
        if numbered:
            p = doc.add_paragraph(style="List Number")
            add_run_with_inline_marks(p, numbered.group(1).strip())
            set_paragraph_spacing(p, after=3)
            continue

        p = doc.add_paragraph()
        add_run_with_inline_marks(p, line)
        set_paragraph_spacing(p, after=5)

    if code_lines:
        add_code_block(doc, code_lines)


def extract_title(text: str, filename: str) -> str:
    for line in text.splitlines():
        match = re.match(r"^#\s+(.*)$", line.strip())
        if match:
            return match.group(1).replace("`", "").strip()
    return filename.replace("_", " ").replace(".md", "").strip().title()


def output_name(md_path: Path) -> str:
    return md_path.name[:-3].replace(".png", "_png").replace(" ", "_") + "_modern.docx"


def convert_one(md_path: Path):
    text = maybe_fix_mojibake(md_path.read_text(encoding="utf-8"))
    title = extract_title(text, md_path.name)
    mapped = IMAGE_MAP.get(md_path.name)
    image_path = ROOT / mapped if mapped else create_placeholder_visual(title)

    doc = Document()
    configure_styles(doc)
    add_cover(doc, title, md_path.name, image_path)

    body_section = doc.add_section(WD_SECTION.CONTINUOUS)
    body_section.top_margin = Inches(0.7)
    body_section.bottom_margin = Inches(0.65)
    body_section.left_margin = Inches(0.75)
    body_section.right_margin = Inches(0.75)

    add_markdown_body(doc, text)

    for section in doc.sections:
        footer = section.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer.text = "LingoPacks project documentation"
        footer.runs[0].font.size = Pt(8)
        footer.runs[0].font.color.rgb = RGBColor.from_string(MUTED)

    out_path = ROOT / output_name(md_path)
    doc.save(out_path)
    return out_path


def main():
    md_files = sorted(ROOT.glob("*.md"))
    outputs = []
    for md_path in md_files:
        outputs.append(convert_one(md_path))
    print("\n".join(str(path) for path in outputs))


if __name__ == "__main__":
    main()
