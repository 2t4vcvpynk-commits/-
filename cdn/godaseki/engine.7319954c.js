/* 人生五打席 描画エンジン(three.js r160)
   ゲーム座標は x右・y上・z投手方向(左手系)。three側は z を反転して使う。
   人体は MakeHuman(CC0) を元に生成した body.json(hi=打者/投手, lo=野手)。 */
window.makeEngine=function(api,BODY){
'use strict';
const T=THREE,V3=T.Vector3,Q4=T.Quaternion,M4=T.Matrix4,D=Math.PI/180;
const v=(x,y,z)=>new V3(x,y,z),clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),sm=x=>{x=clamp(x,0,1);return x*x*(3-2*x)},lerp=(a,b,t)=>a+(b-a)*t;
const fenceD=api.fenceD,polar=(d,a)=>[d*Math.sin(a*D),-d*Math.cos(a*D)];
const rng=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(4711);
const cnv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
const R=new T.WebGLRenderer({canvas:api.canvas,antialias:false,alpha:false,depth:false,stencil:false,powerPreference:api.tier?'default':'high-performance'});
const TIER=api.tier||0;/* 0=通常 1,2=描画が途切れて作り直したとき(少しだけ軽くして再発を防ぐ) */
/* MSAAの中身は1枚にまとめた直後に捨てる。画は同じで、毎フレームの書き戻しが減る */
{const gl=R.getContext();if(gl.invalidateFramebuffer){const bf=gl.blitFramebuffer.bind(gl);gl.blitFramebuffer=(...a)=>{bf(...a);if(a[8]&gl.COLOR_BUFFER_BIT)gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER,[gl.COLOR_ATTACHMENT0,gl.DEPTH_ATTACHMENT]);};}}
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;R.outputColorSpace=T.LinearSRGBColorSpace;R.info.autoReset=false;
const ANI=Math.min(8,R.capabilities.getMaxAnisotropy());
const scene=new T.Scene(),camera=new T.PerspectiveCamera(50,1,.06,900);
scene.fog=new T.FogExp2(0,.002);
const ctex=(c,srgb=true,rep)=>{const t=new T.CanvasTexture(c);t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=ANI;if(rep){t.wrapS=t.wrapT=T.RepeatWrapping;}return t;};
/* ---- noise texture: 4 channels of tileable fbm ---- */
const NOISE=(()=>{const N=256,d=new Uint16Array(N*N*4),hf=T.DataUtils.toHalfFloat;for(let c=0;c<4;c++){const acc=new Float32Array(N*N);let amp=1,tot=0;
  for(let o=[8,8,32,4][c];o<=128;o*=2){const g=new Float32Array(o*o).map(()=>rng());for(let y=0;y<N;y++)for(let x=0;x<N;x++){const u=x/N*o,w=y/N*o,i=u|0,j=w|0,a=sm(u-i),b=sm(w-j),i1=(i+1)%o,j1=(j+1)%o;
    acc[y*N+x]+=amp*lerp(lerp(g[j*o+i],g[j*o+i1],a),lerp(g[j1*o+i],g[j1*o+i1],a),b);}tot+=amp;amp*=c===2?.8:.55;}
  for(let i=0;i<N*N;i++)d[i*4+c]=hf(clamp((acc[i]/tot-.5)*1.7+.5,0,1));}
  const t=new T.DataTexture(d,N,N,T.RGBAFormat,T.HalfFloatType);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=ANI;t.needsUpdate=true;return t;})();
const BUMP=`vec3 bumpN(vec3 N,vec3 P,float h){vec3 sx=dFdx(P),sy=dFdy(P);vec3 r1=cross(sy,N),r2=cross(N,sx);float d=dot(sx,r1);vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(d)*N-g);}`;
/* ================= humans ================= */
const INFO=BODY.info,BN=INFO.bones,bi=n=>BN.indexOf(n),JR={};for(const k in INFO.joints)JR[k]=v(...INFO.joints[k]);
function b64(s,C){const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new C(u.buffer);}
function bodyGeo(m){const p=b64(m.p,Uint16Array),n=b64(m.n,Int8Array),P=new Float32Array(m.nv*3),r=b64(m.r,Uint8Array);
  for(let i=0;i<p.length;i++)P[i]=m.lo[i%3]+p[i]/65535*(m.hi[i%3]-m.lo[i%3]);
  const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(n,3,true));
  g.setAttribute('skinIndex',new T.BufferAttribute(b64(m.wi,Uint8Array),4));g.setAttribute('skinWeight',new T.BufferAttribute(b64(m.ww,Uint8Array),4,true));
  g.setAttribute('reg',new T.BufferAttribute(Float32Array.from(r,x=>x===6?.4:x),1));g.setIndex(new T.BufferAttribute(b64(m.f,Uint16Array),1));g.boundingSphere=new T.Sphere(v(0,1,0),50);return g;}
const GEO={hi:bodyGeo(BODY.hi),lo:bodyGeo(BODY.lo)};
const col=h=>new T.Color(h);
function uniTex(num,word,c1,c2){return ctex(cnv(512,256,(g,w,h)=>{g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
  g.font='700 200px Oswald,Impact,sans-serif';g.lineWidth=22;g.strokeStyle=c2;g.strokeText(num,128,136);g.fillStyle=c1;g.fillText(num,128,136);
  g.font='italic 900 62px Oswald,Impact,sans-serif';g.lineWidth=10;g.strokeText(word,384,128);g.fillText(word,384,128);}));}
function bodyMat(st){const m=new T.MeshStandardMaterial({roughness:.85,metalness:0,side:T.DoubleSide,envMapIntensity:1});
  const U=m.userData.U={cS:{value:col(st.shirt)},cP:{value:col(st.pants)},cK:{value:col(st.sock)},cB:{value:col(st.shoe||'#15161a')},cG:{value:col(st.glove||'#b98a68')},cSk:{value:col(st.skin||'#b9805a')},cH:{value:col(st.hair||'#0c0a09')},beard:{value:st.beard||0},tU:{value:uniTex(st.num||'7',st.word||'TOKYO',st.ink||'#0f1d44',st.ink2||'#ffffff')},pin:{value:st.pin||0},cPin:{value:col(st.ink||'#0f1d44')},bare:{value:st.glove?0:1},pads:{value:st.pads||0},dirtA:{value:st.dirt??.5},tN:{value:NOISE}};
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float reg;varying float vReg;varying vec3 vRest;varying vec3 vRN;').replace('#include <begin_vertex>','#include <begin_vertex>\nvReg=reg;vRest=position;vRN=normal;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
uniform vec3 cS,cP,cK,cB,cG,cSk,cH,cPin;uniform sampler2D tU,tN;uniform float pin,bare,pads,dirtA,beard;varying float vReg;varying vec3 vRest;varying vec3 vRN;float gR;float gH;float gF;vec3 gFo;
${BUMP}
float n3(vec3 p){return mix(texture2D(tN,p.xy).x,texture2D(tN,p.zy+.37).x,smoothstep(.35,.65,abs(vRN.x)));}
float nS(vec2 u){u=u*32.+.5;vec2 i=floor(u),f=fract(u);f=f*f*f*(f*(f*6.-15.)+10.);return textureLod(tN,(i+f-.5)/32.,3.).w;}
float nL(vec3 p){float w=smoothstep(.35,.65,abs(vRN.x));if(w<=0.)return nS(p.xy);if(w>=1.)return nS(p.zy+.37);return mix(nS(p.xy),nS(p.zy+.37),w);}
float folds(vec3 p){float w=nL(p*.8);float a=nL(p*vec3(2.0,.55,2.0)+w*.5);float b=nL(vec3(p.x*.9+p.y*1.3,p.y*1.9-p.x*.9,p.z*.9+p.y*1.3)+w*.4);
 float r1=1.-smoothstep(0.,.32,abs(a-.5)),r2=1.-smoothstep(0.,.32,abs(b-.5));return r1*.55+r2*.6;}`)
    .replace('#include <color_fragment>',`#include <color_fragment>
{vec3 p=vRest;float r=vReg;vec3 c=cSk;gR=.55;gH=0.;gF=0.;float grime=texture2D(tN,p.xy*1.7+p.z).y;
if(r<.7){ // skin / hands / hair
 float mott=texture2D(tN,vec2(p.x+p.z,p.y)*5.).x;c=cSk*(.9+.2*mott);
 if(p.y>1.55){float fr=smoothstep(.02,.115,p.z);float hl=mix(1.668,1.772,fr);float ear=smoothstep(.074,.082,abs(p.x))*smoothstep(.0,.02,p.z)*(1.-smoothstep(.06,.07,p.z))*(1.-smoothstep(1.735,1.745,p.y));
  float st=texture2D(tN,vec2(atan(p.x,p.z)*4.,p.y*1.5)).z;float h=smoothstep(-.006,.008,p.y-hl+(st-.5)*.02)*(1.-ear);c=mix(c,cH*(.7+st),h);gR=mix(.5,.62,h);
  float bx=abs(abs(p.x)-.034);float br=(1.-smoothstep(.017,.024,bx))*(1.-smoothstep(.002,.005,abs(p.y-1.7315+bx*.12)))*step(.08,p.z);c=mix(c,cH,br*.85);
  if(beard>.5){float bd=smoothstep(.008,.03,p.z)*smoothstep(1.672,1.655,p.y+max(0.,abs(p.x)-.045)*-.7)*smoothstep(1.545,1.575,p.y);c=mix(c,cH*(.6+.8*st),bd*.9);}
  float lip=(1.-smoothstep(.018,.026,abs(p.x)))*(1.-smoothstep(.003,.009,abs(p.y-1.6385)))*step(.1,p.z);c=mix(c,c*vec3(1.02,.68,.66),lip*.7);}
 if(r>.2&&bare<.5){c=cG*(.75+.5*mott);gR=.6;gH=n3(p*7.)*.0012;}
}else if(r<1.5){c=cS;gH=n3(p*3.)*.0009;gF=.0085;gFo=vec3(0.);gR=.82;
 float body=1.-smoothstep(.165,.18,abs(p.x));
 if(pin>.5&&p.y>1.){float s=abs(fract(p.x/.042)-.5)*.042;float aa=fwidth(p.x);c=mix(c,cPin,(1.-smoothstep(.0008,.0014+aa,s))*.75*(abs(vRN.x)<.8?1.:.3));}
 float plk=(1.-smoothstep(.011,.0125,abs(p.x)))*step(0.,p.z);gH+=plk*.0015;float btn=1.-smoothstep(.0045,.0055,length(vec2(p.x,(fract(p.y/.085)-.5)*.085)));if(p.z>0.){c=mix(c,vec3(.75),btn);gH+=btn*.002;}
 if(p.z<.0&&p.y>1.1){vec2 u=vec2(.25-p.x/.62,.5+(p.y-1.325)/.29);if(abs(u.x-.25)<.24&&u.y>0.&&u.y<1.){vec4 t=texture2D(tU,u);c=mix(c,t.rgb/max(t.a,.01),t.a);gH+=t.a*.001;}}
 else if(p.y>1.1){vec2 u=vec2(.75+p.x/.68,.5+(p.y-1.35)/.33);if(abs(u.x-.75)<.24&&u.y>0.&&u.y<1.){vec4 t=texture2D(tU,u);c=mix(c,t.rgb/max(t.a,.01),t.a);}}
 if(pads>.5&&p.z>.0&&body>.5){float q=abs(fract(p.y/.062)-.5);c=mix(cK,cK*.45,smoothstep(.42,.5,q));gH+=(1.-smoothstep(.3,.5,q))*.012;gR=.45;}
}else if(r<2.5){c=cP;gH=n3(p*3.)*.0009;gF=.0095;gFo=vec3(3.);gR=.85;
 float side=1.-smoothstep(.007,.009,abs(p.z+.004));if(abs(vRN.x)>.75&&pin<.5&&abs(p.x)>.1)c=mix(c,cPin,side);
 float dk=smoothstep(.52,.8,grime+.35*(1.-smoothstep(.35,.75,p.y)))*dirtA;c=mix(c,c*vec3(.55,.42,.3),dk*.75);
}else if(r<3.5){c=cK;gR=.9;gH=sin(atan(p.z-.0,abs(p.x)-.17)*46.)*.0008;if(pads>.5&&p.z>-.01){float q=abs(fract(p.y/.07)-.5);c=mix(cK*1.3,cK*.5,smoothstep(.4,.5,q));gH=(1.-smoothstep(.3,.5,q))*.014;gR=.4;}
}else if(r<4.5){float sole=1.-smoothstep(.026,.03,p.y);float strp=smoothstep(.0,.004,sin((p.y*1.2+p.z)*70.)-.62)*step(.045,p.y)*step(.03,p.z)*(1.-step(.1,p.z));c=mix(mix(cB,vec3(.8),strp),vec3(.62),sole);gR=.38;c=mix(c,vec3(.24,.15,.09),smoothstep(.45,.85,grime)*dirtA);
}else if(r<7.5){c=vec3(.018);gR=.32;float bk=step(0.,p.z)*(1.-smoothstep(.022,.024,abs(p.x)));c=mix(c,vec3(.6,.58,.5),bk*step(.012,abs(p.x)+abs(p.y-${INFO.waist.toFixed(3)})*.6));gR=mix(gR,.25,bk);}
else{float e=min(length(p-vec3(${INFO.eye[0].map(x=>x.toFixed(4))})-vec3(0.,0.,.01)),length(p-vec3(${INFO.eye[1].map(x=>x.toFixed(4))})-vec3(0.,0.,.01)));c=mix(vec3(.02,.012,.008),vec3(.72,.7,.68),smoothstep(.0068,.0074,length(vec2(abs(p.x)-${INFO.eye[0][0].toFixed(4)},p.y-${INFO.eye[0][1].toFixed(4)}))));gR=.08;}
if(!gl_FrontFacing)c*=.45;
float ao=1.;if(p.y<1.5)ao*=mix(1.,.72,smoothstep(.13,.03,abs(p.x))*(1.-smoothstep(.7,.95,p.y)));if(vReg<1.5&&vReg>.7)ao*=mix(.72,1.,smoothstep(.0,.05,abs(length(p.xy-vec2(sign(p.x)*.17,1.33)))));
diffuseColor.rgb=c*ao;}`)
    .replace('#include <roughnessmap_fragment>','float roughnessFactor=gR;')
    .replace('#include <normal_fragment_maps>',`{float fd=1.-smoothstep(6.,16.,length(vViewPosition));if(fd>0.){vec3 N=normal,sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition);float hx=dFdx(gH),hy=dFdy(gH);vec3 rx=dFdx(vRest),ry=dFdy(vRest);
 if(gF>0.){vec3 q=vRest+gFo;float h0=folds(q);const float E=.005;vec3 g=vec3(folds(q+vec3(E,0,0)),folds(q+vec3(0,E,0)),folds(q+vec3(0,0,E)))-h0;g*=gF/E;hx+=dot(g,rx);hy+=dot(g,ry);diffuseColor.rgb*=.86+.2*h0;}
 vec3 r1=cross(sy,N),r2=cross(N,sx);float dt=dot(sx,r1);float gz=smoothstep(.05,.4,abs(dot(N,normalize(vViewPosition))));vec3 pn=normalize(abs(dt)*N-sign(dt)*(hx*r1+hy*r2)*gz);normal=normalize(mix(N,pn,fd));}}`);};
  m.customProgramCacheKey=()=>'body';return m;}
/* frames: orthonormal basis from (dir, hint) */
const _m=new M4();function frame(dir,hint){const a=dir.clone().normalize(),c=v().crossVectors(hint,a).normalize(),b=v().crossVectors(a,c);return new Q4().setFromRotationMatrix(_m.makeBasis(b,a,c));}
const perp=(h,d)=>h.clone().addScaledVector(d,-h.dot(d)/d.lengthSq());
const HD={};for(const s of 'LR'){const h=INFO.hand[s];HD[s]={wr:v(...h.wr),fd:v(...h.fd),pn:v(...h.pn),lat:v(...h.lat),grip:v(...h.grip)};HD[s].q=frame(HD[s].lat,HD[s].fd).invert();HD[s].off=HD[s].grip.clone().sub(HD[s].wr);}
const REST={};for(const s of 'LR'){const a=JR['uarm'+s],b=JR['farm'+s],c=JR['hand'+s],ac=c.clone().sub(a),pl=perp(b.clone().sub(a),ac);
  REST['a'+s]={u:b.clone().sub(a),f:c.clone().sub(b),L1:a.distanceTo(b),L2:b.distanceTo(c),qu:frame(b.clone().sub(a),pl).invert(),qf:frame(c.clone().sub(b),pl).invert()};
  const A=JR['thigh'+s],B=JR['shin'+s],C=JR['foot'+s],p2=v(0,0,1);
  REST['l'+s]={u:B.clone().sub(A),f:C.clone().sub(B),L1:A.distanceTo(B),L2:B.distanceTo(C),qu:frame(B.clone().sub(A),p2).invert(),qf:frame(C.clone().sub(B),p2).invert()};}
function ik(S,W,L1,L2,pole){const d=W.clone().sub(S);let l=d.length();const mx=(L1+L2)*.998,mn=Math.abs(L1-L2)+.05;const miss=Math.max(0,l-mx);if(l>mx||l<mn){l=clamp(l,mn,mx);d.setLength(l);}
  const a=(L1*L1-L2*L2+l*l)/(2*l),h=Math.sqrt(Math.max(0,L1*L1-a*a));const n=d.clone().normalize(),p=perp(pole,n).normalize();
  return {E:S.clone().addScaledVector(n,a).addScaledVector(p,h),W:S.clone().add(d),p,miss,n};}
const qY=a=>new Q4().setFromAxisAngle(v(0,1,0),a),qX=a=>new Q4().setFromAxisAngle(v(1,0,0),a),qZ=a=>new Q4().setFromAxisAngle(v(0,0,1),a);
const ypr=(y,p,r)=>qY(y*D).multiply(qZ((r||0)*D)).multiply(qX((p||0)*D));
const lookQ=(d,cy,lim,tilt=0)=>{let y=Math.atan2(d.x,d.z),p=-Math.asin(clamp(d.y/d.length(),-1,1));let dy=y-cy*D;dy=Math.atan2(Math.sin(dy),Math.cos(dy));dy=clamp(dy,-lim*D,lim*D);return qY(cy*D+dy).multiply(qZ(tilt*D)).multiply(qX(clamp(p,-.7,1)));};
const one=v(1,1,1);
/* torso as stacked ellipses in the chest's rest frame: [half width, centre z, half depth] every 3 cm from y=.99.
   The batter's elbows swing around the shoulder-wrist line until neither arm sinks into it. */
const TOR=[[0.1,0.023,0.107],[0.13,0.0195,0.1165],[0.154,0.0225,0.1225],[0.173,0.0345,0.1215],[0.172,0.036,0.119],[0.165,0.031,0.122],[0.165,0.026,0.125],[0.158,0.023,0.133],[0.162,0.0225,0.1375],[0.17,0.0225,0.1395],[0.18,0.0195,0.1405],[0.182,0.02,0.14],[0.164,0.0185,0.1415],[0.144,0.017,0.14],[0.125,0.012,0.137],[0.1,0.0055,0.1285]],_ip=v(),_im=new M4();
function sink(p,rad){_ip.copy(p).applyMatrix4(_im);const u=_ip.y/.03-33;if(u<-.5||u>15.5)return 0;const i=clamp(Math.floor(u),0,14),w=clamp(u-i,0,1),A=TOR[i],B=TOR[i+1],a=lerp(A[0],B[0],w)+rad,c=lerp(A[1],B[1],w),b=lerp(A[2],B[2],w)+rad;const e=Math.hypot(_ip.x/a,(_ip.z-c)/b);return e<1?(1-e)*b*clamp((15.5-u)/1.5,0,1):0;}
const ARM=[[0,.6,.045],[0,.8,.045],[0,1,.047],[1,.33,.044],[1,.66,.038],[1,1,.034]];
function armSink(sh,E,W){let c=0;for(const [k,t,rad] of ARM){const d=sink(k?_t2.copy(E).lerp(W,t):_t2.copy(sh).lerp(E,t),rad);c+=d*d;}return c;}const _t2=v();
const wrapA=a=>Math.atan2(Math.sin(a),Math.cos(a));
function clearArm(sol,sh,L1,last,lim){const n=sol.n,ax=sol.E.clone().sub(sh),al=ax.dot(n),h=ax.addScaledVector(n,-al).length(),q=v().crossVectors(n,sol.p),C=sh.clone().addScaledVector(n,al),E=v();const prev=last?Math.atan2(last.dot(q),last.dot(sol.p)):undefined;
  const cost=a=>{E.copy(C).addScaledVector(sol.p,Math.cos(a)*h).addScaledVector(q,Math.sin(a)*h);return armSink(sh,E,sol.W)*400+a*a*.02+(prev===undefined?0:wrapA(a-prev)**2*.05);};
  let b=0,m=1e9;for(let i=-13;i<=13;i++){const c=cost(i*.2);if(c<m){m=c;b=i*.2;}}for(let st=.1;st>.01;st*=.5){const l=cost(b-st),u=cost(b+st);if(l<m){m=l;b-=st;}else if(u<m){m=u;b+=st;}}
  if(last)b=prev+clamp(wrapA(b-prev),-lim,lim);
  sol.p=sol.p.clone().multiplyScalar(Math.cos(b)).addScaledVector(q,Math.sin(b));sol.E=C.addScaledVector(sol.p,h);return b;}
let GIRL=null;function mkGirl(B){const I=B.info,J={},H2={},R2={};for(const k in I.joints)J[k]=v(...I.joints[k]);
  for(const s of 'LR'){const h=I.hand[s];H2[s]={wr:v(...h.wr),fd:v(...h.fd),pn:v(...h.pn),lat:v(...h.lat),grip:v(...h.grip)};H2[s].q=frame(H2[s].lat,H2[s].fd).invert();H2[s].off=H2[s].grip.clone().sub(H2[s].wr);
    const L=(a,b,c,p)=>({u:b.clone().sub(a),f:c.clone().sub(b),L1:a.distanceTo(b),L2:b.distanceTo(c),qu:frame(b.clone().sub(a),p).invert(),qf:frame(c.clone().sub(b),p).invert()});
    const a=J['uarm'+s],b=J['farm'+s],c=J['hand'+s];R2['a'+s]=L(a,b,c,perp(b.clone().sub(a),c.clone().sub(a)));R2['l'+s]=L(J['thigh'+s],J['shin'+s],J['foot'+s],v(0,0,1));}
  GIRL={I,J,H:H2,R:R2,geo:bodyGeo(B.hi),dy:J.pelvis.y-JR.pelvis.y};}
function asGirl(f){const P=[[INFO,GIRL.I],[JR,GIRL.J],[HD,GIRL.H],[REST,GIRL.R]],old=P.map(([a])=>({...a}));P.forEach(([a,b])=>Object.assign(a,b));try{return f();}finally{P.forEach(([a],i)=>Object.assign(a,old[i]));}}
/* 前髪の横の束と、帽子の後ろから出るポニーテール */
function girlHair(o,c){const m=new T.MeshStandardMaterial({color:c||'#1b120c',roughness:.55}),g=new T.SphereGeometry(1,16,12);for(const [x,y,z,a,b,d,r] of [[0,1.690,-.092,.030,.030,.030,0],[0,1.612,-.122,.037,.085,.033,.16],[0,1.500,-.128,.031,.090,.027,-.04],[0,1.412,-.120,.017,.055,.016,-.10],[.0985,1.648,.060,.0065,.052,.013,-.06],[-.0985,1.648,.060,.0065,.052,.013,-.06]]){const h=new T.Mesh(g,m);h.castShadow=true;o.g.add(h);o.att.push([h,'head',new M4().compose(v(x,y,z),qX(r),v(a,b,d))]);}}
class Human{
  constructor(st,lod='hi'){this.st=st;this.g=new T.Group();this.mat=bodyMat(st);
    this.bones=BN.map(()=>{const b=new T.Bone();b.matrixAutoUpdate=false;b.matrixWorldAutoUpdate=false;return b;});
    this.sk=new T.Skeleton(this.bones,BN.map(()=>new M4()));this.mesh=new T.SkinnedMesh(st.girl&&GIRL?GIRL.geo:GEO[lod],this.mat);this.mesh.bind(this.sk,new M4());this.mesh.frustumCulled=false;this.mesh.castShadow=lod==='hi';this.mesh.receiveShadow=lod==='hi';this.g.add(this.mesh);
    this.M={};BN.forEach((n,i)=>this.M[n]=this.bones[i].matrixWorld);
    this.att=[];const gl=st.girl&&GIRL;if(gl){girlHair(this,st.hair);const o=this.mat.onBeforeCompile;this.mat.onBeforeCompile=s=>{asGirl(()=>o(s));/* 顔: 眉と唇の位置と細さ、大きめの瞳、耳にかかる髪と前髪 */const q=(a,b)=>{if(!s.fragmentShader.includes(a))console.error('girl shader',a);s.fragmentShader=s.fragmentShader.replace(a,b);};
      q('*(1.-ear);c=mix(c,cH*(.7+st),h);','*(1.-ear);h=max(h,smoothstep(.052,.040,p.z+(st-.5)*.01)*smoothstep(1.588,1.606,p.y+(st-.5)*.02));h=max(h,smoothstep(1.727,1.731,p.y+sin(p.x*210.)*.004+abs(p.x)*.05)*step(.04,p.z));c=mix(c,cH*(.7+st),h);');
      q('float bx=abs(abs(p.x)-.034);float br=(1.-smoothstep(.017,.024,bx))*(1.-smoothstep(.002,.005,abs(p.y-1.7315+bx*.12)))','float bx=abs(abs(p.x)-.040);float br=(1.-smoothstep(.010,.018,bx))*(1.-smoothstep(.0008,.0030,abs(p.y-1.7165+bx*bx*14.)))');q('br*.85','br*.55*(1.-h)');
      q('float lip=(1.-smoothstep(.018,.026,abs(p.x)))*(1.-smoothstep(.003,.009,abs(p.y-1.6385)))*step(.1,p.z);c=mix(c,c*vec3(1.02,.68,.66),lip*.7);','float lip=(1.-smoothstep(.013,.020,abs(p.x)))*(1.-smoothstep(.003,.007,abs(p.y-1.6275)))*step(.1,p.z);c=mix(c,c*vec3(1.08,.70,.70),lip*.75);float ck=length(vec2(abs(p.x)-.052,(p.y-1.652)*1.25));c=mix(c,c*vec3(1.08,.86,.84),(1.-smoothstep(.008,.026,ck))*step(.05,p.z)*.55);');
      q('smoothstep(.0068,.0074,','smoothstep(.0088,.0096,');};this.mat.customProgramCacheKey=()=>'bodyg';}if(st.hat){const h=headgear(st);this.g.add(h);this.att.push([h,'head',gl?new M4().makeTranslation(HC.x,HC.y,HC.z).multiply(new M4().makeScale(1.115,1.03,1.075)).multiply(new M4().makeTranslation(-HC.x,-HC.y,-HC.z)):null]);}
    if(st.mask){const h=catMask(st);this.g.add(h);this.att.push([h,'head',null]);}
    if(st.mitt){const h=new T.Mesh(st.mitt==='c'?MITT_C:MITT_F,gloveMat(st.mittC||'#7a4420'));h.castShadow=lod==='hi';this.g.add(h);const H=st.lefty?HD.R:HD.L;
      const B=new M4().makeBasis(H.lat,H.fd,H.pn).setPosition(H.wr);this.att.push([h,st.lefty?'handR':'handL',B]);}
    if(st.glasses){const g=new T.Group(),m=new T.MeshStandardMaterial({color:'#0c0c0e',roughness:.3});for(const x of [-1,1]){const r=new T.Mesh(new T.TorusGeometry(.019,.0022,6,20),m);r.position.set(x*Math.abs(INFO.eye[0][0]),INFO.eye[0][1],INFO.eye[0][2]+.028);g.add(r);const a=new T.Mesh(new T.BoxGeometry(.002,.003,.09),m);a.position.set(x*.072,INFO.eye[0][1]+.004,.07);g.add(a);}this.g.add(g);this.att.push([g,'head',null]);}
    if(st.mullet===2){const h=new T.Mesh(new T.SphereGeometry(1,18,14),new T.MeshStandardMaterial({color:st.hair||'#120c08',roughness:.6}));h.castShadow=true;this.g.add(h);this.att.push([h,'head',new M4().makeScale(.034,.125,.034).setPosition(0,1.60,-.085)]);}
    else if(st.mullet){const h=new T.Mesh(new T.SphereGeometry(1,20,14),new T.MeshStandardMaterial({color:st.hair,roughness:.6}));h.castShadow=true;this.g.add(h);this.att.push([h,'head',new M4().makeScale(.074,.088,.042).setPosition(0,1.638,-.040)]);}
    for(const a of this.att){a[0].matrixAutoUpdate=false;a[0].frustumCulled=false;}scene.add(this.g);this.k=1;}
  set(n,q,p,S){const M=this.M[n],r=JR[n];M.compose(p,q,this._s||(this._s=v(1,1,1)));if(S){M.multiply(S);}else if(this.k!==1)M.scale(this._k);M.multiply(_m.makeTranslation(-r.x,-r.y,-r.z));}
  pose(s,k=1,mu=0){this.k=k;this._k=v(k,k,k);const off=(a,b)=>JR[b].clone().sub(JR[a]).multiplyScalar(k);let P=s.P.clone();let r;const avN=s.av?performance.now():0,avD=avN-(this.svT||-1e9),avL=s.av&&avD<120?this.sv:null,avR=avD*.022;
    for(let it=0;it<3;it++){const o={};o.P=P;const qs=s.Rp.clone().slerp(s.Rc,.5);o.spine=P.clone().add(off('pelvis','spine').applyQuaternion(s.Rp));o.chest=o.spine.clone().add(off('spine','chest').applyQuaternion(qs));
      o.neck=o.chest.clone().add(off('chest','neck').applyQuaternion(s.Rc));const qn=s.Rc.clone().slerp(s.Rh,.5);o.head=o.neck.clone().add(off('neck','head').applyQuaternion(qn));o.qs=qs;o.qn=qn;const fix=v();
      for(const S of 'LR'){const H=s['h'+S],A=REST['a'+S],c=o.chest.clone().add(off('chest','clav'+S).applyQuaternion(s.Rc));
        // scapula follows the arm
        const rest=off('clav'+S,'uarm'+S).applyQuaternion(s.Rc),to=H.g.clone().sub(c).normalize();const ax=rest.clone().normalize();const ang=Math.acos(clamp(ax.dot(to),-1,1));const qc=new Q4().setFromUnitVectors(ax,to);const am=Math.min(.34,ang*.24)+(H.reach||0);
        const qcl=new Q4().slerp(qc,clamp(am/Math.max(ang,.01),0,1)).multiply(s.Rc);const sh=c.clone().add(off('clav'+S,'uarm'+S).applyQuaternion(qcl));
        let fd=H.fd?H.fd.clone():H.g.clone().sub(sh),sol,qh,lat=H.lat.clone().normalize();
        for(let j=0;j<3;j++){let f=perp(fd,lat).normalize();qh=frame(lat,f).multiply(HD[S].q);const w=H.g.clone().sub(HD[S].off.clone().multiplyScalar(k).applyQuaternion(qh));sol=ik(sh,w,A.L1*k,A.L2*k,H.pole);if(s.av){const cm=this._cm||(this._cm=new M4());cm.compose(o.chest,s.Rc,one).multiply(_m.makeTranslation(-JR.chest.x,-JR.chest.y,-JR.chest.z));_im.copy(cm).invert();clearArm(sol,sh,A.L1,avL&&avL[S],avR);}if(!H.fd)fd=sol.W.clone().sub(sol.E);}
        if(sol.miss>0)fix.addScaledVector(sol.n,sol.miss*.6);o['a'+S]={c,qcl,sh,sol,qh};}
      r=o;if(fix.length()<.004||s.noFix)break;fix.y*=.5;P=P.clone().add(fix.clampLength(0,.1));}
    const thick=(d,a)=>{const S=new M4(),x=d.clone().normalize(),b=1-a;return S.set(k*(a+b*x.x*x.x),k*b*x.x*x.y,k*b*x.x*x.z,0,k*b*x.x*x.y,k*(a+b*x.y*x.y),k*b*x.y*x.z,0,k*b*x.x*x.z,k*b*x.y*x.z,k*(a+b*x.z*x.z),0,0,0,0,1);};
    this.set('pelvis',s.Rp,r.P);this.set('spine',r.qs,r.spine);this.set('chest',s.Rc,r.chest,mu?new M4().makeScale(k*(1+.16*mu),k,k*(1+.3*mu)):null);this.set('neck',r.qn,r.neck,mu?new M4().makeScale(k*(1+.3*mu),k,k*(1+.3*mu)):null);this.set('head',s.Rh,r.head);
    for(const S of 'LR'){const a=r['a'+S],A=REST['a'+S];this.set('clav'+S,a.qcl,a.c,mu?thick(A.u,1+.3*mu):null);const ud=a.sol.E.clone().sub(a.sh),f=a.sol.W.clone().sub(a.sol.E);
      const qu=frame(ud,a.sol.p).multiply(A.qu),qf=frame(f,a.sol.p).multiply(A.qf);
      const rel=qf.clone().invert().multiply(a.qh),ax=A.f.clone().normalize(),dt=rel.x*ax.x+rel.y*ax.y+rel.z*ax.z;let tw=2*Math.atan2(dt,rel.w);tw=Math.atan2(Math.sin(tw),Math.cos(tw));a.tw=tw;a.lat=rel;
      const q1=qf.clone().multiply(new Q4().setFromAxisAngle(ax,tw*.2)),q2=qf.clone().multiply(new Q4().setFromAxisAngle(ax,tw*.65));
      this.set('uarm'+S,qu,a.sh,mu?thick(A.u,1+.5*mu):null);this.set('farm'+S,q1,a.sol.E,mu?thick(A.f,1+.32*mu):null);this.set('farmb'+S,q2,a.sol.E.clone().add(JR['farmb'+S].clone().sub(JR['farm'+S]).multiplyScalar(k).applyQuaternion(qf)),mu?thick(A.f,1+.18*mu):null);this.set('hand'+S,a.qh,a.sol.W);
      const L=REST['l'+S],h=r.P.clone().add(off('pelvis','thigh'+S).applyQuaternion(s.Rp)),F=s['f'+S],l=ik(h,F.a,L.L1*k,L.L2*k,s['k'+S]);
      this.set('thigh'+S,frame(l.E.clone().sub(h),l.p).multiply(L.qu),h,mu?thick(L.u,1+.22*mu):null);this.set('shin'+S,frame(l.W.clone().sub(l.E),l.p).multiply(L.qf),l.E,mu?thick(L.f,1+.12*mu):null);this.set('foot'+S,F.q,l.W);}
    for(const [m,n,B] of this.att){m.matrix.copy(this.M[n]);if(B)m.matrix.multiply(B);m.matrixWorldNeedsUpdate=true;}
    if(s.av){this.sv={L:r.aL.sol.p.clone(),R:r.aR.sol.p.clone()};this.svT=avN;}this.r=r;return r;}
}
/* foot from the ball-of-foot contact point */
const TOE=v(0,-.074,.125);
const foot=(t,yaw,pit=0,k=1)=>{const q=qY(yaw*D).multiply(qX(pit*D));return {a:t.clone().sub(TOE.clone().multiplyScalar(k).applyQuaternion(q)).add(v(0,.022*k,0)),q};};
function blend(a,b,t){const V=(x,y)=>x.clone().lerp(y,t),Q=(x,y)=>x.clone().slerp(y,t),H=(x,y)=>({g:V(x.g,y.g),lat:V(x.lat,y.lat),pole:V(x.pole,y.pole),fd:x.fd&&y.fd?V(x.fd,y.fd):null,reach:lerp(x.reach||0,y.reach||0,t)}),Fo=(x,y)=>({a:V(x.a,y.a),q:Q(x.q,y.q)});
  return {P:V(a.P,b.P),Rp:Q(a.Rp,b.Rp),Rc:Q(a.Rc,b.Rc),Rh:Q(a.Rh,b.Rh),hL:H(a.hL,b.hL),hR:H(a.hR,b.hR),fL:Fo(a.fL,b.fL),fR:Fo(a.fR,b.fR),kL:V(a.kL,b.kL),kR:V(a.kR,b.kR)};}
/* ---- headgear in head rest space ---- */
const HC=v(0,1.692,.045);
function shellGeo(rx,ry,rz,edge,nth=14,nph=48){const p=[],ix=[],uv=[];for(let j=0;j<=nph;j++){const f=j/nph*2*Math.PI,ye=edge(f);for(let i=0;i<=nth;i++){const u=i/nth;let y=ry,r=0;const tot=Math.PI/2+Math.max(0,-ye)*8;
      if(ye>=0){const th=u*Math.acos(clamp(ye/ry,-1,1));y=ry*Math.cos(th);r=Math.sin(th);}else{const s=u*tot;if(s<Math.PI/2){y=ry*Math.cos(s);r=Math.sin(s);}else{y=-(s-Math.PI/2)/8;r=1-Math.pow(-y*4,2)*.5;}}
      p.push(rx*r*Math.sin(f),y,rz*r*Math.cos(f));uv.push(j/nph,u);}}
  const w=nth+1;for(let j=0;j<nph;j++)for(let i=0;i<nth;i++){const a=j*w+i;ix.push(a,a+1,a+w,a+w,a+1,a+w+1);}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return g;}
function brimGeo(rx,rz,y,len,half,drop,arch){const p=[],ix=[],n=20,m=5;for(let s=0;s<2;s++)for(let j=0;j<=n;j++){const t=j/n*2-1,f=t*half;for(let i=0;i<=m;i++){const u=i/m,L=len*Math.sqrt(Math.max(0,1-t*t*.98))*u;p.push(rx*Math.sin(f)*(1+u*.06),y-L*drop-arch*t*t*u*.7-s*.004,rz*Math.cos(f)+L);}}
  const w=m+1,o=(n+1)*w;for(let s=0;s<2;s++)for(let j=0;j<n;j++)for(let i=0;i<m;i++){const a=s*o+j*w+i;s?ix.push(a,a+w,a+1,a+w,a+w+1,a+1):ix.push(a,a+1,a+w,a+w,a+1,a+w+1);}
  for(let j=0;j<n;j++){const a=j*w+m,b=o+a;ix.push(a,b,a+w,a+w,b,b+w);}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(ix);g.computeVertexNormals();return g;}
function headgear(st){const G=new T.Group(),hel=st.helmet;const M=new T.MeshPhysicalMaterial({color:st.hat,roughness:hel?.22:.88,clearcoat:hel?1:0,clearcoatRoughness:.06,side:T.DoubleSide});
  const edge=hel?f=>{const c=Math.cos(f),l=Math.exp(-((f-Math.PI*(st.lh?1.5:.5))**2)/.16);return lerp(-.018,.047,sm((c-.35)/.5))-.062*l-.012*sm(-c);}:f=>lerp(.022,.058,sm((Math.cos(f)+.4)/1.2));
  const a=new T.Mesh(hel?shellGeo(.114,.151,.134,edge,18):shellGeo(.1015,.139,.1215,edge),M),b=new T.Mesh(hel?brimGeo(.112,.128,.047,.062,1.0,.18,.012):brimGeo(.098,.115,.056,.075,1.05,.3,.028),M);
  for(const m of [a,b]){m.position.copy(HC);m.castShadow=true;m.receiveShadow=true;G.add(m);}
  if(hel){const e=new T.Mesh(new T.TorusGeometry(.011,.003,6,16),new T.MeshStandardMaterial({color:'#050505',roughness:.6}));e.position.set(st.lh?-.1165:.1165,1.672,.048);e.rotation.y=Math.PI/2;G.add(e);}
  else{const e=new T.Mesh(new T.SphereGeometry(.008,8,6),M);e.position.set(0,1.831,.045);G.add(e);}
  const lg=new T.Mesh(new T.PlaneGeometry(.055,.05),new T.MeshStandardMaterial({map:ctex(cnv(128,128,g=>{g.font='900 118px Oswald,Impact,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillStyle=st.ink2&&st.ink2!=='#ffffff'?st.ink2:'#f4f0e2';g.fillText((st.word||'T')[0],64,70);})),transparent:true,roughness:.7}));
  lg.position.set(0,1.692+(hel?.082:.09),.045+(hel?.118:.102));lg.rotation.x=hel?-.55:-.62;G.add(lg);return G;}
function catMask(st){const G=new T.Group(),m=new T.MeshStandardMaterial({color:'#191b20',metalness:.7,roughness:.35});const bar=(pts,r=.0042)=>{const e=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),14,r,6),m);G.add(e);};
  for(const y of [.055,.022,-.03,-.065,-.1])bar([v(-.1,1.69+y,.09),v(-.065,1.69+y,.17),v(0,1.69+y,.195),v(.065,1.69+y,.17),v(.1,1.69+y,.09)]);for(const x of [-.04,.04])bar([v(x,1.75,.175),v(x*1.05,1.69,.19),v(x,1.585,.175)]);return G;}
/* ---- surface nets for gloves ---- */
function nets(f,lo,hi,n){const s=[0,1,2].map(i=>Math.round((hi[i]-lo[i])/n)+1),id=(x,y,z)=>x+s[0]*(y+s[1]*z),F=new Float32Array(s[0]*s[1]*s[2]);
  for(let z=0;z<s[2];z++)for(let y=0;y<s[1];y++)for(let x=0;x<s[0];x++)F[id(x,y,z)]=f(lo[0]+x*n,lo[1]+y*n,lo[2]+z*n);
  const P=[],ix=[],vi=new Int32Array(F.length).fill(-1);for(let z=0;z<s[2]-1;z++)for(let y=0;y<s[1]-1;y++)for(let x=0;x<s[0]-1;x++){let c=0,p=[0,0,0];const g=(a,b,q)=>F[id(x+a,y+b,z+q)];
    for(let e=0;e<12;e++){const ax=e>>2,u=e&1,w=(e>>1)&1,A=[0,0,0],B=[0,0,0];A[(ax+1)%3]=B[(ax+1)%3]=u;A[(ax+2)%3]=B[(ax+2)%3]=w;B[ax]=1;const a=g(...A),b=g(...B);if((a<0)!==(b<0)){const t=a/(a-b);for(let i=0;i<3;i++)p[i]+=A[i]+(B[i]-A[i])*t;c++;}}
    if(c){vi[id(x,y,z)]=P.length/3;P.push(lo[0]+(x+p[0]/c)*n,lo[1]+(y+p[1]/c)*n,lo[2]+(z+p[2]/c)*n);}}
  for(let z=1;z<s[2]-1;z++)for(let y=1;y<s[1]-1;y++)for(let x=1;x<s[0]-1;x++){const a=F[id(x,y,z)]<0;const Q=(b,q)=>{const [i,j,k,l]=q;(a?ix.push(i,j,k,i,k,l):ix.push(i,k,j,i,l,k));};
    if(a!==(F[id(x+1,y,z)]<0))Q(0,[vi[id(x,y-1,z-1)],vi[id(x,y,z-1)],vi[id(x,y,z)],vi[id(x,y-1,z)]]);if(a!==(F[id(x,y+1,z)]<0))Q(1,[vi[id(x-1,y,z-1)],vi[id(x-1,y,z)],vi[id(x,y,z)],vi[id(x,y,z-1)]]);if(a!==(F[id(x,y,z+1)]<0))Q(2,[vi[id(x-1,y-1,z)],vi[id(x,y-1,z)],vi[id(x,y,z)],vi[id(x-1,y,z)]]);}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(ix);g.computeVertexNormals();return g;}
const smin=(a,b,k)=>{const h=clamp(.5+.5*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);};
const cap=(x,y,z,a,b,r1,r2)=>{const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],h=clamp(((x-a[0])*dx+(y-a[1])*dy+(z-a[2])*dz)/(dx*dx+dy*dy+dz*dz),0,1);return Math.hypot(x-a[0]-dx*h,y-a[1]-dy*h,z-a[2]-dz*h)-lerp(r1,r2??r1,h);};
const MITT_F=nets((x,y,z)=>{let d=1;for(let i=0;i<4;i++){const u=-.06+i*.034,k=[-.075,-.02,.032,.08][i];d=smin(d,cap(x,y,z,[u,.05,-.005],[k*.9+.0,.16,-.004],.022,.02),.012);d=smin(d,cap(x,y,z,[k*.9,.16,-.004],[k*1.05,.255-(i===0?.03:0),.045],.02,.014),.01);}
  d=smin(d,cap(x,y,z,[.05,.03,.012],[.12,.12,.045],.026,.02),.015);d=smin(d,cap(x,y,z,[.12,.12,.045],[.135,.2,.075],.02,.014),.012);d=smin(d,cap(x,y,z,[0,-.02,-.002],[0,.07,-.008],.052,.055),.03);
  const web=Math.max(cap(x,y,z,[.1,.1,.03],[.105,.21,.05],.045,.045),Math.abs(z-.02-(y-.08)*.22)-.007);d=Math.min(d,web);const pk=Math.hypot(x-.03,y-.1,z-.085)-.066;return Math.max(d,-pk);},[-.14,-.1,-.08],[.2,.3,.12],.0085);
const MITT_C=nets((x,y,z)=>{const r=Math.hypot(x-.02,y-.1),e=Math.max(Math.hypot(x-.02,(y-.1)*.95)-.145,Math.abs(z-.01-r*r*2.2)-.024);const rim=Math.hypot(Math.max(0,Math.abs(r-.125)),z-.055)-.03;let d=smin(e,rim,.02);d=smin(d,cap(x,y,z,[0,-.06,0],[0,.03,0],.05,.055),.03);return d;},[-.2,-.13,-.07],[.22,.31,.14],.0095);
const gloveMat=c=>{const m=new T.MeshStandardMaterial({color:c,roughness:.5});m.onBeforeCompile=s=>{s.uniforms.tN={value:NOISE};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vRest;').replace('#include <begin_vertex>','#include <begin_vertex>\nvRest=position;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\nuniform sampler2D tN;varying vec3 vRest;${BUMP}`).replace('#include <color_fragment>',`#include <color_fragment>\nfloat gn=texture2D(tN,vRest.xy*6.).x;diffuseColor.rgb*=.65+.7*gn;`).replace('#include <normal_fragment_maps>','normal=bumpN(normal,-vViewPosition,texture2D(tN,vRest.xy*14.).z*.0016);');};return m;};
/* ================= bat & ball ================= */
const BATP=[[0,-.062],[.018,-.0615],[.0255,-.055],[.0262,-.048],[.0215,-.04],[.0145,-.03],[.0125,-.01],[.012,.08],[.0122,.16],[.0132,.25],[.0155,.33],[.0195,.41],[.0245,.49],[.0292,.57],[.0322,.64],[.0333,.7],[.0333,.755],[.0318,.776],[.027,.787],[.019,.79],[.013,.784],[0,.782]];
const batTex=ctex(cnv(256,2048,(g,w,h)=>{const Y=y=>h-(y+.062)/.852*h;g.fillStyle='#8b5a30';g.fillRect(0,0,w,h);
  for(let i=0;i<220;i++){const x=rng()*w,a=rng();g.strokeStyle=a<.5?`rgba(58,30,12,${.12+rng()*.25})`:`rgba(214,160,98,${.08+rng()*.14})`;g.lineWidth=.6+rng()*2.4;g.beginPath();g.moveTo(x,0);for(let y=0;y<=h;y+=64)g.lineTo(x+Math.sin(y*.004+i)*7+(rng()-.5)*3,y);g.stroke();}
  for(let i=0;i<5000;i++){g.fillStyle='rgba(45,22,8,.32)';g.fillRect(rng()*w,rng()*h,1,4+rng()*9);}
  let q=g.createLinearGradient(0,Y(.34),0,Y(.19));q.addColorStop(0,'rgba(16,8,3,0)');q.addColorStop(1,'rgba(16,8,3,.88)');g.fillStyle=q;g.fillRect(0,Y(.34),w,h);
  for(let i=0;i<420;i++){g.fillStyle=`rgba(12,7,3,${rng()*.4})`;g.fillRect(rng()*w,Y(.17+rng()*.13),3+rng()*14,1+rng()*5);}
  g.save();g.translate(w/2,Y(.5));g.rotate(-Math.PI/2);g.fillStyle='rgba(24,10,3,.86)';g.textAlign='center';g.textBaseline='middle';g.font='900 54px "Zen Kaku Gothic New",sans-serif';g.fillText('人生五打席',0,-6);g.font='600 20px Oswald,sans-serif';g.fillText('PRO MODEL  84cm  900g',0,38);g.restore();
  g.fillStyle='rgba(235,232,224,.2)';for(let i=0;i<7;i++){g.beginPath();g.ellipse(rng()*w,Y(.6+rng()*.11),12+rng()*9,17+rng()*9,rng()*3,0,7);g.fill();}}));
