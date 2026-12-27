const C=(n,x,y,z,yw,p,pre='',w=3)=>[n,pre+`camPose=()=>{const s=camera.parent;if(s)s.traverse(o=>{if(o.userData&&o.userData.char)o.visible=false;});return[${x},${y},${z},${yw},${p}];};0`,12,'{}','{}',w];
module.exports={a:[
C('rain',-13,1.5,20,0,.06,`DAY.n=5;MF.cmd([0,"out"]);MF.cmd([1,"out"]);W.commute=false;withPlayer(0,()=>{player.x=-12;player.z=12;});withPlayer(1,()=>{player.x=-20;player.z=32;});W.t=W.dur*(20.5-18)/3;`,6),
['w',`W.t=W.dur*(19.6-18)/3;`,40,'{}','{}',3],C('noren',-10,1.45,-6,2.9,.03,'',2),['n2','0',45,'{}','{}',2],['n3','0',60,'{}','{}',2],['n4','0',75,'{}','{}',2]],
b:[C('day',-13,1.5,20,0,.08,`MF.cmd([0,"out"]);MF.cmd([1,"out"]);W.commute=false;withPlayer(0,()=>{player.x=-12;player.z=12;});withPlayer(1,()=>{player.x=-20;player.z=62;});W.t=W.dur*(16.2-18)/3;`,6),
C('kbn',-21,1.5,59,-1.15,.09,'withPlayer(0,()=>{player.x=-22;player.z=56;});W.t=W.dur*(19.6-18)/3;',5)],
c:[C('shop',0,1.35,-5.6,3.14,.02,`MF.cmd([0,"shop"]);MF.cmd([1,"shop"]);W.t=W.dur*(20-18)/3;`,7)],
d:[['s',`MF.cmd([0,"out"]);W.commute=false;W.t=W.dur*(20-18)/3;withPlayer(0,()=>enterStore('karaoke'));0`,20,'{}','{}',6],C('kara','STORES.karaoke.X-2.3',1.45,-3,2.45,.0)],
e:[C('home','STORES.stA.X-14',1.5,1.2,-1.45,.05,`MF.cmd([0,"stA"]);withPlayer(0,()=>{player.x=STORES.stA.X-14;player.z=1.2;});W.t=W.dur*(17.0-18)/3;`,8)]}[process.env.K];
