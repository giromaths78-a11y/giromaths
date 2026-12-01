# Cours CPGE « Fonctions usuelles » (MPSI / PCSI), KaTeX, verifier() numérique.
import math

ID, TITRE, AN = "fonc", "Fonctions usuelles", 1
RESUME = "ln, exp, puissances, fonctions hyperboliques, arcsin, arccos, arctan : domaines, dérivées, identités, équations. Preuves, pièges, exercices niveau grandes prépas."
PLAN = [("f1", "ln, exp, puissances"), ("f2", "Fonctions hyperboliques"), ("f3", "Fonctions circulaires réciproques"),
        ("f9", "Méthodes"), ("f4", "Exercices et série grandes prépas"), ("fp", "⚠ Pièges classiques"), ("f6", "À savoir refaire")]

HTML = r"""
<div class="cr-intro"><b>Synthèse.</b> $\ln'=\frac1x$ ; $\cosh^2-\sinh^2=1$ ; $\arcsin:[-1,1]\to[-\frac\pi2,\frac\pi2]$, $\arccos:[-1,1]\to[0,\pi]$, $\arctan:\mathbb R\to]-\frac\pi2,\frac\pi2[$ ; $\arcsin'=\frac1{\sqrt{1-x^2}}$, $\arctan'=\frac1{1+x^2}$ ; $\arcsin x+\arccos x=\frac\pi2$.
<br><b>Niveau.</b> <span class="pc-st">★</span> programme ; <span class="pc-st">★★★</span> concours.</div>

<h2 class="pc-th" id="f1">1. ln, exp, puissances</h2>
<div class="th"><b>Proposition 1.</b> $\ln:\mathbb R_+^*\to\mathbb R$ est la primitive de $\frac1x$ nulle en $1$ ; c'est une bijection strictement croissante, de réciproque $\exp$. Pour $a,b>0$ : $\ln(ab)=\ln a+\ln b$ ; pour $x\ne0$ : $\ln(x^2)=2\ln|x|$. Pour $a>0$ et $b\in\mathbb R$ : $a^b=e^{b\ln a}$, avec $(a^b)^c=a^{bc}$ et $a^{b+c}=a^ba^c$. Croissances comparées : $\frac{\ln x}{x^\alpha}\to0$ et $x^\alpha e^{-x}\to0$ en $+\infty$ ($\alpha>0$).</div>
<details class="pf"><summary>Preuve</summary><p><b>Cadre.</b> $\ln$ est définie comme la primitive de $x\mapsto\frac1x$ sur $\mathbb R_+^*$ qui s'annule en $1$ : $\ln'(x)=\frac1x$ et $\ln1=0$.</p>
<p>(1) <b>$\ln(ab)=\ln a+\ln b$.</b> Fixons $a>0$ et posons $g(x)=\ln(ax)-\ln x$ sur $\mathbb R_+^*$. Par dérivation d'une composée, $g'(x)=a\cdot\frac1{ax}-\frac1x=0$. Une fonction de dérivée nulle sur un intervalle y est constante : $g(x)=g(1)=\ln a-\ln1=\ln a$. Donc $\ln(ax)=\ln a+\ln x$ pour tout $x>0$.</p>
<p>(2) <b>Bijection.</b> $\ln'>0$, donc $\ln$ est strictement croissante et continue. D'après (1), $\ln(2^n)=n\ln2$ et $\ln(2^{-n})=-n\ln2$ avec $\ln2>0$ : $\ln$ prend des valeurs arbitrairement grandes et arbitrairement petites. Par le théorème des valeurs intermédiaires, $\ln$ est une bijection de $\mathbb R_+^*$ sur $\mathbb R$ ; $\exp$ est sa réciproque. En appliquant $\exp$ à (1) : $e^{u+v}=e^ue^v$.</p>
<p>(3) <b>Carré.</b> Pour $x\ne0$, $x^2=|x|\cdot|x|$ donc $\ln(x^2)=\ln|x|+\ln|x|=2\ln|x|$ d'après (1).</p>
<p>(4) <b>Puissances réelles.</b> Par définition $a^b=e^{b\ln a}$. Alors $a^{b+c}=e^{b\ln a+c\ln a}=a^ba^c$ par (2), et $(a^b)^c=e^{c\ln(a^b)}=e^{c\cdot b\ln a}=a^{bc}$ car $\ln(e^u)=u$.</p>
<p>(5) <b>Croissances comparées.</b> Pour tout $t>0$, $\ln t\le t-1<t$ (la fonction $t\mapsto t-1-\ln t$ a pour dérivée $1-\frac1t$, elle est minimale en $1$ où elle vaut $0$). Soit $\alpha>0$ et $x>1$. On applique cette inégalité à $t=x^{\alpha/2}$ : $\frac\alpha2\ln x\le x^{\alpha/2}$, donc $0<\frac{\ln x}{x^\alpha}\le\frac2\alpha x^{-\alpha/2}\xrightarrow[x\to+\infty]{}0$. Ensuite, pour $x^\alpha e^{-x}$, posons $u=e^x\to+\infty$ : $x^\alpha e^{-x}=\frac{(\ln u)^\alpha}{u}=\Big(\frac{\ln u}{u^{1/\alpha}}\Big)^\alpha\to0$ d'après la première limite appliquée à l'exposant $1/\alpha$. ∎</p></details>
<div class="att"><b>⚠ Piège.</b> $\ln(x^2)=2\ln x$ est faux pour $x<0$ (où $\ln x$ n'existe pas) : on écrit $2\ln|x|$. De même $\sqrt{x^2}=|x|$.</div>

<h2 class="pc-th" id="f2">2. Fonctions hyperboliques</h2>
<div class="df"><b>Définition 2.</b> $\cosh x=\frac{e^x+e^{-x}}2$, $\ \sinh x=\frac{e^x-e^{-x}}2$, $\ \tanh x=\frac{\sinh x}{\cosh x}$.</div>
<div class="th"><b>Proposition 3.</b> (i) $\cosh^2x-\sinh^2x=1$. (ii) $\cosh'=\sinh$, $\sinh'=\cosh$, $\tanh'=1-\tanh^2=\frac1{\cosh^2}$ ; $\cosh$ est paire, $\sinh,\tanh$ impaires. (iii) $\cosh(a+b)=\cosh a\cosh b+\sinh a\sinh b$. (iv) $\sinh:\mathbb R\to\mathbb R$ est bijective de réciproque $\operatorname{argsh}x=\ln\big(x+\sqrt{x^2+1}\big)$ ; $\tanh$ est bijective de $\mathbb R$ sur $]-1,1[$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Définitions.</b> $\cosh x=\frac{e^x+e^{-x}}2$, $\sinh x=\frac{e^x-e^{-x}}2$, $\tanh x=\frac{\sinh x}{\cosh x}$ (bien défini car $\cosh x\ge1>0$).</p>
<p>(i) $\cosh^2x-\sinh^2x=\frac{(e^x+e^{-x})^2-(e^x-e^{-x})^2}4=\frac{4e^xe^{-x}}4=1$.</p>
<p>(ii) <b>Dérivées et parité.</b> $\cosh'x=\frac{e^x-e^{-x}}2=\sinh x$ et $\sinh'x=\cosh x$. Par la dérivée d'un quotient et (i) : $\tanh'=\frac{\cosh^2-\sinh^2}{\cosh^2}=\frac1{\cosh^2}=1-\tanh^2$ (car $1-\tanh^2=\frac{\cosh^2-\sinh^2}{\cosh^2}$). Le changement $x\to-x$ échange $e^x$ et $e^{-x}$ : $\cosh$ est paire, $\sinh$ est impaire, donc $\tanh$ (quotient d'une impaire par une paire) est impaire.</p>
<p>(iii) <b>Addition.</b> $\cosh a\cosh b+\sinh a\sinh b=\frac14\big[(e^a+e^{-a})(e^b+e^{-b})+(e^a-e^{-a})(e^b-e^{-b})\big]=\frac14\big[2e^{a+b}+2e^{-a-b}\big]=\cosh(a+b)$ (les termes $e^{a-b}$ et $e^{b-a}$ se détruisent).</p>
<p>(iv) <b>Bijectivité de $\sinh$.</b> $\sinh'=\cosh>0$, donc $\sinh$ est continue et strictement croissante ; elle tend vers $\pm\infty$ en $\pm\infty$ : c'est une bijection de $\mathbb R$ sur $\mathbb R$ (TVI). Pour $x\in\mathbb R$, résolvons $\sinh y=x$ : en posant $t=e^y>0$, l'équation devient $t-\frac1t=2x$, soit $t^2-2xt-1=0$, de racines $x\pm\sqrt{x^2+1}$. Leur produit vaut $-1<0$ : une seule est positive, c'est $x+\sqrt{x^2+1}$ (positive car $\sqrt{x^2+1}>|x|$). Donc $y=\ln\big(x+\sqrt{x^2+1}\big)$.</p>
<p>(v) <b>Bijectivité de $\tanh$.</b> $\tanh'=\frac1{\cosh^2}>0$ : $\tanh$ est continue et strictement croissante. De $\cosh^2-\sinh^2=1$ on tire $|\tanh|<1$. Enfin $\tanh x=\frac{1-e^{-2x}}{1+e^{-2x}}\to1$ en $+\infty$, et $\to-1$ en $-\infty$ par imparité. Par le TVI, $\tanh$ est une bijection de $\mathbb R$ sur $]-1,1[$. ∎</p></details>
<div class="exm"><b>Exemple 1.</b> $\cosh x=2\iff t^2-4t+1=0$ avec $t=e^x$, soit $t=2\pm\sqrt3$ ; comme $(2+\sqrt3)(2-\sqrt3)=1$, $x=\pm\ln(2+\sqrt3)$ ✓ ($\approx\pm1{,}317$).</div>

<h2 class="pc-th" id="f3">3. Fonctions circulaires réciproques</h2>
<div class="df"><b>Définition 4.</b> $\arcsin$ est la réciproque de $\sin:[-\frac\pi2,\frac\pi2]\to[-1,1]$ ; $\arccos$ celle de $\cos:[0,\pi]\to[-1,1]$ ; $\arctan$ celle de $\tan:]-\frac\pi2,\frac\pi2[\to\mathbb R$.</div>
<div class="th"><b>Proposition 5.</b> (i) $\arcsin$, $\arccos$ sont dérivables sur $]-1,1[$ avec $\arcsin'x=\frac1{\sqrt{1-x^2}}$, $\arccos'x=-\frac1{\sqrt{1-x^2}}$ ; $\arctan'x=\frac1{1+x^2}$ sur $\mathbb R$. (ii) $\arcsin x+\arccos x=\frac\pi2$ sur $[-1,1]$. (iii) Pour $x\ne0$ : $\arctan x+\arctan\frac1x=\frac\pi2$ si $x>0$ et $-\frac\pi2$ si $x<0$. (iv) $\arcsin(\sin x)=x$ si $x\in[-\frac\pi2,\frac\pi2]$ et $=\pi-x$ si $x\in[\frac\pi2,\frac{3\pi}2]$ ; $\arccos(\cos x)=|x|$ si $x\in[-\pi,\pi]$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Rappel.</b> $\arcsin$ est la réciproque de $\sin:[-\frac\pi2,\frac\pi2]\to[-1,1]$, $\arccos$ celle de $\cos:[0,\pi]\to[-1,1]$, $\arctan$ celle de $\tan:]-\frac\pi2,\frac\pi2[\to\mathbb R$. Si $f$ est continue et strictement monotone sur un intervalle, dérivable en $f^{-1}(x)$ avec $f'(f^{-1}(x))\ne0$, alors $f^{-1}$ est dérivable en $x$ et $(f^{-1})'(x)=\frac1{f'(f^{-1}(x))}$.</p>
<p>(i) <b>Dérivées.</b> Pour $x\in]-1,1[$, $\arcsin x\in]-\frac\pi2,\frac\pi2[$ où $\cos>0$ ; donc $\cos(\arcsin x)=\sqrt{1-\sin^2(\arcsin x)}=\sqrt{1-x^2}>0$ et $\arcsin'x=\frac1{\cos(\arcsin x)}=\frac1{\sqrt{1-x^2}}$. De même $\arccos x\in]0,\pi[$ où $\sin>0$, $\sin(\arccos x)=\sqrt{1-x^2}$ et $\arccos'x=\frac{1}{-\sin(\arccos x)}=-\frac1{\sqrt{1-x^2}}$. Enfin $\tan'=1+\tan^2>0$, donc $\arctan'x=\frac1{1+\tan^2(\arctan x)}=\frac1{1+x^2}$.</p>
<p>(ii) <b>$\arcsin+\arccos=\frac\pi2$.</b> La dérivée de la somme est nulle sur l'intervalle $]-1,1[$ d'après (i) : la somme est constante, égale à sa valeur en $0$, soit $0+\frac\pi2$. Aux bords, par continuité ou directement : $\arcsin1+\arccos1=\frac\pi2+0$ et $\arcsin(-1)+\arccos(-1)=-\frac\pi2+\pi$, soit $\frac\pi2$ dans les deux cas.</p>
<p>(iii) <b>$\arctan x+\arctan\frac1x$.</b> Sur chaque intervalle $]0,+\infty[$ et $]-\infty,0[$, la dérivée est $\frac1{1+x^2}-\frac1{x^2}\cdot\frac1{1+1/x^2}=\frac1{1+x^2}-\frac1{x^2+1}=0$. La fonction est donc constante sur chacun : elle vaut $2\arctan1=\frac\pi2$ sur $]0,+\infty[$ (valeur en $1$) et $2\arctan(-1)=-\frac\pi2$ sur $]-\infty,0[$ (valeur en $-1$).</p>
<p>(iv) <b>Composées.</b> Si $x\in[-\frac\pi2,\frac\pi2]$, $\arcsin(\sin x)=x$ car $\arcsin$ est la réciproque de la restriction de $\sin$ à cet intervalle. Si $x\in[\frac\pi2,\frac{3\pi}2]$, alors $\pi-x\in[-\frac\pi2,\frac\pi2]$ et $\sin x=\sin(\pi-x)$, donc $\arcsin(\sin x)=\pi-x$. Si $x\in[-\pi,\pi]$, $\cos x=\cos|x|$ (parité) avec $|x|\in[0,\pi]$, donc $\arccos(\cos x)=|x|$. ∎</p></details>
<div class="th"><b>Proposition 6 (somme d'arctan).</b> Si $xy<1$ : $\arctan x+\arctan y=\arctan\dfrac{x+y}{1-xy}$.</div>
<details class="pf"><summary>Preuve</summary><p><b>Hypothèses.</b> $x,y\in\mathbb R$ avec $xy<1$ ; $a=\arctan x$ et $b=\arctan y$ appartiennent à $]-\frac\pi2,\frac\pi2[$, donc $\cos a>0$, $\cos b>0$, et $\tan a=x$, $\tan b=y$.</p>
<p>(1) <b>Signe de $\cos(a+b)$.</b> $\cos(a+b)=\cos a\cos b-\sin a\sin b=\cos a\cos b\,(1-\tan a\tan b)=\cos a\cos b\,(1-xy)>0$.</p>
<p>(2) <b>Localisation.</b> $a+b\in]-\pi,\pi[$. Sur cet intervalle, $\cos$ est négatif ou nul en dehors de $]-\frac\pi2,\frac\pi2[$ ; comme $\cos(a+b)>0$, on a $a+b\in]-\frac\pi2,\frac\pi2[$.</p>
<p>(3) <b>Tangente de la somme.</b> Comme $\cos a\cos b\ne0$ et $\cos(a+b)\ne0$, $\tan(a+b)=\frac{\sin a\cos b+\cos a\sin b}{\cos a\cos b-\sin a\sin b}=\frac{\tan a+\tan b}{1-\tan a\tan b}=\frac{x+y}{1-xy}$ (division du numérateur et du dénominateur par $\cos a\cos b$).</p>
<p>(4) <b>Conclusion.</b> D'après (2), $a+b\in]-\frac\pi2,\frac\pi2[$, où $\arctan(\tan t)=t$ ; donc $a+b=\arctan\big(\tan(a+b)\big)=\arctan\frac{x+y}{1-xy}$. ∎</p></details>
<div class="att"><b>⚠ Piège.</b> Sans $xy<1$ la formule est fausse : $\arctan 2+\arctan3=\frac{3\pi}4$, alors que $\frac{2+3}{1-6}=-1$ donne $\arctan(-1)=-\frac\pi4$. Contrôle : $\frac{3\pi}4-\pi=-\frac\pi4$ : il manque $\pi$.</div>
<div class="exm"><b>Exemple 2.</b> $\arctan\frac12+\arctan\frac13=\arctan\frac{5/6}{1-1/6}=\arctan1=\frac\pi4$ ✓ (ici $xy=\frac16<1$). $\arcsin\big(\sin\frac{2\pi}3\big)=\pi-\frac{2\pi}3=\frac\pi3$ ; $\arctan\big(\tan\frac{3\pi}4\big)=-\frac\pi4$.</div>

<h2 class="pc-th" id="f9">Méthodes</h2>
<div class="meth"><b>Méthode 1 — Résoudre une équation avec arcsin / arccos / arctan.</b><ol><li>Déterminer le <b>domaine</b> et l'ensemble d'arrivée de chaque terme.</li><li>Appliquer $\sin$, $\cos$ ou $\tan$ (en tenant compte de l'injectivité sur le bon intervalle).</li><li><b>Vérifier</b> chaque candidat : on introduit souvent des solutions parasites.</li></ol><em>Exemple.</em> $\arctan x+\arctan2x=\frac\pi4$ : Exercice 1 (une solution sur deux).</div>
<div class="meth"><b>Méthode 2 — Simplifier $\arcsin(\sin x)$, $\arccos(\cos x)$, $\arctan(\tan x)$.</b><ol><li>Se ramener à $x'\equiv\pm x$ ou $\pi-x$ modulo $2\pi$ dans l'intervalle de définition de la réciproque.</li><li>Utiliser la parité et les symétries ($\sin(\pi-x)=\sin x$, $\cos(-x)=\cos x$).</li></ol><em>Exemple.</em> $\arcsin\big(\sin\frac{5\pi}6\big)=\arcsin\big(\sin\frac\pi6\big)=\frac\pi6$ ; $\arccos\big(\cos\frac{7\pi}4\big)=\arccos\big(\cos\frac\pi4\big)=\frac\pi4$ ✓.</div>
<div class="meth"><b>Méthode 3 — Calculer $\cos(\arcsin x)$, $\tan(\arccos x)$….</b><ol><li>Poser $\theta=\arcsin x\in[-\frac\pi2,\frac\pi2]$ ; $\sin\theta=x$.</li><li>$\cos\theta=+\sqrt{1-x^2}$ car $\cos\ge0$ sur cet intervalle.</li></ol><em>Exemple.</em> $\arcsin\frac35+\arcsin\frac45=\frac\pi2$ car $\arcsin\frac45=\arccos\frac35=\frac\pi2-\arcsin\frac35$ ✓.</div>
<div class="meth"><b>Méthode 4 — Établir une identité entre fonctions.</b><ol><li>Dériver la différence : si elle est nulle sur un <b>intervalle</b>, la différence est constante.</li><li>Calculer la constante en un point simple.</li><li>Attention : plusieurs intervalles $\Rightarrow$ une constante par intervalle.</li></ol><em>Exemple.</em> $\arctan x+\arctan\frac1x$ : constante $\frac\pi2$ sur $\mathbb R_+^*$, $-\frac\pi2$ sur $\mathbb R_-^*$.</div>
<div class="meth"><b>Méthode 5 — Équation en $\cosh,\sinh$.</b><ol><li>Poser $t=e^x>0$ et remplacer $\cosh x=\frac{t+1/t}2$, $\sinh x=\frac{t-1/t}2$.</li><li>Multiplier par $t$ : équation polynomiale.</li><li>Garder les racines $t>0$ et poser $x=\ln t$.</li></ol><em>Exemple.</em> Exercice 2 : $2\cosh x+3\sinh x=4$.</div>
<div class="meth"><b>Méthode 6 — Déterminer un ensemble de définition.</b><ol><li>Lister les <b>contraintes élémentaires</b> : dénominateur $\ne0$, radicande $\ge0$, argument de $\ln$ $>0$, argument de $\arcsin$/$\arccos$ dans $[-1,1]$, base d'une puissance $x^\alpha$ ($\alpha\notin\mathbb Z$) $>0$.</li><li>Traiter les contraintes <b>de l'extérieur vers l'intérieur</b> (la contrainte sur une fonction composée porte sur la valeur de la fonction intérieure).</li><li>Résoudre chaque contrainte puis <b>intersecter</b>.</li></ol><em>Exemple chiffré.</em> $f(x)=\ln(\arccos x)$ : $x\in[-1,1]$ pour $\arccos$, et $\arccos x>0\iff x<1$ ; donc $\mathcal D_f=[-1,1[$. Contrôle : $f(-1)=\ln\pi\approx1{,}1447$, $f(0)=\ln\frac\pi2\approx0{,}4516$ ; en $1$, $\arccos1=0$ et $\ln0$ n'existe pas ✓. Autre : $\sqrt{\operatorname{ch}x-2}$ est définie ssi $\operatorname{ch}x\ge2$, soit $|x|\ge\ln(2+\sqrt3)\approx1{,}317$.<br><em>À éviter.</em> Simplifier avant de chercher le domaine (par exemple $\ln(x^2)=2\ln x$ est faux pour $x<0$).</div>
<div class="meth"><b>Méthode 7 — Résoudre une équation ou une inéquation avec $\exp$ et $\ln$.</b><ol><li>Fixer le <b>domaine</b> (arguments des $\ln$ strictement positifs).</li><li>Se ramener à une équation sans $\ln$ en utilisant $\ln a+\ln b=\ln(ab)$ (valable pour $a,b>0$), ou poser $u=e^x>0$ pour une équation polynomiale en $e^x$.</li><li>Résoudre, puis <b>intersecter avec le domaine</b> et éliminer les $u\le0$.</li><li>Pour une inéquation : $\ln$ et $\exp$ sont strictement croissantes, le sens est conservé.</li></ol><em>Exemple chiffré.</em> $e^{2x}-3e^x+2=0$ : $u^2-3u+2=(u-1)(u-2)=0$, donc $x=0$ ou $x=\ln2$ ; contrôle en $\ln2$ : $4-6+2=0$ ✓. $\ln(x-1)+\ln(x+1)\le\ln8$ : domaine $x>1$ ; $\ln(x^2-1)\le\ln8\iff x^2-1\le8\iff x\le3$ ; solution $]1,3]$. Contrôle : $x=3$ : $\ln2+\ln4=\ln8$ ✓.<br><em>À éviter.</em> Garder une solution négative de $u$ (impossible pour $u=e^x$) ou oublier le domaine.</div>
<div class="meth"><b>Méthode 8 — Étudier une fonction de la forme $u(x)^{v(x)}$.</b><ol><li>Écrire $u^v=e^{v\ln u}$ sur le domaine $u>0$.</li><li>Dériver l'exposant $w=v\ln u$ ; $(u^v)'=w'\,e^{w}$.</li><li>Étudier le signe de $w'$, les limites (croissances comparées pour $x\ln x$) et dresser le tableau.</li></ol><em>Exemple chiffré.</em> $g(x)=x^x=e^{x\ln x}$ sur $]0,+\infty[$ : $g'(x)=(\ln x+1)x^x$, négative sur $]0,\frac1e[$, positive ensuite ; minimum $g\big(\frac1e\big)=e^{-1/e}\approx0{,}6922$. Limite en $0^+$ : $x\ln x\to0$, donc $g\to1$. Contrôle : $g(0{,}5)\approx0{,}7071>0{,}6922$ et $g(0{,}2)\approx0{,}7248>0{,}6922$ ✓.<br><em>À éviter.</em> Dériver comme $x\cdot x^{x-1}$ (c'est la formule pour un exposant <em>constant</em>).</div>
<div class="meth"><b>Méthode 9 — Résoudre une équation trigonométrique.</b><ol><li>Se ramener à l'un des types de base : $\cos x=\cos a\iff x\equiv\pm a\ [2\pi]$ ; $\sin x=\sin a\iff x\equiv a$ ou $\pi-a\ [2\pi]$ ; $\tan x=\tan a\iff x\equiv a\ [\pi]$.</li><li>Pour mélanger $\cos$ et $\sin$ du même angle : factoriser (formules produit/somme, $\sin2x=2\sin x\cos x$) ou passer à l'amplitude–phase.</li><li>Résoudre dans $[0,2\pi[$ puis ajouter $2k\pi$ (ou $k\pi$) et <b>contrôler</b> sur une valeur.</li></ol><em>Exemple chiffré.</em> $\sin2x=\cos x\iff\cos x(2\sin x-1)=0$, donc $x\equiv\frac\pi2\ [\pi]$ ou $x\equiv\frac\pi6,\ \frac{5\pi}6\ [2\pi]$. Contrôle : $x=\frac\pi6$ : $\sin\frac\pi3=\frac{\sqrt3}2=\cos\frac\pi6$ ✓ ; $x=\frac{3\pi}2$ : $\sin3\pi=0=\cos\frac{3\pi}2$ ✓.<br><em>À éviter.</em> <b>Diviser</b> par $\cos x$ (on perd les solutions de $\cos x=0$) : toujours factoriser.</div>
<div class="meth"><b>Méthode 10 — L'angle moitié $t=\tan\frac x2$.</b><ol><li>Pour $x\not\equiv\pi\ [2\pi]$ : $\cos x=\frac{1-t^2}{1+t^2}$, $\sin x=\frac{2t}{1+t^2}$.</li><li>Résoudre l'équation <b>rationnelle</b> en $t$.</li><li>Traiter à part $x\equiv\pi\ [2\pi]$ (où $t$ n'existe pas) en testant directement.</li></ol><em>Exemple chiffré.</em> $\cos x+\sin x=1$ : $1-t^2+2t=1+t^2\iff2t(1-t)=0$, donc $t=0$ ou $t=1$, soit $x\equiv0$ ou $\frac\pi2\ [2\pi]$ ; pour $x=\pi$ : $-1+0\ne1$ (non solution). Contrôle : $\cos\frac\pi2+\sin\frac\pi2=1$ ✓.<br><em>À éviter.</em> Oublier le cas $x\equiv\pi\ [2\pi]$ (qui peut être solution d'une autre équation).</div>
<h3>Quelle méthode choisir ?</h3>
<table class="cr-pieges"><thead><tr><th>Si l'énoncé contient…</th><th>Réflexe</th></tr></thead><tbody>
<tr><td>$\arcsin(\sin x)$, $\arccos(\cos x)$, $\arctan(\tan x)$</td><td>ramener $x$ dans l'intervalle principal (Méthode 2)</td></tr>
<tr><td>$\cos(\arcsin x)$, $\tan(\arccos x)$…</td><td>$\cos^2+\sin^2=1$ et signe imposé par l'intervalle (Méthode 3)</td></tr>
<tr><td>une identité à établir entre fonctions</td><td>dériver la différence + une valeur (Méthode 4)</td></tr>
<tr><td>$\ln$, $\exp$ dans une équation</td><td>domaine, puis $u=e^x$ ou regroupement des $\ln$ (Méthode 7)</td></tr>
<tr><td>une puissance variable $u^v$</td><td>$e^{v\ln u}$ (Méthode 8)</td></tr>
<tr><td>$\cos x$ et $\sin x$ mélangés</td><td>factoriser, amplitude–phase ou $t=\tan\frac x2$ (Méthodes 9, 10)</td></tr>
<tr><td>$\operatorname{ch}$, $\operatorname{sh}$</td><td>poser $u=e^x$ (Méthode 5)</td></tr>
</tbody></table>
<h2 class="pc-th" id="f4">4. Exercices types corrigés</h2>
<div class="pc-ex"><h3><span>1</span>Équation avec arctan</h3><p>Résoudre $\arctan x+\arctan2x=\frac\pi4$.</p>
<details><summary>Solution</summary><div>Si $x<0$ la somme est $<0$ : pas de solution. Pour $x>0$ avec $2x^2<1$ la Proposition 6 donne $\frac{3x}{1-2x^2}=1$, soit $2x^2+3x-1=0$, $x=\frac{-3\pm\sqrt{17}}4$ ; seule $x=\frac{-3+\sqrt{17}}4\approx0{,}28>0$ convient, et $2x^2\approx0{,}16<1$ ✓. Pour $2x^2\ge1$, $\arctan x+\arctan2x\ge\arctan0{,}7+\arctan1{,}4>\frac\pi4$ : pas de solution. Contrôle : $\arctan0{,}2808+\arctan0{,}5616=0{,}7854$ ✓.</div></details></div>
<div class="pc-ex"><h3><span>2</span>Équation avec ch</h3><p>Résoudre $2\cosh x+3\sinh x=4$.</p>
<details><summary>Solution</summary><div>Avec $t=e^x$ : $(t+t^{-1})+\frac32(t-t^{-1})=4$, soit $\frac52t-\frac12t^{-1}=4$, $5t^2-8t-1=0$, $t=\frac{4\pm\sqrt{21}}5$ ; seule $t=\frac{4+\sqrt{21}}5>0$ convient : $x=\ln\frac{4+\sqrt{21}}5$ ✓ ($\approx0{,}167$).</div></details></div>

<h4>Série « niveau grandes prépas » ★★★ (Louis-le-Grand, Henri-IV, Saint-Louis)</h4>
<div class="pc-ex"><h3><span>3</span>Formule de Machin</h3><p>Montrer $4\arctan\frac15-\arctan\frac1{239}=\frac\pi4$.</p>
<details><summary>Solution</summary><div>Proposition 6 : $2\arctan\frac15=\arctan\frac{2/5}{1-1/25}=\arctan\frac5{12}$, puis $2\arctan\frac5{12}=\arctan\frac{5/6}{1-25/144}=\arctan\frac{120}{119}$. Pour la différence on applique la Proposition 6 à $x=\frac{120}{119}$ et $y=-\frac1{239}$ ($xy<0<1$) : $\frac{x+y}{1-xy}=\frac{\frac{120}{119}-\frac1{239}}{1+\frac{120}{119\cdot239}}=\frac{28561}{28561}=1$, donc la différence vaut $\arctan1=\frac\pi4$ ✓. (Formule historique pour calculer $\pi$.)</div></details></div>
<div class="pc-ex"><h3><span>4</span>Angle moitié et arccos</h3><p>Montrer que $\arctan\sqrt{\frac{1-x}{1+x}}=\frac12\arccos x$ pour $x\in]-1,1]$.</p>
<details><summary>Solution</summary><div>Avec $x=\cos\theta$, $\theta\in[0,\pi[$ : $\frac{1-x}{1+x}=\tan^2\frac\theta2$ et $\tan\frac\theta2\ge0$ avec $\frac\theta2\in[0,\frac\pi2[$, donc $f(x)=\frac\theta2=\frac12\arccos x$ ✓. Contrôle : $x=0$ : $\arctan1=\frac\pi4=\frac12\cdot\frac\pi2$ ✓ ; $x=\frac12$ : $\arctan\frac1{\sqrt3}=\frac\pi6=\frac12\cdot\frac\pi3$ ✓.</div></details></div>

<h2 class="pc-th" id="fp">⚠ Pièges classiques (à connaître avant la colle)</h2>
<table class="cr-pieges"><thead><tr><th>Faux</th><th>Correct</th></tr></thead><tbody>
<tr><td>$\arcsin(\sin x)=x$ pour tout $x$</td><td>Seulement sur $[-\frac\pi2,\frac\pi2]$ ; ailleurs, se ramener (ex. $\pi-x$).</td></tr>
<tr><td>$\arctan x+\arctan y=\arctan\frac{x+y}{1-xy}$ toujours</td><td>Seulement si $xy<1$ ; sinon il faut ajouter $\pm\pi$ ($\arctan2+\arctan3=\frac{3\pi}4$).</td></tr>
<tr><td>$\ln(x^2)=2\ln x$</td><td>$2\ln|x|$ ; $\ln$ n'est définie que sur $\mathbb R_+^*$.</td></tr>
<tr><td>$\arccos$ est impaire</td><td>$\arccos(-x)=\pi-\arccos x$ ; c'est $\arcsin$ et $\arctan$ qui sont impaires.</td></tr>
<tr><td>$\arctan'=\frac1{\sqrt{1-x^2}}$</td><td>$\arctan'=\frac1{1+x^2}$ ; $\arcsin'$ n'existe pas en $\pm1$.</td></tr>
<tr><td>$\cosh^2+\sinh^2=1$</td><td>$\cosh^2-\sinh^2=1$ ; $\cosh^2+\sinh^2=\cosh2x$.</td></tr>
<tr><td>$\sqrt{x^2}=x$</td><td>$\sqrt{x^2}=|x|$.</td></tr>
<tr><td>$a^b$ pour $a<0$</td><td>$a^b=e^{b\ln a}$ n'est définie que pour $a>0$ ($b$ réel quelconque).</td></tr>
<tr><td>$\arctan x+\arctan\frac1x=\frac\pi2$ pour tout $x\ne0$</td><td>$\frac\pi2$ pour $x>0$, $-\frac\pi2$ pour $x<0$.</td></tr>
</tbody></table>

<h2 class="pc-th" id="f6">À savoir refaire (checklist de colle)</h2>
<ul class="cr-list">
<li>Dérivées de arcsin, arccos, arctan à partir de la dérivée d'une réciproque.</li>
<li>$\arcsin+\arccos=\frac\pi2$ ; $\arctan x+\arctan\frac1x$ avec la discussion du signe.</li>
<li>Somme d'arctan et sa condition $xy<1$ ; formule de Machin.</li>
<li>Réciproque de $\sinh$ ; résoudre $a\cosh x+b\sinh x=c$ par $t=e^x$.</li>
<li>Simplifier $\arcsin(\sin x)$ et $\arccos(\cos x)$ selon l'intervalle.</li>
</ul>
<p class="pc-meta">Sources d'inspiration : programme officiel de première année (MPSI / PCSI). Rédaction, preuves et exemples propres à GiroMaths ; chaque exemple chiffré est recalculé avant publication.</p>
"""