const batMat=new T.MeshPhysicalMaterial({map:batTex,roughness:.38,clearcoat:.65,clearcoatRoughness:.22});
const batG=new T.LatheGeometry(BATP.map(p=>new T.Vector2(...p)),28);{const u=batG.attributes.uv,p=batG.attributes.position;for(let i=0;i<u.count;i++)u.setY(i,(p.getY(i)+.062)/.852);}
const bat=new T.Mesh(batG,batMat);bat.castShadow=bat.receiveShadow=true;bat.matrixAutoUpdate=false;bat.frustumCulled=false;scene.add(bat);
const ghost=new T.Mesh(batG,new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.1,depthWrite:false}));ghost.matrixAutoUpdate=false;ghost.frustumCulled=false;ghost.visible=false;scene.add(ghost);
const TR=14,trG=new T.BufferGeometry();{trG.setAttribute('position',new T.BufferAttribute(new Float32Array(TR*5*3),3));trG.setAttribute('a',new T.BufferAttribute(new Float32Array(TR*5),1));const ix=[];for(let i=0;i<TR-1;i++)for(let j=0;j<4;j++){const a=i*5+j;ix.push(a,a+1,a+5,a+5,a+1,a+6);}trG.setIndex(ix);}
const trail=new T.Mesh(trG,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,vertexShader:'attribute float a;varying float vA;void main(){vA=a;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying float vA;uniform float L;void main(){gl_FragColor=vec4(vec3(.30,.19,.105)*L,vA);}',uniforms:{L:{value:1}}}));trail.frustumCulled=false;scene.add(trail);
/* ball: seam texture (equirect), motion-blurred over the shutter in the shader so the spin reads like it does to a hitter */
const seamPts=[];for(let i=0;i<400;i++){const t=i/400*2*Math.PI,a=.4;const x=Math.cos(t)*(1-a)+Math.cos(3*t)*a*.62,y=Math.sin(t)*(1-a)-Math.sin(3*t)*a*.62,z=1.12*Math.sin(2*t)*.72;const l=Math.hypot(x,y,z);seamPts.push([x/l,y/l,z/l]);}
const ballTex=(()=>{const w=512,h=256,d=new Uint8Array(w*h*4);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const ph=(i+.5)/w*2*Math.PI-Math.PI,th=(j+.5)/h*Math.PI,x=Math.sin(th)*Math.cos(ph),y=Math.cos(th),z=Math.sin(th)*Math.sin(ph);let m=9,k=0;
    for(let q=0;q<400;q++){const p=seamPts[q],e=(p[0]-x)**2+(p[1]-y)**2+(p[2]-z)**2;if(e<m){m=e;k=q;}}m=Math.sqrt(m);
    const P=seamPts[k],N=seamPts[(k+1)%400],tx=N[0]-P[0],ty=N[1]-P[1],tz=N[2]-P[2],tl=Math.hypot(tx,ty,tz)||1,al=((x-P[0])*tx+(y-P[1])*ty+(z-P[2])*tz)/tl+k*.0215;
    const st=(m<.105&&m>.012)?clamp(1.35-Math.abs(((al+m*.55)*17)%1-.5)*5.2,0,1)*clamp((.105-m)*40,0,1):0,ln=clamp(1-m/.014,0,1);const o=(j*w+i)*4;
    d[o]=lerp(236,176,Math.max(st,ln*.35));d[o+1]=lerp(232,24,Math.max(st,ln*.35));d[o+2]=lerp(220,26,Math.max(st,ln*.35));d[o+3]=clamp(m*9,0,1)*255;}
  const t=new T.DataTexture(d,w,h);t.wrapS=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearFilter;t.needsUpdate=true;return t;})();
