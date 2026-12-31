{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const menu=$('.nav .menu'),drawer=$('#drawer');
if(menu)menu.addEventListener('click',()=>{const o=drawer.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
const bar=$('#mbar'),heroCta=$('.top .cta');let on=false;
if(bar&&heroCta&&'IntersectionObserver' in window){const barIO=new IntersectionObserver(es=>{const v=!es[0].isIntersecting&&es[0].boundingClientRect.top<0;if(v!==on){on=v;bar.classList.toggle('on',v)}});barIO.observe(heroCta)}
const form=$('#rueckruf');
if(form)form.addEventListener('submit',e=>{e.preventDefault();const msg=$('#rr-ok-msg');const ok=$('#rr-name').value.trim()&&$('#rr-tel').value.trim()&&$('#rr-ok').checked;msg.style.display='block';msg.textContent=ok?'Vorschau: Hier geht die Anfrage nach dem Go-live an die Praxis. Noch wird nichts gesendet.':'Bitte Name, Telefonnummer und Einverständnis ausfüllen.'});
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!RM&&'IntersectionObserver' in window){
 const els=$$('section .eb,section h2,section .lead,.chain li,.row,.split,.steps li,.faq,.quotes figure,.score,.mini,.end .big,.contact,.box,.team .person,.boss').filter(e=>e.getBoundingClientRect().top>innerHeight);
 els.forEach(e=>e.classList.add('rv'));
 const revealIO=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('shown');revealIO.unobserve(x.target)}}),{threshold:.12});
 els.forEach(e=>revealIO.observe(e));
 const pulseIO=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){const b=x.target;setTimeout(()=>{b.classList.add('pulse');b.addEventListener('animationend',()=>b.classList.remove('pulse'),{once:true})},b.closest('.top')?1100:0);pulseIO.unobserve(b)}}),{threshold:.6});
 $$('.cta .btn:not(.ghost)').forEach(b=>pulseIO.observe(b));
}
}
