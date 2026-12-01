# Cours CPGE « Matrices, systèmes linéaires et déterminants » (MPSI / PCSI), KaTeX, verifier() (sympy) à chaque build.
import math
import random
import sympy as sp

ID, TITRE, AN = "mat", "Matrices, systèmes et déterminants", 1
RESUME = "Calcul matriciel, inversibilité, pivot de Gauss, matrice d'une application linéaire, changement de base, rang, systèmes, déterminants. Preuves, 10 méthodes, pièges, exercices niveau grandes prépas."
PLAN = [("m1", "Calcul matriciel et inversibilité"), ("m2", "Matrices et applications linéaires"), ("m3", "Systèmes linéaires"), ("m4", "Déterminants"),
        ("m9", "Méthodes"), ("m5", "Exercices et série grandes prépas"), ("mp", "⚠ Pièges classiques"), ("m6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $(AB)_{ij}=\sum_kA_{ik}B_{kj}$ ; $(AB)^{\top}=B^{\top}A^{\top}$ ; $(AB)^{-1}=B^{-1}A^{-1}$ ; $\operatorname{tr}(AB)=\operatorname{tr}(BA)$. Inversibilité $\iff$ rang $n$ $\iff$ $\det\ne0$. Changement de base : $A'=P^{-1}AP$. Pivot de Gauss pour systèmes, rang, inverse. Puissances : binôme (si $A=\lambda I+N$), polynôme annulateur, récurrence.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Preuves exigibles sauf celle de $\det(AB)=\det A\det B$ (admise au programme).</div>

<h2 class="pc-th" id="m1">1. Calcul matriciel et inversibilité</h2>
<div class="th"><b>Proposition 1.</b> Le produit matriciel est <b>associatif</b>, distributif, <b>non commutatif</b> et $A\,I=I\,A=A$. $(AB)^\top=B^\top A^\top$, $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ (donc $\operatorname{tr}(P^{-1}AP)=\operatorname{tr}A$). Si $AB=BA$ : $(A+B)^n=\sum_{k=0}^n\binom nkA^kB^{n-k}$ (binôme de Newton) et $A^n-B^n=(A-B)\sum_{k=0}^{n-1}A^kB^{n-1-k}$.</div>
<details class="pf"><summary>Preuve</summary>$\operatorname{tr}(AB)=\sum_i\sum_kA_{ik}B_{ki}=\sum_k\sum_iB_{ki}A_{ik}=\operatorname{tr}(BA)$. Le binôme se démontre par récurrence comme pour les nombres, en utilisant $AB=BA$ pour regrouper $A^kB^{n-k}$ ; la factorisation de $A^n-B^n$ par télescopage de $\sum A^kB^{n-1-k}(A-B)$ aussi. ∎</details>
<div class="df"><b>Définition 2.</b> $A\in\mathcal M_n(\mathbb K)$ est <b>inversible</b> s'il existe $B$ avec $AB=BA=I_n$ ; $B=A^{-1}$ est unique. $\mathrm{GL}_n(\mathbb K)$ est l'ensemble des matrices inversibles ; $(AB)^{-1}=B^{-1}A^{-1}$ et $(A^{-1})^{-1}=A$.</div>
<div class="th"><b>Théorème 3 (caractérisations).</b> Pour $A\in\mathcal M_n(\mathbb K)$ équivalent : (i) $A$ inversible ; (ii) $AX=0\Rightarrow X=0$ ; (iii) $\operatorname{rg}A=n$ ; (iv) il existe $B$ avec $AB=I_n$ (inverse à droite suffit) ; (v) $\det A\ne0$. Pour $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ : $A^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ si $ad-bc\ne0$.</div>
<details class="pf"><summary>Preuve</summary>Soit $f:X\mapsto AX$ endomorphisme de $\mathbb K^n$ : $A$ est inversible $\iff f$ est bijectif ; par le théorème du rang (dimension finie) $f$ bijectif $\iff$ injectif ($\ker f=\{0\}$, c'est (ii)) $\iff$ surjectif ($\operatorname{rg}=n$, c'est (iii)). (iv) : $AB=I$ donne $f$ surjectif donc bijectif ; alors $B=A^{-1}AB=A^{-1}$ et $BA=I$. La formule $2\times2$ se vérifie par produit. (v) est le Théorème 10. ∎</details>
<div class="exm"><b>Exemple 1.</b> $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ : $A^2=5A+2I$ (théorème de Cayley-Hamilton $2\times2$ : $A^2-\operatorname{tr}(A)A+\det(A)I=0$ avec $\operatorname{tr}=5$, $\det=-2$). Donc $A(A-5I)=2I$ et $A^{-1}=\frac12(A-5I)=\begin{pmatrix}-2&1\\\frac32&-\frac12\end{pmatrix}$. <em>Contrôle :</em> $\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}-2&1\\\frac32&-\frac12\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$ ✓ ; et $A^3=27A+10I=\begin{pmatrix}37&54\\81&118\end{pmatrix}$ ✓.</div>

<h2 class="pc-th" id="m2">2. Matrices et applications linéaires</h2>
<div class="df"><b>Définition 4.</b> Soit $f:E\to F$ linéaire, $\mathcal B=(e_j)$ base de $E$, $\mathcal C=(\varepsilon_i)$ base de $F$. La <b>matrice de $f$</b> dans $(\mathcal B,\mathcal C)$ est $M=(m_{ij})$ avec $f(e_j)=\sum_im_{ij}\varepsilon_i$ (la $j$-ème colonne contient les coordonnées de $f(e_j)$). Les coordonnées de $f(x)$ sont $MX$ ($X$ coordonnées de $x$). Matrice d'une composée : produit des matrices. $\operatorname{rg}f=\operatorname{rg}M$ (rang des colonnes).</div>
<div class="th"><b>Théorème 5 (changement de base).</b> Soit $P$ la matrice de passage de $\mathcal B$ à $\mathcal B'$ (colonnes : coordonnées des vecteurs de $\mathcal B'$ dans $\mathcal B$). Alors $X=PX'$ et, pour un endomorphisme de matrice $A$ dans $\mathcal B$, sa matrice dans $\mathcal B'$ est $A'=P^{-1}AP$. Deux matrices <b>semblables</b> ont même rang, même trace, même déterminant.</div>
<details class="pf"><summary>Preuve</summary>$x=\sum x'_je'_j$ avec $e'_j=\sum_iP_{ij}e_i$ donne $X=PX'$. Pour $f$ : $Y=AX$ ($Y$ coordonnées de $f(x)$ dans $\mathcal B$), $Y=PY'$, donc $PY'=APX'$ et $Y'=P^{-1}APX'$. Même rang : $P$ inversible ne change pas le rang ; même trace : $\operatorname{tr}(P^{-1}AP)=\operatorname{tr}(APP^{-1})$ ; même déterminant : $\det(P^{-1})\det A\det P$ (multiplicativité). ∎</details>
<div class="exm"><b>Exemple 2.</b> $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$ ; la base $\big((1,0),(1,1)\big)$ est formée de vecteurs propres ($A(1,0)=1\cdot(1,0)$ et $A(1,1)=3\cdot(1,1)$). Avec $P=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $P^{-1}AP=\begin{pmatrix}1&0\\0&3\end{pmatrix}=D$, donc $A^n=PD^nP^{-1}=\begin{pmatrix}1&3^n-1\\0&3^n\end{pmatrix}$. <em>Contrôle :</em> $n=2$ : $A^2=\begin{pmatrix}1&8\\0&9\end{pmatrix}$ ✓ ($3^2-1=8$).</div>

