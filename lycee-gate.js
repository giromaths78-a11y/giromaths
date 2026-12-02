/* Barrière de mot de passe (côté navigateur) pour la page Terminale Spé et ses quiz.
   Ce n'est pas une vraie sécurité : les PDF restent atteignables par leur adresse directe. */
(function(){
var H='e1608f75c5d7813f3d4031cb30bfb786507d98137538ff8e128a6ff74e84e643',K='giro-tg';
var K256=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function sha(s){var b=unescape(encodeURIComponent(s)),l=b.length,w=[],i,j;
 function R(n,x){return (x>>>n)|(x<<(32-n));}
 for(i=0;i<l;i++)w[i>>2]|=b.charCodeAt(i)<<(24-8*(i%4));
 w[l>>2]|=0x80<<(24-8*(l%4));
 var n=(((l+8)>>6)+1)*16;for(i=0;i<n;i++)if(w[i]===undefined)w[i]=0;
 w[n-1]=l*8;
 var h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
 for(j=0;j<n;j+=16){var W=w.slice(j,j+16),a=h.slice();
  for(i=16;i<64;i++){var s0=R(7,W[i-15])^R(18,W[i-15])^(W[i-15]>>>3),s1=R(17,W[i-2])^R(19,W[i-2])^(W[i-2]>>>10);W[i]=(W[i-16]+s0+W[i-7]+s1)|0;}
  for(i=0;i<64;i++){var S1=R(6,a[4])^R(11,a[4])^R(25,a[4]),ch=(a[4]&a[5])^(~a[4]&a[6]),t1=(a[7]+S1+ch+K256[i]+W[i])|0,S0=R(2,a[0])^R(13,a[0])^R(22,a[0]),mj=(a[0]&a[1])^(a[0]&a[2])^(a[1]&a[2]),t2=(S0+mj)|0;
   a=[(t1+t2)|0,a[0],a[1],a[2],(a[3]+t1)|0,a[4],a[5],a[6]];}
  for(i=0;i<8;i++)h[i]=(h[i]+a[i])|0;}
 return h.map(function(x){return ('00000000'+(x>>>0).toString(16)).slice(-8);}).join('');}
function ok(){try{return localStorage.getItem(K)===H;}catch(e){return false;}}
if(ok())return;
document.documentElement.className+=' tg-lock';
var st=document.createElement('style');st.textContent='.tg-lock main{display:none}.tg-gate{max-width:420px;margin:48px auto;padding:24px 20px;border:3px solid #4F46E5;border-radius:16px;background:#eef2ff;text-align:center}.tg-gate h2{margin:0 0 8px;color:#4F46E5}.tg-gate input{font-size:1.1rem;padding:10px 12px;border:2px solid #94a3b8;border-radius:10px;width:80%;max-width:260px}.tg-gate button{font:700 1rem sans-serif;padding:10px 20px;margin-top:12px;border:0;border-radius:10px;background:#4F46E5;color:#fff;cursor:pointer}.tg-err{color:#dc2626;min-height:1.2em;margin-top:8px}';
document.head.appendChild(st);
document.addEventListener('DOMContentLoaded',function(){
 var g=document.createElement('div');g.className='tg-gate';
 g.innerHTML='<h2>🔒 Page privée</h2><p>Entre le mot de passe pour accéder à Terminale Spé.</p><form><input type="password" id="tgp" autocomplete="current-password" aria-label="Mot de passe"><br><button type="submit">Entrer</button></form><div class="tg-err" id="tge"></div>';
 var m=document.querySelector('main');m.parentNode.insertBefore(g,m);
 g.querySelector('form').addEventListener('submit',function(e){e.preventDefault();
  var v=sha(document.getElementById('tgp').value.trim().toLowerCase());
  if(v===H){try{localStorage.setItem(K,H);}catch(x){} document.documentElement.className=document.documentElement.className.replace(' tg-lock','');g.remove();}
  else document.getElementById('tge').textContent='Mot de passe incorrect.';});
});
})();
