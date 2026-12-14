#!/usr/bin/env python3
"""Figures + PDF + manifest + zip complet — bras 2 champignons 173 espèces (8 déc. 2026).
Usage: python3 build_rapport.py figures | ~/workspace/heart-attack/venv_pdf/bin/python build_rapport.py pdf
       python3 build_rapport.py zip
"""
import hashlib, json, sys, zipfile
from pathlib import Path
BASE = Path(__file__).parent

def figures():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    a = json.loads((BASE/"analyse_resultats.json").read_text())
    FIG = BASE/"figures"; FIG.mkdir(exist_ok=True)
    # Fig1 ablation / ajout par loupe et moteur + repères bras1 / 6 déc
    labels = ["M1 retrait\nclass", "M1 retrait\nfamily", "M1 ADD_ALL\nclass", "M1 ADD_ALL\nfamily",
              "Champion bloc\nclass", "Champion bloc\nfamily", "Champion ADD_ALL\nclass", "Champion ADD_ALL\nfamily"]
    vals = [a["moteur1"]["par_loupe"]["class"]["ablation"]["taux"]*100,
            a["moteur1"]["par_loupe"]["family"]["ablation"]["taux"]*100,
            a["moteur1"]["par_loupe"]["class"]["add"]["ADD_ALL"]["taux"]*100,
            a["moteur1"]["par_loupe"]["family"]["add"]["ADD_ALL"]["taux"]*100,
            a["champion"]["par_loupe"]["class"]["ablation"]["taux"]*100,
            a["champion"]["par_loupe"]["family"]["ablation"]["taux"]*100,
            a["champion"]["par_loupe"]["class"]["add"]["ADD_ALL"]["taux"]*100,
            a["champion"]["par_loupe"]["family"]["add"]["ADD_ALL"]["taux"]*100]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.bar(labels, vals, color=["#3a6ea5"]*4 + ["#c96a3a"]*4)
    for i, v in enumerate(vals): ax.text(i, v+0.4, f"{v:.1f} %", ha="center", fontsize=9)
    ax.axhline(10.2, color="#c0392b", ls="--", lw=1.2, label="bras 1 ablation moteur 1 (10,2 %)")
    ax.axhline(16.2, color="gray", ls=":", lw=1, label="bras 1 ajout peu communs moteur 1 (16,2 %)")
    ax.set_ylabel("% verdicts changés")
    ax.set_title("Bras 2 (173 espèces) — retrait contre ajout, par loupe class/family")
    ax.legend(fontsize=8); plt.tight_layout()
    plt.savefig(FIG/"fig1_retrait_ajout_par_loupe.png", dpi=150); plt.close()
    # Fig2 pivots bloc champion par loupe (top 10 class)
    piv_c = a["champion"]["par_loupe"]["class"]["pivots"]
    piv_f = a["champion"]["par_loupe"]["family"]["pivots"]
    names = list(piv_c.keys())[:10][::-1]
    y = range(len(names))
    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.barh([i+0.2 for i in y], [piv_c[k]["taux"]*100 for k in names], height=0.4, color="#3a6ea5", label="loupe class")
    ax.barh([i-0.2 for i in y], [piv_f[k]["taux"]*100 for k in names], height=0.4, color="#c96a3a", label="loupe family")
    ax.set_yticks(list(y)); ax.set_yticklabels(names)
    ax.set_xlabel("% verdicts champion changés (retrait du bloc-trait)")
    ax.set_title("Pivots bloc-trait champion — top 10 sous class, lus sous les deux loupes")
    ax.legend(fontsize=8); plt.tight_layout()
    plt.savefig(FIG/"fig2_pivots_bloc_champion.png", dpi=150); plt.close()
    # Fig3 p katz27 vs agents28
    import csv
    rows = [r for r in csv.DictReader(open(BASE/"results/champion_signatures.csv")) if r["p_maxT_agents28"] != ""]
    other = [r for r in rows if r["driver_agents28"] != "Katz"]
    katz = [r for r in rows if r["driver_agents28"] == "Katz"]
    fig, ax = plt.subplots(figsize=(5.6, 5.2))
    ax.scatter([float(r["p_maxT_agents28"]) for r in other], [float(r["p_maxT_katz27"]) for r in other],
               s=10, alpha=0.45, label="autre pilote")
    ax.scatter([float(r["p_maxT_agents28"]) for r in katz], [float(r["p_maxT_katz27"]) for r in katz],
               s=26, color="#c0392b", alpha=0.85, label=f"Katz pilote agents28 (n={len(katz)})")
    ax.plot([0, 1], [0, 1], "k--", lw=0.8); ax.axhline(0.03, color="gray", lw=0.7); ax.axvline(0.03, color="gray", lw=0.7)
    ax.set_xlabel("p MaxT agents28 (témoin)"); ax.set_ylabel("p MaxT katz27 (champion, primaire)")
    ax.set_title(f"Champion contre témoin, {len(rows)} signatures valides (2 loupes)")
    ax.legend(fontsize=8); plt.tight_layout()
    plt.savefig(FIG/"fig3_katz27_vs_agents28.png", dpi=150); plt.close()
    print("figures OK")

