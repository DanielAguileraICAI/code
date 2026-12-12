"""Test the built page in headless Chrome: JS errors, the three views, sidebar coverage, anchors, ids, practice flow.

    python3 build/test_page.py [path/to/index.html]

Injects a probe script into a temporary copy, runs Chrome with --dump-dom and reads the probe's JSON report back.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PROBE_HEAD = """<script>window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message)+' @'+(e.lineno||''));});
try{localStorage.clear();}catch(e){}</script>"""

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
  // practice
  bt('quiz').click();
  if(!vis(document.getElementById('cheat-quiz'))) F('practice not visible');
  var home=document.getElementById('qz-home'); if(!home || !home.querySelector('.qs-start')) F('practice home not rendered');
  else {
    R.info.homeStart=home.querySelector('.qs-start').textContent;
    home.querySelector('.qs-start').click();
    var shown=[].filter.call(document.querySelectorAll('#cheat-quiz article.q'),vis);
    if(shown.length!==1) F('practice: expected 1 question on the page, got '+shown.length);
    var q=shown[0];
    if(q){ var th=document.getElementById(q.dataset.test); if(!vis(th)) F('practice: case statement not visible');
      var ans=q.querySelector('.ans'); if(ans && vis(ans)) F('practice: answer visible before checking');
      var ta=q.querySelector('textarea'); if(ta){ ta.value='test'; ta.dispatchEvent(new Event('input')); }
      var li=q.querySelector('ol.opts li'); if(li) li.click();
      q.querySelector('.qbtn.chk').click();
      if(!q.classList.contains('revealed')) F('practice: check did not reveal');
      if(ans && !vis(ans)) F('practice: answer not visible after checking');
      var nx=document.getElementById('qz-next'); if(nx){ nx.click(); var s2=[].filter.call(document.querySelectorAll('#cheat-quiz article.q'),vis); if(s2.length!==1 || s2[0]===q) F('practice: next page did not move'); }
    }
    // pick a single case from the select
    var sel=document.getElementById('qz-test'); if(sel && sel.options.length>3){ sel.value=sel.options[3].value; sel.dispatchEvent(new Event('change'));
      var s3=[].filter.call(document.querySelectorAll('#cheat-quiz article.q'),vis); if(s3.length!==1 || s3[0].dataset.test!==sel.value) F('practice: case select did not filter'); }
    // case link in the sidebar
    var cl=nav.querySelector('a.qz-case-link'); if(cl){ cl.click(); var s4=[].filter.call(document.querySelectorAll('#cheat-quiz article.q'),vis); if(!s4.length || s4[0].dataset.test!==cl.dataset.case) F('practice: sidebar case link did not open its case'); }
    document.getElementById('qz-home-btn').click();
  }
  // a summary ↗ link goes back to theory
  bt('summary').click();
  var up=document.querySelector('#cheat-summary .sm-card h4 a'); if(up){ up.click(); if(!document.body.classList.contains('view-key')) F('summary ↗ link did not switch to theory'); }
  // toc toggle
  var tt=document.getElementById('toc-toggle'); var before=document.body.classList.contains('toc-hidden'); tt.click(); if(document.body.classList.contains('toc-hidden')===before) F('toc toggle did nothing'); tt.click();
 }catch(e){ F('probe exception: '+e.message); }
 setTimeout(phase2, 50);
}
function phase2(){
 try{
  var sw=document.getElementById('view-switch'), nav=document.getElementById('toc-nav');
  var fb=sw.querySelector('button[data-view="frame"]');
  if(!fb){ F('no framework button'); return done(); }
  fb.click();
  if(!document.body.classList.contains('view-frame')) F('framework view class not set');
  if(!vis(document.getElementById('cheat-frame'))) F('framework not visible');
  var p1=document.querySelector('main section.part'); if(p1 && vis(p1)) F('framework: theory still visible');
  if(!vis(nav.querySelector('.cheat-toc.cfr'))) F('framework: its contents are not in the sidebar');
  if(fb.getAttribute('aria-pressed')!=='true') setTimeout(function(){ if(fb.getAttribute('aria-pressed')!=='true') F('framework button not marked active'); },100);
  window.__fw.ensure();
  var shown=document.querySelectorAll('#fw-vp .fn').length; R.info.mapNodesAtStart=shown; if(shown<15) F('map not rendered ('+shown+')');
  var br=window.__fw.N.filter(function(n){return n.d===1;}).length, tl=nav.querySelectorAll('.cheat-toc.cfr a[data-fwb]').length;
  R.info.mapBranches=br; if(tl!==br+1) F('sidebar has '+tl+' map links for '+br+' branches');
  R.info.mapThumbs=document.querySelectorAll('#fw-vp .th').length;
  document.querySelector('#fw-bar [data-fw="all"]').click();
  var all=document.querySelectorAll('#fw-vp .fn').length; R.info.mapNodesExpanded=all; if(all!==window.__fw.N.length) F('expand all shows '+all+' of '+window.__fw.N.length);
  document.querySelector('#fw-bar [data-fw="reset"]').click();
  window.__fw.search('VRIO'); if(!document.querySelector('#fw-vp .fn.cur')) F('map search did not find VRIO');
  var withFig=window.__fw.N.filter(function(n){ return n.g && document.getElementById(n.g); });
  R.info.mapNodesWithDiagram=withFig.length;
  if(withFig.length){ window.__fw.show(withFig[0].i); var pn=document.getElementById('fw-panel');
    if(!vis(pn) || !pn.querySelector('svg')) F('diagram panel did not open with a figure');
    var ln=pn.querySelector('a.fw-open'); if(ln){ ln.click(); if(!document.body.classList.contains('view-key')) F('panel link did not switch to theory'); } }
  var bl=nav.querySelector('.cheat-toc.cfr a[data-fwb="2"]'); if(bl) bl.click();
  setTimeout(function(){
    if(!document.body.classList.contains('view-frame')) F('sidebar branch link did not open the framework');
    var ids={}; document.querySelectorAll('[id]').forEach(function(e){ids[e.id]=(ids[e.id]||0)+1;});
    var dup=Object.keys(ids).filter(function(k){return ids[k]>1;}); if(dup.length) F('duplicate ids after map render: '+dup.slice(0,8).join(', '));
    var badm=[]; document.querySelectorAll('#fw-vp [marker-end]').forEach(function(p){var m=p.getAttribute('marker-end').match(/#([^)]+)/); if(m && !document.getElementById(m[1])) badm.push(m[1]);});
    if(badm.length) F('map thumbnails reference missing markers: '+badm.slice(0,5).join(', '));
    done();
  },150);
 }catch(e){ F('phase2 exception: '+e.message); done(); }
}
function done(){
 R.errors=window.__errs;
 var pre=document.createElement('pre'); pre.id='__probe'; pre.textContent=JSON.stringify(R); document.body.appendChild(pre);
}
window.addEventListener('load',function(){ setTimeout(run,600); });
})();
</script>"""


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), "index.html")
    h = open(src, encoding="utf-8").read()
    h = h.replace("<body>", "<body>" + PROBE_HEAD, 1).replace("</body></html>", PROBE + "</body></html>")
    d = tempfile.mkdtemp()
    p = os.path.join(d, "t.html")
    open(p, "w", encoding="utf-8").write(h)
    r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=8000", "--window-size=1300,900",
                        "--dump-dom", "file://" + p + "?nointro"], capture_output=True, text=True, timeout=180)
    m = re.search(r'<pre id="__probe">(.*?)</pre>', r.stdout, re.S)
    if not m:
        print("NO PROBE OUTPUT"); print(r.stderr[-2000:]); sys.exit(2)
    import html as H
    R = json.loads(H.unescape(m.group(1)))
    print(json.dumps(R["info"], indent=1))
    for e in R["errors"]:
        print("JS ERROR", e)
    for f in R["fail"]:
        print("FAIL", f)
    ok = not R["errors"] and not R["fail"]
    print("ALL PASS" if ok else "PROBLEMS FOUND")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
