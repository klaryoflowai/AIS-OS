#!/usr/bin/env python3
"""Desenează sitemapul V1 într-un singur SVG: prototype/review/sitemap.svg."""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "prototype" / "review" / "sitemap.svg"
W, H = 1680, 1060
G, F, MINT, TINT, INK, SL = "#1e7652", "#173b31", "#d1e1d9", "#eff4f0", "#202724", "#5d6863"
parts = []


def rect(x, y, w, h, fill="#fff", stroke=MINT, dash=False, r=10, sw=1.5):
    d = ' stroke-dasharray="7 6"' if dash else ""
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def text(x, y, s, size=15, color=INK, weight=400, anchor="start"):
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')


def line(x1, y1, x2, y2, color=MINT, sw=2, dash=False, arrow=False):
    d = ' stroke-dasharray="6 5"' if dash else ""
    m = ' marker-end="url(#ar)"' if arrow else ""
    parts.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" stroke-width="{sw}" fill="none"{d}{m}/>')


def curve(x1, y1, x2, y2, cy, color=G):
    parts.append(f'<path d="M{x1},{y1} C{x1},{cy} {x2},{cy} {x2},{y2}" stroke="{color}" stroke-width="2" fill="none" stroke-dasharray="5 5" marker-end="url(#ar)"/>')


# titlu
text(40, 52, "Vangardia · sitemap V1 (propunere pentru aprobare)", 26, F, 600)
text(40, 80, "Fiecare pagină are URL propriu. Slug RO / slug EN pregătit. Liniile punctate verzi: CTA-uri care deschid Contact cu intenția preselectată.", 15, SL)

# Acasă
ax, ay, aw, ah = 690, 110, 300, 92
rect(ax, ay, aw, ah, F, F)
text(ax + aw / 2, ay + 36, "Acasă", 22, "#fff", 600, "middle")
text(ax + aw / 2, ay + 62, "/  ·  /en/", 14, MINT, 400, "middle")
text(ax + aw / 2, ay + 82, "hero · bento 4 domenii · parcurs · 2 intrări", 12.5, "#cfe0d5", 400, "middle")

cols = [
    ("Ce facem", "/ce-facem/  ·  /en/what-we-do/", ["Parcurs în 4 etape", "  ce primești + ce decizi", "Proiect fără apel deschis", "Experți, cercetare, transfer", "Exemplu ilustrativ: livadă", "Cum începem (3 pași)"]),
    ("Domenii", "/domenii/  ·  /en/sectors/", ["Sectoare: horticultură, zootehnie,", "  procesare, energie", "Pierderi după recoltare", "Capacitate de procesare", "Costul apei și energiei", "Valorificarea subproduselor"]),
    ("Certificare", "/certificare/  ·  /en/certification/", ["„Mă certific prima dată”", "„Am deja un certificat”", "Traseu: cerință → evaluare →", "  plan → audit independent", "Cine face ce · Standarde", "Întrebări · Ce nu promitem"]),
    ("Despre", "/despre/  ·  /en/about/", ["Rolul Vangardia", "Cine face ce (roluri)", "Forme de colaborare", "Echipa (wireframe)", "Parteneri (doar cu acord)", "Unde lucrăm · date firmă"]),
    ("Contact", "/contact/  ·  /en/contact/", ["Intenție preselectată:", "  proiect · certificare ·", "  colaborare · altceva", "Nume · firmă · canal · mesaj", "+ detalii certificare (opț.)", "Stări: validare · eroare · confirmare"]),
]
cw, ch, gap, top = 300, 268, 30, 270
x0 = (W - (5 * cw + 4 * gap)) / 2
centers = []
for i, (name, slug, items) in enumerate(cols):
    x = x0 + i * (cw + gap)
    cx = x + cw / 2
    centers.append(cx)
    line(ax + aw / 2, ay + ah, cx, top, MINT, 2)
    is_cert = name == "Certificare"
    rect(x, top, cw, ch, "#fff", G if is_cert else MINT, sw=2.5 if is_cert else 1.5)
    rect(x, top, cw, 62, G if name != "Contact" else F, G if name != "Contact" else F)
    parts.append(f'<rect x="{x}" y="{top + 50}" width="{cw}" height="12" fill="{G if name != "Contact" else F}"/>')
    text(x + 18, top + 30, name, 20, "#fff", 600)
    text(x + 18, top + 50, slug, 12.5, MINT)
    for j, it in enumerate(items):
        cont = it.startswith("  ")
        text(x + (36 if cont else 18), top + 92 + j * 27, it.strip() if cont else "•  " + it, 14.5, INK)
    if name in ("Domenii", "Despre"):
        text(x + cw - 14, top + ch - 14, "nivel wireframe", 12, "#8a6a00", 600, "end")

# CTA-uri către Contact
contact_cx = centers[4]
cy = top + ch + 40
for i in range(4):
    curve(centers[i] + 40, top + ch, contact_cx - 60 + i * 30, top + ch + 4, cy + 30 + i * 12)
text(centers[0], top + ch + 98, "„Discută un proiect” → Contact?intentie=proiect&din=…", 13.5, G, 600)
text(centers[2] - 40, top + ch + 118, "„Cere o evaluare pentru certificare” → Contact?intentie=certificare&situatie=prima|existent", 13.5, G, 600)
# header CTA
text(ax + aw + 20, ay + 30, "Header pe toate paginile: meniu + CTA „Discută un proiect”", 13.5, G, 600)

# legături între pagini
text(x0, top + ch + 160, "Legături între pagini", 17, F, 600)
links = [
    "Acasă bento → Domenii#problemă   ·   Domenii problemă → Ce facem#etapa-N   ·   Domenii procesare → Certificare",
    "Acasă card „Cumpărătorul îți cere un standard?” → Certificare   ·   Ce facem exemplu livadă → Contact (subiect=postrecoltare)",
]
for k, l in enumerate(links):
    text(x0, top + ch + 188 + k * 24, l, 14.5, INK)

# ulterior
uy = 800
text(x0, uy - 14, "Intră în meniu când există material aprobat (nu în V1)", 17, F, 600)
later = [("Proiecte", "/proiecte/ · studii de caz, separat de servicii"), ("Perspective", "/perspective/ · analize cu autor și surse"),
         ("Parteneriate", "pagină proprie când are conținut real"), ("Versiunea EN", "/en/… după aprobarea textelor RO")]
lw = (5 * cw + 4 * gap - 3 * 20) / 4
for i, (n, d) in enumerate(later):
    x = x0 + i * (lw + 20)
    rect(x, uy, lw, 74, "#fbfcf9", "#9aa7a0", dash=True)
    text(x + 16, uy + 30, n, 17, F, 600)
    text(x + 16, uy + 54, d, 13.5, SL)

# footer
fy = 920
rect(x0, fy, 5 * cw + 4 * gap, 56, TINT, MINT)
text(x0 + 18, fy + 34, "Footer (toate paginile):  Politica de confidențialitate  ·  Termeni și condiții  ·  Setări cookie-uri  ·  date de contact  ·  pagina 404", 15, F, 500)
text(x0, fy + 100, "Note interne (galben, doar în prototip): IFS Broker, BRCGS Packaging Materials, GLOBALG.A.P. · fotografii de înlocuit · termene de răspuns de confirmat.", 13.5, SL)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter Tight, Inter, system-ui, sans-serif">
<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker></defs>
<rect width="{W}" height="{H}" fill="#fbfcf9"/>
{chr(10).join(parts)}
</svg>'''
OUT.write_text(svg, encoding="utf-8")
print("scris", OUT)