<h2 class="pc-th" id="m3">3. Systèmes linéaires</h2>
<div class="th"><b>Théorème 6 (pivot de Gauss).</b> Les opérations élémentaires sur les lignes ($L_i\leftarrow\lambda L_i$ avec $\lambda\ne0$ ; $L_i\leftarrow L_i+\mu L_j$ ; $L_i\leftrightarrow L_j$) transforment un système en un système <b>équivalent</b> et ne modifient pas le rang de la matrice. Tout système $AX=B$ se ramène à un système échelonné. Si $A$ est inversible, $X=A^{-1}B$ est l'unique solution ; pour calculer $A^{-1}$ on applique les mêmes opérations à $(A\,|\,I)$ jusqu'à obtenir $(I\,|\,A^{-1})$.</div>
<details class="pf"><summary>Preuve</summary>Chaque opération élémentaire est la multiplication à gauche par une matrice inversible (matrice élémentaire) : $AX=B\iff EAX=EB$. Si les opérations ramènent $A$ à $I$ avec $E_k\cdots E_1A=I$, alors $E_k\cdots E_1=A^{-1}$ et appliquées à $I$ elles donnent $A^{-1}$. ∎</details>
<div class="th"><b>Théorème 7 (structure des solutions).</b> L'ensemble des solutions de $AX=0$ est un sous-espace de dimension $p-\operatorname{rg}A$ ($p$ = nombre d'inconnues). $AX=B$ est <b>compatible</b> ssi $B\in\operatorname{Im}A$ ($\operatorname{rg}(A|B)=\operatorname{rg}A$) ; dans ce cas l'ensemble des solutions est $X_0+\ker A$ (espace affine de dimension $p-\operatorname{rg}A$).</div>
<details class="pf"><summary>Preuve</summary>$\ker A$ est le noyau de $X\mapsto AX$ de $\mathbb K^p$ dans $\mathbb K^n$ ; théorème du rang. Si $AX_0=B$, $AX=B\iff A(X-X_0)=0$. ∎</details>
<div class="exm"><b>Exemple 3.</b> $\begin{cases}x+y+z=6\\2x-y+z=3\\x+2y-z=2\end{cases}$ : $L_2-2L_1$ : $-3y-z=-9$ ; $L_3-L_1$ : $y-2z=-4$ ; on obtient $z=3$, $y=2$, $x=1$. <em>Contrôle :</em> $1+2+3=6$, $2-2+3=3$, $1+4-3=2$ ✓. Système de rang $2$ : $\begin{cases}x+y+z=1\\x+2y+3z=2\\2x+3y+4z=3\end{cases}$ (la $3^{\rm e}$ ligne est la somme des deux premières) a pour solutions $(t,1-2t,t)$, $t\in\mathbb R$ (droite affine, $3-2=1$).</div>

