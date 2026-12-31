{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const menu=$('.nav .menu'),drawer=$('#drawer');
const setMenu=o=>{drawer.classList.toggle('open',o);document.documentElement.classList.toggle('menue-auf',o);menu.setAttribute('aria-expanded',o);menu.setAttribute('aria-label',o?'Menü schließen':'Menü öffnen')};
const sub=$('.hat-unter'),pfeil=$('.pfeil');const setSub=o=>{sub.classList.toggle('auf',o);pfeil.setAttribute('aria-expanded',o)};
const dAuf=$('.d-auf'),dT=$('#d-t');if(dAuf)dAuf.addEventListener('click',()=>{dT.hidden=!dT.hidden;dAuf.setAttribute('aria-expanded',!dT.hidden)});
if(menu){menu.addEventListener('click',()=>setMenu(!drawer.classList.contains('open')));
 drawer.addEventListener('click',e=>{if(e.target.closest('a'))setMenu(false)});
 matchMedia('(min-width:1000px)').addEventListener('change',()=>setMenu(false))}
if(pfeil){pfeil.addEventListener('click',()=>setSub(!sub.classList.contains('auf')));
 document.addEventListener('click',e=>{if(!sub.contains(e.target))setSub(false)});
 sub.addEventListener('focusout',e=>{if(e.relatedTarget&&!sub.contains(e.relatedTarget))setSub(false)})}
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(menu&&drawer.classList.contains('open')){setMenu(false);menu.focus()}else if(sub&&sub.classList.contains('auf')){setSub(false);pfeil.focus()}});
const bar=$('#mbar'),heroCta=$('.top .cta');let on=false;
if(bar&&heroCta&&'IntersectionObserver' in window){const barIO=new IntersectionObserver(es=>{const v=!es[0].isIntersecting&&es[0].boundingClientRect.top<0;if(v!==on){on=v;bar.classList.toggle('on',v)}});barIO.observe(heroCta)}
const form=$('#rueckruf');
if(form)form.addEventListener('submit',e=>{e.preventDefault();const msg=$('#rr-ok-msg');const ok=$('#rr-name').value.trim()&&$('#rr-tel').value.trim()&&$('#rr-ok').checked;msg.style.display='block';msg.textContent=ok?'Vorschau: Hier geht die Anfrage nach dem Go-live an die Praxis. Noch wird nichts gesendet.':'Bitte Name, Telefonnummer und Einverständnis ausfüllen.'});
}
/* Körper-Grafik */
(function(){
var bm=document.querySelector('[data-bodymap]');
if(bm){
 var bmL=bm.querySelector('.bm-list'),blis=[].slice.call(bmL.children),bdots=[].slice.call(bm.querySelectorAll('.bm-dot')),mob=matchMedia('(max-width: 899px)'),bcur=null,N=blis.length,OFF=6;
 var bmT=document.createElement('div');bmT.className='bm-tabs';bmT.setAttribute('aria-label','Befund-Schritte');
 blis.forEach(function(l){var b=document.createElement('button');b.type='button';b.textContent=l.dataset.n;b.setAttribute('aria-label','Schritt '+l.dataset.n);b.addEventListener('click',function(){act(l.dataset.n)});bmT.appendChild(b)});
 bm.insertBefore(bmT,bmL);
 function layout(){blis.forEach(function(l){l.style.minHeight=''});if(!mob.matches){bmL.style.height='';return}var h=0;blis.forEach(function(l){h=Math.max(h,l.offsetHeight)});blis.forEach(function(l){l.style.minHeight=h+'px'});bmL.style.height=(h+2*OFF+4)+'px'}
 function act(n){bcur=n;var ai=-1;blis.forEach(function(l,i){if(l.dataset.n===n)ai=i});
  blis.forEach(function(l,i){var on=i===ai;l.classList.toggle('on',on);
   if(mob.matches&&ai>-1){var k=(i-ai+N)%N;l.style.zIndex=20-k;l.style.transform='translateY('+(k*OFF)+'px) scale('+(1-k*.015)+')';l.style.opacity=k>2?0:1;l.setAttribute('aria-hidden',on?'false':'true')}
   else{l.style.zIndex='';l.style.transform='';l.style.opacity='';l.removeAttribute('aria-hidden')}});
  [].forEach.call(bmT.children,function(b){b.setAttribute('aria-pressed',b.textContent===n?'true':'false')});
  bdots.forEach(function(g){g.classList.toggle('on',g.dataset.n===n)})}
 function setup(){act(mob.matches?(bcur||'1'):null);layout()}
 blis.forEach(function(l){l.addEventListener('mouseenter',function(){if(!mob.matches)act(l.dataset.n)});
  l.addEventListener('click',function(){if(mob.matches){act(String(bcur%N+1))}})});
 bdots.forEach(function(g){g.addEventListener('click',function(){act(g.dataset.n)})});
 bm.addEventListener('mouseleave',function(){if(!mob.matches)act(null)});
 var bx0=null;bmL.addEventListener('touchstart',function(e){bx0=e.touches[0].clientX},{passive:true});
 bmL.addEventListener('touchend',function(e){if(bx0===null||!mob.matches)return;var dx=e.changedTouches[0].clientX-bx0;bx0=null;if(Math.abs(dx)>40){var c=+bcur;act(String(dx<0?c%N+1:(c+N-2)%N+1))}},{passive:true});
 mob.addEventListener('change',setup);addEventListener('resize',layout);setup();
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(layout);
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver' in window){
  bm.classList.add('pre');
  var bo=new IntersectionObserver(function(es){if(es[0].isIntersecting){bm.classList.add('scan');bo.disconnect();
   setTimeout(function(){bm.classList.remove('pre','scan')},3400)}},{threshold:.35});bo.observe(bm);
 }
}
})();

/* Team-Galerie */
(function(){
var g=document.querySelector('[data-galerie]');if(!g)return;
var F=[].slice.call(g.querySelectorAll('.g-foto')),K=[].slice.call(g.querySelectorAll('.g-klein button')),X=[].slice.call(g.querySelectorAll('.g-text')),n=0,x0=null;
function zeig(i,fokus){n=(i+K.length)%K.length;
 [F,X].forEach(function(L){L.forEach(function(e,k){e.classList.toggle('an',k===n)})});
 K.forEach(function(k,j){k.setAttribute('aria-selected',j===n);k.tabIndex=j===n?0:-1});if(fokus)K[n].focus()}
function hoehe(){X.forEach(function(x){x.style.minHeight='';x.style.display='block'});var h=Math.max.apply(null,X.map(function(x){return x.offsetHeight}));X.forEach(function(x){x.style.display='';x.style.minHeight=h+'px'})}
g.classList.add('js');X.forEach(function(x,i){x.setAttribute('role','tabpanel');x.setAttribute('aria-labelledby','g-k'+i)});
K.forEach(function(k,i){k.addEventListener('click',function(){zeig(i)})});
g.querySelector('.g-klein').addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();zeig(n+1,true)}if(e.key==='ArrowLeft'){e.preventDefault();zeig(n-1,true)}});
var b=g.querySelector('.g-gross');b.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
b.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(d)>40)zeig(d<0?n+1:n-1)},{passive:true});
zeig(0);hoehe();addEventListener('resize',hoehe);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(hoehe);
})();
