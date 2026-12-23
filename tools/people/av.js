/* ---- scanned people: a whole person (skin, clothes, hair) is one mesh with one picture. Files: people/av_<id>.bin.gz (shape), people/at_<id> (picture).
   A look is "head+body": either may come from another person. The picture's alpha says what a texel is, so tops, trousers and hair can be dyed. ---- */
const AVV='?v=1',AV={g:{},q:[],MO:['blink','smile','open','up','down','sad','teeth'],bad:0},AV_K=2.2/32767;
// name -> looks to choose from: head[+body][,t<top>][,p<trousers>][,h<hair>][,a<apron>] (hex colours)
const AV_CAST={'営業マン':['bm2','bm1','bm3','bm3+bm2'],'作業着の兄さん':['m8+gm1,t4a5a72,p46536a','m7+gm1,t5a6252,p555c4e','bm6+gm1,t39424e,p39424e'],'スナック帰りのママ':['f11','bf4+f11,t5a2036','f9,hs3a2a24'],'大学生':['m10','m6','m2','m10+m9','bm2+m6,t3c5a48'],'女子大生':['f12','f8','f12+f8,te8dccb'],'OLさん':['bf4','f5','f2','f14','f7'],'一人飲みのおじさん':['bm7','m13','nm3+bm6','m14+bm7'],'常連のおっちゃん':['m14','m3','bm4','gm1+m13'],
 '金髪の兄ちゃん':['m8+m10,t16161a,p18181c,hd2ad62'],'酔っ払いの男':['m9','m7+m10,t4a2c66,p2c2238'],'強面のおっさん':['bm4','m13+m7'],
 '権田 剛志':['m13+m11,t24242a,p26262c,a15161c'],'三好 恭平':['bm6+m11,t22305c,p26262a,a141a30'],'桐谷 颯真':['m10+m11,t22305c,p26262a,a141a30,h4a3222'],'白石 ひなの':['f12+f8,t22305c,p2c3038,a141a30'],'早川 莉子':['f11+f8,t22305c,p2c3038,a141a30'],'大森 拓海':['m6'],
 '幹事の男子':['m7'],'チャラ男':['m2,hb8864a'],'ノリのいい男子':['m11'],'サークルの女子':['f3+f8,te8c8d0'],'カフェ帰りの女性':['f14','f8'],'買い物中の女性':['f2','f7'],'ランニング中の女性':['f8+f12'],'仕事帰りの女性':['bf4','bf3'],'学生の女の子':['f12','f3'],
 '警察官':['pm3'],'駅員':['sm1+sm1,t2a3450'],'刑事':['bm3'],'守衛':['sm1'],'救急隊員':['bm6+gm1,ta9bccc,p5a7088'],'スタイリスト':['f3+f8,t1c1c20,p1a1a1e'],'店主':['bm4+m11,te8e6de,p2a2a2e,a1a1a20'],'受付':['m14'],'マネキン':['~f8','~m9']};
