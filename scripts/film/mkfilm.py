s=open('www/index.html',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("const all=both||still;both=false;odd^=1;if(all||odd)sm.needsUpdate=true;mirrorOn=all||!odd;","const F=window.__film,all=both;both=false;odd++;if(all||odd%F.sh===0)sm.needsUpdate=true;mirrorOn=F.mi>0&&(all||odd%F.mi===F.mi-1);")
r("lodV.distanceTo(cam.position)-b.radius*sc)*px,","lodV.distanceTo(cam.position)-b.radius*sc)*px*window.__film.lod,")
r("window.__api={","window.__api={D,water,groundAt,roofAt2:roofAt,keysSet:keys,hiQoff(){hiQ=false;gtao.enabled=false},gtao,droneModel,anyS:S,")
r("<head>","<head><script>window.__film={sh:4,mi:2,lod:1.6}</script>")
open('www/film.html','w',encoding='utf8').write(s)
