/* ---- the izakaya, photo-real: shape, colour and light come from iz/ (modelled for this game, light ray-traced offline, see iz/CREDITS.md).
   Two kinds of light are stored apart: what goes with the shop switch, and what is always on (fridge, exit signs, toilet, staff room).
   Looks only: hitboxes, seats and everything the game decides with stay in the code above. */
const IZTX=['flat','wood','hino','plas','ston','qtil','wtil','stel','tata','clot'],IZV='?v=1'; // raise it with every change in iz/
(function izLoad(){if(window.__NOPROPS||window.__NOIZKIT||typeof DecompressionStream==='undefined'){IZK.state='off';return;}
  const T={},one=(k,n,rep)=>hkTex(n,rep,'iz/',IZV).then(t=>{T[k]=t;}),pic=k=>new Promise((ok,no)=>new THREE.TextureLoader().load('iz/'+k+'.webp'+IZV,t=>{t.generateMipmaps=false;t.minFilter=THREE.LinearFilter;T[k]=t;ok();},undefined,no));
  const jobs=[hkBin('iz/shop.bin.gz'+IZV).then(r=>new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()).then(b=>{IZK.bin=b;}),one('prt','prt'),pic('env_lamp'),pic('env_base')];
  ['A','B'].forEach(m=>['lamp','base'].forEach(l=>jobs.push(one(m+l,m+'_'+l))));IZTX.forEach(k=>jobs.push(one(k+'d','t_'+k+'_d',1),one(k+'n','t_'+k+'_n',1)));
  Promise.all(jobs).then(()=>{IZK.T=T;IZK.state='ready';if(IZK.props)izBuild();},e=>{IZK.state='fail';console.warn('shop kit',e);if(IZK.old)IZK.old();});})();
