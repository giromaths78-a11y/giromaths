# Cours CPGE « Intégration » (MPSI / PCSI), KaTeX, verifier() (sympy / mpmath) à chaque build.
import math
import sympy as sp
import mpmath as mp

ID, TITRE, AN = "int", "Intégration", 1
RESUME = "Intégrale de Riemann, théorème fondamental, intégration par parties, changement de variable, sommes de Riemann, Wallis, Cauchy-Schwarz. Preuves, méthodes, pièges, exercices niveau grandes prépas."
PLAN = [("i1", "Intégrale et théorème fondamental"), ("i2", "Techniques de calcul"), ("i3", "Sommes de Riemann"),
        ("i9", "Méthodes"), ("i4", "Exercices et série grandes prépas"), ("ip", "⚠ Pièges classiques"), ("i6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> Pour $f$ continue sur $[a,b]$ : $\int_a^bf$ est linéaire, vérifie Chasles, est croissante ; $|\int f|\le\int|f|$ ; $F(x)=\int_a^xf$ est l'unique primitive nulle en $a$, donc $\int_a^bf=F(b)-F(a)$ ; $\int uv'=[uv]-\int u'v$ ; $\int_a^bf(\varphi(t))\varphi'(t)\,dt=\int_{\varphi(a)}^{\varphi(b)}f(u)\,du$ ; sommes de Riemann $\frac{b-a}n\sum f\big(a+k\frac{b-a}n\big)\to\int_a^bf$.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="i1">1. Intégrale et théorème fondamental</h2>
<p>Pour $f$ continue sur $[a,b]$ (ou continue par morceaux), $\int_a^bf$ est l'aire algébrique sous la courbe, limite des aires de rectangles. On admet son existence ; on utilise ses propriétés.</p>
<div class="th"><b>Proposition 1.</b> Pour $f,g$ continues sur $[a,b]$ ($a\le b$) : (i) linéarité ; (ii) Chasles $\int_a^c=\int_a^b+\int_b^c$ ; (iii) positivité : $f\ge0\Rightarrow\int_a^bf\ge0$, d'où croissance ; (iv) $\big|\int_a^bf\big|\le\int_a^b|f|\le(b-a)\sup|f|$ ; (v) si $f\ge0$ est continue et $\int_a^bf=0$, alors $f=0$ sur $[a,b]$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $f,g$ continues sur $[a,b]$, $a<b$ (si $a=b$ tout est nul). On utilise la linéarité, Chasles et la croissance de l'intégrale (conséquence de (iii)).</p>
<p>(iv) <b>Majorations.</b> De $-|f|\le f\le|f|$ on tire, par croissance, $-\int_a^b|f|\le\int_a^bf\le\int_a^b|f|$, soit $\big|\int_a^bf\big|\le\int_a^b|f|$. De plus $|f|$ est continue sur un segment, donc bornée par $S=\sup|f|$ ; par croissance, $\int_a^b|f|\le\int_a^bS\,dt=(b-a)S$.</p>
<p>(v) <b>Fonction positive d'intégrale nulle.</b> Soit $f\ge0$ continue avec $\int_a^bf=0$. Supposons par l'absurde $f(x_0)>0$ pour un $x_0\in[a,b]$. Par continuité en $x_0$, il existe $\eta>0$ tel que $f\ge\frac{f(x_0)}2$ sur $J=[x_0-\eta,x_0+\eta]\cap[a,b]$, intervalle de longueur $\ell>0$ (car $a<b$). Par Chasles, $\int_a^bf=\int_{[a,b]\setminus J}f+\int_Jf$ ; la première partie est $\ge0$ (positivité sur chaque morceau) et $\int_Jf\ge\frac{f(x_0)}2\ell>0$. Donc $\int_a^bf>0$ : contradiction. Ainsi $f=0$ sur $[a,b]$. ∎</p></details>
<div class="th"><b>Théorème 2 (théorème fondamental).</b> Si $f$ est continue sur un intervalle $I$ et $a\in I$, la fonction $F(x)=\int_a^xf(t)\,dt$ est dérivable, $F'=f$ : c'est l'unique primitive de $f$ nulle en $a$. Pour toute primitive $G$ : $\int_a^bf=G(b)-G(a)=[G]_a^b$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $f$ continue sur l'intervalle $I$, $a\in I$, $F(x)=\int_a^xf(t)\,dt$.</p>
<p>(1) <b>$F'=f$.</b> Soit $x\in I$ et $h\ne0$ avec $x+h\in I$. Par Chasles et car $\int_x^{x+h}f(x)\,dt=hf(x)$ : $\frac{F(x+h)-F(x)}h-f(x)=\frac1h\int_x^{x+h}\big(f(t)-f(x)\big)dt$. Soit $\varepsilon>0$ ; la continuité de $f$ en $x$ fournit $\eta>0$ tel que $|t-x|\le\eta\Rightarrow|f(t)-f(x)|\le\varepsilon$. Si $|h|\le\eta$, tous les $t$ entre $x$ et $x+h$ vérifient cette inégalité, donc le membre de droite est majoré en valeur absolue par $\frac1{|h|}\cdot|h|\varepsilon=\varepsilon$. Ainsi $F$ est dérivable en $x$ et $F'(x)=f(x)$.</p>
<p>(2) <b>Unicité.</b> Si $G$ et $H$ sont deux primitives de $f$ sur $I$, $(G-H)'=0$ sur l'intervalle $I$, donc $G-H$ est constante. $F$ est donc l'unique primitive nulle en $a$ (car $F(a)=0$).</p>
<p>(3) <b>Calcul d'intégrales.</b> Si $G$ est une primitive quelconque, $G=F+C$, donc $G(b)-G(a)=F(b)-F(a)=\int_a^bf-0$. ∎</p></details>
<div class="exm"><b>Exemple 1 (bornes variables).</b> Si $f$ est continue, $\Phi(x)=\int_0^{x^2}f(t)\,dt$ est dérivable avec $\Phi'(x)=2x\,f(x^2)$ (composée de $F$ et $x\mapsto x^2$).</div>

<h2 class="pc-th" id="i2">2. Techniques de calcul</h2>
<div class="th"><b>Théorème 3 (intégration par parties).</b> Si $u,v$ sont de classe $C^1$ sur $[a,b]$ : $\displaystyle\int_a^bu(t)v'(t)\,dt=\big[u\,v\big]_a^b-\int_a^bu'(t)v(t)\,dt$.</div>
<div class="th"><b>Théorème 4 (changement de variable).</b> Si $\varphi$ est de classe $C^1$ sur $[a,b]$ et $f$ continue sur $\varphi([a,b])$ : $\displaystyle\int_a^bf(\varphi(t))\varphi'(t)\,dt=\int_{\varphi(a)}^{\varphi(b)}f(u)\,du$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $\varphi$ de classe $C^1$ sur $[a,b]$, $f$ continue sur $\varphi([a,b])$ ; cet ensemble est un segment (image d'un segment par une fonction continue), noté $K$.</p>
<p>(1) <b>Une primitive.</b> Par le théorème fondamental, $f$ admet sur l'intervalle $K$ une primitive $F$ (de classe $C^1$).</p>
<p>(2) <b>Dérivée de la composée.</b> $F\circ\varphi$ est dérivable sur $[a,b]$ et $(F\circ\varphi)'=F'(\varphi)\,\varphi'=f(\varphi)\varphi'$, fonction continue.</p>
<p>(3) <b>Calcul.</b> Par le théorème fondamental appliqué à la primitive $F\circ\varphi$ : $\int_a^bf(\varphi(t))\varphi'(t)\,dt=F(\varphi(b))-F(\varphi(a))$. Et, appliqué à $F$ sur $K$ : $\int_{\varphi(a)}^{\varphi(b)}f(u)\,du=F(\varphi(b))-F(\varphi(a))$ (y compris si $\varphi(b)<\varphi(a)$). Les deux membres sont égaux. ∎</p></details>
<div class="exm"><b>Exemple 2.</b> $\int_0^1xe^x\,dx=[xe^x]_0^1-\int_0^1e^x\,dx=e-(e-1)=1$ ✓. $\int_0^{\pi/2}\sin^2t\,dt=\int_0^{\pi/2}\frac{1-\cos2t}2dt=\frac\pi4$ (linéarisation). $\int_0^1\frac{dt}{1+t^2}=\arctan1=\frac\pi4$.</div>
<div class="th"><b>Formules de primitives.</b> $\int\frac{u'}u=\ln|u|$ ; $\int u'u^\alpha=\frac{u^{\alpha+1}}{\alpha+1}$ ($\alpha\ne-1$) ; $\int\frac{u'}{1+u^2}=\arctan u$ ; $\int\frac1{\sqrt{1-t^2}}=\arcsin t$ ; $\int\tan=-\ln|\cos|$ ; $\int\frac{dt}{t^2-a^2}=\frac1{2a}\ln\Big|\frac{t-a}{t+a}\Big|$.</div>

<h2 class="pc-th" id="i3">3. Sommes de Riemann</h2>
<div class="th"><b>Théorème 5.</b> Si $f$ est continue sur $[a,b]$, $S_n=\frac{b-a}n\sum_{k=1}^nf\big(a+k\frac{b-a}n\big)\to\int_a^bf$. Si $f$ est de classe $C^1$ avec $|f'|\le M$ : $\big|S_n-\int_a^bf\big|\le\frac{M(b-a)^2}{2n}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Notations.</b> $\delta=\frac{b-a}n$, $x_k=a+k\delta$, de sorte que $S_n=\delta\sum_{k=1}^nf(x_k)=\sum_{k=1}^n\int_{x_{k-1}}^{x_k}f(x_k)\,dt$ et, par Chasles, $\int_a^bf=\sum_{k=1}^n\int_{x_{k-1}}^{x_k}f(t)\,dt$. Donc $S_n-\int_a^bf=\sum_{k=1}^n\int_{x_{k-1}}^{x_k}\big(f(x_k)-f(t)\big)dt$.</p>
<p>(1) <b>Cas $f$ continue.</b> $f$ est continue sur un segment, donc uniformément continue (théorème de Heine) : pour $\varepsilon>0$ il existe $\eta>0$ tel que $|s-t|\le\eta\Rightarrow|f(s)-f(t)|\le\varepsilon$. Si $\delta\le\eta$, chaque $\big|\int_{x_{k-1}}^{x_k}(f(x_k)-f(t))\,dt\big|\le\varepsilon\delta$, donc $\big|S_n-\int_a^bf\big|\le n\varepsilon\delta=\varepsilon(b-a)$ pour $n$ assez grand : $S_n\to\int_a^bf$.</p>
<p>(2) <b>Cas $C^1$, $|f'|\le M$.</b> Pour $t\in[x_{k-1},x_k]$, l'inégalité des accroissements finis donne $|f(x_k)-f(t)|\le M(x_k-t)$. Donc $\big|\int_{x_{k-1}}^{x_k}(f(x_k)-f(t))\,dt\big|\le M\int_{x_{k-1}}^{x_k}(x_k-t)\,dt=\frac{M\delta^2}2$.</p>
<p>(3) <b>Somme des $n$ termes.</b> $\big|S_n-\int_a^bf\big|\le n\frac{M\delta^2}2=\frac{M(b-a)^2}{2n}$. ∎</p></details>
<div class="exm"><b>Exemple 3.</b> $\sum_{k=1}^n\frac1{n+k}=\frac1n\sum_{k=1}^n\frac1{1+k/n}\to\int_0^1\frac{dx}{1+x}=\ln2$ ; $\sum_{k=1}^n\frac n{n^2+k^2}=\frac1n\sum\frac1{1+(k/n)^2}\to\int_0^1\frac{dx}{1+x^2}=\frac\pi4$. <em>Contrôle :</em> $n=500$ : $0{,}69265$ et $0{,}78490$ ✓.</div>

<h2 class="pc-th" id="i9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Calculer une primitive ou une intégrale.</b><ol>
<div class="meth"><b>Méthode 6 — Primitive de $\frac1{ax^2+bx+c}$ (trinôme).</b><ol><li>Calculer $\Delta=b^2-4ac$.</li><li>$\Delta>0$ : décomposition en éléments simples $\frac A{x-x_1}+\frac B{x-x_2}$, primitives en $\ln|\cdot|$.</li><li>$\Delta=0$ : $\frac1{a(x-x_0)^2}$, primitive $-\frac1{a(x-x_0)}$.</li><li>$\Delta<0$ : <b>forme canonique</b> $a\big[(x+\frac b{2a})^2+\frac{|\Delta|}{4a^2}\big]$ puis $\frac1{u^2+k^2}\to\frac1k\arctan\frac uk$.</li></ol><em>Exemple chiffré.</em> $\displaystyle\int_0^1\frac{dx}{x^2+x+1}$ : $\Delta=-3$, $x^2+x+1=\big(x+\frac12\big)^2+\frac34$, primitive $\frac2{\sqrt3}\arctan\frac{2x+1}{\sqrt3}$, valeur $\frac2{\sqrt3}\big(\frac\pi3-\frac\pi6\big)=\frac\pi{3\sqrt3}\approx0{,}6046$ ✓ (calcul numérique).<br><em>À éviter.</em> Écrire $\ln(x^2+x+1)$ : cela donne la primitive de $\frac{2x+1}{x^2+x+1}$, pas de $\frac1{x^2+x+1}$.</div>
<div class="meth"><b>Méthode 7 — Encadrer une intégrale ou majorer une intégrale à paramètre.</b><ol><li>Encadrer l'intégrande sur $[a,b]$ par des fonctions simples ($0\le f\le g$) ; croissance de l'intégrale : $\int f\le\int g$.</li><li>Majoration grossière : $\big|\int f\big|\le\int|f|\le M(b-a)$.</li><li>Cauchy–Schwarz : $\big(\int fg\big)^2\le\int f^2\int g^2$ (cas d'égalité : $f$ et $g$ proportionnelles).</li><li>Un encadrement par une suite de limite connue donne la limite de $I_n$ (gendarmes).</li></ol><em>Exemple chiffré.</em> $I_n=\int_0^1\frac{x^n}{1+x}dx$ : $\frac1{2(n+1)}\le I_n\le\frac1{n+1}$ (car $\frac12\le\frac1{1+x}\le1$), donc $I_n\to0$. Contrôle $n=3$ : $I_3=\frac56-\ln2\approx0{,}1402\in[0{,}125,\,0{,}25]$ ✓. Cauchy–Schwarz avec $f=x$, $g=1$ : $\big(\int_0^1x\big)^2=\frac14\le\int_0^1x^2=\frac13$ ✓.<br><em>À éviter.</em> Intégrer une inégalité $f\le g$ dont les bornes sont dans le mauvais ordre ($b<a$ renverse le sens).</div>
<div class="meth"><b>Méthode 8 — Intégrales de Wallis et puissances de $\sin$, $\cos$.</b><ol><li>$W_n=\int_0^{\pi/2}\sin^nt\,dt$ ; intégration par parties sur $\sin^{n-1}t\cdot\sin t$ : $nW_n=(n-1)W_{n-2}$.</li><li>Valeurs de départ $W_0=\frac\pi2$, $W_1=1$ ; on obtient les pairs avec $\pi$ et les impairs rationnels.</li><li>Pour $\cos^n$ : le changement $t\mapsto\frac\pi2-t$ donne la même valeur.</li><li>Pour un exposant impair isolé : écrire $\sin^{2p+1}=\sin(1-\cos^2)^p$ et poser $u=\cos t$.</li></ol><em>Exemple chiffré.</em> $W_4=\frac34W_2=\frac34\cdot\frac12\cdot\frac\pi2=\frac{3\pi}{16}$ ; $W_5=\frac45W_3=\frac45\cdot\frac23\cdot1=\frac8{15}$. Contrôle : $\frac{3\pi}{16}\approx0{,}5890$ et $\frac8{15}\approx0{,}5333$ (intégrales numériques identiques) ✓.<br><em>À éviter.</em> Appliquer $nW_n=(n-1)W_{n-2}$ pour $n=1$ (il faut $W_{-1}$) ; la récurrence commence à $n=2$.</div>
<div class="meth"><b>Méthode 9 — Exploiter une symétrie (parité, périodicité, $t\mapsto a+b-t$).</b><ol><li>Intervalle symétrique $[-a,a]$ : $f$ impaire $\Rightarrow\int=0$ ; $f$ paire $\Rightarrow\int=2\int_0^a$.</li><li>$f$ $T$-périodique : $\int_a^{a+T}f$ ne dépend pas de $a$.</li><li>Poser $t=a+b-s$ pour comparer $I=\int_a^bf(t)\,dt$ à $\int_a^bf(a+b-s)\,ds$ ; additionner les deux écritures de $I$.</li></ol><em>Exemple chiffré.</em> $I=\int_0^{\pi/2}\frac{\sin t}{\sin t+\cos t}dt$ : le changement $t\mapsto\frac\pi2-t$ donne $I=\int_0^{\pi/2}\frac{\cos s}{\sin s+\cos s}ds$ ; en additionnant, $2I=\int_0^{\pi/2}1=\frac\pi2$, $I=\frac\pi4$ ✓ ($\approx0{,}7854$ numériquement).<br><em>À éviter.</em> Utiliser la parité sur un intervalle non symétrique.</div>
<div class="meth"><b>Méthode 10 — Étudier une fonction définie par une intégrale $F(x)=\int_a^xf(t)\,dt$.</b><ol><li>Si $f$ est continue : $F$ est de classe $\mathcal C^1$ et $F'=f$ (théorème fondamental).</li><li>Signe de $F'$ : variations ; parité de $F$ selon celle de $f$ (changement $t\to-t$).</li><li>Limites : majorer l'intégrande par une fonction intégrable ou comparer à une intégrale connue.</li><li>Bornes variables $G(x)=\int_{u(x)}^{v(x)}f$ : $G'=v'f(v)-u'f(u)$.</li></ol><em>Exemple chiffré.</em> $F(x)=\int_0^xe^{-t^2}dt$ : $F'=e^{-x^2}>0$, $F$ impaire, $F(1)\approx0{,}7468$, et $F(x)\le\int_0^1dt+\int_1^{+\infty}e^{-t}dt=1+e^{-1}$, donc $F$ est majorée et $F(x)\to\frac{\sqrt\pi}2\approx0{,}8862$ en $+\infty$. Pour $G(x)=\int_x^{2x}\frac{dt}{1+t^4}$ : $G'=\frac2{1+16x^4}-\frac1{1+x^4}$.<br><em>À éviter.</em> Oublier la dérivée de la borne ($v'(x)$) dans $G'$.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'intégrande est…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>de la forme $u'u^\alpha$, $\frac{u'}u$, $u'e^u$</td><td>primitive directe (Méthode 1)</td></tr>
<tr><td>un produit polynôme × ($\sin$, $\cos$, $\exp$) ou $\ln$, $\arctan$ seul</td><td>intégration par parties (Méthode 2)</td></tr>
<tr><td>une composée avec $\sqrt\ $, $e^x$, $\cos x$</td><td>changement de variable (Méthode 3)</td></tr>
<tr><td>$\frac1{ax^2+bx+c}$</td><td>forme canonique, $\arctan$ ou éléments simples (Méthode 6)</td></tr>
<tr><td>$\sin^n$, $\cos^n$</td><td>Wallis, linéarisation (Méthode 8)</td></tr>
<tr><td>une somme $\frac1n\sum f(\frac kn)$</td><td>somme de Riemann (Méthode 4)</td></tr>
<tr><td>une suite $I_n$</td><td>monotonie, encadrement, récurrence (Méthodes 5, 7)</td></tr>
<tr><td>une symétrie apparente</td><td>parité, $t\mapsto a+b-t$ (Méthode 9)</td></tr>
</tbody></table>
<li>Reconnaître une forme $u'u^\alpha$, $\frac{u'}u$, $\frac{u'}{1+u^2}$, $u'e^u$.</li>
<li>Produit polynôme × ($\exp$, $\sin$, $\cos$) ou ($\ln$, $\arctan$) : <b>intégration par parties</b> (dériver le polynôme ou le $\ln$).</li>
<li>Fraction rationnelle : décomposition en éléments simples.</li>
<li>Fonction trigonométrique : linéariser, ou changement de variable ($t=\tan\frac x2$ en dernier recours).</li>
<li>Vérifier en dérivant le résultat.</li></ol>
<em>Exemple.</em> $\int\frac{dx}{x^2-1}=\frac12\int\Big(\frac1{x-1}-\frac1{x+1}\Big)dx=\frac12\ln\Big|\frac{x-1}{x+1}\Big|$.</div>
<div class="meth"><b>Méthode 2 — Intégration par parties.</b><ol>
<li>Choisir $u$ (ce qu'on veut dériver : $\ln$, polynôme, $\arctan$) et $v'$ (ce qu'on sait intégrer).</li>
<li>Vérifier que $u,v$ sont $C^1$ sur le segment.</li>
<li>Calculer le crochet <em>avec les bornes</em>.</li>
<li>Cas du cycle : deux IPP de suite font réapparaître l'intégrale de départ ; résoudre l'équation en l'inconnue.</li></ol>
<em>Exemple.</em> $\int_0^1\ln(1+t)dt$ : $u=\ln(1+t)$, $v=t+1$ : $[ (1+t)\ln(1+t)]_0^1-\int_0^11\,dt=2\ln2-1$.</div>
<div class="meth"><b>Méthode 3 — Changement de variable.</b><ol>
<li>Poser $u=\varphi(t)$ ; calculer $du=\varphi'(t)dt$.</li>
<li><b>Changer les bornes</b> et vérifier que $\varphi$ est $C^1$ et que $f$ est continue sur l'image.</li>
<li>Pour une bijection : $t=\varphi^{-1}(u)$.</li></ol>
<em>Exemple.</em> $\int_0^1\frac{t}{1+t^2}dt$ avec $u=t^2$ : $\frac12\int_0^1\frac{du}{1+u}=\frac12\ln2$.</div>
<div class="meth"><b>Méthode 4 — Reconnaître une somme de Riemann.</b><ol>
<li>Mettre en facteur $\frac1n$ : $\frac1n\sum f\big(\frac kn\big)$.</li>
<li>Identifier $f$ et les bornes ($k=1..n$ donne $[0,1]$).</li>
<li>Conclure : la limite est $\int_0^1f$.</li></ol>
<em>Exemple.</em> Exemple 3.</div>
<div class="meth"><b>Méthode 5 — Suites d'intégrales $I_n=\int f_n$.</b><ol>
<li>Monotonie par comparaison des intégrandes (positivité).</li>
<li>Limite par encadrement (majorer par $(b-a)\sup|f_n|$).</li>
<li>Relation de récurrence par IPP.</li></ol>
<em>Exemple.</em> $I_n=\int_0^1t^ne^t\,dt$ : $0\le I_n\le e\int_0^1t^n=\frac e{n+1}\to0$ ; IPP : $I_n=e-nI_{n-1}$, $I_0=e-1$ ; $I_1=1$ ✓.</div>

<h2 class="pc-th" id="i4">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Intégration par parties répétée</h3><p>Calculer $\int_0^{\pi}t^2\cos t\,dt$.</p>
<details><summary>Solution</summary><div>Une IPP : $[t^2\sin t]_0^\pi-2\int_0^\pi t\sin t\,dt=-2\int_0^\pi t\sin t\,dt$. Seconde IPP : $\int_0^\pi t\sin t\,dt=[-t\cos t]_0^\pi+\int_0^\pi\cos t\,dt=\pi$. Résultat : $-2\pi$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Dérivée d'une intégrale à bornes variables</h3><p>Soit $\Phi(x)=\int_x^{2x}\frac{dt}{1+t^4}$. Calculer $\Phi'$.</p>
<details><summary>Solution</summary><div>Avec $F$ primitive de $\frac1{1+t^4}$ : $\Phi(x)=F(2x)-F(x)$, d'où $\Phi'(x)=\frac2{1+16x^4}-\frac1{1+x^4}$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>3</span>Intégrales de Wallis</h3><p>Soit $W_n=\int_0^{\pi/2}\sin^nt\,dt$. Montrer $W_{n+2}=\frac{n+1}{n+2}W_n$, puis $W_nW_{n+1}=\frac\pi{2(n+1)}$, puis $W_n\sim\sqrt{\frac\pi{2n}}$.</p>
<details><summary>Solution</summary><div>IPP : $W_{n+2}=\int\sin^{n+1}t\sin t\,dt=[-\sin^{n+1}t\cos t]_0^{\pi/2}+(n+1)\int\sin^nt\cos^2t\,dt=(n+1)(W_n-W_{n+2})$, d'où $W_{n+2}=\frac{n+1}{n+2}W_n$. Alors $(n+2)W_{n+2}W_{n+1}=(n+1)W_{n+1}W_n$ : la suite $(n+1)W_nW_{n+1}$ est constante, égale à $W_0W_1=\frac\pi2$. Comme $(W_n)$ décroît ($\sin^{n+1}\le\sin^n$) et $W_{n+2}\sim W_n$, on a $W_n^2\sim W_nW_{n+1}=\frac\pi{2(n+1)}$ ✓. Contrôle : $W_5W_6=\frac8{15}\cdot\frac{5\pi}{32}=\frac\pi{12}$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>4</span>Cauchy-Schwarz intégral</h3><p>Pour $f,g$ continues sur $[a,b]$ : $\big(\int fg\big)^2\le\int f^2\int g^2$. En déduire $\big(\int_0^1\sqrt{t}\,dt\big)^2\le\frac12$.</p>
<details><summary>Solution</summary><div>Si $\int f^2=0$, $f=0$ (Proposition 1 (v)) et l'inégalité est triviale. Sinon $\int(xf+g)^2=Ax^2+2Bx+C\ge0$ pour tout $x$ avec $A=\int f^2>0$ : le discriminant est $\le0$, soit $B^2\le AC$. Avec $f=1$, $g=\sqrt t$ : $\big(\int\sqrt t\big)^2\le\int1\cdot\int t=\frac12$ ; en fait $\int\sqrt t=\frac23$ et $\frac49\le\frac12$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Une intégrale de Euler</h3><p>Montrer $\int_0^{\pi/2}\ln(\sin t)\,dt=-\frac\pi2\ln2$ (l'intégrale converge car $\ln\sin t\sim\ln t$ en $0$).</p>
<details><summary>Solution</summary><div>Soit $I=\int_0^{\pi/2}\ln\sin t\,dt$. Le changement $t\to\frac\pi2-t$ donne $I=\int\ln\cos t$, donc $2I=\int\ln(\sin t\cos t)=\int\ln\frac{\sin2t}2=-\frac\pi2\ln2+\int_0^{\pi/2}\ln\sin2t\,dt$. Avec $u=2t$ : $\int_0^{\pi/2}\ln\sin2t\,dt=\frac12\int_0^\pi\ln\sin u\,du=\frac12\cdot2I=I$ (symétrie de $\sin$ autour de $\frac\pi2$). Donc $2I=-\frac\pi2\ln2+I$, soit $I=-\frac\pi2\ln2$ ✓ ($\approx-1{,}0888$).</div></details></div>

<h2 class="pc-th" id="ip">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$\int fg=\int f\cdot\int g$</td><td>Pas de formule ; seule la linéarité : $\int(f+g)=\int f+\int g$.</td></tr>
<tr><td>$\int_{-1}^1\frac{dx}x=\ln|1|-\ln|-1|=0$</td><td>$\frac1x$ n'est pas continue en $0$ : l'intégrale n'existe pas (forme impropre divergente).</td></tr>
<tr><td>$\int_a^bf=0\Rightarrow f=0$</td><td>Seulement si $f$ est <em>continue de signe constant</em> ; $\int_{-1}^1x\,dx=0$.</td></tr>
<tr><td>Changement de variable sans changer les bornes</td><td>Les bornes se transforment : $u=\varphi(t)$, bornes $\varphi(a),\varphi(b)$.</td></tr>
<tr><td>$\sqrt{\int f^2}=\int|f|$ ou $\int\sqrt{x^2}=\int x$</td><td>$\sqrt{x^2}=|x|$ ; Cauchy-Schwarz est une inégalité.</td></tr>
<tr><td>Oublier la constante : « la » primitive</td><td>Une primitive est définie à une constante près ; pour une intégrale définie la constante disparaît.</td></tr>
<tr><td>$\big(\int_0^{x^2}f\big)'=f(x^2)$</td><td>$=2xf(x^2)$ (dérivée de la borne).</td></tr>
<tr><td>$f\le g$ et $f\ne g\Rightarrow\int f<\int g$</td><td>Vrai si $f,g$ sont continues ; faux sinon (ex. $g=0$ sauf en un point où $g=1$ : $\int g=0=\int0$).</td></tr>
</tbody></table>

<h2 class="pc-th" id="i6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Le théorème fondamental ($F'=f$) ; $\int f=0$ et $f\ge0$ continue $\Rightarrow f=0$.</li>
<li>IPP et changement de variable (preuves par dérivation).</li>
<li>Sommes de Riemann : énoncé, preuve $C^1$, limites classiques ($\ln2$, $\frac\pi4$).</li>
<li>Wallis ; Cauchy-Schwarz intégral ; $I_n=\int t^ne^t$ par récurrence.</li>
<li>Dériver une intégrale à bornes variables.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    x = sp.symbols('x')
    assert sp.integrate(x*sp.exp(x), (x, 0, 1)) == 1 and sp.integrate(sp.sin(x)**2, (x, 0, sp.pi/2)) == sp.pi/4 and sp.integrate(1/(1 + x**2), (x, 0, 1)) == sp.pi/4
    assert sp.simplify(sp.integrate(x**2*sp.cos(x), (x, 0, sp.pi)) + 2*sp.pi) == 0
    assert sp.simplify(sp.integrate(sp.log(1 + x), (x, 0, 1)) - (2*sp.log(2) - 1)) == 0 and sp.simplify(sp.integrate(x/(1 + x**2), (x, 0, 1)) - sp.log(2)/2) == 0
    assert sp.simplify(sp.diff(sp.Rational(1, 2)*sp.log((x - 1)/(x + 1)), x) - 1/(x**2 - 1)) == 0
    assert sp.simplify(sp.diff(sp.Integral(1/(1 + sp.Symbol('t')**4), (sp.Symbol('t'), x, 2*x)).doit(), x) - (2/(1 + 16*x**4) - 1/(1 + x**4))) == 0
    n = 500
    s1 = sum(1/(n + k) for k in range(1, n + 1)); s2 = sum(n/(n*n + k*k) for k in range(1, n + 1))
    assert abs(s1 - math.log(2)) < 1e-3 and abs(s2 - math.pi/4) < 1e-3 and abs(s1 - 0.69265) < 1e-5 and abs(s2 - 0.78490) < 1e-5
    f = lambda t: 1/(1 + t); M = 1
    for n in (10, 100, 1000): assert abs(sum(f(k/n) for k in range(1, n + 1))/n - math.log(2)) <= M/(2*n) + 1e-12
    I = [math.e - 1]
    for k in range(1, 8): I.append(math.e - k*I[-1])
    assert abs(I[1] - 1) < 1e-12 and all(abs(mp.quad(lambda t, k=k: t**k*mp.e**t, [0, 1]) - I[k]) < 1e-7 for k in (1, 3, 5))
    W = lambda k: mp.quad(lambda t: mp.sin(t)**k, [0, mp.pi/2])
    assert all(abs(W(k + 2) - mp.mpf(k + 1)/(k + 2)*W(k)) < 1e-12 and abs(W(k)*W(k + 1) - mp.pi/(2*(k + 1))) < 1e-12 for k in range(0, 7))
    assert abs(W(5)*W(6) - mp.pi/12) < 1e-12
    assert abs(mp.quad(lambda t: mp.log(mp.sin(t)), [0, mp.pi/2]) + mp.pi/2*mp.log(2)) < 1e-10
    assert abs(mp.quad(lambda t: mp.sqrt(t), [0, 1]) - mp.mpf(2)/3) < 1e-10 and 4/9 <= 1/2
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    import math
    import sympy as sp
    t = sp.symbols('t')
    v = sp.integrate(1/(t**2 + t + 1), (t, 0, 1))   # M6
    assert sp.simplify(v - sp.pi/(3*sp.sqrt(3))) == 0 and abs(float(v) - 0.6046) < 1e-4
    F = 2/sp.sqrt(3)*sp.atan((2*t + 1)/sp.sqrt(3)); assert sp.simplify(sp.diff(F, t) - 1/(t**2 + t + 1)) == 0
    assert sp.simplify(sp.diff(sp.log(t**2 + t + 1), t) - (2*t + 1)/(t**2 + t + 1)) == 0
    for n in range(0, 9):   # M7
        I = sp.integrate(t**n/(1 + t), (t, 0, 1)); assert sp.Rational(1, 2*(n + 1)) <= I <= sp.Rational(1, n + 1)
    I3 = sp.integrate(t**3/(1 + t), (t, 0, 1)); assert sp.simplify(I3 - (sp.Rational(5, 6) - sp.log(2))) == 0 and 0.125 < float(I3) < 0.25 and abs(float(I3) - 0.1402) < 1e-4
    assert sp.integrate(t, (t, 0, 1))**2 == sp.Rational(1, 4) < sp.integrate(t**2, (t, 0, 1)) == sp.Rational(1, 3)
    W = lambda n: sp.integrate(sp.sin(t)**n, (t, 0, sp.pi/2))   # M8
    assert W(4) == 3*sp.pi/16 and W(5) == sp.Rational(8, 15) and W(0) == sp.pi/2 and W(1) == 1
    assert all(sp.simplify(n*W(n) - (n - 1)*W(n - 2)) == 0 for n in range(2, 9))
    assert abs(float(3*sp.pi/16) - 0.5890) < 1e-4 and abs(8/15 - 0.5333) < 1e-4
    assert sp.integrate(sp.sin(t)/(sp.sin(t) + sp.cos(t)), (t, 0, sp.pi/2)) == sp.pi/4 and abs(math.pi/4 - 0.7854) < 1e-4   # M9
    Fx = sp.Integral(sp.exp(-t**2), (t, 0, 1)); assert abs(float(Fx.evalf()) - 0.7468) < 1e-4   # M10
    assert abs(math.sqrt(math.pi)/2 - 0.8862) < 1e-4 and 1 + math.exp(-1) > math.sqrt(math.pi)/2
    x = sp.symbols('x'); G = sp.integrate(1/(1 + t**4), (t, x, 2*x))
    assert sp.simplify(sp.diff(G, x) - (2/(1 + 16*x**4) - 1/(1 + x**4))) == 0



def verifier():
    _v0()
    _verifier_meth2()
