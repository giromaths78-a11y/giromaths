"""Retouches de la rubrique CPGE appliquées par-dessus prepa (le source prepa.py a été perdu le 2026-12-01 ; seul prepa.pyc reste, voir la mémoire du projet).
Importer ce module AVANT prepa.build / convert : il est idempotent."""
import re, prepa

ABR = ("Prop", "Cor", "Th", "Déf", "Ex", "cf", "resp", "Lem", "Rem", "Méth", "env", "p", "n", "ie", "ssi")

def aere_preuves(h):
    """Dans chaque preuve (details.pf) : une phrase par paragraphe (hors formules) pour sauter des lignes entre les étapes."""
    def un(m):
        mats = []
        txt = re.sub(r'\$\$.*?\$\$|\$[^$]*\$', lambda k: mats.append(k.group(0)) or f"\x00{len(mats)-1}\x00", m.group(2), flags=re.S)
        txt = re.sub(r'(\b\w+)\. (?=[A-ZÉÈÀÂÎÔÇ(])', lambda k: k.group(0) if k.group(1) in ABR else k.group(1) + ".</p><p>", txt)
        txt = re.sub(r'\x00(\d+)\x00', lambda k: mats[int(k.group(1))], txt)
        return m.group(1) + "<p>" + txt + "</p>"
    return re.sub(r'(<details class="pf"><summary>.*?</summary>)(.*?)(?=</details>)', un, h, flags=re.S)

if not getattr(prepa, "_patched", False):
    prepa._patched = True
    for m in prepa.CHAPS: m.HTML = aere_preuves(m.HTML)
    prepa.CSS += ".pf{font-size:1rem}.pf>p{margin:.8em 0}.pf>summary{margin-bottom:.4em}\n"

# ---- pages de chapitre (prepa-seq-<id>.html) : 5 cartes synthétiques (choix de sg, 2026-12-01) ----
import os
MK_CSS = """<style>.mk-wrap{max-width:760px;margin:0 auto;padding:18px 16px 40px;display:grid;gap:12px}.mk-card{background:#fff;border:2px solid #151831;border-radius:14px;box-shadow:4px 4px 0 #991b1b;padding:12px 14px}
.mk-h{display:flex;gap:12px;align-items:center}.mk-h>div{flex:1;min-width:0}.mk-h h2{margin:0;font-size:1.1rem}.mk-h p{margin:2px 0 0;color:#62677f;font-size:.88rem}.mk-ico{font-size:1.6rem}
.mk-btn{background:#991b1b;color:#fff;text-decoration:none;font-weight:700;border-radius:10px;padding:8px 14px;white-space:nowrap}.mk-btn.alt{background:#fff;color:#991b1b;border:2px solid #991b1b}
.mk-card details{margin-top:8px}.mk-card summary{cursor:pointer;font-weight:700;color:#991b1b;padding:8px 0}.mk-card ul{margin:4px 0 0;padding-left:18px;font-size:.92rem}.mk-card li{margin:5px 0}.mk-ok{color:#15803d}
@media(max-width:560px){.mk-h{flex-wrap:wrap}.mk-btn{width:100%;text-align:center;box-sizing:border-box}}</style>"""
KATEX = ('<link rel="stylesheet" href="ressources/cpge/katex/katex.min.css"><script src="ressources/cpge/katex/katex.min.js"></script><script src="ressources/cpge/katex/auto-render.min.js"></script>'
         '<script>window.addEventListener("load",function(){renderMathInElement(document.body,{delimiters:[{left:"$$",right:"$$",display:true},{left:"$",right:"$",display:false}]})})</script>')

def _lt(h):  # '<' dans une formule ne doit pas ouvrir une balise
    return re.sub(r'\$\$.*?\$\$|\$[^$]*\$', lambda m: m.group(0).replace('<', '\\lt '), h, flags=re.S)

def _pdf_pages(OUT, i):
    try: return max(int(x) for x in re.findall(rb'/Count (\d+)', open(f"{OUT}ressources/cpge/pdf/cours-{i}.pdf", 'rb').read()))
    except Exception: return None

def _cartes(m, OUT):
    H, cp = m.HTML, f"prepa-cours-{m.ID}.html"
    anc = lambda mot: next((a for a, t in m.PLAN if mot in t), "")
    cours = [(a, t) for a, t in m.PLAN if not any(k in t for k in ("Méthodes", "Exercices", "Pièges", "savoir"))]
    meths = re.findall(r'<div class="meth"><b>(Méthode[^<]*)</b>', H)
    i = H.find(f'id="{anc("Pièges")}"')
    pie = re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>', H[i:], re.S)
    ul = lambda xs: "<ul>" + "".join(xs) + "</ul>"
    card = lambda ico, t, d, cta, inner="": f'<section class="mk-card"><div class="mk-h"><span class="mk-ico" aria-hidden="true">{ico}</span><div><h2>{t}</h2><p>{d}</p></div>{cta}</div>{inner}</section>'
    btn = lambda h, t, alt="": f'<a class="mk-btn {alt}" href="{h}">{t}</a>'
    pg = _pdf_pages(OUT, m.ID)
    cartes = [
        card("📘", "Cours en ligne", f"{len(cours)} parties, preuves repliables", btn(cp, "Ouvrir"),
             "<details><summary>Plan du cours</summary>" + ul(f'<li><a href="{cp}#{a}">{t}</a></li>' for a, t in cours) + "</details>"),
        card("📄", "Cours PDF", "Version LaTeX" + (f", {pg} pages" if pg else "") + ", imprimable", btn(f"ressources/cpge/pdf/cours-{m.ID}.pdf", "Télécharger", "alt")),
        card("🧭", "Méthodes", f"{len(meths)} méthodes types avec exemple chiffré", btn(f"{cp}#{anc('Méthodes')}", "Voir"),
             "<details><summary>Liste des méthodes</summary>" + ul(f"<li>{x}</li>" for x in meths) + "</details>"),
        card("✏️", "Exercices", "Exercices corrigés et série ★★★ grandes prépas", btn(f"{cp}#{anc('Exercices')}", "Voir")),
        card("⚠", "Pièges", "Ce qu'il faut éviter, et la bonne réponse", btn(f"{cp}#{anc('Pièges')}", "Voir"),
             "<details open><summary>À éviter</summary>" + ul(f'<li>{a}<br><span class="mk-ok">✓ {b}</span></li>' for a, b in pie[:3]) + "</details>"),
    ]
    return _lt("".join(cartes))

def chapitres(OUT):
    for m in prepa.CHAPS:
        p = f"{OUT}prepa-seq-{m.ID}.html"; s = open(p, encoding="utf8").read()
        a = s.index('<div class="wrap seq-page">'); b = s.index('<p class="back">'); e = s.index("</div>", b) + 6
        s = s[:a] + MK_CSS + '<div class="mk-wrap">' + _cartes(m, OUT) + '<p class="back"><a href="prepa-cpge.html">← Tous les chapitres de CPGE</a></p></div>' + KATEX + s[e:]
        open(p, "w", encoding="utf8").write(s)

if not getattr(prepa, "_patched_build", False):
    prepa._patched_build = True
    _b = prepa.build
    def build(page, OUT):
        _b(page, OUT); chapitres(OUT)
    prepa.build = build
