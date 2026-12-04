(function(){
// menu na telefonie
var bt=document.querySelector('.burger'),nav=document.getElementById('menu');
function zamknij(){nav.classList.remove('open');bt.setAttribute('aria-expanded','false');document.body.style.overflow=''}
bt.addEventListener('click',function(){var o=!nav.classList.contains('open');nav.classList.toggle('open',o);bt.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
nav.addEventListener('click',function(e){if(e.target.closest('a'))zamknij()});

// bieżący cykl widoczny w przewijanym pasku na telefonie
var cur=document.querySelector('.cykle [aria-current]');if(cur){var pas=cur.parentNode;if(pas.scrollWidth>pas.clientWidth)pas.scrollLeft=cur.offsetLeft-pas.offsetLeft-16}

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