<h2 class="pc-th" id="m4">4. Déterminants</h2>
<div class="th"><b>Théorème 8 (admis : existence).</b> Il existe une unique application $\det:\mathcal M_n(\mathbb K)\to\mathbb K$, <b>linéaire par rapport à chaque colonne</b>, <b>alternée</b> (nulle si deux colonnes sont égales) et valant $1$ en $I_n$. Elle vérifie : échanger deux colonnes change le signe ; ajouter à une colonne une combinaison des autres ne change rien ; $\det(A^\top)=\det A$ (donc mêmes propriétés pour les lignes) ; $\det(AB)=\det A\det B$ ; $\det(\lambda A)=\lambda^n\det A$ ; le déterminant d'une matrice <b>triangulaire</b> est le produit des termes diagonaux.</div>
<div class="th"><b>Théorème 9 (développement).</b> En développant selon la ligne $i$ : $\det A=\sum_{j=1}^n(-1)^{i+j}a_{ij}\Delta_{ij}$ où $\Delta_{ij}$ est le déterminant obtenu en supprimant la ligne $i$ et la colonne $j$. Pour $n=2$ : $\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$ ; pour $n=3$ : règle de Sarrus.</div>
<div class="th"><b>Théorème 10.</b> $A$ est inversible $\iff\det A\ne0$, et alors $\det(A^{-1})=\frac1{\det A}$. Une famille de $n$ vecteurs de $\mathbb K^n$ est une base ssi le déterminant de leurs coordonnées est non nul.</div>
<details class="pf"><summary>Preuve (inversibilité)</summary>Si $A$ est inversible, $\det A\cdot\det A^{-1}=\det I=1$ donc $\det A\ne0$. Si $A$ n'est pas inversible, ses colonnes sont liées : une colonne est combinaison des autres, et l'on obtient une colonne nulle par opérations sur les colonnes sans changer le déterminant : $\det A=0$. ∎</details>
<div class="exm"><b>Exemple 4.</b> $\begin{vmatrix}1&2&3\\4&5&6\\7&8&10\end{vmatrix}=1(50-48)-2(40-42)+3(32-35)=2+4-9=-3$. Vandermonde : $\begin{vmatrix}1&1&1\\1&2&3\\1&4&9\end{vmatrix}=(2-1)(3-1)(3-2)=2$. <em>Contrôle :</em> opérations sur les colonnes $C_2-C_1,C_3-C_1$ pour la première : $\begin{vmatrix}1&1&2\\4&1&2\\7&1&3\end{vmatrix}=-3$ ✓.</div>

