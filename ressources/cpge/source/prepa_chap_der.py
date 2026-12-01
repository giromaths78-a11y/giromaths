# Cours CPGE « Dérivation » (MPSI / PCSI), KaTeX, verifier() (sympy) à chaque build.
import math
import sympy as sp

ID, TITRE, AN = "der", "Dérivation", 1
RESUME = "Nombre dérivé, opérations, Leibniz, Rolle, accroissements finis, monotonie, convexité, Darboux. Preuves, méthodes, pièges, exercices niveau grandes prépas."
PLAN = [("d1", "Dérivabilité et calculs"), ("d2", "Rolle, accroissements finis, monotonie"), ("d3", "Convexité"),
        ("d9", "Méthodes"), ("d4", "Exercices et série grandes prépas"), ("dp", "⚠ Pièges classiques"), ("d6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}$ ; dérivable $\Rightarrow$ continue ; Rolle : $f(a)=f(b)\Rightarrow\exists c,\ f'(c)=0$ ; TAF : $\frac{f(b)-f(a)}{b-a}=f'(c)$ ; $f'\ge0\iff f$ croissante ; $f''\ge0\iff f$ convexe $\Rightarrow$ $f$ au-dessus de ses tangentes.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="d1">1. Dérivabilité et calculs</h2>
<div class="df"><b>Définition 1.</b> $f$ est dérivable en $a$ si le taux d'accroissement $\tau(x)=\frac{f(x)-f(a)}{x-a}$ a une limite finie en $a$, notée $f'(a)$. La droite d'équation $y=f(a)+f'(a)(x-a)$ est la <b>tangente</b>. De façon équivalente : $f(a+h)=f(a)+f'(a)h+h\varepsilon(h)$ avec $\varepsilon(h)\to0$.</div>
<div class="th"><b>Proposition 2.</b> (i) $f$ dérivable en $a$ $\Rightarrow$ $f$ continue en $a$. (ii) $(f+g)'=f'+g'$ ; $(fg)'=f'g+fg'$ ; $\big(\frac fg\big)'=\frac{f'g-fg'}{g^2}$ ; $(g\circ f)'=f'\cdot g'\circ f$. (iii) Si $f$ est continue et strictement monotone sur un intervalle $I$, dérivable en $a$ avec $f'(a)\ne0$, alors $f^{-1}$ est dérivable en $b=f(a)$ avec $(f^{-1})'(b)=\frac1{f'(a)}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Notation.</b> Si $f$ est dérivable en $a$, on note $\tau_f(x)=\frac{f(x)-f(a)}{x-a}$ ($x\ne a$), de limite $f'(a)$ en $a$.</p>
<p>(i) <b>Dérivable $\Rightarrow$ continue.</b> Pour $x\ne a$, $f(x)-f(a)=\tau_f(x)(x-a)\to f'(a)\cdot0=0$ quand $x\to a$.</p>
<p>(ii-a) <b>Somme et produit.</b> La somme se dérive par linéarité de la limite. Pour le produit : $\frac{f(x)g(x)-f(a)g(a)}{x-a}=\tau_f(x)\,g(x)+f(a)\,\tau_g(x)$ (on écrit $fg(x)-fg(a)=(f(x)-f(a))g(x)+f(a)(g(x)-g(a))$). Comme $g$ est continue en $a$ d'après (i), $g(x)\to g(a)$ et le tout tend vers $f'(a)g(a)+f(a)g'(a)$.</p>
<p>(ii-b) <b>Quotient.</b> Si $g(a)\ne0$, $g$ ne s'annule pas au voisinage de $a$ (continuité), et $\frac{1/g(x)-1/g(a)}{x-a}=-\frac{\tau_g(x)}{g(x)g(a)}\to-\frac{g'(a)}{g(a)^2}$. Le quotient $\frac fg=f\cdot\frac1g$ s'obtient par la règle du produit : $\frac{f'}{g}-\frac{fg'}{g^2}=\frac{f'g-fg'}{g^2}$.</p>
<p>(ii-c) <b>Composée.</b> Soit $f$ dérivable en $a$, $g$ dérivable en $b=f(a)$. Posons $\phi(y)=\frac{g(y)-g(b)}{y-b}$ pour $y\ne b$ et $\phi(b)=g'(b)$ : $\phi$ est continue en $b$. Pour tout $x$ (que $f(x)=b$ ou non), $g(f(x))-g(f(a))=\phi(f(x))\,\big(f(x)-f(a)\big)$. Donc pour $x\ne a$, $\frac{g(f(x))-g(f(a))}{x-a}=\phi(f(x))\,\tau_f(x)$. Or $f(x)\to b$ (continuité de $f$ en $a$), donc $\phi(f(x))\to\phi(b)=g'(f(a))$, et le quotient tend vers $g'(f(a))f'(a)$.</p>
<p>(iii) <b>Réciproque.</b> Soit $f$ continue strictement monotone sur $I$ ; alors $f^{-1}$ est continue sur l'intervalle $f(I)$. Pour $y\ne b$ dans $f(I)$, posons $x=f^{-1}(y)\ne a$ ; alors $\frac{f^{-1}(y)-f^{-1}(b)}{y-b}=\frac{x-a}{f(x)-f(a)}=\frac1{\tau_f(x)}$. Quand $y\to b$, $x=f^{-1}(y)\to a$ par continuité de $f^{-1}$, avec $x\ne a$, donc $\tau_f(x)\to f'(a)\ne0$ et le quotient tend vers $\frac1{f'(a)}$. ∎</p></details>
<div class="th"><b>Théorème 3 (formule de Leibniz).</b> Si $f,g$ sont $n$ fois dérivables, $(fg)^{(n)}=\sum_{k=0}^n\binom nkf^{(k)}g^{(n-k)}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Énoncé précis.</b> Pour tout $n\in\mathbb N$ et toutes fonctions $f,g$ $n$ fois dérivables sur $I$ : $(fg)^{(n)}=\sum_{k=0}^n\binom nkf^{(k)}g^{(n-k)}$. Récurrence sur $n$.</p>
<p>(1) <b>Initialisation.</b> $n=0$ : $fg=\binom00f^{(0)}g^{(0)}$.</p>
<p>(2) <b>Hérédité.</b> Soient $f,g$ $(n+1)$ fois dérivables ; chaque terme $f^{(k)}g^{(n-k)}$ ($0\le k\le n$) est dérivable. En dérivant la formule du rang $n$ par la règle du produit : $(fg)^{(n+1)}=\sum_{k=0}^n\binom nk\big(f^{(k+1)}g^{(n-k)}+f^{(k)}g^{(n+1-k)}\big)$. Dans la première somme, on pose $j=k+1$ : $\sum_{j=1}^{n+1}\binom n{j-1}f^{(j)}g^{(n+1-j)}$ ; la seconde est $\sum_{j=0}^n\binom njf^{(j)}g^{(n+1-j)}$.</p>
<p>(3) <b>Regroupement.</b> Le coefficient de $f^{(j)}g^{(n+1-j)}$ est $\binom n{j-1}+\binom nj$ (avec $\binom n{-1}=\binom n{n+1}=0$), qui vaut $\binom{n+1}j$ par la relation de Pascal. C'est la formule au rang $n+1$. ∎</p></details>
<div class="exm"><b>Exemple 1.</b> $(x^2e^x)^{(3)}=\sum_{k=0}^2\binom3k(x^2)^{(k)}e^x=e^x(x^2+6x+6)$ (seuls $k=0,1,2$ contribuent). <em>Contrôle :</em> $\frac{d}{dx}$ de $e^x(x^2+4x+2)$ [la dérivée seconde] donne $e^x(x^2+6x+6)$ ✓.</div>

<h2 class="pc-th" id="d2">2. Rolle, accroissements finis, monotonie</h2>
<div class="th"><b>Proposition 4 (extremum local).</b> Si $f$ est dérivable en $a$ intérieur à $I$ et admet un extremum local en $a$, alors $f'(a)=0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $a$ est intérieur à $I$, $f$ dérivable en $a$ et $f$ a un maximum local en $a$ : il existe $\eta>0$ tel que $]a-\eta,a+\eta[\subset I$ et $f(x)\le f(a)$ sur cet intervalle.</p>
<p>(1) <b>À droite.</b> Pour $a<x<a+\eta$, $f(x)-f(a)\le0$ et $x-a>0$, donc $\tau(x)\le0$ ; en passant à la limite (inégalité large) quand $x\to a^+$ : $f'(a)\le0$.</p>
<p>(2) <b>À gauche.</b> Pour $a-\eta<x<a$, $f(x)-f(a)\le0$ et $x-a<0$, donc $\tau(x)\ge0$ ; quand $x\to a^-$ : $f'(a)\ge0$.</p>
<p>(3) <b>Conclusion.</b> $f'(a)=0$. Pour un minimum local, on applique ce qui précède à $-f$. ∎</p></details>
<div class="th"><b>Théorème 5 (Rolle).</b> Si $f$ est continue sur $[a,b]$, dérivable sur $]a,b[$ et $f(a)=f(b)$, il existe $c\in]a,b[$ tel que $f'(c)=0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $f$ continue sur $[a,b]$, dérivable sur $]a,b[$, $f(a)=f(b)$.</p>
<p>(1) <b>Extrema.</b> $f$ est continue sur un segment : elle atteint son maximum $M$ en un point $x_M$ et son minimum $m$ en un point $x_m$ (théorème des bornes).</p>
<p>(2) <b>Cas $M=m$.</b> $f$ est constante, donc $f'=0$ sur $]a,b[$ : tout $c\in]a,b[$ convient.</p>
<p>(3) <b>Cas $M>m$.</b> Les deux valeurs $M$ et $m$ ne peuvent pas être toutes deux égales à $f(a)=f(b)$ ; supposons $M\ne f(a)$ (sinon $m\ne f(a)$ et on raisonne avec le minimum). Alors $x_M\notin\{a,b\}$, donc $c=x_M\in]a,b[$ est intérieur. $f$ a en $c$ un maximum global, donc local, et est dérivable en $c$ : par la Proposition 4, $f'(c)=0$. ∎</p></details>
<div class="th"><b>Théorème 6 (accroissements finis, TAF).</b> Si $f$ est continue sur $[a,b]$, dérivable sur $]a,b[$, il existe $c\in]a,b[$ avec $f(b)-f(a)=f'(c)(b-a)$.
<br><b>Corollaire 7 (IAF).</b> Si $|f'|\le M$ sur $]a,b[$ alors $|f(b)-f(a)|\le M|b-a|$. <b>Corollaire 8 (monotonie).</b> Sur un intervalle, $f'\ge0\iff f$ croissante ; $f'>0\Rightarrow$ strictement croissante ; $f'=0\iff f$ constante.</div>
<details class="pf"><summary>Preuve</summary><p><b>(1) TAF.</b> Soit $\lambda=\frac{f(b)-f(a)}{b-a}$ et $g(x)=f(x)-f(a)-\lambda(x-a)$. La fonction $g$ est continue sur $[a,b]$, dérivable sur $]a,b[$, et $g(a)=0$, $g(b)=f(b)-f(a)-\lambda(b-a)=0$. Par Rolle, il existe $c\in]a,b[$ avec $g'(c)=f'(c)-\lambda=0$, soit $f(b)-f(a)=f'(c)(b-a)$.</p>
<p><b>(2) IAF.</b> Si $|f'|\le M$ sur $]a,b[$, le TAF donne $|f(b)-f(a)|=|f'(c)||b-a|\le M|b-a|$.</p>
<p><b>(3) Monotonie.</b> Soit $f$ dérivable sur un intervalle $I$. ($\Leftarrow$ pour « $f'\ge0\iff$ croissante ») Si $f$ est croissante, pour $x\ne a$ le quotient $\frac{f(x)-f(a)}{x-a}$ est $\ge0$ (numérateur et dénominateur de même signe), donc sa limite $f'(a)$ est $\ge0$. ($\Rightarrow$) Si $f'\ge0$, pour $x<y$ dans $I$ le TAF donne $c\in]x,y[$ avec $f(y)-f(x)=f'(c)(y-x)\ge0$. Si $f'>0$, la même égalité donne $f(y)-f(x)>0$ : $f$ est strictement croissante.</p>
<p><b>(4) Fonction constante.</b> Si $f$ est constante, tous les taux d'accroissement sont nuls, donc $f'=0$. Réciproquement, si $f'=0$ alors $f'\ge0$ et $-f'\ge0$, donc $f$ est croissante et décroissante : elle est constante. ∎</p></details>
<div class="th"><b>Théorème 9 (limite de la dérivée).</b> Si $f$ est continue sur $I$, dérivable sur $I\setminus\{a\}$ et $f'(x)\to\ell$ en $a$, alors $f$ est dérivable en $a$ et $f'(a)=\ell$ ($\ell$ fini).</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $f$ est continue sur l'intervalle $I$, dérivable sur $I\setminus\{a\}$, et $f'(x)\to\ell\in\mathbb R$ quand $x\to a$.</p>
<p>(1) <b>TAF sur un petit segment.</b> Pour $x\in I$, $x\ne a$, $f$ est continue sur le segment d'extrémités $a$ et $x$ et dérivable à l'intérieur : il existe $c_x$ strictement compris entre $a$ et $x$ tel que $\frac{f(x)-f(a)}{x-a}=f'(c_x)$.</p>
<p>(2) <b>Passage à la limite.</b> $|c_x-a|<|x-a|$, donc $c_x\to a$ quand $x\to a$, avec $c_x\ne a$. Par composition des limites, $f'(c_x)\to\ell$.</p>
<p>(3) <b>Conclusion.</b> Le taux d'accroissement $\frac{f(x)-f(a)}{x-a}$ tend vers $\ell$ : $f$ est dérivable en $a$ et $f'(a)=\ell$. ∎</p></details>

<h2 class="pc-th" id="d3">3. Convexité</h2>
<div class="df"><b>Définition 10.</b> $f$ est convexe sur $I$ si pour $x,y\in I$ et $\lambda\in[0,1]$ : $f(\lambda x+(1-\lambda)y)\le\lambda f(x)+(1-\lambda)f(y)$ (la corde est au-dessus de la courbe) ; concave si l'inégalité est renversée.</div>
<div class="th"><b>Théorème 11.</b> Si $f$ est dérivable, $f$ est convexe $\iff f'$ est croissante $\iff$ la courbe est au-dessus de chaque tangente : $f(x)\ge f(a)+f'(a)(x-a)$. Si $f$ est deux fois dérivable : convexe $\iff f''\ge0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Plan.</b> On établit le cycle : (A) $f$ convexe $\Rightarrow$ (B) $f'$ croissante $\Rightarrow$ (C) $f$ au-dessus de ses tangentes $\Rightarrow$ (A) ; puis l'équivalence avec $f''\ge0$.</p>
<p>(A)$\Rightarrow$(B). <b>Lemme des pentes.</b> Soient $x<y<z$ dans $I$ ; $y=\lambda x+(1-\lambda)z$ avec $\lambda=\frac{z-y}{z-x}\in]0,1[$. La convexité donne $f(y)\le\lambda f(x)+(1-\lambda)f(z)$. D'une part $f(y)-f(x)\le(1-\lambda)\big(f(z)-f(x)\big)$ avec $1-\lambda=\frac{y-x}{z-x}$, soit $\tau(x,y)\le\tau(x,z)$ où $\tau(u,v)=\frac{f(v)-f(u)}{v-u}$. D'autre part $f(z)-f(y)\ge\lambda\big(f(z)-f(x)\big)$, soit $\tau(y,z)\ge\tau(x,z)$. Ainsi $\tau(x,y)\le\tau(x,z)\le\tau(y,z)$. Pour $a<b$ dans $I$ et $a<x<b$ : $\tau(a,x)\le\tau(a,b)\le\tau(x,b)$. En faisant $x\to a^+$ puis $x\to b^-$ : $f'(a)\le\tau(a,b)\le f'(b)$. Donc $f'$ est croissante.</p>
<p>(B)$\Rightarrow$(C). <b>Tangentes.</b> Pour $x>a$, le TAF donne $c\in]a,x[$ avec $f(x)-f(a)=f'(c)(x-a)$, et $f'(c)\ge f'(a)$ car $f'$ est croissante et $c>a$ : $f(x)\ge f(a)+f'(a)(x-a)$. Pour $x<a$ : $f(a)-f(x)=f'(c)(a-x)$ avec $c\in]x,a[$ et $f'(c)\le f'(a)$, donc $f(a)-f(x)\le f'(a)(a-x)$, soit encore $f(x)\ge f(a)+f'(a)(x-a)$.</p>
<p>(C)$\Rightarrow$(A). Soient $x,y\in I$, $\lambda\in[0,1]$ et $m=\lambda x+(1-\lambda)y$. Par (C) en $m$ : $f(x)\ge f(m)+f'(m)(x-m)$ et $f(y)\ge f(m)+f'(m)(y-m)$. En multipliant par $\lambda\ge0$ et $1-\lambda\ge0$ et en additionnant : $\lambda f(x)+(1-\lambda)f(y)\ge f(m)+f'(m)\big(\lambda x+(1-\lambda)y-m\big)=f(m)$.</p>
<p><b>Deuxième dérivée.</b> Si $f$ est deux fois dérivable, $f'$ est croissante si et seulement si $f''\ge0$ (Corollaire 8 appliqué à $f'$) ; d'où « convexe $\iff f''\ge0$ ». ∎</p></details>
<div class="exm"><b>Exemple 2.</b> $e^x\ge1+x$ (tangente en $0$ de la fonction convexe $\exp$) ; $\ln(1+x)\le x$ (tangente en $0$ de $\ln(1+x)$, concave) ; $\sin x\ge\frac{2x}\pi$ sur $[0,\frac\pi2]$ ($\sin$ est concave sur $[0,\pi]$, la corde de $0$ à $\frac\pi2$ est $\frac{2x}\pi$).</div>

<h2 class="pc-th" id="d9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Étudier une fonction.</b><ol>
<div class="meth"><b>Méthode 6 — Dérivée logarithmique (produits, quotients, puissances).</b><ol><li>Vérifier que $f>0$ (ou travailler avec $|f|$, qui a la même dérivée logarithmique : $(\ln|f|)'=\frac{f'}f$).</li><li>Calculer $\ln|f|$ : les produits deviennent des sommes, les puissances des coefficients.</li><li>Dériver : $\frac{f'}f=\sum\frac{u_i'}{u_i}\times(\text{exposant})$ ; puis $f'=f\times\frac{f'}f$.</li></ol><em>Exemple chiffré.</em> $f(x)=\frac{(x-1)^2(x+2)^3}{x+3}$ : $\frac{f'}f=\frac2{x-1}+\frac3{x+2}-\frac1{x+3}$. En $x=2$ : $f(2)=\frac{1\cdot64}5=12{,}8$, $\frac{f'}f=2+\frac34-\frac15=2{,}55$, donc $f'(2)=32{,}64$ ✓ (calcul direct de $f'$ confirmé).<br><em>À éviter.</em> Appliquer la méthode en un point où $f$ s'annule : $\frac{f'}f$ n'y est pas défini.</div>
<div class="meth"><b>Méthode 7 — Inégalité des accroissements finis (majorer $|f(b)-f(a)|$).</b><ol><li>Vérifier que $f$ est continue sur $[a,b]$ et dérivable sur $]a,b[$.</li><li>Majorer $|f'|$ sur l'intervalle : $|f'|\le M$.</li><li>Conclure $|f(b)-f(a)|\le M|b-a|$ ; avec $m\le f'\le M$ : $m(b-a)\le f(b)-f(a)\le M(b-a)$.</li><li>Pour une suite $u_{n+1}=f(u_n)$ avec $|f'|\le k<1$ : $|u_n-\ell|\le k^n|u_0-\ell|$.</li></ol><em>Exemple chiffré.</em> $|\sin a-\sin b|\le|a-b|$ ($|\cos|\le1$). Pour $a,b\ge0$ : $|e^{-a}-e^{-b}|\le|a-b|$ car $|(e^{-t})'|=e^{-t}\le1$. Contrôle : $a=0{,}5$, $b=2$ : $|0{,}6065-0{,}1353|=0{,}4712\le1{,}5$ ✓. Avec $f'=\frac1{1+t}\le1$ sur $[0,+\infty[$ : $\ln(1+x)\le x$ et, sur $[1,+\infty[$, $\frac1{1+t}\le\frac12$.<br><em>À éviter.</em> Utiliser l'égalité des accroissements finis comme si $c$ était connu ; ne conserver que l'inégalité.</div>
<div class="meth"><b>Méthode 8 — Convexité et inégalités de Jensen.</b><ol><li>Montrer $f''\ge0$ sur l'intervalle (convexe) ou $\le0$ (concave).</li><li>Pour $f$ convexe : $f\big(\sum\lambda_ix_i\big)\le\sum\lambda_if(x_i)$ pour $\lambda_i\ge0$, $\sum\lambda_i=1$.</li><li>Exploiter la convexité de $\exp$, $-\ln$, $x\ln x$, $x^p$ ($p\ge1$) pour en déduire une inégalité usuelle.</li></ol><em>Exemple chiffré.</em> $f(x)=x\ln x$ : $f''=\frac1x>0$, donc $\frac{a\ln a+b\ln b}2\ge\frac{a+b}2\ln\frac{a+b}2$. Pour $a=1$, $b=3$ : gauche $\frac{3\ln3}2\approx1{,}648$, droite $2\ln2\approx1{,}386$ ✓. Avec $\ln$ concave : $\ln\frac{a+b}2\ge\frac{\ln a+\ln b}2$, soit $\frac{a+b}2\ge\sqrt{ab}$.<br><em>À éviter.</em> Appliquer Jensen avec des poids dont la somme n'est pas $1$, ou à une fonction convexe sur un intervalle qui ne contient pas tous les $x_i$.</div>
<div class="meth"><b>Méthode 9 — Tangente et position relative.</b><ol><li>Équation de la tangente en $a$ : $y=f(a)+f'(a)(x-a)$.</li><li>Poser $h(x)=f(x)-f(a)-f'(a)(x-a)$ ; $h(a)=h'(a)=0$.</li><li>Signe de $h$ : étudier $h'$, ou $h''=f''$ (convexité : la courbe est au-dessus de ses tangentes).</li></ol><em>Exemple chiffré.</em> $f=\ln$ en $a=e$ : tangente $y=1+\frac1e(x-e)=\frac xe$ ; $\ln$ concave donc $\ln x\le\frac xe$ pour $x>0$. Contrôle : $x=1$ : $0\le0{,}368$ ; $x=e$ : $1=1$ ✓ ; $x=10$ : $2{,}303\le3{,}679$ ✓.<br><em>À éviter.</em> Confondre tangente et corde (la corde relie deux points de la courbe).</div>
<div class="meth"><b>Méthode 10 — Prolonger une fonction en une fonction de classe $\mathcal C^1$.</b><ol><li>Prolonger par continuité en $a$ : $f(a)=\lim f$.</li><li>Calculer $f'$ hors de $a$ et sa limite en $a$.</li><li>Théorème de la limite de la dérivée : si $f$ est continue en $a$ et $f'(x)\to L$, alors $f$ est dérivable en $a$ avec $f'(a)=L$ (et $f'$ continue en $a$).</li></ol><em>Exemple chiffré.</em> $f(x)=\frac{\sin x}x$, $f(0)=1$ : $f'(x)=\frac{x\cos x-\sin x}{x^2}\to0$ en $0$ (car $x\cos x-\sin x\sim-\frac{x^3}3$), donc $f'(0)=0$ et $f\in\mathcal C^1$. Contrôle : $x=0{,}1$ : $f'=\frac{0{,}0995004-0{,}0998334}{0{,}01}\approx-0{,}0333$ (de l'ordre de $-\frac x3$) ✓.<br><em>À éviter.</em> Appliquer le théorème sans la continuité de $f$ en $a$ ; ou croire que la dérivée en $a$ existe quand $f'$ n'a pas de limite (par exemple $x^2\sin\frac1x$).</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>les variations, les extrema</td><td>$f'$, signe, tableau (Méthode 1)</td></tr>
<tr><td>une inégalité entre fonctions</td><td>étude de $h=f-g$ (Méthode 2) ou convexité (Méthodes 8, 9)</td></tr>
<tr><td>« il existe $c$ tel que… »</td><td>Rolle ou TAF (Méthode 3)</td></tr>
<tr><td>majorer $|f(b)-f(a)|$, étudier une suite $u_{n+1}=f(u_n)$</td><td>inégalité des accroissements finis (Méthode 7)</td></tr>
<tr><td>dériver un produit de nombreux facteurs</td><td>dérivée logarithmique (Méthode 6)</td></tr>
<tr><td>$f^{(n)}$</td><td>Leibniz, récurrence (Méthode 4)</td></tr>
<tr><td>dérivabilité en un point, prolongement</td><td>taux d'accroissement ; limite de $f'$ (Méthodes 5, 10)</td></tr>
</tbody></table>
<li>Domaine, parité/périodicité (réduction).</li>
<li>Dérivée : la factoriser pour en lire le signe.</li>
<li>Tableau de variations avec les limites aux bornes.</li>
<li>Asymptotes, branches infinies ; points particuliers (extrema, inflexions via $f''$).</li></ol>
<em>Exemple.</em> $f(x)=xe^{-x}$ : $f'(x)=(1-x)e^{-x}$, maximum $f(1)=\frac1e$, $f\to0$ en $+\infty$ et $-\infty$ en $-\infty$.</div>
<div class="meth"><b>Méthode 2 — Démontrer une inégalité par étude de fonction.</b><ol>
<li>Poser $g=$ différence (ou $f(x)-\text{minorant}$) et se ramener à $g\ge0$.</li>
<li>Dériver, étudier les variations, repérer le minimum.</li>
<li>Si $g'$ est compliquée, dériver encore ou utiliser la convexité (tangente).</li></ol>
<em>Exemple.</em> $x-\frac{x^2}2\le\ln(1+x)\le x$ pour $x\ge0$ : $g(x)=\ln(1+x)-x+\frac{x^2}2$ a pour dérivée $\frac{x^2}{1+x}\ge0$ et $g(0)=0$.</div>
<div class="meth"><b>Méthode 3 — Utiliser Rolle ou le TAF.</b><ol>
<li>Chercher une fonction auxiliaire $g$ construite pour que $g(a)=g(b)$.</li>
<li>Vérifier continuité sur le segment et dérivabilité à l'intérieur.</li>
<li>Pour borner une différence : IAF avec $M=\sup|f'|$.</li></ol>
<em>Exemple.</em> $|\sin a-\sin b|\le|a-b|$ car $|\cos|\le1$ ; encadrement $\frac x{1+x}\le\ln(1+x)\le x$ par TAF sur $[1,1+x]$ pour $\ln$.</div>
<div class="meth"><b>Méthode 4 — Dériver $n$ fois.</b><ol>
<li>Produit : formule de Leibniz (si l'un des facteurs est polynôme, seuls peu de termes survivent).</li>
<li>Sinon calculer $f',f'',f'''$, conjecturer, démontrer par <b>récurrence</b>.</li></ol>
<em>Exemple.</em> $\big(\sin x\big)^{(n)}=\sin\big(x+\frac{n\pi}2\big)$ (récurrence : dériver $\sin(x+\frac{n\pi}2)$ donne $\cos(\ldots)=\sin(x+\frac{(n+1)\pi}2)$).</div>
<div class="meth"><b>Méthode 5 — Dérivabilité en un point.</b><ol>
<li>Écrire le taux d'accroissement et chercher sa limite.</li>
<li>Pour une fonction définie par morceaux : limites à gauche et à droite du taux.</li>
<li>Théorème de la limite de la dérivée si $f$ est continue et $f'$ a une limite.</li></ol>
<em>Exemple.</em> $f(x)=x^2\sin\frac1x$, $f(0)=0$ : $\frac{f(x)}x=x\sin\frac1x\to0$ donc $f'(0)=0$ ; mais $f'(x)=2x\sin\frac1x-\cos\frac1x$ n'a pas de limite en $0$ : $f'$ n'est pas continue.</div>

<h2 class="pc-th" id="d4">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Unicité d'une racine</h3><p>Montrer que $x^3+x-1=0$ a une seule racine réelle.</p>
<details><summary>Solution</summary><div>$f'(x)=3x^2+1>0$ : $f$ est strictement croissante et continue, de limites $\mp\infty$ : une seule racine (TVI + monotonie). Contrôle : $f(0)=-1$, $f(1)=1$, racine $\approx0{,}682$ ✓. (Par Rolle : deux racines imposeraient $f'$ nulle quelque part.)</div></details></div>
<div class="pc-ex"><h3><span>2</span>Encadrement par le TAF</h3><p>Pour $x>0$, montrer $\frac x{1+x}<\ln(1+x)<x$.</p>
<details><summary>Solution</summary><div>TAF pour $\ln$ sur $[1,1+x]$ : $\ln(1+x)-\ln1=\frac x c$ avec $c\in]1,1+x[$, donc $\frac x{1+x}<\frac xc<x$ ✓. Contrôle $x=1$ : $0{,}5<0{,}693<1$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>3</span>Théorème de Darboux</h3><p>Si $f$ est dérivable sur $[a,b]$ et $f'(a)<y<f'(b)$, montrer qu'il existe $c\in]a,b[$ avec $f'(c)=y$.</p>
<details><summary>Solution</summary><div>$g(x)=f(x)-yx$ est dérivable avec $g'(a)<0<g'(b)$. $g$ atteint son minimum sur $[a,b]$ ; il n'est pas en $a$ (car $g'(a)<0$ : $g$ décroît juste après $a$) ni en $b$ (car $g'(b)>0$ : $g$ est plus petite juste avant $b$). Le minimum est donc en un point intérieur $c$ avec $g'(c)=0$, c'est-à-dire $f'(c)=y$ ✓. Une dérivée vérifie donc le TVI sans être continue.</div></details></div>
<div class="pc-ex"><h3><span>4</span>Équation fonctionnelle exponentielle</h3><p>Soit $f:\mathbb R\to\mathbb R$ dérivable, non nulle, avec $f(x+y)=f(x)f(y)$. Montrer que $f(x)=e^{kx}$ avec $k=f'(0)$.</p>
<details><summary>Solution</summary><div>$f(0)=f(0)^2$ et $f\not\equiv0$ donnent $f(0)=1$. En dérivant par rapport à $y$ en $y=0$ : $f'(x)=f(x)f'(0)=kf(x)$. Alors $\big(f(x)e^{-kx}\big)'=(f'-kf)e^{-kx}=0$ : $fe^{-k\cdot}$ est constante égale à $f(0)=1$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Rolle sur $\mathbb R$</h3><p>Soit $f:\mathbb R\to\mathbb R$ dérivable avec $f(x)\to0$ en $+\infty$ et en $-\infty$. Montrer que $f'$ s'annule.</p>
<details><summary>Solution</summary><div>Si $f\equiv0$ c'est clair. Sinon soit $x_0$ avec $f(x_0)\ne0$, par exemple $f(x_0)>0$. Il existe $A$ tel que $f(x)<\frac{f(x_0)}2$ pour $|x|\ge A$ ; sur $[-A,A]$ (qui contient $x_0$), $f$ atteint son maximum, qui est $\ge f(x_0)>\frac{f(x_0)}2$ : il est atteint en un point intérieur (car en $\pm A$, $f<\frac{f(x_0)}2$), où $f'=0$ ✓.</div></details></div>

