# Cours CPGE « Développements limités et équivalents » (MPSI / PCSI), KaTeX, verifier() (sympy) à chaque build.
import math
import sympy as sp

ID, TITRE, AN = "dl", "Développements limités et équivalents", 1
RESUME = "Négligeabilité, équivalents, Taylor-Young, DL usuels, opérations, applications (limites, tangente, asymptotes). Preuves, 10 méthodes, pièges, exercices niveau grandes prépas."
PLAN = [("e1", "Négligeabilité et équivalents"), ("e2", "Formule de Taylor-Young"), ("e3", "DL usuels et opérations"),
        ("e4", "Applications"), ("e9", "Méthodes"), ("e5", "Exercices et série grandes prépas"), ("ep", "⚠ Pièges classiques"), ("e6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $f=o(g)$ : $\frac fg\to0$ ; $f\sim g$ : $\frac fg\to1$. Taylor-Young : $f(x)=\sum_{k\le n}\frac{f^{(k)}(0)}{k!}x^k+o(x^n)$. DL usuels en $0$ : $e^x$, $\sin$, $\cos$, $\ln(1+x)$, $(1+x)^\alpha$, $\arctan$. On <b>multiplie</b> et <b>compose</b> des DL, on <b>ne somme pas</b> des équivalents.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="e1">1. Négligeabilité et équivalents</h2>
<div class="df"><b>Définition 1.</b> Au voisinage de $a$ (fini ou infini), avec $g$ ne s'annulant pas au voisinage de $a$ (sauf éventuellement en $a$) : $f=o(g)$ si $\frac fg\to0$ ; $f\sim g$ si $\frac fg\to1$, c'est-à-dire $f=g+o(g)$.</div>
<div class="th"><b>Proposition 2 (calcul).</b> (i) $\sim$ est une relation d'équivalence. (ii) Si $f\sim g$ et $h\sim k$ : $fh\sim gk$, $\frac fh\sim\frac gk$, $f^\alpha\sim g^\alpha$ (pour $f,g>0$). (iii) Si $f\sim g$ et $g\to\ell\in\overline{\mathbb R}$, alors $f\to\ell$. (iv) $f\sim g$ conserve le signe au voisinage. (v) $o(f)+o(f)=o(f)$ ; $o(f)\cdot o(g)=o(fg)$ ; si $f=o(g)$ alors $f+g\sim g$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Conventions.</b> On travaille au voisinage d'un point $a$ ; $f\sim g$ signifie $f-g=o(g)$, c'est-à-dire $\frac fg\to1$ (les fonctions au dénominateur ne s'annulent pas au voisinage de $a$, éventuellement sauf en $a$).</p>
<p>(i) <b>Équivalence.</b> Réflexivité : $\frac ff=1$. Symétrie : si $\frac fg\to1$, alors $\frac gf=\big(\frac fg\big)^{-1}\to1$ (continuité de $t\mapsto\frac1t$ en $1$). Transitivité : $\frac fh=\frac fg\cdot\frac gh\to1\cdot1=1$.</p>
<p>(ii) <b>Produit, quotient, puissance.</b> $\frac{fh}{gk}=\frac fg\cdot\frac hk\to1$ ; $\frac{f/h}{g/k}=\frac fg\Big/\frac hk\to\frac11=1$ ; pour $f,g>0$, $\frac{f^\alpha}{g^\alpha}=\big(\frac fg\big)^\alpha\to1$ par continuité de $t\mapsto t^\alpha$ en $1$.</p>
<p>(iii) <b>Limites.</b> Si $g\to\ell$ avec $\ell$ fini, $f=\frac fg\cdot g\to1\cdot\ell=\ell$. Si $g\to+\infty$ : comme $\frac fg\to1$, on a $\frac fg\ge\frac12$ au voisinage, donc $f\ge\frac12g\to+\infty$ ; de même pour $-\infty$.</p>
<p>(iv) <b>Signe.</b> $\frac fg\to1>0$ donc $\frac fg>0$ au voisinage de $a$ : $f$ et $g$ ont le même signe.</p>
<p>(v) <b>Négligeabilité.</b> Si $u=o(f)$ et $v=o(f)$ : $\frac{u+v}f=\frac uf+\frac vf\to0$. Si $u=o(f)$ et $v=o(g)$ : $\frac{uv}{fg}=\frac uf\cdot\frac vg\to0$. Si $f=o(g)$ : $\frac{f+g}g=\frac fg+1\to1$, donc $f+g\sim g$. ∎</p></details>
<div class="th"><b>Équivalents usuels en $0$.</b> $\sin x\sim x$, $\tan x\sim x$, $\arctan x\sim x$, $e^x-1\sim x$, $\ln(1+x)\sim x$, $1-\cos x\sim\frac{x^2}2$, $(1+x)^\alpha-1\sim\alpha x$ ($\alpha\ne0$). <b>En $\pm\infty$ :</b> un polynôme est équivalent à son terme de plus haut degré ; $\ln x\ll x^a\ll e^x$ (croissances comparées).</div>
<div class="att"><b>Attention.</b> On <b>ne peut pas additionner</b> des équivalents, ni les <b>composer</b> à gauche : $x+x^2\sim x$ et $-x\sim-x$ mais $(x+x^2)+(-x)=x^2\not\sim0$ ; $x\sim x+1$ en $+\infty$ mais $e^x\not\sim e^{x+1}$ (rapport $e^{-1}$).</div>

<h2 class="pc-th" id="e2">2. Formule de Taylor-Young</h2>
<div class="th"><b>Lemme 3.</b> Si $\varphi$ est dérivable au voisinage de $0$, $\varphi(0)=0$ et $\varphi'(x)=o(x^{n-1})$ alors $\varphi(x)=o(x^n)$ ($n\ge1$).</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $n\ge1$ ; $\varphi$ est dérivable sur un intervalle $]-\eta_0,\eta_0[$, $\varphi(0)=0$ et $\varphi'(t)=o(t^{n-1})$ quand $t\to0$.</p>
<p>(1) <b>Choix de $\eta$.</b> Soit $\varepsilon>0$. Il existe $\eta\in]0,\eta_0[$ tel que $|\varphi'(t)|\le\varepsilon|t|^{n-1}$ pour $|t|\le\eta$.</p>
<p>(2) <b>Inégalité des accroissements finis.</b> Soit $0<|x|\le\eta$. Sur le segment d'extrémités $0$ et $x$, $\varphi$ est continue et dérivable, et pour tout $t$ de ce segment $|t|\le|x|$, donc $|\varphi'(t)|\le\varepsilon|t|^{n-1}\le\varepsilon|x|^{n-1}$ (car $n-1\ge0$). L'IAF donne $|\varphi(x)|=|\varphi(x)-\varphi(0)|\le\varepsilon|x|^{n-1}\cdot|x|=\varepsilon|x|^n$.</p>
<p>(3) <b>Conclusion.</b> Pour tout $\varepsilon>0$, $|\varphi(x)|\le\varepsilon|x|^n$ pour $|x|$ assez petit : $\varphi(x)=o(x^n)$. ∎</p></details>
<div class="th"><b>Théorème 4 (Taylor-Young).</b> Si $f$ est $n$ fois dérivable en $0$ ($n\ge1$), alors $f(x)=\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k+o(x^n)$. Ce développement est <b>unique</b> : si $\sum_{k\le n}a_kx^k+o(x^n)=\sum_{k\le n}b_kx^k+o(x^n)$, alors $a_k=b_k$ pour tout $k$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Énoncé précis.</b> « $f$ est $n$ fois dérivable en $0$ » signifie que $f',\dots,f^{(n-1)}$ existent au voisinage de $0$ et que $f^{(n-1)}$ est dérivable en $0$. On note $\mathcal P(n)$ : pour toute $f$ $n$ fois dérivable en $0$, $f(x)=\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k+o(x^n)$. Récurrence sur $n\ge1$.</p>
<p>(1) <b>$\mathcal P(1)$.</b> $\frac{f(x)-f(0)}x\to f'(0)$, c'est-à-dire $f(x)=f(0)+f'(0)x+o(x)$.</p>
<p>(2) <b>Hérédité.</b> Soit $n\ge2$ et supposons $\mathcal P(n-1)$. Soit $f$ $n$ fois dérivable en $0$ ; alors $f$ est dérivable au voisinage de $0$ et $f'$ est $(n-1)$ fois dérivable en $0$. Par $\mathcal P(n-1)$ appliquée à $f'$ : $f'(x)=\sum_{k=0}^{n-1}\frac{f^{(k+1)}(0)}{k!}x^k+o(x^{n-1})$. Posons $\varphi(x)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k$. Alors $\varphi(0)=0$, $\varphi$ est dérivable au voisinage de $0$ et $\varphi'(x)=f'(x)-\sum_{k=1}^n\frac{f^{(k)}(0)}{(k-1)!}x^{k-1}=f'(x)-\sum_{j=0}^{n-1}\frac{f^{(j+1)}(0)}{j!}x^j=o(x^{n-1})$. Le Lemme 3 donne $\varphi(x)=o(x^n)$ : c'est $\mathcal P(n)$.</p>
<p>(3) <b>Unicité.</b> Supposons $\sum_{k\le n}a_kx^k+o(x^n)=\sum_{k\le n}b_kx^k+o(x^n)$ et posons $c_k=a_k-b_k$ : $\sum_{k\le n}c_kx^k=o(x^n)$. Si l'un des $c_k$ est non nul, soit $m\le n$ le plus petit indice avec $c_m\ne0$. Pour $x\ne0$, en divisant par $x^m$ : $\sum_{k=m}^nc_kx^{k-m}=o(x^{n-m})$, dont le second membre tend vers $0$ (car $n-m\ge0$). Quand $x\to0$, le premier membre tend vers $c_m$ : donc $c_m=0$, contradiction. Tous les $c_k$ sont nuls. ∎</p></details>
<div class="th"><b>Corollaire 5 (parité).</b> Si $f$ est paire (resp. impaire), son DL en $0$ ne contient que des puissances paires (resp. impaires). Si $f$ a un DL à l'ordre $n$ en $0$ et $f=\sum a_kx^k+o(x^n)$, alors $f$ est dérivable en $0$ (si $n\ge1$) avec $f'(0)=a_1$ et la tangente est $y=a_0+a_1x$.</div>
<div class="att"><b>Attention.</b> Une fonction peut avoir un DL à l'ordre $n$ <em>sans</em> être $n$ fois dérivable (Piège 5) : Taylor-Young est une implication, non une équivalence.</div>

<h2 class="pc-th" id="e3">3. DL usuels et opérations</h2>
<div class="th"><b>Théorème 6 (DL en $0$).</b> Quand $x\to0$ :
<br>$e^x=1+x+\frac{x^2}2+\dots+\frac{x^n}{n!}+o(x^n)$ ; $\operatorname{ch}x=\sum\frac{x^{2k}}{(2k)!}$, $\operatorname{sh}x=\sum\frac{x^{2k+1}}{(2k+1)!}$ ;
<br>$\cos x=1-\frac{x^2}2+\frac{x^4}{24}-\dots$, $\sin x=x-\frac{x^3}6+\frac{x^5}{120}-\dots$ ;
<br>$\frac1{1-x}=1+x+x^2+\dots+x^n+o(x^n)$ ; $\ln(1+x)=x-\frac{x^2}2+\frac{x^3}3-\dots+(-1)^{n-1}\frac{x^n}n+o(x^n)$ ;
<br>$(1+x)^\alpha=1+\alpha x+\frac{\alpha(\alpha-1)}2x^2+\dots+\binom\alpha nx^n+o(x^n)$ ; $\arctan x=x-\frac{x^3}3+\frac{x^5}5-\dots+(-1)^k\frac{x^{2k+1}}{2k+1}+o(x^{2k+2})$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Outils.</b> Taylor-Young (Théorème 4), unicité du DL et Lemme 3.</p>
<p>(1) <b>$e^x$, $\operatorname{ch}$, $\operatorname{sh}$.</b> Toutes les dérivées de $\exp$ valent $e^x$, donc $1$ en $0$ : $e^x=\sum_{k\le n}\frac{x^k}{k!}+o(x^n)$. Les dérivées successives de $\operatorname{ch}$ en $0$ valent $1,0,1,0,\dots$ et celles de $\operatorname{sh}$ valent $0,1,0,1,\dots$, d'où les formules (ou on sépare les puissances paires et impaires de $e^x$).</p>
<p>(2) <b>$\sin$, $\cos$.</b> $\sin^{(k)}(x)=\sin\big(x+\frac{k\pi}2\big)$, donc $\sin^{(k)}(0)=\sin\frac{k\pi}2$, nul si $k$ est pair et égal à $(-1)^j$ si $k=2j+1$ ; de même $\cos^{(k)}(0)=\cos\frac{k\pi}2$.</p>
<p>(3) <b>$(1+x)^\alpha$.</b> Par récurrence, $f^{(k)}(x)=\alpha(\alpha-1)\cdots(\alpha-k+1)(1+x)^{\alpha-k}$, donc $\frac{f^{(k)}(0)}{k!}=\binom\alpha k$.</p>
<p>(4) <b>$\frac1{1-x}$.</b> Pour $x\ne1$, $\sum_{k=0}^nx^k=\frac{1-x^{n+1}}{1-x}$, donc $\frac1{1-x}=\sum_{k=0}^nx^k+\frac{x^{n+1}}{1-x}$ et $\frac{x^{n+1}}{1-x}=x^n\cdot\frac x{1-x}=o(x^n)$.</p>
<p>(5) <b>$\ln(1+x)$.</b> En remplaçant $x$ par $-x$ dans (4) : $\frac1{1+x}=\sum_{j=0}^{n-1}(-x)^j+o(x^{n-1})$. Posons $\varphi(x)=\ln(1+x)-\sum_{k=1}^n\frac{(-1)^{k-1}x^k}k$ ; alors $\varphi(0)=0$ et $\varphi'(x)=\frac1{1+x}-\sum_{k=1}^n(-x)^{k-1}=\frac1{1+x}-\sum_{j=0}^{n-1}(-x)^j=o(x^{n-1})$. Le Lemme 3 donne $\varphi=o(x^n)$.</p>
<p>(6) <b>$\arctan x$.</b> En remplaçant $x$ par $-x^2$ dans (4) à l'ordre $k$ : $\frac1{1+x^2}=\sum_{j=0}^k(-1)^jx^{2j}+o(x^{2k})$ ; comme le terme suivant est de degré $2k+1$ avec coefficient nul et que le suivant est de degré $2k+2$, on a même $\frac1{1+x^2}=\sum_{j=0}^k(-1)^jx^{2j}+o(x^{2k+1})$. Posons $\varphi(x)=\arctan x-\sum_{j=0}^k\frac{(-1)^jx^{2j+1}}{2j+1}$ : $\varphi(0)=0$ et $\varphi'=o(x^{2k+1})$. Le Lemme 3 (avec $n=2k+2$) donne $\varphi=o(x^{2k+2})$. ∎</p></details>
<div class="th"><b>Proposition 7 (opérations).</b> Soient $f,g$ admettant des DL à l'ordre $n$ en $0$. (i) $f+g$ : on additionne. (ii) $fg$ : on <b>multiplie</b> les polynômes et on tronque au degré $n$. (iii) Si $u(0)=0$, $f\circ u$ : on <b>substitue</b> le DL de $u$ dans celui de $f$ et on tronque. (iv) Si $g(0)\ne0$, $\frac1g$ s'obtient avec $\frac1{1+v}=1-v+v^2-\dots$ ($v\to0$). (v) Si $f$ a un DL d'ordre $n$ et $f'$ en a un d'ordre $n-1$, le second se déduit du premier en <b>dérivant</b> terme à terme ; <b>intégrer</b> terme à terme est toujours licite.</div>
<details class="pf"><summary>Preuve</summary><p><b>Définition.</b> $f$ admet un DL d'ordre $n$ en $0$ s'il existe un polynôme $P$ de degré $\le n$ avec $f(x)=P(x)+o(x^n)$.</p>
<p>(i) <b>Somme.</b> $f+g=(P+Q)+o(x^n)+o(x^n)=(P+Q)+o(x^n)$.</p>
<p>(ii) <b>Produit.</b> Si $f=P+o(x^n)$ et $g=Q+o(x^n)$ : $fg=PQ+P\cdot o(x^n)+Q\cdot o(x^n)+o(x^n)\,o(x^n)$. Comme $P$ et $Q$ sont bornés au voisinage de $0$, les trois derniers termes sont des $o(x^n)$. Le polynôme $PQ$ est de degré $\le2n$ ; ses termes de degré $>n$ sont des $O(x^{n+1})=o(x^n)$. Donc $fg=T_n(PQ)+o(x^n)$, où $T_n$ désigne la troncature au degré $n$.</p>
<p>(iii) <b>Composition.</b> Soit $u(0)=0$ avec DL $u=Q+o(x^n)$, $Q(0)=0$ ; alors $|u(x)|\le C|x|$ au voisinage de $0$, i.e. $u=O(x)$, et $u\to0$. Soit $f(t)=\sum_{k\le n}a_kt^k+o(t^n)$. Alors $f(u(x))=\sum_{k\le n}a_ku(x)^k+o(u(x)^n)$, et $o(u^n)=o(x^n)$ car $|u|^n\le C^n|x|^n$. Chaque $u^k$ a un DL d'ordre $n$ par (ii) ; on additionne et on tronque.</p>
<p>(iv) <b>Inverse.</b> Si $g(0)\ne0$, $g=g(0)(1+v)$ avec $v=\frac{g-g(0)}{g(0)}$, $v(0)=0$, qui a un DL d'ordre $n$. On compose (iii) le DL $\frac1{1+t}=\sum_{k\le n}(-t)^k+o(t^n)$ avec $v$.</p>
<p>(v) <b>Dérivation et intégration.</b> Supposons $f$ dérivable au voisinage de $0$ et $f'=Q+o(x^{n-1})$ avec $\deg Q\le n-1$. Posons $\varphi(x)=f(x)-f(0)-\int_0^xQ$ : $\varphi(0)=0$ et $\varphi'=f'-Q=o(x^{n-1})$ ; par le Lemme 3, $\varphi=o(x^n)$, donc $f(x)=f(0)+\int_0^xQ+o(x^n)$ : <i>le DL de $f$ s'obtient en intégrant celui de $f'$ terme à terme</i>. Si de plus $f=P+o(x^n)$, l'unicité du DL (Théorème 4) donne $P=f(0)+\int_0^xQ$, donc $Q=P'$ : <i>le DL de $f'$ est la dérivée du DL de $f$</i>, dès qu'on sait que $f'$ a un DL d'ordre $n-1$. ∎</p></details>
<div class="exm"><b>Exemple 1.</b> $e^x\cos x=\operatorname{Re}e^{(1+i)x}$ : coefficient de $x^k$ égal à $\frac{\operatorname{Re}(1+i)^k}{k!}$, d'où $e^x\cos x=1+x-\frac{x^3}3-\frac{x^4}6+o(x^4)$ (car $(1+i)^2=2i$, $(1+i)^3=-2+2i$, $(1+i)^4=-4$). <em>Contrôle :</em> $x=0{,}1$ : $e^{0,1}\cos0{,}1=1{,}099650$ et $1+0{,}1-0{,}000333-0{,}0000167=1{,}099650$ (écart $\approx3\cdot10^{-7}$, d'ordre $x^5$) ✓.</div>
<div class="exm"><b>Exemple 2.</b> $\tan x=\frac{\sin x}{\cos x}=x+\frac{x^3}3+\frac{2x^5}{15}+o(x^6)$. En effet $\tan$ est impaire, et en posant $\tan x=x+ax^3+bx^5+o(x^6)$ la relation $\sin x=\tan x\cos x$ donne $a-\frac12=-\frac16$ puis $b-\frac a2+\frac1{24}=\frac1{120}$, soit $a=\frac13$ et $b=\frac2{15}$ ✓.</div>
<div class="exm"><b>Exemple 3.</b> $\sqrt{4+h}=2\sqrt{1+\frac h4}=2+\frac h4-\frac{h^2}{64}+o(h^2)$ (DL en $a=4$ avec $h=x-4$). <em>Contrôle :</em> $h=0{,}4$ : $\sqrt{4{,}4}=2{,}097618$ et $2+0{,}1-0{,}0025=2{,}0975$ ✓.</div>

