# Rubrique CPGE : calcul mental, quiz, khôlles, 15 cours et pages de chapitre.
# Source reconstruit le 2026-12-01 depuis le bytecode (le fichier d'origine avait été écrasé par erreur).
import json, os, re, html as _h
import importlib
import prepa_niveaux as N
import prepa_cours as C
import prepa_banque as B
import prepa_banque2, prepa_banque3
import prepa_kholles as KH
import prepa_kholles_b, prepa_kholles_c

CHAPS = [importlib.import_module("prepa_chap_" + n) for n in ("alg", "cplx", "arith", "poly", "fonc", "suites", "lim", "der", "int", "dl", "ed", "den", "ev", "mat", "pro")]
COULEUR, CLAIR, SYMBOLE = "#991b1b", "#fde8e8", "∫"

CSS = """
.vl-tab{width:100%;border-collapse:collapse;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 1px 4px #0002}.vl-tab th,.vl-tab td{padding:12px 14px;text-align:left;border-bottom:1px solid #e2e8f0;vertical-align:middle}.vl-tab th{background:#991b1b;color:#fff}.vl-logo{display:flex;gap:14px;align-items:center}.vl-logo img{border-radius:8px;flex:none;width:150px;height:100px;object-fit:contain}.vl-logo>div{min-width:0}.vl-tab small{opacity:.75}.vl-tab .vl-btn{background:#991b1b;color:#fff;display:inline-block;text-decoration:none;padding:8px 14px;border-radius:10px;white-space:nowrap}.vl-tab .vl-btn2{background:#991b1b}@media(max-width:640px){.vl-tab thead{display:none}.vl-tab,.vl-tab tbody{display:block}.vl-tab tr{display:flex;flex-wrap:wrap;gap:8px;padding:12px;border-bottom:1px solid #e2e8f0}.vl-tab td{padding:0;border:0;flex:1 1 40%}.vl-tab td.vl-logo{flex:1 1 100%;flex-direction:column;align-items:flex-start;gap:10px}.vl-logo img{width:auto;max-width:100%;height:80px}.vl-tab td .vl-btn{display:block;text-align:center}}
.vl-btn{font:inherit;font-weight:700;border:0;cursor:pointer}.vl-tab .vl-btn{box-shadow:0 3px 0 rgba(0,0,0,.25)}
.pc-page{max-width:900px}
.th,.df,.gl,.att,.cex,.exm,.meth,.cr-intro{border-radius:10px;padding:10px 14px;margin:14px 0;line-height:1.6}
.df{background:#fff;border:2px solid #991b1b}.th{background:#fde8e8;border-left:5px solid #991b1b}.gl{background:#fef9c3;border-left:5px solid #b45309}
.att{background:#fff1f2;border-left:5px solid #e11d48}.cex{background:#f1f5f9;border-left:5px solid #475569}.exm{background:#f0fdf4;border-left:5px solid #16a34a}.meth{background:#eff6ff;border-left:5px solid #2563eb}.cr-intro{background:#fff;border:2px dashed #991b1b}
.pf{margin:6px 0 14px 8px;padding:6px 12px;border-left:3px solid #d1d5db;line-height:1.65}.pf>summary{cursor:pointer;font-weight:700;color:#991b1b}
.cr-pieges{width:100%;border-collapse:collapse;background:#fff;margin:8px 0}.cr-pieges th,.cr-pieges td{border:1px solid #e11d48;padding:6px 10px;text-align:left;vertical-align:top}.cr-pieges th{background:#e11d48;color:#fff}.cr-pieges td:first-child{background:#fff1f2}.cr-list li{margin:4px 0}.cr-toc{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.cr-toc a{border:2px solid #991b1b;border-radius:999px;padding:3px 12px;text-decoration:none;color:#991b1b;font-weight:600;font-size:.9rem}
.pc-page h4{color:#991b1b;margin:18px 0 6px}.katex-display{overflow-x:auto;overflow-y:hidden;padding:4px 0}
@media print{.cr-toc,.pc-noprint{display:none}.pf{break-inside:avoid}}
@media(max-width:640px){
.site-header{position:static}
.level-hero{padding:18px 0 20px}.level-hero h1{font-size:1.7rem}.level-hero .lead{font-size:.95rem;line-height:1.45}
.pc-page{font-size:16px}
.th,.df,.gl,.att,.cex,.exm,.meth,.cr-intro{padding:8px 10px;margin:10px -4px;line-height:1.55;overflow-wrap:anywhere}
.pf{margin:6px 0 12px 0;padding:4px 8px}.pf>summary{padding:10px 4px;min-height:24px}
.cr-toc{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;padding-bottom:6px}.cr-toc a{white-space:nowrap;padding:6px 12px;flex:none}
.cr-pieges{display:block;overflow-x:auto;font-size:.92rem}.cr-pieges th,.cr-pieges td{padding:6px 8px;min-width:140px}
.pc-noprint .pc-btn{padding:9px 12px;font-size:.9rem;margin:3px 2px}
.katex-display{overflow-x:auto;-webkit-overflow-scrolling:touch;font-size:.95em}
.pc-page table{display:block;overflow-x:auto;max-width:100%}
.pc-page img,.pc-page svg{max-width:100%;height:auto}
}

.pc-tab{width:100%;border-collapse:collapse;margin:8px 0 26px}
.pc-tab th{text-align:left;font-size:.85rem;color:#62677f;padding:6px 10px;border-bottom:2px solid #e7e5df}
.pc-tab td{padding:12px 10px;border-bottom:1px solid #e7e5df;vertical-align:middle}
.pc-tab td small{display:block;color:#62677f;margin-top:2px}
.pc-btn{display:inline-block;font:700 .98rem var(--font-head,inherit);padding:9px 18px;border-radius:12px;background:#991b1b;color:#fff;text-decoration:none;white-space:nowrap}
.pc-btn.alt{background:#fff;color:#991b1b;border:2px solid #991b1b}
.pc-card{border:2px solid #151831;border-radius:14px;box-shadow:4px 4px 0 #991b1b;background:#fff;padding:14px 18px;margin:16px 0}
.pc-cours{background:#fde8e8;border-left:4px solid #991b1b;border-radius:8px;padding:8px 12px;margin:8px 0}.pc-cours h4{margin:10px 0 4px;color:#991b1b}.pc-cours table{border-collapse:collapse}.pc-cours th,.pc-cours td{border:1px solid #991b1b;padding:2px 8px;text-align:center}@media print{.pc-cours>*{display:block}}
.pc-st{color:#b45309;letter-spacing:1px;font-weight:700}
.pc-th{margin:30px 0 8px;padding-bottom:4px;border-bottom:3px solid #991b1b;color:#991b1b}
.pc-ex{border:2px solid #151831;border-radius:14px;background:#fff;padding:12px 18px 14px;margin:14px 0}
.pc-ex h3{margin:0 0 6px;font-size:1.05rem}.pc-ex h3>span:first-child{display:inline-block;background:#991b1b;color:#fff;border-radius:8px;padding:0 9px;margin-right:8px}
.pc-ex details{margin-top:8px}.pc-ex summary{cursor:pointer;font-weight:700;color:#991b1b}
.pc-ex details>div{background:#fde8e8;border-left:4px solid #991b1b;border-radius:8px;padding:8px 12px;margin-top:6px;line-height:1.55}
.pc-q{border-bottom:1px solid #e7e5df;padding:12px 0}.pc-q .pc-n{font-weight:700;color:#991b1b}
.pc-rep{display:inline-block;background:#dcfce7;color:#14532d;font-weight:700;border-radius:8px;padding:1px 10px}
.pc-sol{background:#fde8e8;border-left:4px solid #991b1b;border-radius:8px;padding:8px 12px;margin-top:6px;line-height:1.55}
.pc-q ol{margin:6px 0 6px 0;padding-left:1.4em}.pc-q li.ok{color:#14532d;font-weight:700}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;margin:0 4px;line-height:1.1;font-size:.85em}.fr>span:first-child{border-bottom:2px solid currentColor;padding:0 4px}
.mat{display:inline-grid;gap:2px 14px;padding:2px 10px;border-left:2px solid currentColor;border-right:2px solid currentColor;border-radius:8px;vertical-align:middle;text-align:center;margin:0 4px;line-height:1.25;font-size:.9em}.mat i{font-style:normal}
.pc-filtre{background:#fff;border:2px solid #151831;border-radius:14px;padding:10px 16px;margin:14px 0}
.pc-filtre p{margin:8px 0 4px}.pc-chips{display:flex;flex-wrap:wrap;gap:6px}
.pc-chip{font:600 .9rem inherit;padding:5px 12px;border-radius:999px;border:2px solid #991b1b;background:#fff;color:#991b1b;cursor:pointer}
.pc-chip.on{background:#991b1b;color:#fff}.pc-cnt{font-weight:700;color:#62677f}
.pc-meta{margin:0 0 6px;color:#62677f;font-size:.88rem}.pc-bd{font-style:normal;font-weight:700;border-radius:999px;padding:1px 9px;margin-left:6px;background:#e7e5df;color:#23263d}.pc-bd.conc{background:#991b1b;color:#fff}
.pc-ex[hidden]{display:none}.pc-bd.an{background:#fde8e8;color:#991b1b}
@media print{.site-header,.site-footer,.level-hero,.pc-noprint{display:none!important}}
.pf{font-size:.8rem}.pf>p{margin:.35em 0}.pf>summary{margin-bottom:.4em}
"""


