// the officers of a car shot dead: do they and the car stay? HR hour; W weapon
const e=process.env,w=e.W||'ak';
const aim=`{const u=PLC.U[0];P.hp=100;if(u&&u.C.length){const v=u.C.find(d=>!d.in&&!pdown(d.m));if(v){const p=players[0].pos,l=Math.hypot(p.x-v.x,p.z-v.z);view.yaw=Math.atan2(p.x-v.x,p.z-v.z);view.pitch=Math.atan2(1.15-1.6,l);}}}`;
const lg=`LOG=JSON.stringify({c:[renderer.info.render.calls,renderer.info.render.triangles,renderer.info.memory.geometries,renderer.info.memory.textures],n:NIGHT.md,w:PLC.w[0],hp:Math.round(P.hp),U:PLC.U.map(u=>[u.id,u.st,Math.round(u.x),Math.round(u.z),u.C.map(d=>[d.in?'in':pdown(d.m)?'DOWN':'',+d.x.toFixed(1),+d.z.toFixed(1),d.m.vit,d.sh].join(' '))])});`;
const cam=`camPose=()=>{const u=PLC.U[0];return u?[${e.CX||-9.4},${e.CY||1.6},${e.CZ||8},${e.CW||.36},${e.CP||-.08}]:null};heldMesh&&(heldMesh.visible=false);`;
module.exports=[['s',(e.INF||'')+`MF.cmd([0,"out"]);MF.cmd([1,"out"]);W.commute=false;W.t=W.dur*(${e.HR||15}-18)/3;Math.random=seedRand(3);withPlayer(0,()=>{player.x=-9;player.z=12;setHand({type:'weapon',w:'${w}'});});withPlayer(1,()=>{player.x=70;player.z=-60;});0`,30,'{}','{}',10],
['d',`withPlayer(0,()=>{crime(50);PLC.w[0].cd=.05;});0`,190,'{}','{}',0],
['a',aim+lg,20,'{}','{}',0],
...[0,1,2,3].map(i=>['k'+i,(i>0?'':'')+aim+lg,14,'{a:1}','{}',0]),
['v1',cam+lg,60,'{}','{}',1],['v2',lg,200,'{}','{}',1],['v3',lg,300,'{}','{}',0]];
