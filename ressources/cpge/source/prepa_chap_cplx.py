# Cours CPGE « Nombres complexes » (MPSI / PCSI) : rédaction maison, formules rendues par KaTeX ($...$).
# Chaque exemple chiffré est recontrôlé par verifier() à chaque build (règle du site : tout énoncé et calcul exact).
import cmath, math

ID, TITRE, AN, QUIZ_THEME = "cplx", "Nombres complexes et trigonométrie", 1, "cplx"
RESUME = "Corps ℂ, module, argument, exponentielle, racines de l'unité, équations, géométrie. Démonstrations des résultats clés, pièges et contre-exemples."

PLAN = [("c1", "Le corps ℂ, conjugaison, module"), ("c2", "Exponentielle imaginaire et argument"), ("c3", "Trigonométrie par les complexes"),
        ("c4", "Racines n-ièmes et équations"), ("c5", "Exponentielle complexe"), ("c6", "Géométrie du plan complexe"),
        ("c9", "Méthodes"), ("c7", "Exercices types corrigés et série grandes prépas"), ("cp", "⚠ Pièges classiques"), ("c8", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Prérequis.</b> Trigonométrie réelle (formules d'addition), fonctions exp et ln réelles, polynômes du second degré réels.
<b>Objectifs.</b> Manipuler module et argument sans erreur, passer de la forme algébrique à la forme exponentielle, résoudre $z^n=a$ et les équations du second degré, linéariser, sommer des lignes trigonométriques, traduire un problème géométrique en complexes.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme de première année ; <span class="pc-st">★★★</span> style khôlle des grandes classes préparatoires (marqué « Pour aller plus loin »). Les preuves sont <em>exigibles</em> : ce sont celles qu'un examinateur demande.</div>

<div class="cr-intro"><b>Synthèse en 6 lignes.</b> $z=a+ib=\rho e^{i\theta}$ ; $z\bar z=|z|^2$ ; $|zw|=|z||w|$, $\arg zw=\arg z+\arg w$ ; $|z+w|\le|z|+|w|$ ; $z^n=a$ a $n$ racines $z_0\,\mathbb U_n$, $\sum_{k<n}\omega^k=0$ ; $e^{i\theta}$ : Euler, Moivre, angle moitié.</div>
<h2 class="pc-th" id="c1">1. Le corps ℂ, conjugaison, module</h2>

<div class="df"><b>Définition 1 (ℂ).</b> Il existe un ensemble $\mathbb C$ contenant $\mathbb R$, muni d'une addition et d'une multiplication prolongeant celles de $\mathbb R$, qui en fait un <b>corps</b>, contenant un élément $i$ tel que $i^2=-1$, et dont tout élément s'écrit de façon <b>unique</b> $z=a+ib$ avec $a,b\in\mathbb R$.
On note $a=\operatorname{Re}(z)$ (partie réelle), $b=\operatorname{Im}(z)$ (partie imaginaire). On l'obtient en munissant $\mathbb R^2$ de $(a,b)+(c,d)=(a+c,b+d)$ et $(a,b)(c,d)=(ac-bd,\,ad+bc)$, avec $i=(0,1)$.</div>
<p>L'unicité de l'écriture donne : $z=z'\iff \operatorname{Re}z=\operatorname{Re}z'$ et $\operatorname{Im}z=\operatorname{Im}z'$. Deux conséquences de la structure de corps : $zw=0\Rightarrow z=0$ ou $w=0$ (intégrité), et les identités remarquables, le binôme de Newton, la somme géométrique $\sum_{k=0}^{n}z^k=\frac{1-z^{n+1}}{1-z}$ ($z\neq1$) restent valables dans $\mathbb C$ (leurs preuves n'utilisent que les règles de calcul d'un corps commutatif).</p>

<div class="th"><b>Proposition 2 (ℂ n'est pas ordonné).</b> Il n'existe aucune relation d'ordre total $\le$ sur $\mathbb C$ compatible avec l'addition et la multiplication (c'est-à-dire : $x\ge0$ et $y\ge0\Rightarrow xy\ge0$, et $x\le y\Rightarrow x+z\le y+z$).</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> On suppose par l'absurde qu'il existe un ordre total $\le$ sur $\mathbb C$ tel que (a) $x\ge0$ et $y\ge0\Rightarrow xy\ge0$ et (b) $x\le y\Rightarrow x+z\le y+z$.</p>
<p>(1) <b>Un carré est positif.</b> Soit $x\in\mathbb C$. L'ordre est total : $x\ge0$ ou $x\le0$. Si $x\ge0$, (a) donne $x^2\ge0$. Si $x\le0$, (b) avec $z=-x$ donne $0\le-x$, puis (a) donne $(-x)(-x)=x^2\ge0$.</p>
<p>(2) <b>Signe de $-1$.</b> Par (1), $1=1^2\ge0$. En ajoutant $-1$ (propriété (b)) : $0\ge-1$, c'est-à-dire $-1\le0$.</p>
<p>(3) <b>Contradiction.</b> Or $-1=i^2$ est un carré, donc $-1\ge0$ d'après (1). Avec (2) et l'antisymétrie de l'ordre, $-1=0$, ce qui est faux.</p>
<p><b>Conclusion.</b> Aucun tel ordre n'existe. ∎</p></details>
<div class="att"><b>⚠ Piège.</b> Écrire « $z\le w$ » ou « $z>0$ » pour des complexes non réels n'a aucun sens. On compare des <em>modules</em> (réels) : $|z|\le|w|$.</div>

<div class="df"><b>Définition 3 (conjugué, module).</b> Pour $z=a+ib$ : $\bar z=a-ib$ et $|z|=\sqrt{a^2+b^2}$.</div>

<div class="th"><b>Proposition 4 (calculs sur le conjugué).</b> Pour $z,w\in\mathbb C$, $n\in\mathbb N$ :
$\overline{z+w}=\bar z+\bar w$, $\ \overline{zw}=\bar z\,\bar w$, $\ \overline{z^n}=\bar z^{\,n}$, $\ \overline{1/z}=1/\bar z$ ($z\ne0$), $\ \bar{\bar z}=z$ ;
$\operatorname{Re}z=\dfrac{z+\bar z}{2}$, $\ \operatorname{Im}z=\dfrac{z-\bar z}{2i}$ ; $\ z\in\mathbb R\iff\bar z=z$ ; $\ z\in i\mathbb R\iff\bar z=-z$ ; $\ z\bar z=|z|^2$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Notations.</b> $z=a+ib$, $w=c+id$ avec $a,b,c,d\in\mathbb R$ ; $\bar z=a-ib$.</p>
<p>(1) <b>Somme.</b> $\overline{z+w}=(a+c)-i(b+d)=\bar z+\bar w$.</p>
<p>(2) <b>Produit.</b> $zw=(ac-bd)+i(ad+bc)$, donc $\overline{zw}=(ac-bd)-i(ad+bc)$ ; et $\bar z\bar w=(a-ib)(c-id)=ac-bd-i(ad+bc)$. Ils sont égaux.</p>
<p>(3) <b>Puissance.</b> Par récurrence sur $n$ : $\overline{z^0}=\bar1=1=\bar z^{\,0}$, et si $\overline{z^n}=\bar z^{\,n}$, alors $\overline{z^{n+1}}=\overline{z^nz}=\overline{z^n}\,\bar z=\bar z^{\,n+1}$ d'après (2).</p>
<p>(4) <b>Inverse.</b> Pour $z\ne0$, $\bar z\ne0$ (car $a^2+b^2\ne0$). De $z\cdot\frac1z=1$ et (2) : $\bar z\cdot\overline{1/z}=\bar1=1$, donc $\overline{1/z}=\frac1{\bar z}$.</p>
<p>(5) <b>Autres formules.</b> $\bar{\bar z}=\overline{a-ib}=a+ib=z$ ; $z+\bar z=2a$ donc $\operatorname{Re}z=\frac{z+\bar z}2$ ; $z-\bar z=2ib$ donc $\operatorname{Im}z=\frac{z-\bar z}{2i}$ ; $\bar z=z\iff-b=b\iff b=0\iff z\in\mathbb R$ ; $\bar z=-z\iff a=0\iff z\in i\mathbb R$ ; $z\bar z=(a+ib)(a-ib)=a^2+b^2=|z|^2$. ∎</p></details>

<div class="th"><b>Proposition 5 (module).</b> $|z|=0\iff z=0$ ; $|zw|=|z||w|$ ; $|\bar z|=|z|$ ; $|1/z|=1/|z|$ ; $|z^n|=|z|^n$ ; $\max(|\operatorname{Re}z|,|\operatorname{Im}z|)\le|z|\le|\operatorname{Re}z|+|\operatorname{Im}z|$.
Inverse : pour $z\ne0$, $\dfrac1z=\dfrac{\bar z}{|z|^2}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Définition.</b> $|z|=\sqrt{a^2+b^2}=\sqrt{z\bar z}$ pour $z=a+ib$.</p>
<p>(1) <b>Nullité.</b> $|z|=0\iff a^2+b^2=0\iff a=b=0\iff z=0$.</p>
<p>(2) <b>Produit.</b> $|zw|^2=zw\,\overline{zw}=z\bar z\,w\bar w=|z|^2|w|^2$ (Proposition 4) ; comme les modules sont positifs, $|zw|=|z||w|$. De là, par récurrence, $|z^n|=|z|^n$, et $|z|\,|1/z|=|1|=1$ pour $z\ne0$.</p>
<p>(3) <b>Conjugué et inverse.</b> $|\bar z|=\sqrt{a^2+(-b)^2}=|z|$. Pour $z\ne0$ : $z\cdot\frac{\bar z}{|z|^2}=\frac{|z|^2}{|z|^2}=1$, donc $\frac1z=\frac{\bar z}{|z|^2}$.</p>
<p>(4) <b>Encadrement.</b> $|a|^2\le a^2+b^2$ et $|b|^2\le a^2+b^2$ donnent $\max(|a|,|b|)\le|z|$. Et $(|a|+|b|)^2=a^2+b^2+2|ab|\ge a^2+b^2$ donne $|z|\le|a|+|b|$. ∎</p></details>

<div class="th"><b>Théorème 6 (inégalité triangulaire).</b> Pour tous $z,w\in\mathbb C$ : $|z+w|\le|z|+|w|$, avec égalité si et seulement si $z=0$ ou $w=\lambda z$ avec $\lambda\ge0$.
Conséquence : $\big||z|-|w|\big|\le|z-w|$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Rappels utilisés.</b> $\operatorname{Re}u\le|u|$ pour tout $u=a+ib$ (car $a\le|a|\le\sqrt{a^2+b^2}$) ; et $\operatorname{Re}u=|u|\iff u\in\mathbb R_+$ ($\Leftarrow$ clair ; $\Rightarrow$ : $a=\sqrt{a^2+b^2}$ impose $a\ge0$ et $b^2=0$).</p>
<p>(1) <b>Inégalité.</b> $|z+w|^2=(z+w)(\bar z+\bar w)=|z|^2+|w|^2+(z\bar w+\bar zw)=|z|^2+|w|^2+2\operatorname{Re}(z\bar w)$, car $\bar zw=\overline{z\bar w}$. Or $\operatorname{Re}(z\bar w)\le|z\bar w|=|z||w|$, donc $|z+w|^2\le(|z|+|w|)^2$ ; la racine carrée est croissante sur $\mathbb R_+$, d'où $|z+w|\le|z|+|w|$.</p>
<p>(2) <b>Égalité.</b> Les deux membres étant positifs, $|z+w|=|z|+|w|\iff|z+w|^2=(|z|+|w|)^2\iff\operatorname{Re}(z\bar w)=|z\bar w|\iff z\bar w\in\mathbb R_+$. Si $z=0$ l'égalité est vraie. Si $z\ne0$, posons $z\bar w=t\ge0$ ; alors $\bar w=\frac tz=\frac{t\bar z}{|z|^2}$, donc $w=\lambda z$ avec $\lambda=\frac t{|z|^2}\ge0$ (en conjuguant, $t$ étant réel). Réciproquement, si $w=\lambda z$ avec $\lambda\ge0$ : $|z+w|=(1+\lambda)|z|=|z|+|w|$.</p>
<p>(3) <b>Conséquence.</b> $|z|=|(z-w)+w|\le|z-w|+|w|$ donne $|z|-|w|\le|z-w|$ ; en échangeant $z$ et $w$, $|w|-|z|\le|z-w|$. Donc $\big||z|-|w|\big|\le|z-w|$. ∎</p></details>
<div class="cex"><b>⚠ Contre-exemple.</b> $|1+i|=\sqrt2<2=|1|+|i|$ : $1$ et $i$ ne sont pas « positivement liés ». L'égalité $|z+w|=|z|+|w|$ n'est donc <em>pas</em> une identité.</div>

<div class="th"><b>Identité du parallélogramme.</b> $|z+w|^2+|z-w|^2=2\big(|z|^2+|w|^2\big)$.</div>
<details class="pf"><summary>Preuve</summary><p>Pour $z,w\in\mathbb C$, $|z\pm w|^2=(z\pm w)(\bar z\pm\bar w)=|z|^2+|w|^2\pm(z\bar w+\bar zw)=|z|^2+|w|^2\pm2\operatorname{Re}(z\bar w)$ (car $\bar zw=\overline{z\bar w}$). En additionnant les deux égalités, les termes en $\operatorname{Re}(z\bar w)$ se détruisent : $|z+w|^2+|z-w|^2=2\big(|z|^2+|w|^2\big)$. ∎</p></details>

<h2 class="pc-th" id="c2">2. Exponentielle imaginaire et argument</h2>

<div class="df"><b>Définition 7.</b> Pour $\theta\in\mathbb R$, on pose $e^{i\theta}=\cos\theta+i\sin\theta$. On note $\mathbb U=\{z\in\mathbb C:|z|=1\}$ (le cercle unité).</div>
<div class="th"><b>Proposition 8.</b> Pour $\theta,\theta'\in\mathbb R$ : (i) $|e^{i\theta}|=1$ ; (ii) $e^{i(\theta+\theta')}=e^{i\theta}e^{i\theta'}$ ; (iii) $\overline{e^{i\theta}}=e^{-i\theta}=1/e^{i\theta}$ ; (iv) $e^{i\theta}=e^{i\theta'}\iff\theta\equiv\theta'\ [2\pi]$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Définition.</b> $e^{i\theta}=\cos\theta+i\sin\theta$.</p>
<p>(i) $|e^{i\theta}|^2=\cos^2\theta+\sin^2\theta=1$.</p>
<p>(ii) $e^{i\theta}e^{i\theta'}=(\cos\theta\cos\theta'-\sin\theta\sin\theta')+i(\sin\theta\cos\theta'+\cos\theta\sin\theta')=\cos(\theta+\theta')+i\sin(\theta+\theta')=e^{i(\theta+\theta')}$, par les formules d'addition.</p>
<p>(iii) $\overline{e^{i\theta}}=\cos\theta-i\sin\theta=\cos(-\theta)+i\sin(-\theta)=e^{-i\theta}$ (parité de $\cos$, imparité de $\sin$). Par (ii), $e^{i\theta}e^{-i\theta}=e^{0}=1$, donc $e^{-i\theta}=\frac1{e^{i\theta}}$.</p>
<p>(iv) Posons $\delta=\theta-\theta'$. Par (ii) et (iii), $e^{i\theta}=e^{i\theta'}\iff e^{i\delta}=1\iff\cos\delta=1$ et $\sin\delta=0\iff\delta\in2\pi\mathbb Z$ (car $\cos\delta=1$ équivaut déjà à $\delta\in2\pi\mathbb Z$). C'est $\theta\equiv\theta'\ [2\pi]$. ∎</p></details>

<div class="th"><b>Théorème 9 (forme trigonométrique).</b> Tout $z\in\mathbb C^*$ s'écrit $z=\rho\,e^{i\theta}$ avec $\rho=|z|>0$ et $\theta\in\mathbb R$ unique modulo $2\pi$. On note $\theta\equiv\arg z\ [2\pi]$. Le complexe $0$ n'a pas d'argument.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèse.</b> $z\in\mathbb C^*$.</p>
<p>(1) <b>Existence.</b> Posons $u=\frac z{|z|}=a+ib$ ; $|u|=1$, donc $a^2+b^2=1$ et $a\in[-1,1]$. Soit $\theta_0=\arccos a\in[0,\pi]$ : $\cos\theta_0=a$ et $\sin\theta_0=\sqrt{1-a^2}=|b|$ (le sinus est positif sur $[0,\pi]$). Si $b\ge0$ on pose $\theta=\theta_0$ : $\cos\theta=a$, $\sin\theta=|b|=b$. Si $b<0$ on pose $\theta=-\theta_0$ : $\cos\theta=a$, $\sin\theta=-|b|=b$. Dans les deux cas $u=e^{i\theta}$, donc $z=|z|e^{i\theta}$.</p>
<p>(2) <b>Unicité.</b> Si $z=\rho e^{i\theta}$ avec $\rho>0$, alors $|z|=\rho|e^{i\theta}|=\rho$ par la Proposition 8 (i). Si $\rho e^{i\theta}=\rho e^{i\theta'}$, alors $e^{i\theta}=e^{i\theta'}$, donc $\theta\equiv\theta'\ [2\pi]$ par la Proposition 8 (iv).</p>
<p>(3) <b>Cas de $0$.</b> $0=\rho e^{i\theta}$ imposerait $\rho=0$, et alors $\theta$ est quelconque : il n'y a pas d'argument. ∎</p></details>

<div class="th"><b>Proposition 10.</b> Pour $z,w\in\mathbb C^*$ et $n\in\mathbb Z$ : $\arg(zw)\equiv\arg z+\arg w$ ; $\arg(1/z)\equiv\arg(\bar z)\equiv-\arg z$ ; $\arg(z^n)\equiv n\arg z$ (tout modulo $2\pi$).
$z\in\mathbb R^*\iff\arg z\equiv0\ [\pi]$ ; $z\in i\mathbb R^*\iff\arg z\equiv\pi/2\ [\pi]$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Notations.</b> $z=\rho e^{i\theta}$ et $w=\rho'e^{i\theta'}$ avec $\rho,\rho'>0$ (Théorème 9). Les assertions « $\arg\equiv\dots$ » se démontrent en exhibant une écriture trigonométrique et en invoquant son unicité.</p>
<p>(1) <b>Produit.</b> $zw=\rho\rho'e^{i(\theta+\theta')}$ avec $\rho\rho'>0$ (Proposition 8 (ii)) : c'est l'écriture trigonométrique de $zw$, donc $\arg(zw)\equiv\theta+\theta'$.</p>
<p>(2) <b>Inverse et conjugué.</b> $\frac1z=\frac1\rho\,\frac1{e^{i\theta}}=\frac1\rho e^{-i\theta}$ et $\bar z=\rho\,\overline{e^{i\theta}}=\rho e^{-i\theta}$ (Proposition 8 (iii)), avec $\frac1\rho>0$ et $\rho>0$ : $\arg\frac1z\equiv\arg\bar z\equiv-\theta$.</p>
<p>(3) <b>Puissances.</b> Pour $n\ge0$, par récurrence et (1), $z^n=\rho^ne^{in\theta}$ avec $\rho^n>0$. Pour $n<0$, $z^n=\big(\frac1z\big)^{|n|}=\rho^{n}e^{-i|n|\theta}=\rho^ne^{in\theta}$ d'après (2) et ce qui précède. Donc $\arg z^n\equiv n\theta$.</p>
<p>(4) <b>Réels et imaginaires purs.</b> $z=\rho(\cos\theta+i\sin\theta)$ est réel si et seulement si $\sin\theta=0$, c'est-à-dire $\theta\equiv0\ [\pi]$ ; il est imaginaire pur non nul si et seulement si $\cos\theta=0$, c'est-à-dire $\theta\equiv\frac\pi2\ [\pi]$. ∎</p></details>
<div class="att"><b>⚠ Piège.</b> Il n'existe <em>aucune formule</em> simple pour $\arg(z+w)$ ni pour $|z+w|$. Et $\arg$ est défini modulo $2\pi$ : écrire « $\arg z=\dots$ » sans « $[2\pi]$ » est une faute.</div>

