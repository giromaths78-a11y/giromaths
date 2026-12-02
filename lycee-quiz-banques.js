/* Banques de questions du quiz Terminale (chapitres 4 et 5). Chaque générateur tire de nouvelles valeurs
   et calcule la bonne réponse par programme. mk() lève une erreur si les options ne sont pas distinctes : la question est alors retirée. */
(function(g){
var R=function(a,b){return a+Math.floor(Math.random()*(b-a+1));};
var P=function(t){return t[R(0,t.length-1)];};
var sh=function(t){t=t.slice();for(var i=t.length-1;i>0;i--){var j=R(0,i),x=t[i];t[i]=t[j];t[j]=x;}return t;};
var N=function(x,d){var s=(+x).toFixed(d===undefined?3:d);if(s.indexOf('.')>=0)s=s.replace(/0+$/,'').replace(/\.$/,'');return s.replace('.',',').replace('-','−');};
var Fx=function(x,d){return (+x).toFixed(d).replace('.',',').replace('-','−');};
var C=function(n,k){var r=1;for(var i=1;i<=k;i++)r=r*(n-k+i)/i;return Math.round(r);};
var bp=function(n,p,k){return C(n,k)*Math.pow(p,k)*Math.pow(1-p,n-k);};
var cum=function(n,p,k){var s=0;for(var i=0;i<=k;i++)s+=bp(n,p,i);return s;};
/* mk : question à choix ; ok = bonne réponse ; bad = tableau de mauvaises réponses (3 retenues) ; fix = ordre conservé */
function mk(q,ok,bad,fb,fix){
  var seen={},o=[String(ok)];seen[String(ok)]=1;
  bad.forEach(function(b){b=String(b);if(!seen[b]&&o.length<4){seen[b]=1;o.push(b);}});
  if(o.length<4&&!fix)throw new Error('options');
  return {q:q,o:o,a:0,fb:fb,fix:fix};
}
function vf(q,ok,fb){return {q:q,o:['Vrai','Faux'],a:ok?0:1,fb:fb,fix:true};}
var INF='+∞',MINF='−∞',NOL='pas de limite';
var fr=function(x){return N(x,3);};
function lim_q(q){ if(q>1)return INF; if(q>-1&&q<1)return '0'; if(q==1)return '1'; return NOL; }

/* ================= Chapitre 4 ================= */
var B4=[
function(){ var q=P([2,3,1.5,0.5,0.9,-0.5,-2,-1,1,0.99,1.01,-0.8,-3,0.2,5/4]);
  var qs=(q===5/4)?'5/4':N(q,2); var a=lim_q(q);
  return mk('Quelle est la limite de la suite (q<sup>n</sup>) pour q = '+qs+' ?',a,[INF,'0','1',NOL],
   'Si q &gt; 1 : +∞ ; si −1 &lt; q &lt; 1 : 0 ; si q = 1 : 1 ; si q ≤ −1 : pas de limite. Ici q = '+qs+' : <b>'+a+'</b>.',true);},
function(){ var u0=P([-5,-3,-2,2,3,4,6]),q=P([2,3,1.5,0.5,0.8,-0.5,-2,-3,0.1]);
  var a=(q>1)?(u0>0?INF:MINF):(q>-1&&q<1)?'0':NOL;
  return mk('(u<sub>n</sub>) est géométrique de premier terme u<sub>0</sub> = '+u0+' et de raison q = '+N(q,2)+'. Que vaut sa limite ?',a,[INF,MINF,'0',NOL],
   'u<sub>n</sub> = '+u0+' × ('+N(q,2)+')<sup>n</sup>. On regarde q <b>puis</b> le signe de u<sub>0</sub> : <b>'+a+'</b>.',true);},
function(){ var A=P([2,3,4,5]),B=P([2,3,4,5]);if(A==B)throw 0;
  var a=A>B?INF:MINF;
  return mk('Limite de u<sub>n</sub> = '+A+'<sup>n</sup> − '+B+'<sup>n</sup> ?',a,[INF,MINF,'0','1'],
   'On factorise par le plus grand : '+Math.max(A,B)+'<sup>n</sup>(1 − ('+Math.min(A,B)+'/'+Math.max(A,B)+')<sup>n</sup>) ou son opposé. Le facteur entre parenthèses tend vers 1 : limite <b>'+a+'</b>.',true);},
function(){ var A=P([2,3,4,5,6]),B=P([2,3,4,5,6]);if(A==B)throw 0;
  var a=A>B?INF:'0';
  return mk('Limite de u<sub>n</sub> = '+A+'<sup>n</sup> / '+B+'<sup>n</sup> ?',a,[INF,'0','1',MINF],
   'u<sub>n</sub> = ('+A+'/'+B+')<sup>n</sup> et '+A+'/'+B+(A>B?' &gt; 1':' &lt; 1')+' : limite <b>'+a+'</b>.',true);},
function(){ var A=R(1,9),Bc=P([-6,-4,-3,2,3,5]),q=P([0.5,0.2,0.9,0.1,-0.5]);
  return mk('Limite de u<sub>n</sub> = '+A+' + ('+Bc+') × ('+N(q,1)+')<sup>n</sup> ?',String(A),[String(A+Bc),'0',INF,String(Bc)],
   'Comme −1 &lt; '+N(q,1)+' &lt; 1, ('+N(q,1)+')<sup>n</sup> → 0 donc u<sub>n</sub> → '+A+' + 0 = <b>'+A+'</b>.',false);},
function(){ var b=R(-6,4);
  var a=(b>=-1)?'croissante':'ni croissante ni décroissante';
  return mk('Sens de variation de u<sub>n</sub> = n² '+(b>=0?'+ ':'− ')+Math.abs(b)+'n + 3 (n ∈ ℕ) ?',a,['croissante','décroissante','ni croissante ni décroissante','constante'],
   'u<sub>n+1</sub> − u<sub>n</sub> = 2n + 1 '+(b>=0?'+ ':'− ')+Math.abs(b)+' = '+(2*0+1+b)+' pour n = 0 et il augmente avec n. '+(b>=-1?'Toujours ≥ 0 : <b>croissante</b>.':'Négatif pour n = 0, positif ensuite : <b>ni croissante ni décroissante</b>.'),true);},
function(){ var A=P([1,2,3,5]),r=P([2,3,0.5,0.25,1,1.5,0.9]);
  var a=r>1?'croissante':r<1?'décroissante':'constante';
  return mk('u<sub>n</sub> = '+A+' × '+N(r,2)+'<sup>n</sup>. Quel est son sens de variation (méthode du quotient) ?',a,['croissante','décroissante','constante','ni croissante ni décroissante'],
   'u<sub>n</sub> &gt; 0 et u<sub>n+1</sub>/u<sub>n</sub> = '+N(r,2)+(r>1?' &gt; 1':r<1?' &lt; 1':' = 1')+' : <b>'+a+'</b>.',true);},
function(){ var a0=R(2,9),d=R(1,5),s=P([1,-1]);
  var a=s>0?'croissante':'décroissante';
  return mk('u<sub>n</sub> = '+a0+' '+(s>0?'+ ':'− ')+d+'n. Quel est son sens de variation ?',a,['croissante','décroissante','constante','ni croissante ni décroissante'],
   'u<sub>n+1</sub> − u<sub>n</sub> = '+(s>0?'':'−')+d+(s>0?' &gt; 0':' &lt; 0')+' : <b>'+a+'</b>.',true);},
function(){ var a=P([0.01,0.02,0.05,0.1,0.2,0.5]),n=P([10,20,50,100]);
  var ok=1+n*a;
  return mk('Avec l\'inégalité de Bernoulli, quelle minoration obtient-on de (1 + '+N(a,2)+')<sup>'+n+'</sup> ?','(1 + '+N(a,2)+')<sup>'+n+'</sup> ≥ '+N(ok,2),
   ['(1 + '+N(a,2)+')<sup>'+n+'</sup> ≥ '+N(1+n+a,2),'(1 + '+N(a,2)+')<sup>'+n+'</sup> ≥ '+N(n*a,2),'(1 + '+N(a,2)+')<sup>'+n+'</sup> ≥ '+N(1+Math.pow(a,n),2)],
   'Pour a &gt; 0, (1 + a)<sup>n</sup> ≥ 1 + na : 1 + '+n+' × '+N(a,2)+' = <b>'+N(ok,2)+'</b>.',false);},
function(){ var a=P([1,2,3,4,5]),b=P([1,2,3]),c=P([0,1,2,3]);
  var cases=[
   {t:'1/(n+1)',r:'bornée'},{t:'n²',r:'minorée mais non majorée'},{t:'−n',r:'majorée mais non minorée'},
   {t:'(−2)<sup>n</sup>',r:'ni majorée ni minorée'},{t:'(−1)<sup>n</sup>',r:'bornée'},{t:'3 − 2<sup>n</sup>',r:'majorée mais non minorée'},
   {t:'2 + 1/(n+1)',r:'bornée'},{t:'n + (−1)<sup>n</sup>',r:'minorée mais non majorée'},{t:'3<sup>n</sup>',r:'minorée mais non majorée'},{t:'(0,5)<sup>n</sup>',r:'bornée'}];
  var k=P(cases);
  return mk('La suite u<sub>n</sub> = '+k.t+' (n ∈ ℕ) est :',k.r,['bornée','minorée mais non majorée','majorée mais non minorée','ni majorée ni minorée'],
   'Réponse : <b>'+k.r+'</b>. Une suite est bornée si elle est majorée <i>et</i> minorée.',true);},
function(){ var M=R(2,9);
  return mk('(u<sub>n</sub>) est croissante et majorée par '+M+'. Que peut-on affirmer ?','Elle converge vers un réel ℓ avec ℓ ≤ '+M,
   ['Elle converge vers '+M,'Elle diverge vers +∞','Elle converge vers un réel ℓ avec ℓ ≥ '+M],
   'Théorème de convergence monotone : elle converge, mais sa limite est seulement ≤ '+M+' (le théorème ne donne pas la valeur de ℓ).',false);},
function(){ var s=P([0,1]);
  var t=s?'décroissante et non minorée':'croissante et non majorée';
  var a=s?MINF:INF;
  return mk('(u<sub>n</sub>) est '+t+'. Que peut-on affirmer ?','Elle diverge vers '+a,['Elle converge','Elle diverge vers '+(s?INF:MINF),'Elle n\'a pas de limite'],
   'Propriété du cours : '+t+' ⇒ divergence vers '+a+'.',false);},
function(){ var a=P([0.5,0.2,0.4,0.6,0.8]),l=R(2,20),ai=Math.round(a*10);
  var b=l*(10-ai)/10;
  return mk('(u<sub>n</sub>) définie par u<sub>n+1</sub> = '+N(a,1)+'u<sub>n</sub> + '+N(b,2)+' converge vers ℓ. Que vaut ℓ ?',String(l),[N(b,2),String(l+1),N(b/a,2),String(l*2)],
   'ℓ = f(ℓ) : ℓ = '+N(a,1)+'ℓ + '+N(b,2)+' ⇒ '+N(1-a,1)+'ℓ = '+N(b,2)+' ⇒ <b>ℓ = '+l+'</b>.',false);},
function(){ var a=P([0.5,0.2,0.4,0.6,0.8]),l=R(2,20),b=l*(1-a);
  return mk('u<sub>n+1</sub> = '+N(a,1)+'u<sub>n</sub> + '+N(b,2)+' et ℓ = '+l+'. La suite v<sub>n</sub> = u<sub>n</sub> − '+l+' est géométrique de raison :',N(a,1),[N(1-a,1),String(l),N(b,2)],
   'v<sub>n+1</sub> = u<sub>n+1</sub> − ℓ = '+N(a,1)+'(u<sub>n</sub> − ℓ) = '+N(a,1)+' v<sub>n</sub>.',false);},
function(){ var m=P([2,3,4,5,6]),k=m*m-m;
  return mk('u<sub>n+1</sub> = √(u<sub>n</sub> + '+k+') converge vers ℓ. Que vaut ℓ ?',String(m),[N(1-m,0),String(m+1),String(k),String(m-1)],
   'ℓ = √(ℓ + '+k+') ⇒ ℓ ≥ 0 et ℓ² = ℓ + '+k+' ⇒ ℓ² − ℓ − '+k+' = 0, racines '+m+' et '+(1-m)+'. On garde la racine positive : <b>'+m+'</b>.',false);},
function(){ var q=P([1.1,1.5,2,1.05,1.2,3]),A=P([100,1000,10000,1e6]);
  var n=0;while(Math.pow(q,n)<=A)n++; var r=Math.pow(q,n)/A,r2=Math.pow(q,n-1)/A;
  if(Math.abs(r-1)<1e-6||Math.abs(r2-1)<1e-6)throw 0;
  return mk('Plus petit entier n tel que '+N(q,2)+'<sup>n</sup> &gt; '+A+' ?',String(n),[String(n-1),String(n+1),String(n+10)],
   'On teste avec une boucle <code>while</code> : '+N(q,2)+'<sup>'+(n-1)+'</sup> ≈ '+N(Math.pow(q,n-1),1)+' ≤ '+A+' et '+N(q,2)+'<sup>'+n+'</sup> ≈ '+N(Math.pow(q,n),1)+' &gt; '+A+'.',false);},
function(){ var q=P([0.9,0.8,0.5,0.95,0.99]),e=P([0.1,0.01,0.001,1e-6]);
  var n=0;while(Math.pow(q,n)>=e)n++; var r=Math.pow(q,n)/e,r2=Math.pow(q,n-1)/e;
  if(Math.abs(r-1)<1e-6||Math.abs(r2-1)<1e-6)throw 0;
  return mk('Plus petit entier n tel que '+N(q,2)+'<sup>n</sup> &lt; '+N(e,6)+' ?',String(n),[String(n-1),String(n+1),String(n+10)],
   ''+N(q,2)+'<sup>'+(n-1)+'</sup> ≈ '+N(Math.pow(q,n-1),6)+' ≥ '+N(e,6)+' et '+N(q,2)+'<sup>'+n+'</sup> ≈ '+N(Math.pow(q,n),6)+' &lt; '+N(e,6)+'.',false);},
function(){ var M=P([1,2,3,4,5,6]);
  var ok=3+M-M; // 1+2/n ≤ 3
  return mk('(u<sub>n</sub>) est définie pour n ≥ 1 par u<sub>n</sub> = '+(M)+' + '+(2*M)+'/n. Quel nombre est un majorant de (u<sub>n</sub>) ?',String(3*M),[String(3*M-1),String(2*M),String(M)],
   'Pour n ≥ 1, 0 &lt; 1/n ≤ 1 donc '+M+' &lt; u<sub>n</sub> ≤ '+M+' + '+(2*M)+' = '+(3*M)+'. Seul <b>'+(3*M)+'</b> est ≥ tous les termes (u<sub>1</sub> = '+(3*M)+').',false);},
function(){ var L=[
 ['Si (u<sub>n</sub>) est croissante, alors elle tend vers +∞.',0,'Contre-exemple : u<sub>n</sub> = 1 − 1/(n+1) est croissante et converge vers 1.'],
 ['Toute suite convergente est bornée.',1,'Propriété du cours.'],
 ['Toute suite bornée converge.',0,'Contre-exemple : (−1)<sup>n</sup>.'],
 ['Une suite décroissante et minorée converge.',1,'Théorème de convergence monotone.'],
 ['Si (u<sub>n</sub>) est croissante et majorée par 4, sa limite vaut 4.',0,'Elle converge vers un réel ℓ ≤ 4, pas forcément 4.'],
 ['La suite (0,99<sup>n</sup>) converge vers 0.',1,'−1 &lt; 0,99 &lt; 1.'],
 ['La suite ((−1,01)<sup>n</sup>) converge.',0,'−1,01 ≤ −1 : pas de limite.'],
 ['Une suite non majorée tend vers +∞.',0,'Non : u<sub>n</sub> = n·(−1)<sup>n</sup> n\'est pas majorée et n\'a pas de limite. Il faut aussi qu\'elle soit croissante.'],
 ['Une suite croissante et non majorée diverge vers +∞.',1,'Propriété du cours (démonstration avec A et N).'],
 ['Si u<sub>n</sub> &gt; 0 pour tout n et (u<sub>n</sub>) converge vers ℓ, alors ℓ &gt; 0.',0,'On a seulement ℓ ≥ 0 : u<sub>n</sub> = 1/(n+1).'],
 ['Si u<sub>n+1</sub> = f(u<sub>n</sub>) avec f croissante, alors (u<sub>n</sub>) est croissante.',0,'Pas toujours : tout dépend de u<sub>0</sub> (ex. f(x) = x/2, u<sub>0</sub> = 4 est décroissante).'],
 ['q<sup>n</sup> → 0 si −1 &lt; q &lt; 1.',1,'C\'est le cours.']];
  var e=P(L);return vf(e[0],e[1],e[2]);},
function(){ return mk('Dans la démonstration par récurrence, l\'<b>hérédité</b> consiste à :','Supposer P(k) vraie et montrer que P(k+1) est vraie',
   ['Vérifier P(0)','Montrer P(n) pour toutes les valeurs de n une par une','Supposer P(k+1) vraie et montrer P(k)'],'Initialisation : P(0). Hérédité : P(k) ⇒ P(k+1). Conclusion : P(n) pour tout n.',false);},
function(){ var M=R(2,6);
  return mk('Pour montrer par récurrence que 0 ≤ u<sub>n</sub> ≤ u<sub>n+1</sub> ≤ '+M+' avec u<sub>n+1</sub> = f(u<sub>n</sub>), que doit-on savoir sur f ?','f est croissante sur [0 ; '+M+']',
   ['f est positive','f est décroissante sur [0 ; '+M+']','f est dérivable en 0'],
   'On applique f aux inégalités : cela conserve leur sens seulement si f est croissante.',false);},
function(){ var A=R(2,9);
  return mk('(u<sub>n</sub>) est croissante et converge vers ℓ. Que peut-on dire de u<sub>0</sub> et ℓ ?','u<sub>0</sub> ≤ ℓ',['u<sub>0</sub> ≥ ℓ','u<sub>0</sub> = ℓ','On ne peut rien dire'],
   'Croissante : tous les termes sont ≤ ℓ (le passage à la limite dans u<sub>n</sub> ≥ u<sub>0</sub> donne ℓ ≥ u<sub>0</sub>). Utile pour éliminer une solution de ℓ = f(ℓ).',false);},
function(){ var a=R(1,4),b=R(1,4);
  var q=P([3,4,5]),u0=P([1,2,3]);
  return mk('(u<sub>n</sub>) est géométrique de raison '+q+' et u<sub>0</sub> = '+u0+'. Alors lim S<sub>n</sub> = lim (u<sub>0</sub> + … + u<sub>n</sub>) vaut :',INF,[MINF,'0',N(u0/(1-q),2)],
   'La raison est &gt; 1 et u<sub>0</sub> &gt; 0 : les termes tendent vers +∞, donc la somme aussi. (La formule u<sub>0</sub>/(1 − q) ne vaut que pour |q| &lt; 1.)',false);},
function(){ var q=P([0.5,0.2,0.8]),u0=P([2,5,10]);
  return mk('Avec la suite géométrique de raison '+N(q,1)+' et de premier terme u<sub>0</sub> = '+u0+', la suite (u<sub>n</sub>) est :','décroissante et converge vers 0',
   ['croissante et converge vers 0','décroissante et diverge vers −∞','croissante et diverge vers +∞'],
   'u<sub>0</sub> &gt; 0 et 0 &lt; q &lt; 1 : les termes diminuent et tendent vers 0.',false);},
function(){ var q=P([2,3,1.5]),u0=P([-1,-2,-3]);
  return mk('(u<sub>n</sub>) est géométrique de raison '+N(q,1)+' et de premier terme '+N(u0,0)+'. Sa limite est :',MINF,[INF,'0',NOL],
   'q &gt; 1 donc q<sup>n</sup> → +∞ ; comme u<sub>0</sub> &lt; 0 : <b>−∞</b>.',true);},
function(){ var u0=P([0.5,2,3]),n=P([1,2]);
  var l=1-0;
  return mk('Pour u<sub>n+1</sub> = u<sub>n</sub> + 1/u<sub>n</sub> avec u<sub>0</sub> = 1, une limite finie ℓ vérifierait ℓ = ℓ + 1/ℓ. Que conclut-on ?','C\'est impossible : la suite n\'est pas majorée et tend vers +∞',
   ['ℓ = 1','ℓ = 0','La suite converge vers 1/ℓ'],'ℓ = ℓ + 1/ℓ donne 1/ℓ = 0 : impossible. Croissante non majorée ⇒ diverge vers +∞.',false);},
function(){ var q=P([0.5,0.6,0.9,1.5,1.2,-0.5]);
  var a=q>1?'croissante':'décroissante'; if(q<0)throw 0;
  return mk('Pour la suite géométrique de premier terme 1 et de raison '+N(q,1)+', le rapport u<sub>n+1</sub>/u<sub>n</sub> vaut :',N(q,1),['1',N(1/q,2),N(q-1,1)],
   'Dans une suite géométrique, le quotient de deux termes consécutifs est la raison.',false);},
function(){ var ap=R(2,6);
  return mk('On trace la droite d\'équation y = x et la courbe de f pour représenter u<sub>n+1</sub> = f(u<sub>n</sub>). Pour passer de u<sub>n</sub> à u<sub>n+1</sub> sur l\'axe des abscisses, on utilise :',
   'la courbe de f (pour lire l\'ordonnée) puis la droite y = x (pour reporter)',['la droite y = x seulement','l\'axe des ordonnées seulement','la tangente à la courbe'],
   'On monte jusqu\'à la courbe (ordonnée f(u<sub>n</sub>) = u<sub>n+1</sub>) puis on reporte cette valeur sur l\'axe des abscisses avec la droite y = x.',false);}
,
function(){ var a=R(2,6),k=P([1,2]);
  var f=(k==1)?a+' − e<sup>−x</sup>':a+' − e<sup>−x²</sup>';
  var ok=(k==1)?'Croissante sur ℝ':'Croissante sur [0 ; +∞[';
  return mk('La fonction f définie par f(x) = '+f+' est :',ok,['Décroissante sur ℝ','Décroissante sur [0 ; +∞[','Croissante sur ]−∞ ; 0]'],
   (k==1)?'f\'(x) = e<sup>−x</sup> &gt; 0 : f est <b>croissante</b> sur ℝ.':'f\'(x) = 2x·e<sup>−x²</sup> ≥ 0 pour x ≥ 0 : f est <b>croissante</b> sur [0 ; +∞[.',true);},
function(){ var v0=P([1,2,3]);
  return mk('v<sub>0</sub> = '+v0+' et v<sub>n+1</sub> = v<sub>n</sub>·e<sup>−v<sub>n</sub></sup>. La suite (v<sub>n</sub>) est :','Décroissante et minorée par 0, donc convergente',['Croissante et majorée, donc convergente','Décroissante et tend vers −∞','Non monotone'],
   'v<sub>n</sub> &gt; 0 donc e<sup>−v<sub>n</sub></sup> &lt; 1 et v<sub>n+1</sub> − v<sub>n</sub> = v<sub>n</sub>(e<sup>−v<sub>n</sub></sup> − 1) &lt; 0. Décroissante, minorée par 0 : <b>elle converge</b>.',true);}
];

/* ================= Chapitre 5 ================= */
/* ---- tableaux de loi ---- */
function loiTab(){ var xs=P([[0,1,2,3],[1,2,3,4],[-1,0,1,2],[0,2,4,6],[-2,0,1,5]]);
  var ps; do{ ps=[R(1,5)*5,R(1,5)*5,R(1,5)*5]; }while(ps[0]+ps[1]+ps[2]>=95);
  ps.push(100-ps[0]-ps[1]-ps[2]); return {xs:xs,ps:ps}; }
var B5=[
function(){ var n=R(4,10),p=P([0.2,0.3,0.4,0.6,0.7]),k=R(1,n-1),q=1-p;
  var ok=fr(bp(n,p,k));
  return mk('X suit B('+n+' ; '+N(p,1)+'). Que vaut P(X = '+k+') (arrondi à 10<sup>−3</sup>) ?',ok,
   [fr(Math.pow(p,k)*Math.pow(q,n-k)),fr(C(n,k)*Math.pow(p,n-k)*Math.pow(q,k)),fr(cum(n,p,k))],
   'P(X = '+k+') = C('+n+','+k+') × '+N(p,1)+'<sup>'+k+'</sup> × '+N(q,1)+'<sup>'+(n-k)+'</sup> = C('+n+','+k+') = '+C(n,k)+' ⇒ <b>'+ok+'</b>.',false);},
function(){ var n=P([10,20,25,40,50,100]),p=P([0.1,0.2,0.3,0.4,0.05]);
  return mk('X suit B('+n+' ; '+N(p,2)+'). Que vaut E(X) ?',N(n*p,2),[N(n*(1-p),2),N(n*p*(1-p),2),N(n+p,2)],
   'E(X) = np = '+n+' × '+N(p,2)+' = <b>'+N(n*p,2)+'</b>.',false);},
function(){ var n=P([10,20,40,50,100]),p=P([0.1,0.2,0.3,0.4,0.5]);
  return mk('X suit B('+n+' ; '+N(p,1)+'). Que vaut V(X) ?',N(n*p*(1-p),2),[N(n*p,2),N(Math.sqrt(n*p*(1-p)),2),N(n*p*p,2)],
   'V(X) = np(1 − p) = '+n+' × '+N(p,1)+' × '+N(1-p,1)+' = <b>'+N(n*p*(1-p),2)+'</b>.',false);},
function(){ var n=P([10,20,40,50,100]),p=P([0.1,0.2,0.3,0.4,0.5]);
  return mk('X suit B('+n+' ; '+N(p,1)+'). L\'écart type σ(X) vaut (arrondi à 10<sup>−2</sup>) :',N(Math.sqrt(n*p*(1-p)),2),[N(n*p*(1-p),2),N(n*p,2),N(Math.sqrt(n*p),2)],
   'σ = √(np(1 − p)) = √'+N(n*p*(1-p),2)+' ≈ <b>'+N(Math.sqrt(n*p*(1-p)),2)+'</b>.',false);},
function(){ var n=R(3,12),p=P([0.1,0.2,0.3,0.4,0.5]);
  var ok=fr(1-Math.pow(1-p,n));
  return mk('X suit B('+n+' ; '+N(p,1)+'). Que vaut P(X ≥ 1) (arrondi à 10<sup>−3</sup>) ?',ok,[fr(Math.pow(1-p,n)),fr(1-Math.pow(p,n)),fr(n*p)],
   'P(X ≥ 1) = 1 − P(X = 0) = 1 − '+N(1-p,1)+'<sup>'+n+'</sup> ≈ <b>'+ok+'</b>.',false);},
function(){ var k=R(3,8),a=R(2,5),b=a+R(2,4),T=P([0,1,2,3,4]);
  var L=[
   ['« au moins '+k+' succès »','1 − P(X ≤ '+(k-1)+')',['1 − P(X ≤ '+k+')','P(X ≤ '+k+')','P(X ≤ '+(k-1)+')']],
   ['« plus de '+k+' succès » (strictement)','1 − P(X ≤ '+k+')',['1 − P(X ≤ '+(k-1)+')','P(X ≤ '+k+')','P(X ≥ '+(k-1)+')']],
   ['« au plus '+k+' succès »','P(X ≤ '+k+')',['P(X ≤ '+(k-1)+')','1 − P(X ≤ '+k+')','P(X ≥ '+k+')']],
   ['« moins de '+k+' succès » (strictement)','P(X ≤ '+(k-1)+')',['P(X ≤ '+k+')','1 − P(X ≤ '+(k-1)+')','P(X ≥ '+k+')']],
   ['« entre '+a+' et '+b+' succès » (inclus)','P(X ≤ '+b+') − P(X ≤ '+(a-1)+')',['P(X ≤ '+b+') − P(X ≤ '+a+')','P(X ≤ '+b+') + P(X ≤ '+(a-1)+')','P(X ≤ '+(b-1)+') − P(X ≤ '+(a-1)+')']]];
  var e=L[T];
  return mk('Pour X ~ B(n ; p), l\'événement '+e[0]+' a pour probabilité :',e[1],e[2],'Pour une variable à valeurs entières, « X &lt; k » = « X ≤ k − 1 » et « X ≥ k » est le contraire de « X ≤ k − 1 ».',false);},
function(){ var L=[
 ['On tire <b>avec remise</b> 5 boules dans une urne contenant 3 rouges et 7 noires. X est le nombre de boules rouges.',1,'Épreuves identiques et indépendantes (avec remise) : B(5 ; 0,3).'],
 ['On tire <b>sans remise</b> 5 boules dans une urne de 10 boules dont 3 rouges. X est le nombre de boules rouges.',0,'Sans remise, la composition de l\'urne change : épreuves non indépendantes.'],
 ['On lance 8 fois un dé équilibré. X est le nombre de 6 obtenus.',1,'Répétitions indépendantes de même probabilité 1/6 : B(8 ; 1/6).'],
 ['On lance un dé jusqu\'à obtenir le premier 6. X est le nombre de lancers.',0,'Le nombre de répétitions n\'est pas fixé à l\'avance.'],
 ['On lance 3 dés. X est la somme des faces.',0,'X ne compte pas des succès.'],
 ['Un QCM de 12 questions à 4 choix : on répond au hasard. X est le nombre de bonnes réponses.',1,'B(12 ; 1/4).'],
 ['On lance 10 fois une pièce équilibrée. X est le nombre de Pile.',1,'B(10 ; 0,5).'],
 ['Un joueur dont la probabilité de réussir s\'améliore à chaque tentative tire 10 fois. X est son nombre de réussites.',0,'La probabilité de succès n\'est pas constante.'],
 ['Dans une grande population (assimilé à un tirage avec remise), 6 % des pièces sont défectueuses. On en prélève 50. X est le nombre de pièces défectueuses.',1,'B(50 ; 0,06) : l\'énoncé autorise l\'assimilation avec remise.']];
  var e=P(L);return {q:'X suit-elle une loi binomiale ? '+e[0],o:['Oui','Non'],a:e[1]?0:1,fb:e[2],fix:true};},
function(){ var n=R(5,20),E=[['un 6','1/6'],['un nombre pair','1/2'],['un multiple de 3','1/3'],['un 1 ou un 2','1/3']];
  var e=P(E),p=e[1];
  return mk('On lance '+n+' fois un dé équilibré à 6 faces. X est le nombre de fois où l\'on obtient '+e[0]+'. Quelle est la loi de X ?','B('+n+' ; '+p+')',
   ['B('+p.split('/')[1]+' ; '+n+')','B('+n+' ; '+(p=='1/2'?'1/3':'1/2')+')','B('+n+' ; 1/'+n+')'],
   'n = nombre de répétitions = '+n+' ; p = probabilité du succès « '+e[0]+' » = '+p+'.',false);},
function(){ var a=P([0.4,0.5,0.6,0.7]),p1=P([2,3,4,5]),p2=P([6,8,10]);
  var ok=a*p1/100+(1-a)*p2/100;
  return mk('Un fournisseur A livre '+Math.round(a*100)+' % des pièces ('+p1+' % défectueuses), un fournisseur B le reste ('+p2+' % défectueuses). Quelle est la probabilité qu\'une pièce soit défectueuse ?',N(ok,4),
   [N(a*p1/100,4),N((p1+p2)/200,4),N((p1+p2)/100,4)],
   'Probabilités totales : P(D) = '+N(a,1)+' × '+N(p1/100,2)+' + '+N(1-a,1)+' × '+N(p2/100,2)+' = <b>'+N(ok,4)+'</b>.',false);},
function(){ var a=P([0.4,0.5,0.6,0.7]),p1=P([2,3,4,5]),p2=P([6,8,10]);
  var pd=a*p1/100+(1-a)*p2/100,ok=a*p1/100/pd;
  return mk('Même situation (A : '+Math.round(a*100)+' % des pièces, '+p1+' % défectueuses ; B : '+p2+' % défectueuses). Une pièce est défectueuse : probabilité qu\'elle vienne de A (arrondi à 10<sup>−3</sup>) ?',fr(ok),
   [fr(a),fr(a*p1/100),fr(1-ok)],
   'P<sub>D</sub>(A) = P(A ∩ D)/P(D) = '+N(a*p1/100,4)+' / '+N(pd,4)+' ≈ <b>'+fr(ok)+'</b>.',false);},
function(){ var T=P([[0.2,0.5,0.3],[0.1,0.6,0.3],[0.25,0.25,0.5],[0.4,0.4,0.2],[0.3,0.3,0.4]]),x=P([[-1,2,5],[0,1,3],[-2,0,4],[1,2,6]]);
  var E=T[0]*x[0]+T[1]*x[1]+T[2]*x[2];
  return mk('X prend les valeurs '+x.map(function(v){return N(v,0);}).join(' ; ')+' avec les probabilités '+T.map(function(v){return N(v,2);}).join(' ; ')+'. Que vaut E(X) ?',N(E,2),
   [N((x[0]+x[1]+x[2])/3,2),N(E+1,2),N(T[2]*x[0]+T[1]*x[1]+T[0]*x[2],2)],
   'E(X) = somme des p<sub>i</sub> x<sub>i</sub> = <b>'+N(E,2)+'</b> (moyenne <i>pondérée</i>).',false);},
function(){ var T=P([[0.2,0.5,0.3],[0.1,0.6,0.3],[0.25,0.25,0.5],[0.4,0.4,0.2]]),x=P([[-1,2,5],[0,1,3],[-2,0,4],[1,2,6]]);
  var E=T[0]*x[0]+T[1]*x[1]+T[2]*x[2],E2=T[0]*x[0]*x[0]+T[1]*x[1]*x[1]+T[2]*x[2]*x[2],V=E2-E*E;
  return mk('X prend les valeurs '+x.map(function(v){return N(v,0);}).join(' ; ')+' avec les probabilités '+T.map(function(v){return N(v,2);}).join(' ; ')+'. Que vaut V(X) ?',N(V,4),
   [N(E2,4),N(E*E,4),N(Math.sqrt(V),4)],'V(X) = E(X²) − E(X)² = '+N(E2,4)+' − '+N(E*E,4)+' = <b>'+N(V,4)+'</b>.',false);},
function(){ var e=P([1,2,2.5,3,4]),v=P([1,2,3,4]),a=P([2,3,4,-2,-3]),b=R(1,6);
  var w=R(0,1);
  if(w==0)return mk('E(X) = '+N(e,1)+'. Que vaut E('+a+'X + '+b+') ?',N(a*e+b,2),[N(a*a*e+b,2),N(a*e,2),N((a+b)*e,2)],'E(aX + b) = aE(X) + b = '+a+' × '+N(e,1)+' + '+b+' = <b>'+N(a*e+b,2)+'</b>.',false);
  return mk('V(X) = '+v+'. Que vaut V('+a+'X + '+b+') ?',String(a*a*v),[String(a*v),String(a*a*v+b),String(a*v+b)],'V(aX + b) = a²V(X) = '+(a*a)+' × '+v+' = <b>'+(a*a*v)+'</b> (le +b ne change pas la dispersion).',false);},
function(){ var n=R(5,10),k=R(2,n-2);
  var ok=C(n,k);
  return mk('Que vaut le coefficient binomial C('+n+', '+k+') (nombre de chemins avec '+k+' succès parmi '+n+') ?',String(ok),[String(n*k),String(C(n,k+1)),String(Math.pow(n,k))],
   'C('+n+','+k+') = '+n+'! / ('+k+'!×'+(n-k)+'!) = <b>'+ok+'</b>.',false);},
function(){ var n=R(3,6),k=R(1,n-1),ok=cum(n,0.5,k);
  return mk('X suit B('+n+' ; 0,5). Que vaut P(X ≤ '+k+') (arrondi à 10<sup>−3</sup>) ?',fr(ok),[fr(bp(n,0.5,k)),fr(cum(n,0.5,k-1)),fr(1-ok)],
   'P(X ≤ '+k+') = '+Array.apply(null,Array(k+1)).map(function(_,i){return 'P(X = '+i+')';}).join(' + ')+' ≈ <b>'+fr(ok)+'</b>. (Calculatrice : binomFRép('+n+', 0,5, '+k+').)',false);},
function(){ var p=P([0.1,0.2,0.3,0.05]),al=P([0.9,0.95,0.99]);
  var n=1;while(1-Math.pow(1-p,n)<al)n++; var x1=1-Math.pow(1-p,n),x0=1-Math.pow(1-p,n-1);
  if(Math.abs(x1-al)<1e-9||Math.abs(x0-al)<1e-9)throw 0;
  return mk('Chaque épreuve réussit avec la probabilité '+N(p,2)+'. Plus petit nombre n d\'épreuves pour que P(au moins un succès) ≥ '+N(al,2)+' ?',String(n),[String(n-1),String(n+1),String(Math.round(al/p))],
   'P(au moins un succès) = 1 − '+N(1-p,2)+'<sup>n</sup>. Pour n = '+(n-1)+' : '+N(x0,4)+' &lt; '+N(al,2)+' ; pour n = '+n+' : '+N(x1,4)+' ≥ '+N(al,2)+'.',false);},
function(){ var n=R(8,30),p=P([0.1,0.2,0.3,0.4,0.6]);
  var m=(n+1)*p; if(Math.abs(m-Math.round(m))<1e-9)throw 0; var k=Math.floor(m);
  var best=0,bi=0;for(var i=0;i<=n;i++){var v=bp(n,p,i);if(v>best){best=v;bi=i;}}
  if(bi!=k)throw new Error('mode');
  return mk('X suit B('+n+' ; '+N(p,1)+'). Pour quelle valeur de k la probabilité P(X = k) est-elle maximale ?',String(k),[String(k+1),String(k-1),String(Math.round(n*(1-p)))],
   'P(X = k+1) &gt; P(X = k) ⇔ k &lt; (n+1)p − 1 = '+N(m-1,2)+'. Le maximum est en k = ⌊(n+1)p⌋ = <b>'+k+'</b>.',false);},
function(){ var a=P([0.5,0.2,0.4,0.25]),b=P([0.5,0.2,0.1,0.25]),c=P([0.5,0.4,0.2,0.1]);
  var ok=a*b*c;
  return mk('Trois épreuves indépendantes ont pour probabilités de succès '+N(a,2)+', '+N(b,2)+' et '+N(c,2)+'. Probabilité des trois succès ?',N(ok,4),[N(a+b+c,4),N((a+b+c)/3,4),N((1-a)*(1-b)*(1-c),4)],
   'Principe multiplicatif : '+N(a,2)+' × '+N(b,2)+' × '+N(c,2)+' = <b>'+N(ok,4)+'</b>.',false);},
function(){ var p=P([0.2,0.3,0.4,0.6,0.7]);
  return mk('X suit la loi de Bernoulli de paramètre '+N(p,1)+'. Que vaut V(X) ?',N(p*(1-p),2),[N(p,1),N(p*p,2),N(1-p,1)],'V(X) = p(1 − p) = '+N(p,1)+' × '+N(1-p,1)+' = <b>'+N(p*(1-p),2)+'</b>.',false);},
function(){ var n=R(3,6),p=P([0.5,0.6,0.7,0.8,0.9]);
  var ok=Math.pow(p,n);
  return mk('X suit B('+n+' ; '+N(p,1)+'). Que vaut P(X = '+n+') ?',N(ok,4),[N(n*p,2),N(1-Math.pow(p,n),4),N(Math.pow(1-p,n),4)],'Un seul chemin : '+N(p,1)+'<sup>'+n+'</sup> = <b>'+N(ok,4)+'</b>.',false);},
function(){ var x=P([0.15,0.2,0.3,0.25]),y=P([0.35,0.3,0.1,0.5]);
  if(x+y>=1)throw 0;
  return mk('X prend les valeurs 1, 2 et 3 avec les probabilités '+N(x,2)+' ; '+N(y,2)+' et a. Que vaut a ?',N(1-x-y,2),[N(x+y,2),N(1-x,2),N(1-y,2)],'La somme des probabilités vaut 1 : a = 1 − '+N(x,2)+' − '+N(y,2)+' = <b>'+N(1-x-y,2)+'</b>.',false);},
function(){ var n=P([10,20,30]),p=P([0.2,0.3,0.4,0.5]),a=P([2,3,5]),b=P([1,2,4]);
  return mk('X suit B('+n+' ; '+N(p,1)+'). Le gain d\'un jeu est G = '+a+'X − '+b+'. Que vaut E(G) ?',N(a*n*p-b,2),[N(a*n*p+b,2),N(n*p-b,2),N(a*a*n*p-b,2)],
   'E(G) = aE(X) + b = '+a+' × '+N(n*p,2)+' − '+b+' = <b>'+N(a*n*p-b,2)+'</b>.',false);},
function(){ var L=[
 ['Si X suit B(1 ; 0,5), alors P(X ≥ 1) = 1 − P(X ≤ 1).',0,'P(X ≥ 1) = 1 − P(X ≤ <b>0</b>) = 1 − P(X = 0) = 0,5.'],
 ['Si X suit une loi binomiale, E(X) est forcément un entier.',0,'E(X) = np n\'est pas forcément entier (ex. B(5 ; 0,3) : 1,5).'],
 ['Pour X ~ B(n ; 0,5), P(X = k) = P(X = n − k).',1,'Symétrie : C(n,k) = C(n,n−k) et p = 1 − p.'],
 ['L\'écart type de X ~ B(n ; p) est np(1 − p).',0,'C\'est la <b>variance</b>. L\'écart type est √(np(1 − p)).'],
 ['La somme P(X = 0) + … + P(X = n) vaut 1.',1,'La somme des probabilités d\'une loi vaut toujours 1.'],
 ['E(X) n\'est pas forcément une valeur prise par X.',1,'Par exemple, E(X) = 1,5 pour B(5 ; 0,3).'],
 ['Pour X ~ B(n ; p), P(X ≥ k) = 1 − P(X ≤ k).',0,'P(X ≥ k) = 1 − P(X ≤ <b>k − 1</b>).'],
 ['Si X ~ B(10 ; 0,3), alors V(aX + b) = a²V(X).',1,'Propriété de la variance : V(aX + b) = a² V(X).']];
  var e=P(L);return vf(e[0],e[1],e[2]);},
function(){ return mk('Sur la calculatrice, pour calculer P(X ≤ k) avec X ~ B(n ; p), on utilise :','binomFRép(n, p, k)',['binomFdp(n, p, k)','binomFRép(n, k, p)','nCr(n, k)'],
   'binomFdp donne P(X = k) ; binomFRép donne P(X ≤ k) (probabilité <i>cumulée</i>).',false);},
function(){ return mk('Que signifie E(X) = 2,4 pour le nombre de succès X de 6 épreuves ?','En moyenne, sur de nombreuses séries de 6 épreuves, on obtient 2,4 succès par série',
   ['On obtient toujours 2,4 succès','Il y a une probabilité 2,4 d\'avoir un succès','Le plus probable est d\'obtenir 2,4 succès'],'E(X) est une <b>moyenne</b> à long terme, pas une valeur prise par X.',false);},
function(){ var L=loiTab(),a=L.ps[3],i=R(0,3),ps=L.ps.slice(),m=ps[i];
  var d=['0,'+(i+1)+'0'];var tot=100-(ps.reduce(function(x,y){return x+y;},0)-m);
  var txt=L.xs.map(function(x,j){return 'P(X = '+x+') = '+(j==i?'a':N(ps[j]/100,2));}).join(' ; ');
  return mk('La loi de X est donnée par : '+txt+'. Quelle est la valeur de a ?',N(m/100,2),[N((100-m)/100,2),N((m+5)/100,2),N(Math.abs(m-5)/100+0.1,2),N(m/50,2)],
   'La somme des probabilités vaut 1 : a = 1 − (somme des autres) = <b>'+N(m/100,2)+'</b>.',false);},
function(){ var L=loiTab(),E=0,E2=0;L.xs.forEach(function(x,j){E+=x*L.ps[j]/100;E2+=x*x*L.ps[j]/100;});
  var ok=N(E,2);
  return mk('Loi de X : valeurs '+L.xs.map(function(x){return N(x,0);}).join(' ; ')+' de probabilités '+L.ps.map(function(p){return N(p/100,2);}).join(' ; ')+'. Que vaut E(X) ?',ok,[N(L.xs.reduce(function(a,b){return a+b;},0)/4,2),N(E+0.5,2),N(E2,2),N(E-0.3,2)],
   'E(X) = Σ x<sub>i</sub>P(X = x<sub>i</sub>) = <b>'+ok+'</b>.',false);},
function(){ var L=loiTab(),E=0,E2=0;L.xs.forEach(function(x,j){E+=x*L.ps[j]/100;E2+=x*x*L.ps[j]/100;});
  var V=E2-E*E,ok=N(V,4);
  return mk('Loi de X : valeurs '+L.xs.map(function(x){return N(x,0);}).join(' ; ')+' de probabilités '+L.ps.map(function(p){return N(p/100,2);}).join(' ; ')+'. Que vaut V(X) ?',ok,[N(E2,4),N(E*E,4),N(Math.sqrt(Math.abs(V)),4),N(V+0.25,4)],
   'V(X) = E(X²) − E(X)² = '+N(E2,4)+' − '+N(E*E,4)+' = <b>'+ok+'</b>.',false);},
function(){ var L=loiTab(),j=R(1,2),s=0;for(var i=j;i<4;i++)s+=L.ps[i];
  var ok=N(s/100,2),b=[];for(var i=j+1;i<4;i++){var t=0;for(var k=i;k<4;k++)t+=L.ps[k];b.push(N(t/100,2));}
  return mk('Loi de X : valeurs '+L.xs.map(function(x){return N(x,0);}).join(' ; ')+' de probabilités '+L.ps.map(function(p){return N(p/100,2);}).join(' ; ')+'. Que vaut P(X ≥ '+L.xs[j]+') ?',ok,b.concat([N(L.ps[j]/100,2),N(1-s/100,2)]),
   'On additionne les probabilités des valeurs ≥ '+L.xs[j]+' : <b>'+ok+'</b>.',false);},
function(){ var n=P([3,4,5]),p=P([0.2,0.3,0.4,0.5]),k=R(0,n),E=0,E2=0,t=[];for(var i=0;i<=n;i++){t.push(bp(n,p,i));E+=i*t[i];}
  var ok=N(E,2);
  return mk('On construit le tableau de la loi de X ~ B('+n+' ; '+N(p,1)+') et on calcule Σ k·P(X = k). On trouve :',ok,[N(E+0.5,2),N(n*p*(1-p),2),N(n*p*p,2),N(n/p,2)],
   'On retrouve E(X) = np = '+n+' × '+N(p,1)+' = <b>'+ok+'</b>.',false);}
];
g.QUIZ_BANQUES={ch4:{t:'Quiz : Limites des suites géométriques et des suites monotones',q:B4},ch5:{t:'Quiz : Rappels sur les probabilités et loi binomiale',q:B5}};
g.QUIZ_SH=sh;g.QUIZ_R=R;
if(typeof module!=='undefined')module.exports=g.QUIZ_BANQUES;
})(typeof window!=='undefined'?window:globalThis);
