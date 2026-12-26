const A=(x,z,yw,p,h)=>`withPlayer(0,()=>{player.x=${x};player.z=${z};});withPlayer(1,()=>{player.x=${x}-1.2*Math.sin(${yw})+1.1*Math.cos(${yw})-1.6*Math.sin(${yw});player.z=${z}-2.8*Math.cos(${yw})-1.1*Math.sin(${yw});});players[1].yaw=${yw}+2.6;view.yaw=${yw};view.pitch=${p||0};${h!=null?`W.t=W.dur*(${h}-18)/3;`:''}0`;
module.exports=[
['a',`MF.cmd([0,"out"]);MF.cmd([1,"out"]);W.commute=false;`+A(-25,68,1.9,-.05,15.2),12,'{}','{}',7],
['b',A(-17,30,.15,-.02),12,'{}','{}',3],
['c',A(-34,70,-2.2,-.05,16.6),12,'{}','{}',4],
['d',A(-14,2,-.5,.02,16.9),12,'{}','{}',3],
];
