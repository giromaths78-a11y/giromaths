# Cours CPGE « Calculs algébriques, récurrence, inégalités » (MPSI / PCSI), KaTeX, verifier() numérique.
import math, itertools
from math import comb, factorial
from fractions import Fraction

ID, TITRE, AN = "alg", "Calculs algébriques et inégalités", 1
RESUME = "Sommes et produits, télescopage, binôme, récurrence, inégalités classiques (Bernoulli, Cauchy-Schwarz, arithmético-géométrique). Preuves, pièges, exercices niveau grandes prépas."
PLAN = [("a1", "Sommes et produits"), ("a2", "Coefficients binomiaux"), ("a3", "Récurrence"), ("a4", "Inégalités"),
        ("a9", "Méthodes"), ("a5", "Exercices et série grandes prépas"), ("ap", "⚠ Pièges classiques"), ("a7", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $\sum_{k=1}^nk=\frac{n(n+1)}2$, $\sum k^2=\frac{n(n+1)(2n+1)}6$, $\sum_{k=0}^nq^k=\frac{1-q^{n+1}}{1-q}$ ; $(a+b)^n=\sum_k\binom nka^kb^{n-k}$ ; télescopage : $\sum_{k=m}^n(u_{k+1}-u_k)=u_{n+1}-u_m$ ; $(\sum a_kb_k)^2\le\sum a_k^2\sum b_k^2$ ; moyenne arithmétique $\ge$ géométrique.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="a1">1. Sommes et produits</h2>
<p>Pour $m\le n$, $\sum_{k=m}^nu_k$ a $n-m+1$ termes. La somme est linéaire, et on peut <b>changer d'indice</b> : $\sum_{k=m}^nu_k=\sum_{j=m+1}^{n+1}u_{j-1}$.</p>
<div class="th"><b>Proposition 1 (sommes de référence).</b> Pour $n\in\mathbb N^*$ :
$$\sum_{k=1}^nk=\frac{n(n+1)}2,\qquad\sum_{k=1}^nk^2=\frac{n(n+1)(2n+1)}6,\qquad\sum_{k=1}^nk^3=\Big(\frac{n(n+1)}2\Big)^2.$$
Pour $q\ne1$ : $\sum_{k=0}^nq^k=\frac{1-q^{n+1}}{1-q}$, et plus généralement $a^{n}-b^{n}=(a-b)\sum_{k=0}^{n-1}a^kb^{n-1-k}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $n\in\mathbb N^*$ et $q\ne1$ ; on établit successivement les cinq formules.</p>
<p>(1) <b>Somme des entiers.</b> Posons $S=\sum_{k=1}^nk$. L'application $k\mapsto n+1-k$ est une bijection de $\{1,\dots,n\}$ sur lui-même, donc $S=\sum_{k=1}^n(n+1-k)$. En additionnant les deux écritures de $S$ terme à terme : $2S=\sum_{k=1}^n\big(k+(n+1-k)\big)=\sum_{k=1}^n(n+1)=n(n+1)$. Donc $S=\frac{n(n+1)}2$.</p>
<p>(2) <b>Somme des carrés.</b> Pour tout entier $k$, $(k+1)^3-k^3=3k^2+3k+1$ (développement). Sommons pour $k=0,\dots,n$ : le membre de gauche est télescopique et vaut $(n+1)^3-0^3$ ; celui de droite vaut $3T+3S+(n+1)$, où $T=\sum_{k=1}^nk^2$ (le terme $k=0$ ne contribue pas à $T$ ni à $S$). Avec (1) : $3T=(n+1)^3-\frac{3n(n+1)}2-(n+1)=(n+1)\big(n^2+\frac n2\big)=\frac{n(n+1)(2n+1)}2$. Donc $T=\frac{n(n+1)(2n+1)}6$.</p>
<p>(3) <b>Somme des cubes</b>, par récurrence sur $n\ge1$. Pour $n=1$ : $1=\big(\frac{1\cdot2}2\big)^2$. Hérédité : supposons $\sum_{k=1}^nk^3=\big(\frac{n(n+1)}2\big)^2$. Alors $\sum_{k=1}^{n+1}k^3=\frac{n^2(n+1)^2}4+(n+1)^3=\frac{(n+1)^2}4\big(n^2+4(n+1)\big)=\frac{(n+1)^2(n+2)^2}4=\Big(\frac{(n+1)(n+2)}2\Big)^2$, ce qui est la formule au rang $n+1$.</p>
<p>(4) <b>Somme géométrique.</b> $(1-q)\sum_{k=0}^nq^k=\sum_{k=0}^nq^k-\sum_{k=1}^{n+1}q^k=1-q^{n+1}$ (les termes $q^1,\dots,q^n$ se détruisent). Comme $1-q\ne0$, on divise : $\sum_{k=0}^nq^k=\frac{1-q^{n+1}}{1-q}$.</p>
<p>(5) <b>Factorisation de $a^n-b^n$</b> ($a,b$ complexes, $n\ge1$). $(a-b)\sum_{k=0}^{n-1}a^kb^{n-1-k}=\sum_{k=0}^{n-1}a^{k+1}b^{n-1-k}-\sum_{k=0}^{n-1}a^kb^{n-k}=\sum_{j=1}^{n}a^jb^{n-j}-\sum_{k=0}^{n-1}a^kb^{n-k}=a^n-b^n$ : les termes d'indice $1,\dots,n-1$ se détruisent, il reste $a^n$ et $-b^n$. Aucune hypothèse $b\ne0$ n'est nécessaire. ∎</p></details>
<div class="meth"><b>Méthode : télescopage.</b> Si $v_k=u_{k+1}-u_k$, alors $\sum_{k=m}^nv_k=u_{n+1}-u_m$ (les termes intermédiaires s'annulent). <em>Exemple :</em> $\sum_{k=1}^n\frac1{k(k+1)}=\sum\big(\frac1k-\frac1{k+1}\big)=1-\frac1{n+1}=\frac n{n+1}$ ; $\sum_{k=1}^nk\cdot k!=\sum\big((k+1)!-k!\big)=(n+1)!-1$ (contrôle $n=3$ : $1+4+18=23=24-1$ ✓).
<br><b>Sommes doubles :</b> $\sum_{1\le i\le j\le n}u_{ij}=\sum_{j=1}^n\sum_{i=1}^ju_{ij}=\sum_{i=1}^n\sum_{j=i}^nu_{ij}$ (on échange en <em>redécrivant le triangle</em>).</div>

<h2 class="pc-th" id="a2">2. Coefficients binomiaux</h2>
<div class="df"><b>Définition 2.</b> $\binom nk=\frac{n!}{k!(n-k)!}$ pour $0\le k\le n$ (et $0$ si $k>n$). C'est le nombre de parties à $k$ éléments d'un ensemble à $n$ éléments.</div>
<div class="th"><b>Théorème 3.</b> (i) Pascal : $\binom{n+1}{k+1}=\binom n{k}+\binom n{k+1}$. (ii) Binôme de Newton : $(a+b)^n=\sum_{k=0}^n\binom nka^kb^{n-k}$ (dans $\mathbb C$, ou plus généralement si $ab=ba$). (iii) $k\binom nk=n\binom{n-1}{k-1}$ ; $\sum_k\binom nk=2^n$ ; $\sum_k(-1)^k\binom nk=0$ ($n\ge1$) ; $\sum_kk\binom nk=n2^{n-1}$. (iv) Vandermonde : $\sum_{k}\binom mk\binom n{r-k}=\binom{m+n}r$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Conventions.</b> $\binom nk=\frac{n!}{k!(n-k)!}$ pour $0\le k\le n$, et $\binom nk=0$ si $k<0$ ou $k>n$.</p>
<p>(i) <b>Pascal</b> ($0\le k\le n-1$). Au dénominateur commun $(k+1)!(n-k)!$ : $\binom nk+\binom n{k+1}=\frac{n!}{k!(n-k)!}+\frac{n!}{(k+1)!(n-k-1)!}=\frac{n!\,\big((k+1)+(n-k)\big)}{(k+1)!(n-k)!}=\frac{(n+1)!}{(k+1)!(n-k)!}=\binom{n+1}{k+1}$. Pour $k=n$ : $\binom nn+\binom n{n+1}=1+0=\binom{n+1}{n+1}$ ; pour $k<0$ la relation se réduit à $0+\binom n{k+1}=\binom{n+1}{k+1}$, vraie ($1=1$ si $k=-1$, $0=0$ sinon).</p>
<p>(ii) <b>Binôme de Newton</b>, par récurrence sur $n$ ($a,b$ vérifiant $ab=ba$). Pour $n=0$ : $(a+b)^0=1=\binom00a^0b^0$. Hérédité : $(a+b)^{n+1}=(a+b)\sum_{k=0}^n\binom nk a^kb^{n-k}=\sum_{k=0}^n\binom nka^{k+1}b^{n-k}+\sum_{k=0}^n\binom nka^kb^{n+1-k}$ (on a utilisé $ab=ba$ pour ranger les facteurs). Dans la première somme, le changement d'indice $j=k+1$ donne $\sum_{j=1}^{n+1}\binom n{j-1}a^jb^{n+1-j}$. Le coefficient de $a^jb^{n+1-j}$ est donc $\binom n{j-1}+\binom nj$, qui vaut $\binom{n+1}j$ par (i) pour $1\le j\le n$, et vaut $1=\binom{n+1}j$ pour $j=0$ et $j=n+1$.</p>
<p>(iii) <b>Identités.</b> Pour $1\le k\le n$ : $k\binom nk=\frac{n!}{(k-1)!(n-k)!}=n\frac{(n-1)!}{(k-1)!\,((n-1)-(k-1))!}=n\binom{n-1}{k-1}$. En prenant $a=b=1$ dans (ii) : $\sum_k\binom nk=2^n$. En prenant $a=-1$, $b=1$ : $\sum_k(-1)^k\binom nk=(1-1)^n=0$ si $n\ge1$. Enfin $\sum_{k=0}^nk\binom nk=n\sum_{k=1}^n\binom{n-1}{k-1}=n\sum_{j=0}^{n-1}\binom{n-1}j=n2^{n-1}$ (le terme $k=0$ est nul, puis $j=k-1$ et $a=b=1$ au rang $n-1$).</p>
<p>(iv) <b>Vandermonde.</b> Dans l'anneau commutatif $\mathbb R[x]$, $(1+x)^m(1+x)^n=(1+x)^{m+n}$. Par (ii), $(1+x)^m=\sum_k\binom mkx^k$ et $(1+x)^n=\sum_l\binom nlx^l$ ; le coefficient de $x^r$ dans le produit est donc $\sum_{k+l=r}\binom mk\binom nl=\sum_k\binom mk\binom n{r-k}$ (avec la convention de nullité). Il est aussi égal au coefficient de $x^r$ de $(1+x)^{m+n}$, c'est-à-dire $\binom{m+n}r$, car deux polynômes égaux ont les mêmes coefficients. ∎</p></details>

<h2 class="pc-th" id="a3">3. Récurrence</h2>
<div class="df"><b>Principes.</b> <i>Simple :</i> si $P(n_0)$ et $\big(P(n)\Rightarrow P(n+1)\big)$ pour tout $n\ge n_0$, alors $P(n)$ pour tout $n\ge n_0$. <i>Forte :</i> si $P(n_0)$ et $\big(P(n_0),\dots,P(n)\Rightarrow P(n+1)\big)$. <i>Double</i> pour les suites d'ordre 2 : on initialise deux rangs.</div>
<div class="th"><b>Inégalité de Bernoulli.</b> Pour $x\ge-1$ et $n\in\mathbb N$ : $(1+x)^n\ge1+nx$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Énoncé.</b> Soit $x\in\mathbb R$ avec $x\ge-1$. On montre par récurrence sur $n\in\mathbb N$ la propriété $\mathcal P(n)$ : $(1+x)^n\ge1+nx$.</p>
<p>(1) <b>Initialisation.</b> $\mathcal P(0)$ : $(1+x)^0=1\ge1+0$.</p>
<p>(2) <b>Hérédité.</b> Supposons $\mathcal P(n)$ pour un $n\in\mathbb N$. Comme $1+x\ge0$, on peut multiplier l'inégalité $(1+x)^n\ge1+nx$ par $1+x$ sans la changer de sens : $(1+x)^{n+1}\ge(1+nx)(1+x)=1+(n+1)x+nx^2$. Or $nx^2\ge0$, donc $(1+x)^{n+1}\ge1+(n+1)x$ : c'est $\mathcal P(n+1)$.</p>
<p><b>Conclusion.</b> $\mathcal P(n)$ est vraie pour tout $n\in\mathbb N$. ∎</p></details>
<div class="att"><b>⚠ Piège (l'initialisation n'est pas facultative).</b> $P(n)$ : « $n^2+n+41$ est premier » est vraie pour $n=0,\dots,39$ mais fausse pour $n=40$ : $1681=41^2$. Et l'hérédité seule ne prouve rien : « $P(n):n=n+1$ » est héréditaire mais jamais initialisée.</div>

<h2 class="pc-th" id="a4">4. Inégalités</h2>
<div class="th"><b>Théorème 4 (Cauchy-Schwarz).</b> Pour $a_k,b_k$ réels : $\Big(\sum_{k=1}^na_kb_k\Big)^2\le\Big(\sum a_k^2\Big)\Big(\sum b_k^2\Big)$, avec égalité si et seulement si les familles sont proportionnelles.</div>
<details class="pf"><summary>Preuve</summary><p><b>Notations.</b> $A=\sum_ka_k^2$, $B=\sum_ka_kb_k$, $C=\sum_kb_k^2$ ; il s'agit de montrer $B^2\le AC$, avec égalité si et seulement s'il existe $(\lambda,\mu)\ne(0,0)$ tel que $\lambda a_k+\mu b_k=0$ pour tout $k$ (familles proportionnelles).</p>
<p>(1) <b>Cas $A=0$.</b> Tous les $a_k$ sont nuls : $B=0$ et $AC=0$, l'égalité a lieu, et les familles sont proportionnelles ($1\cdot a_k+0\cdot b_k=0$).</p>
<p>(2) <b>Cas $A>0$ : l'inégalité.</b> Pour tout réel $x$, $P(x)=\sum_k(a_kx+b_k)^2=Ax^2+2Bx+C\ge0$, comme somme de carrés. Un trinôme du second degré ($A\ne0$) toujours positif ou nul a un discriminant $\Delta=4B^2-4AC\le0$ : sinon il aurait deux racines réelles distinctes et prendrait des valeurs strictement négatives entre elles. Donc $B^2\le AC$.</p>
<p>(3) <b>Cas d'égalité ($A>0$).</b> $B^2=AC\iff\Delta=0\iff P$ admet une racine réelle $x_0$ (si $\Delta=0$, $x_0=-B/A$ est racine ; réciproquement une racine réelle impose $\Delta\ge0$, donc $\Delta=0$ d'après (2)). Or $P(x_0)=0\iff\sum_k(a_kx_0+b_k)^2=0\iff a_kx_0+b_k=0$ pour tout $k$ (une somme de carrés est nulle si et seulement si chaque terme l'est). Cela signifie que les deux familles sont proportionnelles ($\lambda=x_0$, $\mu=1$). Réciproquement, des familles proportionnelles avec $A>0$ imposent $\mu\ne0$ et se ramènent à cette forme. ∎</p></details>
<div class="th"><b>Théorème 5 (arithmético-géométrique).</b> Pour $x_1,\dots,x_n>0$ : $\sqrt[n]{x_1\cdots x_n}\le\frac{x_1+\dots+x_n}n$, avec égalité si et seulement si tous les $x_k$ sont égaux. Pour $n=2$ : $\sqrt{xy}\le\frac{x+y}2\iff(\sqrt x-\sqrt y)^2\ge0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $n\ge2$, $x_1,\dots,x_n>0$ ; $m=\frac1n\sum x_k$ (moyenne arithmétique), $g=\sqrt[n]{x_1\cdots x_n}$ (moyenne géométrique).</p>
<p>(1) <b>Concavité de $\ln$.</b> La fonction $\ln$ est deux fois dérivable sur $]0,+\infty[$ et $\ln''(x)=-\frac1{x^2}<0$ : elle est strictement concave.</p>
<p>(2) <b>Jensen.</b> Pour une fonction strictement concave $f$ et des poids égaux $\frac1n$, l'inégalité de Jensen donne $f\big(\frac1n\sum x_k\big)\ge\frac1n\sum f(x_k)$, avec égalité si et seulement si tous les $x_k$ sont égaux. Pour $f=\ln$ : $\ln m\ge\frac1n\sum\ln x_k=\ln\big(\prod x_k\big)^{1/n}=\ln g$.</p>
<p>(3) <b>Retour à $m$ et $g$.</b> La fonction $\exp$ est croissante, donc $m\ge g$, avec égalité si et seulement si l'égalité a lieu dans Jensen, c'est-à-dire si et seulement si tous les $x_k$ sont égaux.</p>
<p>(4) <b>Cas $n=2$, preuve directe.</b> $(\sqrt x-\sqrt y)^2=x+y-2\sqrt{xy}\ge0$, donc $\sqrt{xy}\le\frac{x+y}2$, avec égalité si et seulement si $\sqrt x=\sqrt y$, soit $x=y$. ∎</p></details>

<h2 class="pc-th" id="a9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Calculer une somme.</b><ol><li>Reconnaître une somme de référence ($\sum k$, $\sum k^2$, géométrique) en utilisant la linéarité.</li><li>Sinon chercher un <b>télescopage</b> : écrire le terme sous la forme $u_{k+1}-u_k$ (décomposition en éléments simples, $k\cdot k!=(k+1)!-k!$).</li><li>Somme avec $\binom nk$ : binôme, éventuellement <b>dérivé</b> par rapport à $x$.</li><li>Contrôler pour $n=1,2,3$.</li></ol><em>Exemple.</em> $\sum_{k=0}^nk\binom nkx^k$ : on dérive $(1+x)^n=\sum\binom nkx^k$ puis on multiplie par $x$ : $nx(1+x)^{n-1}$ ; contrôle $n=4$, $x=2$ : $8+48+96+64=216=4\cdot2\cdot3^3$ ✓.</div>
<div class="meth"><b>Méthode 2 — Calculer un produit.</b><ol><li>Passer au logarithme ou télescoper les facteurs.</li><li>Écrire chaque facteur comme un quotient $\frac{u_{k+1}}{u_k}$.</li></ol><em>Exemple.</em> $\prod_{k=1}^n\frac{k+1}k=n+1$ ; $\prod_{k=2}^n\big(1-\frac1{k^2}\big)=\prod\frac{(k-1)(k+1)}{k^2}=\frac{n+1}{2n}$ ✓ ($n=3$ : $\frac34\cdot\frac89=\frac23=\frac4{6}$).</div>
<div class="meth"><b>Méthode 3 — Rédiger une récurrence.</b><ol><li>Énoncer $P(n)$ précisément, avec la quantification.</li><li><b>Initialisation</b> au premier rang.</li><li><b>Hérédité</b> : « Soit $n\ge n_0$ tel que $P(n)$ ; montrons $P(n+1)$ », en repérant l'endroit où $P(n)$ sert.</li><li>Conclure ; penser à la récurrence <b>forte</b> (plusieurs rangs précédents) ou <b>double</b>.</li></ol><em>Exemple.</em> Bernoulli : $P(n)$ : « $(1+x)^n\ge1+nx$ » pour $x\ge-1$ fixé ; la multiplication par $1+x\ge0$ est le moment où $P(n)$ sert.</div>
<div class="meth"><b>Méthode 4 — Démontrer une inégalité.</b><ol><li>Étudier le <b>signe de la différence</b> (ou comparer le quotient à $1$ pour des termes positifs).</li><li>Étude de fonction si une variable réelle.</li><li>Inégalités de référence : triangulaire, Cauchy-Schwarz, arithmético-géométrique, Bernoulli.</li><li>Récurrence sur $n$ pour les sommes.</li></ol><em>Exemple.</em> $a^2+b^2\ge2ab$ car $(a-b)^2\ge0$ ; $\frac{a+b}2\ge\sqrt{ab}$ pour $a,b>0$.</div>
<div class="meth"><b>Méthode 5 — Sommes doubles.</b><ol><li>Dessiner le domaine d'indices.</li><li>Échanger l'ordre en redécrivant le domaine (triangle : $\sum_{i\le j}$).</li><li>Calculer la somme intérieure d'abord.</li></ol><em>Exemple.</em> $\sum_{1\le i\le j\le n}1=\sum_{j=1}^nj=\frac{n(n+1)}2$.</div>
<div class="meth"><b>Méthode 6 — Résoudre une inéquation avec valeurs absolues.</b><ol><li>Si les deux membres sont des valeurs absolues (ou positifs) : <b>élever au carré</b>, équivalence légitime car $x\mapsto x^2$ est strictement croissante sur $\mathbb R_+$.</li><li>Sinon : découper selon le signe des expressions dans les $|\cdot|$ (tableau de signes), résoudre sur chaque intervalle, puis <b>réunir</b> les solutions.</li><li>Pour $|u|\le a$ avec $a\ge0$ : $-a\le u\le a$ ; pour $|u|\ge a$ : $u\le-a$ ou $u\ge a$.</li><li>Tester un point de chaque zone.</li></ol><em>Exemple chiffré.</em> $|x-1|\le2|x+1|$ : $(x-1)^2\le4(x+1)^2\iff3x^2+10x+3\ge0\iff(3x+1)(x+3)\ge0$, donc $x\le-3$ ou $x\ge-\frac13$. Tests : $x=0$ : $1\le2$ ✓ ; $x=-1$ : $2\le0$ faux ✓ ; $x=-4$ : $5\le6$ ✓.<br><em>À éviter.</em> Élever au carré une inégalité $a\le b$ sans savoir que $a,b\ge0$ ; confondre « et » (intersection) et « ou » (réunion).</div>
<div class="meth"><b>Méthode 7 — Majorer ou minorer avec Cauchy–Schwarz ou l'inégalité arithmético-géométrique.</b><ol><li>Repérer une somme de produits $\sum a_ib_i$ (Cauchy–Schwarz : $\big(\sum a_ib_i\big)^2\le\sum a_i^2\sum b_i^2$) ou une somme de termes positifs dont le produit est simple (AM-GM : $\frac{x_1+\dots+x_n}n\ge\sqrt[n]{x_1\cdots x_n}$).</li><li>Choisir les vecteurs ou les termes pour que le second membre soit <b>constant</b> ($a_i=\sqrt{x_i}$, $b_i=\frac1{\sqrt{x_i}}$ donne $\sum a_ib_i=n$).</li><li>Écrire le <b>cas d'égalité</b> (vecteurs proportionnels ; tous les termes égaux) et vérifier qu'il est atteint.</li></ol><em>Exemple chiffré.</em> Pour $a,b,c>0$ : $(a+b+c)\big(\frac1a+\frac1b+\frac1c\big)\ge9$ (Cauchy–Schwarz avec $\sqrt a,\sqrt b,\sqrt c$ et leurs inverses), égalité si $a=b=c$. Contrôle : $(1,2,4)$ : $7\times\frac74=12{,}25\ge9$ ; $(1,1,1)$ : $9$ ✓.<br><em>À éviter.</em> Appliquer AM-GM à des termes de signe quelconque ; oublier de dire quand l'égalité est atteinte (indispensable pour parler de <em>minimum</em>).</div>
<div class="meth"><b>Méthode 8 — Déterminer le minimum ou le maximum d'une expression.</b><ol><li>Deviner la valeur et le point d'égalité (étude rapide, symétrie).</li><li>Prouver l'inégalité par AM-GM, un carré $(\dots)^2\ge0$ ou la forme canonique.</li><li>Exhiber le point où l'égalité est réalisée : sans cela, on n'a qu'un minorant, pas un minimum.</li></ol><em>Exemple chiffré.</em> $x+\frac4x$ pour $x>0$ : $x+\frac4x\ge2\sqrt4=4$, égalité $x=\frac4x$, soit $x=2$ ; le minimum est $4$. Contrôle : $x=1$ : $5$ ; $x=3$ : $\frac{13}3\approx4{,}33$ ; $x=2$ : $4$ ✓. De même $x(1-x)\le\frac14$ car $\frac14-x+x^2=\big(x-\frac12\big)^2\ge0$ (maximum atteint en $\frac12$).<br><em>À éviter.</em> Annoncer « le minimum est $4$ » en s'arrêtant à $x+\frac4x\ge4$.</div>
<div class="meth"><b>Méthode 9 — Travailler avec la partie entière.</b><ol><li>Utiliser la définition : $\lfloor x\rfloor\le x<\lfloor x\rfloor+1$, ou encore $\lfloor x\rfloor=n\iff n\le x<n+1$ ($n\in\mathbb Z$).</li><li>Écrire $x=n+t$ avec $n=\lfloor x\rfloor$ et $t=\{x\}\in[0,1[$.</li><li>Distinguer les cas selon la position de $t$ par rapport aux seuils qui apparaissent ($\frac12$ pour $\lfloor2x\rfloor$).</li></ol><em>Exemple chiffré.</em> Identité d'Hermite : $\lfloor x\rfloor+\lfloor x+\frac12\rfloor=\lfloor2x\rfloor$. Si $t<\frac12$ : $n+n=2n=\lfloor2n+2t\rfloor$ ; si $t\ge\frac12$ : $n+(n+1)=2n+1=\lfloor2n+2t\rfloor$. Contrôle : $x=2{,}7$ : $2+3=5=\lfloor5{,}4\rfloor$ ✓ ; $x=-1{,}3$ : $-2+(-1)=-3=\lfloor-2{,}6\rfloor$ ✓.<br><em>À éviter.</em> Croire que $\lfloor-x\rfloor=-\lfloor x\rfloor$ : c'est faux sauf si $x\in\mathbb Z$ (sinon $\lfloor-x\rfloor=-\lfloor x\rfloor-1$).</div>
<div class="meth"><b>Méthode 10 — Raisonner par analyse–synthèse.</b><ol><li><b>Analyse</b> : on suppose l'objet cherché existe et on en déduit des conditions <em>nécessaires</em> qui le déterminent.</li><li><b>Synthèse</b> : on vérifie que l'objet trouvé convient (conditions <em>suffisantes</em>).</li><li>On conclut : existence, unicité (l'analyse), et la solution explicite.</li></ol><em>Exemple chiffré.</em> Toute $f:\mathbb R\to\mathbb R$ s'écrit de façon unique $f=p+i$ avec $p$ paire et $i$ impaire. Analyse : $f(x)=p(x)+i(x)$ et $f(-x)=p(x)-i(x)$ donnent $p=\frac{f(x)+f(-x)}2$, $i=\frac{f(x)-f(-x)}2$. Synthèse : ces deux fonctions sont paire et impaire de somme $f$. Pour $f=\exp$ : $p=\cosh$, $i=\sinh$ ; en $x=1$ : $\cosh1\approx1{,}543$, $\sinh1\approx1{,}175$, somme $\approx2{,}718=e$ ✓.<br><em>À éviter.</em> S'arrêter à l'analyse : les conditions nécessaires ne garantissent pas l'existence.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>une somme $\sum f(k)$ avec $f$ « télescopable »</td><td>écrire $f(k)=g(k+1)-g(k)$ (télescopage)</td></tr>
<tr><td>un produit de facteurs $\frac{k+1}k$, $1-\frac1{k^2}$</td><td>factoriser puis simplifier (Méthode 2)</td></tr>
<tr><td>une propriété « pour tout $n$ »</td><td>récurrence (Méthode 3) ; forte si $P(n+1)$ dépend de plusieurs rangs</td></tr>
<tr><td>une inégalité à démontrer</td><td>différence de signe connu, carré, Cauchy–Schwarz, AM-GM (Méthodes 4, 7)</td></tr>
<tr><td>un minimum / maximum</td><td>valeur supposée + inégalité + cas d'égalité (Méthode 8)</td></tr>
<tr><td>des valeurs absolues, une partie entière</td><td>élever au carré / cas (Méthode 6) ; $x=n+t$ (Méthode 9)</td></tr>
<tr><td>« trouver tous les objets tels que… »</td><td>analyse–synthèse (Méthode 10)</td></tr>
</tbody></table>
<h2 class="pc-th" id="a5">5. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Somme à terme général rationnel</h3><p>Calculer $\sum_{k=1}^n\frac1{k(k+2)}$.</p>
<details><summary>Solution</summary><div>$\frac1{k(k+2)}=\frac12\big(\frac1k-\frac1{k+2}\big)$ ; télescopage à pas $2$ : $\frac12\big(1+\frac12-\frac1{n+1}-\frac1{n+2}\big)$. Contrôle $n=2$ : $\frac13+\frac18=\frac{11}{24}$ et $\frac12\big(\frac32-\frac13-\frac14\big)=\frac12\cdot\frac{11}{12}$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Majoration par récurrence</h3><p>Montrer $\sum_{k=1}^n\frac1{k^2}\le2-\frac1n$ pour $n\ge1$.</p>
<details><summary>Solution</summary><div>$n=1$ : $1\le1$. Hérédité : il suffit de montrer $\frac1{(n+1)^2}\le\frac1n-\frac1{n+1}=\frac1{n(n+1)}$, vrai car $n(n+1)\le(n+1)^2$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>3</span>Somme des carrés de binomiaux</h3><p>Montrer $\sum_{k=0}^n\binom nk^2=\binom{2n}n$ et $\sum_{k=0}^n\frac1{k+1}\binom nk=\frac{2^{n+1}-1}{n+1}$.</p>
<details><summary>Solution</summary><div>Vandermonde avec $m=r=n$ et $\binom n{n-k}=\binom nk$ : $\sum\binom nk^2=\binom{2n}n$. Pour la seconde : $\frac1{k+1}\binom nk=\frac1{n+1}\binom{n+1}{k+1}$ (simplification des factorielles) ; en sommant, $\frac1{n+1}\sum_{j=1}^{n+1}\binom{n+1}j=\frac{2^{n+1}-1}{n+1}$ ✓. Contrôle $n=3$ : $20=\binom63$ ; $1+\frac32+1+\frac14=\frac{15}4=\frac{15}4$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>4</span>Deux applications de Cauchy-Schwarz et de l'inégalité arithmético-géométrique</h3><p>(a) Pour $a_k>0$ : $\big(\sum a_k\big)\big(\sum\frac1{a_k}\big)\ge n^2$. (b) $n!\le\big(\frac{n+1}2\big)^n$.</p>
<details><summary>Solution</summary><div>(a) Cauchy-Schwarz avec $\sqrt{a_k}$ et $\frac1{\sqrt{a_k}}$ : $n^2=\big(\sum1\big)^2\le\sum a_k\sum\frac1{a_k}$. (b) Arithmético-géométrique sur $1,\dots,n$ : $\sqrt[n]{n!}\le\frac{1+\dots+n}n=\frac{n+1}2$. Contrôle : $n=4$ : $24\le(2{,}5)^4=39{,}06$ ✓.</div></details></div>

<h2 class="pc-th" id="ap">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$\sum a_kb_k=\sum a_k\cdot\sum b_k$</td><td>Seule la somme est linéaire ; pour un produit, Cauchy-Schwarz donne une inégalité.</td></tr>
<tr><td>$\big(\sum x_k\big)^2=\sum x_k^2$</td><td>Il y a les doubles produits : $\big(\sum x_k\big)^2=\sum x_k^2+2\sum_{i<j}x_ix_j$.</td></tr>
<tr><td>$\sum_{k=0}^nu_k$ a $n$ termes</td><td>$n+1$ termes ; $\sum_{k=m}^n$ en a $n-m+1$.</td></tr>
<tr><td>Changement d'indice sans changer les bornes</td><td>$\sum_{k=m}^nu_{k+1}=\sum_{j=m+1}^{n+1}u_j$.</td></tr>
<tr><td>$(a+b)^n=a^n+b^n$</td><td>Il y a les termes croisés : $(a+b)^2=a^2+2ab+b^2$ ; formule de Newton.</td></tr>
<tr><td>Récurrence sans initialisation</td><td>$n^2+n+41$ : vrai jusqu'à $39$, faux en $40$.</td></tr>
<tr><td>Multiplier une inégalité par une quantité de signe inconnu</td><td>Le sens change si le facteur est négatif ; on discute le signe.</td></tr>
<tr><td>Bernoulli pour tout $x$</td><td>Valable pour $x\ge-1$ seulement : $x=-4$, $n=3$ donne $-27\ge-11$, faux. L'hypothèse $1+x\ge0$ sert à l'hérédité.</td></tr>
<tr><td>Arithmético-géométrique pour des réels quelconques</td><td>Il faut $x_k>0$ ($\sqrt[n]{\ \cdot\ }$ du produit).</td></tr>
</tbody></table>

<h2 class="pc-th" id="a7">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Démontrer $\sum k^2$ par télescopage et $\sum k^3$ par récurrence.</li>
<li>Binôme de Newton par récurrence (Pascal) ; Vandermonde par comparaison de coefficients.</li>
<li>Bernoulli par récurrence ; Cauchy-Schwarz par le discriminant.</li>
<li>Arithmético-géométrique par la concavité de $\ln$.</li>
<li>Reconnaître et mener un télescopage, avec contrôle sur $n=1,2,3$.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    for n in range(1, 30):
        assert sum(range(1, n+1)) == n*(n+1)//2 and sum(k*k for k in range(1, n+1)) == n*(n+1)*(2*n+1)//6
        assert sum(k**3 for k in range(1, n+1)) == (n*(n+1)//2)**2
        assert sum(Fraction(1, k*(k+1)) for k in range(1, n+1)) == Fraction(n, n+1)
        assert sum(k*factorial(k) for k in range(1, n+1)) == factorial(n+1) - 1
        assert sum(Fraction(1, k*(k+2)) for k in range(1, n+1)) == Fraction(1, 2)*(1 + Fraction(1, 2) - Fraction(1, n+1) - Fraction(1, n+2))
        assert sum(Fraction(1, k*k) for k in range(1, n+1)) <= 2 - Fraction(1, n)
        assert sum(comb(n, k)**2 for k in range(n+1)) == comb(2*n, n)
        assert sum(Fraction(comb(n, k), k+1) for k in range(n+1)) == Fraction(2**(n+1) - 1, n+1)
        assert sum(k*comb(n, k) for k in range(n+1)) == n*2**(n-1)
        assert sum((-1)**k*comb(n, k) for k in range(n+1)) == 0
        assert factorial(n)*2**n <= (n+1)**n   # n! ≤ ((n+1)/2)^n
        assert all(comb(n+1, k+1) == comb(n, k) + comb(n, k+1) for k in range(n))
        assert all(k*comb(n, k) == n*comb(n-1, k-1) for k in range(1, n+1))
    for m, n, r in ((3, 4, 5), (6, 6, 6), (5, 2, 4)):
        assert sum(comb(m, k)*comb(n, r-k) for k in range(r+1)) == comb(m+n, r)
    assert 40**2 + 40 + 41 == 41**2 and all(all((k**2+k+41) % p for p in range(2, int((k**2+k+41)**.5)+1)) for k in range(40))
    assert Fraction(1, 3) + Fraction(1, 8) == Fraction(11, 24) == Fraction(1, 2)*(Fraction(3, 2) - Fraction(1, 3) - Fraction(1, 4))
    assert 1 + Fraction(3, 2) + 1 + Fraction(1, 4) == Fraction(15, 4) == Fraction(2**4 - 1, 4) and 24 <= 2.5**4
    import random
    for _ in range(300):
        a = [random.uniform(0.1, 5) for _ in range(6)]; b = [random.uniform(-3, 3) for _ in range(6)]
        assert sum(x*y for x, y in zip(a, b))**2 <= sum(x*x for x in a)*sum(y*y for y in b) + 1e-9
        assert sum(a)*sum(1/x for x in a) >= 36 - 1e-9 and (math.prod(a))**(1/6) <= sum(a)/6 + 1e-12
        x = random.uniform(-1, 4)
        assert all((1+x)**n >= 1 + n*x - 1e-9 for n in range(0, 8))
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    import math
    from fractions import Fraction as F
    sat = lambda x: abs(x - 1) <= 2*abs(x + 1)   # M6
    for k in range(-800, 801):
        x = F(k, 100)
        assert sat(x) == (x <= -3 or x >= F(-1, 3))
    assert sat(0) and not sat(-1) and sat(-4) and 1 <= 2 and 2 > 0 and 5 <= 6
    import itertools
    for a, b, c in itertools.product((F(1, 3), 1, 2, 4, 7), repeat=3):   # M7
        assert (a + b + c)*(1/a + 1/b + 1/c) >= 9
    assert (1 + 2 + 4)*(1 + F(1, 2) + F(1, 4)) == F(49, 4) == 12.25 and 3*3 == 9
    f = lambda x: x + 4/x   # M8
    assert all(f(F(k, 50)) >= 4 for k in range(1, 800)) and f(F(2)) == 4 and f(F(1)) == 5 and f(F(3)) == F(13, 3)
    assert all(x*(1 - x) <= F(1, 4) for x in (F(k, 100) for k in range(-100, 201))) and F(1, 2)*(1 - F(1, 2)) == F(1, 4)
    for k in range(-500, 500):   # M9 Hermite
        x = F(k, 37); assert math.floor(x) + math.floor(x + F(1, 2)) == math.floor(2*x)
        assert math.floor(-x) == -math.floor(x) - (0 if x == math.floor(x) else 1)
    assert math.floor(2.7) + math.floor(3.2) == 5 == math.floor(5.4) and math.floor(-1.3) + math.floor(-0.8) == -3 == math.floor(-2.6)
    for g in (math.exp, lambda t: t**3 + 2*t**2 + 1):   # M10
        for x in (0.3, 1.0, -2.0):
            p = (g(x) + g(-x))/2; i = (g(x) - g(-x))/2
            assert abs(p - (g(-x) + g(x))/2) < 1e-12 and abs(i + (g(-x) - g(x))/2) < 1e-12 and abs(p + i - g(x)) < 1e-12
    assert abs(math.cosh(1) + math.sinh(1) - math.e) < 1e-12 and abs(math.cosh(1) - 1.5430806) < 1e-6 and abs(math.sinh(1) - 1.1752012) < 1e-6



def verifier():
    _v0()
    _verifier_meth2()
