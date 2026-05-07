from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "README_linked_homepage_screenshot.docx"

NAVY = "14213D"
GOLD = "C9A84C"
LIGHT = "F5F7FB"
BORDER = "D8DEE9"
MUTED = "5B6472"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_border(cell, color=BORDER):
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
        element.set(qn("w:sz"), "6")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def style_paragraph(paragraph, size=10.5, color=NAVY, bold=False):
    for run in paragraph.runs:
        run.font.name = "Aptos"
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor.from_string(color)
        run.bold = bold
    paragraph.paragraph_format.space_after = Pt(6)
    paragraph.paragraph_format.line_spacing = 1.08


def add_heading(document, text):
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(14)
    paragraph.paragraph_format.space_after = Pt(8)
    run = paragraph.add_run(text)
    run.font.name = "Aptos Display"
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string(NAVY)


def add_intro(document):
    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(6)
    run = title.add_run("LingoPacks UI Analysis Index")
    run.font.name = "Aptos Display"
    run.font.size = Pt(24)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string(NAVY)

    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(18)
    run = subtitle.add_run(
        "Screenshots, Markdown analyses, generated DOCX reports, and rendered preview assets."
    )
    run.font.name = "Aptos"
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor.from_string(MUTED)


def add_table(document, headers, rows, widths):
    table = document.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.autofit = False

    for index, header in enumerate(headers):
        cell = table.rows[0].cells[index]
        cell.width = Inches(widths[index])
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_shading(cell, NAVY)
        set_cell_border(cell)
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run(header)
        run.font.name = "Aptos"
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor.from_string("FFFFFF")

    for row_index, row in enumerate(rows):
        cells = table.add_row().cells
        for col_index, value in enumerate(row):
            cell = cells[col_index]
            cell.width = Inches(widths[col_index])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_border(cell)
            if row_index % 2 == 0:
                set_cell_shading(cell, LIGHT)
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(0)
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(value)
            run.font.name = "Aptos Mono" if "." in value or "_" in value else "Aptos"
            run.font.size = Pt(8.5 if "." in value or "_" in value else 9.5)
            run.font.color.rgb = RGBColor.from_string(NAVY)

    document.add_paragraph()


def add_bullets(document, items):
    for item in items:
        paragraph = document.add_paragraph(style="List Bullet")
        paragraph.paragraph_format.space_after = Pt(4)
        run = paragraph.add_run(item)
        run.font.name = "Aptos"
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor.from_string(NAVY)


def add_file_line(document, label, value):
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.left_indent = Inches(0.2)
    paragraph.paragraph_format.space_after = Pt(3)
    label_run = paragraph.add_run(f"{label}: ")
    label_run.font.name = "Aptos"
    label_run.font.size = Pt(10)
    label_run.font.bold = True
    label_run.font.color.rgb = RGBColor.from_string(NAVY)
    target = ROOT / value
    readable_value = value.replace("_", "_ ")
    if target.exists():
        add_hyperlink(paragraph, readable_value, target)
    else:
        value_run = paragraph.add_run(readable_value)
        value_run.font.name = "Aptos Mono"
        value_run.font.size = Pt(9)
        value_run.font.color.rgb = RGBColor.from_string("2F5F9E")


def add_hyperlink(paragraph, text, target):
    uri = target.resolve().as_uri()
    relationship_id = paragraph.part.relate_to(
        uri,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), relationship_id)

    run = OxmlElement("w:r")
    run_properties = OxmlElement("w:rPr")

    run_style = OxmlElement("w:rStyle")
    run_style.set(qn("w:val"), "Hyperlink")
    run_properties.append(run_style)

    font = OxmlElement("w:rFonts")
    font.set(qn("w:ascii"), "Aptos Mono")
    font.set(qn("w:hAnsi"), "Aptos Mono")
    run_properties.append(font)

    size = OxmlElement("w:sz")
    size.set(qn("w:val"), "18")
    run_properties.append(size)

    run.append(run_properties)
    text_node = OxmlElement("w:t")
    text_node.text = text
    run.append(text_node)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_entry(document, title, files):
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(8)
    paragraph.paragraph_format.space_after = Pt(3)
    run = paragraph.add_run(title)
    run.font.name = "Aptos"
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string(NAVY)
    for label, value in files:
        add_file_line(document, label, value)


def main():
    document = Document()
    section = document.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width = Inches(11)
    section.page_height = Inches(8.5)
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)

    styles = document.styles
    styles["Normal"].font.name = "Aptos"
    styles["Normal"].font.size = Pt(10.5)

    add_intro(document)

    add_heading(document, "Screenshots And Reports")
    add_entry(document, "Homepage", [("Screenshot", "homepage.png"), ("Analysis", "homepage.md"), ("DOCX", "homepage_modern.docx")])
    add_entry(document, "Signup Page", [("Screenshot", "signuppages.png"), ("Analysis", "LingoPacks_signuppage_analysis.md"), ("DOCX", "LingoPacks_signuppage_analysis.docx")])
    add_entry(document, "Packs Page", [("Screenshot", "packspage.png"), ("Analysis", "LingoPacks_packspage_analysis.md"), ("DOCX", "LingoPacks_packspage_analysis.docx")])
    add_entry(document, "Dashboard Page", [("Screenshot", "dashboardpage.png"), ("Analysis", "dashboardpage.png analysis.md"), ("DOCX", "dashboardpage_png_analysis.docx")])
    add_entry(document, "Pack Test / Course / Document / Exam Page", [("Screenshot", "packtestcoursdocumentexamen.png"), ("Analysis", "packtestcoursdocumentexamen.png analysis.md"), ("DOCX", "packtestcoursdocumentexamen_png_analysis.docx")])

    add_heading(document, "Generated Render Folders")
    add_entry(document, "Homepage", [("Standard", "_render_homepage"), ("Modern", "_render_homepage_modern")])
    add_entry(document, "Signup Page Analysis", [("Standard", "_render_LingoPacks_signuppage_analysis"), ("Modern", "_render_LingoPacks_signuppage_analysis_modern")])
    add_entry(document, "Packs Page Analysis", [("Standard", "_render_LingoPacks_packspage_analysis"), ("Modern", "_render_LingoPacks_packspage_analysis_modern")])
    add_entry(document, "Dashboard Analysis", [("Standard", "_render_dashboardpage_png_analysis"), ("Modern", "_render_dashboardpage_png_analysis_modern")])
    add_entry(document, "Pack Detail Analysis", [("Standard", "_render_packtestcoursdocumentexamen_png_analysis"), ("Modern", "_render_packtestcoursdocumentexamen_png_analysis_modern")])

    add_heading(document, "Supporting Files")
    add_bullets(
        document,
        [
            "favicon.svg: LingoPacks favicon asset.",
            "make_lingopacks_docx.py: script used to generate DOCX reports and render assets.",
            "_docx_assets: shared assets used by DOCX generation.",
            "docx files: additional exported DOCX files.",
        ],
    )

    add_heading(document, "Notes")
    add_bullets(
        document,
        [
            "Markdown analysis files are the editable source reports.",
            "DOCX files are generated report outputs.",
            "_render_* folders contain page preview images generated from DOCX reports.",
            "Screenshot-based analyses should stay separate so each report remains tied to one selected image only.",
        ],
    )

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("Generated from README.md")
    run.font.name = "Aptos"
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string(MUTED)

    document.save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
