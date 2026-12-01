# Cours CPGE « Suites réelles » (MPSI / PCSI) : rédaction maison, KaTeX. verifier() recontrôle chaque exemple chiffré.
import math

ID, TITRE, AN = "suites", "Suites réelles", 1
RESUME = "Convergence, monotonie, suites adjacentes, Bolzano-Weierstrass, récurrences linéaires, suites u(n+1)=f(u(n)), Cesàro, comparaison. Preuves, pièges, exercices niveau grandes prépas."

PLAN = [("s1", "Convergence : bases"), ("s2", "Monotonie, adjacentes, Bolzano-Weierstrass"), ("s3", "Suites usuelles"),
        ("s4", "Suites u(n+1)=f(u(n))"), ("s5", "Cesàro et comparaison"), ("s9", "Méthodes"), ("s6", "Exercices et série grandes prépas"),
        ("sp", "⚠ Pièges classiques"), ("s8", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Prérequis.</b> Propriété de la borne supérieure de $\mathbb R$, continuité, trinôme, récurrence.
<b>Synthèse.</b> $u_n\to\ell\iff\forall\varepsilon>0,\exists N,\forall n\ge N,\ |u_n-\ell|\le\varepsilon$ ; croissante majorée $\Rightarrow$ convergente ; $u_{n+1}=f(u_n)$ : <i>intervalle stable, monotonie, point fixe</i> ; $u_n\to\ell\Rightarrow\frac1n\sum u_k\to\ell$.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> style concours. Les preuves sont exigibles.</div>

<h2 class="pc-th" id="s1">1. Convergence : bases</h2>

<div class="df"><b>Définition 1.</b> $u_n\to\ell\in\mathbb R$ si $\forall\varepsilon>0,\ \exists N\in\mathbb N,\ \forall n\ge N,\ |u_n-\ell|\le\varepsilon$. On dit que $u_n\to+\infty$ si $\forall A,\exists N,\forall n\ge N,\ u_n\ge A$.</div>

<div class="th"><b>Proposition 2.</b> (i) La limite est unique. (ii) Une suite convergente est bornée. (iii) Si $u_n\to\ell$ et $v_n\to\ell'$ alors $u_n+v_n\to\ell+\ell'$ et $u_nv_n\to\ell\ell'$. (iv) Si $u_n\to\ell>0$ alors $u_n>0$ à partir d'un certain rang.</div>
<details class="pf"><summary>Preuve</summary><p><b>Définition.</b> $u_n\to\ell$ signifie : $\forall\varepsilon>0,\ \exists N,\ \forall n\ge N,\ |u_n-\ell|\le\varepsilon$.</p>
<p>(i) <b>Unicité.</b> Supposons $u_n\to\ell$ et $u_n\to\ell'$ avec $\ell\ne\ell'$. Posons $\varepsilon=\frac{|\ell-\ell'|}3>0$. À partir d'un rang, $|u_n-\ell|\le\varepsilon$ et $|u_n-\ell'|\le\varepsilon$, donc $|\ell-\ell'|\le|\ell-u_n|+|u_n-\ell'|\le2\varepsilon<|\ell-\ell'|$ : contradiction.</p>
<p>(ii) <b>Bornitude.</b> Avec $\varepsilon=1$, il existe $N$ tel que $|u_n|\le|\ell|+1$ pour $n\ge N$. Alors $|u_n|\le\max\big(|u_0|,\dots,|u_{N-1}|,|\ell|+1\big)$ pour tout $n$.</p>
<p>(iii) <b>Somme.</b> Pour $\varepsilon>0$, on prend $N$ tel que $|u_n-\ell|\le\frac\varepsilon2$ et $|v_n-\ell'|\le\frac\varepsilon2$ pour $n\ge N$ ; alors $|(u_n+v_n)-(\ell+\ell')|\le\varepsilon$. <b>Produit.</b> $u_nv_n-\ell\ell'=(u_n-\ell)v_n+\ell(v_n-\ell')$. Par (ii), $|v_n|\le M$ pour tout $n$. Donc $|u_nv_n-\ell\ell'|\le M|u_n-\ell|+|\ell||v_n-\ell'|$, somme de deux termes qui tendent vers $0$ : pour $\varepsilon>0$ on choisit $N$ tel que $|u_n-\ell|\le\frac\varepsilon{2(M+1)}$ et $|v_n-\ell'|\le\frac\varepsilon{2(|\ell|+1)}$ pour $n\ge N$, ce qui donne $|u_nv_n-\ell\ell'|\le\varepsilon$.</p>
<p>(iv) <b>Signe.</b> Si $\ell>0$, avec $\varepsilon=\frac\ell2>0$ on a $|u_n-\ell|\le\frac\ell2$ à partir d'un rang, donc $u_n\ge\frac\ell2>0$. ∎</p></details>

<div class="th"><b>Théorème 3 (inégalités et gendarmes).</b> (i) Si $u_n\le v_n$ à partir d'un rang et $u_n\to\ell$, $v_n\to\ell'$ alors $\ell\le\ell'$. (ii) Si $u_n\le v_n\le w_n$ et $u_n\to\ell$, $w_n\to\ell$ alors $v_n\to\ell$.</div>
<details class="pf"><summary>Preuve</summary><p>(i) <b>Passage à la limite dans une inégalité.</b> Supposons $u_n\le v_n$ pour $n\ge N_0$, $u_n\to\ell$, $v_n\to\ell'$. Posons $w_n=v_n-u_n$ : $w_n\ge0$ pour $n\ge N_0$ et $w_n\to\ell'-\ell$ (Proposition 2 (iii)). Si l'on avait $\ell'-\ell<0$, alors $-w_n\to\ell-\ell'>0$ et la Proposition 2 (iv) donnerait $-w_n>0$, c'est-à-dire $w_n<0$, à partir d'un rang : contradiction. Donc $\ell\le\ell'$.</p>
<p>(ii) <b>Gendarmes.</b> Supposons $u_n\le v_n\le w_n$ à partir d'un rang, $u_n\to\ell$ et $w_n\to\ell$. Soit $\varepsilon>0$ ; à partir d'un rang, $\ell-\varepsilon\le u_n$ et $w_n\le\ell+\varepsilon$, donc $\ell-\varepsilon\le u_n\le v_n\le w_n\le\ell+\varepsilon$, c'est-à-dire $|v_n-\ell|\le\varepsilon$. ∎</p></details>
<div class="att"><b>⚠ Piège.</b> Les inégalités strictes deviennent larges à la limite : $\frac1n>0$ mais $\lim\frac1n=0$.</div>

<h2 class="pc-th" id="s2">2. Monotonie, adjacentes, Bolzano-Weierstrass</h2>

<div class="th"><b>Théorème 4 (convergence monotone).</b> Une suite croissante et majorée converge, vers $\sup_nu_n$. Une suite croissante non majorée tend vers $+\infty$. (Énoncé symétrique pour une suite décroissante.)</div>
<details class="pf"><summary>Preuve</summary><p><b>Cas croissante majorée.</b> L'ensemble $\{u_n\}$ est non vide et majoré : il a une borne supérieure $M$ (propriété de la borne supérieure de $\mathbb R$). Soit $\varepsilon>0$. Le réel $M-\varepsilon$ n'est pas un majorant, donc il existe $N$ avec $u_N>M-\varepsilon$. Pour $n\ge N$, par croissance et définition de $M$ : $M-\varepsilon<u_N\le u_n\le M$, donc $|u_n-M|<\varepsilon$ : $u_n\to M$.</p>
<p><b>Cas croissante non majorée.</b> Pour tout $A$, il existe $N$ avec $u_N\ge A$ ; par croissance $u_n\ge u_N\ge A$ pour $n\ge N$ : $u_n\to+\infty$.</p>
<p><b>Cas décroissante.</b> On applique ce qui précède à $(-u_n)$. ∎</p></details>

<div class="th"><b>Théorème 5 (suites adjacentes).</b> Si $(u_n)$ est croissante, $(v_n)$ décroissante et $v_n-u_n\to0$, alors elles convergent vers la même limite $\ell$ et $u_n\le\ell\le v_n$ pour tout $n$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $(u_n)$ croissante, $(v_n)$ décroissante, $v_n-u_n\to0$.</p>
<p>(1) <b>$u_n\le v_n$.</b> La suite $w_n=v_n-u_n$ est décroissante (somme d'une décroissante et de l'opposée d'une croissante) et tend vers $0$. Si $w_N<0$ pour un $N$, alors $w_n\le w_N<0$ pour $n\ge N$ et la limite serait $\le w_N<0$ : absurde. Donc $w_n\ge0$ pour tout $n$.</p>
<p>(2) <b>Convergence de chacune.</b> $u_n\le v_n\le v_0$ : $(u_n)$ est croissante et majorée, elle converge vers $\ell=\sup u_n$. De même $v_n\ge u_n\ge u_0$ : $(v_n)$ est décroissante et minorée, elle converge vers $\ell'=\inf v_n$.</p>
<p>(3) <b>Même limite et encadrement.</b> $\ell'-\ell=\lim(v_n-u_n)=0$. Comme $\ell=\sup u_n$, $u_n\le\ell$ ; comme $\ell=\ell'=\inf v_n$, $\ell\le v_n$. ∎</p></details>

<div class="exm"><b>Exemple 1 (irrationalité de $e$) ★★★.</b> Soit $u_n=\sum_{k=0}^n\frac1{k!}$ et $v_n=u_n+\frac1{n\cdot n!}$ ($n\ge1$). $(u_n)$ croît et $v_{n+1}-v_n=\frac1{(n+1)!}\Big(1+\frac1{n+1}-\frac{n+1}n\Big)=-\frac1{n(n+1)\,(n+1)!}<0$ ; et $v_n-u_n\to0$ : adjacentes, de limite $e$ (admis : $e=\lim u_n$). Si $e=\frac pq$ avec $q\ge2$ (car $2<e<3$), on aurait $u_q<e<v_q$, donc en multipliant par $q!$ : $N<q!\,e<N+\frac1q\le N+1$ avec $N=q!\,u_q\in\mathbb Z$ ; or $q!\,e=(q-1)!\,p\in\mathbb Z$ : contradiction. Donc $e\notin\mathbb Q$.</div>

<div class="th"><b>Théorème 6 (Bolzano-Weierstrass).</b> Toute suite réelle bornée possède une suite extraite convergente.</div>
<details class="pf"><summary>Preuve</summary><p><b>Lemme.</b> Toute suite réelle $(u_n)$ possède une suite extraite monotone. On appelle <i>pic</i> un indice $n$ tel que $u_m\le u_n$ pour tout $m>n$.</p>
<p>(1) <b>Infinité de pics.</b> Soient $n_0<n_1<n_2<\dots$ les pics. Comme $n_k$ est un pic et $n_{k+1}>n_k$, $u_{n_{k+1}}\le u_{n_k}$ : $(u_{n_k})$ est une suite extraite décroissante.</p>
<p>(2) <b>Nombre fini de pics.</b> Il existe $n_0$ plus grand que tous les pics. Aucun $n>n_0$ n'est un pic : pour tout $n>n_0$, il existe $m>n$ avec $u_m>u_n$. On pose $m_0=n_0+1$, puis $m_{k+1}>m_k$ tel que $u_{m_{k+1}}>u_{m_k}$ : on obtient une suite extraite strictement croissante.</p>
<p>(3) <b>Théorème.</b> Si $(u_n)$ est bornée, l'extraite monotone obtenue est bornée, donc converge d'après le Théorème 4 (convergence monotone). ∎</p></details>
<div class="th"><b>Corollaire 7.</b> $(u_n)$ converge vers $\ell$ si et seulement si $(u_{2n})$ et $(u_{2n+1})$ convergent vers $\ell$. Si une suite converge, toute suite extraite converge vers la même limite.</div>
<details class="pf"><summary>Preuve</summary><p>(1) <b>Toute extraite converge vers $\ell$.</b> Supposons $u_n\to\ell$ et soit $\varphi:\mathbb N\to\mathbb N$ strictement croissante ; alors $\varphi(n)\ge n$ (récurrence). Pour $\varepsilon>0$, soit $N$ tel que $|u_m-\ell|\le\varepsilon$ pour $m\ge N$ ; pour $n\ge N$, $\varphi(n)\ge n\ge N$, donc $|u_{\varphi(n)}-\ell|\le\varepsilon$. En particulier $(u_{2n})$ et $(u_{2n+1})$ convergent vers $\ell$.</p>
<p>(2) <b>Réciproque.</b> Supposons $u_{2n}\to\ell$ et $u_{2n+1}\to\ell$. Pour $\varepsilon>0$, il existe $N_1$ avec $|u_{2n}-\ell|\le\varepsilon$ pour $n\ge N_1$, et $N_2$ avec $|u_{2n+1}-\ell|\le\varepsilon$ pour $n\ge N_2$. Soit $N=2\max(N_1,N_2)+1$ et $m\ge N$. Si $m=2n$, alors $n\ge\max(N_1,N_2)+1>N_1$ ; si $m=2n+1$, alors $n\ge\max(N_1,N_2)\ge N_2$. Dans les deux cas $|u_m-\ell|\le\varepsilon$. ∎</p></details>
<div class="cex"><b>⚠ Contre-exemple.</b> $u_n=(-1)^n$ est bornée et diverge : ses deux extraites $u_{2n}\to1$ et $u_{2n+1}\to-1$ ont des limites différentes. Bornée $\not\Rightarrow$ convergente.</div>

<h2 class="pc-th" id="s3">3. Suites usuelles</h2>

<div class="th"><b>Théorème 8 (arithmético-géométrique).</b> Si $u_{n+1}=au_n+b$ avec $a\ne1$, alors $u_n=a^n(u_0-r)+r$ où $r=\frac b{1-a}$ (point fixe de $x\mapsto ax+b$).</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $u_{n+1}=au_n+b$ avec $a\ne1$ ; $r=\frac b{1-a}$ est bien défini.</p>
<p>(1) <b>Point fixe.</b> $r(1-a)=b$, donc $r=ar+b$.</p>
<p>(2) <b>Suite géométrique.</b> En retranchant : $u_{n+1}-r=(au_n+b)-(ar+b)=a(u_n-r)$. Par récurrence immédiate, $u_n-r=a^n(u_0-r)$ pour tout $n$.</p>
<p>(3) <b>Conclusion.</b> $u_n=a^n(u_0-r)+r$. ∎</p></details>

<div class="th"><b>Théorème 9 (récurrence linéaire d'ordre 2).</b> Soit $u_{n+2}=au_{n+1}+bu_n$ ($b\ne0$) et $r^2=ar+b$ l'équation caractéristique, de discriminant $\Delta$. Les suites solutions sont :
$\Delta>0$ : $u_n=\lambda r_1^n+\mu r_2^n$ ; $\ \Delta=0$ : $u_n=(\lambda+\mu n)r_0^n$ ; $\ \Delta<0$ (complexes $\rho e^{\pm i\theta}$) : $u_n=\rho^n(\lambda\cos n\theta+\mu\sin n\theta)$. Les constantes se déterminent par $u_0,u_1$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $a,b$ réels, $b\ne0$. L'ensemble $S$ des suites (réelles) vérifiant $u_{n+2}=au_{n+1}+bu_n$ est un espace vectoriel, et $\Phi:S\to\mathbb R^2$, $u\mapsto(u_0,u_1)$ est une bijection linéaire (la récurrence détermine la suite à partir de ses deux premiers termes, et toute donnée initiale se prolonge). Pour montrer que $S$ est décrit par une famille $\big(\lambda x_n+\mu y_n\big)$, il suffit donc de vérifier : (a) $(x_n)$ et $(y_n)$ sont dans $S$ ; (b) l'application $(\lambda,\mu)\mapsto(u_0,u_1)$ est bijective. Alors toute solution a les mêmes premiers termes qu'une unique combinaison, donc est égale à cette combinaison.</p>
<p>(1) <b>$\Delta>0$ (racines réelles $r_1\ne r_2$).</b> (a) $r^{n+2}=r^n\cdot r^2=r^n(ar+b)=ar^{n+1}+br^n$ pour $r=r_1,r_2$. (b) $(\lambda,\mu)\mapsto(\lambda+\mu,\lambda r_1+\mu r_2)$ a pour déterminant $r_2-r_1\ne0$.</p>
<p>(2) <b>$\Delta=0$ (racine double $r_0=\frac a2$).</b> $r_0\ne0$ car $r_0=0$ donnerait $b=r_0^2-ar_0=0$. (a) $r_0^n\in S$ comme en (1). Pour $u_n=nr_0^n$ : $u_{n+2}-au_{n+1}-bu_n=r_0^n\big[n(r_0^2-ar_0-b)+2r_0^2-ar_0\big]=r_0^n\cdot r_0(2r_0-a)=0$. (b) $(\lambda,\mu)\mapsto(\lambda,(\lambda+\mu)r_0)$ a pour déterminant $r_0\ne0$.</p>
<p>(3) <b>$\Delta<0$ (racines complexes conjuguées $\rho e^{\pm i\theta}$, $\rho>0$, $\sin\theta\ne0$).</b> (a) Comme en (1), la suite complexe $(\rho e^{i\theta})^n=\rho^ne^{in\theta}$ vérifie la récurrence ; $a,b$ étant réels, sa partie réelle $\rho^n\cos n\theta$ et sa partie imaginaire $\rho^n\sin n\theta$ la vérifient aussi. (b) $(\lambda,\mu)\mapsto(\lambda,\rho(\lambda\cos\theta+\mu\sin\theta))$ a pour déterminant $\rho\sin\theta\ne0$.</p>
<p>(4) <b>Constantes.</b> D'après (b), $\lambda,\mu$ sont déterminés de façon unique par $u_0$ et $u_1$. ∎</p></details>
<div class="exm"><b>Exemple 2.</b> Fibonacci $F_{n+2}=F_{n+1}+F_n$, $F_0=0,F_1=1$ : $r=\frac{1\pm\sqrt5}2$, $F_n=\frac{\varphi^n-\psi^n}{\sqrt5}$ ; contrôle : $F_{10}=55$ ✓. <br>
$u_{n+2}=u_{n+1}-u_n$, $u_0=u_1=1$ : $r=e^{\pm i\pi/3}$, $u_n=\cos\frac{n\pi}3+\frac1{\sqrt3}\sin\frac{n\pi}3$ ; contrôle : $u_2=-\frac12+\frac12=0=u_1-u_0$ ✓ (suite 6-périodique).</div>

<div class="th"><b>Croissances comparées.</b> Pour $a>0$, $b>0$, $q>1$ : $\dfrac{(\ln n)^a}{n^b}\to0$, $\dfrac{n^b}{q^n}\to0$, $\dfrac{q^n}{n!}\to0$, $\dfrac{n!}{n^n}\to0$. Formule de Stirling (admise) : $n!\sim\sqrt{2\pi n}\,(n/e)^n$.</div>
<details class="pf"><summary>Preuve</summary><p>(1) <b>$\frac{(\ln n)^a}{n^b}\to0$.</b> $\frac{(\ln n)^a}{n^b}=\Big(\frac{\ln n}{n^{b/a}}\Big)^a$ ; d'après la limite de fonctions $\frac{\ln x}{x^\alpha}\to0$ (avec $\alpha=\frac ba>0$), le quotient entre parenthèses tend vers $0$, donc aussi sa puissance $a$.</p>
<p>(2) <b>$\frac{n^b}{q^n}\to0$.</b> Posons $c=\ln q>0$ : $\frac{n^b}{q^n}=n^be^{-cn}=c^{-b}x^be^{-x}$ avec $x=cn\to+\infty$, qui tend vers $0$ par la limite $x^be^{-x}\to0$.</p>
<p>(3) <b>$\frac{q^n}{n!}\to0$.</b> Pour $w_n=\frac{q^n}{n!}>0$, $\frac{w_{n+1}}{w_n}=\frac q{n+1}\to0$ : il existe $N$ avec $\frac{w_{n+1}}{w_n}\le\frac12$ pour $n\ge N$. Par récurrence, $0\le w_n\le w_N2^{-(n-N)}$ pour $n\ge N$, et le majorant tend vers $0$ : gendarmes.</p>
<p>(4) <b>$\frac{n!}{n^n}\to0$.</b> $\frac{n!}{n^n}=\frac1n\prod_{k=2}^n\frac kn$ et chaque facteur $\frac kn\le1$ ; donc $0\le\frac{n!}{n^n}\le\frac1n\to0$. ∎</p></details>

<h2 class="pc-th" id="s4">4. Suites $u_{n+1}=f(u_n)$</h2>

<div class="th"><b>Proposition 10 (point fixe).</b> Si $u_{n+1}=f(u_n)$, $f$ continue sur un intervalle fermé $I$ stable par $f$ (c'est-à-dire $f(I)\subset I$, avec $u_0\in I$) et $u_n\to\ell$, alors $\ell\in I$ et $f(\ell)=\ell$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $f(I)\subset I$, $I$ intervalle fermé, $u_0\in I$, $u_{n+1}=f(u_n)$ et $u_n\to\ell$ ; $f$ est continue sur $I$.</p>
<p>(1) <b>La suite reste dans $I$.</b> Par récurrence : $u_0\in I$ et, si $u_n\in I$, $u_{n+1}=f(u_n)\in f(I)\subset I$.</p>
<p>(2) <b>$\ell\in I$.</b> Les $u_n$ sont dans l'intervalle fermé $I$ ; par passage à la limite dans les inégalités larges (bornes de $I$), $\ell\in I$.</p>
<p>(3) <b>$f(\ell)=\ell$.</b> $f$ est continue en $\ell$, donc $f(u_n)\to f(\ell)$ (caractérisation séquentielle). Or $f(u_n)=u_{n+1}\to\ell$ (suite extraite). Par unicité de la limite, $f(\ell)=\ell$. ∎</p></details>
<div class="meth"><b>Méthode.</b> (1) Trouver un intervalle $I$ stable contenant $u_0$ (récurrence). (2) Si $f$ est <b>croissante</b> sur $I$ : $(u_n)$ est monotone, croissante si $u_1\ge u_0$, décroissante sinon (récurrence : $u_n\le u_{n+1}\Rightarrow f(u_n)\le f(u_{n+1})$). Si $f$ est <b>décroissante</b>, $(u_{2n})$ et $(u_{2n+1})$ sont monotones de sens contraires (car $f\circ f$ est croissante). (3) Monotone et bornée : convergence (Théorème 4) ; la limite est un point fixe de $f$ dans $I$ ; on <b>élimine</b> les points fixes incompatibles avec la monotonie. (4) Si $|f'|\le k<1$ sur $I$ : $|u_{n+1}-\ell|\le k|u_n-\ell|$ (inégalité des accroissements finis), d'où $|u_n-\ell|\le k^n|u_0-\ell|$.</div>
<div class="exm"><b>Exemple 3.</b> $u_0=0$, $u_{n+1}=\sqrt{2+u_n}$. $I=[0,2]$ est stable, $f$ croissante, $u_1=\sqrt2\ge u_0$ : $(u_n)$ croît, majorée par $2$, converge vers $\ell\in[0,2]$ avec $\ell^2=2+\ell$, soit $\ell=2$ ($-1$ est exclu). Et $u_n=2\cos\frac\pi{2^{n+1}}$ : $2\cos\frac\alpha2=\sqrt{2+2\cos\alpha}$ pour $\alpha\in[0,\pi]$ ; contrôle $u_2=\sqrt{2+\sqrt2}=2\cos\frac\pi8$ ✓.
<br><b>Exemple 4 ($f$ décroissante).</b> $u_0=1$, $u_{n+1}=\frac1{1+u_n}$ : $[\frac12,1]$ est stable ($f([\frac12,1])=[\frac12,\frac23]$), $|f'(x)|=\frac1{(1+x)^2}\le\frac49$ sur cet intervalle, donc $|u_n-\ell|\le(\frac49)^n|u_0-\ell|$ avec $\ell=\frac{\sqrt5-1}2\approx0{,}618$ (solution positive de $\ell^2+\ell-1=0$). C'est $\frac{F_n}{F_{n+1}}\to\frac1\varphi$.</div>
<div class="att"><b>⚠ Piège.</b> Résoudre $\ell=f(\ell)$ ne <em>prouve pas</em> que la suite converge : $u_{n+1}=2u_n$, $u_0=1$ a pour seul point fixe $0$ et tend vers $+\infty$ ; $u_{n+1}=-u_n$ a le point fixe $0$ mais diverge.</div>

<h2 class="pc-th" id="s5">5. Cesàro et comparaison</h2>

<div class="th"><b>Théorème 11 (Cesàro).</b> Si $u_n\to\ell$ alors $\dfrac1n\displaystyle\sum_{k=1}^nu_k\to\ell$. Conséquence : si $u_{n+1}-u_n\to\ell$ alors $\frac{u_n}n\to\ell$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $u_n\to\ell$ ; on note $\sigma_n=\frac1n\sum_{k=1}^nu_k$, de sorte que $\sigma_n-\ell=\frac1n\sum_{k=1}^n(u_k-\ell)$.</p>
<p>(1) <b>Découpage.</b> Soit $\varepsilon>0$ et $N$ tel que $|u_k-\ell|\le\varepsilon$ pour $k\ge N$. Posons $C=\sum_{k=1}^{N-1}|u_k-\ell|$ (fixe). Pour $n\ge N$ : $|\sigma_n-\ell|\le\frac1n\sum_{k<N}|u_k-\ell|+\frac1n\sum_{k=N}^n|u_k-\ell|\le\frac Cn+\frac{n-N+1}n\varepsilon\le\frac Cn+\varepsilon$.</p>
<p>(2) <b>Conclusion.</b> Pour $n\ge\max(N,C/\varepsilon)$, $|\sigma_n-\ell|\le2\varepsilon$ : $\sigma_n\to\ell$.</p>
<p>(3) <b>Conséquence.</b> Si $u_{n+1}-u_n\to\ell$, on pose $v_k=u_k-u_{k-1}$ ($k\ge1$), de limite $\ell$. Par (2) appliqué à $(v_k)$ : $\frac1n\sum_{k=1}^nv_k=\frac{u_n-u_0}n\to\ell$ (télescopage). Comme $\frac{u_0}n\to0$, on obtient $\frac{u_n}n\to\ell$. ∎</p></details>
<div class="cex"><b>⚠ Contre-exemple (réciproque fausse).</b> $u_n=(-1)^n$ : la moyenne tend vers $0$ mais $(u_n)$ diverge.</div>
<div class="att"><b>⚠ Piège (équivalents).</b> $u_n\sim v_n$ signifie $u_n/v_n\to1$ (pour $v_n$ non nul). On peut multiplier, diviser, élever à une puissance fixe, mais <em>pas</em> additionner ni composer : $n+1\sim n$ et $-n\sim-n$ mais la somme donne $1\not\sim0$ ; et $e^{n+1}\not\sim e^n$ (rapport $e$). On écrit $\ln(1+u_n)\sim u_n$ seulement si $u_n\to0$.</div>

<h2 class="pc-th" id="s9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Montrer qu'une suite converge.</b><ol><li><b>Monotone et bornée</b> : étudier $u_{n+1}-u_n$ (ou le rapport) puis majorer/minorer par récurrence ; ou </li><li><b>Adjacentes</b> : deux suites de monotonies contraires dont la différence tend vers $0$ ; ou </li><li><b>Encadrement</b> : $|u_n-\ell|\le v_n\to0$ (gendarmes) ; ou </li><li><b>Définition</b> : trouver $N(\varepsilon)$ explicite (rare).</li></ol><em>Exemple.</em> $H_n-\ln n$ : décroissante et minorée par $0$ (Exercice 3) ; $\frac{\sin n}n\to0$ par encadrement $\big|\frac{\sin n}n\big|\le\frac1n$.</div>
<div class="meth"><b>Méthode 2 — Étudier $u_{n+1}=f(u_n)$.</b><ol><li>Domaine et intervalle $I$ stable : $f(I)\subset I$, $u_0\in I$ (récurrence).</li><li>Sens de variation de $f$ sur $I$ ; $f$ croissante : $(u_n)$ monotone (signe de $u_1-u_0$) ; $f$ décroissante : étudier $u_{2n}$ et $u_{2n+1}$.</li><li>Monotone et bornée : convergence ; limite $\ell$ point fixe $f(\ell)=\ell$ dans $I$.</li><li>Si $|f'|\le k<1$ : vitesse $|u_n-\ell|\le k^n|u_0-\ell|$.</li></ol><em>Exemple.</em> Exemples 3 et 4 ci-dessus ; ne <em>jamais</em> résoudre $\ell=f(\ell)$ avant d'avoir prouvé la convergence.</div>
<div class="meth"><b>Méthode 3 — Calculer une limite en levant une forme indéterminée.</b><ol><li>Polynôme/fraction : factoriser le <b>terme dominant</b>.</li><li>Différence de racines : multiplier par la <b>quantité conjuguée</b>.</li><li>Puissances $u_n^{v_n}$ : passer en $e^{v_n\ln u_n}$.</li><li>Croissances comparées : $\ln n\ll n^\alpha\ll q^n\ll n!\ll n^n$.</li><li>Équivalents : multiplier et diviser, jamais additionner.</li></ol><em>Exemple.</em> $\frac{n^2+3n}{2n^2-1}=\frac{1+3/n}{2-1/n^2}\to\frac12$ ; $\sqrt{n+1}-\sqrt n=\frac1{\sqrt{n+1}+\sqrt n}\to0$ ; $n^{1/n}=e^{\ln n/n}\to1$ ; $\big(1+\frac xn\big)^n=e^{n\ln(1+x/n)}\to e^x$.</div>
<div class="meth"><b>Méthode 4 — Montrer qu'une suite diverge.</b><ol><li>Une extraite non bornée, ou non bornée : divergence.</li><li>Deux extraites de limites différentes (Corollaire 7).</li><li>Une suite récurrente dont les seuls points fixes sont incompatibles avec la monotonie.</li></ol><em>Exemple.</em> $u_n=\cos\frac{n\pi}2$ : $u_{4k}=1$, $u_{4k+2}=-1$ ; elle diverge.</div>
<div class="meth"><b>Méthode 5 — Obtenir un équivalent d'une suite récurrente.</b><ol><li>Trouver une quantité $g(u_n)$ dont l'accroissement $g(u_{n+1})-g(u_n)$ a une limite $\ell$.</li><li>Cesàro : $\frac{g(u_n)}n\to\ell$.</li><li>Inverser pour obtenir $u_n\sim g^{-1}(\ell n)$.</li></ol><em>Exemple.</em> Exercices 5 et 6 ($g=u_n^2$ puis $g=1/u_n^2$).</div>
<div class="meth"><b>Méthode 6 — Suite arithmético-géométrique $u_{n+1}=au_n+b$ ($a\ne1$).</b><ol><li>Chercher le point fixe $\ell$ : $\ell=a\ell+b$, soit $\ell=\frac b{1-a}$.</li><li>Poser $v_n=u_n-\ell$ : alors $v_{n+1}=av_n$ (soustraire les deux relations).</li><li>$v_n=a^nv_0$, donc $u_n=\ell+a^n(u_0-\ell)$.</li><li>Conclure : si $|a|<1$, $u_n\to\ell$ ; sinon étudier $a^n$ (divergence si $u_0\ne\ell$).</li></ol><em>Exemple chiffré.</em> $u_0=1$, $u_{n+1}=\frac12u_n+3$ : $\ell=6$, $u_n=6-5\big(\frac12\big)^n$. Contrôle : $u_1=\frac72=6-\frac52$ ✓, $u_2=\frac{19}4=6-\frac54$ ✓.<br><em>À éviter.</em> Écrire $u_n=\ell+a^n$ en oubliant le facteur $u_0-\ell$ ; ou chercher un point fixe quand $a=1$ (suite arithmétique, pas de point fixe si $b\ne0$).</div>
<div class="meth"><b>Méthode 7 — Récurrence linéaire d'ordre 2 à coefficients constants.</b><ol><li>Écrire l'équation caractéristique $r^2=ar+b$ pour $u_{n+2}=au_{n+1}+bu_n$.</li><li>Deux racines réelles distinctes $r_1,r_2$ : $u_n=\lambda r_1^n+\mu r_2^n$ ; racine double $r$ : $u_n=(\lambda+\mu n)r^n$ ; racines complexes $\rho e^{\pm i\theta}$ : $u_n=\rho^n(\lambda\cos n\theta+\mu\sin n\theta)$.</li><li>Déterminer $\lambda,\mu$ avec $u_0$ et $u_1$ (système $2\times2$).</li><li>Contrôler en calculant $u_2$ de deux manières.</li></ol><em>Exemple chiffré.</em> $u_{n+2}=5u_{n+1}-6u_n$, $u_0=1$, $u_1=0$ : $r\in\{2,3\}$, $\lambda+\mu=1$ et $2\lambda+3\mu=0$ donnent $\mu=-2$, $\lambda=3$, $u_n=3\cdot2^n-2\cdot3^n$. Contrôle : $u_2=5\cdot0-6\cdot1=-6$ et $12-18=-6$ ✓. Autre : $u_{n+2}=2u_{n+1}-u_n$, $u_0=1$, $u_1=3$ : racine double $1$, $u_n=1+2n$ ✓.<br><em>À éviter.</em> Utiliser $u_0$ et $u_1$ pour deux <em>racines</em> (on obtient des constantes, pas les racines) ; oublier le facteur $n$ dans le cas de la racine double.</div>
<div class="meth"><b>Méthode 8 — Étudier une suite définie implicitement ($x_n$ solution de $f_n(x)=0$).</b><ol><li><b>Existence et unicité</b> : $f_n$ strictement monotone et continue, valeurs de signes contraires aux bornes (TVI + bijection).</li><li><b>Monotonie de $(x_n)$</b> : évaluer $f_{n+1}(x_n)$ ; son signe, avec la monotonie de $f_{n+1}$, donne l'ordre de $x_{n+1}$ et $x_n$.</li><li><b>Convergence</b> : monotone et bornée ; soit $\ell$ la limite.</li><li><b>Identification de $\ell$</b> : par l'absurde, ou en passant à la limite dans l'équation.</li></ol><em>Exemple chiffré.</em> $x^n+x=1$ sur $[0,1]$ : $f_n(0)=0<1<2=f_n(1)$ et $f_n$ croît, donc $x_n$ existe et est unique. $f_{n+1}(x_n)=x_n^{n+1}+x_n<x_n^n+x_n=1$ donc $x_{n+1}>x_n$. Si $\ell<1$, $x_n^n\le\ell^n\to0$ et $x_n\to1$ : contradiction ; donc $\ell=1$. Valeurs : $x_1=0{,}5$, $x_2\approx0{,}618$, $x_5\approx0{,}755$, $x_{10}\approx0{,}835$ (calculées numériquement).<br><em>À éviter.</em> Passer à la limite dans $x_n^n$ sans justification (forme $\ell^\infty$).</div>
<div class="meth"><b>Méthode 9 — Montrer qu'une suite tend vers $0$ par comparaison à une géométrique.</b><ol><li>Calculer le rapport $\big|\frac{u_{n+1}}{u_n}\big|$ et chercher sa limite $L$.</li><li>Si $L<1$ : choisir $q\in]L,1[$ ; à partir d'un rang $N$, $|u_{n+1}|\le q|u_n|$, donc $|u_n|\le q^{n-N}|u_N|\to0$.</li><li>Si $L>1$ : $|u_n|\to+\infty$ ; si $L=1$ : aucune conclusion.</li></ol><em>Exemple chiffré.</em> $u_n=\frac{n!}{n^n}$ : $\frac{u_{n+1}}{u_n}=\big(\frac n{n+1}\big)^n=\big(1+\frac1n\big)^{-n}\to\frac1e\approx0{,}368<1$, donc $u_n\to0$. Contrôle : $n=1000$ : rapport $\approx0{,}3681$, proche de $\frac1e\approx0{,}3679$.<br><em>À éviter.</em> Conclure « $\to0$ » avec $\frac{u_{n+1}}{u_n}<1$ <em>sans</em> $L<1$ : $u_n=\frac1n$ a des rapports $<1$ mais $L=1$ (et $u_n=1+\frac1n$ des rapports $<1$ sans tendre vers $0$).</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si la suite est…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>$u_{n+1}=au_n+b$</td><td>point fixe et $v_n=u_n-\ell$ (Méthode 6)</td></tr>
<tr><td>$u_{n+2}=au_{n+1}+bu_n$</td><td>équation caractéristique (Méthode 7)</td></tr>
<tr><td>$u_{n+1}=f(u_n)$</td><td>intervalle stable, monotonie, point fixe (Méthode 2)</td></tr>
<tr><td>définie par une équation $f_n(x_n)=0$</td><td>existence/unicité, $f_{n+1}(x_n)$, limite par l'absurde (Méthode 8)</td></tr>
<tr><td>faisant intervenir $n!$, $q^n$, $n^\alpha$</td><td>rapport $\frac{u_{n+1}}{u_n}$ (Méthode 9) ou croissances comparées</td></tr>
<tr><td>de limite $\ell$ à prouver sans la connaître</td><td>monotone bornée, adjacentes, encadrement (Méthode 1)</td></tr>
</tbody></table>
<h2 class="pc-th" id="s6">6. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Récurrences linéaires</h3><p>Exprimer $u_n$ : (a) $u_{n+1}=3u_n-4$, $u_0=0$ ; (b) $u_{n+2}=4u_{n+1}-4u_n$, $u_0=1$, $u_1=0$.</p>
<details><summary>Solution</summary><div>(a) $r=\frac{-4}{1-3}=2$, $u_n=3^n(0-2)+2=2-2\cdot3^n$ ; contrôle $u_1=-4=3\cdot0-4$ ✓. (b) $r^2-4r+4=0$, $r=2$ double : $u_n=(\lambda+\mu n)2^n$ ; $\lambda=1$, $2(1+\mu)=0$, $\mu=-1$ : $u_n=(1-n)2^n$ ; contrôle $u_2=-4=4\cdot0-4\cdot1$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Limite par quantité conjuguée</h3><p>Limite de $u_n=\sqrt{n^2+n}-n$.</p>
<details><summary>Solution</summary><div>$u_n=\frac{n}{\sqrt{n^2+n}+n}=\frac1{\sqrt{1+1/n}+1}\to\frac12$ ✓ (numériquement, $n=10^6$ : $0{,}4999999$).</div></details></div>
<div class="pc-ex"><h3><span>3</span>Constante d'Euler ★★</h3><p>Montrer que $u_n=\sum_{k=1}^n\frac1k-\ln n$ converge.</p>
<details><summary>Solution</summary><div>Avec $\ln(1+x)\ge\frac x{1+x}$ pour $x\ge0$ : $u_{n+1}-u_n=\frac1{n+1}-\ln\big(1+\frac1n\big)\le\frac1{n+1}-\frac{1/n}{1+1/n}=0$ : décroissante. Avec $\ln(1+x)\le x$ : $\ln(k+1)-\ln k\le\frac1k$ ; en sommant, $\ln(n+1)\le\sum_{k\le n}\frac1k$, d'où $u_n\ge\ln\frac{n+1}n>0$ : minorée. Elle converge (Théorème 4) vers $\gamma\approx0{,}5772$ ✓.</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>4</span>Moyenne arithmético-géométrique</h3><p>Soit $0<a<b$, $u_0=a$, $v_0=b$, $u_{n+1}=\sqrt{u_nv_n}$, $v_{n+1}=\frac{u_n+v_n}2$. Montrer que $(u_n)$ et $(v_n)$ convergent vers une même limite.</p>
<details><summary>Solution</summary><div>Par récurrence $0<u_n\le v_n$ (inégalité arithmético-géométrique). Alors $u_{n+1}=\sqrt{u_nv_n}\ge u_n$ et $v_{n+1}=\frac{u_n+v_n}2\le v_n$ : monotonies. De plus $v_{n+1}-u_{n+1}\le v_{n+1}-u_n=\frac{v_n-u_n}2$, donc $0\le v_n-u_n\le\frac{b-a}{2^n}\to0$ : suites adjacentes (Théorème 5). Contrôle : $a=1$, $b=2$ : limite $\approx1{,}4567910$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>5</span>Équivalent d'une suite $u_{n+1}=u_n+\frac1{u_n}$</h3><p>Soit $u_0=1$, $u_{n+1}=u_n+\frac1{u_n}$. Montrer $u_n\sim\sqrt{2n}$.</p>
<details><summary>Solution</summary><div>$u_n\ge1$ et $u_n$ croît. $u_{n+1}^2=u_n^2+2+\frac1{u_n^2}$, donc $u_n^2=1+2n+\sum_{k<n}\frac1{u_k^2}\ge2n+1$. Alors $\sum_{k<n}\frac1{u_k^2}\le1+\sum_{k=1}^{n-1}\frac1{2k+1}\le1+\frac12(1+\ln n)=o(n)$. D'où $\frac{u_n^2}{2n}\to1$ et $u_n\sim\sqrt{2n}$ ✓ (numériquement, $n=10^6$ : rapport $1{,}000002$).</div></details></div>
<div class="pc-ex"><h3><span>6</span>Itérée du sinus (Cesàro)</h3><p>Soit $u_0=1$, $u_{n+1}=\sin u_n$. Montrer $u_n\to0$ puis $u_n\sim\sqrt{\frac3n}$.</p>
<details><summary>Solution</summary><div>$u_n\in]0,1]$, $\sin x<x$ : décroissante minorée, limite $\ell=\sin\ell$, donc $\ell=0$. Le développement $\sin x=x-\frac{x^3}6+o(x^3)$ donne $\frac1{u_{n+1}^2}-\frac1{u_n^2}=\frac1{\sin^2u_n}-\frac1{u_n^2}\to\frac13$ (car $\frac1{\sin^2x}=\frac1{x^2}+\frac13+o(1)$). Par Cesàro (Théorème 11) : $\frac1{n\,u_n^2}\to\frac13$, d'où $u_n\sim\sqrt{3/n}$ ✓ (numériquement, $n=10^5$ : $u_n\sqrt{n/3}=0{,}99995$).</div></details></div>

<h2 class="pc-th" id="sp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>Bornée $\Rightarrow$ convergente</td><td>Faux : $(-1)^n$. Il faut <em>monotone</em> et bornée (ou extraire : Bolzano-Weierstrass).</td></tr>
<tr><td>$u_n>0\Rightarrow\lim u_n>0$</td><td>Les inégalités strictes deviennent larges : $\lim\frac1n=0$.</td></tr>
<tr><td>Résoudre $\ell=f(\ell)$ prouve la convergence</td><td>Il faut d'abord montrer que la suite converge (monotonie + borne, ou contraction).</td></tr>
<tr><td>$u_{n+1}-u_n\to0\Rightarrow(u_n)$ converge</td><td>Faux : $\sqrt n$ a $u_{n+1}-u_n\to0$ et diverge ; $H_n=\sum\frac1k$ aussi.</td></tr>
<tr><td>$u_{2n}$ converge $\Rightarrow$ $u_n$ converge</td><td>Il faut les deux extraites ($u_{2n}$ et $u_{2n+1}$) avec la même limite.</td></tr>
<tr><td>$(1+\frac1n)^n\to1$ car $1+\frac1n\to1$</td><td>Forme indéterminée $1^\infty$ : écrire $e^{n\ln(1+1/n)}\to e$.</td></tr>
<tr><td>$u\sim v\Rightarrow u+w\sim v+w$ ou $e^u\sim e^v$</td><td>Les équivalents ne s'additionnent pas ni ne se composent par exp (contre-exemple $u=n+1$, $v=n$).</td></tr>
<tr><td>Cesàro : « $\frac1n\sum u_k\to\ell\Rightarrow u_n\to\ell$ »</td><td>Réciproque fausse ($(-1)^n$).</td></tr>
<tr><td>$f$ décroissante $\Rightarrow(u_n)$ monotone</td><td>Non : $(u_{2n})$ et $(u_{2n+1})$ sont monotones de sens contraires.</td></tr>
</tbody></table>

<h2 class="pc-th" id="s8">8. À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Unicité de la limite, convergente $\Rightarrow$ bornée, théorème des gendarmes.</li>
<li>Convergence monotone et suites adjacentes ; Bolzano-Weierstrass par les pics.</li>
<li>Arithmético-géométrique et récurrence d'ordre 2 (trois cas) ; Binet pour Fibonacci.</li>
<li>Étudier $u_{n+1}=f(u_n)$ : intervalle stable, monotonie, point fixe, vitesse par IAF.</li>
<li>Cesàro et sa conséquence $\frac{u_n}n\to\ell$ ; croissances comparées.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    ok = lambda a, b, e=1e-9: abs(a - b) < e
    u = 0.0
    for n in range(1, 10):   # Ex 3 : racine imbriquée
        u = math.sqrt(2 + u); assert ok(u, 2*math.cos(math.pi/2**(n+1)), 1e-12)
    assert ok(u, 2, 1e-4) and ok(math.sqrt(2 + math.sqrt(2)), 2*math.cos(math.pi/8))
    u = 1.0; phi = (5**.5 - 1)/2   # Ex 4 : contraction, k = 4/9
    for n in range(1, 12):
        u = 1/(1 + u); assert abs(u - phi) <= (4/9)**n*abs(1 - phi) + 1e-12
    f = [0, 1]
    for _ in range(30): f.append(f[-1] + f[-2])
    p, q = (1 + 5**.5)/2, (1 - 5**.5)/2
    assert all(ok(f[n], (p**n - q**n)/5**.5, 1e-6) for n in range(30)) and f[10] == 55   # Binet
    t = [1, 1]
    for _ in range(12): t.append(t[-1] - t[-2])
    assert all(ok(t[n], math.cos(n*math.pi/3) + math.sin(n*math.pi/3)/3**.5) for n in range(14)) and t[2] == 0
    u = 0                       # ex 1a : u_{n+1} = 3u_n - 4
    for n in range(8): assert u == 2 - 2*3**n; u = 3*u - 4
    a_, b_ = 1, 0               # ex 1b
    for n in range(10): assert a_ == (1 - n)*2**n; a_, b_ = b_, 4*b_ - 4*a_
    assert ok(math.sqrt(10**12 + 10**6) - 10**6, .5, 1e-6)  # ex 2
    for n in range(1, 13):     # e : u_n < e < v_n, adjacentes
        un = sum(1/math.factorial(k) for k in range(0, min(n, 40)+1)) if n <= 40 else None
        if un is None: break
        vn = un + 1/(n*math.factorial(n)); assert un < math.e < vn
        vn1 = sum(1/math.factorial(k) for k in range(0, n+2)) + 1/((n+1)*math.factorial(n+1))
        assert ok(vn1 - vn, -1/(n*(n+1)*math.factorial(n+1)), 1e-15)
    g = sum(1/k for k in range(1, 10**5 + 1)) - math.log(10**5); assert ok(g, 0.5772156649, 1e-4)
    h = [sum(1/k for k in range(1, n+1)) - math.log(n) for n in range(1, 400)]
    assert all(h[i+1] <= h[i] for i in range(len(h)-1)) and all(x > math.log((n+2)/(n+1)) for n, x in enumerate(h))
    a, b = 1.0, 2.0
    for n in range(1, 9):       # AGM
        a, b = math.sqrt(a*b), (a + b)/2; assert 0 <= b - a <= 1/2**n
    assert ok(a, 1.4567910310469068, 1e-12)
    u, N = 1.0, 10**6           # ex 5
    for n in range(N): u = u + 1/u
    assert abs(u/math.sqrt(2*N) - 1) < 1e-5
    u = 1.0                     # ex 6
    for n in range(10**5): u = math.sin(u)
    assert abs(u*math.sqrt(10**5/3) - 1) < 1e-3
    assert all(ok(1/math.sin(x)**2, 1/x**2 + 1/3, 1e-2) for x in (0.1, 0.05))
    assert ok((1 + 1/10**7)**(10**7), math.e, 1e-6) and ok(math.exp(1)/1, math.e)
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    import math
    from fractions import Fraction as F
    ok = lambda a, b, e=1e-9: abs(a - b) < e
    u = F(1)   # M6
    for n in range(0, 12):
        assert u == 6 - 5*F(1, 2)**n; u = u/2 + 3
    assert F(1)/2 + 3 == F(7, 2) == 6 - F(5, 2) and F(7, 4)*F(1) + 0 == F(7, 4) and F(7, 2)/2 + 3 == F(19, 4) == 6 - F(5, 4)
    u = [1, 0]   # M7
    for _ in range(10): u.append(5*u[-1] - 6*u[-2])
    assert all(u[n] == 3*2**n - 2*3**n for n in range(12)) and u[2] == -6 == 12 - 18
    v = [1, 3]
    for _ in range(10): v.append(2*v[-1] - v[-2])
    assert all(v[n] == 1 + 2*n for n in range(12))
    def xn(n):   # M8, dichotomie
        lo, hi = 0.0, 1.0
        for _ in range(100):
            m = (lo + hi)/2; lo, hi = (m, hi) if m**n + m < 1 else (lo, m)
        return lo
    xs = [xn(n) for n in range(1, 60)]
    assert all(xs[i] < xs[i+1] for i in range(len(xs)-1)) and ok(xs[0], .5) and ok(xs[1], 0.6180339887, 1e-8)
    assert 0.7545 < xn(5) < 0.7555 and 0.835 < xn(10) < 0.8355 and xs[-1] > 0.95
    assert all(xn(n+1)**(n+1) + xn(n) < xn(n)**n + xn(n) for n in range(1, 30))
    r = lambda n: (n/(n+1))**n   # M9
    assert ok(r(1000), 0.3681, 1e-4) and abs(r(1000) - 1/math.e) < 1e-3 and ok(1/math.e, 0.36788, 1e-5)
    assert all(math.factorial(n)/n**n < 1 for n in range(2, 30)) and math.factorial(60)/60**60 < 1e-20



def verifier():
    _v0()
    _verifier_meth2()
