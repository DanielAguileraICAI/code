"""Audit every figure on the built page for layout slop, in headless Chrome.

  python3 build/fig_audit.py [page.html] [--json out.json]

Each SVG is cloned at 1:1 scale (1 px = 1 viewBox unit) and checked for:
  crossbox   an arrow runs through a box it neither starts nor ends in
  crosstext  an arrow runs through a label
  tipinside  an arrowhead overshoots into the box it points at
  tiptext    an arrowhead touches a label
  edge       a label sits across the outline of a box or ellipse
  overflow   a label spills out of the shape it sits in (box, circle, ellipse)
  clip       a label is cut off by the edge of the figure
  overlap    two labels overlap
Prints one line per problem: unit, figure (closest id), kind, detail. Exit code 1 if any.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

JS = r"""
<script>
(function(){
function scr(el,x,y){var s=el.ownerSVGElement||el;var p=s.createSVGPoint();p.x=x;p.y=y;return p.matrixTransform(el.getScreenCTM());}
function bb(e){try{var b=e.getBBox();if(!b.width&&!b.height)return null;var a=scr(e,b.x,b.y),c=scr(e,b.x+b.width,b.y+b.height);
  return {x0:Math.min(a.x,c.x),y0:Math.min(a.y,c.y),x1:Math.max(a.x,c.x),y1:Math.max(a.y,c.y),k:e.tagName,t:(e.textContent||'').replace(/\s+/g,' ').trim().slice(0,40),el:e};}catch(err){return null;}}
function area(b){return (b.x1-b.x0)*(b.y1-b.y0);}
function inB(b,p,m){ if(b.k==='circle'||b.k==='ellipse'){var cx=(b.x0+b.x1)/2,cy=(b.y0+b.y1)/2,rx=(b.x1-b.x0)/2-m,ry=(b.y1-b.y0)/2-m;if(rx<=0||ry<=0)return false;return Math.pow((p.x-cx)/rx,2)+Math.pow((p.y-cy)/ry,2)<1;}
  return p.x>b.x0+m&&p.x<b.x1-m&&p.y>b.y0+m&&p.y<b.y1-m; }
function filled(e){var cs=getComputedStyle(e);var f=cs.fill,s=cs.stroke;return !((f==='none'||/rgba\(.*,\s*0\)/.test(f))&&(s==='none'||!s));}
function run(){
 var box=document.createElement('div');box.style.cssText='position:absolute;left:0;top:0;background:#fff;z-index:99999';document.body.appendChild(box);
 var out=[],n=0;
 var all=[].slice.call(document.querySelectorAll('main section.part svg, #cheat-quiz svg')).filter(function(s){return !s.parentNode.closest('svg')&&s.getAttribute('viewBox');});
 all.forEach(function(s0){
  var vb=s0.viewBox.baseVal; if(!vb||vb.width<80) return;
  var s=s0.cloneNode(true); s.removeAttribute('class'); s.style.cssText='width:'+vb.width+'px;height:'+vb.height+'px;display:block;max-width:none';s.removeAttribute('width');s.removeAttribute('height');
  box.innerHTML='';box.appendChild(s);n++;
  var host=s0.closest('.step[id], .gl-card, .chapter-h[id], [id]'); var where=host?(host.id||(host.getAttribute('href')||'').replace('#','mini:')):'?';
  if(host&&host.classList.contains('gl-card')) where='mini '+host.getAttribute('href').slice(1);
  var unit=(s0.closest('section.part')||{}).id||(s0.closest('#cheat-quiz')?'practice':'?');
  var R=s.getBoundingClientRect(), SV={x0:R.left,y0:R.top,x1:R.right,y1:R.bottom}, SA=area(SV);
  function issue(kind,msg){out.push([unit,where,kind,msg]);}
  var shapes=[].slice.call(s.querySelectorAll('rect,circle,ellipse,polygon')).filter(function(e){return !e.closest('marker,defs,clipPath,pattern')&&filled(e);})
     .map(bb).filter(function(b){return b&&area(b)<0.6*SA&&(b.x1-b.x0)>6&&(b.y1-b.y0)>6;});
  var texts=[].slice.call(s.querySelectorAll('text')).filter(function(e){return !e.closest('marker,defs')&&(e.textContent||'').trim();}).map(bb).filter(Boolean);
  // labels: clipped, spilling out of their shape, overlapping each other
  texts.forEach(function(t){
   if(t.x0<SV.x0-1||t.x1>SV.x1+1||t.y0<SV.y0-1||t.y1>SV.y1+1) issue('clip','"'+t.t+'"');
   var c={x:(t.x0+t.x1)/2,y:(t.y0+t.y1)/2};
   var host=shapes.filter(function(b){return inB(b,c,0)&&area(b)>area(t)*0.8;}).sort(function(a,b){return area(a)-area(b);})[0];
   shapes.forEach(function(b){ if(b===host||inB(b,c,0)) return; var ix=Math.min(t.x1,b.x1)-Math.max(t.x0,b.x0),iy=Math.min(t.y1,b.y1)-Math.max(t.y0,b.y0);
     if(ix>3&&iy>3){ var cs=[{x:t.x0+2,y:t.y0+3},{x:t.x1-2,y:t.y0+3},{x:t.x0+2,y:t.y1-3},{x:t.x1-2,y:t.y1-3}].filter(function(p){return inB(b,p,0);}).length;
       if(cs>0&&cs<4) issue('edge','"'+t.t+'" sits across the outline of '+b.k+(b.t?' ("'+b.t+'")':'')); } });
   if(host){
    var sl=(host.k==='ellipse'||host.k==='circle');
    var pad=1.5, hy=(t.y1-t.y0)*0.22;
    var pts=sl?[{x:t.x0,y:t.y0+hy},{x:t.x1,y:t.y0+hy},{x:t.x0,y:t.y1-hy},{x:t.x1,y:t.y1-hy}]:[{x:t.x0,y:c.y},{x:t.x1,y:c.y}];
    var bad=pts.filter(function(p){return !inB(host,p,sl?-2:-pad);});
    if(bad.length) issue('overflow','"'+t.t+'" spills out of its '+host.k+(host.t?' ("'+host.t+'")':''));
   }
  });
  for(var i=0;i<texts.length;i++)for(var j=i+1;j<texts.length;j++){var a=texts[i],b=texts[j];
   var ix=Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0),iy=Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0);
   if(ix>1.5&&iy>(Math.min(a.y1-a.y0,b.y1-b.y0))*0.35) issue('overlap','"'+a.t+'" / "'+b.t+'"');}
  // arrows
  [].slice.call(s.querySelectorAll('line,path,polyline')).filter(function(e){return !e.closest('marker,defs,clipPath');}).forEach(function(el){
   var cs=getComputedStyle(el),me=cs.markerEnd,ms=cs.markerStart; if((!me||me==='none')&&(!ms||ms==='none'))return;
   var L;try{L=el.getTotalLength();}catch(e){return;} if(!L||L<8)return;
   var p0=el.getPointAtLength(0),p1=el.getPointAtLength(L),A=scr(el,p0.x,p0.y),B=scr(el,p1.x,p1.y);
   var own=shapes.filter(function(b){return inB(b,A,-3)||inB(b,B,-3);});
   var seenB={},seenT={};
   for(var q=5;q<L-5;q+=2){var pp=el.getPointAtLength(q),P=scr(el,pp.x,pp.y);
    shapes.forEach(function(b,bi){ if(seenB[bi]||own.indexOf(b)>=0)return; if(inB(b,P,2)){seenB[bi]=1;issue('crossbox','arrow runs through '+b.k+(b.t?' "'+b.t+'"':'')+' (from '+Math.round(A.x-SV.x0)+','+Math.round(A.y-SV.y0)+' to '+Math.round(B.x-SV.x0)+','+Math.round(B.y-SV.y0)+')');}});
    texts.forEach(function(t,ti){ if(seenT[ti])return; if(inB(t,P,1)){seenT[ti]=1;issue('crosstext','arrow runs through "'+t.t+'"');}});}
   [[me,A,B],[ms,B,A]].forEach(function(z){ if(!z[0]||z[0]==='none')return; var tip=z[0]===me?B:A, tail=z[0]===me?A:B;
    texts.forEach(function(t){ if(tip.x>t.x0-2.5&&tip.x<t.x1+2.5&&tip.y>t.y0-1&&tip.y<t.y1+1) issue('tiptext','arrowhead touches the label "'+t.t+'"'); });
    shapes.forEach(function(b){ if(inB(b,tail,0))return; if(inB(b,tip,2.5)) issue('tipinside','arrowhead goes '+Math.round(Math.min(tip.x-b.x0,b.x1-tip.x,tip.y-b.y0,b.y1-tip.y))+'px into '+b.k+(b.t?' "'+b.t+'"':'')); });
   });
  });
 });
 box.remove();
 var pre=document.createElement('pre');pre.id='__audit';pre.textContent=JSON.stringify({figures:n,issues:out});document.body.appendChild(pre);
}
window.addEventListener('load',function(){ (document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(function(){setTimeout(run,300);}); });
})();
</script>"""


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    page = args[0] if args else os.path.join(os.path.dirname(HERE), "index.html")
    jout = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    h = open(page, encoding="utf-8").read()
    h = h.replace("</body>", JS + "</body>", 1)
    fd, tmp = tempfile.mkstemp(suffix=".html"); os.close(fd)
    open(tmp, "w", encoding="utf-8").write(h)
    r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--window-size=1600,1000", "--virtual-time-budget=20000", "--dump-dom", "file://" + tmp + "?nointro"],
                       capture_output=True, text=True, timeout=240)
    os.remove(tmp)
    m = re.search(r'<pre id="__audit">(.*?)</pre>', r.stdout, re.S)
    if not m:
        print("audit did not run"); sys.exit(2)
    import html as H
    d = json.loads(H.unescape(m.group(1)))
    if jout:
        json.dump(d, open(jout, "w"), indent=1)
    by = {}
    for u, w, k, msg in d["issues"]:
        by.setdefault(k, 0); by[k] += 1
        if not jout:
            print("%s  %s  %s  %s" % (u, w, k, msg))
    print("%d figures, %d problems %s" % (d["figures"], len(d["issues"]), json.dumps(by)))
    sys.exit(1 if d["issues"] else 0)


if __name__ == "__main__":
    main()
