# Cours CPGE « Équations différentielles linéaires » (MPSI / PCSI), KaTeX, verifier() (sympy) à chaque build.
import math
import sympy as sp

ID, TITRE, AN = "ed", "Équations différentielles linéaires", 1
RESUME = "Ordre 1 (variation de la constante), ordre 2 à coefficients constants, second membres exponentielle-polynôme et trigonométriques, Cauchy, recollement. Preuves, 10 méthodes, pièges, exercices niveau grandes prépas."
PLAN = [("g1", "Équations linéaires d'ordre 1"), ("g2", "Ordre 2 à coefficients constants"), ("g3", "Second membre et structure"),
        ("g9", "Méthodes"), ("g5", "Exercices et série grandes prépas"), ("gp", "⚠ Pièges classiques"), ("g6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> Ordre 1 : $y'+ay=b$ a pour solutions $y_p+Ce^{-A}$ ($A'=a$). Ordre 2 : $y''+ay'+by=f$ ; équation caractéristique $r^2+ar+b=0$ ; solutions homogènes $\lambda e^{r_1x}+\mu e^{r_2x}$, $(\lambda+\mu x)e^{rx}$, $e^{\alpha x}(\lambda\cos\beta x+\mu\sin\beta x)$. Second membre $e^{\lambda x}P$ : solution particulière $e^{\lambda x}Q$ avec $\deg Q=\deg P+m$ ($m$ = multiplicité de $\lambda$). Un problème de Cauchy a une solution <b>unique</b>.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="g1">1. Équations linéaires d'ordre 1</h2>
<div class="df"><b>Définition 1.</b> Soient $a,b$ continues sur un intervalle $I$. L'équation $(E)\ :\ y'+a(x)y=b(x)$ est <b>linéaire du premier ordre</b> ; l'équation <b>homogène associée</b> est $(H)\ :\ y'+a(x)y=0$. Une solution est une fonction $y$ dérivable sur $I$ qui vérifie $(E)$ en tout point de $I$.</div>
<div class="th"><b>Théorème 2.</b> Soit $A$ une primitive de $a$ sur $I$. (i) Les solutions de $(H)$ sont les $y=Ce^{-A(x)}$, $C\in\mathbb K$ ($\mathbb K=\mathbb R$ ou $\mathbb C$). (ii) Les solutions de $(E)$ sont $y=y_p+Ce^{-A}$ où $y_p$ est une solution particulière. (iii) <b>Cauchy</b> : pour $x_0\in I$ et $y_0\in\mathbb K$, il existe une unique solution de $(E)$ avec $y(x_0)=y_0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $I$ intervalle de $\mathbb R$ ; $a,b:I\to\mathbb K$ continues ; $(E)\ :\ y'+ay=b$ et $(H)\ :\ y'+ay=0$, d'inconnue $y$ dérivable sur $I$. Comme $a$ est continue sur l'intervalle $I$, elle y admet une primitive $A$.</p>
<p>(1) <b>Une identité.</b> Pour $y$ dérivable, $(ye^{A})'=y'e^{A}+yA'e^{A}=(y'+ay)e^{A}$, car $A'=a$ (dérivée d'un produit et d'une composée).</p>
<p>(2) <b>Ramener à une primitive.</b> $e^{A}$ ne s'annule jamais ; donc, d'après (1), $y$ vérifie $(E)$ $\iff$ $(ye^{A})'=be^{A}$.</p>
<p>(3) <b>Existence et forme des solutions de $(E)$.</b> $be^{A}$ est continue sur $I$ ; elle admet donc une primitive $G$. Deux primitives d'une même fonction sur un <i>intervalle</i> diffèrent d'une constante. Ainsi $(ye^{A})'=be^{A}\iff ye^{A}=G+C$ avec $C\in\mathbb K$, c'est-à-dire $y=e^{-A}(G+C)$. Les solutions de $(E)$ existent donc et sont exactement ces fonctions.</p>
<p>(i) <b>Cas $b=0$.</b> On peut prendre $G=0$ : les solutions de $(H)$ sont les $y=Ce^{-A}$, $C\in\mathbb K$.</p>
<p>(ii) <b>Structure.</b> Soit $y_p$ une solution de $(E)$. Par linéarité de la dérivation, $y$ résout $(E)$ $\iff$ $(y-y_p)'+a(y-y_p)=b-b=0$ $\iff$ $y-y_p$ résout $(H)$ $\iff$ $y=y_p+Ce^{-A}$ d'après (i).</p>
<p>(iii) <b>Cauchy.</b> Soit $x_0\in I$, $y_0\in\mathbb K$. D'après (ii), $y(x_0)=y_p(x_0)+Ce^{-A(x_0)}$ ; l'équation $y(x_0)=y_0$ équivaut à $C=(y_0-y_p(x_0))\,e^{A(x_0)}$, valeur unique. Il y a donc une et une seule solution de $(E)$ avec $y(x_0)=y_0$. ∎</p></details>
<div class="th"><b>Méthode de variation de la constante (Théorème 3).</b> Si $y_h=e^{-A}$ est une solution non nulle de $(H)$, on cherche $y=\lambda(x)y_h$ avec $\lambda$ dérivable. Alors $y'+ay=\lambda'y_h$, et $(E)$ équivaut à $\lambda'=\frac b{y_h}=be^{A}$ : $\lambda=\int be^A+C$.</div>
<div class="exm"><b>Exemple 1.</b> $y'+2y=x$ : $y_h=e^{-2x}$ ; on cherche $y_p=ax+b$ : $2ax+(a+2b)=x$ donne $a=\frac12$, $b=-\frac14$. Solutions : $y=Ce^{-2x}+\frac x2-\frac14$ ; avec $y(0)=1$ : $C=\frac54$. <em>Contrôle :</em> $y=\frac54e^{-2x}+\frac x2-\frac14$ donne $y'+2y=-\frac52e^{-2x}+\frac12+\frac52e^{-2x}+x-\frac12=x$ ✓.</div>
<div class="exm"><b>Exemple 2 (variation de la constante).</b> $y'+\frac yx=e^x$ sur $]0,+\infty[$ : $y_h=\frac1x$, $y=\frac{\lambda(x)}x$, $\lambda'=xe^x$, $\lambda=(x-1)e^x+K$ (intégration par parties). Solutions : $y=\frac{(x-1)e^x+K}x$. <em>Contrôle :</em> $\frac{d}{dx}\frac{(x-1)e^x}x=\frac{xe^x\cdot x-(x-1)e^x}{x^2}=\frac{(x^2-x+1)e^x}{x^2}$ et $\frac yx=\frac{(x-1)e^x}{x^2}$ : somme $\frac{x^2e^x}{x^2}=e^x$ ✓.</div>

<h2 class="pc-th" id="g2">2. Ordre 2 à coefficients constants</h2>
<div class="df"><b>Définition 4.</b> Soient $a,b\in\mathbb K$ et $f$ continue sur $I$. L'équation $(E_2)\ :\ y''+ay'+by=f$ est linéaire du second ordre à coefficients constants ; $(H_2)$ désigne $y''+ay'+by=0$ ; son <b>polynôme caractéristique</b> est $\chi(r)=r^2+ar+b$.</div>
<div class="th"><b>Théorème 5 (solutions homogènes).</b> Les solutions de $(H_2)$ sur $\mathbb R$ sont :
<br>• $\chi$ a deux racines distinctes $r_1\ne r_2$ dans $\mathbb K$ : $y=\lambda e^{r_1x}+\mu e^{r_2x}$ ;
<br>• $\chi$ a une racine double $r$ : $y=(\lambda+\mu x)e^{rx}$ ;
<br>• $\mathbb K=\mathbb R$ et $\chi$ a deux racines complexes conjuguées $\alpha\pm i\beta$ ($\beta\ne0$) : $y=e^{\alpha x}(\lambda\cos\beta x+\mu\sin\beta x)$ ;
<br>avec $\lambda,\mu\in\mathbb K$ <b>quelconques</b>. <b>Cauchy</b> : pour $x_0\in\mathbb R$ et $(y_0,y_1)\in\mathbb K^2$, il existe une unique solution avec $y(x_0)=y_0$ et $y'(x_0)=y_1$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $a,b\in\mathbb K$ constants, $\chi(r)=r^2+ar+b$, $(H_2)\ :\ y''+ay'+by=0$ pour $y:\mathbb R\to\mathbb K$ deux fois dérivable. Une fonction à valeurs réelles est aussi à valeurs complexes ; on étudie d'abord les solutions complexes.</p>
<p>(1) <b>Factorisation.</b> Sur $\mathbb C$, $\chi$ est scindé : $\chi=(r-r_1)(r-r_2)$, avec $r_1+r_2=-a$ et $r_1r_2=b$. Posons $z=y'-r_2y$. Alors $z'-r_1z=y''-(r_1+r_2)y'+r_1r_2y=y''+ay'+by$. Donc $y$ résout $(H_2)$ $\iff$ $z'=r_1z$.</p>
<p>(2) <b>Première intégration.</b> D'après le théorème 2 (avec $a=-r_1$ constant, $b=0$), $z'=r_1z\iff z=Ce^{r_1x}$, $C\in\mathbb C$. Donc $y$ résout $(H_2)$ $\iff$ il existe $C\in\mathbb C$ tel que $y'-r_2y=Ce^{r_1x}$.</p>
<p>(3) <b>Cas $r_1\ne r_2$.</b> La fonction $\frac C{r_1-r_2}e^{r_1x}$ est solution particulière de $y'-r_2y=Ce^{r_1x}$ (sa dérivée vaut $\frac{r_1C}{r_1-r_2}e^{r_1x}$, et $\frac{r_1C}{r_1-r_2}-\frac{r_2C}{r_1-r_2}=C$). Par le théorème 2(ii), $y=\frac C{r_1-r_2}e^{r_1x}+\mu e^{r_2x}$, $\mu\in\mathbb C$. Comme $C$ décrit $\mathbb C$, $\lambda=\frac C{r_1-r_2}$ aussi : les solutions sont exactement les $\lambda e^{r_1x}+\mu e^{r_2x}$, $(\lambda,\mu)\in\mathbb C^2$ quelconque.</p>
<p>(4) <b>Cas $r_1=r_2=r$.</b> $y'-ry=Ce^{rx}\iff(ye^{-rx})'=C\iff ye^{-rx}=Cx+\mu$ (deux primitives sur un intervalle diffèrent d'une constante). Les solutions sont donc les $(\lambda+\mu x)e^{rx}$, $(\lambda,\mu)\in\mathbb C^2$ quelconque (avec $\lambda=\mu'$, $\mu=C$).</p>
<p>(5) <b>Cas réel, $\Delta<0$.</b> Ici $a,b\in\mathbb R$ et $r_{1,2}=\alpha\pm i\beta$ avec $\beta\ne0$ réel. D'après (3), une solution complexe est $y=e^{\alpha x}(\lambda_1e^{i\beta x}+\mu_1e^{-i\beta x})=e^{\alpha x}(\lambda\cos\beta x+\mu\sin\beta x)$ avec $\lambda=\lambda_1+\mu_1$ et $\mu=i(\lambda_1-\mu_1)$ (formules d'Euler) ; réciproquement toute telle fonction, avec $(\lambda,\mu)\in\mathbb C^2$, est solution (prendre $\lambda_1=\frac{\lambda-i\mu}2$, $\mu_1=\frac{\lambda+i\mu}2$). Si $y$ est de plus à valeurs réelles : $y(0)=\lambda$ est réel, et $y'(0)=\alpha\lambda+\beta\mu$ est réel, donc $\mu=\frac{y'(0)-\alpha\lambda}{\beta}$ est réel. Réciproquement, avec $\lambda,\mu$ réels, la fonction est réelle. Les solutions réelles sont donc exactement les $e^{\alpha x}(\lambda\cos\beta x+\mu\sin\beta x)$ avec $\lambda,\mu\in\mathbb R$.</p>
<p>(6) <b>Problème de Cauchy.</b> Dans chacun des trois cas, les solutions sont paramétrées par $(\lambda,\mu)\in\mathbb K^2$ et $(y(x_0),y'(x_0))$ s'écrit comme une application linéaire de $(\lambda,\mu)$, de déterminant :<br>
cas 1 : $\begin{vmatrix}e^{r_1x_0}&e^{r_2x_0}\\ r_1e^{r_1x_0}&r_2e^{r_2x_0}\end{vmatrix}=(r_2-r_1)e^{(r_1+r_2)x_0}\ne0$ ;<br>
cas 2 : $\begin{vmatrix}e^{rx_0}&x_0e^{rx_0}\\ re^{rx_0}&(1+rx_0)e^{rx_0}\end{vmatrix}=e^{2rx_0}\ne0$ ;<br>
cas 3 : avec $c=\cos\beta x_0$, $s=\sin\beta x_0$, $y'(x)=e^{\alpha x}\big((\alpha\lambda+\beta\mu)\cos\beta x+(\alpha\mu-\beta\lambda)\sin\beta x\big)$ et le déterminant vaut $e^{2\alpha x_0}\big(c(\alpha s+\beta c)-s(\alpha c-\beta s)\big)=\beta e^{2\alpha x_0}\ne0$.</p>
<p><b>Conclusion.</b> Le système est de Cramer : pour tout $(y_0,y_1)\in\mathbb K^2$ il existe un unique $(\lambda,\mu)\in\mathbb K^2$ (réel dans le cas 3 réel, car la matrice et le second membre sont réels), d'où une unique solution telle que $y(x_0)=y_0$, $y'(x_0)=y_1$. ∎</p></details>
<div class="exm"><b>Exemple 3.</b> $y''-4y'+4y=0$ : $\chi=(r-2)^2$, $y=(\lambda+\mu x)e^{2x}$. $y''+2y'-3y=0$ : $\chi=(r-1)(r+3)$, $y=\lambda e^x+\mu e^{-3x}$. $y''-2y'+5y=0$ : $r=1\pm2i$, $y=e^x(\lambda\cos2x+\mu\sin2x)$ ; avec $y(0)=1$, $y'(0)=0$ : $\lambda=1$, $\lambda+2\mu=0$, soit $y=e^x\big(\cos2x-\frac12\sin2x\big)$. <em>Contrôle :</em> $y'=e^x\big(\cos2x-\frac12\sin2x-2\sin2x-\cos2x\big)=-\frac52e^x\sin2x$, $y'(0)=0$ ✓.</div>

<h2 class="pc-th" id="g3">3. Second membre et structure</h2>
<div class="th"><b>Théorème 6 (structure).</b> Les solutions de $(E_2)$ sont les $y_p+y_h$ avec $y_p$ solution particulière et $y_h$ solution de $(H_2)$. <b>Principe de superposition</b> : si $y_1$ résout $y''+ay'+by=f_1$ et $y_2$ résout la même équation avec $f_2$, alors $y_1+y_2$ résout l'équation avec $f_1+f_2$. Si $y_c$ résout l'équation pour $f=e^{i\omega x}$, alors $\operatorname{Re}y_c$ (resp. $\operatorname{Im}y_c$) résout l'équation à coefficients réels pour $\cos\omega x$ (resp. $\sin\omega x$).</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $a,b\in\mathbb K$, $f$ continue, $L(y)=y''+ay'+by$ pour $y$ deux fois dérivable, et $(E_2)\ :\ L(y)=f$.</p>
<p>(1) <b>Linéarité de $L$.</b> La dérivation est linéaire, donc $L(y_1+y_2)=L(y_1)+L(y_2)$ et $L(cy)=cL(y)$ pour $c\in\mathbb K$.</p>
<p>(2) <b>Structure.</b> Soit $y_p$ avec $L(y_p)=f$. Alors $L(y)=f\iff L(y)-L(y_p)=0\iff L(y-y_p)=0$ par (1) : $y$ est solution de $(E_2)$ si et seulement si $y-y_p$ est solution de $(H_2)$, soit $y=y_p+y_h$.</p>
<p>(3) <b>Superposition.</b> Si $L(y_1)=f_1$ et $L(y_2)=f_2$, alors $L(y_1+y_2)=f_1+f_2$ par (1).</p>
<p>(4) <b>Partie réelle et imaginaire.</b> Supposons $a,b\in\mathbb R$ et $L(y_c)=e^{i\omega x}$ avec $y_c$ à valeurs complexes. La dérivation commute avec $\operatorname{Re}$ : $(\operatorname{Re}y_c)'=\operatorname{Re}(y_c')$, $(\operatorname{Re}y_c)''=\operatorname{Re}(y_c'')$. Comme $a,b$ sont réels, $\operatorname{Re}(ay_c'+by_c)=a\operatorname{Re}y_c'+b\operatorname{Re}y_c$. Donc $L(\operatorname{Re}y_c)=\operatorname{Re}L(y_c)=\operatorname{Re}e^{i\omega x}=\cos\omega x$. Même raisonnement avec $\operatorname{Im}$ : $L(\operatorname{Im}y_c)=\sin\omega x$. ∎</p></details>
<div class="th"><b>Théorème 7 (second membre exponentielle-polynôme).</b> Soit $f(x)=e^{\lambda x}P(x)$ avec $P$ polynôme de degré $d$ et $m\in\{0,1,2\}$ la multiplicité de $\lambda$ comme racine de $\chi$. Il existe une solution particulière de la forme $y_p=e^{\lambda x}Q(x)$ avec $\deg Q=d+m$ (et $Q$ à valuation $\ge m$ : on peut prendre $Q=x^mR$ avec $\deg R=d$).</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $a,b,\lambda\in\mathbb K$, $\chi(r)=r^2+ar+b$, $P\in\mathbb K[X]$ de degré $d$, $f(x)=e^{\lambda x}P(x)$, $L(y)=y''+ay'+by$. La multiplicité $m$ de $\lambda$ comme racine de $\chi$ (de degré $2$) vaut : $0$ si $\chi(\lambda)\ne0$ ; $1$ si $\chi(\lambda)=0$ et $\chi'(\lambda)\ne0$ ; $2$ si $\chi(\lambda)=\chi'(\lambda)=0$. Remarque : $\chi'(\lambda)=2\lambda+a$.</p>
<p>(1) <b>Calcul de $L(e^{\lambda x}Q)$.</b> Pour $y=e^{\lambda x}Q$ avec $Q$ polynôme : $y'=e^{\lambda x}(Q'+\lambda Q)$ et $y''=e^{\lambda x}(Q''+2\lambda Q'+\lambda^2Q)$. Donc $L(y)=e^{\lambda x}\,\Phi(Q)$ avec $\Phi(Q)=Q''+\chi'(\lambda)Q'+\chi(\lambda)Q$ (car $\lambda^2+a\lambda+b=\chi(\lambda)$ et $2\lambda+a=\chi'(\lambda)$). Il suffit donc de trouver $Q$ avec $\Phi(Q)=P$.</p>
<p>(2) <b>Lemme.</b> Soit $\gamma\in\mathbb K$, $\gamma\ne0$, et $\Psi(Q)=Q'+\gamma Q$ ou $\Psi(Q)=Q''+\delta Q'+\gamma Q$ ($\delta\in\mathbb K$). Alors pour tout $d$, $\Psi$ est une bijection de $\mathbb K_d[X]$ dans lui-même. En effet, si $Q$ est de degré $k\le d$ et de coefficient dominant $c\neq0$, les dérivées sont de degré $<k$, donc $\Psi(Q)$ est de degré $k$ et de coefficient dominant $\gamma c\ne0$. Ainsi $\Psi(Q)\ne0$ si $Q\ne0$ : $\Psi$ est injective ; c'est un endomorphisme de l'espace de dimension finie $\mathbb K_d[X]$, donc bijectif. De plus $\deg\Psi(Q)=\deg Q$.</p>
<p>(3) <b>Cas $m=0$.</b> $\chi(\lambda)\ne0$ : le lemme avec $\gamma=\chi(\lambda)$ fournit $Q$ avec $\Phi(Q)=P$ et $\deg Q=\deg P=d$.</p>
<p>(4) <b>Cas $m=1$.</b> $\chi(\lambda)=0$ et $\chi'(\lambda)\ne0$ : $\Phi(Q)=Q''+\chi'(\lambda)Q'=R'+\chi'(\lambda)R$ avec $R=Q'$. Le lemme ($\gamma=\chi'(\lambda)$) donne $R$ de degré $d$ avec $R'+\chi'(\lambda)R=P$. Soit $Q$ la primitive de $R$ nulle en $0$ : $\deg Q=d+1$, $Q(0)=0$, et $\Phi(Q)=P$.</p>
<p>(5) <b>Cas $m=2$.</b> $\chi(\lambda)=\chi'(\lambda)=0$ : $\Phi(Q)=Q''$. Soit $Q$ la double primitive de $P$ de valuation $\ge2$ ($Q(0)=Q'(0)=0$) : $\Phi(Q)=P$ et $\deg Q=d+2$.</p>
<p><b>Conclusion.</b> Dans les trois cas, $y_p=e^{\lambda x}Q$ vérifie $L(y_p)=e^{\lambda x}P=f$, avec $\deg Q=d+m$ et $Q=X^mR$, $\deg R=d$ (en (3), $m=0$ ; en (4) et (5), $Q$ s'annule en $0$ avec ses $m-1$ premières dérivées). ∎</p></details>
<div class="exm"><b>Exemple 4.</b> $y''-3y'+2y=e^x$ : $\chi=(r-1)(r-2)$, $\lambda=1$ racine simple, $y_p=axe^x$. $y_p'=a(x+1)e^x$, $y_p''=a(x+2)e^x$, d'où $L(y_p)=ae^x\big[(x+2)-3(x+1)+2x\big]=-ae^x$ et $a=-1$. Solutions : $y=\lambda e^x+\mu e^{2x}-xe^x$. $y''+y'=x$ : $\lambda=0$ racine simple, $y_p=x(ax+b)$ : $2a+2ax+b=x$ donne $a=\frac12$, $b=-1$ ; solutions $\lambda+\mu e^{-x}+\frac{x^2}2-x$.</div>
<div class="exm"><b>Exemple 5 (résonance trigonométrique).</b> $y''+y=\cos x$ : on résout $y''+y=e^{ix}$ ($i$ racine simple de $r^2+1$), $y_c=\frac{x}{2i}e^{ix}$ (car $\chi'(i)=2i$) et $y_p=\operatorname{Re}y_c=\frac x2\sin x$. <em>Contrôle :</em> $y_p'=\frac12\sin x+\frac x2\cos x$, $y_p''=\cos x-\frac x2\sin x$, $y_p''+y_p=\cos x$ ✓.</div>

<h2 class="pc-th" id="g9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Résoudre $y'+ay=b$ avec $a$ constant.</b><ol><li>Solution de $(H)$ : $Ce^{-ax}$.</li><li>Chercher une solution particulière de même « forme » que $b$ (constante, polynôme de même degré, $ke^{\lambda x}$ avec $\lambda\ne-a$).</li><li>Solutions : $y_p+Ce^{-ax}$ ; fixer $C$ avec la condition initiale.</li><li>Contrôler en reportant dans l'équation.</li></ol><em>Exemple chiffré.</em> $y'+2y=x$, $y(0)=1$ : $y=\frac54e^{-2x}+\frac x2-\frac14$ (Exemple 1). Autre : $y'-y=3$ : $y_p=-3$, $y=Ce^x-3$ ; $y(0)=0$ donne $C=3$, $y=3(e^x-1)$.<br><em>À éviter.</em> Oublier la constante, ou chercher $y_p=ke^{\lambda x}$ quand $\lambda=-a$ (résonance).</div>
<div class="meth"><b>Méthode 2 — Variation de la constante.</b><ol><li>Résoudre $(H)$ : $y_h=e^{-A}$.</li><li>Poser $y=\lambda y_h$ : l'équation devient $\lambda'y_h=b$, soit $\lambda'=be^{A}$.</li><li>Primitiver (parties ou changement de variable) : $\lambda=\int be^A+C$.</li><li>Écrire $y=\lambda y_h$ et vérifier.</li></ol><em>Exemple chiffré.</em> $y'+\frac yx=e^x$ sur $]0,+\infty[$ : $y=\frac{(x-1)e^x+K}x$ (Exemple 2) ; la condition $y(1)=0$ donne $K=0$, $y=\frac{(x-1)e^x}x$.<br><em>À éviter.</em> Travailler sur un intervalle où $a$ n'est pas continue ($\frac1x$ impose $I=]0,+\infty[$ ou $]-\infty,0[$).</div>
<div class="meth"><b>Méthode 3 — Second membre $e^{\lambda x}P(x)$ (cas d'ordre 1 ou 2).</b><ol><li>Calculer $\chi(\lambda)$ pour détecter la multiplicité $m$ de $\lambda$.</li><li>Chercher $y_p=x^me^{\lambda x}R(x)$ avec $R$ de degré $d=\deg P$ à coefficients inconnus.</li><li>Reporter dans $L(y)=e^{\lambda x}(Q''+(2\lambda+a)Q'+\chi(\lambda)Q)$ et identifier les coefficients (système triangulaire).</li></ol><em>Exemple chiffré.</em> $y'-3y=e^{3x}$ : $\lambda=3$ est racine du polynôme caractéristique $r-3$ (résonance), $y_p=xe^{3x}$, solutions $(x+C)e^{3x}$. Contrôle : $\big((x+C)e^{3x}\big)'-3(x+C)e^{3x}=e^{3x}$ ✓. Et $y''-3y'+2y=e^x$ : $y_p=-xe^x$ (Exemple 4).<br><em>À éviter.</em> Prendre $y_p=ae^x$ quand $1$ est racine : on trouve $0=1$.</div>
<div class="meth"><b>Méthode 4 — Second membre $\cos\omega x$ ou $\sin\omega x$ (coefficients réels).</b><ol><li>Résoudre l'équation avec le second membre complexe $e^{i\omega x}$ (Méthode 3 avec $\lambda=i\omega$).</li><li>Prendre la partie réelle pour $\cos\omega x$, la partie imaginaire pour $\sin\omega x$.</li><li>Si $\pm i\omega$ n'est pas racine de $\chi$ : $y_c=\frac{e^{i\omega x}}{\chi(i\omega)}$ ; sinon résonance : $y_c=\frac{xe^{i\omega x}}{\chi'(i\omega)}$.</li><li>Ou chercher directement $a\cos\omega x+b\sin\omega x$ (<b>les deux</b>).</li></ol><em>Exemple chiffré.</em> $y''+y=\cos x$ : $y_p=\frac x2\sin x$ (Exemple 5). $y''+3y'+2y=\cos x$ : $\chi(i)=i^2+3i+2=1+3i$, $y_c=\frac{e^{ix}}{1+3i}=\frac{(1-3i)e^{ix}}{10}$ et $y_p=\operatorname{Re}y_c=\frac{\cos x+3\sin x}{10}$. Contrôle : $y_p'=\frac{-\sin x+3\cos x}{10}$, $y_p''=\frac{-\cos x-3\sin x}{10}$ ; $y_p''+3y_p'+2y_p=\frac{(-1+9+2)\cos x+(-3-3+6)\sin x}{10}=\cos x$ ✓.<br><em>À éviter.</em> Chercher $y_p=a\cos\omega x$ seul : les dérivées font apparaître $\sin$.</div>
<div class="meth"><b>Méthode 5 — Résoudre un problème de Cauchy.</b><ol><li>Écrire la solution générale (avec $C$, ou $\lambda,\mu$).</li><li>Imposer les conditions : une pour l'ordre 1, <b>deux</b> ($y(x_0)$ et $y'(x_0)$) pour l'ordre 2.</li><li>Résoudre le système en $C$ ou $(\lambda,\mu)$ ; l'unicité (Cauchy) garantit une seule solution.</li></ol><em>Exemple chiffré.</em> $y''-2y'+5y=0$, $y(0)=1$, $y'(0)=0$ : $y=e^x\big(\cos2x-\frac12\sin2x\big)$ (Exemple 3). Avec $y''-y=0$, $y(0)=0$, $y'(0)=1$ : $\lambda+\mu=0$, $\lambda-\mu=1$, $y=\sinh x$ ✓.<br><em>À éviter.</em> Dériver l'expression avant de remplacer les constantes sans tenir compte de la forme de la solution générale.</div>
<div class="meth"><b>Méthode 6 — Équation homogène d'ordre 2 : choisir le cas.</b><ol><li>Calculer $\Delta=a^2-4b$ (ou résoudre $\chi$ directement).</li><li>$\Delta>0$ : exponentielles réelles ; $\Delta=0$ : $(\lambda+\mu x)e^{rx}$ ; $\Delta<0$ : $e^{\alpha x}(\lambda\cos\beta x+\mu\sin\beta x)$ avec $\alpha=-\frac a2$, $\beta=\frac{\sqrt{-\Delta}}2$.</li><li>Écrire <b>toujours</b> deux constantes arbitraires.</li></ol><em>Exemple chiffré.</em> $y''+2y'+5y=0$ : $\Delta=-16$, $\alpha=-1$, $\beta=2$, $y=e^{-x}(\lambda\cos2x+\mu\sin2x)$ ; $y''+6y'+9y=0$ : $(\lambda+\mu x)e^{-3x}$ ; $y''-5y'+6y=0$ : $\lambda e^{2x}+\mu e^{3x}$.<br><em>À éviter.</em> Écrire $\alpha+\beta$ à la place de $\alpha\pm i\beta$, ou perdre le facteur $e^{\alpha x}$.</div>
<div class="meth"><b>Méthode 7 — Recollement d'une équation singulière ($a(x)$ non définie en $0$).</b><ol><li>Résoudre sur $]-\infty,0[$ et sur $]0,+\infty[$ séparément : une constante par intervalle.</li><li>Imposer la <b>continuité</b> en $0$, puis la <b>dérivabilité</b> (égalité des dérivées à gauche et à droite) et la vérification de l'équation en $0$.</li><li>Compter les paramètres libres restants pour décrire l'espace des solutions sur $\mathbb R$.</li></ol><em>Exemple chiffré.</em> $xy'-y=0$ : sur $]0,+\infty[$ $y=Ax$, sur $]-\infty,0[$ $y=Bx$ ; $y$ est dérivable en $0$ ssi $A=B$ (dérivées $A$ et $B$) : les solutions sur $\mathbb R$ sont $y=Ax$ (dimension $1$). En revanche $xy'-2y=0$ donne $Ax^2$ (à droite) et $Bx^2$ (à gauche) avec $y'(0)=0$ des deux côtés : <b>toutes</b> les paires $(A,B)$ conviennent (dimension $2$).<br><em>À éviter.</em> Croire qu'il y a toujours une seule constante sur $\mathbb R$ entier.</div>
<div class="meth"><b>Méthode 8 — Étudier le comportement des solutions en $+\infty$.</b><ol><li>Écrire la solution générale ; repérer les termes en $e^{-cx}$ avec $c>0$ (qui disparaissent).</li><li>Pour $y'+ay=b$ avec $a>0$ et $b\to\ell$ : $y\to\frac\ell a$ (preuve : $y=e^{-ax}(y(0)+\int_0^xe^{at}b(t)dt)$ puis comparaison).</li><li>Pour $\Delta<0$ : amplitude $e^{\alpha x}$, périodique si $\alpha=0$.</li></ol><em>Exemple chiffré.</em> $y'+y=2$, $y=2+Ce^{-x}\to2$ ; $y''+2y'+5y=0$ : $|y|\le\sqrt{\lambda^2+\mu^2}e^{-x}\to0$.<br><em>À éviter.</em> Affirmer une limite sans avoir vérifié que $a>0$.</div>
<div class="meth"><b>Méthode 9 — Ramener une équation fonctionnelle à une équation différentielle.</b><ol><li>Dériver pour faire apparaître $f'$, $f''$ et éliminer les termes en $f(-x)$, $\int f$, etc.</li><li>Résoudre l'ED obtenue.</li><li>Replacer dans l'équation de départ pour déterminer les constantes (la dérivation perd de l'information : il faut une réciproque).</li></ol><em>Exemple chiffré.</em> $f'(x)=f(-x)$ : $f''(x)=-f'(-x)=-f(x)$, donc $f=A\cos x+B\sin x$ ; en reportant, $A=B$, d'où $f=A(\cos x+\sin x)$. Contrôle : $f'(x)=A(\cos x-\sin x)=f(-x)$ ✓.<br><em>À éviter.</em> Conclure après la dérivation seule : $f=\cos x-\sin x$ (par exemple) vérifie $f''=-f$ mais pas l'équation.</div>
<div class="meth"><b>Méthode 10 — Équations contenant une intégrale.</b><ol><li>Dériver pour supprimer l'intégrale (théorème fondamental), en notant les conditions initiales obtenues en évaluant l'équation de départ en $0$.</li><li>Résoudre l'ED avec ces conditions.</li><li>Vérifier en intégrant que la fonction trouvée convient.</li></ol><em>Exemple chiffré.</em> $f(x)=1+\int_0^x(x-t)f(t)\,dt$ : $f(0)=1$ ; $f'(x)=\int_0^xf(t)\,dt$, $f'(0)=0$ ; $f''=f$. Donc $f=\cosh x$. Contrôle : $\int_0^x(x-t)\cosh t\,dt=\cosh x-1$ ✓.<br><em>À éviter.</em> Oublier d'évaluer en $0$ pour obtenir les conditions initiales.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé est…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>$y'+ay=b$, $a$ constant, $b$ usuel</td><td>homogène + forme de $b$ (Méthode 1)</td></tr>
<tr><td>$y'+a(x)y=b(x)$</td><td>$A$ primitive de $a$, variation de la constante (Méthode 2)</td></tr>
<tr><td>$y''+ay'+by=0$</td><td>équation caractéristique (Méthode 6)</td></tr>
<tr><td>second membre $e^{\lambda x}P$</td><td>forme $x^me^{\lambda x}R$ avec $m=$ multiplicité (Méthode 3)</td></tr>
<tr><td>second membre $\cos$, $\sin$</td><td>complexifier (Méthode 4)</td></tr>
<tr><td>conditions $y(x_0)$, $y'(x_0)$ données</td><td>Cauchy : fixer les constantes (Méthode 5)</td></tr>
<tr><td>coefficient qui s'annule en $0$</td><td>recollement (Méthode 7)</td></tr>
<tr><td>équation avec $f(-x)$ ou $\int f$</td><td>dériver, puis vérifier (Méthodes 9, 10)</td></tr>
</tbody></table>

<h2 class="pc-th" id="g5">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Variation de la constante avec $\frac1{1+x^2}$</h3><p>Résoudre $y'+xy=x$ sur $\mathbb R$.</p>
<details><summary>Solution</summary><div>$y=1$ est solution particulière (évidente), $y_h=e^{-x^2/2}$ : $y=1+Ce^{-x^2/2}$. Contrôle : $y'+xy=-Cxe^{-x^2/2}+x+Cxe^{-x^2/2}=x$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Résonance d'ordre 1</h3><p>Résoudre $y'-y=xe^x$.</p>
<details><summary>Solution</summary><div>$\lambda=1$ racine de $r-1$, $m=1$ et $d=1$ : $y_p=x(ax+b)e^x$ ; ici $y_p=\frac{x^2}2e^x$ convient car $y_p'-y_p=\big(x+\frac{x^2}2-\frac{x^2}2\big)e^x=xe^x$ ✓. Solutions $y=\big(\frac{x^2}2+C\big)e^x$.</div></details></div>
<div class="pc-ex"><h3><span>3</span>Résonance et amplitude croissante</h3><p>Résoudre $y''+4y=\cos2x$ et montrer qu'aucune solution n'est bornée.</p>
<details><summary>Solution</summary><div>$\chi=r^2+4$, $\pm2i$ racines : résonance. $y_c=\frac{xe^{2ix}}{\chi'(2i)}=\frac{xe^{2ix}}{4i}$, $y_p=\operatorname{Re}y_c=\frac x4\sin2x$. Solutions $\lambda\cos2x+\mu\sin2x+\frac x4\sin2x$. En $x_k=\frac\pi4+k\pi$ : $\cos2x_k=0$, $\sin2x_k=1$, donc $y(x_k)=\mu+\frac{x_k}4\to+\infty$ : aucune solution n'est bornée. Contrôle de $y_p$ : $y_p''+4y_p=\cos2x$ ✓ (sympy).</div></details></div>
<div class="pc-ex"><h3><span>4</span>Équation intégrale ★★</h3><p>Trouver les fonctions continues $f$ telles que $f(x)=1+\int_0^x(x-t)f(t)\,dt$.</p>
<details><summary>Solution</summary><div>Méthode 10 : $f$ est de classe $\mathcal C^2$ avec $f''=f$, $f(0)=1$, $f'(0)=0$, donc $f=\cosh$. Réciproque : $\int_0^x(x-t)\cosh t\,dt=\big[(x-t)\sinh t\big]_0^x+\int_0^x\sinh t\,dt=\cosh x-1$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>5</span>Limite des solutions</h3><p>Soit $a>0$ et $b$ continue sur $[0,+\infty[$ avec $b(x)\to\ell$. Montrer que toute solution de $y'+ay=b$ tend vers $\frac\ell a$ en $+\infty$.</p>
<details><summary>Solution</summary><div>$y(x)=e^{-ax}\big(y(0)+\int_0^xe^{at}b(t)\,dt\big)$. Soit $\varepsilon>0$ et $T$ tel que $|b(t)-\ell|\le\varepsilon$ pour $t\ge T$. Alors pour $x\ge T$ : $y(x)-\frac\ell a=e^{-ax}\Big(y(0)-\frac\ell a+\int_0^Te^{at}(b(t)-\ell)\,dt\Big)+\int_T^xae^{-a(x-t)}\frac{b(t)-\ell}a\,dt$. Le premier terme tend vers $0$ (constante $\times e^{-ax}$) et le second est majoré par $\frac\varepsilon a\int_T^xae^{-a(x-t)}dt\le\frac\varepsilon a$. Donc $\limsup|y-\frac\ell a|\le\frac\varepsilon a$ pour tout $\varepsilon$ ✓. Contrôle numérique : $b=1+\frac1{1+t}$, $a=1$, $y(0)=0$ : $y(30)\approx1{,}03\to1$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>6</span>Résonance complexe</h3><p>Résoudre $y''-2y'+5y=e^x\cos2x$.</p>
<details><summary>Solution</summary><div>$\chi=r^2-2r+5$ a pour racines $1\pm2i$. Le second membre est $\operatorname{Re}\,e^{(1+2i)x}$ ; $\lambda=1+2i$ est racine simple, $\chi'(\lambda)=2\lambda-2=4i$. Donc $y_c=\frac{xe^{(1+2i)x}}{4i}$ et $y_p=\operatorname{Re}y_c=\frac x4e^x\sin2x$. Solutions : $e^x\big(\lambda\cos2x+\mu\sin2x+\frac x4\sin2x\big)$. Contrôle : sympy confirme $L(y_p)=e^x\cos2x$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>7</span>Un recollement non trivial</h3><p>Déterminer les fonctions $y$ de classe $\mathcal C^1$ sur $\mathbb R$ telles que $x^2y'=y$.</p>
<details><summary>Solution</summary><div>Sur $]0,+\infty[$ : $y'=\frac y{x^2}$, $y=Ae^{-1/x}$. Sur $]-\infty,0[$ : $y=Be^{-1/x}$. Continuité en $0$ : quand $x\to0^-$, $-\frac1x\to+\infty$ donc $e^{-1/x}\to+\infty$ : il faut $B=0$ ; quand $x\to0^+$, $e^{-1/x}\to0$ et $y(0)=0$. Dérivabilité en $0^+$ : $\frac{Ae^{-1/x}}x\to0$ ; en $0^-$ : dérivée nulle ; l'équation en $0$ donne $0=0$. Les solutions sont donc $y=Ae^{-1/x}$ pour $x>0$ et $y=0$ pour $x\le0$ ($A\in\mathbb R$) : dimension $1$ sur $\mathbb R$ alors qu'il y a deux constantes en dehors de $0$. Elles sont de classe $\mathcal C^1$ : $y'(x)=\frac{A}{x^2}e^{-1/x}\to0$ en $0^+$ ✓.</div></details></div>

<h2 class="pc-th" id="gp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>Donner une seule solution (ou oublier $+Ce^{-A}$)</td><td>Solution générale = <b>particulière + homogène</b>, avec constante(s) arbitraire(s) ; une condition initiale fixe $C$.</td></tr>
<tr><td>Résonance ignorée : $y_p=ae^{\lambda x}$ quand $\chi(\lambda)=0$</td><td>On trouve $0=\dots$ ; il faut multiplier par $x^m$ ($m$ = multiplicité de $\lambda$).</td></tr>
<tr><td>$y''+ay'+by=0$, $\Delta<0$ : $y=e^{(\alpha+i\beta)x}$ « réel »</td><td>Réel : $e^{\alpha x}(\lambda\cos\beta x+\mu\sin\beta x)$ avec deux constantes réelles.</td></tr>
<tr><td>Chercher $a\cos\omega x$ seul pour second membre $\cos\omega x$</td><td>Chercher $a\cos\omega x+b\sin\omega x$ (sauf résonance : $x(a\cos+b\sin)$).</td></tr>
<tr><td>Superposition pour une équation non linéaire ($y'=y^2$)</td><td>Valable seulement pour $L(y)=y''+ay'+by$ linéaire : $y_1+y_2$ n'est pas solution de $y'=y^2$.</td></tr>
<tr><td>Diviser par $y$ ou par $x$ sans précaution</td><td>$y$ ou $x$ peut s'annuler : traiter à part, ou résoudre sur des intervalles et recoller.</td></tr>
<tr><td>Un problème de Cauchy d'ordre 2 avec une seule condition</td><td>Il faut $y(x_0)$ <b>et</b> $y'(x_0)$ ; sinon une famille à un paramètre de solutions.</td></tr>
<tr><td>Dériver une équation fonctionnelle et conclure</td><td>La dérivation perd de l'information : replacer dans l'équation initiale pour fixer les constantes (Méthode 9).</td></tr>
<tr><td>Sur $\mathbb R$ tout entier avec $a(x)=\frac1x$ : une seule constante</td><td>Une constante par intervalle de définition, puis conditions de raccord (continuité, dérivabilité).</td></tr>
</tbody></table>

<h2 class="pc-th" id="g6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Démontrer la solution générale de $y'+ay=b$ en multipliant par $e^{A}$ ; en déduire l'unicité de Cauchy.</li>
<li>Retrouver les trois formes de solutions de $y''+ay'+by=0$ (par la factorisation $(D-r_1)(D-r_2)$).</li>
<li>Justifier la forme de la solution particulière pour $e^{\lambda x}P$ selon la multiplicité de $\lambda$.</li>
<li>Complexifier un second membre trigonométrique et prendre partie réelle / imaginaire.</li>
<li>Résoudre un problème de Cauchy d'ordre 2 ; traiter un recollement en $0$.</li>
<li>Passer d'une équation fonctionnelle ou intégrale à une ED, puis vérifier la réciproque.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""


def verifier():
    x, C, K, lam, mu = sp.symbols('x C K lambda mu')
    y = sp.Function('y')
    ok = lambda a, b, e=1e-6: abs(a - b) < e
    Rat = sp.Rational
    # Ex 1 : y' + 2y = x
    f = Rat(5, 4)*sp.exp(-2*x) + x/2 - Rat(1, 4)
    assert sp.simplify(sp.diff(f, x) + 2*f - x) == 0 and f.subs(x, 0) == 1
    # Ex 2 : y' + y/x = e^x
    f = ((x - 1)*sp.exp(x) + K)/x
    assert sp.simplify(sp.diff(f, x) + f/x - sp.exp(x)) == 0
    assert sp.simplify(sp.diff((x - 1)*sp.exp(x), x) - x*sp.exp(x)) == 0
    # Ex 3 : ordre 2 homogène
    f = sp.exp(x)*(sp.cos(2*x) - sp.sin(2*x)/2)
    assert sp.simplify(sp.diff(f, x, 2) - 2*sp.diff(f, x) + 5*f) == 0 and f.subs(x, 0) == 1 and sp.diff(f, x).subs(x, 0) == 0
    assert sp.simplify(sp.diff(f, x) + Rat(5, 2)*sp.exp(x)*sp.sin(2*x)) == 0
    for f, a, b in (((lam + mu*x)*sp.exp(2*x), -4, 4), (lam*sp.exp(x) + mu*sp.exp(-3*x), 2, -3), (sp.exp(-3*x)*(lam + mu*x), 6, 9),
                    (lam*sp.exp(2*x) + mu*sp.exp(3*x), -5, 6), (sp.exp(-x)*(lam*sp.cos(2*x) + mu*sp.sin(2*x)), 2, 5), (lam*sp.exp(x) + mu*sp.exp(-x), 0, -1)):
        assert sp.simplify(sp.diff(f, x, 2) + a*sp.diff(f, x) + b*f) == 0
    # Ex 4 : y'' - 3y' + 2y = e^x ; y'' + y' = x
    f = -x*sp.exp(x); assert sp.simplify(sp.diff(f, x, 2) - 3*sp.diff(f, x) + 2*f - sp.exp(x)) == 0
    f = x**2/2 - x; assert sp.simplify(sp.diff(f, x, 2) + sp.diff(f, x) - x) == 0
    # Ex 5 : y'' + y = cos x
    f = x*sp.sin(x)/2; assert sp.simplify(sp.diff(f, x, 2) + f - sp.cos(x)) == 0
    # Méthode 1
    f = 3*(sp.exp(x) - 1); assert sp.simplify(sp.diff(f, x) - f - 3) == 0 and f.subs(x, 0) == 0
    # Méthode 3
    f = (x + C)*sp.exp(3*x); assert sp.simplify(sp.diff(f, x) - 3*f - sp.exp(3*x)) == 0
    # Méthode 4 : y'' + 3y' + 2y = cos x
    f = (sp.cos(x) + 3*sp.sin(x))/10; assert sp.simplify(sp.diff(f, x, 2) + 3*sp.diff(f, x) + 2*f - sp.cos(x)) == 0
    assert sp.simplify((-1 + 3*sp.I + 2) - (1 + 3*sp.I)) == 0 and all(abs(complex(sp.N(sp.exp(sp.I*v)/(1 + 3*sp.I))).real - (math.cos(v) + 3*math.sin(v))/10) < 1e-12 for v in (0.3, 1.1, 2.5))
    # Méthode 5
    f = sp.sinh(x); assert sp.simplify(sp.diff(f, x, 2) - f) == 0 and f.subs(x, 0) == 0 and sp.diff(f, x).subs(x, 0) == 1
    # Méthode 6 : Δ
    assert 2**2 - 4*5 == -16 and 6**2 - 4*9 == 0
    # Méthode 7 : x y' - y = 0 ; x y' - 2 y = 0
    assert sp.simplify(x*sp.diff(lam*x, x) - lam*x) == 0 and sp.simplify(x*sp.diff(lam*x**2, x) - 2*lam*x**2) == 0
    # Méthode 8 : y' + y = 2
    f = 2 + C*sp.exp(-x); assert sp.simplify(sp.diff(f, x) + f - 2) == 0
    # Méthode 9 : f'(x) = f(-x), f = A(cos x + sin x)
    f = lam*(sp.cos(x) + sp.sin(x)); assert sp.simplify(sp.diff(f, x) - f.subs(x, -x)) == 0
    assert sp.simplify(sp.diff(sp.cos(x) - sp.sin(x), x, 2) + (sp.cos(x) - sp.sin(x))) == 0
    assert sp.simplify(sp.diff(sp.cos(x) - sp.sin(x), x) - (sp.cos(x) - sp.sin(x)).subs(x, -x)) != 0
    # Méthode 10 / Ex 4
    t = sp.symbols('t'); assert sp.simplify(sp.integrate((x - t)*sp.cosh(t), (t, 0, x)) - (sp.cosh(x) - 1)) == 0
    # Exercices
    f = 1 + C*sp.exp(-x**2/2); assert sp.simplify(sp.diff(f, x) + x*f - x) == 0
    f = (x**2/2 + C)*sp.exp(x); assert sp.simplify(sp.diff(f, x) - f - x*sp.exp(x)) == 0
    f = x*sp.sin(2*x)/4; assert sp.simplify(sp.diff(f, x, 2) + 4*f - sp.cos(2*x)) == 0
    lamb = 1 + 2*sp.I; assert sp.expand(lamb**2 - 2*lamb + 5) == 0 and sp.expand(2*lamb - 2) == 4*sp.I
    f = x*sp.exp(x)*sp.sin(2*x)/4; assert sp.simplify(sp.diff(f, x, 2) - 2*sp.diff(f, x) + 5*f - sp.exp(x)*sp.cos(2*x)) == 0
    # Ex 5 : numérique y' + y = 1 + 1/(1+t), y(0) = 0
    yv, h = 0.0, 1e-4
    for k in range(int(30/h)):
        tt = k*h; yv += h*(1 + 1/(1 + tt) - yv)
    assert ok(yv, 1.03, 1e-2) and yv > 1
    # Ex 7 : x² y' = y
    f = sp.exp(-1/x); assert sp.simplify(x**2*sp.diff(f, x) - f) == 0 and sp.limit(f, x, 0, '+') == 0 and sp.limit(f, x, 0, '-') == sp.oo
    assert sp.limit(sp.diff(f, x), x, 0, '+') == 0 and sp.limit(f/x, x, 0, '+') == 0