const ballM=new T.MeshStandardMaterial({color:'#ffffff',roughness:.5});const bU={tB:{value:ballTex},tN:{value:NOISE},q0:{value:new T.Matrix3()},ax:{value:v(1,0,0)},sw:{value:0},boost:{value:0}};
ballM.onBeforeCompile=s=>{Object.assign(s.uniforms,bU);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vRest;').replace('#include <begin_vertex>','#include <begin_vertex>\nvRest=normalize(position);');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\nuniform sampler2D tB,tN;uniform mat3 q0;uniform vec3 ax;uniform float sw,boost;varying vec3 vRest;
vec3 rotA(vec3 p,vec3 a,float t){float c=cos(t),s=sin(t);return p*c+cross(a,p)*s+a*dot(a,p)*(1.-c);}`)
  .replace('#include <color_fragment>',`vec3 acc=vec3(0.);vec3 p0=normalize(vRest);for(int i=0;i<10;i++){vec3 p=q0*rotA(p0,ax,-sw*(float(i)/9.-.5));vec4 t=textureLod(tB,vec2(atan(p.z,p.x)/6.28318+.5,acos(clamp(p.y,-1.,1.))/3.14159),0.);acc+=pow(t.rgb,vec3(2.2));}
diffuseColor.rgb=acc/10.;{vec3 p=q0*p0;diffuseColor.rgb*=mix(vec3(1.),vec3(.86,.78,.66),smoothstep(.55,.9,texture2D(tN,p.xy*.7).x)*.55);}`).replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=diffuseColor.rgb*boost;');};
const ball=new T.Mesh(new T.SphereGeometry(.0366,28,20),ballM);ball.castShadow=true;ball.frustumCulled=false;scene.add(ball);
const ballQ=new Q4();const xb=[0,1,2,3,4].map(()=>{const m=new T.Mesh(ball.geometry,new T.MeshStandardMaterial({color:'#e8e4d8',roughness:.55}));m.castShadow=true;m.visible=false;scene.add(m);return m;});
/* ================= ground ================= */
const gU={tN:{value:NOISE},dInf:{value:0},cage:{value:0},cG1:{value:col('#2c5a22')},cD:{value:col('#7d5233')},wet:{value:0}};
const groundM=new T.MeshStandardMaterial({color:'#ffffff',roughness:.95});
groundM.onBeforeCompile=s=>{Object.assign(s.uniforms,gU);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;').replace('#include <begin_vertex>','#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xyz;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\nuniform sampler2D tN;uniform float dInf,cage;uniform vec3 cG1,cD;varying vec3 vW;float gH;float gR;${BUMP}
float aas(float d){float w=max(fwidth(d),.001);return 1.-smoothstep(-w,w,d);}
float fence0(vec2 p){return 100.;}float r0Far(vec2 p){return length(p);}float seg(vec2 p,vec2 a,vec2 b){vec2 d=b-a;return length(p-a-d*clamp(dot(p-a,d)/dot(d,d),0.,1.));}
float rect(vec2 p,vec2 c,vec2 h){vec2 q=abs(p-c)-h;return length(max(q,0.))+min(max(q.x,q.y),0.);}`)
  .replace('#include <color_fragment>',`{vec2 p=vec2(vW.x,-vW.z);float dist=length(vViewPosition);
vec4 n0=texture2D(tN,p*.021),n1=texture2D(tN,p*.13+.3),n2=texture2D(tN,p*.93),n3=texture2D(tN,mat2(.8,.6,-.6,.8)*p*2.3),n4=texture2D(tN,mat2(.6,-.8,.8,.6)*p*7.1);
float jit=(n2.x-.5)*.10+(n3.y-.5)*.05;
float home=length(p-vec2(0.,-.2))-3.96+jit;float arc=max(length(p-vec2(0.,18.44))-29.+jit,abs(p.x)-p.y-6.+jit);
vec2 q=vec2(p.x+p.y,p.y-p.x)*.70710678;float sq=max(abs(q.x-13.716),abs(q.y-13.716))-12.35+jit;
float dirt=min(home,max(arc,-sq));dirt=min(dirt,length(p-vec2(13.72,13.72))-2.9+jit);dirt=min(dirt,length(p-vec2(-13.72,13.72))-2.9+jit);dirt=min(dirt,length(p-vec2(0.,18.44))-2.74+jit);if(dInf>.5)dirt=min(dirt,arc);if(dInf>1.5)dirt=min(dirt,(r0Far(p)-fence0(p))+jit*4.);
float an=min(1.,abs(degrees(atan(p.x,p.y)))/45.);float fen=122.-22.*pow(an,1.4);float r=length(p);if(p.y>0.&&abs(p.x)<p.y*1.12)dirt=min(dirt,fen-4.6-r+jit*3.);
float fo=(abs(p.x)-p.y)*.7071;dirt=min(dirt,max(10.4-fo+jit*3.,-(p.y+abs(p.x)-6.)));if(p.y<3.)dirt=min(dirt,13.6-r+jit*3.);
float D0=smoothstep(-.02-fwidth(dirt),.02+fwidth(dirt),-dirt);if(cage>.5)D0=0.;
// grass: mowing direction, clumps, blades
vec2 ck=floor(p/vec2(6.));float chk=mod(ck.x+ck.y,2.);vec2 e=abs(fract(p/6.)-.5);if(cage>.5)chk=.5;
float bl=n4.z*.5+n3.z*.5;vec3 g=cG1*(.62+.55*n2.x)*mix(.86,1.2,chk)*(.8+.42*n1.x);g=mix(g,g*vec3(1.35,1.18,.72),smoothstep(.5,.85,n0.w)*.45);g*=mix(1.,.45+1.1*bl,exp(-dist*.05));
// dirt: raked clay with moisture and grit
vec3 d=cD*(.78+.45*n1.x)*(.88+.28*n2.y);d*=mix(vec3(1.),vec3(.72,.68,.66),smoothstep(.45,.75,n0.x)*.6);float n5=texture2D(tN,mat2(.28,.96,-.96,.28)*p*17.3).z;float grit=smoothstep(.95,1.35,n4.z+n5);d=mix(d,d*1.45,grit*.45*exp(-dist*.12));d*=1.-.4*smoothstep(1.05,.62,n4.z+n5)*exp(-dist*.1);
float bx=exp(-pow(length((p-vec2(sign(p.x)*.98,-.02))*vec2(1.5,.95)),4.));float scuff=smoothstep(.35,.7,n3.x)*bx;d*=1.-.28*bx+.2*scuff;
float rk=sin(length(p-vec2(0.,-.2))*62.+n2.x*5.)*(1.-bx)*step(home,0.);
vec3 c=mix(g,d,D0);gH=mix(bl*.02,n3.x*.0035+n4.z*.0035+n2.x*.006+scuff*.008+rk*.0008,D0);
// chalk
float L=1.;if(cage<.5||cage>1.5){}
{float w=.035;L=min(L,rect(p,vec2(0.,0.),vec2(0.))+9.);vec2 b=vec2(abs(p.x)-.978,p.y+.085);float bxr=abs(rect(b,vec2(0.),vec2(.61,.915)))-w;L=min(L,bxr);
 if(p.y>.35||length(p)>2.2){vec2 a=vec2(abs(p.x),p.y+.43);float fl=max(abs(a.x-a.y)*.7071-.04,2.4-a.y);if(cage<.5)L=min(L,fl);}
 float cb=min(max(abs(abs(p.x)-.55)-w,max(p.y+1.02,-3.2-p.y)),max(abs(p.y+3.2)-w,abs(p.x)-.585));L=min(L,cb);}
float ch=aas(L+(n3.y-.5)*.018+(n4.z-.5)*.016)*smoothstep(.12,.5,n3.x+.35*n4.z);if(p.y>4.)ch=aas(L)*.92;ch*=1.-.75*bx*step(abs(p.x),1.9)*smoothstep(.4,.6,n2.x);
c=mix(c,vec3(.78,.77,.73),ch*.9);gH+=ch*.004;gR=mix(.92,.97,D0);
diffuseColor.rgb=c;}`).replace('#include <roughnessmap_fragment>','float roughnessFactor=gR;')
  .replace('#include <normal_fragment_maps>','{float f=exp(-length(vViewPosition)*.09);normal=normalize(mix(normal,bumpN(normal,-vViewPosition,gH),f));}');};
const ground=new T.Mesh(new T.PlaneGeometry(900,900).rotateX(-Math.PI/2),groundM);ground.receiveShadow=true;scene.add(ground);
/* shared park pieces */
const std=(c,r=.8,m=0,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
const white=std('#e9e8e2',.55);const plate=(()=>{const s=new T.Shape();s.moveTo(-.216,0);s.lineTo(.216,0);s.lineTo(.216,-.216);s.lineTo(0,-.432);s.lineTo(-.216,-.216);const g=new T.ExtrudeGeometry(s,{depth:.012,bevelEnabled:true,bevelSize:.012,bevelThickness:.008,bevelSegments:2});g.rotateX(-Math.PI/2);
  const m=new T.Mesh(g,white);m.position.y=.0;m.receiveShadow=true;return m;})();scene.add(plate);
const park=new T.Group(),cageG=new T.Group();scene.add(park,cageG);
{// mound
  const pr=[[2.74,0],[2.4,.045],[1.9,.12],[1.35,.2],[.95,.246],[0,.25]].map(p=>new T.Vector2(...p));const g=new T.LatheGeometry(pr,48);const m=std('#ffffff',.97);m.onBeforeCompile=groundM.onBeforeCompile;m.side=T.DoubleSide;const o=new T.Mesh(g,m);o.position.z=-18.44;o.receiveShadow=true;park.add(o);
  const rb=new T.Mesh(new T.BoxGeometry(.61,.03,.152),white);rb.position.set(0,.256,-18.52);rb.receiveShadow=true;park.add(rb);
  for(const b of [[13.72,13.72],[0,27.43],[-13.72,13.72]]){const o=new T.Mesh(new T.BoxGeometry(.38,.09,.38),white);o.position.set(b[0],.03,-b[1]);o.rotation.y=Math.PI/4;park.add(o);}}
/* merge helper */
class MB{constructor(){this.p=[];this.c=[];this.u=[];}quad(a,b,c,d,k,uv){for(const [q,i] of [[a,0],[b,1],[c,2],[a,0],[c,2],[d,3]]){this.p.push(...q);this.c.push(k.r,k.g,k.b);this.u.push(...(uv?uv[i]:[0,0]));}}
  box(x0,y0,z0,x1,y1,z1,k){const P=(x,y,z)=>[x?x1:x0,y?y1:y0,z?z1:z0];this.quad(P(0,0,1),P(1,0,1),P(1,1,1),P(0,1,1),k);this.quad(P(1,0,0),P(0,0,0),P(0,1,0),P(1,1,0),k);this.quad(P(0,1,1),P(1,1,1),P(1,1,0),P(0,1,0),k);this.quad(P(1,0,1),P(1,0,0),P(1,1,0),P(1,1,1),k);this.quad(P(0,0,0),P(0,0,1),P(0,1,1),P(0,1,0),k);}
  geo(){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('color',new T.Float32BufferAttribute(this.c,3));g.setAttribute('uv',new T.Float32BufferAttribute(this.u,2));g.computeVertexNormals();return g;}}
/* crowd sprites */
const crowdTex=ctex(cnv(1024,256,(g,W)=>{for(let k=0;k<16;k++){const x=(k%8)*128+64,y=(k>>3)*128,s=['#d8a27c','#c98f68','#e2b48f','#b97e58'][k%4];g.save();g.translate(x,y+128);const up=k>=8;
    g.fillStyle='#4a4a4a';g.fillRect(-26,-16,52,16);const q=g.createLinearGradient(-30,0,30,0);q.addColorStop(0,'#8c8c8c');q.addColorStop(.4,'#f2f2f2');q.addColorStop(1,'#a0a0a0');g.fillStyle=q;g.beginPath();g.moveTo(-28,-10);g.quadraticCurveTo(-34,-62,-12,-66);g.lineTo(12,-66);g.quadraticCurveTo(34,-62,28,-10);g.fill();
    g.strokeStyle='#d0d0d0';g.lineCap='round';g.lineWidth=12;g.beginPath();if(up){g.moveTo(-24,-56);g.lineTo(-34,-92-k);g.moveTo(24,-56);g.lineTo(32,-88-k);}else{g.moveTo(-25,-54);g.lineTo(-29,-28);g.lineTo(-6,-20);g.moveTo(25,-54);g.lineTo(29,-28);g.lineTo(6,-20);}g.stroke();
    g.fillStyle=s;for(const e of up?[[-35,-98-k],[33,-94-k]]:[[-4,-20],[4,-19]]){g.beginPath();g.arc(...e,6.5,0,7);g.fill();}g.fillRect(-6,-74,12,12);g.beginPath();g.ellipse(0,-86,12.5,15,0,0,7);g.fill();g.fillStyle='rgba(60,25,12,.55)';g.fillRect(-7,-88,4,2);g.fillRect(3,-88,4,2);g.fillRect(-4,-78,8,1.6);
    g.fillStyle=k%3===0?'#16265a':k%5===1?'#a02420':'#171210';g.beginPath();g.ellipse(0,-92,14,11.5,0,Math.PI,0);g.fill();if(k%3===0)g.fillRect(-15,-93,30,3.5);else if(k%4===2){g.fillRect(-14,-93,5,22);g.fillRect(9,-93,5,22);}g.restore();}}));
const crowdU={t:{value:0},ex:{value:0},lit:{value:1}};
const crowdM=new T.MeshLambertMaterial({map:crowdTex,alphaTest:.32,side:T.DoubleSide});crowdM.onBeforeCompile=s=>{Object.assign(s.uniforms,crowdU);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float t,ex;attribute vec4 inf;varying vec3 vT;').replace('#include <uv_vertex>',`#include <uv_vertex>\n{float a=step(1.-ex*.95,fract(inf.y*7.31));float k=floor(inf.x*8.);vMapUv=(uv+vec2(k,a>.5?0.:1.))/vec2(8.,2.);vT=vec3(inf.y,inf.z,inf.w);}`)
  .replace('#include <begin_vertex>','vec3 transformed=position;{float h=fract(inf.y*13.7);transformed.y+=max(0.,sin(t*(5.+h*4.)+h*40.))*.16*ex*step(.3,h);transformed.x+=sin(t*(.6+h)+h*30.)*.02;}').replace('#include <beginnormal_vertex>','vec3 objectNormal=vec3(0.,.55,.83);');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vT;').replace('#include <map_fragment>','{vec4 m=texture2D(map,vMapUv);float sat=max(m.r,max(m.g,m.b))-min(m.r,min(m.g,m.b));diffuseColor=vec4(mix(m.rgb*vT,m.rgb,smoothstep(.03,.09,sat)),m.a);}');};
const CC=['#e8e8ea','#e8e8ea','#1b2c63','#1b2c63','#d9d2c3','#a4231f','#28292d','#5b6d8a','#c8ccd2','#e0b23a','#3c5a48','#7a5a48'].map(col);
function crowdMesh(list){const g=new T.InstancedBufferGeometry();const q=new T.PlaneGeometry(1.08,1.12);q.translate(0,.56,0);g.index=q.index;g.attributes.position=q.attributes.position;g.attributes.normal=q.attributes.normal;g.attributes.uv=q.attributes.uv;
  const m=new T.InstancedMesh(g,crowdM,list.length),inf=new Float32Array(list.length*4);const o=new T.Object3D();list.forEach((p,i)=>{o.position.set(p[0],p[1],p[2]);o.rotation.y=Math.atan2(-p[0],-6-p[2]);const s=.92+rng()*.18;o.scale.set(s,s,s);o.updateMatrix();m.setMatrixAt(i,o.matrix);const c=CC[rng()*CC.length|0],k=.7+rng()*.5;inf.set([rng(),c.r*k,c.g*k,c.b*k],i*4);});
  g.setAttribute('inf',new T.InstancedBufferAttribute(inf,4));m.frustumCulled=false;return m;}
const adTex=ctex(cnv(4096,128,(g,W,H)=>{const A=[['夜間飛行珈琲','#7a1f1a','#fff'],['ヒガシノ運輸','#f0c419','#1a1a1a'],['青葉信用金庫','#0d3f7a','#fff'],['眼鏡のよふかし堂','#e8e8e4','#b01818'],['人生五打席','#0f4a33','#ffd75a'],['鳴神坂製作所','#d9dfe6','#123a7a'],['KITAMURA GLOVE','#16181d','#e8b04a'],['銭湯ひかり','#1b6f8f','#fff']];const w=W/8;A.forEach((a,i)=>{g.fillStyle=a[1];g.fillRect(i*w,0,w,H);g.fillStyle=a[2];g.font='900 74px "Zen Kaku Gothic New",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(a[0],i*w+w/2,H/2+4,w-50);});}));adTex.wrapS=T.RepeatWrapping;
const roofTex=ctex(cnv(256,64,(g,w,h)=>{g.fillStyle='#0a0b0d';g.fillRect(0,0,w,h);for(let y=0;y<4;y++)for(let x=0;x<12;x++){const q=g.createRadialGradient(x*21+11,y*16+8,1,x*21+11,y*16+8,8);q.addColorStop(0,'#fff');q.addColorStop(.6,'#fff6e2');q.addColorStop(1,'#20201c');g.fillStyle=q;g.beginPath();g.arc(x*21+11,y*16+8,7.5,0,7);g.fill();}}));
const lampM=new T.MeshBasicMaterial({map:roofTex,color:new T.Color(11,10.4,9.2),fog:false,side:T.DoubleSide});
const haloTex=ctex(cnv(128,128,g=>{const q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,.9)');q.addColorStop(.15,'rgba(255,255,255,.28)');q.addColorStop(.5,'rgba(255,255,255,.05)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128);}));
/* scoreboard */
const sbC=cnv(1024,512,()=>{}),sbT=ctex(sbC);let sbKey=null;
function score(key){if(key===sbKey)return;sbKey=key;const [k,b,s,ty]=key.split('|'),g=sbC.getContext('2d');g.fillStyle='#030404';g.fillRect(0,0,1024,512);g.textBaseline='middle';g.textAlign='left';
  const N=['中','二','右','一','左','三','遊','捕','投'],A=['佐久間','遠藤','相良','本城','滝口','牧野','三浦','大友','片桐'],B=['小早川','宮下','榊','郷田','有村','真壁','椎名','黒沢','氷室'];g.font='700 34px "Zen Kaku Gothic New",sans-serif';
  for(let i=0;i<9;i++){const y=66+i*48;g.fillStyle='#ffb84a';g.fillText(N[i],24,y);g.fillStyle='#f4efe0';g.fillText(A[i],76,y);g.fillStyle='#ffb84a';g.fillText(N[8-i],800,y);g.fillStyle='#f4efe0';g.fillText(B[i],852,y);}
  g.strokeStyle='#2c302d';g.lineWidth=3;g.strokeRect(236,20,540,180);g.font='700 40px Oswald,sans-serif';g.fillStyle='#f4efe0';for(let i=0;i<9;i++){g.fillText(i+1,256+i*56,48);g.fillText(i<6?[0,1,0,0,2,0][i]:'',256+i*56,108);g.fillText(i<5?[0,0,3,0,0][i]:'',256+i*56,166);}
  g.fillStyle='#ffb84a';g.font='700 150px Oswald,sans-serif';g.textAlign='right';g.fillText(k||'',610,330);g.font='700 44px Oswald,sans-serif';if(k){g.textAlign='left';g.fillText('km/h',630,366);g.font='700 40px "Zen Kaku Gothic New",sans-serif';g.fillText(ty||'',630,300);}
  g.textAlign='left';g.font='700 48px Oswald,sans-serif';[['B',+b,3,'#39e07a'],['S',+s,2,'#ffd23c'],['O',1,2,'#ff4a3c']].forEach(([l,n,m,c],i)=>{const x=250+i*180;g.fillStyle='#f4efe0';g.fillText(l,x,460);for(let j=0;j<m;j++){g.fillStyle=j<n?c:'#1c201d';g.beginPath();g.arc(x+54+j*42,460,15,0,7);g.fill();}});
  sbT.needsUpdate=true;}
score('|0|0|');
/* 1つの大きな群れを方角ごとに分ける。並び・色・形は同じまま、画面の外の組は描かれない */
function sectors(m,step,pad){const n=m.count,B=new Map(),M=m.instanceMatrix.array,C=m.instanceColor&&m.instanceColor.array,I=m.geometry.attributes.inf,G=new T.Group();
  for(let i=0;i<n;i++){const k=Math.floor((Math.atan2(M[i*16+12],-M[i*16+14])/D+180)/step);if(!B.has(k))B.set(k,[]);B.get(k).push(i);}
  for(const L of B.values()){let g=m.geometry;if(I){g=new T.InstancedBufferGeometry();g.index=m.geometry.index;for(const a of ['position','normal','uv'])g.attributes[a]=m.geometry.attributes[a];const f=new Float32Array(L.length*4);L.forEach((i,j)=>f.set(I.array.subarray(i*4,i*4+4),j*4));g.setAttribute('inf',new T.InstancedBufferAttribute(f,4));}
    const o=new T.InstancedMesh(g,m.material,L.length);L.forEach((i,j)=>o.instanceMatrix.array.set(M.subarray(i*16,i*16+16),j*16));if(C){o.instanceColor=new T.InstancedBufferAttribute(new Float32Array(L.length*3),3);L.forEach((i,j)=>o.instanceColor.array.set(C.subarray(i*3,i*3+3),j*3));}
    o.computeBoundingSphere();o.boundingSphere.radius+=pad;G.add(o);}
  return G;}
/* ---- build a park per crowd level ---- */
const PARKS={};
/* 球場の土台(lo=原っぱ mid=小さな球場 hi=大球場)+球場ごとの飾り(DECO) */
const PB={river:'lo',riverNY:'lo',school:'lo',nightpark:'lo',pref:'mid',campus:'mid',ocean:'mid',brick:'mid',kosh:'hi',mega:'hi'},SOFT={river:1,riverNY:1,school:1,nightpark:1},BARE={river:1,riverNY:1,school:1,nightpark:1,ocean:1,brick:1};
const winTex=(lit,base,glass)=>ctex(cnv(256,256,g=>{g.fillStyle=base;g.fillRect(0,0,256,256);for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.fillStyle=lit&&rng()<.34?['#ffe2a0','#fff3d0','#cfe2ff'][rng()*3|0]:glass;g.fillRect(x*32+5,y*32+7,22,18);}}));
const mkBox=(G,x,y,z,w,h,d,m,ry=0)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y+h/2,z);o.rotation.y=ry;G.add(o);return o;};
const mkCyl=(G,x,y,z,r1,r2,h,m)=>{const o=new T.Mesh(new T.CylinderGeometry(r1,r2,h,10),m);o.position.set(x,y+h/2,z);G.add(o);return o;};
const rep=(t,x,y)=>{const c=t.clone();c.wrapS=c.wrapT=T.RepeatWrapping;c.repeat.set(x,y);c.needsUpdate=true;return c;};
const sign=(G,x,y,z,w,h,draw,o={})=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:ctex(cnv(Math.round(256*w/h),256,draw)),roughness:.7,transparent:!!o.alpha,side:T.DoubleSide,...(o.em?{emissive:'#ffffff',emissiveIntensity:o.em}:{})}));if(o.em)m.material.emissiveMap=m.material.map;m.position.set(x,y,z);m.rotation.y=o.ry||0;G.add(m);return m;};
function canopy(G,list,cols,sy=1){const q=std('#ffffff',.95);q.onBeforeCompile=s=>{s.uniforms.tN={value:NOISE};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform sampler2D tN;varying vec3 vO;').replace('#include <begin_vertex>','vec4 iw=instanceMatrix*vec4(position,1.);vO=iw.xyz;vec3 transformed=position*(.72+.62*texture2D(tN,iw.xy*.045+iw.z*.03).x);');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D tN;varying vec3 vO;').replace('#include <color_fragment>','#include <color_fragment>\nfloat lf=texture2D(tN,vec2(vO.x+vO.z,vO.y)*.23).z*.6+texture2D(tN,vec2(vO.x-vO.z,vO.y)*.09).x*.4;diffuseColor.rgb*=.4+1.9*lf*lf;');};
  const m=new T.InstancedMesh(new T.IcosahedronGeometry(1,2),q,list.length),o=new T.Object3D();list.forEach((p,i)=>{o.position.set(p[0],p[1],p[2]);o.scale.set(p[3],p[3]*sy,p[3]);o.rotation.y=rng()*6;o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,col(cols[rng()*cols.length|0]));});G.add(sectors(m,15,5));}
