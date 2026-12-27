// injected into the game's own scope (eval). Drives the lockstep without a network
(()=>{const X={};window.MF=X;
X.start=(role,seed,day)=>{MP.role=role?'guest':'host';window.__mf=1;X.role=role;const g=window.__G;renderer.render=()=>{};window.requestAnimationFrame=()=>0;
  MP.g=MP.curG=1;startMulti(seed);MP.replay=true;detMath(true);try{if(day>1){DAY.n=day-1;DAY.shift=[127,127];DAY.base=Math.max(3,day-1-((day-1-3)%8+8)%8);nextDay();}}finally{detMath(false);}X.fast=seed%2;X.days=seed>=100;X.arms=seed>=300;X.t=0;X.rr=seedRand(role*7919+seed+3);X.bot=[0,1].map(i=>({n:0,rnd:seedRand(seed*31+i*977+5)}));X.err=[];return W.running;};
const SK=new Set(['userData','smo','parent','children','ctx','fc','tex','mesh','meshes','rig','g','m','body','head','hands','phone','face3d','blob','av','hb','q','path','kitT','el','type','L_','cm','bm','mat','geo','snd','car','bike','carM']);
const PC=X.PC=new Set(['W.taskT']);X.skip=k=>/\.warn\.|oilU|\.(blinkT|blinking|walkT|expr|walkFlag|forceLP|hy|hp|hr|hv)$/.test(k)&&!/^pl/.test(k)||/hl\.warn/.test(k)||/^later|rainTold|putYaw/.test(k);
X.dump=()=>{const out={};const seen=new Set();const walk=(o,p,d)=>{if(o===null||o===undefined){out[p]=o===null?'null':undefined;return;}const t=typeof o;if(t==='number'||t==='string'||t==='boolean'){out[p]=o;return;}if(t!=='object')return;if(o.isObject3D||o.isMaterial||o.isTexture||o.isBufferGeometry||o.nodeType||o.isVector3||o.isColor||(typeof Element!=='undefined'&&o instanceof Element)||o instanceof Set||o instanceof Map||ArrayBuffer.isView(o))return;if(d>5||seen.has(o))return;seen.add(o);
    for(const k in o){if(SK.has(k)&&d>0&&!(p.startsWith('pl')&&(k==='car'||k==='bike')))continue;walk(o[k],p+'.'+k,d+1);}};
  savePl(cur);
  const wc={};for(const k in W)if(!LKEYS.includes(k))wc[k]=W[k];walk(wc,'W',0);
  players.forEach((q,i)=>{const o={pos:[q.pos.x,q.pos.z],P:q.P,hand:q.hand,yaw:q.yaw,shoutCD:q.shoutCD,act:q.act,actT:q.actT,pid:q.pid,moved:q.moved,L:q.L,run:q.run,sk:q.sk};walk(o,'pl'+i,0);const f=(s,K)=>{const r={};K.forEach(k=>{const v=s&&s[k];if(v===null||['number','string','boolean'].includes(typeof v))r[k]=v;});return r;};walk(f(q.car,CKEYS),'car'+i,0);walk(f(q.bike,BKEYS),'bike'+i,0);walk(f(q.hm,HKEYS),'hm'+i,0);});
  walk(DAY,'DAY',0);const ps=(L,n)=>L.forEach((c,i)=>{walk(c,n+i,1);if(c&&c.g&&c.g.position){out[n+i+'.gx']=c.g.position.x;out[n+i+'.gy']=c.g.position.y;out[n+i+'.gz']=c.g.position.z;out[n+i+'.ry']=c.g.rotation.y;}out[n+'.n']=L.length;});
  ps(customers,'cust');ps(regulars,'reg');ps(CREW_NOW,'crew');ps(cops,'cop');ps(messes,'mess');ps(PARTIES,'party');ps(seats,'seat');ps(SLOTS,'slot');ps(PASS,'pass');ps(returns,'ret');ps(rack,'rack');ps(fryers,'fry');ps(GR,'gr');walk(SG,'SG',0);walk(MAKA,'MAKA',0);walk(EG,'EG',0);if(typeof TRF!=='undefined'){walk(TRF.v,'TR',0);walk(TRF.J,'TRJ',0);}if(typeof WKD!=='undefined'){walk(WKD.w,'WK',0);Object.keys(STORES).forEach(k=>{const S=STORES[k];if(!S.built)return;(S.shoppers||[]).forEach((p,i)=>{walk(p.q,'sh.'+k+i,0);out['sh.'+k+i+'w']=p.wait;});if(S.walkers&&S.t!=null){out['st.'+k]=S.t;[...S.walkers.map(w=>w.m),...S.crowd].forEach((c,i)=>{out['st.'+k+i]=c.on;if(c.on&&c.q)walk(c.q,'st.'+k+i+'q',0);});}});C4S.forEach((c,i)=>{out['c4'+i]=c.x+','+c.z;});(OUT.walkers||[]).concat(OUT.peds||[]).forEach((w,i)=>{if(w.dead||w.inj)out['down'+i]=w.vit;});}walk(SB,'SB',0);out.later=LATER.length;out['later.t']=LATER.map(l=>l.t.toFixed(3)+(l.p==null?'':'p'+l.p)).join();out.RS=RS;
  return out;};
X.hash=()=>{const o=X.dump();let H=0;for(const k in o){if(X.PC.has(k)||X.skip(k)||o[k]===undefined)continue;const s=k+'='+o[k];let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);H=(H+h)|0;}return H>>>0;};
X.cmd=c=>{const [i,w]=c;withPlayer(i,()=>{if(w==='pal'){const q=players[1-i];if(locOf(i)!==locOf(1-i)||W.home)return;if(!(CAR.inCar||BIKE.riding)){player.x=q.pos.x+1.1;player.z=q.pos.z;}if(!W.outside&&!W.store&&!CARRY.c&&(X.t%3))setHand(X.t%3===1?(()=>{const g=newGlass();g.comp.beer=4;return g;})():null);return;}if(w!=='t'&&(P.jail||W.transit)||(W.slept&&w!=='t'))return;try{if(CARRY.c)return;if(W.store)exitStore();if(W.outside&&CAR.inCar||W.outside&&BIKE.riding||W.ride!=null||W.bride!=null)return;if(P.bd)P.bd=null;
    if(w==='shop'){W.home=false;W.outside=false;W.store=null;W.dressed=true;player.x=8;player.z=-9-i*.5;if(!W.offDay&&!W.clockedIn&&!W.clockedOut){W.clockedIn=true;W.clockInT=W.t;}if(!W.offDay&&W.commute&&!W.open&&W.t>-60)openShop();}
    else if(w==='out'){W.home=false;W.store=null;goOutside();player.x=-8.5;player.z=-4.9;}
    else if(w==='home'){W.outside=false;W.store=null;enterHome&&0;}
    else if(w==='t'){W.t+=W.t<-300?300:X.fast?170:60;}
    else{W.home=false;if(!W.outside){goOutside();player.x=-8.5;player.z=-4.9;}enterStore(w);}}catch(e){if(X.err.length<8)X.err.push('cmd '+w+' '+e.message);}});};
const H=()=>W.store?(STORES[W.store]||{}).hits||[]:W.home?HOME.hits:W.outside?OUT.hits||[]:hits;
X.gen=i=>{const b=X.bot[i],r=b.rnd;return withPlayer(i,()=>{
  if(!b.i||b.n<=0){const o=b.i=IDLE();o.yaw=b.yaw=b.yaw==null?r()*6.28:b.yaw+(r()-.5)*2;o.pitch=-.3+r()*.4;b.n=3+(r()*20|0);const z=r(),out=W.outside;
    if(X.pal&&typeof palKind!=='undefined'&&r()<.75){const j=1-i,k=palKind(j),q=players[j];if(k){o.aid=PAL0+j;o.a=1;b.what='pal:'+k;X.seen=X.seen||{};X.seen[b.what]=(X.seen[b.what]||0)+1;b.n=3;b.gap=1;return enc({...o}).map(v=>+v||0);}
      if(locOf(i)===locOf(j)&&r()<.7){b.yaw=o.yaw=(Math.atan2(-(q.pos.x-player.x),-(q.pos.z-player.z))||0);o.mz=-1;b.n=8+(r()*20|0);return enc({...o}).map(v=>+v||0);}}
    if(W.dayChoice==null&&W.slept&&r()<.7){o.ac=20;b.n=2;b.one=1;}
    else if(z<(out?.45:.22)){const a=r()*6.28;o.mx=Math.cos(a)*(.5+r()*.5);o.mz=r()<.6?-1:Math.sin(a);b.n=10+(r()*70|0);}
    else if(z<.80){const L=H().filter(h=>h.userData&&h.userData.st&&h.userData.hid);let c=null;for(let k=0;k<12&&!c&&L.length;k++){const h=L[r()*L.length|0];let p='';try{p=vis(()=>h.userData.st.prompt?h.userData.st.prompt():'');}catch(e){}if(p&&/<b>/.test(p)&&!(X.ban&&X.ban.test(p)))c=h;}
        if(c){o.aid=c.userData.hid;o.a=1;b.what=(locOf(i)+':'+(vis(()=>c.userData.st.prompt())||'').replace(/<[^>]+>/g,'')).slice(0,60);X.seen=X.seen||{};X.seen[b.what]=(X.seen[b.what]||0)+1;b.n=r()<.6?2:5+(r()*60|0);b.gap=1;}}
    else{o.sh=r()<.2?1:0;o.atk=X.arms&&r()<.3?1+(r()*3|0):0;o.ac=r()<.12?1+(r()*24|0):0;b.n=1+(r()*12|0);if(o.ac)b.one=1;b.what='';}}
  const o={...b.i,yaw:b.yaw};b.n--;if(b.one&&b.sent){o.ac=0;o.sh=0;}b.sent=b.one?1:0;if(b.n<=0){b.one=0;b.sent=0;if(b.gap){b.gap=0;b.i=IDLE();b.i.yaw=b.yaw;b.n=2;}}
  return enc(o).map(v=>+v||0);});};
const dec_=a=>({mx:a[0]/64,mz:a[1]/64,yaw:a[2]/1e4,pitch:a[3]/1e4,a:a[4]&1,dk:a[4]&2?1:0,dr:a[4]&4?1:0,aid:a[5],atk:a[6],sh:a[7],ac:a[8]});
// one step with the two inputs as they travel over the wire; draw: also run what each phone does between two steps
X.step=(I,draw)=>{MP.tick=X.t;players.forEach(q=>{q.px=q.pos.x;q.pz=q.pos.z;});detMath(true);try{if(typeof SMO!=='undefined')SMO.on=1;simStep(TICK,I.map(dec_));}catch(e){if(X.err.length<8)X.err.push('step '+X.t+' '+(e.stack||e.message).slice(0,300));}finally{if(typeof SMO!=='undefined')SMO.on=0;}if(W.running)quantize();detMath(false);if(typeof smoCap!=='undefined')smoCap();X.t++;
  MP.acc=TICK*(X.role?.35:.7);if(draw&&W.running){try{viewUpdate(TICK);if(typeof smoPose!=='undefined'){smoPose(1);smoPose(0);}}catch(e){if(X.err.length<8)X.err.push('view '+X.t+' '+(e.stack||e.message).slice(0,300));}}return W.running;};
X.rnd=()=>X.rr();
})();
