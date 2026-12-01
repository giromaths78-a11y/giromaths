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