def _hero(titre, lead, crumb):
    return (f'<style>{CSS}</style><section class="level-hero"><div class="wrap"><p class="crumbs"><a href="index.html">Accueil</a> / {crumb}</p>'
            f'<h1>{titre}</h1><p class="lead">{lead}</p></div><span class="hero-sym" aria-hidden="true">{SYMBOLE}</span></section>')


def _frac(a):
    return f"{a.numerator}" if a.denominator == 1 else f"{a.numerator}/{a.denominator}"


ABR = ("Prop", "Cor", "Th", "Déf", "Ex", "cf", "resp", "Lem", "Rem", "Méth", "env", "p", "n", "ie", "ssi")

def aere_preuves(h):
    """Dans chaque preuve (details.pf) : une phrase par paragraphe (hors formules) pour sauter des lignes entre les étapes."""
    def un(m):
        if '<p>' in m.group(2): return m.group(1) + m.group(2)  # preuve déjà rédigée en paragraphes
        mats = []
        txt = re.sub(r'\$\$.*?\$\$|\$[^$]*\$', lambda k: mats.append(k.group(0)) or f"\x00{len(mats)-1}\x00", m.group(2), flags=re.S)
        txt = re.sub(r'(\b\w+)\. (?=[A-ZÉÈÀÂÎÔÇ(])', lambda k: k.group(0) if k.group(1) in ABR else k.group(1) + ".</p><p>", txt)
        txt = re.sub(r'([.;:]) (?=\((?:i{1,3}|iv|v|vi{1,3}|ix|x|\d{1,2}|[a-e])\) )', r'\1</p><p>', txt)  # une ligne entre (i), (ii), (1), (2)…
        txt = re.sub(r'\x00(\d+)\x00', lambda k: mats[int(k.group(1))], txt)
        return m.group(1) + "<p>" + txt + "</p>"
    return re.sub(r'(<details class="pf"><summary>.*?</summary>)(.*?)(?=</details>)', un, h, flags=re.S)

