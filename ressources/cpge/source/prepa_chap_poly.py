# Cours CPGE « Polynômes » (MPSI / PCSI), KaTeX, verifier() (sympy) à chaque build.
import math
import sympy as sp

ID, TITRE, AN = "poly", "Polynômes", 1
RESUME = "Division euclidienne, racines et multiplicité, relations coefficients-racines, interpolation de Lagrange, polynômes de Tchebychev. Preuves, pièges, exercices niveau grandes prépas."
PLAN = [("p1", "Degré et division euclidienne"), ("p2", "Racines et multiplicité"), ("p3", "Scindés, Viète, Lagrange"),
        ("p9", "Méthodes"), ("p4", "Exercices et série grandes prépas"), ("pp", "⚠ Pièges classiques"), ("p6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $\mathbb K[X]$ avec $\mathbb K=\mathbb R$ ou $\mathbb C$. $\deg(PQ)=\deg P+\deg Q$ ; division : $A=BQ+R$, $\deg R<\deg B$ ; $a$ racine $\iff(X-a)\mid P$ ; racine de multiplicité $m$ $\iff P(a)=\dots=P^{(m-1)}(a)=0\ne P^{(m)}(a)$ ; un polynôme de degré $n$ a au plus $n$ racines ; $\mathbb C[X]$ : tout polynôme est scindé.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours.</div>

<h2 class="pc-th" id="p1">1. Degré et division euclidienne</h2>
<p>Pour $P=\sum a_kX^k\ne0$, $\deg P=\max\{k:a_k\ne0\}$ et $\deg0=-\infty$. Alors $\deg(P+Q)\le\max(\deg P,\deg Q)$ et $\deg(PQ)=\deg P+\deg Q$ (le produit des coefficients dominants n'est pas nul dans un corps). En particulier $PQ=0\Rightarrow P=0$ ou $Q=0$.</p>
<div class="th"><b>Théorème 1 (division euclidienne).</b> Pour $A,B\in\mathbb K[X]$ avec $B\ne0$, il existe un unique couple $(Q,R)$ tel que $A=BQ+R$ et $\deg R<\deg B$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $\mathbb K$ est un corps, $A,B\in\mathbb K[X]$, $B\ne0$ ; on convient $\deg0=-\infty$.</p>
<p>(1) <b>Unicité.</b> Supposons $BQ+R=BQ'+R'$ avec $\deg R<\deg B$ et $\deg R'<\deg B$. Alors $B(Q-Q')=R'-R$, et $\deg(R'-R)\le\max(\deg R,\deg R')<\deg B$. Si on avait $Q\ne Q'$, comme $\mathbb K$ est intègre, $\deg\big(B(Q-Q')\big)=\deg B+\deg(Q-Q')\ge\deg B$ : contradiction. Donc $Q=Q'$, puis $R=R'$.</p>
<p>(2) <b>Existence, par récurrence forte sur $\deg A$.</b> Si $A=0$ ou $\deg A<\deg B$, le couple $(0,A)$ convient. Sinon, soit $m=\deg A\ge d=\deg B$, de coefficients dominants $\alpha$ (pour $A$) et $\beta\ne0$ (pour $B$). Posons $A_1=A-\frac\alpha\beta X^{m-d}B$ : les deux termes ont même degré $m$ et même coefficient dominant $\alpha$, donc $\deg A_1<m$. Par hypothèse de récurrence, $A_1=BQ_1+R$ avec $\deg R<\deg B$. Alors $A=B\big(Q_1+\frac\alpha\beta X^{m-d}\big)+R$, ce qui est la division cherchée. ∎</p></details>

<h2 class="pc-th" id="p2">2. Racines et multiplicité</h2>
<div class="th"><b>Proposition 2.</b> (i) $P(a)=0\iff(X-a)\mid P$. (ii) Un polynôme non nul de degré $n$ a au plus $n$ racines. (iii) Un polynôme qui a une infinité de racines est nul ; deux polynômes qui coïncident en une infinité de points sont égaux.</div>
<details class="pf"><summary>Preuve</summary><p>(i) <b>Racine et facteur.</b> Division euclidienne de $P$ par $X-a$ (de degré $1$) : $P=(X-a)Q+r$ avec $\deg r<1$, donc $r$ est une constante. En évaluant en $a$ : $P(a)=r$. Ainsi $P(a)=0\iff r=0\iff P=(X-a)Q\iff(X-a)\mid P$ (si $(X-a)\mid P$, l'unicité de la division donne $r=0$).</p>
<p>(ii) <b>Au plus $n$ racines</b>, par récurrence sur $n=\deg P\ge0$ ($P\ne0$). Pour $n=0$, $P$ est une constante non nulle : aucune racine. Pour $n\ge1$ : si $P$ n'a pas de racine, c'est fini ; sinon soit $a_1$ une racine, et $P=(X-a_1)Q$ d'après (i), avec $\deg Q=n-1$. Si $a\ne a_1$ est une autre racine de $P$, alors $(a-a_1)Q(a)=0$ avec $a-a_1\ne0$, donc $Q(a)=0$. Les racines de $P$ sont donc $a_1$ et des racines de $Q$, qui sont au plus $n-1$ par hypothèse de récurrence : au total, au plus $n$ racines.</p>
<p>(iii) <b>Infinité de racines.</b> Si $P\ne0$, il a au plus $\deg P$ racines d'après (ii) ; un polynôme qui a une infinité de racines est donc nul. Si $P$ et $Q$ coïncident en une infinité de points, $P-Q$ a une infinité de racines, donc $P-Q=0$. ∎</p></details>
<div class="df"><b>Définition 3.</b> $a$ est racine de multiplicité $m\ge1$ si $(X-a)^m\mid P$ et $(X-a)^{m+1}\nmid P$.</div>
<div class="th"><b>Théorème 4 (caractérisation par les dérivées).</b> $a$ est racine de multiplicité $m$ de $P$ si et seulement si $P(a)=P'(a)=\dots=P^{(m-1)}(a)=0$ et $P^{(m)}(a)\ne0$. (Formule de Taylor : $P=\sum_{k=0}^{\deg P}\frac{P^{(k)}(a)}{k!}(X-a)^k$.)</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $\mathbb K=\mathbb R$ ou $\mathbb C$ (pour diviser par $k!$), $P\in\mathbb K[X]$ non nul, $a\in\mathbb K$. La multiplicité de $a$ est le plus grand $m$ tel que $(X-a)^m\mid P$.</p>
<p>(1) <b>Formule de Taylor.</b> Les deux membres sont linéaires en $P$ ; il suffit de la démontrer pour $P=X^n$. Dans l'anneau commutatif $\mathbb K[X]$, le binôme donne $X^n=\big((X-a)+a\big)^n=\sum_{k=0}^n\binom nka^{n-k}(X-a)^k$. Or $(X^n)^{(k)}=\frac{n!}{(n-k)!}X^{n-k}$ pour $k\le n$, donc $\frac{(X^n)^{(k)}(a)}{k!}=\binom nka^{n-k}$ ; et pour $k>n$ la dérivée est nulle. Les coefficients coïncident : $P=\sum_{k}c_k(X-a)^k$ avec $c_k=\frac{P^{(k)}(a)}{k!}$.</p>
<p>(2) <b>Divisibilité.</b> Montrons $(X-a)^m\mid P\iff c_0=\dots=c_{m-1}=0$. ($\Leftarrow$) Alors $P=(X-a)^m\sum_{k\ge m}c_k(X-a)^{k-m}$. ($\Rightarrow$) Si $P=(X-a)^mS$, la formule de Taylor appliquée à $S$ donne $S=\sum_js_j(X-a)^j$, d'où $P=\sum_js_j(X-a)^{j+m}$ ; la famille $\big((X-a)^k\big)_k$ est de degrés échelonnés, donc l'écriture de $P$ dans cette famille est unique, et $c_k=0$ pour $k<m$.</p>
<p>(3) <b>Conclusion.</b> $a$ est de multiplicité exactement $m$ si et seulement si $(X-a)^m\mid P$ et $(X-a)^{m+1}\nmid P$. Par (2), cela équivaut à $c_0=\dots=c_{m-1}=0$ et ($c_m\ne0$) : en effet $c_m=0$ avec les précédents nuls signifierait $(X-a)^{m+1}\mid P$. Comme $c_k=\frac{P^{(k)}(a)}{k!}$ et $k!\ne0$, c'est $P(a)=\dots=P^{(m-1)}(a)=0$ et $P^{(m)}(a)\ne0$. ∎</p></details>
<div class="exm"><b>Exemple 1.</b> $P=X^3-3X+2$ : $P(1)=0$, $P'(1)=3-3=0$, $P''(1)=6\ne0$ : $1$ est racine double, $P=(X-1)^2(X+2)$ ✓.</div>

<h2 class="pc-th" id="p3">3. Scindés, relations de Viète, interpolation</h2>
<div class="th"><b>Théorème 5 (d'Alembert-Gauss, admis).</b> Tout polynôme non constant de $\mathbb C[X]$ a une racine ; donc il est scindé : $P=\lambda\prod(X-z_i)$. Dans $\mathbb R[X]$, les irréductibles sont de degré $1$ ou de degré $2$ à discriminant $<0$.</div>
<div class="th"><b>Théorème 6 (Viète).</b> Si $P=X^n+a_{n-1}X^{n-1}+\dots+a_0=\prod_{i=1}^n(X-x_i)$, alors $a_{n-k}=(-1)^k\sigma_k$ où $\sigma_k=\sum_{i_1<\dots<i_k}x_{i_1}\cdots x_{i_k}$. Ainsi $\sum x_i=-a_{n-1}$ et $\prod x_i=(-1)^na_0$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèse.</b> $P=X^n+a_{n-1}X^{n-1}+\dots+a_0=\prod_{i=1}^n(X-x_i)$ dans $\mathbb K[X]$ (corps commutatif).</p>
<p>(1) <b>Développement du produit.</b> En développant $\prod_{i=1}^n(X-x_i)$, on choisit dans chaque facteur soit $X$, soit $-x_i$. Un choix est repéré par l'ensemble $I\subset\{1,\dots,n\}$ des facteurs où l'on prend $-x_i$ ; il fournit le monôme $(-1)^{|I|}\big(\prod_{i\in I}x_i\big)X^{n-|I|}$.</p>
<p>(2) <b>Regroupement par degré.</b> Les monômes de degré $n-k$ sont ceux avec $|I|=k$ ; leur somme vaut $(-1)^k\sigma_kX^{n-k}$ où $\sigma_k=\sum_{i_1<\dots<i_k}x_{i_1}\cdots x_{i_k}$. Deux polynômes égaux ont les mêmes coefficients, donc $a_{n-k}=(-1)^k\sigma_k$ pour $0\le k\le n$ (avec $\sigma_0=1$).</p>
<p>(3) <b>Cas particuliers.</b> $k=1$ : $a_{n-1}=-\sigma_1=-\sum x_i$. $k=n$ : $a_0=(-1)^n\sigma_n=(-1)^n\prod x_i$. ∎</p></details>
<div class="th"><b>Théorème 7 (interpolation de Lagrange).</b> Pour $x_0,\dots,x_n$ distincts et $y_0,\dots,y_n$ quelconques, il existe un unique $P$ de degré $\le n$ tel que $P(x_i)=y_i$ : $P=\sum_iy_iL_i$ avec $L_i=\prod_{j\ne i}\frac{X-x_j}{x_i-x_j}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $x_0,\dots,x_n$ sont deux à deux distincts dans $\mathbb K$, $y_0,\dots,y_n\in\mathbb K$.</p>
<p>(1) <b>Les $L_i$ sont bien définis.</b> Les dénominateurs $x_i-x_j$ ($j\ne i$) sont non nuls car les $x_i$ sont distincts ; $L_i$ est un produit de $n$ polynômes de degré $1$ : $\deg L_i=n$.</p>
<p>(2) <b>$L_i(x_k)=\delta_{ik}$.</b> Pour $k=i$, chaque facteur $\frac{x_i-x_j}{x_i-x_j}$ vaut $1$. Pour $k\ne i$, le facteur d'indice $j=k$ est $\frac{x_k-x_k}{x_i-x_k}=0$ (ce facteur figure bien dans le produit car $k\ne i$).</p>
<p>(3) <b>Existence.</b> $P=\sum_iy_iL_i$ est de degré $\le n$ et $P(x_k)=\sum_iy_i\delta_{ik}=y_k$.</p>
<p>(4) <b>Unicité.</b> Si $P$ et $Q$ de degré $\le n$ conviennent, $P-Q$ est de degré $\le n$ et s'annule aux $n+1$ points distincts $x_0,\dots,x_n$. D'après la Proposition 2 (ii), un polynôme non nul de degré $\le n$ a au plus $n$ racines : $P-Q=0$. ∎</p></details>
<div class="exm"><b>Exemple 2.</b> Le polynôme de degré $\le2$ passant par $(0,1),(1,3),(2,11)$ est $3X^2-X+1$ (contrôle : $P(1)=3$, $P(2)=12-2+1=11$ ✓).</div>

<h2 class="pc-th" id="p9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Déterminer un reste de division.</b><ol><li>Écrire $A=BQ+R$ avec $\deg R<\deg B$.</li><li>Évaluer en les racines de $B$ (ou en la racine double et sa dérivée).</li><li>Résoudre le système en les coefficients de $R$.</li></ol><em>Exemple.</em> Exercice 1 ($X^n$ par $(X-1)(X-2)$).</div>
<div class="meth"><b>Méthode 2 — Factoriser un polynôme.</b><ol><li>Chercher une racine évidente ($0,\pm1,\pm2$, diviseurs du terme constant).</li><li>Diviser par $(X-a)$ (schéma de Horner).</li><li>Recommencer sur le quotient ; sur $\mathbb R$, regrouper les racines conjuguées.</li></ol><em>Exemple.</em> $X^3-6X^2+11X-6$ : $P(1)=0$, Horner : $X^2-5X+6=(X-2)(X-3)$.</div>
<div class="meth"><b>Méthode 3 — Trouver les polynômes vérifiant une équation fonctionnelle.</b><ol><li>Déterminer le <b>degré</b> par comparaison des termes dominants.</li><li>Écrire $P$ avec des coefficients inconnus.</li><li>Identifier les coefficients ; vérifier la réciproque.</li></ol><em>Exemple.</em> $P(X+1)-P(X)=X$ : degré $2$, $P=\frac{X^2}2-\frac X2+c$ ; contrôle $P(2)-P(1)=1$.</div>
<div class="meth"><b>Méthode 4 — Étudier les racines multiples.</b><ol><li>Calculer $P'$ ; $a$ racine de multiplicité $\ge2$ si $P(a)=P'(a)=0$.</li><li>Plus généralement $\gcd(P,P')$ rassemble les racines multiples.</li></ol><em>Exemple.</em> $X^3-3X+2$ et $3X^2-3$ ont $X-1$ pour pgcd : $1$ est racine double.</div>
<div class="meth"><b>Méthode 5 — Utiliser les relations de Viète.</b><ol><li>Écrire $\sigma_1,\sigma_2,\dots$ avec les coefficients.</li><li>Exprimer la quantité demandée avec $\sigma_k$ (ex. $\sum x_i^2=\sigma_1^2-2\sigma_2$).</li></ol><em>Exemple.</em> Exercice 2.</div>
<div class="meth"><b>Méthode 6 — Diviser rapidement par $X-a$ (schéma de Horner).</b><ol><li>Écrire les coefficients de $P$ par degrés décroissants (avec les $0$ des termes absents).</li><li>Recopier le premier coefficient ; puis chaque nouveau nombre est <b>(nombre précédent)$\times a$ + (coefficient suivant)</b>.</li><li>Les nombres obtenus sont les coefficients du quotient ; le dernier est le reste, égal à $P(a)$.</li></ol><em>Exemple chiffré.</em> $P=X^4-3X^2+X+5$, $a=2$ : coefficients $1,0,-3,1,5$ donnent $1,\ 2,\ 1,\ 3,\ 11$. Quotient $X^3+2X^2+X+3$, reste $11$. Contrôle : $P(2)=16-12+2+5=11$ ✓.<br><em>À éviter.</em> Oublier les coefficients nuls, ou diviser par $X+a$ avec le mauvais signe (pour $X+2$, prendre $a=-2$).</div>
<div class="meth"><b>Méthode 7 — Interpolation de Lagrange.</b><ol><li>Pour des points d'abscisses distinctes $x_0,\dots,x_n$, former $L_i=\prod_{j\ne i}\frac{X-x_j}{x_i-x_j}$ (valeur $1$ en $x_i$, $0$ aux autres).</li><li>Le polynôme cherché, de degré $\le n$, est $P=\sum_iy_iL_i$.</li><li>Unicité : deux polynômes de degré $\le n$ prenant les mêmes $n+1$ valeurs ont une différence de degré $\le n$ avec $n+1$ racines, donc nulle.</li></ol><em>Exemple chiffré.</em> Points $(-1,2)$, $(0,1)$, $(1,4)$ : $L_{-1}=\frac{X(X-1)}2$, $L_0=1-X^2$, $L_1=\frac{X(X+1)}2$ et $P=X(X-1)+1-X^2+2X(X+1)=2X^2+X+1$. Contrôle : $P(-1)=2$, $P(0)=1$, $P(1)=4$ ✓.<br><em>À éviter.</em> Chercher un polynôme de degré $\le n$ avec $n+2$ conditions sans vérifier la compatibilité.</div>
<div class="meth"><b>Méthode 8 — Factoriser dans $\mathbb R[X]$ en passant par $\mathbb C$.</b><ol><li>Trouver les racines complexes de $P$ (racines $n$-ièmes, discriminant…).</li><li>Si $P\in\mathbb R[X]$, les racines non réelles vont <b>par paires conjuguées</b>.</li><li>Regrouper $(X-z)(X-\bar z)=X^2-2\operatorname{Re}(z)X+|z|^2\in\mathbb R[X]$.</li><li>Les facteurs irréductibles réels sont de degré $1$ ou $2$ (discriminant $<0$).</li></ol><em>Exemple chiffré.</em> $X^4+1$ a pour racines $e^{i\pi/4},e^{3i\pi/4},e^{-3i\pi/4},e^{-i\pi/4}$ ; en regroupant : $X^4+1=(X^2-\sqrt2X+1)(X^2+\sqrt2X+1)$. Contrôle : $(X^2+1)^2-2X^2=X^4+1$ ✓ ; en $X=1$ : $(2-\sqrt2)(2+\sqrt2)=2=1+1$ ✓.<br><em>À éviter.</em> Laisser un facteur de degré $2$ de discriminant $\ge0$ (il se factorise encore).</div>
<div class="meth"><b>Méthode 9 — Décomposer une fraction rationnelle en éléments simples (pôles simples).</b><ol><li>Si $\deg P\ge\deg Q$, effectuer la division euclidienne : partie entière.</li><li>Factoriser $Q$ et écrire $\frac PQ=\sum\frac{A_i}{X-a_i}$.</li><li>Pour un pôle simple $a$ : $A=\frac{P(a)}{Q'(a)}$, ou « multiplier par $X-a$ et évaluer en $a$ ».</li><li>Contrôler en évaluant en une valeur numérique.</li></ol><em>Exemple chiffré.</em> $\frac{3X+5}{(X+1)(X+2)}$ : en $-1$, $\frac{-3+5}{-1+2}=2$ ; en $-2$, $\frac{-6+5}{-2+1}=1$ ; donc $\frac2{X+1}+\frac1{X+2}$. Contrôle en $X=0$ : $\frac52=2+\frac12$ ✓.<br><em>À éviter.</em> Décomposer sans avoir fait la division quand le degré du numérateur est $\ge$ celui du dénominateur.</div>
<div class="meth"><b>Méthode 10 — Montrer qu'un polynôme a toutes ses racines réelles (Rolle).</b><ol><li>Partir d'un polynôme $P$ ayant $n$ racines réelles <b>comptées avec multiplicité</b>.</li><li>Entre deux racines consécutives distinctes, Rolle donne une racine de $P'$ ; une racine de multiplicité $m$ de $P$ est de multiplicité $m-1$ pour $P'$.</li><li>Compter : $P'$ a au moins $n-1$ racines réelles ; or $\deg P'=n-1$ ; donc toutes ses racines sont réelles et le compte est exact.</li></ol><em>Exemple chiffré.</em> $P=(X^2-1)^3$ a $\pm1$ pour racines triples ; $P^{(3)}=120X^3-72X$ a $3$ racines réelles distinctes $0$, $\pm\sqrt{0{,}6}\approx\pm0{,}775$, toutes dans $]-1,1[$. Contrôle : $120\cdot0{,}6^{3/2}-72\sqrt{0{,}6}=\sqrt{0{,}6}(72-72)=0$ ✓.<br><em>À éviter.</em> Compter les racines sans tenir compte des multiplicités.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>le reste de la division par un polynôme de degré $d$</td><td>$R$ de degré $<d$, évaluer en les racines du diviseur (Méthode 1)</td></tr>
<tr><td>le quotient par $X-a$</td><td>schéma de Horner (Méthode 6)</td></tr>
<tr><td>factoriser, trouver les racines</td><td>racine évidente, $\mathbb C$ puis regroupement (Méthodes 2, 8)</td></tr>
<tr><td>un polynôme prenant des valeurs données</td><td>Lagrange (Méthode 7)</td></tr>
<tr><td>« $P(a)=0$ et multiplicité »</td><td>dériver : $P(a)=P'(a)=\dots=0$ (Méthode 4)</td></tr>
<tr><td>une équation fonctionnelle sur les polynômes</td><td>degré, coefficient dominant, racines (Méthode 3)</td></tr>
<tr><td>toutes les racines sont-elles réelles ?</td><td>Rolle et comptage des multiplicités (Méthode 10)</td></tr>
<tr><td>une fraction $\frac PQ$ à intégrer ou sommer</td><td>éléments simples (Méthode 9)</td></tr>
</tbody></table>
<h2 class="pc-th" id="p4">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Reste d'une division</h3><p>Déterminer le reste de $X^n$ dans la division par $(X-1)(X-2)$.</p>
<details><summary>Solution</summary><div>Le reste est $R=aX+b$ ; en évaluant $X^n=(X-1)(X-2)Q+R$ en $1$ et $2$ : $a+b=1$ et $2a+b=2^n$, d'où $R=(2^n-1)X+2-2^n$ ✓ (contrôle $n=2$ : $X^2=(X-1)(X-2)+3X-2$).</div></details></div>
<div class="pc-ex"><h3><span>2</span>Sommes de carrés de racines</h3><p>Soit $x_1,x_2,x_3$ les racines de $X^3-6X^2+11X-6$. Calculer $\sum x_i^2$.</p>
<details><summary>Solution</summary><div>Viète : $\sigma_1=6$, $\sigma_2=11$. Donc $\sum x_i^2=\sigma_1^2-2\sigma_2=36-22=14$ ✓ (les racines sont $1,2,3$ : $1+4+9=14$).</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>3</span>Polynômes de Tchebychev</h3><p>Soit $T_0=1$, $T_1=X$, $T_{n+1}=2XT_n-T_{n-1}$. Montrer $T_n(\cos\theta)=\cos n\theta$, que $T_n$ est de degré $n$ de coefficient dominant $2^{n-1}$ ($n\ge1$) et que ses racines sont $\cos\frac{(2k+1)\pi}{2n}$, $0\le k<n$.</p>
<details><summary>Solution</summary><div>$\cos(n+1)\theta+\cos(n-1)\theta=2\cos\theta\cos n\theta$ donne la récurrence, d'où $T_n(\cos\theta)=\cos n\theta$ par récurrence double. Degré et coefficient dominant : $2X\cdot2^{n-1}X^n=2^nX^{n+1}$. Les $n$ nombres $\cos\frac{(2k+1)\pi}{2n}$ (angles distincts dans $]0,\pi[$, où $\cos$ est injectif) annulent $T_n$ car $\cos\frac{(2k+1)\pi}2=0$ ; avec $\deg T_n=n$, ce sont toutes les racines ✓. Contrôle : $T_4=8X^4-8X^2+1$.</div></details></div>
<div class="pc-ex"><h3><span>4</span>Dérivée d'un polynôme à racines réelles</h3><p>Si $P\in\mathbb R[X]$ de degré $n\ge2$ a toutes ses racines réelles (comptées avec multiplicité), montrer qu'il en est de même de $P'$.</p>
<details><summary>Solution</summary><div>Soit $x_1<\dots<x_k$ les racines distinctes, de multiplicités $m_i$ avec $\sum m_i=n$. Chaque $x_i$ est racine de $P'$ de multiplicité $m_i-1$ (Théorème 4). De plus, le théorème de Rolle donne une racine de $P'$ dans chaque $]x_i,x_{i+1}[$ : $k-1$ racines supplémentaires, distinctes des précédentes. Au total $\sum(m_i-1)+(k-1)=n-1=\deg P'$ : toutes les racines de $P'$ sont réelles ✓. Contrôle : $P=(X-1)^2(X+2)$, $P'=3X^2-3=3(X-1)(X+1)$, racines $1$ (double de $P$) et $-1\in]-2,1[$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Factorisation sur $\mathbb R$</h3><p>Factoriser $X^4+1$ dans $\mathbb R[X]$.</p>
<details><summary>Solution</summary><div>$X^4+1=(X^2+1)^2-2X^2=(X^2-\sqrt2X+1)(X^2+\sqrt2X+1)$ ✓ ; les discriminants valent $2-4=-2<0$ : facteurs irréductibles. Dans $\mathbb C$, les racines sont $e^{i(2k+1)\pi/4}$.</div></details></div>

<h2 class="pc-th" id="pp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$\deg(P+Q)=\max(\deg P,\deg Q)$</td><td>Seulement $\le$ : $(X^2+X)+(-X^2)$ est de degré $1$.</td></tr>
<tr><td>$P(a)=0\Rightarrow(X-a)^2\mid P$</td><td>Seulement $(X-a)\mid P$ ; multiplicité $2$ si de plus $P'(a)=0$.</td></tr>
<tr><td>Un polynôme de degré $n$ a $n$ racines réelles</td><td>$n$ racines <em>complexes</em> comptées avec multiplicité ; $X^2+1$ n'en a aucune réelle.</td></tr>
<tr><td>Le reste de $A$ par $B$ a pour degré $\deg B$</td><td>$\deg R<\deg B$ strictement.</td></tr>
<tr><td>$P$ est nul s'il a $n$ racines</td><td>Il faut une infinité (ou plus que $\deg P$) de racines.</td></tr>
<tr><td>Irréductibles de $\mathbb R[X]$ : degré $\le2$ quelconque</td><td>Degré $1$, ou degré $2$ de discriminant $<0$ ; sur $\mathbb C$, degré $1$ seulement.</td></tr>
<tr><td>Racine multiple de $P$ $\Rightarrow$ racine de $P'$ de même multiplicité</td><td>La multiplicité baisse de $1$ : $m_P(a)=m_{P'}(a)+1$.</td></tr>
<tr><td>Les relations de Viète valent sans hypothèse</td><td>Il faut $P$ scindé (valable sur $\mathbb C$), unitaire ; sinon diviser par $a_n$.</td></tr>
</tbody></table>

<h2 class="pc-th" id="p6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Division euclidienne (existence par récurrence sur le degré, unicité).</li>
<li>« $a$ racine $\iff X-a$ divise » et « au plus $\deg P$ racines ».</li>
<li>Caractérisation de la multiplicité par les dérivées (Taylor).</li>
<li>Viète par développement ; Lagrange (existence et unicité).</li>
<li>Calculer un reste par évaluation en des racines du diviseur.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    X = sp.symbols('X')
    P = X**3 - 3*X + 2
    assert sp.expand(P - (X-1)**2*(X+2)) == 0 and P.subs(X, 1) == 0 and sp.diff(P, X).subs(X, 1) == 0 and sp.diff(P, X, 2).subs(X, 1) == 6
    assert sp.expand(sp.interpolate([(0, 1), (1, 3), (2, 11)], X) - (3*X**2 - X + 1)) == 0
    for n in range(0, 12):
        q, r = sp.div(X**n, (X-1)*(X-2), X)
        assert sp.expand(r - ((2**n - 1)*X + 2 - 2**n)) == 0
    assert sum(r**2 for r in (1, 2, 3)) == 14 == 6**2 - 2*11 and sp.expand((X-1)*(X-2)*(X-3) - (X**3 - 6*X**2 + 11*X - 6)) == 0
    T = [sp.Integer(1), X]
    for n in range(1, 9): T.append(sp.expand(2*X*T[n] - T[n-1]))
    assert sp.expand(T[4] - (8*X**4 - 8*X**2 + 1)) == 0
    for n in range(1, 9):
        assert sp.degree(T[n], X) == n and sp.Poly(T[n], X).LC() == 2**(n-1)
        for th in (0.3, 1.1, 2.4): assert abs(float(T[n].subs(X, math.cos(th))) - math.cos(n*th)) < 1e-9
        assert all(abs(float(T[n].subs(X, math.cos((2*k+1)*math.pi/(2*n))))) < 1e-9 for k in range(n))
    Pp = (X-1)**2*(X+2); assert sp.expand(sp.diff(Pp, X) - 3*(X-1)*(X+1)) == 0
    assert sp.expand((X**2 - sp.sqrt(2)*X + 1)*(X**2 + sp.sqrt(2)*X + 1) - (X**4 + 1)) == 0 and 2 - 4 < 0
    assert sp.degree(sp.expand((X**2 + X) + (-X**2)), X) == 1
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    import sympy as sp
    X = sp.symbols('X')
    P = X**4 - 3*X**2 + X + 5   # M6
    q, r = sp.div(P, X - 2, X); assert q == X**3 + 2*X**2 + X + 3 and r == 11 == P.subs(X, 2)
    c = [1, 0, -3, 1, 5]; h = [c[0]]
    for k in c[1:]: h.append(h[-1]*2 + k)
    assert h == [1, 2, 1, 3, 11]
    L = sp.interpolate([(-1, 2), (0, 1), (1, 4)], X)   # M7
    assert sp.expand(L - (2*X**2 + X + 1)) == 0
    assert sp.expand(X*(X - 1) + 1 - X**2 + 2*X*(X + 1) - (2*X**2 + X + 1)) == 0
    assert sp.expand((X**2 - sp.sqrt(2)*X + 1)*(X**2 + sp.sqrt(2)*X + 1) - (X**4 + 1)) == 0   # M8
    assert sp.simplify((2 - sp.sqrt(2))*(2 + sp.sqrt(2)) - 2) == 0
    assert sp.simplify(sp.apart((3*X + 5)/((X + 1)*(X + 2)), X) - (2/(X + 1) + 1/(X + 2))) == 0   # M9
    assert sp.Rational(5, 2) == 2 + sp.Rational(1, 2)
    R = sp.expand(sp.diff((X**2 - 1)**3, X, 3)); assert R == 120*X**3 - 72*X   # M10
    roots = sp.solve(R, X); assert len(roots) == 3 and all(-1 < sp.N(t) < 1 for t in roots)
    assert sp.simplify(R.subs(X, sp.sqrt(sp.Rational(3, 5)))) == 0 and abs(float(sp.sqrt(0.6)) - 0.7745966692) < 1e-9
    for n in range(1, 8):
        D = sp.Poly(sp.diff((X**2 - 1)**n, X, n), X); assert len(D.real_roots()) == n and all(-1 < t < 1 for t in D.nroots())



def verifier():
    _v0()
    _verifier_meth2()
