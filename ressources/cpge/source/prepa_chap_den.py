# Cours CPGE « Dénombrement » (MPSI / PCSI), KaTeX, verifier() (brute force + math.comb) à chaque build.
import itertools
import math
from math import comb, factorial

ID, TITRE, AN = "den", "Dénombrement", 1
RESUME = "Cardinaux, listes, arrangements, combinaisons, double comptage, Vandermonde, formule du crible, dérangements, surjections, étoiles et barres. Preuves, 10 méthodes, pièges, exercices niveau grandes prépas."
PLAN = [("n1", "Cardinaux et modèles de base"), ("n2", "Coefficients binomiaux"), ("n3", "Crible et dénombrements classiques"),
        ("n9", "Méthodes"), ("n5", "Exercices et série grandes prépas"), ("np", "⚠ Pièges classiques"), ("n6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $|A\cup B|=|A|+|B|-|A\cap B|$, $|A\times B|=|A||B|$, $|\mathcal P(E)|=2^n$, $|F^E|=|F|^{|E|}$. Listes $n^p$ ; arrangements $A_n^p=\frac{n!}{(n-p)!}$ ; combinaisons $\binom np=\frac{n!}{p!(n-p)!}$ ; Pascal, Vandermonde ; crible de Poincaré ; dérangements $D_n=n!\sum_{k\le n}\frac{(-1)^k}{k!}$ ; solutions de $x_1+\dots+x_k=n$ en entiers $\ge0$ : $\binom{n+k-1}{k-1}$.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="n1">1. Cardinaux et modèles de base</h2>
<div class="th"><b>Proposition 1.</b> Pour $A,B$ finis : (i) $|A\cup B|=|A|+|B|-|A\cap B|$ ; (ii) $|A\times B|=|A|\,|B|$ ; (iii) s'il existe une bijection $A\to B$ alors $|A|=|B|$ (<b>principe des bergers</b>) ; (iv) si $A\subset E$ : $|E\setminus A|=|E|-|A|$ (<b>complémentaire</b>).</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> Un ensemble $A$ est de cardinal $n$ s'il existe une bijection $\{1,\dots,n\}\to A$. On utilise le <b>principe additif</b> : si $A,B$ finis sont <i>disjoints</i>, $|A\sqcup B|=|A|+|B|$ (on numérote $A$ de $1$ à $|A|$, puis $B$ de $|A|+1$ à $|A|+|B|$).</p>
<p>(i) <b>Réunion.</b> $A=(A\setminus B)\sqcup(A\cap B)$ donc $|A\setminus B|=|A|-|A\cap B|$ ; de même $|B\setminus A|=|B|-|A\cap B|$. Or $A\cup B=(A\setminus B)\sqcup(A\cap B)\sqcup(B\setminus A)$ (réunion disjointe), d'où $|A\cup B|=|A|-|A\cap B|+|A\cap B|+|B|-|A\cap B|=|A|+|B|-|A\cap B|$.</p>
<p>(ii) <b>Produit.</b> $A\times B=\bigsqcup_{a\in A}\{a\}\times B$ (blocs deux à deux disjoints, car la première coordonnée diffère). Chaque bloc est en bijection avec $B$ par $b\mapsto(a,b)$ : il a $|B|$ éléments. Il y a $|A|$ blocs, donc $|A\times B|=|A|\cdot|B|$.</p>
<p>(iii) <b>Bergers.</b> Soient $\varphi:\{1,\dots,n\}\to A$ une bijection ($n=|A|$) et $f:A\to B$ bijective. Alors $f\circ\varphi$ est une bijection $\{1,\dots,n\}\to B$ (composée de bijections) : $|B|=n=|A|$.</p>
<p>(iv) <b>Complémentaire.</b> $A\subset E$ donne $E=A\sqcup(E\setminus A)$, donc $|E|=|A|+|E\setminus A|$. ∎</p></details>
<div class="th"><b>Théorème 2 (modèles de base).</b> Soit $E$ à $n$ éléments, $F$ à $p$ éléments.
<br>(i) <b>$p$-listes</b> (ordre, répétition) d'éléments de $E$ : $n^p$ ; applications $F\to E$ : $n^p$ ; $|\mathcal P(E)|=2^n$.
<br>(ii) <b>Arrangements</b> (ordre, sans répétition) ou injections $F\to E$ : $A_n^p=n(n-1)\cdots(n-p+1)=\frac{n!}{(n-p)!}$ ; bijections de $E$ sur $E$ (permutations) : $n!$.
<br>(iii) <b>Combinaisons</b> (sans ordre, sans répétition) : le nombre de parties à $p$ éléments de $E$ est $\binom np=\frac{n!}{p!\,(n-p)!}$ (nul si $p>n$).</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $|E|=n$, $|F|=p$ ; on s'appuie sur la proposition 1.</p>
<p>(i-a) <b>$p$-listes.</b> $E^0$ contient une seule liste (la liste vide) : $n^0=1$. Récurrence : $E^{p+1}=E^p\times E$, donc $|E^{p+1}|=|E^p|\cdot n=n^{p+1}$ (prop. 1 (ii)).</p>
<p>(i-b) <b>Applications.</b> Notons $F=\{f_1,\dots,f_p\}$. L'application $\varphi\mapsto(\varphi(f_1),\dots,\varphi(f_p))$ de l'ensemble des applications $F\to E$ dans $E^p$ est bijective (une application est déterminée par ses images, et toute liste est atteinte) : il y en a $n^p$.</p>
<p>(i-c) <b>Parties.</b> $A\mapsto\mathbf 1_A$ est une bijection de $\mathcal P(E)$ sur les applications $E\to\{0,1\}$ (réciproque : $g\mapsto g^{-1}(\{1\})$) : $|\mathcal P(E)|=2^n$.</p>
<p>(ii-a) <b>Listes sans répétition.</b> Soit $a_p$ le nombre de $p$-listes d'éléments <i>deux à deux distincts</i> de $E$. $a_0=1$. Une $(p+1)$-liste sans répétition s'obtient de façon unique en prenant une $p$-liste sans répétition $(x_1,\dots,x_p)$ puis $x_{p+1}\in E\setminus\{x_1,\dots,x_p\}$, ensemble de $n-p$ éléments (prop. 1 (iv), les $x_i$ étant distincts) ; donc $a_{p+1}=a_p\,(n-p)$ pour $p<n$ (et $a_{p+1}=0$ si $p\ge n$). Ainsi $a_p=n(n-1)\cdots(n-p+1)=\frac{n!}{(n-p)!}$ pour $p\le n$, et $a_p=0$ pour $p>n$. Une application $F\to E$ est injective si et seulement si la liste de ses images est sans répétition : il y a $A_n^p=a_p$ injections.</p>
<p>(ii-b) <b>Permutations.</b> Une injection $E\to E$ a une image de $n$ éléments, donc $|E\setminus\operatorname{Im}|=0$ : elle est surjective, donc bijective. Les bijections de $E$ sont donc les injections $E\to E$ : $A_n^n=n!$.</p>
<p>(iii) <b>Combinaisons.</b> Soit $0\le p\le n$ et $\mathcal A$ l'ensemble des $p$-listes sans répétition de $E$ ; $|\mathcal A|=A_n^p$. À une liste on associe l'ensemble de ses termes, partie à $p$ éléments. Les images réciproques d'une partie $S$ à $p$ éléments sont les listes sans répétition dont les termes sont ceux de $S$, c'est-à-dire (avec $S$ numéroté) les bijections $\{1,\dots,p\}\to S$ : il y en a $p!$ par (ii-b). Les images réciproques partitionnent $\mathcal A$, donc $A_n^p=p!\,\binom np$ et $\binom np=\frac{n!}{p!\,(n-p)!}$. Si $p>n$, il n'existe aucune liste sans répétition de $p$ éléments, donc aucune partie à $p$ éléments : $\binom np=0$. ∎</p></details>
<div class="exm"><b>Exemple 1.</b> Mains de $5$ cartes dans un jeu de $32$ : $\binom{32}5=201\,376$ ; exactement $2$ as : $\binom42\binom{28}3=6\cdot3276=19\,656$ ; au moins un as : $\binom{32}5-\binom{28}5=201\,376-98\,280=103\,096$ (complémentaire). Anagrammes de ANANAS : $\frac{6!}{3!\,2!}=60$ (on place les $3$ A parmi $6$ positions : $\binom63=20$, puis les $2$ N parmi $3$ restantes : $\binom32=3$, soit $60$).</div>

<h2 class="pc-th" id="n2">2. Coefficients binomiaux</h2>
<div class="th"><b>Théorème 3.</b> (i) Symétrie : $\binom np=\binom n{n-p}$. (ii) <b>Pascal</b> : $\binom np=\binom{n-1}p+\binom{n-1}{p-1}$ ($n\ge1$). (iii) <b>Formule du capitaine</b> : $p\binom np=n\binom{n-1}{p-1}$ ($p\ge1$). (iv) <b>Binôme</b> : $(a+b)^n=\sum_{k=0}^n\binom nka^kb^{n-k}$. (v) <b>Vandermonde</b> : $\sum_{k=0}^p\binom mk\binom n{p-k}=\binom{m+n}p$. (vi) <b>Hockey-stick</b> : $\sum_{k=p}^n\binom kp=\binom{n+1}{p+1}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Convention.</b> $\binom np$ est le nombre de parties à $p$ éléments d'un ensemble à $n$ éléments, et vaut $0$ si $p<0$ ou $p>n$. Les ensembles considérés sont finis.</p>
<p>(i) <b>Symétrie.</b> $S\mapsto E\setminus S$ est une bijection (c'est une involution) de l'ensemble des parties à $p$ éléments sur celui des parties à $n-p$ éléments (prop. 1 (iv)). Par le principe des bergers, $\binom np=\binom n{n-p}$.</p>
<p>(ii) <b>Pascal.</b> Soit $E=\{1,\dots,n\}$, $n\ge1$. Les parties à $p$ éléments se partagent en deux classes disjointes. Celles qui ne contiennent pas $n$ sont les parties à $p$ éléments de $\{1,\dots,n-1\}$ : $\binom{n-1}p$. Celles qui contiennent $n$ : $S\mapsto S\setminus\{n\}$ est une bijection sur les parties à $p-1$ éléments de $\{1,\dots,n-1\}$ (réciproque $T\mapsto T\cup\{n\}$) : $\binom{n-1}{p-1}$. On additionne.</p>
<p>(iii) <b>Capitaine.</b> Soit $p\ge1$. Comptons de deux façons l'ensemble $\mathcal C$ des couples $(S,c)$ avec $S$ partie à $p$ éléments de $E$ et $c\in S$. Par $S$ : $\binom np$ choix de $S$, puis $p$ choix de $c$ : $|\mathcal C|=p\binom np$. Par $c$ : $n$ choix de $c\in E$, puis $S\setminus\{c\}$ est une partie à $p-1$ éléments de $E\setminus\{c\}$ (ensemble à $n-1$ éléments), bijectivement : $|\mathcal C|=n\binom{n-1}{p-1}$. D'où l'égalité.</p>
<p>(iv) <b>Binôme.</b> Soient $a,b$ qui commutent (dans $\mathbb R$, $\mathbb C$ ou un anneau commutatif). Pour $n=0$ : $1=\binom00a^0b^0$. Si la formule est vraie au rang $n$ :<br>
$(a+b)^{n+1}=(a+b)\sum_{k=0}^n\binom nka^kb^{n-k}=\sum_{k=0}^n\binom nka^{k+1}b^{n-k}+\sum_{k=0}^n\binom nka^kb^{n+1-k}$.<br>
En posant $j=k+1$ dans la première somme : $\sum_{j=1}^{n+1}\binom n{j-1}a^jb^{n+1-j}$. Avec la convention $\binom n{-1}=\binom n{n+1}=0$, la somme totale vaut $\sum_{j=0}^{n+1}\Big[\binom n{j-1}+\binom nj\Big]a^jb^{n+1-j}=\sum_{j=0}^{n+1}\binom{n+1}ja^jb^{n+1-j}$ par (ii).</p>
<p>(v) <b>Vandermonde.</b> Soient $M,N$ disjoints, $|M|=m$, $|N|=n$, de sorte que $|M\sqcup N|=m+n$. Une partie $S$ à $p$ éléments de $M\sqcup N$ est déterminée par le couple $(S\cap M,S\cap N)$ ; si $|S\cap M|=k$, alors $|S\cap N|=p-k$. Pour $k$ fixé, $S\mapsto(S\cap M,S\cap N)$ est une bijection de ces parties sur les couples (partie à $k$ éléments de $M$, partie à $p-k$ éléments de $N$) : on en compte $\binom mk\binom n{p-k}$ (prop. 1 (ii)). On somme sur $k=0,\dots,p$ (les classes selon $k$ sont disjointes et couvrent tout) : $\binom{m+n}p=\sum_{k=0}^p\binom mk\binom n{p-k}$.</p>
<p>(vi) <b>Hockey-stick.</b> Soient $0\le p\le n$ et $\mathcal S$ l'ensemble des parties à $p+1$ éléments de $\{1,\dots,n+1\}$ ; $|\mathcal S|=\binom{n+1}{p+1}$. Classons-les selon leur plus grand élément, noté $k+1$. Alors $S\setminus\{k+1\}$ est une partie à $p$ éléments de $\{1,\dots,k\}$ (et réciproquement toute telle partie, complétée par $k+1$, convient), ce qui exige $k\ge p$ : cette classe compte $\binom kp$ parties. Avec $k$ de $p$ à $n$, $\binom{n+1}{p+1}=\sum_{k=p}^n\binom kp$. ∎</p></details>
<div class="exm"><b>Exemple 2.</b> $\sum_{k=0}^n\binom nk^2=\binom{2n}n$ (Vandermonde avec $m=n=p$ et $\binom nk=\binom n{n-k}$). $\sum_kk\binom nk=n2^{n-1}$ : par (iii), $\sum_kn\binom{n-1}{k-1}=n2^{n-1}$. Contrôle : $n=5$ : $0+5+20+30+20+5=80=5\cdot16$ ✓ ; $\sum\binom4k^2=1+16+36+16+1=70=\binom84$ ✓.</div>

<h2 class="pc-th" id="n3">3. Crible et dénombrements classiques</h2>
<div class="th"><b>Théorème 4 (formule du crible, Poincaré).</b> Pour $A_1,\dots,A_n$ finis : $\Big|\bigcup_{i=1}^nA_i\Big|=\sum_{k=1}^n(-1)^{k-1}\sum_{1\le i_1<\dots<i_k\le n}|A_{i_1}\cap\dots\cap A_{i_k}|$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $A_1,\dots,A_n$ sont des parties d'un ensemble fini $\Omega$ ; $\mathbf 1_A(x)=1$ si $x\in A$, $0$ sinon, et $|A|=\sum_{x\in\Omega}\mathbf 1_A(x)$.</p>
<p>(1) <b>Indicatrice de la réunion.</b> Pour tout $x\in\Omega$ : si $x$ n'est dans aucun $A_i$, tous les facteurs $1-\mathbf 1_{A_i}(x)$ valent $1$ et $\prod_i(1-\mathbf 1_{A_i}(x))=1$ ; si $x$ est dans au moins un $A_i$, un facteur est nul et le produit vaut $0$. Donc $\mathbf 1_{\bigcup A_i}=1-\prod_{i=1}^n(1-\mathbf 1_{A_i})$.</p>
<p>(2) <b>Développement.</b> Par distributivité, le produit de $n$ facteurs $(1-u_i)$ vaut $\sum_{I\subset\{1,\dots,n\}}(-1)^{|I|}\prod_{i\in I}u_i$ (on choisit $1$ ou $-u_i$ dans chaque facteur ; $I$ est l'ensemble des indices où l'on a choisi $-u_i$). Pour $u_i=\mathbf 1_{A_i}$ : $\prod_{i\in I}\mathbf 1_{A_i}(x)=1$ si et seulement si $x\in A_i$ pour tout $i\in I$, donc $\prod_{i\in I}\mathbf 1_{A_i}=\mathbf 1_{\bigcap_{i\in I}A_i}$ (avec $\bigcap_\varnothing=\Omega$ et indicatrice $1$).</p>
<p>(3) <b>Conclusion.</b> Le terme $I=\varnothing$ donne $1$, qui se simplifie avec le « $1$ » de (1) : $\mathbf 1_{\bigcup A_i}=\sum_{I\ne\varnothing}(-1)^{|I|-1}\mathbf 1_{\bigcap_{i\in I}A_i}$. On somme sur $x\in\Omega$ : $\big|\bigcup A_i\big|=\sum_{I\ne\varnothing}(-1)^{|I|-1}\big|\bigcap_{i\in I}A_i\big|$. En regroupant les $I$ de même cardinal $k$ (ce sont les $\{i_1<\dots<i_k\}$) on obtient la formule. ∎</p></details>
<div class="th"><b>Corollaire 5 (dérangements et surjections).</b> (i) Le nombre de permutations de $\{1,\dots,n\}$ <b>sans point fixe</b> (dérangements) est $D_n=\sum_{k=0}^n(-1)^k\binom nk(n-k)!=n!\sum_{k=0}^n\frac{(-1)^k}{k!}$. (ii) Le nombre de surjections d'un ensemble à $n$ éléments sur un ensemble à $p$ éléments est $\sum_{k=0}^p(-1)^k\binom pk(p-k)^n$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $S_n$ est l'ensemble des permutations de $\{1,\dots,n\}$ ; $|S_n|=n!$.</p>
<p>(i) <b>Dérangements.</b> Soit $A_i=\{\sigma\in S_n:\sigma(i)=i\}$ ; une permutation a au moins un point fixe si et seulement si elle est dans $\bigcup A_i$. Pour $i_1<\dots<i_k$, une permutation fixant $i_1,\dots,i_k$ est déterminée par sa restriction aux $n-k$ autres éléments, qui est une permutation de cet ensemble (bijection), donc $|A_{i_1}\cap\dots\cap A_{i_k}|=(n-k)!$, indépendamment du choix des indices. Il y a $\binom nk$ choix de $\{i_1,\dots,i_k\}$. Le crible donne $\big|\bigcup A_i\big|=\sum_{k=1}^n(-1)^{k-1}\binom nk(n-k)!$, donc $D_n=n!-\big|\bigcup A_i\big|=\sum_{k=0}^n(-1)^k\binom nk(n-k)!$ (le terme $k=0$ est $n!$). Enfin $\binom nk(n-k)!=\frac{n!}{k!}$.</p>
<p>(ii) <b>Surjections</b> ($n\ge1$). Soit $\Omega$ l'ensemble des applications $f:\{1,\dots,n\}\to\{1,\dots,p\}$ ; $|\Omega|=p^n$. Soit $A_j=\{f:j\notin\operatorname{Im}f\}$. Une application est surjective si et seulement si elle n'est dans aucun $A_j$. Pour $j_1<\dots<j_k$ : $A_{j_1}\cap\dots\cap A_{j_k}$ est l'ensemble des applications à valeurs dans $\{1,\dots,p\}\setminus\{j_1,\dots,j_k\}$ (à $p-k$ éléments), d'où $(p-k)^n$ éléments, pour $\binom pk$ choix d'indices. Le crible donne le nombre de surjections : $p^n-\big|\bigcup A_j\big|=\sum_{k=0}^p(-1)^k\binom pk(p-k)^n$. ∎</p></details>
<div class="th"><b>Proposition 6 (étoiles et barres).</b> Le nombre de solutions de $x_1+\dots+x_k=n$ en entiers $x_i\ge0$ est $\binom{n+k-1}{k-1}$ ; en entiers $x_i\ge1$, c'est $\binom{n-1}{k-1}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $k\ge1$, $n\ge0$. Soit $\mathcal S$ l'ensemble des $(x_1,\dots,x_k)\in\mathbb N^k$ de somme $n$. On construit une bijection avec l'ensemble des parties à $k-1$ éléments de $\{1,\dots,n+k-1\}$.</p>
<p>(1) <b>Application $\Phi$.</b> Pour $x\in\mathcal S$ posons $b_j=x_1+\dots+x_j+j$ ($1\le j\le k-1$). Alors $b_1=x_1+1\ge1$, $b_{j+1}-b_j=x_{j+1}+1\ge1$ (donc $b_1<\dots<b_{k-1}$), et $b_{k-1}\le n+k-1$ car $x_1+\dots+x_{k-1}\le n$. Donc $\Phi(x)=\{b_1,\dots,b_{k-1}\}$ est une partie à $k-1$ éléments de $\{1,\dots,n+k-1\}$.</p>
<p>(2) <b>Réciproque $\Psi$.</b> Soit $\{b_1<\dots<b_{k-1}\}$ une telle partie ; posons $b_0=0$, $b_k=n+k$ et $x_j=b_j-b_{j-1}-1$ pour $1\le j\le k$. Alors $x_j\ge0$ car les $b_j$ sont strictement croissants (pour $j=k$ : $b_k-b_{k-1}-1\ge n+k-(n+k-1)-1=0$), et $\sum_jx_j=b_k-b_0-k=n$. De plus $\Phi$ et $\Psi$ sont réciproques l'une de l'autre (on retrouve $x_j$ par différences des $b_j$).</p>
<p>(3) <b>Dénombrement.</b> Par le principe des bergers, $|\mathcal S|=\binom{n+k-1}{k-1}$.</p>
<p>(4) <b>Cas $x_i\ge1$.</b> $x\mapsto(x_i-1)_i$ est une bijection des solutions en entiers $\ge1$ de somme $n$ sur les solutions en entiers $\ge0$ de somme $n-k$ ; leur nombre est $\binom{(n-k)+k-1}{k-1}=\binom{n-1}{k-1}$ (et $0$ si $n<k$, pas de solution). ∎</p></details>
<div class="th"><b>Théorème 7 (principe des tiroirs).</b> Si l'on range $n$ objets dans $p$ tiroirs, l'un des tiroirs contient au moins $\big\lceil\frac np\big\rceil$ objets ; en particulier il n'y a pas d'injection d'un ensemble à $n$ éléments dans un ensemble à $p<n$ éléments.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> Soient $X$ un ensemble à $n$ éléments (les objets), $\{1,\dots,p\}$ les tiroirs ($p\ge1$) et $f:X\to\{1,\dots,p\}$ le rangement. Posons $n_j=|f^{-1}(\{j\})|$.</p>
<p>(1) <b>Somme.</b> Les $f^{-1}(\{j\})$ forment une partition de $X$, donc $\sum_{j=1}^pn_j=n$.</p>
<p>(2) <b>Tiroir plein.</b> Supposons par l'absurde que $n_j\le\lceil\frac np\rceil-1$ pour tout $j$. Comme $\lceil t\rceil<t+1$, on a $\lceil\frac np\rceil-1<\frac np$, donc $n=\sum_jn_j<p\cdot\frac np=n$ : contradiction. Il existe donc $j$ avec $n_j\ge\lceil\frac np\rceil$.</p>
<p>(3) <b>Pas d'injection.</b> Si $n>p$, alors $\frac np>1$ et $\lceil\frac np\rceil\ge2$ : un tiroir contient au moins deux objets distincts de même image, donc $f$ n'est pas injective. ∎</p></details>
<div class="exm"><b>Exemple 3.</b> $D_4=24\big(1-1+\frac12-\frac16+\frac1{24}\big)=9$ ; $D_5=120\big(\frac12-\frac16+\frac1{24}-\frac1{120}\big)=44$ ; surjections de $5$ éléments sur $3$ : $3^5-3\cdot2^5+3\cdot1=243-96+3=150$ ; solutions de $x+y+z=10$ en entiers $\ge0$ : $\binom{12}2=66$, en entiers $\ge1$ : $\binom92=36$. Entiers de $1$ à $100$ premiers avec $30$ (non divisibles par $2,3,5$) : $100-(50+33+20)+(16+10+6)-3=26$.</div>

<h2 class="pc-th" id="n9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Choisir le bon modèle (ordre ? répétition ?).</b><ol><li>L'<b>ordre</b> compte-t-il ? Les <b>répétitions</b> sont-elles autorisées ?</li><li>Ordre + répétitions : $n^p$ (listes) ; ordre sans répétition : $A_n^p$ ; sans ordre sans répétition : $\binom np$ ; sans ordre avec répétition : $\binom{n+p-1}p$ (multi-ensembles).</li><li>Ré-écrire le problème comme un <b>tirage</b> ou une <b>application</b> pour vérifier.</li></ol><em>Exemple chiffré.</em> Codes à $4$ chiffres : $10^4=10\,000$ ; à $4$ chiffres distincts : $A_{10}^4=5040$ ; une main de $4$ chiffres distincts non ordonnés : $\binom{10}4=210$ ; $4$ boules identiques dans $3$ urnes : $\binom{6}2=15$.<br><em>À éviter.</em> Compter avec ordre un tirage « simultané », ou l'inverse.</div>
<div class="meth"><b>Méthode 2 — Compter par le complémentaire.</b><ol><li>Repérer « au moins un », « au plus », « pas tous égaux ».</li><li>Compter le cas contraire (souvent un produit simple).</li><li>Soustraire du total.</li></ol><em>Exemple chiffré.</em> Entiers de $4$ chiffres (de $1000$ à $9999$, soit $9000$) contenant au moins un $7$ : $9000-8\cdot9^3=9000-5832=3168$ (premier chiffre $\ne0,7$ : $8$ choix ; les trois autres $\ne7$ : $9$ choix chacun).<br><em>À éviter.</em> Oublier la restriction « premier chiffre $\ne0$ » dans le total.</div>
<div class="meth"><b>Méthode 3 — Partitionner en cas disjoints.</b><ol><li>Découper selon un critère exhaustif (valeur d'un paramètre, position d'un élément particulier).</li><li>Vérifier que les cas sont <b>disjoints</b> et <b>couvrent tout</b>.</li><li>Additionner les cardinaux des cas ; chaque cas est un produit.</li></ol><em>Exemple chiffré.</em> Nombre de nombres pairs de $3$ chiffres distincts : terminés par $0$ : $9\cdot8=72$ ; terminés par un chiffre pair non nul ($4$ choix) : $4\cdot8\cdot8=256$ (le premier chiffre ne peut pas être $0$ ni le dernier : $8$ choix, puis $8$ pour le milieu) ; total $328$.<br><em>À éviter.</em> Compter deux fois un élément qui relève de deux cas.</div>
<div class="meth"><b>Méthode 4 — Compter avec répétition d'éléments identiques (anagrammes).</b><ol><li>Compter les mots comme si les lettres étaient distinctes : $n!$.</li><li>Diviser par $m_i!$ pour chaque lettre répétée $m_i$ fois (permutations qui ne changent pas le mot).</li><li>Ou placer les lettres groupe par groupe avec des $\binom{\cdot}{\cdot}$.</li></ol><em>Exemple chiffré.</em> MISSISSIPPI : $\frac{11!}{1!\,4!\,4!\,2!}=34\,650$ ; vérification par choix successifs : $\binom{11}4\binom74\binom32=330\cdot35\cdot3=34\,650$ ✓.<br><em>À éviter.</em> Diviser par $m_i$ au lieu de $m_i!$.</div>
<div class="meth"><b>Méthode 5 — Étoiles et barres (équations en entiers, répartitions).</b><ol><li>Traduire en solutions de $x_1+\dots+x_k=n$.</li><li>Contraintes $x_i\ge a_i$ : poser $x_i'=x_i-a_i\ge0$ pour se ramener au cas $\ge0$.</li><li>Appliquer $\binom{n'+k-1}{k-1}$ avec $n'=n-\sum a_i$.</li></ol><em>Exemple chiffré.</em> $x+y+z=10$ avec $x\ge2$, $y\ge1$, $z\ge0$ : $x'=x-2$, $y'=y-1$ : $x'+y'+z=7$, $\binom92=36$.<br><em>À éviter.</em> Oublier qu'une borne supérieure ($x_i\le b$) demande le crible.</div>
<div class="meth"><b>Méthode 6 — Double comptage.</b><ol><li>Choisir un ensemble de configurations (paires $(a,S)$, objets marqués, etc.).</li><li>Compter ces configurations de <b>deux manières</b> (en commençant par $a$, puis par $S$).</li><li>Égaler les deux résultats : on obtient une identité ou une valeur.</li></ol><em>Exemple chiffré.</em> $\sum_kk\binom nk=n2^{n-1}$ : on compte les paires (partie, élément marqué de la partie). Contrôle : $n=5$, $\sum k\binom5k=0+5+20+30+20+5=80=5\cdot16$ ✓. Poignées de main : $n$ personnes, chacune serre $m$ mains : $\frac{nm}2$ poignées.<br><em>À éviter.</em> Compter deux familles différentes.</div>
<div class="meth"><b>Méthode 7 — Formule du crible.</b><ol><li>Définir les événements $A_i$ ou les propriétés à exclure.</li><li>Calculer les cardinaux des intersections : en général, ne dépendent que de leur taille $k$.</li><li>Appliquer $\sum(-1)^{k-1}\binom nk c_k$ (ou le complémentaire).</li></ol><em>Exemple chiffré.</em> Entiers de $1$ à $100$ non divisibles par $2$, $3$ ni $5$ : $\lfloor\frac{100}{2}\rfloor=50$, $33$, $20$ ; deux à deux : $\lfloor\frac{100}6\rfloor=16$, $10$, $6$ ; trois : $\lfloor\frac{100}{30}\rfloor=3$ ; réponse $100-(50+33+20)+(16+10+6)-3=26$. Dérangements : $D_5=44$ (Exemple 3).<br><em>À éviter.</em> Oublier d'alterner les signes ; confondre le crible avec la somme des cardinaux.</div>
<div class="meth"><b>Méthode 8 — Établir une identité par bijection ou interprétation.</b><ol><li>Interpréter chaque membre comme le cardinal d'un ensemble.</li><li>Construire une bijection ou un double comptage.</li><li>Vérifier sur de petites valeurs.</li></ol><em>Exemple chiffré.</em> $\sum_{k=0}^n\binom nk^2=\binom{2n}n$ : choisir $n$ éléments parmi $2n$ répartis en deux groupes de $n$ (Vandermonde). Contrôle $n=4$ : $70=\binom84$ ✓. Hockey-stick : $\sum_{k=2}^6\binom k2=1+3+6+10+15=35=\binom73$ ✓.<br><em>À éviter.</em> Ne pas préciser l'ensemble de base : l'argument est alors invérifiable.</div>
<div class="meth"><b>Méthode 9 — Dénombrer par récurrence (relations de récurrence).</b><ol><li>Fixer la taille $n$ et chercher comment un objet de taille $n$ se ramène à un objet plus petit (dernier élément, premier élément).</li><li>Distinguer les cas disjoints (dernier symbole $0$ ou $1$, élément isolé ou apparié).</li><li>Écrire la récurrence avec ses conditions initiales et la résoudre.</li></ol><em>Exemple chiffré.</em> Mots binaires de longueur $n$ sans deux $1$ consécutifs : $u_n=u_{n-1}+u_{n-2}$ (dernier symbole $0$, ou fin « $01$ »), $u_1=2$, $u_2=3$ : $u_5=13$ (Fibonacci). Dérangements : $D_n=(n-1)(D_{n-1}+D_{n-2})$ ; $D_5=4(9+2)=44$.<br><em>À éviter.</em> Oublier les conditions initiales.</div>
<div class="meth"><b>Méthode 10 — Utiliser le principe des tiroirs.</b><ol><li>Identifier les « objets » et les « tiroirs » (classes d'équivalence naturelles : mois, restes modulo $m$, parties de plan).</li><li>Vérifier $\text{objets}>\text{tiroirs}$.</li><li>Conclure qu'un tiroir contient au moins deux objets (ou $\lceil\frac np\rceil$).</li></ol><em>Exemple chiffré.</em> Parmi $n+1$ entiers de $\{1,\dots,2n\}$, il y en a deux consécutifs (tiroirs $\{1,2\},\{3,4\},\dots$ : $n$ tiroirs, $n+1$ objets) et il y en a deux dont l'un divise l'autre (tiroir : partie impaire $m$ du nombre, $n$ valeurs possibles). Pour $n=5$ : tout choix de $6$ nombres dans $\{1,\dots,10\}$ vérifie les deux propriétés (vérifié par énumération).<br><em>À éviter.</em> Un tiroir peut rester vide : le principe donne un minimum, pas une égalité.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>combien de mots, codes, tirages</td><td>modèle ordre/répétition (Méthode 1)</td></tr>
<tr><td>« au moins un », « pas tous »</td><td>complémentaire (Méthode 2)</td></tr>
<tr><td>plusieurs cas de figure</td><td>partition en cas disjoints (Méthode 3)</td></tr>
<tr><td>lettres ou objets répétés</td><td>$\frac{n!}{\prod m_i!}$ (Méthode 4)</td></tr>
<tr><td>solutions entières d'une somme</td><td>étoiles et barres (Méthode 5)</td></tr>
<tr><td>identité sur des $\binom nk$</td><td>double comptage, Vandermonde (Méthodes 6, 8)</td></tr>
<tr><td>contraintes « au moins une des propriétés »</td><td>crible (Méthode 7)</td></tr>
<tr><td>objets construits pas à pas</td><td>récurrence (Méthode 9)</td></tr>
<tr><td>« montrer qu'il existe deux… »</td><td>tiroirs (Méthode 10)</td></tr>
</tbody></table>

<h2 class="pc-th" id="n5">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Tirage de boules</h3><p>Une urne contient $4$ boules rouges, $3$ vertes et $2$ bleues. On tire simultanément $4$ boules. Combien de tirages contiennent exactement $2$ rouges ? au moins une bleue ?</p>
<details><summary>Solution</summary><div>Exactement $2$ rouges : $\binom42\binom52=6\cdot10=60$ (les $2$ autres parmi les $5$ non rouges). Au moins une bleue : $\binom94-\binom74=126-35=91$. Contrôle par énumération ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Placement avec contrainte</h3><p>De combien de façons peut-on asseoir $5$ personnes sur $5$ chaises en ligne si deux d'entre elles, $A$ et $B$, ne veulent pas être voisines ?</p>
<details><summary>Solution</summary><div>Total $5!=120$ ; $A$ et $B$ voisins : on les colle en un bloc ($2$ ordres), qui se place parmi les $4$ « objets » : $2\cdot4!=48$. Réponse $120-48=72$. Contrôle par énumération ✓.</div></details></div>
<div class="pc-ex"><h3><span>3</span>Répartition de bonbons</h3><p>De combien de façons répartir $10$ bonbons identiques entre $4$ enfants si chacun en reçoit au moins un ? au plus $3$ ?</p>
<details><summary>Solution</summary><div>Au moins un : $\binom{9}{3}=84$. Au plus $3$ chacun : crible sur les événements $A_i=\{x_i\ge4\}$ : total $\binom{13}3=286$ ; $|A_i|=\binom{9}3=84$ (on retire $4$ bonbons à l'enfant $i$) ; $|A_i\cap A_j|=\binom53=10$ ; $|A_i\cap A_j\cap A_k|=0$ ($12>10$). D'où $286-4\cdot84+6\cdot10=286-336+60=10$ ✓ (énumération : $\{3,3,3,1\}$ et permutations : $4$, $\{3,3,2,2\}$ : $6$ ; total $10$).</div></details></div>
<div class="pc-ex"><h3><span>4</span>Surjections et partitions ★★</h3><p>Combien d'applications $f:\{1,\dots,6\}\to\{1,2,3\}$ sont surjectives ?</p>
<details><summary>Solution</summary><div>Corollaire 5 : $3^6-3\cdot2^6+3\cdot1^6=729-192+3=540$. Contrôle : $3!\cdot S(6,3)=6\cdot90=540$ où $S(6,3)=90$ (nombre de partitions en $3$ blocs non vides) ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>5</span>Une somme pondérée</h3><p>Montrer que $\sum_{k=0}^nk\binom nk^2=n\binom{2n-1}{n-1}$.</p>
<details><summary>Solution</summary><div>Pour $k\ge1$ : $k\binom nk=n\binom{n-1}{k-1}$ (formule du capitaine) et $\binom nk=\binom n{n-k}$, donc $\sum_kk\binom nk^2=n\sum_{k\ge1}\binom{n-1}{k-1}\binom n{n-k}$. Les indices en bas somment à $(k-1)+(n-k)=n-1$ : Vandermonde donne $\binom{(n-1)+n}{n-1}=\binom{2n-1}{n-1}$ ✓. Contrôle $n=4$ : $1\cdot16+2\cdot36+3\cdot16+4\cdot1=140$ et $4\binom73=4\cdot35=140$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>6</span>Nombres de Catalan par réflexion</h3><p>Soit $C_n$ le nombre de chemins de $(0,0)$ à $(n,n)$ formés de pas $(1,0)$ et $(0,1)$ qui ne passent jamais strictement au-dessus de la diagonale $y=x$. Montrer que $C_n=\binom{2n}n-\binom{2n}{n+1}=\frac1{n+1}\binom{2n}n$.</p>
<details><summary>Solution</summary><div>Les chemins de $(0,0)$ à $(n,n)$ sont au nombre de $\binom{2n}n$ (on choisit les $n$ pas horizontaux). Un chemin « mauvais » touche la droite $y=x+1$ ; en réfléchissant son début, jusqu'au premier contact, par rapport à cette droite, on obtient une bijection avec les chemins de $(-1,1)$ à $(n,n)$, dont le nombre est $\binom{2n}{n+1}$ ($n+1$ pas horizontaux et $n-1$ verticaux). D'où $C_n=\binom{2n}n-\binom{2n}{n+1}$, et $\binom{2n}{n+1}=\frac n{n+1}\binom{2n}n$ donne $C_n=\frac1{n+1}\binom{2n}n$. Contrôle : $n=4$ : $70-56=14=\frac{70}5$ ✓ ; énumération : $C_1,\dots,C_5=1,2,5,14,42$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>7</span>Équilibre d'un tirage : dérangements et crible ★★★</h3><p>Montrer que $\frac{D_n}{n!}\to e^{-1}$ et que $D_n$ est l'entier le plus proche de $\frac{n!}e$ pour $n\ge1$.</p>
<details><summary>Solution</summary><div>Par le Corollaire 5 : $\frac{D_n}{n!}=\sum_{k=0}^n\frac{(-1)^k}{k!}\to e^{-1}$. Le reste de cette série alternée vérifie $\big|\frac{D_n}{n!}-e^{-1}\big|\le\frac1{(n+1)!}$ (critère de Leibniz), donc $\big|D_n-\frac{n!}e\big|\le\frac1{n+1}<\frac12$ pour $n\ge2$ ; pour $n=1$, $D_1=0$ et $\frac1e\approx0{,}37$ : l'entier le plus proche est $0$ ✓. Contrôle : $\frac{5!}e=44{,}15$ et $D_5=44$ ; $\frac{4!}e=8{,}83$ et $D_4=9$ ✓.</div></details></div>

<h2 class="pc-th" id="np">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>Tirage simultané compté avec ordre ($A_n^p$)</td><td>Sans ordre : $\binom np$ ; avec ordre : $A_n^p=p!\binom np$.</td></tr>
<tr><td>« Au moins $2$ rouges » = choisir $2$ rouges puis le reste</td><td>Compte plusieurs fois les mains à $3$ rouges : partitionner (exactement $2$, exactement $3$, …) ou passer au complémentaire.</td></tr>
<tr><td>$|A\cup B|=|A|+|B|$</td><td>Seulement si $A\cap B=\varnothing$ ; sinon retrancher $|A\cap B|$ (et alterner dans le crible).</td></tr>
<tr><td>Anagrammes de lettres répétées : $n!$</td><td>Diviser par $m_i!$ pour chaque lettre répétée $m_i$ fois (pas par $m_i$).</td></tr>
<tr><td>$\binom{n}{p}$ avec $p>n$ « n'existe pas »</td><td>$\binom np=0$ : il n'y a aucune partie à $p$ éléments.</td></tr>
<tr><td>Étoiles et barres : $\binom{n+k}{k}$</td><td>$k$ variables $\Rightarrow$ $k-1$ barres : $\binom{n+k-1}{k-1}$ (et $x_i\ge1$ : $\binom{n-1}{k-1}$).</td></tr>
<tr><td>Un nombre de $4$ chiffres : $10^4$</td><td>Un nombre de $4$ chiffres commence par un chiffre $\ne0$ : $9\cdot10^3$ ; $10^4$ compte $0000$ à $9999$.</td></tr>
<tr><td>Le principe des tiroirs donne le nombre de tiroirs vides</td><td>Il garantit un tiroir avec <em>au moins</em> $\lceil\frac np\rceil$ objets, rien sur les autres.</td></tr>
<tr><td>$A_n^p=\binom np$</td><td>$A_n^p=p!\binom np$.</td></tr>
</tbody></table>

<h2 class="pc-th" id="n6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Démontrer $|A\cup B|$, le nombre de parties $2^n$, $A_n^p$ puis $\binom np$.</li>
<li>Pascal, formule du capitaine, binôme, Vandermonde (avec interprétation ensembliste).</li>
<li>Formule du crible par les fonctions indicatrices ; en déduire les dérangements et les surjections.</li>
<li>Étoiles et barres ; principe des tiroirs et une application ($n+1$ entiers dans $\{1,\dots,2n\}$).</li>
<li>Choisir entre complémentaire, partition en cas, double comptage, récurrence.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""


def verifier():
    # Exemple 1
    assert comb(32, 5) == 201376 and comb(4, 2)*comb(28, 3) == 19656 == 6*3276 and comb(32, 5) - comb(28, 5) == 103096 and comb(28, 5) == 98280
    assert factorial(6)//(factorial(3)*factorial(2)) == 60 and comb(6, 3)*comb(3, 2) == 60
    assert len({w for w in itertools.permutations("ANANAS")}) == 60
    # Théorème 2 / 3 : identités
    for n in range(0, 12):
        assert sum(comb(n, k) for k in range(n+1)) == 2**n and sum(comb(n, k)**2 for k in range(n+1)) == comb(2*n, n)
        assert sum(k*comb(n, k) for k in range(n+1)) == n*2**max(n-1, 0) if n else True
        assert len(list(itertools.chain.from_iterable(itertools.combinations(range(n), p) for p in range(n+1)))) == 2**n
        for p in range(0, n+1):
            assert comb(n, p) == comb(n, n-p) and (p == 0 or n == 0 or comb(n, p) == comb(n-1, p) + comb(n-1, p-1))
            assert (p == 0 or p*comb(n, p) == n*comb(n-1, p-1)) and sum(comb(k, p) for k in range(p, n+1)) == comb(n+1, p+1)
    for m in range(6):
        for n in range(6):
            for p in range(m+n+1): assert sum(comb(m, k)*comb(n, p-k) for k in range(p+1)) == comb(m+n, p)
    assert sum(k*comb(5, k) for k in range(6)) == 80 == 5*16 and sum(comb(4, k)**2 for k in range(5)) == 70 == comb(8, 4)
    # Exemple 3 : dérangements, surjections, étoiles et barres, crible
    def D(n): return sum((-1)**k*comb(n, k)*factorial(n-k) for k in range(n+1))
    assert D(4) == 9 and D(5) == 44 and all(D(n) == sum(1 for s in itertools.permutations(range(n)) if all(s[i] != i for i in range(n))) for n in range(1, 8))
    assert all(D(n) == (n-1)*(D(n-1) + D(n-2)) for n in range(2, 12))
    assert 3**5 - 3*2**5 + 3 == 150 == sum(1 for f in itertools.product(range(3), repeat=5) if len(set(f)) == 3)
    assert comb(12, 2) == 66 == sum(1 for x in range(11) for y in range(11) if x + y <= 10) and comb(9, 2) == 36
    assert sum(1 for x in range(1, 11) for y in range(1, 11) if 1 <= 10 - x - y) == 36
    assert 100 - (50 + 33 + 20) + (16 + 10 + 6) - 3 == 26 == sum(1 for k in range(1, 101) if k % 2 and k % 3 and k % 5)
    assert (100//2, 100//3, 100//5, 100//6, 100//10, 100//15, 100//30) == (50, 33, 20, 16, 10, 6, 3)
    # Méthodes
    assert 10**4 == 10000 and math.perm(10, 4) == 5040 and comb(10, 4) == 210 and comb(6, 2) == 15
    assert 9000 - 8*9**3 == 3168 == sum(1 for k in range(1000, 10000) if '7' in str(k)) and 8*9**3 == 5832
    assert 9*8 + 4*8*8 == 328 == sum(1 for a in range(100, 1000) if a % 2 == 0 and len(set(str(a))) == 3)
    assert factorial(11)//(factorial(4)*factorial(4)*factorial(2)) == 34650 == comb(11, 4)*comb(7, 4)*comb(3, 2) == 330*35*3
    assert sum(1 for x in range(2, 11) for y in range(1, 11) if 0 <= 10 - x - y) == 36 == comb(9, 2)
    assert sum(comb(k, 2) for k in range(2, 7)) == 35 == comb(7, 3) and 2**4 == 16
    u = {1: 2, 2: 3}
    for n in range(3, 8): u[n] = u[n-1] + u[n-2]
    assert u[5] == 13 == sum(1 for w in itertools.product((0, 1), repeat=5) if all(not (w[i] and w[i+1]) for i in range(4)))
    for n in range(1, 8):
        assert all(any(b - a == 1 for a, b in itertools.combinations(sorted(S), 2)) for S in itertools.combinations(range(1, 2*n+1), n+1))
        assert all(any(b % a == 0 for a, b in itertools.combinations(sorted(S), 2)) for S in itertools.combinations(range(1, 2*n+1), n+1))
    # Exercices
    boules = ['R']*4 + ['V']*3 + ['B']*2
    T = list(itertools.combinations(range(9), 4))
    assert sum(1 for t in T if sum(boules[i] == 'R' for i in t) == 2) == 60 == comb(4, 2)*comb(5, 2)
    assert sum(1 for t in T if any(boules[i] == 'B' for i in t)) == 91 == comb(9, 4) - comb(7, 4)
    assert sum(1 for p in itertools.permutations(range(5)) if abs(p.index(0) - p.index(1)) != 1) == 72 == 120 - 48
    assert sum(1 for x in itertools.product(range(1, 11), repeat=4) if sum(x) == 10) == 84 == comb(9, 3)
    assert sum(1 for x in itertools.product(range(0, 4), repeat=4) if sum(x) == 10) == 10 == comb(13, 3) - 4*comb(9, 3) + 6*comb(5, 3)
    assert comb(13, 3) == 286 and comb(9, 3) == 84 and comb(5, 3) == 10 and 286 - 336 + 60 == 10
    assert 3**6 - 3*2**6 + 3 == 540 == sum(1 for f in itertools.product(range(3), repeat=6) if len(set(f)) == 3) == 6*90
    for n in range(1, 10): assert sum(k*comb(n, k)**2 for k in range(n+1)) == n*comb(2*n-1, n-1)
    assert 1*16 + 2*36 + 3*16 + 4*1 == 140 == 4*comb(7, 3)
    def catalan(n):
        return sum(1 for w in itertools.combinations(range(2*n), n) if all(sum(1 if i in w else -1 for i in range(j)) <= 0 for j in range(2*n + 1)))
    assert [catalan(n) for n in range(1, 6)] == [1, 2, 5, 14, 42] and all(catalan(n) == comb(2*n, n) - comb(2*n, n+1) == comb(2*n, n)//(n+1) for n in range(1, 7))
    assert comb(8, 4) - comb(8, 5) == 14 == 70//5 and comb(2*4, 5) == 56
    assert all(abs(D(n) - factorial(n)/math.e) < 0.5 for n in range(2, 15)) and D(1) == 0 and abs(factorial(5)/math.e - 44.15) < 0.01 and abs(factorial(4)/math.e - 8.83) < 0.01
    assert all(abs(D(n)/factorial(n) - 1/math.e) <= 1/factorial(n+1) + 1e-15 for n in range(1, 14))
    # pièges
    assert comb(3, 5) == 0 and math.perm(5, 2) == 2*comb(5, 2) and 9*10**3 == 9000
