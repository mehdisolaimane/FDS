# LingoPacks UI Analysis Index

This folder contains screenshots, Markdown analyses, generated DOCX reports, and rendered preview images for the LingoPacks UI.

## Screenshots

| Page | Screenshot | Analysis | DOCX |
| --- | --- | --- | --- |
| Homepage | `homepage.png` | `homepage.md` | `homepage_modern.docx` |
| Signup page | `signuppages.png` | `LingoPacks_signuppage_analysis.md` | `LingoPacks_signuppage_analysis.docx` |
| Packs page | `packspage.png` | `LingoPacks_packspage_analysis.md` | `LingoPacks_packspage_analysis.docx` |
| Dashboard page | `dashboardpage.png` | `dashboardpage.png analysis.md` | `dashboardpage_png_analysis.docx` |
| Pack test / course / document / exam page | `packtestcoursdocumentexamen.png` | `packtestcoursdocumentexamen.png analysis.md` | `packtestcoursdocumentexamen_png_analysis.docx` |

## Generated Render Folders

| Source | Standard render | Modern render |
| --- | --- | --- |
| Homepage | `_render_homepage` | `_render_homepage_modern` |
| Signup page analysis | `_render_LingoPacks_signuppage_analysis` | `_render_LingoPacks_signuppage_analysis_modern` |
| Packs page analysis | `_render_LingoPacks_packspage_analysis` | `_render_LingoPacks_packspage_analysis_modern` |
| Dashboard analysis | `_render_dashboardpage_png_analysis` | `_render_dashboardpage_png_analysis_modern` |
| Pack detail analysis | `_render_packtestcoursdocumentexamen_png_analysis` | `_render_packtestcoursdocumentexamen_png_analysis_modern` |

## Supporting Files

- `favicon.svg`: LingoPacks favicon asset.
- `make_lingopacks_docx.py`: script used to generate DOCX reports and render assets.
- `_docx_assets`: shared assets used by DOCX generation.
- `docx files`: additional exported DOCX files.

## Notes

- Markdown analysis files are the editable source reports.
- DOCX files are generated report outputs.
- `_render_*` folders contain page preview images generated from DOCX reports.
- Screenshot-based analyses should stay separate so each report remains tied to one selected image only.
