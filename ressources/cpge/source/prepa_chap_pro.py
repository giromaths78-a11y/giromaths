# Cours CPGE « Probabilités sur un univers fini » (MPSI / PCSI), KaTeX, verifier() (fractions + énumération) à chaque build.
import itertools
import math
from fractions import Fraction as Fr
from math import comb, factorial

ID, TITRE, AN = "pro", "Probabilités sur un univers fini", 1
RESUME = "Espace probabilisé fini, conditionnement, formules des probabilités composées et totales, Bayes, indépendance, variables aléatoires, espérance, variance, lois usuelles, Markov et Tchebychev. Preuves, 10 méthodes, pièges, exercices niveau grandes prépas."
PLAN = [("b1", "Espace probabilisé fini"), ("b2", "Conditionnement et indépendance"), ("b3", "Variables aléatoires"),
        ("b9", "Méthodes"), ("b5", "Exercices et série grandes prépas"), ("bp", "⚠ Pièges classiques"), ("b6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ ; $P(A|B)=\frac{P(A\cap B)}{P(B)}$ ; probabilités totales $P(A)=\sum P(A|B_i)P(B_i)$ ; Bayes $P(B_i|A)=\frac{P(A|B_i)P(B_i)}{P(A)}$ ; indépendance $P(A\cap B)=P(A)P(B)$. $E(X)=\sum xP(X=x)$ linéaire ; $V(X)=E(X^2)-E(X)^2$ ; $X\sim\mathcal B(n,p)$ : $E=np$, $V=np(1-p)$ ; Markov, Bienaymé-Tchebychev $P(|X-E(X)|\ge\varepsilon)\le\frac{V(X)}{\varepsilon^2}$.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="b1">1. Espace probabilisé fini</h2>
<div class="df"><b>Définition 1.</b> Un <b>univers</b> $\Omega$ est un ensemble fini ; les <b>événements</b> sont les parties de $\Omega$. Une <b>probabilité</b> sur $\Omega$ est une application $P:\mathcal P(\Omega)\to[0,1]$ avec $P(\Omega)=1$ et $P(A\cup B)=P(A)+P(B)$ si $A\cap B=\varnothing$. Elle est entièrement déterminée par les $p_\omega=P(\{\omega\})$ (positifs de somme $1$) : $P(A)=\sum_{\omega\in A}p_\omega$. <b>Équiprobabilité</b> : $P(A)=\frac{|A|}{|\Omega|}$.</div>
<div class="th"><b>Proposition 2.</b> (i) $P(\overline A)=1-P(A)$, $P(\varnothing)=0$. (ii) $A\subset B\Rightarrow P(A)\le P(B)$. (iii) $P(A\cup B)=P(A)+P(B)-P(A\cap B)$. (iv) Pour $A_1,\dots,A_n$ : $P\big(\bigcup A_i\big)\le\sum P(A_i)$ (<b>sous-additivité</b>) ; et formule du crible. (v) Si $(B_i)$ est un <b>système complet d'événements</b> (partition de $\Omega$), $P(A)=\sum_iP(A\cap B_i)$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $(\Omega,P)$ est un espace probabilisé fini : $P(A)=\sum_{\omega\in A}p_\omega$ avec $p_\omega\ge0$ et $\sum p_\omega=1$. En particulier $P\ge0$, $P(\Omega)=1$, et $P(A\sqcup B)=P(A)+P(B)$ pour $A,B$ disjoints.</p>
<p>(i) <b>Complémentaire.</b> $\Omega=A\sqcup\overline A$ donc $1=P(A)+P(\overline A)$. Puis $P(\varnothing)=P(\overline\Omega)=1-1=0$.</p>
<p>(ii) <b>Croissance.</b> Si $A\subset B$, $B=A\sqcup(B\setminus A)$ donc $P(B)=P(A)+P(B\setminus A)\ge P(A)$.</p>
<p>(iii) <b>Réunion.</b> $A\cup B=A\sqcup(B\setminus A)$ et $B=(B\setminus A)\sqcup(A\cap B)$ ; donc $P(A\cup B)=P(A)+P(B\setminus A)=P(A)+P(B)-P(A\cap B)$.</p>
<p>(iv) <b>Sous-additivité.</b> Récurrence sur $n$ : $n=1$ est clair. Si elle est vraie au rang $n$, (iii) donne $P\big(\bigcup_{i\le n+1}A_i\big)=P\big(\bigcup_{i\le n}A_i\big)+P(A_{n+1})-P\big(\big(\bigcup_{i\le n}A_i\big)\cap A_{n+1}\big)\le\sum_{i\le n+1}P(A_i)$ car le dernier terme est $\ge0$.</p>
<p><b>Crible.</b> Même démonstration que le théorème 4 de « Dénombrement » : $\mathbf 1_{\bigcup A_i}=\sum_{I\ne\varnothing}(-1)^{|I|-1}\mathbf 1_{\bigcap_IA_i}$, puis on multiplie par $p_\omega$ et on somme sur $\omega\in\Omega$, sachant que $\sum_\omega p_\omega\mathbf 1_C(\omega)=P(C)$.</p>
<p>(v) <b>Système complet.</b> Si $(B_i)$ est une partition de $\Omega$, $A=A\cap\Omega=\bigsqcup_i(A\cap B_i)$ (réunion disjointe), donc $P(A)=\sum_iP(A\cap B_i)$. ∎</p></details>
<div class="exm"><b>Exemple 1.</b> Deux dés équilibrés, $\Omega=\{1,\dots,6\}^2$ ($36$ issues équiprobables) : $P(\text{somme}=7)=\frac6{36}=\frac16$ ; $P(\max=4)=\frac7{36}$ (couples $(4,j)$ et $(i,4)$ avec $i,j\le4$ : $4+4-1=7$) ; $P(\text{au moins un }6)=1-\frac{25}{36}=\frac{11}{36}$.</div>

<h2 class="pc-th" id="b2">2. Conditionnement et indépendance</h2>
<div class="df"><b>Définition 3.</b> Si $P(B)>0$, la probabilité de $A$ <b>sachant</b> $B$ est $P_B(A)=P(A|B)=\frac{P(A\cap B)}{P(B)}$ ; $P_B$ est une probabilité sur $\Omega$. Deux événements $A,B$ sont <b>indépendants</b> si $P(A\cap B)=P(A)P(B)$ ; $A_1,\dots,A_n$ sont <b>mutuellement indépendants</b> si pour toute sous-famille $I$ : $P\big(\bigcap_{i\in I}A_i\big)=\prod_{i\in I}P(A_i)$.</div>
<div class="th"><b>Théorème 4.</b> (i) <b>Probabilités composées</b> : $P(A_1\cap\dots\cap A_n)=P(A_1)P(A_2|A_1)\cdots P(A_n|A_1\cap\dots\cap A_{n-1})$ (si le conditionnement a un sens). (ii) <b>Probabilités totales</b> : pour un système complet $(B_i)$ avec $P(B_i)>0$ : $P(A)=\sum_iP(A|B_i)P(B_i)$. (iii) <b>Formule de Bayes</b> : $P(B_j|A)=\frac{P(A|B_j)P(B_j)}{\sum_iP(A|B_i)P(B_i)}$ si $P(A)>0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> Si $P(B)>0$, $P(A|B)=\frac{P(A\cap B)}{P(B)}$ ; donc $P(A\cap B)=P(A|B)P(B)$.</p>
<p>(i) <b>Probabilités composées.</b> Hypothèse : $P(A_1\cap\dots\cap A_{n-1})>0$ ; comme $A_1\cap\dots\cap A_k\supset A_1\cap\dots\cap A_{n-1}$ pour $k\le n-1$, la croissance de $P$ donne $P(A_1\cap\dots\cap A_k)>0$ : tous les conditionnements écrits ont un sens. Récurrence sur $n$ : le cas $n=1$ est trivial. Soit $C=A_1\cap\dots\cap A_{n-1}$ ; $P(C\cap A_n)=P(A_n|C)P(C)$, et $P(C)=P(A_1)P(A_2|A_1)\cdots P(A_{n-1}|A_1\cap\dots\cap A_{n-2})$ par hypothèse de récurrence.</p>
<p>(ii) <b>Probabilités totales.</b> $(B_i)$ partition de $\Omega$ avec $P(B_i)>0$. Par la proposition 2 (v) puis la définition : $P(A)=\sum_iP(A\cap B_i)=\sum_iP(A|B_i)P(B_i)$.</p>
<p>(iii) <b>Bayes.</b> Pour $P(A)>0$ : $P(B_j|A)=\frac{P(B_j\cap A)}{P(A)}=\frac{P(A|B_j)P(B_j)}{P(A)}$ et on remplace $P(A)$ par son expression (ii). ∎</p></details>
<div class="th"><b>Proposition 5.</b> Si $A,B$ sont indépendants, alors $A$ et $\overline B$, $\overline A$ et $B$, $\overline A$ et $\overline B$ le sont aussi. Si $P(B)>0$ : $A,B$ indépendants $\iff P(A|B)=P(A)$. L'indépendance <b>deux à deux</b> n'entraîne pas l'indépendance mutuelle.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $A,B$ sont indépendants si $P(A\cap B)=P(A)P(B)$.</p>
<p>(1) <b>Complémentaire.</b> $A=(A\cap B)\sqcup(A\cap\overline B)$ donc $P(A\cap\overline B)=P(A)-P(A\cap B)=P(A)-P(A)P(B)=P(A)\big(1-P(B)\big)=P(A)P(\overline B)$ : $A$ et $\overline B$ sont indépendants. La relation étant symétrique en $A,B$, appliquer ce résultat à $(B,A)$ donne $B$ et $\overline A$ indépendants ; puis à $(\overline A,B)$ donne $\overline A$ et $\overline B$.</p>
<p>(2) <b>Conditionnement.</b> Si $P(B)>0$, $P(A|B)=P(A)\iff\frac{P(A\cap B)}{P(B)}=P(A)\iff P(A\cap B)=P(A)P(B)$.</p>
<p>(3) <b>Contre-exemple.</b> Deux pièces équilibrées : $\Omega=\{P,F\}^2$ muni de la probabilité uniforme ($\frac14$ par issue). $A=\{PP,PF\}$, $B=\{PP,FP\}$, $C=\{PP,FF\}$ ont chacun probabilité $\frac12$. $A\cap B=A\cap C=B\cap C=\{PP\}$, de probabilité $\frac14=\frac12\cdot\frac12$ : indépendants deux à deux. Mais $A\cap B\cap C=\{PP\}$ a probabilité $\frac14\ne\frac18=P(A)P(B)P(C)$ : pas mutuellement indépendants. ∎</p></details>
<div class="exm"><b>Exemple 2 (Bayes).</b> Une maladie touche $1\,\%$ de la population ; un test est positif avec probabilité $0{,}95$ chez un malade et $0{,}10$ chez un non-malade. Alors $P(+)=0{,}95\cdot0{,}01+0{,}10\cdot0{,}99=0{,}1085$ et $P(M|+)=\frac{0{,}0095}{0{,}1085}=\frac{19}{217}\approx0{,}0876$ : un test positif ne donne que $8{,}8\,\%$ de chances d'être malade. <em>Contrôle :</em> $P(\overline M|+)=\frac{0{,}099}{0{,}1085}=\frac{198}{217}$ et $\frac{19+198}{217}=1$ ✓. Urnes : $U_1$ ($3$ rouges, $2$ bleues), $U_2$ ($1$ rouge, $4$ bleues), choisie au hasard : $P(R)=\frac12\cdot\frac35+\frac12\cdot\frac15=\frac25$ et $P(U_1|R)=\frac{3/10}{2/5}=\frac34$.</div>

<h2 class="pc-th" id="b3">3. Variables aléatoires</h2>
<div class="df"><b>Définition 6.</b> Une <b>variable aléatoire</b> (réelle) est une application $X:\Omega\to\mathbb R$ ; sa <b>loi</b> est la donnée de $P(X=x)$ pour $x\in X(\Omega)$ (somme $1$). <b>Espérance</b> : $E(X)=\sum_{x\in X(\Omega)}xP(X=x)=\sum_\omega X(\omega)p_\omega$ ; <b>variance</b> : $V(X)=E\big((X-E(X))^2\big)$ ; écart-type $\sigma(X)=\sqrt{V(X)}$. Deux variables $X,Y$ sont <b>indépendantes</b> si $P(X=x,Y=y)=P(X=x)P(Y=y)$ pour tout $(x,y)$.</div>
<div class="th"><b>Théorème 7.</b> (i) $E$ est <b>linéaire</b> et croissante. (ii) <b>Transfert</b> : $E(g(X))=\sum_xg(x)P(X=x)$. (iii) <b>Koenig-Huygens</b> : $V(X)=E(X^2)-E(X)^2$ ; $V(aX+b)=a^2V(X)$. (iv) Si $X,Y$ sont indépendantes : $E(XY)=E(X)E(Y)$ et $V(X+Y)=V(X)+V(Y)$ (pour $n$ variables deux à deux indépendantes, la variance de la somme est la somme des variances).</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $\Omega$ fini, $X,Y$ variables à valeurs réelles, $E(X)=\sum_\omega X(\omega)p_\omega$, $V(X)=E\big((X-E(X))^2\big)$. $X,Y$ sont indépendantes si $P(X=x,Y=y)=P(X=x)P(Y=y)$ pour tous $x,y$.</p>
<p>(i) <b>Linéarité, croissance.</b> $E(\lambda X+Y)=\sum_\omega(\lambda X+Y)(\omega)p_\omega=\lambda E(X)+E(Y)$. Si $X\le Y$ : $X(\omega)p_\omega\le Y(\omega)p_\omega$ pour chaque $\omega$ (car $p_\omega\ge0$), donc $E(X)\le E(Y)$.</p>
<p>(ii) <b>Transfert.</b> On regroupe les $\omega$ selon $X(\omega)=x$ : $E(g(X))=\sum_{x}\sum_{\omega:X(\omega)=x}g(x)p_\omega=\sum_xg(x)P(X=x)$. Même regroupement selon le couple $(X,Y)$ pour $E(h(X,Y))=\sum_{x,y}h(x,y)P(X=x,Y=y)$.</p>
<p>(iii) <b>Koenig-Huygens.</b> Posons $\mu=E(X)$. Par linéarité, $E\big((X-\mu)^2\big)=E(X^2)-2\mu E(X)+\mu^2=E(X^2)-\mu^2$. Puis $E(aX+b)=a\mu+b$, donc $(aX+b)-E(aX+b)=a(X-\mu)$ et $V(aX+b)=E\big(a^2(X-\mu)^2\big)=a^2V(X)$.</p>
<p>(iv) <b>Indépendance.</b> D'après (ii), $E(XY)=\sum_{x,y}xy\,P(X=x)P(Y=y)=\Big(\sum_xxP(X=x)\Big)\Big(\sum_yyP(Y=y)\Big)=E(X)E(Y)$. Par Koenig-Huygens, $V(X+Y)=E(X^2)+2E(XY)+E(Y^2)-\big(E(X)+E(Y)\big)^2=V(X)+V(Y)+2\big(E(XY)-E(X)E(Y)\big)=V(X)+V(Y)$. Pour $X_1,\dots,X_n$ deux à deux indépendantes, le même développement de $V\big(\sum X_i\big)$ fait apparaître la somme des $V(X_i)$ et des termes croisés $2\big(E(X_iX_j)-E(X_i)E(X_j)\big)$ ($i<j$), tous nuls. ∎</p></details>
<div class="df"><b>Lois usuelles.</b> $\mathcal U(\{1,\dots,n\})$ : $P(X=k)=\frac1n$, $E=\frac{n+1}2$, $V=\frac{n^2-1}{12}$. <b>Bernoulli</b> $\mathcal B(p)$ : $P(X=1)=p$, $P(X=0)=1-p$, $E=p$, $V=p(1-p)$. <b>Binomiale</b> $\mathcal B(n,p)$ : $P(X=k)=\binom nkp^k(1-p)^{n-k}$, nombre de succès de $n$ épreuves de Bernoulli indépendantes de paramètre $p$ ; $E=np$, $V=np(1-p)$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> On note $q=1-p$.</p>
<p>(1) <b>Uniforme sur $\{1,\dots,n\}$.</b> $E=\frac1n\sum_{k=1}^nk=\frac{n+1}2$ ; $E(X^2)=\frac1n\sum k^2=\frac{(n+1)(2n+1)}6$ ; $V=\frac{(n+1)(2n+1)}6-\frac{(n+1)^2}4=\frac{(n+1)(4n+2-3n-3)}{12}=\frac{n^2-1}{12}$.</p>
<p>(2) <b>Bernoulli.</b> $E=1\cdot p+0\cdot q=p$ ; $X^2=X$ donc $E(X^2)=p$ et $V=p-p^2=p(1-p)$.</p>
<p>(3) <b>Loi binomiale.</b> $X$ compte les succès dans $n$ épreuves indépendantes de probabilité de succès $p$. Une suite donnée de résultats ayant exactement $k$ succès a, par indépendance, la probabilité $p^kq^{n-k}$ ; il y a $\binom nk$ telles suites : $P(X=k)=\binom nkp^kq^{n-k}$.</p>
<p>(4) <b>Espérance et variance.</b> Soit $X_i$ l'indicatrice du succès à l'épreuve $i$ ; les $X_i$ sont indépendantes de loi $\mathcal B(p)$ et $X=X_1+\dots+X_n$. Par linéarité, $E(X)=np$ ; par le théorème 7 (iv), $V(X)=\sum V(X_i)=np(1-p)$.</p>
<p>(5) <b>Contrôle direct de $E(X)$.</b> Avec $k\binom nk=n\binom{n-1}{k-1}$ ($k\ge1$) : $E(X)=\sum_{k=1}^nn\binom{n-1}{k-1}p^kq^{n-k}=np\sum_{j=0}^{n-1}\binom{n-1}jp^jq^{n-1-j}=np(p+q)^{n-1}=np$, d'après le binôme. ∎</p></details>
<div class="th"><b>Théorème 8 (inégalités).</b> Pour $X\ge0$ et $a>0$ : <b>Markov</b> $P(X\ge a)\le\frac{E(X)}a$. Pour $X$ quelconque et $\varepsilon>0$ : <b>Bienaymé-Tchebychev</b> $P\big(|X-E(X)|\ge\varepsilon\big)\le\frac{V(X)}{\varepsilon^2}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $\Omega$ fini ; $E$ est linéaire et croissante (th. 7 (i)).</p>
<p>(1) <b>Markov.</b> Soient $X\ge0$ et $a>0$. On a, en tout $\omega$, $X(\omega)\ge a\mathbf 1_{X\ge a}(\omega)$ : si $X(\omega)\ge a$, le second membre vaut $a\le X(\omega)$ ; sinon il vaut $0\le X(\omega)$ car $X\ge0$. Par croissance et linéarité de $E$ : $E(X)\ge aE(\mathbf 1_{X\ge a})=aP(X\ge a)$, d'où $P(X\ge a)\le\frac{E(X)}a$.</p>
<p>(2) <b>Bienaymé-Tchebychev.</b> Soit $\varepsilon>0$ et $Y=(X-E(X))^2\ge0$. Comme $t\mapsto t^2$ est strictement croissante sur $\mathbb R_+$, $|X-E(X)|\ge\varepsilon\iff Y\ge\varepsilon^2$. Markov avec $a=\varepsilon^2>0$ donne $P\big(|X-E(X)|\ge\varepsilon\big)=P(Y\ge\varepsilon^2)\le\frac{E(Y)}{\varepsilon^2}=\frac{V(X)}{\varepsilon^2}$. ∎</p></details>
<div class="exm"><b>Exemple 3.</b> $X$ = résultat d'un dé : $E=\frac72$, $E(X^2)=\frac{91}6$, $V=\frac{91}6-\frac{49}4=\frac{35}{12}$. $X\sim\mathcal B(10,0{,}3)$ : $P(X=3)=\binom{10}30{,}3^30{,}7^7\approx0{,}2668$, $E=3$, $V=2{,}1$. Pièce équilibrée lancée $n=1000$ fois, $S$ = nombre de piles : $E=500$, $V=250$ et Tchebychev donne $P(|S-500|\ge50)\le\frac{250}{2500}=0{,}1$ (la vraie valeur est $\approx0{,}0016$, plus petite ; la borne est valide mais grossière).</div>

<h2 class="pc-th" id="b9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Modéliser : univers, probabilité, équiprobabilité.</b><ol><li>Décrire l'expérience et choisir un univers $\Omega$ dont les issues sont <b>équiprobables</b> si possible (tirages numérotés, dés discernables).</li><li>Traduire l'événement par un ensemble d'issues ; calculer $\frac{|A|}{|\Omega|}$ par dénombrement.</li><li>Si l'équiprobabilité est fausse (sommes de dés), revenir à l'univers fin (couples).</li></ol><em>Exemple chiffré.</em> Deux dés : $P(\text{somme}=7)=\frac6{36}=\frac16$ ; $P(\text{somme}\ge10)=\frac{3+2+1}{36}=\frac16$ ; avec l'univers « somme $\in\{2,\dots,12\}$ » (non équiprobable) on se trompe.<br><em>À éviter.</em> Considérer les sommes comme équiprobables.</div>
<div class="meth"><b>Méthode 2 — Arbre pondéré et probabilités composées.</b><ol><li>Dessiner l'arbre : chaque branche porte une probabilité <b>conditionnelle</b>.</li><li>La probabilité d'un chemin est le <b>produit</b> des probabilités des branches.</li><li>La probabilité d'un événement est la <b>somme</b> des chemins qui le réalisent.</li></ol><em>Exemple chiffré.</em> On tire sans remise deux boules d'une urne ($3$ rouges, $2$ bleues) : $P(RR)=\frac35\cdot\frac24=\frac3{10}$, $P(BB)=\frac25\cdot\frac14=\frac1{10}$, $P(\text{couleurs différentes})=1-\frac3{10}-\frac1{10}=\frac35$. Contrôle par dénombrement : $\frac{3\cdot2\cdot2}{5\cdot4}=\frac35$ ✓.<br><em>À éviter.</em> Oublier de conditionner (remise ou non).</div>
<div class="meth"><b>Méthode 3 — Formule des probabilités totales.</b><ol><li>Choisir un système complet $(B_i)$ « naturel » (ce qui se passe au premier tirage, quelle urne, quelle machine).</li><li>Écrire $P(A)=\sum P(A|B_i)P(B_i)$.</li><li>Vérifier que $\sum P(B_i)=1$ et que les $B_i$ sont disjoints.</li></ol><em>Exemple chiffré.</em> Deux urnes $U_1$ ($3$ R, $2$ B) et $U_2$ ($1$ R, $4$ B), choisie au hasard : $P(R)=\frac12\cdot\frac35+\frac12\cdot\frac15=\frac25$.<br><em>À éviter.</em> Prendre des $B_i$ qui ne recouvrent pas $\Omega$.</div>
<div class="meth"><b>Méthode 4 — Formule de Bayes (probabilité d'une cause).</b><ol><li>Identifier la « cause » (système complet $(B_i)$) et l'« effet » observé $A$.</li><li>Calculer $P(A\cap B_j)=P(A|B_j)P(B_j)$ et $P(A)=\sum_i\dots$ (probabilités totales).</li><li>Diviser : $P(B_j|A)$. Contrôler que $\sum_jP(B_j|A)=1$.</li></ol><em>Exemple chiffré.</em> Test médical (Exemple 2) : $P(M|+)=\frac{0{,}0095}{0{,}1085}=\frac{19}{217}\approx8{,}8\,\%$. Avec la prévalence $10\,\%$ : $\frac{0{,}095}{0{,}095+0{,}09}=\frac{19}{37}\approx51\,\%$.<br><em>À éviter.</em> Confondre $P(A|B)$ et $P(B|A)$ (« biais du procureur »).</div>
<div class="meth"><b>Méthode 5 — Montrer ou réfuter une indépendance.</b><ol><li>Calculer $P(A)$, $P(B)$ et $P(A\cap B)$.</li><li>Comparer $P(A\cap B)$ et $P(A)P(B)$ ; pour plusieurs événements, tester <b>toutes</b> les sous-familles.</li><li>Dans une épreuve répétée, l'indépendance vient du modèle ; la conclusion n'est <i>pas</i> automatique entre événements « liés » par une somme ou un maximum.</li></ol><em>Exemple chiffré.</em> Deux dés, $A$ : « premier dé pair », $B$ : « somme paire » : $P(A)=\frac12$, $P(B)=\frac12$, $P(A\cap B)=\frac9{36}=\frac14$ : indépendants. $C$ : « somme $=7$ » et $A$ : $P(C)=\frac16$, $P(A\cap C)=\frac3{36}=\frac1{12}=\frac12\cdot\frac16$ : indépendants aussi (alors que $A\cap C\ne\varnothing$).<br><em>À éviter.</em> Confondre « incompatibles » ($A\cap B=\varnothing$) et « indépendants ».</div>
<div class="meth"><b>Méthode 6 — Déterminer la loi d'une variable.</b><ol><li>Déterminer les valeurs possibles $X(\Omega)$.</li><li>Pour chaque valeur $x$ calculer $P(X=x)$ (dénombrement, arbre).</li><li>Vérifier $\sum P(X=x)=1$ ; calculer $E$ et $V$ par la définition ou par les lois usuelles.</li></ol><em>Exemple chiffré.</em> $X=\max$ de deux dés : $P(X=k)=\frac{2k-1}{36}$ ($k=1,\dots,6$) ; somme $=\frac{1+3+5+7+9+11}{36}=1$ ; $E(X)=\frac{1+6+15+28+45+66}{36}=\frac{161}{36}\approx4{,}47$.<br><em>À éviter.</em> Oublier une valeur de $X(\Omega)$ de probabilité faible.</div>
<div class="meth"><b>Méthode 7 — Espérance par linéarité et indicatrices.</b><ol><li>Écrire $X=\sum_i\mathbf 1_{A_i}$ (compteur d'événements).</li><li>$E(X)=\sum_iP(A_i)$ : <b>aucune indépendance requise</b>.</li><li>Pour la variance : $E(X^2)=\sum_iP(A_i)+\sum_{i\ne j}P(A_i\cap A_j)$.</li></ol><em>Exemple chiffré.</em> Nombre de points fixes d'une permutation aléatoire de $\{1,\dots,n\}$ : $X=\sum_i\mathbf 1_{\sigma(i)=i}$ et $P(\sigma(i)=i)=\frac1n$, donc $E(X)=1$ pour tout $n$. Contrôle $n=4$ : la moyenne des points fixes sur les $24$ permutations est $\frac{24}{24}=1$ ✓.<br><em>À éviter.</em> Utiliser $E(XY)=E(X)E(Y)$ sans indépendance.</div>
<div class="meth"><b>Méthode 8 — Calculer une variance.</b><ol><li>Calculer $E(X)$ et $E(X^2)$ (formule de transfert).</li><li>$V(X)=E(X^2)-E(X)^2$.</li><li>Pour une somme de variables indépendantes : additionner les variances ; sinon passer par $E(X^2)$.</li></ol><em>Exemple chiffré.</em> Dé : $E=\frac72$, $E(X^2)=\frac{1+4+9+16+25+36}6=\frac{91}6$, $V=\frac{91}6-\frac{49}4=\frac{35}{12}$ ; formule uniforme $\frac{n^2-1}{12}=\frac{35}{12}$ ✓. Somme de $2$ dés : $V=\frac{35}6$.<br><em>À éviter.</em> $V(X+Y)=V(X)+V(Y)$ sans indépendance ; $V(2X)=2V(X)$ (c'est $4V(X)$).</div>
<div class="meth"><b>Méthode 9 — Reconnaître une loi binomiale.</b><ol><li>Vérifier : $n$ épreuves <b>identiques</b> et <b>indépendantes</b>, deux issues, même $p$ de succès.</li><li>$X$ = nombre de succès $\sim\mathcal B(n,p)$ ; utiliser $E=np$, $V=np(1-p)$ et $P(X=k)=\binom nkp^kq^{n-k}$.</li><li>« Au moins un succès » : $1-(1-p)^n$.</li></ol><em>Exemple chiffré.</em> On lance $4$ fois un dé : $P(\text{au moins un }6)=1-\big(\frac56\big)^4=\frac{671}{1296}\approx0{,}5177$ ; $P(\text{exactement deux }6)=\binom42\big(\frac16\big)^2\big(\frac56\big)^2=\frac{150}{1296}\approx0{,}1157$.<br><em>À éviter.</em> Appliquer la binomiale à un tirage <b>sans remise</b> (loi hypergéométrique, hors programme).</div>
<div class="meth"><b>Méthode 10 — Majorer une probabilité avec Markov / Tchebychev.</b><ol><li>Calculer $E(X)$ et $V(X)$.</li><li>Écrire l'événement sous la forme $\{|X-E(X)|\ge\varepsilon\}$ (ou $\{X\ge a\}$ pour $X\ge0$).</li><li>Appliquer l'inégalité ; une borne sert à prouver une convergence, pas à approximer.</li></ol><em>Exemple chiffré.</em> $S\sim\mathcal B(1000,\frac12)$ : $P(|S-500|\ge50)\le\frac{250}{50^2}=0{,}1$ ; la fréquence $\frac Sn$ vérifie $P\big(|\frac Sn-\frac12|\ge\varepsilon\big)\le\frac1{4n\varepsilon^2}\to0$ (loi faible des grands nombres). Markov : $P(X\ge6)\le\frac{3{,}5}6\approx0{,}58$ pour un dé (vrai : $\frac16$).<br><em>À éviter.</em> Appliquer Markov à une variable qui peut être négative.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>une probabilité simple, issues équiprobables</td><td>dénombrement $\frac{|A|}{|\Omega|}$ (Méthode 1)</td></tr>
<tr><td>des étapes successives</td><td>arbre, probabilités composées (Méthode 2)</td></tr>
<tr><td>une probabilité « à travers des cas »</td><td>probabilités totales (Méthode 3)</td></tr>
<tr><td>« sachant que », une cause</td><td>Bayes (Méthode 4)</td></tr>
<tr><td>« les événements sont-ils indépendants ? »</td><td>comparer $P(A\cap B)$ à $P(A)P(B)$ (Méthode 5)</td></tr>
<tr><td>la loi, $E$, $V$ d'une variable</td><td>valeurs, probabilités, Koenig-Huygens (Méthodes 6, 8)</td></tr>
<tr><td>compter un nombre d'événements réalisés</td><td>indicatrices et linéarité (Méthode 7)</td></tr>
<tr><td>$n$ essais identiques indépendants</td><td>binomiale (Méthode 9)</td></tr>
<tr><td>majorer un écart à la moyenne</td><td>Markov, Tchebychev (Méthode 10)</td></tr>
</tbody></table>

<h2 class="pc-th" id="b5">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Loi du maximum de deux dés</h3><p>Donner la loi, l'espérance et la variance de $M=\max(D_1,D_2)$.</p>
<details><summary>Solution</summary><div>$P(M\le k)=\frac{k^2}{36}$ donc $P(M=k)=\frac{k^2-(k-1)^2}{36}=\frac{2k-1}{36}$. $E(M)=\frac{161}{36}$ ; $E(M^2)=\frac{\sum k^2(2k-1)}{36}=\frac{2\cdot441-91}{36}=\frac{791}{36}$ et $V(M)=\frac{791}{36}-\big(\frac{161}{36}\big)^2=\frac{28476-25921}{1296}=\frac{2555}{1296}\approx1{,}97$. Contrôle par énumération des $36$ couples ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Bayes avec des urnes</h3><p>On choisit une urne au hasard ($U_1$ : $3$ R $2$ B ; $U_2$ : $1$ R $4$ B), on tire une boule : elle est rouge. Quelle est la probabilité qu'elle provienne de $U_1$ ?</p>
<details><summary>Solution</summary><div>$P(R)=\frac25$ (probabilités totales) et $P(U_1|R)=\frac{P(R|U_1)P(U_1)}{P(R)}=\frac{\frac35\cdot\frac12}{\frac25}=\frac34$. Contrôle : $P(U_2|R)=\frac{\frac15\cdot\frac12}{\frac25}=\frac14$ et $\frac34+\frac14=1$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>3</span>Monty Hall ★★</h3><p>Un candidat choisit une porte parmi $3$ (une voiture, deux chèvres) ; l'animateur, qui sait où est la voiture, ouvre une autre porte cachant une chèvre et propose de changer. Quelle stratégie est la meilleure ?</p>
<details><summary>Solution</summary><div>Si le candidat <b>ne change pas</b>, il gagne ssi son choix initial était la voiture : $\frac13$. S'il <b>change</b> : il gagne ssi son choix initial était une chèvre (alors l'animateur est forcé d'ouvrir l'autre chèvre, et la porte restante cache la voiture) : $\frac23$. Contrôle : énumération des $9$ couples (voiture, choix) : changer gagne dans $6$ cas ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>4</span>Collectionneur de coupons</h3><p>Un paquet contient $n$ vignettes différentes ; on en tire une au hasard (avec remise) à chaque fois. Soit $T$ le nombre de tirages pour les obtenir toutes. Montrer que $E(T)=n\sum_{k=1}^n\frac1k$.</p>
<details><summary>Solution</summary><div>$T=T_1+\dots+T_n$ où $T_k$ est le nombre de tirages nécessaires pour passer de $k-1$ à $k$ vignettes distinctes. Quand on a $k-1$ vignettes, un tirage donne une nouvelle vignette avec probabilité $p_k=\frac{n-k+1}n$ ; $T_k$ suit une loi géométrique de paramètre $p_k$ (indépendante des autres), d'espérance $\frac1{p_k}=\frac n{n-k+1}$. Donc $E(T)=\sum_{k=1}^n\frac n{n-k+1}=n\sum_{j=1}^n\frac1j$. Contrôle : $n=6$ : $6\cdot\frac{49}{20}=14{,}7$ ✓ ; $n=2$ : $2\cdot\frac32=3$ (tirages) ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Variance du nombre de points fixes</h3><p>Soit $X$ le nombre de points fixes d'une permutation uniforme de $\{1,\dots,n\}$ ($n\ge2$). Montrer que $E(X)=V(X)=1$.</p>
<details><summary>Solution</summary><div>$X=\sum_i\mathbf 1_{A_i}$, $A_i=\{\sigma(i)=i\}$ : $P(A_i)=\frac1n$, $P(A_i\cap A_j)=\frac{(n-2)!}{n!}=\frac1{n(n-1)}$ pour $i\ne j$. $E(X)=1$ ; $E(X^2)=\sum_iP(A_i)+\sum_{i\ne j}P(A_i\cap A_j)=1+n(n-1)\cdot\frac1{n(n-1)}=2$ ; $V=2-1=1$ ✓. Contrôle : énumération des $24$ permutations pour $n=4$ : $E(X)=1$ et $E(X^2)=2$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>6</span>Somme de deux binomiales</h3><p>Soient $X\sim\mathcal B(m,p)$ et $Y\sim\mathcal B(n,p)$ indépendantes. Montrer que $X+Y\sim\mathcal B(m+n,p)$.</p>
<details><summary>Solution</summary><div>$P(X+Y=k)=\sum_{i}P(X=i)P(Y=k-i)=\sum_i\binom mi\binom n{k-i}p^kq^{m+n-k}=\binom{m+n}kp^kq^{m+n-k}$ par Vandermonde (chapitre « Dénombrement »). Contrôle : $m=3$, $n=4$, $p=0{,}3$ : $P(X+Y=2)=0{,}3177$ des deux côtés ✓.</div></details></div>
<div class="pc-ex"><h3><span>7</span>Problème des chapeaux</h3><p>$n$ personnes déposent leur chapeau et en reprennent un au hasard. Quelle est la probabilité que personne ne retrouve le sien ? Limite ?</p>
<details><summary>Solution</summary><div>C'est $\frac{D_n}{n!}=\sum_{k=0}^n\frac{(-1)^k}{k!}$ (dérangements, crible), qui tend vers $e^{-1}\approx0{,}3679$. Contrôle : $n=4$ : $\frac9{24}=\frac38=0{,}375$ ; $n=5$ : $\frac{44}{120}=0{,}3667$ ✓.</div></details></div>

<h2 class="pc-th" id="bp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>Somme de deux dés : $11$ résultats équiprobables</td><td>Univers équiprobable = les $36$ couples ; $P(7)=\frac16$, $P(2)=\frac1{36}$.</td></tr>
<tr><td>$P(A|B)=P(B|A)$</td><td>$P(A|B)P(B)=P(B|A)P(A)$ ; avec Bayes $P(M|+)\ne P(+|M)$ (Exemple 2).</td></tr>
<tr><td>Incompatibles $\Rightarrow$ indépendants</td><td>Si $A\cap B=\varnothing$ et $P(A),P(B)>0$, $P(A\cap B)=0\ne P(A)P(B)$ : ils sont <b>dépendants</b>.</td></tr>
<tr><td>$P(A\cup B)=P(A)+P(B)$</td><td>Seulement si $A\cap B=\varnothing$ ; sinon retrancher $P(A\cap B)$.</td></tr>
<tr><td>Indépendants deux à deux $\Rightarrow$ mutuellement indépendants</td><td>Faux (deux pièces, $A,B,C$ de la Proposition 5).</td></tr>
<tr><td>$E(XY)=E(X)E(Y)$ toujours</td><td>Seulement si $X,Y$ sont indépendantes (ou non corrélées).</td></tr>
<tr><td>$V(X+Y)=V(X)+V(Y)$, $V(2X)=2V(X)$</td><td>Indépendance requise pour la somme ; $V(aX)=a^2V(X)$.</td></tr>
<tr><td>$E(X^2)=E(X)^2$</td><td>$E(X^2)=V(X)+E(X)^2\ge E(X)^2$ (Koenig-Huygens).</td></tr>
<tr><td>Binomiale pour un tirage sans remise</td><td>Les tirages ne sont pas indépendants : modèle hypergéométrique ; la binomiale suppose remise.</td></tr>
<tr><td>Tchebychev donne la valeur exacte</td><td>Il ne donne qu'une <em>majoration</em> souvent large.</td></tr>
</tbody></table>

<h2 class="pc-th" id="b6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Propriétés élémentaires d'une probabilité ; formules composées, totales, Bayes.</li>
<li>Indépendance de $A,\overline B$ ; contre-exemple « deux à deux mais pas mutuellement ».</li>
<li>Linéarité de l'espérance, transfert, Koenig-Huygens ; variance d'une somme indépendante.</li>
<li>Espérance et variance de la loi binomiale (par somme de Bernoulli).</li>
<li>Markov puis Bienaymé-Tchebychev ; application à la fréquence.</li>
<li>Indicatrices : nombre de points fixes, coupons ; dérangements et chapeaux.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""


def verifier():
    # Exemple 1
    D = list(itertools.product(range(1, 7), repeat=2)); P = lambda f: Fr(sum(1 for w in D if f(w)), 36)
    assert P(lambda w: w[0] + w[1] == 7) == Fr(1, 6) and P(lambda w: max(w) == 4) == Fr(7, 36) and P(lambda w: 6 in w) == Fr(11, 36) == 1 - Fr(25, 36)
    assert P(lambda w: w[0] + w[1] >= 10) == Fr(1, 6) and P(lambda w: sum(w) == 2) == Fr(1, 36)
    # Exemple 2
    pM, se, fp = Fr(1, 100), Fr(95, 100), Fr(10, 100)
    pp = se*pM + fp*(1 - pM); assert pp == Fr(1085, 10000) == Fr(217, 2000) and se*pM/pp == Fr(19, 217) and abs(float(Fr(19, 217)) - 0.0876) < 1e-4
    assert fp*(1 - pM)/pp == Fr(198, 217) and Fr(19, 217) + Fr(198, 217) == 1
    pR = Fr(1, 2)*Fr(3, 5) + Fr(1, 2)*Fr(1, 5); assert pR == Fr(2, 5) and Fr(1, 2)*Fr(3, 5)/pR == Fr(3, 4) and Fr(1, 2)*Fr(1, 5)/pR == Fr(1, 4)
    # Prop 5 : deux pièces
    W = list(itertools.product((0, 1), repeat=2)); Pc = lambda f: Fr(sum(1 for w in W if f(w)), 4)
    A = lambda w: w[0] == 1; B = lambda w: w[1] == 1; Cc = lambda w: w[0] == w[1]
    for f, g in ((A, B), (A, Cc), (B, Cc)): assert Pc(lambda w: f(w) and g(w)) == Pc(f)*Pc(g) == Fr(1, 4)
    assert Pc(lambda w: A(w) and B(w) and Cc(w)) == Fr(1, 4) != Fr(1, 8)
    # Exemple 3
    E = Fr(sum(range(1, 7)), 6); E2 = Fr(sum(k*k for k in range(1, 7)), 6)
    assert E == Fr(7, 2) and E2 == Fr(91, 6) and E2 - E**2 == Fr(35, 12) == Fr(36 - 1, 12)
    pb = lambda n, p, k: comb(n, k)*p**k*(1 - p)**(n - k)
    assert abs(pb(10, 0.3, 3) - 0.2668) < 1e-4 and abs(sum(k*pb(10, 0.3, k) for k in range(11)) - 3) < 1e-12 and abs(sum(k*k*pb(10, 0.3, k) for k in range(11)) - 9 - 2.1) < 1e-9
    tail = sum(pb(1000, 0.5, k) for k in range(1001) if abs(k - 500) >= 50); assert tail < 0.1 and abs(tail - 0.0016) < 5e-4
    # Méthode 2
    assert Fr(3, 5)*Fr(2, 4) == Fr(3, 10) and Fr(2, 5)*Fr(1, 4) == Fr(1, 10) and 1 - Fr(3, 10) - Fr(1, 10) == Fr(3, 5) == Fr(3*2*2, 5*4)
    # Méthode 4
    assert Fr(95, 1000)/(Fr(95, 1000) + Fr(9, 100)) == Fr(19, 37) and abs(19/37 - 0.51) < 0.01
    # Méthode 5
    assert P(lambda w: w[0] % 2 == 0) == Fr(1, 2) and P(lambda w: (w[0] + w[1]) % 2 == 0) == Fr(1, 2) and P(lambda w: w[0] % 2 == 0 and (w[0] + w[1]) % 2 == 0) == Fr(1, 4)
    assert P(lambda w: sum(w) == 7 and w[0] % 2 == 0) == Fr(1, 12) == Fr(1, 2)*Fr(1, 6)
    # Méthode 6 : max
    pm = [Fr(2*k - 1, 36) for k in range(1, 7)]; assert sum(pm) == 1 and all(pm[k - 1] == P(lambda w, k=k: max(w) == k) for k in range(1, 7))
    Em = sum(k*pm[k - 1] for k in range(1, 7)); assert Em == Fr(161, 36) and abs(float(Em) - 4.47) < 0.01
    # Exercice 1
    E2m = sum(k*k*pm[k - 1] for k in range(1, 7)); assert E2m == Fr(791, 36) == Fr(2*441 - 91, 36) and E2m - Em**2 == Fr(2555, 1296) and abs(2555/1296 - 1.97) < 0.01
    # Méthode 7 / Exercice 5
    for n in range(2, 8):
        perms = list(itertools.permutations(range(n))); X = [sum(1 for i in range(n) if s[i] == i) for s in perms]
        assert Fr(sum(X), len(X)) == 1 and Fr(sum(x*x for x in X), len(X)) == 2
    # Méthode 8
    assert Fr(sum(k*k for k in range(1, 7)), 6) == Fr(91, 6) and 2*Fr(35, 12) == Fr(35, 6)
    S = [a + b for a, b in D]; ES = Fr(sum(S), 36); assert sum(Fr((s - ES)**2, 36) for s in S) == Fr(35, 6)
    # Méthode 9
    assert 1 - Fr(5, 6)**4 == Fr(671, 1296) and abs(671/1296 - 0.5177) < 1e-4 and comb(4, 2)*Fr(1, 6)**2*Fr(5, 6)**2 == Fr(150, 1296) and abs(150/1296 - 0.1157) < 1e-4
    # Méthode 10
    assert Fr(250, 50**2) == Fr(1, 10) and abs(3.5/6 - 0.58) < 0.01 and Fr(1, 6) < Fr(7, 12)
    # Exercice 3 : Monty Hall
    gain_ch = sum(1 for v in range(3) for c in range(3) if c != v); assert gain_ch == 6 and sum(1 for v in range(3) for c in range(3) if c == v) == 3
    # Exercice 4 : coupons
    H = lambda n: sum(Fr(1, k) for k in range(1, n + 1))
    assert 6*H(6) == Fr(147, 10) and H(6) == Fr(49, 20) and 2*H(2) == 3
    def coupon_E(n):   # exact via chaîne de Markov : E_k = 1 + (k/n) E_k + ((n-k)/n) E_{k+1}
        e = Fr(0)
        for k in range(n - 1, -1, -1): e = (1 + Fr(n - k, n)*e) / (Fr(n - k, n))
        return e
    assert all(coupon_E(n) == n*H(n) for n in range(1, 10))
    # Exercice 6 : somme de binomiales
    m, n, p = 3, 4, 0.3
    for k in range(m + n + 1): assert abs(sum(pb(m, p, i)*pb(n, p, k - i) for i in range(max(0, k - n), min(m, k) + 1)) - pb(m + n, p, k)) < 1e-12
    assert abs(pb(7, 0.3, 2) - 0.3177) < 1e-4
    # Exercice 7 : chapeaux
    def Dn(n): return sum((-1)**k*comb(n, k)*factorial(n - k) for k in range(n + 1))
    assert Fr(Dn(4), 24) == Fr(3, 8) and abs(Dn(5)/120 - 0.3667) < 1e-4 and abs(1/math.e - 0.3679) < 1e-4
    # pièges
    assert P(lambda w: sum(w) == 2) != Fr(1, 11) and Fr(0) != Fr(1, 4)*Fr(1, 4)
