# Cours CPGE « Espaces vectoriels et applications linéaires » (MPSI / PCSI), KaTeX, verifier() (sympy) à chaque build.
import itertools
import math
import sympy as sp

ID, TITRE, AN = "ev", "Espaces vectoriels et applications linéaires", 1
RESUME = "Sous-espaces, familles libres/génératrices, bases, dimension finie, Grassmann, noyau/image, théorème du rang, projecteurs. Preuves, 10 méthodes, pièges, exercices niveau grandes prépas."
PLAN = [("v1", "Sous-espaces vectoriels"), ("v2", "Familles, bases, dimension"), ("v3", "Applications linéaires et rang"),
        ("v9", "Méthodes"), ("v5", "Exercices et série grandes prépas"), ("vp", "⚠ Pièges classiques"), ("v6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $F$ est un sous-espace de $E$ ssi $0\in F$ et $\lambda x+y\in F$ pour $x,y\in F$. Base = famille libre et génératrice ; en dimension $n$ : $n$ vecteurs libres (ou générateurs) forment une base. Grassmann : $\dim(F+G)=\dim F+\dim G-\dim(F\cap G)$. Théorème du rang : $\dim E=\dim\ker f+\operatorname{rg}f$. Projecteur : $p^2=p$, $E=\ker p\oplus\operatorname{Im}p$.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours. Les preuves sont exigibles. $\mathbb K=\mathbb R$ ou $\mathbb C$.</div>

<h2 class="pc-th" id="v1">1. Sous-espaces vectoriels</h2>
<div class="df"><b>Définition 1.</b> Une partie $F$ d'un $\mathbb K$-espace vectoriel $E$ est un <b>sous-espace vectoriel</b> si $0_E\in F$ et $\forall x,y\in F,\ \forall\lambda\in\mathbb K$ : $\lambda x+y\in F$. L'intersection d'une famille de sous-espaces est un sous-espace. Pour une partie $A$, $\operatorname{Vect}(A)$ est le plus petit sous-espace contenant $A$ : l'ensemble des combinaisons linéaires finies d'éléments de $A$.
<br>$F+G=\{x+y\,;\,x\in F,y\in G\}$ est un sous-espace. La somme est <b>directe</b> ($F\oplus G$) si $F\cap G=\{0\}$ ; $F$ et $G$ sont <b>supplémentaires</b> si $E=F\oplus G$, c'est-à-dire si tout $x\in E$ s'écrit de façon <b>unique</b> $x=y+z$ avec $y\in F$, $z\in G$.</div>
<div class="th"><b>Proposition 2.</b> $F+G$ est directe $\iff F\cap G=\{0\}\iff$ l'écriture de tout élément de $F+G$ est unique. Le noyau et l'image d'une application linéaire sont des sous-espaces ; une réunion $F\cup G$ est un sous-espace ssi $F\subset G$ ou $G\subset F$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $E$ est un $\mathbb K$-espace vectoriel, $F,G$ sont des sous-espaces. La somme $F+G$ est <i>directe</i> si l'écriture $x=y+z$ ($y\in F$, $z\in G$) de chaque $x\in F+G$ est unique.</p>
<p>(1) <b>$F\cap G=\{0\}\Rightarrow$ unicité.</b> Si $y+z=y'+z'$ avec $y,y'\in F$ et $z,z'\in G$, alors $y-y'=z'-z$ appartient à $F$ (sous-espace) et à $G$, donc à $F\cap G=\{0\}$ : $y=y'$ et $z=z'$.</p>
<p>(2) <b>Unicité $\Rightarrow F\cap G=\{0\}$.</b> Soit $x\in F\cap G$. Alors $x=x+0=0+x$ sont deux écritures de $x$ dans $F+G$ ; par unicité $x=0$.</p>
<p>(3) <b>Noyau et image.</b> Soit $f:E\to E'$ linéaire. $f(0)=0$, et si $x,y\in\ker f$, $\lambda\in\mathbb K$ : $f(\lambda x+y)=\lambda f(x)+f(y)=0$ ; $\ker f$ est un sous-espace. De même $0\in\operatorname{Im}f$ et $\lambda f(x)+f(y)=f(\lambda x+y)\in\operatorname{Im}f$.</p>
<p>(4) <b>Réunion.</b> ($\Leftarrow$) Si $F\subset G$, $F\cup G=G$ est un sous-espace ; de même si $G\subset F$. ($\Rightarrow$) Par contraposée : supposons $F\not\subset G$ et $G\not\subset F$ et prenons $x\in F\setminus G$, $y\in G\setminus F$. Si $x+y\in F$, alors $y=(x+y)-x\in F$, faux ; si $x+y\in G$, alors $x=(x+y)-y\in G$, faux. Donc $x+y\notin F\cup G$ alors que $x,y\in F\cup G$ : la réunion n'est pas stable par somme. ∎</p></details>
<div class="exm"><b>Exemple 1.</b> $F=\{(x,y,z)\in\mathbb R^3\,;\,x+y+z=0\}=\operatorname{Vect}\big((1,-1,0),(0,1,-1)\big)$ est un plan, et $G=\operatorname{Vect}(1,1,1)$ est un supplémentaire de $F$ (car $1+1+1=3\ne0$ : $G\cap F=\{0\}$). Décomposition de $(1,2,3)$ : $2(1,1,1)+(-1,0,1)$ avec $(-1,0,1)\in F$ ✓.</div>

<h2 class="pc-th" id="v2">2. Familles, bases, dimension</h2>
<div class="df"><b>Définition 3.</b> Une famille $(v_1,\dots,v_p)$ est <b>libre</b> si $\sum\lambda_iv_i=0\Rightarrow\lambda_1=\dots=\lambda_p=0$ ; <b>génératrice</b> si $\operatorname{Vect}(v_1,\dots,v_p)=E$ ; une <b>base</b> est une famille libre et génératrice : tout vecteur s'écrit de façon unique $\sum x_iv_i$ (<b>coordonnées</b>).</div>
<div class="th"><b>Lemme 4.</b> Si $E$ est engendré par $n$ vecteurs, toute famille de $n+1$ vecteurs de $E$ est liée.</div>
<details class="pf"><summary>Preuve</summary><p><b>Énoncé précis.</b> Soit $n\in\mathbb N$ et $E=\operatorname{Vect}(v_1,\dots,v_n)$ ($E=\{0\}$ si $n=0$). Pour tout $w_1,\dots,w_{n+1}\in E$ il existe $(\mu_1,\dots,\mu_{n+1})\ne0$ avec $\sum\mu_jw_j=0$. On procède par récurrence sur $n$.</p>
<p>(1) <b>Initialisation $n=0$.</b> $E=\{0\}$, la famille est $(w_1)=(0)$ et $1\cdot w_1=0$ est une relation non triviale.</p>
<p>(2) <b>Hérédité.</b> Soit $n\ge1$, supposons la propriété vraie pour $n-1$. Posons $E'=\operatorname{Vect}(v_1,\dots,v_{n-1})$ et écrivons $w_j=\sum_{i=1}^na_{ij}v_i$.</p>
<p>Cas A : $a_{nj}=0$ pour tout $j$. Alors tous les $w_j$ sont dans $E'$ ; en particulier $w_1,\dots,w_n$ sont $n$ vecteurs de $E'$ (engendré par $n-1$ vecteurs), donc liés par hypothèse de récurrence ; une relation non triviale entre eux est (complétée par un coefficient $0$ sur $w_{n+1}$) une relation non triviale entre $w_1,\dots,w_{n+1}$.</p>
<p>Cas B : un $a_{nj}$ est non nul ; quitte à renuméroter les $w_j$ (ce qui ne change pas la question), $a_{n,n+1}\ne0$. Pour $j\le n$, posons $w'_j=w_j-\frac{a_{nj}}{a_{n,n+1}}w_{n+1}$. Son coefficient sur $v_n$ est $a_{nj}-\frac{a_{nj}}{a_{n,n+1}}a_{n,n+1}=0$, donc $w'_j\in E'$. Par hypothèse de récurrence les $n$ vecteurs $w'_1,\dots,w'_n$ de $E'$ sont liés : $\sum_{j\le n}\mu_jw'_j=0$ avec $(\mu_j)\ne0$. En développant : $\sum_{j\le n}\mu_jw_j-\Big(\sum_{j\le n}\mu_j\frac{a_{nj}}{a_{n,n+1}}\Big)w_{n+1}=0$, relation entre $w_1,\dots,w_{n+1}$ dont les coefficients $\mu_1,\dots,\mu_n$ ne sont pas tous nuls.</p>
<p><b>Conclusion.</b> La propriété est vraie pour tout $n$. ∎</p></details>
<div class="th"><b>Théorème 5 (dimension).</b> Si $E$ est de dimension finie (engendré par une famille finie) : (i) $E$ admet une base ; de toute famille génératrice on extrait une base ; toute famille libre se complète en une base (<b>base incomplète</b>). (ii) Toutes les bases ont le même nombre d'éléments, noté $\dim E$. (iii) Si $\dim E=n$ : une famille de $n$ vecteurs est une base $\iff$ libre $\iff$ génératrice. (iv) Si $F\subset E$ est un sous-espace : $\dim F\le\dim E$ avec égalité ssi $F=E$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $E$ est engendré par une famille finie $\mathcal G$ (cas $E=\{0\}$ : la famille vide est une base ; on suppose donc $E\ne\{0\}$ quand c'est utile).</p>
<p>(i-a) <b>Extraction d'une base.</b> Parmi les sous-familles génératrices de $\mathcal G$ (il y en a : $\mathcal G$ elle-même, en nombre fini), choisissons-en une, $\mathcal B$, de cardinal minimal. Si $\mathcal B$ était liée, une relation $\sum\lambda_ib_i=0$ avec $\lambda_k\ne0$ donnerait $b_k=-\sum_{i\ne k}\frac{\lambda_i}{\lambda_k}b_i$ ; retirer $b_k$ laisserait la famille génératrice (on remplace $b_k$ par cette combinaison) avec un élément de moins : contradiction. Donc $\mathcal B$ est libre et génératrice : c'est une base.</p>
<p>(i-b) <b>Base incomplète.</b> Soit $\mathcal L$ libre. Parmi les familles libres $\mathcal L'$ telles que $\mathcal L\subset\mathcal L'\subset\mathcal L\cup\mathcal G$ (en nombre fini ; $\mathcal L$ en est une), prenons-en une de cardinal maximal. Pour $g\in\mathcal G$, si $g\notin\operatorname{Vect}(\mathcal L')$, alors $\mathcal L'\cup\{g\}$ est libre (dans $\sum\lambda_il'_i+\mu g=0$, $\mu\ne0$ donnerait $g\in\operatorname{Vect}\mathcal L'$, donc $\mu=0$ puis tous les $\lambda_i=0$) ce qui contredit la maximalité. Ainsi $\mathcal G\subset\operatorname{Vect}(\mathcal L')$, donc $\operatorname{Vect}(\mathcal L')=E$ et $\mathcal L'$ est une base contenant $\mathcal L$.</p>
<p>(ii) <b>Même cardinal.</b> Soient $\mathcal B$ (de cardinal $n$) et $\mathcal B'$ deux bases. $\mathcal B$ est génératrice ; si $\mathcal B'$ avait au moins $n+1$ éléments, $n+1$ d'entre eux seraient liés (lemme 4), contredisant la liberté de $\mathcal B'$. Donc $|\mathcal B'|\le n$ ; par symétrie $|\mathcal B|\le|\mathcal B'|$.</p>
<p>(iii) <b>Familles de $n$ vecteurs</b> ($\dim E=n$). Si la famille est libre, (i-b) la complète en une base qui a $n$ éléments par (ii) : on n'a rien ajouté, c'est une base. Si elle est génératrice, (i-a) en extrait une base de $n$ éléments (ii) : on n'a rien retiré, c'est une base. Réciproquement une base est libre et génératrice.</p>
<p>(iv) <b>Sous-espace.</b> Soit $F\subset E$ sous-espace. Une famille libre de $F$ est libre dans $E$, donc a au plus $n$ éléments (lemme 4). Prenons-en une de cardinal maximal : par l'argument de (i-b) elle engendre $F$, c'est une base. Ainsi $F$ est de dimension finie et $\dim F\le n$. Si $\dim F=n$, une base de $F$ est une famille libre de $n$ vecteurs de $E$, donc une base de $E$ par (iii) : $F=\operatorname{Vect}(\text{cette base})=E$. Réciproquement $F=E$ donne $\dim F=\dim E$. ∎</p></details>
<div class="th"><b>Théorème 6 (Grassmann).</b> Si $F,G$ sont de dimension finie : $\dim(F+G)=\dim F+\dim G-\dim(F\cap G)$. En particulier $F$ et $G$ sont supplémentaires dans $E$ ssi $F\cap G=\{0\}$ et $\dim F+\dim G=\dim E$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $F,G$ sous-espaces de dimension finie d'un même espace ; $F\cap G$, sous-espace de $F$, est de dimension finie (th. 5 (iv)), disons $k$.</p>
<p>(1) <b>Une famille.</b> Soit $(e_1,\dots,e_k)$ une base de $F\cap G$. Par la base incomplète on la complète en une base $(e_i,f_1,\dots,f_a)$ de $F$ et en une base $(e_i,g_1,\dots,g_b)$ de $G$. Ainsi $\dim F=k+a$, $\dim G=k+b$. Posons $\mathcal C=(e_i,f_j,g_l)$.</p>
<p>(2) <b>$\mathcal C$ engendre $F+G$.</b> Si $x=y+z$ avec $y\in F=\operatorname{Vect}(e_i,f_j)$ et $z\in G=\operatorname{Vect}(e_i,g_l)$, alors $x\in\operatorname{Vect}(\mathcal C)$ ; l'inclusion inverse est claire.</p>
<p>(3) <b>$\mathcal C$ est libre.</b> Supposons $\sum\alpha_ie_i+\sum\beta_jf_j+\sum\gamma_lg_l=0$. Le vecteur $u=\sum\gamma_lg_l$ est dans $G$ et vaut $-\sum\alpha_ie_i-\sum\beta_jf_j\in F$ : $u\in F\cap G=\operatorname{Vect}(e_i)$, soit $u=\sum\delta_ie_i$. Alors $\sum\delta_ie_i-\sum\gamma_lg_l=0$ et la liberté de $(e_i,g_l)$ donne $\gamma_l=0$ pour tout $l$. Il reste $\sum\alpha_ie_i+\sum\beta_jf_j=0$ ; la liberté de $(e_i,f_j)$ donne $\alpha_i=\beta_j=0$.</p>
<p>(4) <b>Dimension.</b> $\mathcal C$ est une base de $F+G$ de $k+a+b$ éléments : $\dim(F+G)=(k+a)+(k+b)-k=\dim F+\dim G-\dim(F\cap G)$.</p>
<p>(5) <b>Supplémentaires</b> ($E$ de dimension finie). $E=F\oplus G$ signifie $F\cap G=\{0\}$ et $F+G=E$ (prop. 2). ($\Rightarrow$) Alors $\dim F+\dim G=\dim(F+G)+\dim(F\cap G)=\dim E+0$. ($\Leftarrow$) Si $F\cap G=\{0\}$ et $\dim F+\dim G=\dim E$, (4) donne $\dim(F+G)=\dim E$, d'où $F+G=E$ par le th. 5 (iv). ∎</p></details>
<div class="exm"><b>Exemple 2.</b> $(1,1,0),(1,0,1),(0,1,1)$ est une base de $\mathbb R^3$ : trois vecteurs et déterminant $\begin{vmatrix}1&1&0\\1&0&1\\0&1&1\end{vmatrix}=-2\ne0$. Dans $\mathbb R^4$ : $F=\operatorname{Vect}(1,0,1,0;\,0,1,0,1)$ et $G=\operatorname{Vect}(1,1,1,1;\,0,0,1,0)$ : $F\cap G=\operatorname{Vect}(1,1,1,1)$ (car $(1,1,1,1)=f_1+f_2$) et $\dim(F+G)=2+2-1=3$.</div>

<h2 class="pc-th" id="v3">3. Applications linéaires et rang</h2>
<div class="df"><b>Définition 7.</b> $f:E\to F$ est <b>linéaire</b> si $f(\lambda x+y)=\lambda f(x)+f(y)$. On note $\ker f=f^{-1}(\{0\})$ (sous-espace de $E$) et $\operatorname{Im}f=f(E)$ (sous-espace de $F$) ; $\operatorname{rg}f=\dim\operatorname{Im}f$. Un <b>endomorphisme</b> est une application linéaire de $E$ dans $E$.</div>
<div class="th"><b>Proposition 8.</b> $f$ est injective $\iff\ker f=\{0\}$ ; $f$ est surjective $\iff\operatorname{Im}f=F$. L'image d'une famille génératrice est génératrice de $\operatorname{Im}f$ ; l'image d'une famille libre par une application <b>injective</b> est libre.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $f:E\to F$ est linéaire.</p>
<p>(1) <b>Injectivité.</b> Si $f$ est injective, $x\in\ker f$ donne $f(x)=0=f(0)$, donc $x=0$. Réciproquement si $\ker f=\{0\}$ et $f(x)=f(y)$, alors $f(x-y)=0$, $x-y=0$ : $f$ est injective.</p>
<p>(2) <b>Surjectivité.</b> $f$ est surjective par définition si et seulement si $\operatorname{Im}f=F$.</p>
<p>(3) <b>Famille génératrice.</b> Soit $(v_i)$ génératrice de $E$. Tout $y\in\operatorname{Im}f$ s'écrit $y=f(x)$ avec $x=\sum\lambda_iv_i$, donc $y=\sum\lambda_if(v_i)$ par linéarité : $(f(v_i))$ engendre $\operatorname{Im}f$.</p>
<p>(4) <b>Famille libre, $f$ injective.</b> Soit $(v_i)$ libre et $\sum\lambda_if(v_i)=0$. Alors $f(\sum\lambda_iv_i)=0$, donc $\sum\lambda_iv_i\in\ker f=\{0\}$ par (1), donc tous les $\lambda_i$ sont nuls : $(f(v_i))$ est libre. ∎</p></details>
<div class="th"><b>Théorème 9 (du rang).</b> Si $E$ est de dimension finie et $f:E\to F$ est linéaire : $\dim E=\dim\ker f+\operatorname{rg}f$. Si $\dim E=\dim F=n$ (ou $f$ endomorphisme de $E$), alors $f$ injective $\iff$ surjective $\iff$ bijective.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $E$ de dimension finie $n$, $f:E\to F$ linéaire. $\ker f$ est un sous-espace de $E$, donc de dimension finie $k\le n$.</p>
<p>(1) <b>Une base adaptée.</b> Soit $(e_1,\dots,e_k)$ une base de $\ker f$, complétée en une base $(e_1,\dots,e_n)$ de $E$ (base incomplète).</p>
<p>(2) <b>$(f(e_{k+1}),\dots,f(e_n))$ engendre $\operatorname{Im}f$.</b> Si $y=f(x)$ avec $x=\sum_{i=1}^nx_ie_i$, alors $y=\sum_{i=1}^nx_if(e_i)=\sum_{i>k}x_if(e_i)$ car $f(e_i)=0$ pour $i\le k$.</p>
<p>(3) <b>Cette famille est libre.</b> Si $\sum_{i>k}\lambda_if(e_i)=0$, alors $f\big(\sum_{i>k}\lambda_ie_i\big)=0$, donc $\sum_{i>k}\lambda_ie_i\in\ker f=\operatorname{Vect}(e_1,\dots,e_k)$ : $\sum_{i>k}\lambda_ie_i=\sum_{i\le k}\mu_ie_i$. La liberté de $(e_1,\dots,e_n)$ donne tous les $\lambda_i=0$.</p>
<p>(4) <b>Théorème du rang.</b> Par (2) et (3), c'est une base de $\operatorname{Im}f$ : $\operatorname{rg}f=n-k$, soit $\dim E=\dim\ker f+\operatorname{rg}f$.</p>
<p>(5) <b>Cas $\dim E=\dim F=n$.</b> $f$ injective $\iff\ker f=\{0\}$ (prop. 8) $\iff\dim\ker f=0\iff\operatorname{rg}f=n$ (par (4)) $\iff\dim\operatorname{Im}f=\dim F\iff\operatorname{Im}f=F$ (th. 5 (iv), $\operatorname{Im}f$ étant un sous-espace de $F$) $\iff f$ surjective. Donc injective, surjective et bijective sont équivalentes. ∎</p></details>
<div class="th"><b>Proposition 10 (projecteurs et symétries).</b> Si $E=F\oplus G$, le <b>projecteur</b> $p$ sur $F$ parallèlement à $G$ ($p(y+z)=y$) vérifie $p^2=p$, $\operatorname{Im}p=F$, $\ker p=G$. Réciproquement si $p\in\mathcal L(E)$ vérifie $p^2=p$ alors $E=\ker p\oplus\operatorname{Im}p$ et $p$ est le projecteur sur $\operatorname{Im}p$ parallèlement à $\ker p$. La <b>symétrie</b> $s=2p-\mathrm{Id}$ vérifie $s^2=\mathrm{Id}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $E=F\oplus G$ : tout $x\in E$ s'écrit de façon unique $x=y+z$, $y\in F$, $z\in G$ ; $p(x)=y$.</p>
<p>(1) <b>$p$ est linéaire.</b> Si $x=y+z$, $x'=y'+z'$ et $\lambda\in\mathbb K$, alors $\lambda x+x'=(\lambda y+y')+(\lambda z+z')$ avec $\lambda y+y'\in F$ et $\lambda z+z'\in G$ ; par unicité $p(\lambda x+x')=\lambda y+y'$.</p>
<p>(2) <b>Image, noyau, $p^2=p$.</b> $\operatorname{Im}p\subset F$ ; pour $y\in F$, $y=y+0$ donc $p(y)=y$ : $F\subset\operatorname{Im}p$, d'où $\operatorname{Im}p=F$ et $p^2=p$ (puisque $p(x)\in F$ est fixe par $p$). Ensuite $p(x)=0\iff y=0\iff x=z\in G$ : $\ker p=G$.</p>
<p>(3) <b>Réciproque.</b> Soit $p\in\mathcal L(E)$ avec $p^2=p$. Pour $x\in E$, $x=p(x)+(x-p(x))$, avec $p(x)\in\operatorname{Im}p$ et $x-p(x)\in\ker p$ car $p(x-p(x))=p(x)-p^2(x)=0$ : donc $E=\operatorname{Im}p+\ker p$. Si $x\in\ker p\cap\operatorname{Im}p$, $x=p(u)$ et $p(x)=p^2(u)=p(u)=x$, mais $p(x)=0$ : $x=0$. Donc $E=\operatorname{Im}p\oplus\ker p$ (prop. 2). Enfin pour $x=y+z$ avec $y=p(u)\in\operatorname{Im}p$ et $z\in\ker p$ : $p(x)=p(p(u))+p(z)=p(u)=y$ : $p$ est le projecteur sur $\operatorname{Im}p$ parallèlement à $\ker p$.</p>
<p>(4) <b>Symétrie.</b> Avec $s=2p-\mathrm{Id}$ et $p\circ\mathrm{Id}=\mathrm{Id}\circ p=p$ : $s^2=4p^2-2p-2p+\mathrm{Id}=4p-4p+\mathrm{Id}=\mathrm{Id}$. ∎</p></details>
<div class="exm"><b>Exemple 3.</b> $f(x,y,z)=(x+y+z,\ x+2y+3z,\ 2x+3y+4z)$ : $\ker f=\operatorname{Vect}(1,-2,1)$, $\operatorname{rg}f=2$ et $\operatorname{Im}f=\{(a,b,c)\,;\,c=a+b\}$ (la $3^{\rm e}$ ligne est la somme des deux premières). Rang : $3=1+2$ ✓. Pour $p=\begin{pmatrix}2&-2\\1&-1\end{pmatrix}$ : $p^2=p$, $\operatorname{Im}p=\operatorname{Vect}(2,1)$, $\ker p=\operatorname{Vect}(1,1)$, $\operatorname{tr}p=1=\operatorname{rg}p$. La dérivation $D$ de $\mathbb R_n[X]$ dans lui-même : $\ker D=\mathbb R_0[X]$ (dim $1$), $\operatorname{Im}D=\mathbb R_{n-1}[X]$ (dim $n$) : $n+1=1+n$ ✓.</div>

<h2 class="pc-th" id="v9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Montrer qu'une partie est un sous-espace vectoriel.</b><ol><li>Vérifier $0\in F$ (ne pas l'oublier : cela élimine les ensembles définis par une équation affine non homogène).</li><li>Prendre $x,y\in F$, $\lambda\in\mathbb K$ et vérifier $\lambda x+y\in F$.</li><li>Ou : écrire $F$ comme noyau d'une application linéaire, comme $\operatorname{Vect}$, ou comme intersection de sous-espaces connus.</li></ol><em>Exemple chiffré.</em> $F=\{f\in\mathcal C(\mathbb R,\mathbb R)\,;\,f(0)=0\}$ est un sous-espace (noyau de $f\mapsto f(0)$). $G=\{(x,y)\in\mathbb R^2\,;\,x+y=1\}$ n'en est pas un ($0\notin G$) ; $H=\{(x,y)\,;\,xy=0\}$ non plus : $(1,0)+(0,1)=(1,1)\notin H$.<br><em>À éviter.</em> Vérifier seulement $\lambda x\in F$ et $x+y\in F$ séparément en oubliant $0\in F$ pour un ensemble vide.</div>
<div class="meth"><b>Méthode 2 — Montrer qu'une famille est libre.</b><ol><li>Écrire $\sum\lambda_iv_i=0$.</li><li>Traduire en un système sur les $\lambda_i$ (coordonnées, évaluation de fonctions en des points, limites en $\pm\infty$, degrés).</li><li>Résoudre : seule solution $\lambda=0$ $\Rightarrow$ libre. Ou former la matrice et calculer son rang / son déterminant.</li></ol><em>Exemple chiffré.</em> $(1,1,0),(1,0,1),(0,1,1)$ : $\lambda_1+\lambda_2=0$, $\lambda_1+\lambda_3=0$, $\lambda_2+\lambda_3=0$ donne $\lambda=0$ (déterminant $-2$). $(x\mapsto e^{x},e^{2x},e^{3x})$ est libre : diviser $\sum\lambda_ke^{kx}=0$ par $e^{3x}$ et faire tendre $x\to+\infty$ donne $\lambda_3=0$, etc.<br><em>À éviter.</em> Tester seulement deux vecteurs à la fois : $(1,0),(0,1),(1,1)$ sont deux à deux libres mais la famille est liée dans $\mathbb R^2$.</div>
<div class="meth"><b>Méthode 3 — Montrer qu'une famille est une base.</b><ol><li>Compter les vecteurs : si leur nombre est $\dim E$, il suffit de montrer <b>libre</b> <i>ou</i> <b>génératrice</b>.</li><li>Sinon vérifier les deux, ou montrer l'unicité de l'écriture de tout vecteur.</li><li>Pour trouver les coordonnées d'un vecteur : résoudre le système $\sum x_iv_i=x$.</li></ol><em>Exemple chiffré.</em> $(1,X,X(X-1))$ est une base de $\mathbb R_2[X]$ (trois polynômes de degrés échelonnés $0,1,2$). Coordonnées de $X^2$ : $X^2=X(X-1)+X$ : $(0,1,1)$. Contrôle : $X(X-1)+X=X^2$ ✓.<br><em>À éviter.</em> Compter $n$ vecteurs et conclure « base » sans montrer libre ou génératrice.</div>
<div class="meth"><b>Méthode 4 — Trouver une base (et la dimension) d'un sous-espace défini par des équations.</b><ol><li>Résoudre le système : exprimer les inconnues « principales » en fonction des inconnues « libres ».</li><li>Écrire un vecteur générique comme combinaison des vecteurs associés à chaque paramètre libre.</li><li>Ces vecteurs forment une base ; la dimension est le nombre de paramètres libres ($\dim E-\operatorname{rg}$ du système).</li></ol><em>Exemple chiffré.</em> $F=\{(x,y,z,t)\,;\,x+y=0,\ z=t\}$ : $(x,y,z,t)=x(1,-1,0,0)+z(0,0,1,1)$, base $\big((1,-1,0,0),(0,0,1,1)\big)$, $\dim F=2=4-2$.<br><em>À éviter.</em> Compter des équations dépendantes : le rang du système compte, pas leur nombre.</div>
<div class="meth"><b>Méthode 5 — Montrer que deux sous-espaces sont supplémentaires.</b><ol><li>Montrer $F\cap G=\{0\}$ (intersection triviale).</li><li>Montrer $\dim F+\dim G=\dim E$ (Grassmann), <b>ou</b> que tout $x$ s'écrit $y+z$ (analyse-synthèse : exprimer $y$ et $z$ en fonction de $x$).</li><li>En dimension infinie, seule la décomposition explicite fonctionne.</li></ol><em>Exemple chiffré.</em> Dans $\mathbb R^3$, $F=\{x+y+z=0\}$ et $G=\operatorname{Vect}(1,1,1)$ : $F\cap G=\{0\}$, $2+1=3$ ; $(x,y,z)=\frac{x+y+z}3(1,1,1)+\big(x-s,y-s,z-s\big)$ avec $s=\frac{x+y+z}3$ (le deuxième vecteur est de somme nulle). Pour $(1,2,3)$ : $s=2$ et $2(1,1,1)+(-1,0,1)$ ✓. Dans $\mathcal F(\mathbb R,\mathbb R)$ : fonctions paires $\oplus$ impaires, $f=\frac{f(x)+f(-x)}2+\frac{f(x)-f(-x)}2$.<br><em>À éviter.</em> Conclure avec $\dim F+\dim G=\dim E$ sans vérifier $F\cap G=\{0\}$.</div>
<div class="meth"><b>Méthode 6 — Déterminer noyau, image et rang d'une application linéaire.</b><ol><li>Noyau : résoudre $f(x)=0$ (système homogène).</li><li>Image : engendrée par les images d'une base ; extraire une base de cette famille génératrice.</li><li>Contrôler avec le théorème du rang : $\dim E=\dim\ker f+\operatorname{rg}f$.</li></ol><em>Exemple chiffré.</em> $f(x,y,z)=(x+y+z,x+2y+3z,2x+3y+4z)$ : $x+y+z=0$ et $x+2y+3z=0$ donnent $y=-2z$, $x=z$ : $\ker f=\operatorname{Vect}(1,-2,1)$ ; $f(e_1)=(1,1,2)$, $f(e_2)=(1,2,3)$, $f(e_3)=(1,3,4)=2f(e_2)-f(e_1)$ : $\operatorname{Im}f=\operatorname{Vect}\big((1,1,2),(1,2,3)\big)$, rang $2$ ✓ ($3=1+2$).<br><em>À éviter.</em> Prendre pour base de l'image toutes les images $f(e_i)$ sans éliminer les dépendances.</div>
<div class="meth"><b>Méthode 7 — Utiliser le théorème du rang pour l'injectivité / la surjectivité.</b><ol><li>Vérifier $\dim E=\dim F$ (ou endomorphisme).</li><li>Montrer l'<b>une</b> des deux propriétés (la plus facile : en général $\ker f=\{0\}$).</li><li>Conclure à la bijectivité et, par exemple, à l'existence d'un antécédent.</li></ol><em>Exemple chiffré.</em> $\Phi:\mathbb R_2[X]\to\mathbb R^3$, $P\mapsto(P(0),P(1),P(2))$ : noyau $=\{P\ ;\ P$ a trois racines$\}=\{0\}$ (degré $\le2$), donc $\Phi$ est bijective : <b>interpolation de Lagrange</b>. Contrôle : la matrice de Vandermonde $\begin{pmatrix}1&0&0\\1&1&1\\1&2&4\end{pmatrix}$ a pour déterminant $2\ne0$.<br><em>À éviter.</em> Appliquer « injective $\Rightarrow$ surjective » quand $\dim E\ne\dim F$.</div>
<div class="meth"><b>Méthode 8 — Reconnaître et étudier un projecteur ou une symétrie.</b><ol><li>Vérifier $p^2=p$ (projecteur) ou $s^2=\mathrm{Id}$ (symétrie).</li><li>$\ker p$ et $\operatorname{Im}p=\ker(p-\mathrm{Id})$ sont supplémentaires.</li><li>Pour $s$ : $E=\ker(s-\mathrm{Id})\oplus\ker(s+\mathrm{Id})$ avec $x=\frac{x+s(x)}2+\frac{x-s(x)}2$.</li></ol><em>Exemple chiffré.</em> $p=\begin{pmatrix}2&-2\\1&-1\end{pmatrix}$ : $p^2=\begin{pmatrix}4-2&-4+2\\2-1&-2+1\end{pmatrix}=p$ ✓, $\operatorname{Im}p=\operatorname{Vect}(2,1)$, $\ker p=\operatorname{Vect}(1,1)$, $s=2p-I=\begin{pmatrix}3&-4\\2&-3\end{pmatrix}$, $s^2=I$ ✓.<br><em>À éviter.</em> Confondre projecteur ($p^2=p$) et projection orthogonale (qui est un cas particulier).</div>
<div class="meth"><b>Méthode 9 — Calculer la dimension de $F+G$ et de $F\cap G$.</b><ol><li>Obtenir une famille génératrice de $F+G$ en réunissant des familles génératrices de $F$ et de $G$ ; son rang donne $\dim(F+G)$.</li><li>Grassmann : $\dim(F\cap G)=\dim F+\dim G-\dim(F+G)$.</li><li>Trouver explicitement $F\cap G$ par un système si nécessaire.</li></ol><em>Exemple chiffré.</em> $F=\operatorname{Vect}(1,0,1,0;0,1,0,1)$, $G=\operatorname{Vect}(1,1,1,1;0,0,1,0)$ : le rang de la famille des $4$ vecteurs est $3$ ; $\dim(F\cap G)=2+2-3=1$, $F\cap G=\operatorname{Vect}(1,1,1,1)$ ✓.<br><em>À éviter.</em> Écrire $\dim(F+G)=\dim F+\dim G$ sans vérifier que la somme est directe.</div>
<div class="meth"><b>Méthode 10 — Raisonner dans $\mathbb K_n[X]$ et dans des espaces de fonctions (isomorphismes).</b><ol><li>Trouver un isomorphisme naturel ($P\mapsto$ coefficients, $P\mapsto$ valeurs en $n+1$ points, base de Taylor $(X-a)^k$).</li><li>Ramener une question de dimension ou de liberté à $\mathbb K^{n+1}$.</li><li>Utiliser le degré pour la liberté : une famille de polynômes de <b>degrés échelonnés distincts</b> est libre.</li></ol><em>Exemple chiffré.</em> $\big(1,\ X-1,\ (X-1)^2\big)$ est une base de $\mathbb R_2[X]$ (degrés $0,1,2$) ; coordonnées de $X^2+X$ : $X^2+X=(X-1)^2+3(X-1)+2$, soit $(2,3,1)$. Contrôle : $(X-1)^2+3(X-1)+2=X^2-2X+1+3X-3+2=X^2+X$ ✓.<br><em>À éviter.</em> Dire « degrés tous distincts $\Rightarrow$ base » : c'est une famille <em>libre</em> ; il faut encore compter ($n+1$ polynômes pour $\mathbb K_n[X]$).</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>« $F$ est un sous-espace »</td><td>$0\in F$ et stabilité, ou noyau/$\operatorname{Vect}$ (Méthode 1)</td></tr>
<tr><td>« la famille est libre / une base »</td><td>$\sum\lambda_iv_i=0$, dimension (Méthodes 2, 3)</td></tr>
<tr><td>une base d'un sous-espace d'équations</td><td>paramètres libres (Méthode 4)</td></tr>
<tr><td>« $F\oplus G=E$ »</td><td>$F\cap G=\{0\}$ + dimension, ou analyse-synthèse (Méthode 5)</td></tr>
<tr><td>noyau, image, rang</td><td>système homogène, images de la base, théorème du rang (Méthode 6)</td></tr>
<tr><td>bijectivité en dimension finie</td><td>injective $\iff$ surjective (Méthode 7)</td></tr>
<tr><td>$p^2=p$, $s^2=\mathrm{Id}$</td><td>$\ker\oplus\operatorname{Im}$, $x=y+z$ (Méthode 8)</td></tr>
<tr><td>$\dim(F\cap G)$, $\dim(F+G)$</td><td>Grassmann (Méthode 9)</td></tr>
<tr><td>polynômes, interpolation</td><td>isomorphisme avec $\mathbb K^{n+1}$, degrés (Méthode 10)</td></tr>
</tbody></table>

<h2 class="pc-th" id="v5">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Un sous-espace et son supplémentaire</h3><p>Soit $F=\{(x,y,z)\in\mathbb R^3\,;\,x-2y+z=0\}$. Donner une base de $F$ et un supplémentaire.</p>
<details><summary>Solution</summary><div>$x=2y-z$ : $(x,y,z)=y(2,1,0)+z(-1,0,1)$, base $\big((2,1,0),(-1,0,1)\big)$, $\dim F=2$. Le vecteur $(1,0,0)\notin F$ ($1\ne0$) engendre un supplémentaire ($\dim1+2=3$ et $F\cap\operatorname{Vect}(1,0,0)=\{0\}$). Contrôle : $(0,1,0)=-2(1,0,0)+(2,1,0)$ avec $(2,1,0)\in F$ ($2-2+0=0$) ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Endomorphisme de rang $2$</h3><p>Soit $f(x,y,z)=(x+y+z,\ x+2y+3z,\ 2x+3y+4z)$. Donner $\ker f$, $\operatorname{Im}f$ et justifier $f^2\ne0$.</p>
<details><summary>Solution</summary><div>$\ker f=\operatorname{Vect}(1,-2,1)$, $\operatorname{Im}f=\{(a,b,c)\,;\,c=a+b\}$ (Exemple 3). $f(1,0,0)=(1,1,2)$ puis $f(1,1,2)=(4,9,13)\ne0$ : $f^2\ne0$. Contrôle : $\operatorname{Im}f\cap\ker f$ : $(1,-2,1)$ vérifie $c=a+b$ ? $1\ne-1$ : non, donc $\ker f\cap\operatorname{Im}f=\{0\}$ et $\ker f\oplus\operatorname{Im}f=\mathbb R^3$ ✓ (dimensions $1+2=3$).</div></details></div>
<div class="pc-ex"><h3><span>3</span>Noyau et image d'un endomorphisme ★★</h3><p>Soit $f$ un endomorphisme d'un espace $E$ de dimension finie. Montrer que $\ker f\oplus\operatorname{Im}f=E\iff\ker f=\ker f^2$.</p>
<details><summary>Solution</summary><div>($\Rightarrow$) $\ker f\subset\ker f^2$ toujours ; si $f^2(x)=0$ alors $f(x)\in\ker f\cap\operatorname{Im}f=\{0\}$, donc $x\in\ker f$. ($\Leftarrow$) Soit $y\in\ker f\cap\operatorname{Im}f$, $y=f(u)$, $f(y)=f^2(u)=0$ donc $u\in\ker f^2=\ker f$ et $y=f(u)=0$ : la somme est directe, et $\dim\ker f+\dim\operatorname{Im}f=\dim E$ (théorème du rang) conclut. Contre-exemple pour $f=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ : $\ker f=\ker f^2$ faux ($f^2=0$), $\ker f=\operatorname{Im}f=\operatorname{Vect}(e_1)$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>4</span>Une relation polynomiale scinde l'espace</h3><p>Soit $f\in\mathcal L(E)$ avec $f^2-3f+2\,\mathrm{Id}=0$. Montrer que $E=\ker(f-\mathrm{Id})\oplus\ker(f-2\,\mathrm{Id})$.</p>
<details><summary>Solution</summary><div>$(f-\mathrm{Id})(f-2\mathrm{Id})=f^2-3f+2\mathrm{Id}=0$. Pour $x\in E$ : $x=\big(f-\mathrm{Id}\big)(x)-\big(f-2\mathrm{Id}\big)(x)$. Or $(f-2\mathrm{Id})\big((f-\mathrm{Id})x\big)=0$, donc $(f-\mathrm{Id})x\in\ker(f-2\mathrm{Id})$ ; et $(f-\mathrm{Id})\big((f-2\mathrm{Id})x\big)=0$, donc $-(f-2\mathrm{Id})x\in\ker(f-\mathrm{Id})$. Intersection : si $f(x)=x$ et $f(x)=2x$ alors $x=0$. Contrôle avec $A=\begin{pmatrix}3&-2\\1&0\end{pmatrix}$ ($A^2=3A-2I$ ✓) : $\ker(A-I)=\operatorname{Vect}(1,1)$, $\ker(A-2I)=\operatorname{Vect}(2,1)$, base de $\mathbb R^2$ (déterminant $-1\ne0$) ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Indépendance des exponentielles</h3><p>Soient $\lambda_1<\dots<\lambda_n$ réels. Montrer que $(x\mapsto e^{\lambda_ix})_{i\le n}$ est libre dans $\mathcal F(\mathbb R,\mathbb R)$.</p>
<details><summary>Solution</summary><div>Récurrence sur $n$. Si $\sum_ia_ie^{\lambda_ix}=0$, on divise par $e^{\lambda_nx}$ : $a_n+\sum_{i<n}a_ie^{(\lambda_i-\lambda_n)x}=0$ ; en faisant tendre $x\to+\infty$ les exponentielles tendent vers $0$ (exposants $<0$) et $a_n=0$ ; on est ramené à $n-1$ fonctions. Contrôle : $\lambda=(0,1,2)$, Wronskien $\begin{vmatrix}1&e^x&e^{2x}\\0&e^x&2e^{2x}\\0&e^x&4e^{2x}\end{vmatrix}=2e^{3x}\ne0$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>6</span>Endomorphisme nilpotent d'indice maximal</h3><p>Soit $E$ de dimension $n$ et $f\in\mathcal L(E)$ avec $f^{n-1}\ne0$ et $f^n=0$. Montrer qu'il existe $x$ tel que $(x,f(x),\dots,f^{n-1}(x))$ soit une base de $E$.</p>
<details><summary>Solution</summary><div>Soit $x$ avec $f^{n-1}(x)\ne0$. Si $\sum_{k<n}\lambda_kf^k(x)=0$ et si $m$ est le plus petit indice avec $\lambda_m\ne0$, on applique $f^{n-1-m}$ : $\lambda_mf^{n-1}(x)+\sum_{k>m}\lambda_kf^{n-1-m+k}(x)=\lambda_mf^{n-1}(x)=0$ (car $f^j=0$ pour $j\ge n$), donc $\lambda_m=0$, contradiction. La famille est libre de $n$ éléments, donc une base. Contrôle : $f$ de matrice $N=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}$ dans $\mathbb R^3$, $x=e_3$ : $(e_3,e_2,e_1)$ est une base ✓.</div></details></div>

<h2 class="pc-th" id="vp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$F\cup G$ est un sous-espace</td><td>Seulement si $F\subset G$ ou $G\subset F$ ; le bon objet est $F+G$.</td></tr>
<tr><td>$F\cap G=\{0\}\Rightarrow F\oplus G=E$</td><td>Faux sans condition de dimension : deux droites de $\mathbb R^3$ sont en somme directe sans engendrer $\mathbb R^3$.</td></tr>
<tr><td>Un supplémentaire de $F$ est unique</td><td>Il y en a une infinité (toute droite non contenue dans un plan donné de $\mathbb R^3$) ; c'est $F\oplus G$ avec <em>un</em> $G$.</td></tr>
<tr><td>$\{(x,y)\,;\,x+y=1\}$ est un plan vectoriel</td><td>Il ne contient pas $0$ : c'est un sous-espace <em>affine</em>.</td></tr>
<tr><td>$n$ vecteurs $\Rightarrow$ base de $\mathbb K^n$</td><td>Seulement s'ils sont libres (ou générateurs) ; $n$ vecteurs peuvent être liés.</td></tr>
<tr><td>Libre deux à deux $\Rightarrow$ libre</td><td>Faux : $(1,0),(0,1),(1,1)$.</td></tr>
<tr><td>$f$ injective $\Rightarrow f$ surjective</td><td>Seulement si $\dim E=\dim F$ fini ; $P\mapsto XP$ est injective non surjective sur $\mathbb R[X]$.</td></tr>
<tr><td>$\dim(F+G)=\dim F+\dim G$</td><td>Retrancher $\dim(F\cap G)$ (Grassmann).</td></tr>
<tr><td>$\ker f\oplus\operatorname{Im}f=E$ toujours</td><td>Théorème du rang donne la dimension, mais la somme n'est pas toujours directe ($f^2=0$).</td></tr>
<tr><td>Théorème du rang en dimension infinie</td><td>Valable avec $E$ de dimension finie (pas pour $\mathbb R[X]$ sans précaution).</td></tr>
</tbody></table>

<h2 class="pc-th" id="v6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Caractérisation des sous-espaces ; somme directe $\iff F\cap G=\{0\}\iff$ unicité de l'écriture.</li>
<li>Lemme « $n+1$ vecteurs dans un espace engendré par $n$ sont liés » et le théorème de la dimension.</li>
<li>Formule de Grassmann (avec la base de $F\cap G$ complétée).</li>
<li>Théorème du rang ; injective $\iff$ surjective en dimension égale finie.</li>
<li>Projecteurs : $p^2=p\Rightarrow E=\ker p\oplus\operatorname{Im}p$ ; symétries.</li>
<li>Base d'un sous-espace défini par équations ; calcul de noyau, image, rang ; interpolation de Lagrange.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""


def verifier():
    M = sp.Matrix
    X = sp.symbols('X')
    # Exemple 1
    assert M([[1, -1, 0], [0, 1, -1], [1, 1, 1]]).det() != 0 and 1 + 1 + 1 == 3 and (-1) + 0 + 1 == 0 and 2*M([1, 1, 1]) + M([-1, 0, 1]) == M([1, 2, 3])
    # Exemple 2
    assert M([[1, 1, 0], [1, 0, 1], [0, 1, 1]]).det() == -2
    F = M([[1, 0, 1, 0], [0, 1, 0, 1]]); G = M([[1, 1, 1, 1], [0, 0, 1, 0]])
    assert F.rank() == 2 and G.rank() == 2 and F.col_join(G).rank() == 3 and 2 + 2 - 3 == 1
    assert M([[1, 1, 1, 1]]).col_join(F).rank() == 2 and (F[0, :] + F[1, :]) == M([[1, 1, 1, 1]])
    # Exemple 3 / Méthode 6
    A = M([[1, 1, 1], [1, 2, 3], [2, 3, 4]])
    assert A.rank() == 2 and A.nullspace()[0].T.applyfunc(lambda t: t) == M([[1, -2, 1]]) and A*M([1, -2, 1]) == M([0, 0, 0])
    assert A[2, :] == A[0, :] + A[1, :] and 3 == 1 + 2
    assert A.col(2) == 2*A.col(1) - A.col(0)
    P = M([[2, -2], [1, -1]]); assert P*P == P and P.trace() == 1 == P.rank() and P*M([2, 1]) == M([2, 1]) and P*M([1, 1]) == M([0, 0])
    S = 2*P - sp.eye(2); assert S == M([[3, -4], [2, -3]]) and S*S == sp.eye(2)
    assert all(sp.diff(X**k, X) == k*X**(k-1) for k in range(1, 6))
    # Méthode 1
    assert 1*1 != 0 and 0 + 0 != 1
    # Méthode 2 / 3
    assert M([[1, 0], [0, 1], [1, 1]]).rank() == 2
    p1, p2, p3 = sp.Integer(1), X, X*(X - 1)
    assert sp.expand(p3 + p2 - X**2) == 0
    # Méthode 4
    assert all(a + b == 0 for (a, b, c, d) in ((1, -1, 0, 0),)) and (0, 0, 1, 1)[2] == (0, 0, 1, 1)[3]
    # Méthode 7 : Vandermonde
    V = M([[1, 0, 0], [1, 1, 1], [1, 2, 4]]); assert V.det() == 2
    # Méthode 10
    assert sp.expand((X - 1)**2 + 3*(X - 1) + 2 - (X**2 + X)) == 0
    # Exercice 1
    assert sp.Matrix([[2, 1, 0], [-1, 0, 1]]).rank() == 2 and 2 - 2*1 + 0 == 0 and -1 - 0 + 1 == 0 and 1 - 2*2 + 3 == 0 and 1 - 2*0 + 0 != 0
    # Exercice 2
    f = lambda v: M([v[0] + v[1] + v[2], v[0] + 2*v[1] + 3*v[2], 2*v[0] + 3*v[1] + 4*v[2]])
    assert f([1, 0, 0]) == M([1, 1, 2]) and f([1, 1, 2]) == M([4, 9, 13]) and 1 != 1 + -2
    assert M.hstack(M([1, -2, 1]), A.col(0), A.col(1)).det() != 0
    # Exercice 3 : nilpotent 2x2
    N = M([[0, 1], [0, 0]]); assert N*N == sp.zeros(2) and N.nullspace()[0] == M([1, 0]) and N.columnspace()[0] == M([1, 0])
    # Exercice 4
    B = M([[3, -2], [1, 0]]); assert B*B - 3*B + 2*sp.eye(2) == sp.zeros(2)
    k1 = (B - sp.eye(2)).nullspace()[0]; k2 = (B - 2*sp.eye(2)).nullspace()[0]
    assert (k1.T.tolist() == [[1, 1]] or k1.T.tolist() == [[-1, -1]] or k1[0]/k1[1] == 1) and k2[0]/k2[1] == 2 and M.hstack(k1, k2).det() != 0
    assert M([[1, 2], [1, 1]]).det() == -1
    # Exercice 5 : wronskien
    x = sp.symbols('x'); W = M([[1, sp.exp(x), sp.exp(2*x)], [0, sp.exp(x), 2*sp.exp(2*x)], [0, sp.exp(x), 4*sp.exp(2*x)]])
    assert sp.simplify(W.det() - 2*sp.exp(3*x)) == 0
    # Exercice 6
    N3 = M([[0, 1, 0], [0, 0, 1], [0, 0, 0]]); assert N3**3 == sp.zeros(3) and N3**2 != sp.zeros(3)
    e3 = M([0, 0, 1]); assert M.hstack(e3, N3*e3, N3**2*e3).det() != 0
    # Théorème du rang sur des matrices aléatoires entières
    import random; random.seed(7)
    for _ in range(40):
        a, b = random.randint(2, 5), random.randint(2, 5)
        T = M(a, b, lambda i, j: random.randint(-2, 2)); assert len(T.nullspace()) + T.rank() == b
    # Grassmann (brute) sur des sous-espaces de R^5
    for _ in range(25):
        F1 = M(random.randint(1, 3), 5, lambda i, j: random.randint(-1, 1)); G1 = M(random.randint(1, 3), 5, lambda i, j: random.randint(-1, 1))
        dF, dG, dS = F1.rank(), G1.rank(), F1.col_join(G1).rank()
        # dim(F ∩ G) = dF + dG - dS via noyau de [F^T | -G^T]
        Z = F1.T.row_join(-G1.T); assert dF + dG - dS == len(Z.nullspace()) - (F1.shape[0] - dF) - (G1.shape[0] - dG)