const IZ_COMMON=HK_COMMON.slice(0,HK_COMMON.indexOf('vec3 er(')).replace('uniform vec4 uW;uniform vec3 uSky,uSun,uTv;','uniform vec2 uW;')+`
vec3 er(vec2 u,vec4 r){vec2 h=vec2(.5)/(r.zw*vec2(1024.,768.));vec3 c=texture2D(tE,r.xy+clamp(u,h,1.-h)*r.zw).rgb;return c*c*8.;}
vec3 envAt(vec3 P,vec3 R,float r){R+=vec3(1e-5);vec3 a,b,o;float k;
  if(P.x>7.02){if(P.z>-7.2){a=vec3(7.06,0.,-7.);b=vec3(8.8,2.4,-4.9);o=vec3(7.8,1.4,-5.8);k=2.;}else{a=vec3(7.06,0.,-10.35);b=vec3(10.6,2.42,-7.4);o=vec3(8.6,1.35,-8.6);k=3.;}}
  else if(P.z>-3.42){a=vec3(-3.7,0.,-3.45);b=vec3(3.7,2.62,3.);o=vec3(.2,1.45,1.15);k=1.;}else{a=vec3(-7.,0.,-10.4);b=vec3(7.,2.72,-3.45);o=vec3(-.5,1.45,-5.55);k=0.;}
  vec3 t=max((b-P)/R,(a-P)/R);vec3 h=P+R*max(min(min(t.x,t.y),t.z),0.)-o;vec2 u=eq(normalize(mix(h,R,r*.5)));
  vec4 q0=vec4(mod(k,2.)*.5,floor(k*.5)/3.,.5,1./3.),q1=vec4(k*.25,2./3.,.25,1./6.),q2=vec4(k*.125,5./6.,.125,1./12.);
  return r<.38?mix(er(u,q0),er(u,q1),smoothstep(.02,.38,r)):mix(er(u,q1),er(u,q2),smoothstep(.38,.75,r));}
`;
const IZ_VS=`attribute vec4 nq,tc;attribute vec2 lm,uv0;varying vec2 vL,vU;varying vec3 vN,vP;varying vec4 vT;varying float vR;
void main(){vL=lm;vU=uv0;vR=nq.w;vT=vec4(pow(tc.rgb,vec3(2.2))*8.,tc.a);vec4 w=modelMatrix*vec4(position.xyz,1.);vP=w.xyz;vN=mat3(modelMatrix)*nq.xyz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position.xyz,1.);}`;
const IZ_FS=IZ_COMMON+`uniform sampler2D tA,tL,tB;varying vec2 vL,vU;varying vec3 vN,vP;varying vec4 vT;varying float vR;
#ifdef NRM
uniform sampler2D tN;
#endif
vec3 sq(vec3 c){return pow(c,vec3(2.2));}
void main(){vec3 N=normalize(vN),V=normalize(cameraPosition-vP);
#ifdef GLASSY
  float g=1.-abs(dot(N,V)),f=.05+.95*pow(g,4.);vec3 c=envAt(vP,reflect(-V,N),.06)*f+vec3(.62,.66,.65)*(uW.x*.05+.004)*(.25+g);float a=clamp(.10+g*.42,0.,.8);gl_FragColor=vec4(agx(c)*1.0,a*.55);
#else
  vec3 al=sq(texture2D(tA,vU).rgb)*vT.rgb;
#ifdef GLOW
  float e=vT.a*10.*mix(uW.x,1.,GLOW);vec3 l=sq(texture2D(tL,vL).rgb)*2.*uW.x+sq(texture2D(tB,vL).rgb)*2.;gl_FragColor=vec4(agx(al*(e*uW.y+max(l,vec3(.02)))),1.);
#else
  vec3 l=sq(texture2D(tL,vL).rgb)*2.*uW.x+sq(texture2D(tB,vL).rgb)*2.;l+=vec3(.0012,.0014,.0018);float ro=vR,mt=vT.a;
#ifdef NRM
  {vec3 dx=dFdx(vP),dy=dFdy(vP);vec2 ux=dFdx(vU),uy=dFdy(vU);vec3 T=normalize(dx*uy.y-dy*ux.y+1e-9),B=normalize(dy*ux.x-dx*uy.x+1e-9);float hd=sign(ux.x*uy.y-ux.y*uy.x);vec2 n=(texture2D(tN,vU).xy*2.-1.)*.75;vec3 g=(T*n.x+B*n.y)*hd;
    vec3 ld=normalize(vec3(clamp(vP.x,-5.6,5.6)*.7,2.6,vP.z>-3.45?-.2:-6.)-vP);l*=clamp(1.+dot(g,ld)*1.15,.4,1.7);N=normalize(N+g*.7);}
#endif
  float nv=clamp(dot(N,V),0.,1.),lu=dot(l,vec3(.3,.5,.2)),oc=clamp(lu/uRef,0.,1.);vec3 f0=mix(vec3(.04),al,mt),F=f0+(max(vec3(1.-ro),f0)-f0)*pow(1.-nv,5.);
  gl_FragColor=vec4(agx(al*l*(1.-mt)+envAt(vP,reflect(-V,N),ro)*F*mix(oc,1.,.3)),1.);
#endif
#endif
}`;
function izBuild(){if(IZK.on||IZK.state!=='ready')return;vis(()=>{const T=IZK.T,b=IZK.bin,hl=new DataView(b).getUint32(0,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,hl))),o0=4+hl;
  occluders(scene); // what blocks the aim is decided by the old walls, on every phone alike
  const U=IZK.U={uW:{value:new THREE.Vector2(1,1)},uExp:{value:1},uRef:{value:.05},tE:{value:null}};
  {const rt=new THREE.WebGLRenderTarget(1024,768,{depthBuffer:false,stencilBuffer:false});rt.texture.generateMipmaps=false;IZK.rt=rt;U.tE.value=rt.texture;const sc=new THREE.Scene(),cam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
    const q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:{a:{value:T.env_lamp},b:{value:T.env_base},uW:U.uW},depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'precision highp float;varying vec2 u;uniform sampler2D a,b;uniform vec2 uW;void main(){vec3 l=texture2D(a,u).rgb,x=texture2D(b,u).rgb;gl_FragColor=vec4(sqrt(l*l*uW.x+x*x),1.);}'}));q.frustumCulled=false;sc.add(q);IZK.env=[sc,cam];}
  // out with the old room (people, food, lights, hitboxes and whatever the game moves stay)
  {const kp=new Set([returnsMesh,rackMesh,gasLamp,swKnob,norenMesh,stream,tvBody,tvScreen,...trays.map(t=>t.g||t)]);seats.forEach(q=>kp.add(q.slip));const del=[];
    const strip=o=>{const L=[];o.traverse(x=>{if((x.isMesh||x.isPoints||x.isLine||x.isSprite)&&!x.userData.st)L.push(x);});L.forEach(x=>{[...x.children].forEach(c=>{if(c.userData.st||c.isLight)x.parent.attach(c);});if(x.parent)x.parent.remove(x);});};
    const gone=o=>{if(o.isLight||o.userData.st||o.userData.kp||kp.has(o)||regulars.some(p=>p.g===o)||customers.some(p=>p.g===o)||doors.some(d=>d.pv===o)||lockerDoors.some(d=>d.pv===o))return;if(o.isMesh&&o.material.colorWrite===false)return;del.push(o);};
    [...scene.children].forEach(o=>{if(IZOLD.has(o)||o.userData.propG)gone(o);});del.forEach(o=>scene.remove(o));IZK.gone=del;
    // the coals stay, on the new grill; the wall television stays a screen on the new set
    {const c=new THREE.Mesh(new THREE.BoxGeometry(.38,.02,.2),coalMat);c.position.set(-2.22,1.09,-3.1);scene.add(c);}
    {const m=new THREE.Mesh(new THREE.PlaneGeometry(.88,.5),new THREE.MeshBasicMaterial({map:tvTex}));m.position.set(6.875,2.3,-7.42);m.rotation.y=-Math.PI/2;scene.add(m);IZK.tv=m;}
    [hHand,mHand].forEach(q=>{q.position.set(.62,2.28,h===hHand?2.960:2.957);scene.add(q);});
    // the leaves of the doors keep an invisible panel for the hand to press
    const inv=new THREE.MeshBasicMaterial({transparent:true,opacity:0,depthWrite:false,colorWrite:false});
    doors.forEach(d=>{d.pv.children.slice().forEach(c=>{if(c.userData.st)c.material=inv;else if(!(TDOOR.ind&&c.material===TDOOR.ind.m))d.pv.remove(c);});});if(TDOOR.ind)TDOOR.pv.children.forEach(c=>{if(c.material===TDOOR.ind.m)c.position.x=-.0492;});
    lockerDoors.forEach(d=>d.pv.children.slice().forEach(c=>{if(c.userData.st)c.material=inv;else d.pv.remove(c);}));
    tvBody.position.y=.96;tvBody.position.z=-7.62;tvScreen.position.set(7.5,.96,-7.665);tvScreen.rotation.y=Math.PI;
    stream.position.y=1.215;}
  const G=new THREE.Group(),MC=new Map(),MV={TD:doors[0].pv,SD:doors[1].pv};lockerDoors.forEach((d,i)=>MV['L'+i]=d.pv);{const f=IZK.fan=new THREE.Group();f.position.set(1.35,2.28,2.93);G.add(f);MV.FAN=f;}
  const NM=IZTX;
  const mk=(m,A)=>{const k=m+(A?'A':'B');if(MC.has(k))return MC.get(k);const pr=m===10||m===21||m===23,tx=pr?null:NM[m<20?m:0],D={},u=Object.assign({tA:{value:pr?T.prt:T[(tx||'flat')+'d']},tL:{value:T[(A?'A':'B')+'lamp']},tB:{value:T[(A?'A':'B')+'base']}},U),o={};
    if(m===99){D.GLASSY=1;o.transparent=true;o.depthWrite=false;}else if(m>=20)D.GLOW=m>=22?'1.':'0.';else if(!pr){D.NRM=1;u.tN={value:T[tx+'n']};}
    const M=new THREE.ShaderMaterial(Object.assign({uniforms:u,defines:D,vertexShader:IZ_VS,fragmentShader:IZ_FS,extensions:{derivatives:true}},o));MC.set(k,M);return M;};
  H.forEach(e=>{const g=new THREE.BufferGeometry(),A=(k,C,n,nm)=>new THREE.BufferAttribute(new C(b,o0+e[k][0],e[k][1]),n,nm);g.setAttribute('position',A('p',Int16Array,4,true));g.setAttribute('nq',A('q',Int8Array,4,true));g.setAttribute('lm',A('l',Uint16Array,2,true));g.setAttribute('tc',A('t',Uint8Array,4,true));g.setAttribute('uv0',A('u',Float32Array,2,false));
    g.setIndex(new THREE.BufferAttribute(new (e.w?Uint32Array:Uint16Array)(b,o0+e.i[0],e.i[1]),1));g.boundingSphere=new THREE.Sphere(new THREE.Vector3(e.s[0]/15,e.s[1]/15,e.s[2]/15),e.s[3]/15);g.boundingBox=new THREE.Box3(new THREE.Vector3(-1,-1,-1),new THREE.Vector3(1,1,1));
    const o=new THREE.Mesh(g,mk(e.m,e.c[0]==='D'));o.scale.setScalar(15);o.raycast=()=>{};o.userData.noOcc=1;o.name='iz_'+e.c+e.m;if(e.m===99)o.renderOrder=3;(MV[e.c]||G).add(o);if(!MV[e.c]){o.matrixAutoUpdate=false;o.updateMatrix();}});
  // a real mirror over the washbasin
  {const mr=mirrorIn(scene,.43,.59);mr.position.set(8.783,1.45,-5.2);mr.rotation.y=-Math.PI/2;mr.userData.on=()=>{const q=players[me].pos;return q.x>7&&q.z>-7.1&&q.z<-4.8;};G.add(mr);IZK.mr=mr;}
  scene.add(G);IZK.g=G;
  if(lightList){lightList.forEach(o=>o.intensity=o.userData.base);lightList=null;}
  // few, well placed lights for the people and the food (the room itself carries its own)
  {const keep=new Set([dl,sl,tl,fryGlow,grillLight]);scene.children.forEach(o=>{if(o.isPointLight&&!keep.has(o)){o.visible=false;}});
    const L=(c,i,d,x,y,z)=>{const l=new THREE.PointLight(c,i,d,1.4);l.position.set(x,y,z);l.userData.base=i;scene.add(l);IZK.L.push(l);};IZK.L=[];
    L(0xf2f7ff,.75,6.5,0,2.4,.2);L(0xffc48a,.85,5.5,-.6,2.0,-4.3);L(0xffbe80,.9,6.5,2.0,2.1,-7.6);L(0xffc48a,.85,6.5,-4.7,2.2,-7.2);
    scene.children.forEach(o=>{if(o.isHemisphereLight){o.color.setHex(0xffeeda);o.groundColor.setHex(0x4a3626);IZK.hemi=o;}});}
  scene.userData.pools=null;if(W.lightsOff)setShopLights(false,true);IZK.on=true;IZK.bin=null;IZK.key='';});}
function izUpdate(){const U=IZK.U,on=W.lightsOff?0:1;if(IZK.k==null)IZK.k=on;IZK.fan.rotation.z=fanBlades.rotation.z;IZK.tv.visible=!!on;
  const q=players[me].pos,room=q.x>7.02?1:0,ex=room?1.25:on?1.6:6,dt=.12;IZK.ex=IZK.ex==null?ex:IZK.ex+(ex-IZK.ex)*dt;U.uExp.value=IZK.ex;U.uRef.value=room?.05:on?.035:.004;
  const key=on+'';if(key!==IZK.key){IZK.key=key;U.uW.value.set(on,1);
    const p=renderer.getRenderTarget(),sm=renderer.shadowMap.autoUpdate;renderer.shadowMap.autoUpdate=false;renderer.setRenderTarget(IZK.rt);renderer.render(...IZK.env);renderer.setRenderTarget(p);renderer.shadowMap.autoUpdate=sm;}}