const AV_HS={short:'bm2',side:'bm1',messy:'m10',slick:'bm6',buzz:'bm4',bald:'m14',long:'f8',straight:'f8',bangs:'f12',bun:'f11',pony:'bf4'};
const avHex=c=>('000000'+(c>>>0).toString(16)).slice(-6);
// what a figure wears -> a look. null: only the drawn body can do it (bare skin, robes)
function avLook(m){const T=m.kitT,n=T.name,s=Math.floor((m.rig.seed||0)*997);if(T.av)return T.av;
  if(T.name!=='相方'&&!T.bare&&!T.boxer&&!T.robe&&AV_CAST[n]){const L=AV_CAST[n];return n==='マネキン'?L[T.top===0xf2f2ee||T.top>0x808080?0:1]+',t'+avHex(T.top)+',p'+avHex(T.pants):L[s%L.length];}
  const F=!!T.fem||['long','straight','bangs','bun','pony'].includes(T.hs),mine=n==='相方',hd=mine||n==='店員'?AV_HS[T.hs]||(F?'f8':'bm2'):F?['f8','f3','f7','f14','bf3'][s%5]:T.old?['m14','m3','m13','bm7'][s%4]:['bm2','m7','m8','m10','m2','bm3','bm6'][s%7];
  if(T.bare||T.boxer||T.robe)return'!'+hd+(mine?',h'+avHex(T.hair):'');
  const b=T.suit?(F?'bf4':'bm3'):T.cop?'pm3':T.hood?(F?'f12':'m10'):T.cardigan?(F?'f14':'m2'):T.zip||T.gara?(F?'f5':'m7'):T.workcap||T.apron?(F?'f8':'m11'):T.tee||T.print||T.stripes||T.top===0xf2f2ee?(F?'f8':'m9'):T.tie?'bm7':T.top===0xb03030?(F?'f8':'m6'):F?'f1':'m8',tc=T.cardigan||T.top;
  return hd+'+'+b+(mine||n==='店員'||T.name==null||!NORMAL_TYPES.includes(T)?',t'+avHex(tc)+',p'+avHex(T.pants):'')+(mine||n==='店員'?',h'+avHex(T.hair):'')+(T.workcap&&!T.cop?',a'+avHex(new THREE.Color(T.top).multiplyScalar(.45).getHex()):'');}
function avGeo(b,o,e){const B=(k,C)=>new C(b,o+k[0],k[1]),A=(d,s,n)=>new THREE.BufferAttribute(d,s,n),i16=B(e.p,Int16Array),P=new Float32Array(e.n*3);for(let i=0;i<P.length;i++)P[i]=i16[i]*AV_K;
  const at={position:A(P,3),normal:A(B(e.q,Int8Array),3,true),skinIndex:A(B(e.b,Uint8Array),4),skinWeight:A(B(e.w,Uint8Array),4,true)},ix=A(B(e.i,Uint16Array),1),sp=new THREE.Sphere(new THREE.Vector3(0,.95,0),1.3);if(e.u)at.uv=A(B(e.u,Uint16Array),2,true);
  let mo=null;if(e.m){const m=B(e.m,Int16Array),h=(e.n-e.h0)*3;mo=AV.MO.map((_,j)=>{const a=new Int16Array(e.n*3);a.set(m.subarray(j*h,j*h+h),e.h0*3);return A(a,3,true);});}
  const mk=(s,n)=>{const g=new THREE.BufferGeometry();for(const k in at)g.setAttribute(k,at[k]);g.setIndex(ix);if(mo&&s!=='b')g.morphAttributes.position=mo;g.morphTargetsRelative=true;g.boundingSphere=sp;if(s==='b')g.setDrawRange(0,n);else if(s==='h')g.setDrawRange(n,Infinity);return g;};
  return e.nb==null?mk('a'):{a:mk('a'),b:mk('b',e.nb),h:mk('h',e.nb)};}
function avGet(id){let a=AV.g[id];if(a)return a.ok?a:null;a=AV.g[id]={};
  Promise.all([hkBin('people/av_'+id+'.bin.gz'+AVV).then(r=>new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()),hkTex('at_'+id,0,'people/',AVV)]).then(([b,t])=>{const n=new DataView(b).getUint32(0,true),J=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),o=4+n;
    vis(()=>{a.L=J.l.map(e=>avGeo(b,o,e));a.ap=J.ap?avGeo(b,o,J.ap):null;});a.J=J;a.t=t;t.anisotropy=2;a.ok=1;AV.bad=0;},e=>{console.warn('person',id,e);AV.bad++;setTimeout(()=>delete AV.g[id],3000);});return null;}
