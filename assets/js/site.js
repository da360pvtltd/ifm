/* IFM Film Institute — site behaviour (no dependencies) */
(function(){
'use strict';
var CFG = window.IFM_CONFIG || {};
var WA = CFG.whatsapp || '919611434987';
var $ = function(s,c){return (c||document).querySelector(s)};
var $$ = function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};


/* ---- Figma scale unit: 1 design px = viewport width / 1920 ---- */
function setVW(){ document.documentElement.style.setProperty('--vw', document.documentElement.clientWidth + 'px'); }
setVW(); window.addEventListener('resize', setVW);
if('ResizeObserver' in window){ new ResizeObserver(setVW).observe(document.documentElement); }
function U(){ var w = document.documentElement.clientWidth; return w >= 1024 ? w/1920 : 0; }

/* ---- Figma carousels: start offset, drag-to-scroll, progress bar ---- */
$$('.fcar').forEach(function(c){
  var t = $('.fcar__track', c), sec = c.parentElement, bar = $('.fbar i', sec), start = parseFloat(c.getAttribute('data-start')||'0');
  function startPx(){ var u = U(); return u ? start*u : 0; }
  function place(){ t.scrollLeft = startPx(); upd(); }
  function upd(){ if(!bar) return; var s0 = startPx(), max = t.scrollWidth - t.clientWidth; var p = max > s0 ? Math.max(0, Math.min(1, (t.scrollLeft - s0)/(max - s0))) : 0;
    var track = bar.parentElement.clientWidth, thumb = bar.clientWidth; bar.style.transform = 'translateX(' + (p*(track-thumb)) + 'px)'; }
  t.addEventListener('scroll', upd, {passive:true});
  var lastW = 0; window.addEventListener('resize', function(){ var w = document.documentElement.clientWidth; if(Math.abs(w-lastW) > 2){ lastW = w; place(); } });
  window.addEventListener('load', place); requestAnimationFrame(place); lastW = document.documentElement.clientWidth;
  // drag with mouse
  var down = false, x0 = 0, s0 = 0, moved = 0;
  t.addEventListener('pointerdown', function(e){ if(e.pointerType !== 'mouse' || e.target.closest('.fplay')) return; down = true; moved = 0; x0 = e.clientX; s0 = t.scrollLeft; t.classList.add('is-drag'); t.setPointerCapture(e.pointerId); });
  t.addEventListener('pointermove', function(e){ if(!down) return; var dx = e.clientX - x0; moved = Math.max(moved, Math.abs(dx)); t.scrollLeft = s0 - dx; });
  function end(){ down = false; t.classList.remove('is-drag'); }
  t.addEventListener('pointerup', end); t.addEventListener('pointercancel', end);
  t.addEventListener('click', function(e){ if(moved > 6){ e.preventDefault(); e.stopPropagation(); } }, true);
  t.addEventListener('keydown', function(e){ var card = t.children[0]; if(!card) return; var step = card.getBoundingClientRect().width + parseFloat(getComputedStyle(t).columnGap||0);
    if(e.key === 'ArrowRight'){ e.preventDefault(); t.scrollBy({left: step, behavior:'smooth'}); } if(e.key === 'ArrowLeft'){ e.preventDefault(); t.scrollBy({left: -step, behavior:'smooth'}); } });
});
/* course select shows white text once chosen */
$$('.h-form select').forEach(function(s){ s.addEventListener('change', function(){ s.classList.toggle('has-val', !!s.value); }); });

/* header: solid on scroll */
var hdr = $('.hdr');
function onScroll(){ if(hdr && !hdr.classList.contains('hdr--solid')) hdr.classList.toggle('is-solid', window.scrollY > 40); }
window.addEventListener('scroll', onScroll, {passive:true}); onScroll();

/* mobile drawer */
var burger = $('.burger');
if(burger){
  burger.addEventListener('click', function(){
    var open = document.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
  });
  $$('.drawer a').forEach(function(a){ a.addEventListener('click', function(){ document.body.classList.remove('menu-open'); burger.setAttribute('aria-expanded', false); }); });
}

/* reveal on scroll */
if('IntersectionObserver' in window){
  var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target);} }); }, {rootMargin:'0px 0px -8% 0px'});
  $$('.rv').forEach(function(el){ io.observe(el); });
} else { $$('.rv').forEach(function(el){ el.classList.add('in'); }); }