<h2 class="pc-th" id="m9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Calculer $A^n$ en devinant puis en prouvant par récurrence.</b><ol><li>Calculer $A^2,A^3,A^4$ et repérer la forme générale (coefficients polynomiaux, géométriques, de Fibonacci…).</li><li>Énoncer la conjecture $P(n)$.</li><li>Initialisation, puis hérédité en calculant $A^{n+1}=A^n\cdot A$.</li></ol><em>Exemple chiffré.</em> $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ : $A^n=\begin{pmatrix}1&n\\0&1\end{pmatrix}$ ; $\begin{pmatrix}1&n\\0&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}=\begin{pmatrix}1&n+1\\0&1\end{pmatrix}$ ✓. Pour $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$ : $A^2=2A$ et $A^n=2^{n-1}A$ ; $A^5=16A$.<br><em>À éviter.</em> Conclure d'après les trois premières valeurs sans démonstration par récurrence.</div>
<div class="meth"><b>Méthode 2 — $A^n$ par le binôme ($A=\lambda I+N$ avec $N$ nilpotente).</b><ol><li>Écrire $A=\lambda I+N$ avec $N^p=0$.</li><li>$\lambda I$ commute avec $N$ : $A^n=\sum_{k<p}\binom nk\lambda^{n-k}N^k$ (somme finie).</li><li>Calculer les puissances de $N$ une fois pour toutes.</li></ol><em>Exemple chiffré.</em> $A=\begin{pmatrix}2&1&0\\0&2&1\\0&0&2\end{pmatrix}=2I+N$, $N^3=0$ : $A^n=2^nI+n2^{n-1}N+\binom n22^{n-2}N^2$. Pour $n=4$ : $A^4=16I+32N+24N^2$, coefficient en haut à droite $24$ (car $N^2$ n'a que $E_{13}$). Contrôle : calcul direct de $A^4$ ✓.<br><em>À éviter.</em> Utiliser le binôme sans vérifier que les deux matrices commutent.</div>
<div class="meth"><b>Méthode 3 — $A^n$ par un polynôme annulateur (reste de division).</b><ol><li>Trouver $Q$ avec $Q(A)=0$ (Cayley-Hamilton $2\times2$, ou relation évidente $A^2=\dots$).</li><li>Diviser $X^n$ par $Q$ : $X^n=Q\cdot S+R$ avec $\deg R<\deg Q$ ; alors $A^n=R(A)$.</li><li>Déterminer $R$ en évaluant en les racines de $Q$.</li></ol><em>Exemple chiffré.</em> $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, $Q=X^2-5X-2$ (Exemple 1) : $A^3=27A+10I$ ; $A^4=A\cdot A^3=27A^2+10A=27(5A+2I)+10A=145A+54I$. <em>Contrôle :</em> $A^4=\begin{pmatrix}199&290\\435&634\end{pmatrix}$ et $145\cdot1+54=199$ ✓.<br><em>À éviter.</em> Oublier que $Q(A)$ est une matrice : le terme constant est $-2I$, pas $-2$.</div>
<div class="meth"><b>Méthode 4 — Inverser une matrice par le pivot de Gauss.</b><ol><li>Former $(A\,|\,I)$.</li><li>Opérations sur les lignes pour obtenir $I$ à gauche ; si une ligne nulle apparaît, $A$ n'est pas inversible.</li><li>Lire $A^{-1}$ à droite ; contrôler $AA^{-1}=I$.</li></ol><em>Exemple chiffré.</em> $B=\begin{pmatrix}1&2&0\\0&1&1\\1&0&1\end{pmatrix}$ : $\det B=1(1-0)-2(0-1)+0=3$ et $B^{-1}=\frac13\begin{pmatrix}1&-2&2\\1&1&-1\\-1&2&1\end{pmatrix}$ ; contrôle : première ligne de $BB^{-1}$ : $\frac13(1\cdot1+2\cdot1,\ 1(-2)+2\cdot1,\ 1\cdot2+2(-1))=(1,0,0)$ ✓.<br><em>À éviter.</em> Mélanger opérations sur lignes et sur colonnes dans un même calcul.</div>
<div class="meth"><b>Méthode 5 — Montrer qu'une matrice est inversible et trouver l'inverse sans calcul.</b><ol><li>Chercher un polynôme annulateur $a_0I+a_1A+\dots+a_pA^p=0$ avec $a_0\ne0$.</li><li>Alors $A\cdot\big(-\frac1{a_0}(a_1I+\dots+a_pA^{p-1})\big)=I$.</li><li>Ou montrer $\ker A=\{0\}$ (système homogène).</li></ol><em>Exemple chiffré.</em> $A=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$, $N=A-I$, $N^3=0$ : $A^{-1}=I-N+N^2=\begin{pmatrix}1&-1&1\\0&1&-1\\0&0&1\end{pmatrix}$ (car $(I+N)(I-N+N^2)=I+N^3=I$) ✓.<br><em>À éviter.</em> Conclure à l'inversibilité d'après $\det=0$ ou $a_0=0$.</div>
<div class="meth"><b>Méthode 6 — Résoudre un système linéaire (pivot, discussion d'un paramètre).</b><ol><li>Choisir comme pivot un coefficient non nul (un $1$ si possible).</li><li>Échelonner ; compter les pivots : $\operatorname{rg}$.</li><li>Système compatible ? Si oui, nombre de paramètres libres $=p-\operatorname{rg}$.</li><li>Avec un paramètre $a$ : discuter les valeurs qui annulent un pivot.</li></ol><em>Exemple chiffré.</em> $\begin{cases}ax+y=1\\x+ay=1\end{cases}$ : déterminant $a^2-1$. Si $a\ne\pm1$ : $x=y=\frac1{a+1}$ ; si $a=1$ : $x+y=1$ (droite de solutions) ; si $a=-1$ : $-x+y=1$ et $x-y=1$ incompatibles (aucune solution). Contrôle $a=2$ : $x=y=\frac13$ : $\frac23+\frac13=1$ ✓.<br><em>À éviter.</em> Diviser par un paramètre sans le discuter.</div>
<div class="meth"><b>Méthode 7 — Calculer le rang d'une matrice.</b><ol><li>Opérations élémentaires (lignes ou colonnes) jusqu'à une forme échelonnée.</li><li>Rang = nombre de lignes (ou colonnes) non nulles / de pivots.</li><li>Contrôle : $\operatorname{rg}\le\min(n,p)$ et $\operatorname{rg}A=\operatorname{rg}A^\top$.</li></ol><em>Exemple chiffré.</em> $\begin{pmatrix}1&2&3\\2&4&6\\1&0&1\end{pmatrix}$ : $L_2-2L_1=0$ : rang $2$ (les deux lignes non nulles $L_1,L_3$ sont indépendantes). $\begin{pmatrix}1&2&3\\4&5&6\\7&8&9\end{pmatrix}$ : $L_3=2L_2-L_1$ : rang $2$.<br><em>À éviter.</em> Compter les lignes non nulles avant de réduire.</div>
<div class="meth"><b>Méthode 8 — Changement de base pour calculer $A^n$ ou simplifier un endomorphisme.</b><ol><li>Chercher des vecteurs $e'_j$ tels que $f(e'_j)$ soit simple (vecteurs propres, base adaptée à $\ker\oplus\operatorname{Im}$).</li><li>Écrire $P$ (colonnes $e'_j$) et calculer $P^{-1}$ ; $A'=P^{-1}AP$.</li><li>$A^n=PA'^nP^{-1}$.</li></ol><em>Exemple chiffré.</em> $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$, $P=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ : $A'=\mathrm{diag}(1,3)$, $A^n=\begin{pmatrix}1&3^n-1\\0&3^n\end{pmatrix}$ (Exemple 2) ; $A^3=\begin{pmatrix}1&26\\0&27\end{pmatrix}$ ✓.<br><em>À éviter.</em> Écrire $P^{-1}AP$ avec $P$ de lignes et non de colonnes.</div>
<div class="meth"><b>Méthode 9 — Calculer un déterminant.</b><ol><li>Simplifier par opérations sur les lignes/colonnes (ne changent rien pour $L_i\leftarrow L_i+\mu L_j$ ; changent le signe pour un échange).</li><li>Faire apparaître une ligne ou colonne avec beaucoup de zéros et développer.</li><li>Pour une matrice par blocs ou triangulaire : produit des termes diagonaux.</li></ol><em>Exemple chiffré.</em> $\begin{vmatrix}1&2&3\\4&5&6\\7&8&10\end{vmatrix}=-3$ (Exemple 4). $\begin{vmatrix}2&1&0\\1&2&1\\0&1&2\end{vmatrix}=2(4-1)-1(2-0)=4$ ; la matrice $\big(\min(i,j)\big)_{i,j\le4}$ a pour déterminant $1$.<br><em>À éviter.</em> $\det(A+B)=\det A+\det B$ ; $\det(\lambda A)=\lambda\det A$ ($\lambda^n$ en réalité).</div>
<div class="meth"><b>Méthode 10 — Utiliser la trace et les matrices qui commutent.</b><ol><li>$\operatorname{tr}(AB)=\operatorname{tr}(BA)$ ; la trace est linéaire et invariante par similitude.</li><li>Pour montrer qu'une équation matricielle est impossible : prendre la trace.</li><li>Les matrices qui commutent avec <b>toutes</b> les autres sont les matrices scalaires $\lambda I$.</li></ol><em>Exemple chiffré.</em> Il n'existe pas $A,B$ avec $AB-BA=I_n$ : $\operatorname{tr}(AB-BA)=0\ne n=\operatorname{tr}I_n$. Pour $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, $B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ : $\operatorname{tr}(AB)=2+3=5$, $\operatorname{tr}(BA)=3+2=5$ ✓.<br><em>À éviter.</em> Prendre la trace d'un produit en disant $\operatorname{tr}(AB)=\operatorname{tr}A\operatorname{tr}B$.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>$A^n$ en général</td><td>conjecture + récurrence, binôme, polynôme annulateur, changement de base (Méthodes 1, 2, 3, 8)</td></tr>
<tr><td>l'inverse de $A$</td><td>Gauss, polynôme annulateur, formule $2\times2$ (Méthodes 4, 5)</td></tr>
<tr><td>résoudre $AX=B$, discuter un paramètre</td><td>pivot (Méthode 6)</td></tr>
<tr><td>le rang, noyau, image</td><td>échelonnement (Méthode 7)</td></tr>
<tr><td>un déterminant</td><td>opérations puis développement (Méthode 9)</td></tr>
<tr><td>une équation matricielle (existence)</td><td>trace, déterminant, rang (Méthode 10)</td></tr>
<tr><td>une matrice simple dans une autre base</td><td>$P^{-1}AP$ (Méthode 8)</td></tr>
</tbody></table>

<h2 class="pc-th" id="m5">5. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Puissances d'une matrice de rang $1$</h3><p>Soit $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$. Calculer $A^n$.</p>
<details><summary>Solution</summary><div>$A^2=\begin{pmatrix}2&2\\2&2\end{pmatrix}=2A$, donc par récurrence $A^n=2^{n-1}A$ ($n\ge1$). Contrôle : $A^3=A\cdot2A=4A$ ✓ et $2^{3-1}=4$.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Inverse d'une matrice unipotente</h3><p>Calculer l'inverse de $A=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$ puis $A^n$.</p>
<details><summary>Solution</summary><div>$A=I+N$ avec $N^3=0$ : $A^{-1}=I-N+N^2=\begin{pmatrix}1&-1&1\\0&1&-1\\0&0&1\end{pmatrix}$ et $A^n=I+nN+\binom n2N^2=\begin{pmatrix}1&n&\binom n2\\0&1&n\\0&0&1\end{pmatrix}$. Contrôle : $n=3$ : coefficient $\binom32=3$ ; $A^3$ calculé directement ✓.</div></details></div>
<div class="pc-ex"><h3><span>3</span>Discussion d'un système</h3><p>Résoudre $\begin{cases}ax+y=1\\x+ay=1\end{cases}$ selon $a\in\mathbb R$.</p>
<details><summary>Solution</summary><div>Voir Méthode 6. Pour $a\ne\pm1$ : $\big(\frac1{a+1},\frac1{a+1}\big)$ ; $a=1$ : $\{(x,1-x)\}$ ; $a=-1$ : $\varnothing$.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>4</span>Un projecteur a pour rang sa trace</h3><p>Soit $A\in\mathcal M_n(\mathbb R)$ avec $A^2=A$. Montrer que $\operatorname{tr}A=\operatorname{rg}A$.</p>
<details><summary>Solution</summary><div>$\mathbb R^n=\ker A\oplus\operatorname{Im}A$ (Chapitre « Espaces vectoriels », Proposition 10). Dans une base adaptée ($r=\operatorname{rg}A$ vecteurs de $\operatorname{Im}A$, fixés par $A$, puis $n-r$ vecteurs de $\ker A$) la matrice de $A$ est $\begin{pmatrix}I_r&0\\0&0\end{pmatrix}$, de trace $r$. Comme la trace est invariante par similitude, $\operatorname{tr}A=r$ ✓. Contrôle : $A=\begin{pmatrix}2&-2\\1&-1\end{pmatrix}$ : $\operatorname{tr}A=1=\operatorname{rg}A$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Matrice $\big(\min(i,j)\big)$</h3><p>Calculer $\det M_n$ où $M_n=\big(\min(i,j)\big)_{1\le i,j\le n}$.</p>
<details><summary>Solution</summary><div>$M_n$ a pour première ligne $(1,\dots,1)$ et $\min(i,j)-\min(i-1,j)=\mathbf 1_{j\ge i}$. En faisant $L_i\leftarrow L_i-L_{i-1}$ successivement pour $i=n,n-1,\dots,2$ (opérations qui ne modifient pas le déterminant), on obtient la matrice triangulaire supérieure dont les lignes sont $(0,\dots,0,1,\dots,1)$ : $\det M_n=1$. Contrôle : $n=3$ : $\begin{vmatrix}1&1&1\\1&2&2\\1&2&3\end{vmatrix}=1(6-4)-1(3-2)+1(2-2)=1$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>6</span>Fibonacci et déterminant</h3><p>Soit $F_n$ la suite de Fibonacci ($F_0=0$, $F_1=1$). Montrer que $\begin{pmatrix}1&1\\1&0\end{pmatrix}^n=\begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}$ et en déduire $F_{n+1}F_{n-1}-F_n^2=(-1)^n$.</p>
<details><summary>Solution</summary><div>Récurrence : $\begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}\begin{pmatrix}1&1\\1&0\end{pmatrix}=\begin{pmatrix}F_{n+1}+F_n&F_{n+1}\\F_n+F_{n-1}&F_n\end{pmatrix}=\begin{pmatrix}F_{n+2}&F_{n+1}\\F_{n+1}&F_n\end{pmatrix}$. Le déterminant de la puissance est $\det(A)^n=(-1)^n$ (car $\det A=-1$), d'où l'identité de Cassini. Contrôle : $n=10$ : $F_{11}F_9-F_{10}^2=89\cdot34-55^2=3026-3025=1=(-1)^{10}$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>7</span>Commutant d'une matrice</h3><p>Soit $A\in\mathcal M_n(\mathbb R)$ qui commute avec toute matrice de $\mathcal M_n(\mathbb R)$. Montrer que $A=\lambda I_n$.</p>
<details><summary>Solution</summary><div>Soit $E_{ij}$ la matrice élémentaire (un $1$ en position $(i,j)$). $AE_{ij}$ a pour $j$-ème colonne la $i$-ème colonne de $A$, les autres nulles ; $E_{ij}A$ a pour $i$-ème ligne la $j$-ème ligne de $A$. L'égalité $AE_{ij}=E_{ij}A$ donne, en comparant les coefficients : pour $k\ne i$, $a_{ki}=0$ (colonne $j$, ligne $k$) ; $a_{ii}=a_{jj}$. Donc $A$ est diagonale à coefficients tous égaux : $A=\lambda I_n$ ✓. Contrôle $n=2$ : $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ commutant avec $E_{12}$ force $c=0$, $a=d$, et avec $E_{21}$ force $b=0$ ✓.</div></details></div>

