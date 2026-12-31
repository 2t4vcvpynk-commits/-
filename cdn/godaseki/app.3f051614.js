const NEWS=/\.workers\.dev$/.test(location.hostname),API='https://godaseki.onrender.com/godaseki/api/',WSU='wss://godaseki.2rzr7tbc4z.workers.dev/api/ws';const BD=['https://godaseki.2rzr7tbc4z.workers.dev/godaseki/body.146f833c.json','https://cdn.jsdelivr.net/gh/2t4vcvpynk-commits/-@6bc26e04bd4f/cdn/godaseki/body.146f833c.json',...(NEWS?[]:['body.json?v=146f833c'])],GD=['https://godaseki.2rzr7tbc4z.workers.dev/godaseki/bodyg.754b956b.json','https://cdn.jsdelivr.net/gh/2t4vcvpynk-commits/-@945e1265d1cf/cdn/godaseki/bodyg.754b956b.json',...(NEWS?[]:['bodyg.json?v=754b956b'])];
/* 全体を関数で包み、ブラウザの開発画面から中の変数や関数に触れないようにする */
(()=>{
const DEV=/^(localhost|127\.0\.0\.1)$/.test(location.hostname);// 手元で試すときだけ、確認用の入口を開ける
{
let cvOn=true;const cv=document.getElementById('c'),ctx=cv.getContext('2d');
const $=id=>document.getElementById(id);
let W=0,H=0,F=400,DPR=1;
function resize(){DPR=Math.min(2,window.devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*DPR;cv.height=H*DPR;cvOn=true;
  F0=Math.min((H/2)/Math.tan(28*Math.PI/180),(W/2)/Math.tan(26*Math.PI/180));F=F0*(typeof camZoom==='number'?camZoom:1);}
let F0=400,camZoom=1;
addEventListener('resize',resize);resize();

/* ---------- settings / stats ---------- */
const store={get(k,d){try{const v=localStorage.getItem('meToBat_'+k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem('meToBat_'+k,JSON.stringify(v))}catch(e){}}};
/* 投手名簿を入れ替えたときは選択を初期化 */
const opt=Object.assign({role:'B',blv:6,vol:80,lagAuto:0,yAuto:0,lv:6,type:true,ana:true,lag:30,mode:'game',spd:120,hit:1},store.get('opt',{}));opt.type=true;
const blankStats=()=>({pa:0,ab:0,h:0,d2:0,d3:0,hr:0,k:0,bb:0,log:[]});
let stats=Object.assign(blankStats(),store.get('stats',{}));

/* ---------- camera ---------- */
const CAM0={x:-0.3,y:1.6,z:-2.0,yaw:0.03,pitch:0.17};
const CAM0L={...CAM0,x:-CAM0.x,yaw:-CAM0.yaw};
const cam={...CAM0};
/* 左打ちか。キャリアは人生ごと、それ以外は設定で決まる */
const lhb=()=>!isPitch()&&(G.mode==='career'?car.bat==='L':opt.bat==='L');
function toCam(x,y,z){const dx=x-cam.x,dy=y-cam.y,dz=z-cam.z;const cy=Math.cos(cam.yaw),sy=Math.sin(cam.yaw);
  const x1=dx*cy-dz*sy,z1=dx*sy+dz*cy;const cp=Math.cos(cam.pitch),sp=Math.sin(cam.pitch);
  return [x1,dy*cp+z1*sp,-dy*sp+z1*cp];}
function proj(x,y,z){const c=toCam(x,y,z);return [W/2+F*c[0]/c[2],H/2-F*c[1]/c[2],c[2]];}
function unproject(sx,sy,zPlane){const u=(sx-W/2)/F,v=-(sy-H/2)/F,cp=Math.cos(cam.pitch),sp=Math.sin(cam.pitch);
  const x1=u,y1=v*cp-sp,z1=v*sp+cp;const c=Math.cos(cam.yaw),s=Math.sin(cam.yaw);
  const dx=x1*c+z1*s,dz=-x1*s+z1*c;const t=(zPlane-cam.z)/dz;return {x:cam.x+dx*t,y:cam.y+y1*t,z:zPlane};}
function poly(pts,fill){ // pts world [x,y,z]; clip near plane
  const cs=pts.map(p=>toCam(p[0],p[1],p[2]));const N=0.06,out=[];
  for(let i=0;i<cs.length;i++){const a=cs[i],b=cs[(i+1)%cs.length];const ia=a[2]>=N,ib=b[2]>=N;
    if(ia)out.push(a);if(ia!==ib){const t=(N-a[2])/(b[2]-a[2]);out.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,N]);}}
  if(out.length<3)return;ctx.beginPath();out.forEach((c,i)=>{const sx=W/2+F*c[0]/c[2],sy=H/2-F*c[1]/c[2];i?ctx.lineTo(sx,sy):ctx.moveTo(sx,sy)});
  ctx.closePath();ctx.fillStyle=fill;ctx.fill();}
const D2R=Math.PI/180;
const polar=(d,a)=>[d*Math.sin(a*D2R),d*Math.cos(a*D2R)];
const fenceD=a=>122-22*Math.pow(Math.min(1,Math.abs(a)/45),1.4);

/* ---------- scene ---------- */
function drawScene(){
  const hz=proj(cam.x+Math.sin(cam.yaw)*3000,0,cam.z+Math.cos(cam.yaw)*3000)[1];
  const g=ctx.createLinearGradient(0,0,0,Math.max(10,hz));g.addColorStop(0,'#02050d');g.addColorStop(1,'#13233f');
  ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
  // stands
  for(let a=-58;a<58;a+=4){const d1=fenceD(Math.max(-45,Math.min(45,a)))+3,d2=fenceD(Math.max(-45,Math.min(45,a+4)))+3;
    const p1=polar(d1,a),p2=polar(d2,a+4),q1=polar(d1+45,a),q2=polar(d2+45,a+4);
    poly([[p1[0],0,p1[1]],[p2[0],0,p2[1]],[q2[0],30,q2[1]],[q1[0],30,q1[1]]],(a/4)%2?'#141a24':'#171e2a');}
  // light towers
  for(const a of [-40,-15,15,40]){const p=polar(fenceD(a)+38,a),s=proj(p[0],42,p[1]);if(s[2]>1){const r=F*6/s[2];
    const gg=ctx.createRadialGradient(s[0],s[1],0,s[0],s[1],r*4);gg.addColorStop(0,'rgba(255,250,230,.95)');gg.addColorStop(.25,'rgba(255,240,200,.25)');gg.addColorStop(1,'rgba(255,240,200,0)');
    ctx.fillStyle=gg;ctx.fillRect(s[0]-r*4,s[1]-r*4,r*8,r*8);}}
  // ground
  poly([[-300,0,-40],[300,0,-40],[300,0,260],[-300,0,260]],'#0d2a17');
  for(let r=0,i=0;r<125;r+=7,i++){const pts=[];for(let a=-45;a<=45;a+=5){const p=polar(Math.min(r,fenceD(a)),a);pts.push([p[0],0,p[1]])}
    for(let a=45;a>=-45;a-=5){const p=polar(Math.min(r+7,fenceD(a)),a);pts.push([p[0],0,p[1]])}poly(pts,i%2?'#1b4a26':'#1f5229');}
  // infield dirt
  {const pts=[[0,0,0]];for(let a=-45;a<=45;a+=5){const p=polar(29,a);pts.push([p[0],0,p[1]+3])}poly(pts,'#7a5638');}
  poly([[0,0,3.2],[12.4,0,14.2],[0,0,25.6],[-12.4,0,14.2]],'#1d4f28');
  circle(0,18.44,2.74,'#80593a');circle(0,0.2,4,'#7a5638');
  for(const b of [[13.72,13.72],[0,27.43],[-13.72,13.72]])poly([[b[0]-.2,0.01,b[1]-.2],[b[0]+.2,0.01,b[1]-.2],[b[0]+.2,0.01,b[1]+.2],[b[0]-.2,0.01,b[1]+.2]],'#eee');
  // foul lines
  for(const s of [-1,1]){const e=polar(100,45*s),n=[0.035*Math.cos(45*D2R),-0.035*s*Math.sin(45*D2R)];
    poly([[n[0],0.005,n[1]],[e[0]+n[0],0.005,e[1]+n[1]],[e[0]-n[0],0.005,e[1]-n[1]],[-n[0],0.005,-n[1]]],'#e8ece6');}
  // boxes & plate
  ctx.globalAlpha=.8;
  for(const x0 of [-1.6,0.38]){line3([x0,0,-1.2],[x0+1.22,0,-1.2]);line3([x0+1.22,0,-1.2],[x0+1.22,0,0.95]);line3([x0+1.22,0,0.95],[x0,0,0.95]);line3([x0,0,0.95],[x0,0,-1.2]);}
  ctx.globalAlpha=1;
  poly([[-0.216,0.01,0],[0.216,0.01,0],[0.216,0.01,-0.216],[0,0.01,-0.432],[-0.216,0.01,-0.216]],'#f2f2ee');
  poly([[-0.15,0.27,18.44],[0.15,0.27,18.44],[0.15,0.27,18.59],[-0.15,0.27,18.59]],'#f2f2ee');
  // fence + backscreen
  for(let a=-45;a<45;a+=3){const p1=polar(fenceD(a),a),p2=polar(fenceD(a+3),a+3);
    const back=Math.abs(a+1.5)<10;poly([[p1[0],0,p1[1]],[p2[0],0,p2[1]],[p2[0],4,p2[1]],[p1[0],4,p1[1]]],back?'#06100a':'#123a2a');
    if(back){const q1=polar(fenceD(a)+2,a),q2=polar(fenceD(a+3)+2,a+3);poly([[q1[0],4,q1[1]],[q2[0],4,q2[1]],[q2[0],14,q2[1]],[q1[0],14,q1[1]]],'#050b07');}
    poly([[p1[0],3.85,p1[1]],[p2[0],3.85,p2[1]],[p2[0],4.05,p2[1]],[p1[0],4.05,p1[1]]],'#d9b23a');}
}
function circle(cx,cz,r,fill){const pts=[];for(let i=0;i<24;i++){const a=i/24*Math.PI*2;pts.push([cx+Math.cos(a)*r,0.004,cz+Math.sin(a)*r])}poly(pts,fill);}
function line3(a,b,w=1.2,col='#e8ece6'){const A=toCam(...a),B=toCam(...b);if(A[2]<.06||B[2]<.06)return;
  ctx.strokeStyle=col;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(W/2+F*A[0]/A[2],H/2-F*A[1]/A[2]);ctx.lineTo(W/2+F*B[0]/B[2],H/2-F*B[1]/B[2]);ctx.stroke();}

/* ---------- fielders ---------- */
const FIELD=[
 {k:'P',n:'ピッチャー',d:18.4,a:0,re:.6,sp:4.5},{k:'1B',n:'ファースト',d:29,a:37,re:.25,sp:4.8},{k:'2B',n:'セカンド',d:45,a:13,re:.25,sp:5.2},
 {k:'SS',n:'ショート',d:45,a:-14,re:.25,sp:5.2},{k:'3B',n:'サード',d:29,a:-37,re:.25,sp:4.8},
 {k:'LF',n:'レフト',d:88,a:-28,re:.5,sp:6.4},{k:'CF',n:'センター',d:98,a:0,re:.5,sp:6.7},{k:'RF',n:'ライト',d:88,a:28,re:.5,sp:6.4},
 {k:'C',n:'キャッチャー',d:1.2,a:180,re:.4,sp:5}];
FIELD.forEach(f=>{const p=polar(f.d,f.a);f.x=p[0];f.z=p[1];f.cx=f.x;f.cz=f.z;});
function drawFielders(){for(const f of FIELD){if(f.k==='P'||f.k==='C')continue;const b=proj(f.cx,0,f.cz);if(b[2]<1)continue;
  const sc=F/b[2],h=1.8*sc,w=Math.max(1.2,.42*sc);ctx.fillStyle='#aeb5bc';
  ctx.beginPath();ctx.moveTo(b[0]-w/2,b[1]);ctx.lineTo(b[0]-w*.6,b[1]-h*.82);ctx.lineTo(b[0]+w*.6,b[1]-h*.82);ctx.lineTo(b[0]+w/2,b[1]);ctx.fill();
  ctx.fillStyle='#14213d';ctx.beginPath();ctx.arc(b[0],b[1]-h*.9,Math.max(.8,.12*sc),0,7);ctx.fill();}}
/* ---------- pitcher ---------- */
const J=['hip','neck','head','rS','lS','rE','lE','rH','lH','rK','lK','rF','lF'];
const KF=[
 {t:0,hip:[0,.95,0],neck:[0,1.5,0],head:[0,1.7,0],rS:[-.2,1.45,0],lS:[.2,1.45,0],rE:[-.17,1.15,-.1],lE:[.17,1.15,-.1],rH:[-.03,1.2,-.22],lH:[.03,1.2,-.22],rK:[-.12,.5,0],lK:[.12,.5,0],rF:[-.15,0,0],lF:[.15,0,0]},
 {t:.9,hip:[0,1,.05],neck:[.05,1.55,.05],head:[.05,1.75,.05],rS:[-.17,1.5,.05],lS:[.22,1.5,.05],rE:[-.15,1.25,-.12],lE:[.2,1.25,-.12],rH:[-.02,1.32,-.22],lH:[.04,1.32,-.22],rK:[-.1,.5,0],lK:[.25,1,-.22],rF:[-.15,0,0],lF:[.2,.6,-.05]},
 {t:1.35,hip:[0,.85,-.6],neck:[.05,1.35,-.8],head:[.05,1.55,-.85],rS:[-.25,1.4,-.7],lS:[.2,1.38,-.85],rE:[-.5,1.55,-.5],lE:[.4,1.4,-1],rH:[-.55,1.9,-.4],lH:[.4,1.25,-1.1],rK:[-.25,.5,-.2],lK:[.25,.5,-1.2],rF:[-.3,.05,.2],lF:[.25,0,-1.5]},
 {t:1.47,hip:[0,.8,-.9],neck:[0,1.2,-1.25],head:[0,1.38,-1.4],rS:[-.22,1.3,-1.15],lS:[.18,1.25,-1.2],rE:[-.4,1.6,-1.35],lE:[.35,1.1,-1],rH:[-.45,1.55,-1.64],lH:[.25,.95,-.85],rK:[-.2,.45,-.5],lK:[.22,.5,-1.3],rF:[-.3,.15,-.1],lF:[.25,0,-1.55]},
 {t:1.85,hip:[0,.75,-1.1],neck:[.1,1.05,-1.45],head:[.1,1.2,-1.55],rS:[-.1,1.1,-1.4],lS:[.25,1.15,-1.3],rE:[.05,.8,-1.6],lE:[.4,.9,-1.1],rH:[.25,.6,-1.5],lH:[.35,.85,-.9],rK:[-.15,.6,-.9],lK:[.22,.5,-1.3],rF:[-.1,.5,-.6],lF:[.25,0,-1.55]}];
const REL_T=1.47;
function pose(t){let i=0;while(i<KF.length-2&&t>KF[i+1].t)i++;const a=KF[i],b=KF[i+1];let u=Math.max(0,Math.min(1,(t-a.t)/(b.t-a.t)));u=u*u*(3-2*u);
  const o={};for(const j of J)o[j]=[0,1,2].map(k=>a[j][k]+(b[j][k]-a[j][k])*u);return o;}
function drawPitcher(t){const P=pose(t),R=[0,.25,18.44],k=G.mode==='bc'?1:LV().sc;const sp=j=>proj(R[0]+P[j][0]*k,R[1]+P[j][1]*k,R[2]+P[j][2]*k);
  const s={};J.forEach(j=>s[j]=sp(j));const sc=F/s.hip[2];ctx.lineCap='round';
  const limb=(a,b,w,c)=>{ctx.strokeStyle=c;ctx.lineWidth=Math.max(1,w*sc);ctx.beginPath();ctx.moveTo(s[a][0],s[a][1]);ctx.lineTo(s[b][0],s[b][1]);ctx.stroke();};
  const U='#d7dbe0',Sh='#9aa1a8';
  limb('lK','lF',.13,Sh);limb('hip','lK',.17,Sh);limb('lS','lE',.1,Sh);limb('lE','lH',.09,'#5a3a22');
  limb('hip','neck',.34,U);limb('lS','rS',.12,U);limb('hip','rK',.17,U);limb('rK','rF',.13,U);
  limb('rS','rE',.1,U);limb('rE','rH',.085,'#e0bf9c');
  ctx.fillStyle='#e0bf9c';ctx.beginPath();ctx.arc(s.head[0],s.head[1],Math.max(1,.11*sc),0,7);ctx.fill();
  ctx.fillStyle='#14213d';ctx.beginPath();ctx.arc(s.head[0],s.head[1]-.03*sc,Math.max(1,.115*sc),Math.PI,0);ctx.fill();}

/* ---------- pitch physics ---------- */
const PT={
 FB:{n:'ストレート',v:150,a:[-1.3,4.6]}, SI:{n:'シュート',v:143,a:[-4.3,2.1]}, CT:{n:'カットボール',v:140,a:[1.7,2.6]},
 SL:{n:'スライダー',v:131,a:[3.9,0.3]}, CU:{n:'カーブ',v:114,a:[2.8,-4.3]}, FK:{n:'フォーク',v:137,a:[-1.1,-0.7]}, CH:{n:'チェンジアップ',v:126,a:[-2.9,0.7]}};
/* 投手名簿。n=名前 role=肩書き cm=身長 g=選ぶ画面の区分 fb=直球の平均km/h sig=制球のばらつき(大=荒れ球) mv=変化の大きさ zone=ストライク率
   form=フォーム(engine.jsのFORMS) lefty=左 tempo=始動→リリースの秒数[最短,最長] mix=配球 mu=体の厚み(-0.3細身〜0.6) slow=守備の範囲(1=大人)
   look=見た目(shirt,pants,hat,sock,ink=文字色,ink2=縁,word=胸,num,skin,hair,beard,mullet 1長髪 2結び髪,glasses,mittC) */
const REL={snake:[-.80,1.06,1.52],side:[-.80,1.06,1.52],under:[-.72,.42,1.5],ace:[-.34,1.72,1.70],weird:[-.30,1.72,1.50],giant:[-.16,1.88,1.66],oyaji:[-.42,1.56,1.18]};
const FBRK={snake:{FB:[-3,2.2],SI:[-4.8,-.8],SL:[5.6,-.6],CU:[4.8,-2.9],CH:[-4.1,-1.6]},side:{FB:[-3.1,2.2],SI:[-4.7,-.6],SL:[4.9,-.8],CU:[4.2,-2.6],CH:[-3.6,-1],CT:[2.6,1.2],FK:[-2.4,-2]},under:{FB:[-2.6,1.2],SI:[-3.8,-2.6],SL:[3.4,1.9],CU:[3.2,1],CH:[-2.8,-2]},
 giant:{FB:[-.5,5],CU:[.7,-6],SL:[2.7,-1.2],FK:[-.4,-1.4]},ace:{FB:[-.9,5.1],CU:[1.6,-5],SL:[3.2,-.3],FK:[-.5,-1.3]},weird:{FB:[-1.4,4.2],SL:[4.4,-.6],CU:[2.4,-5],CH:[-3.4,-.6]}};
const DIFF=[
 {id:'kenta',g:0,n:'ケンタ',role:'近所の小学生',cm:134,fb:72,sig:.155,mv:.3,zone:.68,slow:.72,mix:{FB:100},look:{shirt:'#e8e4d6',pants:'#e6e6e6',hat:'#c22b2b',sock:'#c22b2b',ink:'#c22b2b',word:'スターズ',num:'1'}},
 {id:'sakura',g:0,n:'さくら',role:'少年団の紅一点',cm:145,fb:84,sig:.09,mv:.45,zone:.66,slow:.76,form:'quick',tempo:[1.2,1.35],mix:{FB:70,CH:30},look:{shirt:'#dfe9f4',pants:'#e6e6e6',hat:'#1f4fa0',sock:'#1f4fa0',ink:'#1f4fa0',word:'イーグル',num:'10',girl:1,hair:'#1b120c',skin:'#d09a74'}},
 {id:'ace6',g:0,n:'大地',role:'少年野球のエース',cm:153,fb:98,sig:.15,mv:.5,zone:.6,slow:.8,mix:{FB:80,CU:20},look:{shirt:'#f0eee6',pants:'#ecebe4',hat:'#16633a',sock:'#16633a',ink:'#16633a',word:'タイガー',num:'1'}},
 {id:'nanshi',g:0,n:'柳沢',role:'軟式の速球派',cm:166,fb:113,sig:.13,mv:.55,zone:.58,slow:.86,mu:-.2,mix:{FB:74,CU:16,CH:10},look:{shirt:'#ecece8',pants:'#ecece8',hat:'#20242c',sock:'#20242c',ink:'#20242c',word:'第三中',num:'1'}},
 {id:'kanzaki',g:0,n:'神崎',role:'シニアの本格派',cm:176,fb:128,sig:.1,mv:.7,zone:.57,slow:.9,mix:{FB:62,SL:22,CU:16},look:{shirt:'#2b3f8c',pants:'#e9e9ea',hat:'#1b2a66',sock:'#1b2a66',ink:'#f2d25a',ink2:'#101a44',word:'KANTO',num:'11'}},
 {id:'tadokoro',g:1,n:'田所',role:'県立の三番手・横手投げ',cm:171,fb:118,sig:.14,mv:.8,zone:.54,slow:.92,form:'side',mu:-.05,tempo:[1.4,1.55],mix:{FB:40,SI:22,SL:26,CU:12},look:{shirt:'#efeee8',pants:'#efeee8',hat:'#1a4f3a',sock:'#1a4f3a',ink:'#1a4f3a',word:'県立',num:'16'}},
 {id:'mizuki',g:1,n:'水城',role:'進学校の理系アンダースロー',cm:173,fb:112,sig:.08,mv:.9,zone:.55,slow:.92,form:'under',mu:-.25,tempo:[1.5,1.75],mix:{FB:38,SL:26,CU:20,SI:16},look:{shirt:'#f3f3f0',pants:'#f3f3f0',hat:'#3d1c4f',sock:'#3d1c4f',ink:'#3d1c4f',word:'理数',num:'14',glasses:1}},
 {id:'arashi',g:1,n:'嵐山',role:'荒れ球の一年生',cm:184,fb:139,sig:.185,mv:.8,zone:.64,slow:.92,mu:.15,mix:{FB:82,SL:18},look:{shirt:'#ebe9e2',pants:'#ebe9e2',hat:'#101216',sock:'#101216',ink:'#101216',word:'九人',num:'9'}},
 {id:'kuroda',g:1,n:'黒田',role:'夜勤明けの左腕',cm:175,fb:124,sig:.11,mv:.8,zone:.55,slow:.92,lefty:1,mu:.1,tempo:[1.45,1.7],mix:{FB:52,CU:28,SL:20},look:{shirt:'#d9d5c7',pants:'#d9d5c7',hat:'#2a3a56',sock:'#2a3a56',ink:'#2a3a56',word:'夜学',num:'1',beard:1}},
 {id:'ibuki',g:1,n:'伊吹',role:'変則フォームの左腕',cm:174,fb:131,sig:.12,mv:1,zone:.52,slow:.95,lefty:1,form:'weird',tempo:[1.65,3],mu:-.1,mix:{FB:44,SL:26,CH:18,CU:12},look:{shirt:'#ece9df',pants:'#ece9df',hat:'#7c2440',sock:'#7c2440',ink:'#7c2440',word:'変幻',num:'13',mullet:1,hair:'#17100c'}},
 {id:'kaminaga',g:1,n:'神永',role:'長身細身の全国エース',cm:191,fb:147,sig:.07,mv:.95,zone:.53,slow:.97,form:'ace',mu:-.32,tempo:[1.6,1.85],mix:{FB:56,SL:18,FK:16,CU:10},look:{shirt:'#f4f3ee',pants:'#f4f3ee',hat:'#141c4a',sock:'#141c4a',ink:'#141c4a',word:'聖嶺',num:'1'}},
 {id:'shindo',g:2,n:'進藤',role:'大学の本格派',cm:182,fb:147,sig:.09,mv:.9,zone:.52,mix:{FB:52,SL:20,CT:10,FK:10,CH:8},look:{shirt:'#e6e3d8',pants:'#e6e3d8',hat:'#5a1420',sock:'#5a1420',ink:'#5a1420',word:'UNIV',num:'18'}},
 {id:'iwasaki',g:2,n:'岩崎',role:'都市対抗の鉄腕・34歳',cm:178,fb:139,sig:.055,mv:1.05,zone:.5,form:'quick',mu:.25,tempo:[1.1,1.3],mix:{SI:34,CT:22,SL:24,FB:20},look:{shirt:'#24406e',pants:'#dcdcdc',hat:'#16294a',sock:'#16294a',ink:'#ffffff',ink2:'#0c1830',word:'WORKS',num:'19',beard:1}},
 {id:'ohba',g:2,n:'大場',role:'草野球の元プロ左腕・52歳',cm:176,fb:104,sig:.045,mv:1.25,zone:.6,slow:.9,lefty:1,form:'oyaji',mu:.55,tempo:[1.25,2],mix:{CU:38,FB:34,CH:28},look:{shirt:'#b9352c',pants:'#e6e6e6',hat:'#191a1c',sock:'#191a1c',ink:'#ffffff',ink2:'#5a120c',word:'大場酒店',num:'47',beard:1,hair:'#6a6660'}},
 {id:'gen',g:2,n:'源さん',role:'河川敷の主・61歳',cm:167,fb:86,sig:.1,mv:.9,zone:.62,slow:.82,form:'oyaji',mu:.4,tempo:[1.3,1.8],mix:{FB:45,CU:55},look:{shirt:'#d8d2bd',pants:'#8d8f86',hat:'#4b5a3a',sock:'#33363a',ink:'#4b5a3a',word:'川',num:'61',beard:1,hair:'#8d8a84'}},
 {id:'gozen',g:2,n:'午前三時の男',role:'深夜の常連',cm:180,fb:134,sig:.08,mv:.95,zone:.52,slow:.92,form:'quick',mu:-.15,tempo:[1.05,2.1],mix:{FB:50,SL:30,CT:20},look:{shirt:'#17181b',pants:'#1d1f23',hat:'#0b0b0d',sock:'#0b0b0d',ink:'#c8c8c8',ink2:'#000000',word:'3:00',num:'3',mullet:1,hair:'#0c0a09'}},
 {id:'nigun',g:3,n:'荒木田',role:'二軍の未完の大器',cm:188,fb:151,sig:.14,mv:.95,zone:.55,mu:.2,mix:{FB:62,SL:22,FK:16},look:{num:'68',word:'FARM'}},
 {id:'ichigun',g:3,n:'有働',role:'プロ一軍の先発',cm:180,fb:149,sig:.085,mv:1,zone:.5,mix:{FB:46,SL:18,CU:8,FK:13,CT:9,CH:6},look:{shirt:'#8f969f',num:'21'}},
 {id:'samejima',g:3,n:'鮫島',role:'プロの潜水艦投手',cm:177,fb:131,sig:.05,mv:1.15,zone:.5,form:'under',tempo:[1.45,1.6],mix:{SI:32,SL:26,CU:24,FB:18},look:{shirt:'#2f6f78',pants:'#dfe3e3',hat:'#12373d',sock:'#12373d',ink:'#ffffff',ink2:'#0a2226',word:'MARINE',num:'49'}},
 {id:'kujo',g:3,n:'九条',role:'球界の守護神',cm:186,fb:157,sig:.075,mv:1.1,zone:.5,form:'ace',mu:.1,tempo:[1.55,1.7],mix:{FB:58,FK:42},look:{shirt:'#1c1d22',pants:'#d6d6d8',hat:'#0d0d10',sock:'#0d0d10',ink:'#e0b23a',ink2:'#000000',word:'KNIGHTS',num:'22'}},
 {id:'aceP',g:3,n:'獅堂',role:'球界のエース',cm:185,fb:154,sig:.06,mv:1.05,zone:.46,tempo:[1.45,1.75],mix:{FB:42,SL:16,FK:17,CT:10,SI:8,CU:7},look:{shirt:'#23407c',pants:'#e2e2e4',hat:'#142a56',sock:'#142a56',ink:'#ffffff',ink2:'#0a1530',word:'LIONEL',num:'18'}},
 {id:'stone',g:4,n:'ストーン',role:'来日した助っ人左腕',cm:201,fb:158,cap:162.4,sig:.1,mv:1,zone:.5,lefty:1,form:'giant',mu:.3,tempo:[1.75,2.35],mix:{FB:52,CU:20,SL:16,FK:12},look:{num:'62',skin:'#c98d6c',hair:'#3a2415',beard:1,mullet:1,mittC:'#1c1a19',dirt:.4}},
 {id:'ramon',g:4,n:'ラモン',role:'中米の荒くれ右腕',cm:185,fb:152,sig:.13,mv:1.2,zone:.5,form:'side',mu:.5,tempo:[1.35,1.8],mix:{SI:40,SL:32,FB:16,CH:12},look:{shirt:'#c8412b',pants:'#efe9da',hat:'#1b5a45',sock:'#1b5a45',ink:'#f6e6b0',ink2:'#5a140c',word:'TOROS',num:'50',skin:'#7a4c33',beard:1}},
 {id:'mccoy',g:4,n:'マッコイ',role:'米マイナーの大型右腕',cm:198,fb:155,sig:.12,mv:1,zone:.52,form:'giant',mu:.15,tempo:[1.7,2],mix:{FB:60,CU:24,SL:16},look:{shirt:'#d8d2c0',pants:'#d8d2c0',hat:'#7b2d1e',sock:'#7b2d1e',ink:'#7b2d1e',ink2:'#f0e6cc',word:'RIVERS',num:'38',skin:'#d49b7a',hair:'#8a5a2c',beard:1}},
 {id:'cy',g:4,n:'ヴァンス',role:'サイ・ヤング賞右腕',cm:193,fb:158,sig:.05,mv:1.15,zone:.43,form:'ace',mu:.12,tempo:[1.5,1.8],mix:{FB:38,SL:20,FK:14,CT:12,SI:8,CU:8},look:{shirt:'#7d858f',pants:'#7d858f',hat:'#0e1a38',sock:'#0e1a38',ink:'#0e1a38',ink2:'#ffffff',word:'EMPIRE',num:'35',skin:'#cf9674',hair:'#2a1a10'}}];
const PGROUP=['少年野球・中学','高校','大学・社会人・草野球','プロ野球','世界'];
/* 「今日の五打席」だけに出る投手。DIFFの並びは設定の保存に使っているので、混ぜない */
const DAYP=[{id:'hebizuka',g:3,n:'蛇塚',role:'変則サイドスローの左腕',cm:179,fb:131,sig:.075,mv:1.12,zone:.62,lefty:1,form:'snake',mu:-.15,tempo:[1.55,2.7],mix:{SL:34,CU:24,CH:18,SI:14,FB:10},look:{shirt:'#2c2440',pants:'#d9d7de',hat:'#17122a',sock:'#17122a',ink:'#c6e04a',ink2:'#0c0918',word:'VIPER',num:'44',mullet:1,hair:'#120e0c'}}];
[...DIFF,...DAYP].forEach(d=>{d.sc=d.cm/180;d.rel=REL[d.form];d.brk=FBRK[d.form];d.intro=[d.n,`${d.role} ・ ${d.cm}cm ・ ${d.lefty?'左':'右'}投げ`];});
const PIX=id=>DIFF.findIndex(d=>d.id===id);
const LV=()=>dyOn()?DYC.p:G&&G.mode==='daily'?DYC.p:G&&G.mode==='game'&&G.dp?G.dp.p:typeof FR!=='undefined'&&freeOn()?DIFF[FR.i]:DIFF[Math.max(0,Math.min(DIFF.length-1,G&&G.mode==='career'?G.cLv:(opt.lv??17)))];
/* キャリア: 1ステージ=1試合5打席。結果しだいで、その場所ならではの3本の道(上・真ん中・下)のどれかへ進む。
   ND(id, 名前, 丸の中の文字(|で改行), 何編, 試合名, 年齢(0=前から+2歳。40歳で引退), 全体マップの列, 合格ラインの厳しさ0〜3, 球場, 出てくる投手, ユニフォーム(TEAMのキー), 説明, [[次のid, 見出し, 本文, (別名)]×3])
   下の道は「打てなかった人が実際に行きそうな所」にすること */
const NODES={},POOL={},UNI={};
const ND=(id,n,short,era,cup,y,c,lv,th,pool,uni,txt,next)=>{NODES[id]={n,short,era,cup,y,c,lv,th,txt,next};POOL[id]=pool;UNI[id]=uni;};
const E1='小学校編',E2='中学校編',E3='高校編',E4='最後の夏編',E5='大学編',E6='社会人編',E7='プロ野球編',E8='メジャー編',E9='どん底編';
ND('kid','少年野球','少年|野球',E1,'市の少年大会',12,0,0,'river','kenta sakura ace6','kid','近所のグラウンドから野球人生が始まる。',[
 ['senior','強豪シニアから声がかかった','大会を見ていた監督が、直接家まで来た。'],['club','地元の硬式クラブへ','全国は遠いが、硬球を握る日々が始まる。'],['jhs','中学の軟式野球部へ','どこからも声はかからなかった。まずは部活から。']]);
/* ---- 中学 */
ND('senior','強豪シニア','強豪|シニア',E2,'春季関東大会',14,1,1,'dusk','ace6 nanshi','senior','ベンチ入り25人。まずはレギュラー争い。',[
 ['zenkoku','チームを全国大会へ導いた','2年生で4番に座った。'],['seniorE','レギュラーをつかんだ','背番号は5。最後の夏が来る。'],['hoketsu','背番号をもらえなかった','土日はずっと、球拾いとスコア係。']]);
ND('club','地元の硬式クラブ','硬式|クラブ',E2,'支部大会',14,1,0,'day','sakura nanshi ace6','club','土日だけのグラウンド。強豪相手にどこまでやれるか。',[
 ['senbatsuT','地域選抜に選ばれた','知らない監督から、胸の厚みをほめられた。'],['clubE','クラブの4番になった','強豪との差は、まだ大きい。'],['yurei','練習に行かなくなった','塾を理由に、3週続けて休んだ。']]);
ND('jhs','中学軟式野球部','軟式|野球部',E2,'新人戦',14,1,0,'school','nanshi ace6','jhs','先輩は3人、顧問は理科の先生。',[
 ['kenchu','県の中学選抜に入った','顧問が職員室で泣いていた。'],['jhsE','主将になった','部員14人。最後の大会を目指す。'],['kitaku','野球部をやめた','ゲームセンターで放課後が終わる。']]);
ND('zenkoku','シニア全国大会','全国|大会',E2,'全国選抜 準決勝',15,2,1,'pref','kanzaki nanshi','zenkoku','スカウトが30人。全員が君のメモを取っている。',[
 ['usa','アメリカの高校へ野球留学','中学生の打球を見に、海の向こうから人が来た。'],['elite','全国常連の名門へ、特待生で','15校の誘いから、一番厳しい学校を選んだ。'],['chuken','中堅の私立へ','名門の話は、準決勝のあとに消えた。']]);
ND('seniorE','シニア最後の夏','シニア|最後の夏',E2,'関東大会 1回戦',15,2,1,'dusk','kanzaki nanshi','senior','名門の監督が、バックネット裏に座っている。',[
 ['elite','名門私立から推薦が届いた','「うちで日本一を目指さないか」'],['chuken','中堅の私立から推薦','県ベスト8が目標の学校。'],['public','公立の強豪へ','名門からの電話は、最後まで鳴らなかった。']]);
ND('hoketsu','シニアの補欠','シニア|補欠',E2,'2軍の練習試合',15,2,0,'day','ace6 nanshi','senior','3年間でもらえた打席は、これが最後。',[
 ['public','公立の強豪に、自力で入った','「シニアの補欠」という肩書を、隠さず話した。'],['shingaku','進学校の野球部へ','「野球で行くな、勉強で行け」と言われた。'],['weak','部員9人の弱小校へ','入部した日に、もうレギュラーだった。']]);
ND('senbatsuT','地域選抜','地域|選抜',E2,'選抜対抗戦',15,2,1,'dayMid','kanzaki nanshi','club','集まったのは、全国を知る選手ばかり。',[
 ['elite','名門私立が獲得に動いた','無名のクラブに、スカウトが通い詰めた。'],['public','公立の強豪へ','選抜の仲間と、同じ学校を選んだ。'],['shingaku','進学校へ','選抜のジャージだけが残った。']]);
ND('clubE','クラブ最後の大会','クラブ|最後の大会',E2,'支部大会 準々決勝',15,2,0,'day','nanshi ace6 kanzaki','club','相手は全国常連。応援は保護者が8人。',[
 ['chuken','私立の監督の目に留まった','相手チームを見に来た監督だった。'],['public','地元の公立高校へ','一般入試で入学。ここから全国を目指す。'],['shingaku','進学校へ','高校では、勉強を優先すると約束した。']]);
ND('yurei','幽霊部員','幽霊|部員',E2,'人数合わせの公式戦',15,2,0,'day','ace6 sakura','club','半年ぶりのユニフォーム。少しきつい。',[
 ['public','まだ野球が好きだと気づいた','その足で公立高校の野球部を見学した。'],['weak','部員9人の弱小校へ','経験者というだけで拍手された。'],['mukan','高校では帰宅部になった','グラブは押し入れの一番下。']]);
ND('kenchu','県中学選抜','県|選抜',E2,'都道府県対抗',15,2,1,'pref','nanshi kanzaki','jhs','軟式の頂点。その先に、硬式の世界がある。',[
 ['elite','名門が軟式出身の怪物を見つけた','硬球を打ったこともない中学生に、名門が賭けた。'],['chuken','中堅の私立から推薦','軟式から私立へ。珍しい道が開いた。'],['weak','家から近い、9人の野球部へ','選抜の肩書は、誰にも話さなかった。']]);
ND('jhsE','中体連 最後の夏','中体連|最後の夏',E2,'地区大会 決勝',15,2,0,'school','nanshi ace6','jhs','勝てば県大会。顧問が初めてスーツを着てきた。',[
 ['public','地元の公立の強豪へ','地区大会の一打を、監督が覚えていた。'],['weak','部員9人の弱小校へ','グラウンドはサッカー部と半分ずつ。'],['teiji','定時制高校へ','家計を助けるため、昼は働くと決めた。']]);
ND('kitaku','帰宅部','帰宅部',E2,'公園の草試合',15,2,0,'riverDusk','kenta sakura ace6','kabe','小学校の同級生に、人数合わせで呼ばれた。',[
 ['weak','高校で、もう一度始める','部員9人の野球部が、入学式で勧誘していた。'],['teiji','定時制の野球部へ','昼は働き、夜に白球を追う。'],['mukan','そのまま高校へ','野球の話は、もう誰ともしない。']]);
/* ---- 高校(1〜2年) */
ND('usa','アメリカの高校','米国|留学',E3,'州大会 予選',17,3,2,'brickDay','arashi mccoy','usa','土のないグラウンド。言葉の代わりに打球で話す。',[
 ['stateF','州大会の決勝へ','地元紙が「小さなサムライ」と書いた。'],['showcase','スカウトの集まる見本市へ','60ヤード走、送球、そして5打席。'],['kikoku','ホームシックで帰国した','空港に迎えは来なかった。']]);
ND('elite','名門私立高校','名門|私立',E3,'部内の紅白戦',17,3,1,'pref','kaminaga ibuki arashi','elite','部員100人。ベンチに入れるのは20人。',[
 ['koshien','4番として、夏の全国大会へ','校歌を歌う前に、もう泣いていた。'],['eliteF','レギュラーで県大会決勝へ','あと1勝で全国。'],['ouen','ベンチ入りを逃した','最後の夏は、スタンドでメガホンを持つ。']]);
ND('chuken','中堅私立高校','中堅|私立',E3,'秋の県大会',17,3,1,'pref','tadokoro ibuki mizuki','chuken','毎年ベスト8止まり。壁を破れるか。',[
 ['koshienC','創部初の全国大会へ','街じゅうに横断幕がかかった。'],['best8','今年も、ベスト8の壁へ','OBの監督が「壁を壊せ」と言った。'],['nikai','レギュラーを後輩に奪われた','代打の一番手として、最後の夏へ。']]);
ND('public','公立の強豪','公立|強豪',E3,'秋の県大会',17,3,1,'pref','tadokoro arashi ibuki','public','予算はない。バットは先輩のお下がり。',[
 ['koshienP','公立校の快進撃、全国へ','誰も予想しなかった学校が県を制した。'],['pubE','シードを取って最後の夏へ','県の公立では一番強い。'],['juken','ひと足早く引退した','進路希望の紙に「進学」と書いた。']]);
ND('shingaku','県内一の進学校','進学校',E3,'秋の地区大会',17,3,1,'school','mizuki tadokoro','shingaku','相手のデータは完璧。あとは打つだけ。',[
 ['senbatsu','特別枠で春の全国大会へ','「文武両道」の4文字で、全国に呼ばれた。'],['shinE','最後の夏へ','模試の判定はC。でもバットは振っている。'],['juken','受験に専念','部室に参考書を忘れて、一度だけ戻った。']]);
ND('weak','部員9人の弱小校','弱小|9人校',E3,'練習試合',17,3,1,'school','tadokoro arashi','weak','一人でも休めば試合ができない。',[
 ['kiseki','9人で県を勝ち抜いた','全国ニュースになった。奇跡の夏が始まる。'],['rengo','3校の連合チームで夏へ','胸の校名が、全員ちがう。'],['baito','部員が8人になった','試合ができず、放課後はバイトに。']]);
ND('teiji','定時制高校','定時制',E3,'定時制の地区大会',17,3,0,'nightpark','kuroda gen','teiji','部員は16歳から34歳。全員、仕事帰り。',[
 ['nanshiki','定時制の全国大会へ','夜学のチームが、全国の土を踏む。'],['teijiE','最後の大会へ','34歳の同級生が、ベンチで声を出す。'],['shigoto','仕事が本業になった','親方に「筋がいい」と言われた。']]);
ND('mukan','帰宅部の高校生','高校|帰宅部',E3,'球技大会の決勝',17,3,0,'school','kenta sakura','kabe','クラスの女子が、初めて君の打席を見た。',[
 ['basscen','バッティングセンターに通い始めた','あの感触が、忘れられなかった。'],['baito','コンビニの夜勤へ','野球中継のラジオが、レジの横で鳴っている。'],['shigoto','高校をやめて働き始めた','朝5時の現場。空が広い。']]);
/* ---- 最後の夏・18歳 */
ND('stateF','州大会 決勝','州大会|決勝',E4,'州大会 決勝',18,4,2,'brickDay','mccoy arashi','usa','スタンドにメジャー12球団のスカウト。',[
 ['minor','ドラフト指名、18歳でマイナー契約','サインの横に、自分の漢字を書いた。'],['usuniv','奨学金で全米大学リーグへ','観客2万人の大学野球が待っている。'],['kaigai','指名漏れ。海外のリーグへ','エージェントの名刺が1枚だけ残った。']]);
ND('showcase','スカウトの見本市','見本市',E4,'ショーケース',18,4,2,'brickDay','mccoy arashi shindo','usa','名前ではなく、番号で呼ばれる。',[
 ['usuniv','全米大学リーグから奨学金','「72番の君、うちに来ないか」'],['chihou','日本の地方大学へ','英語の単位だけは余裕だった。'],['kusa','帰国して、日曜の草野球へ','「アメリカ帰り」というあだ名がついた。']]);
ND('kikoku','帰国','帰国',E4,'社会人チームの体験会',18,4,1,'duskMid','iwasaki kuroda','tryout','どこにも所属していない18歳の夏。',[
 ['chihou','地方大学の監督に拾われた','「うちなら、すぐ試合に出られる」'],['crew','社会人クラブチームへ','働きながら、もう一度日本の野球を。'],['baito','バイトの面接を受けた','特技の欄に「英語」と書いた。']]);
ND('koshien','全国大会・名門の4番','全国|4番',E4,'夏の全国 準々決勝',18,4,2,'koshien','kaminaga ibuki','elite','満員のアルプス。プロ全球団のスカウトが並ぶ。',[
 ['u18','優勝、そしてU-18日本代表へ','胸の校名が、日の丸に変わった。'],['farm','ドラフト指名、プロの世界へ','まずは二軍で体を作る。'],['univ','名門大学へ','4年後のドラフト1位を約束した。']]);
ND('eliteF','名門の県大会決勝','県大会|決勝',E4,'夏の県大会 決勝',18,4,1,'pref','kaminaga ibuki tadokoro','elite','勝てば全国、負ければ引退。',[
 ['univ','名門大学から推薦が来た','決勝の一打を、大学の監督が見ていた。'],['shakai','企業チームに内定','朝は工場、夕方からグラウンドの日々へ。'],['chihou','地方大学へ','全国まで、あと1勝だった。']]);
ND('ouen','スタンドの3年生','スタンド|3年生',E4,'控え選手の引退試合',18,4,1,'pref','tadokoro ibuki','elite','ベンチ外の3年生だけの、最後の試合。',[
 ['chihou','引退試合の一打で、大学へ','OBの大学監督が、たまたま来ていた。'],['senmon','野球専門学校へ','まだ、やりきっていない。'],['salary','地元の会社に就職','名門の名前は、面接で少し役に立った。']]);
ND('koshienC','創部初の全国大会','初の|全国',E4,'夏の全国 1回戦',18,4,2,'koshien','kaminaga arashi','chuken','アルプスの半分は、街の人たち。',[
 ['farm','全国での一発で、ドラフト指名','会見場は、学校の図書室だった。'],['univ','名門大学へ','「あの初戦を見た」と言われた。'],['chihou','地方大学へ','あの球場の土は、部室に飾られている。']]);
ND('best8','ベスト8の壁','ベスト8|の壁',E4,'夏の県大会 準々決勝',18,4,1,'pref','kaminaga tadokoro','chuken','20年、この試合に勝てていない。',[
 ['univ','壁を破り、名門大学へ','準決勝は負けた。でも推薦が届いた。'],['chihou','地方大学へ進学','セレクションに合格した。'],['junkou','大学の準硬式サークルへ','「楽しくやろう」と言われて、少し黙った。']]);
ND('nikai','代打の夏','代打|の夏',E4,'夏の県大会 2回戦',18,4,1,'pref','tadokoro mizuki','chuken','いつ呼ばれるか分からない。ずっと素振りをしている。',[
 ['chihou','代打の一打で、大学への道が開いた','たった1試合を、見ていた人がいた。'],['junkou','一般入試で大学へ','野球は、サークルで続ける。'],['kusa','野球は高校で終わり','就職先の先輩に、草野球へ誘われた。']]);
ND('koshienP','公立旋風の全国大会','公立|旋風',E4,'夏の全国 3回戦',18,4,2,'koshien','kaminaga ibuki arashi','public','全国が、名前も知らなかった公立校を応援している。',[
 ['ikusei','育成ドラフトで指名!','教室のテレビの前で、クラス全員が叫んだ。'],['univ','名門大学へ','公立から、初めての推薦入学。'],['chihou','地元の大学へ','街を歩くと、まだ声をかけられる。']]);
ND('pubE','公立の最後の夏','公立|最後の夏',E4,'夏の県大会 3回戦',18,4,1,'pref','tadokoro ibuki kaminaga','public','相手は名門私立。スタンドの8割が敵。',[
 ['chihou','地方大学へ','名門の投手から打った一本で、進路が決まった。'],['junkou','大学の準硬式サークルへ','活動は週3。ボールが少しだけ軽い。'],['salary','地元で就職','採用面接で、最後の夏の話をした。']]);
ND('juken','受験生','受験生',E4,'引退試合',18,4,0,'school','tadokoro mizuki','shingaku','赤本を閉じて、一日だけグラウンドへ。',[
 ['junkou','合格。大学で、また野球を','新歓で「経験者?」と聞かれて、うなずいた。'],['salary','大学を出て、会社員に','4年間、野球の話は一度もしなかった。'],['yoru','浪人の夜','予備校の帰り、バッティングセンターの灯りが見えた。']]);
ND('senbatsu','春の全国大会・特別枠','春の|全国',E4,'春の全国 1回戦',18,4,2,'koshien','kaminaga arashi','shingaku','偏差値72の全国大会。電卓を持った応援団。',[
 ['univ','名門大学の野球部へ、一般入試で','推薦組100人の中に、一人だけ混ざった。'],['junkou','大学の準硬式へ','研究と野球、どちらも捨てられない。'],['salary','研究職に就いた','全国大会の映像は、親戚の集まりで流れる。']]);
ND('shinE','進学校の最後の夏','文武|両道',E4,'夏の県大会 2回戦',18,4,1,'pref','mizuki tadokoro','shingaku','負けたら、明日から夏期講習。',[
 ['chihou','国立大学の野球部へ','医学部の友人が、テーピングを巻いてくれる。'],['junkou','大学の準硬式へ','データ解析が、チームの武器になった。'],['salary','就職して、会社員に','野球部だったことを、同期は知らない。']]);
ND('kiseki','9人の全国大会','9人の|奇跡',E4,'夏の全国 2回戦',18,4,2,'koshien','kaminaga ibuki','weak','交代はいない。倒れても、9人。',[
 ['ikusei','育成ドラフトで指名!','「9人の主砲」が、背番号3桁をもらった。'],['chihou','地方大学へ','9人のうち4人が、同じ大学に進んだ。'],['shakai','企業チームに入社','社長が、テレビの前で泣いていたらしい。']]);
ND('rengo','連合チームの夏','連合|チーム',E4,'夏の県大会 1回戦',18,4,1,'pref','tadokoro arashi','weak','試合の朝、初めて全員がそろった。',[
 ['senmon','野球専門学校へ','2年間だけ、親に頭を下げた。'],['crew','社会人クラブチームへ','給料は出ない。それでも硬球が打てる。'],['kusa','バイト先の草野球チームへ','店長が3番、自分が4番。']]);
ND('baito','バイト三昧','バイト|三昧',E4,'商店街の対抗戦',18,4,0,'river','gen kenta','kasen','シフトの合間、店長に借り出された。',[
 ['kusa','草野球チームの主力に','「君、本当にブランクあるの?」'],['salary','そのまま正社員に','名札の色が変わった。'],['kasen','日雇いを転々とする','河川敷から金属音がすると、足が止まる。']]);
ND('nanshiki','定時制の全国大会','定時制|全国',E4,'全国大会 決勝',18,4,1,'duskMid','kuroda ibuki','nanshiki','スタンドには同僚と、夜勤明けの母がいる。',[
 ['shakai','優勝の一打で、企業チームが動いた','「うちで働きながら、野球をしないか」'],['crew','クラブチームへ','全国の土を瓶に入れて持ち帰った。'],['kusa','草野球チームへ','全国大会の話は、飲み会の定番になった。']]);
ND('teijiE','夜学の最後の大会','夜学|最後の夜',E4,'地区大会 1回戦',18,4,0,'nightpark','kuroda gen','teiji','照明が2本だけの球場。虫の声がよく聞こえる。',[
 ['crew','職場のクラブチームへ','社長が「打てるやつがいる」と呼んでくれた。'],['kusa','同級生と草野球チームを作った','最年長は52歳になった。'],['shigoto','仕事に戻った','翌朝も、いつもの現場。']]);
ND('shigoto','現場の仕事','現場|仕事',E4,'現場対抗の草野球',18,4,0,'river','gen kuroda','kasen','ヘルメットを、バッティング用に替える。',[
 ['crew','元請けのクラブチームに誘われた','監督は、現場監督だった。'],['kusa','日曜だけの草野球','体は誰よりも強い。'],['kasen','腰を痛めて、仕事も減った','河川敷で座っている時間が増えた。']]);
ND('basscen','バッセンの高校生','バッセン|の高校生',E4,'店内ホームラン競争',18,4,0,'nightpark','gozen kuroda','yoru','ホームランの景品は、もう全種類持っている。',[
 ['senmon','店長の紹介で、野球専門学校へ','店長は、元プロの打撃投手だった。'],['kusa','常連の草野球チームへ','「お前、4番な」と紙コップを渡された。'],['yoru','深夜の常連になった','制服を脱いでも、まだ通っている。']]);
/* ---- 大学・代表 */
ND('u18','U-18日本代表','U-18|代表','日本代表編','U-18ワールドカップ 決勝',18,5,2,'night','mccoy shindo kaminaga','u18','相手は未来のメジャーリーガー。',[
 ['ichi','ドラフト1位、高卒で開幕一軍','6球団が競合した。18歳が満員の球場に立つ。'],['farm','ドラフト上位でプロへ','期待は大きい。まずは二軍から。'],['univ','名門大学へ','代表の肩書が、少し重い。']]);
ND('usuniv','全米大学リーグ','全米|大学',E5,'カレッジ・ワールドシリーズ',22,5,2,'brickDay','mccoy shindo ramon','usuniv','大学野球に2万5千人。木製バットの季節が待つ。',[
 ['mlb','1巡目指名、最速でメジャーへ','契約金の桁を、母が何度も数え直した。'],['minor','メジャー球団がドラフト指名','マイナーから這い上がる。'],['shakai','帰国して企業チームへ','海外事業部に配属された。']]);
ND('univ','名門大学','名門|大学',E5,'秋季リーグ 最終週',22,5,2,'campus','shindo mizuki ibuki','univ','ドラフト前、最後のリーグ戦。',[
 ['ichi','ドラフト1位、即戦力で一軍へ','開幕スタメンが約束された。'],['farm','ドラフト指名でプロ入り','二軍から一軍を目指す。'],['shakai','指名漏れ、社会人野球へ','会見場の電話は鳴らなかった。']]);
ND('chihou','地方大学','地方|大学',E5,'地方リーグ 最終節',22,5,1,'pref','shindo tadokoro kuroda','chihou','客席はまばら。それでもスカウトが一人来ている。',[
 ['ikusei','育成ドラフトで指名!','学食のテレビの前で、全員が立ち上がった。'],['shakai','企業チームに入社','2年後のドラフトに望みをつなぐ。'],['crew','地元で就職、クラブチームへ','平日は営業車で県内を回る。']]);
ND('junkou','準硬式サークル','準硬式',E5,'準硬式リーグ戦',22,5,1,'campus','mizuki shindo','junkou','楽しむはずだった。気づけば誰より振っている。',[
 ['shakai','企業チームの練習生に','一般職で入社し、頼み込んで参加した。'],['crew','社会人クラブチームへ','会社帰りにナイター練習へ。'],['salary','普通に就職した','名刺交換にも慣れてきた。']]);
ND('senmon','野球専門学校','野球|専門校','専門学校編','プロ三軍との練習試合',20,5,1,'day','nigun shindo','senmon','2年間、朝から晩まで野球だけ。最後の一発勝負。',[
 ['ikusei','育成ドラフトで指名!','三軍との試合が、人生を変えた。'],['indep','独立リーグの入団テストに合格','月給は12万円から。'],['crew','就職して、クラブチームへ','同期の何人が、まだ野球を続けているだろう。']]);
/* ---- 社会人・独立・海外 */
ND('shakai','社会人野球','社会人|野球',E6,'都市対抗 予選',0,6,2,'duskMid','iwasaki shindo','shakai','会社の看板を背負って戦う。',[
 ['toshi','都市対抗の本大会へ','東京のドームに、社員1万人が来る。'],['shakai','主力として定着','社内報の表紙になった。','社会人|主力'],['salary','野球部を引退し、社業に専念','名刺から「野球部」の文字が消えた。']]);
ND('toshi','都市対抗 本大会','都市|対抗',E6,'都市対抗 準決勝',0,7,2,'dome','iwasaki samejima','shakai','プロのスカウトが、ドームのネット裏に並ぶ。',[
 ['ichi','ドラフト上位、即戦力で一軍へ','入社7年目の、遅すぎる春。'],['farm','ドラフト下位でプロへ','妻は「行っておいで」と言った。'],['shakai','会社に残った','来年も、この黒獅子の夢を追う。','社会人|残留']]);
ND('crew','社会人クラブチーム','クラブ|チーム',E6,'全日本クラブ選手権 予選',0,6,1,'duskMid','iwasaki ohba kuroda','crew','選手は美容師、消防士、板前。会費は月5千円。',[
 ['shakai','企業チームに引き抜かれた','仕事を辞めて、もう一度本気になる。'],['crew','クラブの大黒柱に','若手が打撃フォームを真似し始めた。','クラブ|主将'],['kusa','平日の練習についていけなくなった','日曜だけの草野球へ。']]);
ND('indep','独立リーグ','独立|リーグ','独立リーグ編','公式戦',0,6,2,'dusk','iwasaki nigun kuroda','indep','観客は200人。試合後は自分たちで片づける。',[
 ['ikusei','NPBから育成指名!','背番号は3桁。それでもプロだ。'],['indep','もう1シーズン挑戦','オフはバイトで食いつなぐ。','もう|1年'],['tryout','契約を切られ、トライアウトへ','最後の望みを、5打席に賭ける。']]);
ND('kaigai','海外放浪リーグ','海外|放浪','海外編','ウインターリーグ',0,6,2,'ocean','ramon mccoy','kaigai','豪州、メキシコ、ドミニカ。バット1本で稼ぐ。',[
 ['minor','メジャー球団のスカウトが来た','契約書は、屋台のナプキンの隣にあった。'],['kaigai','次の国へ','パスポートのページが足りなくなってきた。','次の|国へ'],['salary','帰国して、就職した','面接官に、7か国分の話をした。']]);
ND('salary','会社員','会社員',E6,'取引先との親善野球',0,6,0,'river','ohba gen','kusa','部長に「経験者だろ」とバットを渡された。',[
 ['crew','取引先のクラブチームに誘われた','商談の最後に、その話が出た。'],['kusa','会社の草野球部へ','スパイクを、10年ぶりに買った。'],['yoru','残業の帰り道','深夜のバッティングセンターだけが開いている。']]);
/* ---- プロ */
ND('ikusei','育成選手','育成|3桁',E7,'三軍戦',0,7,2,'day','nigun shindo','ikusei','背番号3桁。支配下登録まで、あと何本。',[
 ['farm','支配下登録を勝ち取った','背番号が2桁になった。'],['ikusei','育成でもう1シーズン','同期が一人、寮を出ていった。','育成|残留'],['tryout','戦力外通告','3桁のまま、終わらせたくない。']]);
ND('farm','プロ二軍','プロ|二軍',E7,'ファーム公式戦',0,8,2,'day','nigun samejima iwasaki','farm','一軍への道はここから。結果を残せば呼ばれる。',[
 ['ichi','一軍昇格!','朝、監督室に呼ばれた。'],['farm','二軍でもう1シーズン','まだ一軍には呼ばれない。','二軍|残留'],['tryout','戦力外通告','スーツで来いと言われた。残るはトライアウトだけ。']]);
ND('tryout','トライアウト','トライ|アウト',E7,'合同トライアウト',0,7,2,'dayMid','nigun iwasaki samejima','tryout','ネット裏にスカウトが並ぶ。人生をかけた5打席。',[
 ['farm','電話が鳴った','「明日、契約に来られますか」'],['indep','独立リーグから連絡が来た','まだ野球で生きていける。'],['salary','電話は鳴らなかった','10日待って、スーツを買いに行った。']]);
ND('ichi','プロ一軍','プロ|一軍',E7,'公式戦',0,9,3,'night','ichigun samejima kujo aceP stone','ichikun','満員のスタジアム。結果がすべての世界。',[
 ['title','首位打者争いのトップに立った','残り5試合。毎晩、眠れない。'],['ichi','レギュラーに定着','来季の年俸が上がった。','一軍|定着'],['farm','二軍降格','スタメン表から名前が消えた。']]);
ND('title','首位打者争い','首位|打者',E7,'シーズン最終戦',0,10,3,'dome','aceP kujo stone','ichikun','打率の差は1厘。相手は球界のエース。',[
 ['samurai','首位打者、そして日本代表の4番へ','街頭の大型ビジョンに名前が出た。'],['mlb','ポスティングでメジャーへ!','日本のトップ打者として、海を渡る。'],['ichi','タイトルには届かなかった','1厘差の2位。誰よりも早く、翌朝走った。','一軍|主軸']]);
ND('samurai','日本代表','日本|代表','日本代表編','世界大会 決勝',0,11,3,'dome','cy ramon stone','samurai','1億人が見ている。相手はメジャーのエース。',[
 ['allstar','世界一。メジャーのスターとして迎えられた','決勝の一打は、教科書に載った。'],['mlb','世界に見つかった','18球団が手を挙げた。'],['riha','決勝で手首を痛めた','診断は全治8か月。長いリハビリへ。']]);
ND('riha','リハビリの一年','リハビリ',E7,'復帰戦',0,10,2,'day','nigun ichigun','farm','8か月ぶりの打席。スタンドに一人だけ、同じ背番号。',[
 ['ichi','一軍に帰ってきた','代打のコールで、球場が揺れた。','一軍|復活'],['farm','二軍で再出発','全盛期の振りは、まだ戻らない。'],['tryout','戦力外通告','「よくやった」という言葉が、一番こたえた。']]);
/* ---- メジャー */
ND('minor','米マイナーリーグ','米|マイナー',E8,'3A プレーオフ',0,9,2,'brick','mccoy ramon','minor','夕食はピーナッツバターのパン。隣の席は未来のスター。',[
 ['mlb','メジャー昇格!','監督が全員の前で、君の名前を呼んだ。'],['minor','マイナーでもう1年','バスの移動は、今年も1万キロ。','マイナー|残留'],['kaigai','解雇、次の国へ','ロッカーに赤い紙が貼ってあった。']]);
ND('mlb','メジャーリーグ','メジャー',E8,'公式戦',0,11,3,'mlb','cy mccoy ramon','mlb','世界最高峰。160km/h級の投手が次々と出てくる。',[
 ['allstar','オールスターに選出!','ファン投票の1位に、日本語の名前が並んだ。'],['mlb','メジャーに定着','来季もスタメンが決まった。','メジャー|定着'],['dfa','事実上の戦力外','電話1本で、ロッカーが片づけられていた。']]);
ND('dfa','メジャー戦力外','メジャー|戦力外',E8,'移籍先を探す公開練習',0,10,2,'brickDay','mccoy ramon','minor','集まったのは3球団。帽子のマークが小さく見える。',[
 ['mlb','別の球団が拾ってくれた','新しい街で、新しい背番号。','メジャー|移籍'],['ichi','日本の球団に復帰','古巣が迎えてくれた。','日本|復帰'],['minor','マイナー契約からやり直し','招待選手、背番号は78。']]);
ND('allstar','オールスター','オール|スター',E8,'オールスターゲーム',0,12,3,'ws','cy stone','allstar','グラウンドにいる全員が、世界一を争う怪物。',[
 ['ws','ワールドシリーズ進出!','スターとして、最後の舞台に立つ。'],['mlb','スター街道を走り続ける','球場の外に、君の名前の通りができた。','スター|街道'],['dfa','不振、そして契約解除','スターの看板は、一晩で塗り替えられた。']]);
ND('ws','ワールドシリーズ','ワールド|シリーズ',E8,'ワールドシリーズ 第7戦',0,13,3,'ws','cy','ws','世界一をかけた、最後の5打席。',[
 ['END_dendo','世界一、MVP、そして殿堂入り','近所のグラウンドから始まった野球人生は、永遠に残る。','殿堂|入り'],['END_champ','世界一の一員に','シャンパンの匂いのするロッカーで泣いた。','世界一'],['mlb','世界一には届かず','来年、もう一度ここへ戻ってくる。','あと|一歩']]);
/* ---- 草野球・どん底 */
ND('kusa','草野球','草野球','草野球編','市民リーグ',0,7,1,'river','ohba gen kuroda','kusa','平日は仕事、日曜は河川敷。まだ諦めきれない。',[
 ['kusaZ','草野球の全国大会へ','全国に、同じような大人が1万チームいた。'],['kusa','日曜の4番打者','相手の投手に「元選手?」と聞かれる。','日曜の|4番'],['END_kusa','チームに呼ばれなくなった','グループLINEの返事が来ない。日曜の朝は、寝て過ごす。','引退']]);
ND('kusaZ','草野球 日本一決定戦','草野球|全国',"草野球編",'全国大会 決勝',0,8,1,'dome','ohba iwasaki gozen','kusa','決勝の舞台は、本物のドーム球場。',[
 ['tryout','会社を休んでトライアウトへ','誰にも言わず、新幹線に乗った。'],['crew','社会人クラブチームに誘われた','「うちで硬球、打ってみない?」'],['kusa','月曜の朝、いつもの電車へ','準優勝の盾が、鞄の中で鳴っている。']]);
ND('kasen','河川敷の助っ人','河川敷',E9,'人数合わせの練習試合',0,7,1,'riverDusk','gen ohba','kasen','人数が足りない日だけ呼ばれる。観客はゼロ。',[
 ['kusa','草野球チームに誘われた','「来週も来てくれませんか」'],['kasen','また人数合わせ','借りたバットを、今日も返して帰る。','また|助っ人'],['END_quit','日曜も働くことにした','河川敷の横を、配達のバイクで通る。もうバットは持っていない。','引退']]);
ND('yoru','深夜のバッティングセンター','深夜の|バッセン',E9,'午前三時の真剣勝負',0,8,1,'nightpark','gozen kuroda','yoru','夜勤明け、午前3時。まだ振っている自分がいる。',[
 ['tryout','動画がバズった','「この人は誰だ」と、球団からDMが届いた。'],['yoru','今夜も200円','この音を聞くと、眠れる気がする。','今夜も|200円'],['END_quit','店が閉店した','最後の一球を見送って、バットを置いた。','引退']]);
/* 全体マップの配置: 列ごとに「上の道ほど上」に並べる */
(()=>{const rk={kid:0};for(let it=0;it<14;it++){const sum={},cnt={};for(const a in NODES)NODES[a].next.forEach(([b],i)=>{if(!NODES[b]||a===b||NODES[b].c<=NODES[a].c)return;const v=(rk[a]??0)+(i-1)*Math.pow(.62,NODES[a].c);sum[b]=(sum[b]||0)+v;cnt[b]=(cnt[b]||0)+1;});for(const b in sum)rk[b]=sum[b]/cnt[b];}
 const cols={};for(const k in NODES)(cols[NODES[k].c]=cols[NODES[k].c]||[]).push(k);for(const c in cols){const L=cols[c].sort((a,b)=>rk[a]-rk[b]),n=L.length,h=Math.min(9.4,1.2+n*1.5);const mid=+c>=9?2.6-(+c-9)*.35:+c>=7?4.6:4.7;L.forEach((k,i)=>{NODES[k].at=[+c,n===1?(c==='0'?4.7:mid):mid+(i/(n-1)-.5)*h];});}
 const P={kusa:7.4,kasen:8.8,kusaZ:7.2,yoru:9.2,tryout:5.4,ikusei:4,toshi:2.6,farm:4.2,minor:1.2,ichi:3.2,title:2.6,riha:4.4,dfa:.9,samurai:2.8,mlb:1.2,allstar:.9,ws:.4,salary:7.4,crew:6.2,indep:5,shakai:3.6,kaigai:1.6};for(const k in P)NODES[k].at[1]=P[k];})();
const RETIRE={mlb:['END_mlb','メジャーリーガーとして引退','世界最高峰で戦い抜き、惜しまれて去った。'],allstar:['END_mlb','スターのまま引退','最後の打席まで、スタンドは立ったままだった。'],ws:['END_mlb','メジャーリーガーとして引退','最後の舞台はワールドシリーズだった。'],minor:['END_cut','マイナーで現役を終えた','チームメイトが、バスの座席に名前を彫ってくれた。'],
 samurai:['END_npb','日本の4番として引退','日の丸のユニフォームで、最後の一礼をした。'],ichi:['END_npb','プロ野球の名選手として引退','引退試合のスタンドは満員だった。'],farm:['END_cut','二軍で現役を終えた','最後まで一軍を目指し続けた。'],ikusei:['END_cut','育成のまま現役を終えた','3桁の背番号を、寮の後輩が受け継いだ。'],tryout:['END_cut','トライアウトで現役を終えた','最後の打席に、拍手が起きた。'],
 shakai:['END_company','社会人野球の功労者として引退','会社の仲間が胴上げしてくれた。'],crew:['END_company','クラブチームの監督になった','明日からは、教える側だ。'],indep:['END_indep','独立リーグのレジェンド','背番号は永久欠番になった。'],kaigai:['END_indep','旅の終わり','7か国の言葉で「ホームラン」が言える。'],
 kusa:['END_kusa','生涯、草野球','40歳。来週の日曜も試合がある。'],kasen:['END_quit','バットを置いた','河川敷に、もう用はなかった。'],yoru:['END_kusa','バッティングセンターの店長になった','子どもたちに、構え方を教えている。']};
Object.assign(RETIRE,{toshi:RETIRE.shakai,title:RETIRE.ichi,riha:RETIRE.farm,dfa:RETIRE.mlb,kusaZ:RETIRE.kusa,salary:['END_kusa','会社の野球部の監督になった','「昔、すごかったらしいよ」と新人が噂している。']});
/* 低迷したら早めに終わる: 草野球まわりは一生で合わせて2試合まで。一軍より下で同じ場所にいられるのも2試合まで。上の舞台へ抜ければ続く */
const LOWS=['salary','crew','kusa','kusaZ','kasen','yoru'],STAY=2;
const stuck=(to,ids)=>{const M=NODES[to];return !!M&&!M.y&&M.lv<3&&(ids.filter(i=>i===to).length>=STAY||LOWS.includes(to)&&ids.filter(i=>LOWS.includes(i)).length>=STAY);};
const FADE={kusa:['END_kusa','野球は、日曜の趣味になった','もう上は目指さない。それでも、晴れた日曜は少し早く目が覚める。'],kasen:['END_quit','バットを置いた','河川敷に、もう用はなかった。'],yoru:['END_quit','バットを置いた','深夜のケージの灯りを、もう見に行かなくなった。'],
 salary:['END_quit','野球は、昔話になった','飲み会で一度だけ、あの頃の話をした。'],crew:['END_company','ユニフォームを返した','若手に、いちばん使い込んだバットを譲った。'],indep:['END_indep','独立リーグで現役を終えた','最後の試合も、自分たちで片づけた。'],shakai:['END_company','社会人野球で現役を終えた','会社の仲間が、胴上げしてくれた。']};FADE.kusaZ=FADE.kusa;
/* 最高到達点の格付け。数字が大きいほど上。同じ数字の中では、その人生の通算安打で競う */
const TOPS={};for(const x of `18:END_dendo=メジャー_殿堂入り 17:END_champ=メジャー_世界一 16:ws=メジャー_頂上決戦 15:allstar=メジャー_球宴 14:mlb=メジャー,dfa=メジャー 13:samurai=日本代表 12:title=プロ一軍_タイトル争い 11:ichi=プロ一軍
 10:farm=プロ二軍,minor=米マイナー,riha=プロ二軍 9:ikusei=プロ育成 8:u18=U-18日本代表,indep=独立リーガー,tryout=トライアウト挑戦,kaigai=海外リーグ 7:toshi=都市対抗出場 6:shakai=社会人野球,koshien=夏の全国大会出場,koshienC=夏の全国大会出場,koshienP=夏の全国大会出場,kiseki=夏の全国大会出場,senbatsu=春の全国大会出場
 5:univ=名門大学,usuniv=全米大学リーグ,stateF=州大会決勝 4:chihou=大学野球,crew=社会人クラブ,senmon=野球専門学校,kusaZ=草野球日本一決定戦 3:elite=名門校,usa=アメリカの高校,showcase=アメリカの高校,eliteF=名門校,ouen=名門校,zenkoku=中学全国大会,nanshiki=定時制全国大会,junkou=準硬式,kenchu=県選抜,senbatsuT=地域選抜
 2:chuken=高校野球,public=高校野球,shingaku=高校野球,weak=高校野球,teiji=高校野球,kikoku=高校野球,best8=高校野球,nikai=高校野球,pubE=高校野球,shinE=高校野球,rengo=高校野球,teijiE=高校野球,kusa=草野球
 1:senior=中学野球,club=中学野球,jhs=中学野球,seniorE=中学野球,hoketsu=中学野球,clubE=中学野球,yurei=中学野球,jhsE=中学野球,kitaku=中学野球,mukan=中学野球,juken=中学野球,baito=中学野球,shigoto=中学野球,basscen=中学野球,salary=会社員,kasen=河川敷,yoru=深夜のバッセン 0:kid=少年野球`.split(/\s+/)){const i=x.indexOf(':');for(const y of x.slice(i+1).split(',')){const [k,l]=y.split('=');TOPS[k]=[+x.slice(0,i),l.replace('_',' ')];}}
const topOf=ids=>ids.reduce((a,k)=>TOPS[k]&&(!a||TOPS[k][0]>a[0])?TOPS[k]:a,null);
const STEP=3,/* 社会に出てからは3年ごとに1試合 */RETIRE_AGE=40,GPA=5,GAMES=1,ROWS=3;
const blankPh=()=>({pa:0,ab:0,h:0,tb:0,hr:0,bb:0,k:0});
const blankCar=()=>({bat:null,node:'kid',game:1,gpa:0,ph:blankPh(),gl:[],cnt:{farm:0,ichi:0,mlb:0,indep:0},v:4,age:12,path:[],tot:blankPh(),over:null,endT:'',endX:''});
const loadCar=(b,k)=>{const o=store.get(k,null);/* 強化は1試合に1回。保存を書き換えて盛られていたら試合数まで戻す */if(o&&o.role!=='P'){const n=(o.path||[]).length,c=x=>Math.max(0,Math.min(n,Math.floor(+x)||0));o.um=c(o.um);o.up=Math.min(c(o.up),n-o.um);}return o?Object.assign(b,{v:0,age:0},o,/* 打席を決めた印がない保存は、もう打っていれば今の打席(なければ右)で確定、まだなら選び直し */o.batOK?{}:(o.path||[]).length||o.gpa||(o.ph||{}).pa||o.over?{bat:o.bat||'R',batOK:1}:{bat:null}):b;};
let carB=loadCar(blankCar(),'career');carB.role='B';
const blankPhP=()=>({bf:0,outs:0,k:0,h:0,bb:0,hr:0,r:0,pa:0});
const blankCarP=()=>({role:'P',node:'kid',game:1,gpa:0,pg:null,ph:blankPhP(),gl:[],cnt:{farm:0,ichi:0,mlb:0,indep:0},v:4,age:12,path:[],tot:blankPhP(),over:null,endT:'',endX:''});
let carP=loadCar(blankCarP(),'careerP');carP.role='P';
let car=carB;
const saveCar=()=>store.set(car.role==='P'?'careerP':'career',car);
function resetCar(){if(car.role==='P'){carP=blankCarP();car=carP;}else{if(PF&&carB.over){PF.born++;pfCheck();}else if(PF&&carB.path.length)PF.born++;carB=blankCar();carB.role='B';car=carB;}saveCar();}
/* 旧セーブ(3試合制)の引き継ぎ: 進路と通算成績は残し、途中の試合は最初から */
for(const c of [carB,carP]){if(c.v!==4){if(!NODES[c.node])c.node=c.node==='kabe'?'kitaku':'kid';if(c.v!==2&&c.v!==3){c.game=1;c.gpa=0;c.pg=null;c.gl=[];c.ph=c.role==='P'?blankPhP():blankPh();}c.v=4;c.path=c.path.filter(e=>NODES[e.id]||NODES[Object.keys(NODES).find(k=>NODES[k].n===e.n)]);const old={'大学野球':'univ'};c.path=c.path.map(e=>({...e,id:NODES[e.id]?e.id:old[e.n]||Object.keys(NODES).find(k=>NODES[k].n===e.n)||'kid'}));c.path.forEach((e,i)=>{e.to=(c.path[i+1]||{}).id||(c.over||c.node);e.t=NODES[e.id].next.findIndex(o=>o[0]===e.to);});}if(!c.age)c.age=NODES[c.node].y||26;}
/* 0=上の進路 1=真ん中 2=下の進路。打者: 安打1点+長打の塁打0.6+四球0.45-三振0.1 */
/* 上・真ん中・下を分ける2本の線。点数=安打1+長打の塁打0.6+四球0.45-三振0.1 */
const NEEDS=[[3.1,1.4],[3.3,1.4],[3.6,1.5],[4.5,1.9]],PNEED=[1.4,4.6];
const needOf=()=>NEEDS[NODES[car.node].lv]||NEEDS[1],tierOf=(x,n)=>{let i=0;while(i<n.length&&x<n[i])i++;return i;};
function scoreOf(p){return car.role==='P'?0:p.h+.6*(p.tb-p.h)+.45*p.bb-.1*p.k;}
function gradeOf(p){if(car.role==='P'){const sc=(p.r+p.h*.15+p.bb*.25-p.k*.2)*18/Math.max(6,p.outs)+Math.max(0,9-p.outs)*.3;let i=0;while(i<2&&sc>PNEED[i])i++;return i;}const x=scoreOf(p)+1e-6;return tierOf(x,needOf());}
/* フリー打席で選べる投手: キャリアで一度でも対戦した相手(少年野球で会う3人は最初から) */
let met=store.get('met',null);if(!met){met=['kenta','sakura','ace6'];for(const k of [...car.path.map(e=>e.id),...(car.gpa?[car.node]:[])])if(POOL[k])met.push(...POOL[k].split(' '));met=[...new Set(met)];}
const unlocked=i=>met.includes(DIFF[i].id),meet=id=>{if(!met.includes(id)){met.push(id);store.set('met',met);}};
const pickCLv=()=>{const p=POOL[car.node].split(' ').map(PIX),q=p.filter(i=>i!==G.cLv);const a=q.length?q:p;G.cLv=a[Math.random()*a.length|0];G.introSeen=false;};
if(opt.rv!==1){opt.rv=1;opt.lv=PIX('ichigun');opt.th='night';}
const KD=0.0061,ZC=0.35,SZ={x:.216+.0365,lo:.46-.0365,hi:1.06+.0365};
/* 揚力は回転軸と速度の両方に垂直。球が沈むほど力の向きも一緒に傾き、v^1.4で減衰。抗力係数は低速ほど大きい(ドラッグクライシス) */
function simPitch(R,V,acc){const pts=[];let [x,y,z]=R,[vx,vy,vz]=V;const dt=.001;let t=0;const v0=Math.hypot(vx,vy,vz);
  while(z>-1.4&&t<1.5){pts.push(x,y,z);const s=Math.hypot(vx,vy,vz),kd=KD*(1+.22*Math.max(0,Math.min(1,(38-s)/16))),m=Math.pow(s/v0,1.4);
    const hx=vx/s,hy=vy/s,hz=vz/s,dot=acc[0]*hx+acc[1]*hy;const lx=acc[0]-dot*hx,ly=acc[1]-dot*hy,lz=-dot*hz;
    vx+=(lx*m-kd*s*vx)*dt;vy+=(ly*m-9.8-kd*s*vy)*dt;vz+=(lz*m-kd*s*vz)*dt;x+=vx*dt;y+=vy*dt;z+=vz*dt;t+=dt;}
  return {pts,vEnd:Math.hypot(vx,vy,vz)};}
const RPM={FB:2300,SI:2150,CT:2420,SL:2480,CU:2680,FK:1250,CH:1780},GYRO={FB:.08,SI:.15,CT:.55,SL:1.5,CU:.35,FK:.5,CH:.2};
function spinNow(){if(G.st==='batted'){const la=G.bat?Math.sign(G.bat.b.peak-1.5):1;return {ax:[la,.15,0],rate:190};}const p=G.pitch;if(!p)return {ax:[1,0,0],rate:0};
  const a=p.a||PT[p.k].a,l=Math.hypot(a[0],a[1])||1;return {ax:[-a[1]/l,a[0]/l,-(GYRO[p.k]||0)],rate:RPM[p.k]*Math.PI/30*Math.min(1,.45+p.kmh/270)};}
function crossing(path,zp){const p=path.pts;for(let i=3;i<p.length;i+=3){if(p[i+2]<=zp){const a=p[i-1],b=p[i+2],u=(a-zp)/(a-b);
  return {x:p[i-3]+(p[i]-p[i-3])*u,y:p[i-2]+(p[i+1]-p[i-2])*u,t:(i/3-1+u)/1000}}}return null;}
function ballAt(path,t){const i=Math.max(0,Math.min(path.pts.length/3-1,Math.floor(t*1000)))*3;return [path.pts[i],path.pts[i+1],path.pts[i+2]];}
const gauss=()=>{let u=0,v=0;while(!u)u=Math.random();v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
const rnd=(a,b)=>a+Math.random()*(b-a);
function pickType(){const mix=LV().mix;let r=Math.random()*Object.values(mix).reduce((a,b)=>a+b,0);for(const k in mix){r-=mix[k];if(r<=0)return k}return 'FB';}
function solve(R,v0,acc,tx,ty){let ax=tx,ay=ty,path,c;
  for(let it=0;it<6;it++){const dx=ax-R[0],dy=ay-R[1],dz=0-R[2],L=Math.hypot(dx,dy,dz);
    path=simPitch(R,[v0*dx/L,v0*dy/L,v0*dz/L],acc);c=crossing(path,0);ax+=tx-c.x;ay+=ty-c.y;}return {path,c};}
const BC_TYPES=[['FB','ストレート'],['CU','カーブ'],['SL','スライダー'],['FK','フォーク'],['SI','シュート'],['CH','チェンジアップ'],['CT','カット'],['RND','ランダム']];
const BC_X=[-.17,0,.17],BC_Y=[.98,.74,.5];
function makeMachinePitch(){let k=opt.bcType||'FB';if(k==='RND')k=BC_TYPES[Math.random()*7|0][0];
  let cr=opt.bcCourse??4;if(cr===9)cr=Math.random()*9|0;
  const kmh=opt.spd+gauss()*.6,v0=kmh/3.6,sc=Math.min(1.1,.55+(kmh-80)/160);
  const acc=k==='FB'?[0,1.5+(kmh-80)/80*2]:[PT[k].a[0]*sc,PT[k].a[1]*(PT[k].a[1]<0?1:sc)];
  const tx=BC_X[cr%3]+gauss()*.045,ty=BC_Y[cr/3|0]+gauss()*.045,{path,c}=solve([0,1.62,17.2],v0,acc,tx,ty);
  return {k,name:'マシン:'+PT[k].n,kmh:Math.round(kmh),path,plate:c,cz:crossing(path,ZC),strike:Math.abs(c.x)<=SZ.x&&c.y>=SZ.lo&&c.y<=SZ.hi};}
/* 今日の五打席: 日付・打席・何球目かで乱数の種を決めるので、全員に同じ球が来る(カウントでは変えない) */
function seedR(a){a=Math.imul(a^0x9e3779b9,0x85ebca6b)>>>0;return ()=>{a=a+0x6d2b79f5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};}
function makePitch(){if(G.mode!=='daily')return makePitch0();const R=Math.random;Math.random=seedR(DYC.d*1000+DYC.s.log.length*100+DYC.s.n);try{for(let i=0;i<5;i++)Math.random();const p=makePitch0(),t=LV().tempo;if(t)p.tmp=rnd(...t);return p;}finally{Math.random=R;}}
function makePitch0(){if(G.mode==='bc')return makeMachinePitch();const d=LV(),k=pickType(),T=PT[k],hs=d.lefty?-1:1,ta=(d.brk&&d.brk[k])||T.a,rl=d.rel||[-.45,1.55,1.64];
  let zp=d.zone;if(G.mode==='daily');else if(G.b===3)zp=.78;else if(G.s===2&&G.b<2)zp=.42;else if(G.b>G.s)zp+=.12;
  let tx,ty;if(Math.random()<zp){tx=rnd(-.2,.2);ty=rnd(.5,1.02);}
  else{const brk=k!=='FB'&&k!=='SI'&&k!=='CT';const r=Math.random();
    if(brk&&r<.55){tx=rnd(-.15,.3);ty=rnd(.18,.42);} else if(r<.75){tx=rnd(.3,.48)*(Math.random()<.7?1:-1);ty=rnd(.45,1);} else {tx=rnd(-.2,.25);ty=rnd(1.1,1.3);}}
  tx=tx*hs+gauss()*d.sig;ty+=gauss()*d.sig;
  const kmh=Math.min(d.cap||999,T.v*d.fb/150+gauss()*1.6*d.fb/150),v0=kmh/3.6,acc=[(ta[0]*hs+gauss()*.3)*d.mv,(ta[1]+gauss()*.3)*d.mv];
  const R=[rl[0]*hs*d.sc+gauss()*.02,.25+rl[1]*d.sc+gauss()*.02,18.44-rl[2]*d.sc];let ax=tx,ay=ty,path,c;
  for(let it=0;it<6;it++){const dx=ax-R[0],dy=ay-R[1],dz=0-R[2],L=Math.hypot(dx,dy,dz);
    path=simPitch(R,[v0*dx/L,v0*dy/L,v0*dz/L],acc);c=crossing(path,0);ax+=tx-c.x;ay+=ty-c.y;}
  const cz=crossing(path,ZC);
  return {k,a:acc,name:T.n,kmh:Math.round(kmh),path,plate:c,cz,strike:Math.abs(c.x)<=SZ.x&&c.y>=SZ.lo&&c.y<=SZ.hi};}

/* ---------- batted ball ---------- */
function simBatted(p0,ev,la,sp){const pts=[];let [x,y,z]=p0;const th=la*D2R,ph=sp*D2R;
  let vx=ev*Math.cos(th)*Math.sin(ph),vy=ev*Math.sin(th),vz=ev*Math.cos(th)*Math.cos(ph);
  const evs=[];const dt=1/240,kd=.0056,kl=la>0?.0019:-.0008;let t=0,landed=null,hr=false,wall=false,bounced=false,peak=y,firstBounceT=null;
  while(t<8){pts.push(x,y,z);
    const s=Math.hypot(vx,vy,vz),sh=Math.hypot(vx,vz)||1e-6;
    if(y>0.04||Math.abs(vy)>0.3){vx+=(-kd*s*vx-kl*s*vy*vx/sh)*dt;vz+=(-kd*s*vz-kl*s*vy*vz/sh)*dt;vy+=(-9.8-kd*s*vy+kl*s*sh)*dt;const hk=.0011*s*(sp/45)*Math.max(0,1-Math.abs(sp)/52);vx+=hk*vz*dt;vz-=hk*vx*dt;}
    else{const f=Math.max(0,1-(bounced?3.2:3)*dt/Math.max(sh,.5));vx*=f;vz*=f;vy=0;y=0;}
    x+=vx*dt;y+=vy*dt;z+=vz*dt;t+=dt;peak=Math.max(peak,y);
    if(y<0&&vy<0){if(Math.abs(vy)>1.5)evs.push({t,x,z});if(!landed)landed={x,z,t};if(firstBounceT==null)firstBounceT=t;bounced=true;y=0;vy=-vy*.42;const rt=la<12?.86:.72;vx*=rt;vz*=rt;if(vy<1.2)vy=0;}
    const d=Math.hypot(x,z),a=Math.atan2(x,z)/D2R;
    if(!hr&&!wall&&Math.abs(a)<=45&&d>=fenceD(a)){if(y>4.05&&!bounced){hr=true;}else{wall=true;evs.push({t,x,z,wall:1});const ux=x/d,uz=z/d,vr=vx*ux+vz*uz;vx-=1.3*vr*ux;vz-=1.3*vr*uz;}}
    if(hr&&y<=0)break;if(bounced&&Math.hypot(vx,vz)<.3&&vy===0)break;}
  if(!landed)landed={x,z,t};return {pts,dt,landed,hr,peak,bounceT:firstBounceT??t,ev:evs,kv:ev*3.6,la0:la};}
/* 見せる用: コマの間をなめらかにつなぐ */const bPosL=(b,t)=>{const f=Math.max(0,t/b.dt),i=Math.floor(f),p=bPos(b,i*b.dt+1e-6),q=bPos(b,(i+1)*b.dt+1e-6),u=f-i;return p.map((x,k)=>x+(q[k]-x)*u);};
function bPos(b,t){const n=b.pts.length/3,i=Math.max(0,Math.min(n-1,Math.floor(t/b.dt)))*3;return [b.pts[i],b.pts[i+1],b.pts[i+2]];}
const AIR=[.47,.9],airOf=s=>Math.max(.3,AIR[1]-(1-s)*(AIR[1]-AIR[0])/.28);
const OF_RE=1.15,OF_SP=7,IF_RE=.37,IF_K=.9;
function resolveBatted(b,sp){ // fielding
  const NF=!(G.mode==='daily'&&DYC.d===DAY0);/* 「今日の五打席」の初日だけは、途中で条件が変わらないよう前の守備のまま */
  const foul=Math.abs(sp)>45;const n=b.pts.length/3;let best=null;const mid=NF&&!isPitch()&&Math.abs(sp)<16,shP=mid?sm01((b.kv-92)/40):0,shC=mid&&b.la0<24?sm01((b.kv-125)/25):0;const slowF=isPitch()||G.mode==='bc'?1:LV().slow||1,airF=isPitch()||G.mode==='bc'?1:airOf(slowF);
  for(const f of FIELD){if(foul&&!['C','1B','3B','LF','RF'].includes(f.k))continue;
    for(let i=0;i<n;i++){const t=i*b.dt;if(t<f.re)continue;const x=b.pts[i*3],y=b.pts[i*3+1],z=b.pts[i*3+2];
      if(y>2.6)continue;if(b.hr)continue;
      if(foul){const a=Math.abs(Math.atan2(x,z)/D2R),dd=Math.hypot(x,z),off=dd*Math.sin((a-45)*D2R);if(off>14||z<-6)continue;}
      if(Math.hypot(x,z)>fenceD(Math.max(-45,Math.min(45,Math.atan2(x,z)/D2R)))+0.5)continue;
      /* 子ども・学生は守備範囲が狭い。外野が直接捕れる範囲は「動き出しは遅く、走り出せば速い」形にして、鋭い当たりほど追いつけないようにする
         (一軍で滞空3秒なら約12m、4秒で約19m、5秒で約25m)。落ちたあとの処理は変えない */
      const air=f.d>60&&t<b.bounceT,reach=NF?(air?Math.max(0,t-OF_RE)*OF_SP*Math.max(.6,airF)+.8:f.d>60?(t-f.re)*f.sp*slowF+1.2:f.k==='C'?(t-f.re)*f.sp*slowF+.9:Math.max(0,t-IF_RE)*f.sp*IF_K*slowF+.8):(t-f.re)*f.sp*(air?airF:slowF)+(f.d>60?1.2:.9);
      if(Math.hypot(x-f.x,z-f.z)<=reach*(f.k==='P'?1-.42*shP:f.k==='CF'&&air?1-.46*shC:f.k==='2B'||f.k==='SS'?1-.08*shP:1)){if(!best||t<best.t)best={f,t,x,z,air:t<b.bounceT};break;}}}
  return best;}

/* ---------- audio (procedural, realistic) ---------- */
let AC=null;const AU={key:'',band:0,lastPA:-1,amb:null};
function audio(){if(!AC){try{AC=new (window.AudioContext||window.webkitAudioContext)();auInit();}catch(e){AC=null;}}acWake();}
/* iPhoneは電話や別アプリのあと 'suspended' ではなく 'interrupted' になる。動いていなければ必ず起こす */
function acWake(){if(AC&&AC.state!=='running'&&AC.state!=='closed'&&!document.hidden)try{AC.resume().catch(()=>{});}catch(e){}}
document.addEventListener('visibilitychange',()=>{if(!AC)return;if(document.hidden)try{AC.suspend().catch(()=>{});}catch(e){}else acWake();});
addEventListener('pageshow',acWake);addEventListener('focus',acWake);
for(const k of ['pointerup','touchend','click'])addEventListener(k,acWake,{capture:true,passive:true});/* Safariは指を離した時でないと音の再開を許さない */
function auInit(){const c=AC,sr=c.sampleRate;
  AU.out=c.createGain();AU.out.gain.value=(opt.vol??80)/100;
  const comp=c.createDynamicsCompressor();comp.threshold.value=-16;comp.knee.value=8;comp.ratio.value=4;comp.attack.value=.002;comp.release.value=.18;comp.connect(AU.out);AU.out.connect(c.destination);
  AU.bus=c.createGain();AU.bus.connect(comp);
  AU.rev=c.createConvolver();AU.revG=c.createGain();AU.revG.gain.value=.2;AU.bus.connect(AU.rev);AU.rev.connect(AU.revG);AU.revG.connect(comp);
  AU.slap=c.createDelay(1.5);AU.slap.delayTime.value=.42;const lp=c.createBiquadFilter();lp.type='lowpass';lp.frequency.value=1700;AU.slapG=c.createGain();AU.slapG.gain.value=.14;const fb=c.createGain();fb.gain.value=.2;
  AU.bus.connect(AU.slap);AU.slap.connect(lp);lp.connect(AU.slapG);AU.slapG.connect(comp);lp.connect(fb);fb.connect(AU.slap);
  AU.white=c.createBuffer(1,sr*2,sr);{const d=AU.white.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;}
  AU.pink=c.createBuffer(2,sr*4,sr);for(let ch=0;ch<2;ch++){const d=AU.pink.getChannelData(ch);let b0=0,b1=0,b2=0,b3=0,b4=0,b5=0,b6=0;
    for(let i=0;i<d.length;i++){const w=Math.random()*2-1;b0=.99886*b0+w*.0555179;b1=.99332*b1+w*.0750759;b2=.969*b2+w*.153852;b3=.8665*b3+w*.3104856;b4=.55*b4+w*.5329522;b5=-.7616*b5-w*.016898;d[i]=(b0+b1+b2+b3+b4+b5+b6+w*.5362)*.11;b6=w*.115926;}}
  const loop=(rate,chain,gainNode)=>{const s=c.createBufferSource();s.buffer=AU.pink;s.loop=true;s.playbackRate.value=rate;let n=s;for(const f of chain){n.connect(f);n=f;}n.connect(gainNode);gainNode.connect(AU.bus);s.start();};
  const bq=(t,f,q=.7)=>{const b=c.createBiquadFilter();b.type=t;b.frequency.value=f;b.Q.value=q;return b;};
  AU.amb=c.createGain();AU.amb.gain.value=0;AU.amb.connect(AU.bus);           // crowd murmur
  AU.amb2=c.createGain();AU.amb2.gain.value=0;loop(1.13,[bq('bandpass',1500,.9)],AU.amb2);                          // crowd chatter layer
  AU.wind=c.createGain();AU.wind.gain.value=0;loop(.5,[bq('lowpass',420)],AU.wind);                                 // outdoor wind
  {const o=c.createOscillator();o.type='sawtooth';o.frequency.value=100;AU.hum=c.createGain();AU.hum.gain.value=0;o.connect(bq('lowpass',260)).connect(AU.hum);AU.hum.connect(AU.bus);o.start();}
  bakeVoices();setInterval(auTick,100);}
const AUTH={night:{rev:2.6,wet:.22,slap:.15,crowd:.11,wind:0,hum:0,band:'trumpet'},mlb:{rev:2.8,wet:.24,slap:.15,crowd:.12,wind:0,hum:0,band:'organ'},
 ws:{rev:2.8,wet:.25,slap:.17,crowd:.16,wind:0,hum:0,band:'organ'},day:{rev:1,wet:.07,slap:.05,crowd:.012,wind:.05,hum:0,band:null},
 dayMid:{rev:1.6,wet:.12,slap:.1,crowd:.05,wind:.035,hum:0,band:'brass',bg:.4},koshien:{rev:2.4,wet:.2,slap:.16,crowd:.14,wind:.025,hum:0,band:'brass'},
 nightpark:{rev:1.2,wet:.1,slap:.07,crowd:.004,wind:.03,hum:0,band:null},dusk:{rev:1.3,wet:.1,slap:.06,crowd:.015,wind:.04,hum:0,band:null},duskMid:{rev:1.8,wet:.14,slap:.1,crowd:.05,wind:.025,hum:0,band:null},
 dome:{rev:3.6,wet:.34,slap:.12,crowd:.14,wind:0,hum:0,band:'trumpet'},cage:{rev:.55,wet:.14,slap:0,crowd:0,wind:0,hum:.008,band:null}};
function makeIR(sec){const c=AC,n=Math.max(1,Math.floor(c.sampleRate*sec)),b=c.createBuffer(2,n,c.sampleRate);
  for(let ch=0;ch<2;ch++){const d=b.getChannelData(ch);let lp=0;for(let i=0;i<n;i++){const t=i/n;const a=.12+.8*t;lp+=(Math.random()*2-1-lp)*(1-a*.9);d[i]=lp*Math.pow(1-t,3.2)*(i<c.sampleRate*.012?.2:1);}
    for(let k=0;k<6;k++){const at=Math.floor(c.sampleRate*(.015+Math.random()*.06));if(at<n)d[at]+=(Math.random()-.5)*.8;}}return b;}
function auTheme(key){if(!AC||key===AU.key)return;AU.key=key;const T=AUTH[key]||AUTH.night,t=AC.currentTime;
  try{AU.rev.buffer=makeIR(T.rev);}catch(e){}AU.revG.gain.setTargetAtTime(T.wet,t,.3);AU.slapG.gain.setTargetAtTime(T.slap,t,.3);AU.hum.gain.setTargetAtTime(T.hum,t,.5);}
const AT=perf=>AC.currentTime+Math.max(0,(perf-performance.now())/1000);
function pan(p){if(AC.createStereoPanner){const s=AC.createStereoPanner();s.pan.value=Math.max(-1,Math.min(1,p));return s;}return AC.createGain();}
function nb(when,dur,type,f,q,g,p=0,atk=.001,rate=1){if(!AC)return;const s=AC.createBufferSource();s.buffer=AU.white;s.playbackRate.value=rate;const b=AC.createBiquadFilter();b.type=type;b.frequency.value=f;b.Q.value=q;
  const e=AC.createGain();e.gain.setValueAtTime(0,when);e.gain.linearRampToValueAtTime(g,when+atk);e.gain.exponentialRampToValueAtTime(.0001,when+atk+dur);
  s.connect(b).connect(e).connect(pan(p)).connect(AU.bus);s.start(when,Math.random()*1.5);s.stop(when+atk+dur+.05);return {b,e};}
function tone(when,f0,f1,dur,g,type='sine',p=0,atk=.001){if(!AC)return;const o=AC.createOscillator();o.type=type;o.frequency.setValueAtTime(f0,when);if(f1!==f0)o.frequency.exponentialRampToValueAtTime(f1,when+dur);
  const e=AC.createGain();e.gain.setValueAtTime(0,when);e.gain.linearRampToValueAtTime(g,when+atk);e.gain.exponentialRampToValueAtTime(.0001,when+atk+dur);o.connect(e).connect(pan(p)).connect(AU.bus);o.start(when);o.stop(when+atk+dur+.05);}
const jit=v=>v*(1+(Math.random()-.5)*.06);
/* ---- 音の素材をその場で合成して貯めておく ---- */
function mkBuf(sec,fn,sr=AC.sampleRate){const n=Math.floor(sec*sr),b=AC.createBuffer(1,n,sr);fn(b.getChannelData(0),sr,n);return b;}
function playBuf(b,when,g,p=0,rate=1,dest){const s=AC.createBufferSource();s.buffer=b;s.playbackRate.value=rate;const e=AC.createGain();e.gain.value=g;s.connect(e).connect(pan(p)).connect(dest||AU.bus);s.start(Math.max(AC.currentTime,when));return {s,e};}
/* 木製バット:曲げ振動の固有モード(165/530/1080/1780Hz…)を打点に応じて励起。芯なら低いモードがほぼ鳴らず、乾いた高い音だけになる */
const HIT={
 sweet:{len:.42,M:[[172,.018,.26],[548,.015,.45],[1130,.0135,.80],[1860,.0115,1.0],[2740,.0090,.95],[3900,.0062,.70],[5400,.0040,.45]],click:[2.4,.0009],body:[.40,.008,.24],drv:.95,vol:1,echo:.12},
 jam:{len:.40,M:[[165,.034,.36],[292,.030,.60],[468,.024,1.0],[705,.014,.78],[1080,.007,.34]],click:[.45,.0020],body:[1.0,.013,.09],drv:.8,vol:.82,echo:.035,buzz:1},
 end:{len:.30,M:[[640,.011,.45],[1180,.0095,.90],[1960,.0070,.70],[3000,.0035,.30]],click:[.8,.0018],body:[.9,.0065,.18],drv:.9,vol:.60,echo:.04},
 tip:{len:.20,M:[[2600,.0060,.40],[3700,.0050,.45],[5200,.0035,.30]],click:[.55,.0075],body:[.3,.006,.45],drv:.9,vol:.45,echo:.02}};
function hitWave(kind,pw,sr,rnd=Math.random){const H=HIT[kind],n=Math.round(H.len*sr),d=new Float32Array(n),j=H.M.map(([f,t,a])=>[f*(1+(rnd()-.5)*.03),t*(.9+.2*pw),a*(f>1500?.55+.45*pw:1)]);let hp=0,pv=0,lp=0,l2=0;
  for(let i=0;i<n;i++){const t=i/sr,w=rnd()*2-1;let y=0;for(const [f,tau,a] of j)if(t<tau*9)y+=a*Math.sin(6.28318*f*t+.12)*Math.exp(-t/tau);
    hp=.74*(hp+w-pv);pv=w;lp+=(w-lp)*H.body[2];l2+=(lp-l2)*.5;y+=hp*H.click[0]*Math.exp(-t/H.click[1])+l2*H.body[0]*2.4*Math.exp(-t/H.body[1]);
    if(H.buzz)y+=.30*Math.sin(6.28318*196*t)*Math.sin(6.28318*27*t)**2*Math.exp(-t/.055);/* 手に残るしびれ */
    d[i]=Math.tanh(y*H.drv*(.75+.25*pw))*Math.min(1,t/.00012)*(t>H.len-.03?(H.len-t)/.03:1);}
  /* 球場の壁から返る小さなこだま */let q=0;const e=Math.round(.105*sr);for(let i=n-1;i>=e;i--){d[i]+=d[i-e]*H.echo;}
  let m=0;for(const x of d)m=Math.max(m,Math.abs(x));for(let i=0;i<n;i++)d[i]*=H.vol/m;return d;}
const HB={};function hitBake(k){if(!AC)return null;const a=HB[k]||(HB[k]=[]);if(a.length<3)a.push(mkBuf(HIT[k].len,(d,sr)=>{const w=hitWave(k,1,sr);d.set(w.subarray(0,d.length));}));return a[Math.floor(Math.random()*a.length)];}
/* 待ち時間のうちに1つずつ作っておき、当たった瞬間に計算しない */function hitWarm(){if(!AC)return;for(const k in HIT)if((HB[k]||[]).length<2){hitBake(k);return;}}
/* 打球を一番弱くした理由の音を鳴らす。大きさは打球の速さで決まる */
function auCrack(kind,q,ev){if(!AC)return;const b=hitBake(HIT[kind]?kind:'sweet');playBuf(b,AC.currentTime+.001,Math.max(kind==='tip'?.7:.38,Math.min(1.3,Math.pow((ev||30)/46,1.25)))*1.2);}
function auCrackOld(kind,q,ev){if(!AC)return;const L=Math.min(1.5,.5+(ev||30)/58),off={sweet:.12*(1-q)+.03,jam:1,end:.8,tip:.3}[kind]??.3,hard=kind==='tip'?.35:Math.min(1,(ev||30)/45);
  const M=[[165,.030,1.25*off],[530,.017,1.1*off+.05],[1080,.0105,.55*off+.42],[1780,.0072,.62],[2650,.0048,.55*hard],[3720,.0033,.45*hard],[5200,.0022,.32*hard]].map(([f,d,a])=>[f*(1+(Math.random()-.5)*.03),d*(kind==='jam'?1.25:1),a,Math.random()*.5]);
  const b=mkBuf(.32,(d,sr,n)=>{let hp=0,pv=0,lp=0;for(let i=0;i<n;i++){const t=i/sr;let y=0;for(const [f,tau,a,ph] of M)if(t<tau*9)y+=a*Math.sin(6.2832*f*t+ph*.2)*Math.exp(-t/tau);
      const w=Math.random()*2-1;hp=.72*(hp+w-pv);pv=w;lp+=(w-lp)*.16;y+=hp*Math.exp(-t/.0011)*2.1*hard+lp*Math.exp(-t/.006)*1.1+lp*Math.exp(-t/.030)*.22;y*=Math.min(1,t/.00012);d[i]=Math.tanh(y*(1.25+.9*hard))*.95;}});
  const w=AC.currentTime+.001;playBuf(b,w,(kind==='tip'?.6:1.15)*L);if(kind==='jam')nb(w+.002,.05,'lowpass',420,.7,.5);}
/* ミット:革の破裂音+ポケットの空洞共鳴+手首の低い衝撃 */
function auMitt(kmh){if(!AC)return;const k=((kmh||120)/150)**2,g=Math.min(1.5,.4+k*.95),f1=jit(255),f2=jit(640),f3=jit(1240);
  const b=mkBuf(.4,(d,sr,n)=>{let lp=0,l2=0,hp=0,pv=0;for(let i=0;i<n;i++){const t=i/sr,w=Math.random()*2-1;lp+=(w-lp)*.22;l2+=(lp-l2)*.09;hp=.8*(hp+w-pv);pv=w;const t2=Math.max(0,t-.0026);
      let y=hp*Math.exp(-t/.0016)*1.5+(t2>0?hp*Math.exp(-t2/.0022)*.9:0)+lp*Math.exp(-t/.010)*2.1+l2*Math.exp(-t/.045)*1.6+Math.sin(6.2832*f1*t)*Math.exp(-t/.016)*.85+Math.sin(6.2832*f2*t)*Math.exp(-t/.009)*.75+Math.sin(6.2832*f3*t)*Math.exp(-t/.005)*.4+Math.sin(6.2832*(92*t-40*t*t))*Math.exp(-t/.035)*.7;d[i]=Math.tanh(y*(1+k))*.95;}});
  playBuf(b,AC.currentTime,g,.05);}
/* 踏み込み(18m先なので約50ms遅れて届く) */
function auStep(){if(!AC)return;const w=AC.currentTime+(isPitch()?.012:.052),g=isPitch()?.5:.13;nb(w,.07,'lowpass',240,.8,g);nb(w+.01,.16,'bandpass',1900,.6,g*.28,0,.02);}
/* 観客: 人の声を合成すると不気味になるので使わない。ざわめき・歓声は「音程のない帯域ノイズの重ね」、盛り上がりは拍手・太鼓・ブラスで作る */
function bpNoise(d,sr,n,f,q,env,g){const w0=6.2832*f/sr,al=Math.sin(w0)/(2*q),a0=1+al,b0=al/a0,a1=-2*Math.cos(w0)/a0,a2=(1-al)/a0;let x1=0,x2=0,y1=0,y2=0;for(let i=0;i<n;i++){const x=Math.random()*2-1,y=b0*(x-x2)-a1*y1-a2*y2;x2=x1;x1=x;y2=y1;y1=y;d[i]+=y*env(i/n,i)*g;}}
function bakeVoices(){const sr=22050,job=[];AU.v={};const rr=(a,b)=>a+Math.random()*(b-a);
  const mk=(name,sec,N,layer,loop)=>{const b=AC.createBuffer(2,Math.floor(sec*sr),sr),tail=loop?Math.floor(.8*sr):0,n=b.length+tail,C=[new Float32Array(n),new Float32Array(n)];
    for(let k=0;k<N;k++)job.push(()=>{const o=layer(k);bpNoise(C[k%2],sr,n,o.f,o.q,o.env,o.g);});
    job.push(()=>{let m=0;C.forEach((S,c)=>{const d=b.getChannelData(c),O=C[1-c];for(let i=0;i<b.length;i++){let x=S[i]+O[i]*.35;if(loop&&i<tail){const u=i/tail;x=x*Math.sqrt(u)+(S[b.length+i]+O[b.length+i]*.35)*Math.sqrt(1-u);}d[i]=x;m+=x*x;}});const k=.15/Math.sqrt(m/(2*b.length)+1e-9);for(let c=0;c<2;c++){const d=b.getChannelData(c);for(let i=0;i<b.length;i++)d[i]=Math.tanh(d[i]*k);}
      AU.v[name]=b;if(loop){const s=AC.createBufferSource();s.buffer=b;s.loop=true;s.connect(AU.amb);s.start();}});};
  const wob=(sp,dep)=>{let v=1,t=1,nx=0;return i=>{if(i>=nx){t=1-dep+Math.random()*dep*2;nx=i+sr*rr(.5,1.5)/sp;}v+=(t-v)*.0009*sp;return v;};};
  mk('babble',7,18,k=>{const w=wob(2.2,.45);return {f:rr(380,1900),q:rr(.6,1.2),g:rr(.5,1),env:(u,i)=>w(i)};},true);
  mk('cheer',4.6,26,k=>{const on=rr(0,.05),h=rr(.35,.8),w=wob(3,.3);return {f:rr(700,3000),q:rr(.6,1.1),g:rr(.5,1),env:(u,i)=>(u<on?0:Math.min(1,(u-on)*16)*Math.exp(-Math.max(0,u-h)*5))*w(i)};});
  mk('ooh',1.5,14,k=>{const on=rr(0,.05);return {f:rr(600,1700),q:rr(.7,1.2),g:rr(.5,1),env:u=>u<on?0:Math.min(1,(u-on)*12)*Math.exp(-Math.max(0,u-.25)*5)};});
  job.push(()=>{const b=AC.createBuffer(2,sr*4,sr);for(let c=0;c<2;c++){const d=b.getChannelData(c);for(let k=0;k<1700;k++){const at=(Math.random()**1.25*3.8*sr)|0,g=(.2+Math.random()*.8)*Math.min(1,at/sr*4)*(1-at/sr/4.1),f=900+Math.random()*1700,q=Math.exp(-3.14*900/sr),c1=2*q*Math.cos(6.28*f/sr);let a=0,e=0;for(let i=0;i<330&&at+i<d.length;i++){const x=(Math.random()*2-1)*Math.exp(-i/45)+c1*a-q*q*e;e=a;a=x;d[at+i]+=x*g*.13;}}}AU.v.clap=b;});
  const run=()=>{const t=performance.now();while(job.length&&performance.now()-t<5)job.shift()();if(job.length)setTimeout(run,12);};run();}
/* swing whoosh: band sweeps up to contact, pans left→right */
function auWhoosh(sw,strength){if(!AC)return;const t0=AT(sw.t0),tc=AT(sw.tc),d=Math.max(.06,tc-t0);const s=AC.createBufferSource();s.buffer=AU.white;
  const b=AC.createBiquadFilter();b.type='bandpass';b.Q.value=1.6;b.frequency.setValueAtTime(300,t0);b.frequency.exponentialRampToValueAtTime(1500+strength*900,tc);b.frequency.exponentialRampToValueAtTime(420,tc+d*1.3);
  const e=AC.createGain();const g=.32+strength*.35;e.gain.setValueAtTime(0,t0);e.gain.linearRampToValueAtTime(g*.25,t0+d*.4);e.gain.linearRampToValueAtTime(g,tc);e.gain.exponentialRampToValueAtTime(.0001,tc+d*1.4);
  const p=pan(-.6);if(p.pan){p.pan.setValueAtTime(-.6,t0);p.pan.linearRampToValueAtTime(.7,tc+d*.8);}
  s.connect(b).connect(e).connect(p).connect(AU.bus);s.start(t0,Math.random());s.stop(tc+d*1.6);}
/* ball passing / machine */
function auBallPass(perf,kmh){if(!AC)return;const w=AT(perf),g=Math.min(.35,((kmh||120)/150)**3*.22);nb(w,.07,'highpass',2800,.6,g,.25,.025);}
function auMachine(relPerf){if(!AC)return;const t=AC.currentTime,r=AT(relPerf);tone(t,55,95,Math.max(.2,r-t),.05,'sawtooth',0,.3);tone(t,110,190,Math.max(.2,r-t),.025,'square',0,.3);
  nb(r,.09,'lowpass',420,.7,.7);tone(r,120,55,.08,.5);nb(r,.25,'bandpass',900,.8,.12,0,.01);}
function auNet(perf){if(!AC)return;const w=AT(perf);for(let i=0;i<7;i++)nb(w+i*.028+Math.random()*.01,.05,'highpass',1800+Math.random()*1500,.8,.22*(1-i/8),(Math.random()-.5)*.4);nb(w,.18,'bandpass',600,.6,.25);}
/* distant ball events — speed of sound delay & air absorption */
function auFar(perf,x,z,kind){if(!AC)return;const d=Math.hypot(x,z+1.5),w=AT(perf)+d/343,g=1/(1+d/14),lpF=Math.max(700,6000*Math.exp(-d/70)),p=Math.max(-.8,Math.min(.8,x/Math.max(8,d)));
  if(kind==='glove'){nb(w,.03,'bandpass',Math.min(lpF,1500),.9,.7*g,p);tone(w,150,70,.07,.5*g,'sine',p);}
  else if(kind==='bounce'){tone(w,95,60,.08,.45*g,'sine',p);nb(w,.04,'lowpass',lpF*.4,.7,.35*g,p);}
  else if(kind==='wall'){tone(w,80,45,.16,.9*g,'sine',p);nb(w,.1,'lowpass',500,.7,.6*g,p);}}
function auBatted(bat){if(!AC||!bat)return;const b=bat.b,t0=bat.t0,w=t=>bat.ff?ffWarp(t):t;
  (b.ev||[]).forEach(e=>{if(e.t>(bat.fld?bat.fld.t:9))return;auFar(t0+w(e.t)*1000,e.x,e.z,e.wall?'wall':'bounce');});
  if(bat.fld)auFar(t0+w(bat.fld.t)*1000,bat.fld.x,bat.fld.z,'glove');
  if(bat.tNet!=null)auNet(t0+bat.tNet*1000);}
/* crowd reactions */
function crowdLvl(){const T=AUTH[AU.key]||AUTH.night;return T.crowd;}
function swell(when,dur,f,g,rise=.25,fall=1.2){if(!AC||g<=0)return;const s=AC.createBufferSource();s.buffer=AU.pink;s.loop=true;const b=AC.createBiquadFilter();b.type='bandpass';b.frequency.value=f;b.Q.value=.6;
  const e=AC.createGain();e.gain.setValueAtTime(0,when);e.gain.linearRampToValueAtTime(g,when+rise);e.gain.setValueAtTime(g,when+rise+dur);e.gain.exponentialRampToValueAtTime(.0001,when+rise+dur+fall);
  s.connect(b).connect(e).connect(AU.bus);s.start(when,Math.random()*3);s.stop(when+rise+dur+fall+.1);}
function claps(when,dur,n,g){if(!AC||g<=0)return;for(let i=0;i<n;i++){const w=when+Math.random()*dur;nb(w,.018,'bandpass',900+Math.random()*1400,1.2,g*(.5+Math.random()*.5),(Math.random()-.5)*1.4);}}
function whistles(when,n,g){for(let i=0;i<n;i++){const w=when+Math.random()*1.8,f=2200+Math.random()*1400;tone(w,f,f*(1+Math.random()*.25),.25+Math.random()*.3,g*.15,'sine',(Math.random()-.5)*1.2,.03);}}
function auCrowd(type,amt=1){if(!AC)return;const c=crowdLvl();if(c<=0)return;const t=AC.currentTime+.18,k=c/.12,V=AU.v||{};const vp=(n,g,d=0,r=1)=>{if(V[n])playBuf(V[n],t+d,g*k,0,r*(1+(Math.random()-.5)*.04));};
  if(type==='ooh')vp('ooh',.9*amt);
  else if(type==='hr'){vp('cheer',1.9);vp('cheer',1.4,.5,.93);vp('cheer',1,1.7,1.05);vp('clap',1.3,.4);vp('clap',1.1,2.6,.9);whistles(t+.6,Math.round(5*k),k*.6);}
  else if(type==='hit'){vp('cheer',1.5,0,1.04);vp('clap',1,.3);}
  else if(type==='out'){vp('ooh',.45);vp('clap',.5,.4);}
  else if(type==='k'){vp('ooh',.6);vp('clap',.35,.5);}
  else if(type==='bb'){vp('clap',.75,.1);vp('ooh',.4);}
  else if(type==='foul')vp('ooh',.45);}
function auUmp(text){try{if(!window.speechSynthesis||G.mode==='bc')return;const u=new SpeechSynthesisUtterance(text);u.lang='ja-JP';u.rate=1.25;u.pitch=1;u.volume=.85*((opt.vol??80)/100);speechSynthesis.cancel();speechSynthesis.speak(u);}catch(e){}}
/* cheering bands */
/* 応援: 明るい長調の8小節。太鼓とメガホンの手拍子つき */
const BRASS=[72,null,72,72,76,null,79,null,81,null,79,76,79,null,null,null,77,null,77,77,81,null,84,null,83,null,81,79,76,null,null,null,72,null,72,72,76,null,79,null,84,null,83,81,79,null,76,null,77,81,79,77,76,null,74,null,72,null,72,72,72,null,null,null];
const DRUM=[1,0,0,1,1,0,1,0,1,0,0,1,1,0,1,1],CLAPS=[0,0,1,0,0,0,1,0,0,0,1,0,1,1,1,0];
function horn(when,m,dur,g,type){const f=440*Math.pow(2,(m-69)/12),org=type==='organ';const lf=AC.createBiquadFilter();lf.type='lowpass';lf.Q.value=.4;lf.frequency.setValueAtTime(org?2800:1100,when);lf.frequency.linearRampToValueAtTime(org?2800:2600,when+.03);lf.frequency.linearRampToValueAtTime(org?2800:1700,when+dur);lf.connect(pan(.3)).connect(AU.bus);
  for(let i=0;i<(org?2:3);i++){const w=when+(org?0:i*.004),o=AC.createOscillator(),e=AC.createGain();o.type=org?'sine':i===2?'square':'sawtooth';o.frequency.value=f*(org?i+1:[1,1.0025,.5][i]);
    const a=g*(org?1:[.55,.5,.28][i]);e.gain.setValueAtTime(0,w);e.gain.linearRampToValueAtTime(a,w+.018);e.gain.setValueAtTime(a*.8,w+dur*.7);e.gain.linearRampToValueAtTime(0,w+dur);o.connect(e).connect(lf);o.start(w);o.stop(w+dur+.05);}}
function drum(when,g){tone(when,95,48,.18,g,'sine',.3);nb(when,.05,'lowpass',900,.7,g*.4,.3);}
function auTick(){if(!AC)return;const t=AC.currentTime,T=AUTH[AU.key]||AUTH.night,live=G.st!=='title';
  const mod=.8+.4*Math.random();AU.amb.gain.setTargetAtTime(T.crowd*2.4*(live?1:.45)*mod,t,.6);AU.amb2.gain.setTargetAtTime(T.crowd*.35*(live?1:.4)*(.6+.8*Math.random()),t,.4);
  AU.wind.gain.setTargetAtTime(T.wind*(.6+.8*Math.random()),t,1.2);
  if(!live||G.mode==='bc'||!T.band){AU.band=0;return;}
  if(T.band==='organ'){const pk=G.mode==='career'?car.tot.pa:stats.pa;if(G.st==='ready'&&G.b===0&&G.s===0&&AU.lastPA!==pk){AU.lastPA=pk;const w=t+.1,ns=[67,72,76,79,null,76,79];ns.forEach((m,i)=>m&&horn(w+i*.17,m,i===6?.6:.15,.05,'organ'));}return;}
  if(!AU.band||AU.band<t)AU.band=t+.05;const beat=60/148/2,bg=T.bg||1;
  while(AU.band<t+.35){const i=Math.round(AU.band/beat);const m=BRASS[i%BRASS.length];const g=(T.band==='brass'?.042:.034)*bg;
    if(m)horn(AU.band,m,beat*.85,g,'brass');if(T.band==='brass'&&m)horn(AU.band,m-5,beat*.85,g*.35,'brass');if(DRUM[i%16])drum(AU.band,.12*bg);if(CLAPS[i%16])for(let c=0;c<5;c++)nb(AU.band+c*.005+Math.random()*.006,.03,'bandpass',1300+Math.random()*900,1.1,.05*bg,(Math.random()-.5)*1.2);AU.band+=beat;}}
const sMitt=()=>auMitt(G.pitch&&G.pitch.kmh);
const sCrack=q=>auCrack('tip',q,25);
const sWhoosh=()=>{};

/* ---------- game state ---------- */
const G={cLv:0,mode:'game',bc:null,st:'title',b:0,s:0,paN:stats.pa+1,pitch:null,tW:0,tRel:0,swing:null,bat:null,res:null,tRes:0,tEnd:0,fielder:null};
const SWING=150;
const rankOf=v=>v<20?'G':v<35?'F':v<50?'E':v<65?'D':v<80?'C':v<95?'B':v<115?'A':v<135?'S':'SS';
/* 打者の基本はミートC(72)・パワーB(80)。キャリアでは進路が決まるたびにどちらかを1つ伸ばせる(1つの人生で最大12回。画面では数字を出さずゲージで見せる)。
   効きは1回ごとに ミート=芯からのズレが2%縮む / パワー=打球が約0.13%速い。どちらに15回全部振っても、上の道へ進む率は約10ポイント増にそろえてある
   (パワーを表示どおりに効かせると本塁打が2倍以上になって壊れる) */
const BAT_MEET=72,BAT_POW=80,UP=2,UP_MEET=.02,UP_POW=.4;
const abil=()=>({m:BAT_MEET+UP*(car.um||0),p:BAT_POW+UP*(car.up||0)});
function plStats(){if(isPitch()){const B=BL();return {batV:B.batV,mul:B.mul,K:B.K,ms:150,mu:0};}const c=G.mode==='career';return {batV:33,mul:.85+.003*(BAT_POW+(c?UP_POW*(car.up||0):0)),K:2.3+.009*BAT_MEET,sz:c?1-UP_MEET*(car.um||0):1,ms:150,mu:0};}
const BC_N=30,BC_GAP=3000,BC_REST=450; /* マシンの発射間隔(ms)/結果のあと次の動作に移るまで */
function bcNew(){G.fly=[];G.tRel=0;G.pitch=null;$('bcMsg').classList.remove('on');G.bc={n:0,hit:0,hr:0,foul:0,miss:0,best:0};}
function bcRecord(kind,ev){const c=G.bc;c.n++;if(kind==='hr'){c.hr++;c.hit++;}else if(kind==='hit')c.hit++;else if(kind==='foul')c.foul++;else if(kind==='miss')c.miss++;
  if(ev)c.best=Math.max(c.best,Math.round(ev*3.6));updBoard();}
function updBoard(){const P5=$('pas');const dy=G.mode==='daily',nPA=dy?DYC.s.log.length:car.gpa;P5.hidden=G.mode!=='career'&&!dy;if(!P5.hidden){const L=dy?DYC.s.det:(car.gl[0]||{}).det||[];P5.innerHTML=[0,1,2,3,4].map(i=>`<i class="${i<nPA?['o','h','r'][L[i]?L[i].r:0]:i===nPA?'now':''}"></i>`).join('');P5.setAttribute('aria-label',`${Math.min(GPA,nPA+1)}打席目`);}$('board').classList.toggle('bc',G.mode==='bc'||G.mode==='sko');
  if(G.mode==='sko'){const S=G.sko;$('paTxt').textContent=`ストラックアウト ・ 残り${S.left}球 ・ ${S.n}枚`;return;}
  if(isPitch()){const g=G.pg;document.querySelectorAll('.dot.b').forEach((d,i)=>d.classList.toggle('on',i<G.b));document.querySelectorAll('.dot.s').forEach((d,i)=>d.classList.toggle('on',i<G.s));
    const head=G.mode==='pcareer'?`${NODES[car.node].n} `:'';$('paTxt').textContent=`${head}${Math.min(g.inn,G.mode==='pcareer'?PINN:99)}回 ${g.outs}アウト ${basesStr(g.bases)} ・ vs ${BL().n} ・ 失点${g.rG} ・ ${g.pc}球`;return;}
  $('paTxt').textContent='';
  if(G.mode==='bc'){$('paTxt').textContent=`残り${BC_N-G.bc.n}球`;return;}document.querySelectorAll('.dot.b').forEach((d,i)=>d.classList.toggle('on',i<G.b));
  document.querySelectorAll('.dot.s').forEach((d,i)=>d.classList.toggle('on',i<G.s));
  }
let msgT=0;function bcMsg(big,cls,sub){const m=$('bcMsg');m.textContent=big;m.className='hud on '+cls;if(sub){const x=document.createElement('small');x.textContent=sub;m.append(x);}clearTimeout(msgT);msgT=setTimeout(()=>m.classList.remove('on'),2200);}
function banner(big,cls,sub='',ana=''){if(G.mode==='bc'&&G.st!=='bcEnd'){bcMsg(big,cls==='hr'?'hr':sub?'':'miss',opt.ana&&ana?ana.split(' / ').slice(0,2).join(' / '):sub);return;}if(isPitch()&&G.mode!=='sko'){cls={hr:'k',hit:'k',k:'hr',out:'hit'}[cls]||cls;if(G.innMsg){sub=G.innMsg+(sub?' ・ '+sub:'');G.innMsg='';}ana='';}const e=$('bBig');e.textContent=big;e.className='big '+cls;$('bSub').textContent=sub;$('bAna').textContent=opt.ana?ana:'';$('banner').classList.add('on');}
function hideBanner(){$('banner').classList.remove('on');}
function nextPitch(){sideUI();if((G.mad||G.flip&&G.flip.w0)&&!G.carPending){const c=$('cutB');c.classList.remove('on');void c.offsetWidth;c.classList.add('on');}G.flip=G.mad=null;G.madOK=false;if(G.mode==='bc'&&G.bc.n>=BC_N){bcFinish();return;}if(G.mode==='daily'&&dyNext())return;
  if((G.mode==='career'||G.mode==='pcareer')&&G.carPending){const r=G.carPending;G.carPending=null;careerResult(r);return;}
  if(isPitch()){if(G.mode==='sko'&&(G.sko.left<=0||G.sko.n>=9)){skoFinish();return;}
    if(G.pitch)PG.lastV=G.pitch.kmh;G.st='paim';G.pitch=null;G.swing=null;G.bat=null;G.res=null;G.fielder=null;STANCE.x=0;STANCE.y=.8;
    FIELD.forEach(f=>{f.cx=f.x;f.cz=f.z});hideBanner();$('gun').classList.remove('on');$('mini').classList.remove('on');updBoard();renderPTypes();return;}
  if(G.swapP){G.swapP=false;pickCLv();updBoard();}if(G.mode==='career')meet(LV().id);
  const T0=performance.now();G.st='ready';G.tW=G.mode==='bc'?Math.max(T0+(G.pitch?60:1200),(G.tRel||0)+BC_GAP-1000):T0+rnd(700,1900);
  if(G.mode!=='bc'&&LV().intro&&!G.introSeen){G.introSeen=true;G.introA=T0;G.introB=T0+(LV().tempo?/weird|snake/.test(LV().form)?4200:3600:3200);G.tW=G.introB+1100;const [n,t]=LV().intro;$('intro').children[0].textContent=n;$('intro').children[1].textContent=t;$('intro').classList.add('on');document.body.classList.add('cut');}G.pitch=makePitch();G.swing=null;G.flip=null;G.bat=null;G.res=null;G.fielder=null;
  FIELD.forEach(f=>{f.cx=f.x;f.cz=f.z});hideBanner();$('mini').classList.remove('on');}
function endPA(kind,label,isHit,bases){if(isPitch()){pitchPA(kind,label,isHit,bases);return;}pfPA(kind,isHit,bases);
  if(G.mode==='daily'){dyPA(kind,label,isHit,bases);return;}
  if(G.mode==='career'){for(const p of [car.ph,car.tot]){p.pa++;if(kind!=='bb')p.ab++;if(kind==='k')p.k++;if(kind==='bb')p.bb++;if(isHit){p.h++;p.tb+=bases;if(bases===4)p.hr++;}}
    const gl=car.gl[car.game-1]||(car.gl[car.game-1]={ab:0,h:0,bb:0,hr:0,log:[]});if(kind!=='bb')gl.ab++;if(kind==='bb')gl.bb++;if(isHit){gl.h++;if(bases===4)gl.hr++;}gl.log.push(label);const rr=bases===4?2:isHit||kind==='bb'?1:0;(gl.det=gl.det||[]).push({r:rr,vs:LV().n,...(kind==='bb'||kind==='k'?{}:G.paHit||{})});G.paHit=null;
    car.gpa++;car.l5=[...(car.l5||[]),bases===4?2:isHit||kind==='bb'?1:0].slice(-5);if(car.gpa>=GPA)G.carPending=car.game>=GAMES?'phase':'game';
    saveCar();G.b=0;G.s=0;if(car.gpa===3)G.swapP=true;return;}
  stats.pa++;if(kind!=='bb')stats.ab++;if(kind==='k')stats.k++;if(kind==='bb')stats.bb++;
  if(isHit){stats.h++;if(bases===2)stats.d2++;if(bases===3)stats.d3++;if(bases===4)stats.hr++;}
  stats.log.unshift({l:label,p:`${G.pitch.kmh} ${G.pitch.name}`});stats.log=stats.log.slice(0,30);store.set('stats',stats);
  G.paN=stats.pa+1;G.b=0;G.s=0;}
function showGun(){$('gunV').innerHTML=G.pitch.kmh+'<small>km/h</small>';$('gunT').textContent=G.pitch.name.replace('マシン:','');$('gun').classList.add('on');}
function whyText(sw){if(sw.dt==null)return '投げる前に振った';const w=sw.why;
  if(!w){/* 空振り: いちばん大きく外れたもの */const t=sw.tol;if(!t)return '';const P=G.pitch,c=[[Math.abs(sw.dt)/t.TT,sw.dt<0?'泳がされた':'差し込まれた',0],[Math.abs(sw.ey)/t.TY,sw.ey>0?'ボールの上を振った':'ボールの下を振った',1],[sw.ex>0?sw.ex/t.TXo:-sw.ex/t.TXi,sw.ex>0?'外に逃げられた':'内側を突かれた',1]].sort((a,b)=>b[0]-a[0])[0];return c[2]&&P&&!P.strike?'ボール球を振らされた':c[1];}
  if(w.hr)return '';const {dt,ex,ey,fx,fy,hit}=w;/* 打球音と同じ理由。場所のずれが無いときだけタイミングを言う */
  const c=[ex<=-.25&&[fx,'根元で詰まった'],ex>=.15&&[fx,'バットの先に当たった'],ey<=-.10&&[fy,'ボールの下をこすった'],ey>=.045&&[fy,'ボールの上を叩いた']].filter(Boolean).sort((a,b)=>a[0]-b[0])[0];
  return c?c[1]:Math.abs(dt)<.028?'芯でとらえた':dt<0?(hit?'うまく引っ張った':'泳がされた'):hit?'うまく流した':'差し込まれた';}
function anaText(sw){if(!sw||isPitch())return '';if(G.mode!=='bc')return whyText(sw);if(sw.dt==null)return '';const ms=Math.round(sw.dt*1000),cm=(sw.ey*100);
  const tm=Math.abs(ms)<6?'タイミング ドンピシャ':`タイミング ${Math.abs(ms)}ms ${ms>0?'遅い':'早い'}`;
  const ht=Math.abs(cm)<0.8?'高さ ぴったり':`バットがボールの${Math.abs(cm).toFixed(1)}cm${cm>0?'上':'下'}`;
  let hz='';if(sw.tol&&sw.ex>sw.tol.TXo)hz=' / ボールがバットの先より外';else if(sw.tol&&sw.ex<-sw.tol.TXi)hz=' / ボールが内側すぎ(詰まり)';return tm+' / '+ht+hz;}

function bcFinish(){const c=G.bc;G.st='bcEnd';G.tEnd=performance.now()+800;
  banner(`${BC_N}球終了`,'hit',`安打性 ${c.hit} ・ ホームラン ${c.hr} ・ 空振り ${c.miss} ・ 最速打球 ${c.best||'—'}km/h`,'');
  $('bAna').textContent='タップでもう1ゲーム';}
function callPitch(){ // no swing or whiff
  const P=G.pitch,sw=G.swing;let big,cls='out',sub='';
  if(G.mode==='bc'){bcRecord(sw?'miss':'look');banner(sw?'空振り':'見送り',sw?'k':'out','',sw?anaText(sw):'');G.st='result';G.tEnd=performance.now()+BC_REST;return;}
  if(sw){G.s++;big='空振り';sub='';}
  else if(P.strike){G.s++;big='ストライク';if(G.s<3)auUmp('ストライク');}else{G.b++;big='ボール';}
  if(G.s>=3){big=sw?'空振り三振':'見逃し三振';cls='k';endPA('k',big,false);if(!sw)auUmp('ストライク、バッターアウト');crowdR('k');}
  else if(G.b>=4){big='フォアボール';cls='hit';endPA('bb','四球',false);crowdR('bb');}
  updBoard();banner(big,cls,sub,sw?anaText(sw):'');G.st='result';G.madOK=cls!=='hit';G.tEnd=performance.now()+1500;}

/* ホームランだけ: 当たった瞬間に一度止まり、ゆっくり動き出して元の速さへ戻る。
   時計そのものではなく、投球・スイング・打球の開始時刻を後ろへずらして遅く見せる */
const HR_A=110,HR_B=760,HR_C=1300,HR_R=.13;
const hrI=u=>{u=Math.max(0,Math.min(HR_C,u));const a=Math.min(u,HR_A)*.98,b=Math.max(0,Math.min(u,HR_B)-HR_A)*(1-HR_R),w=Math.max(0,u-HR_B),L=HR_C-HR_B;return a+b+(1-HR_R)*(w-w*w/2/L);},HR_LAG=hrI(HR_C);
const buzz=p=>{try{navigator.vibrate&&navigator.vibrate(p);}catch(e){}};
const calm=matchMedia('(prefers-reduced-motion:reduce)');
function hrStart(now,ev){G.hr={t0:now,u:0,r:HR_R};G.hs=now;buzz([90,60,40,50,160]);const v=$('hrV');v.classList.remove('on');void v.offsetWidth;v.classList.add('on');
  if(AC){const t=AC.currentTime;tone(t,82,30,.75,.5,'sine',0);nb(t,.09,'lowpass',420,.7,.4,0);nb(t+.12,.75,'bandpass',500,.5,.05,0);}}
let hwT=0;function hrTick(now){if(AC&&now-hwT>250&&(G.st==='ready'||G.st==='title'||G.st==='result')){hwT=now;hitWarm();}const h=G.hr;if(!h)return;const u=now-h.t0,d=hrI(u)-hrI(h.u);h.u=u;h.r=u<HR_B?HR_R:1-(1-HR_R)*Math.max(0,1-(u-HR_B)/(HR_C-HR_B));
  if(G.st!=='batted'||u>=HR_C)G.hr=null;
  if(G.st==='batted'){G.bat.t0+=d;G.tRel+=d;if(G.swing){G.swing.t0+=d;G.swing.tc+=d;}}
  const a=calm.matches||!G.hr?0:Math.max(0,1-u/420);glc.style.transform=a?`translate(${(Math.sin(u*.21)*7*a).toFixed(1)}px,${(Math.cos(u*.27)*9*a).toFixed(1)}px) scale(${(1+.03*Math.min(1,a*2)).toFixed(3)})`:'';}
/* 打ち上げて捕られる打球は、上がったところから早送りして待たせない */
/* 急に速くなって見えないよう、だんだん速くする。低いライナーは早送りしない */
const FF_A=.7,FF_L=1.5,FF_R=2.7,ffRate=t=>1+(FF_R-1)*sm01((t-FF_A)/FF_L),ffWarp=t=>{let u=0;for(let x=0;x<t;x+=.02)u+=Math.min(.02,t-x)/ffRate(x);return u;};
function ffTick(now){const b=G.bat;if(G.st!=='batted'||!b||!b.ff)return;const d=now-b.tk;b.tk=now;b.t0-=d*(ffRate((now-b.t0)/1000)-1);}
const hrSlow=now=>G.hr&&now-G.hr.t0<HR_B+150;
function evalSwing(now){const P=G.pitch,sw=G.swing;sw.done=true;
  if(!G.tRel||now<G.tRel){sw.dt=null;return false;}
  const tBallC=G.tRel+P.cz.t*1000;const dt0=(sw.tc-tBallC)/1000;sw.dt=dt0;
  const bt=(sw.tc-G.tRel)/1000;const bp=ballAt(P.path,bt);const by=(bt<=P.path.pts.length/3000)?bp[1]:P.cz.y;
  const hd=!sw.ai&&lhb()?-1:1;let ey=sw.aim.y-by,ex=hd*(P.cz.x-sw.aim.x),dt=dt0;sw.ey=ey;sw.ex=ex;
  if(!sw.auto&&!sw.ai){sw.auto=1;if(Math.abs(dt)<.25)opt.lagAuto=Math.max(-40,Math.min(160,opt.lagAuto+dt*1000*.35));/* 7cm以内は狙いとみなして補正しない(わざと下を叩く打ち方を消さない) */if(Math.abs(ey)<.3&&Math.abs(ey)>.07)opt.yAuto=Math.max(-.15,Math.min(.15,opt.yAuto+(ey-Math.sign(ey)*.07)*.3));store.set('opt',opt);}
  const PS=plStats(),K=PS.K,TY=.08*K,TXo=.14*K,TXi=.3*K,TT=.075*(1+(K-1)*.6);sw.tol={TY,TXo,TXi,TT};
  if(PS.sz){ey*=PS.sz;ex*=PS.sz;dt*=PS.sz;} // ミートが高いほど芯に寄る
  if(Math.abs(dt)>TT||Math.abs(ey)>TY||ex>TXo||ex<-TXi)return false;
  /* 打者本人のスイングは少しアッパー軌道:ボールのやや下を振ると、勢いを落とさず角度がつく */
  const me=!sw.ai,uy=me&&ey<0;const fy=1-(uy?.48:.55)*Math.pow(Math.abs(ey)/TY,uy?2:1.6),fx=ex>0?1-.5*(ex/TXo)**2:1-.75*Math.pow(-ex/TXi,1.5),ft=1-.45*(dt/TT)**2;
  const vP=P.path.vEnd;let ev=(.2*vP+1.2*PS.batV)*PS.mul*fy*fx*ft*(1+gauss()*.02);
  let la=Math.asin(Math.max(-1,Math.min(1,-ey/TY)))/D2R*(uy?.97:.95)+(me?9:9)+gauss()*2;
  let sp=hd*(dt/(.045*(1+(K-1)*.6))*40+(ex>0?ex*60:ex*25)+gauss()*4);
  sw.why={dt,ex,ey,fx,fy,la,kv:ev*3.6,foul:1};if(la>82){ // straight back
    if(G.mode==='bc')bcRecord('foul');else G.s=Math.min(2,G.s+1);updBoard();auCrack('tip',.2,20);crowdR('foul');G.st='result';G.tEnd=now+(G.mode==='bc'?BC_REST+150:1300);banner('ファウル','out','バックネットへ',anaText(sw));showGun();return true;}
  la=Math.max(-30,la);
  const q=Math.max(0,Math.min(1,fy*fx*ft));auCrowd('ooh',Math.min(1.4,ev/40));buzz(q>.8?35:20);
  const b=simBatted([sw.aim.x+hd*ex,by,ZC],ev,la,sp);
  {const c=[['jam',ex<=-.25?fx:9],['end',ex>=.15?fx:9],['tip',Math.abs(ey)>=.10?fy:9]].sort((x,y)=>x[1]-y[1])[0];auCrack(b.hr||c[1]>1?'sweet':c[0],q,ev);}
  const foul=Math.abs(sp)>45;const fld=b.hr?null:resolveBatted(b,sp);
  const dist=Math.hypot(b.landed.x,b.landed.z);const dir=sp<-15?'レフト':sp>15?'ライト':'センター';
  let big,cls,label,isHit=false,bases=0,kind='out',endT;
  if(foul){if(fld&&fld.air){big='ファウルフライ';cls='out';label=fld.f.n+'ファウルフライ';endT=fld.t;}else{big='ファウル';cls='out';label=null;endT=Math.min(2,b.pts.length/3*b.dt);}}
  else if(b.hr){big='ホームラン';cls='hr';label=(sp<-15?'左':sp>15?'右':'中')+'越ホームラン';isHit=true;bases=4;kind='hit';endT=Math.min(b.pts.length/3*b.dt,4.5);}
  else if(fld&&fld.air){big=fld.f.n+(la<25?'ライナー':'フライ');/* 大リーグの目安: 25度未満はライナー */cls='out';label=big;endT=fld.t;}
  else if(fld&&fld.f.d<60){const fb=[13.72,13.72],thr=fld.t+.6+Math.hypot(fld.x-fb[0],fld.z-fb[1])/33+(fld.f.k==='1B'&&Math.hypot(fld.x-fb[0],fld.z-fb[1])<6?-.5:0);
    if(thr<4.3){big=fld.f.n+'ゴロ';cls='out';label=big;}else{big='内野安打';cls='hit';label=fld.f.n+'内野安打';isHit=true;bases=1;kind='hit';}endT=fld.t;}
  else{let tf,px,pz;if(fld){tf=fld.t;px=fld.x;pz=fld.z;}else{tf=6;const e=bPos(b,6);px=e[0];pz=e[2];}
    const relay=(bx,bz)=>tf+.8+Math.hypot(px-bx,pz-bz)/30;bases=1;if(relay(0,27.43)>8.1)bases=2;if(relay(-13.72,13.72)>11.6)bases=3;
    isHit=true;kind='hit';cls='hit';big=bases===1?(dist<60&&b.peak<4?dir+'前ヒット':dir+'前ヒット'):bases===2?'ツーベース':'スリーベース';
    label=bases===1?dir+'前安打':(dir+(bases===2?'二塁打':'三塁打'));endT=Math.min(tf,4.5);}
  /* 打球の数字を見せるのはホームランだけ */const sub=bases===4?`打球速度 ${Math.round(ev*3.6)}km/h ・ 角度 ${Math.round(la)}° ・ 飛距離 ${Math.round(dist)}m`:'';
  if(bases===4&&ev*3.6>=195){big='ミサイル弾!!';}
  const slo=bases===4&&cls==='hr'&&!sw.ai&&G.mode!=='bc';if(slo)hrStart(now,ev);else if(bases===4&&cls==='hr')buzz([60,40,90]);
  G.bat={b,t0:now,fld,endT,sp,ev,out:cls==='out',ff:false,tk:now};{const B=G.bat;setTimeout(()=>auBatted(slo?{...B,t0:now+HR_LAG}:B),0);}G.fielder=fld;G.st='batted';
  sw.why={dt,ex,ey,fx,fy,la,kv:ev*3.6,foul:foul&&!(fld&&fld.air),hit:isHit,hr:bases===4,bases,dist,air:!!(fld&&fld.air)};G.res={big,cls,sub,ana:anaText(sw)};
  if(G.mode==='bc'){ // ネットに当たるまで
    let tn=null;const n=b.pts.length/3;for(let i=0;i<n;i++){const x=b.pts[i*3],y=b.pts[i*3+1],z=b.pts[i*3+2];if(Math.abs(x)>5.2||z>24||y>7.2||z<-2.5){tn=i*b.dt;break;}}
    G.bat.tNet=tn;G.bat.endT=tn==null?Math.min(endT,2.5):Math.min(tn+.9,2.5);
    bcRecord(foul?'foul':bases===4?'hr':isHit?'hit':'out',ev);
    if(bases===4){G.res.big='ホームラン!';}
    const sm=bases===4?Math.round(ev*3.6)+'km/h '+Math.round(la)+'° '+Math.round(dist)+'m':'';bcMsg(G.res.big,bases===4?'hr':isHit?'hit':'miss',sm);
    (G.fly=G.fly||[]).push(G.bat);if(G.fly.length>5)G.fly.shift();
    return true;}
  if(label===null){ // plain foul
    if(G.s<2)G.s++;}
  else{G.paHit={ev:Math.round(ev*3.6),la:Math.round(la),d:Math.round(dist),...(isHit?{km:P.kmh,pn:P.name}:{})};endPA(kind,label,isHit,bases);}
  return true;}

/* ---------- input ---------- */
const STANCE={x:0,y:.8};let drag=null;
const live=()=>G.st==='ready'||G.st==='windup'||G.st==='pitch';
cv.addEventListener('pointerdown',e=>{e.preventDefault();audio();if(isPitch()){pDown(e);return;}const now=performance.now();
  if(G.mode!=='bc'&&G.st==='result'&&now>G.tEnd-900){G.tEnd=now;return;}
  if(G.mode!=='bc'&&G.st==='batted'&&$('banner').classList.contains('on')&&(G.bat.out||(now-G.bat.t0)/1000>2.5)){G.st='result';G.tEnd=now;updBoard();return;} // 結果が出たあとはタップで次へ
  if(G.st==='bcEnd'){if(now>G.tEnd){bcNew();updBoard();nextPitch();}return;}
  if(introOn(performance.now())){endIntro();G.tW=performance.now()+900;return;}
  const early=G.mode==='bc'&&(G.st==='result'||G.st==='batted');if(!early&&(!live()||G.swing)||drag)return;
  try{cv.setPointerCapture(e.pointerId)}catch(_){}
  drag={id:e.pointerId,u0:unproject(e.clientX,e.clientY,ZC),x0:STANCE.x,y0:STANCE.y};$('hint').classList.remove('on');
},{passive:false});
cv.addEventListener('pointermove',e=>{if(isPitch()){pMove(e);return;}if(!drag||e.pointerId!==drag.id||(G.swing&&live()))return;const u=unproject(e.clientX,e.clientY,ZC);
  const hl=lhb();STANCE.x=Math.max(hl?-.75:-.65,Math.min(hl?.65:.75,drag.x0+(u.x-drag.u0.x)*.9));STANCE.y=Math.max(.05,Math.min(1.6,drag.y0+(u.y-drag.u0.y)*.9));});
function release(e,cancel){if(!drag||e.pointerId!==drag.id)return;drag=null;if(cancel||G.swing)return;
  if(G.st!=='windup'&&G.st!=='pitch')return; // 投球前に離した → 構え直しだけ
  const now=performance.now(),t=(e.timeStamp&&e.timeStamp>1e3?e.timeStamp:now)-opt.lag-opt.lagAuto;
  const dur=plStats().ms;G.swing={dur,t0:t,tc:t+dur,aim:{x:STANCE.x,y:STANCE.y-opt.yAuto,z:ZC},done:false,L0:loadAmt(now)};auWhoosh(G.swing,Math.min(1.5,(plStats().batV-27)/12));}
cv.addEventListener('pointerup',e=>{if(isPitch()){pUp(e,false);return;}release(e,false);});
for(const ev of ['touchstart','touchmove','touchend'])cv.addEventListener(ev,e=>{if(e.cancelable)e.preventDefault();},{passive:false});
document.addEventListener('touchmove',e=>{if(e.target===cv&&e.cancelable)e.preventDefault();},{passive:false});
cv.addEventListener('pointercancel',e=>{if(isPitch()){pUp(e,true);return;}release(e,true);});

/* ---------- bat drawing ---------- */
const COCK=-0.3,BX=-0.98,BZ=0.05;
const rotY=(o,r)=>[o[0]*Math.cos(r)-o[1]*Math.sin(r),o[0]*Math.sin(r)+o[1]*Math.cos(r)];
const sm01=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};const THL=-1.2;
const soft=()=>!!PF&&!!PF.ps&&PF.ps.kf===1&&!isPitch();
function loadAmt(now){if(G.st==='windup'&&PF&&PF.ps&&PF.ps.kf===6&&!isPitch()){const tot=Math.max(.3,(G.tRel-G.tW)/1000),t=(now-G.tW)/1000;return sm01((t-tot*.12)/(tot*.5));}if(G.st==='windup'&&soft()){const tot=Math.max(.3,(G.tRel-G.tW)/1000),t=(now-G.tW)/1000;return sm01((t-tot*.16)/(tot*.5));}if(G.st==='windup'){const tot=Math.max(.3,(G.tRel-G.tW)/1000),t=(now-G.tW)/1000;return sm01((t-tot*.3)/(tot*.55));}
  return (G.st==='pitch'||G.st==='result'||G.st==='batted')?1:0;}
function batterState(now){const sw=G.swing;let th,a;
  if(sw){const p=Math.min(2.2,(now-sw.t0)/(sw.dur||SWING));const LD=-2.1,T0=COCK+(THL-COCK)*(sw.L0??0);th=p<0?T0:p<.18?T0+(LD-T0)*Math.sin(p/.18*Math.PI/2):p<1?LD*(1-((p-.18)/.82)**2.2):p<1.55?2.6*(1-(1-(p-1)/.55)**2):2.6;a=sw.aim;}
  else{const L=loadAmt(now);th=COCK+(THL-COCK)*L+(drag||L>0?0:Math.sin(now/260)*.04);a=STANCE;}
  const psi=Math.max(-.1,Math.min(.55,(.85-a.y)*.7)),d0=[Math.cos(psi),-Math.sin(psi),0];
  const Hc=[a.x-d0[0]*.64,a.y-d0[1]*.64+.04,ZC-.05];
  const ho=rotY([Hc[0]-BX,Hc[2]-BZ],th*.55);const ld=th<COCK?COCK-th:0;const lift=th>0?th*.22:ld*.14;
  const Hh=[BX+ho[0],Hc[1]+lift,BZ+ho[1]];
  const c=Math.cos(th),s=Math.sin(th);let d=[d0[0]*c,d0[1]+(th>0?th*.35:ld*.75),d0[0]*s];const L=Math.hypot(...d);d=d.map(v=>v/L);
  return {th,a,Hh,d};}
function seg2(A,B,w,col){const a=toCam(...A),b=toCam(...B);if(a[2]<.1||b[2]<.1)return;
  ctx.strokeStyle=col;ctx.lineWidth=Math.max(1,F*w/((a[2]+b[2])/2));ctx.lineCap='round';ctx.beginPath();
  ctx.moveTo(W/2+F*a[0]/a[2],H/2-F*a[1]/a[2]);ctx.lineTo(W/2+F*b[0]/b[2],H/2-F*b[1]/b[2]);ctx.stroke();}
function ball3(P,r,col){const q=toCam(...P);if(q[2]<.1)return;ctx.fillStyle=col;ctx.beginPath();ctx.arc(W/2+F*q[0]/q[2],H/2-F*q[1]/q[2],Math.max(1,F*r/q[2]),0,7);ctx.fill();}
function drawBatter(now){const st=batterState(now),{th,a,Hh,d}=st;
  const cr=Math.max(-.05,Math.min(.28,(.8-a.y)*.38)),lean=Math.max(-.08,Math.min(.14,a.x*.22));
  const rho=Math.max(.05,Math.min(1.95,.85+th*.62)),hr=rho*.5;
  const at=(ox,y,oz,r)=>{const o=rotY([ox,oz],r);return [BX+o[0],y,BZ+o[1]]};
  const hipY=.92-cr;
  const rHip=at(0,hipY,-.14,hr),lHip=at(0,hipY,.14,hr);
  const rF=[BX-.05,0,-.42],lF=[BX+.02,0,.5+(th>-.6?.05:0)];
  const rK=[BX+.12,.48-cr*.6,-.3],lK=[BX+.14,.48-cr*.6,.4];
  const sY=1.42-cr*1.1;const rS=at(lean,sY,-.19,rho),lS=at(lean,sY,.19,rho);
  const neck=at(lean,sY+.06,0,rho),head=at(lean+.02,sY+.24,.04,rho);
  const bH=[Hh[0]+d[0]*.09,Hh[1]+d[1]*.09,Hh[2]+d[2]*.09];
  const elb=(S,Hn,k)=>[(S[0]+Hn[0])/2+.05,(S[1]+Hn[1])/2-.12,(S[2]+Hn[2])/2+k];
  const U='#eef0f2',U2='#c9ced6',N='#13224a';
  // far side first (front/left side of body)
  seg2(lHip,lK,.17,U2);seg2(lK,lF,.13,U2);ball3(lF,.07,'#111');
  seg2(lS,elb(lS,Hh,.08),.1,U2);seg2(elb(lS,Hh,.08),Hh,.085,U2);
  seg2([(rHip[0]+lHip[0])/2,hipY,(rHip[2]+lHip[2])/2],neck,.36,U);
  seg2(rS,lS,.13,U);seg2(rHip,lHip,.2,N);
  seg2(rHip,rK,.18,U);seg2(rK,rF,.14,U);ball3(rF,.07,'#111');
  ball3(neck,.07,'#c99f7c');
  {const q=toCam(...head);if(q[2]>.1){const x=W/2+F*q[0]/q[2],y=H/2-F*q[1]/q[2],r=F*.12/q[2];ctx.fillStyle=N;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill();
    ctx.beginPath();ctx.ellipse(x+r*.55,y+r*.35,r*.5,r*.32,0,0,7);ctx.fill();ctx.fillStyle='rgba(255,255,255,.18)';ctx.beginPath();ctx.ellipse(x-r*.3,y-r*.45,r*.4,r*.18,-.4,0,7);ctx.fill();}}
  drawBat(Hh,d);
  seg2(rS,elb(rS,bH,-.05),.1,U);seg2(elb(rS,bH,-.05),bH,.085,U);
  ball3(Hh,.045,'#1a1a1a');ball3(bH,.045,'#1a1a1a');}
function drawBat(Hh,d){
  const P=k=>[Hh[0]+d[0]*k,Hh[1]+d[1]*k,Hh[2]+d[2]*k];
  const seg=[[-.06,.016],[.25,.014],[.5,.028],[.68,.033],[.8,.033]];
  const sc=seg.map(([k])=>toCam(...P(k)));if(sc.some(q=>q[2]<.08))return;
  const sp=sc.map(q=>[W/2+F*q[0]/q[2],H/2-F*q[1]/q[2]]);
  const ax=sp[4][0]-sp[0][0],ay=sp[4][1]-sp[0][1],L=Math.hypot(ax,ay)||1,nx=-ay/L,ny=ax/L;
  ctx.beginPath();seg.forEach(([k,r],i)=>{const w=F*r/sc[i][2];i?ctx.lineTo(sp[i][0]+nx*w,sp[i][1]+ny*w):ctx.moveTo(sp[i][0]+nx*w,sp[i][1]+ny*w)});
  for(let i=seg.length-1;i>=0;i--){const w=F*seg[i][1]/sc[i][2];ctx.lineTo(sp[i][0]-nx*w,sp[i][1]-ny*w)}
  ctx.closePath();const gr=ctx.createLinearGradient(sp[0][0],sp[0][1],sp[4][0],sp[4][1]);gr.addColorStop(0,'#2b1a10');gr.addColorStop(.35,'#7a4826');gr.addColorStop(1,'#1a0f09');
  ctx.fillStyle=gr;ctx.fill();}

function drawCage(now){
  const hz=proj(0,0,3000)[1];const g=ctx.createLinearGradient(0,0,0,Math.max(10,hz));g.addColorStop(0,'#05070b');g.addColorStop(1,'#141b26');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
  // 奥の壁・床
  poly([[-30,0,26],[30,0,26],[30,14,26],[-30,14,26]],'#0d1420');
  poly([[-8,0,-6],[8,0,-6],[8,0,26],[-8,0,26]],'#1d5a33');
  for(let z=-4;z<26;z+=4)poly([[-8,0.003,z],[8,0.003,z],[8,0.003,z+2],[-8,0.003,z+2]],'#1a5330');
  // ホームラン的
  poly([[-1.2,5.2,24],[1.2,5.2,24],[1.2,6.6,24],[-1.2,6.6,24]],'#c8231b');
  {const s=proj(0,5.9,24);if(s[2]>1){ctx.fillStyle='#fff';ctx.font=`900 ${Math.max(8,F*.42/s[2])}px "Zen Kaku Gothic New"`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('ホームラン',s[0],s[1]);}}
  // マシンのパネル
  poly([[-1.3,0,17.6],[1.3,0,17.6],[1.3,2.7,17.6],[-1.3,2.7,17.6]],'#1b2f5c');
  poly([[-1.15,.15,17.58],[1.15,.15,17.58],[1.15,2.55,17.58],[-1.15,2.55,17.58]],'#25407a');
  {const s=proj(0,1.62,17.55);const r=Math.max(2,F*.11/s[2]);ctx.fillStyle='#05070b';ctx.beginPath();ctx.arc(s[0],s[1],r,0,7);ctx.fill();
   const on=G.st==='windup',lp=proj(0,2.3,17.55);const lr=Math.max(2,F*.07/lp[2]);ctx.fillStyle=on?'#ff3b2f':'#3a1512';if(on){ctx.shadowColor='#ff3b2f';ctx.shadowBlur=16;}
   ctx.beginPath();ctx.arc(lp[0],lp[1],lr,0,7);ctx.fill();ctx.shadowBlur=0;
   const t=proj(0,.55,17.55);ctx.fillStyle='#ffd54a';ctx.font=`700 ${Math.max(8,F*.3/t[2])}px Oswald`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(opt.spd+' km/h',t[0],t[1]);}
  // ネット
  ctx.globalAlpha=.22;
  for(let z=-4;z<=24;z+=1.5){line3([-5.5,0,z],[-5.5,7.5,z],1,'#cfd8d2');line3([5.5,0,z],[5.5,7.5,z],1,'#cfd8d2');line3([-5.5,7.5,z],[5.5,7.5,z],1,'#cfd8d2');}
  for(let y=0;y<=7.5;y+=1.5){line3([-5.5,y,-4],[-5.5,y,24],1,'#cfd8d2');line3([5.5,y,-4],[5.5,y,24],1,'#cfd8d2');}
  for(let x=-5.5;x<=5.5;x+=1.5)line3([x,7.5,-4],[x,7.5,24],1,'#cfd8d2');
  ctx.globalAlpha=1;
  // 打席
  ctx.globalAlpha=.8;for(const x0 of [-1.6,0.38]){line3([x0,0,-1.2],[x0+1.22,0,-1.2]);line3([x0+1.22,0,-1.2],[x0+1.22,0,0.95]);line3([x0+1.22,0,0.95],[x0,0,0.95]);line3([x0,0,0.95],[x0,0,-1.2]);}ctx.globalAlpha=1;
  poly([[-0.216,0.01,0],[0.216,0.01,0],[0.216,0.01,-0.216],[0,0.01,-0.432],[-0.216,0.01,-0.216]],'#f2f2ee');}
const BALL_R=.0365*1.2;
function drawBall(x,y,z,px,py,pz){const s=proj(x,y,z);if(s[2]<.15)return;const rr=F*BALL_R/s[2],r=Math.max(1.4,rr);
  const fire=G.st==='batted'&&G.bat&&G.bat.ev>50;
  if(fire&&px!=null){const q=proj(px,py,pz);if(q[2]>.15){const dx=s[0]-q[0],dy=s[1]-q[1];const g2=ctx.createLinearGradient(s[0]-dx*5,s[1]-dy*5,s[0],s[1]);g2.addColorStop(0,'rgba(255,80,20,0)');g2.addColorStop(.6,'rgba(255,140,30,.55)');g2.addColorStop(1,'rgba(255,240,170,.95)');ctx.strokeStyle=g2;ctx.lineCap='round';ctx.lineWidth=Math.max(3,rr*3);ctx.beginPath();ctx.moveTo(s[0]-dx*5,s[1]-dy*5);ctx.lineTo(s[0],s[1]);ctx.stroke();}}
  if(GL3&&rr>=1.6){if(px!=null){const q=proj(px,py,pz);if(q[2]>.15){const mx=q[0]+(s[0]-q[0])*.75,my=q[1]+(s[1]-q[1])*.75;ctx.strokeStyle='rgba(255,255,255,.22)';ctx.lineWidth=rr*1.5;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(q[0],q[1]);ctx.lineTo(mx,my);ctx.stroke();}}return;}
  if(px!=null){const q=proj(px,py,pz);if(q[2]>.15){ctx.strokeStyle='rgba(255,255,255,.28)';ctx.lineWidth=r*1.6;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(q[0],q[1]);ctx.lineTo(s[0],s[1]);ctx.stroke();}}
  if(r>3){const g=ctx.createRadialGradient(s[0]-r*.35,s[1]-r*.35,r*.1,s[0],s[1],r);g.addColorStop(0,'#fff');g.addColorStop(1,'#c9c6bc');ctx.fillStyle=g;}else ctx.fillStyle='#fbfaf5';
  ctx.beginPath();ctx.arc(s[0],s[1],r,0,7);ctx.fill();
  if(r>5){ctx.strokeStyle='rgba(200,40,40,.7)';ctx.lineWidth=Math.max(1,r*.09);ctx.beginPath();ctx.arc(s[0]-r*.9,s[1],r*.7,-.9,.9);ctx.stroke();ctx.beginPath();ctx.arc(s[0]+r*.9,s[1],r*.7,Math.PI-.9,Math.PI+.9);ctx.stroke();}}

/* ---------- minimap ---------- */
/* バットフリップ: 打ったあとならアウトでも押せる。投げ終わるまでは次の投球へ進まない */
const flipEnd=()=>{const f=G.flip;return f?f.r0?f.r0+2100:f.w0?f.w0+2700:f.t0+2150:0;},flipBusy=now=>now<flipEnd();
/* バットフリップ → 確信歩き → 雄叫び の順に、同じボタンで続けて押せる */
const FLIPN=['バットフリップ','確信歩き','雄叫び'];
/* ボール・ストライク・空振り・三振のあとは、同じ場所が「マウンドに詰め寄る」になる(四球とファウルは対象外) */
const MAD_T=3100,MAD_CUT=.95,madCut=now=>G.st==='result'&&G.mad&&now-G.mad.t0>=MAD_CUT*1000,madCan=()=>GL3&&G.mode!=='bc'&&!isPitch()&&G.st==='result'&&!G.bat&&!!G.madOK&&!G.mad;
const flipUI=now=>{const m=madCan(),on=m||GL3&&G.mode!=='bc'&&!isPitch()&&!!G.bat&&!G.hr&&(G.flip?flipBusy(now)&&!G.flip.r0&&now-(G.flip.w0||G.flip.t0)>(G.flip.w0?900:650):G.st==='batted'&&$('mini').classList.contains('on')||G.st==='result');if(on!==flipUI.on){if(on)$('flip').innerHTML=m?'マウンドに<br>詰め寄る':FLIPN[!G.flip?0:G.flip.w0?2:1];flipUI.on=on;$('flip').classList.toggle('on',on);}};
/* 投手の反応は2通り。同じほうが3回は続かない */
let madLog=[];const madPick=()=>{let r=Math.random()<.5?'run':'fight';if(madLog.length>1&&madLog[0]===r&&madLog[1]===r)r=r==='run'?'fight':'run';madLog=[r,...madLog].slice(0,2);return r;};
function madGo(now){G.mad={t0:now,r:madPick()};G.tEnd=now+MAD_T;flipUI(now);hideBanner();buzz([40,60,40]);
  if(AC){const t=AC.currentTime;for(let i=0;i<7;i++){nb(t+.42+i*.39,.09,'lowpass',430,.8,.24,0);nb(t+.45+i*.39,.10,'bandpass',1700,.7,.035,0);}const c=t+MAD_CUT;setTimeout(()=>auCrowd('ooh',1.2),350);
    if(G.mad.r==='fight'){nb(c+.32,.10,'bandpass',900,1.2,.12,0);nb(c+.50,.10,'lowpass',340,.8,.75,0);nb(c+.50,.05,'bandpass',1500,1,.30,0);tone(c+.50,120,50,.16,.4,'sine',0);nb(c+.96,.06,'lowpass',500,.8,.18,0);setTimeout(()=>{buzz([60,30,40]);auCrowd('hit');},(MAD_CUT+.5)*1000);for(const j of [1.22,1.42,1.78])nb(c+j,.09,'bandpass',1300,1.4,.10,0);}
    else{for(let i=0;i<12;i++)nb(c+.50+i*.125,.05,'lowpass',620,.8,.22*(1-i*.06),0);setTimeout(()=>auCrowd('ooh',1.6),(MAD_CUT+.45)*1000);}}}
/* 歩く打者の背中を少し後ろから追う。終わったら元の位置へ戻す */
let madCam=false;function madCamTick(now){const m=G.st==='result'&&G.mad;if(!m){if(madCam){madCam=false;Object.assign(cam,camBase());}return;}
  madCam=true;const u=(now-m.t0)/1000,hs=lhb()?-1:1;
  if(madCut(now)){const w=u-MAD_CUT,p=m.r==='run'?sm01((w-.4)/1.2):0,d=m.r==='fight'?Math.max(0,1-Math.abs(w-.54)/.12)*.02:0;cam.x=.05*hs;cam.y=1.55;cam.z=9.1+w*1.35;cam.yaw=.004*hs+p*.05;cam.pitch=.022+d;return;}
  const k=sm01(u/.9),B=camBase(),z=B.z+1.15*Math.max(0,u-.35);cam.x=B.x+(-.42*hs-B.x)*k;cam.y=B.y+(1.5-B.y)*k;cam.z=z;cam.yaw+=(-.02*hs-cam.yaw)*.08;cam.pitch+=(.10-cam.pitch)*.08;}
$('flip').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();const now=performance.now();if(!flipUI.on)return;if(madCan()){audio();madGo(now);return;}if(!G.bat)return;audio();const f=G.flip;
  if(f){if(f.w0)f.r0=now;else f.w0=now;flipUI(now);if(G.st==='result')G.tEnd=Math.max(G.tEnd,flipEnd());if(f.r0)roar();else{buzz(20);if(AC)for(let i=0;i<4;i++)nb(AC.currentTime+.42+i*.625,.07,'lowpass',520,.8,.16,0);}return;}
  G.flip={t0:now};flipUI(now);buzz(30);if(G.st==='result')G.tEnd=Math.max(G.tEnd,flipEnd());
  if(AC){const t=AC.currentTime;for(let i=0;i<4;i++)nb(t+.34+i*.29,.12,'bandpass',620-i*60,1.6,.09-i*.012,0);const c=G.res&&G.res.cls;setTimeout(()=>auCrowd(c==='hr'||c==='hit'?'hit':'ooh'),420);}});
function roar(){setTimeout(()=>buzz([70,350,120]),480);
  if(!AC)return;const t=AC.currentTime,V=AU.v||{},p=(n,g,d,r)=>{if(V[n])playBuf(V[n],t+d,g,0,r);};p('cheer',1.5,.42,.74);p('cheer',1.5,.94,.70);p('cheer',.9,1.15,1);p('clap',.9,1.2,1);nb(t+.5,.10,'lowpass',260,.8,.3,0);nb(t+1.02,.12,'lowpass',240,.8,.34,0);}
function drawMini(){const m=$('mini'),c=m.getContext('2d'),S=264,sc=S/150;c.clearRect(0,0,S,S);
  const X=x=>S/2+x*sc,Y=z=>S-14-z*sc;c.fillStyle='#1b4a26';c.beginPath();c.moveTo(X(0),Y(0));
  for(let a=-45;a<=45;a+=3){const p=polar(fenceD(a),a);c.lineTo(X(p[0]),Y(p[1]))}c.closePath();c.fill();
  c.fillStyle='#7a5638';c.beginPath();c.moveTo(X(0),Y(0));c.lineTo(X(13.7),Y(13.7));c.lineTo(X(0),Y(27.4));c.lineTo(X(-13.7),Y(13.7));c.closePath();c.fill();
  c.strokeStyle='#d9b23a';c.lineWidth=2;c.beginPath();for(let a=-45;a<=45;a+=3){const p=polar(fenceD(a),a);a===-45?c.moveTo(X(p[0]),Y(p[1])):c.lineTo(X(p[0]),Y(p[1]))}c.stroke();
  const bt=G.bat;if(!bt)return;c.strokeStyle='#fff';c.lineWidth=2;c.setLineDash([4,4]);c.beginPath();c.moveTo(X(0),Y(0));
  const tEnd=Math.min(bt.endT,(bt.b.pts.length/3)*bt.b.dt);let e=[0,0,0];for(let t=0;t<=tEnd;t+=.1){e=bPos(bt.b,t);c.lineTo(X(e[0]),Y(e[2]))}c.stroke();c.setLineDash([]);
  for(const f of FIELD){if(f.k==='C')continue;c.fillStyle=G.fielder&&G.fielder.f===f?'#ffb238':'#cfd6d0';c.beginPath();c.arc(X(f.cx),Y(f.cz),4,0,7);c.fill();}
  c.fillStyle='#fff';c.beginPath();c.arc(X(e[0]),Y(e[2]),5,0,7);c.fill();}

/* ---------- pitching ---------- */
const isPitch=()=>G.mode==='pgame'||G.mode==='pcareer'||G.mode==='sko';
const CAMP={x:.85,y:2.35,z:23.5,yaw:Math.atan2(-.85,-23.5),pitch:.062};
const camBase=()=>isPitch()?CAMP:lhb()?CAM0L:CAM0;
function setCamBase(){const b=camBase();cam.x=b.x;cam.y=b.y;cam.z=b.z;cam.yaw=b.yaw;cam.pitch=b.pitch;}
const clampV=(v,a,b)=>Math.max(a,Math.min(b,v));
const BLV=[
 {n:'近所の小学生',eye:.2,con:.2,batV:25,mul:.78,K:1.6},{n:'少年野球の4番',eye:.3,con:.32,batV:27.5,mul:.84,K:1.8},
 {n:'高校球児',eye:.45,con:.45,batV:30.5,mul:.92,K:2.0},{n:'全国の強打者',eye:.55,con:.55,batV:32.5,mul:.97,K:2.1},
 {n:'大学・社会人の主軸',eye:.6,con:.6,batV:33.5,mul:1,K:2.2},{n:'プロ二軍の打者',eye:.62,con:.62,batV:34,mul:1,K:2.2},
 {n:'プロ一軍の打者',eye:.72,con:.72,batV:35.5,mul:1.04,K:2.35},{n:'球界の主砲',eye:.8,con:.78,batV:37,mul:1.1,K:2.45},
 {n:'三冠王',eye:.88,con:.86,batV:38.5,mul:1.15,K:2.6}];
const BL=()=>BLV[clampV(G.mode==='pcareer'?G.cLv:(opt.blv??6),0,8)];
/* 投手キャリアの能力はステージで決まる(練習なし): [最速km/h, 制球, 変化, スタミナ] */
const nodeP=n=>{const [k,ctrl,brk,sta]=((NODES[n]||NODES.kid).p||[138,78,70,92]);return {kmh:k,velo:(k-80)/.55,ctrl,brk,sta};},nodeTypes=n=>['FB',...UNLOCK.filter(u=>nodeP(n).brk>=u[1]).map(u=>u[0])];
const UNLOCK=[['CU',0],['SL',35],['CH',50],['FK',70],['CT',90],['SI',110]];
function pStats(){const t=G.mode==='pcareer'?nodeP(car.node):{velo:120,ctrl:90,brk:95,sta:110};
  const types=['FB',...UNLOCK.filter(u=>G.mode!=='pcareer'||t.brk>=u[1]).map(u=>u[0])];
  return {maxV:80+.55*t.velo,sig:Math.max(.035,.16-.0007*t.ctrl),brk:.5+t.brk/160*.75,sta:t.sta,types,mu:0};}
const PSTYLE={shirt:'#f3f4f6',pants:'#eceef1',hat:'#0f1d44',sock:'#0f1d44',gloveL:true,faceYaw:Math.PI};
const CATCH_ST={shirt:'#26324d',pants:'#c9ced6',hat:'#111827',sock:'#111827',helmet:true,gloveL:true,flap:1,faceYaw:0};
const UMP_ST={shirt:'#1a1f2b',pants:'#3a3f4a',hat:'#111111',sock:'#111111',faceYaw:0};
const PG={tgt:{x:0,y:.75},type:'FB',drag:null,hold:null,lastV:0};
const PINN=3;
const newPG=()=>({inn:1,outs:0,bases:[0,0,0],rG:0,pc:0,k:0,h:0,bb:0,hr:0,r:0,outT:0,bf:0});
function renderPTypes(){const el=$('ptypes');const on=(G.mode==='pgame'||G.mode==='pcareer'||G.mode==='sko')&&(G.st==='paim'||G.st==='pwind');el.classList.toggle('on',on);if(!on)return;
  const ts=pStats().types;if(!ts.includes(PG.type))PG.type='FB';
  const html=ts.map(k=>`<button data-pt="${k}" class="${k===PG.type?'on':''}">${PT[k].n}</button>`).join('');if(el.__h!==html){el.innerHTML=html;el.__h=html;}}
$('ptypes').addEventListener('pointerdown',e=>{const b=e.target.closest('[data-pt]');if(!b)return;e.preventDefault();e.stopPropagation();PG.type=b.dataset.pt;renderPTypes();});
/* input: drag the catcher's mitt to aim / hold to lift the leg / flick up to throw */
function pDown(e){const now=performance.now();
  if(G.st==='result'&&now>G.tEnd-900){G.tEnd=now;return;}
  if(G.st==='skoEnd'){if(now>G.tEnd){skoNew();updBoard();nextPitch();}return;}
  if(G.st!=='paim')return;
  if(G.mode!=='sko'){const m=proj(PG.tgt.x,PG.tgt.y,-.6);if(m[2]>0&&Math.hypot(e.clientX-m[0],e.clientY-m[1])<64){PG.drag={id:e.pointerId,u0:unproject(e.clientX,e.clientY,-.6),x0:PG.tgt.x,y0:PG.tgt.y};return;}}
  else{const m=proj(PG.tgt.x,PG.tgt.y,0);if(Math.hypot(e.clientX-m[0],e.clientY-m[1])<64){PG.drag={id:e.pointerId,u0:unproject(e.clientX,e.clientY,0),x0:PG.tgt.x,y0:PG.tgt.y};return;}}
  try{cv.setPointerCapture(e.pointerId)}catch(_){}
  PG.hold={id:e.pointerId,pts:[[e.clientX,e.clientY,now]]};G.st='pwind';G.tHold=now;$('hint').classList.remove('on');}
function pMove(e){if(PG.drag&&e.pointerId===PG.drag.id){const u=unproject(e.clientX,e.clientY,G.mode==='sko'?0:-.6);PG.tgt.x=clampV(PG.drag.x0+(u.x-PG.drag.u0.x),-.55,.55);PG.tgt.y=clampV(PG.drag.y0+(u.y-PG.drag.u0.y),.15,1.45);return;}
  if(PG.hold&&e.pointerId===PG.hold.id){PG.hold.pts.push([e.clientX,e.clientY,performance.now()]);if(PG.hold.pts.length>60)PG.hold.pts.shift();}}
function pUp(e,cancel){if(PG.drag&&e.pointerId===PG.drag.id){PG.drag=null;return;}
  if(!PG.hold||e.pointerId!==PG.hold.id)return;const h=PG.hold;PG.hold=null;const now=performance.now();h.pts.push([e.clientX,e.clientY,now]);
  if(G.st!=='pwind')return;if(cancel){G.st='paim';return;}
  const end=h.pts[h.pts.length-1];let st=end;for(let i=h.pts.length-2;i>=0;i--){if(end[2]-h.pts[i][2]>100){if(st===end)st=h.pts[i];break;}st=h.pts[i];}
  const dt=Math.max(8,end[2]-st[2]),vx=(end[0]-st[0])/dt,vy=(st[1]-end[1])/dt,total=h.pts[0][1]-end[1];
  if(vy<.3||total<35){G.st='paim';return;}
  throwPitch(vx,vy);}
function throwPitch(vx,vy){const S=pStats(),k=PG.type,T=PT[k],now=performance.now(),pg=G.pg;
  const f=clampV((vy-.45)/2.1,0,1);const fat=G.mode==='sko'?0:Math.max(0,(pg.pc-(20+S.sta*.6))/45);
  const kmh=S.maxV*(.8+.2*f)*(1-.07*Math.min(1,fat))*(T.v/150)+gauss()*1.1;
  const ang=Math.atan2(vx,Math.max(.2,vy)),sig=S.sig*(1+Math.min(1,fat)*.6)*(1+(1-f)*.15);
  const tx=PG.tgt.x-ang*.5+gauss()*sig,ty=PG.tgt.y+gauss()*sig*.9;
  const acc=k==='FB'?[T.a[0]*S.brk,T.a[1]*(.75+.3*S.brk)]:[T.a[0]*S.brk,T.a[1]*S.brk];
  const R=[-.45+gauss()*.02,(G.mode==='sko'?1.55:1.8)+gauss()*.02,16.8];
  const {path,c}=solve(R,kmh/3.6,acc,tx,ty);
  G.pitch={k,name:T.n,kmh:Math.round(kmh),path,plate:c,cz:crossing(path,ZC),strike:Math.abs(c.x)<=SZ.x&&c.y>=SZ.lo&&c.y<=SZ.hi,player:true};
  if(k==='FB')PG.fbV=Math.max(PG.fbV||0,kmh);pg.pc++;G.aiDone=false;G.swing=null;
  G.st='windup';G.tW=now-900;G.tRel=now+(REL_T-.9)*1000;renderPTypes();}
/* AI batter: reads the ball 0.2s before contact, extrapolating without the late break */
function aiDecide(now){const P=G.pitch,B=BL(),t=(now-G.tRel)/1000;
  const p1=ballAt(P.path,t),p0=ballAt(P.path,Math.max(0,t-.01)),v=[(p1[0]-p0[0])/.01,(p1[1]-p0[1])/.01,(p1[2]-p0[2])/.01];
  const tz=Math.max(.01,(p1[2]-ZC)/Math.max(1,-v[2])),ex=p1[0]+v[0]*tz,ey=p1[1]+v[1]*tz-4.9*tz*tz,read=B.eye*.65,ne=.025+.05*(1-B.eye);
  const px=ex+(P.cz.x-ex)*read+gauss()*ne,py=ey+(P.cz.y-ey)*read+gauss()*ne;
  const inZ=Math.abs(px)<=SZ.x+.02&&py>=SZ.lo-.02&&py<=SZ.hi+.02;
  let ps=inZ?.8:(.05+.4*(1-B.eye));if(G.s===2)ps=inZ?.95:ps*1.6;if(G.b===3&&G.s===0)ps=inZ?.25:.02;else if(G.b===3)ps=inZ?.85:ps*.8;
  if(Math.random()>ps)return;
  const fbV=PG.fbV||pStats().maxV*.96,expV=.6*fbV+.4*(PG.lastV||fbV),r=P.kmh/expV;
  const dtErr=P.cz.t*(r-1)*(1-B.eye*.6)+gauss()*(.012+.03*(1-B.con)),tc=G.tRel+(P.cz.t+dtErr)*1000,na=.015+.04*(1-B.con);
  G.swing={ai:true,dur:150,t0:tc-150,tc,aim:{x:px+gauss()*na,y:py-.012+gauss()*na,z:ZC},done:false,L0:1};auWhoosh(G.swing,.8);}
/* runners, runs, innings */
function pitchPA(kind,label,isHit,bases){const g=G.pg;let runs=0;const b=g.bases;
  if(kind==='k'||kind==='out'){g.outs++;g.outT++;}
  else if(kind==='bb'){if(b[0]){if(b[1]){if(b[2])runs++;b[2]=1;}b[1]=1;}b[0]=1;}
  else if(isHit){if(bases===4){runs=1+b[0]+b[1]+b[2];g.bases=[0,0,0];}
    else{const nb=[0,0,0];for(let i=2;i>=0;i--)if(b[i]){const to=i+bases+(bases===1&&i===1?1:0)+(bases===2&&i===0&&Math.random()<.5?1:0);if(to>=3)runs++;else nb[to]=1;}nb[bases-1]=1;g.bases=nb;}}
  if(kind==='k')g.k++;if(kind==='bb')g.bb++;if(isHit){g.h++;if(bases===4)g.hr++;}g.r+=runs;g.rG+=runs;g.bf++;
  G.innMsg=runs?`${runs}点を失った`:'';
  if(g.outs>=3){g.inn++;g.outs=0;g.bases=[0,0,0];G.innMsg=(G.innMsg?G.innMsg+' ・ ':'')+'3アウト チェンジ';}
  if(G.mode==='pcareer'){const gl=car.gl[car.game-1]||(car.gl[car.game-1]={bf:0,outs:0,k:0,h:0,bb:0,hr:0,r:0,log:[]});
    for(const p of [car.ph,car.tot,gl]){p.bf++;if(kind==='k'||kind==='out')p.outs++;if(kind==='k')p.k++;if(kind==='bb')p.bb++;if(isHit){p.h++;if(bases===4)p.hr++;}p.r+=runs;}
    gl.log.push(label);if(g.inn>PINN||g.rG>=5){if(g.rG>=5){gl.ko=1;G.innMsg+=' ・ 降板…';}G.carPending=car.game>=GAMES?'phase':'game';}
    saveCar();pickCLv();}
  G.b=0;G.s=0;}
const ipStr=o=>(o/3|0)+(o%3?'.'+o%3:'');
const basesStr=b=>b[0]||b[1]||b[2]?'走者'+(b[0]?'一':'')+(b[1]?'二':'')+(b[2]?'三':''):'走者なし';
/* strike-out (9 panels) */
function skoNew(){G.sko={left:12,panels:[1,1,1,1,1,1,1,1,1],fall:{},n:0};}
const SKO_C=i=>[.3-(i%3)*.3,1.15-(i/3|0)*.3];
function skoResolve(){const P=G.pitch,x=P.plate.x,y=P.plate.y,S=G.sko;S.left--;
  const col=x>.15?0:x>-.15?1:2,row=y>1.0?0:y>.7?1:2,inB=Math.abs(x)<=.45&&y>=.4&&y<=1.3,i=row*3+col;let big,cls;
  if(inB&&S.panels[i]){S.panels[i]=0;S.fall[i]=performance.now();S.n++;big=`${i+1}番 抜いた!`;cls='hr';if(AC){const t=AC.currentTime;nb(t,.05,'bandpass',900,1,.9);tone(t,190,90,.18,.7);for(let j=0;j<4;j++)nb(t+.05+j*.05,.04,'highpass',2000,.8,.3);}}
  else if(inB){big=`${i+1}番(もう抜けている)`;cls='out';if(AC){const t=AC.currentTime;tone(t,110,60,.15,.6);nb(t,.06,'lowpass',500,.7,.5);}}
  else{big='枠外';cls='out';if(AC){const t=AC.currentTime;nb(t+.05,.08,'lowpass',400,.7,.3);}}
  showGun();updBoard();banner(big,cls,`${P.kmh}km/h ${P.name}`,'');G.st='result';G.tEnd=performance.now()+1100;}
function skoFinish(){const S=G.sko;G.st='skoEnd';G.tEnd=performance.now()+800;
  banner(S.n===9?'パーフェクト!!':`${S.n}枚 抜き`,S.n>=7?'hr':'hit',`12球で${S.n}枚`,'');$('bAna').textContent='タップでもう1回';$('ptypes').classList.remove('on');}
function drawSkoNums(){if(G.mode!=='sko'||!G.sko)return;ctx.textAlign='center';ctx.textBaseline='middle';
  for(let i=0;i<9;i++){if(!G.sko.panels[i])continue;const c=SKO_C(i),s=proj(c[0],c[1],.05);if(s[2]<.5)continue;ctx.fillStyle='#c41f17';ctx.font=`900 ${Math.max(8,F*.17/s[2])}px Oswald,sans-serif`;ctx.fillText(String(i+1),s[0],s[1]);}}
/* the catcher's mitt shown as a target marker only by the catcher himself */
function catcherJ(){const done=G.pitch&&(G.st==='pitch'||G.st==='result'||G.st==='batted')&&(performance.now()-G.tRel)/1000>G.pitch.plate.t;
  const m=done?{x:G.pitch.plate.x,y:G.pitch.plate.y}:PG.tgt;const o=(x,y,z)=>[x,y,-.95+z];
  return {hip:o(0,.55,0),rHip:o(.13,.53,0),lHip:o(-.13,.53,0),rK:o(.3,.5,.32),lK:o(-.3,.5,.32),rF:o(.33,0,0),lF:o(-.33,0,0),
    neck:o(0,1.02,.12),head:o(0,1.2,.18),rS:o(.2,.97,.1),lS:o(-.2,.97,.1),rE:o(.28,.72,.3),rH:o(.2,.62,.38),lE:[(m.x-.2)/2-.05,(m.y+.97)/2-.05,-.7],lH:[m.x,m.y,-.6]};}
function umpJ(){const o=(x,y,z)=>[x,y,-1.75+z];return {hip:o(0,.85,0),rHip:o(.12,.82,0),lHip:o(-.12,.82,0),rK:o(.25,.5,.2),lK:o(-.25,.5,.2),rF:o(.3,0,0),lF:o(-.3,0,0),
  neck:o(0,1.38,.2),head:o(0,1.56,.26),rS:o(.2,1.33,.18),lS:o(-.2,1.33,.18),rE:o(.28,1.05,.3),lE:o(-.28,1.05,.3),rH:o(.24,.85,.32),lH:o(-.24,.85,.32)};}
function crowdR(type){if(isPitch())type={hr:'k',hit:'out',out:'hit',k:'hit',bb:'out'}[type]||type;auCrowd(type);}

/* ---------- themes ---------- */
const THEMES={
 night:{sky:['#01030a','#0a1630','#16284a'],fog:[.05,.08,.15],fogD:.0024,ld:[.35,1,-.55],lc:[1,.96,.88],amb:1,skyc:[.24,.28,.40],crowd:'hi',towers:true},
 mlb:{sky:['#05030f','#1c1546','#40306a'],fog:[.09,.07,.16],fogD:.0022,ld:[.3,1,-.5],lc:[1.05,.98,.95],amb:1.05,skyc:[.30,.26,.45],crowd:'hi',towers:true},
 ws:{sky:['#080310','#2a1240','#6a2f4a'],fog:[.13,.07,.12],fogD:.002,ld:[.3,1,-.5],lc:[1.12,1.02,.92],amb:1.1,skyc:[.38,.28,.40],crowd:'hi',towers:true},
 day:{sky:['#2f6fc4','#79aee6','#cfe3f2'],fog:[.66,.77,.88],fogD:.0021,ld:[-.45,1,.3],lc:[.98,.95,.88],amb:1.18,skyc:[.42,.52,.66],crowd:'lo',towers:false},
 dayMid:{sky:['#3474c8','#86b6e8','#d6e7f3'],fog:[.68,.78,.88],fogD:.002,ld:[-.45,1,.3],lc:[.98,.95,.88],amb:1.18,skyc:[.42,.52,.66],crowd:'mid',towers:false},
 koshien:{sky:['#1554c9','#4f98ec','#e2f0f8'],fog:[.70,.80,.90],fogD:.0018,ld:[-.3,1,.25],lc:[1.04,1.0,.9],amb:1.22,skyc:[.45,.55,.70],crowd:'hi',towers:false},
 dusk:{sky:['#1f2a55','#b45a78','#f4a868'],fog:[.55,.40,.42],fogD:.0024,ld:[.7,.38,.55],lc:[1.0,.72,.52],amb:.95,skyc:[.45,.36,.48],crowd:'lo',towers:true},
 duskMid:{sky:['#22305e','#a8587e','#f0a070'],fog:[.52,.40,.44],fogD:.0024,ld:[.7,.38,.55],lc:[1.0,.74,.54],amb:.95,skyc:[.45,.36,.48],crowd:'mid',towers:true},
 dome:{sky:['#9aa2ac','#c4c9cf','#dfe2e5'],fog:[.55,.56,.58],fogD:.0016,ld:[0,1,0],lc:[.85,.85,.85],amb:1.3,skyc:[.55,.56,.60],crowd:'hi',towers:false,dome:true},
 cage:{sky:['#01030a','#0a1630','#16284a'],fog:[.03,.04,.06],fogD:.02,ld:[.1,1,-.25],lc:[1,.96,.88],amb:1,skyc:[.24,.28,.40],crowd:'lo',towers:false}};
/* 球場の追加: 元の空と明るさ(light)+専用の景色(park)。dirt 1=内野が土 2=全面が土 / au=音の響き */
const TH=(b,o)=>({...THEMES[b],light:b,au:b,...o});
Object.assign(THEMES,{riverNY:TH('dusk',{park:'riverNY',light:'rise',au:'day',towers:false,dirt:1}),school:TH('day',{park:'school',dirt:2,dcol:'#84694a'}),river:TH('day',{park:'river',dirt:1}),riverDusk:TH('dusk',{park:'river',dirt:1}),nightpark:TH('night',{park:'nightpark',light:'nightpark',dirt:1,crowd:'lo',towers:false,au:'nightpark'}),pref:TH('dayMid',{park:'pref',dirt:1}),campus:TH('dayMid',{park:'campus',dirt:0}),ocean:TH('dayMid',{park:'ocean',light:'ocean',dirt:0,dcol:'#94694a'}),brick:TH('duskMid',{park:'brick',dirt:0,dcol:'#75503a'}),brickDay:TH('dayMid',{park:'brick',dirt:0,dcol:'#75503a'})});
THEMES.koshien.park='kosh';THEMES.mlb.park=THEMES.ws.park='mega';
const PARKLIST=[['auto','おまかせ'],['school','学校の校庭'],['river','河川敷'],['nightpark','深夜の公園'],['pref','県営球場'],['campus','大学の球場'],['koshien','夏の聖地'],['ocean','南国の球場'],['brick','アメリカの田舎'],['dome','ドーム'],['night','満員のナイター'],['mlb','メジャーの巨大球場']];
for(const k in THEMES)THEMES[k].key=k;
function curTheme(){if(dyOn())return THEMES[DYC.th]||THEMES.night;if(pfOn())return THEMES[ppWho().ps.th]||THEMES.night;if(freeOn())return THEMES[FR.th]||THEMES.night;if(resOn())return RES.th;if(titleOn())return THEMES.night;if(G.mode==='daily')return THEMES[DYC.th]||THEMES.night;if(G.mode==='game'&&G.dp)return THEMES[G.dp.th]||THEMES.night;if((G.mode==='career'||G.mode==='pcareer')&&!car.over)return THEMES[NODES[car.node].th]||THEMES.night;if(G.mode==='game')return THEMES[opt.th==='auto'?AUTOTH[LV().g]:opt.th]||THEMES.night;return THEMES.night;}
const AUTOTH=['river','pref','campus','night','mlb'];
let skyKey='';function applySky(th){auTheme(th.au||th.key);const k=th.sky.join();if(k===skyKey)return;skyKey=k;document.body.style.background=`linear-gradient(${th.sky[0]} 0%,${th.sky[1]} 40%,${th.sky[2]} 55%,#0b1220 100%)`;}
/* ---------- 3D (engine.js) ---------- */
let glc=document.getElementById('g');let R3=null,GL3=false,holdV=0,holdT=0;
const strideAmt=now=>{const sw=G.swing,a=soft()?(G.st==='windup'||G.st==='pitch'?sm01((now-G.tRel+110)/390):0):G.st==='pitch'?sm01((now-G.tRel-140)/130):0;return sw?Math.max(sm01((now-sw.t0)/(sw.dur||SWING)/.35),a):G.st==='pitch'||a>0?a:(G.st==='result'||G.st==='batted')?1:0;};
function ballNow(now){if(G.st==='pitch'){const t=(now-G.tRel)/1000;return t<(G.mode==='sko'?G.pitch.plate.t:G.pitch.path.pts.length/3000)?ballAt(G.pitch.path,Math.max(0,t)):null;}
  if(G.st==='batted')return batPos(G.bat,now);return null;}
function batPos(bb,now){{const t=Math.max(0,(now-bb.t0)/1000);if(t>bb.endT+.05&&!bb.b.hr&&bb.tNet==null)return null;if(bb.tNet!=null&&t>bb.tNet){const q=bPos(bb.b,bb.tNet),u=t-bb.tNet;return [q[0]*(1-Math.min(.1,u*.1)),Math.max(.04,q[1]-4.9*u*u),q[2]]}return bPosL(bb.b,t);}}
/* 登場カット: 投手の正面から見上げ、投球練習を1球見せる(タップで飛ばせる) */
const introOn=now=>G.introB>now&&G.st==='ready';
function endIntro(){G.introB=0;$('intro').classList.remove('on');document.body.classList.remove('cut');}
const introCam=now=>{const u=Math.max(0,Math.min(1,(now-G.introA)/3600)),e=sm01(u);const k=LV().sc/1.117,m=LV().lefty?1:-1,low=LV().form==='under'?.25:0;return {x:m*(1.45-.5*e)*k,y:(.95+.15*e-low)*k,z:18.44-(7.84-.7*e)*k,yaw:m*(-.2+.075*e),pitch:-.085-.02*e+low*.12};};
const windT=now=>{const tot=(G.tRel-G.tW)/1000,x=tot-REL_T,t=(now-G.tW)/1000;return Math.abs(x)<=.01||isPitch()?t:t<1.05+x?t*1.05/(1.05+x):t-x;};
const pitchT=now=>dyOn()?dyPt(now):freeOn()?freeT(now):introOn(now)?Math.min(2.35,Math.max(0,(now-G.introA)/1000-.75)):G.st==='pwind'?Math.min(.84,(now-G.tHold)/1000*1.5):G.st==='windup'?windT(now):(G.st==='ready'||G.st==='title'||G.st==='paim'||G.st==='skoEnd'||G.st==='bcEnd')?0:Math.min(2.4,REL_T+(now-G.tRel)/1000);
/* 自分のユニフォーム: 進路ごとに替わる [胸の文字,帽子と文字の色,縁の色,縦縞,背番号,生地] */
const TEAM={ichikun:['TOKYO','#0b1a4a','#c22a22',1,'68'],kid:['スターズ','#1c4f9c','#ffffff',0,'5'],zenkoku:['王者','#111318','#c9a23a',0,'4'],senior:['シニア','#7a1420','#ffffff',0,'5'],club:['クラブ','#1f6a4a','#ffffff',0,'7'],jhs:['中央中','#1c2f6b','#ffffff',0,'3'],kabe:['助っ人','#4a4f58','#ffffff',0,'99'],usa:['EAGLES','#8a1f2c','#f3e7c8',1,'24'],elite:['皇星','#4a0f1c','#ffffff',0,'4'],chuken:['青葉','#1d4a8c','#ffffff',0,'5'],shingaku:['学院','#3a2a5c','#ffffff',0,'6'],public:['県北','#1a5236','#ffffff',0,'5'],weak:['九人','#2b2e34','#ffffff',0,'9'],teiji:['定時制','#2a3f5e','#ffffff',0,'8'],nanshiki:['定時制','#2a3f5e','#d8b04a',0,'8'],koshien:['母校','#14204e','#ffffff',0,'5'],u18:['JAPAN','#12204c','#c22a22',1,'25'],samurai:['JAPAN','#12204c','#c22a22',1,'68'],usuniv:['STATE','#1f3f7a','#f0b83a',1,'24'],univ:['大学','#5a1420','#ffffff',0,'10'],chihou:['北大','#20603f','#ffffff',0,'25'],junkou:['準硬','#245a7c','#ffffff',0,'7'],senmon:['専門校','#2f3440','#e08a2c',0,'31'],shakai:['CITY','#0f3f6e','#e0b23a',1,'25'],indep:['ISLAND','#1f7a6c','#ffffff',1,'44'],kaigai:['SOL','#c8641e','#ffffff',1,'81'],crew:['CLUB','#4a2a6a','#ffffff',0,'33'],tryout:['','#26292f','#ffffff',0,'0'],ikusei:['TOKYO','#0b1a4a','#c22a22',1,'121'],farm:['TOKYO','#0b1a4a','#c22a22',1,'61'],minor:['OAKS','#2a5a38','#e8c64a',1,'70'],mlb:['BAY','#16294f','#d2572a',1,'68'],allstar:['STARS','#8a1822','#ffffff',1,'68'],ws:['BAY','#16294f','#d2572a',1,'68'],kusa:['日曜会','#b0531c','#ffffff',0,'4'],kasen:['','#5a5f52','#ffffff',0,'77','#d3cdbb'],yoru:['','#1a1b1f','#cfcfcf',0,'3','#2b2d33']};
function batLook(){const t=G.mode==='career'&&!car.over?TEAM[UNI[car.node]]:null;if(!t)return null;const no=PF&&PF.num||t[4];return {key:UNI[car.node]+no,word:t[0]||' ',ink:t[1],hat:t[1],sock:t[1],ink2:t[2],pin:t[3],num:no,...(t[5]?{shirt:t[5],pants:t[5]}:{})};}
const hrShot=now=>!!G.hs&&FM_ON()&&G.st==='batted'&&G.mode!=='bc'&&!isPitch()&&!calm.matches&&now-G.hs>520&&now-G.hs<1720;
function hrCam(now){const L=lhb()?-1:1,w=Math.min(1,(now-G.hs-520)/1200),a=-2.62+.20*w,r=4.7-.35*w,x=-1+Math.cos(a)*r,z=Math.sin(a)*r,y=.75;return {x:x*L,y,z:-z,yaw:Math.atan2((-1-x)*L,z),pitch:-Math.atan2(1.22-y,r)};}
const engineAPI={girl:()=>girlOf(),MAD_CUT,batDrop:()=>{if(!AC)return;const t=AC.currentTime;tone(t,430,300,.09,.12,'triangle',0);nb(t,.06,'bandpass',900,1.2,.22,0);tone(t+.2,390,300,.06,.05,'triangle',0);nb(t+.2,.04,'bandpass',800,1.2,.09,0);},get canvas(){return glc},get tier(){return glTier},batForm:()=>{const q=pfOn()?ppWho().ps:PF&&PF.ps;return q?{kf:q.kf|0,ff:q.ff|0}:null;},qp:store.get('qp',null),saveQp:q=>store.set('qp',q),fenceD,FIELD,SKO_C:i=>SKO_C(i),G,opt,poster:()=>dyOn()?dyPoster():pfOn()?ppPoster():titleOn()&&!$('rkPanel').classList.contains('on')?ttlPoster():null,silh:()=>freeOn()&&!unlocked(FR.i),grade:()=>dyOn()?dyGrade(performance.now()):pfOn()?ppGrade():freeOn()?freeGrade(performance.now()):resOn()?[.36,.5]:titleOn()?titleGrade(performance.now()):null,cam:()=>dyOn()?dyCam(performance.now()):pfOn()?(ppTick(performance.now()),ppCam(performance.now())):freeOn()&&opt.mode==='game'?freeCam(performance.now()):resOn()?resCam(performance.now()):titleOn()?titleCam(performance.now()):introOn(performance.now())?introCam(performance.now()):hrShot(performance.now())?hrCam(performance.now()):cam,view:()=>dyOn()?{W,H,F:Math.min(H*1.4,W*2.9)}:pfOn()?ppView():({W,H,F:freeOn()?(opt.mode==='game'?Math.min(H*1.05,W*2.2):F):titleOn()?titleF():resOn()?H*1.22:introOn(performance.now())?Math.min(H*1.25,W*2.3):hrShot(performance.now())?Math.min(H*1.3,W*2.7):F}),isPitch:()=>isPitch(),theme:()=>curTheme(),get cageTheme(){return THEMES.cage},pscale:()=>LV().sc,pitcher:()=>LV(),batLook:()=>pfOn()||titleOn()&&PF&&(PF.num!==''||PF.uni!=='white')?ppLook():resOn()?RES.look:batLook(),mu:()=>pStats().mu,pt:pitchT,ball:ballNow,extra:now=>G.mode==='bc'&&G.fly?G.fly.filter(b=>now-b.t0<4000&&!(G.st==='batted'&&b===G.bat)).map(b=>batPos(b,now)).filter(Boolean):[],spin:spinNow,
  target:()=>{const done=G.pitch&&(G.st==='pitch'||G.st==='result'||G.st==='batted')&&performance.now()>G.tRel+120;return done?{x:G.pitch.plate.x,y:G.pitch.plate.y}:PG.tgt;},
  batter:now=>{if(pfOn())return ppBatter(now);if(freeOn())return {sw:null,L:0,S:0,aim:STANCE,hold:0,p:-1,mu:0,guide:0,lh:lhb()};if(resOn())return resBatter(now);if(titleOn())return titleBatter(now);const d=Math.min(.05,(now-holdT)/1000);holdT=now;const want=drag&&G.st==='ready'&&!G.swing?1:0;holdV+=(want-holdV)*Math.min(1,d*9);const sw=G.swing;
    return {sw,L:sw?(sw.L0??1):loadAmt(now),S:strideAmt(now),aim:sw?sw.aim:STANCE,hold:holdV,p:sw?(now-sw.t0)/sw.dur:-1,mu:G.mode==='career'?plStats().mu:0,guide:!isPitch()&&live()&&opt.guide!==false?(drag?1:.45):0,lh:lhb()};}};
/* 3Dの準備。通信の失敗や描画の中断では簡易表示に落とさず、作り直して3Dに戻す */
let glTier=0,GLB=false,glTry=0,glBody=null;const wait=ms=>new Promise(r=>setTimeout(r,ms));
const glHook=()=>glc.addEventListener('webglcontextlost',e=>{if(e.target===glc)glRebuild();});
let girlB=null,girlQ=0;async function getGirl(){girlQ=1;for(let i=0;i<4;i++){try{const r=await fetch(GD[i%GD.length]);if(!r.ok)throw r.status;girlB=await r.json();return;}catch(e){await wait(1500*(i+1));}}}
/* 近所の少年野球など、さくらが出る場面に来たら先に読んでおく */const girlOf=()=>{if(!girlB&&!girlQ&&GL3){const L=LV(),p=G.mode==='career'||G.st==='title'?[].concat(String(POOL[car.node]||'').split(' '),POOL[car.node]||[]):[];if(L&&L.id==='sakura'||p.includes('sakura')||p.includes(PIX('sakura')))getGirl();}return girlB;};
async function getBody(){for(let i=0;;i++){const c=new AbortController(),t=setTimeout(()=>c.abort(),45000);try{const r=await fetch(BD[i%BD.length],{signal:c.signal});if(!r.ok)throw r.status;return await r.json();}catch(e){if(i>=4)throw e;await wait(600*(i+1));}finally{clearTimeout(t);}}}
/* three.jsやengine.jsの読み込みが失敗していたら、もう一度取りに行く */
async function getLib(){for(const [k,q] of [['THREE','three.min.js'],['makeEngine','engine.js']])for(let i=0;!window[k];i++){if(i>=4)throw 'lib';await wait(500*i);const o=[...document.scripts].find(x=>x.src.includes(q));await new Promise(r=>{const n=document.createElement('script');n.src=i%2&&(q[0]==='t'?'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js':'https://cdn.jsdelivr.net/gh/2t4vcvpynk-commits/-@13a3956c6292/cdn/godaseki/engine.7319954c.js')||(i>2&&!NEWS||!o?q:o.src.split('?')[0])+'?r='+Date.now();n.onload=n.onerror=r;document.head.append(n);});}}
function newCanvas(){const n=glc.cloneNode(false);n.style.cssText='';glc.replaceWith(n);glc=n;glHook();}
async function glMake(mx=4){for(let i=0;;i++){try{const old=R3;R3=null;if(old)try{old.kill();}catch(e){}const n=window.makeEngine(engineAPI,glBody);R3=n;if(DEV)window.__R3=R3;R3.render(performance.now());if(R3.lost())throw 'lost';return;}catch(e){console.error('3D init failed',e);if(i>=mx)throw e;glTier=Math.min(2,glTier+1);await wait(500*(i+1));while(document.hidden)await wait(400);newCanvas();}}}
async function glRebuild(){if(GLB||!GL3)return;GLB=true;glTier=Math.min(2,glTier+1);if(++glTry>12){glOff('lost');GLB=false;return;}$('load').textContent='画面を準備しています…';$('load').hidden=false;
  try{await wait(250);while(document.hidden)await wait(300);newCanvas();await glMake();if(['ready','windup','pitch'].includes(G.st)&&!$('menu').classList.contains('on')&&!isPitch())nextPitch();}catch(e){glOff(e);}$('load').hidden=true;GLB=false;}
let glN=0,glLT=0,glSent=0;const glIn=/Twitter|Line\/|Instagram|FBA[NV]/i.test(navigator.userAgent);
function glOff(e){GL3=false;glc.style.display='none';document.body.classList.remove('gl');if(!glSent){glSent=1;let g='?';try{const c=document.createElement('canvas').getContext('webgl2');g=c?'ok':'none';const x=c&&c.getExtension('WEBGL_lose_context');x&&x.loseContext();}catch(_){g='err';}try{fetch(API+'gl3d',{method:'POST',headers:{'content-type':'text/plain'},body:JSON.stringify({why:String(e&&e.message||e).slice(0,120),gl:g,n:glTry})}).catch(()=>{});}catch(_){}}glChip();glLater();}
function glLater(){clearTimeout(glLT);if(++glN>30)return;glLT=setTimeout(glAgain,Math.min(20000,2500*glN));}
async function glAgain(){if(GL3||GLB)return;/* 打っている最中は待つ */if(document.hidden||['windup','pitch','batted','ready'].includes(G.st)&&!$('menu').classList.contains('on')){glLT=setTimeout(glAgain,900);return;}
  GLB=true;try{await getLib();if(!glBody)glBody=await getBody();glTier=2;newCanvas();await glMake(0);GL3=true;document.body.classList.add('gl');ttlT=performance.now();glChip();}catch(e){glc.style.display='none';GLB=false;glLater();return;}GLB=false;}
function glChip(){let b=$('glChip');if(GL3){if(b)b.remove();return;}if(b)return;b=document.createElement('div');b.id='glChip';b.innerHTML=`<span>${glIn?'今は簡易表示です。ブラウザ(Safariなど)で開くと3Dになります':'今は簡易表示です'}</span><button type="button">${glIn?'リンクをコピー':'3Dで開き直す'}</button>`;$('title').append(b);
  b.querySelector('button').addEventListener('click',async e=>{const t=e.currentTarget;if(!glIn){location.replace(location.pathname+'?r='+Date.now());return;}const u=PAGE_URL;try{await navigator.clipboard.writeText(u);t.textContent='コピーしました';}catch(_){prompt('このリンクをブラウザで開いてください',u);}});}
glHook();
(async()=>{try{const [,B]=await Promise.all([getLib(),getBody(),document.fonts?Promise.race([Promise.all([document.fonts.load('700 40px Oswald'),document.fonts.load('900 40px "Zen Kaku Gothic New"','目')]).catch(()=>{}),new Promise(r=>setTimeout(r,2500))]):0]);
  glBody=B;ttlT=performance.now();await glMake();GL3=true;document.body.classList.add('gl');ttlT=performance.now();}catch(e){console.error('3D init failed',e);glOff(e);}bootEnd();})();
function bootEnd(){if(!document.body.classList.contains('boot'))return;$('load').hidden=true;document.body.classList.remove('boot');titleGo();}
setTimeout(()=>{if(document.body.classList.contains('boot'))$('load').textContent='通信に時間がかかっています…';},15000);/* それでも進まないときだけ、簡易表示で遊べるようにする */setTimeout(()=>bootEnd(),90000);
/* ---------- loop ---------- */
let prevBall=null,glErr=0;
function frame(){if(GLB){requestAnimationFrame(frame);return;}const now=performance.now();hrTick(now);ffTick(now);flipUI(now);drawOvr(now);if(G.introB&&!introOn(now))endIntro();if(G.mode==='bc'&&G.st==='ready'&&$('menu').classList.contains('on'))G.tW=now+900;{const zt=isPitch()&&G.st!=='batted'?(W>H?2.4:3.1):hrSlow(now)&&!calm.matches?1.22:1;camZoom+=(zt-camZoom)*(Math.abs(zt-camZoom)<.01?1:.12);F=F0*(madCut(now)?2.45:camZoom);}
  if(G.st==='ready'&&now>=G.tW){G.st='windup';G.tW=now;G.tRel=now+(G.mode==='bc'?1000:(G.pitch&&G.pitch.tmp||(LV().tempo?rnd(...LV().tempo):REL_T))*1000);if(G.mode==='bc')auMachine(G.tRel);}
  if(G.st==='pitch'&&isPitch()){const t=(now-G.tRel)/1000;
    if(G.mode==='sko'){if(t>=G.pitch.plate.t)skoResolve();}
    else if(!G.aiDone&&t>=G.pitch.cz.t-.2){G.aiDone=true;aiDecide(now);}}
  if(G.st==='windup'&&!G.stepS&&G.mode!=='bc'&&now>=G.tRel-190){G.stepS=1;auStep();}if(G.st!=='windup')G.stepS=0;
  if(G.st==='windup'&&now>=G.tRel){G.st='pitch';auBallPass(G.tRel+G.pitch.plate.t*1000-25,G.pitch.kmh);}
  if(G.swing&&!G.swing.done&&now>=G.swing.tc&&(G.st==='pitch'||G.st==='windup'||G.st==='ready')){if(G.st==='ready')G.tRel=0;evalSwing(now);}
  if(G.st==='pitch'){const t=(now-G.tRel)/1000;
    if(t>=G.pitch.plate.t+.06&&!G.pitch.gunShown){G.pitch.gunShown=true;showGun();}
    if(t>=G.pitch.path.pts.length/3000&&!(G.swing&&!G.swing.done)){sMitt();callPitch();}}
  if(G.st==='batted'){const t=(now-G.bat.t0)/1000;
    if(G.fielder){const f=G.fielder.f,u=Math.max(0,Math.min(1,(t-f.re)/Math.max(.01,G.fielder.t-f.re)));f.cx=f.x+(G.fielder.x-f.x)*u;f.cz=f.z+(G.fielder.z-f.z)*u;}
    const bp=bPos(G.bat.b,Math.min(t,G.bat.endT));const ty=Math.atan2(bp[0]-cam.x,bp[2]-cam.z),hd=Math.hypot(bp[0]-cam.x,bp[2]-cam.z);
    const tp=Math.max(-.9,Math.min(.75,-Math.atan2(bp[1]-cam.y,hd)+.12));const k=G.mode==='bc'?0:hrSlow(now)?.02:Math.min(1,.09+t*.02);if(G.flip&&G.flip.w0){const B=camBase(),yw=lhb()&&G.flip.px!==undefined?Math.max(B.yaw,Math.atan2(G.flip.px-cam.x,G.flip.pz-cam.z)-.06):B.yaw;cam.yaw+=(yw-cam.yaw)*.06;cam.pitch+=(B.pitch*.6-cam.pitch)*.06;}/* 歩き出したら打球から打者へ視線を戻す */else{cam.yaw+=(ty-cam.yaw)*k;cam.pitch+=(tp-cam.pitch)*k;}
    if(G.mode==='bc'){if(t>.6)nextPitch();}else{if(t>.5&&!$('mini').classList.contains('on')){$('mini').classList.add('on');}
    if(t>Math.min(.9,G.bat.endT)&&!$('banner').classList.contains('on')){banner(G.res.big,G.res.cls,G.res.sub,G.res.ana);crowdR(G.res.cls==='hr'?'hr':G.res.cls==='hit'?'hit':/ファウル$/.test(G.res.big)?'foul':'out');}
    /* 早送り中は時計も速いので、捕ってからの間もその分のばす */if(t>G.bat.endT+(G.bat.ff?.6*FF_R:G.bat.out?.7:1.8)&&!flipBusy(now)){G.st='result';G.tEnd=now+400;updBoard();}}}
  /* 球速と球種は、当たっても空振りでも見逃しても毎球出す。次の投球動作に入ったら消す */
  if((G.st==='batted'||G.st==='result')&&G.mode!=='sko'&&G.pitch&&!G.pitch.gunShown){G.pitch.gunShown=true;showGun();}
  if(G.st==='windup'&&G.mode!=='bc')$('gun').classList.remove('on');
  if(G.st==='result'&&now>=G.tEnd)nextPitch();madCamTick(now);
  if(G.st==='ready'||G.st==='windup'||G.st==='paim'||G.st==='pwind'){const CB=camBase();cam.yaw+=(CB.yaw-cam.yaw)*.15;cam.pitch+=(CB.pitch-cam.pitch)*.15;}

  /* 3Dのときは上に重ねる2Dの画面を使わないので、小さくして重ね合わせの負担をなくす */{const n=!GL3||isPitch()||G.mode==='sko';if(n!==cvOn){cvOn=n;cv.width=n?W*DPR:1;cv.height=n?H*DPR:1;}}
  ctx.setTransform(DPR,0,0,DPR,0,0);
  const pt=G.st==='pwind'?Math.min(.9,(now-G.tHold)/1000*1.5):G.st==='windup'?(now-G.tW)/1000:(G.st==='ready'||G.st==='title'||G.st==='paim'||G.st==='skoEnd')?0:Math.min(KF[4].t,REL_T+(now-G.tRel)/1000);
  let curBall=null,prevBall=null;
  if(G.st==='pitch'&&(now-G.tRel)/1000<(G.mode==='sko'?G.pitch.plate.t:G.pitch.path.pts.length/3000)){const t=(now-G.tRel)/1000;curBall=ballAt(G.pitch.path,t);prevBall=ballAt(G.pitch.path,Math.max(0,t-.016));}
  if(G.st==='batted'){const t=(now-G.bat.t0)/1000;const bb=G.bat;const pos=tt=>{if(bb.tNet!=null&&tt>bb.tNet){const q=bPos(bb.b,bb.tNet),u=tt-bb.tNet;return [q[0],Math.max(.04,q[1]-4.9*u*u),q[2]]}return bPos(bb.b,tt)};
    if(t<=bb.endT+.05||bb.b.hr){curBall=pos(t);prevBall=pos(Math.max(0,t-.016));}}
  if(!GL3&&document.body.classList.contains('boot')){requestAnimationFrame(frame);return;}
  if(GL3){if(cvOn)ctx.clearRect(0,0,W,H);applySky(G.mode==='bc'||G.mode==='sko'?THEMES.cage:curTheme());/* 進路図は不透明なので、その裏の球場は描かない */if(!$('mapPanel').classList.contains('on'))try{R3.render(now);}catch(e){console.error(e);if(++glErr>30){glErr=0;glRebuild();}}drawSkoNums();}
  else{if(G.mode==='bc')drawCage(now);else{drawScene();drawFielders();}
  if(G.mode!=='bc')drawPitcher(Math.max(0,pt));}
  if(curBall&&!GL3)drawBall(...curBall,...prevBall);
  if(G.st==='batted')drawMini();
  if(!GL3&&G.st!=='title')drawBatter(now);
  requestAnimationFrame(frame);}

/* ---------- UI ---------- */
/* ---------- フリー打席: 投手が3Dでマウンドに立ち、投げてみせる選択画面 ---------- */
const FR={i:0,th:'night',t0:0,tm:0},freeOn=()=>G.st==='title'&&$('title').classList.contains('on')&&!$('freeSec').hidden;
const freeT=now=>{if(!unlocked(FR.i))return 0;const t=(now-FR.t0)/1000-1.1;return t<0?0:Math.min(2.35,t%6.4);};
const freeCam=now=>{const d=DIFF[FR.i],k=d.sc/1.117,m=d.lefty?1:-1,w=Math.sin((now-FR.t0)/3800)*.05,low=d.form==='under'?.2:0;return {x:m*(1.15+w)*k,y:(.98-low)*k,z:18.44-7.5*k,yaw:m*(-.15-w*.1),pitch:.035+low*.1};};
/* 投げ終わりから構えへ戻る瞬間と、投手の入れ替わりは一瞬暗くしてつなぐ */
function freeGrade(now){if(opt.mode!=='game')return [.5,.7];const a=(now-FR.t0)/1000,t=a-1.1,u=t%6.4,dip=t<0?1:Math.min(1,(t<6.4?1:u/.18),(6.4-u)/.18),day=/^(night|dome|mlb|ws|nightpark)$/.test(FR.th)?0:1;if(!unlocked(FR.i))return [(day?.42:1.05)*Math.min(1,a/.3),.12];return [(day?.62:.95)*Math.min(1,a/.3)*Math.max(0,dip),.9];}
function freeGo(i){i=(i+DIFF.length)%DIFF.length;FR.i=i;FR.t0=performance.now();if(unlocked(i)&&opt.role!=='P'){opt.lv=i;store.set('opt',opt);}clearTimeout(FR.tm);FR.tm=setTimeout(freeTheme,unlocked(i)?220:0);renderLv();
  const b=$('lvSeg').querySelector('.on');if(b)$('lvSeg').scrollTo({left:b.offsetLeft-$('lvSeg').clientWidth/2+25,behavior:'smooth'});}
function freeTheme(){if(unlocked(FR.i))FR.th=opt.th==='auto'?AUTOTH[DIFF[FR.i].g]:opt.th||'night';}
function freeOpen(){setCamBase();sideUI();if(!unlocked(opt.lv??0))opt.lv=DIFF.reduce((a,d,i)=>unlocked(i)?i:a,0);FR.i=opt.lv;freeTheme();setMode(opt.mode);freeGo(opt.lv);for(const id of ['thSeg','spdSeg','typeSeg']){const b=$(id).querySelector('.on');if(b)$(id).scrollLeft=b.offsetLeft-$(id).offsetLeft-20;}}
function renderLv(){const d=DIFF[FR.i],ok=unlocked(FR.i),mx=d.cap||0;
  $('lvSeg').innerHTML=DIFF.map((d,i)=>(i&&d.g!==DIFF[i-1].g?'<i></i>':'')+(unlocked(i)?`<button data-l="${i}" class="${i===FR.i?'on':''}" style="background:${(d.look||{}).shirt||'#e9e7df'};color:${/^#f/i.test((d.look||{}).ink||'')&&!(d.look||{}).shirt?'#222':(d.look||{}).ink||'#1b2a4a'};--cap:${(d.look||{}).hat||'#1b2a4a'}" aria-label="${d.n}">${(d.look||{}).num||''}</button>`:`<button data-l="${i}" class="lock ${i===FR.i?'on':''}" aria-label="未解放">?</button>`)).join('');
  $('frInfo').innerHTML=ok?`<div class="g">${PGROUP[d.g]}</div><h2 class="${d.n.length>5?'lg':''}">${d.n}</h2><p>${d.role}</p><div class="n"><span><b>${d.fb}</b><small>km/h</small></span><span><b>${d.cm}</b><small>cm</small></span><span><b>${d.lefty?'左':'右'}</b><small>投げ</small></span></div>`
    :`<div class="g">${PGROUP[d.g]}</div><h2>？？？</h2><p>まだ対戦していない投手</p><div class="lk">キャリアで対戦すると解放</div>`;
  $('startBtn').disabled=opt.mode==='game'&&!ok;$('startBtn').textContent=opt.mode==='bc'?'打席に入る':ok?`${d.n}と対戦`:'未解放';
  $('lvSeg2').innerHTML=PGROUP.map((g,k)=>`<div class="lvh">${g}</div>`+DIFF.map((d,i)=>d.g!==k?'':unlocked(i)?`<button data-l="${i}" class="${i===opt.lv?'on':''}">${d.n}<small>${d.role}</small><small>${d.fb}km/h ・ ${d.cm}cm${d.lefty?' ・ 左':''}</small></button>`:'<button disabled>？？？<small>未解放</small></button>').join('')).join('');
  $('thSeg').innerHTML=PARKLIST.map(([k,n])=>`<button data-th="${k}" class="${k===(opt.th||'night')?'on':''}">${n}</button>`).join('');}
function setLv(i){if(!unlocked(i))return;if(opt.role==='P')opt.blv=i;else opt.lv=i;store.set('opt',opt);renderLv();}
$('lvSeg').addEventListener('click',e=>{const b=e.target.closest('[data-l]');if(b)freeGo(+b.dataset.l);});$('lvSeg2').addEventListener('click',e=>{const b=e.target.closest('[data-l]');if(b){FR.i=+b.dataset.l;setLv(FR.i);}});
$('frPrev').addEventListener('click',()=>freeGo(FR.i-1));$('frNext').addEventListener('click',()=>freeGo(FR.i+1));
{let x0=null;const el=$('frStage');el.addEventListener('pointerdown',e=>{x0=e.clientX;});addEventListener('pointerup',e=>{if(x0==null)return;const d=e.clientX-x0;x0=null;if(freeOn()&&opt.mode==='game'&&Math.abs(d)>36)freeGo(FR.i+(d<0?1:-1));});}
$('thSeg').addEventListener('click',e=>{const b=e.target.closest('[data-th]');if(b){const x=$('thSeg').scrollLeft;opt.th=b.dataset.th;store.set('opt',opt);freeTheme();renderLv();$('thSeg').scrollLeft=x;}});
renderLv();
const SPEEDS=[80,90,100,110,120,130,140,150,160,170];
function renderSpd(){for(const id of ['spdSeg','spdSeg2'])$(id).innerHTML=SPEEDS.map(v=>`<button data-v="${v}" class="${v===opt.spd?'on':''}">${v}</button>`).join('');}
function setSpd(v){opt.spd=v;store.set('opt',opt);renderSpd();bcBig();if(G.mode==='bc'&&G.bc)updBoard();}
function bcBig(){$('bcBig').innerHTML=`<b>${opt.spd}</b><small>km/h</small><p>${(BC_TYPES.find(x=>x[0]===(opt.bcType||'FB'))||[0,''])[1]} ・ ${(opt.bcCourse??4)===9?'コースはランダム':crsN(opt.bcCourse??4)}</p>`;}
for(const id of ['spdSeg','spdSeg2'])$(id).addEventListener('click',e=>{const b=e.target.closest('[data-v]');if(b)setSpd(+b.dataset.v);});
const CRS_N=['内角高め','高め','外角高め','内角','ど真ん中','外角','内角低め','低め','外角低め'];/* 内・外は打者から見た向き。左打ちでは入れ替わる */const swp=t=>lhb()&&t?t.replace(/[内外]/g,c=>c==='内'?'外':'内'):t,crsN=i=>swp(CRS_N[i]);
function renderBcPick(){const ty=opt.bcType||'FB',cr=opt.bcCourse??4;
  for(const id of ['typeSeg','typeSeg2'])$(id).innerHTML=BC_TYPES.map(([k,n])=>`<button data-t="${k}" class="${k===ty?'on':''}">${n}</button>`).join('');
  const lab=['内角','真ん中','外角'],hl=['高め','真ん中','低め'];
  $('crsSeg').innerHTML=`<div class="z">${[0,1,2,3,4,5,6,7,8].map(i=>`<button data-c="${i}" class="${i===cr?'on':''}" aria-label="${crsN(i)}">${swp(['内高','高め','外高','内','中','外','内低','低め','外低'][i])}</button>`).join('')}</div><button class="rnd ${cr===9?'on':''}" data-c="9">コースはランダム</button>`;bcBig();
  $('crsSeg2').innerHTML=`<div></div><div class="zone">${[0,1,2,3,4,5,6,7,8].map(i=>`<button data-c="${i}" class="${i===cr?'on':''}">${crsN(i)}</button>`).join('')}</div><button class="rnd ${cr===9?'on':''}" data-c="9">コースはランダム</button>`;}
for(const id of ['typeSeg','typeSeg2'])$(id).addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(b){opt.bcType=b.dataset.t;store.set('opt',opt);renderBcPick();}});
for(const id of ['crsSeg','crsSeg2'])$(id).addEventListener('click',e=>{const b=e.target.closest('[data-c]');if(b){opt.bcCourse=+b.dataset.c;store.set('opt',opt);renderBcPick();}});
renderBcPick();
setTimeout(()=>setRole(opt.role||'B'),0);
const MODES={B:[['game','打席勝負','投手と1打席ずつ'],['bc','バッティングセンター','マシンで30球']],P:[['pgame','打者と対戦','イニングを投げる'],['sko','ストラックアウト','12球で9枚']]};
function setMode(m){const list=MODES[opt.role];if(!list.some(x=>x[0]===m))m=list[0][0];opt.mode=m;store.set('opt',opt);
  $('modeSeg').innerHTML=list.map(([k,n])=>`<button data-m="${k}" class="${k===m?'on':''}">${n}</button>`).join('');
  $('gameOpts').hidden=!(m==='game'||m==='pgame');$('bcOpts').hidden=m!=='bc';if(freeOn())G.mode=m==='bc'?'bc':'title';renderLv();}
$('modeSeg').addEventListener('click',e=>{const b=e.target.closest('[data-m]');if(b)setMode(b.dataset.m);});
/* 投手モードは休止中。戻すときは PITCH_MODE=true と roleSeg の hidden を外す */
const PITCH_MODE=false;
function setRole(r){if(!PITCH_MODE)r='B';opt.role=r;store.set('opt',opt);car=r==='P'?carP:carB;document.querySelectorAll('[data-r]').forEach(b=>b.classList.toggle('on',b.dataset.r===r));setMode(opt.mode);
  showHomeNote();}
document.querySelectorAll('[data-r]').forEach(b=>b.addEventListener('click',()=>setRole(b.dataset.r)));
renderSpd();
function showHomeNote(){if(dyUp)dyNote();const fresh=car.path.length===0&&!(car.ph.pa||car.ph.bf);$('careerNote').textContent=car.over||fresh?'':`続きから\n${NODES[car.node].n}${car.gpa?` ${car.gpa+1}打席目`:''}`;$('goCareer').querySelector('b').textContent=car.over?'もう一度、少年野球から':'打席に立つ';
  /* 題字の五文字 = 直近の5打席(0凡退 1出塁 2本塁打) */
  const L=car.l5||[],n=L.length;[...$('ttl').children].forEach((e,i)=>{e.style.setProperty('--i',i);e.setAttribute('class',i<n?['o','h','r'][L[i]]:'');});
  const hr=L.filter(x=>x===2).length,on=L.filter(x=>x>0).length;$('ttlSub').textContent=n===5?`直近5打席、出塁${on}${hr?`、本塁打${hr}`:''}。`:'打てばスター街道、打てなければ草野球。';}
let ttlT=0;
function titleGo(){ttlT=performance.now();const e=$('ttl');e.classList.remove('an','pre');void e.offsetWidth;e.classList.add('an');}
const titleOn=()=>G.st==='title'&&$('title').classList.contains('on')&&$('freeSec').hidden;
/* 題字が一文字ずつ灯るのに合わせて球場も明るくなり、最後の一文字のあとで振る */
const TSW=10500,ttlSwing=now=>{const u=(now-ttlT-2500)%TSW;return now-ttlT<2500-700?-9999:now-ttlT<2500?now-ttlT-2500:u>TSW-700?u-TSW:u;};
let ttlSw=null;
function titleBatter(now){const u=ttlSwing(now),dur=330;if(u<0||u>dur*3.6){ttlSw=null;const k=sm01(Math.max(0,Math.min(1,(u+700)/600)));return {sw:null,L:u<0?k:0,S:u<0?sm01(Math.max(0,(u+330)/330)):0,aim:STANCE,hold:0,p:-1,mu:0,guide:0};}
  if(!ttlSw)ttlSw={t0:now-u,dur,aim:{x:.05,y:.9,z:.35},L0:1};return {sw:ttlSw,L:1,S:1,aim:ttlSw.aim,hold:0,p:u/dur,mu:0,guide:0};}
/* 題字「人生/五打席」は3Dの中、打者のすぐ後ろに立てる。5文字は直近5打席で、照明と一緒に1つずつ点く */
const titleCam=now=>{const t=(now-ttlT)/1000,e=1-Math.exp(-t/2.4),L=W>H,a=.80+Math.sin(t*.13)*.07-.16*(1-e),r=4.35+.5*(1-e),x=-1+Math.cos(a)*r,z=Math.sin(a)*r,F=titleF();return {x,y:.42,z:-z,yaw:Math.atan2(-1-x,z)+(L?.16:0),pitch:-Math.atan2(.70,r)+(L?.02:.12*H/F)};};
const titleF=()=>Math.min(H*1.42,W*3.1);
const ttlLit=now=>{const t=(now-ttlT)/1000-.35;return Math.max(0,Math.min(5,Math.floor(t/.3)+1));};
function titleGrade(now){return [.10+.62*Math.min(1,(ttlLit(now)+Math.max(0,Math.min(1,((now-ttlT)/1000-.35)/1.5))*2)/7),.92];}
const TTP={cv:document.createElement('canvas'),key:'',n:1e6,P:null};
function ttlPoster(){const now=performance.now(),k=ttlLit(now),st=[...$('ttl').children].map(e=>e.getAttribute('class')||''),land=W>H,h=1280,w=Math.round(h*W/H),hs=$('homeSec').offsetHeight||260,key=[k,st,w,hs].join();
  if(key!==TTP.key){TTP.key=key;const cv=TTP.cv;if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}const c=cv.getContext('2d');c.clearRect(0,0,w,h);if(!TTP.P)TTP.P=[0,1,2,3,4].map(i=>new Path2D(glyph(i)));const u=h/H;let z,at;
    if(land){z=Math.min(w*.19,h*.5);at=i=>[w*.5-z*2.5+z*i,h*.16];}
    else{const y0=14*u,y1=(H-hs+26)*u;z=Math.min(w*.53,(y1-y0)/3.5);const g=Math.max(0,(w-z*2)/2)*.42;at=i=>i<2?[w-z-g,y0+z*i]:[g,y0+z*(i-2+.5)];}
    for(let i=0;i<5;i++){const [x,y]=at(i),q=i<k?st[i]:'x';c.save();c.translate(x+z*.02,y);c.scale(z/1000*.97,z/1000*.97);if(q==='o'||q==='x'){c.lineWidth=q==='x'?5:11;c.strokeStyle=q==='x'?'rgba(255,255,255,.16)':'rgba(255,255,255,.8)';c.stroke(TTP.P[i]);}else{c.fillStyle=q==='h'?'#ffa31f':q==='r'?'#ffd15a':'#ffffff';if(q==='r'){c.shadowColor='#ff8a1a';c.shadowBlur=60;}c.fill(TTP.P[i]);}c.restore();}
    TTP.n++;}
  return {cv:TTP.cv,n:TTP.n,b:2.05,o:1};}
function subPage(id){const was=!$('freeSec').hidden;$('title').classList.toggle('free',id==='freeSec');for(const k of ['homeSec','freeSec','howSec'])$(k).hidden=k!==id;$('title').classList.toggle('sub',id!=='homeSec');if(id==='freeSec')freeOpen();else if(was){G.mode='title';if(id==='homeSec')titleGo();}}
function showHome(){G.dp=null;subPage('homeSec');$('ptypes').classList.remove('on');G.mode='title';car=opt.role==='P'?carP:carB;showHomeNote();$('title').classList.add('on');titleGo();if(PF){pfBtn();pfFlush();dyFresh();}}
$('goFree').addEventListener('click',()=>subPage('freeSec'));$('goHow').addEventListener('click',()=>subPage('howSec'));
for(const k of ['backHome','backHow'])$(k).addEventListener('click',()=>subPage('homeSec'));
$('sndNote').hidden=!(/iPhone|iPad|iPod/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);/* マナーモードでゲームの音が消えるのはiPhone・iPadだけ */
$('goCareer').addEventListener('click',()=>{audio();car=opt.role==='P'?carP:carB;if(car.over)resetCar();G.mode=car.role==='P'?'pcareer':'career';$('title').classList.remove('on');phaseIntro();});
const avgS=(h,ab)=>ab?(h/ab).toFixed(3).replace(/^0/,''):'.---';
const escH=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function pathHTML(){return car.path.map(r=>`<li class="done"><span>${escH(r.n)}</span><em>${escH(r.line)}</em></li>`).join('')+(car.over?'':`<li class="cur"><span>${escH(NODES[car.node].n)}</span><em>いまここ</em></li>`);}
function phStatsHTML(p,lbl){if(car.role==='P')return [[p.outs?(p.r*27/p.outs).toFixed(2):'-.--',lbl+'防御率'],[p.k,'奪三振'],[p.h,'被安打'],[p.r,'失点']].map(([v,l])=>`<div><b>${v}</b><span>${l}</span></div>`).join('');return [[avgS(p.h,p.ab),lbl+'打率'],[p.h,'安打'],[p.hr,'本塁打'],[p.bb,'四球']].map(([v,l])=>`<div><b>${v}</b><span>${l}</span></div>`).join('');}
function cpShow(kick,title,text,goal,go,restart,statsHTML){$('cpKick').textContent=kick;$('cpTitle').textContent=title;$('cpText').textContent=text;$('cpGoal').textContent=goal;$('cpGoal').hidden=!goal;
  $('cpStats').innerHTML=statsHTML||phStatsHTML(car.tot,'通算');$('cpLadder').innerHTML=pathHTML();$('cpHome').hidden=false;$('mapPanel').classList.remove('on');$('cpGo').textContent=go;$('cpGo').hidden=!go;$('cpRestart').hidden=!restart;
  hideBanner();$('gun').classList.remove('on');$('mini').classList.remove('on');G.st='title';$('carPanel').classList.add('on');}
const txR=s=>car.role==='P'?[['サヨナラの一打','最後の一球'],['優勝の一打','優勝の一球'],['決勝の一打','決勝の一球'],['4番打者','エース'],['エース企業','強豪企業'],['4番','エース'],['最年少のエース','最年少の先発'],['店長が3番、自分がエース','店長が捕手、自分が投手'],['ひと振り','一球'],['打撃','投球'],['打球','速球'],['トップ打者','トップ投手'],['打者','投手'],['最後の打席','最後のマウンド'],['5打席','3イニング'],['あとは打つだけ','あとは投げるだけ'],['硬球を打った','硬球を投げた'],['バット1本','右腕1本'],['バットを','グラブを'],['打てるやつ','投げられるやつ'],['硬球が打てる','硬球が投げられる'],['硬球、打って','硬球、投げて'],['国で打ちたかった','国で投げたかった'],['代打の切り札','中継ぎの切り札'],['まだ振っている','まだ投げている'],['誰より振っている','誰より投げている'],['即スタメン','即先発'],['開幕スタメン','開幕ローテ'],['スタメン表','登板表'],['スタメン','ローテ']].reduce((t,[a,b])=>t.split(a).join(b),String(s)):s;
/* ---------- 進路マップ ---------- */
/* 進路の木: 選ばれた道から次の3本が伸びる。DX=列の間隔 VY=枝の間隔 */
const DX=232,VY=150,MR=34;let mapT=0,mapT2=0,mapK=1,mapY=[],mapY0=0;
const ageOf=()=>`${car.age}歳`;
const svgT=(x,y,txt,cls)=>{const a=txR(txt).split('|');return a.map((t,i)=>`<text class="${cls}" x="${x}" y="${y+(i-(a.length-1)/2)*16+5}">${escH(t)}</text>`).join('');};
function forkPath(x,y,r){const bx=x+158;return `M${x+MR} ${y}H${bx}V${y+(r-1)*VY}H${x+DX-MR}`;}
const lbOf=o=>(o[3]||(NODES[o[0]]||{short:'引退'}).short);
/* 丸の右に出る小さな3本の枝。opts があれば行き先の名前つき(下の道だけ) */
function twig(x,y,opts,cls){let g=`<g class="tw ${cls}">`;for(let r=0;r<3;r++){const ty=y+(r-1)*33;g+=`<path d="M${x+MR} ${y}h12V${ty}h12"/><circle cx="${x+MR+28}" cy="${ty}" r="3.6"/>`;if(opts)g+=`<text x="${x+MR+37}" y="${ty+4}">${escH(txR(lbOf(opts[r])).replace('|',''))}</text>`;}return g+'</g>';}
function mapSVG(reveal){let L='',N='',Go='';const P=car.path;let y=0;const X=i=>i*DX;mapY=[0];
  P.forEach((e,i)=>{const x=X(i),opts=NODES[e.id].next,known=e.t>=0&&e.t<3,last=i===P.length-1,an=reveal&&last,lt=an?' late':'',t=known?e.t:1;
    N+=circle3(x,y,NODES[e.id].short,'past',`${i}:s`);
    for(let r=0;r<3;r++){const yy=y+(r-1)*VY;if(!known&&r!==1)continue;L+=`<path class="ln" d="${forkPath(x,y,r)}"/>`;if(an)N+=circle3(X(i+1),yy,'?','lock pre','next')+twig(X(i+1),yy,null,'dim pre');
      if(r===t){Go+=`<path class="go${an?' an':''}" pathLength="1" d="${forkPath(x,y,r)}"/>`;if(last){const lb=known?lbOf(opts[r]):NODES[car.node].short;N+=circle3(X(i+1),yy,lb,'now'+lt,`${i}:${r}`);}}
      else if(r<t)N+=circle3(X(i+1),yy,'?','lock'+lt,`${i}:${r}`)+twig(X(i+1),yy,null,'dim'+lt);
      else{const M=NODES[opts[r][0]];N+=circle3(X(i+1),yy,lbOf(opts[r]),'low'+lt,`${i}:${r}`)+(M?twig(X(i+1),yy,M.next,'nm'+lt):'');}}
    y+=(t-1)*VY;mapY.push(y);});
  const n=P.length;if(!n)N+=circle3(0,y,NODES[car.node].short,'now','cur');
  if(!car.over){const c=reveal?' late':'';for(let r=0;r<3;r++){L+=`<path class="ln${c}" d="${forkPath(X(n),y,r)}"/>`;N+=circle3(X(n+1),y+(r-1)*VY,'?','lock'+c,'next')+twig(X(n+1),y+(r-1)*VY,null,'dim'+c);}}
  const bh=$('mapBox').clientHeight||440,x0=-MR-20,W=X(n+1)+MR+(car.over?130:60)-x0,y0=Math.min(...mapY)-VY-250,H=Math.max(...mapY)+VY+250-y0;mapY0=y0;mapK=Math.min(1.1,Math.max(.66,(bh-10)/(2*VY+2*MR+16)));
  return `<svg width="${W*mapK}" height="${H*mapK}" viewBox="${x0} ${y0} ${W} ${H}" role="img" aria-label="進路マップ">${L}${Go}${N}</svg>`;}
function mapLook(i,smooth,vi=i){const el=$('mapBox'),left=Math.max(0,i*DX*mapK-2),top=(mapY[vi]-mapY0)*mapK-el.clientHeight/2;if(smooth&&el.scrollTo)el.scrollTo({left,top,behavior:'smooth'});else{el.scrollLeft=left;el.scrollTop=top;}}
function circle3(x,y,label,cls,k){return `<g class="nd ${cls}" data-k="${k}"><circle cx="${x}" cy="${y}" r="${MR}"/>${label==='?'?`<text class="q" x="${x}" y="${y+8}">?</text>`:svgT(x,y,label,'nm')}</g>`;}
function mapInfo(k,t,x,sub){$('mpKick').textContent=k;$('mpTitle').textContent=t;$('mpText').textContent=x;$('mpSub').textContent=sub||'';$('mpSub').hidden=!sub;}
/* 進路が決まるたびに1つだけ。選ぶまで次の打席には進めない */
/* 能力は数字を出さず、横長のゲージで見せる。一つの人生で伸ばせるのは最大12回なので、全部振ると満タンになる */
const upPct=n=>Math.min(100,28+6*n);
/* 打席: 人生を始めるときに選び、その人生が終わるまで変えられない。フリー打席はいつでも変えられる */
const sideOpen=()=>car.role!=='P'&&!car.over&&!car.batOK;
function sideUI(){for(const [id,v] of [['frSide',opt.bat],['dySide',opt.bat]])$(id).querySelectorAll('button').forEach(b=>{const on=(v==='L'?'L':'R')===b.dataset.b;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);});document.body.classList.toggle('lh',lhb());}
$('mpSide').addEventListener('click',e=>{const b=e.target.closest('[data-b]');if(!b||!sideOpen()||$('mapPanel').classList.contains('wait'))return;audio();car.bat=b.dataset.b;car.batOK=1;saveCar();sideUI();startStage();});
$('frSide').addEventListener('click',e=>{const b=e.target.closest('[data-b]');if(!b)return;audio();opt.bat=b.dataset.b;store.set('opt',opt);if(freeOn())setCamBase();sideUI();renderBcPick();});
function upShow(){$('mpSide').hidden=!sideOpen();sideUI();const b=$('mpUp');b.hidden=!!car.over||!car.pk&&!car.path.length;if(b.hidden)return;b.classList.toggle('see',!car.pk);
  for(const k of ['um','up']){const e=b.querySelector(`[data-u=${k}]`),n=car[k]||0;e.className='';e.disabled=!car.pk;const s=e.querySelector('s');s.style.transition='none';s.style.width=upPct(n)+'%';void s.offsetWidth;s.style.transition='';e.querySelector('u').style.width=upPct(n+1)+'%';}}
$('mpUp').addEventListener('click',ev=>{const e=ev.target.closest('[data-u]');if(!e||!car.pk||$('mapPanel').classList.contains('wait'))return;audio();car.pk=0;car[e.dataset.u]=(car[e.dataset.u]||0)+1;saveCar();
  $('mpUp').querySelectorAll('button').forEach(x=>{x.disabled=true;x.classList.add(x===e?'got':'no');});e.querySelector('s').style.width=upPct(car[e.dataset.u])+'%';buzz(25);
  if(AC){const t=AC.currentTime;tone(t,240,760,.8,.07,'triangle',0,.05);[784,1047,1319].forEach((q,i)=>tone(t+.8+i*.06,q,q,.6,.08,'sine',0,.01));}
  const me=car;setTimeout(()=>{if(car===me&&$('mapPanel').classList.contains('on')&&!car.over)curInfo(true);},1250);});
function curInfo(head){const N=NODES[car.node],P=car.role==='P',mid=P?car.ph.bf>0:car.ph.pa>0;const e=car.path[car.path.length-1],o=e&&e.t>=0?NODES[e.id].next[e.t]:null;
  mapInfo(`${N.era} ・ ${ageOf()}`,head&&o?txR(o[1]):N.n,txR(head&&o?o[2]:N.txt),P?`${N.cup} ・ ${PINN}イニング(最速${nodeP(car.node).kmh}km/h ・ ${nodeTypes(car.node).length}球種)`:'');if(!P)upShow();
  $('mpGo').textContent=mid?(P?'試合の続きから':`${car.gpa+1}打席目から再開`):P?`${N.n}のマウンドへ`:`${N.n}の打席へ`;}
/* ---------- 全体マップのオープニング: 全部の人生 → 自分の一点へズーム ---------- */
let ovr=null;
const EDGES=(()=>{const o=[],seen={};for(const a in NODES)NODES[a].next.forEach(([b],i)=>{if(NODES[b]&&a!==b&&!seen[a+b]){seen[a+b]=1;o.push([a,b,i]);}});return o;})();
function openMap(){showMap(false);if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;const c=$('mapBox').querySelector('.nd.now circle');if(!c)return;
  const q=c.getBoundingClientRect(),fresh=!car.path.length&&!car.gpa,cv=$('ovr');cv.width=innerWidth*DPR;cv.height=innerHeight*DPR;cv.style.opacity=1;cv.hidden=false;$('ovrT').textContent=fresh?'ここから、どこへでも行ける。':`${ageOf()}。いま、ここにいる。`;
  const w=innerWidth,h=innerHeight,s0=w*.86/(13*150),ry=h*.66/9.4/s0,pos={};for(const k in NODES){const a=NODES[k].at;pos[k]=[a[0]*150,a[1]*ry];}
  const lit={},ids=[...car.path.map(e=>e.id),car.node];ids.forEach((k,i)=>{lit[k]=1;if(i)lit[ids[i-1]+'>'+k]=1;});
  ovr={t0:performance.now(),grow:fresh?1700:500,hold:fresh?1500:1100,zoom:1900,fade:450,w,h,pos,lit,tx:q.left+q.width/2,ty:q.top+q.height/2,s1:q.width/2/MR,s0,cx:13*75,cy:4.7*ry,me:pos[car.node],dots:Array.from({length:34},()=>({e:EDGES[Math.random()*EDGES.length|0],o:Math.random(),v:.35+Math.random()*.5}))};
  if(AC){const t=AC.currentTime;[196,294,392,494,587].forEach((f,i)=>tone(t+.15+i*(fresh?.3:.1),f,f,2.6,.035,'sine',(i-2)*.3,.3));const z=t+(ovr.grow+ovr.hold)/1000;nb(z,1.5,'bandpass',500,.7,.12,0,.7);tone(z+1.7,784,784,1.4,.07,'sine',0,.01);}}
function endOvr(){ovr=null;$('ovr').hidden=true;$('ovrT').classList.remove('on');}
function drawOvr(now){if(!ovr)return;const O=ovr,cv=$('ovr'),c=cv.getContext('2d'),t=now-O.t0,z0=O.grow+O.hold,u=Math.max(0,Math.min(1,(t-z0)/O.zoom)),e=u<.5?8*u*u*u*u:1-Math.pow(-2*u+2,4)/2,f=Math.max(0,Math.min(1,(t-z0-O.zoom)/O.fade));
  if(!$('mapPanel').classList.contains('on')||f>=1){endOvr();return;}
  $('ovrT').classList.toggle('on',t>O.grow*.55&&u<.12);cv.style.opacity=1-f;
  // 対数ズーム: 自分の一点が画面上で滑らかに最終位置へ動く
  const s=O.s0*Math.pow(O.s1/O.s0,e),x0=O.w/2+(O.me[0]-O.cx)*O.s0,y0=O.h*.46+(O.me[1]-O.cy)*O.s0,px=x0+(O.tx-x0)*e,py=y0+(O.ty-y0)*e,X=p=>px+(p[0]-O.me[0])*s,Y=p=>py+(p[1]-O.me[1])*s;
  c.setTransform(DPR,0,0,DPR,0,0);c.fillStyle='#000';c.fillRect(0,0,O.w,O.h);c.lineCap='round';
  const front=t/O.grow*14.6-.4,vis=k=>Math.max(0,Math.min(1,front-NODES[k].at[0])),dim=1-e*.75;
  const curve=(a,b)=>{const p=O.pos[a],q=O.pos[b],x1=X(p),y1=Y(p),x2=X(q),y2=Y(q),m=(x2-x1)*.5,bk=x2<=x1+1?26*s/O.s0*.5:0;return [x1,y1,x1+m+bk,y1,x2-m+bk,y2,x2,y2];};
  const bz=(k,v)=>{const w=1-v,a=w*w*w,b=3*w*w*v,d=3*w*v*v,g=v*v*v;return [a*k[0]+b*k[2]+d*k[4]+g*k[6],a*k[1]+b*k[3]+d*k[5]+g*k[7]];};
  for(const [a,b,i] of EDGES){const gr=Math.min(vis(a),1);if(gr<=0)continue;const k=curve(a,b),on=O.lit[a+'>'+b];c.globalAlpha=on?1:(.15+.05*(4-i))*dim;c.strokeStyle=on?'#ffb238':'#dfe6e2';c.lineWidth=on?2.4:1;c.beginPath();c.moveTo(k[0],k[1]);
    if(gr>=1)c.bezierCurveTo(...k.slice(2));else for(let j=1;j<=12;j++)c.lineTo(...bz(k,j/12*gr));c.stroke();}
  if(t>O.grow*.8)for(const d of O.dots){const v=(d.o+t/1000*d.v)%1,p=bz(curve(d.e[0],d.e[1]),v);c.globalAlpha=Math.sin(v*Math.PI)*.8*dim;c.fillStyle='#fff';c.beginPath();c.arc(p[0],p[1],1.5,0,7);c.fill();}
  for(const k in NODES){const me=k===car.node,v=me?1:vis(k);if(v<=0)continue;const p=O.pos[k],x=X(p),y=Y(p),R=Math.max(MR*s,me?6.5:3.1)*(.4+.6*v);if(x<-R||x>O.w+R||y<-R||y>O.h+R)continue;
    c.globalAlpha=me?1:v*(1-e*.55);if(me){const g=c.createRadialGradient(x,y,R*.6,x,y,R*(2.6+.5*Math.sin(t/260)));g.addColorStop(0,'rgba(255,178,56,.55)');g.addColorStop(1,'rgba(255,178,56,0)');c.globalAlpha=1-f;c.fillStyle=g;c.beginPath();c.arc(x,y,R*3.2,0,7);c.fill();c.globalAlpha=1;}
    c.beginPath();c.arc(x,y,R,0,7);c.fillStyle=me?'#ffb238':'#000';c.fill();c.strokeStyle=me||O.lit[k]?'#ffb238':'#f1f5f2';c.lineWidth=Math.max(1.1,2.2*Math.min(1,s));c.stroke();
    if(R>13){const a=me?NODES[k].short.split('|'):['?'];c.globalAlpha*=Math.min(1,(R-13)/12);c.fillStyle=me?'#1b1206':'#7f8782';c.textAlign='center';c.textBaseline='alphabetic';c.font=me?`900 ${13*s}px "Zen Kaku Gothic New",sans-serif`:`500 ${24*s}px Oswald,sans-serif`;a.forEach((q,i)=>c.fillText(q,x,y+(me?((i-(a.length-1)/2)*16+5):8)*s));}}
  c.globalAlpha=1;}
/* reveal=true: 試合直後。線が伸びて行き先が決まる */
function showMap(reveal){const el=$('mapBox');clearTimeout(mapT);hideBanner();$('gun').classList.remove('on');$('mini').classList.remove('on');G.st='title';$('carPanel').classList.remove('on');
  reveal=reveal&&car.path.length>0;$('mapPanel').classList.add('on');el.innerHTML=mapSVG(reveal);$('mapPanel').classList.toggle('wait',!!reveal);$('mpRestart').hidden=!(car.path.length||car.gpa||car.ph.bf);
  const n=car.path.length;clearTimeout(mapT2);mapLook(reveal?n-1:n);
  if(!reveal){if(car.over)showEnd();else curInfo(car.path.length>0&&!(car.ph.pa||car.ph.bf));return;}
  $('mpUp').hidden=true;const e=car.path[n-1];mapInfo(NODES[e.id].era,'進路が決まる…',e.line,'');if(AC){const t=AC.currentTime;tone(t+.05,196,196,1.2,.05,'sine',0,.5);}
  mapT=setTimeout(()=>{$('mapPanel').classList.remove('wait');if(AC){const t=AC.currentTime,f=[[659,784,1047],[523,659,784],[440,554,659],[330,392,494],[233,277,349]][e.t<0?2:e.t];f.forEach((q,i)=>tone(t+i*.09,q,q,.9,.09,'sine',0,.01));}
    if(car.over)curEnd();else curInfo(true);
    let moved=false;el.addEventListener('pointerdown',()=>{moved=true;},{once:true});mapT2=setTimeout(()=>{if(!moved&&$('mapPanel').classList.contains('on')&&!$('mapPanel').classList.contains('wait'))mapLook(n,true);},1900);},1500);}
function curEnd(){$('mpUp').hidden=true;mapInfo('野球人生の終わり',txR(car.endT),txR(car.endX),'');$('mpGo').textContent='野球人生をふり返る';}
$('mapBox').addEventListener('click',ev=>{const g=ev.target.closest('.nd');if(!g||$('mapPanel').classList.contains('wait'))return;const k=g.dataset.k;
  $('mapBox').querySelectorAll('.sel').forEach(x=>x.classList.remove('sel'));g.classList.add('sel');
  if(g.classList.contains('lock')){mapInfo(k==='next'?'この先の進路':'選ばれなかった上の道','?',k==='next'?(car.role==='P'?'次の試合で決まる。':'次の5打席で決まる。'):'そこにたどり着いた者だけが、名前を知っている。','');return;}
  if(g.classList.contains('now')){if(car.over)curEnd();else curInfo(true);return;}
  const [i,r]=k.split(':'),e=car.path[+i];if(r==='s'){mapInfo(NODES[e.id].era,NODES[e.id].n,e.line,(e.log||[]).join(' / '));return;}
  const o=NODES[e.id].next[+r],M=NODES[o[0]];mapInfo('進まなかった下の道'+(M?' ・ '+M.era:''),txR(o[1]),txR(o[2]),M?txR(M.txt):'');});
function phaseIntro(){openMap();}
$('ovr').addEventListener('pointerdown',()=>{if(ovr){const z=ovr.grow+ovr.hold,t=performance.now()-ovr.t0;if(t<z)ovr.t0-=z-t;}});
function startStage(){rkStart();G.introSeen=false;G.swapP=false;$('mapPanel').classList.remove('on');$('carPanel').classList.remove('on');G.mode=car.role==='P'?'pcareer':'career';G.b=0;G.s=0;G.carPending=null;pickCLv();
  if(car.role==='P'){if(!car.pg)car.pg=newPG();G.pg=car.pg;G.pitch=null;}setCamBase();setHint();updBoard();$('hint').classList.add('on');nextPitch();}
$('mpGo').addEventListener('click',()=>{audio();if($('mapPanel').classList.contains('wait'))return;if(car.over)showEnd();else if(sideOpen()||car.pk&&car.role!=='P')upShow();else startStage();});
$('mpRestart').addEventListener('click',()=>{if(car.over){resetCar();openMap();return;}$('mpAsk').hidden=false;});/* 途中の人生は、確認してからでないと消さない */
$('mpAskNo').addEventListener('click',()=>{$('mpAsk').hidden=true;});$('mpAskYes').addEventListener('click',()=>{$('mpAsk').hidden=true;resetCar();openMap();});
$('mpHome').addEventListener('click',()=>{clearTimeout(mapT);clearTimeout(mapT2);$('mapPanel').classList.remove('on','wait');showHome();});
function showEnd(){if(car.role!=='P'){showLifeEnd();return;}cpShow(`${ageOf()} ・ 野球人生の終わり`,txR(car.endT),txR(car.endX),'通算 '+lineOf(car.tot),'もう一度生まれ変わる',false,phStatsHTML(car.tot,'通算'));G.carAction='new';}
/* ---------- 結果画面と共有 ---------- */
/* 自分のサイトで動いているときはそのURLを、Claudeの中では共有リンクを載せる */
const ON_SITE=!/claude|anthropic/.test(location.hostname),PAGE_URL=ON_SITE?'https://godaseki.2rzr7tbc4z.workers.dev/':'https://claude.ai/artifact/LCjhrYUi4246qLpKP1KaSE';
const shareFile=m=>{try{const f=new File([m.blob],'jinsei-godaseki.png',{type:'image/png'});return ON_SITE&&navigator.canShare&&navigator.canShare({files:[f]})?f:null;}catch(e){return null;}};
let RES=null,resT=[];const resOn=()=>!!RES&&$('resPanel').classList.contains('on');
const resCam=now=>{const w=Math.sin((now-RES.t0)/9000)*.1;return RES.lh?{x:-2.5-w,y:.36,z:-3.0,yaw:.75+w*.2,pitch:-.17}:{x:2.5+w,y:.36,z:-3.0,yaw:-.97-w*.2,pitch:-.17};};
let resSw=null;function resBatter(now){if(RES.bad)return {sw:null,L:0,S:0,aim:STANCE,hold:0,p:-1,mu:0,guide:0,lh:RES.lh};
  /* 打った日は振り切った姿で止まる */if(!resSw)resSw={t0:0,dur:150,done:true,aim:{x:.05,y:.9,z:.35},L0:1,puff:1};const rp=FP[PF&&PF.ps?PF.ps.ff|0:0]||1.95;resSw.t0=now-150*rp;return {sw:resSw,L:1,S:1,aim:resSw.aim,hold:0,p:rp,mu:0,guide:0,lh:RES.lh};}
/* 5打席の内容につく肩書き */
function honorOf(p,q){const on=q.filter(x=>x>0).length;
  if(p.hr>=5)return '五打席五発';if(p.hr>=3)return `一試合${p.hr}発`;if(p.h>=5)return '五打数五安打';if(on>=5)return '全打席出塁';if(p.hr===2)return '二発';if(p.h>=3)return '猛打賞';
  if(p.h>=1&&p.h===p.hr)return '一発のみ';if(p.h===2)return 'マルチ安打';if(p.h===1)return '意地の一本';if(p.k>=5)return '五打席五三振';if(p.k>=3)return '扇風機';if(p.bb>=2)return '歩いただけ';if(p.bb===1)return '四球が一つ';return '快音なし';}
const glyph=i=>$('ttl').children[i].firstElementChild.getAttribute('d');
const xLink=t=>'https://x.com/intent/post?text='+encodeURIComponent(t)+'&url='+encodeURIComponent(PAGE_URL);
function openRes(){for(const k of ['mapPanel','carPanel','title'])$(k).classList.remove('on');hideBanner();$('gun').classList.remove('on');$('mini').classList.remove('on');$('hint').classList.remove('on');G.st='title';RES.lh=RES.day?opt.bat==='L':car.role!=='P'&&car.bat==='L';RES.t0=performance.now();RES.img=null;$('resPanel').classList.add('on');
  $('rsX').href=$('shX').href=xLink(RES.tweet);resT.forEach(clearTimeout);resT=[];}
function showResult(o){const q=o.log.map((l,i)=>o.det[i]?o.det[i].r:/ホームラン/.test(l)?2:/安打|塁打|四球/.test(l)?1:0),hon=honorOf(o.p,q);
  RES={...o,q,hon,kind:'game',bad:q.every(x=>!x),line:lineOf(o.p),who:o.who||`${o.age}歳 ・ ${o.n} ・ ${o.cup}`};if(o.day)RES.line=o.line;
  RES.rows=o.log.map((l,i)=>{const d=o.det[i]||{};return [l,[d.vs&&`対 ${d.vs}`,d.km&&`${d.km}km/h ${d.pn}`,q[i]===2&&d.d&&`飛距離${d.d}m`].filter(Boolean).join(' ・ ')];});
  RES.tweet=`「${hon}」\n${o.age}歳、${o.n}。${RES.line}\n\n${q.map((x,i)=>'人生五打席'[i]+['⬛','🟧','🟨'][x]).join('')}\n\n#人生五打席\n`;
  if(o.day)RES.tweet=dyTweet();
  const box=$('resPanel').firstElementChild;box.className='res wt'+(o.day?' day':'');$('rsWho').textContent=RES.who;$('rsHon').textContent=hon;$('rsHon').className='';$('rsLine').textContent=RES.line;$('rsNear').textContent=o.near;$('rsGo').textContent=o.day?'今日の順位を見る':'進路を見る';$('rsHome').hidden=!o.day;
  $('rsRows').innerHTML=RES.rows.map(([a,b],i)=>`<li class="wt ${['o','h','r'][q[i]]}"><svg viewBox="-40 -20 1080 1040" aria-hidden="true"><path d="${glyph(i)}"/></svg><div><b>${escH(a)}</b><span>${b.split(' ・ ').map((x,j,A)=>`<i>${escH(x)}${j<A.length-1?' ・&nbsp;':''}</i>`).join('')}</span></div></li>`).join('');
  if(o.day)dySend();else rankGame(o);openRes();const lis=[...$('rsRows').children];
  /* 1打席ずつ灯す。最後に肩書き */
  lis.forEach((e,i)=>resT.push(setTimeout(()=>{e.classList.remove('wt');if(AC){if(q[i]===2){auCrack('sweet',1,46);auCrowd('hit',.8);}else if(q[i])auCrack('sweet',.6,34);else auMitt(100);}},500+i*430)));
  resT.push(setTimeout(resDone,500+lis.length*430+350));G.carAction=o.day?'day':'map';}
function resDone(){resT.forEach(clearTimeout);resT=[];$('rsRows').querySelectorAll('.wt').forEach(e=>e.classList.remove('wt'));$('resPanel').firstElementChild.classList.remove('wt');makeCard();pfFlush();}
/* 引退の共有文。Xは全角140字までなので、長いときは経歴の途中を省く(URLは半角23字ぶん) */
const xLen=t=>[...t].reduce((a,c)=>a+(c.codePointAt(0)<0x1100?1:2),24);
function endTweet(top){const t=car.tot,j=RES.path,L=`${t.ab}打数${t.h}安打${t.ab?' '+(t.h/t.ab).toFixed(3).replace(/^0/,''):''}${t.hr?` ${t.hr}本塁打`:''}`;
  const mk=p=>`【${top}】\n「${RES.hon}」\n\n${p.join('→')}\n${L}\n\nあなたの野球人生は、どこで終わる？\n#人生五打席\n`,cut=(a,b)=>j.length>a+b?[...j.slice(0,a),'…',...j.slice(-b)]:j;
  return [j,cut(2,3),cut(2,2),cut(1,2),cut(1,1)].map(mk).find((x,i)=>(i||j.join('→').length<=40)&&xLen(x)<=280)||mk(j.slice(-1));}
function showLifeEnd(){const names=car.path.map(e=>e.n),j=names.filter((n,i)=>n!==names[i-1]);
  RES={kind:'end',th:THEMES.night,look:batLook(),bad:false,hon:txR(car.endT),line:'通算 '+lineOf(car.tot),who:`${ageOf()} ・ 野球人生の終わり`,near:txR(car.endX),rows:car.path.map(e=>[e.n,e.line])};
  const tp=topOf([...car.path.map(e=>e.id),car.over]);RES.reach=tp[1];RES.path=j;RES.tweet=endTweet(`最高到達点 ${tp[1]}`);
  $('resPanel').firstElementChild.className='res end';$('rsWho').textContent=RES.who;$('rsHon').textContent=RES.hon;$('rsHon').className=[...RES.hon].length>8?'lg':'';$('rsLine').textContent=RES.line;rkEnd();$('rsNear').textContent=RES.near;$('rsGo').textContent='もう一度生まれ変わる';$('rsHome').hidden=false;
  $('rsRows').innerHTML=RES.rows.map(([a,b])=>`<li><b>${escH(a)}</b><span>${escH(b)}</span></li>`).join('');openRes();G.carAction='new';resT.push(setTimeout(makeCard,400));}
/* 共有画像 1080x1350。背景はいま映っている3Dの一枚 */
async function makeCard(){const S=RES;if(!S)return null;if(S.img)return S.img;const W0=1080,H0=1350,cv=document.createElement('canvas');cv.width=W0;cv.height=H0;const c=cv.getContext('2d');c.fillStyle='#050607';c.fillRect(0,0,W0,H0);
  if(GL3&&resOn())try{R3.render(performance.now());const a=glc.width,b=glc.height,k=Math.max(W0/a,H0/b);c.drawImage(glc,(W0-a*k)*.6,(H0-b*k)*.42,a*k,b*k);}catch(e){}
  const all=S.who+S.hon+S.line+S.rows.flat().join('')+'#人生五打席';const FF='"Zen Kaku Gothic New","Hiragino Sans","Noto Sans JP",sans-serif';
  try{await Promise.race([Promise.all([500,700,900].map(w=>document.fonts.load(`${w} 40px "Zen Kaku Gothic New"`,all))),new Promise(z=>setTimeout(z,1500))]);}catch(e){}
  let g=c.createLinearGradient(0,0,W0,0);g.addColorStop(0,'rgba(0,0,0,.80)');g.addColorStop(.6,'rgba(0,0,0,.42)');g.addColorStop(1,'rgba(0,0,0,.12)');c.fillStyle=g;c.fillRect(0,0,W0,H0);
  g=c.createLinearGradient(0,0,0,H0);g.addColorStop(0,'rgba(0,0,0,.55)');g.addColorStop(.3,'rgba(0,0,0,0)');g.addColorStop(.8,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.75)');c.fillStyle=g;c.fillRect(0,0,W0,H0);
  const tx=(t,x,y,w,px,col,mx)=>{let q=px;do{c.font=`${w} ${q}px ${FF}`;}while(mx&&c.measureText(t).width>mx&&(q-=2)>18);c.fillStyle=col;c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=16;c.fillText(t,x,y);c.shadowBlur=0;};
  const gl=(i,x,y,z,st)=>{c.save();c.translate(x,y);c.scale(z/1000,z/1000);const p=new Path2D(glyph(i));if(st==='o'){c.fillStyle='rgba(0,0,0,.35)';c.fill(p);c.strokeStyle='#cdd3ce';c.lineWidth=3*1000/z;c.stroke(p);}
    else{c.fillStyle=st==='h'?'#ffb238':st==='r'?'#ffd36b':'#fff';if(st){c.shadowColor=st==='r'?'rgba(255,170,40,.95)':'rgba(255,150,30,.6)';c.shadowBlur=st==='r'?60:26;c.fill(p);}c.fill(p);}c.restore();};
  c.textBaseline='alphabetic';tx(S.who,64,100,500,34,'#d5dad5',950);tx(S.hon,60,226,900,118,'#fff',960);tx(S.line,64,296,700,44,'#ffb238',800);
  if(S.kind==='game'){const z=172;S.rows.forEach(([a,b],i)=>{const y=350+i*180,k=['o','h','r'][S.q[i]];gl(i,60,y,z,k);tx(a,272,y+(b?88:106),k==='r'?900:700,k==='r'?62:52,k==='r'?'#ffd36b':k==='h'?'#fff':'#aeb6b0',560);if(b)tx(b,274,y+136,500,31,'#c6cdc7',640);});}
  else{const n=S.rows.length,st=Math.min(104,880/Math.max(1,n)),fs=Math.min(40,st*.46);c.strokeStyle='#ffb238';c.lineWidth=4;c.beginPath();c.moveTo(76,372);c.lineTo(76,372+st*(n-1));c.stroke();
    S.rows.forEach(([a,b],i)=>{const y=372+i*st;c.fillStyle='#ffb238';c.beginPath();c.arc(76,y,9,0,7);c.fill();tx(a,112,y+fs*.35,700,fs,'#fff',430);c.font=`700 ${fs}px ${FF}`;const w=Math.min(430,c.measureText(a).width);tx(b,112+w+22,y+fs*.33,500,fs*.72,'#c6cdc7',330);});
    for(let i=0;i<5;i++)gl(i,880,352+i*146,140,'');}
  tx('#人生五打席',64,1306,700,34,'#fff');
  return S.img=await new Promise(z=>cv.toBlob(b=>z(b?{blob:b,url:URL.createObjectURL(b)}:null),'image/png'));}
let DL=null;try{window.claude&&claude.use&&claude.use('downloads').then(d=>{DL=d;$('shSave').hidden=!d;}).catch(()=>{});}catch(e){}
async function openShare(){const m=await makeCard();if(!m)return;$('shImg').src=m.url;$('shNote').textContent='画像を長押しで保存して、投稿に添付できます';if(ON_SITE){$('shSave').hidden=false;$('shSave').textContent=shareFile(m)?'画像つきで共有':'保存する';if(shareFile(m))$('shNote').textContent='「画像つきで共有」からXを選ぶと、画像ごと投稿できます';}$('shPanel').classList.add('on');}
$('rsImg').addEventListener('click',openShare);$('shClose').addEventListener('click',()=>$('shPanel').classList.remove('on'));
$('shSave').addEventListener('click',async()=>{const m=RES&&RES.img;if(!m)return;
  if(ON_SITE){const f=shareFile(m);if(f){try{await navigator.share({files:[f],text:RES.tweet+PAGE_URL});}catch(e){if(e.name!=='AbortError')$('shNote').textContent='共有できませんでした。画像の長押しで保存できます';}return;}
    const a=document.createElement('a');a.href=m.url;a.download='jinsei-godaseki.png';a.click();return;}
  if(!DL)return;try{await DL.save({filename:'jinsei-godaseki.png',data:m.blob});$('shNote').textContent='保存しました。Xの投稿に添付できます';}catch(e){$('shNote').textContent='保存できませんでした。画像の長押しで保存できます';}});
$('shCopy').addEventListener('click',()=>{const m=RES&&RES.img;let q;try{q=navigator.clipboard.write([new ClipboardItem({'image/png':m.blob})]);}catch(e){q=Promise.reject(e);}q.then(()=>{$('shNote').textContent='コピーしました。Xの投稿画面で貼り付けてください';},()=>{$('shNote').textContent='コピーできませんでした。画像の長押しで保存できます';});});
/* ---------- ランキング(自分のサイトで、保存先がつながっているときだけ) ---------- */
const RK_T={h:'最多安打',hr:'本塁打王'},RK_C=[['top','ベストナイン',''],['h','安打','本'],['hr','本塁打','本']],RK={on:false,busy:false,cat:'top',span:'life',me:null,...store.get('rank',{pid:'',name:''})};
const rkRand=n=>{const a=crypto.getRandomValues(new Uint8Array(n));return [...a].map(x=>'abcdefghijklmnopqrstuvwxyz234567'[x&31]).join('');};
const rkSave=()=>store.set('rank',{pid:RK.pid,name:RK.name});let rkQ=store.get('rankQ',[]);
let ws=null,wsP=null,wsI=0,wsZ=0,wsB=0,wsN=0,wsH=0;const wsW=new Map(),rkHot=new Map(),rkBusy='ランキングは混み合っています。少し待ってからもう一度お試しください';
function wsOpen(){if(ws&&ws.readyState===1)return Promise.resolve(ws);if(wsP)return wsP;if(Date.now()<wsB)return Promise.reject(0);
  wsP=new Promise((ok,ng)=>{let w;const bad=()=>{clearTimeout(t);if(ws===w)ws=null;for(const [k,f] of wsW)if(f.w===w){wsW.delete(k);f.ng(0);}ng(0);},t=setTimeout(()=>{try{w.close();}catch(e){}bad();},12000);
    try{w=new WebSocket(WSU);}catch(e){bad();return;}
    w.onopen=()=>{clearTimeout(t);ws=w;wsN=0;ok(w);};w.onclose=w.onerror=bad;
    w.onmessage=e=>{let m;try{m=JSON.parse(e.data);}catch(_){return;}const f=wsW.get(m.i);if(f){wsW.delete(m.i);f.ok(m);}};});
  wsP.then(()=>{wsP=null;},()=>{wsP=null;wsB=Date.now()+Math.min(9e5,15e3*2**wsN++);});return wsP;}
async function rkNet(p,b){try{const w=await wsOpen();clearTimeout(wsZ);return await new Promise((ok,ng)=>{const i=++wsI;wsW.set(i,{ok,ng,w});setTimeout(()=>{if(wsW.delete(i))ng(0);},20000);w.send(JSON.stringify({i,r:p,b:b||{}}));});}
  catch(e){if(NEWS&&Date.now()>=wsH)try{/* つなぎっぱなしが使えない所では、普通の通信で送る */const r=await fetch(WSU.replace('ws','http'),{method:'POST',headers:{'content-type':'text/plain'},body:JSON.stringify({r:p,b:b||{}})});if(r.ok)return await r.json();throw 0;}catch(_){wsH=Date.now()+6e4;}return {code:0,ok:false,why:rkBusy};}finally{clearTimeout(wsZ);wsZ=setTimeout(()=>{if(ws&&!wsW.size)ws.close();},40000);}}
/* 順位表は1分使い回す */
async function rkApi(p,b){const hot=b&&!b.lite&&!b.log&&(p==='top'||p==='daily')?p+JSON.stringify(b):'',o=hot&&rkHot.get(hot);if(o&&performance.now()-o.t<6e4)return o.x;const x=await rkNet(p,b);if(p==='game'||p==='name'||p==='daily'&&b&&b.log)rkHot.clear();if(hot&&x.ok)rkHot.set(hot,{t:performance.now(),x});return x;}
const rkCode=l=>/三振/.test(l)?'k':/四球/.test(l)?'b':/ホームラン/.test(l)?'4':/三塁打/.test(l)?'3':/二塁打/.test(l)?'2':/安打/.test(l)?'1':'o';
async function rkBoot(){if(!ON_SITE||!NEWS)return;RK.on=true;$('goRank').hidden=false;if(!RK.pid){RK.pid=rkRand(32);rkSave();}
  /* 端末の時計がずれていても「今日」を間違えないように、配信元の時刻を見る */
  try{const d=Date.parse((await fetch('/ok.txt',{cache:'no-store'})).headers.get('date'));if(d>0)dySkew=Math.floor((d+324e5)/864e5)-Math.floor((Date.now()+324e5)/864e5);}catch(e){}
  if(dyUp)dyNote();rkQ=rkQ.filter(q=>q.life!==car.lid||car.over);store.set('rankQ',rkQ);rkMend();rkPump();dyPump();pfSend();dyFresh();awGet();}
/* 日替わりの限定称号: 0時を過ぎて開いたとき、その日に挑戦した人だけが取りに行く。1時までは後から打ち終えた人の分で増えることがある */
async function awGet(){const t=dyToday(),m=(Date.now()+dySkew*864e5+324e5)/864e5;if(!RK.name||!PF)return;const w=[0,1,2,3].map(k=>DAY0+k).filter(d=>d<t&&d>store.get('awD',0)&&PF.days.includes(d));if(!w.length||Date.now()-store.get('awAt',0)<6e5)return;store.set('awAt',Date.now());const x=await rkApi('me',{pid:RK.pid});if(!x.ok)return;pfAw(x.aw);const z=w.filter(d=>m>d+1+1.2/24);if(z.length)store.set('awD',Math.max(...z));if($('title').classList.contains('on')&&!document.querySelector('.panel.on:not(#title)'))pfFlush();}
const pfAw=a=>{if(a&&!pfDemo){PF.aw={...PF.aw};for(const k in a)PF.aw[k]=Math.min(PF.aw[k]||9,+a[k]||9);pfCheck();}};
/* 1試合ごとに打席の並びだけを送る。送れなかった分は端末に残して後で送り直す */
/* 1試合目からの全打席も付ける。サーバー側で途中が抜けていても、ここから元に戻せる */
const rkItem=(seq,log)=>{const all=car.path.map(e=>(e.log||[]).map(rkCode).join(''));return {life:car.lid,seq,tk:car.tk||store.get('rkT',''),bat:car.bat==='L'?'L':'R',path:car.path.map(e=>e.id),log:log.map(rkCode),...(all.length===seq&&all.every(x=>x.length===5)?{logs:all}:{})};};
/* 前の版で抜けた記録を戻すため、開いたときに最後の試合を一度だけ送り直す */
function rkMend(){const e=car&&car.role!=='P'&&car.path&&car.path[car.path.length-1];if(!RK.name||!e||!car.over||!car.lid||rkQ.length||(e.log||[]).length!==5)return;const k=car.lid+car.path.length;if(store.get('rkMend2','')===k)return;const g=rkItem(car.path.length,e.log);if(!g.logs)return;store.set('rkMend2',k);rkQ.push(g);store.set('rankQ',rkQ);}
/* 新しい人生の始まりに、サーバーから開始時刻の札をもらう */
async function rkStart(){}
function rankGame(o){if(!ON_SITE||o.log.length!==5)return;if(!car.lid||o.seq===1){car.lid=rkRand(12);delete car.tk;saveCar();}
  if(!car.over)return;rkQ.push(rkItem(o.seq,o.log));rkQ=rkQ.slice(-18);store.set('rankQ',rkQ);RK.me=null;rkPump();}
async function rkPump(){if(!RK.on||RK.busy||!RK.name||!rkQ.length)return;RK.busy=true;/* 同じ人生がたまっていたら、全打席付きの最後の1件だけで足りる */const g=rkQ.filter(q=>q.life===rkQ[0].life&&q.logs).pop()||rkQ[0];let x=await rkApi('game',{pid:RK.pid,...g}),wait=20500;if(x.code===429&&x.retry>0)wait=Math.min(6e5,x.retry+500);
  if(x.code===409){const n=await rkApi('name',{pid:RK.pid,name:RK.name});if(n.ok)x=await rkApi('game',{pid:RK.pid,...g});else if(n.code===400){RK.name='';rkSave();}}
  if(x.ok||x.code===400){rkQ=rkQ.filter(q=>!(q.life===g.life&&(x.ok&&g.logs?q.seq<=g.seq:q.seq===g.seq)));store.set('rankQ',rkQ);if(x.ok&&!rkQ.length){RK.me=x.me;RK.add=x.add;const L=x.me&&x.me.life||{};for(const k in L)pfRk(k,L[k]);pfHi(x.me&&x.me.hy);pfMy(x.me&&x.me.my);pfCheck();}}
  RK.busy=false;rkLine();if(rkQ.length&&RK.name)setTimeout(rkPump,wait);}
const rkNext=m=>m.rank===1?'現在トップ':m.top?(m.rank>9?`ベストナインまであと${m.rank-9}人`:m.nextTop!==m.top?`次は「${m.nextTop}」`:`${m.nextRank}位は打率${(m.nextAvg/1000).toFixed(3).replace(/^0/,'')}`):`あと${m.next}${m.u}で${m.nextRank}位`;
/* 「今週」は休止中。戻すときは rkSpan の hidden を外す(集計はサーバーで続いている) */
/* 結果画面の一行: この試合で伸びた部門のうち、自己最多を更新中のもの、次に順位が高いもの */
function rkPick(){if(!RK.me)return null;const L=RK.me.life,N=RK.me.now||{};const a=RK_C.filter(([c])=>c!=='top'&&L[c]&&(!RK.add||RK.add[c]>0)).map(([c,n,u])=>({...L[c],c,n,u,now:N[c]??L[c].v})).sort((x,y)=>(x.now<x.v)-(y.now<y.v)||x.rank-y.rank);return a[0]||null;}
/* 到達点の順位は次の進路が分かってしまうので、結果画面には出さず引退の画面で出す */
async function rkEnd(){const S=RES,b=$('rsRank');b.hidden=!RK.on;if(b.hidden)return;b.textContent='';if(rkShut()){b.textContent='ランキングは1/3 24:00に開幕';return;}if(!RK.name){const u=document.createElement('u');u.textContent='名前を決めて、ランキングに載せる';b.append(u);return;}
  b.textContent=rkQ.length?'ランキングに記録しています…':'ランキングを見る';for(let i=0;i<600&&rkQ.length&&RES===S;i++){await new Promise(z=>setTimeout(z,1000));if(i===25&&RES===S)b.textContent='記録は残っています。あとで自動でランキングに載ります';}if(RES!==S||rkQ.length)return;const x=await rkApi('top',{span:'life',cat:'top',pid:RK.pid,lite:1});if(RES!==S)return;if(!x.ok||!x.me){b.textContent='ランキングを見る';return;}
  b.textContent=x.me.rank>9?'到達点 ':'ベストナイン入り ';const e=document.createElement('em');e.textContent=`${x.me.rank}位`;b.append(e,` ・ ${rkNext(x.me)}`);
  /* 9位以内でも、載っているのが前の人生の記録なら共有文には書かない */
  if(x.me.rank<=9&&x.me.top===S.reach&&x.me.h===car.tot.h&&x.me.ab===car.tot.ab){S.tweet=endTweet(`ベストナイン入り ${x.me.rank}位`);$('rsX').href=$('shX').href=xLink(S.tweet);}}
function rkLine(){const b=$('rsRank');if(RES&&RES.day){dyLine();return;}if(RES&&RES.kind==='end')return;b.hidden=true;return;
  if(!RK.name){el('u','名前を決めて、ランキングに載せる');return;}const m=rkPick();
  if(m&&m.now<m.v)b.append(`この人生で${m.n}${m.now}${m.u} ・ 自己最多まであと${m.v-m.now}${m.u}`);
  else if(m){b.append(`${RK_T[m.c]}ランキング `);el('em',`${m.rank}位`);b.append(` ・ ${rkNext(m)}`);if(m.rank<=100&&!RES.rk){RES.rk=1;RES.tweet=RES.tweet.replace('\n\n#',`\n${RK_T[m.c]}ランキング ${m.rank}位${m.ab>0?`（${m.ab}打数${m.v}${m.n}）`:''}\n\n#`);$('rsX').href=$('shX').href=xLink(RES.tweet);}}
  else if(RK.me)el('u','ランキングを見る');else b.append('ランキングに記録しています…');}
/* ベストナインの守備位置: 1位から打ちそうな順。左翼・右翼は「左打ち・右打ち」の印と紛れるので英語の略 */
const RK_POS=['DH','1B','LF','3B','RF','CF','2B','SS','C'];
const pk=e=>e.k?` data-k="${escH(e.k)}"`:'';
/* 2026年の締め切り後か。開幕は2027年1月4日0時(日本時間) */
const SN=Date.UTC(2027,0,4)/864e5,rkShut=()=>dyToday()>DAY0;
const SN_AT={DH:[83.5,90],'1B':[83.5,64],LF:[16.5,21],'3B':[16.5,64],RF:[83.5,21],CF:[50,9],'2B':[69,42],SS:[31,42],C:[50,90]};
async function snShow(){const k=rkN,d=SN-dyToday(),B=$('rkBody');$('rkCat').innerHTML=$('rkLead').textContent='';$('rkPanel').classList.add('on','sn');$('rkPanel').classList.remove('t9');
  $('rkMe').innerHTML=`<div class="snB"><strong>2027シーズン開幕</strong><i>${d>0?'1.3 <s>日</s> 24:00':'まもなく'}</i></div><div class="snC"><span>${d>0?`あと${d}日 ・ 全員ゼロから`:'全員ゼロから'}</span><button data-dy>今日の五打席は開催中</button></div>`;
  let x=store.get('aw26',null);if(!x||Date.now()-x.t>216e5){B.innerHTML='<p>読み込んでいます…</p>';x=await rkApi('awards',{pid:RK.pid});if(k!==rkN)return;if(!x.ok){B.innerHTML='<p></p>';B.firstChild.textContent=x.code===403?'2026年の結果を集計しています。少し待ってから、もう一度開いてください。':x.why;return;}store.set('aw26',{...x,t:Date.now()});}
  const av=e=>e.ab>0?(e.h/e.ab).toFixed(3).replace(/^0/,''):'',nm=e=>`<b${pk(e)} class="${e.me?'me':''}">${escH(e.name)}</b>`,king=(a,n,u)=>a.length?`<div class="snK"><span>${n}</span><i>${+a[0].v}<s>${a.length===1&&a[0].ab>0?`${+a[0].ab}打数<br>`:''}${u}</s></i>${a.map(nm).join('')}</div>`:'';
  B.innerHTML=`<h3 class="snH"><i>2026</i>年間表彰</h3><div class="snKs">${king(x.h,'安打王','安打')}${king(x.hr,'本塁打王','本')}</div><h4 class="snN">ベストナイン</h4><div class="snF"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="g" d="M50 93 L-6 36 Q50 -34 106 36 Z"/><path class="d" d="M50 93 L22 64.500 Q50 26 78 64.500 Z"/><path class="l" d="M50 93 L-6 36 M50 93 L106 36 M-6 36 Q50 -34 106 36"/><path class="l" d="M50 90 L27 66.500 L50 43 L73 66.500 Z"/></svg>${x.nine.map((e,i)=>{const p=RK_POS[i],[l,t]=SN_AT[p];return `<div${pk(e)} class="${e.me?'me':''}" style="left:${l}%;top:${t}%;--i:${i}"><s>${p}</s><b>${escH(e.name)}</b><small>${av(e)} ${+e.hr}本</small></div>`;}).join('')}</div>`;B.scrollTop=0;}
$('rkMe').addEventListener('click',e=>{if(e.target.closest('[data-dy]')){rkN++;$('rkPanel').classList.remove('on');$('resPanel').classList.contains('on')?$('rsHome').click():0;dyOpen();}});
let rkN=0;async function rkShow(){if(rkShut()){rkN++;snShow();return;}$('rkPanel').classList.remove('sn');const [c,n,u]=RK_C.find(x=>x[0]===RK.cat),k=++rkN;$('rkCat').innerHTML=RK_C.map(x=>`<button data-c="${x[0]}" class="${x[0]===c?'on':''}" aria-pressed="${x[0]===c}">${x[1]}</button>`).join('');document.querySelectorAll('#rkSpan button').forEach(b=>{const o=b.dataset.s===RK.span;b.className=o?'on':'';b.setAttribute('aria-pressed',o);});
  $('rkLead').textContent=c==='top'?'1つの野球人生で、いちばん上まで行った9人。':`1つの野球人生で、何本打てたか。\n何周しても足されません。`;$('rkPanel').classList.add('on');$('rkPanel').classList.toggle('t9',c==='top');const B=$('rkBody'),M=$('rkMe');if(!B.childElementCount)B.innerHTML='<p>読み込んでいます…</p>';const x=await rkApi('top',{span:RK.span,cat:c,pid:RK.pid});if(k!==rkN)return;if(x.ok&&RK.span==='life'){pfRk(c,x.me);pfHi(x.hy);pfMy(x.my);pfCheck();}
  if(!x.ok){B.innerHTML='<p></p>';B.firstChild.textContent=x.why;M.textContent='';return;}
  const L=x.list,T=c==='top',line=e=>`<small>${e.ab>0?`${+e.ab}打数${+e.h}安打 ${(e.h/e.ab).toFixed(3).replace(/^0/,'')} ${+e.hr}本${e.ops>0?` OPS ${(e.ops/1000).toFixed(3).replace(/^0/,'')}`:''}`:`${+e.h}安打`}</small>`,val=e=>T?`<em class="tp">${escH(e.top)}</em>`:`<em>${e.ab>0?`<span>${+e.ab}打数</span>`:''}${+e.v}</em>`,note=T?'':`少年野球から引退まで、いちばん打てた人生の記録が載ります。`;
  const bt=e=>e.bat?`<span class="bt${e.bat==='左'?' l':''}">${escH(e.bat)}</span>`:'',vac=n=>Array.from({length:Math.max(0,9-n)},(_,i)=>`<li class="va"><i>${n+i+1}<s>${RK_POS[n+i]}</s></i><b>空席</b></li>`).join('');B.innerHTML=(L.length?`${T?'':`<div class="rk1"${pk(L[0])}><div><span>${RK_T[c]}</span><b>${bt(L[0])}${escH(L[0].name)}</b>${L[0].ab>0?`<small class="ab">${+L[0].ab}打数</small>`:''}</div><i>${+L[0].v}</i></div>`}<ol class="${T?'nine':''}">${L.slice(T?0:1).map(e=>`<li${pk(e)} class="${e.me?'me':''}${!T&&e.rank===1?' tie':''}"><i>${+e.rank}${T?`<s>${RK_POS[e.rank-1]||''}</s>`:''}</i><b>${bt(e)}${escH(e.name)}</b>${val(e)}${T?line(e):''}</li>`).join('')}${T?vac(L.length):''}</ol>`:T?`<ol class="nine">${vac(0)}</ol>`:`<p>${T?'':`まだ誰もいません。最初の1${u}で1位です。`}</p>`)+(note?`<p>${note}</p>`:'');B.scrollTop=0;
  if(!RK.name)M.innerHTML='<button data-n>名前を決めて参加する</button>';
  else M.innerHTML=(x.me?`<b>${+x.me.rank}位${T&&x.me.rank<=9?` ${RK_POS[x.me.rank-1]}`:''}</b>${bt(x.me)}${escH(RK.name)} ・ ${T?escH(x.me.top):x.me.ab>0?`${+x.me.ab}打数${+x.me.v}${n}`:+x.me.v+u}${T?line(x.me):`<small>${rkNext({...x.me,u})}（${+x.me.of}人中）</small>`}`:`${escH(RK.name)}<small>${x.rename?'この名前は使えなくなりました。名前を変えると順位に戻ります':x.check?'確認中の記録です。確認が終わるまで順位には出ません':'まだ記録がありません'}</small>`)+(x.rename?'<button data-n data-rn>名前を変える</button>':'<button data-n>プロフィール</button>');}
$('goRank').addEventListener('click',rkShow);$('rkClose').addEventListener('click',()=>{rkN++;$('rkPanel').classList.remove('on');});
$('rkCat').addEventListener('click',e=>{const b=e.target.closest('[data-c]');if(b){RK.cat=b.dataset.c;rkShow();}});$('rkSpan').addEventListener('click',e=>{const b=e.target.closest('[data-s]');if(b){RK.span=b.dataset.s;rkShow();}});
$('rkMe').addEventListener('click',e=>{if(!e.target.closest('[data-n]'))return;if(!RK.name||e.target.closest('[data-rn]')){nmOpen();return;}rkN++;$('rkPanel').classList.remove('on');pfOpen();PPS.rk=1;});
$('rsRank').addEventListener('click',()=>{if(rkShut()&&!(RES&&RES.day)){rkShow();return;}if(!RK.name){nmOpen();return;}if(RES&&RES.day){$('rsGo').click();return;}const m=RES&&RES.kind==='game'&&rkPick();RK.cat=m?m.c:'top';rkShow();});
function nmOpen(){$('nmErr').textContent='';$('nmIn').value=RK.name;$('nmPanel').classList.add('on');$('nmIn').focus();}
$('nmNo').addEventListener('click',()=>$('nmPanel').classList.remove('on'));
$('nmForm').addEventListener('submit',async e=>{e.preventDefault();const b=$('nmOk');if(b.disabled)return;b.disabled=true;$('nmErr').textContent='';const x=ON_SITE&&(RK.on||!DEV)?await rkApi('name',{pid:RK.pid,name:$('nmIn').value}):{ok:!!$('nmIn').value.trim(),name:$('nmIn').value.trim(),why:'名前を入れてください'};b.disabled=false;if(!x.ok){$('nmErr').textContent=x.why;return;}
  RK.name=x.name;rkSave();$('nmIn').blur();$('nmPanel').classList.remove('on');if($('pfPanel').classList.contains('on')){pfDraw(1);ppLoad();}pfSend();if(RES&&RES.kind==='end'&&$('resPanel').classList.contains('on'))setTimeout(rkEnd);else rkLine();if($('rkPanel').classList.contains('on'))rkShow();if($('dyPanel').classList.contains('on'))dyOpen();rkPump();dyPump();});
/* ---------- 今日の五打席: 全員が同じ投手の同じ球を打つ。1日1回、日本時間0時で切り替わる ---------- */
const DAY0=Date.UTC(2026,11,31)/864e5,DY_TRY=!ON_SITE||DEV;/* 初日=2026年12月31日。手元では前から何度でも試せる */
/* [投手, 球場]。初日から順に使い、終わったら最初に戻る */
const DAYS=[['hebizuka','night'],['gen','river'],['kujo','dome'],['tadokoro','school'],['ramon','ocean'],['ohba','riverDusk'],['kaminaga','koshien'],['sakura','river'],['samejima','night'],['mccoy','brickDay'],['mizuki','campus'],['ibuki','pref'],['stone','dome'],['ace6','school'],['iwasaki','pref'],['cy','mlb'],['kuroda','nightpark'],['kenta','river'],['aceP','night'],['arashi','school'],['gozen','nightpark'],['shindo','campus'],['ichigun','dome'],['nanshi','school'],['nigun','pref']];
let dySkew=0,DYC=null;const dyToday=()=>{const d=Math.floor((Date.now()+324e5)/864e5)+dySkew;return DY_TRY?Math.max(d,DAY0):d;};
const dyOf=d=>{const k=d-DAY0,[id,th]=k>=1&&k<=3?['gen',['riverNY','riverDusk','river'][k-1]]:DAYS[k<1?0:(k-2)%DAYS.length];return {d,no:k+1,th,tag:k>=1&&k<=3?` DAY${k}`:'',p:[...DAYP,...DIFF].find(x=>x.id===id)};};
const dyNew=d=>({d,log:[],det:[],n:0,b:0,s:0,done:0,bat:''}),dySave=()=>store.set('day',DYC.s);
function dyLoad(){const d=dyToday();if(d<DAY0)return DYC=null;let s=store.get('day',null);if(!s||s.d!==d||!Array.isArray(s.log))s=dyNew(d);return DYC={...dyOf(d),s};}
const dySum=s=>{const p={pa:0,ab:0,h:0,tb:0,hr:0,bb:0,k:0};s.log.forEach(l=>{const c=rkCode(l);p.pa++;if(c==='b')p.bb++;else{p.ab++;if(c==='k')p.k++;else if(c!=='o'){p.h++;p.tb+=+c;if(c==='4')p.hr++;}}});p.v=p.tb+p.bb;return p;};
const dyFar=s=>Math.max(0,...s.det.map(x=>x.r&&x.d||0)),dyLine1=(p,far)=>`${p.v}塁 ・ ${lineOf(p)}${far?` ・ 最長${far}m`:''}`;
var PF,dyUp;function dyNote(){const b=$('goDay'),c=G.mode==='daily'?DYC:dyLoad();b.hidden=!c;if(!c)return;const s=c.s,n=s.log.length;$('dayNote').textContent=s.done?`${dySum(s).v}塁${s.rk?` ・ ${s.rk.rank}位`:''}`:n||s.n?`続きから ${n+1}打席目`:`対 ${c.p.n}${c.tag}`;}
/* 球を投げる前に数えておくので、途中で開き直しても同じ球は打ち直せない */
function dyNext(){const s=DYC.s;if(s.log.length>=5){dyFinish();return true;}s.n++;s.b=G.b;s.s=G.s;dySave();return false;}
function dyPA(kind,label,isHit,bases){const s=DYC.s;s.log.push(label);s.det.push({r:bases===4?2:isHit||kind==='bb'?1:0,...(kind==='bb'||kind==='k'?{}:G.paHit||{})});G.paHit=null;s.n=0;G.b=G.s=s.b=s.s=0;dySave();}
function dyFinish(){const s=DYC.s,p=dySum(s);s.done=1;dySave();pfDay();showResult({day:DYC.no,th:curTheme(),look:null,p,log:s.log,det:s.det,who:`今日の五打席 No.${DYC.no} ・ 対 ${DYC.p.n}${DYC.tag}`,line:dyLine1(p,0),near:''});}
function dyTweet(){const s=DYC.s,p=dySum(s),far=dyFar(s);return `今日の五打席 No.${DYC.no}\n対 ${DYC.p.n}${DYC.tag}（${DYC.p.role}）\n\n${s.det.map((x,i)=>'人生五打席'[i]+['⬛','🟧','🟨'][x.r]).join('')}\n${p.v}塁 ${lineOf(p)}${far?` 最長${far}m`:''}${s.rk?`\n${s.rk.rank}位 / ${s.rk.of}人中`:''}\n\n同じ球、打てる？\n#人生五打席\n`;}
function dyLine(){const b=$('rsRank'),s=DYC&&DYC.s;b.hidden=!RK.on||!s;if(b.hidden)return;b.textContent='';if(!RK.name){const u=document.createElement('u');u.textContent='名前を決めて、今日の順位に載せる';b.append(u);return;}
  if(!s.rk){b.append('順位を調べています…');return;}b.append('今日 ');const e=document.createElement('em');e.textContent=`${s.rk.rank}位`;b.append(e,` / ${s.rk.of}人中`);RES.tweet=dyTweet();$('rsX').href=$('shX').href=xLink(RES.tweet);}
function dySend(){dyLine();if(DY_TRY)return;const s=DYC.s;store.set('dayQ',{day:s.d,log:s.log.map(rkCode),far:dyFar(s),bat:s.bat==='L'?'L':'R'});dyPump();}
let dyBusy=false;async function dyPump(n=0){const q=store.get('dayQ',null);if(!q||dyBusy||!RK.on||!RK.name)return;dyBusy=true;let x=await rkApi('daily',{pid:RK.pid,...q,lite:1});if(x.code===409){const m=await rkApi('name',{pid:RK.pid,name:RK.name});if(m.ok)x=await rkApi('daily',{pid:RK.pid,...q,lite:1});}dyBusy=false;
  if(x.ok||x.code===400)store.set('dayQ',null);else if(n<6)setTimeout(()=>dyPump(n+1),6000);
  if(x.ok&&x.me&&DYC&&DYC.s.d===q.day){DYC.s.rk={rank:x.me.rank,of:x.me.of};dySave();if(RES&&RES.day&&resOn())dyLine();else dyNote();}}
/* 今日の順位は後から打った人で変わるので、タイトルに出すたびに取り直す(30秒に1回まで) */
let dyRt=-1e9;function dyRk(me){if(!me||!DYC)return;DYC.s.rk={rank:me.rank,of:me.of};dySave();}
async function dyFresh(){const c=dyLoad();if(!c||!c.s.done||!RK.on||!RK.name||performance.now()-dyRt<3e4||Date.now()-store.get('dyAt',0)<18e5)return;dyRt=performance.now();store.set('dyAt',Date.now());const x=await rkApi('daily',{pid:RK.pid,day:c.d,lite:1});if(x.ok&&x.me&&DYC&&DYC.d===c.d){dyRk(x.me);dyNote();}}
/* その日の順位でもらえる限定称号。ない日はボタンごと出さない */
const DY_RW=[['一刀蛇断','蛇の目破り'],['一富士','源さんの初孫'],['二鷹','源さんの初孫'],['三茄子','源さんの初孫']];
function dyRw(on){const r=DYC&&DY_RW[DYC.d-DAY0],b=$('dyRw'),o=$('dyRwB');b.hidden=!r;on=!!(r&&on);b.setAttribute('aria-expanded',on);b.textContent=on?'ランキング報酬を閉じる':'ランキング報酬';o.hidden=!on;if(on)o.innerHTML=`<div><b>${DYC.d>DAY0?'1〜5位':'1位'}</b><span class="ppP q4">${r[0]}</span></div><div><b>${DYC.d>DAY0?'6〜50位':'2〜9位'}</b><span class="ppP q3">${r[1]}</span></div><p>今夜0時の順位で決まる限定称号。${DYC.d>DAY0?'<br>「源さんの初孫」は1人1つまで。':''}</p>`;}
$('dyRw').addEventListener('click',()=>dyRw($('dyRwB').hidden));
let dyN=0;async function dyOpen(){dyRw(0);const c=dyLoad(),k=++dyN;if(!c)return;if(!$('dyPanel').classList.contains('on')){dyScene();$('dyPanel').firstElementChild.scrollTop=0;}const s=c.s,n=s.log.length,on=n||s.n,D=new Date(c.d*864e5);$('dyDate').textContent=`${D.getUTCMonth()+1}月${D.getUTCDate()}日 ・ No.${c.no}`;$('dyName').textContent=c.p.n+c.tag;$('dyRole').textContent=c.p.role;
  $('dyRule').hidden=!!s.done;$('dySide').hidden=!!on||!!s.done;$('dyGo').hidden=!!s.done&&!DY_TRY;$('dyGo').textContent=s.done?'もう一度試す（確認用）':on?`${n+1}打席目から続ける`:'挑戦する';$('dyRes').hidden=!s.done;
  if(s.done){const p=dySum(s),h=Math.ceil((864e5-(Date.now()+324e5)%864e5)/6e4);$('dyV').textContent=p.v;$('dyL').textContent=`${lineOf(p)}${dyFar(s)?` ・ 最長${dyFar(s)}m`:''}`;$('dyX').href=xLink(dyTweet());$('dyFree').firstElementChild.textContent=`${c.p.n}とフリー対戦`;$('dyLeft').textContent=`次の投手まで ${h>=60?`${Math.floor(h/60)}時間`:''}${h%60}分`;}
  sideUI();$('dyPanel').classList.add('on');const B=$('dyBody'),M=$('dyMe');B.innerHTML='';M.textContent='';M.hidden=!RK.on;if(!RK.on)return;
  B.innerHTML='<p>順位を読み込んでいます…</p>';const x=await rkApi('daily',{pid:RK.pid,day:c.d});if(k!==dyN)return;if(x.ok&&x.me&&DYC&&DYC.d===c.d&&DYC.s.done){dyRt=performance.now();dyRk(x.me);}if(!x.ok){B.firstChild.textContent=x.why;return;}
  const bt=e=>`<span class="bt${e.bat==='左'?' l':''}">${escH(e.bat)}</span>`,ln=e=>`<small>${+e.ab}打数${+e.h}安打 ${+e.hr}本${e.bb>0?` ${+e.bb}四球`:''}${e.far>0?` ・ 最長${+e.far}m`:''}</small>`;
  B.innerHTML=(x.prev?`<p class="pv">昨日の1位　<b>${escH(x.prev.name)}</b>　${+x.prev.v}塁</p>`:'')+(x.list.length?`<ol>${x.list.map(e=>`<li${pk(e)} class="${e.me?'me':''}"><i>${+e.rank}</i><b>${bt(e)}${escH(e.name)}</b><em class="v">${+e.v}<span>塁</span></em>${ln(e)}</li>`).join('')}</ol>`:'<p>まだ誰も挑戦していません。最初の1人になれます。</p>');B.scrollTop=0;
  if(!RK.name)M.innerHTML='<button data-n>名前を決めて順位に載せる</button>';else M.innerHTML=x.me?`<b>${+x.me.rank}位</b>${bt(x.me)}${escH(RK.name)} ・ ${+x.me.v}塁<small>${+x.me.of}人中</small>`:`${escH(RK.name)}<small>${x.rename?'この名前は使えなくなりました。名前を変えると順位に戻ります':s.done?'記録を送っています':'今日はまだ挑戦していません'}</small>${x.rename?'<button data-n>名前を変える</button>':''}`;}
function dyStart(){let c=dyLoad();if(!c||c.s.done&&!DY_TRY)return;if(c.s.done)c.s=dyNew(c.d);const s=c.s;if(s.bat)opt.bat=s.bat;else s.bat=opt.bat==='L'?'L':'R';store.set('opt',opt);dySave();audio();dyN++;for(const k of ['dyPanel','title'])$(k).classList.remove('on');
  G.introSeen=false;G.mode='daily';G.b=s.b;G.s=s.s;G.pitch=null;setCamBase();setHint();sideUI();updBoard();$('hint').classList.add('on');nextPitch();}
/* 挑戦が終わった人だけ、その日の投手と何度でも。球は毎回ちがい、今日の順位には送らない */
function dyFree(){const c=dyLoad();if(!c||!c.s.done)return;audio();dyN++;for(const k of ['dyPanel','title'])$(k).classList.remove('on');G.introSeen=false;G.mode='game';G.dp=dyOf(c.d);G.b=0;G.s=0;G.pitch=null;setCamBase();setHint();sideUI();updBoard();$('hint').classList.add('on');nextPitch();}
$('dyFree').addEventListener('click',dyFree);
$('goDay').addEventListener('click',()=>{audio();dyOpen();});$('dyClose').addEventListener('click',()=>{dyN++;$('dyPanel').classList.remove('on');dyNote();if($('title').classList.contains('on'))titleGo();});$('dyPanel').firstElementChild.addEventListener('scroll',e=>$('dyPanel').style.setProperty('--d',Math.min(.86,e.target.scrollTop/200)));$('dyGo').addEventListener('click',dyStart);
$('dySide').addEventListener('click',e=>{const b=e.target.closest('[data-b]');if(!b)return;opt.bat=b.dataset.b;store.set('opt',opt);sideUI();});$('dyMe').addEventListener('click',e=>{if(e.target.closest('[data-n]'))nmOpen();});
/* ---------- プロフィール: 称号・背番号・通算成績・投手図鑑・これまでの人生。端末の中だけに保存する ---------- */
PF=Object.assign({v:0,t:'rookie',got:{},nw:[],num:'',uni:'white',tot:blankPh(),far:0,farV:'',hr:{},nodes:[],lives:[],born:1,top:0,topL:'少年野球',days:[],f:{},rk:{}},store.get('pf',{}));
const pfSave=()=>{if(!pfDemo)store.set('pf',PF);};let pfDemo=null,pfT='st',pfQ=[],pfTm=0;
const PFP=[...DIFF,...DAYP],PF_N=Object.keys(NODES).length;
/* [id, 称号, 条件, 格1〜4, 達成したか, [今,目標]] */
const pfF=k=>PF.f[k]||0,TT=k=>PF.tot[k]||0,cnt=(k,g)=>()=>[TT(k),g],top=n=>()=>PF.top>=n,hrO=id=>()=>(PF.hr[id]||0)>0,wn=(...a)=>()=>a.some(x=>PF.nodes.includes(x));
/* ランキングの称号は年ごと。年は日本時間 */
const pfYr=()=>new Date(dyToday()*864e5).getUTCFullYear()%100,pfYrs=()=>Array.from({length:Math.max(1,pfYr()-25)},(_,i)=>26+i),AWG=k=>(PF.aw||{})[k]||0,AWD={hb1:1,hb9:1,f1:2,f2:3,f3:4,mg:4},pfOld=id=>{if(AWD[id])return dyToday()>DAY0+AWD[id]||AWD[id]>1&&dyToday()<=DAY0;/* 次の相手がばれないよう、源さんの称号は1/1まで一覧に出さない */const m=/^(?:r9|rh|rhr)(?:y(\d\d))?$/.exec(id);return !!m&&+(m[1]||26)<pfYr();};
if(!PF.ry)PF.ry={26:{...PF.rk}};
const PF_TI=[['出世',[
  ['rookie','野球少年','野球人生を始める',1,()=>true],['zen','全国の土','全国大会に出る',2,wn('koshien','koshienC','koshienP','kiseki','senbatsu','zenkoku')],['kiseki','九人の奇跡','部員9人の弱小校で、全国へ行く',3,wn('kiseki')],
  ['pro','ドラフトの主役','プロ野球選手になる',2,()=>wn('ikusei','farm','minor','ichi','mlb')()||PF.top>=9],['ichi','一軍の男','プロ一軍に上がる',2,top(11)],['sam','日の丸を背負う者','日本代表に選ばれる',3,top(13)],['mlb','海を渡った打者','メジャーの打席に立つ',3,top(14)],
  ['star','球宴の男','メジャーの球宴に出る',3,top(15)],['champ','世界一の男','メジャーで世界一になる',4,top(17)],['dendo','殿堂入り','メジャーで殿堂入りする',4,top(18)]]],
 ['一試合の伝説',[
  ['h3','猛打賞','1試合で3安打',1,()=>pfF('h')>=3],['ob5','アウトにならない男','1試合の5打席すべてで出塁',2,()=>pfF('ob')>=5],['h5','五打数五安打','1試合で5安打',3,()=>pfF('h')>=5],['cyc','サイクル安打','1試合で単打・二塁打・三塁打・本塁打',4,()=>pfF('cyc')>0],
  ['hr2','二発屋','1試合で2本塁打',1,()=>pfF('hr')>=2],['hr3','三発の衝撃','1試合で3本塁打',3,()=>pfF('hr')>=3],['hr5','五打席五発','1試合で5本塁打',4,()=>pfF('hr')>=5]]],
 ['積み重ね',[
  ['t10','初々しいバット','通算10安打',1,()=>TT('h')>=10,cnt('h',10)],['t50','安打職人','通算50安打',2,()=>TT('h')>=50,cnt('h',50)],['t200','安打製造機','通算200安打',3,()=>TT('h')>=200,cnt('h',200)],['t1000','千本の足跡','通算1000安打',4,()=>TT('h')>=1000,cnt('h',1000)],
  ['b10','長距離砲','通算10本塁打',1,()=>TT('hr')>=10,cnt('hr',10)],['b50','大砲','通算50本塁打',2,()=>TT('hr')>=50,cnt('hr',50)],['b100','百発百中','通算100本塁打',3,()=>TT('hr')>=100,cnt('hr',100)],['b500','アーチの化身','通算500本塁打',4,()=>TT('hr')>=500,cnt('hr',500)],
  ['f130','場外の香り','飛距離130mの本塁打',2,()=>PF.far>=130,()=>[PF.far,130]],['f150','月まで飛ばした男','飛距離150mの本塁打',4,()=>PF.far>=150,()=>[PF.far,150]]]],
 ['投手との因縁',[
  ['kenta','大人げない人','小学生のケンタから本塁打',1,hrO('kenta')],['gen','河川敷の友','源さんから本塁打',1,hrO('gen')],['kuj','守護神を黙らせた男','九条から本塁打',3,hrO('kujo')],['shi','獅子狩り','獅堂から本塁打',3,hrO('aceP')],['cy','世界最高の右腕を砕く','ヴァンスから本塁打',3,hrO('cy')],['hebi','蛇使い','蛇塚から本塁打',3,hrO('hebizuka')],
  ['met','顔が広い打者',`キャリアの投手${DIFF.length}人全員と対戦`,3,()=>met.length>=DIFF.length,()=>[met.length,DIFF.length]],['all','全投手撃破',`${DIFF.length}人全員から本塁打`,4,()=>DIFF.every(d=>PF.hr[d.id]),()=>[DIFF.filter(d=>PF.hr[d.id]).length,DIFF.length]]]],
 ['人生いろいろ',[
  ['b2','二度目の人生','引退して、生まれ変わる',1,()=>PF.born>=2&&PF.lives.length>0],['b10l','輪廻転生','10回目の人生を始める',2,()=>PF.born>=10,()=>[PF.born,10]],['b50l','打席に取り憑かれた魂','50回目の人生を始める',4,()=>PF.born>=50,()=>[PF.born,50]],
  ['rise','どん底からの一軍','どん底編を通って、プロ一軍へ',4,()=>pfF('rise')>0],['yoru','深夜の住人','深夜のバッティングセンターにたどり着く',1,wn('yoru')],['sal','月給取り','会社員になる',1,wn('salary')],
  ['n30','寄り道の達人','30種類の進路を歩く',2,()=>PF.nodes.length>=30,()=>[PF.nodes.length,30]],['nall','すべての道を知る者',`${PF_N}種類の進路をすべて歩く`,4,()=>PF.nodes.length>=PF_N,()=>[PF.nodes.length,PF_N]],
  ['k5','五打席五三振','1試合で5三振',1,()=>pfF('k')>=5],['bb3','歩く男','1試合で3四球',1,()=>pfF('bb')>=3]]],
 ['今日の五打席',[
  ['d1','挑戦者','今日の五打席に挑戦する',1,()=>PF.days.length>=1],['d3','三日坊主ではない','今日の五打席に3日挑戦',1,()=>PF.days.length>=3,()=>[PF.days.length,3]],['d10','日替わりの鬼','今日の五打席に10日挑戦',3,()=>PF.days.length>=10,()=>[PF.days.length,10]],['dv','本日の主役','今日の五打席で合計10塁以上',3,()=>pfF('dv')>=10],['hb1','一刀蛇断','2026年12月31日 蛇塚の順位で1位',4,()=>AWG('hb')===1],['hb9','蛇の目破り','2026年12月31日 蛇塚の順位で2〜9位',3,()=>AWG('hb')>1],['f1','一富士','1月1日 源さんDAY1の順位で1〜5位',4,()=>AWG('f1')>0],['f2','二鷹','1月2日 源さんDAY2の順位で1〜5位',4,()=>AWG('f2')>0],['f3','三茄子','1月3日 源さんDAY3の順位で1〜5位',4,()=>AWG('f3')>0],['mg','源さんの初孫','源さんDAY1〜3のどれかで6〜50位',3,()=>AWG('mg')>0]]],
 ['ランキング',[
...pfYrs().flatMap(y=>{const q=y===26?'':'y'+y,w=k=>y===26?(PF.ry[y]||{})[k]:undefined;/* '27からは決め方を決めるまで配らず、一覧では「？？？」のまま */return [['r9'+q,`'${y} ベストナイン`,`20${y}年にベストナインに入る`,4,()=>w('top')<=9],['rh'+q,`'${y} 最多安打`,`20${y}年に安打ランキングで1位`,4,()=>w('h')===1],['rhr'+q,`'${y} 本塁打王`,`20${y}年に本塁打ランキングで1位`,4,()=>w('hr')===1]];})]]];
/* 取るまで条件も見せない称号 */const PF_HID='kiseki f150 kenta gen hebi b50l rise yoru sal k5 bb3'.split(' ');
const PF_L=PF_TI.flatMap(x=>x[1]),pfTi=id=>PF_L.find(x=>x[0]===id)||PF_L[0];
/* 背中に出すユニフォーム: [id, 名前, 地, 文字, ふち, 縦じま, 条件, 開いたか] */
const PF_UN=[['white','ホーム','#efeee8','#14204e','#c22a22',0,'',()=>true],['navy','ネイビー','#1c2f6b','#ffffff','#0b1430',0,'10安打',()=>TT('h')>=10],['pin','縦じま','#f2f1ec','#111318','#c9a23a',1,'全国大会',()=>!!PF.got.zen],['green','深緑','#1a5236','#f3e7c8','#0a2618',0,'3回目の人生',()=>PF.born>=3],
 ['red','猛打の赤','#a3201f','#ffffff','#3c0808',0,'1試合3本塁打',()=>pfF('hr')>=3],['black','黒と金','#15161a','#ffd36b','#5a3c0a',0,'プロ一軍',()=>PF.top>=11],['jp','日の丸','#ffffff','#c22a22','#12204c',0,'日本代表',()=>PF.top>=13],['gold','殿堂の金','#d9a93a','#1b1206','#fff3c4',1,'殿堂入り',()=>PF.top>=18]];
const PF_J='M92 20Q120 38 148 20L186 38Q200 46 207 62L234 116 198 136 184 108 186 256Q120 270 54 256L56 108 42 136 6 116 33 62Q40 46 54 38Z';
const pfU=()=>PF_UN.find(u=>u[0]===PF.uni)||PF_UN[0];
let pfK=0;function pfJer(sh,ink,ink2,pin,num,name){const k='j'+(++pfK),n=[...(name||'')].length,fs=n>7?15:n>4?19:23;return `<svg viewBox="0 0 240 272" aria-hidden="true"><defs><clipPath id="${k}"><path d="${PF_J}"/></clipPath><linearGradient id="${k}g" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".34"/><stop offset=".3" stop-color="#000" stop-opacity="0"/><stop offset=".62" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#000" stop-opacity=".38"/></linearGradient></defs><g clip-path="url(#${k})"><path d="${PF_J}" fill="${sh}"/>${pin?Array.from({length:19},(_,i)=>`<path d="M${12+i*12} 0V272" stroke="${ink}" stroke-width="1.4" opacity=".5"/>`).join(''):''}<path d="M6 116L42 136M234 116L198 136" stroke="${ink}" stroke-width="13"/><path d="M56 108L52 60M184 108L188 60" stroke="#000" stroke-width="2" opacity=".25"/><rect width="240" height="272" fill="url(#${k}g)"/></g><path d="M92 20Q120 38 148 20" fill="none" stroke="${ink}" stroke-width="6"/>${name?`<text x="120" y="82" text-anchor="middle" font-family="'Zen Kaku Gothic New',sans-serif" font-weight="900" font-size="${fs}" fill="${ink}">${escH(name)}</text>`:''}${num!==''?`<text x="120" y="192" text-anchor="middle" font-family="Oswald,sans-serif" font-weight="700" font-size="108" fill="${ink}" stroke="${ink2}" stroke-width="7" paint-order="stroke" stroke-linejoin="round">${escH(num)}</text>`:''}</svg>`;}
const pfMine=(u,n=1)=>pfJer(u[2],u[3],u[4],u[5],PF.num===''?(n?'':'5'):PF.num,n?RK.name:'');
const pfAvg=()=>TT('ab')?(TT('h')/TT('ab')).toFixed(3).replace(/^0/,''):'.---';
function pfTop(ids){const t=topOf(ids.filter(Boolean));if(t&&t[0]>PF.top){PF.top=t[0];PF.topL=t[1];}}
function pfCheck(){if(pfDemo)return;for(const x of PF_L)if(!PF.got[x[0]]&&x[4]()){PF.got[x[0]]=1;if(x[0]!=='rookie'){PF.nw.push(x[0]);pfQ.push(x[0]);}}pfSave();pfBtn();}
function pfPA(kind,isHit,bases){if(pfDemo||G.mode==='bc')return;const c=G.mode==='career',t=PF.tot;if(c){t.pa++;if(kind!=='bb')t.ab++;if(kind==='k')t.k++;if(kind==='bb')t.bb++;if(isHit){t.h++;t.tb+=bases;if(bases===4)t.hr++;}if(!PF.nodes.includes(car.node))PF.nodes.push(car.node);}
  if(bases===4&&isHit){const p=LV();PF.hr[p.id]=(PF.hr[p.id]||0)+1;const d=(G.paHit||{}).d||0;if(d>PF.far){PF.far=d;PF.farV=p.n;}}pfCheck();}
function pfGame(log){const c=log.map(rkCode),n=(...a)=>c.filter(x=>a.includes(x)).length,s=(k,v)=>{PF.f[k]=Math.max(pfF(k),v);};s('h',n('1','2','3','4'));s('hr',n('4'));s('ob',n('1','2','3','4','b'));s('k',n('k'));s('bb',n('b'));if(['1','2','3','4'].every(x=>c.includes(x)))PF.f.cyc=1;}
function pfCareer(){pfGame(car.path[car.path.length-1].log);const ids=car.path.map(e=>e.id);pfTop([...ids,car.over||car.node]);
  if([...ids,car.node].some(k=>(NODES[k]||{}).era===E9)&&['ichi','title','samurai','mlb'].includes(car.over||car.node))PF.f.rise=1;
  {const t=car.tot,b=PF.my||{};if((t.h||0)>=(b.h||0))PF.my={h1:t.h,ab:t.ab,h:t.h,hr:Math.max(b.hr||0,t.hr)};else if(t.hr>(b.hr||0))PF.my={...b,hr:t.hr};}
  if(car.over){const t=topOf([...ids,car.over]);PF.lives.unshift({n:PF.born,r:t[1],e:txR(car.endT),l:lineOf(car.tot),a:ageOf()});PF.lives=PF.lives.slice(0,30);}else if(!PF.nodes.includes(car.node))PF.nodes.push(car.node);pfCheck();}
function pfDay(){const s=DYC.s;pfGame(s.log);PF.f.dv=Math.max(pfF('dv'),dySum(s).v);if(!PF.days.includes(s.d))PF.days.push(s.d);pfCheck();}
function pfFlush(){if(!pfQ.length)return;clearTimeout(pfTm);const q=pfQ.map(pfTi).sort((a,b)=>b[3]-a[3]);pfQ=[];const e=$('pfToast');e.innerHTML=`<small>称号を獲得${q.length>1?` ・ ほか${q.length-1}つ`:''}</small><b class="r${q[0][3]}">${escH(q[0][1])}</b>`;pfTm=setTimeout(()=>{e.classList.add('on');pfTm=setTimeout(()=>e.classList.remove('on'),3600);},350);}
function pfBtn(){const b=$('goPf');b.firstElementChild.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="8" r="4.1"/><path d="M4.2 20.4c.7-4 3.9-6.2 7.8-6.2s7.1 2.2 7.8 6.2"/></svg>';b.lastElementChild.hidden=!PF.nw.length;}
/* ---- ポスター ---- */
const PP_PO=[['振り抜き',1.95,.72],['構え',-1,.78],['タメ',-2,.62],['インパクト',1.02,.98],['背中',1.95,.30]],
 PP_TH=[['night','ナイター'],['riverDusk','夕方の河川敷'],['school','校庭'],['nightpark','深夜の公園'],['dusk','夕焼け'],['koshien','夏の聖地','全国大会',()=>!!PF.got.zen],['ocean','南国','南国の球場に立つ',()=>PF.nodes.some(k=>(NODES[k]||{}).th==='ocean')],['brickDay','アメリカ','アメリカの高校',()=>PF.nodes.some(k=>/brick/.test((NODES[k]||{}).th))],['dome','ドーム','プロ一軍',()=>PF.top>=11],['mlb','メジャー','メジャー',()=>PF.top>=14]],
 PP_LY=['大きく','縦書き','くり返し'],PP_FT=[['Dela Gothic One',400,'極太'],['Zen Kaku Gothic New',900,'ゴシック'],['Shippori Mincho B1',800,'明朝'],['Yuji Boku',400,'筆'],['Reggae One',400,'劇画']],
 PP_CO=['#ffffff','#ffb238','#ff3b2f','#2f7bff','#21c46b','#ff5fa8','#0a0c0d'],PP_FI=['塗り','ふちだけ','ネオン'],PP_GR=[['ふつう',.86,1],['モノクロ',.9,0],['フィルム',.72,.62],['濃いめ',.8,1.35]];
const fmB=k=>Math.max((PF.my||{})[k]||0,((typeof car!=='undefined'&&car&&car.tot)||{})[k]||0);
const FM_ALL=/claude|anthropic/.test(location.hostname);/* 試作を見る場所では全部選べる */
/* 12/31 14:30(日本時間)から */const FM_ON=()=>FM_ALL||Date.now()>=Date.UTC(2026,11,31,5,30);
const fmC=(k,A,v)=>`<div class="ppC" style="flex-wrap:wrap;overflow:visible">${A.map(([t,c,ok],i)=>{const lk=ok&&!ok()&&!FM_ALL;return `<button data-e="${k}" data-v="${i}" class="${i===v?'on':''}${lk?' lk':''}"${lk?' disabled':''}>${t}${lk?`<small style="font-size:11px;margin-left:7px;opacity:.85">${c}</small>`:''}</button>`;}).join('')}</div>`;
PF.ps=Object.assign({kf:0,ff:0,po:0,th:'night',ly:0,ft:0,co:0,fi:0,gr:0,an:null},PF.ps||{});
const PPS={fa:-2.35,e:0,k:0,an:0,cv:document.createElement('canvas'),key:'',n:0,shot:null,ff:0},ppL=()=>PPS.vw?PPS.vw.lh:(car.bat||opt.bat)==='L';
/* いま映している人。ランキングから開いたときは他の人(PPS.vw) */
function ppWho(){return PPS.vw||{n:RK.name,ps:PF.ps,num:PF.num,uni:PF.uni,t:PF.t};}
function pfOn(){return !!PF&&$('pfPanel').classList.contains('on')&&GL3;}
const ppAn=()=>fmOn()?PPS.fa:ppWho().ps.an==null?PP_PO[ppWho().ps.po][2]:ppWho().ps.an;
/* 打者のまわりを回るカメラ。編集中は人物を上に寄せる */
const ppView=()=>{const w=PPS.shot?PPS.shot[0]:W,h=PPS.shot?PPS.shot[1]:H;return {W:w,H:h,F:Math.min(h*1.5,w*3.3)*(1-.36*(PPS.shot?0:PPS.k))};};
function ppCam(now){const k=PPS.shot?0:PPS.k,L=ppL()?-1:1,a=ppAn()+PPS.an+Math.sin(now/5200)*.035,r=4.35,cx=-1,V=ppView(),x=cx+Math.cos(a)*r,z=Math.sin(a)*r,y=.5,dx=cx-x,dz=-z;
  const up=(.055+.215*k)*V.H/V.F,p=-Math.atan2(1.12-y,r)+up;return {x:x*L,y,z:-z,yaw:Math.atan2(dx*L,-dz),pitch:p};}
/* フォームを選んでいる間は、その場で素振りをくり返す */
let ppFm=0;const fmOn=()=>ppE==='fm'&&!PPS.vw&&!PPS.shot&&$('pfPanel').classList.contains('ed')&&$('pfPanel').classList.contains('sh');
function fmBatter(now,o){if(!ppFm)ppFm=now;const kf=PF.ps.kf|0,t=(now-ppFm)%5200,T1=1650,dur=230,aim={x:.05,y:.95,z:.35};if(t<T1){const L=sm01((t-(kf===1||kf===6?450:760))/(kf===1||kf===6?520:480)),S=sm01((t-(kf===1?1050:T1-190))/(kf===1?600:190));ppSw=null;return {sw:null,L,S:S*.9,aim,hold:0,p:-1,...o};}
  if(t>3500){ppSw=null;return {sw:null,L:0,S:0,aim,hold:0,p:-1,...o};}if(!ppSw||!ppSw.fm)ppSw={fm:1,done:true,L0:1,puff:1,aim};ppSw.dur=dur;ppSw.t0=now-(t-T1);return {sw:ppSw,L:1,S:1,aim,hold:0,p:(t-T1)/dur,...o};}
let ppSw=null;function ppBatter(now){if(fmOn())return fmBatter(now,{mu:0,guide:0,lh:ppL()});ppFm=0;if(ppSw&&ppSw.fm)ppSw=null;const p0=PP_PO[ppWho().ps.po][1],p=p0===1.95?FP[ppWho().ps.ff|0]||p0:p0,lh=ppL(),o={mu:0,guide:0,lh};if(p===-1)return {sw:null,L:0,S:0,aim:STANCE,hold:0,p:-1,...o};if(p===-2)return {sw:null,L:1,S:.55,aim:STANCE,hold:1,p:-1,...o};
  if(!ppSw)ppSw={dur:150,done:true,L0:1,puff:1};ppSw.aim={x:.05,y:.95,z:.35};ppSw.t0=now-150*p;return {sw:ppSw,L:1,S:1,aim:ppSw.aim,hold:0,p,...o};}
const ppLook=()=>{const u=PF_UN.find(u=>u[0]===ppWho().uni)||PF_UN[0],s=u[2],dk=/navy|green|red|black/.test(u[0]);return {key:'pp'+u[0]+ppWho().num,word:'GODASEKI',ink:u[3],ink2:u[4],hat:dk?s:u[3],sock:dk?s:u[3],pin:u[5],num:ppWho().num||' ',shirt:s,pants:u[0]==='black'?'#1c1d22':u[0]==='gold'?'#e9dfc4':u[5]?s:'#e9e8e2',dirt:.12};};
/* 名前の札。3Dの中で打者の後ろに立てるので、体が名前を隠す */
function ppName(c,w,h,box,P=ppWho().ps,t=ppWho().n||'名もなき打者'){const A=[...t],[fn,wt]=PP_FT[P.ft],col=PP_CO[P.co],F=px=>`${wt} ${px}px "${fn}","Zen Kaku Gothic New","Hiragino Sans","Noto Sans JP",sans-serif`,[y0,y1]=box,bh=(y1-y0)*h,by=y0*h;c.clearRect(0,0,w,h);c.textBaseline='alphabetic';c.textAlign='center';c.lineJoin='round';
  const put=(s,x,y,px,fi=P.fi)=>{c.font=F(px);if(fi===0){c.fillStyle=col;c.fillText(s,x,y);}else{c.strokeStyle=col;c.lineWidth=Math.max(2,px*(fi===2?.024:.016));c.strokeText(s,x,y);}},mw=(s,px)=>{c.font=F(px);return c.measureText(s).width;};
  const rows=n=>{const o=[];for(let i=0;i<A.length;i+=n)o.push(A.slice(i,i+n).join(''));return o;};
  if(P.ly===0){let b=null;for(let n=1;n<=A.length;n++){const L=rows(n);if(L.length>1&&L[L.length-1].length<n/2&&A.length>4)continue;const wd=Math.max(...L.map(s=>mw(s,100)))/100,px=Math.min(w*1.02/wd,bh/(L.length*.94));if(!b||px>b.px*1.04)b={px,L};}const lh=b.px*.94,top=by+(bh-lh*b.L.length)/2;b.L.forEach((s,i)=>put(s,w/2,top+lh*i+b.px*.86,b.px));}
  else if(P.ly===1){const la=/^[\x20-\x7e]+$/.test(t);if(la){const px=Math.min(w*.5,bh/(mw(t,100)/100));c.save();c.translate(w*.09,by+bh/2);c.rotate(Math.PI/2);put(t,0,-px*.02,px);c.restore();}else{const m=A.length>5?Math.ceil(A.length/2):A.length,px=Math.min(w*.42,bh/m);[...A].forEach((s,i)=>{const q=i/m|0,x=q?px*.56:w-px*.56,y=by+px*(i%m+.5)+(q?bh-px*(A.length-m):0);c.save();c.translate(x,y);if(/[ー〜~―\-]/.test(s))c.rotate(Math.PI/2);put(s,0,px*.36,px*.98);c.restore();});}}
  else{const px=w*.21,gw=mw(t,px)+px*.4;c.save();c.beginPath();c.rect(0,by,w,bh+h*.05);c.clip();c.translate(w/2,by+bh/2);c.rotate(-.16);for(let r=-7;r<=7;r++)for(let x=-w*1.2-((r+70)*gw*.37)%gw;x<w*1.2;x+=gw){c.globalAlpha=r===0?1:P.fi?.7:.9;put(t,x+gw/2,r*px*1.04+px*.36,px,r%2?1:P.fi);}c.restore();c.globalAlpha=1;}}
function ppPoster(){const V=ppView(),ed=!PPS.shot&&$('pfPanel').classList.contains('ed'),h=1280,w=Math.round(h*V.W/V.H),k=[ppWho().n,ppWho().ps.ly,ppWho().ps.ft,ppWho().ps.co,ppWho().ps.fi,w,ed,PPS.ff].join();if(k!==PPS.key){PPS.key=k;const cv=PPS.cv;if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}ppName(cv.getContext('2d'),w,h,ed?[.075,.50]:[.10,.66]);PPS.n++;}
  return {cv:PPS.cv,n:PPS.n,b:ppWho().ps.fi===2?6:ppWho().ps.co===0?1.9:ppWho().ps.co===6?1:2.1,o:PPS.e};}
/* 今日の五打席: その日の投手が投げ続け、後ろに名前が立つ */
const DYS={t0:0,cv:document.createElement('canvas'),key:'',n:2e6,ff:0};
function dyOn(){return !!(typeof G!=='undefined'&&GL3&&DYC&&$('dyPanel').classList.contains('on')&&$('title').classList.contains('on'))&&!pfOn();}
function dyPt(now){const t=(now-DYS.t0)/1000-1;return t<0?0:Math.min(2.35,t%6);}
function dyGrade(now){const a=(now-DYS.t0)/1000,u=(a-1)%6,dip=a<1?1:Math.min(1,(a<7?1:u/.2),(6-u)/.2),day=/^(night|dome|mlb|ws|nightpark)$/.test(DYC.th)?0:1;return [(day?.7:1)*Math.min(1,a/.4)*Math.max(0,dip),.9];}
function dyCam(now){const d=DYC.p,k=d.sc/1.117,m=d.lefty?1:-1,w=Math.sin((now-DYS.t0)/3800)*.05,low=d.form==='under'?.2:0;if(d.id==='gen')return {x:m*(.86+w)*k,y:1.52*k,z:18.44-6.2*k,yaw:m*(-.135-w*.1),pitch:.153};return {x:m*(1.0+w)*k,y:(.72-low)*k,z:18.44-7.2*k,yaw:m*(-.135-w*.1),pitch:.115+low*.05};}
function dyPoster(){const h=1280,w=Math.round(h*W/H),k=[DYC.p.n,w,DYS.ff].join();if(k!==DYS.key){DYS.key=k;DYS.cv.width=w;DYS.cv.height=h;if(DYC.p.id==='gen'){const g=DYS.cv.getContext('2d'),s=Math.min(h*.118,w*.3);g.clearRect(0,0,w,h);g.font=`400 ${s}px "Yuji Boku","Zen Kaku Gothic New",serif`;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.shadowColor='rgba(40,8,0,.75)';g.shadowBlur=s*.12;[...DYC.p.n].forEach((c,i)=>g.fillText(c,w*.2,h*.138+i*s*.84));if(DYC.d===DAY0+1){const q=Math.min(h*.084,w*.185);g.font=`400 ${q}px "Yuji Boku","Zen Kaku Gothic New",serif`;g.fillStyle='#ffe9b8';[...'謹賀新年'].forEach((c,i)=>g.fillText(c,w*.885,h*.122+i*q*.94));}g.shadowBlur=0;}else ppName(DYS.cv.getContext('2d'),w,h,[.085,.37],{ly:0,ft:0,co:0,fi:0},DYC.p.n);DYS.n++;}return {cv:DYS.cv,n:DYS.n,b:1.9,o:1,d:9.6};}
function dyScene(){DYS.t0=performance.now();ppFonts();const go=()=>{DYS.ff++;};if(DYC.p.id==='gen')for(const t of [0,1200,3500])setTimeout(()=>document.fonts.load('400 40px "Yuji Boku"','源さん謹賀新年').then(go,go),t);document.fonts.load('400 40px "Dela Gothic One"',DYC.p.n).then(go,go);setTimeout(()=>document.fonts.load('400 40px "Dela Gothic One"',DYC?DYC.p.n:'').then(go,go),1500);}
const ppGrade=()=>{const g=PP_GR[ppWho().ps.gr];return [g[1]*(.25+.75*PPS.e),g[2]];};
let ppT0=0;function ppTick(now){const d=Math.min(.05,(now-ppT0)/1000);ppT0=now;PPS.e=Math.min(1,PPS.e+d*2.2);const t=$('pfPanel').classList.contains('ed')?1:0;PPS.k+=(t-PPS.k)*(1-Math.exp(-d*9));if(!ppDg)PPS.an*=1;}
/* 書体はプロフィールを開いたときだけ読む */
let ppFl=0;function ppFonts(){if(!ppFl){ppFl=1;const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Reggae+One&family=Shippori+Mincho+B1:wght@800&family=Yuji+Boku&display=swap';l.onload=ppLoad;document.head.append(l);}ppLoad();}
function ppLoad(){const [f,w]=PP_FT[ppWho().ps.ft];const go=()=>{PPS.ff++;};document.fonts.load(`${w} 40px "${f}"`,(ppWho().n||'名もなき打者')+PP_FT.map(x=>x[2]).join('')).then(go,go);}
let ppDg=null;$('ppDrag').addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;if($('pfPanel').classList.contains('sh')&&!$('pfPanel').classList.contains('ed')){pfSheet('');return;}ppDg={x:e.clientX,a:ppAn(),f:fmOn()};try{$('ppDrag').setPointerCapture(e.pointerId);}catch(_){}});
$('ppDrag').addEventListener('pointermove',e=>{if(ppDg){const a=ppDg.a+(e.clientX-ppDg.x)*.0085;if(ppDg.f)PPS.fa=a;else ppWho().ps.an=a;}});for(const k of ['pointerup','pointercancel'])$('ppDrag').addEventListener(k,()=>{if(ppDg){ppDg=null;pfSave();}});
function pfHero(){const t=pfTi(ppWho().t),B=(b,s,c='')=>`<div class="${c}"><b>${b}</b><small>${s}</small></div>`;$('ppFront').innerHTML=(GL3?'':`<h2 style="font:900 15vw/1.05 'Zen Kaku Gothic New',sans-serif;margin:0 0 20px;overflow-wrap:anywhere">${escH(ppWho().n||'名もなき打者')}</h2>`)+`<button class="ppP q${t[3]}" data-p="ti">${escH(t[1])}</button><span class="ppM">${escH(ppWho().n||'名もなき打者')}</span><div class="ppS">${PPS.vw?B(PPS.vw.avg,'最高打率')+B(PPS.vw.h,'最多安打')+B(PPS.vw.hr,'最多本塁打'):pfBest().map(x=>B(...x)).join('')}${ppWho().num!==''?`<div class="no"><b>${escH(ppWho().num)}</b></div>`:''}</div>`;document.querySelector('.ppN [data-p=ti]').classList.toggle('bd',PF.nw.length>0);}
const PF_TAB=[['st','成績'],['ti','称号'],['pi','投手'],['li','人生']],PP_KF=[['自然体'],['抜き足'],['すり足'],['神主','全国大会',()=>!!PF.got.zen],['クラウチング','1人生20安打',()=>fmB('h')>=20],['天秤','プロ一軍',()=>PF.top>=11],['一本足','1人生5本塁打',()=>fmB('hr')>=5]],PP_FF=[['両手'],['豪快'],['天突き','初本塁打',()=>TT('hr')>=1||pfF('hr')>=1],['担ぎ','1試合2本塁打',()=>pfF('hr')>=2],['膝つき','メジャー',()=>PF.top>=14]],FP=[1.95,3.6,2.9,3.1,3.0],PP_ET=[['fm','フォーム'],['po','ポーズ'],['bg','背景'],['nm','名前'],['un','服']];let ppE='po';
function pfSheet(p){const P=$('pfPanel');pfSee();if(p){pfT=p;P.classList.add('sh');P.classList.toggle('ed',p==='ed');pfDraw();}else{P.classList.remove('sh','ed');pfHero();}}
function ppEdit(){const P=PF.ps,ch=(k,A,on)=>`<div class="ppC">${A.map(([v,t,lk])=>`<button data-e="${k}" data-v="${v}" class="${v===on?'on':''}${lk?' lk':''}"${lk?' disabled':''}>${t}</button>`).join('')}</div>`,ix=A=>A.map((x,i)=>[i,Array.isArray(x)?x[0]:x]);
  if(ppE==='fm')return '<h4>構え</h4>'+fmC('kf',PP_KF,P.kf|0)+'<h4>フォロースルー</h4>'+fmC('ff',PP_FF,P.ff|0)+'<p>試合でもこのフォームで打ちます。当たる瞬間は同じなので、打ちやすさは変わりません。暗く出ているものは、横の条件を達成すると選べます。</p>';
  if(ppE==='po')return '<h4>ポーズ</h4>'+ch('po',ix(PP_PO),P.po)+'<h4>色あい</h4>'+ch('gr',ix(PP_GR),P.gr)+'<p>写真を左右になぞると、角度が変わります。</p>';
  if(ppE==='bg')return '<h4>球場</h4><div class="ppC" style="flex-wrap:wrap;overflow:visible">'+PP_TH.map(([v,t,c,ok])=>{const lk=ok&&!ok();return `<button data-e="th" data-v="${v}" class="${v===P.th?'on':''}${lk?' lk':''}"${lk?' disabled':''}>${lk?c+'で解放':t}</button>`;}).join('')+'</div>';
  if(ppE==='nm')return `<div class="ppC"><button data-g="nm">${RK.name?'名前を変える':'名前を決める'}</button></div><h4>置き方</h4>`+ch('ly',ix(PP_LY),P.ly)+`<h4>書体</h4><div class="ppC">${PP_FT.map((f,i)=>`<button data-e="ft" data-v="${i}" class="ft${i===P.ft?' on':''}" style="font-family:'${f[0]}',sans-serif;font-weight:${f[1]}">${f[2]}</button>`).join('')}</div><h4>色</h4><div class="ppC">${PP_CO.map((c,i)=>`<button data-e="co" data-v="${i}" class="sw${i===P.co?' on':''}" style="--c:${c}" aria-label="色${i+1}"></button>`).join('')}</div><h4>仕上げ</h4>`+ch('fi',ix(PP_FI),P.fi);
  return `<h4>背番号</h4><div class="pfNum"><button data-n="-1" aria-label="1つ減らす">−</button><input id="pfNo" inputmode="numeric" maxlength="2" value="${escH(PF.num)}" placeholder="―" aria-label="背番号"><button data-n="1" aria-label="1つ増やす">＋</button></div><p>試合のユニフォームにも付きます。</p><h4>ユニフォーム</h4><div class="ppC">${PF_UN.map(u=>{const ok=u[7]();return `<button data-u="${u[0]}" class="un${u[0]===PF.uni?' on':''}${ok?'':' lk'}"${ok?'':' disabled'}>${pfMine(u,0)}${ok?u[1]:u[6]}</button>`;}).join('')}</div>`;}
function pfDraw(keep){pfHero();if(!$('pfPanel').classList.contains('sh'))return;const ed=pfT==='ed',X='<button class="x" data-x>完了</button>';if(ed){$('pfTab').innerHTML=PP_ET.filter(x=>x[0]!=='fm'||FM_ON()).map(([k,n])=>`<button data-t2="${k}" class="${k===ppE?'on':''}">${n}</button>`).join('')+X;const B=$('pfBody'),y=B.scrollTop,C=[...B.querySelectorAll('.ppC')].map(e=>e.scrollLeft);B.innerHTML=ppEdit();B.scrollTop=keep?y:0;if(keep)[...B.querySelectorAll('.ppC')].forEach((e,i)=>e.scrollLeft=C[i]||0);return;}$('pfTab').innerHTML=PF_TAB.map(([k,n])=>`<button data-p="${k}" class="${k===pfT?'on':''}" aria-pressed="${k===pfT}">${n}</button>`).join('')+X.replace('完了','閉じる');const B=$('pfBody'),y=B.scrollTop;let h='';
  if(pfT==='st'){
    h=`<h4>通算成績</h4><div class="pfSt">${[['打率',pfAvg()],['安打',TT('h')],['本塁打',TT('hr')],['打席',TT('pa')],['四球',TT('bb')],['三振',TT('k')],['最長飛距離',PF.far?PF.far+'m':'―'],['人生',PF.born+'回目'],['歩いた進路',`${PF.nodes.length}/${PF_N}`]].map(([a,b])=>`<div><b>${b}</b><small>${a}</small></div>`).join('')}</div>`+
    (PF.rk.top||PF.rk.h||PF.rk.hr?`<h4>ランキング最高順位</h4><div class="pfSt">${RK_C.map(([k,n])=>`<div><b${PF.rk[k]&&PF.rk[k]<=50?' class="r4 rg"':''}>${PF.rk[k]?PF.rk[k]+'位':'―'}</b><small>${n}</small></div>`).join('')}</div>`:'')+(PF.old?'<p>通算成績は、プロフィールができてからの記録です。それより前に終わった人生は入っていません。</p>':'');}
  else if(pfT==='ti'){const V=x=>PF.got[x[0]]||!pfOld(x[0]),n=PF_L.filter(x=>PF.got[x[0]]).length,N=PF_L.filter(V).length;h=`<div class="pfNx"><span>集めた称号</span><em>${n} / ${N}</em><div class="pfBar"><i style="width:${n/N*100}%"></i></div><small>取った称号を押すと、名前の上に付きます。</small></div>`+PF_TI.map(([g,l])=>`<h4>${g}</h4>`+l.filter(V).map(x=>{const ok=PF.got[x[0]],on=PF.t===x[0],nw=PF.nw.includes(x[0]),hid=PF_HID.includes(x[0])||/y\d\d$/.test(x[0]),p=!ok&&!hid&&x[5]?x[5]():null;return `<button class="pfTi${ok?'':' lk'}${on?' on':''}${nw?' nw':''}" data-t="${x[0]}"${ok?'':' disabled'}><b>${ok?`<span class="ppP q${x[3]}">${escH(x[1])}</span>`:'？？？'}</b><small>${ok||!hid?escH(x[2]):'？？？'}</small><em>${on?'使用中':nw?'NEW':p?`${p[0]}/${p[1]}`:''}</em></button>`;}).join('')).join('');}
  else if(pfT==='pi'){const n=PFP.filter(d=>PF.hr[d.id]).length;h=`<div class="pfNx"><span>本塁打を打った投手</span><em>${n} / ${PFP.length}</em><div class="pfBar"><i style="width:${n/PFP.length*100}%"></i></div></div><div class="pfPi">${PFP.map(d=>{const c=PF.hr[d.id]||0,ok=c||met.includes(d.id)||d.id==='hebizuka'&&PF.days.length,l=d.look;return `<div class="${ok?c?'hr mx':'':'lk'}">${pfJer(l.shirt||'#e9e7df',l.ink||'#1b2a4a',l.ink2||'#ffffff',0,l.num||'','')}${ok?escH(d.n):'？？？'}<small>${ok?`<b${c?' class="r4"':''}>${c}</b>HR`:'&nbsp;'}</small></div>`;}).join('')}</div>`;}
  else{const fresh=!car.path.length&&!car.gpa;h=(car.over||fresh?'':`<div class="pfLi"><small>いまの人生 ・ ${PF.born}回目</small><b>${escH(NODES[car.node].n)}</b><small>${ageOf()} ・ ${escH(lineOf(car.tot))}</small></div>`)+PF.lives.map(l=>`<div class="pfLi"><small>${l.n}回目の人生 ・ ${escH(l.a)}で引退</small><b>${escH(l.r)}</b><small>${escH(l.e)}<br>${escH(l.l)}</small></div>`).join('')||'<p>まだ何も始まっていません。引退すると、ここに人生が1つずつ残ります。</p>';}
  if(!ON_SITE||DEV)h+=`<p><button data-demo style="color:var(--led);text-decoration:underline">${pfDemo?'自分の記録に戻す':'やり込んだ人の見本を見る'}（確認用）</button></p>`;
  B.innerHTML=h;B.scrollTop=keep?y:0;}
/* 順位は、これまででいちばん上だったものを残す */
function pfRk(c,m,y=pfYr()){if(pfDemo||!m||!(m.rank>0))return;if(!(PF.rk[c]<=m.rank))PF.rk[c]=m.rank;if(y!==26)return;const o=PF.ry[y]=PF.ry[y]||{};if(!(o[c]<=m.rank))o[c]=m.rank;}
/* 自分のポスターをサーバーに預ける(他の人がランキングから見られるように)。変わったときだけ送る */
const ppPack=()=>({t:PF.t,num:PF.num,uni:PF.uni,...PF.ps,an:PF.ps.an==null?null:Math.round(PF.ps.an*100)/100});
let ppSg=0;async function pfSend(){if(!RK.on||!RK.name||pfDemo||ppSg)return;const p=ppPack(),k=JSON.stringify(p);if(store.get('pfSent','')===k)return;ppSg=1;const x=await rkApi('poster',{pid:RK.pid,pf:p});ppSg=0;if(x.ok)store.set('pfSent',k);}
let ppVk=0;async function pfView(k){const n=++ppVk,x=await rkApi('card',{k});if(n!==ppVk||!($('rkPanel').classList.contains('on')||$('dyPanel').classList.contains('on')))return;if(!x.ok){const e=$('pfToast');clearTimeout(pfTm);e.innerHTML='<small></small>';e.firstChild.textContent=x.why;e.classList.add('on');pfTm=setTimeout(()=>e.classList.remove('on'),2600);return;}
  const q=x.pf||{},ix=(v,A)=>Number.isInteger(v)&&A[v]?v:0;PPS.vw={n:String(x.name),lh:x.bat==='左',t:q.t||'rookie',num:/^\d{1,2}$/.test(q.num)?q.num:'',uni:q.uni||'white',avg:x.ab>0?(x.h1/x.ab).toFixed(3).replace(/^0/,''):'.---',h:+x.h||0,hr:+x.hr||0,ps:{kf:ix(q.kf,PP_KF),ff:ix(q.ff,PP_FF),po:ix(q.po,PP_PO),th:PP_TH.some(t=>t[0]===q.th)?q.th:'night',ly:ix(q.ly,PP_LY),ft:ix(q.ft,PP_FT),co:ix(q.co,PP_CO),fi:ix(q.fi,PP_FI),gr:ix(q.gr,PP_GR),an:Number.isFinite(q.an)?q.an:null}};
  PPS.e=0;PPS.k=0;PPS.an=0;const P=$('pfPanel');P.classList.remove('sh','ed');P.classList.add('vw','on');pfHero();ppFonts();}
for(const b of ['rkBody','dyBody'])$(b).addEventListener('click',e=>{const l=e.target.closest('[data-k]');if(l)pfView(l.dataset.k);});
/* サーバーが残していた最高順位を受け取る */
/* 前に出す3つの数字は、他の人から見えるものと同じ。サーバーの記録を使い、つながっていなければ手元のいちばん良かった人生 */
function pfBest(){const b=PF.my||{},t=car.tot||{},l=pfDemo?{h1:35,ab:49,h:35,hr:14}:(b.h||0)>=(t.h||0)?b:{h1:t.h,ab:t.ab,h:t.h,hr:0};return [[l.ab>0?(l.h1/l.ab).toFixed(3).replace(/^0/,''):'.---','最高打率'],[l.h||0,'最多安打'],[pfDemo?14:Math.max(b.hr||0,t.hr||0),'最多本塁打']];}
const pfMy=m=>{if(m&&!pfDemo)PF.my={h1:+m.h1||0,ab:+m.ab||0,h:+m.h||0,hr:+m.hr||0};};
function pfHi(h){for(const y in h||{})for(const k of ['top','h','hr'])if(h[y]&&h[y][k])pfRk(k,{rank:h[y][k]},+y);}
async function pfGift(){if(!RK.name)return;const x=await rkApi('top',{span:'life',cat:'top',pid:RK.pid});if(!x.ok||pfDemo)return;pfHi(x.hy);pfMy(x.my);pfCheck();if($('title').classList.contains('on')&&!document.querySelector('.panel.on:not(#title)'))pfFlush();}
async function pfRank(){if(!RK.on||!RK.name)return;const q=await rkApi('me',{pid:RK.pid}),r=RK_C.map(c=>({ok:q.ok,hy:q.hy,my:q.my,me:q.life&&q.life[c[0]]}));if(pfDemo)return;pfAw(q.aw);r.forEach((x,i)=>{if(x.ok){pfHi(x.hy);pfMy(x.my);}if(x.ok&&x.me){pfRk(RK_C[i][0],x.me);if(!i){const t=Object.values(TOPS).find(t=>t[1]===x.me.top);if(t&&t[0]>PF.top){PF.top=t[0];PF.topL=t[1];}}}});pfCheck();if($('pfPanel').classList.contains('on')){pfDraw(1);pfFlush();}}
function pfOpen(){PPS.rk=0;PPS.res=RES;PPS.e=0;PPS.k=0;PPS.an=0;pfSheet('');$('pfPanel').classList.add('on');ppFonts();pfRank();}
$('goPf').addEventListener('click',pfOpen);$('pfClose').addEventListener('click',()=>{if(PPS.vw){ppVk++;$('pfPanel').classList.remove('on','vw');PPS.vw=null;return;}if(pfDemo)pfDemoOff();pfSheet('');$('pfPanel').classList.remove('on');pfBtn();pfSend();RES=PPS.res;if(PPS.rk)rkShow();else if($('title').classList.contains('on'))titleGo();});
function pfDemoOff(){PF=pfDemo;pfDemo=null;}
const pfSee=()=>{if(pfT==='ti'&&PF.nw.length){PF.nw=[];pfSave();pfBtn();}};/* 称号の一覧を出たら「NEW」を消す */
$('ppDrag').addEventListener('click',e=>{const b=e.target.closest('[data-p]');if(b)pfSheet(b.dataset.p);});$('ppShare').addEventListener('click',()=>pfShare());
$('pfTab').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if('x' in b.dataset){pfSheet('');return;}if(b.dataset.t2){ppE=b.dataset.t2;pfDraw();return;}pfSee();pfT=b.dataset.p;pfDraw();});
function pfNum(v){PF.num=v;pfSave();pfHero();pfBtn();document.querySelectorAll('.un').forEach((b,i)=>{b.replaceChild(document.createRange().createContextualFragment(pfMine(PF_UN[i],0)).firstChild,b.firstChild);});}
$('pfBody').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;if(d.g==='nm'){nmOpen();return;}
  if(d.e){const P=PF.ps;P[d.e]=d.e==='th'?d.v:+d.v;if(d.e==='kf'||d.e==='ff')ppFm=0;if(d.e==='po')P.an=null;pfSave();pfDraw(1);if(d.e==='ft')ppLoad();return;}
  if('demo' in d){if(pfDemo)pfDemoOff();else{pfDemo=PF;PF={...JSON.parse(JSON.stringify(PF)),t:'champ',num:PF.num||'25',uni:'black',tot:{pa:640,ab:590,h:214,tb:470,hr:73,bb:50,k:120},far:141,farV:'獅堂',hr:Object.fromEntries(PFP.slice(0,19).map((d,i)=>[d.id,1+i*7%6])),nodes:Object.keys(NODES).slice(0,46),lives:[{n:12,r:'メジャー 世界一',e:'世界一の輪の中心で、バットを置いた',l:'60打数31安打 12本塁打',a:'39歳'},{n:11,r:'高校野球',e:'最後の夏が終わった',l:'15打数3安打',a:'18歳'}],born:13,top:17,topL:'メジャー 世界一',days:[1,2,3,4],f:{h:5,hr:3,ob:5,k:5,bb:3,dv:12},rk:{top:7,h:31,hr:18},ry:{26:{top:7,h:31,hr:18}},nw:['champ','hr3']};PF_L.forEach(x=>{if(x[4]())PF.got[x[0]]=1;});}pfDraw();pfBtn();return;}
  if(d.t){PF.t=d.t;PF.nw=PF.nw.filter(x=>x!==d.t);pfSave();pfDraw(1);if(AC)tone(AC.currentTime,880,1320,.12,.08,'triangle',0);}
  else if(d.u){PF.uni=d.u;pfSave();pfDraw(1);pfBtn();}
  else if(d.n){const v=PF.num===''?(+d.n>0?0:99):(+PF.num+ +d.n+100)%100;$('pfNo').value=v;pfNum(String(v));}});
$('pfBody').addEventListener('input',e=>{if(e.target.id!=='pfNo')return;const v=e.target.value.normalize('NFKC').replace(/\D/g,'').slice(0,2);e.target.value=v;pfNum(v);});
/* 共有する画像 1080x1350: いまのポスターをこの大きさで描き直して、前の文字を重ねる */
async function pfCard(){const X=1080,Y=1350,cv=document.createElement('canvas');cv.width=X;cv.height=Y;const c=cv.getContext('2d'),t=pfTi(PF.t),FF='"Zen Kaku Gothic New","Hiragino Sans","Noto Sans JP",sans-serif';c.fillStyle='#07090a';c.fillRect(0,0,X,Y);
  if(GL3)try{const q=R3.info().Qp;PPS.shot=[X/q,Y/q];R3.render(performance.now());c.drawImage(glc,0,0,X,Y);}catch(e){}PPS.shot=null;
  let g=c.createLinearGradient(0,0,0,Y);g.addColorStop(0,'rgba(0,0,0,.45)');g.addColorStop(.16,'rgba(0,0,0,0)');g.addColorStop(.6,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.86)');c.fillStyle=g;c.fillRect(0,0,X,Y);
  c.textBaseline='alphabetic';c.textAlign='left';c.fillStyle='#fff';c.font=`700 30px ${FF}`;try{c.letterSpacing='10px';}catch(e){}c.fillText('人生五打席',60,86);try{c.letterSpacing='0px';}catch(e){}
  if(!GL3){c.font=`900 130px ${FF}`;c.fillText(RK.name||'名もなき打者',60,620,960);}
  c.font=`900 46px ${FF}`;const w=c.measureText(t[1]).width+78,y=1088;g=c.createLinearGradient(60,0,60+w,0);['#ff8a2a','#fff0b8','#ff6a3c','#ffe08a'].forEach((k,i)=>g.addColorStop(i/3,k));c.fillStyle=[0,'#fff','#9fd0ff','#ffc247',g][t[3]];c.beginPath();c.moveTo(60,y);c.lineTo(60+w,y);c.lineTo(60+w-32,y+78);c.lineTo(60,y+78);c.fill();c.fillStyle='#0a0c0d';c.fillText(t[1],88,y+55);c.fillStyle='#fff';c.font=`700 38px ${FF}`;c.fillText(RK.name||'名もなき打者',60+w+22,y+53,Math.max(60,940-w));
  let x=60;for(const [b,l] of pfBest()){c.fillStyle='#fff';c.font='500 84px Oswald,sans-serif';c.fillText(b,x,1262);const bw=c.measureText(b).width;c.fillStyle='#c9d0cb';c.font=`500 28px ${FF}`;c.fillText(l,x+2,1306);x+=Math.max(bw,96)+58;}
  if(PF.num!==''){c.textAlign='right';c.fillStyle='#fff';c.font='700 138px Oswald,sans-serif';c.fillText(PF.num,1020,1304);}
  return new Promise(z=>cv.toBlob(b=>z(b?{blob:b,url:URL.createObjectURL(b)}:null),'image/png'));}
async function pfShare(){const m=await pfCard();if(!m)return;const t=pfTi(PF.t);RES={kind:'end',img:m,tweet:`「${t[1]}」\n${RK.name||'名もなき打者'}\n\n${pfBest().map(x=>x[1]+' '+x[0]).join('\n')}\n\n#人生五打席\n`};$('shX').href=xLink(RES.tweet);openShare();}
/* はじめて開いたとき: いま遊んでいる人生の分だけ、手元の記録から引き継ぐ */
if(PF.v!==1){PF.v=1;if(car.role!=='P'&&(car.path.length||car.gpa)){PF.old=1;PF.tot={...blankPh(),...car.tot};PF.nodes=[...new Set([...car.path.map(e=>e.id),...(car.over?[]:[car.node])])];car.path.forEach(e=>{if((e.log||[]).length===5)pfGame(e.log);});pfTop([...PF.nodes,car.over]);if(car.over){const t=topOf([...PF.nodes,car.over]);PF.lives=[{n:1,r:t[1],e:txR(car.endT),l:lineOf(car.tot),a:ageOf()}];}}else if(RK.name)PF.old=1;const s=store.get('day',null);if(s&&s.done)PF.days=[s.d];}
pfCheck();pfBtn();if($('title').classList.contains('on'))setTimeout(pfFlush,2600);
dyUp=1;dyNote();
rkBoot();
$('rsRows').addEventListener('click',()=>{if(resT.length&&RES.kind==='game')resDone();});
$('rsGo').addEventListener('click',()=>{audio();resT.forEach(clearTimeout);resT=[];$('resPanel').classList.remove('on');if(G.carAction==='day'){showHome();dyOpen();return;}if(G.carAction==='new'){resetCar();openMap();return;}showMap(true);});
$('rsHome').addEventListener('click',()=>{$('resPanel').classList.remove('on');showHome();});
function lineOf(p){if(car.role==='P')return `${ipStr(p.outs)}回 ${p.h}安打 ${p.k}奪三振`+(p.bb?` ${p.bb}四球`:'')+` ${p.r}失点`+(p.ko?' KO':'');return `${p.ab}打数${p.h}安打`+(p.hr?` ${p.hr}本塁打`:'')+(p.bb?` ${p.bb}四球`:'');}
function careerResult(){const age0=car.age,th0=curTheme(),look0=batLook(),N=NODES[car.node],p=car.ph,g=gradeOf(p),gl=car.gl[0]||{log:[]},P=car.role==='P',nd=needOf();let [to,head,body]=N.next[g];
  car.path.push({id:car.node,n:N.n,t:g,to,line:lineOf(p),log:gl.log.slice()});
  if(to.startsWith('END_')){car.over=to;car.endT=head;car.endX=body;}
  else{const M=NODES[to];if(M.y)car.age=M.y;else car.age=Math.max(18,car.age)+STEP;
    const sk=stuck(to,car.path.map(e=>e.id));if(sk||car.age>=RETIRE_AGE){const e=sk&&FADE[to]||RETIRE[to]||RETIRE.kusa;car.over=e[0];car.endT=e[1];car.endX=e[2];}
    else{car.node=to;car.game=1;car.gpa=0;car.pg=null;car.ph=P?blankPhP():blankPh();car.gl=[];if(!P)car.pk=1;}}
  saveCar();if(!P)pfCareer();
  const gap=!P&&g>0?nd[g-1]-scoreOf(p):9;const near=g===0?'文句なしの内容。':gap<=1?'あと1本出ていれば、もう一つ上の道だった。':gap<=1.6?'長打が1本あれば、もう一つ上の道だった。':g===0?'文句なしの内容。':g===2?'最後まで、快音は響かなかった。':'';
  if(!P){showResult({seq:car.path.length,th:th0,look:look0,age:age0,n:N.n,cup:N.cup,p,g,log:gl.log.slice(),det:gl.det||[],near});return;}
  cpShow(`${N.n} ・ ${N.cup} 試合終了`,P?`${p.k}奪三振・`+(p.r?`${p.r}失点`:'無失点'):`${p.ab}打数${p.h}安打`,near,'','進路を見る',false,P?phStatsHTML(p,'この試合'):' ');
  $('cpStats').hidden=!P;$('cpLadder').innerHTML=(P?[]:gl.log).map((l,i)=>`<li class="${/安打|塁打|ホームラン|四球/.test(l)?'done':''}"><span>第${i+1}打席</span><em>${escH(l)}</em></li>`).join('')||`<li class="done"><span>${escH(lineOf(p))}</span><em></em></li>`;$('cpHome').hidden=true;
  G.carAction='map';}
$('cpGo').addEventListener('click',()=>{audio();$('cpStats').hidden=false;if(G.carAction==='new'){resetCar();openMap();return;}showMap(true);});
function setHint(){$('hint').textContent=isPitch()?(G.mode==='sko'?'ボードをドラッグで狙い、押して足を上げ、上にはじいて投げる':'ミットをドラッグで構え、押して足を上げ、上にはじいて投げる'):'ドラッグで構えて、離してスイング';}
$('cpRestart').addEventListener('click',()=>{resetCar();phaseIntro();});
$('cpHome').addEventListener('click',()=>{$('carPanel').classList.remove('on');showHome();});
$('startBtn').addEventListener('click',()=>{if(opt.mode==='game'&&!unlocked(FR.i))return;audio();G.introSeen=false;G.dp=null;G.mode=opt.mode;if(G.mode==='bc')bcNew();if(G.mode==='sko'){skoNew();G.pg=newPG();PG.tgt={x:0,y:.85};}if(G.mode==='pgame'){G.pg=newPG();PG.tgt={x:0,y:.75};}G.b=0;G.s=0;G.pitch=null;setCamBase();setHint();
  $('title').classList.remove('on');updBoard();$('hint').classList.add('on');nextPitch();});
$('modeBtn').addEventListener('click',()=>{$('menu').classList.remove('on');if(G.mode==='career'||G.mode==='pcareer'){G.b=0;G.s=0;}if(G.st==='pwind'||(isPitch()&&(G.st==='windup'||G.st==='pitch')))G.st='paim';G.st='title';$('bcMsg').classList.remove('on');hideBanner();$('gun').classList.remove('on');$('mini').classList.remove('on');showHome();});
function renderMenu(){if(G.mode==='daily'){const s=DYC.s;$('statGrid').innerHTML=phStatsHTML(dySum(s),'今日の');$('logList').innerHTML=s.log.map((l,i)=>`<li class="done"><span>第${i+1}打席</span><em>${escH(l)}</em></li>`).join('');return;}if(G.mode==='pgame'){const g=G.pg;$('statGrid').innerHTML=[[g.outT?(g.r*27/g.outT).toFixed(2):'-.--','防御率'],[g.k,'奪三振'],[g.h,'被安打'],[g.r,'失点'],[ipStr(g.outT),'投球回'],[g.bb,'四球'],[g.hr,'被本塁打'],[g.pc,'球数']].map(([v,l])=>`<div><b>${v}</b><span>${l}</span></div>`).join('');$('logList').innerHTML='';return;}
  if(G.mode==='sko'){$('statGrid').innerHTML='';$('logList').innerHTML='';return;}
  if(G.mode==='career'||G.mode==='pcareer'){$('statGrid').innerHTML=phStatsHTML(car.tot,'通算');$('logList').innerHTML=pathHTML();return;}const avg=stats.ab?(stats.h/stats.ab).toFixed(3).replace(/^0/,''):'.---';
  const it=[[avg,'打率'],[stats.h,'安打'],[stats.hr,'本塁打'],[stats.pa,'打席'],[stats.d2,'二塁打'],[stats.k,'三振'],[stats.bb,'四球'],[stats.ab,'打数']];
  $('statGrid').innerHTML=it.map(([v,l])=>`<div><b>${v}</b><span>${l}</span></div>`).join('');
  const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  $('logList').innerHTML=stats.log.length?stats.log.map(r=>`<li><span>${esc(r.l)}</span><em>${esc(r.p)}</em></li>`).join(''):'<li><span>まだ打席がありません</span></li>';}
let pausedState=null;
$('menuBtn').addEventListener('click',()=>{renderMenu();$('optVol').value=opt.vol;$('volOut').textContent=opt.vol;$('autoNote').textContent=`自動補正中:タイミング ${opt.lagAuto>=0?'+':''}${Math.round(opt.lagAuto)}ms / 高さ ${opt.yAuto>0?'-':'+'}${Math.abs(opt.yAuto*100).toFixed(1)}cm(振るたびにクセを学習)`;$('freeMenu').hidden=G.mode==='daily'||!!G.dp||G.mode==='career'||G.mode==='pcareer'||G.mode==='sko';$('bcMenu').hidden=G.mode!=='bc';$('optGuide').checked=opt.guide!==false;$('optAna').checked=opt.ana;$('optLag').value=opt.lag;$('lagOut').textContent=opt.lag+'ms';$('menu').classList.add('on');});
$('resumeBtn').addEventListener('click',()=>{$('menu').classList.remove('on');if(G.st==='ready'||G.st==='windup'||G.st==='pitch'||G.st==='pwind')nextPitch();});
$('autoReset').addEventListener('click',()=>{opt.lagAuto=0;opt.yAuto=0;store.set('opt',opt);$('autoNote').textContent='自動補正をリセットしました';});
$('resetBtn').addEventListener('click',()=>{stats=blankStats();store.set('stats',stats);G.paN=1;G.b=0;G.s=0;updBoard();renderMenu();});
$('optGuide').addEventListener('change',e=>{opt.guide=e.target.checked;store.set('opt',opt)});
$('optAna').addEventListener('change',e=>{opt.ana=e.target.checked;store.set('opt',opt)});
$('optVol').addEventListener('input',e=>{opt.vol=+e.target.value;$('volOut').textContent=opt.vol;store.set('opt',opt);if(AU.out)AU.out.gain.value=opt.vol/100;});
$('optLag').addEventListener('input',e=>{opt.lag=+e.target.value;$('lagOut').textContent=opt.lag+'ms';store.set('opt',opt)});
if(DEV){window.__G=G;window.__dbg={hrStart,home:showHome,PF:()=>PF,PPS,pfSheet,ppPoster,PF_L,endPA,pfOpen,pfCheck,pfCard,DYC:()=>DYC,makePitch,dyStart,dyOpen,dyOf,FR,freeGo,met:()=>met,meet,unlocked,abil,TOPS,NEEDS,RETIRE_AGE,LOWS,STAY,STEP,RES:()=>RES,makeCard,resDone,showEnd,DIFF,PARKLIST,POOL,engineAPI,PIX,openMap,ovr:()=>ovr,resetCar,EDGES,NODES,careerResult,gradeOf,showMap,car0:()=>car,saveCar,startStage,plStats,simBatted,opt,AU,frame,makePitch,throwPitch,evalSwing,nextPitch,THEMES,batterFn:engineAPI,cam,car:()=>car,PG,proj,ZC,opt,STANCE,setMode,au:()=>({st:AC&&AC.state,key:AU.key}),sfx:{auCrack,auMitt,auCrowd,auNet,auFar,auMachine,auBallPass,auUmp}};}
updBoard();requestAnimationFrame(frame);
}
})();
