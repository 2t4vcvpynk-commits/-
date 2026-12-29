// the match by itself: does it run, do the goals fall as settled, does anything get stuck
const src=require('fs').readFileSync('ed4.js','utf8');
const f=new Function(`const W={t:0,dur:600},DAY={n:+process.argv[2]||3},me=0,cur=0,players=[{P:{}}],P=players[0].P,EDA={},STORES={eds:{X:7600}},AC=null;let LAT=[];
const gmNow=()=>W.t/W.dur*180,seedRand=s=>()=>{s=(s*16807)%2147483647;return s/2147483647;},apHere=()=>false,later=(f,ms)=>LAT.push(f),sub=(a,b)=>{},vis=f=>f(),locOf=()=>'x',tone=()=>{},burst=()=>{},yen=x=>x;
${src}
return{W,DAY,epNew,epTick,epSched,epMin,EPM,epStewards,epDue};`)();
let bad=0;for(let day=1;day<=+(process.argv[3]||6);day++){f.DAY.n=day;f.W.t=(-240-7.5)*600/180;let M=f.epNew(f.epMin());const st={own:0,loose:0,rs:0,cel:0,pass:0,out:0,still:0,max:0,late:[]};let lx=0,lz=0,still=0,prevRs=null,gi=0;const k={};
for(let i=0;i<30*115*3.334;i++){f.W.t+=1/30;const m=f.epMin();const gb=M.gi;f.epTick(M,1/30,m,[]);if(M.ph==='play'){M.cel?st.cel++:M.rs?st.rs++:M.o>=0?st.own++:st.loose++;if(M.rs&&M.rs!==prevRs)k[M.rs.k]=(k[M.rs.k]||0)+1;prevRs=M.rs;if(M.gi>gb)st.late.push(+(m-f.epSched()[gb][0]).toFixed(1));
 const d=Math.hypot(M.b.x-lx,M.b.z-lz);if(d<.01){still++;if(still>st.max){st.max=still;st.at=M.rs?M.rs.k:M.o;}}else still=0;lx=M.b.x;lz=M.b.z;}
 M.pl.forEach(p=>{if(!(Math.abs(p.x)<40&&Math.abs(p.z)<30)){bad++;}});}
const n=f.epSched().length;console.log(day,'sched',f.epSched().map(q=>q[0].toFixed(0)+':'+q[1]).join(' '),'sc',M.sc.join('-'),'late',st.late.join(' '),'min',JSON.stringify(k),'own%',(st.own/(st.own+st.loose+st.rs+st.cel)*100|0),'loose',(st.loose/(st.own+st.loose+st.rs+st.cel)*100|0),'rs',(st.rs/(st.own+st.loose+st.rs+st.cel)*100|0),'still',(st.max/30).toFixed(1)+'s '+st.at,'end',M.ph,M.gi===n?'ok':'MISSING');}
console.log('bad',bad);
