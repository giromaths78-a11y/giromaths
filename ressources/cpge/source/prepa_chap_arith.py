# Cours CPGE « Arithmétique dans Z » (MPSI / PCSI), KaTeX, verifier() numérique.
import math
from math import gcd

ID, TITRE, AN = "arith", "Arithmétique dans ℤ", 1
RESUME = "Division euclidienne, pgcd, Bézout, Gauss, nombres premiers, congruences, petit théorème de Fermat, Wilson. Preuves, pièges, exercices niveau grandes prépas."
PLAN = [("r1", "Division euclidienne et pgcd"), ("r2", "Bézout et Gauss"), ("r3", "Nombres premiers"),
        ("r4", "Congruences, Fermat, Wilson"), ("r9", "Méthodes"), ("r5", "Exercices et série grandes prépas"), ("rp", "⚠ Pièges classiques"), ("r7", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $a=bq+r$, $0\le r<|b|$ ; $\gcd(a,b)=d\iff\exists u,v,\ au+bv=d$ (Bézout) ; $a\mid bc$ et $a\wedge b=1\Rightarrow a\mid c$ (Gauss) ; $p$ premier $\Rightarrow a^p\equiv a\ [p]$ (Fermat) ; $(p-1)!\equiv-1\ [p]$ (Wilson).
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours.</div>

<h2 class="pc-th" id="r1">1. Division euclidienne et pgcd</h2>
<div class="th"><b>Théorème 1 (division euclidienne).</b> Pour $a\in\mathbb Z$ et $b\in\mathbb N^*$, il existe un unique couple $(q,r)\in\mathbb Z\times\mathbb N$ avec $a=bq+r$ et $0\le r<b$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $a\in\mathbb Z$, $b\in\mathbb N^*$.</p>
<p>(1) <b>Existence.</b> Soit $E=\{a-bk\ :\ k\in\mathbb Z\}\cap\mathbb N$. Il est non vide : pour $k=-|a|$, $a-bk=a+b|a|\ge a+|a|\ge0$ car $b\ge1$. Toute partie non vide de $\mathbb N$ a un plus petit élément : notons $r=a-bq$ celui de $E$. Si on avait $r\ge b$, alors $r-b=a-b(q+1)$ serait un élément de $E$ strictement plus petit que $r$, ce qui contredit la minimalité. Donc $0\le r<b$ et $a=bq+r$.</p>
<p>(2) <b>Unicité.</b> Supposons $bq+r=bq'+r'$ avec $0\le r,r'<b$. Alors $b|q-q'|=|r'-r|<b$ (deux éléments de $[0,b[$ sont à distance $<b$), d'où $|q-q'|<1$, donc $q=q'$ puisque ce sont des entiers, puis $r=r'$. ∎</p></details>
<div class="df"><b>Définition 2.</b> $\gcd(a,b)$ (noté aussi $a\wedge b$) est le plus grand entier $d\ge1$ qui divise $a$ et $b$ ($(a,b)\ne(0,0)$). Algorithme d'Euclide : $\gcd(a,b)=\gcd(b,r)$ où $r$ est le reste de $a$ par $b$ ; le dernier reste non nul est le pgcd.</div>
<div class="exm"><b>Exemple 1.</b> $\gcd(252,198)$ : $252=198+54$, $198=3\cdot54+36$, $54=36+18$, $36=2\cdot18$ : le pgcd est $18$ ✓.</div>

<h2 class="pc-th" id="r2">2. Bézout et Gauss</h2>
<div class="th"><b>Théorème 3 (Bézout).</b> Si $d=\gcd(a,b)$, il existe $u,v\in\mathbb Z$ avec $au+bv=d$. En particulier $a\wedge b=1\iff\exists u,v,\ au+bv=1$. Plus généralement, l'équation $ax+by=c$ a des solutions entières si et seulement si $d\mid c$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $a,b\in\mathbb Z$ non tous deux nuls, $d=\gcd(a,b)$ ; on note $\mathcal C=\{au+bv\ :\ u,v\in\mathbb Z\}$.</p>
<p>(1) <b>$d\in\mathcal C$.</b> L'ensemble $\mathcal C\cap\mathbb N^*$ est non vide (il contient $a\cdot a+b\cdot b>0$) ; soit $m=au_0+bv_0$ son plus petit élément. Division euclidienne de $a$ par $m$ : $a=mq+r$ avec $0\le r<m$. Alors $r=a-mq=a(1-qu_0)+b(-qv_0)\in\mathcal C$ ; si $r>0$, $r$ serait un élément de $\mathcal C\cap\mathbb N^*$ plus petit que $m$ : impossible. Donc $r=0$ et $m\mid a$ ; de même $m\mid b$. Ainsi $m$ est un diviseur commun, donc $m\le d$.</p>
<p>(2) <b>$m=d$.</b> Comme $d\mid a$ et $d\mid b$, $d$ divise $au_0+bv_0=m$, et $m>0$, donc $d\le m$. Avec (1) : $m=d$, c'est-à-dire $au_0+bv_0=d$.</p>
<p>(3) <b>Cas $d=1$.</b> Si $a\wedge b=1$, (2) donne $u,v$ avec $au+bv=1$. Réciproquement, si $au+bv=1$, tout diviseur commun de $a$ et $b$ divise $1$, donc $d=1$.</p>
<p>(4) <b>Équation $ax+by=c$.</b> Si elle a une solution entière, $d$ divise $ax+by=c$. Réciproquement, si $c=dk$, alors $(x,y)=(u_0k,v_0k)$ est solution d'après (2). ∎</p></details>
<div class="th"><b>Théorème 4 (Gauss).</b> Si $a\mid bc$ et $a\wedge b=1$, alors $a\mid c$. Corollaire (lemme d'Euclide) : si $p$ est premier et $p\mid bc$, alors $p\mid b$ ou $p\mid c$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $a\mid bc$ et $a\wedge b=1$.</p>
<p>(1) <b>Gauss.</b> Par Bézout, $au+bv=1$ avec $u,v\in\mathbb Z$. En multipliant par $c$ : $c=acu+bcv$. L'entier $a$ divise $acu$ ; il divise aussi $bcv$ car $a\mid bc$. Donc $a$ divise la somme, c'est-à-dire $c$.</p>
<p>(2) <b>Lemme d'Euclide.</b> Soit $p$ premier avec $p\mid bc$. Si $p\nmid b$ : $p\wedge b$ est un diviseur positif de $p$, donc vaut $1$ ou $p$, et ne peut valoir $p$ puisque $p\nmid b$ ; ainsi $p\wedge b=1$ et (1) donne $p\mid c$. Donc $p\mid b$ ou $p\mid c$. ∎</p></details>
<div class="exm"><b>Exemple 2 (équation diophantienne).</b> $15x+21y=9$ : $\gcd=3\mid9$ donne $5x+7y=3$. Bézout : $5\cdot3-7\cdot2=1$, donc $(x_0,y_0)=(9,-6)$ ($15\cdot9-21\cdot6=9$ ✓). Si $(x,y)$ est solution, $5(x-9)=-7(y+6)$ : $5\mid7(y+6)$ avec $5\wedge7=1$, donc $y+6=5t$ (Gauss) ; les solutions sont $(9+7t,\,-6-5t)$, $t\in\mathbb Z$.</div>

<h2 class="pc-th" id="r3">3. Nombres premiers</h2>
<div class="th"><b>Théorème 5.</b> (i) Tout entier $n\ge2$ est produit de nombres premiers, de façon unique à l'ordre près. (ii) Il y a une infinité de nombres premiers.</div>
<details class="pf"><summary>Preuve</summary><p>(i) <b>Existence, par récurrence forte.</b> Soit $n\ge2$ et supposons que tout entier $m$ avec $2\le m<n$ est produit de nombres premiers. Si $n$ est premier, c'est un produit à un facteur. Sinon $n=ab$ avec $1<a<n$ et $1<b<n$ ; par hypothèse, $a$ et $b$ sont produits de nombres premiers, donc $n$ aussi (on met bout à bout les deux produits).</p>
<p>(i) <b>Unicité, par récurrence sur $r$.</b> Montrons : si $p_1\cdots p_r=q_1\cdots q_s$ avec tous les $p_i$ et $q_j$ premiers ($r,s\ge1$), alors $r=s$ et les $q_j$ sont les $p_i$ à l'ordre près. Le nombre premier $p_1$ divise $q_1\cdots q_s$ ; par le lemme d'Euclide appliqué de proche en proche, $p_1$ divise un $q_j$, et comme $q_j$ est premier et $p_1>1$, $p_1=q_j$. On simplifie par $p_1\ne0$ : $p_2\cdots p_r=\prod_{i\ne j}q_i$. Si $r=1$, le membre de gauche vaut $1$, donc le produit de droite est vide (chaque $q_i\ge2$) et $s=1$. Si $r\ge2$, le membre de gauche est $\ge2$, donc le produit de droite n'est pas vide, et l'hypothèse de récurrence (au rang $r-1$) conclut.</p>
<p>(ii) <b>Infinité, par l'absurde.</b> Supposons l'ensemble des nombres premiers fini : $\{p_1,\dots,p_k\}$ (non vide, il contient $2$). Posons $N=p_1\cdots p_k+1\ge2$. D'après l'existence en (i), $N$ possède un diviseur premier $p$, donc $p=p_i$ pour un $i$. Alors $p$ divise $p_1\cdots p_k$ et $N$, donc divise leur différence $N-p_1\cdots p_k=1$ : contradiction avec $p\ge2$. ∎</p></details>
<div class="exm"><b>Exemple 3.</b> $\sqrt2\notin\mathbb Q$ : si $\sqrt2=\frac pq$ avec $p\wedge q=1$, alors $p^2=2q^2$, donc $2\mid p^2$, $2\mid p$ (Euclide), $p=2p'$, $2p'^2=q^2$ et $2\mid q$ : contradiction avec $p\wedge q=1$.</div>

<h2 class="pc-th" id="r4">4. Congruences, Fermat, Wilson</h2>
<div class="df"><b>Définition 6.</b> $a\equiv b\ [n]$ si $n\mid a-b$. Cette relation est compatible avec $+$ et $\times$ : on peut additionner, multiplier et élever à une puissance, mais <em>pas</em> simplifier par un facteur non premier avec $n$ ni diviser.</div>
<div class="th"><b>Théorème 7 (Fermat).</b> Si $p$ est premier, $a^p\equiv a\ [p]$ pour tout $a\in\mathbb Z$ ; et si $p\nmid a$, $a^{p-1}\equiv1\ [p]$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèse.</b> $p$ est premier.</p>
<p>(1) <b>$p\mid\binom pk$ pour $1\le k\le p-1$.</b> On a $k!\,(p-k)!\,\binom pk=p!$, donc $p$ divise $k!\,(p-k)!\binom pk$. Or $p$ est premier avec $k!\,(p-k)!$ : c'est un produit d'entiers compris entre $1$ et $p-1$, dont aucun n'est divisible par $p$ (lemme d'Euclide). Par le théorème de Gauss, $p\mid\binom pk$.</p>
<p>(2) <b>$(a+1)^p\equiv a^p+1\ [p]$.</b> Par le binôme de Newton, $(a+1)^p=\sum_{k=0}^p\binom pka^k$ ; d'après (1), les termes $1\le k\le p-1$ sont divisibles par $p$, il reste $a^p+1$ modulo $p$.</p>
<p>(3) <b>$a^p\equiv a\ [p]$ pour $a\in\mathbb N$, par récurrence.</b> $0^p=0$. Si $a^p\equiv a$, alors par (2) $(a+1)^p\equiv a^p+1\equiv a+1$.</p>
<p>(4) <b>Entiers négatifs.</b> Si $a<0$, il existe $a'\in\mathbb N$ avec $a\equiv a'\ [p]$ ; alors $a^p\equiv a'^p\equiv a'\equiv a$.</p>
<p>(5) <b>Cas $p\nmid a$.</b> De $a^p\equiv a$ on tire $p\mid a(a^{p-1}-1)$. Comme $p\nmid a$, le lemme d'Euclide donne $p\mid a^{p-1}-1$, c'est-à-dire $a^{p-1}\equiv1\ [p]$. ∎</p></details>
<div class="th"><b>Théorème 8 (Wilson).</b> Si $p$ est premier, $(p-1)!\equiv-1\ [p]$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèse.</b> $p$ est premier.</p>
<p>(1) <b>Cas $p=2$.</b> $(p-1)!=1\equiv-1\ [2]$.</p>
<p>(2) <b>Cas $p\ge3$ : inverses.</b> Soit $a\in\{1,\dots,p-1\}$. Alors $p\wedge a=1$, donc par Bézout il existe $u,v$ avec $au+pv=1$, soit $au\equiv1\ [p]$. Notons $a'$ le reste de $u$ dans la division par $p$ : $aa'\equiv1$, et $a'\ne0$ (sinon $0\equiv1$), donc $a'\in\{1,\dots,p-1\}$. Cet $a'$ est unique : si $aa'\equiv aa''\equiv1$, alors $a'\equiv a'(aa'')=(aa')a''\equiv a''$, et deux éléments de $\{1,\dots,p-1\}$ congrus modulo $p$ sont égaux. De plus $(a')'=a$.</p>
<p>(3) <b>Points fixes.</b> $a=a'\iff a^2\equiv1\iff p\mid(a-1)(a+1)\iff p\mid a-1$ ou $p\mid a+1$ (lemme d'Euclide) $\iff a=1$ ou $a=p-1$, pour $1\le a\le p-1$.</p>
<p>(4) <b>Regroupement.</b> L'application $a\mapsto a'$ est une involution de $\{2,\dots,p-2\}$ sans point fixe (d'après (3), et elle laisse stable cet ensemble puisque $1'=1$ et $(p-1)'=p-1$). Cet ensemble se partitionne donc en paires $\{a,a'\}$, de produit $aa'\equiv1$. Ainsi $(p-1)!=1\cdot(p-1)\cdot\prod_{\text{paires}}aa'\equiv p-1\equiv-1\ [p]$. ∎</p></details>
<div class="exm"><b>Exemple 4.</b> $3^{100}\bmod7$ : $3^6\equiv1$ (Fermat) et $100=6\cdot16+4$, donc $3^{100}\equiv3^4=81\equiv4$ ✓. $7^{2026}\bmod100$ : $7^2=49$, $7^4=2401\equiv1\ [100]$ ; $2026=4\cdot506+2$ : $\equiv49$ ✓.</div>

<h2 class="pc-th" id="r9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Calculer un pgcd et une relation de Bézout.</b><ol><li>Algorithme d'Euclide : divisions successives, le pgcd est le dernier reste non nul.</li><li><b>Remonter</b> les égalités pour exprimer le pgcd comme combinaison.</li></ol><em>Exemple.</em> $252=198+54$, $198=3\cdot54+36$, $54=36+18$ : $18=54-36=54-(198-3\cdot54)=4\cdot54-198=4(252-198)-198=4\cdot252-5\cdot198$ ✓ ($1008-990=18$).</div>
<div class="meth"><b>Méthode 2 — Résoudre $ax+by=c$ dans $\mathbb Z^2$.</b><ol><li>Calculer $d=\gcd(a,b)$ ; si $d\nmid c$, aucune solution.</li><li>Diviser par $d$ : $a'x+b'y=c'$ avec $a'\wedge b'=1$.</li><li>Solution particulière par Bézout.</li><li>Solutions générales par Gauss : $(x_0+b't,\,y_0-a't)$.</li></ol><em>Exemple.</em> Exemple 2 ($15x+21y=9$).</div>
<div class="meth"><b>Méthode 3 — Résoudre une congruence $ax\equiv b\ [n]$.</b><ol><li>Si $a\wedge n=1$ : chercher l'inverse $a'$ de $a$ modulo $n$ (Bézout), puis $x\equiv a'b$.</li><li>Sinon diviser par $d=a\wedge n$ si $d\mid b$ (équation modulo $n/d$).</li></ol><em>Exemple.</em> $7x\equiv3\ [11]$ : $7\cdot8=56\equiv1$, donc $x\equiv8\cdot3=24\equiv2\ [11]$ ; contrôle $7\cdot2=14\equiv3$ ✓.</div>
<div class="meth"><b>Méthode 4 — Calculer $a^N\bmod n$.</b><ol><li>Chercher la période des puissances de $a$ modulo $n$ (ou utiliser Fermat si $n$ est premier).</li><li>Réduire l'exposant : $N=Tq+r$.</li><li>Calculer $a^r$.</li></ol><em>Exemple.</em> $3^{100}\bmod7$ et $7^{2026}\bmod100$ (Exemple 4).</div>
<div class="meth"><b>Méthode 5 — Démontrer une divisibilité.</b><ol><li>Factorisation : $a^n-b^n$ divisible par $a-b$.</li><li>Congruences : étudier tous les restes modulo $n$ (tableau).</li><li>Récurrence : $u_{n+1}=\text{(quelque chose)}\cdot u_n+\text{(multiple)}$.</li><li>Fermat/Gauss pour combiner des divisibilités premières entre elles.</li></ol><em>Exemple.</em> $7\mid8^n-1$ car $8\equiv1\ [7]$ ; $6\mid n^3-n$ par $n(n-1)(n+1)$.</div>
<div class="meth"><b>Méthode 6 — Résoudre un système de congruences (lemme chinois).</b><ol><li>Vérifier que les modules sont <b>premiers entre eux</b> deux à deux.</li><li>Écrire la première congruence en égalité : $x=a_1+n_1k$.</li><li>Reporter dans la deuxième : $a_1+n_1k\equiv a_2\ [n_2]$ ; résoudre en $k$ (Méthode 3) : $k\equiv k_0\ [n_2]$.</li><li>Remplacer : $x\equiv a_1+n_1k_0\ [n_1n_2]$ ; répéter pour la congruence suivante ; contrôler dans chaque congruence.</li></ol><em>Exemple chiffré.</em> $x\equiv2\ [3]$ et $x\equiv3\ [5]$ : $x=2+3k$, $2+3k\equiv3\ [5]\iff3k\equiv1\ [5]\iff k\equiv2\ [5]$ (car $3\times2=6\equiv1$), donc $x=8+15m$. Contrôle : $8=2\cdot3+2$ et $8=5+3$ ✓. On ajoute $x\equiv2\ [7]$ : $8+15m\equiv2\ [7]\iff1+m\equiv2\ [7]$ (car $8\equiv1$ et $15\equiv1$), soit $m\equiv1\ [7]$ et $x\equiv23\ [105]$. Contrôle : $23\equiv2\ [3]$, $23\equiv3\ [5]$, $23\equiv2\ [7]$ ✓.<br><em>À éviter.</em> Appliquer la méthode avec des modules non premiers entre eux sans tester la compatibilité (par exemple $x\equiv1\ [4]$ et $x\equiv2\ [6]$ est impossible : parités contradictoires).</div>
<div class="meth"><b>Méthode 7 — Calculer une valuation $v_p(n!)$ (formule de Legendre).</b><ol><li>$v_p(n!)=\sum_{k\ge1}\Big\lfloor\frac n{p^k}\Big\rfloor$ (la somme s'arrête quand $p^k>n$).</li><li>Chaque terme compte les multiples de $p^k$ dans $\{1,\dots,n\}$.</li><li>Nombre de zéros terminaux de $n!$ : $\min(v_2,v_5)=v_5(n!)$.</li></ol><em>Exemple chiffré.</em> $v_5(100!)=\lfloor\frac{100}5\rfloor+\lfloor\frac{100}{25}\rfloor=20+4=24$ : $100!$ se termine par $24$ zéros. $v_2(100!)=50+25+12+6+3+1=97\ge24$ ✓.<br><em>À éviter.</em> Compter seulement $\lfloor\frac n p\rfloor$ (on oublie les multiples de $p^2$, qui comptent deux fois).</div>
<div class="meth"><b>Méthode 8 — Montrer qu'une équation n'a pas de solution entière (réduction modulo $m$).</b><ol><li>Choisir un module $m$ où les carrés (cubes…) prennent peu de valeurs : $m=4,8$ pour les carrés, $9$ pour les cubes, $7$ ou $13$ pour d'autres puissances.</li><li>Dresser la <b>table des valeurs</b> de $x^k\bmod m$.</li><li>Constater que le membre de gauche ne peut pas atteindre la valeur du membre de droite.</li></ol><em>Exemple chiffré.</em> $x^2+y^2=2023$ : un carré est $\equiv0$ ou $1\ [4]$, donc $x^2+y^2\in\{0,1,2\}\ [4]$ ; or $2023=4\cdot505+3\equiv3\ [4]$ : impossible. De même $x^3+y^3+z^3=4$ est impossible, car un cube est $\equiv0,\pm1\ [9]$ et une somme de trois tels résidus ne vaut jamais $4$.<br><em>À éviter.</em> Choisir un module « au hasard » : si la table contient toutes les classes, aucune conclusion.</div>
<div class="meth"><b>Méthode 9 — Montrer qu'un entier est composé (identités de factorisation).</b><ol><li>Chercher une factorisation algébrique : $a^2-b^2$, $a^n-b^n$, $n^4+4=(n^2+2n+2)(n^2-2n+2)$ (Sophie Germain).</li><li>Vérifier que <b>chaque facteur est $>1$</b> pour les valeurs concernées.</li><li>Pour tester la primalité d'un entier $N$ : divisibilité par les premiers $\le\sqrt N$.</li></ol><em>Exemple chiffré.</em> $n^4+4$ est composé pour $n\ge2$ : $n=3$ : $85=17\times5$ avec $n^2+2n+2=17$ et $n^2-2n+2=5$ ✓. Pour $n=1$, $n^2-2n+2=1$ : $5$ est premier (le facteur vaut $1$). Test : $N=211$, $\sqrt N<15$, premiers à tester $2,3,5,7,11,13$ : aucun ne divise, donc $211$ est premier.<br><em>À éviter.</em> Oublier de vérifier que les facteurs ne sont pas $1$.</div>
<div class="meth"><b>Méthode 10 — Compter ou sommer les diviseurs.</b><ol><li>Décomposer $n=\prod p_i^{a_i}$.</li><li>Nombre de diviseurs : $d(n)=\prod(a_i+1)$ (choisir l'exposant de chaque $p_i$ entre $0$ et $a_i$).</li><li>Somme des diviseurs : $\sigma(n)=\prod\frac{p_i^{a_i+1}-1}{p_i-1}$.</li></ol><em>Exemple chiffré.</em> $360=2^3\cdot3^2\cdot5$ : $d=4\cdot3\cdot2=24$, $\sigma=15\cdot13\cdot6=1170$. Contrôle : $d(12)=6$ ($1,2,3,4,6,12$), $\sigma(12)=28=7\cdot4$ ✓.<br><em>À éviter.</em> Appliquer ces formules sans avoir une décomposition en facteurs <em>premiers</em>.</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé demande…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>$\gcd(a,b)$ et une relation $au+bv=d$</td><td>Euclide et remontée (Méthode 1)</td></tr>
<tr><td>$ax+by=c$ ou $ax\equiv b\ [n]$</td><td>diviser par le pgcd, solution particulière, solution générale (Méthodes 2, 3)</td></tr>
<tr><td>plusieurs congruences simultanées</td><td>lemme chinois pas à pas (Méthode 6)</td></tr>
<tr><td>$a^N\bmod n$ avec $N$ grand</td><td>ordre, Fermat–Euler, chercher une puissance $\equiv1$ (Méthode 4)</td></tr>
<tr><td>« montrer que $n$ divise… »</td><td>récurrence, modulo, factorisation (Méthode 5)</td></tr>
<tr><td>« pas de solution entière »</td><td>réduction modulo $m$ (Méthode 8)</td></tr>
<tr><td>$v_p(n!)$, zéros terminaux</td><td>formule de Legendre (Méthode 7)</td></tr>
<tr><td>$d(n)$, $\sigma(n)$</td><td>décomposition en facteurs premiers (Méthode 10)</td></tr>
</tbody></table>
<h2 class="pc-th" id="r5">5. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Divisibilité par 30</h3><p>Montrer que $30\mid n^5-n$ pour tout $n\in\mathbb Z$.</p>
<details><summary>Solution</summary><div>$n^5-n=n(n-1)(n+1)(n^2+1)$ : trois entiers consécutifs donnent la divisibilité par $2$ et par $3$ ; Fermat avec $p=5$ donne $5\mid n^5-n$. Comme $2,3,5$ sont deux à deux premiers entre eux, $30\mid n^5-n$ (Gauss) ✓ (contrôle $n=2$ : $30$).</div></details></div>
<div class="pc-ex"><h3><span>2</span>Carrés modulo 4</h3><p>Montrer qu'aucun entier de la forme $4k+3$ n'est somme de deux carrés.</p>
<details><summary>Solution</summary><div>Un carré est $\equiv0$ ou $1\ [4]$ ($n$ pair : $0$ ; $n$ impair : $(2m+1)^2=4m(m+1)+1$). Une somme de deux carrés est donc $\equiv0,1,2\ [4]$, jamais $3$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>3</span>Pgcd de nombres de Mersenne</h3><p>Montrer $\gcd(2^a-1,2^b-1)=2^{\gcd(a,b)}-1$.</p>
<details><summary>Solution</summary><div>Si $a=bq+r$, comme $2^b\equiv1\ [2^b-1]$ on a $2^a=2^r(2^b)^q\equiv2^r\ [2^b-1]$, donc $2^a-1\equiv2^r-1$ et $\gcd(2^a-1,2^b-1)=\gcd(2^b-1,2^r-1)$. L'algorithme d'Euclide sur les exposants $(a,b)\to(b,r)\to\dots\to(g,0)$ avec $g=\gcd(a,b)$ conduit à $\gcd(2^g-1,2^0-1)=\gcd(2^g-1,0)=2^g-1$ ✓. Contrôle : $\gcd(2^{12}-1,2^{18}-1)=63=2^6-1$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>4</span>Diviseurs premiers de $n^2+1$</h3><p>Montrer que tout nombre premier impair $p$ divisant $n^2+1$ vérifie $p\equiv1\ [4]$.</p>
<details><summary>Solution</summary><div>$n^2\equiv-1\ [p]$ donc $p\nmid n$ et, avec $p=2m+1$, $n^{p-1}=(n^2)^m\equiv(-1)^m$. Fermat donne $n^{p-1}\equiv1$ : $(-1)^m\equiv1\ [p]$, donc $m$ est pair (car $-1\not\equiv1$ pour $p$ impair), c'est-à-dire $p=2m+1\equiv1\ [4]$ ✓. Contrôle : $n=4$ : $17=4\cdot4+1$ ; $n=6$ : $37=4\cdot9+1$.</div></details></div>

<h2 class="pc-th" id="rp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$a\mid bc\Rightarrow a\mid b$ ou $a\mid c$</td><td>Vrai seulement si $a$ est premier. Contre-exemple : $6\mid2\cdot3$, mais $6\nmid2$ et $6\nmid3$.</td></tr>
<tr><td>$ac\equiv bc\ [n]\Rightarrow a\equiv b\ [n]$</td><td>Il faut $c\wedge n=1$ : $2\cdot1\equiv2\cdot4\ [6]$ mais $1\not\equiv4\ [6]$.</td></tr>
<tr><td>$a\mid c$ et $b\mid c\Rightarrow ab\mid c$</td><td>Il faut $a\wedge b=1$ : $4\mid12$ et $6\mid12$ mais $24\nmid12$.</td></tr>
<tr><td>Fermat : $a^{p-1}\equiv1\ [p]$ pour tout $a$</td><td>Il faut $p\nmid a$ ; pour tout $a$ : $a^p\equiv a$.</td></tr>
<tr><td>Fermat avec $n$ quelconque</td><td>Faux pour $n$ non premier en général : $2^{n-1}\equiv1\ [n]$ pour $n=341=11\cdot31$ (pseudo-premier).</td></tr>
<tr><td>Le reste d'une division euclidienne peut être négatif</td><td>$0\le r<b$ ; $-7=3\cdot(-3)+2$.</td></tr>
<tr><td>Bézout : les coefficients sont uniques</td><td>Infinité de couples $(u+kb',v-ka')$.</td></tr>
<tr><td>$1$ est premier</td><td>Un premier a exactement deux diviseurs positifs ; $1$ n'est pas premier.</td></tr>
</tbody></table>

<h2 class="pc-th" id="r7">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Existence et unicité de la division euclidienne ; algorithme d'Euclide et remontée vers Bézout.</li>
<li>Bézout (plus petit élément positif de $au+bv$), puis Gauss et lemme d'Euclide.</li>
<li>Existence et unicité de la décomposition en facteurs premiers ; infinité des premiers.</li>
<li>Fermat par le binôme ; Wilson par appariement des inverses.</li>
<li>Résoudre $ax+by=c$ ; calculer $a^N\bmod n$ par période ou Fermat.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    def prime(n): return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))
    assert gcd(252, 198) == 18 and 252 == 198 + 54 and 198 == 3*54 + 36 and 54 == 36 + 18
    assert 5*3 - 7*2 == 1 and 15*9 - 21*6 == 9 and gcd(15, 21) == 3
    assert all(15*(9 + 7*t) + 21*(-6 - 5*t) == 9 for t in range(-10, 10))
    assert pow(3, 100, 7) == 4 and 3**6 % 7 == 1 and 81 % 7 == 4 and pow(7, 2026, 100) == 49 and 7**4 % 100 == 1
    assert all((n**5 - n) % 30 == 0 for n in range(-200, 200))
    assert all((a*a + b*b) % 4 != 3 for a in range(60) for b in range(60))
    assert all(gcd(2**a - 1, 2**b - 1) == 2**gcd(a, b) - 1 for a in range(1, 20) for b in range(1, 20))
    for n in range(1, 400):
        for p in range(3, 400, 2):
            if prime(p) and (n*n + 1) % p == 0: assert p % 4 == 1
    assert 17 == 4*4 + 1 and 37 == 4*9 + 1 and 4**2 + 1 == 17 and 6**2 + 1 == 37
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23): assert math.factorial(p - 1) % p == p - 1 and all(pow(a, p, p) == a % p for a in range(-30, 30))
    assert (2*3) % 6 == 0 and 2 % 6 and 3 % 6 and (2*1 - 2*4) % 6 == 0 and (1 - 4) % 6 and 12 % 4 == 0 and 12 % 6 == 0 and 12 % 24
    assert pow(2, 340, 341) == 1 and 341 == 11*31 and -7 == 3*(-3) + 2
    assert gcd(2**12 - 1, 2**18 - 1) == 63 == 2**6 - 1
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    from math import gcd, factorial, floor, isqrt
    sol = [x for x in range(105) if x % 3 == 2 and x % 5 == 3 and x % 7 == 2]   # M6
    assert sol == [23] and [x for x in range(15) if x % 3 == 2 and x % 5 == 3] == [8] and 3*2 % 5 == 1 and 8 % 3 == 2 and 8 % 5 == 3
    assert 8 % 7 == 1 and 15 % 7 == 1 and not any(x % 4 == 1 and x % 6 == 2 for x in range(120))
    def vp(n, p):
        s, q = 0, p
        while q <= n: s += n//q; q *= p
        return s
    def vfact(n, p):
        f, s = factorial(n), 0
        while f % p == 0: f //= p; s += 1
        return s
    assert all(vp(n, p) == vfact(n, p) for n in range(1, 130) for p in (2, 3, 5, 7))   # M7
    assert vp(100, 5) == 24 and vp(100, 2) == 97 and 100//5 + 100//25 == 24 and 50 + 25 + 12 + 6 + 3 + 1 == 97
    assert len(str(factorial(100))) - len(str(factorial(100)).rstrip('0')) == 24
    assert {x*x % 4 for x in range(40)} == {0, 1} and 2023 % 4 == 3 and 2023 == 7*17**2   # M8
    assert not any(x*x + y*y == 2023 for x in range(46) for y in range(46))
    assert {x**3 % 9 for x in range(18)} == {0, 1, 8} and all((a + b + c) % 9 != 4 for a in (0, 1, 8) for b in (0, 1, 8) for c in (0, 1, 8))
    assert all((n**4 + 4) == (n*n + 2*n + 2)*(n*n - 2*n + 2) for n in range(-20, 20))   # M9
    assert 85 == 17*5 and 3*3 + 6 + 2 == 17 and 9 - 6 + 2 == 5 and 1 - 2 + 2 == 1 and 1 + 4 == 5
    assert all(211 % p for p in (2, 3, 5, 7, 11, 13)) and isqrt(211) == 14
    assert all(((n**4 + 4) % 1 == 0) and (n*n - 2*n + 2 > 1) for n in range(2, 50))
    def d(n): return sum(1 for k in range(1, n+1) if n % k == 0)   # M10
    def sg(n): return sum(k for k in range(1, n+1) if n % k == 0)
    assert d(360) == 24 == 4*3*2 and sg(360) == 1170 == 15*13*6 and d(12) == 6 and sg(12) == 28 == 7*4
    assert (2**4 - 1)//(2 - 1) == 15 and (3**3 - 1)//2 == 13 and (5**2 - 1)//4 == 6



def verifier():
    _v0()
    _verifier_meth2()
