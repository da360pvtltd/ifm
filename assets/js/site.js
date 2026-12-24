/* IFM Film Institute — site behaviour (no dependencies) */
(function(){
'use strict';
var CFG = window.IFM_CONFIG || {};
var WA = CFG.whatsapp || '919611434987';
var YT_CHANNEL = 'https://www.youtube.com/@ifmindianfilmmakers6830';
var $ = function(s,c){return (c||document).querySelector(s)};
var $$ = function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};

/* ---- Figma scale unit: 1 design px = viewport width / 1920 ---- */
var lastVW = 0, vwRaf = 0;
function applyVW(){
  vwRaf = 0;
  var w = document.documentElement.clientWidth;
  if(w && w !== lastVW){ lastVW = w; document.documentElement.style.setProperty('--vw', w + 'px'); }
}
function setVW(){ if(!vwRaf) vwRaf = requestAnimationFrame(applyVW); }
applyVW();
window.addEventListener('resize', setVW, {passive:true});
if('ResizeObserver' in window){ new ResizeObserver(setVW).observe(document.documentElement); }
function U(){ var w = document.documentElement.clientWidth; return w >= 1024 ? w/1920 : 0; }

/* ---- Desktop navigation dropdowns (hover + grace timer + click/touch + keyboard) ---- */
var navItems = $$('.fnav > li.has-dd');
function setDd(li, open, dismissed){
  if(open){ navItems.forEach(function(o){ if(o !== li) setDd(o, false, false); }); }
  li.classList.toggle('is-open', open);
  li.classList.toggle('is-dismissed', !open && !!dismissed);
  if(!open) li._hoverPreview = false;
  var btn = $('.fnav__toggle', li);
  if(btn) btn.setAttribute('aria-expanded', open ? 'true' : 'false');
}
navItems.forEach(function(li){
  var timer = 0, btn = $('.fnav__toggle', li);
  function cancel(){ if(timer){ clearTimeout(timer); timer = 0; } }
  li.addEventListener('pointerenter', function(e){
    if(e.pointerType === 'touch') return;
    cancel();
    if(!li.classList.contains('is-open')) li._hoverPreview = true;
    setDd(li, true, false);
  });
  li.addEventListener('pointerleave', function(e){
    if(e.pointerType === 'touch') return;
    cancel();
    timer = setTimeout(function(){ setDd(li, false, false); }, 140);
  });
  if(btn){
    btn.addEventListener('click', function(e){
      e.preventDefault();
      e.stopPropagation();
      cancel();
      if(li.classList.contains('is-open') && li._hoverPreview){
        li._hoverPreview = false;
        setDd(li, true, false);
        return;
      }
      var nextOpen = !li.classList.contains('is-open');
      li._hoverPreview = false;
      setDd(li, nextOpen, !nextOpen);
    });
  }
  li.addEventListener('focusout', function(e){
    if(e.relatedTarget && !li.contains(e.relatedTarget)){ cancel(); setDd(li, false, false); }
  });
});
document.addEventListener('keydown', function(e){
  if(e.key !== 'Escape') return;
  navItems.forEach(function(li){
    if(li.classList.contains('is-open') || li.matches(':hover')){
      var inDd = $('.dd', li) && $('.dd', li).contains(document.activeElement);
      setDd(li, false, true);
      if(inDd){ var btn = $('.fnav__toggle', li); if(btn) btn.focus(); }
    }
  });
});
document.addEventListener('click', function(e){
  if(!e.target.closest('.fnav')){ navItems.forEach(function(li){ setDd(li, false, false); }); }
});

/* ---- Hero looping background YouTube video ---- */
$$('[data-hero-yt]').forEach(function(wrap){
  var id = wrap.getAttribute('data-hero-yt');
  if(!id) return;
  var start = parseInt(wrap.getAttribute('data-hero-start'), 10) || 0;
  var origin = location.origin && location.origin !== 'null' ? '&origin=' + encodeURIComponent(location.origin) : '';
  var src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id)
    + '?autoplay=1&mute=1&loop=1&playlist=' + encodeURIComponent(id)
    + '&controls=0&rel=0&modestbranding=1&playsinline=1&iv_load_policy=3&disablekb=1&fs=0&enablejsapi=1'
    + (start ? '&start=' + start : '') + origin;
  var iframe = document.createElement('iframe');
  iframe.src = src;
  iframe.title = 'IFM Film Institute showreel background';
  iframe.setAttribute('tabindex', '-1');
  iframe.setAttribute('aria-hidden', 'true');
  iframe.setAttribute('allow', 'autoplay; encrypted-media; picture-in-picture');
  iframe.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
  iframe.addEventListener('load', function(){
    setTimeout(function(){ wrap.classList.add('is-ready'); }, 350);
  });
  wrap.appendChild(iframe);
  var hero = wrap.closest('.h-hero'), btn = hero && $('[data-hero-toggle]', hero), userPaused = false;
  function sendYT(fn, args){
    if(iframe.contentWindow){
      iframe.contentWindow.postMessage(JSON.stringify({event:'command', func: fn, args: args || []}), '*');
    }
  }
  /* YouTube's loop restarts at 0:00 (the start param only covers the first play),
     so jump back to the start point just before the video ends. */
  if(start){
    var duration = 0, lastSeek = 0;
    iframe.addEventListener('load', function(){
      iframe.contentWindow.postMessage(JSON.stringify({event:'listening', id: 1, channel: 'widget'}), '*');
    });
    window.addEventListener('message', function(e){
      if(e.source !== iframe.contentWindow || typeof e.data !== 'string') return;
      var info;
      try { info = JSON.parse(e.data).info; } catch(err){ return; }
      if(!info) return;
      if(info.duration) duration = info.duration;
      if(typeof info.currentTime !== 'number' || duration <= start + 1) return;
      var t = info.currentTime, now = Date.now();
      if((t > duration - 0.7 || (t > 0 && t < start - 1)) && now - lastSeek > 1500){
        lastSeek = now;
        sendYT('seekTo', [start, true]);
      }
    });
  }
  if(btn){
    btn.hidden = false;
    btn.addEventListener('click', function(){
      userPaused = !userPaused;
      btn.classList.toggle('is-paused', userPaused);
      btn.setAttribute('aria-pressed', userPaused ? 'true' : 'false');
      btn.setAttribute('aria-label', userPaused ? 'Play background video' : 'Pause background video');
      sendYT(userPaused ? 'pauseVideo' : 'playVideo');
    });
  }
  if('IntersectionObserver' in window && hero){
    var ho = new IntersectionObserver(function(es){
      es.forEach(function(e){
        if(e.isIntersecting){ if(!userPaused) sendYT('playVideo'); }
        else { sendYT('pauseVideo'); }
      });
    }, {threshold: 0.05});
    ho.observe(hero);
  }
});