<h2 class="pc-th" id="dp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$f'(a)=0\Rightarrow$ extremum en $a$</td><td>Réciproque fausse : $x^3$ en $0$ (point d'inflexion). Condition nécessaire seulement, et en un point <em>intérieur</em>.</td></tr>
<tr><td>$f$ strictement croissante $\Rightarrow f'>0$</td><td>Seulement $f'\ge0$ : $x^3$ est strictement croissante et $f'(0)=0$.</td></tr>
<tr><td>$f$ dérivable $\Rightarrow f'$ continue</td><td>$x^2\sin\frac1x$ : dérivable partout, $f'$ non continue en $0$.</td></tr>
<tr><td>Rolle sans continuité sur $[a,b]$</td><td>$f(x)=x$ sur $[0,1[$ et $f(1)=0$ : $f(0)=f(1)$ mais $f'\ne0$.</td></tr>
<tr><td>TAF pour $f:\mathbb R\to\mathbb C$</td><td>Faux : $e^{it}$ sur $[0,2\pi]$ ($f(0)=f(2\pi)$ mais $f'\ne0$) ; on a seulement l'inégalité des accroissements finis.</td></tr>
<tr><td>On peut dériver une inégalité</td><td>Non : $x\le x^2+1$ mais $1\not\le2x$ en $x=0$ ; on <em>intègre</em> une inégalité entre fonctions.</td></tr>
<tr><td>$(fg)'=f'g'$</td><td>$(fg)'=f'g+fg'$.</td></tr>
<tr><td>$f''(a)=0\Rightarrow$ inflexion</td><td>Il faut un changement de signe : $x^4$ a $f''(0)=0$ sans inflexion.</td></tr>
</tbody></table>

<h2 class="pc-th" id="d6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Dérivable $\Rightarrow$ continue ; dérivée d'un produit et d'une composée.</li>
<li>Rolle (via bornes et extremum local) puis TAF, IAF, monotonie.</li>
<li>Leibniz par récurrence ; convexité $\Rightarrow$ au-dessus des tangentes.</li>
<li>Étudier une fonction et prouver une inégalité par étude de fonction.</li>
<li>Darboux ; théorème de la limite de la dérivée.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    x = sp.symbols('x')
    assert sp.simplify(sp.diff(x**2*sp.exp(x), x, 3) - sp.exp(x)*(x**2 + 6*x + 6)) == 0
    assert sp.simplify(sp.diff(sp.exp(x)*(x**2 + 4*x + 2), x) - sp.exp(x)*(x**2 + 6*x + 6)) == 0 and sp.simplify(sp.diff(x**2*sp.exp(x), x, 2) - sp.exp(x)*(x**2 + 4*x + 2)) == 0
    assert sp.simplify(sp.diff(x*sp.exp(-x), x) - (1 - x)*sp.exp(-x)) == 0
    g = sp.log(1 + x) - x + x**2/2; assert sp.simplify(sp.diff(g, x) - x**2/(1 + x)) == 0
    for n in range(0, 9): assert sp.simplify(sp.diff(sp.sin(x), x, n) - sp.sin(x + n*sp.pi/2)) == 0
    f = x**2*sp.sin(1/x); assert sp.simplify(sp.diff(f, x) - (2*x*sp.sin(1/x) - sp.cos(1/x))) == 0
    assert sp.limit(x*sp.sin(1/x), x, 0) == 0
    assert sp.diff(x**3 + x - 1, x) == 3*x**2 + 1
    r = sp.nsolve(x**3 + x - 1, x, 0.7); assert abs(r - 0.6823278) < 1e-6
    for t in (0.2, 1.0, 5.0): assert t/(1 + t) < math.log(1 + t) < t
    assert 1/2 < math.log(2) < 1
    for t in [i*math.pi/2/200 for i in range(201)]: assert math.sin(t) >= 2*t/math.pi - 1e-12 and math.exp(t) >= 1 + t
    for t in (-0.9, -0.1, 0.5, 3.0): assert math.log(1 + t) <= t
    for a, b in ((0.3, 2.9), (-4.0, 1.1)): assert abs(math.sin(a) - math.sin(b)) <= abs(a - b)
    assert x**4 and sp.diff(x**4, x, 2).subs(x, 0) == 0 and all(sp.diff(x**4, x, 2).subs(x, t) >= 0 for t in (-1, 1))
    import cmath
    assert abs(cmath.exp(2j*math.pi) - 1) < 1e-12
    k = 0.7; F = lambda t: math.exp(k*t); assert abs(F(1.2 + 0.4) - F(1.2)*F(0.4)) < 1e-12
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    import math
    import sympy as sp
    x = sp.symbols('x')
    f = (x - 1)**2*(x + 2)**3/(x + 3)   # M6
    assert sp.simplify(sp.diff(f, x)/f - (2/(x - 1) + 3/(x + 2) - 1/(x + 3))) == 0
    assert f.subs(x, 2) == sp.Rational(64, 5) and sp.diff(f, x).subs(x, 2) == sp.Rational(3264, 100) == sp.Rational(64, 5)*sp.Rational(255, 100)
    assert 2 + sp.Rational(3, 4) - sp.Rational(1, 5) == sp.Rational(255, 100)
    for a, b in ((0.5, 2.0), (0.0, 3.0), (1.2, 1.3)):   # M7
        assert abs(math.sin(a) - math.sin(b)) <= abs(a - b) and abs(math.exp(-a) - math.exp(-b)) <= abs(a - b)
    assert abs(abs(math.exp(-.5) - math.exp(-2)) - 0.4712) < 1e-4 and abs(math.exp(-.5) - 0.6065) < 1e-4 and abs(math.exp(-2) - 0.1353) < 1e-4
    assert all(math.log(1 + t) <= t for t in (0, .1, 1, 5)) and all(1/(1 + t) <= .5 for t in (1, 2, 9))
    h = lambda t: t*math.log(t)   # M8
    assert sp.diff(x*sp.log(x), x, 2) == 1/x
    for a, b in ((1, 3), (.2, 5), (2, 2.5)): assert (h(a) + h(b))/2 >= h((a + b)/2)
    assert abs(1.5*math.log(3) - 1.6479) < 1e-3 and abs(2*math.log(2) - 1.3863) < 1e-3
    for a, b in ((1, 3), (.5, 7)): assert math.log((a + b)/2) >= (math.log(a) + math.log(b))/2 and (a + b)/2 >= math.sqrt(a*b)
    for t in (1, math.e, 10, .3): assert math.log(t) <= t/math.e + 1e-15
    assert abs(math.log(10) - 2.3026) < 1e-3 and abs(10/math.e - 3.6788) < 1e-3
    g = sp.sin(x)/x   # M10
    assert sp.limit(sp.diff(g, x), x, 0) == 0 and sp.limit(sp.diff(g, x), x, 0, '+') == 0
    assert sp.limit((sp.x*sp.cos(x) - sp.sin(x))/x**3, x, 0) == -sp.Rational(1, 3) if False else sp.limit((x*sp.cos(x) - sp.sin(x))/x**3, x, 0) == -sp.Rational(1, 3)
    d = (0.1*math.cos(0.1) - math.sin(0.1))/0.01; assert abs(d + 0.0333) < 1e-3 and abs(0.1*math.cos(.1) - 0.0995004) < 1e-7 and abs(math.sin(.1) - 0.0998334) < 1e-7



def verifier():
    _v0()
    _verifier_meth2()