function netFence(G,r,a0,a1,h,c='#3f6b52'){const nm=new MB(),w1=col('#ffffff'),P=(a,y)=>{const p=polar(typeof r==='function'?r(a):r,a);return [p[0],y,p[1]];};for(let a=a0;a<a1;a+=3)nm.quad(P(a+3,0),P(a,0),P(a,h),P(a+3,h),w1,[[7,0],[0,0],[0,h],[7,h]]);G.add(new T.Mesh(nm.geo(),new T.MeshStandardMaterial({map:rep(netTex,1,1),color:c,transparent:true,depthWrite:false,side:T.DoubleSide})));const pm=std('#6a756e',.6);for(let a=a0;a<=a1;a+=6){const p=P(a,0);mkCyl(G,p[0],0,p[2],.08,.09,h+.3,pm);}}
function hills(G,z,h,c,seed){const m=new MB(),k=col(c);let py=null;for(let x=-420;x<=420;x+=14){const y=h*(.45+.35*Math.sin(x*.011+seed)+.2*Math.sin(x*.031+seed*2.3)+.08*Math.sin(x*.09+seed));if(py!=null)m.quad([x-14,-2,z],[x,-2,z],[x,Math.max(2,y),z],[x-14,Math.max(2,py),z],k);py=y;}G.add(new T.Mesh(m.geo(),new T.MeshStandardMaterial({vertexColors:true,roughness:1,side:T.DoubleSide})));}
function skyline(G,z,n,x0,x1,hmin,hmax,lit){const t=winTex(lit,lit?'#10141d':'#9aa4ae',lit?'#1a2130':'#56687a');for(let i=0;i<n;i++){const h=hmin+rng()*rng()*(hmax-hmin),w=12+rng()*18,x=x0+(i+rng()*.6)/n*(x1-x0);const mt=lit?new T.MeshBasicMaterial({map:rep(t,w/15,h/17),color:new T.Color(.42,.42,.44)}):new T.MeshStandardMaterial({map:rep(t,w/22,h/26),color:['#c9ced2','#b4bdc6','#d5d2ca'][i%3],roughness:.85});mkBox(G,x,0,z-rng()*40,w,h,14,mt);if(lit&&h>70){const b=new T.Mesh(new T.SphereGeometry(.7,6,6),new T.MeshBasicMaterial({color:new T.Color(5,.3,.2)}));b.position.set(x,h+1,z);G.add(b);}}}
function water(G,z0,z1,c){const m=new T.MeshStandardMaterial({color:c,roughness:.16,metalness:.1});m.onBeforeCompile=s=>{s.uniforms.tN={value:NOISE};s.uniforms.t=crowdU.t;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;').replace('#include <begin_vertex>','#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xyz;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D tN;uniform float t;varying vec3 vW;').replace('#include <normal_fragment_maps>','{vec2 p=vW.xz*vec2(.05,.16);float a=texture2D(tN,p+t*.01).x-.5,b=texture2D(tN,p*2.3-t*.016).y-.5;normal=normalize(normal+vec3(a*.5,0.,b*.5));}');};const o=new T.Mesh(new T.PlaneGeometry(900,Math.abs(z1-z0)).rotateX(-Math.PI/2),m);o.position.set(0,.06,(z0+z1)/2);G.add(o);}
const DECO={
 riverNY(G){ // 元日: 鉄橋の上のご来光
  this.river(G);for(const [r,c,o] of [[88,[1.5,.42,.1],.16],[52,[2,.7,.18],.26],[31,[3,1.3,.4],.4],[17,[9,5.2,2.2],1]]){const m=new T.Mesh(new T.CircleGeometry(r,48),new T.MeshBasicMaterial({color:new T.Color(...c),transparent:o<1,opacity:o,fog:false,depthWrite:false,blending:o<1?T.AdditiveBlending:T.NormalBlending}));m.position.set(62,64,-420+(17-r)*.1);m.lookAt(0,1.6,0);G.add(m);}},
 river(G){ // 河川敷: 川、鉄橋、対岸の街、土手
  water(G,-128,-196,'#40606c');const gr=new MB(),g1=col('#4c6b2e'),g2=col('#5d7a38');for(let x=-420;x<420;x+=20){gr.quad([x,0,-196],[x+20,0,-196],[x+20,7,-210],[x,7,-210],g1);}for(const sg of [-1,1])gr.quad([sg*44,0,30],[sg*150,0,-70],[sg*168,9,-62],[sg*58,9,44],sg>0?g2:g1);gr.quad([-60,0,24],[60,0,24],[60,9,44],[-60,9,44],g1);G.add(new T.Mesh(gr.geo(),new T.MeshStandardMaterial({vertexColors:true,roughness:1,side:T.DoubleSide})));
  skyline(G,-226,26,-300,300,12,58,false);const s=std('#5f7f94',.5,.4),c=std('#a9a9a2',.9);for(let x=-210;x<=210;x+=60)mkBox(G,x,0,-158,5,15,9,c);backdrop(G,30);mkBox(G,0,15,-158,560,1.6,10,s);for(let x=-240;x<240;x+=12){mkBox(G,x,16.6,-153.4,.5,8,.5,s);const d=mkBox(G,x+6,16.6,-153.4,.4,14.4,.4,s);d.position.y=20.6;d.rotation.z=(x/12)%2?.98:-.98;}mkBox(G,0,24.4,-153.4,500,.7,.7,s);for(let i=0;i<6;i++)mkBox(G,-50+i*20.4,17,-158,19.6,3.7,3,std(i%6===0||i===5?'#d9dde0':'#dfe3e6',.35,.5)),mkBox(G,-50+i*20.4,18.6,-156.4,18,1.2,.1,std('#25343f',.2));
  canopy(G,Array.from({length:70},(_,i)=>[-150+i*4.4+rng()*3,.7+rng()*.8,-122-rng()*4,1.2+rng()*1.4]).filter(p=>Math.abs(p[0])>31),['#6f8240','#8a8f4a','#5c7434'],1.5);const pw=std('#8d9296',.5,.5);for(const x of [-120,40,190]){for(const s of [-1,1]){const l=mkCyl(G,x+s*3,0,-250,.4,.6,58,pw);l.rotation.z=-s*.05;}for(const y of [40,48,56])mkBox(G,x,y,-250,17,.7,.7,pw);}},
 school(G){ // 校庭: 校舎、体育館、桜、サッカーゴール
  netFence(G,a=>fenceD(a)+1,-45,45,9);netFence(G,17.6,126,234,8);const wt=winTex(false,'#a3947a','#3f505d'),wall=new T.MeshStandardMaterial({map:rep(wt,6,1.1),roughness:.85});mkBox(G,-18,0,-152,96,17,14,wall);mkBox(G,-18,17,-152,97,1.2,15,std('#857a66',.9));mkBox(G,-18,0,-146,12,22,8,std('#988a72',.85));
  sign(G,-18,18.4,-141.8,5,5,(g,w,h)=>{g.fillStyle='#f6f6f2';g.beginPath();g.arc(w/2,h/2,120,0,7);g.fill();g.lineWidth=12;g.strokeStyle='#333';g.stroke();g.lineCap='round';g.lineWidth=14;g.beginPath();g.moveTo(w/2,h/2);g.lineTo(w/2-52,h/2-34);g.moveTo(w/2,h/2);g.lineTo(w/2+16,h/2-92);g.stroke();},{alpha:1});
  mkBox(G,72,0,-150,42,10,20,std('#c9c4b4',.85));const rf=new T.Mesh(new T.CylinderGeometry(14,14,42,24,1,false,-.86,1.72),std('#5f8a78',.6));rf.rotation.z=Math.PI/2;rf.rotation.y=0;rf.position.set(72,1.2,-150);rf.rotation.order='ZYX';G.add(rf);
  canopy(G,Array.from({length:60},(_,i)=>{const a=-44+i*1.5+rng(),p=polar(fenceD(a)+6+rng()*3,a);return [p[0],4.2+rng()*1.6,p[1],2.1+rng()*1.2];}).filter(p=>Math.abs(p[0])>34),['#eab9c6','#f3d0d8','#e4a8ba'],.8);backdrop(G,34);const tr=std('#4a3528',.95),wh=std('#e8e8e8',.5);for(let a=-42;a<44;a+=6){const p=polar(fenceD(a)+7,a);mkCyl(G,p[0],0,p[1],.18,.26,4,tr);}
  for(const [x,z] of [[-38,-92],[44,-86]]){for(const s of [-1,1])mkCyl(G,x+s*3.66,0,z,.06,.06,2.44,wh);mkBox(G,x,2.4,z,7.4,.12,.12,wh);}mkBox(G,-62,0,-70,5,2.6,3.4,std('#8d9a86',.8));for(const x of [-9,0,9]){mkCyl(G,-18+x,0,-138,.06,.08,12,wh);}sign(G,-18,11,-137.9,2.6,1.7,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#c8102e';g.beginPath();g.arc(w/2,h/2,76,0,7);g.fill();});},
 nightpark(G){ // 公園ナイター: 街灯2本、団地の明かり、自販機
  netFence(G,a=>fenceD(a)+1,-45,45,7,'#2c4638');netFence(G,17.6,126,234,8,'#2c4638');const t=winTex(true,'#23262d','#0c0f15');for(let i=0;i<5;i++){const x=-118+i*56;mkBox(G,x,0,-170-(i%2)*26,44,36,12,new T.MeshBasicMaterial({map:rep(t,3.6,3),color:new T.Color(.34,.34,.38)}));}
  canopy(G,Array.from({length:80},(_,i)=>{const a=-52+i*1.3,p=polar(fenceD(clamp(a,-45,45))+5+rng()*8,a);return [p[0],3+rng()*3,p[1],2.2+rng()*2];}),['#22361d','#1a2c18','#2b3f22']);const st=std('#3e454c',.5,.5);for(const [x,z] of [[-34,-46],[34,-46],[-52,-96],[52,-96]]){mkCyl(G,x,0,z,.12,.2,13,st);const l=mkBox(G,x,13,z,2.2,.5,.8,new T.MeshBasicMaterial({color:new T.Color(14,13,10.5),fog:false}));const s=new T.Sprite(new T.SpriteMaterial({map:haloTex,color:new T.Color(.5,.45,.36),blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.position.set(x,13.2,z+.5);s.scale.set(16,16,1);G.add(s);}
  for(const [x,c] of [[-24,'#d8e8ff'],[-22.6,'#ffd9d0']])mkBox(G,x,0,-117.5,1.2,2,.8,new T.MeshBasicMaterial({color:col(c).multiplyScalar(2.2)}));},
 pref(G){hills(G,-330,62,'#5f7f92',1.2);hills(G,-270,40,'#4a6a4c',3.1);const wh=std('#e8e8e8',.5);for(const x of [-6,0,6]){mkCyl(G,x+26,0,-141,.07,.1,17,wh);}for(const [x,c] of [[20,'#ffffff'],[26,'#1d4fa0'],[32,'#2d7a46']])sign(G,x+1.6,15.6,-141,3,2,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);if(c==='#ffffff'){g.fillStyle='#c8102e';g.beginPath();g.arc(w/2,h/2,76,0,7);g.fill();}else{g.fillStyle='#fff';g.beginPath();g.arc(w/2,h/2,60,0,7);g.fill();}});},
 campus(G){canopy(G,Array.from({length:120},(_,i)=>{const a=-62+i*1.04,p=polar(fenceD(clamp(a,-45,45))+18+rng()*7,a);return [p[0],5+rng()*7,p[1],2.4+rng()*2];}),['#d6a51e','#e4bb35','#c98f17','#b8a02c'],1.5);const br=new T.MeshStandardMaterial({map:rep(winTex(false,'#8c4b36','#e4dccb'),5,1),roughness:.9});mkBox(G,-64,0,-160,70,17,14,br);const tw=std('#8c4b36',.9);mkBox(G,-34,0,-152,11,34,11,tw);const rf=new T.Mesh(new T.ConeGeometry(9,11,4),std('#4d6b62',.6));rf.position.set(-34,39.5,-152);rf.rotation.y=Math.PI/4;G.add(rf);sign(G,-34,28,-146.3,6,6,(g,w,h)=>{g.fillStyle='#f3ecd9';g.beginPath();g.arc(w/2,h/2,118,0,7);g.fill();g.strokeStyle='#2a2622';g.lineWidth=12;g.stroke();g.beginPath();g.moveTo(w/2,h/2);g.lineTo(w/2,h/2-86);g.moveTo(w/2,h/2);g.lineTo(w/2+56,h/2+20);g.stroke();},{alpha:1});},
 ocean(G){water(G,-150,-560,'#1f7f95');hills(G,-520,26,'#4f7f86',5.2);const tr=std('#7a6248',.95),lf=std('#3f7a36',.8);lf.side=T.DoubleSide;const fr=new T.PlaneGeometry(1.1,5.4,1,5);{const p=fr.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i)+2.7;p.setXYZ(i,p.getX(i)*Math.sin(Math.min(1,y/5.4*1.1+.12)*3),y*.75,-(y*y)*.1);}fr.computeVertexNormals();}
  for(let i=0;i<22;i++){const a=-46+i*4.4+rng()*2,p=polar(fenceD(clamp(a,-45,45))+14+rng()*8,a),h=11+rng()*6,o=mkCyl(G,p[0],0,p[1],.18,.34,h,tr);o.rotation.z=(rng()-.5)*.16;const g=new T.Group();for(let k=0;k<11;k++){const q=new T.Mesh(fr,lf),w=new T.Group();q.rotation.x=-1.05-rng()*.35;w.add(q);w.rotation.y=k/11*6.283+rng()*.3;g.add(w);}g.position.set(p[0]-Math.sin(o.rotation.z)*h/2,h,p[1]);G.add(g);}
  for(const [x,z,c] of [[-60,-230,'#f4f4f0'],[70,-300,'#e8d8c0']]){mkBox(G,x,0,z,22,3.4,6,std(c,.5));mkBox(G,x+3,3.4,z,9,3.6,5,std('#ffffff',.5));}sign(G,40,6.6,-128,16,4,(g,w,h)=>{g.fillStyle='#f3c13a';g.fillRect(0,0,w,h);g.fillStyle='#b3242a';g.font='900 150px Oswald,Impact,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('BEISBOL',w/2,h/2+8);});},
 brick(G){const bt=ctex(cnv(256,256,g=>{g.fillStyle='#b9a793';g.fillRect(0,0,256,256);for(let y=0;y<16;y++)for(let x=-1;x<8;x++){const s=.8+rng()*.4;g.fillStyle=`rgb(${142*s|0},${66*s|0},${48*s|0})`;g.fillRect(x*32+(y%2)*16+1,y*16+1,30,14);}}));const bm=(x,y)=>new T.MeshStandardMaterial({map:rep(bt,x,y),roughness:.9});mkBox(G,58,0,-138,66,24,12,bm(16,6));for(let i=0;i<9;i++)for(let j=0;j<3;j++)mkBox(G,30+i*7,4+j*6.6,-131.9,3.4,4,.3,std('#2a3a44',.25));mkBox(G,58,24,-138,67,1.4,13,std('#6d675e',.9));
  const wt=std('#c9cdd0',.5,.3);for(const [x,z] of [[-48,-150],[-40,-150],[-48,-142],[-40,-142]])mkCyl(G,x,0,z,.25,.3,25,wt);const tk=mkCyl(G,-44,25,-146,7,7,9,wt);const cn=new T.Mesh(new T.ConeGeometry(7.6,4,20),std('#8b3a2c',.6));cn.position.set(-44,36,-146);G.add(cn);sign(G,-44,29.6,-138.6,11,5,(g,w,h)=>{g.fillStyle='#c9cdd0';g.fillRect(0,0,w,h);g.fillStyle='#8b1f1a';g.font='900 128px Oswald,Impact,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('RIVERTON',w/2,h/2);});
  const corn=[];for(let i=0;i<260;i++){const a=-46+rng()*52,p=polar(fenceD(clamp(a,-45,45))+13+rng()*16,a);corn.push([p[0],2.2+rng(),p[1],1.1+rng()*.5]);}canopy(G,corn,['#a8a044','#8c9440','#c0ac52'],1.9);hills(G,-360,22,'#8a7f5c',2.2);
  const ads=[['DINER 24H','#b3242a','#fff'],['JOE\'S GARAGE','#1f3f6a','#ffd94a'],['ROUTE 9 BANK','#e9e2cc','#1c3a2a'],['HIT IT HERE','#f2c230','#a01818'],['FARM SUPPLY','#2f5a34','#fff'],['ROOT BEER','#5a2d1c','#f6e3b0']];ads.forEach((d,i)=>{const a=-38+i*15.2,p=polar(fenceD(a)+.6,a);sign(G,p[0],6.4,p[1],22,4.4,(g,w,h)=>{g.fillStyle=d[1];g.fillRect(0,0,w,h);g.strokeStyle=d[2];g.lineWidth=12;g.strokeRect(14,14,w-28,h-28);g.fillStyle=d[2];g.font='900 150px Oswald,Impact,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(d[0],w/2,h/2+8,w-90);},{ry:-a*D});});},
 kosh(G){const L=[];for(let i=0;i<900;i++){const a=-45+rng()*90;if(Math.abs(a)<1)continue;const p=polar(fenceD(a)-.05,a);L.push([p[0],.5+rng()*2.9,p[1],.5+rng()*.45]);}canopy(G,L,['#2e5a26','#3a6a2c','#264d22','#477434']);const wh=std('#e8e8e8',.5);for(let i=0;i<5;i++){const x=-24+i*12;mkCyl(G,x,40,-150,.1,.14,12,wh);sign(G,x+2,50,-150,4,2.6,(g,w,h)=>{g.fillStyle=['#fff','#7a1f2a','#1d4fa0','#2d7a46','#fff'][i];g.fillRect(0,0,w,h);g.fillStyle=i%4===0?'#c8102e':'#f4e9c8';g.beginPath();g.arc(w/2,h/2,70,0,7);g.fill();});}},
 mega(G){const w=new MB(),gn=col('#1f5a3a'),P=(r,a,h)=>{const p=polar(r,a);return [p[0],h,p[1]];};for(let a=-45;a<-18;a+=1.5)w.quad(P(fenceD(a+1.5)-.05,a+1.5,0),P(fenceD(a)-.05,a,0),P(fenceD(a)-.05,a,11.5),P(fenceD(a+1.5)-.05,a+1.5,11.5),gn);G.add(new T.Mesh(w.geo(),new T.MeshStandardMaterial({vertexColors:true,roughness:.75,side:T.DoubleSide})));
  sign(G,...(()=>{const p=polar(fenceD(-30)-.4,-30);return [p[0],5.6,p[1]];})(),28,6,(g,W,h)=>{g.fillStyle='#174a30';g.fillRect(0,0,W,h);g.strokeStyle='#e9e6d6';g.lineWidth=5;g.fillStyle='#f2efe0';g.font='700 54px Oswald,sans-serif';g.textBaseline='middle';['VISITOR','HOME'].forEach((t,j)=>{g.fillText(t,24,96+j*92);for(let i=0;i<9;i++){g.strokeRect(300+i*82,62+j*92,66,70);g.fillText(String(j?[0,1,0,0,2,0,0,0,0][i]:[0,0,3,0,0,0,0,0,0][i]),320+i*82,98+j*92);}});},{ry:30*D});
  skyline(G,-250,24,-170,170,40,175,true);const b=new T.MeshBasicMaterial({color:new T.Color(2.4,1.9,1.1)}),s=std('#3a3f48',.6,.5);for(const x of [-46,46]){mkBox(G,x,0,-215,5,66,5,s);}for(let i=0;i<=46;i++){const u=i/46*2-1,o=new T.Mesh(new T.SphereGeometry(.55,6,5),b);o.position.set(u*46,24+42*u*u,-212);G.add(o);}mkBox(G,0,18,-215,220,1.4,8,s);}};
/* 球の通り道の後ろ: 白い球が白い校舎・桜・橋脚にまぎれないよう、センター奥に濃い緑の木立を置く(球場のバックスクリーンと同じ役目) */
function backdrop(G,w){const L=[];for(const [r,y,q] of [[7,2,3],[8,5.5,3.2],[9.5,9,3]])for(let x=-w;x<=w;x+=2.3){const a=Math.atan2(x,120)/D,p=polar(fenceD(clamp(a,-45,45))+r+rng()*1.5,a);if(Math.abs(x)>w-5&&y>8)continue;L.push([p[0],y+rng()*1.3,p[1],q+rng()*.7]);}canopy(G,L,['#1f3d1c','#26481f','#1b3519','#2c5024'],1.1);}
function buildPark(pk,th){const lv=PB[pk]||pk,soft=SOFT[pk],G=new T.Group(),m=new MB(),people=[],seat=col('#1d3f66'),con=col('#5d6168'),conD=col('#3b3e44'),pad=col(lv==='lo'?'#2f6b4a':'#0d3d2a'),blk=col('#050807');
  const cl=a=>clamp(a,-45,45),P=(r,a,h)=>{const p=polar(r,a);return [p[0],h,p[1]]},hi=lv==='hi',rowsO=hi?26:lv==='mid'?6:0,rowsF=hi?26:lv==='mid'?11:0,dens=hi?.94:.5;
  const ad=new MB(),w1=col('#ffffff');
  for(let a=-45;a<45;a+=1.5){const b=a+1.5,r1=fenceD(a),r2=fenceD(b);if(!soft){m.quad(P(r2,b,0),P(r1,a,0),P(r1,a,4),P(r2,b,4),pad);m.quad(P(r2,b,4),P(r1,a,4),P(r1+.35,a,4.02),P(r2+.35,b,4.02),col('#d8b232'));}
    if(hi&&Math.abs(a+.75)>11){const u0=(a+45)/22.5,u1=(b+45)/22.5;ad.quad(P(r2-.03,b,.9),P(r1-.03,a,.9),P(r1-.03,a,3.1),P(r2-.03,b,3.1),w1,[[u1,0],[u0,0],[u0,1],[u1,1]]);}
    if(lv!=='lo'&&Math.abs(a+.75)<11)m.quad(P(r2+3,b,0),P(r1+3,a,0),P(r1+3,a,17),P(r2+3,b,17),blk);}
  if(lv==='lo'&&!soft)for(let a=-10;a<10;a+=2)m.quad(P(fenceD(a+2)+1,a+2,3),P(fenceD(a)+1,a,3),P(fenceD(a)+1,a,11),P(fenceD(a+2)+1,a+2,11),col('#143524'));
  const tier=(R0,rows,h0,rise,a0,a1,st,skip)=>{for(let a=a0;a<a1;a+=st){const b=Math.min(a1,a+st),ra=R0(a),rb=R0(b);for(let i=0;i<rows;i++){if(skip&&skip(a+st/2,i))continue;const d=i*.92,h=h0+i*rise;m.quad(P(rb+d,b,h-rise),P(ra+d,a,h-rise),P(ra+d,a,h),P(rb+d,b,h),conD);m.quad(P(rb+d,b,h),P(ra+d,a,h),P(ra+d+.92,a,h),P(rb+d+.92,b,h),con);
        m.quad(P(rb+d+.55,b,h+.42),P(ra+d+.55,a,h+.42),P(ra+d+.62,a,h+.84),P(rb+d+.62,b,h+.84),seat);
        const w=Math.hypot(P(ra+d,a,0)[0]-P(rb+d,b,0)[0],P(ra+d,a,0)[2]-P(rb+d,b,0)[2]),n=Math.round(w/.62);for(let k=0;k<n;k++){const s=a+(k+.5)/n*(b-a);if(Math.abs(((s*.9)%6)+(s<0?6:0)-3)<.16)continue;if(rng()<dens){const p=P(ra+(rb-ra)*(k+.5)/n+d+.42,s,h);people.push(p);}}}}};
  const oR=a=>fenceD(cl(a))+3.4;
  if(rowsO){tier(oR,rowsO,3.7,.5,-56,56,2,(a,i)=>Math.abs(a)<11.2);
    if(hi){const o2=a=>oR(a)+rowsO*.92-3;tier(o2,14,21,.62,-60,60,2,a=>Math.abs(a)<15);for(let a=-60;a<60;a+=2){if(Math.abs(a+1)<15)continue;m.quad(P(o2(a+2)-.3,a+2,18.4),P(o2(a)-.3,a,18.4),P(o2(a)-.3,a,21.6),P(o2(a+2)-.3,a+2,21.6),conD);m.quad(P(o2(a+2)+13,a+2,0),P(o2(a)+13,a,0),P(o2(a)+13,a,37),P(o2(a+2)+13,a+2,37),col('#1b1e24'));m.quad(P(o2(a+2)+13,a+2,37),P(o2(a)+13,a,37),P(o2(a)-1,a,39),P(o2(a+2)-1,a+2,39),col('#2c3038'));}
      const rib=new MB();for(let a=-60;a<60;a+=2){if(Math.abs(a+1)<15)continue;const u=a/16;rib.quad(P(o2(a+2)-.36,a+2,19),P(o2(a)-.36,a,19),P(o2(a)-.36,a,20.7),P(o2(a+2)-.36,a+2,20.7),w1,[[u+.125,0],[u,0],[u,1],[u+.125,1]]);}const rm=new T.Mesh(rib.geo(),new T.MeshBasicMaterial({map:adTex,color:new T.Color(1.3,1.3,1.3),side:T.DoubleSide}));G.add(rm);}
    else for(let a=-56;a<56;a+=2)m.quad(P(oR(a+2)+rowsO*.92+9,a+2,0),P(oR(a)+rowsO*.92+9,a,0),P(oR(a)+rowsO*.92,a,6),P(oR(a+2)+rowsO*.92,a+2,6),col('#36592c'));}
  // foul side + behind home
  const wallR=17.6;for(let a=126;a<234;a+=3)m.quad(P(wallR,a+3,0),P(wallR,a,0),P(wallR,a,1.3),P(wallR,a+3,1.3),pad);
  if(rowsF){for(const sg of [-1,1]){const dx=Math.sin(45*sg*D),dz=-Math.cos(45*D),nx=-dz*sg,nz=dx*sg,L=(t,o,h)=>[dx*t+nx*o,h,dz*t+nz*o];
      for(let t=-6;t<84;t+=3){m.quad(L(t+3,14,0),L(t,14,0),L(t,14,1.3),L(t+3,14,1.3),pad);if(hi&&t>26){const u=t/24;ad.quad(...(sg>0?[L(t,13.96,.15),L(t+3,13.96,.15),L(t+3,13.96,1.2),L(t,13.96,1.2)]:[L(t+3,13.96,.15),L(t,13.96,.15),L(t,13.96,1.2),L(t+3,13.96,1.2)]),w1,sg>0?[[u,0],[u+.125,0],[u+.125,1],[u,1]]:[[u+.125,0],[u,0],[u,1],[u+.125,1]]);}
        const go=(o0,rows,h0,rise)=>{for(let i=0;i<rows;i++){const o=o0+i*.92,h=h0+i*rise;m.quad(L(t+3,o,h-rise),L(t,o,h-rise),L(t,o,h),L(t+3,o,h),conD);m.quad(L(t+3,o,h),L(t,o,h),L(t,o+.92,h),L(t+3,o+.92,h),con);m.quad(L(t+3,o+.55,h+.42),L(t,o+.55,h+.42),L(t,o+.62,h+.84),L(t+3,o+.62,h+.84),seat);for(let k=0;k<5;k++)if((((t+6)/3)%6!==5||k>1)&&rng()<dens)people.push(L(t+.3+k*.6,o+.42,h));}};
        go(14.6,rowsF,1.6,.46);if(hi){go(36,12,17,.62);m.quad(L(t+3,35.6,13.6),L(t,35.6,13.6),L(t,35.6,17.4),L(t+3,35.6,17.4),conD);m.quad(L(t+3,48,0),L(t,48,0),L(t,48,34),L(t+3,48,34),col('#1b1e24'));m.quad(L(t+3,48,34),L(t,48,34),L(t,33,36),L(t+3,33,36),col('#2c3038'));}
        if(t>=6&&t<24){m.quad(L(t+3,13.2,2.35),L(t,13.2,2.35),L(t,16,2.5),L(t+3,16,2.5),col('#123'));m.quad(L(t+3,13.9,0),L(t,13.9,0),L(t,13.9,2.3),L(t+3,13.9,2.3),blk);}}}
    tier(()=>18,rowsF,1.9,.48,126,234,3);if(hi)for(let a=126;a<234;a+=3){m.quad(P(43,a+3,0),P(43,a,0),P(43,a,30),P(43,a+3,30),col('#20242b'));}}
  const base=new T.Mesh(m.geo(),new T.MeshStandardMaterial({vertexColors:true,roughness:.85,side:T.DoubleSide}));base.receiveShadow=false;G.add(base);if(ad.p.length)G.add(new T.Mesh(ad.geo(),new T.MeshStandardMaterial({map:adTex,roughness:.6,side:T.DoubleSide})));
  if(people.length)G.add(sectors(crowdMesh(people),15,1.5));
  // foul poles, nets
  for(const sg of [-1,1]){const p=polar(fenceD(45)+.2,45*sg),o=new T.Mesh(new T.CylinderGeometry(.14,.14,hi?26:14,10),std('#e7b81f',.5));o.position.set(p[0],hi?13:7,p[1]);G.add(o);}
  if(DECO[pk])DECO[pk](G);
  if(lv!=='hi'&&!BARE[pk]){ // trees, houses, chain-link poles
    const lv1=new T.InstancedMesh(new T.IcosahedronGeometry(1,2),(()=>{const q=std('#ffffff',.95);q.onBeforeCompile=s=>{s.uniforms.tN={value:NOISE};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform sampler2D tN;varying vec3 vO;').replace('#include <begin_vertex>','vec4 iw=instanceMatrix*vec4(position,1.);vO=iw.xyz;vec3 transformed=position*(.72+.62*texture2D(tN,iw.xy*.045+iw.z*.03).x);');
        s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\nuniform sampler2D tN;varying vec3 vO;${BUMP}`).replace('#include <color_fragment>','#include <color_fragment>\nfloat lf=texture2D(tN,vec2(vO.x+vO.z,vO.y)*.23).z*.6+texture2D(tN,vec2(vO.x-vO.z,vO.y)*.09).x*.4;diffuseColor.rgb*=.35+1.3*lf*lf*1.6;').replace('#include <normal_fragment_maps>','normal=bumpN(normal,-vViewPosition,lf*.9);');};return q;})(),260);
    const o=new T.Object3D(),gr=['#3b5f2a','#2f5226','#4a6a30','#35582b'].map(col);for(let i=0;i<260;i++){const a=-68+i/260*136+rng()*.6,r=fenceD(cl(a))+(lv==='mid'?22:9)+rng()*16,s=2.2+rng()*2.6,p=polar(r,a);o.position.set(p[0],3+rng()*4.5,p[1]);o.scale.set(s*1.15,s*1.2,s*1.15);o.rotation.y=rng()*6;o.updateMatrix();lv1.setMatrixAt(i,o.matrix);lv1.setColorAt(i,gr[i%4]);}G.add(sectors(lv1,15,5));
    const wt=ctex(cnv(256,256,g=>{g.fillStyle='#fff';g.fillRect(0,0,256,256);for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.fillStyle=(x*7+y*3)%5?'#5a6a7c':'#c9d4dc';g.fillRect(x*32+7,y*32+8,18,15);g.fillStyle='#bbb';g.fillRect(x*32+3,y*32+25,26,3);}}));
    const bc=['#b9b2a6','#c9c6bf','#a59a8c','#d6d2c8','#8f979f'];for(let i=0;i<34;i++){const a=-66+i*4+rng()*2,p=polar(fenceD(cl(a))+55+rng()*50,a),h=9+rng()*rng()*34,w=12+rng()*14;const t=wt.clone();t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(w/20,h/24);t.needsUpdate=true;const b=new T.Mesh(new T.BoxGeometry(w,h,14),new T.MeshStandardMaterial({color:bc[i%5],map:t,roughness:.9}));b.position.set(p[0],h/2,p[1]);b.rotation.y=-a*D;G.add(b);}
    if(lv==='lo'){const nt=netTex.clone();nt.needsUpdate=true;nt.wrapS=nt.wrapT=T.RepeatWrapping;const nm=new MB();for(let a=-45;a<45;a+=3)nm.quad(P(fenceD(a+3)+.4,a+3,4),P(fenceD(a)+.4,a,4),P(fenceD(a)+.4,a,12),P(fenceD(a+3)+.4,a+3,12),w1,[[8,0],[0,0],[0,10],[8,10]]);for(let a=126;a<234;a+=6)nm.quad(P(17.6,a+6,1.3),P(17.6,a,1.3),P(17.6,a,8),P(17.6,a+6,8),w1,[[4,0],[0,0],[0,10],[4,10]]);
      G.add(new T.Mesh(nm.geo(),new T.MeshStandardMaterial({map:nt,color:'#4e6a58',transparent:true,depthWrite:false,side:T.DoubleSide})));for(let a=-45;a<=45;a+=6){const p=polar(fenceD(a)+.5,a),c=new T.Mesh(new T.CylinderGeometry(.07,.07,12,6),std('#5b6b60',.6));c.position.set(p[0],6,p[1]);G.add(c);}}}
  // scoreboard
  if(!soft){const r=fenceD(0)+(hi?26:lv==='mid'?16:7),w=hi?38:22,h=w/2,y0=hi?21:lv==='mid'?19:11.5;const f=new T.Mesh(new T.BoxGeometry(w+2,h+2,1.5),std('#14171c',.7));f.position.set(0,y0+h/2,-r-1);const s=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:sbT,color:new T.Color(1.5,1.5,1.5),fog:false}));s.position.set(0,y0+h/2,-r-.2);G.add(f,s);
    if(!hi)for(const x of [-w*.35,w*.35]){const c=new T.Mesh(new T.BoxGeometry(.6,y0,.6),std('#3a4048',.6));c.position.set(x,y0/2,-r-1);G.add(c);}}
  G.visible=false;park.add(G);return G;}
const netTex=ctex(cnv(64,64,g=>{g.clearRect(0,0,64,64);g.strokeStyle='rgba(255,255,255,.95)';g.lineWidth=4;g.beginPath();g.moveTo(0,0);g.lineTo(64,64);g.moveTo(64,0);g.lineTo(0,64);g.stroke();}));netTex.wrapS=netTex.wrapT=T.RepeatWrapping;
/* light towers */
const towers=new T.Group();park.add(towers);const LP=[-58,-34,-17,17,34,58];const steel=std('#4b525c',.5,.6);
for(const a of LP){const p=polar(fenceD(clamp(a,-45,45))+44,a),h=50;const q=new T.Mesh(new T.PlaneGeometry(15,5),lampM);q.position.set(p[0],h,p[1]);q.lookAt(0,0,-20);const c=new T.Mesh(new T.CylinderGeometry(.5,.9,h,8),steel);c.position.set(p[0]*1.004,h/2,p[1]*1.004);
  const s=new T.Sprite(new T.SpriteMaterial({map:haloTex,color:new T.Color(.62,.6,.56),blending:T.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));s.position.copy(q.position).multiplyScalar(.985);s.scale.set(46,30,1);towers.add(q,c,s);}
/* dome roof */
const dome=new T.Group();{const g=new T.SphereGeometry(190,48,16,0,Math.PI*2,0,Math.PI/2);const m=new T.MeshBasicMaterial({side:T.BackSide,fog:false,map:ctex(cnv(1024,512,(c,w,h)=>{const q=c.createLinearGradient(0,0,0,h);q.addColorStop(0,'#c9cbc9');q.addColorStop(.7,'#a3a6a8');q.addColorStop(1,'#5a5e64');c.fillStyle=q;c.fillRect(0,0,w,h);c.strokeStyle='rgba(70,74,80,.5)';c.lineWidth=2;for(let i=0;i<=48;i++){c.beginPath();c.moveTo(i*w/48,0);c.lineTo(i*w/48,h);c.stroke();}for(let i=0;i<14;i++){c.beginPath();c.moveTo(0,i*h/14);c.lineTo(w,i*h/14);c.stroke();}}))});const o=new T.Mesh(g,m);o.scale.y=.42;o.position.set(0,4,-55);dome.add(o);
  for(let i=0;i<18;i++){const a=i/18*2*Math.PI,q=new T.Mesh(new T.PlaneGeometry(13,3),lampM);q.position.set(Math.cos(a)*105,66,-55+Math.sin(a)*105);q.lookAt(0,0,-30);dome.add(q);}}park.add(dome);
/* sky */
const skyU={c0:{value:col('#000')},c1:{value:col('#000')},c2:{value:col('#000')},cl:{value:0},night:{value:0},sun:{value:v(0,1,0)},t:{value:0},tN:{value:NOISE}};
const sky=new T.Mesh(new T.SphereGeometry(600,32,20),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:skyU,vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 d;uniform vec3 c0,c1,c2,sun;uniform float cl,night,t;uniform sampler2D tN;void main(){vec3 n=normalize(d);float h=max(n.y,0.);vec3 c=mix(c2,c1,smoothstep(0.,.22,h));c=mix(c,c0,smoothstep(.15,.75,h));
float s=max(dot(n,normalize(sun)),0.);if(night<.5){c+=vec3(1.,.85,.6)*(pow(s,400.)*14.+pow(s,18.)*.22);vec2 p=n.xz/(n.y+.12)*.09+t*.0004;float f=texture2D(tN,p).w*.55+texture2D(tN,p*2.7).x*.3+texture2D(tN,p*8.1).z*.15;float k=smoothstep(.54,.84,f+.04)*smoothstep(.02,.2,n.y)*cl;float sh=texture2D(tN,p+.012).w;c=mix(c,mix(c2*.8+.08,mix(vec3(1.05),c2*1.5+.12,.45),smoothstep(.75,.35,sh)),k*.85);}
else{vec2 p=n.xz/(n.y+.15);float st=step(.9965,texture2D(tN,p*1.9).z);c+=st*.12*smoothstep(.25,.6,h);c+=c2*.7*exp(-h*7.);}
gl_FragColor=vec4(c,1.);}`}));sky.frustumCulled=false;sky.renderOrder=10;/* 最後に描き、球場に隠れる空の計算を省く */scene.add(sky);
/* ================= batting cage ================= */
let machineLamp,machineArm,spdMesh,skoP=[],cageBC=new T.Group(),cageSKO=new T.Group();
{const steelM=std('#69727c',.35,.8),dark=std('#171b21',.8);
  const nt=(w,h,rx,ry)=>{const t=netTex.clone();t.needsUpdate=true;t.repeat.set(rx,ry);return new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,color:'#2e5d44',transparent:true,opacity:.85,depthWrite:false,side:T.DoubleSide,roughness:.8}));};
  for(const x of [-5.6,5.6]){const n=nt(32,7.6,180,42);n.position.set(x,3.8,-10);n.rotation.y=Math.PI/2;cageG.add(n);for(let z=6;z>=-26;z-=4){const c=new T.Mesh(new T.CylinderGeometry(.05,.05,7.6,10),steelM);c.position.set(x,3.8,z);cageG.add(c);}}
  const top=nt(11.2,32,62,180);top.rotation.x=Math.PI/2;top.position.set(0,7.6,-10);cageG.add(top);const bk=nt(11.2,7.6,62,42);bk.position.set(0,3.8,-25.4);cageG.add(bk);
  const wall=new T.Mesh(new T.PlaneGeometry(60,14),std('#59636e',.9));wall.position.set(0,7,-27.5);cageG.add(wall);const bw=wall.clone();bw.position.set(0,7,7.5);bw.rotation.y=Math.PI;cageG.add(bw);const ceil=new T.Mesh(new T.PlaneGeometry(60,60),std('#14171b',.95));ceil.rotation.x=Math.PI/2;ceil.position.set(0,9.4,-10);cageG.add(ceil);
  for(const x of [-18,18]){const w=new T.Mesh(new T.PlaneGeometry(50,12),std('#4d565f',.9));w.position.set(x,6,-8);w.rotation.y=-Math.sign(x)*Math.PI/2;cageG.add(w);}
  for(let z=4;z>-25;z-=5.5)for(const x of [-9,0,9]){const l=new T.Mesh(new T.BoxGeometry(2.6,.08,.3),new T.MeshBasicMaterial({color:new T.Color(7,7.2,7),fog:false}));l.position.set(x,8.3,z);cageG.add(l);const h=new T.Mesh(new T.BoxGeometry(2.8,.12,.6),dark);h.position.set(x,8.42,z);cageG.add(h);}
  const hr=new T.Mesh(new T.PlaneGeometry(2.8,1.5),new T.MeshStandardMaterial({roughness:.5,map:ctex(cnv(512,256,(g,w,h)=>{g.fillStyle='#b81812';g.fillRect(0,0,w,h);g.strokeStyle='#fff';g.lineWidth=12;g.strokeRect(12,12,w-24,h-24);g.fillStyle='#fff';g.font='900 86px "Zen Kaku Gothic New",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('ホームラン',w/2,h/2+6);}))}));hr.position.set(0,5.9,-25.2);cageBC.add(hr);
  // arm machine behind a panel
  const pan=new T.Mesh(new T.BoxGeometry(2.6,2.7,.08),new T.MeshStandardMaterial({color:'#ffffff',roughness:.6,map:ctex(cnv(512,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#20468c');q.addColorStop(1,'#0e1f45');g.fillStyle=q;g.fillRect(0,0,w,h);for(let i=0;i<900;i++){g.fillStyle=`rgba(0,0,0,${rng()*.16})`;g.fillRect(rng()*w,rng()*h,1+rng()*20,1);}for(let i=0;i<40;i++){g.fillStyle='rgba(230,230,220,.16)';g.beginPath();g.arc(rng()*w,rng()*h,5+rng()*7,0,7);g.fill();}g.fillStyle='#04060a';g.beginPath();g.arc(w/2,h*(1-1.62/2.7),32,0,7);g.fill();g.strokeStyle='#c9ccd2';g.lineWidth=7;g.stroke();g.strokeStyle='#e1b530';g.lineWidth=12;g.strokeRect(8,8,w-16,h-16);}))}));pan.position.set(0,1.35,-17.5);pan.castShadow=pan.receiveShadow=true;cageBC.add(pan);
  const mc=new T.Mesh(new T.BoxGeometry(1.3,1.1,1.5),std('#2f7a55',.4,.3));mc.position.set(0,.55,-18.5);cageBC.add(mc);
  machineLamp=new T.Mesh(new T.SphereGeometry(.075,16,12),new T.MeshBasicMaterial({color:'#300'}));machineLamp.position.set(0,2.32,-17.42);cageBC.add(machineLamp);
  spdMesh=new T.Mesh(new T.PlaneGeometry(1.1,.36),new T.MeshBasicMaterial({color:new T.Color(1.6,1.6,1.6)}));spdMesh.position.set(0,.55,-17.45);cageBC.add(spdMesh);
  const fr=std('#143a8a',.4,.2),B=(x,y,z,w,h,d,m,g=cageSKO)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;g.add(o);return o;};
  B(0,.36,.05,1.02,.06,.12,fr);B(0,1.34,.05,1.02,.06,.12,fr);B(.48,.85,.05,.06,1.04,.12,fr);B(-.48,.85,.05,.06,1.04,.12,fr);for(const q of [.15,-.15]){B(q,.85,.06,.02,.92,.08,fr);B(0,.85+q,.06,.92,.02,.08,fr);}for(const x of [-.45,.45])B(x,.18,.1,.05,.36,.05,fr);B(0,.9,.35,1.3,1.6,.04,dark);
  for(let i=0;i<9;i++)skoP.push(B(0,0,0,.27,.27,.05,std('#efece2',.5)));cageG.add(cageBC,cageSKO);}
let spdKey='';function spdTex(s){if(s===spdKey)return;spdKey=s;spdMesh.material.map?.dispose();spdMesh.material.map=ctex(cnv(256,84,g=>{g.fillStyle='#050505';g.fillRect(0,0,256,84);g.fillStyle='#ffb238';g.font='700 62px Oswald,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(s+' km/h',128,46);}));spdMesh.material.needsUpdate=true;}
/* ================= lights ================= */
const key=new T.DirectionalLight('#fff',3);key.castShadow=true;key.shadow.mapSize.set(TIER?1024:1536,TIER?2048:3072);{const c=key.shadow.camera;c.left=-3.6;c.right=3.6;c.top=12.5;c.bottom=-12.5;c.near=1;c.far=90;c.up.set(0,0,-1);key.shadow.bias=-.0004;key.shadow.normalBias=.018;key.shadow.radius=3;}
scene.add(key,key.target);const fills=[0,1,2].map(()=>{const l=new T.DirectionalLight('#fff',1);scene.add(l,l.target);return l;});const hemi=new T.HemisphereLight('#fff','#333',.5);scene.add(hemi);
const LK={ // key dir, key col/int, fills, hemi, exposure
 night:{k:[-.62,.72,-.42],kc:'#fff3df',ki:2.1,f:[[.75,.62,-.5,1.35],[-.5,.7,.62,.9],[.45,.8,.62,.85]],fc:'#f3f1ff',h:['#3a4a70','#2c3a22',.55],ex:1.02,env:.55,sky:['#020409','#071021','#16233a'],night:1},
 day:{k:[-.42,.8,.42],kc:'#fff1d8',ki:4.3,f:[],fc:'#fff',h:['#9fc4f2','#6b6a45',1.25],ex:.78,env:.9,sky:['#1c54b0','#5b9be0','#bcd8ee'],night:0,cl:1},
 koshien:{k:[-.3,.92,.28],kc:'#fff4dc',ki:4.9,f:[],fc:'#fff',h:['#9cc4f5','#7a6a4a',1.3],ex:.76,env:.95,sky:['#0f49a8','#3f8ce6','#cfe4f2'],night:0,cl:1.25},
 dusk:{k:[-.86,.3,-.42],kc:'#ffb070',ki:3.1,f:[[.6,.7,-.45,.55]],fc:'#cfd8ff',h:['#b09ac4','#6d5640',1.7],ex:1.2,env:.8,sky:['#1d2a5c','#94567e','#f0935a'],night:0,cl:1.1},
 dome:{k:[-.2,.95,-.15],kc:'#fbfaf4',ki:1.8,f:[[.6,.75,-.35,.9],[-.5,.75,.55,.8],[.4,.8,.5,.7]],fc:'#f4f7ff',h:['#aab0b8','#3b4636',.9],ex:.9,env:.8,sky:['#888','#999','#777'],night:1},
 cage:{k:[-.22,.96,-.12],kc:'#eefaf2',ki:2.0,f:[[.5,.8,-.5,1.0],[-.4,.8,.6,1.1]],fc:'#f2fbf6',h:['#aab4b2','#4a5a4e',1.7],ex:1.08,env:.8,sky:['#0b0d10','#101317','#14181d'],night:1}};
LK.rise={...LK.dusk,kc:'#ffc07a',ki:3.4,h:['#c8a6b4','#7a5a40',1.8],sky:['#23397c','#e0785a','#ffc05c'],cl:1.2};LK.nightpark={...LK.night,ki:1.8,f:[[.75,.62,-.5,1.15],[-.5,.7,.62,.7]],kc:'#ffe6bd',h:['#34405c','#262d22',.7],ex:1.2,sky:['#02040a','#080f1e','#1b2233']};LK.ocean={...LK.day,ki:4.6,kc:'#fff0d0',h:['#9fd4f2','#8a7a50',1.35],sky:['#1167b8','#4db2dc','#d8f0ea'],cl:.7};
LK.mlb={...LK.night,sky:['#04040c','#0f0f26','#2b2340']};LK.ws={...LK.night,ki:2.3,sky:['#05030b','#160d26','#3a2038']};LK.dayMid=LK.day;LK.duskMid=LK.dusk;
const DINF={koshien:1,day:1,dayMid:1};
const pm=new T.PMREMGenerator(R),ENV={};
function envFor(k,L,lamps){if(ENV[k]){const e=ENV[k];delete ENV[k];ENV[k]=e;return e.rt.texture;}const s=new T.Scene();const m=sky.clone();s.add(m);const g=new T.Mesh(new T.CircleGeometry(300,24).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:L.night?'#0e170c':'#4a4a2e'}));g.position.y=-1.5;s.add(g);
  if(lamps)for(const a of [...LP,128,232,152,208]){const q=new T.Mesh(new T.PlaneGeometry(30,10),new T.MeshBasicMaterial({color:new T.Color(22,21,19),side:T.DoubleSide}));const p=polar(140,a);q.position.set(p[0],50,p[1]);q.lookAt(0,0,0);s.add(q);}
  if(k==='cage')for(let z=5;z>-25;z-=6){const q=new T.Mesh(new T.PlaneGeometry(6,.6),new T.MeshBasicMaterial({color:new T.Color(9,9.4,9),side:T.DoubleSide}));q.position.set(0,8,z);q.rotation.x=Math.PI/2;s.add(q);}
  const ks=Object.keys(ENV);if(ks.length>3){ENV[ks[0]].rt.dispose();delete ENV[ks[0]];}const rt=pm.fromScene(s,0,.1,700);ENV[k]={rt};return rt.texture;}
let curKey='',LT=null,EX=1;
function theme(th,cage){const k=th.key+(cage?'c':'');if(k===curKey)return;curKey=k;du.length=0;const L=LT=LK[th.light||th.key]||LK.night;EX=L.ex;
  key.color.set(L.kc);key.intensity=L.ki;const d=v(...L.k).normalize();key.userData.d=d;key.target.position.set(0,0,-9);key.position.copy(d).multiplyScalar(45).add(key.target.position);
  fills.forEach((l,i)=>{const f=L.f[i];l.visible=!!f;if(f){l.color.set(L.fc);l.intensity=f[3];l.position.set(f[0],f[1],f[2]);}});hemi.color.set(L.h[0]);hemi.groundColor.set(L.h[1]);hemi.intensity=L.h[2];
  skyU.c0.value.set(L.sky[0]);skyU.c1.value.set(L.sky[1]);skyU.c2.value.set(L.sky[2]);skyU.night.value=L.night;skyU.cl.value=L.cl||0;skyU.sun.value.copy(d);
  scene.fog.color.set(L.sky[2]).lerp(col(L.night?'#0b1220':'#c4d6e6'),L.night?.4:.35);scene.fog.density=cage?.0005:L.night?.0021:.0026;if(th.dome)scene.fog.color.set('#6f757c');
  park.visible=!cage;cageG.visible=cage;gU.cage.value=cage?1:0;const di=th.dirt??DINF[th.key]??0;gU.dInf.value=di;gU.cD.value.set(th.dcol||(th.key==='koshien'?'#5a3d29':di?'#86694a':'#6e4c33'));gU.cG1.value.set(cage?'#3a5f3c':th.dome?'#2c6a30':L.night?'#38602a':'#48702c');
  dome.visible=!!th.dome;towers.visible=!cage&&!th.dome&&(th.towers||th.crowd==='hi')&&!SOFT[th.park];lampM.color.setScalar(L.night?12:.9);towers.children.forEach(c=>{if(c.isSprite)c.visible=!!L.night;});sky.visible=!cage&&!th.dome;
  if(!cage){const pk=th.park||th.crowd;if(!PARKS[pk]){const old=Object.keys(PARKS);if(old.length>1){const o=PARKS[old[0]];park.remove(o);[adTex,crowdTex,sbT,roofTex,haloTex,netTex,NOISE].forEach(t=>KEEPT.add(t));[crowdM,lampM,steel,white].forEach(m=>KEEPM.add(m));freeObj(o,new Set());delete PARKS[old[0]];}PARKS[pk]=buildPark(pk,th);}for(const q in PARKS)PARKS[q].visible=q===pk;}
  scene.environment=envFor(cage?'cage':th.light||th.key,L,L.night&&!cage&&th.light!=='nightpark');for(const m of allMats)m.envMapIntensity=L.env;groundM.envMapIntensity=.12;trail.material.uniforms.L.value=L.night?2:3;}
const allMats=[];
/* ================= players ================= */
const ST={bat:{shirt:'#e9e9ea',pants:'#e6e6e6',sock:'#0c1838',hat:'#0b1636',helmet:true,glove:'#101114',num:'68',word:'TOKYO',ink:'#0b1a4a',ink2:'#c22a22',pin:1,dirt:.35},
 pit:{shirt:'#8f969f',pants:'#8b929b',sock:'#5a1512',hat:'#4c100e',num:'18',word:'VISITORS',ink:'#5e1411',ink2:'#f0ece0',mitt:'f',mittC:'#6b3a1a',dirt:.3},
 pitG:{shirt:'#8f969f',pants:'#8b929b',sock:'#5a1512',hat:'#4c100e',num:'62',word:'VISITORS',ink:'#5e1411',ink2:'#f0ece0',mitt:'f',mittC:'#1c1a19',dirt:.4,skin:'#c98d6c',hair:'#3a2415',beard:1,mullet:1,lefty:1},
 pitP:{shirt:'#e9e9ea',pants:'#e6e6e6',sock:'#0c1838',hat:'#0b1636',num:'11',word:'TOKYO',ink:'#0b1a4a',ink2:'#c22a22',pin:1,mitt:'f',mittC:'#8a5020',dirt:.3},
 batP:{shirt:'#8f969f',pants:'#8b929b',sock:'#5a1512',hat:'#4c100e',helmet:true,glove:'#141414',num:'5',word:'VISITORS',ink:'#5e1411',ink2:'#f0ece0',dirt:.4},
 cat:{shirt:'#e9e9ea',pants:'#e6e6e6',sock:'#0c1838',hat:'#0b1636',helmet:true,mask:true,num:'22',word:'TOKYO',ink:'#0b1a4a',mitt:'c',mittC:'#a4632a',pads:1,dirt:.6},
 ump:{shirt:'#101216',pants:'#2b2e34',sock:'#0c0c0e',hat:'#0a0a0c',mask:true,num:'',word:' ',ink:'#ffffff',dirt:0}};
const PST={};const pstyle=d=>PST[d.id]||(PST[d.id]={...ST.pit,...(d.look||{}),lefty:d.lefty?1:0});
/* 野手のユニフォームを相手投手のチームに合わせる */
function tint(h,st){if(h.tk===st)return;h.tk=st;const U=h.mat.userData.U;U.cS.value.set(st.shirt);U.cP.value.set(st.pants);U.cK.value.set(st.sock);U.cPin.value.set(st.ink);U.pin.value=st.pin||0;h.att[0][0].traverse(o=>{if(o.material&&!o.material.map&&o.material.color)o.material.color.set(st.hat);});}
/* 対戦し終えた相手や前のユニフォームは、直近の3人分だけ残して片づける(遊ぶほど重くなるのを防ぐ) */
const KEEPT=new Set();const freeMat=m=>{for(const k in m){const t=m[k];if(t&&t.isTexture&&!KEEPT.has(t))t.dispose();}const U=m.userData&&m.userData.U;if(U&&U.tU)U.tU.value.dispose();m.dispose();};
const freeObj=(g,keepG)=>g.traverse(o=>{if(o.geometry&&!keepG.has(o.geometry))o.geometry.dispose();if(o.isInstancedMesh)o.dispose();if(o.skeleton)o.skeleton.dispose();for(const m of o.material?[].concat(o.material):[])if(m!==inkM&&!KEEPM.has(m))freeMat(m);});
const KEEPM=new Set();let swN=0,keepG=null;
function sweep(){swN++;for(const k in H)if(H[k].used)H[k].seen=swN;if(swN%10)return;if(!keepG)keepG=new Set([GEO.hi,GEO.lo,MITT_C,MITT_F]);
  for(const pre of ['p_','bat_','foe_','pitP_']){const L=Object.keys(H).filter(k=>k.startsWith(pre)&&!H[k].used).sort((a,b)=>(H[b].seen||0)-(H[a].seen||0)).slice(3);for(const k of L){const h=H[k];dark(h,false);scene.remove(h.g);const ms=new Set();h.g.traverse(o=>{if(o.material)ms.add(o.material);});for(let i=allMats.length-1;i>=0;i--)if(ms.has(allMats[i]))allMats.splice(i,1);freeObj(h.g,keepG);delete H[k];}}}
const H={};const hum=(k,st,lod)=>{if(!H[k]){if(st.girl&&GIRL){const h=H[k]=asGirl(()=>new Human(st,lod)),p=h.pose.bind(h);h.pose=(s,k=1,mu=0)=>asGirl(()=>p({...s,P:s.P.clone().add(v(0,GIRL.dy*k,0))},k,mu));}else H[k]=new Human(st,lod);H[k].g.traverse(o=>{if(o.material&&'envMapIntensity' in o.material){allMats.push(o.material);o.material.envMapIntensity=LT?LT.env:1;}});}H[k].used=true;return H[k];};
/* interpolation of key poses (non-uniform cubic Hermite) */
function track(keys){const n=keys.length,D0=keys[0][1].length,m=keys.map((k,i)=>{const a=keys[Math.max(0,i-1)],b=keys[Math.min(n-1,i+1)],dt=(b[0]-a[0])||1;return (i===0||i===n-1)?new Array(D0).fill(0):k[1].map((x,j)=>{const s=(b[1][j]-a[1][j])/dt,p=(x-a[1][j])/(k[0]-a[0]),q=(b[1][j]-x)/(b[0]-k[0]);return p*q<=0?0:Math.sign(s)*Math.min(Math.abs(s),3*Math.abs(p),3*Math.abs(q));});});
  return t=>{if(t<=keys[0][0])return keys[0][1];if(t>=keys[n-1][0])return keys[n-1][1];let i=0;while(t>keys[i+1][0])i++;const h=keys[i+1][0]-keys[i][0],u=(t-keys[i][0])/h,u2=u*u,u3=u2*u;return keys[i][1].map((x,j)=>(2*u3-3*u2+1)*x+(u3-2*u2+u)*h*m[i][j]+(-2*u3+3*u2)*keys[i+1][1][j]+(u3-u2)*h*m[i+1][j]);};}
/* ---- pitcher: right-hander, origin = rubber, +z = home ----
   [pelvis x y z, pelvisYaw, chestYaw, chestLean, chestTilt | R grip x y z, R pole xyz | L grip xyz, L pole xyz | L toe x y z, yaw, pitch | R toe xyz yaw pitch | R fd xyz] */
const PKRAW=[
 [0,   [0,.93,-.03,-82,-80,4,0,    -.27,1.24,.02, -.1,-.8,-.7,  -.29,1.21,.05, -.1,-.8,.7,  -.04,0,.27,-72,0,   -.08,0,-.0,-86,0,  -.5,.4,.3]],
 [.25, [0,.93,-.05,-84,-82,5,0,    -.27,1.26,.01, -.1,-.8,-.7,  -.29,1.23,.04, -.1,-.8,.7,  -.05,.02,.26,-74,12, -.08,0,-.0,-86,0,  -.5,.4,.3]],
 [.78, [.01,.95,-.03,-104,-98,8,2, -.26,1.36,-.01, -.1,-.8,-.7, -.28,1.33,.02, -.1,-.8,.7,  -.36,.55,.10,-92,28, -.08,0,-.0,-88,0,  -.5,.4,.3]],
 [.95, [.01,.93,.05,-104,-100,8,5, -.24,1.22,-.0, -.1,-.6,-.9,  -.24,1.24,.12, -.1,-.8,.7,  -.33,.42,.16,-90,30, -.08,0,-.0,-88,0,  -.4,-.2,-.1]],
 [1.12,[.01,.83,.42,-88,-98,6,11,  -.16,.80,-.1, .3,.3,-1,      -.16,1.2,.78, -.3,-.5,.4,   -.15,.12,.86,-70,8,  -.08,0,-.0,-88,6,  -.1,-.8,-.5]],
 [1.24,[.0,.76,.82,-62,-94,2,9,    -.10,1.22,-.06, .2,.6,-1,    -.05,1.27,1.32, -.4,-.6,.2,  -.02,-.05,1.36,-22,-8, -.09,0,.0,-80,28, .1,.7,-.55]],
 [1.32,[.0,.74,1.0,-22,-66,-6,4,   -.32,1.62,.42, -.6,-.1,-.7,  .05,1.22,1.5, -.2,-.8,.2,   .02,-.11,1.5,-8,0,   -.10,.0,.03,-62,45, .1,.9,-.35]],
 [1.40,[.0,.75,1.1,2,-14,-20,-6,   -.60,1.47,.66, -.7,-.1,.7,   .30,1.10,1.36, .5,-.8,-.4,  .02,-.12,1.5,-5,0,   -.12,.03,.12,-40,62, -.1,.1,-1]],
 [1.47,[.0,.79,1.16,8,16,31,-19,   -.45,1.55,1.64, -1,.1,-.3,   .28,1.05,1.36, .6,-.7,-.7,  .02,-.12,1.5,-4,0,   -.14,.10,.26,-28,70, 0,.75,.65]],
 [1.56,[.0,.82,1.22,16,44,52,-14,  .02,.92,1.86, -1,.5,0,       .32,1.0,1.28, .7,-.6,-.7,   .02,-.12,1.5,-4,0,   -.2,.32,.42,-14,72, .3,-.7,.6]],
 [1.72,[.02,.84,1.30,22,64,66,-6,  .36,.62,1.62, -.8,.3,.6,     .38,1.05,1.12, .8,-.4,-.7,  .02,-.12,1.5,-4,0,   -.3,.66,.70,-6,62, .5,-.8,0]],
 [2.0, [.0,.86,1.42,12,44,48,0,    .22,.66,1.72, -.8,.1,.3,     .34,.98,1.42, .8,-.4,-.4,   .04,-.12,1.5,2,0,    -.36,.30,1.36,-6,18, .3,-.8,.4]],
 [2.35,[-.12,.80,1.62,0,4,34,0,    -.24,.70,2.05, -.9,.1,-.3,   .16,.78,2.06, .9,.1,-.3,    .16,-.13,1.62,10,0,  -.44,-.13,1.70,-12,0, -.1,-.5,.7]]];const PK=track(PKRAW);
/* 助っ人左腕: 頭上まで振りかぶる→胸より高く足を上げる→のけぞる→真上から叩きつける(右投げで書いて反転) */
const PKG=track([
 [0,   [0,.94,-.03,-80,-78,4,0,    -.27,1.24,.02, -.1,-.8,-.7,  -.29,1.21,.05, -.1,-.8,.7,  -.04,0,.27,-72,0,   -.08,0,-.0,-86,0,  -.5,.4,.3]],
 [.34, [0,.95,-.09,-72,-70,-7,0,   -.16,1.93,-.02, -.7,-.1,-.8, -.18,1.90,.03, -.7,-.1,.8,  -.02,.03,.10,-60,8,  -.08,0,-.0,-86,0,  -.2,1,.1]],
 [.80, [.0,.97,-.07,-116,-108,0,10, -.24,1.50,-.10, -.1,-.8,-.7, -.26,1.47,-.06, -.1,-.8,.7, -.46,.98,.02,-104,-16, -.08,0,-.0,-90,0, -.5,.6,.2]],
 [.95, [.0,.95,.04,-114,-108,2,15, -.21,1.22,-.14, -.1,-.6,-.9, -.22,1.34,.08, -.1,-.8,.7,  -.44,.80,.22,-98,-8, -.08,0,-.0,-90,0,  -.4,-.3,-.2]],
 [1.12,[.0,.83,.46,-94,-102,4,21,  -.12,.74,-.24, .3,.3,-1,     -.14,1.62,.82, -.4,-.7,.2,  -.18,.22,1.0,-74,0,  -.08,0,-.0,-88,8,  -.1,-.8,-.5]],
 [1.24,[.0,.76,.90,-66,-96,0,15,   -.08,1.25,-.20, .2,.6,-1,    -.04,1.56,1.36, -.4,-.7,.2, -.02,-.03,1.53,-22,-8, -.09,0,.0,-80,30, .1,.8,-.5]],
 [1.32,[.0,.74,1.10,-24,-68,-10,6, -.20,1.72,.38, -.6,.1,-.7,   .06,1.36,1.60, -.2,-.8,.2,  .02,-.12,1.66,-8,0,  -.10,.0,.05,-62,46, .1,.9,-.35]],
 [1.40,[.0,.76,1.20,2,-14,-27,-18, -.42,1.62,.72, -.7,.3,.6,    .30,1.14,1.46, .5,-.8,-.4,  .02,-.13,1.66,-5,0,  -.12,.03,.16,-40,62, -.1,.2,-1]],
 [1.47,[.0,.82,1.27,8,16,26,-37,   -.16,1.88,1.66, -1,.5,-.3,   .30,1.02,1.46, .6,-.7,-.7,  .02,-.13,1.66,-4,0,  -.14,.12,.32,-28,70, 0,.85,.5]],
 [1.56,[.0,.86,1.34,16,42,58,-22,  .16,.98,2.02, -1,.5,0,       .34,1.0,1.36, .7,-.6,-.7,   .02,-.13,1.66,-4,0,  -.22,.44,.50,-14,74, .3,-.7,.6]],
 [1.72,[.02,.89,1.42,24,66,80,-8,  .40,.40,1.72, -.8,.3,.6,     .42,1.0,1.18, .8,-.4,-.7,   .02,-.13,1.66,-4,0,  -.34,1.0,.62,-6,70,  .5,-.8,0]],
 [2.0, [.02,.88,1.54,30,58,56,0,   .30,.56,1.80, -.8,.1,.3,     .38,.92,1.46, .8,-.4,-.4,   .04,-.13,1.66,4,0,   -.10,.40,1.70,10,16, .3,-.8,.4]],
 [2.4, [.06,.84,1.72,22,26,34,0,   -.12,.74,2.2, -.9,.1,-.3,    .30,.80,2.1, .9,.1,-.3,     .10,-.14,1.72,10,0,  .06,-.16,2.12,16,0,  -.1,-.5,.7]]]);
/* 標準フォームPKの一部の列だけを差し替えて別フォームを作る。{キー番号:{列:値}}
   キー: 0構え 1始動 2足上げ 3下り始め 4割れ 5着地前 6着地 7しなり 8リリース 9叩き 10フォロー 11 12戻り
   列: 0-2骨盤 3骨盤向き 4胸向き 5前傾 6横傾(+で投げ腕側) 7-9投げ手 10-12肘向き 13-15グラブ 19-21踏み足 22向き 23つま先 24-26軸足 29-31指の向き */
const PKK=PKRAW,FORMS={};
const FSPEC={};function form(name,P,shift){FSPEC[name]=P;FORMS[name]=track(PKK.map(([t,a],i)=>{const b=a.slice(),p=P[i]||{};for(const c in p)b[c]=p[c];return [t,b];}));}
const V_=(c,...x)=>Object.fromEntries(x.map((y,i)=>[c+i,y])),J_=(...o)=>Object.assign({},...o);
FORMS.std=PK;FORMS.giant=PKG;
form('side',{2:J_({5:12,20:.48}),4:J_({5:16,6:6},V_(7,-.14,.80,-.16)),5:J_({5:14,6:4},V_(7,-.20,1.0,-.12),V_(29,-.2,.2,-1)),6:J_({1:.71,5:12,6:8},V_(7,-.50,1.08,.34),V_(10,-.5,.3,-.8),V_(29,-.4,.2,-.9)),7:J_({1:.71,4:-12,5:6,6:14},V_(7,-.80,1.06,.78),V_(10,-.5,.2,.8),V_(29,-.7,.1,-.7)),
 8:J_({1:.73,4:22,5:24,6:15},V_(7,-.80,1.06,1.52),V_(10,-.7,.6,-.4),V_(29,-.45,.2,.87)),9:J_({1:.77,4:62,5:36,6:6},V_(7,.12,.94,1.92)),10:J_({4:82,5:44,6:0,25:.40},V_(7,.42,.86,1.52)),11:{5:34}});
form('under',{2:J_({5:22,20:.42}),3:{5:30},4:J_({1:.76,5:38,6:10},V_(7,-.14,.86,-.24)),5:J_({1:.66,5:44,6:14},V_(7,-.26,1.02,-.22),V_(29,-.2,.4,-.9)),6:J_({1:.60,4:-58,5:46,6:20},V_(7,-.52,.72,.22),V_(10,-.5,.6,-.6),V_(29,-.3,-.2,-.9)),7:J_({1:.58,4:-8,5:48,6:26},V_(7,-.76,.50,.72),V_(10,-.4,.9,.2),V_(29,-.5,-.4,-.8)),
 8:J_({1:.60,4:22,5:52,6:26},V_(7,-.72,.42,1.50),V_(10,-.6,.8,-.1),V_(29,-.3,.05,.95)),9:J_({1:.68,4:52,5:46,6:14},V_(7,-.02,1.06,2.02),V_(29,.3,.6,.7)),10:J_({1:.76,4:72,5:40,6:4,25:.22},V_(7,.36,1.26,1.62)),11:J_({5:34},V_(7,.30,.98,1.70))});
/* 長身細身のエース: 膝を胸まで抱え込み、大きくしならせて上から */
form('ace',{1:J_({1:.95,20:.18},V_(7,-.24,1.44,.0),V_(13,-.26,1.41,.03)),2:J_({1:.97,3:-112,4:-104,5:12},V_(7,-.26,1.46,-.04),V_(13,-.28,1.43,0),V_(19,-.36,.80,.06),{23:8}),3:J_({6:8},V_(19,-.35,.68,.16)),4:J_({2:.48,6:16},V_(7,-.14,.72,-.22),V_(13,-.14,1.42,.86)),5:J_({2:.90,6:13},V_(7,-.10,1.24,-.24),V_(13,-.03,1.42,1.36),{21:1.48}),6:J_({2:1.08,5:-10},V_(7,-.28,1.68,.40),{21:1.64}),7:J_({2:1.18,5:-26,6:-12},V_(7,-.52,1.56,.70),{21:1.64}),
 8:J_({2:1.25,5:30,6:-27},V_(7,-.34,1.72,1.70),{21:1.64}),9:J_({2:1.30,5:58},V_(7,.10,.92,2.0),{21:1.64}),10:J_({2:1.38,5:74,25:.86,21:1.64},V_(7,.40,.52,1.70)),11:J_({2:1.50,21:1.64}),12:{2:1.70,21:1.74}});
/* 変則: 背中を向けて止まり、グラブを高く放り上げ、投げた勢いで跳ねる */
form('weird',{1:J_({1:.90,3:-60,4:-40,5:26},V_(7,-.12,.66,.24),V_(13,-.10,.64,.28),{20:.0,21:.18}),2:J_({1:.90,3:-152,4:-172,5:20,6:0},V_(7,.02,1.02,-.30),V_(13,-.06,1.0,-.26),V_(19,-.12,.62,-.26),{22:-150,23:30}),3:J_({1:.88,2:.02,3:-150,4:-170,5:24,6:4},V_(7,.04,.92,-.32),V_(13,-.08,1.12,-.20),V_(19,-.24,.66,-.14),{22:-142,23:26}),
 4:J_({3:-112,4:-138,6:14},V_(7,-.02,.80,-.22),V_(13,-.10,1.60,.62),V_(19,-.34,.34,.72)),5:J_({3:-70,4:-108,6:12},V_(7,-.14,1.16,-.06),V_(13,.02,1.84,1.10),V_(19,-.18,.04,1.28)),6:J_({4:-74,6:0},V_(7,-.32,1.52,.44),V_(13,.12,1.62,1.36)),7:J_({5:-12,6:-14},V_(7,-.42,1.60,.86),V_(13,.38,1.2,1.2)),8:J_({1:.84,5:26,6:-26},V_(7,-.30,1.72,1.50)),
 9:J_({1:.92,4:58,5:44},V_(7,.22,1.12,1.90)),10:J_({1:1.04,2:1.46,4:96,5:40,6:8},V_(7,.44,.90,1.50),V_(19,.06,.14,1.60),V_(24,-.34,.34,1.02)),11:J_({1:.94,2:1.62,3:60,4:92,5:24},V_(7,.40,1.0,1.60),V_(19,.12,-.10,1.66),V_(24,.30,.30,1.60))});
/* 変則サイドスロー: 背中を向けて止まる入りから、沈み込んで真横に腕が出る */
{const W=FSPEC.weird,S=FSPEC.side;form('snake',{...S,1:W[1],2:W[2],3:W[3],4:J_(W[4],{5:16},V_(7,-.14,.80,-.16)),5:J_(S[5],{3:-70,4:-104},V_(13,.02,1.62,1.10))});}
/* クイック: ほとんど足を上げない */
form('quick',{1:{20:.08,5:10},2:J_({1:.90,3:-86,4:-84,5:10},V_(19,-.08,.16,.34),{23:6}),3:J_({1:.88,2:.16,3:-86,4:-88},V_(19,-.08,.14,.52),{23:4})});
/* 年配・草野球: 小さく、軽く */
form('oyaji',{2:J_({3:-88,4:-84},V_(19,-.18,.26,.20),{23:14}),3:J_(V_(19,-.18,.22,.28)),5:{1:.84,21:1.02},6:J_({1:.84,2:.72,21:1.10},V_(7,-.34,1.50,.30)),7:J_({1:.85,2:.80,5:-6,21:1.10},V_(7,-.48,1.46,.48)),8:J_({1:.87,2:.84,5:16,6:-10,21:1.10},V_(7,-.42,1.56,1.18)),9:J_({1:.89,2:.88,5:26,21:1.10},V_(7,.0,1.08,1.42)),10:J_({1:.90,2:.94,4:40,5:30,21:1.10},V_(7,.26,.80,1.26),V_(24,-.22,.12,.40),{28:40}),11:{1:.92,2:.98,5:22,21:1.10,24:-.26,25:.0,26:.8,28:10},12:{1:.93,2:1.0,5:14,21:1.10,24:-.28,25:-.02,26:.9}});
const mirV=a=>v(-a.x,a.y,a.z),mirQ=a=>new Q4(a.x,-a.y,-a.z,a.w);
function mirror(s){const H=h=>({...h,g:mirV(h.g),lat:mirV(h.lat),pole:mirV(h.pole),fd:h.fd?mirV(h.fd):null}),F=f=>({a:mirV(f.a),q:mirQ(f.q)});return {...s,P:mirV(s.P),Rp:mirQ(s.Rp),Rc:mirQ(s.Rc),Rh:mirQ(s.Rh),hL:H(s.hR),hR:H(s.hL),fL:F(s.fR),fR:F(s.fL),kL:mirV(s.kR),kR:mirV(s.kL)};}
function pitcherSpec(t,k,flat,look,form){const a=(FORMS[form]||PK)(t),b=v(0,0,-18.44),y0=flat?0:.25,o=(i,s=k)=>v(a[i]*s,a[i+1]*s+y0,a[i+2]*s).add(b),fy=z=>flat?Math.max(a[z+1],0)+.0:a[z+1];
  const s={P:o(0),Rp:ypr(a[3],0,0),Rc:ypr(a[4],a[5],a[6]),hR:{g:o(7),pole:v(a[10],a[11],a[12]),lat:v(0,1,0)},hL:{g:o(13),pole:v(a[16],a[17],a[18]),lat:v(0,1,0)}};
  // the ball hand: palm turns toward the plate at release
  const fd=v(a[29],a[30],a[31]).normalize();s.hR.fd=fd;const rel=sm((t-1.15)/.2);s.hR.lat=v(1,0,.05);if(t>1.5)s.hR.lat.lerp(v(.8,.5,-.5),sm((t-1.5)/.3));
  s.hL.fd=v(lerp(-.5,.1,sm((t-1)/.25)),lerp(.8,.35,sm((t-1)/.25)),lerp(.05,.9,sm((t-1)/.25)));s.hL.lat=v(1,.15,.1);
  const L=v(a[19]*k,fy(19)*k+y0,a[21]*k).add(b),Rf=v(a[24]*k,fy(24)*k+y0,a[26]*k).add(b);s.fL=foot(L,a[22],a[23],k);s.fR=foot(Rf,a[27],a[28],k);
  const kf=(yaw)=>v(Math.sin(yaw*D),.25,Math.cos(yaw*D));s.kL=kf(lerp(a[3],a[22],.5));s.kR=kf(lerp(a[3],a[27],.6)).add(v(.25*sm((t-1.1)/.2),0,0));
  s.Rh=lookQ(look||v(0,-.03,1),a[4],78);if(t>1.35)s.Rh=s.Rh.slerp(ypr(a[4]*.35,a[5]*.45,a[6]),.35);s.noFix=t<1.1||t>1.5;return s;}
/* ---- batter (right-handed, faces +x, pitcher at -z) ----
   左打ちは、右打ちとして全部計算してから最後に左右を反転する。確信歩きと雄叫びだけは、左打席からも一塁へ向かう */
let LHB=false;const shiftX=(s,x)=>{const m=a=>a.clone().add(v(x,0,0)),H=h=>({...h,g:m(h.g)}),F=f=>({a:m(f.a),q:f.q});return {...s,P:m(s.P),hL:H(s.hL),hR:H(s.hR),fL:F(s.fL),fR:F(s.fR)};};
const toFirst=s=>LHB?mirror(shiftX(s,-2*BX)):s;
const BX=-1.0;
const batK=track([ // p: grip offset [x from BX, y, z] , bat dir
 [-.001,[.20,1.40,.36, -.42,.86,.02]],[.18,[.23,1.37,.37, -.34,.86,.36]],[.38,[.31,1.24,.27, -.10,.55,.86]],[.58,[.42,1.10,.12, .12,.10,.99]],[.8,[.46,1.0,-.10, .62,-.08,.78]]]);
const batF=track([[1.14,[.44,1.02,-.40, .72,.02,-.70]],[1.32,[.30,1.18,-.50, -.02,.20,-.98]],[1.55,[-.19,1.38,-.50, -.72,.36,-.55]],[1.85,[-.39,1.50,-.20, -.86,.12,.42]],[2.4,[-.41,1.47,-.10, -.55,-.18,.80]]]);
/* 豪快: 前の手一本で、体の前を通して捕手の方まで大きく振り切る */
const batG1=track([[1.14,[.44,1.02,-.40, .72,.02,-.70]],[1.34,[.18,1.12,-.62, -.10,.08,-.99]],[1.62,[-.36,1.22,-.60, -.86,.10,-.50]],[1.95,[-.62,1.27,-.12, -.80,.06,.60]],[2.5,[-.46,1.22,.42, -.30,-.04,.95]],[3.3,[-.30,1.17,.60, -.10,-.12,.99]],[6,[-.26,1.12,.62, -.06,-.20,.98]]]);
const nv=(a,i)=>v(a[i],a[i+1],a[i+2]);
/* 天突き: 振り抜いたあと、バットを空へ突き上げる / 担ぎ: 前の肩にかつぐ */
const batU=track([[1.14,[.44,1.02,-.40, .72,.02,-.70]],[1.34,[.26,1.24,-.56, .02,.36,-.93]],[1.62,[-.08,1.50,-.54, -.52,.70,-.48]],[2.05,[-.27,1.70,-.33, -.40,.90,.10]],[2.7,[-.30,1.76,-.24, -.16,.97,.18]],[9,[-.30,1.76,-.24, -.14,.97,.17]]]);
const batS=track([[1.14,[.44,1.02,-.40, .72,.02,-.70]],[1.32,[.30,1.20,-.50, -.02,.22,-.97]],[1.56,[-.18,1.40,-.50, -.72,.40,-.52]],[1.9,[-.40,1.46,-.26, -.68,.42,.56]],[2.5,[-.40,1.33,-.22, -.06,.42,.90]],[3.1,[-.38,1.27,-.22, .10,.44,.89]],[9,[-.38,1.27,-.22, .10,.44,.89]]]);
const FT=[batF,batG1,batU,batS,batF];
function batPath(p,aim,ff){const psi=clamp((.98-aim.y)*.62,-.12,.62),d1=v(Math.cos(psi),-Math.sin(psi),0),H1=v(aim.x,aim.y,-(aim.z??.35)).addScaledVector(d1,-.66);const dy=(aim.y-.8),dx=aim.x;let H,d;
  const mk=a=>{const u=nv(a,0);return [v(BX+u.x+dx*.35,u.y+dy*.35,u.z),nv(a,3).normalize()];};
  if(p<=.8){[H,d]=mk(batK(p));const w=sm((p-.3)/.5)*.55;H.y+=dy*w*.6;}
  else if(p<1.14){const A=mk(batK(.8)),B=mk(batF(1.14));/* ここまでは全フォーム共通 */A[0].y+=dy*.33;if(p<1){const u=(p-.8)/.2;H=A[0].clone().lerp(H1,u*(1.35-.35*u));const an=A[1].angleTo(d1),ax=v().crossVectors(A[1],d1).normalize();d=A[1].clone().applyAxisAngle(ax,an*(u*.75+u*u*.25));}
    else{const u=(p-1)/.14;H=H1.clone().lerp(B[0],u);const an=d1.angleTo(B[1]),ax=v().crossVectors(d1,B[1]).normalize();d=d1.clone().applyAxisAngle(ax,an*u);}}
  else [H,d]=mk((FT[ff]||batF)(ff===4?Math.min(p,2.4):p));
  return {H,d:d.normalize(),d1,H1};}
/* 構え: h=手 d=バットの向き(構え→タメ) lean=前かがみ cr=腰の低さ lift=足の上げ幅 lz=足先を投手側へ fx,fz=前足の置き場所 op=体の開き */
const KF=[null,
 {h:[.36,1.45,.32,.34,1.46,.43],d:[-.28,.55,-.76,-.20,.45,-.86],lean:5,cr:0,lift:1.35,lz:-.24,fx:-.09,fz:0,op:0},
 {lift:.13,lz:0,fx:0,fz:.05,op:0},
 {h:[.42,1.08,-.04,.24,1.44,.36],d:[.02,.985,-.15,-.34,.93,-.06],lean:4,cr:-.02,lift:.9,lz:0,fx:-.10,fz:.11,op:16},
 {h:[.30,1.12,.22,.24,1.20,.36],d:[-.25,.78,.50,-.42,.86,.10],lean:31,cr:.15,lift:.45,lz:0,fx:.02,fz:-.14,op:-6},
 {h:[.17,1.80,.36,.24,1.52,.40],d:[-.06,.05,-.99,-.28,.72,-.52],lean:4,cr:-.01,lift:.9,lz:0,fx:-.04,fz:.03,op:4},
 {h:[.24,1.45,.28,.26,1.50,.36],d:[-.12,.93,-.34,-.20,.86,-.46],lean:8,cr:-.01,lift:1.65,lz:.13,fx:0,fz:.06,op:0}];
const nuki=(L,aim,K)=>{const a=(q,i)=>lerp(q[i],q[i+3],L);return [v(BX+a(K.h,0)+aim.x*.25,a(K.h,1)+(aim.y-.8)*.2,a(K.h,2)),v(a(K.d,0),a(K.d,1),a(K.d,2)).normalize()];};
function batterSpec(now,o){const {sw,L,S,aim,look,hold}=o;const kf=o.kf|0,K=KF[kf]||null,KH=K&&K.h?K:null,ff=o.ff|0,p=sw?clamp((now-sw.t0)/sw.dur,-.001,ff?9:2.4):-1;const idle=now/1000;
  let H,d,b=batPath(sw?p:-.001,aim,ff),hy,cy,lean,tilt,P;
  if(sw){const ext=p>1?sm((p-1)/.9):0;hy=lerp(lerp(74,170,sm(p/.85)),188,ext);cy=lerp(lerp(56,158,sm((p-.16)/.86)),236,ext);H=b.H;d=b.d;if(ff===1){const u=sm((p-1.14)/1.2);hy=lerp(hy,212,u);cy=lerp(cy,266,u);}}
  else{hy=lerp(86+(K?K.op*.7:0),kf===1||kf===6?64:76,L);cy=lerp(78+(K?K.op:0),56,L);
    const wag=(1-L)*Math.sin(idle*2.3)*(KH?.05:.09),br=Math.sin(idle*1.5)*.006;H=v(BX+lerp(.27,.20,L)+aim.x*.35,lerp(1.36,1.40,L)+(aim.y-.8)*.35+br,lerp(.22,.36,L));d=v(lerp(-.18,-.42,L)+wag*.5,.86,lerp(.46,.02,L)+wag).normalize();if(KH){const q=nuki(L,aim,KH);H=q[0];H.y+=br;d=q[1];d.y+=wag;d.normalize();}
    if(hold>0){const q=b.H1,e=v(BX+.30,1.18,.16),u=sm(hold);const H2=H.clone().lerp(e,Math.sin(u*Math.PI)*.6).lerp(q,u);const ax=v().crossVectors(d,b.d1).normalize();d=d.clone().applyAxisAngle(ax,d.angleTo(b.d1)*u);H=H2;cy=lerp(cy,112,u);hy=lerp(hy,100,u);}}
  const low=clamp((.95-aim.y),-.25,.7),ct=sw?sm((p-.2)/.7)*(1-sm((p-1.15)/.8)*.75):0.0;lean=lerp(13,19+low*30+aim.x*12,Math.max(ct,sm(hold||0)*.9));tilt=ct*-9;if(KH)lean=lerp(KH.lean,lean,sw?sm(p/.6):sm(hold||0));if(KH&&sw&&p<.5){const w=sm(p/.5),q=nuki(1,aim,KH),A=q[1],ax=v().crossVectors(A,d).normalize();H=q[0].lerp(H,w);d=A.clone().applyAxisAngle(ax,A.angleTo(d)*w).normalize();}
  const cr=.055+low*.10*Math.max(ct,.35)+.025*L;const sway=.012*Math.sin(idle*1.9)*(1-L);P=v(BX-.05+aim.x*.10,.965-cr-(KH?KH.cr*(sw?1-sm(p/.75):1-.25*L):0),.03+.07*L*(1-S)-.13*S-(sw?.05*sm(p):0)+sway);
  // lean toward the plate (x+) regardless of how far the chest has opened
  let kn=0;const P0=P.clone();if(sw&&ff>1){const u=sm((p-1.14)/1.3);if(ff===2){lean=lerp(lean,2,u);tilt=lerp(tilt,-20,u);P.y+=.045*u;cy=lerp(cy,228,u);}if(ff===3){lean=lerp(lean,4,u);tilt=lerp(tilt,-7,u);P.y+=.02*u;cy=lerp(cy,246,u);hy=lerp(hy,198,u);}
    if(ff===4){kn=sm((p-1.4)/1.5);lean=lerp(lean,6,u);tilt=lerp(tilt,-15,u);P.y=lerp(P.y,.455,kn);P.z-=.06*kn;H.y-=.43*kn;}}
  if(ff===1&&sw){const u=sm((p-1.14)/1.3);lean=lerp(lean,3,u);tilt=lerp(tilt,-24,u);P.add(v(.02*u,.03*u,.05*u));}if(kf===1||kf===6){const u=L*(1-sm(S));P.add(v(0,.015*u,.05*u));}
  const Rc=new Q4().setFromAxisAngle(v(0,0,-1),lean*D).multiply(new Q4().setFromAxisAngle(v(1,0,0),-tilt*D*.7)).multiply(qY(cy*D)),Rp=new Q4().setFromAxisAngle(v(0,0,-1),lean*.35*D).multiply(qY(hy*D));
  const s={P,Rp,Rc,av:1};const dn=d.clone();s.hL={g:H.clone(),lat:dn,pole:v(-.25,-1,-.35)};s.hR={g:H.clone().addScaledVector(d,.092),lat:dn,pole:sw&&p>.3?v(-.5,-1,.55):v(-.4,-.55,.85)};
  if(sw&&p>1.1){const k=sm((p-1.1)/.35);s.hL.pole.lerp(v(-.6,-1,.35),k);s.hR.pole.lerp(v(-.5,-.8,-.7),k);}
  if(sw){s.hL.reach=.32*sm((p-.35)/.3)*(1-sm((p-1.1)/.25));s.hR.reach=.32*sm((p-1.5)/.4);}
  const st=sm(S),lift=L*(1-st)*(K?K.lift:1);const tL=v(BX+.02+.10*lift,.30*lift*(kf===1?1-.35*st:1)+Math.sin(st*Math.PI)*(kf===1?.02:.05),lerp(lerp(-.30,-.10,L),-.62,st));if(st===0&&L===0)tL.z=-.30;if(K){tL.z+=K.lz*lift+K.fz*(1-L)*(1-st);tL.x+=K.fx*(1-L)*(1-st);if(kf===2)tL.z=lerp(tL.z,-.62,sm(L*.25)*(1-st));}
  s.fL=foot(v(tL.x+.06,tL.y,tL.z),lerp(82,lerp(84,122,st),L>0||st>0?1:0),lift*22-(sw?0:0));const q=sw?sm((p-.25)/.6):0;s.fR=foot(v(BX+.07,0,.36-.05*q),lerp(92,166,q),q*52);
  s.kL=v(1,.1,lerp(-.25,-.7,st));s.kR=v(1,.1,lerp(.15,-.9,q));
  if(kn>0){s.std={P:P0,fL:s.fL,fR:s.fR,kL:s.kL,kR:s.kR};const a=foot(v(BX+.04,0,.56),178,58),b=s.fR;s.fR={a:b.a.clone().lerp(a.a,kn),q:b.q.clone().slerp(a.q,kn)};s.kR=s.kR.clone().lerp(v(.05,-1,-.15),kn);const c=foot(v(BX+.13,0,-.70),128,0);s.fL={a:s.fL.a.clone().lerp(c.a,kn),q:s.fL.q.clone().slerp(c.q,kn)};}
  s.Rh=lookQ(look,cy-(sw&&p>1.1?sm((p-1.1)/.8)*45:0),sw?88:84,sw?-6:-4);if(ff===1&&sw&&p>1.5){/* 後ろの手を離し、顔の前から高く上げる */const u=sm((p-1.5)/1.15),w=sm((p-2.2)/2.2),up=v(BX-.40,1.62,-.34).lerp(v(BX-.34,1.90,-.36),w);const g0=s.hR.g.clone();s.hR.g=g0.lerp(v(BX-.62,1.42,-.30),sm(u*2)).lerp(up,sm(u*2-1));s.hR.fd=v(-.3,.5,.5).lerp(v(.05,1,.12),u);s.hR.lat=d.clone().lerp(v(.75,.05,-.65),u).normalize();s.hR.pole=v(-.5,-.8,-.6);s.hR.reach=0;s.hL.pole=v(-.5,-1,.0);s.hL.reach=.12*u;s.rel=u;
    s.Rh=s.Rh.slerp(lookQ(look,232,80,-3),u*.0);}
  s.bat={H,d};s.p=p;return s;}
const RETURN_MS=1350;function backSpec(A,s,u){const e=sm(u),X3=(a,b,c,d,t)=>{const l=(p,q)=>p.clone().slerp(q,t),i=l(a,b),j=l(b,c),k=l(c,d);return i.slerp(j,t).slerp(j.clone().slerp(k,t),t);};
  const n=blend(A,s,e);n.av=1;n.p=-1;n.Rc=X3(A.Rc,ypr(212,3),ypr(120,5),s.Rc,e);n.Rp=A.Rp.clone().slerp(s.Rp,e);n.P.y-=.02*Math.sin(Math.PI*e);
  const a=A.bat,b=s.bat,K=(t,x,y,z,p,q,r)=>[t,[x,y,z,p,q,r]],f=q=>[q.H.x-BX,q.H.y,q.H.z,q.d.x,q.d.y,q.d.z],T=track([[0,f(a)],K(.24,-.54,1.10,.14,-.72,-.36,.55),K(.44,-.36,.99,-.38,-.62,-.66,-.42),K(.60,.08,.95,-.46,.10,-.72,-.68),K(.75,.34,1.02,-.24,.42,-.12,-.90),K(.89,.33,1.20,.02,.20,.80,-.55),[1,f(b)]])(e);
  const H=v(BX+T[0],T[1],T[2]),d=v(T[3],T[4],T[5]).normalize(),w=sm((e-.48)/.22),j=H.clone().addScaledVector(d,.092);n.bat={H,d};n.hL.g=H.clone();n.hL.lat=d.clone();n.hL.fd=null;n.hL.reach=lerp(A.hL.reach||0,0,e);
  n.hR.g=A.hR.g.clone().lerp(v(BX+.30,1.10,-.16),sm(e/.55)).add(v(-.17,0,-.12).multiplyScalar(Math.sin(Math.PI*clamp(e/.55,0,1)))).lerp(j,w);n.hR.lat=A.hR.lat.clone().lerp(d,w).normalize();n.hR.fd=w<1&&A.hR.fd?A.hR.fd.clone().lerp(j.clone().sub(n.P).setY(0).normalize(),Math.max(w,sm(e/.55)*.8)):null;
  const st=(a,b,t0,t1,h)=>{const q=sm((u-t0)/(t1-t0)),r={a:a.a.clone().lerp(b.a,q),q:a.q.clone().slerp(b.q,q)};r.a.y+=Math.sin(Math.PI*q)*h;return r;};n.fR=st(A.fR,s.fR,.10,.48,.03);n.fL=st(A.fL,s.fL,.46,.84,.07);n.rel=1-e;return n;}
/* ---- バットフリップ: 右手一本で持ちかえて放り上げ、バットは回りながら落ちて転がる ---- */
let walked=false;const FLIP_R=.36,FLIP_V=v(.55,5.0,-1.1);
function flipSpec(s0,now,fl,look){if(fl.lead===undefined){fl.lead=s0.rel>.9?1:0;if(fl.lead)fl.t0=now+160;}const u=(now-fl.t0)/1000,k=fl.lead?sm((u+.16)/.40):sm(u/.24),up=sm((u-.2)/.2),dn=sm((u-1.15)/.55);
  const d1=v(-.35,.80,.30).normalize(),d2=v(.20,.96,-.16).normalize(),D0=s0.bat.d,d=(k<.5?D0.clone().lerp(d1,sm(k*2)):d1.clone().lerp(d2,sm(k*2-1))).normalize();
  const g=v(BX+.40,lerp(1.12,1.60,up),lerp(-.30,-.44,up)).lerp(v(BX+.30,.93,-.16),dn);
  const T={...s0,...(s0.std||{}),Rc:ypr(lerp(206,192,dn),lerp(3,-7,up)+dn*5),Rp:ypr(192,0),Rh:lookQ(look,196,60),hR:{g,lat:u<FLIP_R?d:v(.1,.9,-.3).normalize(),pole:v(.55,-1,.35)},hL:{g:v(BX-.34,.95,-.14),lat:v(0,.9,-.3).normalize(),pole:v(-.7,-.5,.7)}};
  const n=blend(s0,T,k);n.av=1;n.p=s0.p;n.hR.lat=(u<FLIP_R?d:T.hR.lat).clone();n.bat={H:n.hR.g.clone().addScaledVector(d,-.092),d};
  if(fl.lead&&k<1){/* 前の手で体の前へ戻し、後ろの手に持ちかえる */const A=s0.bat.H,B=n.bat.H.clone(),M=v(BX-.50,1.30,-.52),q=1-k,w=sm((k-.55)/.3),H=A.clone().multiplyScalar(q*q).addScaledVector(M,2*q*k).addScaledVector(B,k*k);n.bat.H=H;n.hL.g=H.clone().lerp(T.hL.g,sm((k-.72)/.28));n.hL.lat=d.clone().lerp(T.hL.lat,sm((k-.72)/.28)).normalize();n.hR.g=s0.hR.g.clone().lerp(H.clone().addScaledVector(d,.092),sm(k/.7));n.rel=1-w;n.rw=w;}return n;}
/* 確信歩き: 打球の行方を見ながら、一塁方向へゆっくり歩く。足は着いた場所から動かさない */
const WK={v:1.12,L:.70,yaw:136};
const walkS=u=>{u=Math.max(0,u);return WK.v*(u-.3*(1-Math.exp(-u/.3)));};
const frm=(b,yaw)=>{const fw=v(Math.sin(yaw*D),0,Math.cos(yaw*D)),sd=v(fw.z,0,-fw.x);return {fw,sd,o:(s,y,w)=>b.clone().addScaledVector(sd,s).addScaledVector(fw,w).add(v(0,y,0))};};
function walkSpec(s,look){const y=WK.yaw,O=v(BX,0,-.15),F=frm(O.clone().addScaledVector(v(Math.sin(y*D),0,Math.cos(y*D)),s),y),{fw,sd,o}=F,G0=frm(O,y).o;
  const ft=off=>{const c=s/(2*WK.L)+off,n=Math.floor(c),f=c-n,a=2*WK.L*(n+.3-off),w=f<.6?0:sm((f-.6)/.4),sw=f<.6?0:Math.sin((f-.6)/.4*Math.PI);return {s:a+2*WK.L*w,y:sw*.09,p:f<.42?0:f<.6?(f-.42)/.18*32:lerp(32,-12,w)};};
  const a=ft(0),e=ft(.5),ph=s/WK.L*Math.PI,c=Math.cos(ph),q=Math.sin(ph);
  return {P:o(-.035*q,.945-.016*Math.cos(ph*2),-.02),Rp:ypr(y+c*6,2),Rc:ypr(y+16-c*7,-5,q*3.5),Rh:lookQ(look,y+16,72),
    hL:{g:o(.33,.90+.03*Math.abs(c),.06-c*.20),pole:sd.clone().multiplyScalar(.7).addScaledVector(fw,-.8),lat:v(0,.9,0).addScaledVector(fw,.35).normalize()},hR:{g:o(-.33,.90+.03*Math.abs(c),.06+c*.20),pole:sd.clone().multiplyScalar(-.7).addScaledVector(fw,-.8),lat:v(0,.9,0).addScaledVector(fw,.35).normalize()},
    fL:foot(G0(.10,a.y,a.s),y+8,a.p),fR:foot(G0(-.10,e.y,e.s),y-8,e.p),kL:fw.clone().addScaledVector(sd,.12),kR:fw.clone().addScaledVector(sd,-.12)};}
/* 雄叫び: 一塁側ベンチへ向き直り、拳を振り下ろしながら吠える */
function roarSpec(s,u,now){const y=WK.yaw,b=v(BX,0,-.15).addScaledVector(v(Math.sin(y*D),0,Math.cos(y*D)),s),Y=lerp(y,58,sm(u/.38)),{fw,sd,o}=frm(b,Y),pump=t=>sm((u-t)/.20)*(1-sm((u-t-.20)/.12)),hit=t=>sm((u-t-.20)/.10)*(1-sm((u-t-.36)/.22));
  const up=Math.max(pump(.30),pump(.82)),dw=Math.max(hit(.30),hit(.82)),end=sm((u-1.3)/.25),sh=(dw+end)*Math.sin(now*.085)*.010;
  const H=(m,g,p)=>({g,pole:sd.clone().multiplyScalar(m*p).add(v(0,-.55,0)).addScaledVector(fw,-.35),lat:v(0,1,0).addScaledVector(fw,.25).normalize()});
  return {P:o(0,.86+.05*up-.05*dw,.02+.05*dw),Rp:ypr(Y,4),Rc:ypr(Y,lerp(-7+26*dw,-13,end),0),Rh:lookQ(fw.clone().add(v(0,lerp(.10-.25*dw,.32,end),0)),Y,70),
    hR:H(-1,o(-lerp(.30,.40,end),lerp(1.22+.52*up-.20*dw,1.22,end)+sh,lerp(.30+.02*up+.14*dw,.20,end)),.9),hL:H(1,o(lerp(.32,.40,end),lerp(1.10-.06*dw,1.22,end)-sh,lerp(.20,.20,end)),.9),
    fL:foot(o(.27,0,.10),Y+16),fR:foot(o(-.27,0,-.10),Y-16),kL:fw.clone().addScaledVector(sd,.35),kR:fw.clone().addScaledVector(sd,-.35)};}
/* マウンドに詰め寄る: バットを肩に担ぎ、ガニ股で肩を揺らしながら投手をにらんで歩く */
const MD={v:1.55,L:.60,yaw:Math.atan2(-BX*.7,-18.3)/D};
const madS=u=>{u=Math.max(0,u-.12);return MD.v*(u-.3*(1-Math.exp(-u/.3)));};
/* 途中でカットが変わり、マウンドの手前まで来たところから続ける(歩幅の倍数だけ進めて足の運びはつなげる) */
function madSpec(s0,u){const y=MD.yaw,s=madS(u)+(u>=api.MAD_CUT?MD.L*18:0),O=v(BX,0,-.15),dir=v(Math.sin(y*D),0,Math.cos(y*D)),{fw,sd,o}=frm(O.clone().addScaledVector(dir,s),y),G0=frm(O,y).o,L=MD.L;
  const ft=off=>{const c=s/(2*L)+off,n=Math.floor(c),f=c-n,a=2*L*(n+.3-off),w=f<.6?0:sm((f-.6)/.4),q=f<.6?0:Math.sin((f-.6)/.4*Math.PI);return {s:a+2*L*w,y:q*.13,x:q*.07,p:f<.44?0:f<.6?(f-.44)/.16*24:lerp(24,-20,w)};};
  const a=ft(0),b=ft(.5),ph=s/L*Math.PI,c=Math.cos(ph),q=Math.sin(ph),k=sm(u/.42);
  const d1=v(-.25,.95,.1).normalize(),d2=v(0,.50,0).addScaledVector(fw,-.84).addScaledVector(sd,.20).normalize(),d=(k<.5?s0.bat.d.clone().lerp(d1,sm(k*2)):d1.clone().lerp(d2,sm(k*2-1))).normalize();
  const hr=o(-.255-.045*q,1.30+.012*c,.20),T={P:o(-.065*q,.90-.02*Math.cos(ph*2),-.03),Rp:ypr(y+c*9,-3,q*5),Rc:ypr(y-c*15,-9,-q*8),Rh:lookQ(fw.clone().add(v(0,.10,0)),y,70),
    hR:{g:hr,lat:d,pole:sd.clone().multiplyScalar(-.55).add(v(0,-1,0)).addScaledVector(fw,.25)},hL:{g:o(.43-.05*q,.93+.04*Math.abs(c),.05-c*.24),pole:sd.clone().addScaledVector(fw,-.45),lat:v(0,.9,0).addScaledVector(fw,.35).normalize()},
    fL:foot(G0(.19+a.x,a.y,a.s),y+34,a.p),fR:foot(G0(-.19-b.x,b.y,b.s),y-34,b.p),kL:fw.clone().addScaledVector(sd,.95),kR:fw.clone().addScaledVector(sd,-.95)};
  if(s0.rel>.9){const dl=v(0,.50,0).addScaledVector(fw,-.84).addScaledVector(sd,-.20).normalize(),e=(k<.5?s0.bat.d.clone().lerp(d1,sm(k*2)):d1.clone().lerp(dl,sm(k*2-1))).normalize();
    T.hL={g:o(.255-.045*q,1.30-.012*c,.20),lat:e,pole:sd.clone().multiplyScalar(.55).add(v(0,-1,0)).addScaledVector(fw,.25)};T.hR={g:o(-.43-.05*q,.93+.04*Math.abs(c),.05+c*.24),pole:sd.clone().multiplyScalar(-1).addScaledVector(fw,-.45),lat:v(0,.9,0).addScaledVector(fw,.35).normalize()};
    const n=blend(s0,T,k);n.av=1;n.p=s0.p;n.rel=1;n.hL.lat=e.clone();n.bat={H:n.hL.g.clone(),d:e};return n;}
  const n=blend(s0,T,k);n.av=1;n.p=s0.p;n.hR.lat=d.clone();n.bat={H:n.hR.g.clone().addScaledVector(d,-.092),d};return n;}
/* 詰め寄られた投手: run=両手を振り回して逃げ出す / fight=グラブを叩きつけて構える。右投げで作り、左投げは鏡写し */
const mndY=(x,z)=>.25*sm((2.6-Math.hypot(x,z+18.44))/1.7);
function runFrom(w,m){const q=Math.max(0,w-.42),s=6.4*(q-.22*(1-Math.exp(-q/.22)));return {x:m*s*.20,z:-18.3-s*.98,s};}
function reactSpec(s0,w,k,type,m){const wt=v(0,1,0);
  if(type==='run'){const p=runFrom(w,m),Y=lerp(0,180-m*11.5,sm((w-.30)/.30)),{fw,sd}=frm(v(),Y),b=v(p.x,mndY(p.x,p.z),p.z),o=(x,y,z)=>b.clone().addScaledVector(sd,x*k).addScaledVector(fw,z*k).add(v(0,y*k,0));
    const go=sm((w-.40)/.18),ph=p.s*2.35/k,c=Math.sin(ph),leg=a=>{const n=Math.sin(a),h=Math.max(0,Math.cos(a));return [h*.40*go,n*.50*go,n<0?52*Math.max(0,Math.cos(a)+.3)*go:4];},a=leg(ph),z=leg(ph+Math.PI),hop=Math.sin(sm(w/.26)*Math.PI)*.16,fl=w*23;
    const T={P:o(0,.93+hop*.8+.045*Math.abs(Math.cos(ph))*go,-.05*(1-go)),Rp:ypr(Y+c*8*go,lerp(-6,8,go)),Rc:ypr(Y-c*14*go,lerp(-16,12,go),Math.sin(fl)*5*go),Rh:lookQ(fw.clone().add(v(0,.05,0)),Y,60),
      hL:{g:o(lerp(.24,.36,go)+Math.sin(fl)*.13*go,lerp(1.42,1.86,go)+Math.cos(fl*1.1)*.10*go,lerp(.42,.06,go)),pole:sd.clone().add(v(0,-.4,0)),lat:sd.clone().multiplyScalar(-1).add(v(0,.3,0)).normalize()},hR:{g:o(-lerp(.24,.36,go)+Math.sin(fl+1.7)*.13*go,lerp(1.42,1.86,go)-Math.cos(fl*1.1)*.10*go,lerp(.42,.06,go)),pole:sd.clone().negate().add(v(0,-.4,0)),lat:sd.clone().add(v(0,.3,0)).normalize()},
      fL:foot(o(.12,a[0]+hop,a[1]),Y+4,a[2],k),fR:foot(o(-.12,z[0]+hop,z[1]),Y-4,z[2],k),kL:fw.clone().addScaledVector(sd,.15),kR:fw.clone().addScaledVector(sd,-.15)};
    return blend(s0,T,sm(w/.16));}
  const up=sm(w/.24)*(1-sm((w-.30)/.12)),dn=sm((w-.30)/.12)*(1-sm((w-.56)/.26)),bx=sm((w-.56)/.28),by=.25*k,fw=v(0,0,1),b=v(0,by,-18.2),o=(x,y,z)=>b.clone().add(v(x*k,y*k,z*k));
  const t=Math.max(0,w-.84),bo=Math.abs(Math.sin(t*9.5))*.045*bx,sw=Math.sin(t*4.75)*.035*bx,jab=x=>sm((w-x)/.07)*(1-sm((w-x-.09)/.12)),j=Math.max(jab(1.22),jab(1.78)),c2=jab(1.42);
  const T={P:o(sw,.93-.12*dn-.07*bx+bo,.04*bx+.05*dn),Rp:ypr(lerp(10,-28,bx)+c2*30,8*dn),Rc:ypr(lerp(18*up,-34,bx)-20*dn*(1-bx)+c2*48+j*-10,lerp(-14*up+44*dn,10,bx)),Rh:lookQ(v(-.02,lerp(-.35*dn,-.04,bx),1),0,60),
    hL:{g:o(lerp(lerp(.24,.30,dn),.13,bx)+sw,lerp(lerp(1.30,1.98,up)*(1-dn)+.62*dn,1.44,bx)+bo,lerp(lerp(.30,.02,up)*(1-dn)+.50*dn,.42+j*.30,bx)),pole:v(.55,-1,.1),lat:v(-.25,.95,-.1).normalize()},
    hR:{g:o(lerp(-.34,-.13+c2*.10,bx)+sw,lerp(1.02,1.40,bx)+bo,lerp(.10,.25+c2*.46,bx)),pole:v(-.55,-1,.1),lat:v(.25,.95,-.1).normalize()},
    fL:foot(o(.20,bo*.5,.30),12,0,k),fR:foot(o(-.24,bo*.7,-.26),-48,18*bx,k),kL:v(.25,.1,1),kR:v(-.6,.1,1)};
  return blend(s0,T,sm(w/.14));}
/* 叩きつけたグラブ: 手を離れて地面で跳ね、転がって止まる */
let gFree=null;const GL_R=.41,GL_H=.50;
function gloveFx(h,w,on,k){const a=h.att.find(a=>a[0].geometry===MITT_F||a[0].geometry===MITT_C);if(!a)return;
  if(!on||w<GL_R){a[0].visible=true;if(gFree)gFree.m.visible=false;if(!on)gFree=gFree&&(scene.remove(gFree.m),null);return;}
  if(!gFree||gFree.h!==h){if(gFree)scene.remove(gFree.m);const m=new T.Mesh(a[0].geometry,a[0].material);m.castShadow=true;m.frustumCulled=false;scene.add(m);const p=v(),q=new Q4(),s=v();a[0].matrix.decompose(p,q,s);gFree={h,m,p,q,s,x:Math.sign(p.x)||1};}
  a[0].visible=false;const f=gFree,m=f.m,gx=(f.x>0?.42:-.10)*k,fl=()=>v(gx,mndY(gx,-17.45)+.05,-17.45);m.visible=true;m.scale.copy(f.s);const G1=fl();
  if(w<GL_H){const u=(w-GL_R)/(GL_H-GL_R);m.position.lerpVectors(f.p,G1,u);m.quaternion.copy(f.q);}
  else{if(!f.hit){f.hit=1;puff(G1.x,G1.y,G1.z,22,1.3,.17,.9);}const e=w-GL_H,b1=Math.min(1,e/.46),b2=clamp((e-.46)/.22,0,1),r=1-Math.exp(-e*3.2);m.position.set(G1.x+.55*r,0,G1.z+.75*r);m.position.y=mndY(m.position.x,m.position.z)+.05+Math.sin(b1*Math.PI)*.42+Math.sin(b2*Math.PI)*.08;
    m.quaternion.setFromAxisAngle(v(.8,.3,.5).normalize(),r*9.4).multiply(f.q);}
  blob(m.position.x,m.position.z,.13,null,1,mndY(m.position.x,m.position.z)+.015);}
/* 手を離れたあとのバット: 重心の放物線と回転。落ちたら小さく跳ねて止まる */
function flipBat(now,fl,H,d){const u=(now-fl.t0)/1000-FLIP_R;if(!fl.c){fl.c=H.clone().addScaledVector(d,.5);fl.a=Math.atan2(d.x,d.y);fl.z=clamp(d.z,-.3,.3);fl.T=(FLIP_V.y+Math.sqrt(FLIP_V.y**2+19.6*(fl.c.y-.04)))/9.8;}
  const T=fl.T,t=Math.max(0,Math.min(u,T)),e=Math.max(0,u-T),c=fl.c.clone().addScaledVector(FLIP_V,t);c.y-=4.9*t*t;
  const a=fl.a+(Math.PI*4.5-fl.a)*t/T,q=Math.sqrt(1-fl.z*fl.z),dir=v(Math.sin(a)*q,Math.cos(a)*q,fl.z);
  if(e>0){if(!fl.hit){fl.hit=1;puff(LHB?-c.x:c.x,.03,c.z,12,.6,.1,.45);api.batDrop&&api.batDrop();}const b=Math.min(1,e/.26),r=1-Math.exp(-e*4);c.y=.04+Math.sin(Math.PI*b)*.07;c.x+=.16*r;c.z-=.14*r;dir.applyAxisAngle(v(0,1,0),-.5*r);dir.y+=Math.sin(Math.PI*b)*.22;dir.normalize();}
  return {H:c.addScaledVector(dir,-.5),d:dir};}
/* ---- fielders, catcher, umpire ---- */
function fielderSpec(f,now,run,ballP,set){const b=v(f.cx,0,-f.cz),yaw=Math.atan2(run?f.dx:-f.cx,run?-f.dz:-(-f.cz))/D;const fw=v(Math.sin(yaw*D),0,Math.cos(yaw*D)),sd=v(fw.z,0,-fw.x);const o=(s,y,w)=>b.clone().addScaledVector(sd,s).addScaledVector(fw,w).add(v(0,y,0));const t=now/1000+f.d;
  let s;if(run){const w=t*17,c=Math.sin(w),l=ph=>{const q=Math.sin(ph),r=Math.cos(ph);return [Math.max(0,r)*.42,q*.52,q<0?55*Math.max(0,r+.3):5];},a=l(w),e=l(w+Math.PI);
    s={P:o(0,.93+.04*Math.abs(Math.cos(w)),0),Rp:ypr(yaw+c*7,8),Rc:ypr(yaw-c*13,20),hL:{g:o(.2-.06*c,1.08+.12*Math.abs(c),.12-c*.30),pole:sd.clone().multiplyScalar(.4).addScaledVector(fw,-1),lat:v(0,1,0)},hR:{g:o(-.2-.06*c,1.08+.12*Math.abs(c),.12+c*.30),pole:sd.clone().multiplyScalar(-.4).addScaledVector(fw,-1),lat:v(0,1,0)},fL:foot(o(.09,a[0],a[1]),yaw,a[2]),fR:foot(o(-.09,e[0],e[1]),yaw,e[2]),kL:fw.clone(),kR:fw.clone()};}
  else{const e=set,br=Math.sin(t*1.7)*.008;s={P:o(Math.sin(t*.9)*.03,lerp(.94,.80,e)+br,-.06*e),Rp:ypr(yaw,10+18*e),Rc:ypr(yaw,14+30*e),hL:{g:o(.17,lerp(.98,.62,e),.34),pole:sd.clone().add(v(0,-.2,0)),lat:v(0,1,0).addScaledVector(sd,-.7),fd:fw.clone().add(v(0,-.7+.3*e,0))},hR:{g:o(-.17,lerp(.96,.62,e),.33),pole:sd.clone().negate(),lat:v(0,1,0).addScaledVector(sd,.5)},fL:foot(o(.27,0,.05),yaw+14),fR:foot(o(-.27,0,.05),yaw-14),kL:fw.clone().addScaledVector(sd,.4),kR:fw.clone().addScaledVector(sd,-.4)};}
  if(ballP){const d=ballP.distanceTo(o(0,1.2,0));const k=sm((3.2-d)/2.4);if(k>0){const tg=ballP.clone();const c=o(0,1.35,0);tg.sub(c).clampLength(.25,.8).add(c);s.hL.g.lerp(tg,k);s.hL.fd=v(0,1,0).lerp(fw,.2);if(tg.y<.8){s.hL.fd=v(0,-1,0).addScaledVector(fw,.5);s.P.y=lerp(s.P.y,.55,k*.8);s.Rc=s.Rc.slerp(ypr(yaw,62),k);}s.hL.lat=sd.clone().multiplyScalar(tg.y<.8?1:-1);}}
  s.Rh=lookQ((ballP||v(0,1.2,0)).clone().sub(o(0,1.6,0)),yaw,75);return s;}
function catcherSpec(tg,now){const b=v(0,0,1.02),yaw=180,fw=v(0,0,-1),m=v(tg.x,tg.y,.62);const o=(x,y,z)=>v(x,y,1.02+z);
  return {P:o(tg.x*.35,.42,.08),Rp:ypr(yaw,26),Rc:ypr(yaw,30),hL:{g:m,pole:v(-.8,-.8,.2),lat:v(.9,.3,0),fd:v(-.3,.9,-.1)},hR:{g:o(.26,.42,.16),pole:v(1,-.1,.4),lat:v(0,1,0)},fL:foot(o(-.32,0,-.1),yaw+34,14),fR:foot(o(.32,0,-.1),yaw-34,14),kL:v(-.75,.25,-1),kR:v(.75,.25,-1),Rh:lookQ(v(0,.06,-1),yaw,60)};}
function umpSpec(now){const o=(x,y,z)=>v(x+.05,y,1.95+z);return {P:o(0,.74,.05),Rp:ypr(180,22),Rc:ypr(180,38),hL:{g:o(-.24,.74,-.28),pole:v(-1,-.2,.3),lat:v(0,1,0)},hR:{g:o(.24,.74,-.28),pole:v(1,-.2,.3),lat:v(0,1,0)},fL:foot(o(-.3,0,-.18),160),fR:foot(o(.3,0,.0),200),kL:v(-.3,0,-1),kR:v(.3,0,-1),Rh:lookQ(v(0,-.05,-1),180,60)};}
/* soft contact shadows for players outside the shadow map */
const blobT=ctex(cnv(64,64,g=>{const q=g.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(0,0,0,.95)');q.addColorStop(.45,'rgba(0,0,0,.5)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,64,64);}));
const blobs=new T.InstancedMesh(new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),new T.MeshBasicMaterial({map:blobT,transparent:true,depthWrite:false,opacity:.5,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}),80);blobs.frustumCulled=false;blobs.renderOrder=1;scene.add(blobs);let nb=0;const _o=new T.Object3D();
function blob(x,z,r,dirs,h=1.7,y=.012){const put=(px,pz,a,l,w)=>{if(nb>=80)return;_o.position.set(px,y,pz);_o.rotation.set(0,a,0);_o.scale.set(w,1,l);_o.updateMatrix();blobs.setMatrixAt(nb++,_o.matrix);};put(x,z,0,r*2.1,r*2.1);
  if(dirs)for(const d of dirs){const l=Math.min(3.4,h*Math.hypot(d.x,d.z)/d.y),a=Math.atan2(-d.x,-d.z);put(x-d.x/Math.hypot(d.x,d.z)*l*.5,z-d.z/Math.hypot(d.x,d.z)*l*.5,a,l*1.15,.62);}}
/* dust */
const DN=160,du=[],dg=new T.BufferGeometry();dg.setAttribute('position',new T.BufferAttribute(new Float32Array(DN*3),3));dg.setAttribute('q',new T.BufferAttribute(new Float32Array(DN*2),2));
const dustM=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{map:{value:haloTex},c:{value:col('#a07a55')},s:{value:400}},vertexShader:'attribute vec2 q;uniform float s;varying float a;void main(){a=q.y;vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;gl_PointSize=min(180.,q.x*s/-m.z);}',fragmentShader:'uniform sampler2D map;uniform vec3 c;varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;float k=smoothstep(1.,0.,d);gl_FragColor=vec4(c,k*k*a);}'});
const dust=new T.Points(dg,dustM);dust.frustumCulled=false;scene.add(dust);let lastT=0;
function puff(x,y,z,n,sp,size,vy=.6){for(let i=0;i<n;i++){const a=rng()*7;du.push({x,y,z,vx:Math.cos(a)*sp*rng(),vy:vy*(.3+rng()),vz:Math.sin(a)*sp*rng(),r:size*(.5+rng()),l:0,L:.5+rng()*.9});}while(du.length>DN)du.shift();}
/* ================= post ================= */
const fsq=new T.Mesh(new T.PlaneGeometry(2,2),null),fsS=new T.Scene(),fsC=new T.OrthographicCamera(-1,1,1,-1,0,1);fsq.frustumCulled=false;fsS.add(fsq);
const VS='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';const sm2=(f,un)=>new T.ShaderMaterial({vertexShader:VS,fragmentShader:f,uniforms:un,depthTest:false,depthWrite:false});
const RT=(w,h,o={})=>new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false,...o});
let rtS,mips=[];const mDown=sm2('varying vec2 u;uniform sampler2D t;uniform vec2 px;uniform float th;void main(){vec3 c=vec3(0.);for(int x=0;x<2;x++)for(int y=0;y<2;y++){vec3 s=min(texture2D(t,u+px*(vec2(x,y)*2.-1.)).rgb,vec3(24.));c+=s;}c*=.25;if(th>0.){float l=max(c.r,max(c.g,c.b));c*=smoothstep(th,th*2.2,l);}gl_FragColor=vec4(c,1.);}',{t:{value:null},px:{value:new T.Vector2()},th:{value:0}});
const mUp=sm2('varying vec2 u;uniform sampler2D t,b;uniform vec2 px;void main(){vec3 c=texture2D(t,u).rgb*4.;c+=(texture2D(t,u+px*vec2(1,0)).rgb+texture2D(t,u-px*vec2(1,0)).rgb+texture2D(t,u+px*vec2(0,1)).rgb+texture2D(t,u-px*vec2(0,1)).rgb)*2.;c+=texture2D(t,u+px).rgb+texture2D(t,u-px).rgb+texture2D(t,u+px*vec2(1,-1)).rgb+texture2D(t,u+px*vec2(-1,1)).rgb;gl_FragColor=vec4(c/16.+texture2D(b,u).rgb,1.);}',{t:{value:null},b:{value:null},px:{value:new T.Vector2()}});
const mOut=sm2(`varying vec2 u;uniform sampler2D t,b;uniform float ex,tm,bl,as,by,sa;uniform vec2 px;vec3 aces(vec3 x){const mat3 A=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777);const mat3 B=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);x=A*x;x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.4329510)+.238081);return clamp(B*x,0.,1.);}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec3 c=texture2D(t,u).rgb;float k=smoothstep(by-.004,by+.016,u.y);if(k>0.){vec3 s=c;float w=1.;for(int i=1;i<22;i++){float f=float(i),r=sqrt(f/22.)*k;vec2 o=vec2(cos(f*2.39996),sin(f*2.39996))*r;vec3 q=min(texture2D(t,u+o*px).rgb,vec3(6.));s+=q;w+=1.;}c=s/w;}
c+=texture2D(b,u).rgb*bl;vec2 d=(u-.5)*vec2(as,1.);c*=1.-.34*smoothstep(.25,.95,dot(d,d)*1.9);c=aces(c*ex*1.55);c=mix(vec3(dot(c,vec3(.2126,.7152,.0722))),c,sa);c=mix(c*12.92,1.055*pow(max(c,1e-5),vec3(1./2.4))-.055,step(.0031308,c));c+=(h(gl_FragCoord.xy*.731+tm)-.5)*.028;gl_FragColor=vec4(c,1.);}`,{t:{value:null},b:{value:null},ex:{value:1},tm:{value:0},bl:{value:.09},as:{value:1},sa:{value:1.06},by:{value:9},px:{value:new T.Vector2()}});
let rtNew=0,pw=0,ph=0;function size(W,H,pr){const w=Math.round(W*pr),h=Math.round(H*pr);if(w===pw&&h===ph)return;pw=w;ph=h;R.setPixelRatio(1);R.setSize(w,h,false);if(rtS){rtS.depthBuffer=true;rtS.dispose();}mips.forEach(m=>m.dispose());rtS=RT(w,h,{depthBuffer:true,samples:TIER>1?2:4});rtNew=1;mips=[];let a=w>>1,b=h>>1;for(let i=0;i<5;i++){mips.push([RT(a,b),RT(a,b)]);a=Math.max(2,a>>1);b=Math.max(2,b>>1);}mips.dispose=0;
  mips.forEach(m=>{m.dispose=()=>{m[0].dispose();m[1].dispose();}});}
const pass=(m,rt)=>{fsq.material=m;R.setRenderTarget(rt);R.render(fsS,fsC);};
/* adaptive resolution */
const QM=Math.min(TIER>1?1.5:TIER?1.75:2,window.devicePixelRatio||1);/* 前回この端末で落ち着いた細かさから始める(一段上から) */let Qp=api.qp?Math.min(QM,Math.max(1,api.qp+.25)):QM,qS=0,ft=16,ftN=0,lastF=0,Q0=0,qLk=0;
/* ================= frame ================= */
/* まだ対戦していない投手は真っ黒な影で見せる */
const inkM=new T.MeshBasicMaterial({color:'#000'});function dark(h,on){if(!!h.ink===on)return;h.ink=on;h.g.traverse(o=>{if(!o.isMesh)return;if(on){o._mat=o.material;o.material=inkM;}else o.material=o._mat;});}
let psM=null,psT=null,psN=-1;let prevSwing=null,relax=null,lastSpec=null,batHist=[],yawPrev=0,seenB=null,strikeDone=false;const camS=v();
function frameR(now){const G=api.G,cam=api.cam(),{W,H:HH,F}=api.view();const bc=G.mode==='bc'||G.mode==='sko',pitchMode=api.isPitch();const dt=clamp((now-lastT)/1000,0,.05);lastT=now;
  if(lastF&&!api.noAdapt){const f=now-lastF;if(f<400){ft=ft*.95+f*.05;if(++ftN>90){ftN=0;/* 30fpsのまま1倍まで下げても速くならないなら、画面側が30fpsに抑えている(低電力モードなど)。30fpsが出ていた中でいちばん細かい画に戻して固定する */const c30=ft>28&&ft<36;if(c30&&!Q0)Q0=Qp;if(qLk&&ft<42);else if(c30&&Qp<=1){Qp=Q0;qLk=1;}else if(ft>24&&Qp>1)Qp=Math.max(1,Qp-.25);else if(ft>=36&&Qp>.7)Qp-=.15;if(api.saveQp&&qS!==Qp){qS=Qp;api.saveQp(Qp);}}}}lastF=now;
  size(W,HH,Qp);const th=bc?api.cageTheme:api.theme();theme(th,bc);
  // camera: breathing sway of a real head
  const T0=now/1000,sw=pitchMode?.25:1;camera.position.set(cam.x+Math.sin(T0*.83)*.0035*sw,cam.y+Math.sin(T0*1.31)*.005*sw,-cam.z);
  camera.rotation.set(cam.pitch*-1+Math.sin(T0*.71)*.0006,-cam.yaw,0,'YXZ');camera.fov=2*Math.atan(HH/2/F)/D;camera.aspect=W/HH;camera.updateProjectionMatrix();camera.updateMatrixWorld();dustM.uniforms.s.value=F*Qp;
  sky.position.copy(camera.position);skyU.t.value=T0;crowdU.t.value=T0;const hot=G.st==='batted'||G.st==='result'?(G.res&&G.res.cls==='hr'?1:G.res&&G.res.cls==='hit'?.75:.18):.12;crowdU.ex.value+=(hot-crowdU.ex.value)*Math.min(1,dt*3);
  for(const k in H)H[k].used=false;nb=0;const dirs=LT.night?[key.userData.d,...fills.filter(l=>l.visible).map(l=>l.position.clone().normalize())]:[key.userData.d];
  const bp=o=>o?v(o[0],o[1],-o[2]):null;const pt=api.pt(now),bpos=bp(api.ball(now)),vis=G.st!=='title';
  if(!GIRL&&api.girl){const b=api.girl();if(b)mkGirl(b);}
  /* pitcher */
  let relGrip=null;if(G.mode!=='bc'){const k=pitchMode?1:api.pscale(),pd=api.pitcher(),form=pitchMode?'':pd.form,lefty=!pitchMode&&!!pd.lefty,pst=pitchMode?ST.pitP:pstyle(pd),h=hum(pitchMode?'pitP':'p_'+pd.id+(pst.girl&&GIRL?'_g':''),pst);const flat=G.mode==='sko';let s=pitcherSpec(Math.max(0,pt),k,flat,null,form);const md=!pitchMode&&G.st==='result'&&G.mad,mw=md?(now-md.t0)/1000-api.MAD_CUT:-1,rx=mw>=0?md.r:null;if(rx)s=reactSpec(s,mw,k,rx,lefty?-1:1);if(lefty)s=mirror(s);if(pt<=0){const br=Math.sin(T0*1.6)*.006;s.hL.g.y+=br;s.hR.g.y+=br;}
    dark(h,!!(api.silh&&api.silh()));const r=h.pose(s,k,pitchMode?api.mu():pd.mu||0);relGrip=(lefty?s.hL:s.hR).g;gloveFx(h,mw,rx==='fight',k);if(LT.night)blob(r.P.x,r.P.z,.3,dirs.slice(1),1.5*k,flat?.012:.02);
    if(pt>1.28&&pt<1.36&&!strikeDone){strikeDone=true;puff(0,.14,-16.95,9,.6,.12,.35);}if(pt<1)strikeDone=false;}
  /* batter */
  bat.visible=ghost.visible=trail.visible=false;
  if(G.mode!=='sko'&&(vis||!pitchMode)){const b=api.batter(now),lh=LHB=!pitchMode&&!!b.lh,X=lh?mirV:a=>a,bl=pitchMode?null:api.batLook(),kk=pitchMode?'batP':'bat_'+(bl?bl.key:'')+(lh?'_L':''),h=hum(kk,pitchMode?ST.batP:{...ST.bat,...(bl||{}),...(lh?{lh:1}:{})});if(lh)b.aim={...b.aim,x:-b.aim.x};const eye=v(BX+.1,1.55,-.05),look=(bpos&&G.st!=='title'?X(bpos).clone():v(0,1.7,-17)).sub(eye);
    if(b.sw&&b.sw.done&&b.p>1.05&&G.st!=='batted')look.set(.6,-.55,-.9);
    const bf=api.batForm&&api.batForm();if(bf){b.kf=bf.kf;b.ff=bf.ff;}let s=batterSpec(now,{...b,look});if(prevSwing&&!b.sw&&lastSpec&&!walked)relax={s:lastSpec,t:now};prevSwing=b.sw;const mad=G.st==='result'&&G.mad;walked=!!(b.sw&&(mad||G.flip&&G.flip.w0));if(mad)relax=null;
    if(relax&&!b.sw&&relax.s.rel>.9){const u=(now-relax.t)/RETURN_MS;if(u<1)s=backSpec(relax.s,s,Math.max(0,u));else relax=null;}else if(relax&&!b.sw){const u=sm((now-relax.t)/(b.ff>1?1050:650));if(u<1){const B0=relax.s.bat,B1=s.bat;const n=blend(relax.s,s,u);/* the hands travel round the front of the chest, never through it */
      const loc=(q,x)=>x.clone().applyQuaternion(q.clone().invert()),A=relax.s,HA=loc(A.Rc,B0.H.clone().sub(A.P)),HB=loc(s.Rc,B1.H.clone().sub(s.P)),H0=HA.lerp(HB,u);H0.z+=Math.sin(u*Math.PI)*.12;H0.y-=Math.sin(u*Math.PI)*.10;H0.applyQuaternion(n.Rc).add(n.P);
      const da=loc(A.Rc,B0.d),db=loc(s.Rc,B1.d),mid=v(-.1,.75,.65).normalize(),d=(u<.5?da.lerp(mid,sm(u*2)):mid.lerp(db,sm(u*2-1))).normalize().applyQuaternion(n.Rc);n.av=1;n.bat={H:H0,d};n.hL.lat=d.clone();n.hR.lat=d.clone();n.hL.g=H0.clone();n.hR.g=H0.clone().addScaledVector(d,.092);if(A.rel){const w=sm(u*1.5);n.hR.g=A.hR.g.clone().lerp(n.hR.g,w);n.hR.fd=w<1?A.hR.fd.clone().lerp(n.hR.g.clone().sub(n.P).setY(0),w):null;n.hR.lat=A.hR.lat.clone().lerp(d,w).normalize();}n.p=-1;s=n;}else relax=null;}else if(b.sw)relax=null;
    const fl=b.sw&&G.st!=='title'&&G.flip;if(fl){s=flipSpec(s,now,fl,look);
      if(fl.w0){const bt=s.bat,p=s.p,uw=(now-fl.w0)/1000,ur=fl.r0?(now-fl.r0)/1000:-1,sw=ur<0?walkS(uw):walkS((fl.r0-fl.w0)/1000)+.22*(1-Math.exp(-ur*5));if(!fl.sf)fl.sf=s;let n=blend(fl.sf,toFirst(walkSpec(sw,X(look))),sm(uw/.45));if(ur>=0)n=blend(n,toFirst(roarSpec(sw,ur,now)),sm(ur/.30));fl.px=X(n.P).x;fl.pz=-n.P.z;n.av=1;n.p=p;n.bat=bt;s=n;}}
    if(mad)s=madSpec(s,(now-mad.t0)/1000);
    const r=h.pose(lh?mirror(s):s,1,b.mu);if(!relax)lastSpec=s;
    // seat the bat in the hands that were actually solved
    const gp=q=>{const S=lh?(q==='L'?'R':'L'):q;return X(r['a'+S].sol.W.clone().add(HD[S].off.clone().applyQuaternion(r['a'+S].qh)));};const g1=gp('L');let H0=s.bat.H.clone().lerp(g1,.5),d=s.bat.d;if(mad&&!s.rel)H0.lerp(gp('R').addScaledVector(d,-.092),sm((now-mad.t0)/160));if(s.rel)H0.lerp(g1,s.rel);if(fl){const k=fl.lead?s.rw===undefined?1:s.rw:sm((now-fl.t0)/120);H0.lerp(gp('R').addScaledVector(d,-.092),k);if(now-fl.t0>=FLIP_R*1000){const f=flipBat(now,fl,H0,d);H0=f.H;d=f.d;}}const qb=new Q4().setFromUnitVectors(v(0,1,0),X(d));bat.matrix.compose(X(H0),qb,one);bat.matrixWorldNeedsUpdate=true;bat.visible=true;
    if(b.sw&&s.p>.35&&s.p<1.9){trail.visible=true;const pa=trG.attributes.position,al=trG.attributes.a;for(let i=0;i<TR;i++){const q=batPath(clamp((now-i/(TR-1)*15-b.sw.t0)/b.sw.dur,0,2.4),b.aim,b.ff);for(let j=0;j<5;j++){const w=.1+j/4*.68,x=q.H.clone().addScaledVector(q.d,w);pa.setXYZ(i*5+j,lh?-x.x:x.x,x.y,x.z);al.setX(i*5+j,(1-i/(TR-1))*.42*(j/4));}}pa.needsUpdate=al.needsUpdate=true;}
    if(b.guide&&!b.sw&&!mad){const g=batPath(1,b.aim);ghost.matrix.compose(X(g.H1),new Q4().setFromUnitVectors(v(0,1,0),X(g.d1)),one);ghost.matrixWorldNeedsUpdate=true;ghost.visible=true;ghost.material.opacity=b.guide*(LT.night?.075:.22);}
    if(LT.night||mad)blob((lh?-1:1)*(fl||mad?s.P.x+.05:BX),fl||mad?s.P.z:.03,.34,dirs.slice(1),1.6);if(b.sw&&s.p>.3&&!b.sw.puff){b.sw.puff=1;if(!bc)puff((lh?-1:1)*(BX+.05),.03,.36,10,.5,.09,.4);}}
  /* defence */
  if(!bc){for(const f of api.FIELD){if(f.k==='P'||f.k==='C')continue;const moved=Math.hypot(f.cx-(f.px??f.cx),f.cz-(f.pz??f.cz));if(moved>.002){f.dx=f.cx-f.px;f.dz=f.cz-f.pz;}f.px=f.cx;f.pz=f.cz;const chase=G.fielder&&G.fielder.f===f&&G.st==='batted',run=chase&&moved>.008;f.run=run;
      const h=hum('f'+f.k,ST.pit,'lo');tint(h,pitchMode?ST.pitP:pstyle(api.pitcher()));h.pose(fielderSpec(f,now,run,bpos&&G.st==='batted'?bpos:null,G.st==='pitch'||(G.st==='windup'&&pt>.9)?1:.35));blob(f.cx,-f.cz,.36,dirs,1.6);}
    if(pitchMode){const tg=api.target();const h=hum('cat',ST.cat);h.pose(catcherSpec(tg,now));blob(0,1.05,.5,LT.night?dirs.slice(1):null,.9);const u=hum('ump',ST.ump);u.pose(umpSpec(now));blob(.05,1.95,.42,LT.night?dirs.slice(1):null,1.4);}}
  for(const k in H)H[k].g.visible=H[k].used;sweep();
  /* cage bits */
  if(bc){cageBC.visible=G.mode==='bc';cageSKO.visible=G.mode==='sko';spdTex(String(api.opt.spd));const on=G.st==='windup';machineLamp.material.color.setRGB(on?9:.12,on?.7:.01,on?.4:.01);
    if(G.mode==='sko'&&G.sko)skoP.forEach((p,i)=>{const c=api.SKO_C(i);if(G.sko.panels[i]){p.visible=true;p.position.set(c[0],c[1],.02);p.rotation.set(0,0,0);}else if(G.sko.fall[i]){const u=(now-G.sko.fall[i])/1000;p.visible=u<.7;p.position.set(c[0],Math.max(.05,c[1]-4.9*u*u),.2+u*1.1);p.rotation.x=u*5;}else p.visible=false;});}
  else{const g=G.pitch&&G.pitch.gunShown;score((g?G.pitch.kmh:'')+'|'+G.b+'|'+G.s+'|'+(g&&api.opt.type?G.pitch.name:''));}
  /* ball */
  let bv=bpos;if(!bv&&relGrip&&['ready','windup','paim','pwind'].includes(G.st))bv=relGrip.clone().add(v(0,pt>1.2?.02:0,0));
  if(bv&&G.mode==='bc'&&!bpos)bv=null;ball.visible=!!bv;if(bv){ball.position.copy(bv);const dist=bv.distanceTo(camera.position),mn=1.25/F*dist; // never thinner than ~1.25px radius
    const sc=Math.max(1,mn/.0366);ball.scale.setScalar(sc);const w=api.spin();const rate=bpos?w.rate*(G.hr?G.hr.r:1):0;bU.ax.value.set(w.ax[0],w.ax[1],-w.ax[2]).normalize();ballQ.premultiply(new Q4().setFromAxisAngle(bU.ax.value,-rate*dt));bU.q0.value.setFromMatrix4(_m.makeRotationFromQuaternion(ballQ.clone().invert()));bU.sw.value=Math.min(6.283,rate*.013);bU.boost.value=LT.night?.16:.02;
    if(bpos)blob(bv.x,bv.z,.05+Math.min(.14,bv.y*.004),null);
    // smear along the path during one shutter
    const pb=bp(api.ball(now-5*(G.hr?G.hr.r:1)));ball.rotation.set(0,0,0);if(pb&&bpos&&dist>1){const mvv=bv.clone().sub(pb),toC=camera.position.clone().sub(bv).normalize(),lat=mvv.clone().addScaledVector(toC,-mvv.dot(toC)),l=lat.length();if(l>.004){ball.quaternion.setFromUnitVectors(v(1,0,0),lat.clone().normalize());ball.scale.x=sc*(1+Math.min(1.6,l/.0366*.35));bU.ax.value.applyQuaternion(ball.quaternion.clone().invert());}}
    if(G.st==='batted'&&G.bat&&G.bat.b.ev){const t=(now-G.bat.t0)/1000;for(const e of G.bat.b.ev)if(!e.pf&&t>=e.t&&t<e.t+.2){e.pf=1;if(!bc&&!e.wall)puff(e.x,.03,-e.z,8,1.1,.16,1);}}}
  {const ex=api.extra(now);xb.forEach((m,i)=>{const p=ex[i];m.visible=!!p;if(p){m.position.set(p[0],p[1],-p[2]);blob(p[0],-p[2],.05,null);}});}
  /* dust */
  {const p=dg.attributes.position,q=dg.attributes.q;let i=0;for(let j=du.length-1;j>=0;j--){const e=du[j];e.l+=dt;if(e.l>e.L){du.splice(j,1);continue;}e.vx*=.96;e.vz*=.96;e.vy=e.vy*.95-.15*dt;e.x+=e.vx*dt;e.y=Math.max(.02,e.y+e.vy*dt);e.z+=e.vz*dt;const u=e.l/e.L;p.setXYZ(i,e.x,e.y,e.z);q.setXY(i,e.r*(1+u*2.5),(1-u)*.22);i++;}dg.setDrawRange(0,i);p.needsUpdate=q.needsUpdate=true;}
  blobs.count=nb;blobs.instanceMatrix.needsUpdate=true;blobs.material.opacity=LT.night?.34:.55;
  /* プロフィールの名前の札: 打者のすぐ後ろに、画面と平行に立てる */
  {const p=api.poster&&api.poster();if(p){if(!psM){psM=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({transparent:true,depthWrite:false,fog:false,toneMapped:false}));psM.frustumCulled=false;psM.renderOrder=50;scene.add(psM);}
    if(psN!==p.n){psN=p.n;psT&&psT.dispose();psT=new T.CanvasTexture(p.cv);psT.colorSpace=T.SRGBColorSpace;psT.generateMipmaps=false;psT.minFilter=T.LinearFilter;psM.material.map=psT;psM.material.needsUpdate=true;}
    const d=p.d||5.35;psM.position.set(0,0,-d).applyQuaternion(camera.quaternion).add(camera.position);psM.quaternion.copy(camera.quaternion);psM.scale.set(d*W/F,d*HH/F,1);psM.material.color.setScalar(p.b);psM.material.opacity=p.o;psM.visible=true;}else if(psM)psM.visible=false;}
  /* render + post */
  R.info.reset();R.setRenderTarget(rtS);R.setClearColor(scene.fog.color,1);R.clear();R.render(scene,camera);if(rtNew){rtNew=0;rtS.depthBuffer=false;}/* 奥行きは後で使わないので、2回目からは写さない */
  mDown.uniforms.t.value=rtS.texture;mDown.uniforms.th.value=1.15;mDown.uniforms.px.value.set(1/pw,1/ph);pass(mDown,mips[0][0]);mDown.uniforms.th.value=0;
  for(let i=1;i<5;i++){mDown.uniforms.t.value=mips[i-1][0].texture;mDown.uniforms.px.value.set(1/mips[i-1][0].width,1/mips[i-1][0].height);pass(mDown,mips[i][0]);}
  let up=mips[4][0];for(let i=3;i>=0;i--){mUp.uniforms.t.value=up.texture;mUp.uniforms.b.value=mips[i][0].texture;mUp.uniforms.px.value.set(1/up.width,1/up.height);pass(mUp,mips[i][1]);up=mips[i][1];}
  mOut.uniforms.t.value=rtS.texture;mOut.uniforms.b.value=up.texture;{const g=api.grade?api.grade():null;mOut.uniforms.ex.value=EX*(g?g[0]:1);mOut.uniforms.sa.value=g?g[1]:1.06;}{let y=9;if(pitchMode&&G.st!=='batted'&&!bc){const q=v(0,1.55,18).project(camera);if(q.z<1)y=q.y*.5+.5;}mOut.uniforms.by.value=y;const s=5.5*Qp;mOut.uniforms.px.value.set(s/pw,s/ph);}mOut.uniforms.tm.value=(now*.013)%10;mOut.uniforms.as.value=Math.min(1.4,W/HH);mOut.uniforms.bl.value=LT.night?.10:.05;pass(mOut,null);}
return {batterSpec,pitcherSpec,FORMS,render:frameR,lost:()=>R.getContext().isContextLost(),kill(){const x=R.getContext().getExtension('WEBGL_lose_context');R.dispose();if(x&&!R.getContext().isContextLost())x.loseContext();},puff,info:()=>({...R.info.render,Qp,ft}),dbg:{H,camera,scene,PK,batPath,theme}};
};