/* ---- Figma carousels: drag-to-scroll, prev/next buttons, progress bar ---- */
$$('.fcar').forEach(function(c){
  var t = $('.fcar__track', c), sec = c.parentElement, bar = $('.fbar i', sec),
      prev = $('[data-fprev]', sec), next = $('[data-fnext]', sec),
      start = parseFloat(c.getAttribute('data-start')||'0');
  function startPx(){ var u = U(); return u ? start*u : 0; }
  function stepPx(){
    var card = t.children[0];
    if(!card) return t.clientWidth * 0.8;
    return card.getBoundingClientRect().width + parseFloat(getComputedStyle(t).columnGap || getComputedStyle(t).gap || 0);
  }
  function upd(){
    var max = Math.max(0, t.scrollWidth - t.clientWidth);
    var p = max > 1 ? Math.max(0, Math.min(1, t.scrollLeft / max)) : 0;
    if(bar){
      var track = bar.parentElement.clientWidth, thumb = bar.clientWidth;
      bar.style.transform = 'translateX(' + (p * Math.max(0, track - thumb)) + 'px)';
    }
    if(prev) prev.disabled = t.scrollLeft <= 2;
    if(next) next.disabled = t.scrollLeft >= max - 2;
  }
  function place(){ t.scrollLeft = startPx(); upd(); }
  t.addEventListener('scroll', upd, {passive:true});
  var lastW = document.documentElement.clientWidth;
  window.addEventListener('resize', function(){
    var w = document.documentElement.clientWidth;
    if(Math.abs(w - lastW) > 2){ lastW = w; upd(); }
  }, {passive:true});
  window.addEventListener('load', place);
  requestAnimationFrame(place);
  if(prev) prev.addEventListener('click', function(){ t.scrollBy({left: -stepPx(), behavior:'smooth'}); });
  if(next) next.addEventListener('click', function(){ t.scrollBy({left: stepPx(), behavior:'smooth'}); });
  // drag with mouse
  var down = false, x0 = 0, s0 = 0, moved = 0;
  t.addEventListener('pointerdown', function(e){
    if(e.pointerType !== 'mouse' || e.target.closest('.fplay')) return;
    down = true; moved = 0; x0 = e.clientX; s0 = t.scrollLeft;
    t.classList.add('is-drag'); t.setPointerCapture(e.pointerId);
  });
  t.addEventListener('pointermove', function(e){
    if(!down) return;
    var dx = e.clientX - x0; moved = Math.max(moved, Math.abs(dx));
    t.scrollLeft = s0 - dx;
  });
  function end(){ down = false; t.classList.remove('is-drag'); }
  t.addEventListener('pointerup', end);
  t.addEventListener('pointercancel', end);
  t.addEventListener('click', function(e){ if(moved > 6){ e.preventDefault(); e.stopPropagation(); } }, true);
  t.addEventListener('keydown', function(e){
    if(e.key === 'ArrowRight'){ e.preventDefault(); t.scrollBy({left: stepPx(), behavior:'smooth'}); }
    if(e.key === 'ArrowLeft'){ e.preventDefault(); t.scrollBy({left: -stepPx(), behavior:'smooth'}); }
  });
});

