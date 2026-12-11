#!/usr/bin/env python3
"""Build the two Buddy manual PDFs (ES + EN) from the Markdown drafts,
embedding the generated diagrams. Output goes to ~/workspace/your_files/."""
import pathlib
import re
import sys

import markdown
from weasyprint import HTML

BASE = pathlib.Path.home() / "workspace" / "buddy-manual"
OUT = pathlib.Path.home() / "workspace" / "your_files"
OUT.mkdir(parents=True, exist_ok=True)

DIAGRAMS = {
    "es": [
        ("arquitectura", "diagrams/es/arquitectura.png",
         "Figura 1. Arquitectura general del sistema"),
        ("instalación", "diagrams/es/instalacion.png",
         "Figura 2. Métodos de instalación"),
        ("decisión", "diagrams/es/decision-chat-gratis.png",
         "Figura 3. Cómo elegir la ruta de chat gratis"),
        ("conexión", "diagrams/es/conexion-pc.png",
         "Figura 4. Conexión entre el teléfono y la computadora"),
    ],
    "en": [
        ("architecture", "diagrams/en/architecture.png",
         "Figure 1. System architecture overview"),
        ("installation", "diagrams/en/installation.png",
         "Figure 2. Installation methods"),
        ("decision", "diagrams/en/free-chat-decision.png",
         "Figure 3. How to choose the free-chat route"),
        ("connection", "diagrams/en/pc-connection.png",
         "Figure 4. Phone-to-computer connection"),
    ],
}

CSS_TEMPLATE = """
@page {{
  size: A4;
  margin: 2cm 2cm 2.4cm 2cm;
  @bottom-left {{ content: "{footer_left}"; font-size: 8pt; color: #7a8694; }}
  @bottom-right {{ content: "{footer_right}"; font-size: 8pt; color: #7a8694; }}
}}
* {{ box-sizing: border-box; }}
body {{ font-family: "DejaVu Sans", sans-serif; font-size: 10.5pt; line-height: 1.55;
       color: #1c2733; }}
h1 {{ font-size: 26pt; line-height: 1.2; color: #122a44; margin: 0 0 6pt 0; }}
h2 {{ font-size: 16pt; color: #122a44; border-bottom: 2px solid #122a44;
     padding-bottom: 4pt; margin: 18pt 0 8pt 0; page-break-before: always;
     page-break-after: avoid; }}
h2:first-of-type {{ page-break-before: auto; }}
h3 {{ font-size: 12.5pt; color: #1d4e74; margin: 14pt 0 6pt 0; page-break-after: avoid; }}
h4 {{ font-size: 11pt; color: #1d4e74; page-break-after: avoid; }}
p {{ margin: 0 0 7pt 0; }}
a {{ color: #0b6fa4; text-decoration: none; }}
ul, ol {{ margin: 0 0 8pt 0; padding-left: 18pt; }}
li {{ margin-bottom: 3pt; }}
table {{ width: 100%; border-collapse: collapse; margin: 8pt 0 12pt 0;
         font-size: 9.5pt; page-break-inside: avoid; }}
th {{ background: #122a44; color: #ffffff; text-align: left; padding: 6pt 8pt; }}
td {{ border: 1px solid #d5dde4; padding: 5pt 8pt; vertical-align: top; }}
tr:nth-child(even) td {{ background: #f4f7f9; }}
code {{ font-family: "DejaVu Sans Mono", monospace; font-size: 9pt;
        background: #eef1f4; padding: 1pt 3pt; border-radius: 3px; }}
pre {{ background: #122a44; color: #e8f0f7; padding: 10pt 12pt; border-radius: 6px;
      font-size: 9pt; line-height: 1.45; white-space: pre-wrap; word-wrap: break-word;
      page-break-inside: avoid; }}
pre code {{ background: transparent; color: inherit; padding: 0; }}
blockquote {{ border-left: 4px solid #0b6fa4; background: #f0f7fb; margin: 10pt 0;
             padding: 8pt 12pt; page-break-inside: avoid; }}
blockquote p {{ margin-bottom: 4pt; }}
hr {{ border: none; border-top: 1px solid #d5dde4; margin: 14pt 0; }}
figure {{ text-align: center; margin: 14pt 0; page-break-inside: avoid; }}
figure img {{ max-width: 100%; max-height: 23cm; }}
figcaption {{ font-size: 9pt; font-style: italic; color: #5a6b7a; margin-top: 5pt; }}
strong {{ color: #122a44; }}
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><style>{css}</style></head>
<body>{body}</body></html>"""


def replace_diagrams(text, lang):
    """Replace each [DIAGRAM: ...] line with a <figure> using the matching PNG."""
    mapping = DIAGRAMS[lang]
    used = set()

    def repl(match):
        desc = match.group(0).lower()
        for key, path, caption in mapping:
            if key in desc and key not in used:
                used.add(key)
                return (
                    f'<figure><img src="{path}" alt="{caption}">'
                    f"<figcaption>{caption}</figcaption></figure>"
                )
        return match.group(0)

    new_text, n = re.subn(r"\[DIAGRAM:[^\]]*\]", repl, text, flags=re.S)
    missing = [key for key, _, _ in mapping if key not in used]
    return new_text, n, missing


def build(lang, md_name, pdf_name, footer_left, footer_right):
    md_path = BASE / md_name
    text = md_path.read_text(encoding="utf-8")
    text, n, missing = replace_diagrams(text, lang)
    if missing:
        print(f"[{lang}] WARNING: diagrams not matched: {missing}", file=sys.stderr)
    print(f"[{lang}] replaced {n} diagram placeholders")
    html_body = markdown.markdown(
        text, extensions=["tables", "fenced_code", "sane_lists", "toc"]
    )
    css = CSS_TEMPLATE.format(footer_left=footer_left, footer_right=footer_right)
    html = HTML_TEMPLATE.format(lang=lang, css=css, body=html_body)
    pdf_path = OUT / pdf_name
    HTML(string=html, base_url=str(BASE)).write_pdf(str(pdf_path))
    print(f"[{lang}] wrote {pdf_path} ({pdf_path.stat().st_size/1024:.0f} KB)")
    return pdf_path


if __name__ == "__main__":
    build("es", "manual-buddy-es.md", "manual-buddy-chat-gratis-es.pdf",
          "Buddy — Manual completo de instalación y chat gratis",
          '"Página " counter(page) " de " counter(pages)')
    build("en", "manual-buddy-en.md", "manual-buddy-chat-gratis-en.pdf",
          "Buddy — Complete Manual for Installation and Free Chat",
          '"Page " counter(page) " of " counter(pages)')
