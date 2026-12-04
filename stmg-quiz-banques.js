/* Quiz STMG : suites géométriques. Chaque générateur tire de nouvelles valeurs et calcule la réponse par programme.
   mk() lève une erreur si les options ne sont pas distinctes : la question est alors écartée. */
(function(g){
var R=function(a,b){return a+Math.floor(Math.random()*(b-a+1));};
var P=function(t){return t[R(0,t.length-1)];};
var N=function(x,d){var s=(+x).toFixed(d===undefined?2:d);if(s.indexOf('.')>=0)s=s.replace(/0+$/,'').replace(/\.$/,'');return s.replace('.',',').replace('-','−');};
function mk(q,ok,bad,fb,fix){
  var seen={},o=[String(ok)];seen[String(ok)]=1;
  bad.forEach(function(b){b=String(b);if(!seen[b]&&o.length<4){seen[b]=1;o.push(b);}});
  if(o.length<4&&!fix)throw new Error('options');
  return {q:q,o:o,a:0,fb:fb,fix:fix};
}
var F2=function(x){return x.toFixed(2).replace('.',',');};
var PC=[2,3,4,5,6,8,10,12,15,20,25];
var B=[
/* 1 coefficient multiplicateur d'une hausse */
function(){var t=P(PC),c=1+t/100;return mk('Une grandeur augmente de '+t+' % chaque année. Par quel nombre la multiplie-t-on chaque année ?',N(c),[N(t/100),N(1-t/100),N(t)],'Hausse de '+t+' % : CM = 1 + '+t+'/100 = '+N(c)+'.');},
/* 2 baisse */
function(){var t=P(PC),c=1-t/100;return mk('Une grandeur baisse de '+t+' % chaque année. Par quel nombre la multiplie-t-on chaque année ?',N(c),[N(1+t/100),N(t/100),N(-t/100)],'Baisse de '+t+' % : CM = 1 − '+t+'/100 = '+N(c)+'.');},
/* 3 raison à partir de u0, u1 */
function(){var u0=P([40,50,80,200,250,400]),q=P([1.1,1.2,1.5,0.9,0.8,0.5,1.25]),u1=u0*q;return mk('Une suite géométrique vérifie u₀ = '+u0+' et u₁ = '+N(u1)+'. Quelle est sa raison ?',N(q),[N(u1-u0),N(u0/u1),N(q+1)],'q = u₁ / u₀ = '+N(u1)+' / '+u0+' = '+N(q)+'.');},
/* 4 reconnaître */
function(){var q=P([2,3,4]),r=P([2,3,5]),u0=P([1,2,5]);
 var geo='u₀ = '+u0+' et uₙ₊₁ = '+q+' × uₙ',ar='u₀ = '+u0+' et uₙ₊₁ = uₙ + '+r,aff='u₀ = '+u0+' et uₙ₊₁ = '+q+' × uₙ + '+r,sq='uₙ = n²';
 return mk('Laquelle de ces suites est géométrique ?',geo,[ar,aff,sq],'On multiplie toujours par le même nombre ('+q+') : c\'est géométrique. « + '+r+' » = arithmétique ; « × '+q+' puis + '+r+' » n\'est ni l\'un ni l\'autre.');},
/* 5 un en fonction de n */
function(){var u0=P([3,5,50,200,1000]),q=P([2,3,1.5,0.8,1.05]);
 return mk('(uₙ) est géométrique de premier terme u₀ = '+u0+' et de raison q = '+N(q)+'. Pour tout n, uₙ = ...',u0+' × '+N(q)+'ⁿ',[u0+' + '+N(q)+' × n',N(q)+' × '+u0+'ⁿ',u0+' × '+N(q)+'ⁿ⁺¹'],'uₙ = u₀ × qⁿ.');},
/* 6 calcul de un entier */
function(){var u0=P([2,3,5,10]),q=P([2,3]),n=R(3,6),v=u0*Math.pow(q,n);
 return mk('(uₙ) est géométrique, u₀ = '+u0+' et q = '+q+'. Combien vaut u'+sub(n)+' ?',v,[u0*q*n,u0+q*n,Math.pow(u0*q,n)],'u'+sub(n)+' = '+u0+' × '+q+'^'+n+' = '+u0+' × '+Math.pow(q,n)+' = '+v+'.');},
/* 7 sens de variation */
function(){var u0=P([5,20,100,-10,-50]),q=P([0.5,0.9,1.1,2,3]),pos=u0>0,up=(q>1)===pos;
 return mk('(uₙ) est géométrique avec u₀ = '+String(u0).replace('-','−')+' et q = '+N(q)+'. Elle est ...',up?'croissante':'décroissante',[up?'décroissante':'croissante','constante','ni croissante ni décroissante'],(q>1?'q > 1':'0 < q < 1')+' et u₀ '+(pos?'> 0':'< 0')+' : la suite est '+(up?'croissante':'décroissante')+'.');},
/* 8 évolutions successives */
function(){var a=P([10,20,25,50]),b=P([10,20,30]),c=(1+a/100)*(1+b/100),t=(c-1)*100;
 return mk('Un prix augmente de '+a+' % puis de '+b+' %. Quel est le taux d\'évolution global ?','+ '+N(t)+' %',['+ '+(a+b)+' %','+ '+N(a*b/100)+' %','+ '+N(t+1)+' %'],'CM global = '+N(1+a/100)+' × '+N(1+b/100)+' = '+N(c,4)+', soit + '+N(t)+' %. On ne peut pas additionner les taux.');},
/* 9 hausse puis baisse */
function(){var t=P([10,20,25,50]),c=(1+t/100)*(1-t/100),r=(c-1)*100;
 return mk('Un prix augmente de '+t+' % puis baisse de '+t+' %. Au final, il a ...','baissé de '+N(-r)+' %',['augmenté de '+N(r)+' %','baissé de '+t+' %','retrouvé sa valeur de départ'],'CM = '+N(1+t/100)+' × '+N(1-t/100)+' = '+N(c,4)+' < 1 : baisse de '+N(-r)+' %.');},
/* 10 taux moyen */
/* 11 somme */
function(){var u0=P([1,2,3,5]),q=P([2,3]),N_=R(4,7),s=u0*(Math.pow(q,N_)-1)/(q-1);
 return mk('Calculer '+u0+' + '+u0*q+' + '+u0*q*q+' + ... ('+N_+' termes, suite géométrique de raison '+q+').',s,[u0*N_*q,u0*(Math.pow(q,N_+1)-1)/(q-1),u0*Math.pow(q,N_)],'S = '+u0+' × (1 − '+q+'^'+N_+') / (1 − '+q+') = '+s+'.');},
/* 12 nombre de termes */
function(){var p=R(0,3),n=p+R(5,9);
 return mk('Combien de termes y a-t-il dans la somme u'+sub(p)+' + u'+sub(p+1)+' + ... + u'+sub(n)+' ?',n-p+1,[n-p,n+p+1,n],'De u'+sub(p)+' à u'+sub(n)+' : '+n+' − '+p+' + 1 = '+(n-p+1)+' termes.');},
/* 13 seuil à partir d'un tableau */
function(){var u0=P([1000,2000,5000]),t=P([3,5,10]),q=1+t/100,S=Math.round(u0*Math.pow(q,R(4,7))*0.98),n=0;while(u0*Math.pow(q,n)<=S)n++;
 for(var i=Math.max(0,n-2);i<=n+1;i++)if(Math.abs(u0*Math.pow(q,i)-S)<2)throw new Error('ambigu');
 var L=[];for(var i=Math.max(0,n-2);i<=n+1;i++)L.push('u'+sub(i)+' ≈ '+N(u0*Math.pow(q,i),0));
 throw new Error('retiré');return mk('Une suite croissante vérifie : '+L.join(' ; ')+'. Quel est le plus petit n tel que uₙ > '+S+' ?',n,[n-1,n+1,n-2],'On cherche le premier rang qui dépasse '+S+' : n = '+n+'.');},
/* 14 tableur */
function(){var t=P([2,4,5,8]),c=1+t/100;
 return mk('En B2 on a u₀. Pour une hausse de '+t+' % par terme, que écrit-on en B3 (à recopier vers le bas) ?','=B2*'+N(c),['=B2*'+t,'=B2+'+t,'=B2*'+N(t/100)],'Hausse de '+t+' % : on multiplie par '+N(c)+'.');},
/* 15 un+1 en fonction de un */
function(){var t=P([2,3,5,8,12]),c=1+t/100;
 return mk('Un loyer augmente de '+t+' % par an. En notant uₙ le loyer après n années : uₙ₊₁ = ...',N(c)+' × uₙ',['uₙ + '+t,N(t/100)+' × uₙ','uₙ + '+N(c)],'uₙ₊₁ = '+N(c)+' × uₙ.');},
/* 16 suite démarrant à u1 */
function(){var u1=P([2,3,5,10]),q=P([2,3]),n=R(4,6),v=u1*Math.pow(q,n-1);
 return mk('(uₙ) est géométrique de premier terme u₁ = '+u1+' et de raison '+q+'. Combien vaut u'+sub(n)+' ?',v,[u1*Math.pow(q,n),u1*Math.pow(q,n+1),u1*q*n],'uₙ = u₁ × qⁿ⁻¹ donc u'+sub(n)+' = '+u1+' × '+q+'^'+(n-1)+' = '+v+'.');},
/* 17 placement */
function(){var C0=P([1000,2000,5000]),t=P([2,3,5]),n=P([2,3]),v=C0*Math.pow(1+t/100,n);
 return mk('On place '+C0+' € à '+t+' % par an (intérêts composés). Quel capital après '+n+' ans (arrondi au centime) ?',F2(v)+' €',[F2(C0*(1+n*t/100))+' €',F2(C0*Math.pow(1+t/100,n+1))+' €',F2(C0+t*n)+' €'],'C = '+C0+' × '+N(1+t/100)+'^'+n+' ≈ '+N(v,2)+' €. Les intérêts composés rapportent plus que les intérêts simples.');},
/* 18 dépréciation */
function(){var V0=P([10000,20000,40000]),t=P([10,20,25]),n=P([2,3]),v=V0*Math.pow(1-t/100,n);
 return mk('Un matériel de '+V0+' € perd '+t+' % de sa valeur par an. Sa valeur après '+n+' ans ?',F2(v)+' €',[F2(V0*(1-n*t/100))+' €',F2(V0*Math.pow(1+t/100,n))+' €',F2(V0*(1-t/100))+' €'],'V = '+V0+' × '+N(1-t/100)+'^'+n+' ≈ '+N(v,2)+' €.');},
/* 19 vrai / faux hausses successives */
function(){var t=P([10,20,30]);return mk('Deux hausses successives de '+t+' % équivalent à une hausse de '+2*t+' %.','Faux',['Vrai'],'1 + '+t+' % donne CM = '+N(1+t/100)+', et CM² = '+N(Math.pow(1+t/100,2),4)+' ≠ '+N(1+2*t/100)+' (hausse de '+2*t+' %).',true);},
/* 20 graphe */
function(){return mk('Les points (n ; uₙ) d\'une suite géométrique de raison différente de 1 sont ...','sur une courbe, pas alignés',['toujours alignés','toujours sur l\'axe des abscisses','toujours équidistants'],'Aligné = suite arithmétique ; géométrique = courbe qui monte de plus en plus vite (q>1) ou tend vers 0 (0<q<1).');}
];
function sub(n){return String(n).replace(/\d/g,function(d){return '₀₁₂₃₄₅₆₇₈₉'[d];});}

/* ===== Banque élargie, par méthode du cours ===== */
var X=[];
function add(label,f){X.push([label,f]);}
var SUPN=function(n){return String(n).replace(/\d/g,function(d){return '⁰¹²³⁴⁵⁶⁷⁸⁹'[d];});};
/* --- Définition et raison (méthode 1) --- */
add('Raison',function(){var u0=P([5,8,12,20]),q=P([2,3,4]);return mk('Les premiers termes d\'une suite sont '+u0+' ; '+u0*q+' ; '+u0*q*q+' ; '+u0*q*q*q+'. Si elle est géométrique, sa raison est ...',q,[u0*q-u0,q+1,q*q],'q = '+u0*q+' / '+u0+' = '+q+'.');});
add('Raison',function(){var u0=P([40,80,200]),q=P([0.5,0.25,0.75,0.9]);return mk('u₀ = '+u0+' et u₁ = '+N(u0*q)+' dans une suite géométrique. La raison est ...',N(q),[N(u0*q-u0),N(u0/(u0*q)),N(1-q)],'q = u₁ / u₀ = '+N(u0*q)+' / '+u0+' = '+N(q)+'.');});
add('Raison',function(){var t=P([4,8,15,35]),q=1+t/100;return mk('Une suite géométrique a pour raison '+N(q)+'. Elle correspond à une évolution de ...','+ '+t+' %',['+ '+N(q)+' %','− '+t+' %','+ '+N(q*100)+' %'],'q = 1 + t/100 donc t = '+t+' % : c\'est une hausse.');});
add('Raison',function(){var t=P([5,15,35,40]),q=1-t/100;return mk('Une suite géométrique a pour raison '+N(q)+'. Elle correspond à une évolution de ...','− '+t+' %',['+ '+t+' %','− '+N(q)+' %','− '+N(q*100)+' %'],'q = 1 − t/100 donc t = '+t+' % : c\'est une baisse.');});
add('Raison',function(){var a=P([8,16,24,40]),q=P([1.5,2.5]),b=a*q;return mk('Dans une suite géométrique, u₃ = '+N(a)+' et u₄ = '+N(b)+'. La raison est ...',N(q),[N(b-a),N(a/b),N(q+1)],'q = u₄ / u₃ = '+N(b)+' / '+N(a)+' = '+N(q)+'.');});
add('Raison',function(){return mk('Si uₙ₊₁ − uₙ est toujours égal au même nombre, la suite est ...','arithmétique',['géométrique','ni l\'une ni l\'autre','constante'],'Une différence constante caractérise une suite arithmétique ; un quotient constant, une suite géométrique.');});
add('Raison',function(){var q=P([2,3]),a=P([1,2,5]);var g=[a,a*q,a*q*q,a*q*q*q].join(' ; '),r1=[a,a+3,a+6,a+9].join(' ; '),r2=[a,a*2,a*4,a*4+2].join(' ; '),r3=[a,a+1,a+3,a+6].join(' ; ');return mk('Laquelle de ces listes de termes est géométrique ?',g,[r1,r2,r3],'On multiplie toujours par '+q+'. La liste '+r1+' ajoute 3 à chaque fois (arithmétique).');});
add('Raison',function(){var A=P([5,7,100,250]),q=P([2,3,1.5,0.8]);return mk('Pour la suite définie par uₙ = '+A+' × '+N(q)+'ⁿ, la raison est ...',N(q),[A,A*q,A+q],'uₙ = u₀ × qⁿ : q = '+N(q)+' et u₀ = '+A+'.');});
add('Raison',function(){var A=P([4,6,9,12]),q=P([2,3,5]);return mk('Pour la suite définie par uₙ = '+A+' × '+q+'ⁿ, le premier terme u₀ est ...',A,[q,A*q,A+q],'u₀ = '+A+' × '+q+'⁰ = '+A+'.');});
add('Définition',function(){return mk('Dans uₙ = u₀ × qⁿ, que représente q ?','la raison (le facteur multiplicatif)',['le rang du terme','le premier terme','le nombre de termes'],'q est le nombre par lequel on multiplie pour passer d\'un terme au suivant.');});
add('Définition',function(){return mk('Dans uₙ = u₀ × qⁿ, que représente n ?','le rang du terme',['la raison','le premier terme','la somme des termes'],'n est le rang (le numéro) du terme.');});
/* --- Méthode 2 : exprimer uₙ₊₁ en fonction de uₙ --- */
add('uₙ₊₁ en fonction de uₙ',function(){var t=P([3,5,8,12,15]),c=1-t/100;return mk('Une population baisse de '+t+' % par an. En notant pₙ la population après n années : pₙ₊₁ = ...',N(c)+' × pₙ',['pₙ − '+t,N(t/100)+' × pₙ','pₙ − '+N(c)],'Baisse de '+t+' % : CM = '+N(c)+'.');});
add('uₙ₊₁ en fonction de uₙ',function(){var k=P([2,3,4,5]);var w={2:'le double',3:'le triple',4:'le quadruple',5:'le quintuple'}[k];return mk('Chaque terme est '+w+' du précédent. Alors uₙ₊₁ = ...',k+' × uₙ',['uₙ + '+k,'uₙ + '+k+'ⁿ',k+' × n'],'On multiplie par '+k+'.');});
add('uₙ₊₁ en fonction de uₙ',function(){return mk('Chaque terme est la moitié du précédent. Alors uₙ₊₁ = ...','0,5 × uₙ',['uₙ − 0,5','0,5 + uₙ','2 × uₙ'],'Moitié : on multiplie par 0,5, donc q = 0,5.');});
add('uₙ₊₁ en fonction de uₙ',function(){var t=P([2,4,6,10]),c=1+t/100;return mk('Le chiffre d\'affaires augmente de '+t+' % par an. En notant uₙ le chiffre d\'affaires après n années, quelle égalité est correcte ?','uₙ₊₁ = '+N(c)+' × uₙ',['uₙ₊₁ = uₙ + '+t,'uₙ₊₁ = '+N(c)+' + uₙ','uₙ = '+N(c)+' × uₙ₊₁'],'Hausse de '+t+' % : uₙ₊₁ = '+N(c)+' × uₙ.');});
/* --- Méthode 3 : exprimer uₙ en fonction de n --- */
add('uₙ en fonction de n',function(){var u0=P([100,500,2000]),t=P([5,10,20]),c=1-t/100;return mk('(uₙ) géométrique, u₀ = '+u0+', baisse de '+t+' % par période. Pour tout n, uₙ = ...',u0+' × '+N(c)+'ⁿ',[u0+' × '+N(1+t/100)+'ⁿ',u0+' − '+t+' × n',N(c)+' × '+u0+'ⁿ'],'q = '+N(c)+', donc uₙ = '+u0+' × '+N(c)+'ⁿ.');});
add('uₙ en fonction de n',function(){var u1=P([3,10,50]),q=P([2,3,1.5]);return mk('(uₙ) géométrique de premier terme u₁ = '+u1+' et de raison '+N(q)+'. Pour tout n ≥ 1, uₙ = ...',u1+' × '+N(q)+'ⁿ⁻¹',[u1+' × '+N(q)+'ⁿ',u1+' × '+N(q)+'ⁿ⁺¹',u1+' + '+N(q)+' × (n − 1)'],'Quand la suite commence à u₁ : uₙ = u₁ × qⁿ⁻¹.');});
add('uₙ en fonction de n',function(){var u2=P([6,12,20]),q=P([2,3]);return mk('(uₙ) géométrique de raison '+q+' avec u₂ = '+u2+'. Pour tout n, uₙ = ...',u2+' × '+q+'ⁿ⁻²',[u2+' × '+q+'ⁿ',u2+' × '+q+'ⁿ⁺²',u2+' × '+q+'²'],'uₙ = u_p × qⁿ⁻ᵖ avec p = 2.');});
add('uₙ en fonction de n',function(){var A=P([3,5,7]),q=P([2,3]);return mk('(uₙ) est définie par uₙ = '+A+' × '+q+'ⁿ. Que vaut u₀ ?',A,[q,A*q,A+q],'u₀ = '+A+' × '+q+'⁰ = '+A+' (car q⁰ = 1).');});
add('uₙ en fonction de n',function(){var t=P([2,5,10]),C=P([1000,2000,5000]);return mk('Un capital de '+C+' € est placé à '+t+' % par an. Le capital Cₙ après n années est donné par ...','Cₙ = '+C+' × '+N(1+t/100)+'ⁿ',['Cₙ = '+C+' + '+t+' × n','Cₙ = '+C+' × '+t+'ⁿ','Cₙ = '+N(1+t/100)+' × '+C+'ⁿ'],'Suite géométrique de premier terme '+C+' et de raison '+N(1+t/100)+'.');});
/* --- Méthode 4 : calculer uₙ --- */
add('Calculer uₙ',function(){var n=P([2,3,4]),k=P([1,2,3]),u0=k*Math.pow(2,n),v=u0*Math.pow(1.5,n);return mk('u₀ = '+u0+' et q = 1,5. Que vaut u'+sub(n)+' ?',N(v),[N(u0*1.5*n),N(u0+1.5*n),N(u0*Math.pow(1.5,n+1))],'u'+sub(n)+' = '+u0+' × 1,5^'+n+' = '+N(v)+'.');});
add('Calculer uₙ',function(){var n=P([2,3,4,5]),u0=P([32,64,80,160]),v=u0*Math.pow(0.5,n);return mk('u₀ = '+u0+' et q = 0,5. Que vaut u'+sub(n)+' ?',N(v),[N(u0-0.5*n),N(u0*0.5*n),N(u0*Math.pow(0.5,n+1))],'u'+sub(n)+' = '+u0+' × 0,5^'+n+' = '+N(v)+'.');});
add('Calculer uₙ',function(){var u0=P([100,200,500,1000]),t=P([10,20]),v=u0*Math.pow(1+t/100,2);return mk('Un prix de '+u0+' € augmente de '+t+' % par an. Quel est son prix après 2 ans ?',N(v)+' €',[N(u0*(1+2*t/100))+' €',N(u0*(1+t/100))+' €',N(u0*(1+t/100)*2)+' €'],u0+' × '+N(1+t/100)+'² = '+N(v)+' €.');});
add('Calculer uₙ',function(){var C=P([1200,1500,2000]),q=P([1.03,1.05]),n=P([3,4]),v=C*Math.pow(q,n);return mk('Que vaut C'+sub(n)+' = '+C+' × '+N(q)+'^'+n+' (arrondi au centime) ?',F2(v),[F2(C*(1+(q-1)*n)),F2(C*q*n),F2(C*Math.pow(q,n-1))],'À la calculatrice : '+C+' × '+N(q)+'^'+n+' ≈ '+F2(v)+'.');});
add('Calculer uₙ',function(){var n=P([3,4,5]);return mk('Que signifie écrire u'+sub(n)+' = u₀ × q'+SUPN(n)+' ?','on multiplie u₀ par q, '+n+' fois',['on multiplie u₀ par '+n+' × q','on ajoute q à u₀, '+n+' fois','on multiplie u₀ par q'+SUPN(n+1)],'q'+SUPN(n)+' = q × q × ... × q ('+n+' facteurs).');});
add('Calculer uₙ',function(){var u0=P([2,3,5]),q=P([2,3]),n=R(2,5);return mk('Combien de multiplications par q faut-il pour passer de u₀ à u'+sub(n)+' ?',n,[n+1,n-1,n*q],'Chaque rang correspond à une multiplication par q.');});
/* --- Méthode 5 : somme --- */
add('Somme',function(){var p=R(1,4),n=p+R(3,6);return mk('Combien de termes dans u'+sub(p)+' + u'+sub(p+1)+' + ... + u'+sub(n)+' ?',n-p+1,[n-p,n+1,n+p],'N = '+n+' − '+p+' + 1 = '+(n-p+1)+'.');});
add('Somme',function(){var p=R(1,4),n=p+R(3,5);return mk('Pour calculer u'+sub(p)+' + ... + u'+sub(n)+', le premier terme à utiliser dans la formule est ...','u'+sub(p),['u₀','u'+sub(n),'u'+sub(p+1)],'Le premier terme de la somme est celui du plus petit indice : u'+sub(p)+'.');});
add('Somme',function(){var u0=P([1,2,3]),q=2,p=R(1,3),N_=R(3,5),a=u0*Math.pow(q,p),s=a*(Math.pow(q,N_)-1)/(q-1);return mk('u₀ = '+u0+' et q = 2. Calculer u'+sub(p)+' + ... + u'+sub(p+N_-1)+' ('+N_+' termes).',s,[u0*(Math.pow(q,N_)-1),a*N_,a*(Math.pow(q,N_+1)-1)],'Premier terme u'+sub(p)+' = '+a+', N = '+N_+' : S = '+a+' × (1 − 2^'+N_+') / (1 − 2) = '+s+'.');});
add('Somme',function(){var a=P([1,2,5]),N_=R(3,5),s=a*(Math.pow(3,N_)-1)/2;return mk('Calculer '+a+' + '+3*a+' + '+9*a+' + ... ('+N_+' termes, raison 3).',s,[a*N_*3,a*(Math.pow(3,N_+1)-1)/2,a*Math.pow(3,N_)],'S = '+a+' × (1 − 3^'+N_+') / (1 − 3) = '+s+'.');});
add('Somme',function(){var a=P([16,32,64]),N_=4,q=0.5,s=a*(1-Math.pow(q,N_))/(1-q);return mk('Calculer '+a+' + '+a/2+' + '+a/4+' + '+a/8+' (raison 0,5, 4 termes).',N(s),[N(a*N_*q),N(a*(1-Math.pow(q,N_+1))/(1-q)),N(a*(1-Math.pow(q,N_)))],'S = '+a+' × (1 − 0,5⁴) / (1 − 0,5) = '+N(s)+'. Vérification : addition directe.');});
add('Somme',function(){return mk('Quelle formule donne la somme de N termes consécutifs d\'une suite géométrique de raison q ≠ 1 ?','(premier terme) × (1 − qᴺ) / (1 − q)',['(premier terme) × (1 − q) / (1 − qᴺ)','(premier terme) × (1 + q)ᴺ','(premier terme) × N × q'],'S = a × (1 − qᴺ) / (1 − q), où a est le premier terme de la somme.');});
add('Somme',function(){var u0=P([5,10,20]),N_=R(4,9);return mk('Pour une suite géométrique de raison 1 et de premier terme '+u0+', la somme de '+N_+' termes vaut ...',u0*N_,[u0,u0+N_,u0*N_*N_],'Tous les termes valent '+u0+' : S = '+N_+' × '+u0+'. (La formule avec 1 − q ne s\'applique pas quand q = 1.)');});
add('Somme',function(){var a=P([1000,2000,500]),t=P([10,20,50]),q=1+t/100,s=a*(1+q+q*q);return mk('Des ventes de '+a+' unités la 1ʳᵉ année augmentent de '+t+' % par an. Total des ventes sur 3 ans ?',N(s),[N(a*3*q),N(a*q*q*q),N(a*3)],a+' + '+N(a*q)+' + '+N(a*q*q)+' = '+N(s)+'.');});
add('Somme',function(){var a=P([10000,20000]),q=0.9,s=a*(1+q+q*q);return mk('Un budget de '+a+' € baisse de 10 % par an. Budget cumulé sur 3 ans ?',N(s)+' €',[N(a*3*q)+' €',N(a*q*q*q)+' €',N(a*3)+' €'],a+' + '+N(a*q)+' + '+N(a*q*q)+' = '+N(s)+' €.');});
add('Somme',function(){var n=R(5,9);return mk('Combien de termes dans u₀ + u₁ + ... + u'+sub(n)+' ?',n+1,[n,n-1,n+2],'De 0 à '+n+' : '+n+' + 1 = '+(n+1)+' termes.');});
/* --- Seuil, calculatrice, tableur --- */
add('Seuil',function(){var u0=P([20000,50000,100000]),t=P([4,5,8]),q=1-t/100,S=Math.round(u0*Math.pow(q,R(4,7))*1.02),n=0;while(u0*Math.pow(q,n)>=S)n++;
 for(var i=Math.max(0,n-2);i<=n+1;i++)if(Math.abs(u0*Math.pow(q,i)-S)<2)throw new Error('ambigu');
 var L=[];for(var i=Math.max(0,n-2);i<=n+1;i++)L.push('u'+sub(i)+' ≈ '+N(u0*Math.pow(q,i),0));
 throw new Error('retiré');return mk('Une suite décroissante vérifie : '+L.join(' ; ')+'. Quel est le plus petit n tel que uₙ < '+S+' ?',n,[n-1,n+1,n-2],'On cherche le premier rang sous '+S+' : n = '+n+'.');});
add('Seuil',function(){return mk('La suite est croissante, u₉ ≈ 2 830 et u₁₀ ≈ 3 112. À partir de quel rang dépasse-t-on 3 000 ?','n = 10',['n = 9','n = 3 000','n = 11'],'u₉ < 3 000 < u₁₀ : le plus petit rang est 10.',true);});
add('Seuil',function(){return mk('Pour trouver le premier rang n tel que uₙ dépasse un seuil, on utilise ...','le tableau de valeurs de la calculatrice ou le tableur',['la formule de la somme','le coefficient multiplicateur global','la raison seulement'],'On calcule les termes (Table ou tableur) et on encadre le seuil.');});
add('Seuil',function(){var S=P([5000,8000,10000]);return mk('Suite géométrique croissante : uₙ > '+S+' pour n ≥ 12. Peut-on dire que u₁₅ > '+S+' ?','Oui',['Non','Seulement si q > 2','On ne peut pas savoir'],'Une suite croissante reste au-dessus du seuil une fois qu\'elle l\'a dépassé.',true);});
add('Tableur',function(){var t=P([3,6,10,15]);return mk('En B2 on a u₀. Pour une baisse de '+t+' % par terme, que écrit-on en B3 ?','=B2*'+N(1-t/100),['=B2*'+N(1+t/100),'=B2-'+t,'=B2*'+t],'Baisse de '+t+' % : CM = '+N(1-t/100)+'.');});
add('Tableur',function(){var u0=P([100,200,500]),t=P([10,20]),v=u0*Math.pow(1+t/100,2);return mk('B2 = '+u0+' et B3 = B2*'+N(1+t/100)+'. Si on recopie B3 vers B4, B4 vaut ...',N(v),[N(u0*(1+t/100)),N(u0+2*t),N(u0*(1+t/100)*2)],'B3 = '+N(u0*(1+t/100))+' puis B4 = B3 × '+N(1+t/100)+' = '+N(v)+'.');});
add('Tableur',function(){return mk('Dans un tableur, la colonne A contient les rangs 0, 1, 2... Quelle formule en A3 (recopiée vers le bas) ?','=A2+1',['=A2*1','=A2*A2','=A2+A3'],'Chaque rang augmente de 1.');});
/* --- Sens de variation --- */
add('Variation',function(){var u0=P([2,10,50]),q=P([1.05,1.2,3]);return mk('Une suite géométrique a pour raison '+N(q)+' et u₀ = −'+u0+'. Elle est ...','décroissante',['croissante','constante','ni l\'un ni l\'autre'],'q > 1 mais u₀ < 0 : la suite est décroissante.');});
add('Variation',function(){var q=P([0.9,0.95,0.8,0.99]);return mk('Un prix évolue selon une suite géométrique de raison '+N(q)+' (u₀ > 0). Il ...','baisse chaque période',['augmente chaque période','reste constant','alterne hausse et baisse'],'0 < q < 1 et u₀ > 0 : la suite décroît.');});
add('Variation',function(){return mk('Une suite géométrique de raison 1 est ...','constante',['croissante','décroissante','arithmétique de raison 1'],'On multiplie par 1 : tous les termes sont égaux.');});
add('Variation',function(){var t=P([2,5,10]);return mk('Une suite géométrique modélise une hausse de '+t+' % par an (u₀ > 0). Elle est ...','croissante',['décroissante','constante','négative'],'q = '+N(1+t/100)+' > 1 et u₀ > 0.');});
/* --- Pourcentages --- */
add('Pourcentages',function(){var t=P([35,12,8,45]),up=R(0,1),c=up?1+t/100:1-t/100;return mk('Un coefficient multiplicateur de '+N(c)+' correspond à ...',(up?'une hausse':'une baisse')+' de '+t+' %',[(up?'une baisse':'une hausse')+' de '+t+' %',(up?'une hausse':'une baisse')+' de '+N(c)+' %',(up?'une hausse':'une baisse')+' de '+N(c*100)+' %'],'t = ('+N(c)+' − 1) × 100 = '+N((c-1)*100)+' %.');});
add('Pourcentages',function(){var t=P([5,10,20]),g=(Math.pow(1+t/100,2)-1)*100;return mk('Une grandeur augmente de '+t+' % par an pendant 2 ans. Évolution globale ?','+ '+N(g)+' %',['+ '+2*t+' %','+ '+N(g+1)+' %','+ '+N(t*t/100)+' %'],'CM = '+N(1+t/100)+'² = '+N(Math.pow(1+t/100,2),4)+', soit + '+N(g)+' %.');});
add('Pourcentages',function(){var t=P([10,20,30]),g=(Math.pow(1-t/100,2)-1)*100;return mk('Deux baisses successives de '+t+' % équivalent à une baisse globale de ...',N(-g)+' %',[2*t+' %',N(-g+1)+' %',N(t*t/100)+' %'],'CM = '+N(1-t/100)+'² = '+N(Math.pow(1-t/100,2),4)+', soit − '+N(-g)+' %.');});
add('Pourcentages',function(){var g=(Math.pow(1.1,3)-1)*100;return mk('Une hausse de 10 % par an pendant 3 ans correspond à une hausse globale de ...','33,1 %',['30 %','31 %','33 %'],'1,1³ = 1,331, soit + 33,1 %.',true);});
/* --- Graphique --- */
add('Graphique',function(){return mk('Les points (n ; uₙ) d\'une suite arithmétique sont ...','alignés',['sur une courbe qui monte de plus en plus vite','toujours sur l\'axe des abscisses','jamais alignés'],'Arithmétique : on ajoute toujours la même valeur, d\'où des points alignés.');});
add('Graphique',function(){var q=P([1.2,1.5,2]);return mk('Le nuage de points d\'une suite géométrique de raison '+N(q)+' avec u₀ > 0 ...','monte de plus en plus vite',['est aligné','descend vers 0','reste constant'],'q > 1 : les écarts entre termes augmentent.');});
add('Graphique',function(){var q=P([0.5,0.8,0.9]);return mk('Le nuage de points d\'une suite géométrique de raison '+N(q)+' avec u₀ > 0 ...','descend en se rapprochant de 0',['est aligné','monte de plus en plus vite','reste constant'],'0 < q < 1 : la suite décroît et se rapproche de 0.');});
add('Graphique',function(){var u0=P([10,50,100]),q=P([2,0.5]);return mk('Sur le graphique d\'une suite géométrique, le point d\'abscisse 0 a pour ordonnée ...',u0,[q,u0*q,u0+q],'Le point d\'abscisse 0 est (0 ; u₀).');});
/* --- Cas concrets --- */
add('Cas concrets',function(){var C=P([2000,4000,6000]),t=P([2,5]);return mk('On place '+C+' € à '+t+' % par an. Pour modéliser le capital, on utilise ...','une suite géométrique de raison '+N(1+t/100),['une suite arithmétique de raison '+t,'une suite géométrique de raison '+t,'une suite constante'],'Chaque année, on multiplie par 1 + t/100 = '+N(1+t/100)+'.');});
add('Cas concrets',function(){var t=P([10,15,20]);return mk('Un matériel perd '+t+' % de sa valeur par an. Son coefficient multiplicateur annuel est ...',N(1-t/100),[N(1+t/100),N(t/100),N(-t/100)],'Dépréciation de '+t+' % : CM = 1 − '+t+'/100 = '+N(1-t/100)+'.');});
add('Cas concrets',function(){var V=P([10000,20000,30000]),t=P([10,20]),v=V*Math.pow(1-t/100,3);return mk('Un véhicule de '+V+' € perd '+t+' % par an. Valeur après 3 ans (arrondie au centime) ?',F2(v)+' €',[F2(V*(1-3*t/100))+' €',F2(V*Math.pow(1+t/100,3))+' €',F2(V*Math.pow(1-t/100,2))+' €'],V+' × '+N(1-t/100)+'³ ≈ '+F2(v)+' €.');});
add('Cas concrets',function(){var P0=P([20000,50000,80000]),t=P([1,2,3]),v=P0*Math.pow(1-t/100,10);return mk('Une ville de '+P0+' habitants perd '+t+' % de sa population par an. Population après 10 ans (arrondie à l\'unité) ?',N(v,0),[N(P0*(1-10*t/100),0),N(P0*Math.pow(1-t/100,9),0),N(P0*Math.pow(1+t/100,10),0)],P0+' × '+N(1-t/100)+'^10 ≈ '+N(v,0)+'.');});
add('Cas concrets',function(){var t=P([4,6,8]);return mk('Le chiffre d\'affaires augmente de '+t+' % par an. Au bout de 5 ans, il a augmenté de ...',N((Math.pow(1+t/100,5)-1)*100)+' %',[5*t+' %',N((Math.pow(1+t/100,5)-1)*100+2)+' %',N(t/5)+' %'],'CM = '+N(1+t/100)+'⁵ ≈ '+N(Math.pow(1+t/100,5),4)+'.');});

/* ===== Questions calquées sur le cours ===== */
add('Erreurs fréquentes',function(){var u0=P([2,3,4,5]),q=P([2,3]),p=2,n=R(5,6),Nn=n-p+1,a=u0*q*q,s=a*(Math.pow(q,Nn)-1)/(q-1),mauvais=u0*(Math.pow(q,Nn)-1)/(q-1);
 return mk('u₀ = '+u0+' et q = '+q+'. Calculer u₂ + ... + u'+sub(n)+' (attention au premier terme et au nombre de termes).',s,[mauvais,a*(Math.pow(q,Nn-1)-1)/(q-1),a*(Math.pow(q,Nn+1)-1)/(q-1)],'Premier terme de la somme : u₂ = '+u0+' × '+q+'² = '+a+' (et non u₀). N = '+n+' − 2 + 1 = '+Nn+'. S = '+a+' × (1 − '+q+'^'+Nn+') / (1 − '+q+') = '+s+'.');});
add('Erreurs fréquentes',function(){return mk('Dans la formule de la somme, le numérateur est ...','1 − qᴺ',['(1 − q)ᴺ','1 − q × N','1 + qᴺ'],'Attention aux parenthèses : 1 − qᴺ n\'est pas (1 − q)ᴺ.',true);});
add('Erreurs fréquentes',function(){var p=R(1,4),n=p+R(3,6);return mk('Pour la somme u'+sub(p)+' + ... + u'+sub(n)+', la formule prend N = ...',n-p+1,[n,n-p,n+1],'Erreur fréquente : prendre N = n. Il faut N = (dernier indice) − (premier indice) + 1 = '+n+' − '+p+' + 1 = '+(n-p+1)+'.');});
add('Erreurs fréquentes',function(){var q=P([2,3,4]);return mk('Quand q = '+q+' > 1, dans (1 − qᴺ) / (1 − q), le numérateur et le dénominateur sont ...','tous les deux négatifs : le quotient est positif',['tous les deux positifs','de signes contraires : le quotient est négatif','nuls'],'1 − qᴺ < 0 et 1 − q < 0 : le quotient est positif.');});
add('Erreurs fréquentes',function(){return mk('Dans un calcul de somme, quand faut-il arrondir ?','seulement à la fin du calcul',['à chaque étape','avant d\'appliquer la formule','on n\'arrondit jamais'],'On garde les valeurs exactes jusqu\'au résultat final pour ne pas cumuler les erreurs d\'arrondi.');});
add('Somme',function(){var a=P([1000,1200,1500]),t=P([10,20]),q=1+t/100,s=a*(Math.pow(q,5)-1)/(q-1);return mk('Une entreprise vend '+a+' unités la 1ʳᵉ année, puis '+t+' % de plus chaque année. Total des ventes sur 5 ans (arrondi à l\'unité) ?',N(Math.round(s),0),[N(Math.round(a*5*q),0),N(Math.round(a*Math.pow(q,5)),0),N(Math.round(a*(Math.pow(q,4)-1)/(q-1)),0)],'Premier terme '+a+', q = '+N(q)+', N = 5 : S = '+a+' × (1 − '+N(q)+'⁵) / (1 − '+N(q)+') ≈ '+N(Math.round(s),0)+'.');});
add('Somme',function(){return mk('Dans la méthode « Calculer une somme de termes », quelle est l\'étape 1 ?','repérer le premier terme de la somme',['compter les termes','appliquer la formule','conclure par une phrase'],'Étape 1 : le premier terme de la somme (pas toujours u₀) ; 2 : la raison ; 3 : le nombre de termes ; 4 : la formule ; 5 : la conclusion.');});
add('Somme',function(){return mk('Dans la méthode « Calculer une somme de termes », l\'étape 3 consiste à ...','compter le nombre de termes N',['trouver la raison q','repérer le premier terme','conclure avec l\'unité'],'N = (dernier indice) − (premier indice) + 1.');});
add('uₙ en fonction de n',function(){var u3=P([6,10,24]),q=P([2,3]),n=R(5,7),v=u3*Math.pow(q,n-3);return mk('(uₙ) est géométrique de raison '+q+' et u₃ = '+u3+'. Calculer u'+sub(n)+' avec uₙ = uₚ × qⁿ⁻ᵖ.',v,[u3*Math.pow(q,n),u3*Math.pow(q,n-1),u3*Math.pow(q,n+3)],'p = 3 : u'+sub(n)+' = '+u3+' × '+q+'^'+(n-3)+' = '+v+'.');});
add('Pourcentages',function(){var t=P([3,4,5,6]),g=(Math.pow(1+t/100,3)-1)*100;return mk('Une grandeur augmente de '+t+' % par an pendant 3 ans. Quel est le taux d\'évolution global (au centième) ?','+ '+N(g,2)+' %',['+ '+3*t+' %','+ '+N(g+1,2)+' %','+ '+N(Math.pow(1+t/100,3),4)+' %'],'CM global = '+N(1+t/100)+'³ ≈ '+N(Math.pow(1+t/100,3),4)+', soit + '+N(g,2)+' % (et non + '+3*t+' %).');});
add('Pourcentages',function(){var t=P([2,3,5]),n=P([5,10]),g=(Math.pow(1-t/100,n)-1)*100;return mk('Une population baisse de '+t+' % par an pendant '+n+' ans. Taux d\'évolution global (au centième) ?',N(g,2)+' %',['−'+N(n*t)+' %',N(-g,2)+' %','−'+N(Math.pow(1-t/100,n)*100,2)+' %'],'CM global = '+N(1-t/100)+'^'+n+' ≈ '+N(Math.pow(1-t/100,n),4)+', soit '+N(g,2)+' %.');});
add('Pourcentages',function(){return mk('Pour des évolutions successives, on ...','multiplie les coefficients multiplicateurs',['additionne les taux','additionne les coefficients multiplicateurs','multiplie les taux'],'Les coefficients multiplicateurs se multiplient ; on n\'additionne pas les taux.');});
add('Pourcentages',function(){var t=P([10,20,25]),c=(1+t/100)*(1-t/100);return mk('Hausse de '+t+' % puis baisse de '+t+' % : quel est le coefficient multiplicateur global ?',N(c,4),['1',N(1+t/100,2),N(1-t/100,2)],N(1+t/100)+' × '+N(1-t/100)+' = '+N(c,4)+' : on ne retrouve pas la valeur de départ.');});
add('Graphique',function(){return mk('Une suite géométrique avec q > 1 et u₀ > 0 présente une croissance ...','« exponentielle »',['linéaire','constante','qui se rapproche de 0'],'Les points montent de plus en plus vite : croissance exponentielle.');});
add('Graphique',function(){return mk('Une suite géométrique avec 0 < q < 1 et u₀ > 0 : ses termes ...','se rapprochent de 0 sans jamais l\'atteindre',['deviennent négatifs','augmentent de plus en plus vite','sont alignés'],'Décroissance qui se rapproche de 0 ; les termes restent positifs.');});
add('Seuil',function(){var S=P([3000,5000,8000]);return mk('Première étape pour trouver un seuil avec la calculatrice : ...','entrer uₙ = u₀ × qⁿ dans le tableau de valeurs (Table)',['appliquer la formule de la somme','calculer le taux global','résoudre uₙ = '+S+' par le calcul exact'],'On construit le tableau de valeurs puis on encadre le seuil.');});
add('Seuil',function(){return mk('Pour conclure sur un seuil avec une suite croissante, on ...','encadre le seuil entre deux termes consécutifs',['donne la raison','calcule la somme des termes','arrondit u₀'],'Ex. : C₉ ≈ 2 987,73 < 3 000 et C₁₀ ≈ 3 047,49 > 3 000, donc n = 10.');});
add('Définition',function(){return mk('Laquelle de ces formules est à connaître par cœur ?','uₙ = uₚ × qⁿ⁻ᵖ',['uₙ = uₚ + qⁿ⁻ᵖ','uₙ = uₚ × qⁿ⁺ᵖ','uₙ = u₀ × n × q'],'uₙ = uₚ × qⁿ⁻ᵖ (avec p = 0 : uₙ = u₀ × qⁿ).');});

/* assemblage : étiquette de méthode devant l'énoncé */
var OLD=[['Raison',0,2],['Définition',3,3],['uₙ en fonction de n',4,4],['Calculer uₙ',5,5],['Variation',6,6],['Pourcentages',7,8],['Somme',9,10],['Seuil',11,11],['Tableur',12,12],['uₙ₊₁ en fonction de uₙ',13,13],['uₙ en fonction de n',14,14],['Cas concrets',15,16],['Pourcentages',17,17],['Graphique',18,18]];
var ALL=[];
OLD.forEach(function(o){for(var i=o[1];i<=o[2];i++)ALL.push([o[0],B[i]]);});
X.forEach(function(x){ALL.push(x);});
var BANQUE=ALL.map(function(a){return function(){var x=a[1]();x.q='['+a[0]+'] '+x.q;return x;};});
g.QUIZ_BANQUES={stmg:{t:'Quiz STMG : Suites géométriques',q:BANQUE}};
if(typeof module!=='undefined')module.exports=g.QUIZ_BANQUES;
})(typeof window!=='undefined'?window:globalThis);
