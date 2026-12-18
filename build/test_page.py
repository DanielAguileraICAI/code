"""Test the built page in headless Chrome: JS errors, the views, sidebar coverage, anchors, ids, the practice bank and the
final simulation (file://), then the real routes over http (folder pages, 404.html, Back and Forward, the EN/ES link).

    python3 build/test_page.py [path/to/index.html]

Injects a probe script into a temporary copy, runs Chrome with --dump-dom and reads the probe's JSON report back.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PROBE_HEAD = """<script>window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message)+' @'+(e.lineno||''));});
try{localStorage.clear();localStorage.setItem('codeq-state-v1','{"0":{"sel":[0]}}');localStorage.setItem('codeq-state-v1-runs','[]');
localStorage.setItem('codeq-v2-cfg','{"src":["sheet"],"units":["3"],"only":"wrong","mode":"exam","n":"20","order":"set","mins":45,"cs":"qz-n01"}');}catch(e){}</script>"""

PROBE = r"""<script>
(function(){
var R={errors:[],fail:[],info:{}};
function F(m){R.fail.push(m);}
function vis(el){return !!(el && (el.offsetParent || el.getClientRects().length));}
function run(){
 try{
  var ids={}; document.querySelectorAll('[id]').forEach(function(e){ids[e.id]=(ids[e.id]||0)+1;});
  var dup=Object.keys(ids).filter(function(k){return ids[k]>1;}); if(dup.length) F('duplicate ids: '+dup.slice(0,10).join(', '));
  var bad=[]; document.querySelectorAll('a[href^="#"]').forEach(function(a){var id=a.getAttribute('href').slice(1); if(id && !document.getElementById(id)) bad.push(id);});
  if(bad.length) F('broken anchors: '+bad.slice(0,15).join(', '));
  var nav=document.getElementById('toc-nav');
  var miss=[]; document.querySelectorAll('main section.part .chapter-h[id], main section.part .step[id], main section.part h2.unit-h[id]').forEach(function(h){
    if(!nav.querySelector('a[href="#'+h.id+'"]')) miss.push(h.id);});
  if(miss.length) F('headings missing from sidebar: '+miss.slice(0,15).join(', '));
  var smiss=[]; document.querySelectorAll('#cheat-summary .sm-unit[id]').forEach(function(h){ if(!nav.querySelector('a[href="#'+h.id+'"]')) smiss.push(h.id);});
  if(smiss.length) F('summary units missing from sidebar: '+smiss.join(', '));
  R.info.units=document.querySelectorAll('main section.part').length;
  R.info.chapters=document.querySelectorAll('main section.part .chapter-h').length;
  R.info.steps=document.querySelectorAll('main section.part .step').length;
  R.info.svgs=document.querySelectorAll('svg').length;
  R.info.summaryCards=document.querySelectorAll('#cheat-summary .sm-card').length;
  R.info.glanceCards=document.querySelectorAll('.gl-card').length;
  R.info.cases=document.querySelectorAll('#cheat-quiz .test-head').length;
  R.info.questions=document.querySelectorAll('#cheat-quiz article.q').length;
  // svg markers resolve
  var badm=[]; document.querySelectorAll('[marker-end],[marker-start]').forEach(function(p){var m=(p.getAttribute('marker-end')||p.getAttribute('marker-start')).match(/#([^)]+)/); if(m && !document.getElementById(m[1])) badm.push(m[1]);});
  if(badm.length) F('missing markers: '+badm.slice(0,5).join(', '));
  var sw=document.getElementById('view-switch'); var bt=function(v){return sw.querySelector('button[data-view="'+v+'"]');};
  // theory
  bt('key').click();
  if(!document.body.classList.contains('view-key')) F('theory view class not set');
  var p1=document.querySelector('main section.part'); if(p1 && !vis(p1)) F('theory: units not visible');
  if(vis(document.getElementById('cheat-summary'))) F('theory: summary visible');
  // folds: every step folds its detail behind closed "+" blocks; a link to something inside one opens it
  var folds=document.querySelectorAll('main section.part details.fold'); if(folds.length<150) F('theory: only '+folds.length+' folds');
  if([].some.call(folds,function(d){return d.open;})) F('theory: a fold starts open');
  var stp=document.querySelectorAll('main section.part .step:not([id$="-ex"])'); var vk=[].filter.call(stp,function(x){return !x.querySelector(':scope > .kp');}); if(vk.length) F('theory: a step without its claim: '+vk[0].id);
  var inF=document.querySelector('main section.part details.fold figure[id]');
  if(!inF) F('theory: no figure inside a fold'); else { var fd=inF.closest('details.fold'); if(inF.checkVisibility({contentVisibilityAuto:true})) F('theory: a folded figure is visible'); 
    var lk=document.createElement('a'); lk.href='#'+inF.id; lk.className='probe-fold'; document.body.appendChild(lk); lk.click(); lk.remove();
    if(!fd.open) F('theory: a link into a fold did not open it'); else if(!inF.checkVisibility({contentVisibilityAuto:true})) F('theory: the folded figure is not visible after the jump'); fd.open=false; }
  var stc=document.querySelector('main section.part details.fold > summary'); if(stc && getComputedStyle(stc).fontStyle==='italic') F('theory: italic fold label');
  if(vis(document.getElementById('cheat-quiz'))) F('theory: practice visible');
  var tocUnits=[].filter.call(nav.querySelectorAll(':scope > h2'),vis).length; R.info.tocUnitsVisibleTheory=tocUnits;
  if(p1 && !tocUnits) F('theory: no unit groups visible in sidebar');
  var more=document.querySelector('.more-link'); if(more){ more.click(); var st=more.closest('.step'); if(st && !st.classList.contains('open-more')) F('see more did not open'); more.click(); }
  // summary
  bt('summary').click();
  if(!document.body.classList.contains('view-summary')) F('summary view class not set');
  if(!vis(document.getElementById('cheat-summary'))) F('summary not visible');
  if(p1 && vis(p1)) F('summary: theory still visible');
  if(!vis(nav.querySelector('.cheat-toc.csm'))) F('summary: summary contents not visible');
  // "See example" on the BCG slide: the button shows the worked-example layer and flips its label; a second click undoes both
  var bc=[].filter.call(document.querySelectorAll('#sm-tools .sm-card.tool'),function(c){return c.querySelector('svg g.tex') && /BCG/.test(c.querySelector('h4').textContent);})[0];
  if(!bc) F('see example: no BCG tool slide with an example layer');
  else { if(window.__smShow) window.__smShow(bc);
   var xb=bc.querySelector('.tex-b'), gx=bc.querySelector('svg g.tex');
   if(!xb) F('see example: the BCG slide has no button');
   else { var l0=xb.textContent; if(getComputedStyle(gx).display!=='none') F('see example: layer visible before the click');
    xb.click(); if(getComputedStyle(gx).display==='none') F('see example: layer still hidden after the click');
    if(xb.textContent===l0 || xb.textContent!==xb.dataset.hide) F('see example: label did not flip');
    xb.click(); if(getComputedStyle(gx).display!=='none' || xb.textContent!==l0) F('see example: second click did not hide it'); } }
  var nb=[].filter.call(document.querySelectorAll('#cheat-summary .tex-b'),function(b){var c=b.closest('.sm-card'); return !(c && c.querySelector('svg g.tex'));}).length;
  if(nb) F('see example: '+nb+' buttons without an example layer');
  R.info.exampleButtons=document.querySelectorAll('#cheat-summary .tex-b').length;
  // a summary ↗ link goes back to theory
  bt('summary').click();
  var up=document.querySelector('#cheat-summary .sm-card h4 a'); if(up){ up.click(); if(!document.body.classList.contains('view-key')) F('summary ↗ link did not switch to theory'); }
  // toc toggle
  var tt=document.getElementById('toc-toggle'); var before=document.body.classList.contains('toc-hidden'); tt.click(); if(document.body.classList.contains('toc-hidden')===before) F('toc toggle did nothing'); tt.click();
 }catch(e){ F('probe exception: '+e.message); }
 setTimeout(function(){ practice(function(){ setTimeout(phase2, 50); }); }, 50);
}
// ---- practice: runs like the SPF bank (blank every time, scores only), the answer key, help and back, results, progress,
//      whole-case runs, the landing link and the final simulation (short timers through window.__final.start) ----
function practice(next){
 var sec=document.getElementById('cheat-quiz'), sw=document.getElementById('view-switch'), nav=document.getElementById('toc-nav');
 var bt=function(v){return sw.querySelector('button[data-view="'+v+'"]');};
 var B=window.__bank, FN=window.__final, P={no:false};
 window.confirm=function(){ return !P.no; };
 function shown(){ return [].filter.call(sec.querySelectorAll('article.q'),vis); }
 function art(k){ return [].filter.call(sec.querySelectorAll('article.q'),function(a){return a.dataset.key===k;})[0]; }
 function LS(){ var o={}; for(var i=0;i<localStorage.length;i++){ var k=localStorage.key(i); o[k]=localStorage.getItem(k);} return o; }
 function hist(){ return JSON.parse(localStorage.getItem('codeq-v2-hist')||'{}'); }
 function runs(){ return JSON.parse(localStorage.getItem('codeq-state-v1-runs')||'[]'); }
 function L(li){ return li.querySelector('.L').textContent.trim(); }
 var steps=[], si=0;
 function add(name, wait, f){ steps.push({n:name, w:wait, f:f}); }
 function go(){ if(si>=steps.length){ bt('key').click(); return next(); } var s=steps[si++];
   try{ if(s.f()===false){ bt('key').click(); return next(); } }catch(e){ F('practice, '+s.n+': exception '+e.message); bt('key').click(); return next(); }
   setTimeout(go, s.w); }

 add('setup', 0, function(){
  bt('quiz').click();
  if(!B||!FN){ F('practice: the bank hooks are missing'); return false; }
  if(!vis(sec)) F('practice not visible');
  if(localStorage.getItem('codeq-state-v1')!==null) F('practice: the old saved answers were not dropped');
  if(localStorage.getItem('codeq-state-v1-runs')!=='[]') F('practice: the old run history was dropped');
  var home=document.getElementById('qz-home');
  if(!vis(home) || !home.querySelector('.qs-start')){ F('practice: no setup screen'); return false; }
  if(vis(sec.querySelector('.run-bar'))) F('practice: the run bar shows on the setup screen');
  if(home.querySelectorAll('.qs-how li').length!==3) F('practice: the setup does not explain a run in 3 lines');
  var g=function(n){return home.querySelectorAll('.qs-chip[data-g="'+n+'"]').length;};
  ['types:2','only:2','mode:2','n:0','order:0'].forEach(function(x){ x=x.split(':'); if(g(x[0])!==+x[1]) F('practice: the setup has '+g(x[0])+' '+x[0]+' chips, expected '+x[1]); });
  if(!g('units')) F('practice: no unit chips');
  // the case selector: one card per case and per question bank, nothing selected, the filters collapsed and empty
  var heads=sec.querySelectorAll('.test-head'), cards=home.querySelectorAll('.qs-card'), cc=home.querySelectorAll('.qs-cards:not(.qs-banks) .qs-card');
  if(cards.length!==heads.length) F('practice: '+cards.length+' case cards for '+heads.length+' cases and banks');
  if(cc.length<10) F('practice: only '+cc.length+' case cards');
  if(home.querySelectorAll('.qs-banks .qs-card').length!==3) F('practice: expected 3 question-bank cards');
  if(home.querySelector('.qs-card.on')) F('practice: a case starts selected (the old saved case came back?)');
  [].forEach.call(cc,function(c){ if(!c.querySelector('.qc-brief').textContent.trim()||!c.querySelector('.qc-ask').textContent.trim()||c.querySelectorAll('.qc-tags span').length<2||!c.querySelector('.qc-type'))
    F('practice: the card of '+c.dataset.cs+' lacks its type, briefing, key question or tags'); });
  var fd=home.querySelector('details.qs-filt'); if(!fd) F('practice: no filters'); else if(fd.open) F('practice: the filters start open');
  if(home.querySelector('.qs-chip.on[data-g="types"], .qs-chip.on[data-g="units"], .qs-chip.on[data-g="only"]')) F('practice: a filter starts selected (the old saved filters came back?)');
  if(home.querySelector('#qs-case, .qs-link, .qs-chip[data-g="src"]')) F('practice: the old source chips, case dropdown or All/None links are still there');
  if(!home.querySelector('.qs-chip.on[data-g="mode"][data-v="exam"]')) F('practice: the mode saved by the old setup was not kept');
  if(!home.querySelector('.qs-final')) F('practice: no final simulation button on the setup');
  var qs=sec.querySelectorAll('article.q'); R.info.sheetQuestions=sec.querySelectorAll('article.q[data-key^="qz-sheet|"]').length;
  if(R.info.sheetQuestions<50) F('practice: only '+R.info.sheetQuestions+' study sheet questions');
  var unl=[].filter.call(qs,function(a){ return !a.dataset.ref || !document.getElementById(a.dataset.ref); }); if(unl.length) F('practice: '+unl.length+' questions without a theory step, e.g. '+unl[0].dataset.key);
  R.info.practiceStart=home.querySelector('.qs-start').textContent;
 });

 add('mixed run and a type filter', 0, function(){
  // no case and no filter: Start runs a whole case picked at random; size and order do not apply
  B.cfg({cs:'', types:[], units:[], only:[], mode:'study', n:'10', order:'shuffle'});
  var home=document.getElementById('qz-home'), st=home.querySelector('.qs-start');
  if(st.disabled||!/al azar|random/.test(st.textContent)) F('practice: with nothing chosen, Start does not offer a random case: '+st.textContent);
  if(home.querySelector('.qs-chip[data-g="n"]')||home.querySelector('.qs-chip[data-g="order"]')) F('practice: a random case still shows size or order');
  st.click(); var s=B.state(); if(!s.run||!(s.run.n>0&&s.run.n<=15)) F('practice: a random whole case did not start '+JSON.stringify(s.run));
  document.getElementById('qz-exit').click(); if(B.state().run) F('practice: exit did not leave the random case');
  // the type filter, through the chip in the collapsed filters: written answers only, from every case
  home=document.getElementById('qz-home'); home.querySelector('details.qs-filt > summary').click();
  home.querySelector('.qs-chip[data-g="types"][data-v="open"]').click();
  home=document.getElementById('qz-home');
  if(!home.querySelector('details.qs-filt').open) F('practice: the filters closed after choosing one');
  if(!home.querySelector('.qs-chip.on[data-g="types"][data-v="open"]')) F('practice: the type chip did not turn on');
  home.querySelector('.qs-start').click(); s=B.state();
  if(!s.run||s.run.n!==10) F('practice: a filtered run of 10 did not start '+JSON.stringify(s.run));
  else { var ks=s.run.keys.map(art); if(ks.some(function(a){return a.dataset.kind!=='open';})) F('practice: the type filter let a choice question through');
    var ts={}; ks.forEach(function(a){ts[a.dataset.test]=1;}); R.info.filteredRunCases=Object.keys(ts).length; }
  document.getElementById('qz-exit').click();
  B.cfg({types:[]});
 });

 add('study answers on the click', 400, function(){
  // study mode: a one-answer pick reveals at once; with several answers a click only ticks or unticks (accent colour)
  // and "Check answer" marks it: right ticks green, wrong ticks red, missed right options amber
  var all=[].slice.call(sec.querySelectorAll('article.q'));
  var mq=all.filter(function(a){ return a.dataset.kind==='multiple' && a.querySelectorAll('ol.opts li.ok').length>=2 && a.querySelector('ol.opts li:not(.ok)'); })[0];
  var sq=all.filter(function(a){ return a.dataset.kind==='single' && (!mq || a.dataset.test===mq.dataset.test); })[0];
  if(!sq){ F('practice: no one-answer question to test'); return false; }
  var inCase=all.filter(function(a){return a.dataset.test===sq.dataset.test;});
  B.cfg({cs:sq.dataset.test, types:[], units:[], only:[], mode:'study'});
  B.start();
  var s=B.state(); if(!s.run||s.run.mode!=='study'){ F('practice: no study run for the click test '+JSON.stringify(s.run)); return false; }
  var bg=function(li){ return getComputedStyle(li).backgroundColor; }, RED='rgb(249, 230, 230)', GREEN='rgb(229, 244, 236)', AMBER='rgb(255, 244, 220)';
  if(mq){ B.show(s.run.keys.indexOf(mq.dataset.key));   // the bank has no several-answer question today; this part runs once one is added
    var oks=[].slice.call(mq.querySelectorAll('ol.opts li.ok')), bad=mq.querySelector('ol.opts li:not(.ok)');
    bad.click();
    if(mq.classList.contains('revealed')) F('practice: a tick finished a several-answer question');
    if(!bad.classList.contains('sel')) F('practice: a click did not tick a several-answer option');
    if(bg(bad)===RED||bg(bad)===GREEN) F('practice: a tick is coloured before Check answer: '+bg(bad));
    if(mq.querySelector('.qkey .qk-v')) F('practice: a several-answer verdict shows before Check answer');
    bad.click(); if(bad.classList.contains('sel')) F('practice: a second click did not untick');
    oks[0].click();
    if(bg(oks[0])===GREEN||mq.classList.contains('revealed')) F('practice: a right tick is marked before Check answer');
    mq.querySelector('.chk').click();
    if(!mq.classList.contains('revealed')) F('practice: Check answer did not mark a several-answer question');
    if(bg(oks[0])!==GREEN) F('practice: a right tick is not green after Check answer: '+bg(oks[0]));
    if(bg(oks[1])!==AMBER) F('practice: a missed right option is not amber: '+bg(oks[1]));
    var mv=mq.querySelector('.qkey .qk-v'); if(!mv||!mv.classList.contains('qk-part')) F('practice: one right tick of several is not "partly right": '+(mv&&mv.className));
    else if(getComputedStyle(mv).color!=='rgb(154, 91, 0)') F('practice: the partly-right verdict is not amber: '+getComputedStyle(mv).color);
    bad.click(); if(bad.classList.contains('sel')) F('practice: a marked question took another tick'); }
  B.show(s.run.keys.indexOf(sq.dataset.key)); if(shown()[0]!==sq) F("practice: could not show the one-answer question"); var w=sq.querySelector('ol.opts li:not(.ok)'), ok=sq.querySelector('ol.opts li.ok');
  if(sq.classList.contains('revealed')) F('practice: a one-answer question is revealed before any pick');
  w.click();
  if(!sq.classList.contains('revealed')) F('practice: a one-answer pick did not reveal at once');
  var v=sq.querySelector('.qkey .qk-v'); if(!v||!v.classList.contains('qk-zero')) F('practice: a wrong one-answer pick did not get a wrong verdict at once');
  if(bg(w)!==RED) F('practice: a wrong one-answer pick is not red: '+bg(w));
  if(bg(ok)==='rgba(0, 0, 0, 0)'||bg(ok)==='rgb(255, 255, 255)') F('practice: the right option is not shown green after a wrong pick: '+bg(ok));
  var ans=sq.querySelector('.ans'); if(ans&&!vis(ans)) F('practice: the explanation does not open on the pick');
  ok.click(); if(ok.classList.contains('sel')) F('practice: a revealed question took a second pick');
  R.info.instant={multi:mq&&mq.dataset.key, single:sq.dataset.key};
  document.getElementById('qz-exit').click();
  B.cfg({cs:''});
 });

 add('study run', 700, function(){
  // a question bank as a card: size and order apply to it (10 shuffled study-sheet questions)
  B.cfg({cs:'', types:[], units:[], only:[], mode:'study', n:'10', order:'shuffle'});
  document.querySelector('#qz-home .qs-card[data-cs="qz-sheet"]').click();
  if(!document.querySelector('#qz-home .qs-card.on[data-cs="qz-sheet"]')) F('practice: clicking the study-sheet card did not select it');
  if(document.querySelector('#qz-home .qs-whole')) F('practice: a question bank was taken for a whole case');
  document.querySelector('#qz-home .qs-start').click();
  var s=B.state(); if(!s.run||s.run.n!==10||s.run.mode!=='study'){ F('practice: a study run of 10 did not start '+JSON.stringify(s.run)); return false; }
  P.keys=s.run.keys.slice();
  if(!vis(sec.querySelector('.run-bar'))) F('practice: no run bar during a run');
  if(document.getElementById('qz-n').textContent!=='10') F('practice: the run bar does not count 10 questions');
  { const tm=document.getElementById('qz-timer');   // a study run: the total counts up from 00:00, no countdown
    if(tm.hidden || !/^0[0-2]:\d\d$/.test(tm.textContent)) F('practice: a study run shows no elapsed total ('+tm.textContent+')'); }
  var sh=shown(); if(sh.length!==1) F('practice: expected 1 question on screen, got '+sh.length);
  var q=sh[0], ans=q.querySelector('.ans');
  if(ans && vis(ans)) F('practice: answer visible before checking');
  if(vis(q.querySelector('.qkey'))) F('practice: key visible before checking');
  var no=q.querySelector('ol.opts li:not(.ok)'), ok=q.querySelector('ol.opts li.ok');
  no.click(); q.querySelector('.qbtn.chk').click();
  if(!q.classList.contains('revealed')) F('practice: check did not reveal');
  var v=q.querySelector('.qkey .qk-v');
  if(!v || !v.classList.contains('qk-zero')) F('practice: a wrong pick did not get a wrong verdict');
  else if(v.textContent.indexOf(' '+L(no))<0 || v.textContent.indexOf(' '+L(ok))<0) F('practice: the verdict does not name the pick and the answer: '+v.textContent);
  if(!no.classList.contains('sel')) F('practice: the wrong pick is not marked');
  var src=q.querySelector('.qk-src'); if(!vis(src) || !src.querySelector('a.qref')) F('practice: no source line with a theory link after checking');
  if(ans && !vis(ans)) F('practice: explanation not visible after checking');
  R.info.verdictWrong=v&&v.textContent; R.info.sourceLine=src&&src.textContent;
  if(localStorage.getItem('codeq-v2-hist')) F('practice: history written before the run was submitted');
  document.getElementById('qz-next').click();
  var q2=shown()[0]; if(q2===q) F('practice: next did not move');
  q2.querySelector('ol.opts li.ok').click(); q2.querySelector('.qbtn.chk').click();
  var v2=q2.querySelector('.qkey .qk-v'); if(!v2||!v2.classList.contains('qk-full')) F('practice: a right pick did not get a right verdict');
  R.info.verdictRight=v2&&v2.textContent;
  document.getElementById('qz-grid').children[2].click();
  var q3=shown()[0]; P.q3=q3; var hb=q3.querySelector('.qhelp');
  if(!hb||!vis(hb)){ F('practice: no help button'); return false; }
  var box=q3.querySelector('.qhelp-box'); if(vis(box)) F('practice: help visible before asking');
  hb.click(); if(!vis(box)) F('practice: help did not open');
  if(B.state().run.hints!==1) F('practice: the hint was not counted');
  P.ref=q3.dataset.ref; box.querySelector('a.qref').click();
  if(!document.body.classList.contains('view-key')) F('practice: the theory link did not open the theory view');
 });

 add('back from the theory', 300, function(){
  var t=document.getElementById(P.ref); if(!t) F('practice: help links a missing step '+P.ref);
  else { var y=t.getBoundingClientRect().top; R.info.hintTargetTop=Math.round(y); R.info.hintRef=P.ref; R.info.hintRoom=Math.round(document.documentElement.scrollHeight-scrollY-innerHeight); if(y<0||y>300) F('practice: the theory jump did not land on the step (top '+Math.round(y)+')'); }
  var back=document.getElementById('qz-back'); if(!vis(back)){ F('practice: no back-to-run button in the theory'); return false; }
  R.info.backButton=back.textContent;
  if(back.textContent.indexOf(' 3 ')<0||back.textContent.indexOf(' 10')<0) F('practice: the back button does not name question 3 of 10: '+back.textContent);
  back.click();
 });

 add('results and re-run', 0, function(){
  if(!document.body.classList.contains('view-quiz')) F('practice: back did not return to practice');
  if(B.state().run.page!==2 || shown()[0]!==P.q3) F('practice: back did not return to question 3');
  if(vis(document.getElementById('qz-back'))) F('practice: back button still visible in practice');
  document.getElementById('qz-submit').click();
  var s=B.state(); if(s.run||!s.last){ F('practice: submit did not end the run'); return false; }
  if(s.last.hints!==1) F('practice: results count '+s.last.hints+' hints, expected 1');
  var res=document.getElementById('qz-result'); if(!vis(res)){ F('practice: no results after submitting'); return false; }
  if(!res.querySelector('.big')) F('practice: results have no percentage'); if(!res.querySelector('.qh-bd > div')) F('practice: results have no unit bars');
  ['review','missed','again','new'].forEach(function(a){ if(!res.querySelector('[data-act="'+a+'"]')) F('practice: results lack the '+a+' button'); });
  R.info.studyRun=s.last.pct+'%';
  var h=hist(), hk=Object.keys(h); if(hk.length!==10) F('practice: history has '+hk.length+' questions after a run of 10');
  if(!h[P.keys[0]] || h[P.keys[0]].tries!==1 || h[P.keys[0]].last!=='zero') F('practice: history of the wrong answer is off '+JSON.stringify(h[P.keys[0]]));
  if(!h[P.keys[1]] || h[P.keys[1]].right!==1) F('practice: history of the right answer is off');
  if(runs().length!==1) F('practice: the run was not added to the run history');
  if(/"sel"|"text"|"self"/.test(JSON.stringify(LS()))) F('practice: answers were saved in localStorage');
  var tiles=document.querySelectorAll('#qz-home .qd-tile'); if(tiles.length!==5) F('practice: progress has '+tiles.length+' tiles');
  if(!document.querySelector('#qz-home .qm-list li')) F('practice: no "questions you miss most" list');
  if(document.querySelectorAll('#qz-home .qd-runs tbody tr').length!==1) F('practice: the previous-runs table does not show the run');
  res.querySelector('[data-act="again"]').click();
  s=B.state(); if(!s.run||s.run.keys.join()!==P.keys.join()) F('practice: "same questions again" did not repeat the run');
  if(s.answers!==0 || sec.querySelector('article.q.revealed:not(.hide)') || sec.querySelector('article.q:not(.hide) li.sel')) F('practice: a re-run did not start blank');
  document.getElementById('qz-exit').click();
  if(B.state().run) F('practice: exit did not leave the run');
  if(runs().length!==1) F('practice: an exited run was counted');
 });

 add('whole case, exam mode', 0, function(){
  var cs=FN.cases(); if(!cs.length){ F('practice: no case is long enough for a whole-case run'); return false; }
  P.cs=cs[0];
  var inCase=[].filter.call(sec.querySelectorAll('article.q'),function(a){return a.dataset.test===P.cs;});
  B.cfg({cs:'', types:[], units:[], only:[], mode:'exam', mins:30});
  var card=function(){ return document.querySelector('#qz-home .qs-card[data-cs="'+P.cs+'"]'); };
  card().click(); card().click();
  if(document.querySelector('#qz-home .qs-card.on')) F('practice: a second click did not deselect the case');
  card().click();
  if(!card().classList.contains('on')||document.querySelectorAll('#qz-home .qs-card.on').length!==1) F('practice: clicking a case card did not select it alone');
  if(!document.querySelector('#qz-home .qs-whole')) F('practice: choosing a case does not switch to a whole-case run');
  if(document.querySelector('#qz-home .qs-chip[data-g="n"], #qz-home .qs-chip[data-g="order"]')||!vis(document.querySelector('#qz-home .qs-wnote'))) F('practice: a whole case still shows size and order, or no note');
  // a filter applies inside the chosen case: the case's written answers only, then back to the whole case
  B.cfg({types:['open'], n:'all'}); var su=B.setup(), nOpen=inCase.filter(function(a){return a.dataset.kind==='open';}).length;
  if(su.whole||su.n!==nOpen) F('practice: the type filter inside a case gives '+JSON.stringify(su)+' for '+nOpen+' written answers');
  B.cfg({types:[], n:'10'}); if(!B.setup().whole) F('practice: removing the filter did not bring back the whole case');
  document.querySelector('#qz-home .qs-start').click();
  var s=B.state(); if(!s.run||s.run.n!==inCase.length||s.run.keys.join()!==inCase.map(function(a){return a.dataset.key;}).join()) F('practice: the whole-case run is not the case in order');
  if(s.run.mode!=='exam') F('practice: exam mode not set');
  if(document.getElementById('qz-timer').hidden) F('practice: an exam run shows no timer');
  var head=document.getElementById(P.cs); if(!vis(head)||!vis(head.querySelector('details.case-st'))) F('practice: the case statement is not visible in a whole-case run');
  var open=inCase.filter(function(a){return a.dataset.kind==='open';})[0], mc=inCase.filter(function(a){return a.dataset.kind!=='open';})[0];
  if(open){ B.show(inCase.indexOf(open)); var ta=open.querySelector('textarea'); ta.value='PROBE ANSWER TEXT'; ta.dispatchEvent(new Event('input'));
    if(vis(open.querySelector('.qbtn.chk'))) F('practice: exam mode offers the model answer before submitting'); }
  if(mc){ B.show(inCase.indexOf(mc)); mc.querySelector('ol.opts li').click(); mc.querySelector('.qbtn.chk').click(); if(mc.classList.contains('revealed')) F('practice: exam mode revealed a key before submitting'); }
  document.getElementById('qz-submit').click();
  s=B.state();
  if(open){ if(!s.run||!s.run.marking){ F('practice: a written answer did not ask for self-marking'); return false; }
    if(shown()[0]!==open) F('practice: marking did not open the written answer');
    if(!vis(open.querySelector('.ans'))) F('practice: the model answer is not shown for marking');
    if(!vis(open.querySelector('.qmark'))) F('practice: no self-mark buttons');
    if(!vis(head)) F('practice: the case statement is hidden while marking');
    open.querySelector('.qmark button[data-r="0.5"]').click();
    document.getElementById('qz-submit').click(); s=B.state(); }
  if(s.run||!s.last){ F('practice: the whole-case run did not end'); return false; }
  R.info.caseRun=s.last.pct+'% of '+s.last.n+' questions';
  if(runs().length!==2) F('practice: the case run was not added');
  if(JSON.stringify(LS()).indexOf('PROBE ANSWER TEXT')>=0) F('practice: a written answer was saved');
  document.querySelector('#qz-result [data-act="review"]').click();
  s=B.state(); if(!s.run||!s.run.review) F('practice: review did not open');
  if(mc){ B.show(inCase.indexOf(mc)); var lis=mc.querySelectorAll('ol.opts li'), before=[].map.call(lis,function(l){return l.classList.contains('sel');}).join();
    lis[lis.length-1].click(); lis[0].click(); if([].map.call(lis,function(l){return l.classList.contains('sel');}).join()!==before) F('practice: answers can change in review');
    if(!vis(mc.querySelector('.qkey'))) F('practice: review shows no key'); }
  if(open && !open.querySelector('textarea').readOnly) F('practice: written answer editable in review');
  document.getElementById('qz-exit').click(); if(B.state().run||!vis(document.getElementById('qz-result'))) F('practice: leaving the review did not return to the results');
  B.cfg({cs:'', mode:'study'});
 });

 add('sidebar case link', 0, function(){
  var cl=nav.querySelector('a.qz-case-link'); if(!cl){ F('practice: no case links in the sidebar'); return; }
  cl.click(); var s=B.state(), n=[].filter.call(sec.querySelectorAll('article.q'),function(a){return a.dataset.test===cl.dataset.case;}).length;
  if(!s.run || s.run.n!==n || s.run.keys.some(function(k){ return art(k).dataset.test!==cl.dataset.case; })) F('practice: the sidebar case link did not start that case');
  document.getElementById('qz-exit').click();
 });

 add('final simulation, the case', 2500, function(){
  bt('key').click();
  var lf=document.querySelector('nav.land .lc-qz .lc-fin'); if(!lf) F('practice: the landing card has no final-simulation link');
  else { lf.click(); if(!document.body.classList.contains('view-quiz')||!document.body.classList.contains('pq-final')) F('practice: the landing link did not open the final simulation'); }
  var fs=document.getElementById('fs-home'); if(!vis(fs)) F('practice: the final simulation page is not visible');
  if(vis(document.getElementById('qz-home'))) F('practice: the bank setup shows on the final simulation page');
  if(!fs.querySelector('.fs-start')) F('practice: no start button for the final simulation');
  if(!document.getElementById('qz-toc-final')) F('practice: no final simulation link in the sidebar');
  P.runsBefore=runs().length; P.histBefore=localStorage.getItem('codeq-v2-hist');
  if(!FN.start({mins2:0.02})){ F('practice: the final simulation did not start'); return false; }
  var s=B.state(), f=FN.state(); P.fcs=f.cs;
  if(!s.run||s.run.sim!==2||s.run.mode!=='exam'){ F('practice: the simulation is not one timed case in exam mode: '+JSON.stringify(s.run)); return false; }
  if(vis(document.getElementById('qz-back'))) F('practice: back button visible in the simulation');
  if(vis(shown()[0].querySelector('.qhelp'))) F('practice: help visible in the simulation');
  if(localStorage.getItem('codeq-v2-hist')!==P.histBefore) F('practice: the history changed before the simulation ended');
  var p2=s.run.keys.map(art); if(p2.some(function(a){return a.dataset.test!==f.cs;})) F('practice: the simulation is not the chosen case');
  if(!vis(document.getElementById(f.cs))) F('practice: the case statement is hidden in the simulation');
  if(document.getElementById('qz-timer').hidden) F('practice: the simulation has no timer');
  var o=p2.filter(function(a){return a.dataset.kind==='open';})[0]; P.fopen=o;
  if(o){ B.show(p2.indexOf(o)); var ta=o.querySelector('textarea'); ta.value='PROBE SIM ANSWER'; ta.dispatchEvent(new Event('input')); }
 });

 add('final simulation, mark', 0, function(){
  var s=B.state();
  if(P.fopen){ if(!s.run||!s.run.marking){ F('practice: the timer did not end the case with self-marking '+JSON.stringify(s.run)); return false; }
    P.fopen.querySelector('.qmark button[data-r="1"]').click(); document.getElementById('qz-submit').click(); }
  var f=FN.state(); if(f.running||!f.last){ F('practice: the simulation did not finish'); return false; }
  R.info.finalMark=f.last.g;
  if(!(f.last.g>=0 && f.last.g<=10)) F('practice: the mark is not out of 10');
  if(f.sims!==1) F('practice: the simulation was not saved');
  var fr=document.getElementById('fs-result'); if(!vis(fr)){ F('practice: no simulation result'); return false; }
  if(document.querySelectorAll('#fs-home .fs-table tbody tr').length!==1) F('practice: the simulation history table does not show it');
  if(runs().length!==P.runsBefore) F('practice: the simulation parts went into the bank runs table');
  if(localStorage.getItem('codeq-v2-hist')===P.histBefore) F('practice: the simulation did not update the question history');
  if(JSON.stringify(LS()).indexOf('PROBE SIM ANSWER')>=0) F('practice: a simulation answer was saved');
  fr.querySelector('[data-f="r2"]').click(); s=B.state(); if(!s.run||!s.run.review) F('practice: the simulation review did not open');
  if(P.fopen && !P.fopen.querySelector('.qmark button').disabled) F('practice: marks can change in the simulation review');
  document.getElementById('qz-exit').click();
  if(FN.cases().length>1) for(var i=0;i<20;i++){ if(FN.pickCase()===P.fcs){ F('practice: the next simulation can repeat the last case'); break; } }
  FN.start({}); P.no=true; bt('summary').click();
  if(!document.body.classList.contains('view-quiz')||!FN.state().running) F('practice: refusing to leave still left the simulation');
  P.no=false; bt('summary').click();
  f=FN.state(); if(f.running||!document.body.classList.contains('view-summary')) F('practice: leaving did not cancel the simulation');
  if(f.sims!==1) F('practice: a cancelled simulation was saved');
  bt('quiz').click(); if(!vis(document.querySelector('#fs-home .fs-msg'))) F('practice: no "cancelled" message');
  FN.start({}); document.getElementById('qz-exit').click(); if(FN.state().running) F('practice: exit did not cancel the simulation');
  document.querySelector('#fs-home [data-f="bank"]').click();
  if(document.body.classList.contains('pq-final')||!vis(document.getElementById('qz-home'))) F('practice: "practice bank" did not leave the simulation page');
 });
 go();
}

function phase2(){
 try{
  var sw=document.getElementById('view-switch'), nav=document.getElementById('toc-nav');
  if(document.body.innerHTML.indexOf(String.fromCharCode(183))>=0) F('the page still contains a middle dot');
  // the preview at the start of Theory opens the framework
  var pv=document.getElementById('fw-prev'); R.info.previewNodes=pv?pv.querySelectorAll('.fn').length:0;
  if(!pv || !vis(pv)) F('no map preview in Theory'); else if(R.info.previewNodes<10) F('map preview is empty');
  var fb=sw.querySelector('button[data-view="frame"]');
  if(!fb){ F('no framework button'); return done(); }
  if(pv) pv.click(); else fb.click();
  if(!document.body.classList.contains('view-frame')) F('the preview did not open the framework view');
  if(!vis(document.getElementById('cheat-frame'))) F('framework not visible');
  var p1=document.querySelector('main section.part'); if(p1 && vis(p1)) F('framework: theory still visible');
  if(vis(nav)) F('framework: the sidebar is still visible');
  var sr=document.getElementById('fw-stage').getBoundingClientRect(); if(sr.width<window.innerWidth-2 || sr.height<window.innerHeight-2) F('framework is not full screen ('+sr.width+'x'+sr.height+')');
  window.__fw.ensure(); window.__fw.quiet();
  var shown=document.querySelectorAll('#fw-vp .fn').length; R.info.mapNodesAtStart=shown; if(shown<15) F('map not rendered ('+shown+')');
  ['unit','case'].forEach(function(m){
    window.__fw.use(m); window.__fw.quiet(); if(window.__fw.map()!==m) F('could not switch to the '+m+' map');
    var N=window.__fw.nodes(); R.info['map_'+m+'_nodes']=N.length;
    window.__fw.all(); var all=document.querySelectorAll('#fw-vp .fn').length; if(all!==N.length) F(m+' map: expand all shows '+all+' of '+N.length);
    R.info['map_'+m+'_pictures']=document.querySelectorAll('#fw-vp .pc').length;
    var ids={}; document.querySelectorAll('[id]').forEach(function(e){ids[e.id]=(ids[e.id]||0)+1;});
    var dup=Object.keys(ids).filter(function(k){return ids[k]>1;}); if(dup.length) F(m+' map: duplicate ids: '+dup.slice(0,8).join(', '));
    var badm=[]; document.querySelectorAll('#fw-vp [marker-end]').forEach(function(p){var mm=p.getAttribute('marker-end').match(/#([^)]+)/); if(mm && !document.getElementById(mm[1])) badm.push(mm[1]);});
    if(badm.length) F(m+' map: pictures reference missing markers: '+badm.slice(0,5).join(', '));
    var gs={}; N.forEach(function(n){ if(n.g){ gs[n.g]=(gs[n.g]||0)+1; if(!document.getElementById(n.g)) F(m+' map: links a missing step '+n.g); } });
    var rep=Object.keys(gs).filter(function(g){return gs[g]>1;}); if(rep.length) F(m+' map: the same diagram appears more than once: '+rep.join(', '));
    document.querySelector('#cheat-frame [data-fw="reset"]').click();
  });
  window.__fw.search('VRIO'); if(!document.querySelector('#fw-vp .fn.cur')) F('map search did not find VRIO');
  var N=window.__fw.nodes(), withFig=N.filter(function(n){ return n.g && document.getElementById(n.g); });
  R.info.mapNodesWithDiagram=withFig.length;
  if(withFig.length){ var gh=window.__fw.go(withFig[0].i); if(!document.body.classList.contains('view-key')) F('a picture click did not open the theory'); else if(!vis(document.getElementById(gh))) F('a picture click did not show its section'); }
  // hover button on a unit node of the unit map
  fb.click(); window.__fw.use('unit'); window.__fw.quiet();
  var u1=window.__fw.nodes().filter(function(n){return n.d===1;})[5]; window.__fw.toggle(u1.i); var un=u1.k.filter(function(n){return n.g;})[0];
  var href=un && window.__fw.hover(un.i, false); R.info.hoverHref=href;
  if(!href) F('hover gave no "go to the section" button');
  else { document.getElementById('fw-go').click(); if(!document.body.classList.contains('view-key')) F('the hover button did not open the theory'); }
  window.__fw.use('case');
  setTimeout(done,150);
 }catch(e){ F('phase2 exception: '+e.message); done(); }
}
function done(){
 R.errors=window.__errs;
 var pre=document.createElement('pre'); pre.id='__probe'; pre.textContent=JSON.stringify(R); document.body.appendChild(pre);
}
window.addEventListener('load',function(){ setTimeout(run,600); });
})();
</script>"""


ROUTE_PROBE = r"""<script>
(function(){
var R={errors:[],info:{}};
function vw(){ var c=document.body.classList; return (c.contains('view-quiz')?'quiz':c.contains('view-summary')?'summary':c.contains('view-frame')?'frame':'key')+(c.contains('pq-final')?'+final':''); }
function at(){ return location.pathname+location.search+location.hash; }
function out(){ R.errors=window.__errs; var pre=document.createElement('pre'); pre.id='__probe'; pre.textContent=JSON.stringify(R); document.body.appendChild(pre); }
window.addEventListener('load',function(){ setTimeout(function(){
 try{
  R.start={at:at(), view:vw(), welcome:!!document.getElementById('welcome'), lang:document.documentElement.lang};
  var lk=document.querySelector('#view-switch a.vs-lang'); if(lk){ lk.dispatchEvent(new MouseEvent('mousedown')); R.lang=lk.getAttribute('href'); }
  var sw=document.getElementById('view-switch'), other=vw()==='summary'?'frame':'summary';
  sw.querySelector('button[data-view="'+other+'"]').click();
  setTimeout(function(){ R.pushed={at:at(), view:vw()}; history.back();
   setTimeout(function(){ R.back={at:at(), view:vw()}; history.forward();
    setTimeout(function(){ R.fwd={at:at(), view:vw()}; out(); },400); },400); },100);
 }catch(e){ R.errors.push('route probe: '+e.message); out(); }
},700); });
})();
</script>"""

VIEW = {"theory": "key", "framework": "frame", "summary": "summary", "practice": "quiz", "practice/final": "quiz+final"}


def chrome_dump(url, budget=15000, profile=None):
    args = [CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=%d" % budget, "--window-size=1300,900"]
    if profile:
        args.append("--user-data-dir=" + profile)
    r = subprocess.run(args + ["--dump-dom", url], capture_output=True, text=True, timeout=240)
    m = re.search(r'<pre id="__probe">(.*?)</pre>', r.stdout, re.S)
    if not m:
        return None, r.stderr[-1500:]
    import html as H
    return json.loads(H.unescape(m.group(1))), None


def file_phase(src):
    h = open(src, encoding="utf-8").read()
    h = h.replace("<body>", "<body>" + PROBE_HEAD, 1).replace("</body></html>", PROBE + "</body></html>")
    d = tempfile.mkdtemp()
    p = os.path.join(d, "t.html")
    open(p, "w", encoding="utf-8").write(h)
    R, err = chrome_dump("file://" + p + "?nointro")
    if R is None:
        print("NO PROBE OUTPUT"); print(err); sys.exit(2)
    print(json.dumps(R["info"], indent=1))
    return R["errors"], R["fail"]


def http_phase(src):
    """Serve a copy laid out like GitHub Pages (/code/ for English, /code/es/ for Spanish, 404.html for missing paths) and
    open real routes: the folder pages, 404 -> view, a hash deep link, Back and Forward, the EN/ES link. One route folder
    (summary) is left out on purpose so that 404.html has to handle it."""
    import shutil, threading, http.server, functools
    from concurrent.futures import ThreadPoolExecutor
    repo = os.path.dirname(HERE)
    h = open(src, encoding="utf-8").read()
    lang = (re.search(r'<html lang="(\w+)"', h) or [None, "en"])[1]
    pre = "" if lang == "en" else lang + "/"
    root = tempfile.mkdtemp()
    site = os.path.join(root, "code")
    os.makedirs(os.path.join(site, pre), exist_ok=True)
    h = h.replace("<body>", "<body>" + PROBE_HEAD.replace("localStorage.clear();", ""), 1).replace("</body></html>", ROUTE_PROBE + "</body></html>")
    open(os.path.join(site, pre, "index.html"), "w", encoding="utf-8").write(h)
    for r in ("theory", "framework", "practice"):
        shutil.copytree(os.path.join(repo, pre, r), os.path.join(site, pre, r))
    shutil.copy(os.path.join(repo, "404.html"), os.path.join(site, "404.html"))
    nf = open(os.path.join(site, "404.html"), "rb").read()

    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send_error(self, code, message=None, explain=None):
            if code != 404:
                return super().send_error(code, message, explain)
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(nf)))
            self.end_headers()
            self.wfile.write(nf)

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=root))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    B = "/code/" + pre
    other = "/code/" + ("es/" if lang == "en" else "")
    cases = [  # (path asked for, address shown after loading, view shown)
        (B + "practice/final/", B + "practice/final/", "practice/final"),
        (B + "framework/", B + "framework/", "framework"),
        (B + "summary/", B + "summary/", "summary"),              # no folder: 404.html
        (B + "practice", B + "practice/", "practice"),             # no trailing slash
        (B + "#qz-home", B + "practice/#qz-home", "practice"),    # hash deep link without a route
        (B + "no/such/page/", B + "theory/", "theory"),           # unknown route: 404 -> Theory
    ]
    fails, errs = [], []

    def one(c):
        prof = tempfile.mkdtemp()
        return c, chrome_dump("http://127.0.0.1:%d%s" % (srv.server_address[1], c[0]), 12000, prof)

    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(one, cases))
    srv.shutdown()
    info = {}
    for (path, want, route), (R, err) in res:
        if R is None:
            fails.append("route %s: no probe output (%s)" % (path, (err or "").strip()[-200:])); continue
        errs += ["%s: %s" % (path, e) for e in R["errors"]]
        s = R["start"]
        info[path] = "%s %s" % (s["at"], s["view"])
        if s["at"] != want:
            fails.append("route %s: the address is %s, expected %s" % (path, s["at"], want))
        if s["view"] != VIEW[route]:
            fails.append("route %s: shows %s, expected %s" % (path, s["view"], VIEW[route]))
        if route != "theory" and s["welcome"]:
            fails.append("route %s: the welcome animation was not skipped" % path)
        if s["lang"] != lang:
            fails.append("route %s: the page language is %s" % (path, s["lang"]))
        lk = other + route + "/?nointro" + ("#qz-home" if "#" in want else "")
        if R.get("lang") != lk:
            fails.append("route %s: the EN/ES link goes to %s, expected %s" % (path, R.get("lang"), lk))
        nxt = "framework" if route == "summary" else "summary"
        if R["pushed"]["at"] != B + nxt + "/" or R["pushed"]["view"] != VIEW[nxt]:
            fails.append("route %s: switching to %s gave %s" % (path, nxt, R["pushed"]))
        if R["back"]["at"] != want.split("#")[0] + ("#" + want.split("#")[1] if "#" in want else "") or R["back"]["view"] != VIEW[route]:
            fails.append("route %s: Back gave %s" % (path, R["back"]))
        if R["fwd"] != R["pushed"]:
            fails.append("route %s: Forward gave %s, expected %s" % (path, R["fwd"], R["pushed"]))
    print(json.dumps(info, indent=1))
    return errs, fails


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), "index.html")
    e1, f1 = file_phase(src)
    e2, f2 = http_phase(src)
    for e in e1 + e2:
        print("JS ERROR", e)
    for f in f1 + f2:
        print("FAIL", f)
    ok = not (e1 or e2 or f1 or f2)
    print("ALL PASS" if ok else "PROBLEMS FOUND")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