<h2 class="pc-th" id="e4">4. Applications</h2>
<div class="th"><b>Proposition 8 (tangente et position).</b> Si $f(x)=a_0+a_1x+a_px^p+o(x^p)$ avec $p\ge2$ et $a_p\ne0$ (premier terme non affine non nul), la tangente en $0$ est $y=a_0+a_1x$ et la position de la courbe par rapport à elle est donnée par le signe de $a_px^p$ : au-dessus si $a_p>0$ et $p$ pair ; en dessous si $a_p<0$ et $p$ pair ; traversée (point d'inflexion) si $p$ est impair.</div>
<div class="th"><b>Proposition 9 (asymptote).</b> Si $f(x)=ax+b+\frac c{x^p}+o\big(\frac1{x^p}\big)$ en $+\infty$ ($c\ne0$, $p\ge1$), la droite $y=ax+b$ est asymptote, et la position relative est donnée par le signe de $\frac c{x^p}$. On obtient ce développement en posant $x=\frac1h$ ($h\to0^+$) : $f(x)=\frac1h\,\big(\text{DL de }hf(1/h)\big)$.</div>
<div class="exm"><b>Exemple 4.</b> $\sin x-x=-\frac{x^3}6+o(x^3)$ : tangente $y=x$, traversée en $0$ (point d'inflexion). $f(x)=\sqrt{x^2+x+1}=x\sqrt{1+\frac1x+\frac1{x^2}}=x+\frac12+\frac3{8x}+o\big(\frac1x\big)$ : asymptote $y=x+\frac12$, courbe au-dessus. <em>Contrôle :</em> $x=100$ : $\sqrt{10101}=100{,}503731$ et $100{,}5+0{,}00375=100{,}50375$ ✓.</div>

<h2 class="pc-th" id="e9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Déterminer l'ordre à utiliser.</b><ol><li>Repérer la <b>valuation</b> du dénominateur (ou du premier terme non nul attendu), par exemple $x^3$ pour $\frac{f(x)}{x^3}$.</li><li>Développer chaque facteur jusqu'à l'ordre $\text{(valuation visée)}+(\text{ordre requis})-(\text{valuation de l'autre facteur})$.</li><li>Si le résultat s'annule, remonter d'un ordre et recommencer.</li></ol><em>Exemple chiffré.</em> $\frac{\sin x-x\cos x}{x^3}$ : on développe à l'ordre $3$ : $\big(x-\frac{x^3}6\big)-x\big(1-\frac{x^2}2\big)=\frac{x^3}3$, donc la limite est $\frac13$ ; l'ordre $1$ aurait donné $0-0$.<br><em>À éviter.</em> S'arrêter à un ordre insuffisant et conclure « $0$ ».</div>
<div class="meth"><b>Méthode 2 — DL d'un produit.</b><ol><li>Développer chaque facteur à l'ordre $n-v$ où $v$ est la valuation de l'autre facteur (ordre $n$ si valuations nulles).</li><li>Multiplier les deux polynômes, en <b>ne gardant que les degrés $\le n$</b>.</li><li>Écrire $+o(x^n)$.</li></ol><em>Exemple chiffré.</em> $\frac{e^x}{1+x}$ à l'ordre $3$ : $e^x\cdot(1-x+x^2-x^3)=1+(1-1)x+\big(\frac12-1+1\big)x^2+\big(\frac16-\frac12+1-1\big)x^3=1+\frac{x^2}2-\frac{x^3}3+o(x^3)$. Contrôle : $x=0{,}1$ : $\frac{e^{0,1}}{1,1}=1{,}004701$ et $1+0{,}005-0{,}000333=1{,}004667$ ✓ (écart $\approx3\cdot10^{-5}\sim x^4$).<br><em>À éviter.</em> Garder les termes d'ordre $>n$ : ils sont faux (les restes manquent).</div>
<div class="meth"><b>Méthode 3 — DL d'un quotient.</b><ol><li>Mettre le dénominateur sous la forme $a(1+v)$ avec $v\to0$.</li><li>Utiliser $\frac1{1+v}=1-v+v^2-\dots+(-v)^n+o(v^n)$, puis développer les puissances de $v$.</li><li>Multiplier par le numérateur (Méthode 2).</li></ol><em>Exemple chiffré.</em> $\frac1{\cos x}$ à l'ordre $4$ : $v=-\frac{x^2}2+\frac{x^4}{24}$, $\frac1{1+v}=1-v+v^2=1+\frac{x^2}2-\frac{x^4}{24}+\frac{x^4}4=1+\frac{x^2}2+\frac{5x^4}{24}+o(x^4)$. Contrôle : $x=0{,}2$ : $\frac1{\cos0{,}2}=1{,}020339$ et $1+0{,}02+0{,}000333=1{,}020333$ ✓.<br><em>À éviter.</em> Diviser « terme à terme » les DL.</div>
<div class="meth"><b>Méthode 4 — DL d'une composée $f\circ u$.</b><ol><li>Vérifier que $u(x)\to0$ ($u(0)=0$) ; sinon écrire $u=u(0)+\bigl(u-u(0)\bigr)$ et développer autour de $u(0)$.</li><li>Écrire le DL de $f$ en $0$ sous la forme $\sum a_kt^k$ puis remplacer $t$ par le DL de $u$.</li><li>Ne garder que les puissances $\le n$ de $x$ : $t^k=O(x^k)$.</li></ol><em>Exemple chiffré.</em> $\ln\cos x$ à l'ordre $4$ : $t=-\frac{x^2}2+\frac{x^4}{24}$, $\ln(1+t)=t-\frac{t^2}2=-\frac{x^2}2+\frac{x^4}{24}-\frac{x^4}8=-\frac{x^2}2-\frac{x^4}{12}+o(x^4)$. Autre : $e^{\sin x}=1+x+\frac{x^2}2-\frac{x^4}8+o(x^4)$ (le terme en $x^3$ s'annule). Contrôle : $x=0{,}2$ : $e^{\sin0,2}=1{,}219779$ et $1+0{,}2+0{,}02-0{,}0002=1{,}219800$ ✓.<br><em>À éviter.</em> Composer quand $u(0)\ne0$ sans recentrer.</div>
<div class="meth"><b>Méthode 5 — Calculer une limite avec des DL.</b><ol><li>Remplacer chaque fonction par son DL jusqu'à l'ordre utile (Méthode 1).</li><li>Simplifier : le terme dominant (premier terme non nul) donne la limite ou un équivalent.</li><li>Pour une forme $f^g$ : passer en $e^{g\ln f}$ et développer $\ln f$.</li></ol><em>Exemple chiffré.</em> $\lim_{x\to0}\big(\frac{\sin x}x\big)^{1/x^2}$ : $\ln\frac{\sin x}x=\ln\big(1-\frac{x^2}6+o(x^2)\big)=-\frac{x^2}6+o(x^2)$, d'où l'exposant $\to-\frac16$ et la limite $e^{-1/6}\approx0{,}8465$. Contrôle : $x=0{,}1$ : $\big(\frac{\sin0,1}{0,1}\big)^{100}=0{,}8464$ ✓.<br><em>À éviter.</em> Remplacer par des équivalents dans une somme (ici $\ln\frac{\sin x}x\sim0$ serait faux).</div>
<div class="meth"><b>Méthode 6 — Position d'une courbe par rapport à sa tangente.</b><ol><li>Calculer le DL de $f$ en $a$ jusqu'au <b>premier terme non affine non nul</b>.</li><li>Tangente : partie affine.</li><li>Signe du terme suivant : puissance paire, courbe d'un seul côté ; puissance impaire, traversée.</li></ol><em>Exemple chiffré.</em> $f(x)=e^x-1-x-\frac{x^2}2$ n'a pas de partie affine, prendre $g(x)=\ln(1+x)-x+\frac{x^2}2=\frac{x^3}3+o(x^3)$ : traversée de la droite $y=0$ ; ou $f(x)=\ln(1+x)$ : $x-\frac{x^2}2+\dots$, tangente $y=x$ avec $-\frac{x^2}2<0$ : la courbe est sous sa tangente (concavité). Contrôle : $x=0{,}5$ : $\ln1{,}5=0{,}405<0{,}5$ ✓.<br><em>À éviter.</em> Conclure avec $a_2$ quand $a_2=0$ (il faut passer à $a_3$).</div>
<div class="meth"><b>Méthode 7 — DL en un point $a\ne0$ ou en $\pm\infty$ ; asymptote.</b><ol><li>En $a$ : poser $h=x-a$ et développer en $h\to0$.</li><li>En $+\infty$ : poser $h=\frac1x$ ($h\to0^+$) ; factoriser la puissance dominante pour que le reste soit de la forme $1+v(h)$.</li><li>Le terme $ax+b$ donne l'asymptote ; le premier terme suivant donne la position.</li></ol><em>Exemple chiffré.</em> $\sqrt{x^2+x+1}=x\big(1+\frac1x+\frac1{x^2}\big)^{1/2}$ avec $v=\frac1x+\frac1{x^2}$ : $x\big(1+\frac v2-\frac{v^2}8\big)=x+\frac12+\frac1{2x}-\frac1{8x}+o\big(\frac1x\big)=x+\frac12+\frac3{8x}+o\big(\frac1x\big)$. Asymptote $y=x+\frac12$, courbe au-dessus ($\frac3{8x}>0$) ✓.<br><em>À éviter.</em> Développer $\sqrt{x^2+x+1}$ « en $0$ » alors que la question est en $+\infty$.</div>
<div class="meth"><b>Méthode 8 — DL par intégration ou dérivation.</b><ol><li>Si la dérivée a un DL simple connu, <b>intégrer terme à terme</b> et ajouter $f(0)$.</li><li>Si $f'$ s'écrit avec $f$, injecter le DL de $f$ dans la relation.</li></ol><em>Exemple chiffré.</em> $\arcsin'(x)=(1-x^2)^{-1/2}=1+\frac{x^2}2+\frac{3x^4}8+o(x^4)$, donc $\arcsin x=x+\frac{x^3}6+\frac{3x^5}{40}+o(x^5)$. Contrôle : $x=0{,}2$ : $\arcsin0{,}2=0{,}201358$ et $0{,}2+0{,}001333+0{,}000024=0{,}201357$ ✓.<br><em>À éviter.</em> Oublier la constante $f(0)$ en intégrant.</div>
<div class="meth"><b>Méthode 9 — Équivalent et développement asymptotique d'une suite.</b><ol><li>Écrire $u_n=g\big(\frac1n\big)$ et développer en $h=\frac1n$.</li><li>L'équivalent est le premier terme non nul ; pour une différence $u_n-\ell$, soustraire d'abord les termes connus.</li><li>Pour une suite de forme $a_n^{b_n}$ : $e^{b_n\ln a_n}$ puis DL de $\ln a_n$.</li></ol><em>Exemple chiffré.</em> $\big(1+\frac1n\big)^n=e^{n\ln(1+1/n)}=e^{1-\frac1{2n}+\frac1{3n^2}+o(\frac1{n^2})}=e\big(1-\frac1{2n}+\frac{11}{24n^2}+o\big(\frac1{n^2}\big)\big)$. Contrôle : $n=100$ : $2{,}704814$ et $e\big(1-0{,}005+0{,}0000458\big)=2{,}704815$ ✓. Et $\ln\big(1+\frac1n\big)-\frac1n\sim-\frac1{2n^2}$.<br><em>À éviter.</em> Calculer l'équivalent d'une <em>différence</em> en soustrayant les équivalents.</div>
<div class="meth"><b>Méthode 10 — Identifier des coefficients (unicité du DL).</b><ol><li>Écrire l'objet inconnu sous forme $\sum c_kx^k+o(x^n)$.</li><li>Injecter dans la relation (équation, identité) et développer.</li><li>Égaler les coefficients de $1,x,x^2,\dots$ (unicité, Théorème 4) : on obtient un système triangulaire.</li></ol><em>Exemple chiffré.</em> Pour $\tan x=x+ax^3+bx^5+o(x^6)$ vérifiant $\sin x=\tan x\cos x$ : $a-\frac12=-\frac16$ donne $a=\frac13$ ; $b-\frac a2+\frac1{24}=\frac1{120}$ donne $b=\frac2{15}$ ✓.<br><em>À éviter.</em> Égaler des coefficients sans avoir précisé l'ordre du $o(\cdot)$ de chaque côté.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>une limite $\frac00$ en $0$</td><td>DL à l'ordre juste suffisant (Méthodes 1, 5)</td></tr>
<tr><td>une limite de forme $1^\infty$, $0^0$, $\infty^0$</td><td>$e^{g\ln f}$ et DL de $\ln f$ (Méthode 5)</td></tr>
<tr><td>un DL de $fg$, $\frac fg$, $f\circ u$</td><td>Méthodes 2, 3, 4</td></tr>
<tr><td>tangente, position, inflexion</td><td>premier terme non affine (Méthode 6)</td></tr>
<tr><td>asymptote en $\pm\infty$, DL en un point $a$</td><td>$h=\frac1x$ ou $h=x-a$ (Méthode 7)</td></tr>
<tr><td>DL de $\arctan$, $\arcsin$, $\ln$</td><td>intégrer le DL de la dérivée (Méthode 8)</td></tr>
<tr><td>équivalent / développement d'une suite</td><td>$h=\frac1n$ (Méthode 9)</td></tr>
<tr><td>coefficients inconnus d'un DL</td><td>unicité et identification (Méthode 10)</td></tr>
</tbody></table>

<h2 class="pc-th" id="e5">5. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Limite avec exponentielle et cosinus</h3><p>Calculer $\displaystyle\lim_{x\to0}\frac{e^x-\cos x-x}{x^2}$.</p>
<details><summary>Solution</summary><div>$e^x-\cos x-x=\big(1+x+\frac{x^2}2\big)-\big(1-\frac{x^2}2\big)-x+o(x^2)=x^2+o(x^2)$, donc la limite est $1$. Contrôle : $x=0{,}01$ : $\frac{e^{0,01}-\cos0{,}01-0{,}01}{10^{-4}}\approx1{,}0017$ (écart d'ordre $x$) ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Différence de deux infinis en $0$</h3><p>Calculer $\displaystyle\lim_{x\to0}\Big(\frac1{x^2}-\frac1{\sin^2x}\Big)$.</p>
<details><summary>Solution</summary><div>$\sin^2x=x^2\big(1-\frac{x^2}6+o(x^2)\big)^2=x^2\big(1-\frac{x^2}3+o(x^2)\big)$, donc $\frac1{\sin^2x}=\frac1{x^2}\big(1+\frac{x^2}3+o(x^2)\big)=\frac1{x^2}+\frac13+o(1)$ et la limite est $-\frac13$. Contrôle : $x=0{,}1$ : $100-\frac1{\sin^20{,}1}=100-100{,}3340=-0{,}3340$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>3</span>Asymptote avec logarithme</h3><p>Étudier $f(x)=x^2\ln\big(1+\frac1x\big)-x$ en $+\infty$.</p>
<details><summary>Solution</summary><div>$\ln\big(1+\frac1x\big)=\frac1x-\frac1{2x^2}+\frac1{3x^3}+o\big(\frac1{x^3}\big)$, donc $f(x)=-\frac12+\frac1{3x}+o\big(\frac1x\big)$ : asymptote horizontale $y=-\frac12$, courbe au-dessus. Contrôle : $x=100$ : $f(100)=-0{,}49669$ et $-\frac12+\frac1{300}=-0{,}49667$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>4</span>Une limite de suite en $\frac1{\sqrt n}$ ★★</h3><p>Calculer $\displaystyle\lim_{n\to\infty}\Big(\cos\frac1{\sqrt n}\Big)^n$.</p>
<details><summary>Solution</summary><div>$n\ln\cos\frac1{\sqrt n}=n\big(-\frac1{2n}-\frac1{12n^2}+o\big(\frac1{n^2}\big)\big)=-\frac12-\frac1{12n}+o\big(\frac1n\big)\to-\frac12$ (DL de $\ln\cos$ de la Méthode 4 avec $x=n^{-1/2}$). La limite est $e^{-1/2}\approx0{,}6065$. Contrôle : $n=10^4$ : $(\cos0{,}01)^{10000}=0{,}60653$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Développement de $(1+\frac1n)^n$ ★★</h3><p>Montrer que $\big(1+\frac1n\big)^n=e-\frac e{2n}+\frac{11e}{24n^2}+o\big(\frac1{n^2}\big)$.</p>
<details><summary>Solution</summary><div>Méthode 9 : $n\ln\big(1+\frac1n\big)=1-\frac1{2n}+\frac1{3n^2}+o\big(\frac1{n^2}\big)$ ; on pose $v=-\frac1{2n}+\frac1{3n^2}$ et $e^v=1+v+\frac{v^2}2+o\big(\frac1{n^2}\big)=1-\frac1{2n}+\big(\frac13+\frac18\big)\frac1{n^2}$, et $\frac13+\frac18=\frac{11}{24}$ ✓. Contrôle numérique pour $n=100$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>6</span>Un équivalent à partir d'une relation</h3><p>Soit $f:\mathbb R\to\mathbb R$ de classe $\mathcal C^2$ avec $f(0)=0$, $f'(0)=1$. On pose $u_n=\sum_{k=1}^nf\big(\frac1{n+k}\big)$. Montrer que $u_n\to\ln2$.</p>
<details><summary>Solution</summary><div>$f(t)=t+t\,\varepsilon(t)$ avec $\varepsilon(t)\to0$. Alors $u_n=\sum_{k=1}^n\frac1{n+k}+\sum_{k=1}^n\frac{\varepsilon(1/(n+k))}{n+k}$. La première somme vaut $H_{2n}-H_n\to\ln2$. Pour la seconde : $\big|\sum\big|\le\max_{k}\big|\varepsilon\big(\frac1{n+k}\big)\big|\cdot\sum\frac1{n+k}\le\sup_{|t|\le1/n}|\varepsilon(t)|\cdot1\to0$ (car $\sum_{k=1}^n\frac1{n+k}\le1$). Donc $u_n\to\ln2$ ✓. Contrôle avec $f=\sin$, $n=1000$ : $u_n=0{,}6929$ et $\ln2=0{,}6931$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>7</span>Valeur de $\arctan$ en série</h3><p>Montrer que $\lim_{x\to0}\dfrac{\arctan x-\sin x}{x^3}$ existe et la calculer, puis comparer les positions des courbes en $0$.</p>
<details><summary>Solution</summary><div>$\arctan x=x-\frac{x^3}3+o(x^4)$, $\sin x=x-\frac{x^3}6+o(x^4)$, d'où $\arctan x-\sin x=-\frac{x^3}6+o(x^3)$ et la limite est $-\frac16$. Les deux courbes ont la même tangente $y=x$ ; elles se coupent en $0$ et $\arctan$ est au-dessous de $\sin$ pour $x>0$, au-dessus pour $x<0$ (signe de $-\frac{x^3}6$) ✓. Contrôle : $x=0{,}1$ : $\arctan0{,}1=0{,}0996687$, $\sin0{,}1=0{,}0998334$, différence $-1{,}648\cdot10^{-4}\approx-\frac{10^{-3}}6=-1{,}667\cdot10^{-4}$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>8</span>Équation implicite et développement</h3><p>Pour $n\ge1$ on note $x_n$ l'unique solution dans $[0,1]$ de $x^n+x=1$ (Suites, Méthode 8). On admet $x_n\to1$ ; montrer que $x_n=1-\dfrac{\ln n}n+o\big(\frac{\ln n}n\big)$.</p>
<details><summary>Solution</summary><div>Posons $y_n=1-x_n\to0^+$. L'équation s'écrit $(1-y_n)^n=y_n$, soit $n\ln(1-y_n)=\ln y_n$. Comme $\ln(1-y_n)\sim-y_n$ : $-ny_n(1+o(1))=\ln y_n$, donc $y_n\to0$ avec $\ln y_n\to-\infty$ et $ny_n=-\ln y_n\,(1+o(1))$. Alors $\ln n+\ln y_n=\ln(-\ln y_n)+o(1)$, soit $\ln y_n=-\ln n+\ln\ln\frac1{y_n}+o(1)$. Comme $\ln\ln\frac1{y_n}=o(\ln\frac1{y_n})$, on en tire $\ln\frac1{y_n}\sim\ln n$ puis $y_n=\frac{\ln\frac1{y_n}}n(1+o(1))\sim\frac{\ln n}n$ ✓. Contrôle : $n=1000$ : $1-x_n\approx0{,}00524$, à comparer à $\frac{\ln n-\ln\ln n}n\approx0{,}0050$ ; la convergence vers $\frac{\ln n}n=0{,}0069$ est lente (erreur relative en $\frac{\ln\ln n}{\ln n}$) ✓.</div></details></div>

<h2 class="pc-th" id="ep">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$f\sim g$ et $h\sim k\Rightarrow f+h\sim g+k$</td><td>Faux : $x+x^2\sim x$ et $-x\sim-x$ mais la somme $x^2\not\sim0$. On somme les <em>DL</em>, pas les équivalents.</td></tr>
<tr><td>$f\sim g\Rightarrow e^f\sim e^g$ ou $\ln f\sim\ln g$</td><td>Faux : $x\sim x+1$ en $+\infty$ mais $e^{x+1}=e\,e^x$. Pour $\ln$ : $f\sim g\to\ell\ne1$ conserve, mais pas si $\ell=1$ ($1+\frac1n\sim1$ mais $\ln(1+\frac1n)\not\sim0$).</td></tr>
<tr><td>$f\sim g\Rightarrow f-g\to0$</td><td>Faux : $n^2+n\sim n^2$ mais $n\to\infty$. On a $f-g=o(g)$.</td></tr>
<tr><td>Un équivalent à $0$ : « $f\sim0$ »</td><td>Interdit (sauf $f=0$ localement) : $\frac f0$ n'a pas de sens ; écrire $f=o(g)$.</td></tr>
<tr><td>$o(x^n)+o(x^n)=2\,o(x^n)$</td><td>$=o(x^n)$ ; mais $o(x^n)-o(x^n)\ne0$ (c'est un $o(x^n)$).</td></tr>
<tr><td>Un DL à l'ordre $n$ implique $f$ $n$ fois dérivable</td><td>Faux : $x^3\sin\frac1x=o(x^2)$ n'est pas deux fois dérivable en $0$. Taylor-Young : dérivable ⇒ DL, pas la réciproque.</td></tr>
<tr><td>Composer $f\circ u$ avec $u(0)\ne0$</td><td>Écrire $u=u(0)+(u-u(0))$ et développer $f$ en $u(0)$ ; on ne substitue dans le DL en $0$ que si $u(0)=0$.</td></tr>
<tr><td>Tronquer trop tôt un produit ou un quotient</td><td>Chaque facteur est développé à l'ordre $n-v$ ($v$ valuation de l'autre) ; un ordre trop bas donne un résultat nul ou faux.</td></tr>
<tr><td>Dériver un DL terme à terme sans condition</td><td>Seulement si l'on sait que $f'$ a un DL (par ex. $f$ de classe $\mathcal C^{n}$) ; l'<em>intégration</em> terme à terme est, elle, toujours licite.</td></tr>
<tr><td>$(1+x)^\alpha=1+\alpha x+\alpha^2x^2$</td><td>Le coefficient de $x^2$ est $\frac{\alpha(\alpha-1)}2$.</td></tr>
</tbody></table>

<h2 class="pc-th" id="e6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Calcul sur les équivalents (produit, quotient, puissance) et contre-exemples pour la somme et l'exponentielle.</li>
<li>Démontrer Taylor-Young (Lemme 3 par IAF) et l'unicité du DL.</li>
<li>Les DL en $0$ de $e^x$, $\sin$, $\cos$, $\operatorname{ch}$, $\operatorname{sh}$, $\ln(1+x)$, $(1+x)^\alpha$, $\frac1{1-x}$, $\arctan$ ; $\tan$ jusqu'à $x^5$.</li>
<li>DL d'un produit, d'un quotient, d'une composée ; DL de $\arcsin$ ou $\arctan$ par intégration.</li>
<li>Étudier une courbe avec DL : tangente, position, asymptote oblique avec position.</li>
<li>Limites de formes $1^\infty$ avec $e^{g\ln f}$ ; développement asymptotique d'une suite.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""


def verifier():
    x, h = sp.symbols('x h')
    ok = lambda a, b, e=1e-6: abs(a - b) < e
    ser = lambda f, n, pt=0: sp.series(f, x, pt, n + 1).removeO()
    # Ex 1 : e^x cos x
    assert sp.expand(ser(sp.exp(x)*sp.cos(x), 4) - (1 + x - x**3/3 - x**4/6)) == 0
    assert ok(math.exp(.1)*math.cos(.1), 1.099650, 1e-6) and ok(1 + .1 - .1**3/3 - .1**4/6, 1.099650, 1e-6)
    assert all(sp.re(sp.expand((1 + sp.I)**k)) == v for k, v in ((2, 0), (3, -2), (4, -4)))
    # Ex 2 : tan
    assert sp.expand(ser(sp.tan(x), 5) - (x + x**3/3 + 2*x**5/15)) == 0
    a, b = sp.Rational(1, 3), sp.Rational(2, 15)
    assert a - sp.Rational(1, 2) == -sp.Rational(1, 6) and b - a/2 + sp.Rational(1, 24) == sp.Rational(1, 120)
    # Ex 3 : sqrt(4+h)
    assert sp.expand(sp.series(sp.sqrt(4 + h), h, 0, 3).removeO() - (2 + h/4 - h**2/64)) == 0
    assert ok(math.sqrt(4.4), 2.097618, 1e-6) and ok(2 + .1 - .0025, 2.0975)
    # Ex 4 : sin x - x ; sqrt(x^2+x+1) en +oo
    assert sp.expand(ser(sp.sin(x) - x, 4) + x**3/6) == 0
    t = sp.symbols('t', positive=True)
    s = sp.series(sp.sqrt(1 + t + t**2)/t, t, 0, 2).removeO()   # x = 1/t
    assert sp.expand(s - (1/t + sp.Rational(1, 2) + sp.Rational(3, 8)*t)) == 0
    assert ok(math.sqrt(10101), 100.503731, 1e-6) and ok(100.5 + 3/800, 100.50375, 1e-6)
    # Méthode 1
    assert sp.limit((sp.sin(x) - x*sp.cos(x))/x**3, x, 0) == sp.Rational(1, 3)
    # Méthode 2 : e^x/(1+x)
    assert sp.expand(ser(sp.exp(x)/(1 + x), 3) - (1 + x**2/2 - x**3/3)) == 0
    assert ok(math.exp(.1)/1.1, 1.004701, 1e-6) and ok(1 + .005 - .1**3/3, 1.004667, 1e-6)
    # Méthode 3 : 1/cos x
    assert sp.expand(ser(1/sp.cos(x), 4) - (1 + x**2/2 + 5*x**4/24)) == 0
    assert ok(1/math.cos(.2), 1.020339, 1e-6) and ok(1 + .02 + 5*.2**4/24, 1.020333, 1e-6)
    # Méthode 4 : ln cos, e^sin
    assert sp.expand(ser(sp.log(sp.cos(x)), 4) + x**2/2 + x**4/12) == 0
    assert sp.expand(ser(sp.exp(sp.sin(x)), 4) - (1 + x + x**2/2 - x**4/8)) == 0
    assert ok(math.exp(math.sin(.2)), 1.219779, 1e-6) and ok(1 + .2 + .02 - .0002, 1.2198, 1e-6)
    # Méthode 5
    assert sp.limit((sp.sin(x)/x)**(1/x**2), x, 0) == sp.exp(-sp.Rational(1, 6))
    assert ok(math.exp(-1/6), 0.8465, 1e-4) and ok((math.sin(.1)/.1)**100, 0.8464, 1e-4)
    # Méthode 6
    assert sp.expand(ser(sp.log(1 + x) - x + x**2/2, 3) - x**3/3) == 0 and math.log(1.5) < .5 and ok(math.log(1.5), 0.405, 1e-3)
    # Méthode 8 : arcsin
    assert sp.expand(ser(sp.asin(x), 5) - (x + x**3/6 + 3*x**5/40)) == 0
    assert ok(math.asin(.2), 0.201358, 1e-6) and ok(.2 + .2**3/6 + 3*.2**5/40, 0.201357, 1e-6)
    # Méthode 9 : (1+1/n)^n
    n = sp.symbols('n', positive=True)
    s = sp.series(sp.exp(sp.log(1 + t)/t), t, 0, 3).removeO()
    assert sp.simplify(s - sp.E*(1 - t/2 + sp.Rational(11, 24)*t**2)) == 0
    assert ok(1.01**100, 2.704814, 1e-6) and ok(math.e*(1 - .005 + 11/24*1e-4), 2.704814, 5e-6)
    assert sp.limit((sp.log(1 + t) - t)/(-t**2/2), t, 0) == 1
    # Exercices
    assert sp.limit((sp.exp(x) - sp.cos(x) - x)/x**2, x, 0) == 1
    assert ok((math.exp(.01) - math.cos(.01) - .01)/1e-4, 1.0017, 1e-4)
    assert sp.limit(1/x**2 - 1/sp.sin(x)**2, x, 0) == -sp.Rational(1, 3)
    assert ok(100 - 1/math.sin(.1)**2, -0.3340, 1e-4) and ok(1/math.sin(.1)**2, 100.3340, 1e-4)
    f = lambda X: X*X*math.log(1 + 1/X) - X
    assert sp.limit(x**2*sp.log(1 + 1/x) - x, x, sp.oo) == -sp.Rational(1, 2)
    assert ok(f(100), -0.49669, 1e-5) and ok(-.5 + 1/300, -0.496667, 1e-5)
    assert sp.limit(sp.cos(1/sp.sqrt(x))**x, x, sp.oo) == sp.exp(-sp.Rational(1, 2))
    assert ok(math.cos(.01)**10000, 0.60653, 1e-5) and ok(math.exp(-.5), 0.6065, 1e-4)
    assert ok(sum(math.sin(1/(1000 + k)) for k in range(1, 1001)), 0.6929, 1e-4) and ok(math.log(2), 0.6931, 1e-4)
    assert sp.expand(ser(sp.atan(x) - sp.sin(x), 4) + x**3/6) == 0
    assert ok(math.atan(.1), 0.0996687, 1e-7) and ok(math.sin(.1), 0.0998334, 1e-7) and ok(math.atan(.1) - math.sin(.1), -1.648e-4, 1e-7)
    lo, hi = 0.0, 1.0   # x_n pour n = 1000
    for _ in range(200):
        m = (lo + hi)/2; lo, hi = (m, hi) if m**1000 + m < 1 else (lo, m)
    assert ok(1 - lo, 0.00524, 1e-5) and ok(math.log(1000)/1000, 0.0069, 1e-4) and ok((math.log(1000) - math.log(math.log(1000)))/1000, 0.0050, 1e-4)
    # pièges
    assert sp.expand((x + x**2) + (-x) - x**2) == 0 and ok(math.exp(1), math.e) and (10**2 + 10) - 10**2 == 10
    assert sp.series(sp.sqrt(1 + x), x, 0, 3).removeO().coeff(x, 2) == -sp.Rational(1, 8)