# ---- pages de chapitre (prepa-seq-<id>.html) : 5 cartes synthétiques (choix de sg, 2026-12-01) ----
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



def build(page, OUT):
    assert all(t[0] in C.COURS for t in B.THEMES)
    err = B.verifier()
    assert not err, f"Banque CPGE : réponses non confirmées {err}"
    nk = KH.verifier(); prepa_kholles_b.verifier(); prepa_kholles_c.verifier()
    AN2 = ("Espérance d'une loi géo", 'Bienaymé', "Retour à l'origine", 'Approximation de Poisson', 'Loi géométrique sans', 'Variance du nombre', 'Problème des coupons', 'Intégrale et ζ', 'Intégrale de Gamma', 'Série harmonique', 'Série ∑ 1/√k', "Constante d'Euler", 'Cayley-Hamilton', 'Valeurs propres d', 'Puissances par diag', "Commutant d'une", 'A symétrique', 'Puissances de la matrice de Fib', "Puissances d'une matrice", 'Ruine du joueur', 'Urne de Pólya', 'Test de dépistage')
    import glob, importlib.util
    DET = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "details", "lot*.py"))):
        sp_ = importlib.util.spec_from_file_location("det", f); m_ = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(m_); DET.update(m_.D)
    titres = {k["titre"] for k in KH.K}
    assert all(t in titres for t in DET), [t for t in DET if t not in titres]
    for k in KH.K:
        if k["titre"] in DET: k["sol"] = DET[k["titre"]]
    for k in KH.K:
        if 'an' not in k: k['an'] = 2 if k['titre'].startswith(AN2) else 1
    # --- identifiants et banque JS pour l'outil
    qs = []
    for i, q in enumerate(B.Q):
        q["id"] = i + 1
        q["n"] = N.niveau(q["id"])
        d = {"id": q["id"], "t": q["theme"], "h": q["h"], "m": q["m"], "n": q["n"]}
        if q["kind"] == "num": d["a"] = [q["a"].numerator, q["a"].denominator]
        else: d["o"] = q["opts"]
        qs.append(d)
    js = "window.BANQUE_CPGE=" + json.dumps({"themes": [list(t) for t in B.THEMES], "questions": qs, "cours": C.COURS}, ensure_ascii=False) + ";\n"
    open(OUT + "ressources/calcul-mental/prepa-banque.js", "w").write(js)

    # --- corrigé complet du quiz
    parts = []
    for tid, nom, ex in B.THEMES:
        parts.append(f'<h2 class="pc-th">{nom}</h2><details class="pc-cours"><summary><b>📘 Cours : {nom}</b></summary>{C.COURS[tid]}</details>')
        for q in [q for q in B.Q if q["theme"] == tid]:
            if q["kind"] == "num":
                rep = f'<p>Réponse : <span class="pc-rep">{_frac(q["a"])}</span></p>'
            else:
                rep = "<ol type=\"A\">" + "".join(f'<li class="{"ok" if j == 0 else ""}">{o}</li>' for j, o in enumerate(q["opts"])) + "</ol><p>Bonne réponse : <span class=\"pc-rep\">A (première proposition ci-dessus)</span></p>"
            parts.append(f'<div class="pc-q" data-n="{q["n"]}"><span class="pc-n">{q["id"]}.</span> <span class="pc-st" title="Niveau {q["n"]}">{"★"*q["n"]}</span> {q["h"]}{rep}<div class="pc-sol">{q["m"]}</div></div>')
    body = _hero("Quiz d'automatismes : corrigé complet",
                 f"{len(B.Q)} questions classées par thème, avec la méthode et le calcul détaillés. Les propositions des QCM sont mélangées dans le quiz en ligne ; ici, la bonne réponse est toujours la première.",
                 '<a href="prepa-cpge.html">CPGE</a> / Corrigé du quiz') + f'''<div class="wrap seq-page pc-page">
<p class="pc-noprint">Niveau : <button class="pc-btn alt" onclick="fn(0)">Tous</button> <button class="pc-btn alt" onclick="fn(1)">★</button> <button class="pc-btn alt" onclick="fn(2)">★★</button> <button class="pc-btn alt" onclick="fn(3)">★★★</button></p>
<script>function fn(n){{document.querySelectorAll(".pc-q").forEach(function(e){{e.hidden=n&&e.dataset.n!=n}})}}</script>
<p class="pc-noprint"><a class="pc-btn" href="ressources/calcul-mental/index.html?niveau=prepa&amp;quiz=1" target="_blank" rel="noopener">Faire le quiz en ligne</a> <a class="pc-btn alt" href="#" onclick="window.print();return false">Imprimer</a></p>
{"".join(parts)}</div>'''
    open(OUT + "prepa-quiz-corrige.html", "w").write(page("Quiz CPGE : corrigé · GiroMaths", body, accent=COULEUR, light=CLAIR, cls="lvl pc"))

    # --- khôlles : filtre par chapitre et par niveau (colle classique / niveau concours)
    ordre = {t: i for i, (t, _) in enumerate(KH.TH)}
    L = sorted(KH.K, key=lambda k: ordre[k["theme"]])
    nom = dict(KH.TH)
    cards = []
    for n, k in enumerate(L, 1):
        lvl = k.get("lvl", "colle")
        badge = f'<em class="pc-bd conc">Concours · {k["src"]}</em>' if lvl == "conc" else '<em class="pc-bd">Colle classique</em>'
        cards.append(f'<div class="pc-ex" data-th="{k["theme"]}" data-lvl="{lvl}" data-an="{k["an"]}"><h3><span>{n}</span>{k["titre"]}</h3><p class="pc-meta">{nom[k["theme"]]} <em class="pc-bd an">{"1re année" if k["an"] == 1 else "2e année"}</em> {badge}</p><p>{k["h"]}</p><details><summary>Indication</summary><div>'
                     f'{k["ind"]}</div></details><details><summary>Solution</summary><div>'
                     f'{k["sol"]}</div></details></div>')
    cnt = {t: sum(1 for k in L if k["theme"] == t) for t, _ in KH.TH}
    nconc = sum(1 for k in L if k.get("lvl", "colle") == "conc")
    chips_th = '<button type="button" class="pc-chip on" data-th="">Tous les chapitres (%d)</button>' % len(L) + "".join(f'<button type="button" class="pc-chip" data-th="{t}">{nm} ({cnt[t]})</button>' for t, nm in KH.TH if cnt[t])
    chips_lv = f'<button type="button" class="pc-chip on" data-lvl="">Tous niveaux</button><button type="button" class="pc-chip" data-lvl="colle">Colles classiques ({len(L) - nconc})</button><button type="button" class="pc-chip" data-lvl="conc">Niveau concours : Centrale, Mines, X ({nconc})</button>'
    n1 = sum(1 for k in L if k["an"] == 1); n2 = len(L) - n1
    chips_an = f'<button type="button" class="pc-chip on" data-an="">Les deux années</button><button type="button" class="pc-chip" data-an="1">1re année : MPSI / PCSI ({n1})</button><button type="button" class="pc-chip" data-an="2">2e année : MP / PC ({n2})</button>'
    filtre = f'''<div class="pc-filtre pc-noprint"><p><b>Année</b></p><div class="pc-chips" id="fAn">{chips_an}</div><p><b>Chapitre</b></p><div class="pc-chips" id="fTh">{chips_th}</div><p><b>Niveau</b></p><div class="pc-chips" id="fLv">{chips_lv}</div><p id="fCnt" class="pc-cnt" aria-live="polite"></p></div>
<script>(function(){{var th="",lv="",an="";var ex=[].slice.call(document.querySelectorAll(".pc-ex"));function maj(){{var n=0;ex.forEach(function(e){{var ok=(!th||e.dataset.th===th)&&(!lv||e.dataset.lvl===lv)&&(!an||e.dataset.an===an);e.hidden=!ok;if(ok)n++}});document.getElementById("fCnt").textContent=n+" exercice"+(n>1?"s":"")+" affiché"+(n>1?"s":"")}}
function lie(id,cle){{document.getElementById(id).addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;[].slice.call(this.children).forEach(function(c){{c.classList.remove("on")}});b.classList.add("on");if(cle==="th")th=b.dataset.th;else if(cle==="an")an=b.dataset.an;else lv=b.dataset.lvl;maj()}})}}
lie("fTh","th");lie("fAn","an");lie("fLv","lv");maj()}})();</script>'''
    body = _hero("Khôlles", f"{len(L)} exercices de colle : classiques et dans le style des khôlles de Centrale, Mines et X, pour les deux années (MPSI / PCSI puis MP / PC). Énoncés rédigés pour ce site, avec indication et solution. Filtres par année, chapitre et niveau. Cherche d'abord seul, indication ensuite, solution en dernier.",
                 '<a href="prepa-cpge.html">CPGE</a> / Khôlles') + f'<div class="wrap seq-page pc-page">{filtre.split("<script>")[0]}{"".join(cards)}<script>{filtre.split("<script>")[1]}</div>'
    open(OUT + "prepa-kholles.html", "w").write(page("Khôlles · CPGE · GiroMaths", body, accent=COULEUR, light=CLAIR, cls="lvl pc"))

    os.makedirs(OUT + "ressources/cpge", exist_ok=True)
    def logo(nom, glyphe, legende):
        open(OUT + "ressources/cpge/logo-" + nom + ".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 100" width="150" height="100"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b91c1c"/><stop offset="1" stop-color="#7f1d1d"/></linearGradient></defs><rect x="4" y="4" width="142" height="92" rx="16" fill="url(#g)"/>{glyphe}<text x="75" y="88" font-family="sans-serif" font-size="10" fill="#fecaca" text-anchor="middle">{legende}</text></svg>')
    logo("quiz", '<text x="75" y="58" font-family="Georgia,serif" font-style="italic" font-size="38" fill="#fff" text-anchor="middle">?</text><path d="M30 40h18M102 40h18" stroke="#fbbf24" stroke-width="5" stroke-linecap="round"/>', 'automatismes')
    logo("kholles", '<text x="75" y="56" font-family="Georgia,serif" font-style="italic" font-size="34" fill="#fff" text-anchor="middle">∫ f = ?</text>', 'colles de concours')
    logo("corrige", '<path d="M42 50l18 18 48-38" fill="none" stroke="#fbbf24" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>', 'corrigé')

    # --- cours : une page par chapitre (même format que les séquences du collège)
    import shutil
    [c.verifier() for c in CHAPS]
    kx = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ressources", "cpge", "katex")
    import re
    mathlt = lambda h: re.sub(r'\$\$.*?\$\$|\$[^$]*\$', lambda m: m.group(0).replace('<', '\\lt '), h, flags=re.S)  # '<' dans une formule ne doit pas ouvrir une balise HTML
    for chap in CHAPS:
        assert all(l.count('$') % 2 == 0 for l in chap.HTML.split('\n')) and chap.HTML.count('<details') == chap.HTML.count('</details>') and chap.HTML.count('<div') == chap.HTML.count('</div>'), f"cours {chap.ID} : $ ou balises déséquilibrés"
        toc = '<div class="cr-toc pc-noprint">' + "".join(f'<a href="#{a}">{b}</a>' for a, b in chap.PLAN) + '</div>'
        outils = ('<p class="pc-noprint"><button class="pc-btn alt" onclick="window.print()">Imprimer</button> <button class="pc-btn alt" onclick="document.querySelectorAll(\'details.pf\').forEach(function(d){d.open=false})">Replier les preuves</button> <button class="pc-btn alt" onclick="document.querySelectorAll(\'details.pf\').forEach(function(d){d.open=true})">Déplier les preuves</button> <a class="pc-btn" href="ressources/calcul-mental/index.html?niveau=prepa&amp;quiz=1" target="_blank" rel="noopener">Quiz CPGE</a> <a class="pc-btn" href="ressources/cpge/pdf/cours-' + chap.ID + '.pdf" download>Télécharger le PDF</a></p>')
        kjs = ('<link rel="stylesheet" href="ressources/cpge/katex/katex.min.css"><script src="ressources/cpge/katex/katex.min.js"></script><script src="ressources/cpge/katex/auto-render.min.js"></script>'
               '<script>renderMathInElement(document.body,{delimiters:[{left:"$$",right:"$$",display:true},{left:"$",right:"$",display:false}],throwOnError:false})</script>')
        b = _hero(chap.TITRE, chap.RESUME, f'<a href="prepa-cpge.html">CPGE</a> / <a href="prepa-seq-{chap.ID}.html">Chapitre {CHAPS.index(chap) + 1}</a> / Cours') + f'<div class="wrap seq-page pc-page">{outils}{toc}{mathlt(chap.HTML)}</div>' + kjs
        open(OUT + f"prepa-cours-{chap.ID}.html", "w").write(page(f"{chap.TITRE} · Cours CPGE · GiroMaths", b, accent=COULEUR, light=CLAIR, cls="lvl pc"))
    if os.path.isdir(kx): shutil.copytree(kx, OUT + "ressources/cpge/katex", dirs_exist_ok=True)
    ICO = lambda g: f'<svg class="seq-ico" viewBox="0 0 64 64" width="52" height="52" aria-hidden="true" focusable="false"><text x="32" y="43" text-anchor="middle" font-size="26" font-weight="700" fill="currentColor" font-family="inherit">{g}</text></svg>'
    GLY = dict(zip(('alg', 'cplx', 'arith', 'poly', 'fonc', 'suites', 'lim', 'der', 'int', 'dl', 'ed', 'den', 'ev', 'mat', 'pro'),
                   ('Σ', 'ℂ', 'ℤ', 'P(X)', 'ln', 'uₙ', 'lim', 'f′', '∫', 'DL', 'y′', 'C', 'E', 'M', 'P')))
    for i, chap in enumerate(CHAPS, 1):
        obj = "".join(f"<li>{t_}</li>" for a_, t_ in chap.PLAN if not any(w in t_ for w in ("Méthodes", "Exercices", "Pièges", "savoir")))
        hero = (f'<style>{CSS}</style><section class="level-hero small seq-hero"><div class="wrap seq-hero-grid"><div class="seq-hero-title has-ico"><span class="hero-ico" aria-hidden="true">{ICO(GLY[chap.ID])}</span>'
                f'<p class="crumbs"><a href="index.html">Accueil</a> / <a href="prepa-cpge.html">CPGE</a> / Chapitre {i}</p><p class="seq-kicker">Chapitre {i:02d} · {"1re année" if chap.AN == 1 else "2e année"}</p><h1>{chap.TITRE}</h1></div>'
                f'<div class="objectives"><b>Au programme de ce chapitre</b><div><ul class="contenus">{obj}</ul></div></div></div></section>')
        body = hero + MK_CSS + '<div class="mk-wrap">' + _cartes(chap, OUT) + '<p class="back"><a href="prepa-cpge.html">← Tous les chapitres de CPGE</a></p></div>' + KATEX
        open(OUT + f"prepa-seq-{chap.ID}.html", "w").write(page(f"{chap.TITRE} · CPGE · GiroMaths", body, accent=COULEUR, light=CLAIR, cls="lvl pc"))
    cartes = "".join(f'<a class="seq ready" href="prepa-seq-{c.ID}.html"><span class="seq-n">{i:02d}</span><span class="seq-body"><span class="seq-title">{c.TITRE}</span><span class="tags"><span class="tag theme-tag">{"1re année" if c.AN == 1 else "2e année"}</span><span class="tag ok">Disponible</span></span></span>{ICO(GLY[c.ID])}</a>' for i, c in enumerate(CHAPS, 1))
    cours_section = f'<section class="theme"><h2>Chapitres</h2><div class="seq-grid">{cartes}</div></section>'
    # --- page de la rubrique
    body = _hero("CPGE", "Réviser les grands thèmes et les principales méthodes des deux années de CPGE (MPSI / PCSI, MP / PC) : calcul mental, quiz d'automatismes et khôlles.", "CPGE") + f'''<div class="wrap seq-page pc-page">
<a class="cm-band" href="ressources/calcul-mental/index.html?niveau=prepa" target="_blank" rel="noopener" aria-label="Calcul mental : lancer mon entraînement CPGE">
<span class="cm-eq" aria-hidden="true">C(6, 2) = <span class="cm-q">?</span></span>
<span class="cm-txt"><b><span aria-hidden="true">⚡</span> Calcul mental</b><span>Dénombrement, sommes, dérivées, limites, DL, intégrales, trigonométrie, complexes, suites, probabilités, matrices. Réponses exactes (entier, décimal ou fraction). Correction et bilan immédiats.</span></span>
<span class="cm-go"><span class="cm-go-t">C'est parti </span>→</span></a>
{cours_section}
<h2>Activités</h2>
<table class="vl-tab"><thead><tr><th>Titre</th><th>Activité</th></tr></thead><tbody>
<tr><td class="vl-logo"><img src="ressources/cpge/logo-quiz.svg" alt="Quiz d'automatismes" height="100"><div><b>📝 Quiz d'automatismes</b><br><small>{len(B.Q)} questions en {len(B.THEMES)} thèmes (numériques et QCM), solution détaillée après chaque réponse, bilan par thème.</small></div></td><td><a class="vl-btn" href="ressources/calcul-mental/index.html?niveau=prepa&amp;quiz=1" target="_blank" rel="noopener">Lancer</a></td></tr>
<tr><td class="vl-logo"><img src="ressources/cpge/logo-kholles.svg" alt="Khôlles" height="100"><div><b>🎓 Khôlles</b><br><small>{len(KH.K)} exercices avec indication et solution, filtrables par année (MPSI / PCSI, MP / PC), chapitre et niveau (colles classiques, Centrale, Mines, X).</small></div></td><td><a class="vl-btn" href="prepa-kholles.html">Ouvrir</a></td></tr>
</tbody></table>
<h2>Corrigé</h2>
<table class="vl-tab"><thead><tr><th>Titre</th><th>Accès</th></tr></thead><tbody>
<tr><td class="vl-logo"><img src="ressources/cpge/logo-corrige.svg" alt="Corrigé du quiz" height="100"><div><b>Corrigé complet du quiz</b><br><small>Toutes les questions avec réponse, méthode et calcul. Imprimable.</small></div></td><td><a class="vl-btn" href="prepa-quiz-corrige.html">Ouvrir</a></td></tr>
</tbody></table>
<div class="pc-card"><b>Programme visé.</b> Les deux années de CPGE (MPSI / PCSI, puis MP / PC) : calculs algébriques, trigonométrie, nombres complexes, fonctions usuelles, dérivation, intégration, développements limités, suites, dénombrement, probabilités, matrices et espaces vectoriels, puis réduction, espaces euclidiens, séries, intégrales à paramètre et probabilités discrètes. Tous les calculs de cette rubrique sont recalculés par ordinateur avant publication.</div>
</div>'''
    open(OUT + "prepa-cpge.html", "w").write(page("CPGE · GiroMaths", body, accent=COULEUR, light=CLAIR, cls="lvl pc"))
    return len(B.Q), nk

# preuves aérées : une phrase par paragraphe (web et PDF)
for _m in CHAPS: _m.HTML = aere_preuves(_m.HTML)