/* counters */
function countUp(el){
  var target = parseInt(el.getAttribute('data-count'),10), suffix = el.getAttribute('data-suffix')||'', t0 = null, dur = 1600;
  function step(ts){ if(!t0) t0 = ts; var p = Math.min((ts-t0)/dur,1), v = Math.round(target*(1-Math.pow(1-p,3)));
    el.textContent = v.toLocaleString('en-IN') + suffix; if(p<1) requestAnimationFrame(step); }
  requestAnimationFrame(step);
}
if('IntersectionObserver' in window){
  var co = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ countUp(e.target); co.unobserve(e.target);} }); });
  $$('[data-count]').forEach(function(el){ co.observe(el); });
}

/* carousels */
$$('.carousel').forEach(function(c){
  var track = $('.carousel__track', c), items = track.children, prev = $('[data-prev]', c), next = $('[data-next]', c), bar = $('.carousel__bar i', c), count = $('.carousel__count', c);
  function idx(){ var x = track.scrollLeft, best = 0, d = 1e9; for(var i=0;i<items.length;i++){ var dd = Math.abs(items[i].offsetLeft - track.offsetLeft - x - parseFloat(getComputedStyle(track).paddingLeft)); if(dd<d){d=dd;best=i;} } return best; }
  function go(i){ var n = items.length; i = (i+n)%n; var pad = parseFloat(getComputedStyle(track).paddingLeft); track.scrollTo({left: items[i].offsetLeft - track.offsetLeft - pad, behavior:'smooth'}); }
  function upd(){ var i = idx(), n = items.length; if(count) count.textContent = (i+1)+' / '+n; if(bar){ bar.style.width = (100/n)+'%'; bar.style.left = (100*i/n)+'%'; } }
  if(prev) prev.addEventListener('click', function(){ go(idx()-1); });
  if(next) next.addEventListener('click', function(){ var max = track.scrollWidth - track.clientWidth - 4; if(track.scrollLeft >= max) go(0); else go(idx()+1); });
  track.addEventListener('scroll', function(){ clearTimeout(track._t); track._t = setTimeout(upd, 80); }, {passive:true});
  track.setAttribute('tabindex','0');
  track.addEventListener('keydown', function(e){ if(e.key==='ArrowRight'){e.preventDefault();go(idx()+1);} if(e.key==='ArrowLeft'){e.preventDefault();go(idx()-1);} });
  upd();
});

/* modal (lightbox + video + messages) */
var modal = document.createElement('div');
modal.className = 'modal'; modal.setAttribute('role','dialog'); modal.setAttribute('aria-modal','true');
modal.innerHTML = '<div class="modal__box"><button class="modal__close" aria-label="Close">&times;</button><div class="modal__content"></div><button class="modal__nav modal__nav--prev" aria-label="Previous" hidden>&#8249;</button><button class="modal__nav modal__nav--next" aria-label="Next" hidden>&#8250;</button></div>';
document.body.appendChild(modal);
var mContent = $('.modal__content', modal), lastFocus = null, gallery = [], gIdx = 0;
function openModal(html){ lastFocus = document.activeElement; mContent.innerHTML = html; modal.classList.add('is-open'); document.body.style.overflow='hidden'; $('.modal__close',modal).focus(); }
function closeModal(){ modal.classList.remove('is-open'); mContent.innerHTML=''; document.body.style.overflow=''; gallery=[]; $$('.modal__nav',modal).forEach(function(b){b.hidden=true;}); if(lastFocus) lastFocus.focus(); }
$('.modal__close',modal).addEventListener('click', closeModal);
modal.addEventListener('click', function(e){ if(e.target===modal) closeModal(); });
function showG(i){ gIdx = (i+gallery.length)%gallery.length; var a = gallery[gIdx]; mContent.innerHTML = '<img src="'+a.getAttribute('href')+'" alt="'+(($('img',a)||{}).alt||'')+'">'; }
$('.modal__nav--prev',modal).addEventListener('click', function(){ showG(gIdx-1); });
$('.modal__nav--next',modal).addEventListener('click', function(){ showG(gIdx+1); });
document.addEventListener('keydown', function(e){ if(!modal.classList.contains('is-open')) return; if(e.key==='Escape') closeModal(); if(gallery.length){ if(e.key==='ArrowRight') showG(gIdx+1); if(e.key==='ArrowLeft') showG(gIdx-1);} });
document.addEventListener('click', function(e){
  var a = e.target.closest('[data-lightbox]');
  if(a){ e.preventDefault(); var group = a.getAttribute('data-lightbox'); gallery = $$('[data-lightbox="'+group+'"]').filter(function(x){return !x.hidden && x.offsetParent!==null;}); gIdx = gallery.indexOf(a); openModal(''); showG(gIdx); $$('.modal__nav',modal).forEach(function(b){b.hidden = gallery.length<2;}); return; }
  var v = e.target.closest('[data-video]');
  if(v){ e.preventDefault(); var id = v.getAttribute('data-video');
    if(id && id.indexOf('TODO')!==0){ openModal('<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="Video"></iframe>'); }
    else { openModal('<div class="modal__msg"><h3 class="h3 gold">Video coming soon</h3><p class="muted mt-s">This clip has not been linked yet. Add its YouTube ID to the <code>data-video</code> attribute.</p></div>'); }
  }
});

