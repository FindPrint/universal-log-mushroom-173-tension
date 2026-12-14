#!/usr/bin/env python3
"""PDF du rapport complet bras 2 — même voie que build_rapport.py (reportlab).
Usage: ~/workspace/heart-attack/venv_pdf/bin/python build_rapport_complet.py
Lit RAPPORT_COMPLET.md, écrit Champignons_173_especes_Rapport_complet.pdf.
Ne touche ni RAPPORT.md, ni les résultats, ni les moteurs.
"""
import re
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (HRFlowable, Image, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

BASE = Path(__file__).parent
styles = getSampleStyleSheet()
body = ParagraphStyle("body", parent=styles["BodyText"], fontSize=10.5, leading=15, spaceAfter=7)
h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontSize=17, leading=21, spaceAfter=10)
h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontSize=13.5, leading=17, spaceBefore=14, spaceAfter=7)
h3 = ParagraphStyle("h3", parent=styles["Heading3"], fontSize=11.5, leading=15, spaceBefore=11, spaceAfter=5)
cell = ParagraphStyle("cell", parent=styles["BodyText"], fontSize=8.8, leading=11.5)
cell_small = ParagraphStyle("cell_small", parent=cell, fontSize=7.6, leading=9.8)
code = ParagraphStyle("code", parent=styles["Code"], fontSize=7.8, leading=10.5, leftIndent=10, spaceAfter=8)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold")
quote = ParagraphStyle("quote", parent=body, leftIndent=14, textColor=colors.HexColor("#333333"),
                       borderPadding=(4, 4, 4), spaceBefore=4, spaceAfter=9)

def inline(txt):
    txt = txt.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    txt = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", txt)
    txt = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<i>\1</i>", txt)
    txt = re.sub(r"`([^`]+)`", r"<font face='Courier' size='8.5'>\1</font>", txt)
    return txt

def build():
    md = (BASE / "RAPPORT_COMPLET.md").read_text(encoding="utf-8")
    story = []
    lines = md.split("\n")
    i = 0
    para = []
    def flush():
        if para:
            story.append(Paragraph(inline(" ".join(para)), body))
            para.clear()
    while i < len(lines):
        line = lines[i].rstrip()
        s = line.strip()
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i+1].strip()):
            flush()
            rows = []
            header = [c.strip() for c in s.strip("|").split("|")]
            cs = cell_small if len(header) >= 5 else cell
            rows.append([Paragraph(inline(c), cellh) for c in header])
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append([Paragraph(inline(c), cs) for c in cells])
                i += 1
            ncol = len(header)
            width = 170 * mm
            if ncol == 2:
                widths = [width * 0.32, width * 0.68]
            elif ncol == 3:
                widths = [width * 0.24, width * 0.44, width * 0.32]
            elif ncol == 5:
                widths = [width * 0.20, width * 0.17, width * 0.20, width * 0.18, width * 0.25]
            else:
                widths = [width / ncol] * ncol
            t = Table(rows, colWidths=widths, repeatRows=1)
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef4")),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9db3c7")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ]))
            story.append(t); story.append(Spacer(1, 8))
            continue
        if s.startswith("```"):
            flush(); i += 1; buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i].rstrip()); i += 1
            i += 1
            for bl in buf:
                story.append(Paragraph(inline(bl) if bl.strip() else "&nbsp;", code))
            story.append(Spacer(1, 6)); continue
        m = re.match(r"^!\[(.*?)\]\((.*?)\)$", s)
        if m:
            flush()
            p = BASE / m.group(2)
            if p.exists():
                from PIL import Image as PILImage
                w, h = PILImage.open(p).size
                story.append(Image(str(p), width=460, height=460 * h / w))
                story.append(Spacer(1, 4))
            i += 1; continue
        if s == "---":
            flush(); story.append(HRFlowable(width="100%", color=colors.HexColor("#9db3c7"))); story.append(Spacer(1, 6)); i += 1; continue
        if s.startswith("# "):
            flush(); story.append(Paragraph(inline(s[2:]), h1)); i += 1; continue
        if s.startswith("## "):
            flush(); story.append(Paragraph(inline(s[3:]), h2)); i += 1; continue
        if s.startswith("### "):
            flush(); story.append(Paragraph(inline(s[4:]), h3)); i += 1; continue
        if s.startswith("> "):
            flush(); story.append(Paragraph(inline(s[2:]), quote)); i += 1; continue
        if re.match(r"^[-*] ", s) or re.match(r"^\d+\. ", s):
            flush()
            items = []
            while i < len(lines) and (re.match(r"^\s*[-*] ", lines[i]) or re.match(r"^\s*\d+\. ", lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                ls = lines[i].strip()
                if re.match(r"^[-*] ", ls):
                    items.append("• " + ls[2:])
                elif re.match(r"^\d+\. ", ls):
                    items.append(ls)
                elif items:
                    items[-1] += " " + ls
                i += 1
            for it in items:
                story.append(Paragraph(inline(it), ParagraphStyle("li", parent=body, leftIndent=14, spaceAfter=4)))
            continue
        if not s:
            flush(); i += 1; continue
        para.append(s); i += 1
    flush()
    out = BASE / "Champignons_173_especes_Rapport_complet.pdf"
    SimpleDocTemplate(str(out), pagesize=A4,
                      title="Champignons bras 2 — 173 espèces — rapport complet — 8 déc. 2026",
                      author="TagPrint").build(story)
    print("PDF", out, out.stat().st_size)

if __name__ == "__main__":
    build()
