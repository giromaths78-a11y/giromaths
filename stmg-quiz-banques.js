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
function(){var t=P([5,10,20,30]),g=(Math.pow(1+t/100,2)-1)*100;
 return mk('Une grandeur augmente de '+N(g)+' % en 2 ans, avec le même taux chaque année. Quel est ce taux annuel ?',t+' %',[N(g/2)+' %',N(g/2+1)+' %',N(g*2)+' %'],'x² = '+N(1+g/100,4)+' donc x = '+N(1+t/100)+', soit '+t+' % par an.');},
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
 return mk('Une suite croissante vérifie : '+L.join(' ; ')+'. Quel est le plus petit n tel que uₙ > '+S+' ?',n,[n-1,n+1,n-2],'On cherche le premier rang qui dépasse '+S+' : n = '+n+'.');},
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
g.QUIZ_BANQUES={stmg:{t:'Quiz STMG : Suites géométriques',q:B}};
if(typeof module!=='undefined')module.exports=g.QUIZ_BANQUES;
})(typeof window!=='undefined'?window:globalThis);
