# Cours CPGE « Limites et continuité » (MPSI / PCSI), KaTeX, verifier() (sympy) à chaque build.
import math
import sympy as sp

ID, TITRE, AN = "lim", "Limites et continuité", 1
RESUME = "Limites de fonctions, caractérisation séquentielle, continuité, théorème des valeurs intermédiaires, image d'un segment, méthodes de calcul. Preuves, pièges, exercices niveau grandes prépas."
PLAN = [("l1", "Limites de fonctions"), ("l2", "Continuité"), ("l3", "TVI et théorème des bornes"),
        ("l9", "Méthodes"), ("l4", "Exercices et série grandes prépas"), ("lp", "⚠ Pièges classiques"), ("l6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $f(x)\to\ell$ en $a$ : $\forall\varepsilon>0,\exists\eta>0,\ |x-a|\le\eta\Rightarrow|f(x)-\ell|\le\varepsilon$ ; caractérisation séquentielle ; $f$ continue en $a$ $\iff\lim_af=f(a)$ ; TVI : $f$ continue sur un intervalle prend toute valeur entre deux de ses valeurs ; l'image d'un segment par une fonction continue est un segment.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="l1">1. Limites de fonctions</h2>
<p>Soit $f$ définie sur $I$ et $a\in I$ ou extrémité de $I$ (éventuellement $\pm\infty$). L'idée : $f(x)$ est aussi proche qu'on veut de $\ell$ dès que $x$ est assez proche de $a$ <em>(en ignorant la valeur $f(a)$ elle-même)</em>.</p>
<div class="df"><b>Définition 1.</b> $\lim_{x\to a}f(x)=\ell\in\mathbb R$ si $\forall\varepsilon>0,\ \exists\eta>0,\ \forall x\in I,\ 0<|x-a|\le\eta\Rightarrow|f(x)-\ell|\le\varepsilon$ (pour $a=+\infty$ : $\exists A,\ x\ge A\Rightarrow|f(x)-\ell|\le\varepsilon$ ; pour $\ell=+\infty$ : $f(x)\ge B$).</div>
<div class="th"><b>Théorème 2 (caractérisation séquentielle).</b> $\lim_af=\ell$ si et seulement si, pour toute suite $(x_n)$ de $I$ de limite $a$, $f(x_n)\to\ell$. Conséquences : unicité de la limite ; opérations (somme, produit, quotient) ; composition : si $\lim_af=b$ et $\lim_bg=\ell$ alors $\lim_ag\circ f=\ell$ ; passage à la limite dans les inégalités larges ; théorème des gendarmes.</div>
<details class="pf"><summary>Preuve</summary><p><b>Définition.</b> Pour $a$ appartenant à $I$ ou extrémité de $I$, $\lim_af=\ell$ signifie : $\forall\varepsilon>0,\ \exists\eta>0,\ \forall x\in I,\ |x-a|\le\eta\Rightarrow|f(x)-\ell|\le\varepsilon$.</p>
<p>(1) <b>Sens direct.</b> Supposons $\lim_af=\ell$ et soit $(x_n)$ une suite de $I$ de limite $a$. Soit $\varepsilon>0$ ; on prend $\eta$ donné par la définition, puis $N$ tel que $|x_n-a|\le\eta$ pour tout $n\ge N$. Alors $|f(x_n)-\ell|\le\varepsilon$ pour $n\ge N$ : $f(x_n)\to\ell$.</p>
<p>(2) <b>Sens réciproque, par contraposée.</b> Si $\lim_af=\ell$ est fausse, il existe $\varepsilon>0$ tel que, pour tout $\eta>0$, il existe $x\in I$ avec $|x-a|\le\eta$ et $|f(x)-\ell|>\varepsilon$. Pour $\eta=\frac1n$, on obtient $x_n\in I$ avec $|x_n-a|\le\frac1n$ et $|f(x_n)-\ell|>\varepsilon$. Alors $x_n\to a$ mais $f(x_n)\not\to\ell$ : la propriété séquentielle est fausse.</p>
<p>(3) <b>Conséquences.</b> Chacune se déduit du résultat correspondant sur les suites en appliquant (1) et (2) : <i>unicité</i> — si $f\to\ell$ et $f\to\ell'$ en $a$, pour une suite $x_n\to a$ de $I$ (elle existe car $a$ est adhérent à $I$), $f(x_n)\to\ell$ et $f(x_n)\to\ell'$, donc $\ell=\ell'$ ; <i>somme, produit, quotient</i> — on applique les opérations sur les suites à $f(x_n)$ et $g(x_n)$ ; <i>composition</i> — si $x_n\to a$ alors $f(x_n)\to b$, donc $g(f(x_n))\to\ell$ ; <i>inégalités larges et gendarmes</i> — si $f\le g$ au voisinage de $a$, alors $f(x_n)\le g(x_n)$ à partir d'un certain rang et on passe à la limite sur les suites. ∎</p></details>
<div class="exm"><b>Exemple 1 (outil pour montrer qu'une limite n'existe pas).</b> $\sin\frac1x$ n'a pas de limite en $0$ : avec $x_n=\frac1{n\pi}$ on obtient $0$, avec $x_n'=\frac1{2n\pi+\pi/2}$ on obtient $1$ ; deux suites tendant vers $0$ donnent deux limites distinctes.</div>
<div class="th"><b>Théorème 3 (limite monotone).</b> Si $f$ est croissante sur $]a,b[$, alors $f$ a une limite à droite en $a$ et à gauche en $b$ (finies ou infinies) ; si elle est majorée, la limite en $b$ est $\sup f$.</div>
<div class="th"><b>Limites de référence.</b> $\frac{\sin x}x\to1$, $\frac{1-\cos x}{x^2}\to\frac12$, $\frac{e^x-1}x\to1$, $\frac{\ln(1+x)}x\to1$ en $0$ (nombres dérivés de $\sin$, $\exp$, $\ln$ en $0$ et $1$) ; $x\ln x\to0$ en $0^+$ ; $\frac{\ln x}{x^\alpha}\to0$ et $x^\alpha e^{-x}\to0$ en $+\infty$ ($\alpha>0$).</div>

<h2 class="pc-th" id="l2">2. Continuité</h2>
<div class="df"><b>Définition 4.</b> $f$ est continue en $a\in I$ si $\lim_{x\to a}f(x)=f(a)$ ; continue sur $I$ si elle l'est en tout point. Si $f$ n'est définie qu'en dehors de $a$ et a une limite finie $\ell$ en $a$, on la <b>prolonge par continuité</b> en posant $f(a)=\ell$.</div>
<p>La continuité est stable par somme, produit, quotient (dénominateur non nul), composition ; les fonctions usuelles sont continues sur leur domaine. Une fonction dérivable est continue (la réciproque est fausse : $|x|$ en $0$).</p>
<div class="exm"><b>Exemple 2.</b> $f(x)=x\sin\frac1x$ ($x\ne0$) : $|f(x)|\le|x|\to0$, donc $f$ se prolonge en une fonction continue en $0$ avec $f(0)=0$. Par contre $\sin\frac1x$ ne se prolonge pas (Exemple 1).</div>

<h2 class="pc-th" id="l3">3. Théorème des valeurs intermédiaires et théorème des bornes</h2>
<div class="th"><b>Théorème 5 (TVI).</b> Si $f$ est continue sur un intervalle $I$, $a,b\in I$ et $y$ est compris entre $f(a)$ et $f(b)$, il existe $c$ compris entre $a$ et $b$ avec $f(c)=y$. Ainsi l'image d'un intervalle par une fonction continue est un intervalle.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $f$ continue sur l'intervalle $I$, $a<b$ dans $I$ (si $a>b$ on échange leurs rôles), $y$ compris entre $f(a)$ et $f(b)$. Quitte à remplacer $f$ par $f-y$ puis, si $f(a)>f(b)$, par $-f$, on suppose $f(a)\le0\le f(b)$ et on cherche $c\in[a,b]$ avec $f(c)=0$.</p>
<p>(1) <b>Construction.</b> $a_0=a$, $b_0=b$. Si $a_n,b_n$ sont construits, $m=\frac{a_n+b_n}2$ ; si $f(m)\le0$ on pose $(a_{n+1},b_{n+1})=(m,b_n)$, sinon $(a_{n+1},b_{n+1})=(a_n,m)$.</p>
<p>(2) <b>Invariants</b> (récurrence immédiate) : $a_n\le b_n$, $f(a_n)\le0\le f(b_n)$ (si $f(m)>0$ alors $f(b_{n+1})=f(m)>0$), $(a_n)$ croissante, $(b_n)$ décroissante, $b_n-a_n=\frac{b-a}{2^n}\to0$.</p>
<p>(3) <b>Limite commune.</b> Les suites $(a_n)$ et $(b_n)$ sont adjacentes : elles convergent vers une même limite $c\in[a,b]$.</p>
<p>(4) <b>Conclusion.</b> Par continuité en $c$, $f(a_n)\to f(c)$ et $f(b_n)\to f(c)$. Comme $f(a_n)\le0$, on a $f(c)\le0$ ; comme $f(b_n)\ge0$, on a $f(c)\ge0$. Donc $f(c)=0$.</p>
<p>(5) <b>Image d'un intervalle.</b> Soient $u<v$ dans $f(I)$, $u=f(a)$, $v=f(b)$. Tout $y\in[u,v]$ est atteint en un $c$ entre $a$ et $b$, donc dans $I$ ($I$ est un intervalle) : $[u,v]\subset f(I)$. Ainsi $f(I)$ est un intervalle. ∎</p></details>
<div class="th"><b>Théorème 6 (théorème des bornes).</b> Si $f$ est continue sur un segment $[a,b]$, elle est bornée et atteint ses bornes. Donc $f([a,b])=[m,M]$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $f$ continue sur $[a,b]$.</p>
<p>(1) <b>$f$ est bornée.</b> Sinon, pour tout $n\in\mathbb N$ il existe $x_n\in[a,b]$ avec $|f(x_n)|\ge n$. La suite $(x_n)$ est bornée : par Bolzano-Weierstrass, une sous-suite $(x_{\varphi(n)})$ converge vers un $c$, et $c\in[a,b]$ par passage à la limite dans $a\le x_{\varphi(n)}\le b$. La continuité en $c$ donne $f(x_{\varphi(n)})\to f(c)$ ; une suite convergente est bornée, ce qui contredit $|f(x_{\varphi(n)})|\ge\varphi(n)\ge n$.</p>
<p>(2) <b>La borne supérieure est atteinte.</b> Soit $M=\sup_{[a,b]}f$ (fini d'après (1)). Pour tout $n\ge1$, il existe $x_n\in[a,b]$ avec $M-\frac1n<f(x_n)\le M$, donc $f(x_n)\to M$. Une sous-suite $(x_{\varphi(n)})$ converge vers $c\in[a,b]$ ; par continuité $f(x_{\varphi(n)})\to f(c)$, et aussi $f(x_{\varphi(n)})\to M$ (sous-suite d'une suite de limite $M$). Par unicité de la limite, $f(c)=M$.</p>
<p>(3) <b>La borne inférieure.</b> On applique (2) à $-f$ : $m=\inf f$ est atteint.</p>
<p>(4) <b>Image.</b> $f([a,b])\subset[m,M]$ avec $m,M$ atteints ; c'est un intervalle (TVI), donc $f([a,b])=[m,M]$. ∎</p></details>
<div class="th"><b>Théorème 7 (bijection).</b> Si $f$ est continue et strictement monotone sur un intervalle $I$, alors $f$ est une bijection de $I$ sur l'intervalle $f(I)$ et $f^{-1}$ est continue et de même monotonie.</div>

<h2 class="pc-th" id="l9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Lever une forme indéterminée.</b><ol>
<div class="meth"><b>Méthode 6 — Calculer une limite avec les limites usuelles (taux d'accroissement).</b><ol><li>Repérer une forme $\frac{g(u)-g(0)}{u}$ avec $u\to0$ : c'est $g'(0)$ ($\frac{e^u-1}u\to1$, $\frac{\ln(1+u)}u\to1$, $\frac{\sin u}u\to1$, $\frac{1-\cos u}{u^2}\to\frac12$).</li><li>Faire apparaître $u$ <b>identique</b> au numérateur et au dénominateur en multipliant et divisant.</li><li>Conclure en multipliant les limites partielles.</li></ol><em>Exemple chiffré.</em> $\displaystyle\lim_{x\to0}\frac{e^{3x}-1}{\sin2x}=\lim\frac{e^{3x}-1}{3x}\cdot\frac{2x}{\sin2x}\cdot\frac32=\frac32$. Contrôle : $x=10^{-4}$ : $\frac{e^{0{,}0003}-1}{\sin0{,}0002}\approx1{,}5002$ ✓. De même $\big(1+\frac2x\big)^x=e^{x\ln(1+2/x)}\to e^2$ en $+\infty$ ($x\ln(1+\frac2x)=2\cdot\frac{\ln(1+u)}u$ avec $u=\frac2x$).<br><em>À éviter.</em> Remplacer une fonction par son équivalent <em>dans une somme</em> (on ne peut qu'en multiplier ou diviser).</div>
<div class="meth"><b>Méthode 7 — Théorème d'encadrement (« gendarmes »).</b><ol><li>Trouver deux fonctions $g\le f\le h$ au voisinage du point.</li><li>Montrer que $g$ et $h$ ont la <b>même</b> limite $\ell$.</li><li>Conclure $f\to\ell$. Pour $|f|\le h$ avec $h\to0$ : $f\to0$.</li></ol><em>Exemple chiffré.</em> $x\lfloor\frac1x\rfloor$ en $0^+$ : $\frac1x-1<\lfloor\frac1x\rfloor\le\frac1x$, donc $1-x<x\lfloor\frac1x\rfloor\le1$ et la limite est $1$. Contrôle : $x=0{,}03$ : $\lfloor33{,}33\rfloor=33$, $0{,}03\cdot33=0{,}99\in]0{,}97,1]$ ✓. Autre : $|x\sin\frac1x|\le|x|\to0$.<br><em>À éviter.</em> Encadrer avec des fonctions de limites différentes, ou oublier la valeur absolue pour une quantité de signe variable.</div>
<div class="meth"><b>Méthode 8 — Prouver qu'une fonction continue sur $\mathbb R$ (ou un intervalle ouvert) atteint un extremum.</b><ol><li>Calculer les limites aux bornes ouvertes.</li><li>Si $f$ prend une valeur strictement plus grande que ces limites, se ramener à un segment $[a,b]$ en dehors duquel $f$ reste plus petite que cette valeur.</li><li>Sur le segment, $f$ continue est bornée et <b>atteint</b> ses bornes (Weierstrass) : le maximum obtenu est le maximum global.</li></ol><em>Exemple chiffré.</em> $f(x)=\frac x{1+x^2}$ : $f\to0$ en $\pm\infty$ et $f(1)=\frac12>0$ ; il existe $A$ tel que $|f|<\frac12$ pour $|x|>A$ ($A=2$ convient : $|f(x)|\le\frac1{|x|}<\frac12$), donc le maximum est atteint dans $[-2,2]$ ; il vaut $\frac12$ en $x=1$ (car $\frac12-\frac x{1+x^2}=\frac{(x-1)^2}{2(1+x^2)}\ge0$).<br><em>À éviter.</em> Invoquer Weierstrass sur un intervalle non fermé ou non borné.</div>
<div class="meth"><b>Méthode 9 — Montrer qu'une fonction est bijective et étudier sa réciproque.</b><ol><li>Vérifier que $f$ est <b>continue et strictement monotone</b> sur un intervalle $I$.</li><li>Alors $f$ réalise une bijection de $I$ sur l'intervalle $f(I)$, déterminé par les limites aux bornes.</li><li>La réciproque est continue, de même monotonie ; si $f'$ ne s'annule pas, $(f^{-1})'(y)=\frac1{f'(f^{-1}(y))}$.</li></ol><em>Exemple chiffré.</em> $f(x)=x+e^x$ : $f'=1+e^x>0$, limites $-\infty$ et $+\infty$ ; $f$ est une bijection de $\mathbb R$ sur $\mathbb R$. $f(0)=1$, donc $f^{-1}(1)=0$ et $(f^{-1})'(1)=\frac1{f'(0)}=\frac12$. Contrôle : $f^{-1}(1{,}01)\approx0{,}005$ car $f(0{,}005)\approx1{,}01001$ ✓.<br><em>À éviter.</em> Donner l'image par $f(a),f(b)$ sans vérifier la monotonie (le TVI ne donne que « au moins »).</div>
<div class="meth"><b>Méthode 10 — Changement de variable dans une limite.</b><ol><li>Choisir $u=\varphi(x)$ avec $\varphi$ continue et préciser la limite de $u$ (par exemple $x\to+\infty\Rightarrow u=\frac1x\to0^+$).</li><li>Réécrire l'expression en $u$ pour retrouver une limite usuelle.</li><li>Conclure par composition des limites.</li></ol><em>Exemple chiffré.</em> $\displaystyle\lim_{x\to+\infty}x\big(e^{1/x}-1\big)=\lim_{u\to0^+}\frac{e^u-1}u=1$. Contrôle : $x=1000$ : $1000(e^{0{,}001}-1)=1{,}0005\ldots$ ✓. Et $\displaystyle\lim_{x\to0}\frac{\ln\cos x}{x^2}=-\frac12$ : $\ln\cos x=\ln\big(1-\frac{x^2}2+o(x^2)\big)\sim-\frac{x^2}2$ ; contrôle : $x=0{,}01$ : $\frac{\ln\cos0{,}01}{10^{-4}}\approx-0{,}50001$ ✓.<br><em>À éviter.</em> Oublier que $u\to0^+$ (côté de la limite) quand le signe compte.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>une limite de forme indéterminée</td><td>terme dominant, conjuguée, taux d'accroissement (Méthodes 1, 6, 10)</td></tr>
<tr><td>une limite avec $\sin\frac1x$, $\lfloor\cdot\rfloor$, $(-1)^n$</td><td>encadrement (Méthode 7)</td></tr>
<tr><td>« la limite n'existe pas »</td><td>deux suites de limites différentes (Méthode 2)</td></tr>
<tr><td>continuité en un point, prolongement</td><td>limite à gauche et à droite (Méthode 3)</td></tr>
<tr><td>« l'équation $f(x)=0$ a une solution »</td><td>TVI, puis monotonie pour l'unicité (Méthodes 4, 9)</td></tr>
<tr><td>maximum / minimum sur un intervalle non fermé</td><td>limites aux bords + segment (Méthode 8)</td></tr>
<tr><td>une réciproque $f^{-1}$</td><td>continue strictement monotone ; dérivée via $\frac1{f'}$ (Méthode 9)</td></tr>
</tbody></table>
<li><b>Quotient de polynômes</b> en $\pm\infty$ : factoriser le terme dominant ; en un point : factoriser $(x-a)$.</li>
<li><b>Racines</b> : multiplier par la quantité conjuguée.</li>
<li><b>Taux d'accroissement</b> : reconnaître $\frac{f(x)-f(a)}{x-a}\to f'(a)$.</li>
<li><b>Changement de variable</b> $u=\frac1x$, $u=x-a$ pour se ramener à une limite de référence.</li>
<li><b>Croissances comparées</b> $\ln\ll x^\alpha\ll e^x$ ; équivalents (produits, quotients seulement).</li>
<li><b>Encadrement</b> (gendarmes) si des fonctions bornées interviennent.</li></ol>
<em>Exemples.</em> $\frac{x^2+3x}{2x^2-1}\to\frac12$ en $+\infty$ ; $\frac{\sqrt{1+x}-1}x=\frac1{\sqrt{1+x}+1}\to\frac12$ ; $\frac{\sin x}{x}\to1$ ; $(1+x)^{1/x}=e^{\ln(1+x)/x}\to e$ en $0$.</div>
<div class="meth"><b>Méthode 2 — Montrer qu'une limite n'existe pas.</b><ol>
<li>Deux suites $x_n,x_n'\to a$ avec $f(x_n)$ et $f(x_n')$ de limites différentes.</li>
<li>Limites à gauche et à droite différentes.</li></ol>
<em>Exemple.</em> $\sin\frac1x$ en $0$ ; $\frac{|x|}x$ en $0$ ($-1$ à gauche, $1$ à droite).</div>
<div class="meth"><b>Méthode 3 — Étudier la continuité (et prolonger).</b><ol>
<li>Sur les intervalles où $f$ est donnée par une formule usuelle : opérations et composition.</li>
<li>Aux points de raccord : comparer limite à gauche, limite à droite et valeur.</li>
<li>Point où $f$ n'est pas définie : calculer la limite et prolonger si elle est finie.</li></ol>
<em>Exemple.</em> $f(x)=\frac{\sin x}x$ ($x\ne0$) se prolonge par $f(0)=1$.</div>
<div class="meth"><b>Méthode 4 — Prouver l'existence d'une solution à $f(x)=0$ (TVI).</b><ol>
<li>Vérifier la continuité sur un intervalle.</li>
<li>Trouver $a,b$ avec $f(a)f(b)\le0$ (calculer aux extrémités ou en des valeurs simples).</li>
<li>Pour l'unicité : montrer la stricte monotonie (dérivée) ; pour un encadrement : dichotomie.</li></ol>
<em>Exemple.</em> $x^3+x-1=0$ : $f(0)=-1<0<1=f(1)$, $f$ strictement croissante : unique racine dans $]0,1[$ ($\approx0{,}682$).</div>
<div class="meth"><b>Méthode 5 — Point fixe et équations fonctionnelles.</b><ol>
<li>Pour un point fixe : appliquer le TVI à $g(x)=f(x)-x$.</li>
<li>Pour une équation fonctionnelle continue : établir la relation sur $\mathbb N$, $\mathbb Z$, $\mathbb Q$ puis conclure par densité et continuité.</li></ol></div>

<h2 class="pc-th" id="l4">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Limites</h3><p>Calculer $\lim_{x\to0}\frac{1-\cos x}{x^2}$ et $\lim_{x\to+\infty}\big(\sqrt{x^2+x}-x\big)$.</p>
<details><summary>Solution</summary><div>$1-\cos x=2\sin^2\frac x2$, donc $\frac{1-\cos x}{x^2}=\frac12\Big(\frac{\sin(x/2)}{x/2}\Big)^2\to\frac12$. Ensuite $\sqrt{x^2+x}-x=\frac x{\sqrt{x^2+x}+x}=\frac1{\sqrt{1+1/x}+1}\to\frac12$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Existence d'une solution</h3><p>Montrer que $\cos x=x$ a une unique solution dans $[0,1]$.</p>
<details><summary>Solution</summary><div>$g(x)=\cos x-x$ est continue, $g(0)=1>0$, $g(1)=\cos1-1<0$ : le TVI donne une racine ; $g'(x)=-\sin x-1<0$ sur $[0,1]$ ($\sin x\ge0$) : $g$ strictement décroissante, la racine est unique ($\approx0{,}739$) ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>3</span>Point fixe</h3><p>Soit $f:[0,1]\to[0,1]$ continue. Montrer que $f$ a un point fixe.</p>
<details><summary>Solution</summary><div>$g(x)=f(x)-x$ est continue, $g(0)=f(0)\ge0$ et $g(1)=f(1)-1\le0$ : par le TVI, $g$ s'annule ✓.</div></details></div>
<div class="pc-ex"><h3><span>4</span>Corde universelle</h3><p>Soit $f:[0,1]\to\mathbb R$ continue avec $f(0)=f(1)$. Montrer qu'il existe $x\in[0,\frac12]$ tel que $f(x+\frac12)=f(x)$.</p>
<details><summary>Solution</summary><div>$g(x)=f(x+\frac12)-f(x)$ est continue sur $[0,\frac12]$ ; $g(0)=f(\frac12)-f(0)$ et $g(\frac12)=f(1)-f(\frac12)=f(0)-f(\frac12)=-g(0)$ : $g(0)$ et $g(\frac12)$ sont de signes opposés, et le TVI donne un zéro ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Équation fonctionnelle de Cauchy</h3><p>Soit $f:\mathbb R\to\mathbb R$ continue avec $f(x+y)=f(x)+f(y)$. Montrer que $f(x)=xf(1)$.</p>
<details><summary>Solution</summary><div>$f(0)=2f(0)$ donc $f(0)=0$ ; par récurrence $f(nx)=nf(x)$ pour $n\in\mathbb N$, et $f(-x)=-f(x)$ : cela vaut pour $n\in\mathbb Z$. Pour $x=\frac pq$ : $qf(\frac pq)=f(p)=pf(1)$, donc $f(\frac pq)=\frac pq f(1)$. Pour $x\in\mathbb R$, on prend des rationnels $r_n\to x$ ; la continuité donne $f(x)=\lim f(r_n)=\lim r_nf(1)=xf(1)$ ✓.</div></details></div>

<h2 class="pc-th" id="lp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$\lim_{x\to a}f(x)=f(a)$ toujours</td><td>Vrai seulement si $f$ est continue en $a$ ; la limite ignore la valeur en $a$.</td></tr>
<tr><td>$f$ continue sur $]0,1[$ $\Rightarrow$ bornée</td><td>Faux : $\frac1x$. Le théorème des bornes exige un <em>segment</em>.</td></tr>
<tr><td>TVI sans hypothèse de continuité</td><td>$f(x)=\frac1x$ sur $[-1,1]$ change de signe sans s'annuler (non continue en $0$).</td></tr>
<tr><td>$\lim\sin\frac1x$ existe car $\sin$ est bornée</td><td>Bornée n'implique pas limite : deux suites donnent $0$ et $1$.</td></tr>
<tr><td>$0\times\infty=0$ ; $1^\infty=1$</td><td>Formes indéterminées : $x\cdot\frac1x\to1$ ; $(1+\frac1x)^x\to e$.</td></tr>
<tr><td>$\lim g(f(x))=\lim g$ en $\lim f$ sans condition</td><td>La limite de $g$ en $b$ doit exister ; cas pathologique si $f(x)=b$ pour $x$ proche de $a$.</td></tr>
<tr><td>$f$ dérivable $\Leftarrow$ continue</td><td>$|x|$ est continue non dérivable en $0$ ; $x\sin\frac1x$ est continue non dérivable en $0$.</td></tr>
<tr><td>Un équivalent s'ajoute : $f\sim g\Rightarrow f+h\sim g+h$</td><td>Faux ; $x+1\sim x$ et $-x\sim-x$ mais $1\not\sim0$.</td></tr>
</tbody></table>

<h2 class="pc-th" id="l6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Caractérisation séquentielle de la limite (les deux sens) ; unicité.</li>
<li>TVI par dichotomie ; théorème des bornes par Bolzano-Weierstrass.</li>
<li>Montrer qu'une limite n'existe pas (suites) ; prolonger par continuité.</li>
<li>Calculer les limites de référence et lever les formes indéterminées.</li>
<li>Point fixe et corde universelle ; équation de Cauchy continue.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    x = sp.symbols('x')
    L = [((1 - sp.cos(x))/x**2, 0, sp.Rational(1, 2)), ((sp.sqrt(x**2 + x) - x), sp.oo, sp.Rational(1, 2)), ((sp.sqrt(1 + x) - 1)/x, 0, sp.Rational(1, 2)),
         ((x**2 + 3*x)/(2*x**2 - 1), sp.oo, sp.Rational(1, 2)), (sp.sin(x)/x, 0, 1), (sp.exp(x) - 1, 0, 0), ((1 + x)**(1/x), 0, sp.E), (x*sp.log(x), 0, 0)]
    for f, a, l in L: assert sp.simplify(sp.limit(f, x, a) - l) == 0, (f, a)
    assert sp.limit(sp.Abs(x)/x, x, 0, '+') == 1 and sp.limit(sp.Abs(x)/x, x, 0, '-') == -1
    assert abs(math.sin(1/(1/(1000*math.pi))) ) < 1e-9 and abs(math.sin(2000*math.pi + math.pi/2) - 1) < 1e-9
    g = lambda t: t**3 + t - 1
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi)/2
        lo, hi = (m, hi) if g(m) < 0 else (lo, m)
    assert abs(lo - 0.6823278038) < 1e-8 and g(0) < 0 < g(1)
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi)/2
        lo, hi = (m, hi) if math.cos(m) - m > 0 else (lo, m)
    assert abs(lo - 0.7390851332) < 1e-8 and math.cos(1) - 1 < 0
    import random
    for _ in range(50):  # corde universelle : f(0)=f(1) => g(0)=-g(1/2)
        a_, b_, c_ = [random.uniform(-2, 2) for _ in range(3)]
        f = lambda t: a_*math.sin(2*math.pi*t) + b_*t*(1 - t) + c_
        assert abs(f(0) - f(1)) < 1e-12 and abs((f(.5) - f(0)) + (f(1) - f(.5))) < 1e-12
    assert abs(x_ := 0.001*math.sin(1000)) <= 0.001
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    import math
    import sympy as sp
    x = sp.symbols('x')
    assert sp.limit((sp.exp(3*x) - 1)/sp.sin(2*x), x, 0) == sp.Rational(3, 2)   # M6
    assert abs((math.exp(3e-4) - 1)/math.sin(2e-4) - 1.5002) < 1e-4
    assert sp.limit((1 + 2/x)**x, x, sp.oo) == sp.exp(2)
    for t in (0.03, 0.01, 0.0007, 0.2):   # M7
        v = t*math.floor(1/t); assert 1 - t < v <= 1
    assert math.floor(1/0.03) == 33 and abs(0.03*33 - 0.99) < 1e-12
    f = lambda t: t/(1 + t*t)   # M8
    assert all(abs(f(t)) < .5 for t in (2.0001, 5, -3, 100, -2.0001)) and f(1) == .5
    assert all(f(t) <= .5 + 1e-15 for t in [k/100 for k in range(-1000, 1001)])
    assert all(abs(0.5 - f(t) - (t - 1)**2/(2*(1 + t*t))) < 1e-12 for t in (-3, .2, 4))
    g = lambda t: t + math.exp(t)   # M9
    assert g(0) == 1 and abs(g(0.005) - 1.01001) < 1e-5
    lo, hi = -5.0, 5.0
    for _ in range(80):
        m = (lo + hi)/2; lo, hi = (m, hi) if g(m) < 1.01 else (lo, m)
    assert abs(lo - 0.005) < 1e-4 and abs(1/(1 + math.exp(0)) - .5) < 1e-15
    assert abs(1000*(math.exp(.001) - 1) - 1.0005) < 1e-4 and sp.limit(x*(sp.exp(1/x) - 1), x, sp.oo) == 1   # M10
    assert sp.limit(sp.log(sp.cos(x))/x**2, x, 0) == -sp.Rational(1, 2) and abs(math.log(math.cos(.01))/1e-4 + 0.5) < 1e-4



def verifier():
    _v0()
    _verifier_meth2()
