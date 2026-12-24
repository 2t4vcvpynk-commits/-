// photographs of our own town for the places that look out on it.
// node views.js <index.html> <outdir> out <store,...>   -> <store>_<mode>.png (two 90 deg sheets) and <store>_<mode>_g.png (the ground at the door, from above)
// node views.js <index.html> <outdir> line <stA|stU|stE> -> line_<st><A|B>_<mode>.png (what one sees from the tracks, in depth slices)
const { chromium } = require('playwright');const fs=require('fs');const three=__dirname+'/tools/node_modules/three/build/three.min.js';const [,,SRC,OD,KIND,LIST,MODES]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:780,height:360}});p.on('pageerror',e=>console.log('PE',e.message.slice(0,400)));
 await p.addInitScript(()=>{window.__TEST__=1;window.__NOPREBUILD=1;});await p.route('https://**',r=>r.abort());await p.route('**/onope/index.html',r=>r.fulfill({path:SRC,contentType:'text/html'}));await p.route('**/three.min.js',r=>r.fulfill({path:three,contentType:'text/javascript'}));
 await p.goto('http://127.0.0.1:3411/onope/index.html');await p.waitForTimeout(800);await p.evaluate(()=>setTimeout(()=>document.querySelector('#go').click(),0));await p.waitForFunction(()=>window.__G&&window.__G.PROPS.ok&&window.__G.W.home&&window.__G.VK.state!=='load',null,{timeout:60000});
 await p.evaluate(()=>{const G=window.__G,R=G.renderer;window.rr=R.render.bind(R);R.render=()=>{};G.exitHome();G.CAR.parked=true;if(!G.OUT.built)G.buildOut();});await p.waitForTimeout(9000);
 const T=[['day',-1.6],['dusk',-.35],['night',.4]].filter(m=>!MODES||MODES.split(",").includes(m[0]));
 await p.evaluate(()=>{window.prep=(S,c,z)=>{const G=__G;S.traverse(q=>{if((S.userData.detail||[]).includes(q))q.visible=true;});(G.OUT.walkers||[]).forEach(w=>w.g.visible=false);(G.OUT.peds||[]).forEach(w=>w.g.visible=false);G.VEH.forEach(q=>{q.carM.car.visible=false;q.bikeM.g.visible=false;});(G.OUT.trains||[]).forEach(t=>t.forEach(q=>q.visible=false));const k=new THREE.PerspectiveCamera();k.position.set(c.position.x,1.6,z);k.updateMatrixWorld();G.tlFrame&&G.tlFrame(S,k);G.OUT.sky.position.copy(c.position);};});
 for(const n of LIST.split(','))for(const [md,t] of T){
  const res=await p.evaluate(([n,t,KIND])=>{const G=__G,R=G.renderer,S=G.OUT.scene,out=[];G.W.t=t*G.W.dur;G.setSky();R.setPixelRatio(1);const shot=(c,W,H,ss,z)=>{R.setSize(W*ss,H*ss,false);prep(S,c,z==null?c.position.z:z);window.rr(S,c);const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(R.domElement,0,0,W,H);return cv;};
   if(KIND==='out'){const O=G.STORES[n].out,W=768,H=700,c=new THREE.PerspectiveCamera(60,1,.3,300),cv=document.createElement('canvas');cv.width=W*2;cv.height=H;for(let i=0;i<2;i++){c.position.set(O[0],1.55,O[1]);c.rotation.set(0,O[2]+(i?-1:1)*Math.PI/4,0,'YXZ');c.updateMatrixWorld();c.projectionMatrix.makePerspective(-.3,.3,.3*1.2,-.3*(H/W*2-1.2),.3,300);c.projectionMatrixInverse.copy(c.projectionMatrix).invert();cv.getContext('2d').drawImage(shot(c,W,H,2),i*W,0);}
     out.push(['',cv.toDataURL('image/png')]);const g=new THREE.OrthographicCamera(-8,8,5,-5,.05,6),f=[-Math.sin(O[2]),-Math.cos(O[2])];g.position.set(O[0]+f[0]*3.5,2.3,O[1]+f[1]*3.5);g.rotation.set(-Math.PI/2,O[2],0,'YXZ');g.updateMatrixWorld();out.push(['_g',shot(g,1024,640,2).toDataURL('image/png')]);}
   else{const zc={stA:0,stU:-420,stE:-760}[n],L=200,sk=G.OUT.sky,bg=S.background,XC=1.9;S.background=null;R.setClearColor(0,0);const FOG=S.fog.near;
     for(const sd of n==='stA'?[-1,1]:[-1]){const two=[0,0xffffff].map(bgc=>{R.setClearColor(bgc,1);const cv=document.createElement('canvas');cv.width=4096;cv.height=896;const x2=cv.getContext('2d');
      const strip=(d0,d1,len,h,px,X,Y,down)=>{const ppm=px/len,H=Math.round(h*ppm),N=Math.ceil(px/1024),w=px/N;for(let i=0;i<N;i++){const c=new THREE.OrthographicCamera(-len/N/2,len/N/2,down?h/2:h,down?-h/2:0,0,down?12:d1-d0);
         // left end of the picture is +z looking west, -z looking east
         const zz=zc+(sd<0?1:-1)*(len/2-(i+.5)*len/N);if(down){c.position.set(XC+sd*(d0+h/2),6.8,zz);c.rotation.set(-Math.PI/2,sd<0?Math.PI/2:-Math.PI/2,0,'YXZ');}else{c.position.set(XC+sd*d0,0,zz);c.rotation.set(0,sd<0?Math.PI/2:-Math.PI/2,0,'YXZ');S.fog.near=Math.max(0,FOG-d0*.6);}
         c.updateMatrixWorld();sk.visible=false;const q=shot(c,w,H,w*2>1600?1.5:2,Math.max(zc-90,Math.min(zc+90,zz)));x2.drawImage(q,X+i*w,Y);}};
      strip(sd<0?11.2:11.4,24,L,25,4096*1,0,0,false);
      strip(24,58,L,25,2048,0,512,false);strip(58,170,340,42.5,2048,2048,512,false);strip(sd<0?9.4:9.8,24,L,L/32,4096,0,768,true);return x2.getImageData(0,0,4096,896);});
      const A=two[0].data,B=two[1].data;for(let i=0;i<A.length;i+=4){const a=255-Math.max(0,Math.min(B[i]-A[i],B[i+1]-A[i+1],B[i+2]-A[i+2]));A[i+3]=a;if(a>2&&a<255)for(let k=0;k<3;k++)A[i+k]=Math.min(255,A[i+k]*255/a);}const cv=document.createElement('canvas');cv.width=4096;cv.height=896;cv.getContext('2d').putImageData(two[0],0,0);
      out.push([sd<0?'W':'E',cv.toDataURL('image/png')]);}
     S.fog.near=FOG;sk.visible=true;S.background=bg;R.setClearColor(0,1);}
   return out;},[n,t,KIND]);
  for(const [s,d] of res)fs.writeFileSync(OD+'/'+(KIND==='out'?n+'_'+md+s:'line_'+n+s+'_'+md)+'.png',Buffer.from(d.split(',')[1],'base64'));console.log(n,md);}
 await b.close();})().catch(e=>{console.log('FAIL',e.message.slice(0,500));process.exit(1);});
