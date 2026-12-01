"""Remplace, dans prepa_chap_<id>.py, la i-ème preuve (<details class="pf">) par preuves/<id>.py : P[i] (None = inchangée).
Usage : python3 appliquer_preuves.py alg [cplx ...]"""
import re, sys, importlib.util
for n in sys.argv[1:]:
    sp = importlib.util.spec_from_file_location("p", f"preuves/{n}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    p = f"prepa_chap_{n}.py"; src = open(p).read()
    it = list(re.finditer(r'<details class="pf">.*?</details>', src, re.S))
    assert len(m.P) == len(it), (n, len(m.P), len(it))
    for mt, new in reversed(list(zip(it, m.P))):
        if new is not None: src = src[:mt.start()] + '<details class="pf"><summary>Preuve</summary>' + (new.strip()[:-4] + ' ∎</p>' if new.strip().endswith('</p>') else new.strip() + ' ∎') + '</details>' + src[mt.end():]
    open(p, "w").write(src); print(n, "ok")