<h2 class="pc-th" id="mp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$AB=BA$ en général</td><td>Faux. D'où : $(A+B)^2=A^2+AB+BA+B^2$, et le binôme n'est valable que si $AB=BA$.</td></tr>
<tr><td>$AB=0\Rightarrow A=0$ ou $B=0$</td><td>Faux : $\begin{pmatrix}0&1\\0&0\end{pmatrix}^2=0$. Les matrices ne forment pas un anneau intègre.</td></tr>
<tr><td>$A^2=I\Rightarrow A=\pm I$</td><td>Faux : symétries, $\begin{pmatrix}0&1\\1&0\end{pmatrix}$.</td></tr>
<tr><td>$(AB)^{-1}=A^{-1}B^{-1}$</td><td>$(AB)^{-1}=B^{-1}A^{-1}$ (ordre inversé) ; de même pour la transposée.</td></tr>
<tr><td>$\det(A+B)=\det A+\det B$</td><td>Faux. Seul $\det(AB)=\det A\det B$ ; et $\det(\lambda A)=\lambda^n\det A$.</td></tr>
<tr><td>Pivot : multiplier une ligne par $0$ ou échanger sans signe</td><td>$L_i\leftarrow\lambda L_i$ avec $\lambda\ne0$ ; $L_i\leftrightarrow L_j$ change le signe du déterminant.</td></tr>
<tr><td>Un système $n\times n$ a toujours une unique solution</td><td>Seulement si $A$ est inversible ; sinon aucune ou une infinité.</td></tr>
<tr><td>$\operatorname{tr}(AB)=\operatorname{tr}A\operatorname{tr}B$</td><td>Faux ; $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ seulement (et $\operatorname{tr}(ABC)\ne\operatorname{tr}(ACB)$ en général).</td></tr>
<tr><td>Changement de base : $A'=PAP^{-1}$ ou $P^{-1}AP$ avec $P$ de lignes</td><td>$A'=P^{-1}AP$ où $P$ a pour colonnes les <em>nouveaux</em> vecteurs écrits dans l'ancienne base.</td></tr>
<tr><td>Rang : nombre de lignes non nulles sans réduire</td><td>Rang = pivots après échelonnement (ou dimension de l'espace engendré par les colonnes).</td></tr>
</tbody></table>

<h2 class="pc-th" id="m6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>$\operatorname{tr}(AB)=\operatorname{tr}(BA)$ ; $(AB)^{-1}=B^{-1}A^{-1}$ ; binôme pour des matrices qui commutent.</li>
<li>Inversibilité $\iff\ker A=\{0\}\iff\operatorname{rg}=n$ (théorème du rang) ; formule de l'inverse $2\times2$.</li>
<li>Matrice d'une application linéaire ; formule de changement de base $A'=P^{-1}AP$.</li>
<li>Pivot de Gauss : système, rang, inverse ; structure des solutions $X_0+\ker A$.</li>
<li>Calcul de $A^n$ : récurrence, binôme avec $N$ nilpotente, polynôme annulateur, changement de base.</li>
<li>Déterminant : opérations, développement, $\det\ne0\iff$ inversible, Vandermonde $3\times3$.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""


def verifier():
    M, I = sp.Matrix, sp.eye
    A = M([[1, 2], [3, 4]])
    # Exemple 1
    assert A**2 == 5*A + 2*I(2) and A.trace() == 5 and A.det() == -2
    Ai = (A - 5*I(2))/2; assert Ai == M([[-2, 1], [sp.Rational(3, 2), -sp.Rational(1, 2)]]) and A*Ai == I(2) and A.inv() == Ai
    assert A**3 == 27*A + 10*I(2) == M([[37, 54], [81, 118]])
    # Méthode 3 : A^4
    assert A**4 == 145*A + 54*I(2) == M([[199, 290], [435, 634]])
    # Exemple 2 / Méthode 8
    B = M([[1, 2], [0, 3]]); P = M([[1, 1], [0, 1]])
    assert P.inv()*B*P == sp.diag(1, 3) and B*M([1, 0]) == M([1, 0]) and B*M([1, 1]) == 3*M([1, 1])
    for n in range(1, 8): assert B**n == M([[1, 3**n - 1], [0, 3**n]])
    assert B**2 == M([[1, 8], [0, 9]]) and B**3 == M([[1, 26], [0, 27]])
    # Exemple 3
    S = M([[1, 1, 1], [2, -1, 1], [1, 2, -1]]); assert S.solve(M([6, 3, 2])) == M([1, 2, 3])
    assert 1 + 2 + 3 == 6 and 2 - 2 + 3 == 3 and 1 + 4 - 3 == 2
    t = sp.symbols('t'); S2 = M([[1, 1, 1], [1, 2, 3], [2, 3, 4]]); assert S2*M([t, 1 - 2*t, t]) == M([1, 2, 3]) and S2.rank() == 2
    # Exemple 4
    assert M([[1, 2, 3], [4, 5, 6], [7, 8, 10]]).det() == -3 and M([[1, 1, 1], [1, 2, 3], [1, 4, 9]]).det() == 2 == (2 - 1)*(3 - 1)*(3 - 2)
    assert M([[1, 1, 2], [4, 1, 2], [7, 1, 3]]).det() == -3
    # Méthode 1
    N = M([[1, 1], [0, 1]]); assert all(N**n == M([[1, n], [0, 1]]) for n in range(1, 9))
    J = M([[1, 1], [1, 1]]); assert J**2 == 2*J and J**5 == 16*J and all(J**n == 2**(n - 1)*J for n in range(1, 9))
    # Méthode 2
    A3 = M([[2, 1, 0], [0, 2, 1], [0, 0, 2]]); Nn = A3 - 2*I(3); assert Nn**3 == sp.zeros(3) and Nn**2 == M([[0, 0, 1], [0, 0, 0], [0, 0, 0]])
    for n in range(1, 8): assert A3**n == 2**n*I(3) + n*2**(n - 1)*Nn + sp.binomial(n, 2)*2**(n - 2)*Nn**2 if n >= 2 else True
    assert (A3**4)[0, 2] == 24 and (A3**4)[0, 1] == 32
    # Méthode 4
    Bm = M([[1, 2, 0], [0, 1, 1], [1, 0, 1]]); assert Bm.det() == 3 and Bm.inv() == M([[1, -2, 2], [1, 1, -1], [-1, 2, 1]])/3
    assert (Bm*Bm.inv())[0, :] == M([[1, 0, 0]])
    # Méthode 5 / Exercice 2
    U = M([[1, 1, 0], [0, 1, 1], [0, 0, 1]]); Nu = U - I(3); assert Nu**3 == sp.zeros(3)
    assert U.inv() == I(3) - Nu + Nu**2 == M([[1, -1, 1], [0, 1, -1], [0, 0, 1]])
    for n in range(1, 8): assert U**n == M([[1, n, sp.binomial(n, 2)], [0, 1, n], [0, 0, 1]])
    # Méthode 6 : ax + y = 1, x + ay = 1
    a = sp.symbols('a'); Sa = M([[a, 1], [1, a]]); assert Sa.det() == a**2 - 1
    assert sp.simplify(Sa.inv()*M([1, 1]) - M([1/(a + 1), 1/(a + 1)])) == M([0, 0])
    assert M([[1, 1], [1, 1]]).rank() == 1 and M([[-1, 1, 1], [1, -1, 1]]).rank() == 2 and sp.Rational(1, 3) + sp.Rational(1, 3) == sp.Rational(2, 3)
    assert M([[2, 1], [1, 2]]).solve(M([1, 1])) == M([sp.Rational(1, 3), sp.Rational(1, 3)]) and 2*sp.Rational(1, 3)*1 + sp.Rational(1, 3) == 1
    # Méthode 7
    assert M([[1, 2, 3], [2, 4, 6], [1, 0, 1]]).rank() == 2 and M([[1, 2, 3], [4, 5, 6], [7, 8, 9]]).rank() == 2
    assert M([[1, 2, 3], [4, 5, 6], [7, 8, 9]]).row(2) == 2*M([[1, 2, 3], [4, 5, 6]]).row(1) - M([[1, 2, 3], [4, 5, 6]]).row(0)
    # Méthode 9
    assert M([[2, 1, 0], [1, 2, 1], [0, 1, 2]]).det() == 4 == 2*(4 - 1) - 1*(2 - 0)
    Mn = lambda n: M(n, n, lambda i, j: min(i, j) + 1); assert all(Mn(n).det() == 1 for n in range(1, 9))
    assert M([[1, 1, 1], [1, 2, 2], [1, 2, 3]]).det() == 1
    # Méthode 10
    A2 = M([[1, 2], [3, 4]]); B2 = M([[0, 1], [1, 0]]); assert (A2*B2).trace() == 5 == (B2*A2).trace() and (A2*B2).trace() != A2.trace()*B2.trace()
    random.seed(3)
    for _ in range(20):
        X = M(4, 4, lambda i, j: random.randint(-3, 3)); Y = M(4, 4, lambda i, j: random.randint(-3, 3)); assert (X*Y).trace() == (Y*X).trace() and (X*Y - Y*X).trace() == 0
        assert (X*Y).det() == X.det()*Y.det() and (2*X).det() == 16*X.det() and X.T.det() == X.det()
    # Exercice 4 : projecteur
    Pm = M([[2, -2], [1, -1]]); assert Pm*Pm == Pm and Pm.trace() == Pm.rank() == 1
    # Exercice 6 : Fibonacci
    F = [0, 1]
    for _ in range(40): F.append(F[-1] + F[-2])
    Q = M([[1, 1], [1, 0]]); assert all(Q**n == M([[F[n + 1], F[n]], [F[n], F[n - 1]]]) for n in range(1, 25))
    assert all(F[n + 1]*F[n - 1] - F[n]**2 == (-1)**n for n in range(1, 30)) and 89*34 - 55**2 == 1
    # Exercice 7 : E_ij
    E12 = M([[0, 1], [0, 0]]); E21 = M([[0, 0], [1, 0]]); b, c, d, aa = sp.symbols('b c d aa'); Z = M([[aa, b], [c, d]])
    assert Z*E12 - E12*Z == M([[-c, aa - d], [0, c]]) and Z*E21 - E21*Z == M([[b, 0], [d - aa, -b]])
    # pièges
    assert M([[0, 1], [0, 0]])**2 == sp.zeros(2) and M([[0, 1], [1, 0]])**2 == I(2) and (A + A.T).det() != A.det() + A.T.det()
    Ba = M([[1, 1], [0, 1]]); assert ((A*Ba).inv() == Ba.inv()*A.inv()) and ((A*Ba).inv() != A.inv()*Ba.inv())
