#!/usr/bin/env python3
"""
Build the Futures First Interview Handbook PDF from handbook.html.

Usage:
    pip install weasyprint
    python3 build_pdf.py

Notes:
- handbook.html references the bundled DejaVu Sans fonts (in ./fonts) via @font-face
  using an absolute path. If you move this repo, update the @font-face url() paths at
  the top of handbook.html to match the new location, or install DejaVu Sans system-wide.
- The generated PDF embeds all fonts, so the PDF itself is fully portable.
"""
from weasyprint import HTML

SRC = "handbook.html"
OUT = "Futures_First_Interview_Handbook_Rahul_Chaudhary.pdf"

if __name__ == "__main__":
    doc = HTML(SRC).render()
    print(f"Rendered {len(doc.pages)} pages")
    doc.write_pdf(OUT)
    print(f"Wrote {OUT}")