let AV_INV=null;function avBind(){if(AV_INV)return AV_INV;const v=pplBind(1,1);const f=[11,12].map(i=>{const m=new THREE.Matrix4().copy(v[i]).invert();m.multiply(new THREE.Matrix4().makeTranslation(0,-.034,0));return m.invert();});return AV_INV=[...v,...f];}
const AV_TINT=new THREE.Color(0xd9d2cb),avSun=(m,s)=>{const u=m.userData,out=s===OUT.scene;if(u.out!==out){u.out=out;m.color.setHex(0xffffff);if(out)m.color.copy(AV_TINT);}};
function avMat(a,o){const C=h=>new THREE.Color(parseInt(h,16)),v4=(h,k)=>{const c=h?C(h):null;if(c&&!k){const l=c.r*.3+c.g*.59+c.b*.11;['r','g','b'].forEach(q=>c[q]=(c[q]+(l-c[q])*.22)*.9);}return new THREE.Vector4(c?c.r:0,c?c.g:0,c?c.b:0,h?1:0);};
  const U={uTp:{value:v4(o.t)},uPn:{value:v4(o.p)},uHr:{value:v4(o.h,1)},uLm:{value:new THREE.Vector3(...a.J.st)},uFl:{value:0},uDm:{value:o.dummy?1:0},uNk:{value:o.nk?1:0},uSt:{value:new THREE.Vector4(0,0,0,0)}};if(o.st){const c=new THREE.Color(o.st);U.uSt.value.set(c.r,c.g,c.b,1);}
  const m=PP_STD({r:.82,sh:22,sp:0x2a2826,b:{map:a.t,skinning:true,morphTargets:true,side:THREE.DoubleSide,alphaTest:.4}});m.userData.U=U;
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader='varying float vRy;uniform float uNk;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvRy=position.y;transformed.xz=mix(transformed.xz,vec2(0.,-.012),uNk*.3*(1.-smoothstep(1.41,1.475,position.y)));');
    s.fragmentShader='varying float vRy;uniform vec4 uTp,uPn,uHr,uSt;uniform vec3 uLm;uniform float uFl,uDm;\n'+s.fragmentShader.replace('#include <map_fragment>',`vec4 tx=texture2D(map,vUv);vec3 tc=tx.rgb;float tl=dot(tc,vec3(.3,.59,.11)),gl=.14,ta=1.;
      if(vUv.x<.5714){float tp=smoothstep(.88,.94,tx.a),pn=smoothstep(.76,.79,tx.a)*(1.-smoothstep(.84,.88,tx.a));vec3 tt=uTp.rgb;if(uSt.a>.5){float q=fract(vRy/.052),w=fwidth(vRy/.052);tt=mix(tt,uSt.rgb,smoothstep(0.,w,q)*smoothstep(.40+w,.40,q));}
        tc=mix(tc,tt*clamp(tl/uLm.x,.42,1.45),tp*uTp.a);tc=mix(tc,uPn.rgb*clamp(tl/uLm.y,.42,1.5),pn*uPn.a);float sk=1.-smoothstep(.60,.68,tx.a);gl=mix(.10,.5,sk);tc=mix(tc,vec3(.80,.79,.76)*(.55+.6*tl),uDm*sk);}
      else{float hr=vUv.y<.2505?1.:1.-smoothstep(.58,.95,tx.a);if(vUv.y<.2505)ta=tx.a;float hk=hr*(vUv.y<.2505?1.:1.-smoothstep(.30,.46,tl));tc=mix(tc,uHr.rgb*clamp(pow(tl/uLm.z,.7),.45,1.35),hk*uHr.a);tc*=mix(vec3(1.),vec3(1.05,.80,.77),uFl*(1.-hr));gl=mix(.75,.9,hr);}
      diffuseColor=vec4(diffuseColor.rgb*tc,ta);`).replace('#include <specularmap_fragment>','float specularStrength=gl;');};
  m.customProgramCacheKey=()=>'av1';return m;}