def verifier():
    ok = lambda a, b, e=1e-9: abs(a - b) < e
    for x in (-2.0, -.3, 0.4, 3.1):
        assert ok(math.cosh(x)**2 - math.sinh(x)**2, 1) and ok(math.cosh(x)**2 + math.sinh(x)**2, math.cosh(2*x))
        assert ok(math.asinh(x), math.log(x + math.sqrt(x*x + 1)))
    assert ok(math.cosh(math.log(2 + 3**.5)), 2) and ok((2+3**.5)*(2-3**.5), 1)
    a, b = 0.7, -1.3; assert ok(math.cosh(a+b), math.cosh(a)*math.cosh(b) + math.sinh(a)*math.sinh(b))
    x = math.log((4 + 21**.5)/5); assert ok(2*math.cosh(x) + 3*math.sinh(x), 4) and (4 - 21**.5)/5 < 0
    for x in (-.9, 0.2, .77): assert ok(math.asin(x) + math.acos(x), math.pi/2)
    for x in (0.3, 4.0): assert ok(math.atan(x) + math.atan(1/x), math.pi/2) and ok(math.atan(-x) + math.atan(-1/x), -math.pi/2)
    assert ok(math.atan(2) + math.atan(3), 3*math.pi/4) and ok(math.atan(-1), -math.pi/4)
    assert ok(math.asin(math.sin(2*math.pi/3)), math.pi/3) and ok(math.atan(math.tan(3*math.pi/4)), -math.pi/4)
    for x, y in ((.5, .3), (-2, .4), (.2, -.7), (3, -.1)): assert x*y < 1 and ok(math.atan(x) + math.atan(y), math.atan((x + y)/(1 - x*y)))
    assert ok(math.atan(.5) + math.atan(1/3), math.pi/4) and ok(4*math.atan(1/5) - math.atan(1/239), math.pi/4)
    assert ok(2*math.atan(1/5), math.atan(5/12)) and ok(2*math.atan(5/12), math.atan(120/119))
    from fractions import Fraction as F
    assert (F(120, 119) - F(1, 239))/(1 + F(120, 119)*F(1, 239)) == 1 and 120*239 - 119 == 28561 and 119*239 + 120 == 28561
    x = (-3 + 17**.5)/4; assert ok(math.atan(x) + math.atan(2*x), math.pi/4) and 2*x*x < 1
    assert math.atan(.7) + math.atan(1.4) > math.pi/4
    for x in (-.9, -.2, 0, .5, .99): assert ok(math.atan(math.sqrt((1-x)/(1+x))), math.acos(x)/2)
    for x in (-3, -.4, .6, 2): 
        assert ok((math.log(abs(x)))*2, math.log(x*x))
    return True

