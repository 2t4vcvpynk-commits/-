// text.txt -> public/onope/lang/{en,zh,ko}.js. node tools/lang/build.cjs
const fs=require('fs'),zlib=require('zlib'),G=['en','zh','ko'],D={en:{},zh:{},ko:{}},LO=[];const un=s=>s.replace(/\\(.)/g,(m,c)=>c==='n'?'\n':c);
for(const l of fs.readFileSync(__dirname+'/text.txt','utf8').split('\n')){if(!l||l[0]==='#')continue;const p=(l[0]==='~'?l.slice(1):l).split('¦').map(un);if(p.length!==4||p.some(x=>!x)){console.log('BAD',l);process.exitCode=1;continue;}
  const h=s=>(s.match(/\{\w+\}/g)||[]).sort().join();if(p.slice(1).some(t=>[...new Set(h(t).split(','))].some(x=>x&&!h(p[0]).includes(x)))){console.log('PARTS',l);process.exitCode=1;}
  if(l[0]==='~')LO.push(p[0]);G.forEach((g,i)=>{D[g][p[0]]=p[i+1];});}
for(const g of G){const s=(g==='en'?'LN.lo='+JSON.stringify(LO)+';\n':'')+'LN.d('+JSON.stringify(D[g])+');\n';fs.writeFileSync(__dirname+'/../../public/onope/lang/'+g+'.js',s);console.log(g,Object.keys(D[g]).length,'texts',zlib.gzipSync(s).length,'bytes sent');}
