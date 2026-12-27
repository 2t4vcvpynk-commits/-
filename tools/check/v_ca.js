// officers aiming, close up. HR
const e=process.env;const c=(r,a,h)=>`camPose=()=>{const u=PLC.U.find(u=>u.C.some(d=>d.aim&&!d.in));if(!u)return null;const d=u.C.find(d=>d.aim&&!d.in),y=d.ry+${a};return[d.x+Math.sin(y)*${r},${h},d.z+Math.cos(y)*${r},y,${e.CP||-.02}];};heldMesh&&(heldMesh.visible=false);`;
module.exports=[['s',`MF.cmd([0,"out"]);MF.cmd([1,"out"]);W.commute=false;W.t=W.dur*(${e.HR||15}-18)/3;Math.random=seedRand(3);withPlayer(0,()=>{player.x=-9;player.z=12;setHand({type:'weapon',w:'ak'});});withPlayer(1,()=>{player.x=70;player.z=-60;});view.yaw=0;0`,30,'{}','{}',10],
['c',`withPlayer(0,()=>{crime(150);PLC.w[0].cd=.05;});0`,290,'{}','{}',0],
...[[1.7,.0,1.5],[1.7,.7,1.5],[1.8,1.57,1.5],[1.5,-.8,1.6],[2.2,2.6,1.7],[2.6,.3,1.3]].map(([r,a,h],i)=>['x'+i,`P.hp=100;players[0].P.hp=100;${c(r,a,h)}LOG=JSON.stringify(PLC.U.map(u=>u.C.map(d=>[d.aim,d.mv,+d.x.toFixed(1),+d.z.toFixed(1)])))`,12,'{}','{}',0])];
