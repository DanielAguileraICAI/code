/* Page scripts copied from the Deep Learning study page: intro, views, contents, practice (adapted for the case bank). */
/* Real URLs: /theory/, /framework/, /summary/, /practice/, /practice/final/ (each folder page redirects to ?v=<route>).
   Read the route before anything else, so the intro can skip itself and the first view is the right one; code.js keeps the URL in step. */
(function(){var R=["practice/final","framework","practice","summary","theory"];
var q=/[?&]v=([^&#]*)/.exec(location.search), r=q?decodeURIComponent(q[1]).replace(/^\/+|\/+$/g,''):null, base=location.pathname.replace(/[^\/]*\.html?$/,'');
for(var i=0;i<R.length;i++){var s='/'+R[i]+'/'; if(base.slice(-s.length)===s){ if(!r) r=R[i]; base=base.slice(0,base.length-s.length+1); break; }}
if(R.indexOf(r)<0) r=null;
// no route but a hash that names an element (an old #link): open the view that holds it, and skip the intro for any deep link
var he=null; if(location.hash.length>1){ try{ he=document.getElementById(decodeURIComponent(location.hash.slice(1))); }catch(e){} }
if(he && !r){ var hc=he.closest('.cheat'); r={'cheat-quiz':he.closest('#fs-home')?'practice/final':'practice','cheat-summary':'summary','cheat-frame':'framework'}[hc&&hc.id]||'theory'; }
window.__codeRoute=r; window.__codeBase=base; window.__codeDeep=!!he;})();
(function(){
// The intro: the course's full name rises letter by letter, then in one continuous move the initials glide onto the page title
// (CODE) while every other letter fades. Only transform and opacity animate, so nothing reflows while it plays.
var w=document.getElementById('welcome'); if(!w) return;
if(/[?&]nointro\b/.test(location.search) || window.__codeDeep || (window.__codeRoute && window.__codeRoute!=='theory')){ w.remove(); return; }
document.body.classList.add('wl-on');
try{ if(window.innerWidth<=900 || localStorage.getItem('codeTocHidden')==='1') document.body.classList.add('toc-hidden'); }catch(e){}
var h=w.querySelector('h1'), landed=false, ready=false, done=false, timer=null;
var deepId=location.hash.length>1 ? decodeURIComponent(location.hash.slice(1)) : null;
var still=!!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
function M(n){ try{ performance.mark('wl-'+n); }catch(e){} }
function bye(){ M('gone'); document.body.classList.remove('wl-on'); if(w.parentNode) w.remove(); }
function fade(){ w.classList.add('morph','reveal'); h.style.transition='opacity .3s'; h.style.opacity='0'; setTimeout(bye, 450); }
// the box of one character, measured the same way in the intro and in the page title, so the letters land exactly
function glyph(node, i){ var r=document.createRange(); r.setStart(node, i); r.setEnd(node, i+1); return r.getBoundingClientRect(); }
function fold(){
  if(done) return; done=true; M('fold');
  var t=document.getElementById('dl-title'), tn=t && t.firstChild, keep=[].slice.call(h.querySelectorAll('.wl-k'));
  if(still || !tn || tn.nodeType!==3 || tn.length<keep.length || !t.getClientRects().length){ fade(); return; }
  w.classList.add('morph');
  var moves=keep.map(function(m, i){
    var src=glyph(m.firstChild.firstChild, 0), dst=glyph(tn, i), e=m.getBoundingClientRect(), s=dst.height/src.height;
    return 'translate('+(dst.left-e.left-s*(src.left-e.left))+'px,'+(dst.top-e.top-s*(src.top-e.top))+'px) scale('+s+')';
  });
  h.classList.add('fold');
  keep.forEach(function(m, i){ m.style.transitionDelay=(90+40*i)+'ms'; m.style.transform=moves[i]; });
  var end=90+40*(keep.length-1)+1000;
  setTimeout(function(){ M('reveal'); w.classList.add('reveal'); }, end-520);
  setTimeout(bye, end+60);
}
function go(){
  if(!landed || !ready || done) return;
  if(deepId){ done=true; var el=document.getElementById(deepId); if(el) el.scrollIntoView({block:'start'}); fade(); return; }
  window.scrollTo(0, 0);
  var once=false, f=function(){ if(once) return; once=true; requestAnimationFrame(function(){ requestAnimationFrame(fold); }); };
  if(document.fonts && document.fonts.ready){ document.fonts.ready.then(f); setTimeout(f, 700); } else f();
}
function land(){ if(landed) return; landed=true; clearTimeout(timer); M('land'); go(); }
function onReady(){ ready=true; M('ready');
  if(!deepId){ var tb=document.querySelector('#view-switch button[data-f="theory"]'); if(tb) tb.click(); window.scrollTo(0, 0); }
  go(); }
var cs=w.querySelectorAll('.wl-c'), last=cs[cs.length-1];
timer=setTimeout(land, Math.max(900, cs.length*16+700));
if(last) last.addEventListener('animationend', function(){ clearTimeout(timer); timer=setTimeout(land, 160); }, {once:true});
w.addEventListener('click', land);
document.addEventListener('keydown', function k(){ document.removeEventListener('keydown',k); land(); });
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded', onReady); else onReady();
})();

(function () {
  var sw = document.getElementById('view-switch'); if (!sw) return;
  var VIEWS = ['key', 'frame', 'summary', 'quiz'];
  function setView(v) {
    if (VIEWS.indexOf(v) < 0) v = 'key';
    ['key', 'frame', 'summary', 'mock', 'rules', 'diagrams', 'quiz'].forEach(function (x) { document.body.classList.toggle('view-' + x, v === x); });
    sw.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.view === v ? 'true' : 'false'); });
    try { localStorage.setItem('codeView', v); } catch (e) {}
  }
  var RV = {theory: 'key', framework: 'frame', summary: 'summary', practice: 'quiz', 'practice/final': 'quiz'};
  var v = 'key'; try { v = localStorage.getItem('codeView') || 'key'; } catch (e) {}
  if (window.__codeRoute) v = RV[window.__codeRoute];
  setView(v);
  sw.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; setView(b.dataset.view); window.scrollTo(0, 0); });
  // inline "See more" toggles wherever hidden content exists
  var tops = [].filter.call(document.querySelectorAll('main .more'), function (el) { return !el.parentElement.closest('.more') && !el.closest('.cheat'); });
  var groups = [];
  tops.forEach(function (el) {
    var st = el.closest('.step'), box = (st && st !== el) ? st : el;
    if (groups.indexOf(box) < 0) groups.push(box);
  });
  groups.forEach(function (box) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'more-link'; b.setAttribute('aria-expanded', 'false');
    var hd = box.classList.contains('more') ? box.querySelector('h2, h3') : null;
    var ht = ''; if (hd) { var cl = hd.cloneNode(true); cl.querySelectorAll('.n').forEach(function (n) { n.remove(); }); ht = cl.textContent.replace(/\s+/g, ' ').trim(); }
    var label = hd ? 'Ver más: ' + ht : 'Ver más';
    b.textContent = label;
    function set(on) { box.classList.toggle('open-more', on); b.setAttribute('aria-expanded', on ? 'true' : 'false'); b.textContent = on ? (hd ? 'Ocultar: ' + ht : 'Ver menos') : label; }
    b.addEventListener('click', function () { set(!box.classList.contains('open-more')); });
    box._openMore = function () { set(true); };
    if (box.classList.contains('more')) box.before(b); else box.appendChild(b);
  });
  function reveal(t) { for (var e = t; e && e !== document.body; e = e.parentElement) if (e._openMore && !e.classList.contains('open-more')) e._openMore();
    for (var e2 = t; e2 && e2 !== document.body; e2 = e2.parentElement) if (e2.classList && e2.classList.contains('more')) { var st = e2.closest('.step'); if (st && st._openMore) st._openMore(); } }
  function viewFor(t) { var c = t.closest('.cheat'); if (!c) return 'key'; return {'cheat-mock': 'mock', 'cheat-summary': 'summary', 'cheat-rules': 'rules', 'cheat-diagrams': 'diagrams', 'cheat-quiz': 'quiz', 'cheat-frame': 'frame'}[c.id] || 'key'; }
  function cur() { var x = 'key'; ['frame', 'summary', 'mock', 'rules', 'diagrams', 'quiz'].forEach(function (k) { if (document.body.classList.contains('view-' + k)) x = k; }); return x; }
  function go(id) { var t = document.getElementById(id); if (!t) return false; var v = viewFor(t); if (v !== cur() && !(v === 'key' && document.body.classList.contains('view-full'))) setView(v); reveal(t); t.scrollIntoView({block: 'start'}); return true; }
  document.addEventListener('click', function (e) { var a = e.target.closest('a[href^="#"]'); if (!a || a.classList.contains('cs-from')) return; var id = a.getAttribute('href').slice(1); var t = document.getElementById(id); if (!t) return; if (t.closest('.more') || viewFor(t) !== cur()) { e.preventDefault(); go(id); history.replaceState(null, '', '#' + id); } });
  document.querySelectorAll('a.cs-from').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); go(a.dataset.src); }); });
})();