function avDress(m){const T=m.kitT,r=m.rig;let L=m.avk||(m.avk=avLook(m));const o={};let s=L;if(s[0]==='~'){o.dummy=1;s=s.slice(1);}const part=s[0]==='!';if(part){s=s.slice(1);o.nk=1;}
  s.split(',').forEach((x,i)=>{if(!i){const q=x.split('+');o.hd=q[0];o.bd=q[1]||q[0];}else o[x[0]]=x.slice(1);});if(T.stripes&&!T.gara)o.st=T.stripes;
  const H=avGet(o.hd),B=part?H:avGet(o.bd);if(!H||!B)return false;if(part){if(PPL.state!=='ready'){pplLoad();return false;}if(!pplDress(m,1))return false;}
  const one=o.hd===o.bd&&!part,inv=avBind(),bones=m.bones2,near=3.4*3.4,far=9.5*9.5,ks=[];const add=(A,pt)=>{const mt=avMat(A,o),me=pplSkin(m.g,A.L[0][pt],mt,bones,inv);me.morphTargetInfluences=AV.MO.map(()=>0);me.castShadow=r.bodyM.castShadow;
    const K={me,A,pt};me.onBeforeRender=(r_,sc,cam)=>{avSun(mt,sc);const e=me.matrixWorld.elements,c=cam.matrixWorld.elements,d=(e[12]-c[12])**2+(e[13]-c[13]+1)**2*.25+(e[14]-c[14])**2;me.geometry=A.L[d>far?2:d>near?1:0][K.pt];if(K.pt!=='b'){const w=me.morphTargetInfluences,W=r.kit.want;for(let i=0;i<7;i++)w[i]+=(W[i]*.05-w[i])*(i?.22:.6);}};ks.push(K);return K;};
  if(part)add(H,'h');else if(one)add(B,'a');else{add(B,'b');add(H,'h');}
  let ap=null;if(o.a&&B.ap){ap=pplSkin(m.g,B.ap,PP_STD({r:.95,sh:4,sp:0x080808,b:{color:parseInt(o.a,16),skinning:true,side:THREE.DoubleSide}}),bones,inv);ap.castShadow=false;}
  const old=part?r.kit:null,kh=ks[ks.length-1];r.kit={av:1,L,want:AV.MO.map(()=>0),U:{uFl:{get value(){return 0;},set value(v){ks.forEach(k=>{k.me.material.userData.U.uFl.value=v;});}}},ks,body:ks[0].me,skin:kh.me,ap,head(v){if(one)ks[0].pt=v?'a':'b';else kh.me.visible=v;ks[0].me.geometry=ks[0].A.L[0][ks[0].pt];}};
  r.f2=!part;r.bodyM.visible=false;r.headJ.children.forEach(q=>{if(!q.userData.keep)q.visible=false;});if(m.cap)m.cap.visible=false;
  const e=H.J.eye;if(T.glasses&&!T.shades&&!o.dummy){const sp=m.acc[m.acc.length-1];if(sp){sp.visible=true;sp.geometry.computeBoundingBox();const b=sp.geometry.boundingBox;sp.scale.x=(e[2]+.003)/b.max.x;sp.position.set(0,e[0]-1.506-(b.max.y+b.min.y)/2,e[1]+.012-b.max.z);sp.updateMatrix();}}
  if(m.print)m.print.position.set(0,.13,B.J.ch+.004);
  if(o.dummy||!r.headJ.visible)r.kit.head(false);AV.hid&&AV.hid.delete(m);m.g.userData.avHide&&(m.g.userData.avHide=0);pplFace(r.last||m);return true;}
function avWant(m){if(PPL.off||window.__NOPROPS||window.__NOPPL||typeof DecompressionStream==='undefined')return m;let ok=false;vis(()=>{ok=avDress(m);});if(ok)return m;m.avT=0;avVeil(m,false);AV.q.push(m);return m;}
const avVeil=(m,v)=>{m.rig.bodyM.visible=v;m.rig.headJ.children.forEach(o=>{if(!o.userData.keep)o.visible=v;});}; // nobody is seen half dressed: the figure appears once its files are here
function avTick(dt){if(!AV.q.length)return;let n=1;for(let i=0;i<AV.q.length&&n;i++){const m=AV.q[i];m.avT+=dt||.016;const lite=MAT_LITE;MAT_LITE=m.kitL;let ok=false;vis(()=>{ok=avDress(m);});MAT_LITE=lite;if(ok){AV.q.splice(i--,1);n--;}else if(m.avT>14&&AV.bad){avVeil(m,true);AV.q.splice(i--,1);PPL.q.push(m);}}}