/* course select shows white text once chosen */
$$('.h-form select').forEach(function(s){
  function sync(){ s.classList.toggle('has-val', !!s.value); }
  s.addEventListener('change', sync);
  sync();
});

/* header: solid on scroll */
var hdr = $('.hdr'), backToTop = $('.back-to-top');
function onScroll(){
  if(hdr && !hdr.classList.contains('hdr--solid')) hdr.classList.toggle('is-solid', window.scrollY > 40);
  if(backToTop) backToTop.hidden = window.scrollY <= 300;
}
window.addEventListener('scroll', onScroll, {passive:true}); onScroll();
if(backToTop){
  backToTop.addEventListener('click', function(){
    var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({top:0, behavior:reduceMotion ? 'auto' : 'smooth'});
  });
}

/* navigation drawer (accessible: backdrop, Escape, inert background, focus return) */
var burger = $('.burger'), drawer = $('#drawer'), backdrop = $('.drawer-backdrop'), drawerClose = $('.drawer__close');
function setDrawer(open, restoreFocus){
  if(!drawer || !burger) return;
  document.body.classList.toggle('menu-open', open);
  burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
  $$('main, footer, .mbar, .social-float, .back-to-top').forEach(function(el){
    if('inert' in el) el.inert = open;
  });
  if(open){
    if(drawerClose) drawerClose.focus();
  } else if(restoreFocus){
    burger.focus();
  }
}
if(burger && drawer){
  burger.addEventListener('click', function(){ setDrawer(!document.body.classList.contains('menu-open'), true); });
  if(drawerClose) drawerClose.addEventListener('click', function(){ setDrawer(false, true); });
  if(backdrop) backdrop.addEventListener('click', function(){ setDrawer(false, true); });
  $$('.drawer a').forEach(function(a){ a.addEventListener('click', function(){ setDrawer(false, false); }); });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape' && document.body.classList.contains('menu-open')){
      e.preventDefault();
      setDrawer(false, true);
    }
  });
}

/* reveal on scroll */
if('IntersectionObserver' in window){
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  }, {rootMargin:'0px 0px -8% 0px'});
  $$('.rv').forEach(function(el){ io.observe(el); });
} else { $$('.rv').forEach(function(el){ el.classList.add('in'); }); }

