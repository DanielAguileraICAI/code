/* Page scripts copied from the Deep Learning study page: intro, views, contents, practice (adapted for the case bank). */
(function(){
var w=document.getElementById('welcome'); if(!w) return;
if(/[?&]nointro\b/.test(location.search)){ w.remove(); return; }
document.body.classList.add('wl-on');
try{ if(window.innerWidth<=900 || localStorage.getItem('codeTocHidden')==='1') document.body.classList.add('toc-hidden'); }catch(e){}
var h=w.querySelector('h1'), base=null, landed=false, moved=false, ready=false, done=false, mt=null;
var deepId=location.hash.length>1 ? decodeURIComponent(location.hash.slice(1)) : null;
function M(n){ try{ performance.mark('wl-'+n); }catch(e){} }
function bye(){ M('gone'); document.body.classList.remove('wl-on'); if(w.parentNode) w.remove(); }
function target(){
  var t=document.getElementById('dl-title');
  if(ready && t && t.offsetParent){ var r=t.getBoundingClientRect(); return {x:r.left, y:r.top, fs:parseFloat(getComputedStyle(t).fontSize)}; }
  var m=document.querySelector('main'); if(!m) return null;
  var mr=m.getBoundingClientRect(), cs=getComputedStyle(m);
  return {x:mr.left+parseFloat(cs.paddingLeft), y:mr.top+parseFloat(cs.paddingTop)+8, fs:Math.min(92, Math.max(48, 0.07*window.innerWidth))};
}
function fly(){
  var t=target(); if(!t) return false;
  if(!base) base={r:h.getBoundingClientRect(), fs:parseFloat(getComputedStyle(h).fontSize)};
  var v='translate('+(t.x-base.r.left)+'px,'+(t.y-base.r.top)+'px) scale('+(t.fs/base.fs)+')';
  if(h.style.transform===v) return false;
  h.classList.add('fly'); h.style.transform=v; M('fly'); return true;
}
function waitMove(){ moved=false; clearTimeout(mt);
  var fin=function(){ if(moved) return; moved=true; tryReveal(); };
  h.addEventListener('transitionend', fin, {once:true}); mt=setTimeout(fin, 820); }
function tryReveal(){ if(done || !moved || !ready) return; done=true; M('reveal'); w.classList.add('reveal'); setTimeout(bye, 470); }
function land(){ if(landed) return; landed=true; clearTimeout(timer); M('land');
  if(deepId){ moved=true; tryDeep(); return; }
  window.scrollTo(0, 0); w.classList.add('morph');
  requestAnimationFrame(function(){ if(fly()) waitMove(); else { moved=true; tryReveal(); } }); }
function tryDeep(){ if(!ready || !landed || done) return; done=true;
  var el=document.getElementById(deepId); w.classList.add('morph','reveal'); h.style.transition='opacity .3s'; h.style.opacity='0';
  if(el) el.scrollIntoView({block:'start'}); setTimeout(bye, 450); }
function onReady(){ ready=true; M('ready');
  if(deepId){ tryDeep(); return; }
  var tb=document.querySelector('#view-switch button[data-f="theory"]'); if(tb) tb.click();
  window.scrollTo(0, 0);
  if(landed && base){ if(fly()) waitMove(); else tryReveal(); } }
var cs=w.querySelectorAll('.wl-c'), last=cs[cs.length-1];
var timer=setTimeout(land, 900);
if(last) last.addEventListener('animationend', function(){ clearTimeout(timer); timer=setTimeout(land, 40); }, {once:true});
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
  var v = 'key'; try { v = localStorage.getItem('codeView') || 'key'; } catch (e) {}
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

(function () {
  var sec = document.getElementById('cheat-quiz'); if (!sec) return;
  function inSet(t) { if (test === 'pick') return matchPick(t); var isNew = /^qz-n/.test(t || ''); return test === 'all' || (test === 'real' ? !isNew : test === 'new' ? isNew : t === test); }
  var KEY = 'codeq-es-state-v1', st = {}, mode = 'study', test = 'all', tEnd = 0, tick = null, mins = 90, res = {}, homeOn = true, lastRes = null, runs = [], t0 = 0;
  try { st = JSON.parse(localStorage.getItem(KEY) || '{}'); mode = localStorage.getItem(KEY + '-mode') || 'study'; test = localStorage.getItem(KEY + '-test') || 'all'; mins = parseInt(localStorage.getItem(KEY + '-mins') || '90', 10); res = JSON.parse(localStorage.getItem(KEY + '-res') || '{}'); runs = JSON.parse(localStorage.getItem(KEY + '-runs') || '[]'); } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); localStorage.setItem(KEY + '-mode', mode); localStorage.setItem(KEY + '-test', test); localStorage.setItem(KEY + '-mins', String(mins)); localStorage.setItem(KEY + '-res', JSON.stringify(res)); localStorage.setItem(KEY + '-runs', JSON.stringify(runs.slice(-300))); } catch (e) {} }
  var Q = [], cur = null;
  [].forEach.call(sec.children, function (el) {
    if (el.classList.contains('test-head')) cur = el.id;
    if (el.tagName === 'ARTICLE' && el.classList.contains('q')) { el.dataset.test = cur; Q.push(el); }
  });
  function fmt(x) { return (Math.round(x * 100) / 100).toFixed(2).replace(/\.00$/, '').replace(/(\.\d)0$/, '$1'); }
  Q.forEach(function (q, i) {
    var pts = parseFloat(q.dataset.pts) || 1, lis = [].slice.call(q.querySelectorAll('ol.opts li'));
    var kind = lis.length ? (q.dataset.type === 'multiple' ? 'multiple' : 'single') : 'open';
    q.dataset.kind = kind; q.dataset.i = i;
    var s = st[i] || (st[i] = {});
    var top = q.querySelector('.q-top'), chip = document.createElement('span'); chip.className = 'chip'; top.appendChild(chip);
    var act = document.createElement('div'); act.className = 'qact';
    if (kind !== 'open') {
      var hint = document.createElement('p'); hint.className = 'qhint'; hint.textContent = kind === 'single' ? 'Elige una:' : 'Elige una o varias:';
      q.querySelector('ol.opts').before(hint);
      lis.forEach(function (li, k) {
        li.tabIndex = 0; li.setAttribute('role', kind === 'single' ? 'radio' : 'checkbox');
        function pick() {
          if (q.classList.contains('revealed')) return;
          var sel = s.sel || [];
          if (kind === 'single') sel = sel[0] === k ? [] : [k];
          else sel = sel.indexOf(k) >= 0 ? sel.filter(function (x) { return x !== k; }) : sel.concat([k]);
          s.sel = sel; paint(q); save(); stats(); startTimer();
        }
        li.addEventListener('click', pick);
        li.addEventListener('keydown', function (e) { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); pick(); } });
      });
      act.innerHTML = '<button type="button" class="qbtn chk">Comprobar</button>';
    } else {
      var ta = document.createElement('textarea'); ta.className = 'qtext'; ta.placeholder = 'Escribe tu respuesta: conclusión, argumentos con números del caso, recomendación…';
      ta.setAttribute('aria-label', 'Tu respuesta'); ta.value = s.text || '';
      ta.addEventListener('input', function () { s.text = ta.value; save(); stats(); startTimer(); });
      act.appendChild(ta);
      act.insertAdjacentHTML('beforeend', '<button type="button" class="qbtn chk">Ver respuesta modelo</button><span class="rubric">Puntúate: <button type="button" class="qbtn ghost" data-r="1">Completa</button><button type="button" class="qbtn ghost" data-r="0.5">A medias</button><button type="button" class="qbtn ghost" data-r="0">Fallada</button></span>');
      act.querySelectorAll('.rubric button').forEach(function (b) { b.addEventListener('click', function () { s.self = parseFloat(b.dataset.r); paint(q); save(); stats(); }); });
    }
    var firstAns = q.querySelector('.ans, .lbl');
    if (firstAns) firstAns.before(act); else q.appendChild(act);
    for (var n = act.nextElementSibling; n; n = n.nextElementSibling) n.classList.add('ans');
    act.querySelector('.chk').addEventListener('click', function () { if (kind !== 'open' && mode === 'exam') return; grade(q); });
    paint(q);
  });
  function score(q) {
    var s = st[q.dataset.i] || {}, pts = parseFloat(q.dataset.pts) || 1, kind = q.dataset.kind;
    if (kind === 'open') return s.self == null ? null : s.self * pts;
    var lis = [].slice.call(q.querySelectorAll('ol.opts li')), sel = s.sel || [];
    var ok = lis.map(function (li) { return li.classList.contains('ok'); });
    if (kind === 'single') { if (!sel.length) return 0; return ok[sel[0]] ? pts : 0; }
    var nOk = ok.filter(Boolean).length, nNo = ok.length - nOk, v = 0;
    sel.forEach(function (k) { v += ok[k] ? pts / nOk : -pts / nOk; });
    return Math.max(0, v);
  }
  function paint(q) {
    var s = st[q.dataset.i] || {}, pts = parseFloat(q.dataset.pts) || 1, kind = q.dataset.kind, chip = q.querySelector('.q-top .chip');
    q.querySelectorAll('ol.opts li').forEach(function (li, k) { var on = (s.sel || []).indexOf(k) >= 0; li.classList.toggle('sel', on); li.setAttribute('aria-checked', on ? 'true' : 'false'); });
    q.classList.toggle('revealed', !!s.done);
    q.classList.remove('full', 'partial', 'zero', 'todo');
    var v = s.done ? score(q) : null;
    if (s.done && v == null) { q.classList.add('todo'); chip.textContent = 'puntúate, sobre ' + fmt(pts); }
    else if (s.done) { q.classList.add(v >= pts - 1e-9 ? 'full' : v > 0 ? 'partial' : 'zero'); chip.textContent = fmt(v) + ' / ' + fmt(pts); }
    else chip.textContent = fmt(pts) + (pts === 1 ? ' punto' : ' puntos');
    q.querySelectorAll('.rubric button').forEach(function (b) { b.setAttribute('aria-pressed', s.self != null && parseFloat(b.dataset.r) === s.self ? 'true' : 'false'); });
  }
  function grade(q) { (st[q.dataset.i] = st[q.dataset.i] || {}).done = true; paint(q); save(); stats(); }
  function visible() { return Q.filter(function (q) { return !q.classList.contains('hide'); }); }
  function stats() {
    var vs = visible(), sc = 0, mx = 0, an = 0;
    vs.forEach(function (q) { var s = st[q.dataset.i] || {}, pts = parseFloat(q.dataset.pts) || 1; mx += pts;
      if ((s.sel && s.sel.length) || (s.text && s.text.trim()) || s.self != null) an++;
      if (s.done) { var v = score(q); if (v != null) sc += v; } });
    var pct = mx ? Math.max(0, Math.round(100 * sc / mx)) : 0; var se = document.getElementById('qz-score'); se.textContent = pct + '%'; se.title = fmt(sc) + ' de ' + fmt(mx) + ' puntos'; document.getElementById('qz-max').textContent = fmt(mx); grid();
    document.getElementById('qz-ans').textContent = an; document.getElementById('qz-n').textContent = vs.length;
  }
  function filter(onlyMissed) {
    Q.forEach(function (q) { var s = st[q.dataset.i] || {}, v = s.done ? score(q) : null, pts = parseFloat(q.dataset.pts) || 1;
      var inTest = inSet(q.dataset.test);
      q.classList.toggle('hide', !inTest || (onlyMissed && !(v != null && v < pts - 1e-9))); });
    sec.querySelectorAll('.test-head').forEach(function (t) { t.classList.toggle('hide', !inSet(t.id)); });
    stats(); page = 0; if (typeof show === 'function') show(0, false);
  }
  var page = 0;
  function pages() { return Q.filter(function (q) { return !q.classList.contains('hide'); }); }
  function show(n, scroll) {
    var ps = pages(); if (!ps.length) return; page = Math.max(0, Math.min(ps.length - 1, n));
    Q.forEach(function (q) { q.classList.toggle('offpage', q !== ps[page]); });
    var cq = ps[page];
    sec.querySelectorAll('.test-head').forEach(function (t) { t.classList.toggle('offpage', t.id !== cq.dataset.test); });
    var les = sec.querySelector('.lessons'); if (les) les.classList.toggle('offpage', page !== ps.length - 1);
    var pg = document.getElementById('qz-pager');
    if (!pg) { pg = document.createElement('div'); pg.id = 'qz-pager'; pg.className = 'qpager';
      pg.innerHTML = '<button type="button" class="qbtn ghost" id="qz-prev">← Anterior</button><span id="qz-pos"></span><button type="button" class="qbtn" id="qz-next">Siguiente →</button>';
      pg.querySelector('#qz-prev').onclick = function () { show(page - 1, true); };
      pg.querySelector('#qz-next').onclick = function () { if (page >= pages().length - 1) finish(); else show(page + 1, true); }; }
    cq.after(pg);
    document.getElementById('qz-pos').textContent = 'Pregunta ' + (page + 1) + ' de ' + ps.length;
    document.getElementById('qz-prev').disabled = page === 0;
    var nx = document.getElementById('qz-next'); nx.disabled = false; nx.textContent = page === ps.length - 1 ? 'Terminar ✓' : 'Siguiente →';
    grid();
    if (scroll) { var top = sec.querySelector('.toolbar'); window.scrollTo(0, sec.offsetTop + (top ? top.offsetTop : 0) - 60); }
  }
  function grid() {
    var g = document.getElementById('qz-grid'); if (!g) return; var ps = pages();
    if (g.children.length !== ps.length) { g.innerHTML = ''; ps.forEach(function (q, k) { var b = document.createElement('button'); b.type = 'button'; b.textContent = k + 1; b.onclick = function () { show(k, true); }; g.appendChild(b); }); }
    ps.forEach(function (q, k) { var b = g.children[k], s = st[q.dataset.i] || {};
      var answered = (s.sel && s.sel.length) || (s.text && s.text.trim()) || s.self != null;
      b.className = (k === page ? 'on ' : '') + (q.classList.contains('full') ? 'g-full' : q.classList.contains('partial') ? 'g-part' : q.classList.contains('zero') ? 'g-zero' : answered ? 'g-ans' : '');
      b.title = q.querySelector('.q-num').textContent + ': ' + (q.querySelector('.q-topic') || {}).textContent; });
  }
  document.addEventListener('keydown', function (e) {
    if (!document.body.classList.contains('view-quiz') || /input|textarea|select/i.test(e.target.tagName)) return;
    if (e.key === 'ArrowRight') show(page + 1, true); else if (e.key === 'ArrowLeft') show(page - 1, true);
  });
  function stopTimer() { clearInterval(tick); tick = null; }
  function startTimer() {
    if (mode !== 'exam' || tick || homeOn || !mins) return;
    tEnd = Date.now() + mins * 60 * 1000; var el = document.getElementById('qz-timer');
    tick = setInterval(function () { var r = Math.max(0, tEnd - Date.now()), m = Math.floor(r / 60000), sx = Math.floor(r / 1000) % 60;
      el.textContent = (m < 10 ? '0' : '') + m + ':' + (sx < 10 ? '0' : '') + sx; el.classList.toggle('low', r < 5 * 60 * 1000);
      if (r <= 0) { stopTimer(); finish(); } }, 500);
  }
  function setMode(m) {
    mode = m; sec.classList.toggle('exam', m === 'exam');
    document.querySelectorAll('#qz-mode button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.m === m ? 'true' : 'false'); });
    var t = document.getElementById('qz-timer'); t.hidden = m !== 'exam' || !mins; t.textContent = (mins < 10 ? '0' : '') + mins + ':00'; document.getElementById('qz-time').hidden = m !== 'exam'; t.classList.remove('low'); stopTimer(); save();
  }
  function gradeAll() { stopTimer(); visible().forEach(function (q) { (st[q.dataset.i] = st[q.dataset.i] || {}).done = true; paint(q); }); save(); stats(); }
  document.querySelectorAll('#qz-mode button').forEach(function (b) { b.addEventListener('click', function () { setMode(b.dataset.m); }); });
  var selT = document.getElementById('qz-test'); selT.value = test; if (selT.value !== test) { test = 'all'; selT.value = 'all'; }
  selT.addEventListener('change', function () { start(selT.value); });
  var selM = document.getElementById('qz-time'); selM.value = String(mins); if (selM.value !== String(mins)) { mins = 30; selM.value = '30'; }
  selM.addEventListener('change', function () { mins = parseInt(selM.value, 10); stopTimer(); setMode(mode); });
  var NAMES = {}; [].forEach.call(selT.options, function (o) { NAMES[o.value] = o.textContent; });
  function countIn(v) { var keep = test; test = v; var n = Q.filter(function (q) { return inSet(q.dataset.test); }).length; test = keep; return n; }
  function cls(p) { return p >= 70 ? 'good' : p >= 50 ? 'mid' : 'bad'; }
  function card(v) { var n = countIn(v); if (!n) return ''; var r = res[v];
    return '<button type="button" class="qh-card" data-t="' + v + '">' + (r ? '<span class="sc ' + cls(r.pct) + '">' + r.pct + '%</span>' : '') + '<b>' + NAMES[v] + '</b><span class="m">' + n + ' pregunta' + (n > 1 ? 's' : '') + (r ? ' · última ' + new Date(r.at).toLocaleDateString() : ' · sin hacer') + '</span></button>'; }
  var TOP = {}; sec.querySelectorAll('.test-head[data-top]').forEach(function (h) { TOP[h.id] = h.dataset.top.split(' '); });
  var TOPN = JSON.parse(sec.dataset.topn || '{}');
  var ALLTOP = Object.keys(TOPN).sort(function (a, b) { return (+a || 99) - (+b || 99); });
  function topicsOf(t) { return TOP[t] || []; }
  function isNewT(t) { return /^qz-n/.test(t || ''); }
  var pick = { src: ['real', 'new'], top: ALLTOP.slice() };
  try { var pp = JSON.parse(localStorage.getItem(KEY + '-pick') || 'null'); if (pp && pp.src && pp.top) pick = pp; } catch (e) {}
  function matchPick(t, p) { p = p || pick; return p.src.indexOf(isNewT(t) ? 'new' : 'real') >= 0 && topicsOf(t).some(function (x) { return p.top.indexOf(x) >= 0; }); }
  function pickLabel(p) { p = p || pick;
    var src = p.src.length === 2 ? 'Curso + nuevos' : p.src[0] === 'real' ? 'Material del curso' : 'Casos nuevos';
    var units = p.top.filter(function (x) { return /^\d+$/.test(x); }), extra = p.top.filter(function (x) { return !/^\d+$/.test(x); }).map(function (x) { return TOPN[x]; });
    var top = p.top.length === ALLTOP.length ? 'todo' : (units.length ? (units.length === 1 ? 'unidad ' : 'unidades ') + units.join(', ') : '') + (units.length && extra.length ? ' + ' : '') + extra.join(', ');
    return src + ': ' + top; }
  function savePick() { try { localStorage.setItem(KEY + '-pick', JSON.stringify(pick)); } catch (e) {} }
  function nPick(p) { return Q.filter(function (q) { return matchPick(q.dataset.test, p); }).length; }
  function chip(g, v, label, on, n) { return '<button type="button" class="qs-chip' + (on ? ' on' : '') + '" data-g="' + g + '" data-v="' + v + '" aria-pressed="' + on + '">' + label + (n != null ? ' <small>' + n + '</small>' : '') + '</button>'; }
  function renderHome() {
    var h = '';
    if (lastRes) h += '<div class="qh-result"><h3>Terminado: ' + lastRes.label + '</h3><span class="big">' + lastRes.pct + '%</span>' + lastRes.sc + ' de ' + lastRes.mx + ' puntos · ' + lastRes.full + ' completas, ' + lastRes.part + ' a medias, ' + lastRes.zero + ' falladas o en blanco' + (lastRes.todo ? ', ' + lastRes.todo + ' sin puntuar' : '') +
      '<div class="row"><button type="button" class="qbtn" data-act="review">Revisar respuestas</button>' + (lastRes.full < lastRes.n ? '<button type="button" class="qbtn ghost" data-act="missed">Repetir las falladas</button>' : '') + '<button type="button" class="qbtn ghost" data-act="again">Hacerlo otra vez</button></div></div>';
    var srcOnly = { src: pick.src, top: ALLTOP };
    h += '<div class="qs-panel"><p class="qh-sub">1 · Qué casos</p>' +
      '<div class="qs-row"><span class="qs-lab">Origen</span>' + chip('src', 'real', 'Material del curso', pick.src.indexOf('real') >= 0, nPick({ src: ['real'], top: ALLTOP })) + chip('src', 'new', 'Casos nuevos', pick.src.indexOf('new') >= 0, nPick({ src: ['new'], top: ALLTOP })) + '</div>' +
      '<div class="qs-row"><span class="qs-lab">Unidad</span>' + ALLTOP.map(function (t) { var n = nPick({ src: pick.src, top: [t] }); return n ? chip('top', t, TOPN[t], pick.top.indexOf(t) >= 0, n) : ''; }).join('') +
        '<button type="button" class="qs-link" data-all="1">Todas</button><button type="button" class="qs-link" data-all="0">Ninguna</button></div>' +
      '<p class="qh-sub">2 · Cómo</p><div class="qs-row"><span class="qs-lab">Modo</span>' + chip('mode', 'study', 'Estudio: corrige cada pregunta', mode === 'study') + chip('mode', 'exam', 'Examen: se corrige al final', mode === 'exam') + '</div>' +
      (mode === 'exam' ? '<div class="qs-row"><span class="qs-lab">Tiempo</span>' + [30, 45, 60, 90, 120, 0].map(function (m) { return chip('mins', m, m ? m + ' min' : 'Sin tiempo', mins === m); }).join('') + '</div>' : '') +
      '<button type="button" class="qbtn qs-start"' + (nPick() ? '' : ' disabled') + '>Empezar · ' + nPick() + ' preguntas</button> <span class="qs-sum">' + pickLabel() + '</span></div>';
    h += dash();
    var home = document.getElementById('qz-home'); home.innerHTML = h;
    home.querySelectorAll('.qs-chip').forEach(function (b) { b.onclick = function () { var g = b.dataset.g, v = b.dataset.v;
      if (g === 'mode') { setMode(v); } else if (g === 'mins') { mins = parseInt(v, 10); save(); setMode(mode); }
      else { var arr = pick[g], i = arr.indexOf(v); if (i >= 0) arr.splice(i, 1); else arr.push(v); savePick(); }
      renderHome(); }; });
    home.querySelectorAll('.qs-link').forEach(function (b) { b.onclick = function () { pick.top = b.dataset.all === '1' ? ALLTOP.slice() : []; savePick(); renderHome(); }; });
    home.querySelector('.qs-start').onclick = function () { lastRes = null; start('pick'); };
    var clr = home.querySelector('#qd-clear'); if (clr) clr.onclick = function () { if (confirm('¿Borrar todos los intentos guardados?')) { runs = []; res = {}; save(); renderHome(); } };
    home.querySelectorAll('[data-act]').forEach(function (b) { b.onclick = function () { var a = b.dataset.act; pick = lastRes.pick; savePick(); lastRes = null;
      if (a === 'review') { start('pick', true); } else if (a === 'again') { start('pick'); document.getElementById('qz-reset').click(); } else { start('pick', true); document.getElementById('qz-missed').click(); } }; });
  }
  function dash() {
    var real = Q.filter(function (q) { return !/^qz-n/.test(q.dataset.test); });
    var mast = Q.filter(function (q) { var s = st[q.dataset.i] || {}; if (!s.done) return false; var v = score(q); return v != null && v >= (parseFloat(q.dataset.pts) || 1) - 1e-9; }).length;
    var seen = Q.filter(function (q) { return (st[q.dataset.i] || {}).done; }).length;
    var avg = runs.length ? Math.round(runs.reduce(function (a, r) { return a + r.pct; }, 0) / runs.length) : 0;
    var best = runs.length ? Math.max.apply(null, runs.map(function (r) { return r.pct; })) : 0;
    var tiles = [['Intentos', runs.length], ['Media', runs.length ? avg + '%' : '–'], ['Mejor', runs.length ? best + '%' : '–'], ['Preguntas completas', mast + ' / ' + Q.length], ['Respondidas', seen + ' / ' + Q.length]];
    var h = '<p class="qh-sub">Tu progreso</p><div class="qd-tiles">' + tiles.map(function (t) { return '<div class="qd-tile"><span>' + t[0] + '</span><b>' + t[1] + '</b></div>'; }).join('') + '</div>';
    // per test: best and last, with the run history as dots
    var by = {}; runs.forEach(function (r) { (by[r.t] = by[r.t] || []).push(r); });
    var keys = Object.keys(by);
    if (keys.length) {
      h += '<div class="qd-bars">' + keys.map(function (k) { var rs = by[k], last = rs[rs.length - 1].pct, bst = Math.max.apply(null, rs.map(function (r) { return r.pct; }));
        return '<div class="qd-row"><span class="qd-name">' + (NAMES[k] || k) + '</span><span class="qd-bar"><i class="qd-best" style="width:' + bst + '%"></i><i class="qd-last ' + cls(last) + '" style="width:' + last + '%"></i></span><span class="qd-num">' + last + '% <small>mejor ' + bst + '%</small></span><span class="qd-dots">' +
          rs.slice(-8).map(function (r) { return '<i class="' + cls(r.pct) + '" title="' + new Date(r.at).toLocaleString() + ': ' + r.pct + '%"></i>'; }).join('') + '</span></div>'; }).join('') + '</div>';
      h += '<details class="qd-runs"><summary>Intentos anteriores (' + runs.length + ')</summary><table><thead><tr><th>Cuándo</th><th>Caso</th><th>Modo</th><th>Nota</th><th>Completas</th><th>Tiempo</th></tr></thead><tbody>' +
        runs.slice().reverse().slice(0, 50).map(function (r) { var d = new Date(r.at), m = Math.floor(r.dur / 60), sx = r.dur % 60;
          return '<tr><td>' + d.toLocaleDateString() + ' ' + d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) + '</td><td>' + (NAMES[r.t] || r.t) + '</td><td>' + (r.mode === 'exam' ? 'Examen' + (r.mins ? ' ' + r.mins + ' min' : '') : 'Estudio') + '</td><td class="' + cls(r.pct) + '"><b>' + r.pct + '%</b> (' + fmt(r.sc) + ' / ' + fmt(r.mx) + ')</td><td>' + r.f + ' / ' + r.n + '</td><td>' + m + ':' + (sx < 10 ? '0' : '') + sx + '</td></tr>'; }).join('') +
        '</tbody></table><button type="button" class="qbtn ghost" id="qd-clear">Borrar historial</button></details>';
    } else h += '<p class="qd-empty">Termina un caso para ver aquí tus notas: cada intento se guarda en este navegador.</p>';
    return h;
  }
  function goHome() { homeOn = true; stopTimer(); setMode(mode); sec.classList.add('home-on'); renderHome(); window.scrollTo(0, sec.offsetTop); }
  function start(v, keep) { var tb = sec.querySelector('.toolbar'); if (tb) tb.setAttribute('data-label', v === 'pick' ? pickLabel() : (NAMES[v] || '')); t0 = Date.now(); test = v; selT.value = v === 'pick' ? 'all' : v; homeOn = false; sec.classList.remove('home-on'); save(); filter(false); show(0, false); stopTimer(); setMode(mode); window.scrollTo(0, sec.offsetTop); }
  function finish() {
    gradeAll(); var vs = visible(), sc = 0, mx = 0, f = 0, p = 0, z = 0, td = 0;
    vs.forEach(function (q) { var pts = parseFloat(q.dataset.pts) || 1, v = score(q); mx += pts; if (v == null) { td++; return; } sc += v; if (v >= pts - 1e-9) f++; else if (v > 0) p++; else z++; });
    var pct = mx ? Math.max(0, Math.round(100 * sc / mx)) : 0;
    var lab = test === 'pick' ? pickLabel() : (NAMES[test] || test); res[lab] = { pct: pct, at: Date.now() }; runs.push({ t: lab, pct: pct, sc: Math.round(Math.max(0, sc) * 100) / 100, mx: mx, n: vs.length, f: f, mode: mode, mins: mode === 'exam' ? mins : 0, dur: t0 ? Math.round((Date.now() - t0) / 1000) : 0, at: Date.now() }); lastRes = { t: test, label: lab, pick: JSON.parse(JSON.stringify(pick)), pct: pct, sc: fmt(Math.max(0, sc)), mx: fmt(mx), full: f, part: p, zero: z, todo: td, n: vs.length }; save(); goHome();
  }
  document.getElementById('qz-home-btn').addEventListener('click', function () { lastRes = null; goHome(); });
  ['qz-toc-home', 'qz-toc-dash'].forEach(function (id) { var a = document.getElementById(id); if (a) a.addEventListener('click', function (e) { e.preventDefault(); lastRes = null; goHome(); if (id === 'qz-toc-dash') { var d = document.querySelector('#qz-home .qd-tiles'); if (d) window.scrollTo(0, d.getBoundingClientRect().top + window.scrollY - 90); } }); });
  document.getElementById('qz-grade').addEventListener('click', gradeAll);
  document.getElementById('qz-missed').addEventListener('click', function () {
    var miss = visible().filter(function (q) { var s = st[q.dataset.i] || {}, v = s.done ? score(q) : null; return v != null && v < (parseFloat(q.dataset.pts) || 1) - 1e-9; });
    miss.forEach(function (q) { st[q.dataset.i] = {}; var ta = q.querySelector('textarea'); if (ta) ta.value = ''; paint(q); });
    save(); filter(false); Q.forEach(function (q) { if (miss.indexOf(q) < 0) q.classList.add('hide'); }); stats(); show(0, true);
  });
  document.getElementById('qz-reset').addEventListener('click', function () {
    visible().forEach(function (q) { st[q.dataset.i] = {}; var ta = q.querySelector('textarea'); if (ta) ta.value = ''; paint(q); }); save(); setMode(mode); filter(false);
  });
  setMode(mode); filter(false); goHome();
})();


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