document.body.classList.add('only-theory');

/* The practice bank and the final simulation live in code.js (shared by both languages). */

(function () {
  var b = document.getElementById('toc-toggle'); if (!b) return;
  function set(hidden) {
    document.body.classList.toggle('toc-hidden', hidden);
    var lbl = hidden ? 'Mostrar índice' : 'Ocultar índice';
    b.setAttribute('aria-label', lbl); b.title = lbl + ' (C)';
    b.setAttribute('aria-expanded', hidden ? 'false' : 'true');
    try { localStorage.setItem('codeTocHidden', hidden ? '1' : '0'); } catch (e) {}
  }
  var start = window.innerWidth <= 900; if (!start) { try { start = localStorage.getItem('codeTocHidden') === '1'; } catch (e) {} }
  set(start);
  b.addEventListener('click', function () { set(!document.body.classList.contains('toc-hidden')); });
  document.addEventListener('keydown', function (e) {
    if ((e.key === 'c' || e.key === 'C') && !e.metaKey && !e.ctrlKey && !e.altKey && !/input|textarea/i.test(e.target.tagName)) b.click();
  });
})();

(function(){function f(){document.querySelectorAll('#toc-nav > h2').forEach(function(g){var o=g.nextElementSibling;if(!o||o.tagName!=='OL')return;var any=[].some.call(o.children,function(li){return getComputedStyle(li).display!=='none';});g.style.display=any?'':'none';});}
document.addEventListener('click',function(){setTimeout(f,0);});window.addEventListener('load',f);f();})();
(function(){
var nav=document.getElementById('toc-nav'); if(!nav) return;
var CH='<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 2.5L8 6l-3.5 3.5"/></svg>';
var manual={};
nav.querySelectorAll('li.toc-ch').forEach(function(li){ if(!li.querySelector('ol.toc-steps li')) return;
  var b=document.createElement('button'); b.type='button'; b.className='tc-tog'; b.setAttribute('aria-label','Mostrar u ocultar los pasos'); b.innerHTML=CH;
  b.addEventListener('click',function(e){ e.preventDefault(); e.stopPropagation(); var id=li.querySelector('a').getAttribute('href'); var on=!li.classList.contains('open'); li.classList.toggle('open',on); manual[id]=on; setTimeout(spy,0); });
  li.insertBefore(b, li.querySelector('ol.toc-steps'));
  });
var all=document.getElementById('toc-all');
function setAll(on){ document.body.classList.toggle('toc-all',on); all.textContent= on?'Ocultar los pasos':'Mostrar todos los pasos'; try{localStorage.setItem('code-toc-all',on?'1':'0')}catch(e){} }
var a0=false; try{a0=localStorage.getItem('code-toc-all')==='1'}catch(e){} setAll(a0);
all.addEventListener('click',function(){ setAll(!document.body.classList.contains('toc-all')); });
var links=[].slice.call(nav.querySelectorAll('li.toc-ch > a, ol.toc-steps a')), targets=[];
links.forEach(function(a){ var t=document.getElementById(a.getAttribute('href').slice(1)); if(t) targets.push([t,a]); });
var last=null, tick=false;
function clearCur(){ if(last){ last.classList.remove('cur'); last=null; } nav.querySelectorAll('a.cur').forEach(function(x){ if(!x.closest('#cctoc')) x.classList.remove('cur'); }); nav.querySelectorAll('h2.cur-u').forEach(function(x){ if(!x.closest('#cctoc')) x.classList.remove('cur-u'); }); }
function spy(){ tick=false; if(!document.body.classList.contains('only-theory') || !document.body.classList.contains('view-key')){ clearCur(); return; }
  var best=null; for(var i=0;i<targets.length;i++){ var t=targets[i][0]; if(!t.offsetParent) continue; var y=t.getBoundingClientRect().top; if(y<140) best=targets[i][1]; else break; }
  if(!best) return;
  var li=best.closest('li.toc-ch'), show=best;
  if(li && best.closest('ol.toc-steps') && !li.classList.contains('open') && !document.body.classList.contains('toc-all')) show=li.querySelector(':scope > a');
  if(show===last) return; if(last) last.classList.remove('cur'); last=show; show.classList.add('cur');
  nav.querySelectorAll('h2.cur-u').forEach(function(x){ x.classList.remove('cur-u'); });
  var ol=li ? li.parentElement : show.closest('ol'), hd=ol && ol.previousElementSibling; if(hd && hd.tagName==='H2') hd.classList.add('cur-u');
  var r=show.getBoundingClientRect(), nr=nav.getBoundingClientRect(); if(r.top<nr.top+40||r.bottom>nr.bottom-40) nav.scrollTop+= r.top-nr.top-nr.height/3; }
window.addEventListener('scroll',function(){ if(!tick){ tick=true; setTimeout(spy,60); } },{passive:true});
setTimeout(spy,300);
var vsw=document.getElementById('view-switch'); if(vsw) vsw.addEventListener('click',function(){ setTimeout(function(){ last=null; spy(); },80); });
})();
/* vsGuard */(function(){var sw=document.getElementById('view-switch');if(!sw)return;
function paint(){var b=document.body,v=b.classList.contains('view-frame')?'frame':b.classList.contains('view-summary')?'summary':b.classList.contains('view-quiz')?'quiz':'key';
var f=b.classList.contains('only-code')?'code':b.classList.contains('only-fwd')?'fwd':'theory',lk='1';try{lk=localStorage.getItem('skelLk')||'1';}catch(e){}
var bs=[].slice.call(sw.querySelectorAll('button')),hit=null;
bs.forEach(function(x){var on=x.dataset.view===v&&(v!=='key'||(x.dataset.f===f&&(f!=='code'||(x.dataset.lk||'1')===lk)));if(on&&!hit&&x.offsetParent!==null)hit=x;});
if(!hit&&v==='key')bs.forEach(function(x){if(!hit&&x.dataset.f===f&&x.offsetParent!==null)hit=x;});
bs.forEach(function(x){x.setAttribute('aria-pressed',String(x===hit));});}
sw.addEventListener('click',function(){setTimeout(paint,0);setTimeout(paint,60);});
window.addEventListener('load',function(){setTimeout(paint,0);});window.addEventListener('popstate',function(){setTimeout(paint,0);});window.__vsPaint=paint;})();