/* counters */
function countUp(el){
  var target = parseInt(el.getAttribute('data-count'),10), suffix = el.getAttribute('data-suffix')||'', t0 = null, dur = 1600;
  function step(ts){
    if(!t0) t0 = ts;
    var p = Math.min((ts-t0)/dur,1), v = Math.round(target*(1-Math.pow(1-p,3)));
    el.textContent = v.toLocaleString('en-IN') + suffix;
    if(p<1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}
if('IntersectionObserver' in window){
  var co = new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting){ countUp(e.target); co.unobserve(e.target); } });
  });
  $$('[data-count]').forEach(function(el){ co.observe(el); });
}

/* inner carousels */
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

/* native <dialog> modal (lightbox + video + messages) */
var modal = document.createElement('dialog');
modal.className = 'modal';
modal.setAttribute('aria-label', 'Media viewer');
modal.innerHTML = '<button type="button" class="modal__close" aria-label="Close" autofocus>&times;</button><button type="button" class="modal__nav modal__nav--prev" aria-label="Previous" hidden>&#8249;</button><div class="modal__box"><div class="modal__content"></div></div><button type="button" class="modal__nav modal__nav--next" aria-label="Next" hidden>&#8250;</button>';
document.body.appendChild(modal);
var mContent = $('.modal__content', modal), mClose = $('.modal__close', modal),
    mPrev = $('.modal__nav--prev', modal), mNext = $('.modal__nav--next', modal),
    gallery = [], gIdx = 0, pressedOutside = false;

function openModal(html, label){
  modal.setAttribute('aria-label', label || 'Media viewer');
  mContent.innerHTML = html;
  if(!modal.open){
    if(typeof modal.showModal === 'function') modal.showModal();
    else modal.setAttribute('open', '');
  }
  mClose.focus();
}
function closeModal(){
  if(modal.open){
    if(typeof modal.close === 'function') modal.close();
    else modal.removeAttribute('open');
  }
}
modal.addEventListener('close', function(){
  mContent.innerHTML = '';
  gallery = [];
  mPrev.hidden = true;
  mNext.hidden = true;
});
mClose.addEventListener('click', closeModal);
function isOutsideModal(target){ return !target.closest('.modal__box, .modal__close, .modal__nav'); }
modal.addEventListener('pointerdown', function(e){ pressedOutside = isOutsideModal(e.target); });
modal.addEventListener('pointerup', function(e){ if(pressedOutside && isOutsideModal(e.target)) closeModal(); pressedOutside = false; });