/* lite youtube facades */
$$('.yt').forEach(function(y){
  var id = y.getAttribute('data-id');
  y.style.backgroundImage = 'url(https://i.ytimg.com/vi/'+id+'/hqdefault.jpg), url('+(y.getAttribute('data-poster')||'assets/img/prod-2.webp')+')';
  y.addEventListener('click', function(){ y.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="'+(y.getAttribute('data-title')||'IFM video')+'"></iframe>'; }, {once:true});
});

/* filter chips */
$$('[data-filter-group]').forEach(function(g){
  var target = $(g.getAttribute('data-filter-group'));
  $$('.chip', g).forEach(function(ch){
    ch.addEventListener('click', function(){
      $$('.chip', g).forEach(function(x){ x.setAttribute('aria-pressed', x===ch); });
      var f = ch.getAttribute('data-filter');
      $$('[data-cat]', target).forEach(function(it){ it.hidden = !(f==='all' || it.getAttribute('data-cat').split(' ').indexOf(f)>-1); });
    });
  });
});

/* tabs */
$$('.tabs').forEach(function(t){
  var tabs = $$('[role=tab]', t);
  function sel(tab){ tabs.forEach(function(x){ var on = x===tab; x.setAttribute('aria-selected', on); x.tabIndex = on?0:-1; $('#'+x.getAttribute('aria-controls')).hidden = !on; }); }
  tabs.forEach(function(tab,i){
    tab.addEventListener('click', function(){ sel(tab); });
    tab.addEventListener('keydown', function(e){ var n=null; if(e.key==='ArrowRight') n=tabs[(i+1)%tabs.length]; if(e.key==='ArrowLeft') n=tabs[(i-1+tabs.length)%tabs.length]; if(n){ n.focus(); sel(n);} });
  });
  var h = location.hash.replace('#',''); var pre = tabs.filter(function(x){ return x.id==='tab-'+h; })[0]; if(pre) sel(pre);
});

/* course finder quiz */
$$('.quiz').forEach(function(q){
  var steps = $$('.quiz__q', q), res = $('.quiz__result', q), prog = $('.quiz__prog', q), score = {};
  function show(i){ steps.forEach(function(s,j){ s.hidden = j!==i; }); if(prog) prog.textContent = 'Question '+(i+1)+' of '+steps.length; }
  steps.forEach(function(s,i){ $$('button', s).forEach(function(b){ b.addEventListener('click', function(){
    b.getAttribute('data-score').split(',').forEach(function(k){ score[k] = (score[k]||0)+1; });
    if(i<steps.length-1) show(i+1); else finish();
  }); }); });
  function finish(){ steps.forEach(function(s){ s.hidden=true; }); if(prog) prog.textContent='Your match';
    var best = Object.keys(score).sort(function(a,b){ return score[b]-score[a]; })[0];
    $$('[data-result]', res).forEach(function(r){ r.hidden = r.getAttribute('data-result')!==best; }); res.hidden = false; }
  var again = $('[data-restart]', q); if(again) again.addEventListener('click', function(){ score={}; res.hidden=true; show(0); });
  show(0);
});

/* forms */
var PHONE = /^(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$/;
var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
function validateField(f){
  var w = f.closest('.field'); if(!w || f.closest('[hidden]')) return true;
  var v = (f.value||'').trim(), msg = '';
  if(f.type==='radio'){ var grp = $$('input[name="'+f.name+'"]', f.form); if(f.required && !grp.some(function(r){return r.checked;})) msg='Please choose one option.'; }
  else if(f.type==='checkbox'){ if(f.required && !f.checked) msg='Please confirm to continue.'; }
  else if(f.required && !v) msg = 'This field is required.';
  else if(v && f.type==='email' && !EMAIL.test(v)) msg = 'Enter a valid email address.';
  else if(v && f.type==='tel' && !PHONE.test(v)) msg = 'Enter a valid 10-digit Indian mobile number.';
  else if(v && f.min && f.type==='number' && (+v < +f.min || +v > +f.max)) msg = 'Enter an age between '+f.min+' and '+f.max+'.';
  w.classList.toggle('is-invalid', !!msg);
  var e = $('.err', w); if(e) e.textContent = msg;
  return !msg;
}
function fieldsIn(scope){ return $$('input,select,textarea', scope).filter(function(f){ return f.name && f.type!=='hidden' && !f.closest('.hp'); }); }

$$('form[data-form]').forEach(function(form){
  // preselect course from ?course=
  var qp = new URLSearchParams(location.search).get('course');
  var cs = $('select[name=course]', form);
  if(qp && cs){ $$('option', cs).forEach(function(o){ if(o.value===qp) cs.value = qp; }); }
  // conditional blocks
  function cond(){ $$('[data-show-if]', form).forEach(function(b){ var p = b.getAttribute('data-show-if').split('='), el = form.elements[p[0]]; var val = el ? (el.value||(el.length?$$('input[name="'+p[0]+'"]:checked',form).map(function(x){return x.value;})[0]:'')) : ''; var on = p[1].split('|').indexOf(val)>-1; b.hidden = !on; $$('input,select,textarea', b).forEach(function(i){ if(i.hasAttribute('data-req')) i.required = on; }); }); }
  form.addEventListener('change', cond); cond();
  fieldsIn(form).forEach(function(f){ f.addEventListener('blur', function(){ validateField(f); }); f.addEventListener('input', function(){ if(f.closest('.is-invalid')) validateField(f); }); });
  // multi-step
  var steps = $$('.fstep', form), ind = $$('.steps-ind span', form), cur = 0;
  function showStep(i){ cur=i; steps.forEach(function(s,j){ s.hidden = j!==i; }); ind.forEach(function(s,j){ s.classList.toggle('on', j<=i); }); }
  if(steps.length){ showStep(0);
    $$('[data-next-step]', form).forEach(function(b){ b.addEventListener('click', function(){ var ok = fieldsIn(steps[cur]).map(validateField).every(Boolean); if(ok) showStep(cur+1); }); });
    $$('[data-prev-step]', form).forEach(function(b){ b.addEventListener('click', function(){ showStep(cur-1); }); });
  }
  form.addEventListener('submit', function(e){
    e.preventDefault();
    var hp = $('.hp input', form); if(hp && hp.value) return;
    var ok = fieldsIn(form).map(validateField).every(Boolean);
    if(!ok){ var first = $('.is-invalid input, .is-invalid select, .is-invalid textarea', form); if(first) first.focus(); return; }
    var data = {}; fieldsIn(form).forEach(function(f){ if(f.closest('[hidden]')) return; if((f.type==='radio'||f.type==='checkbox') && !f.checked) return; data[f.name] = f.value; });
    data.form = form.getAttribute('data-form'); data.page = location.pathname; data.submitted = new Date().toISOString();
    var btn = $('[type=submit]', form); if(btn){ btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = 'Sending…'; }
    var endpoint = form.getAttribute('data-endpoint') || CFG.formEndpoint;
    function done(viaWA){
      var s = form.nextElementSibling && form.nextElementSibling.classList.contains('form-success') ? form.nextElementSibling : null;
      if(s){ form.hidden = true; s.classList.add('is-on'); s.setAttribute('tabindex','-1'); s.focus(); if(viaWA){ var p=$('[data-wa-note]', s); if(p) p.hidden=false; } }
      if(btn){ btn.disabled=false; btn.textContent = btn.dataset.label; }
    }
    if(endpoint){
      fetch(endpoint,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(data)})
        .then(function(r){ if(!r.ok) throw 0; done(false); })
        .catch(function(){ sendWA(data); done(true); });
    } else { sendWA(data); done(true); }
  });
});
function sendWA(d){
  var lines = ['Hi IFM, I would like to know more.'];
  var labels = {name:'Name',phone:'Phone',email:'Email',course:'Course',batch:'Batch',age:'Age',parent:'Parent/Guardian',city:'City',company:'Company',project:'Project',talent:'Talent needed',date:'Shoot date',message:'Message',contact_time:'Best time to call',experience:'Experience'};
  Object.keys(labels).forEach(function(k){ if(d[k]) lines.push(labels[k]+': '+d[k]); });
  window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
}

/* newsletter */
$$('form[data-newsletter]').forEach(function(f){
  f.addEventListener('submit', function(e){ e.preventDefault(); var i = $('input', f); if(!EMAIL.test(i.value.trim())){ i.setCustomValidity('Enter a valid email'); i.reportValidity(); i.setCustomValidity(''); return; }
    var ep = CFG.newsletterEndpoint; if(ep){ fetch(ep,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:i.value.trim()})}).catch(function(){}); }
    f.innerHTML = '<p class="gold" role="status">Thanks — you\'re on the list.</p>'; });
});

/* year */
$$('[data-year]').forEach(function(el){ el.textContent = new Date().getFullYear(); });
})();