def pdf():
    import re
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer
    styles = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=styles["BodyText"], fontSize=10.5, leading=15, spaceAfter=7)
    h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontSize=17, leading=21)
    h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontSize=13, leading=16, spaceBefore=12)
    rapport = (BASE/"RAPPORT.md").read_text(encoding="utf-8")
    story = []
    figs = {"## Moteur 1": [("figures/fig1_retrait_ajout_par_loupe.png", 245)],
            "## Moteur 2": [("figures/fig2_pivots_bloc_champion.png", 275),
                            ("figures/fig3_katz27_vs_agents28.png", 420)]}
    for block in rapport.split("\n\n"):
        block = block.strip()
        if not block: continue
        txt = block.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        txt = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", txt)
        txt = re.sub(r"`([^`]+)`", r"<font face='Courier' size='9'>\1</font>", txt)
        txt = txt.replace("\n", " ")
        if block.startswith("# "): story.append(Paragraph(txt[2:], h1))
        elif block.startswith("## "):
            story.append(Paragraph(txt[3:], h2))
            for k, fl in figs.items():
                if block.startswith(k):
                    for f, h in fl:
                        if (BASE/f).exists():
                            story.append(Image(str(BASE/f), width=460, height=h)); story.append(Spacer(1, 8))
        elif block.startswith("- "):
            for item in block.split("\n- "):
                story.append(Paragraph("• " + item.lstrip("- ").replace("\n", " "), body))
        else: story.append(Paragraph(txt, body))
    out = BASE/"Champignons_173_especes_Rapport.pdf"
    SimpleDocTemplate(str(out), pagesize=A4, title="Champignons bras 2 — 173 espèces × champion katz27 + tension — 8 déc. 2026",
                      author="TagPrint").build(story)
    print("PDF", out, out.stat().st_size)

ZIP_NAME = "champignons_173_especes_resultats.zip"
def deposit_files():
    files = []
    for p in sorted(BASE.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts and p.name not in (ZIP_NAME, "MANIFEST_SHA256.txt"):
            files.append(p)
    return files

def make_zip():
    files = deposit_files()
    manifest = BASE/"MANIFEST_SHA256.txt"
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(BASE)}" for p in files]
    manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out = BASE/ZIP_NAME
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files + [manifest]:
            z.write(p, str(p.relative_to(BASE)))
    print("ZIP", out, out.stat().st_size, "fichiers", len(files)+1)
    for f in [out, BASE/"Champignons_173_especes_Rapport.pdf", BASE/"RAPPORT.md", manifest]:
        print(f.name, hashlib.sha256(f.read_bytes()).hexdigest())

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "figures"
    {"figures": figures, "pdf": pdf, "zip": make_zip}[cmd]()
