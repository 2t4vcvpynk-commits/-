p='/home/user/-/public/onope/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:80]);s=s.replace(a,b)
r("function hkTex(name,rep){","function hkTex(name,rep,dir='home/',ver=HKV){")
r("load('home/'+name+'.webp'+HKV,","load(dir+name+'.webp'+ver,");r("hkBin('home/'+name+'.bin.gz'+HKV)","hkBin(dir+name+'.bin.gz'+ver)")
# things of the old room that the game moves or changes stay
r("f.scale.setScalar(0.85);scene.add(f);}","f.scale.setScalar(0.85);f.userData.kp=1;scene.add(f);}")
r("g.position.set(x,0.96,z);scene.add(g);\n  if(t.id==='cabbage')","g.position.set(x,0.96,z);g.userData.kp=1;scene.add(g);\n  if(t.id==='cabbage')")
r("v.renderOrder=1;scene.add(v);}","v.renderOrder=1;v.userData.kp=1;scene.add(v);}")
r("oil.renderOrder=2;scene.add(oil);","oil.renderOrder=2;oil.userData.kp=1;scene.add(oil);")
r("basket.position.set(3.28,0.83,z);scene.add(basket);","basket.position.set(3.28,0.83,z);basket.userData.kp=1;scene.add(basket);")
# snapshot of the static room, taken when all of it exists
r("/* ================= izakaya \"aruaru\"","const IZOLD=new Set(scene.children);\n/* ================= izakaya \"aruaru\"")
r("propsWhen(()=>interiorFX(scene,{gr:{gk:.34,st:.22,ao:.66},poolOp:.38}));","propsWhen(()=>{const old=()=>interiorFX(scene,{gr:{gk:.34,st:.22,ao:.66},poolOp:.38});IZK.props=true;if(IZK.state==='ready')izBuild();else if(IZK.state==='load')IZK.old=old;else old();});")
r("const HKIT={data:null","const IZK={state:'load',on:false};\nconst HKIT={data:null")
# old props that load later: remember them
i=s.index("function propPut(parent,key,v,x,y,z");
js=open('/tmp/claude-0/-home-user--/81cad4fa-da89-5390-8ee5-81bc56483e01/scratchpad/iz/kit.js').read()
r("// evening television: a few made-up programmes",js+"\n// evening television: a few made-up programmes")
r("else G.scale.setScalar(s);\n  V.parts.forEach(p=>{const pm=propMat","else G.scale.setScalar(s);if(parent===scene)G.userData.propG=1;\n  V.parts.forEach(p=>{const pm=propMat")
r("const mesh=new THREE.Mesh(G,m);parent.add(mesh);out.push(mesh);});return out;}","const mesh=new THREE.Mesh(G,m);if(parent===scene)mesh.userData.propG=1;parent.add(mesh);out.push(mesh);});return out;}")
r("phoneHold(dt);drawScene(sc,dt);","phoneHold(dt);if(IZK.on&&sc===scene)izUpdate();drawScene(sc,dt);")
r("HKIT.key='';setTimeout","HKIT.key='';IZK.key='';setTimeout")
r("addSmoke(-3.38+(R()-.5)*.25,1.15,-3.1","addSmoke(-2.22+(R()-.5)*.25,1.15,-3.1")
r("Object.assign(window.__G,{PHV,","Object.assign(window.__G,{IZK,PHV,")
# solid things the new room adds: the prep table in the middle of the kitchen
r("...TTABLES.map(([x,z])=>[x-.95,x+.95,z-1.02,z+1.02])];","[-.86,.86,-.67,.37],...TTABLES.map(([x,z])=>[x-.95,x+.95,z-1.02,z+1.02])];")
r("let player={x:0,z:0.2};","let player={x:0,z:1.0};");r("pos:{x:0,z:.2}","pos:{x:0,z:1.0}")
open(p,'w').write(s)