# METH2
_v0 = verifier


def _verifier_meth2():
    import math
    ok = lambda a, b, e=1e-9: abs(a - b) < e
    assert ok(math.log(math.acos(-1)), 1.1447298858) and ok(math.log(math.pi/2), 0.4515827053)   # M6
    assert math.acos(1) == 0 and all(math.acos(x) > 0 for x in (-1, -.5, 0, .99))
    assert ok(math.log(2 + 3**.5), 1.3169578969) and ok(math.cosh(math.log(2 + 3**.5)), 2)
    assert all(math.cosh(x) >= 2 for x in (1.32, -1.4, 3)) and math.cosh(1.31) < 2
    for x in (0, math.log(2)): assert abs(math.exp(2*x) - 3*math.exp(x) + 2) < 1e-12   # M7
    assert abs(math.log(2) + math.log(4) - math.log(8)) < 1e-12
    for x in (1.001, 1.5, 2.9, 3.0): assert math.log(x - 1) + math.log(x + 1) <= math.log(8) + 1e-12
    for x in (3.01, 4.0): assert math.log(x - 1) + math.log(x + 1) > math.log(8)
    g = lambda x: x**x   # M8
    assert ok(g(1/math.e), math.exp(-1/math.e)) and ok(math.exp(-1/math.e), 0.6922006276, 1e-9)
    assert ok(g(.5), 0.7071067812, 1e-9) and ok(g(.2), 0.7247796637, 1e-9) and all(g(x) > g(1/math.e) for x in (.05, .2, .3, .5, 1, 2))
    assert all(abs((g(x + 1e-7) - g(x - 1e-7))/2e-7 - (math.log(x) + 1)*g(x)) < 1e-5 for x in (.3, 1.7))
    assert abs(g(1e-9) - 1) < 1e-7
    for x in (math.pi/2, 3*math.pi/2, math.pi/6, 5*math.pi/6, math.pi/2 + 7*math.pi, math.pi/6 + 4*math.pi):   # M9
        assert ok(math.sin(2*x), math.cos(x), 1e-9)
    n = 20000; sols = [2*math.pi*k/n for k in range(n) if abs(math.sin(4*math.pi*k/n) - math.cos(2*math.pi*k/n)) < 1e-3]
    assert min(abs(x - y) for x in sols for y in (math.pi/6,)) < 1e-3
    for x in (0, math.pi/2): assert ok(math.cos(x) + math.sin(x), 1)   # M10
    for t in (0, 1, 0.37): 
        x = 2*math.atan(t); assert ok(math.cos(x), (1 - t*t)/(1 + t*t)) and ok(math.sin(x), 2*t/(1 + t*t))
    assert abs(math.cos(math.pi) + math.sin(math.pi) - 1) > 1.9



def verifier():
    _v0()
    _verifier_meth2()
