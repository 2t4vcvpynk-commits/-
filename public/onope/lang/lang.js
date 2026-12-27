/* Languages. The game itself is written, and compared, in Japanese; other languages are put on the page as it is shown,
   so nothing the phones share depends on the language and each player can use their own.
   lang/<xx>.js holds {Japanese pattern: text}, {0} {1}… being the parts that change. Signs painted in the town stay Japanese. */
(()=>{
  const L=[['ja','日本語'],['en','English'],['zh','中文'],['ko','한국어']],KEY='ope_lang';
  let lg='';try{lg=new URLSearchParams(location.search).get('lang')||localStorage.getItem(KEY)||'';}catch(e){}
  if(!L.some(l=>l[0]===lg)){lg='ja';for(const n of navigator.languages||[navigator.language||'ja']){const f=L.find(l=>n.toLowerCase().startsWith(l[0]));if(f){lg=f[0];break;}if(n){lg='en';break;}}}
  const LN=window.LN={lang:lg,list:L,T:s=>s,go(){},flush(){},set(l){try{localStorage.setItem(KEY,l);}catch(e){}location.reload();},d(){},miss:null};
  document.documentElement.lang=lg==='zh'?'zh-Hans':lg;
  if(lg==='ja')return;
  const JA=/[\u3040-\u30ff\u3400-\u9fff]/,esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  let D=null,P=[];const C=new Map(),OUT=new Set();
  LN.d=o=>{D=new Map(Object.entries(o));LO=LN.lo?new Set(LN.lo):null;
    for(const[k,t]of D){if(!/\{\w+\}/.test(k))continue;const ids=[],lit=k.split(/\{(\w+)\}/).filter((x,i)=>i%2?(ids.push(x),false):true);
      const big=lit.reduce((a,x)=>x.length>a.length?x:a,''),n=lit.reduce((a,x)=>a+x.replace(/<[^>]*>|\s/g,'').length,0),ja=lit.some(x=>JA.test(x));
      if(big)P.push({t,ids,big,n,ja,re:new RegExp('^'+lit.map(esc).join('([\\s\\S]*?)')+'$')});}
    P.sort((a,b)=>b.n-a.n||a.ids.length-b.ids.length);};
  // Korean particles follow the sound the word before them ends on
  const NUM='영일이삼사오육칠팔구',tail=c=>{const n=c.charCodeAt(0);if(n>=0xac00&&n<=0xd7a3)return(n-0xac00)%28;if(c>='0'&&c<='9')return tail(NUM[c]);return/[lmnLMN]/.test(c)?4:0;};
  const JOSA=s=>s.replace(/(\S)((?:<\/?\w+>|["')\]\u201d])*)(을\(를\)|이\(가\)|은\(는\)|와\(과\)|\(으\)로)/g,(m,c,q,p)=>{const f=tail(c);
    return c+q+(p[0]==='을'?f?'을':'를':p[0]==='이'?f?'이':'가':p[0]==='은'?f?'은':'는':p[0]==='와'?f?'과':'와':f&&f!==8?'으로':'로');});
  let LO=null;const low=(b,x,src)=>{b=b.replace(/<[^>]*>/g,'').trimEnd();return b&&!/[.!?:|·/】\u201d"]$/.test(b)&&LO.has(src.trim())?x[0].toLowerCase()+x.slice(1):x;};
  const fill=(p,a,m)=>{let s='';const w=p.t.split(/\{(\w+)\}/);w.forEach((x,i)=>{if(i%2){const k=p.ids.indexOf(x);s+=LO&&m?low(s,a[k],m[k+1]):a[k];}else s+=x;});return lg==='ko'?JOSA(s):s;};
  const SEP={'、':lg==='zh'?'、':', ','・':lg==='zh'?'・':' · ',' ・ ':' · ','と':lg==='zh'?'和':lg==='ko'?', ':' & '};
  const X=/(\s*・\s*|[、,／/|＋+×!！?？…〜~\s()（）「」【】:：\-–→・]+|\d[\d,.]*)/;
  function look(s,dep){
    if(D.has(s))return D.get(s);
    let soft=null;
    for(const p of P){if(!s.includes(p.big))continue;const m=p.re.exec(s);if(!m)continue;const a=[];let ok=true;
      for(let i=1;i<m.length;i++){const x=m[i];if(!JA.test(x)){a.push(x);continue;}const y=dep<4?tr(x,dep+1):null;if(y==null){ok=false;a.push(x);}else a.push(y);}
      if(ok)return fill(p,a,m);
      if(!soft&&p.ja&&p.n>=2)soft=[p,a,m];}
    // a list, or words with marks around them: each on its own
    const w=s.split(X);if(w.length>1){let ok=true;const r=w.map((x,i)=>{if(!x)return'';if(i%2)return SEP[x]||SEP[x.trim()]||x;if(!JA.test(x))return x;const y=D.has(x)?D.get(x):dep<4&&x!==s?look(x,dep+1):null;if(y==null){ok=false;return x;}return y;});if(ok)return r.join('').replace(/([a-z])(\d)/g,'$1 $2');}
    if(soft&&(soft[0].n>=3||dep===0)){return dep?null:fill(...soft);}
    return null;}
  function tr(s,dep){const a=s.match(/^\s*/)[0],b=s.length>a.length?s.match(/\s*$/)[0]:'',k=s.slice(a.length,s.length-b.length);const r=look(k,dep);return r==null?null:a+r+b;}
  const T=LN.T=s=>{if(!D||typeof s!=='string'||!JA.test(s))return s;let r=C.get(s);if(r!==undefined)return r;if(OUT.has(s)&&!D.has(s))return s;
    r=tr(s,0);if(r==null){r=s;if(LN.miss)LN.miss.add(s);}if(C.size>4000)C.clear();C.set(s,r);if(r!==s&&JA.test(r)){if(OUT.size>8000)OUT.clear();OUT.add(r);}return r;};
  // the page
  const SKIP=/^(INPUT|TEXTAREA|SCRIPT|STYLE|CANVAS|TITLE|HEAD|LINK|META)$/i,INL=/^(B|BR|SMALL|U|EM|I|SPAN)$/,done=new WeakMap();
  const inl=e=>{let any=false;for(const c of e.childNodes){if(c.nodeType===3)continue;if(c.nodeType!==1||!INL.test(c.tagName)||c.attributes.length||c.childElementCount)return false;any=true;}return any;};
  function text(n){const s=n.data;if(!JA.test(s)||done.get(n)===s)return;const r=T(s);if(r!==s)n.data=r;done.set(n,r);}
  function attr(e){for(const a of['aria-label','placeholder']){const s=e.getAttribute(a);if(s&&JA.test(s)){const r=T(s);if(r!==s)e.setAttribute(a,r);}}}
  function walk(e){
    if(e.nodeType===3)return text(e);if(e.nodeType!==1)return;if(e.hasAttribute('aria-label')||e.hasAttribute('placeholder'))attr(e);
    if(SKIP.test(e.tagName)||e.hasAttribute('data-ln'))return;
    if(inl(e)){const h=e.innerHTML;if(JA.test(h)&&h.length<600&&done.get(e)!==h){const k=h.trim();const r=C.get(k)||(D.has(k)||/\S/.test(k)?mk(k):null);if(r&&r!==k){e.innerHTML=r;done.set(e,e.innerHTML);e.querySelectorAll('*').forEach(c=>c.childNodes.forEach(t=>t.nodeType===3&&done.set(t,t.data)));e.childNodes.forEach(t=>t.nodeType===3&&done.set(t,t.data));return;}}else if(done.get(e)===h)return;}
    for(let c=e.firstChild;c;){const n=c.nextSibling;walk(c);c=n;}}
  // sentences with <b> inside are one entry; anything less certain is left to the pieces
  function mk(k){if(D.has(k))return D.get(k);for(const p of P){if(!/</.test(p.big)&&!/<b>|<small>|<br>/.test(p.re.source))continue;if(!k.includes(p.big))continue;const m=p.re.exec(k);if(!m)continue;if(m.slice(1).some(x=>/<[^>]*$|^[^<]*>/.test(x)||(x.match(/<b>/g)||[]).length!==(x.match(/<\/b>/g)||[]).length))continue;const a=m.slice(1).map(x=>JA.test(x)?T(x):x);return fill(p,a,m);}return null;}
  let mo=null;const work=rs=>{const seen=new Set();for(const r of rs){const e=r.target;if(r.type==='attributes'){attr(e);continue;}if(r.type==='characterData'){const p=e.parentNode;if(p&&!off(p))text(e);continue;}
      if(!r.addedNodes.length||seen.has(e)||!e.isConnected||off(e))continue;if(inl(e)||r.addedNodes.length>8){seen.add(e);walk(e);}else r.addedNodes.forEach(n=>n.parentNode&&walk(n));}
    mo.takeRecords();};
  const off=e=>SKIP.test(e.tagName)||!!(e.closest&&e.closest('[data-ln]'));
  LN.flush=()=>{if(mo){const r=mo.takeRecords();if(r.length)work(r);}};
  LN.go=()=>{if(!D)return;walk(document.body);if(!mo){mo=new MutationObserver(work);mo.observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['aria-label','placeholder']});}else mo.takeRecords();};
  document.documentElement.classList.add('ln','ln-'+lg);
  document.write('<script src="lang/'+lg+'.js?v=1"><\/script>');
})();