<h2 class="pc-th" id="c3">3. Trigonométrie par les complexes</h2>

<div class="th"><b>Formules d'Euler et de Moivre.</b> Pour $\theta\in\mathbb R$ et $n\in\mathbb Z$ :
$$\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}2,\qquad \sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i},\qquad (\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta.$$</div>
<details class="pf"><summary>Preuve</summary><p>(1) <b>Euler.</b> Soit $z=e^{i\theta}=\cos\theta+i\sin\theta$ ; son conjugué est $\bar z=e^{-i\theta}$ (Proposition 8 (iii)). La Proposition 4 donne $\cos\theta=\operatorname{Re}z=\frac{z+\bar z}2=\frac{e^{i\theta}+e^{-i\theta}}2$ et $\sin\theta=\operatorname{Im}z=\frac{z-\bar z}{2i}=\frac{e^{i\theta}-e^{-i\theta}}{2i}$.</p>
<p>(2) <b>Moivre, $n\ge0$.</b> $(e^{i\theta})^n=e^{in\theta}$ par récurrence : $(e^{i\theta})^{n+1}=e^{in\theta}e^{i\theta}=e^{i(n+1)\theta}$ (Proposition 8 (ii)). Comme $e^{i\theta}=\cos\theta+i\sin\theta$ et $e^{in\theta}=\cos n\theta+i\sin n\theta$ par définition, on obtient la formule.</p>
<p>(3) <b>Moivre, $n<0$.</b> $(e^{i\theta})^n=\big(\frac1{e^{i\theta}}\big)^{|n|}=(e^{-i\theta})^{|n|}=e^{-i|n|\theta}=e^{in\theta}$, d'après (2) appliqué à $-\theta$. ∎</p></details>

<h4>Méthode A : linéariser (puissances de cos et sin → combinaisons de $\cos k\theta$)</h4>
<div class="exm"><b>Exemple 1.</b> $\cos^3\theta=\Big(\dfrac{e^{i\theta}+e^{-i\theta}}2\Big)^3=\dfrac{e^{3i\theta}+3e^{i\theta}+3e^{-i\theta}+e^{-3i\theta}}8=\dfrac{\cos3\theta+3\cos\theta}4$.
On développe avec le binôme, on regroupe $e^{ik\theta}$ avec $e^{-ik\theta}$, on reconnaît $2\cos k\theta$. <em>Contrôle :</em> $\theta=0$ donne $1=\frac{1+3}{4}$ ✓.</div>

<h4>Méthode B : développer (cos nθ en polynôme en cos θ)</h4>
<div class="exm"><b>Exemple 2.</b> $\cos3\theta=\operatorname{Re}\big((\cos\theta+i\sin\theta)^3\big)=\cos^3\theta-3\cos\theta\sin^2\theta=\cos^3\theta-3\cos\theta(1-\cos^2\theta)=4\cos^3\theta-3\cos\theta$.
On développe $(c+is)^n$ au binôme, on prend la partie réelle ($i$ à une puissance paire) puis on remplace $s^2=1-c^2$. Ce procédé produit les polynômes de Tchebychev $T_n$ avec $\cos n\theta=T_n(\cos\theta)$.</div>

<h4>Méthode C : factoriser par l'angle moitié</h4>
<div class="th"><b>Proposition 11.</b> Pour $a,b\in\mathbb R$ :
$$e^{ia}+e^{ib}=2\cos\!\Big(\frac{a-b}2\Big)e^{i\frac{a+b}2},\qquad e^{ia}-e^{ib}=2i\sin\!\Big(\frac{a-b}2\Big)e^{i\frac{a+b}2}.$$
En particulier $1+e^{i\theta}=2\cos\frac\theta2\,e^{i\theta/2}$ et $1-e^{i\theta}=-2i\sin\frac\theta2\,e^{i\theta/2}$.
Les parties réelles donnent $\cos a+\cos b=2\cos\frac{a+b}2\cos\frac{a-b}2$.</div>
<details class="pf"><summary>Preuve</summary><p>(1) <b>Factorisation.</b> Par la Proposition 8 (ii), $e^{ia}=e^{i\frac{a+b}2}e^{i\frac{a-b}2}$ et $e^{ib}=e^{i\frac{a+b}2}e^{-i\frac{a-b}2}$. Donc $e^{ia}+e^{ib}=e^{i\frac{a+b}2}\big(e^{i\frac{a-b}2}+e^{-i\frac{a-b}2}\big)=2\cos\frac{a-b}2\,e^{i\frac{a+b}2}$ et $e^{ia}-e^{ib}=e^{i\frac{a+b}2}\big(e^{i\frac{a-b}2}-e^{-i\frac{a-b}2}\big)=2i\sin\frac{a-b}2\,e^{i\frac{a+b}2}$, par les formules d'Euler.</p>
<p>(2) <b>Cas particuliers.</b> Avec $b=0$ : $1+e^{i\theta}=2\cos\frac\theta2\,e^{i\theta/2}$, et $1-e^{i\theta}=-(e^{i\theta}-e^{i0})=-2i\sin\frac\theta2\,e^{i\theta/2}$.</p>
<p>(3) <b>Partie réelle.</b> $\operatorname{Re}(e^{ia}+e^{ib})=\cos a+\cos b$ ; et dans le second membre $2\cos\frac{a-b}2$ est réel, donc la partie réelle vaut $2\cos\frac{a-b}2\cos\frac{a+b}2$. D'où $\cos a+\cos b=2\cos\frac{a+b}2\cos\frac{a-b}2$. ∎</p></details>
<div class="att"><b>⚠ Piège (signe).</b> $2\cos\frac\theta2$ est un <em>réel qui peut être négatif</em> : ce n'est le module de $1+e^{i\theta}$ que si $\cos\frac\theta2\ge0$. Si $\cos\frac\theta2<0$, le module est $-2\cos\frac\theta2$ et l'argument est $\frac\theta2+\pi$. <em>Exemple :</em> $\theta=\frac{4\pi}3$ : $1+e^{i4\pi/3}=\frac12-i\frac{\sqrt3}2=e^{-i\pi/3}$, de module $1=-2\cos\frac{2\pi}3$ et d'argument $\frac{2\pi}3+\pi\equiv-\frac\pi3\ [2\pi]$ ✓.</div>

<h4>Méthode D : angle auxiliaire</h4>
<div class="th"><b>Proposition 12.</b> Si $(a,b)\ne(0,0)$ et $a+ib=re^{i\varphi}$ ($r>0$), alors pour tout $\theta$ : $a\cos\theta+b\sin\theta=r\cos(\theta-\varphi)$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $a+ib=re^{i\varphi}$ avec $r>0$ ; donc $a-ib=\overline{re^{i\varphi}}=re^{-i\varphi}$.</p>
<p>(1) <b>Calcul de la partie réelle.</b> $(a-ib)e^{i\theta}=(a-ib)(\cos\theta+i\sin\theta)=(a\cos\theta+b\sin\theta)+i(a\sin\theta-b\cos\theta)$, donc $\operatorname{Re}\big((a-ib)e^{i\theta}\big)=a\cos\theta+b\sin\theta$.</p>
<p>(2) <b>Autre calcul.</b> $(a-ib)e^{i\theta}=re^{-i\varphi}e^{i\theta}=re^{i(\theta-\varphi)}$, dont la partie réelle est $r\cos(\theta-\varphi)$.</p>
<p>(3) <b>Conclusion.</b> En comparant : $a\cos\theta+b\sin\theta=r\cos(\theta-\varphi)$. ∎</p></details>
<div class="exm"><b>Exemple 3.</b> $\cos\theta+\sqrt3\sin\theta$ : $1+i\sqrt3=2e^{i\pi/3}$, donc $\cos\theta+\sqrt3\sin\theta=2\cos(\theta-\frac\pi3)$. Les solutions de $\cos\theta+\sqrt3\sin\theta=\sqrt3$ sont donc $\cos(\theta-\frac\pi3)=\frac{\sqrt3}2$, soit $\theta\equiv\frac\pi3\pm\frac\pi6\ [2\pi]$ : $\theta\equiv\frac\pi2$ ou $\theta\equiv\frac\pi6\ [2\pi]$. <em>Contrôle :</em> $\theta=\frac\pi2$ : $0+\sqrt3=\sqrt3$ ✓ ; $\theta=\frac\pi6$ : $\frac{\sqrt3}2+\frac{\sqrt3}2$ ✓.</div>

<h4>Méthode E : sommes trigonométriques</h4>
<div class="th"><b>Proposition 13.</b> Pour $\theta\notin2\pi\mathbb Z$ et $n\in\mathbb N$ :
$$\sum_{k=0}^{n}e^{ik\theta}=\frac{\sin\frac{(n+1)\theta}2}{\sin\frac\theta2}\,e^{in\theta/2},\qquad
\sum_{k=0}^{n}\cos k\theta=\frac{\sin\frac{(n+1)\theta}2}{\sin\frac\theta2}\cos\frac{n\theta}2,\qquad
\sum_{k=0}^{n}\sin k\theta=\frac{\sin\frac{(n+1)\theta}2}{\sin\frac\theta2}\sin\frac{n\theta}2.$$
Binôme : pour tout $\theta$, $\displaystyle\sum_{k=0}^{n}\binom nk\cos k\theta=2^n\cos^n\!\frac\theta2\;\cos\frac{n\theta}2$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $\theta\notin2\pi\mathbb Z$, donc $e^{i\theta}\ne1$ (Proposition 8 (iv)) et $\sin\frac\theta2\ne0$.</p>
<p>(1) <b>Somme géométrique.</b> Pour la raison $e^{i\theta}\ne1$ : $\sum_{k=0}^ne^{ik\theta}=\frac{1-e^{i(n+1)\theta}}{1-e^{i\theta}}$. Par la Proposition 11, $1-e^{i\varphi}=-2i\sin\frac\varphi2\,e^{i\varphi/2}$ ; appliqué à $\varphi=(n+1)\theta$ et à $\varphi=\theta$ : $\sum_{k=0}^ne^{ik\theta}=\frac{-2i\sin\frac{(n+1)\theta}2\,e^{i(n+1)\theta/2}}{-2i\sin\frac\theta2\,e^{i\theta/2}}=\frac{\sin\frac{(n+1)\theta}2}{\sin\frac\theta2}e^{in\theta/2}$.</p>
<p>(2) <b>Parties réelle et imaginaire.</b> Le facteur $\frac{\sin\frac{(n+1)\theta}2}{\sin\frac\theta2}$ est réel ; $\operatorname{Re}\sum e^{ik\theta}=\sum\cos k\theta$ et $\operatorname{Im}\sum e^{ik\theta}=\sum\sin k\theta$, tandis que $e^{in\theta/2}$ a pour parties réelle et imaginaire $\cos\frac{n\theta}2$ et $\sin\frac{n\theta}2$.</p>
<p>(3) <b>Binôme.</b> Pour tout $\theta$, le binôme dans $\mathbb C$ donne $\sum_{k=0}^n\binom nke^{ik\theta}=(1+e^{i\theta})^n=\big(2\cos\frac\theta2\,e^{i\theta/2}\big)^n=2^n\cos^n\frac\theta2\,e^{in\theta/2}$ (Proposition 11 et Moivre). Les coefficients $\binom nk$ étant réels, la partie réelle du premier membre est $\sum_k\binom nk\cos k\theta$ ; celle du dernier est $2^n\cos^n\frac\theta2\cos\frac{n\theta}2$ (car $\cos^n\frac\theta2$ est réel). ∎</p></details>
<div class="exm"><b>Contrôle.</b> $n=2$, $\theta=\frac\pi2$ : $\sum\cos=1+0-1=0$, formule : $\frac{\sin(3\pi/4)}{\sin(\pi/4)}\cos\frac\pi2=0$ ✓ ; $\sum\sin=0+1+0=1$, formule : $1\cdot\sin\frac\pi2=1$ ✓. Binôme avec $n=2$, $\theta=\pi$ : $1-2+1=0=4\cos^2\frac\pi2\cdot\cos\pi$ ✓.</div>

<h2 class="pc-th" id="c4">4. Racines <i>n</i>-ièmes et équations</h2>

<div class="th"><b>Théorème 14 (racines $n$-ièmes).</b> Soit $n\ge1$ et $a=re^{i\theta}\in\mathbb C^*$ ($r>0$). L'équation $z^n=a$ possède exactement $n$ solutions :
$$z_k=r^{1/n}\,e^{\,i(\theta+2k\pi)/n},\qquad k=0,\dots,n-1.$$
Pour $a=0$, la seule solution est $0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $n\ge1$, $a=re^{i\theta}$ avec $r>0$.</p>
<p>(1) <b>Les solutions sont non nulles.</b> $0^n=0\ne a$, donc toute solution $z$ est non nulle et s'écrit $z=\rho e^{i\varphi}$ avec $\rho>0$ (Théorème 9).</p>
<p>(2) <b>Équivalences.</b> Par Moivre, $z^n=\rho^ne^{in\varphi}$. Par unicité de l'écriture trigonométrique, $z^n=re^{i\theta}\iff\rho^n=r$ et $e^{in\varphi}=e^{i\theta}$, c'est-à-dire $\rho=r^{1/n}$ (unique racine $n$-ième réelle positive) et $n\varphi\equiv\theta\ [2\pi]$, soit $\varphi=\frac{\theta+2k\pi}n$ pour un $k\in\mathbb Z$. Réciproquement, ces complexes $z_k$ sont solutions.</p>
<p>(3) <b>Combien de valeurs distinctes ?</b> $z_k=z_{k'}\iff e^{2i\pi(k-k')/n}=1\iff\frac{2\pi(k-k')}n\in2\pi\mathbb Z\iff n\mid k-k'$. Tout entier $k$ est congru modulo $n$ à un unique $k_0\in\{0,\dots,n-1\}$ et $z_k=z_{k_0}$ : il y a exactement $n$ solutions distinctes $z_0,\dots,z_{n-1}$.</p>
<p>(4) <b>Cas $a=0$.</b> $z^n=0\Rightarrow z=0$ car $\mathbb C$ est intègre. ∎</p></details>
<p>Notons $\omega=e^{2i\pi/n}$ et $\mathbb U_n=\{\omega^k:0\le k\le n-1\}$ (<b>racines $n$-ièmes de l'unité</b>, sommets d'un polygone régulier à $n$ côtés inscrit dans $\mathbb U$). Si $z_0$ est une solution de $z^n=a$, l'ensemble des solutions est $z_0\,\mathbb U_n$.</p>

<div class="th"><b>Proposition 15 (racines de l'unité).</b> Soit $n\ge2$ et $\omega=e^{2i\pi/n}$. Pour $j\in\mathbb Z$ :
$$\sum_{k=0}^{n-1}\omega^{jk}=\begin{cases}n&\text{si }n\mid j,\\0&\text{sinon,}\end{cases}\qquad\text{en particulier}\quad 1+\omega+\dots+\omega^{n-1}=0.$$
De plus $\prod_{k=0}^{n-1}\omega^k=(-1)^{n-1}$, et $z^n-1=\prod_{k=0}^{n-1}(z-\omega^k)$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $n\ge2$, $\omega=e^{2i\pi/n}$ ; on rappelle que $\omega^m=1\iff n\mid m$ (car $\omega^m=e^{2i\pi m/n}=1\iff\frac{2\pi m}n\in2\pi\mathbb Z$).</p>
<p>(1) <b>Somme.</b> Si $n\mid j$, $\omega^j=1$ et chacun des $n$ termes vaut $1$ : la somme est $n$. Sinon $\omega^j\ne1$ et $\sum_{k=0}^{n-1}(\omega^j)^k=\frac{1-(\omega^j)^n}{1-\omega^j}=0$ car $(\omega^j)^n=(\omega^n)^j=1$. Pour $j=1$, $n\nmid1$ puisque $n\ge2$ : $1+\omega+\dots+\omega^{n-1}=0$.</p>
<p>(2) <b>Produit.</b> $\prod_{k=0}^{n-1}\omega^k=\omega^{0+1+\dots+(n-1)}=\omega^{n(n-1)/2}=e^{i\pi(n-1)}=(-1)^{n-1}$.</p>
<p>(3) <b>Factorisation.</b> Les $\omega^k$ ($0\le k\le n-1$) sont $n$ nombres deux à deux distincts (Théorème 14) et sont racines de $z^n-1$ car $(\omega^k)^n=(\omega^n)^k=1$. Un polynôme $P$ divisible par $z-x_1$ s'écrit $(z-x_1)Q_1$ ; une autre racine $x_2\ne x_1$ de $P$ annule $Q_1$ (car $x_2-x_1\ne0$), donc $Q_1=(z-x_2)Q_2$, et ainsi de suite. Par récurrence, $z^n-1=\prod_{k=0}^{n-1}(z-\omega^k)\cdot Q$ avec $\deg Q=n-n=0$ ; les deux polynômes étant unitaires, $Q=1$. ∎</p></details>
<div class="exm"><b>Exemple 4 ($n=3$).</b> $j=e^{2i\pi/3}=-\frac12+i\frac{\sqrt3}2$ vérifie $j^3=1$ et $1+j+j^2=0$ ; $\bar j=j^2$. Les racines cubiques de $8i=8e^{i\pi/2}$ sont $2e^{i(\pi/6+2k\pi/3)}$ : $\sqrt3+i$, $\ -\sqrt3+i$, $\ -2i$. <em>Contrôle :</em> $(-2i)^3=-8i^3=8i$ ✓ ; $(\sqrt3+i)^2=2+2i\sqrt3$ puis $(2+2i\sqrt3)(\sqrt3+i)=2\sqrt3+2i+6i-2\sqrt3=8i$ ✓.</div>

<h4>Racine carrée sous forme algébrique, équation du second degré</h4>
<div class="meth"><b>Méthode.</b> Pour trouver $\delta=x+iy$ avec $\delta^2=a+ib$, on écrit les trois relations
$x^2-y^2=a$, $\ x^2+y^2=|a+ib|=\sqrt{a^2+b^2}$ (module de $\delta^2$) et $\ 2xy=b$.
Les deux premières donnent $x^2,y^2$ ; la troisième fixe le signe relatif de $x$ et $y$. <em>Exemple :</em> $\delta^2=3+4i$ : $|3+4i|=5$, $x^2=4$, $y^2=1$, $xy=2>0$ : $\delta=\pm(2+i)$ ✓ ($(2+i)^2=3+4i$). Autre : $-5+12i$ : module $13$, $x^2=4$, $y^2=9$, $xy=6>0$ : $\delta=\pm(2+3i)$ ✓.</div>

<div class="th"><b>Théorème 16 (équation du second degré dans ℂ).</b> Soit $a\ne0$, $b,c\in\mathbb C$, $\Delta=b^2-4ac$ et $\delta\in\mathbb C$ tel que $\delta^2=\Delta$. Les solutions de $az^2+bz+c=0$ sont $\dfrac{-b-\delta}{2a}$ et $\dfrac{-b+\delta}{2a}$ (une seule si $\Delta=0$). Leur somme est $-b/a$, leur produit $c/a$. Si $a,b,c$ sont réels et $\Delta<0$, les solutions sont les conjuguées $\dfrac{-b\pm i\sqrt{|\Delta|}}{2a}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Existence de $\delta$.</b> Tout complexe $\Delta$ possède une racine carrée $\delta$ : c'est le Théorème 14 avec $n=2$ (et $\delta=0$ si $\Delta=0$).</p>
<p>(1) <b>Forme canonique.</b> Pour $a\ne0$ : $az^2+bz+c=a\Big[\big(z+\tfrac b{2a}\big)^2-\tfrac{b^2-4ac}{4a^2}\Big]=a\Big[\big(z+\tfrac b{2a}\big)^2-\big(\tfrac\delta{2a}\big)^2\Big]$, puisque $\delta^2=\Delta$.</p>
<p>(2) <b>Factorisation.</b> Par différence de deux carrés : $az^2+bz+c=a\Big(z+\tfrac{b-\delta}{2a}\Big)\Big(z+\tfrac{b+\delta}{2a}\Big)=a(z-z_1)(z-z_2)$ avec $z_1=\frac{-b+\delta}{2a}$, $z_2=\frac{-b-\delta}{2a}$. Dans le corps $\mathbb C$, un produit est nul si et seulement si l'un des facteurs l'est : les solutions sont exactement $z_1$ et $z_2$ (confondues si $\Delta=0$, car alors $\delta=0$).</p>
<p>(3) <b>Somme et produit.</b> En développant $a(z-z_1)(z-z_2)=az^2-a(z_1+z_2)z+az_1z_2$ et en identifiant avec $az^2+bz+c$ : $z_1+z_2=-\frac ba$ et $z_1z_2=\frac ca$.</p>
<p>(4) <b>Cas réel, $\Delta<0$.</b> $\delta=i\sqrt{|\Delta|}$ vérifie $\delta^2=-|\Delta|=\Delta$. Les solutions sont $\frac{-b\pm i\sqrt{|\Delta|}}{2a}$ ; comme $a,b,\sqrt{|\Delta|}$ sont réels, ce sont deux complexes conjugués. ∎</p></details>
<div class="exm"><b>Exemple 5.</b> $z^2-(3+i)z+2+2i=0$ : $\Delta=(3+i)^2-4(2+2i)=8+6i-8-8i=-2i=(1-i)^2$. Solutions $\frac{(3+i)\pm(1-i)}2$ : $\;z_1=2$ et $z_2=1+i$. <em>Contrôle :</em> somme $=3+i$, produit $=2(1+i)=2+2i$ ✓.</div>
<div class="exm"><b>Exemple 6 ($z^4=-4$ et factorisation).</b> $-4=4e^{i\pi}$ donc les solutions sont $\sqrt2e^{i(\pi/4+k\pi/2)}=\pm1\pm i$. Et $z^4+4=(z^2+2z+2)(z^2-2z+2)$ : en développant, $(z^2+2)^2-(2z)^2=z^4+4z^2+4-4z^2$ ✓ (identité de Sophie Germain), avec racines $-1\pm i$ et $1\pm i$.</div>

<div class="th"><b>Théorème 17 (d'Alembert–Gauss, admis).</b> Tout polynôme non constant à coefficients complexes admet au moins une racine dans ℂ ; donc il est scindé : $P=\lambda\prod(z-z_i)$.
<br><i>Corollaire.</i> Si $P\in\mathbb R[X]$ et $z_0$ est racine, alors $\bar z_0$ aussi (car $P(\bar z_0)=\overline{P(z_0)}$) ; les polynômes irréductibles de $\mathbb R[X]$ sont de degré $\le2$.</div>

<div class="gl"><b>Pour aller plus loin ★★★ — un produit de sinus.</b> Pour $n\ge2$ : $\displaystyle\prod_{k=1}^{n-1}\sin\frac{k\pi}n=\frac n{2^{n-1}}$.
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $n\ge2$, $\omega=e^{2i\pi/n}$.</p>
<p>(1) <b>Factorisation.</b> D'après la Proposition 15, $z^n-1=\prod_{k=0}^{n-1}(z-\omega^k)=(z-1)\prod_{k=1}^{n-1}(z-\omega^k)$. Par ailleurs $z^n-1=(z-1)\big(1+z+\dots+z^{n-1}\big)$. Comme $\mathbb C[X]$ est intègre, on simplifie par $z-1$ : $1+z+\dots+z^{n-1}=\prod_{k=1}^{n-1}(z-\omega^k)$, égalité de polynômes.</p>
<p>(2) <b>Évaluation en $1$.</b> $\prod_{k=1}^{n-1}(1-\omega^k)=1+1+\dots+1=n$.</p>
<p>(3) <b>Module d'un facteur.</b> Par la Proposition 11, $1-\omega^k=1-e^{2ik\pi/n}=-2i\sin\frac{k\pi}n\,e^{ik\pi/n}$, donc $|1-\omega^k|=2\big|\sin\frac{k\pi}n\big|=2\sin\frac{k\pi}n$, car $0<\frac{k\pi}n<\pi$ pour $1\le k\le n-1$.</p>
<p>(4) <b>Conclusion.</b> En prenant le module de (2) : $\prod_{k=1}^{n-1}2\sin\frac{k\pi}n=n$, soit $\prod_{k=1}^{n-1}\sin\frac{k\pi}n=\frac n{2^{n-1}}$. <em>Contrôle :</em> $n=3$ : $\sin\frac\pi3\sin\frac{2\pi}3=\frac34=\frac3{2^2}$ ✓ ; $n=4$ : $\frac{\sqrt2}2\cdot1\cdot\frac{\sqrt2}2=\frac12=\frac4{2^3}$ ✓. ∎</p></details></div>

<h2 class="pc-th" id="c5">5. Exponentielle complexe</h2>

<div class="df"><b>Définition 18.</b> Pour $z=x+iy$, $e^z=e^x\,e^{iy}=e^x(\cos y+i\sin y)$.</div>
<div class="th"><b>Proposition 19.</b> (i) $e^{z+w}=e^ze^w$ ; (ii) $|e^z|=e^{\operatorname{Re}z}$ et $\arg e^z\equiv\operatorname{Im}z\ [2\pi]$ ; en particulier $e^z\ne0$ ; (iii) $e^z=e^w\iff z-w\in2i\pi\mathbb Z$ ; (iv) pour $a\ne0$, l'équation $e^z=a$ a pour solutions $z=\ln|a|+i\arg a+2ik\pi$, $k\in\mathbb Z$.
(v) Pour $\lambda=\alpha+i\beta\in\mathbb C$, la fonction $t\mapsto e^{\lambda t}$ est dérivable sur $\mathbb R$, de dérivée $\lambda e^{\lambda t}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Définition.</b> Pour $z=x+iy$ ($x,y$ réels), $e^z=e^x(\cos y+i\sin y)=e^xe^{iy}$.</p>
<p>(i) <b>Produit.</b> Pour $z=x+iy$ et $w=x'+iy'$ : $e^{z+w}=e^{x+x'}e^{i(y+y')}=e^xe^{x'}\,e^{iy}e^{iy'}=e^ze^w$ (exponentielle réelle et Proposition 8 (ii)).</p>
<p>(ii) <b>Module et argument.</b> $e^z=e^x\cdot e^{iy}$ avec $e^x>0$ : c'est l'écriture trigonométrique de $e^z$. Donc $|e^z|=e^x=e^{\operatorname{Re}z}$ et $\arg e^z\equiv y$ ; en particulier $|e^z|>0$ et $e^z\ne0$.</p>
<p>(iii) <b>Égalité.</b> Comme $e^w\ne0$, (i) donne $e^z=e^w\iff e^{z-w}=1$. Si $z-w=x+iy$, alors $e^{x+iy}=1$ impose (module) $e^x=1$, soit $x=0$, puis $e^{iy}=1$, soit $y\in2\pi\mathbb Z$ (Proposition 8 (iv)). La réciproque est claire.</p>
<p>(iv) <b>Équation $e^z=a$.</b> Pour $a\ne0$, $e^z=a\iff e^xe^{iy}=|a|e^{i\arg a}\iff e^x=|a|$ et $y\equiv\arg a\ [2\pi]$ (unicité de l'écriture trigonométrique) $\iff x=\ln|a|$ et $y=\arg a+2k\pi$, $k\in\mathbb Z$.</p>
<p>(v) <b>Dérivée.</b> $e^{\lambda t}=e^{\alpha t}\cos\beta t+ie^{\alpha t}\sin\beta t$ ; on dérive parties réelle et imaginaire : $e^{\alpha t}(\alpha\cos\beta t-\beta\sin\beta t)+ie^{\alpha t}(\alpha\sin\beta t+\beta\cos\beta t)$. Or $(\alpha+i\beta)(\cos\beta t+i\sin\beta t)=(\alpha\cos\beta t-\beta\sin\beta t)+i(\alpha\sin\beta t+\beta\cos\beta t)$ : la dérivée vaut $\lambda e^{\lambda t}$. ∎</p></details>
<div class="exm"><b>Exemple 7.</b> $e^z=1+i$ : $|1+i|=\sqrt2$, $\arg=\frac\pi4$, donc $z=\frac12\ln2+i\big(\frac\pi4+2k\pi\big)$, $k\in\mathbb Z$.</div>
<div class="att"><b>⚠ Piège.</b> L'exponentielle complexe n'est <em>pas injective</em> : $e^{2i\pi}=e^0=1$. Il n'y a pas de « $\ln$ complexe » globale : « $1=e^{2i\pi}\Rightarrow 1^{1/2}=e^{i\pi}=-1$ » est un faux raisonnement, de même que $\sqrt{-1}\sqrt{-1}=\sqrt{(-1)(-1)}=1$ : la racine carrée n'est définie que sur $\mathbb R_+$.</div>

<h2 class="pc-th" id="c6">6. Géométrie du plan complexe</h2>
<p>On identifie le plan muni d'un repère orthonormé direct au corps $\mathbb C$ : le point $M(x,y)$ a pour affixe $z=x+iy$. Pour $A,B,C$ d'affixes $a,b,c$ :</p>
<div class="th"><b>Proposition 20.</b> (i) $AB=|b-a|$. (ii) Si $A\ne B$ et $A\ne C$, $\ \dfrac{c-a}{b-a}$ a pour module $\dfrac{AC}{AB}$ et pour argument une mesure de l'angle orienté $(\overrightarrow{AB},\overrightarrow{AC})$. (iii) Pour $A\ne B$ et $A\ne C$ : $A,B,C$ sont alignés $\iff\dfrac{c-a}{b-a}\in\mathbb R$ ; $\ (AB)\perp(AC)\iff\dfrac{c-a}{b-a}\in i\mathbb R$. (iv) Le cercle de centre $\Omega$ et de rayon $r$ a pour équation $|z-\omega|=r$ ; la médiatrice de $[AB]$ a pour équation $|z-a|=|z-b|$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> Le plan est muni d'un repère orthonormé direct ; un point $M$ a pour affixe $z_M$ et un vecteur $\overrightarrow{MN}$ a pour affixe $z_N-z_M$.</p>
<p>(i) <b>Distance.</b> $AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}=|b-a|$.</p>
<p>(ii) <b>Quotient.</b> Écrivons $c-a=|c-a|e^{i\alpha}$ et $b-a=|b-a|e^{i\beta}$, où $\alpha$ et $\beta$ sont des mesures des arguments des vecteurs $\overrightarrow{AC}$ et $\overrightarrow{AB}$ (non nuls). Alors $\frac{c-a}{b-a}=\frac{AC}{AB}e^{i(\alpha-\beta)}$ ; c'est son écriture trigonométrique, et $\alpha-\beta$ est par définition une mesure de $(\overrightarrow{AB},\overrightarrow{AC})$.</p>
<p>(iii) <b>Alignement, orthogonalité.</b> Soit $q=\frac{c-a}{b-a}\ne0$. $A,B,C$ sont alignés si et seulement si $\overrightarrow{AC}=t\,\overrightarrow{AB}$ avec $t$ réel, c'est-à-dire $q=t\in\mathbb R$. $(AB)\perp(AC)$ si et seulement si l'angle $(\overrightarrow{AB},\overrightarrow{AC})\equiv\frac\pi2\ [\pi]$, c'est-à-dire $\arg q\equiv\frac\pi2\ [\pi]$, ce qui équivaut à $q\in i\mathbb R^*$ (Proposition 10).</p>
<p>(iv) <b>Lieux.</b> $M\in$ cercle de centre $\Omega$ et de rayon $r$ $\iff\Omega M=r\iff|z-\omega|=r$ par (i). $M$ est sur la médiatrice de $[AB]$ $\iff MA=MB\iff|z-a|=|z-b|$. ∎</p></details>

<div class="th"><b>Proposition 21 (similitudes directes).</b> La transformation $f:z\mapsto\alpha z+\beta$ ($\alpha\ne0$) multiplie les distances par $|\alpha|$ et les angles orientés sont conservés. Si $\alpha=1$ c'est la translation de vecteur d'affixe $\beta$. Si $\alpha\ne1$, elle a un unique point fixe $\omega=\dfrac\beta{1-\alpha}$ et $f(z)-\omega=\alpha(z-\omega)$ : c'est la composée de l'homothétie de centre $\Omega$ et de rapport $|\alpha|$ et de la rotation de centre $\Omega$ et d'angle $\arg\alpha$. En particulier $z\mapsto a+e^{i\varphi}(z-a)$ est la rotation de centre $A$ et d'angle $\varphi$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèse.</b> $f(z)=\alpha z+\beta$ avec $\alpha\ne0$.</p>
<p>(1) <b>Distances.</b> $|f(z)-f(z')|=|\alpha(z-z')|=|\alpha||z-z'|$.</p>
<p>(2) <b>Angles.</b> Pour $A,B,C$ distincts deux à deux, avec images $A',B',C'$ : $\frac{f(c)-f(a)}{f(b)-f(a)}=\frac{\alpha(c-a)}{\alpha(b-a)}=\frac{c-a}{b-a}$, donc, d'après la Proposition 20 (ii), $(\overrightarrow{A'B'},\overrightarrow{A'C'})=(\overrightarrow{AB},\overrightarrow{AC})$.</p>
<p>(3) <b>Cas $\alpha=1$.</b> $f(z)=z+\beta$ est la translation de vecteur d'affixe $\beta$.</p>
<p>(4) <b>Cas $\alpha\ne1$.</b> $f(\omega)=\omega\iff\omega(1-\alpha)=\beta\iff\omega=\frac\beta{1-\alpha}$ : le point fixe existe et est unique. Comme $\beta=\omega-\alpha\omega$, $f(z)-\omega=\alpha z+\beta-\omega=\alpha(z-\omega)$. Avec $\alpha=|\alpha|e^{i\varphi}$, le vecteur $\overrightarrow{\Omega M}$ d'affixe $z-\omega$ est transformé en $|\alpha|e^{i\varphi}(z-\omega)$ : on le tourne de $\varphi=\arg\alpha$ et on multiplie sa longueur par $|\alpha|$, les deux opérations commutant. C'est la composée de l'homothétie de centre $\Omega$ et de rapport $|\alpha|$ avec la rotation de centre $\Omega$ et d'angle $\arg\alpha$.</p>
<p>(5) <b>Rotation.</b> $z\mapsto a+e^{i\varphi}(z-a)$ correspond à $\alpha=e^{i\varphi}$ ($|\alpha|=1$) et au point fixe $a$ : c'est la rotation de centre $A$ et d'angle $\varphi$. ∎</p></details>
<div class="exm"><b>Exemple 8.</b> $f(z)=iz+2$ : $\omega=\frac2{1-i}=1+i$, rotation de centre $1+i$ et d'angle $\frac\pi2$. L'image de $3+i$ est $i(3+i)+2=1+3i$ ; <em>contrôle :</em> $(3+i)-\omega=2$, $\,i\cdot2=2i$, $\,\omega+2i=1+3i$ ✓.</div>

<div class="th"><b>Proposition 22 (triangle équilatéral).</b> Avec $j=e^{2i\pi/3}$, le triangle $ABC$ est équilatéral <em>direct</em> (sens trigonométrique) si et seulement si $a+jb+j^2c=0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Rappels.</b> $j=e^{2i\pi/3}$ vérifie $j^3=1$ et $1+j+j^2=0$ (Proposition 15 avec $n=3$). De plus $j^2=e^{4i\pi/3}=e^{i\pi}e^{i\pi/3}=-e^{i\pi/3}$, donc $e^{i\pi/3}=-j^2$.</p>
<p>(1) <b>Caractérisation du triangle équilatéral direct.</b> $ABC$ est équilatéral direct si et seulement si $AC=AB$ et $(\overrightarrow{AB},\overrightarrow{AC})\equiv\frac\pi3\ [2\pi]$ (l'angle au sommet d'un triangle équilatéral est $\frac\pi3$, et « direct » fixe son signe). D'après la Proposition 20 (ii), cela signifie $\frac{c-a}{b-a}=e^{i\pi/3}$ (module $\frac{AC}{AB}=1$, argument $\frac\pi3$). Réciproquement, si ce quotient vaut $e^{i\pi/3}$, le triangle est isocèle en $A$ d'angle $\frac\pi3$, donc équilatéral.</p>
<p>(2) <b>Transformation.</b> $\frac{c-a}{b-a}=-j^2\iff c=a-j^2(b-a)=(1+j^2)a-j^2b$. Or $1+j^2=-j$, donc $c=-ja-j^2b$.</p>
<p>(3) <b>Conclusion.</b> En multipliant par $j^2\ne0$ (étape réversible) : $j^2c=-j^3a-j^4b=-a-jb$, c'est-à-dire $a+jb+j^2c=0$. ∎</p></details>

<div class="exm"><b>Exemple 9 (lieu de points).</b> $\{z:|z-1|=|z+i|\}$ est la médiatrice de $[A_1A_2]$ avec $a_1=1$, $a_2=-i$ ; en coordonnées $(x-1)^2+y^2=x^2+(y+1)^2\iff-2x+1=2y+1\iff y=-x$ ✓.
<br><b>Exemple 10 (cercle d'Apollonius ★★).</b> $|z-1|=2|z+1|$ : on élève au carré, $(x-1)^2+y^2=4\big((x+1)^2+y^2\big)\iff3x^2+3y^2+10x+3=0\iff\big(x+\tfrac53\big)^2+y^2=\tfrac{16}9$ : cercle de centre $-\frac53$ et de rayon $\frac43$. <em>Contrôle :</em> $z=-\frac13$ : $|{-\frac13-1}|=\frac43$ et $2|{-\frac13+1}|=\frac43$ ✓.</div>

<h2 class="pc-th" id="c9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Passer de la forme algébrique à la forme exponentielle.</b><ol><li>Calculer $|z|=\sqrt{a^2+b^2}$.</li><li>Factoriser : $z=|z|\big(\frac a{|z|}+i\frac b{|z|}\big)$.</li><li>Reconnaître un angle $\theta$ avec $\cos\theta=\frac a{|z|}$ et $\sin\theta=\frac b{|z|}$ (les deux, pas un seul) ; écrire $z=|z|e^{i\theta}$.</li></ol><em>Exemple.</em> $-1+i$ : $|z|=\sqrt2$, $\cos\theta=-\frac{\sqrt2}2$, $\sin\theta=\frac{\sqrt2}2$, donc $\theta=\frac{3\pi}4$ et $-1+i=\sqrt2e^{3i\pi/4}$.</div>
<div class="meth"><b>Méthode 2 — Calculer une puissance.</b><ol><li>Passer en forme exponentielle.</li><li>Appliquer $(\rho e^{i\theta})^n=\rho^ne^{in\theta}$.</li><li>Réduire l'angle modulo $2\pi$.</li></ol><em>Exemple.</em> $(1+i)^8=\big(\sqrt2e^{i\pi/4}\big)^8=16e^{2i\pi}=16$ ; $(1+i\sqrt3)^{12}=2^{12}e^{4i\pi}=4096$ ✓.</div>
<div class="meth"><b>Méthode 3 — Résoudre $z^n=a$.</b><ol><li>Écrire $a=re^{i\theta}$ (si $a=0$, seule solution $0$).</li><li>Une solution : $z_0=r^{1/n}e^{i\theta/n}$.</li><li>Les autres : $z_k=z_0\,\omega^k$ avec $\omega=e^{2i\pi/n}$, $0\le k<n$.</li><li>Contrôler en élevant une solution à la puissance $n$.</li></ol><em>Exemple.</em> $z^3=8i$ : $z_0=2e^{i\pi/6}=\sqrt3+i$, puis multiplication par $j$ et $j^2$ (Exemple 4).</div>
<div class="meth"><b>Méthode 4 — Résoudre une équation du second degré complexe.</b><ol><li>Calculer $\Delta=b^2-4ac$.</li><li>Trouver $\delta$ avec $\delta^2=\Delta$ (forme algébrique, méthode des trois relations).</li><li>Solutions $\frac{-b\pm\delta}{2a}$ ; contrôler somme $=-\frac ba$ et produit $=\frac ca$.</li></ol><em>Exemple.</em> voir l'Exemple 5 ($z^2-(3+i)z+2+2i=0$ : $2$ et $1+i$).</div>
<div class="meth"><b>Méthode 5 — Linéariser ou factoriser une somme d'exponentielles.</b><ol><li>Écrire $\cos$, $\sin$ avec Euler, développer au binôme.</li><li>Regrouper $e^{ik\theta}$ et $e^{-ik\theta}$ : $2\cos k\theta$ (ou $2i\sin k\theta$).</li><li>Pour une <em>somme</em> $e^{ia}\pm e^{ib}$ : factoriser par l'angle moitié $e^{i(a+b)/2}$.</li></ol><em>Exemple.</em> $\sin a+\sin b=\operatorname{Im}\big(e^{ia}+e^{ib}\big)=\operatorname{Im}\big(2\cos\frac{a-b}2e^{i(a+b)/2}\big)=2\cos\frac{a-b}2\sin\frac{a+b}2$.</div>
<div class="meth"><b>Méthode 6 — Traduire un problème géométrique.</b><ol><li>Nommer les affixes $a,b,c$.</li><li>Calculer le quotient $q=\frac{c-a}{b-a}$.</li><li>$|q|=\frac{AC}{AB}$ ; $q\in\mathbb R\Rightarrow$ alignés ; $q\in i\mathbb R\Rightarrow$ perpendiculaires ; $q=\pm i\Rightarrow$ rectangle isocèle en $A$.</li></ol><em>Exemple.</em> $a=0$, $b=1+i$, $c=-1+i$ : $q=\frac{-1+i}{1+i}=\frac{(-1+i)(1-i)}2=i$ : $ABC$ est rectangle isocèle en $A$ ✓.</div>
<div class="meth"><b>Méthode 7 — Déterminer un lieu $\{z:|z-a|=k|z-b|\}$.</b><ol><li>Élever au carré (les modules sont positifs).</li><li>Poser $z=x+iy$ et développer.</li><li>Reconnaître droite ($k=1$) ou cercle ($k\ne1$) par la forme canonique.</li></ol><em>Exemple.</em> Exemple 10 (cercle de centre $-\frac53$ et de rayon $\frac43$).</div>
<div class="meth"><b>Méthode 8 — Calculer $\sum\cos k\theta$ ou $\sum\sin k\theta$.</b><ol><li>Écrire la somme comme partie réelle (ou imaginaire) de $\sum_k e^{ik\theta}$.</li><li>Si $e^{i\theta}\ne1$ (soit $\theta\notin2\pi\mathbb Z$), appliquer la somme géométrique : $\sum_{k=0}^ne^{ik\theta}=\frac{1-e^{i(n+1)\theta}}{1-e^{i\theta}}$.</li><li>Factoriser numérateur et dénominateur par l'angle moitié : $1-e^{i\alpha}=-2i\sin\frac\alpha2\,e^{i\alpha/2}$.</li><li>Séparer module et phase, puis prendre $\operatorname{Re}$ ou $\operatorname{Im}$. Traiter à part le cas $\theta\in2\pi\mathbb Z$ (somme $=n+1$ pour les cosinus, $0$ pour les sinus).</li></ol><em>Exemple chiffré.</em> $\displaystyle\sum_{k=0}^n\cos k\theta=\frac{\sin\frac{(n+1)\theta}2}{\sin\frac\theta2}\cos\frac{n\theta}2$. Pour $n=2$, $\theta=\frac\pi3$ : $1+\frac12-\frac12=1$ ; formule : $\frac{\sin\frac\pi2}{\sin\frac\pi6}\cos\frac\pi3=\frac1{1/2}\cdot\frac12=1$ ✓. Pour $n=3$, $\theta=\frac\pi2$ : $1+0-1+0=0$ ; formule : $\sin\pi=0$ ✓.<br><em>À éviter.</em> Oublier le cas $\sin\frac\theta2=0$, ou factoriser par $e^{i\alpha}$ au lieu de $e^{i\alpha/2}$ (on n'obtient alors plus un sinus réel).</div>
<div class="meth"><b>Méthode 9 — Montrer qu'un complexe est réel, imaginaire pur ou de module 1.</b><ol><li>Réel : $z=\bar z$ ; imaginaire pur : $z=-\bar z$ ; de module $1$ : $z\bar z=1$, c'est-à-dire $\bar z=\frac1z$.</li><li>Calculer $\bar z$ en conjuguant chaque opération (somme, produit, quotient), $t$ étant supposé réel dans les paramètres.</li><li>Comparer à $z$ ou à $\frac1z$.</li></ol><em>Exemple chiffré.</em> $z=\frac{1+it}{1-it}$ ($t\in\mathbb R$) : $\bar z=\frac{1-it}{1+it}=\frac1z$, donc $|z|=1$. Pour $t=2$ : $z=\frac{(1+2i)^2}5=\frac{-3+4i}5$ et $|z|^2=\frac9{25}+\frac{16}{25}=1$ ✓ ; pour $t=1$ : $z=\frac{(1+i)^2}2=i$ ✓.<br><em>À éviter.</em> Vérifier seulement sur quelques valeurs de $t$ : un calcul de $\bar z$ avec $t$ quelconque est la preuve.</div>
<div class="meth"><b>Méthode 10 — Écrire $a\cos t+b\sin t$ sous la forme $r\cos(t-\varphi)$.</b><ol><li>Poser $r=\sqrt{a^2+b^2}$ (module de $a+ib$).</li><li>Écrire $a+ib=re^{i\varphi}$ (Méthode 1).</li><li>Utiliser $a\cos t+b\sin t=\operatorname{Re}\big((a-ib)e^{it}\big)=\operatorname{Re}\big(re^{i(t-\varphi)}\big)=r\cos(t-\varphi)$.</li><li>Conséquences : amplitude $r$, maximum $r$ atteint en $t=\varphi$, résolution de $a\cos t+b\sin t=c$ possible ssi $|c|\le r$.</li></ol><em>Exemple chiffré.</em> $3\cos t+4\sin t=5\cos(t-\varphi)$ avec $\varphi=\arctan\frac43\approx0{,}9273$ : en $t=0$, $5\cos\varphi=5\cdot\frac35=3$ ✓. Résoudre $3\cos t+4\sin t=\frac52$ : $\cos(t-\varphi)=\frac12$, $t=\varphi\pm\frac\pi3\ [2\pi]$.<br><em>À éviter.</em> Prendre $\varphi=\arctan\frac ba$ sans regarder le signe de $a$ (il faut $\cos\varphi=\frac ar$ <em>et</em> $\sin\varphi=\frac br$).</div>
<div class="meth"><b>Méthode 11 — Résoudre une équation contenant $z$ et $\bar z$.</b><ol><li>Prendre le module : $|z|$ vérifie une équation réelle simple, ce qui donne $z=0$ ou la valeur de $|z|$.</li><li>Pour $z\ne0$, multiplier par $z$ pour utiliser $z\bar z=|z|^2$ et se ramener à une équation en $z$ seul.</li><li>En cas de doute : poser $z=x+iy$ et séparer partie réelle et imaginaire (système réel).</li><li>Vérifier chaque solution dans l'équation de départ (le module et la multiplication par $z$ ne donnent qu'une implication).</li></ol><em>Exemple chiffré.</em> $z^2=\bar z$ : $|z|^2=|z|$, donc $z=0$ ou $|z|=1$ ; alors $\bar z=\frac1z$ et $z^3=1$ : $z\in\{0,1,j,j^2\}$ (4 solutions). Contrôle : $j^2=e^{4i\pi/3}=\overline{e^{2i\pi/3}}=\bar j$ ✓.<br><em>À éviter.</em> Oublier la solution $z=0$ avant de diviser par $z$ ou de multiplier par $\frac1z$.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>une puissance $z^n$, une racine $n$-ième</td><td>forme exponentielle (Méthodes 1, 2, 3)</td></tr>
<tr><td>$\sum\cos k\theta$, $\sum\sin k\theta$, $\sum\binom nk\cos k\theta$</td><td>partie réelle/imaginaire d'une somme géométrique ou du binôme (Méthode 8)</td></tr>
<tr><td>$\cos^p t\sin^q t$ en fonction de $\cos kt$ ; $\cos nt$ en polynôme de $\cos t$</td><td>Euler + binôme (Méthode 5) ; Moivre (partie réelle de $(\cos t+i\sin t)^n$)</td></tr>
<tr><td>« montrer que $z$ est réel / imaginaire pur / unitaire »</td><td>$z=\bar z$, $z=-\bar z$, $z\bar z=1$ (Méthode 9)</td></tr>
<tr><td>un lieu, un alignement, un angle droit</td><td>quotient $\frac{c-a}{b-a}$ (Méthode 6) ou lieu $|z-a|=k|z-b|$ (Méthode 7)</td></tr>
<tr><td>$a\cos t+b\sin t$</td><td>amplitude-phase (Méthode 10)</td></tr>
<tr><td>équation avec $\bar z$</td><td>module, puis multiplication par $z$ (Méthode 11)</td></tr>
</tbody></table>
<h2 class="pc-th" id="c7">7. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Racines et factorisation</h3><p>Résoudre dans $\mathbb C$ : $z^2-2z+5=0$ puis $z^3=-8$.</p>
<details><summary>Solution</summary><div>$\Delta=4-20=-16=(4i)^2$, donc $z=\frac{2\pm4i}2=1\pm2i$ ; contrôle : somme $2$, produit $1+4=5$ ✓. Pour $z^3=-8=8e^{i\pi}$ : $z=2e^{i(\pi+2k\pi)/3}$, soit $2e^{i\pi/3}=1+i\sqrt3$, $\ 2e^{i\pi}=-2$, $\ 2e^{i5\pi/3}=1-i\sqrt3$. Contrôle : $z^3+8=(z+2)(z^2-2z+4)$ et $z^2-2z+4$ a pour racines $1\pm i\sqrt3$ ✓.</div></details></div>

<div class="pc-ex"><h3><span>2</span>Disque unité et quotient ★★</h3><p>Soient $z,w\in\mathbb C$ avec $|z|<1$ et $|w|<1$. Montrer que $|1-\bar zw|^2-|w-z|^2=(1-|z|^2)(1-|w|^2)$ et en déduire $\left|\dfrac{w-z}{1-\bar zw}\right|<1$.</p>
<details><summary>Solution</summary><div>$|1-\bar zw|^2=1-2\operatorname{Re}(\bar zw)+|z|^2|w|^2$ et $|w-z|^2=|w|^2+|z|^2-2\operatorname{Re}(w\bar z)$ ; la différence est $1+|z|^2|w|^2-|z|^2-|w|^2=(1-|z|^2)(1-|w|^2)>0$. Donc $|w-z|<|1-\bar zw|$ (en particulier $1-\bar zw\ne0$) et le quotient est de module $<1$. Contrôle : $z=\frac12$, $w=\frac i2$ : $1-\bar zw=1-\frac i4$, $|\cdot|^2=\frac{17}{16}$ ; $|w-z|^2=\frac12$ ; différence $\frac{9}{16}=\frac34\cdot\frac34$ ✓.</div></details></div>

<div class="pc-ex"><h3><span>3</span>Linéarisation et intégrale</h3><p>Calculer $\displaystyle\int_0^{\pi}\cos^3 t\,dt$ en linéarisant.</p>
<details><summary>Solution</summary><div>Exemple 1 : $\cos^3t=\frac{\cos3t+3\cos t}4$. Primitive : $\frac{\sin3t}{12}+\frac{3\sin t}4$, qui vaut $0$ en $0$ et en $\pi$ : l'intégrale est $0$ ✓ (par symétrie $t\mapsto\pi-t$, $\cos^3$ change de signe : cohérent).</div></details></div>

<div class="pc-ex"><h3><span>4</span>Somme d'un cours de concours</h3><p>Pour $\theta\notin2\pi\mathbb Z$, calculer $S=\sum_{k=0}^{n}\sin\big((2k+1)\theta\big)$. ★★</p>
<details><summary>Solution</summary><div>$S=\operatorname{Im}\Big(e^{i\theta}\sum_{k=0}^ne^{2ik\theta}\Big)$. Si $\theta\notin\pi\mathbb Z$, la Proposition 13 appliquée à l'angle $2\theta$ donne $\sum_ke^{2ik\theta}=\frac{\sin((n+1)\theta)}{\sin\theta}e^{in\theta}$, donc $S=\dfrac{\sin((n+1)\theta)}{\sin\theta}\sin((n+1)\theta)=\dfrac{\sin^2((n+1)\theta)}{\sin\theta}$. Contrôle : $n=1$, $\theta=\frac\pi2$ : $\sin\frac\pi2+\sin\frac{3\pi}2=0$ ; formule : $\sin^2\pi/1=0$ ✓. Si $\theta\in\pi\mathbb Z\setminus2\pi\mathbb Z$ (soit $\theta\equiv\pi\ [2\pi]$), tous les $\sin((2k+1)\theta)$ sont nuls et $S=0$.</div></details></div>

<div class="pc-ex"><h3><span>5</span>Somme de carrés de distances</h3><p>Soit $n\ge3$ et $A_k$ d'affixe $\omega^k$, $\omega=e^{2i\pi/n}$. Calculer $\sum_{k=0}^{n-1}A_0A_k^2$. ★★</p>
<details><summary>Solution</summary><div>$A_0A_k^2=|\omega^k-1|^2=(\omega^k-1)(\omega^{-k}-1)=2-\omega^k-\omega^{-k}$. Comme $n\ge2$, $\sum\omega^k=0$ et $\sum\omega^{-k}=\overline{\sum\omega^k}=0$ : la somme vaut $2n$. Contrôle : $n=4$ (carré inscrit dans le cercle unité) : $0+2+4+2=8=2\cdot4$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>6</span>Valeur exacte de $\cos\frac{2\pi}5$</h3><p>Montrer que $\cos\frac{2\pi}5=\frac{\sqrt5-1}4$.</p>
<details><summary>Solution</summary><div>Soit $\omega=e^{2i\pi/5}$ ; $1+\omega+\omega^2+\omega^3+\omega^4=0$ (Prop. 15). On divise par $\omega^2$ : $\omega^{-2}+\omega^{-1}+1+\omega+\omega^2=0$, soit $1+2\cos\frac{2\pi}5+2\cos\frac{4\pi}5=0$. Avec $c=\cos\frac{2\pi}5$ et $\cos\frac{4\pi}5=2c^2-1$ : $4c^2+2c-1=0$, de racines $\frac{-1\pm\sqrt5}4$. Comme $c>0$ ($\frac{2\pi}5<\frac\pi2$), $c=\frac{\sqrt5-1}4$ ✓ (≈ 0,309).</div></details></div>

<div class="pc-ex"><h3><span>7</span>Somme des inverses</h3><p>Pour $n\ge1$ et $z\notin\mathbb U_n$, montrer $\displaystyle\sum_{k=0}^{n-1}\frac1{z-\omega^k}=\frac{nz^{n-1}}{z^n-1}$ ; en déduire $\displaystyle\sum_{k=0}^{n-1}\frac1{2-\omega^k}=\frac{n\,2^{n-1}}{2^n-1}$.</p>
<details><summary>Solution</summary><div>Avec $P=z^n-1=\prod_k(z-\omega^k)$, la dérivée d'un produit donne $P'=\sum_k\prod_{j\ne k}(z-\omega^j)$, donc $\frac{P'}P=\sum_k\frac1{z-\omega^k}$ (pour $P(z)\ne0$) ; or $P'=nz^{n-1}$. En $z=2$ : $\frac{n2^{n-1}}{2^n-1}$. Contrôle : $n=3$ : $\frac{3\cdot4}{7}$ ; direct : somme $=\frac{12}7$ ✓ (calculée numériquement).</div></details></div>

<div class="pc-ex"><h3><span>8</span>Filtre de racines de l'unité</h3><p>Montrer que $\displaystyle\sum_{0\le3k\le n}\binom n{3k}=\frac{2^n+2\cos\frac{n\pi}3}3$.</p>
<details><summary>Solution</summary><div>Avec $j=e^{2i\pi/3}$, $\sum_{m=0}^2(1+j^m)^n=\sum_k\binom nk\sum_{m=0}^2j^{mk}=3\sum_{3\mid k}\binom nk$ (Prop. 15). Or $1+1=2$, $1+j=-j^2=e^{i\pi/3}$, $1+j^2=e^{-i\pi/3}$ : le membre de gauche vaut $2^n+2\cos\frac{n\pi}3$. Contrôle : $n=6$ : $1+20+1=22=\frac{64+2}3$ ✓ ; $n=7$ : $1+35+7=43=\frac{128+1}3$ ✓.</div></details></div>

<div class="pc-ex"><h3><span>9</span>Transformation de Cayley</h3><p>Déterminer l'ensemble des $z\ne-1$ tels que $\frac{z-1}{z+1}\in i\mathbb R$. Puis, pour $z\in\mathbb U\setminus\{1\}$, calculer $\operatorname{Re}\frac1{1-z}$.</p>
<details><summary>Solution</summary><div>$\operatorname{Re}\big(\frac{z-1}{z+1}\big)$ a le signe de $\operatorname{Re}\big((z-1)(\bar z+1)\big)$ (on multiplie par $|z+1|^2>0$) ; $(z-1)(\bar z+1)=|z|^2-1+(z-\bar z)$ avec $z-\bar z\in i\mathbb R$, donc la partie réelle est $|z|^2-1$. L'ensemble cherché est le cercle unité privé de $-1$. Pour $z\in\mathbb U\setminus\{1\}$ : $\frac1{1-z}=\frac{1-\bar z}{|1-z|^2}$, $|1-z|^2=2-2\operatorname{Re}z$, donc $\operatorname{Re}\frac1{1-z}=\frac{1-\operatorname{Re}z}{2-2\operatorname{Re}z}=\frac12$ : les images des points du cercle sont sur la droite $\operatorname{Re}=\frac12$ ✓.</div></details></div>

<div class="pc-ex"><h3><span>10</span>Une équation à racines imaginaires pures</h3><p>Résoudre $(z+1)^n=(z-1)^n$ dans $\mathbb C$ ($n\ge2$).</p>
<details><summary>Solution</summary><div>$z=1$ n'est pas solution ; on pose $u=\frac{z+1}{z-1}$, l'équation devient $u^n=1$, $u=\omega^k$ avec $u\ne1$ (car $u=1$ est impossible : $z+1=z-1$), soit $k=1,\dots,n-1$. Alors $z=\frac{u+1}{u-1}$ ; avec $u=e^{i\alpha}$, $\alpha=\frac{2k\pi}n$ : $z=\frac{2\cos\frac\alpha2\,e^{i\alpha/2}}{2i\sin\frac\alpha2\,e^{i\alpha/2}}=-i\cot\frac{k\pi}n$. Il y a $n-1$ solutions, toutes imaginaires pures, ce qui est cohérent avec le degré $n-1$ du polynôme $(z+1)^n-(z-1)^n$ (coefficient dominant $2n$). Contrôle numérique pour $n=5$ ✓.</div></details></div>

<h2 class="pc-th" id="cp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>« $z\le w$ », « $z>0$ » pour $z\notin\mathbb R$</td><td>Aucun ordre sur $\mathbb C$ : comparer des modules, $|z|\le|w|$.</td></tr>
<tr><td>$|z+w|=|z|+|w|$</td><td>Seulement $\le$ ; égalité si $w=\lambda z$, $\lambda\ge0$. Ex. $|1+i|=\sqrt2<2$.</td></tr>
<tr><td>$|z|^2=z^2$</td><td>$|z|^2=z\bar z$ ; $z^2$ est un complexe en général non réel.</td></tr>
<tr><td>$\sqrt{-1}\sqrt{-1}=\sqrt{1}=1$</td><td>$\sqrt{\ }$ n'est définie que sur $\mathbb R_+$ ; écrire $\delta^2=-1$, $\delta=\pm i$.</td></tr>
<tr><td>« $\arg z=\dots$ » sans modulo ; $\arg(z+w)$ par une formule</td><td>$\arg$ est défini modulo $2\pi$, et n'a pas de formule pour une somme ; $\arg0$ n'existe pas.</td></tr>
<tr><td>$|1+e^{i\theta}|=2\cos\frac\theta2$ pour tout $\theta$</td><td>Module $=2|\cos\frac\theta2|$ ; si $\cos\frac\theta2<0$, l'argument est $\frac\theta2+\pi$.</td></tr>
<tr><td>$e^z=e^w\Rightarrow z=w$</td><td>Seulement $z-w\in2i\pi\mathbb Z$ (exp non injective) ; pas de $\ln$ complexe global.</td></tr>
<tr><td>$1=e^{2i\pi}\Rightarrow\sqrt1=e^{i\pi}=-1$</td><td>Faux : la racine n'est pas compatible avec le choix de l'argument.</td></tr>
<tr><td>$z^n=a$ a une solution</td><td>$n$ solutions si $a\ne0$ (Théorème 14) : $z_0\,\mathbb U_n$.</td></tr>
<tr><td>Racines carrées : « $\sqrt{a+ib}=\sqrt a+i\sqrt b$ »</td><td>Résoudre $x^2-y^2=a$, $x^2+y^2=|a+ib|$, $2xy=b$.</td></tr>
<tr><td>Racines non réelles d'un polynôme réel isolées</td><td>Elles vont par paires conjuguées ($P(\bar z_0)=\overline{P(z_0)}$).</td></tr>
<tr><td>Alignés $\iff\frac{c-a}{b-a}\in i\mathbb R$</td><td>Alignés $\iff\in\mathbb R$ ; $\in i\mathbb R\iff$ perpendiculaires.</td></tr>
</tbody></table>

<h2 class="pc-th" id="c8">8. À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Démontrer l'inégalité triangulaire, son cas d'égalité et l'inégalité triangulaire inverse.</li>
<li>Établir $e^{i(a+b)}=e^{ia}e^{ib}$ à partir des formules d'addition, et en déduire Moivre.</li>
<li>Montrer qu'un complexe non nul a une écriture trigonométrique unique ($\rho$ et $\theta$ mod $2\pi$).</li>
<li>Résoudre $z^n=a$ ; démontrer que $\sum_{k=0}^{n-1}\omega^{jk}=0$ si $n\nmid j$.</li>
<li>Résoudre une équation du second degré complexe : $\Delta$, racine carrée algébrique, contrôle somme/produit.</li>
<li>Linéariser $\cos^p\theta\sin^q\theta$ ; exprimer $\cos n\theta$ ; calculer $\sum\cos k\theta$ avec la méthode de l'angle moitié.</li>
<li>Traduire alignement, orthogonalité, rotation et cercle en complexes ; identifier $z\mapsto\alpha z+\beta$.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI) du ministère de l'Enseignement supérieur. Rédaction, démonstrations et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    """Contrôle numérique de chaque exemple chiffré du cours (échoue le build en cas d'écart)."""
    ok = lambda a, b, e=1e-9: abs(a - b) < e
    for th in (0.3, 1.7, -2.2):  # Ex 1 linéarisation, Ex 2 cos 3θ, cos θ + √3 sin θ
        assert ok(math.cos(th)**3, (math.cos(3*th) + 3*math.cos(th))/4)
        assert ok(math.cos(3*th), 4*math.cos(th)**3 - 3*math.cos(th))
        assert ok(math.cos(th) + math.sqrt(3)*math.sin(th), 2*math.cos(th - math.pi/3))
    for th in (math.pi/2, math.pi/6):
        assert ok(math.cos(th) + math.sqrt(3)*math.sin(th), math.sqrt(3))
    for th in (0.4, 2.0, 4*math.pi/3, 5.0):  # Prop 11 et piège du signe
        z = 1 + cmath.exp(1j*th); assert abs(z - 2*math.cos(th/2)*cmath.exp(1j*th/2)) < 1e-9
    assert abs(1 + cmath.exp(4j*math.pi/3) - cmath.exp(-1j*math.pi/3)) < 1e-9
    for n in (1, 2, 5, 8):  # sommes trigonométriques
        for th in (0.7, 2.5, 4.1):
            s = sum(cmath.exp(1j*k*th) for k in range(n+1))
            assert abs(s - math.sin((n+1)*th/2)/math.sin(th/2)*cmath.exp(1j*n*th/2)) < 1e-9
            assert ok(sum(math.comb(n, k)*math.cos(k*th) for k in range(n+1)), 2**n*math.cos(th/2)**n*math.cos(n*th/2))
            assert ok(sum(math.sin((2*k+1)*th) for k in range(n+1)), math.sin((n+1)*th)**2/math.sin(th))
    assert ok(sum(math.cos(k*math.pi/2) for k in range(3)), 0) and ok(sum(math.sin(k*math.pi/2) for k in range(3)), 1)
    assert abs((-2j)**3 - 8j) < 1e-9 and abs((3**.5+1j)**3 - 8j) < 1e-9   # Ex 4 racines cubiques de 8i
    for n in (2, 3, 4, 7, 12):  # racines de l'unité, produit, produit de sinus
        w = cmath.exp(2j*math.pi/n)
        for j in range(-5, 12):
            s = sum(w**(j*k) for k in range(n)); assert abs(s - (n if j % n == 0 else 0)) < 1e-9
        p = 1
        for k in range(n): p *= w**k
        assert abs(p - (-1)**(n-1)) < 1e-9
        assert ok(math.prod(math.sin(k*math.pi/n) for k in range(1, n)), n/2**(n-1))
        assert abs(sum(abs(w**k - 1)**2 for k in range(n)) - 2*n) < 1e-9   # ex 5
    assert abs((2+1j)**2 - (3+4j)) < 1e-12 and abs((2+3j)**2 - (-5+12j)) < 1e-12
    d = (3+1j)**2 - 4*(2+2j); assert d == -2j and (1-1j)**2 == -2j
    for z in (2, 1+1j): assert abs(z*z - (3+1j)*z + 2 + 2j) < 1e-12
    for z in (1+1j, 1-1j, -1+1j, -1-1j):
        assert abs(z**4 + 4) < 1e-12 and abs(z**4 + 4 - (z*z+2*z+2)*(z*z-2*z+2)) < 1e-12
    assert abs((1+1j)**2*(1+1j)**2 + 4) < 1e-12
    z = 0.5*math.log(2) + 1j*(math.pi/4 + 2*math.pi); assert abs(cmath.exp(z) - (1+1j)) < 1e-12   # e^z = 1+i
    f = lambda z: 1j*z + 2; assert f(1+1j) == 1+1j and f(3+1j) == 1+3j
    j = cmath.exp(2j*math.pi/3)
    for a, b in ((0, 1), (1+2j, 3-1j), (-2+1j, 0.5j)):   # équilatéral direct <=> a + j b + j² c = 0
        c = a + cmath.exp(1j*math.pi/3)*(b - a)
        assert abs(a + j*b + j*j*c) < 1e-12
        c2 = a + cmath.exp(-1j*math.pi/3)*(b - a); assert abs(a + j*b + j*j*c2) > 1e-6   # indirect : faux
    for x, y in ((0.3, -0.3), (2, -2)): assert ok(abs(complex(x, y) - 1), abs(complex(x, y) + 1j))
    for t in (0.0, 1.1, 2.9):  # cercle d'Apollonius : points (-5/3 + 4/3 cos t, 4/3 sin t)
        z = complex(-5/3 + 4/3*math.cos(t), 4/3*math.sin(t)); assert ok(abs(z - 1), 2*abs(z + 1))
    for z, w in ((0.5, 0.5j), (0.3+0.4j, -0.2+0.6j)):  # exercice 2 : disque unité
        assert ok(abs(1 - z.conjugate()*w)**2 - abs(w - z)**2, (1 - abs(z)**2)*(1 - abs(w)**2))
    assert ok(abs(1 - 0.5*0.5j)**2, 17/16) and ok(abs(0.5j-0.5)**2, .5)
    # exercice 3 : ∫0^π cos³ = 0 par primitive sin3t/12 + 3 sin t/4
    F = lambda t: math.sin(3*t)/12 + 3*math.sin(t)/4; assert ok(F(math.pi) - F(0), 0)
    assert abs((1+1j*3**.5)**1 - 2*cmath.exp(1j*math.pi/3)) < 1e-12
    w5 = cmath.exp(2j*math.pi/5); assert ok(math.cos(2*math.pi/5), (5**.5-1)/4)
    for n in (3, 5):
        w = cmath.exp(2j*math.pi/n); assert abs(sum(1/(2-w**k) for k in range(n)) - n*2**(n-1)/(2**n-1)) < 1e-9
    for n in range(1, 12): assert ok(sum(math.comb(n, k) for k in range(0, n+1, 3)), (2**n + 2*math.cos(n*math.pi/3))/3)
    for z in (cmath.exp(0.7j), cmath.exp(2.9j)): assert ok((1/(1-z)).real, .5) and ok(((z-1)/(z+1)).real, 0)
    for k in range(1, 5): zz = -1j/math.tan(k*math.pi/5); assert abs((zz+1)**5 - (zz-1)**5) < 1e-9
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    import math, cmath
    ok = lambda a, b, e=1e-9: abs(a - b) < e
    for n, th in ((2, math.pi/3), (3, math.pi/2), (7, 0.9), (5, 2.4)):   # M8
        s = sum(math.cos(k*th) for k in range(n+1))
        assert ok(s, math.sin((n+1)*th/2)/math.sin(th/2)*math.cos(n*th/2))
    assert ok(sum(math.cos(k*math.pi/3) for k in range(3)), 1) and ok(sum(math.cos(k*math.pi/2) for k in range(4)), 0)
    for t in (0.3, 1.0, 2.0, -3.1):   # M9
        z = (1 + 1j*t)/(1 - 1j*t); assert ok(abs(z), 1) and abs(z.conjugate() - 1/z) < 1e-9
    assert ok(abs((-3 + 4j)/5), 1) and abs((1 + 2j)**2/5 - (-3 + 4j)/5) < 1e-12 and abs((1 + 1j)**2/2 - 1j) < 1e-12
    phi = math.atan(4/3)   # M10
    assert ok(phi, 0.9272952180) and ok(5*math.cos(phi), 3)
    for t in (0.1, 1.9, -2.4):
        assert ok(3*math.cos(t) + 4*math.sin(t), 5*math.cos(t - phi))
    for t in (phi + math.pi/3, phi - math.pi/3): assert ok(3*math.cos(t) + 4*math.sin(t), 2.5)
    j = cmath.exp(2j*math.pi/3)   # M11
    for z in (0, 1, j, j*j): assert abs(z**2 - z.conjugate() if z != 0 else 0) < 1e-12
    assert abs(j*j - j.conjugate()) < 1e-12
    sol = [complex(x, y) for x in (k/20 for k in range(-40, 41)) for y in (k/20 for k in range(-40, 41)) if abs((x + 1j*y)**2 - (x - 1j*y)) < 1e-9]
    assert len(sol) == 2   # sur la grille, seules 0 et 1 sont représentables : 4 solutions au total



def verifier():
    _v0()
    _verifier_meth2()