function escHtml(s){ return String(s||'').replace(/[&<>"']/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
function showG(i){
  gIdx = (i + gallery.length) % gallery.length;
  var a = gallery[gIdx], img = $('img', a), fig = $('figcaption', a);
  var cap = (fig && fig.textContent.trim()) || (img && img.alt) || '';
  var meta = (cap || gallery.length > 1) ? '<div class="modal__meta">' + (cap ? '<span class="modal__cap">' + escHtml(cap) + '</span>' : '') + (gallery.length > 1 ? '<span class="modal__count">' + (gIdx+1) + ' / ' + gallery.length + '</span>' : '') + '</div>' : '';
  mContent.innerHTML = '<img src="' + escHtml(a.getAttribute('href')) + '" alt="' + escHtml(cap) + '">' + meta;
}
mPrev.addEventListener('click', function(){ if(gallery.length) showG(gIdx - 1); });
mNext.addEventListener('click', function(){ if(gallery.length) showG(gIdx + 1); });
modal.addEventListener('keydown', function(e){
  if(!modal.open || !gallery.length) return;
  if(e.key === 'ArrowRight'){ e.preventDefault(); showG(gIdx + 1); }
  if(e.key === 'ArrowLeft'){ e.preventDefault(); showG(gIdx - 1); }
});
document.addEventListener('click', function(e){
  var a = e.target.closest('[data-lightbox]');
  if(a){
    e.preventDefault();
    var group = a.getAttribute('data-lightbox');
    gallery = $$('[data-lightbox="'+group+'"]').filter(function(x){ return !x.hidden && x.offsetParent !== null; });
    gIdx = Math.max(0, gallery.indexOf(a));
    openModal('', 'Gallery image');
    showG(gIdx);
    var showNav = gallery.length > 1;
    mPrev.hidden = !showNav;
    mNext.hidden = !showNav;
    return;
  }
  var v = e.target.closest('[data-video]');
  if(v){
    e.preventDefault();
    var id = v.getAttribute('data-video');
    if(id && id.indexOf('TODO') !== 0){
      openModal('<iframe'+(v.hasAttribute('data-short')?' class="is-short"':'')+' src="https://www.youtube-nocookie.com/embed/'+encodeURIComponent(id)+'?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="IFM video"></iframe>', 'Video player');
    } else {
      openModal('<div class="modal__msg"><h3 class="h3 gold">Video preview coming soon</h3><p class="muted mt-s">Watch student reels, classroom sessions and runway highlights on our YouTube channel.</p><div class="flex mt-m" style="justify-content:center"><a class="btn btn--cta" href="'+YT_CHANNEL+'" target="_blank" rel="noopener">Watch on YouTube</a></div></div>', 'Video preview');
    }
  }
});

/* lite youtube facades */
$$('.yt').forEach(function(y){
  var id = y.getAttribute('data-id');
  y.style.backgroundImage = 'url(https://i.ytimg.com/vi/'+id+'/hqdefault.jpg), url('+(y.getAttribute('data-poster')||'assets/img/prod-2.webp')+')';
  y.addEventListener('click', function(){
    y.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/'+encodeURIComponent(id)+'?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="'+escHtml(y.getAttribute('data-title')||'IFM video')+'"></iframe>';
  }, {once:true});
});

/* full video library (Life @IFM): list comes from videos.js */
var vlib = $('#vlib');
if(vlib && window.IFM_VIDEOS) (function(){
  var cat = 'all', shown = 0, STEP = 12, more = $('#vlib-more'), count = $('.vlib__count'), chips = $$('[data-vcat]'), list = [];
  function card(v){
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'vitem' + (v[4] ? '' : ' vitem--16x9');
    b.setAttribute('data-video', v[0]);
    if(v[3]) b.setAttribute('data-short', '');
    b.innerHTML = '<span class="vitem__img"><img alt="" loading="lazy" src="https://i.ytimg.com/vi/'+v[0]+'/'+(v[4]?'oardefault':'hqdefault')+'.jpg"><i aria-hidden="true"></i></span><span class="vitem__t"></span>';
    b.lastChild.textContent = v[1];
    b.setAttribute('aria-label', 'Play video: ' + v[1]);
    return b;
  }
  function add(focus){
    var first = null;
    list.slice(shown, shown + STEP).forEach(function(v){ var c = card(v); if(!first) first = c; vlib.appendChild(c); });
    shown = Math.min(shown + STEP, list.length);
    more.hidden = shown >= list.length;
    count.textContent = 'Showing ' + shown + ' of ' + list.length + ' videos';
    if(focus && first) first.focus({preventScroll:true});
  }
  function pick(c){
    cat = c; shown = 0; vlib.innerHTML = '';
    list = window.IFM_VIDEOS.filter(function(v){ return cat === 'all' || v[2] === cat; });
    chips.forEach(function(x){ x.setAttribute('aria-pressed', x.getAttribute('data-vcat') === cat); });
    add();
  }
  chips.forEach(function(x){ x.addEventListener('click', function(){ pick(x.getAttribute('data-vcat')); }); });
  more.addEventListener('click', function(){ add(true); });
  pick('all');
})();

/* filter chips */
$$('[data-filter-group]').forEach(function(g){
  var target = $(g.getAttribute('data-filter-group'));
  if(!target) return;
  $$('.chip', g).forEach(function(ch){
    ch.addEventListener('click', function(){
      $$('.chip', g).forEach(function(x){ x.setAttribute('aria-pressed', x===ch); });
      var f = ch.getAttribute('data-filter');
      $$('[data-cat]', target).forEach(function(it){
        it.hidden = !(f==='all' || it.getAttribute('data-cat').split(' ').indexOf(f)>-1);
      });
    });
  });
});

/* tabs (supports deep links & hashchange) */
$$('.tabs').forEach(function(t){
  var tabs = $$('[role=tab]', t);
  function sel(tab){
    tabs.forEach(function(x){
      var on = x === tab;
      x.setAttribute('aria-selected', on);
      x.tabIndex = on ? 0 : -1;
      var p = $('#'+x.getAttribute('aria-controls'));
      if(p) p.hidden = !on;
    });
  }
  function syncHash(){
    var h = location.hash.replace('#','');
    var pre = tabs.filter(function(x){ return x.id === 'tab-'+h; })[0];
    if(pre) sel(pre);
  }
  tabs.forEach(function(tab,i){
    tab.addEventListener('click', function(){ sel(tab); });
    tab.addEventListener('keydown', function(e){
      var n = null;
      if(e.key==='ArrowRight') n = tabs[(i+1)%tabs.length];
      if(e.key==='ArrowLeft') n = tabs[(i-1+tabs.length)%tabs.length];
      if(n){ n.focus(); sel(n); }
    });
  });
  window.addEventListener('hashchange', syncHash);
  syncHash();
});

/* course finder quiz */
$$('.quiz').forEach(function(q){
  var steps = $$('.quiz__q', q), res = $('.quiz__result', q), prog = $('.quiz__prog', q), score = {};
  function show(i){ steps.forEach(function(s,j){ s.hidden = j!==i; }); if(prog) prog.textContent = 'Question '+(i+1)+' of '+steps.length; }
  steps.forEach(function(s,i){
    $$('button', s).forEach(function(b){
      b.addEventListener('click', function(){
        b.getAttribute('data-score').split(',').forEach(function(k){ score[k] = (score[k]||0)+1; });
        if(i < steps.length-1) show(i+1); else finish();
      });
    });
  });
  function finish(){
    steps.forEach(function(s){ s.hidden=true; });
    if(prog) prog.textContent='Your match';
    var best = Object.keys(score).sort(function(a,b){ return score[b]-score[a]; })[0];
    $$('[data-result]', res).forEach(function(r){ r.hidden = r.getAttribute('data-result')!==best; });
    res.hidden = false;
  }
  var again = $('[data-restart]', q);
  if(again) again.addEventListener('click', function(){ score={}; res.hidden=true; show(0); });
  show(0);
});

/* forms */
var PHONE = /^(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$/;
var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
var errSeq = 0;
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
  var e = $('.err', w);
  if(e){
    if(!e.id) e.id = 'err-' + (++errSeq);
    e.textContent = msg;
    if(msg){ f.setAttribute('aria-invalid', 'true'); f.setAttribute('aria-describedby', e.id); }
    else { f.removeAttribute('aria-invalid'); f.removeAttribute('aria-describedby'); }
  }
  return !msg;
}
function fieldsIn(scope){ return $$('input,select,textarea', scope).filter(function(f){ return f.name && f.type!=='hidden' && !f.closest('.hp'); }); }

$$('form[data-form]').forEach(function(form){
  // preselect course from ?course=
  var qp = new URLSearchParams(location.search).get('course');
  var cs = $('select[name=course]', form);
  if(qp && cs){
    $$('option', cs).forEach(function(o){ if(o.value===qp) cs.value = qp; });
    cs.classList.toggle('has-val', !!cs.value);
  }
  // conditional blocks
  function cond(){
    $$('[data-show-if]', form).forEach(function(b){
      var p = b.getAttribute('data-show-if').split('='), el = form.elements[p[0]];
      var val = el ? (el.value||(el.length?$$('input[name="'+p[0]+'"]:checked',form).map(function(x){return x.value;})[0]:'')) : '';
      var on = p[1].split('|').indexOf(val)>-1;
      b.hidden = !on;
      $$('input,select,textarea', b).forEach(function(i){ if(i.hasAttribute('data-req')) i.required = on; });
    });
  }
  form.addEventListener('change', cond); cond();
  fieldsIn(form).forEach(function(f){
    f.addEventListener('blur', function(){ validateField(f); });
    f.addEventListener('input', function(){ if(f.closest('.is-invalid')) validateField(f); });
    f.addEventListener('change', function(){ if(f.closest('.is-invalid')) validateField(f); });
  });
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
    if(steps.length && cur < steps.length - 1){ showStep(cur + 1); return; } // Enter on an early step moves on, it does not send
    var data = {}; fieldsIn(form).forEach(function(f){ if(f.closest('[data-show-if][hidden]')) return; if((f.type==='radio'||f.type==='checkbox') && !f.checked) return; data[f.name] = f.value; });
    if(data.course && cs) data.course = cs.options[cs.selectedIndex].text;
    data.form = form.getAttribute('data-form'); data.page = location.pathname; data.submitted = new Date().toISOString();
    var btn = $('[type=submit]', form); if(btn){ btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = 'Sending…'; }
    var endpoint = form.getAttribute('data-endpoint') || CFG.formEndpoint;
    function done(viaWA){
      var s = form.nextElementSibling && form.nextElementSibling.classList.contains('form-success') ? form.nextElementSibling : null;
      if(s){ form.hidden = true; s.classList.add('is-on'); s.setAttribute('tabindex','-1'); s.focus(); if(viaWA){ var p=$('[data-wa-note]', s); if(p) p.hidden=false; } }
      if(btn){ btn.disabled=false; btn.textContent = btn.dataset.label; }
    }
    if(endpoint){
      postForm(endpoint, data)
        .then(function(){ done(false); })
        .catch(function(){ sendWA(data); done(true); });
    } else { sendWA(data); done(true); }
  });
});
/* Google Apps Script can't answer a CORS preflight, so the JSON goes as plain text.
   It also replies 200 on errors: only {"ok":true} means the form was saved. */
function postForm(url, data){
  var ctl = window.AbortController ? new AbortController() : null;
  var timer = ctl && setTimeout(function(){ ctl.abort(); }, 25000);
  return fetch(url, {method:'POST', headers:{'Content-Type':'text/plain;charset=utf-8'}, body:JSON.stringify(data), signal: ctl ? ctl.signal : undefined})
    .then(function(r){ if(!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(function(j){ clearTimeout(timer); if(!j || j.ok !== true) throw new Error('Not saved'); });
}
function sendWA(d){
  var lines = ['Hi IFM, I would like to know more.'];
  var labels = {name:'Name',phone:'Phone',email:'Email',course:'Course',batch:'Batch',age:'Age',parent:'Parent/Guardian',city:'City',company:'Company',project:'Project',batch_year:'Batch year',talent:'Talent needed',date:'Shoot date',message:'Message',contact_time:'Best time to call',experience:'Experience'};
  Object.keys(labels).forEach(function(k){ if(d[k]) lines.push(labels[k]+': '+d[k]); });
  var url = 'https://wa.me/'+WA+'?text='+encodeURIComponent(lines.join('\n'));
  var w = window.open(url, '_blank');
  if(w) w.opener = null; else location.href = url; // pop-up blocked: open it in this tab so the enquiry isn't lost
}

/* newsletter */
$$('form[data-newsletter]').forEach(function(f){
  var inp = $('input', f), err = f.nextElementSibling && f.nextElementSibling.classList.contains('fnews-err') ? f.nextElementSibling : null;
  if(inp && err){
    inp.addEventListener('input', function(){ if(err.textContent){ err.textContent = ''; inp.removeAttribute('aria-invalid'); } });
  }
  f.addEventListener('submit', function(e){
    e.preventDefault();
    var val = inp ? inp.value.trim() : '';
    if(!EMAIL.test(val)){
      if(err){ err.textContent = 'Enter a valid email address.'; inp.setAttribute('aria-invalid', 'true'); inp.focus(); }
      return;
    }
    if(err) err.textContent = '';
    function failed(){ if(btn) btn.disabled = false; if(err) err.textContent = 'Sorry, that didn\'t go through. Please try again.'; }
    var ep = CFG.newsletterEndpoint || CFG.formEndpoint, btn = $('button', f);
    if(!ep){ failed(); return; }
    if(btn) btn.disabled = true;
    postForm(ep, {form:'newsletter', email:val, page:location.pathname})
      .then(function(){ f.innerHTML = '<p class="gold" role="status">Thanks — you\'re on the list.</p>'; })
      .catch(failed);
  });
});

/* year */
$$('[data-year]').forEach(function(el){ el.textContent = new Date().getFullYear(); });
})();
