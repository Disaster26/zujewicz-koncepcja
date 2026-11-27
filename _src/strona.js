(function(){
// menu na telefonie
var bt=document.querySelector('.burger'),nav=document.getElementById('menu');
function zamknij(){nav.classList.remove('open');bt.setAttribute('aria-expanded','false');document.body.style.overflow=''}
bt.addEventListener('click',function(){var o=!nav.classList.contains('open');nav.classList.toggle('open',o);bt.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
nav.addEventListener('click',function(e){if(e.target.closest('a'))zamknij()});

// zakładki z cyklami
document.querySelectorAll('[role=tablist]').forEach(function(tl){
 var tabs=[].slice.call(tl.querySelectorAll('[role=tab]'));
 function wybierz(t,fokus){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on});if(fokus)t.focus();t.scrollIntoView({block:'nearest',inline:'nearest'})}
 tabs.forEach(function(t,i){t.addEventListener('click',function(){wybierz(t)});t.addEventListener('keydown',function(e){var n=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(n){e.preventDefault();wybierz(tabs[(i+n+tabs.length)%tabs.length],true)}})});
});

document.addEventListener('click',function(e){var b=e.target.closest('.pokaz');if(!b)return;b.parentNode.classList.add('cala');b.remove()});

// aktywna pozycja menu
var linki={};[].forEach.call(nav.querySelectorAll('a'),function(a){linki[a.getAttribute('href').slice(1)]=a});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){for(var k in linki)linki[k].removeAttribute('aria-current');if(linki[x.target.id])linki[x.target.id].setAttribute('aria-current','true')}})},{rootMargin:'-45% 0px -50% 0px'});
 for(var k in linki){var s=document.getElementById(k);if(s)io.observe(s)}}

// powiększenie pracy w natywnym rozmiarze
var lb=document.querySelector('.lb'),im=lb.querySelector('img'),cap=lb.querySelector('figcaption'),lista=[],nr=0;
function pokaz(i){nr=(i+lista.length)%lista.length;var a=lista[nr];im.src=a.getAttribute('href');im.width=+a.dataset.w;im.height=+a.dataset.h;im.style.setProperty('--nw',a.dataset.w+'px');im.alt=a.dataset.cap;cap.textContent=a.dataset.cap}
document.addEventListener('click',function(e){var a=e.target.closest('.praca a,.om-fot a');if(!a)return;e.preventDefault();var box=a.closest('.sciana');lista=box?[].slice.call(box.querySelectorAll('a')):[a];pokaz(lista.indexOf(a));lb.showModal()});
lb.querySelector('.lb-x').onclick=function(){lb.close()};
lb.querySelector('.lb-p').onclick=function(){pokaz(nr-1)};
lb.querySelector('.lb-n').onclick=function(){pokaz(nr+1)};
lb.addEventListener('click',function(e){if(e.target===lb)lb.close()});
lb.addEventListener('keydown',function(e){if(e.key==='ArrowRight')pokaz(nr+1);if(e.key==='ArrowLeft')pokaz(nr-1)});
var x0=null;lb.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
lb.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)pokaz(nr+(d<0?1:-1));x0=null});
lb.addEventListener('close',function(){im.removeAttribute('src')});
})();
