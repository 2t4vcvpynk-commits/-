// the computers' screens, large: node lab_pc.js -> w/pc<n>.png (lab_live.py pc turns them into shop/lab_pc<n>.webp)
const { chromium } = require('playwright');const fs=require('fs');const D=__dirname;
const J='"Noto Sans CJK JP","Noto Sans JP","IPAGothic",sans-serif';const img=k=>'data:image/png;base64,'+fs.readFileSync(`${D}/w/yago/${k}.png`).toString('base64');
let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,gs=()=>rnd()+rnd()+rnd()-1.5;
const css=`<style>*{box-sizing:border-box;margin:0}body{width:1100px;height:639px;overflow:hidden;font-family:${J}}.w{width:1100px;height:639px;display:flex;flex-direction:column}.t{height:34px;display:flex;align-items:center;gap:8px;padding:0 14px;font-size:13px;flex:none}.t i{width:12px;height:12px;border-radius:50%}.t b{flex:1;text-align:center;font-weight:500;margin-right:52px}</style>`,dots='<i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i>';
// ---- 0: the model
const code=`# 終齢幼虫の密度と水温・溶存酸素
library(tidyverse)
library(lme4)

d <- read_csv("yago_2nen.csv") |>
  filter(instar == "F-0", !is.na(do_mgl)) |>
  mutate(temp_c = scale(temp),
         site   = factor(site))

# 調査地をランダム効果に
m1 <- glmer(count ~ temp_c + I(temp_c^2) + do_mgl +
              (1 | site),
            family = poisson, data = d)
summary(m1)

nd <- expand_grid(temp_c = seq(-2, 2, .05),
                  do_mgl = mean(d$do_mgl))
nd$fit <- predict(m1, nd, re.form = NA,
                  type = "response")

ggplot(d, aes(temp, count)) +
  geom_point(alpha = .6) +
  geom_line(data = nd, aes(y = fit), color = "#c0302a")

ggsave("fig2.png", width = 6, height = 4)`.split('\n').map((l,i)=>{const e=l.replace(/&/g,'&amp;').replace(/</g,'&lt;');const h=/^\s*#/.test(l)?`<s>${e}</s>`:e.replace(/("[^"]*")|\b(library|read_csv|filter|mutate|scale|factor|glmer|summary|expand_grid|seq|mean|predict|ggplot|aes|geom_point|geom_line|ggsave|I|is\.na)\b(?=\()|\b(\d*\.?\d+|NA|poisson)\b/g,(m,a,b,c)=>a?`<q>${a}</q>`:b?`<u>${b}</u>`:`<em>${c}</em>`);return`<p${i===11?' class="c"':''}><small>${i+1}</small>${h||' '}</p>`;}).join('');
const W=400,H=236,px=t=>44+(t-8)/22*(W-60),py=v=>H-30-v/14*(H-48),f=t=>11.2*Math.exp(-(((t-19.5)/5.2)**2)),pts=Array.from({length:74},()=>{const t=8.5+rnd()*21;return[t,Math.max(0,f(t)+gs()*2.1)];});
const plot=`<svg width="${W}" height="${H}" style="background:#fff"><g stroke="#e8eaec">${[0,4,8,12].map(v=>`<path d="M44 ${py(v)}H${W-16}"/>`).join('')}</g><g font-size="11" fill="#555" text-anchor="end">${[0,4,8,12].map(v=>`<text x="38" y="${py(v)+4}">${v}</text>`).join('')}</g><g font-size="11" fill="#555" text-anchor="middle">${[10,15,20,25,30].map(v=>`<text x="${px(v)}" y="${H-14}">${v}</text>`).join('')}<text x="${W/2+14}" y="${H-1}" fill="#222">水温 (℃)</text></g>${pts.map(([t,v])=>`<circle cx="${px(t)}" cy="${py(v)}" r="3.2" fill="#22303c" opacity=".55"/>`).join('')}<path d="M${Array.from({length:90},(_,i)=>8+i*22/89).map(t=>px(t).toFixed(1)+' '+py(f(t)).toFixed(1)).join('L')}" fill="none" stroke="#c0302a" stroke-width="2.4"/><path d="M44 14V${H-30}H${W-16}" fill="none" stroke="#333"/></svg>`;
const con=`> summary(m1)
Generalized linear mixed model fit by ML
 Family: poisson ( log )
     AIC      BIC   logLik deviance
   412.6    427.9   -201.3    402.6

Random effects:
 Groups Name        Variance Std.Dev.
 site   (Intercept) 0.1874   0.4329
Number of obs: 128, groups: site, 9

            Estimate Std. Error z value
(Intercept)   1.8042     0.1713  10.533
temp_c        0.2117     0.0482   4.392
I(temp_c^2)  -0.5391     0.0566  -9.525
do_mgl        0.1286     0.0374   3.439
> `;
const p0=css+`<style>.a{flex:1;display:flex;min-height:0}.l{width:660px;background:#1e2229;color:#d5dae2;font:14px/21.6px "JetBrains Mono",${J};padding:10px 0}.l p{white-space:pre;padding-right:10px}.l p.c{background:#2a303a}.l small{display:inline-block;width:44px;margin-right:16px;text-align:right;color:#5b6472;font-size:12px}s{text-decoration:none;color:#7f8b99}q{quotes:none;color:#a5cf80}u{text-decoration:none;color:#7ab8f5}em{font-style:normal;color:#e5b06b}.r{flex:1;background:#eceef0;display:flex;flex-direction:column;gap:1px}.r pre{flex:1;background:#fff;font:11.2px/15.4px "JetBrains Mono",${J};padding:8px 14px;color:#2a3038;overflow:hidden}.r div{background:#fff;padding:8px 18px 4px}</style><div class="w"><div class="t" style="background:#2a2f38;color:#c8ced8">${dots}<b>nymph_model.R</b></div><div class="a"><div class="l">${code}</div><div class="r"><div>${plot}</div><pre>${con.replace(/</g,'&lt;')}</pre></div></div></div>`;
// ---- 1: the rearing log
const SPc={1:['ギンヤンマ',38,50],2:['オニヤンマ',34,46],3:['シオカラトンボ',14,23],4:['アオモンイトトンボ',11,24]},NOTE={3:'終齢に脱皮',7:'羽化',9:'フタが開いていた。床で発見',12:'羽化',15:'エサ食べず',18:'羽化不全',20:'終齢に脱皮'},rows=Array.from({length:22},(_,i)=>{const k=i%4+1,[n,a,b]=SPc[k];return[`6/${i+3}`,k,n,i%5<2?'F-1':'F-0',(a+(b-a)*rnd()).toFixed(1),(18+rnd()*4.5).toFixed(1),(6.4+rnd()*2.2).toFixed(1),(6.9+rnd()*.7).toFixed(2),['アカムシ','アカムシ','ミジンコ','メダカ'][Math.floor(rnd()*4)],NOTE[i]||''];});
const p1=css+`<style>table{border-collapse:collapse;width:1100px;font-size:13.5px;color:#22282c;background:#fff}td,th{border:1px solid #dcdfe1;height:24.6px;padding:0 9px;white-space:nowrap}th{background:#f1f3f4;color:#5c6468;font-weight:500;font-size:12px}tr.h td{background:#e3efe7;font-weight:700}td.n{text-align:right;font-variant-numeric:tabular-nums}td.x{color:#b3261e}.f{height:29px;background:#f7f8f8;border-bottom:1px solid #dcdfe1;display:flex;align-items:center;font-size:13px;color:#444;padding-left:12px;gap:14px;flex:none}td.s{outline:2px solid #1a7a45;outline-offset:-2px}</style><div class="w"><div class="t" style="background:#1f7a48;color:#fff">${dots}<b>ヤゴ飼育記録</b></div><div class="f"><span>J11</span><span style="color:#aaa;font-style:italic">fx</span><span>フタが開いていた。床で発見</span></div><table><tr><th></th>${'ABCDEFGHIJ'.split('').map(c=>`<th>${c}</th>`).join('')}</tr><tr class="h"><th>1</th>${['日付','水槽','種','齢','体長 mm','水温 ℃','DO mg/L','pH','エサ','メモ'].map(c=>`<td>${c}</td>`).join('')}</tr>${rows.map((r,i)=>`<tr><th>${i+2}</th>${r.map((v,j)=>`<td class="${[1,4,5,6,7].includes(j)?'n':''}${j===9&&/羽化|床/.test(v)?' x':''}${i===9&&j===9?' s':''}">${v}</td>`).join('')}</tr>`).join('')}</table></div>`;
// ---- 2: a paper (invented)
const para=['トンボ目幼虫は折りたたまれた下唇を射出し、水中の小動物を捕らえる。この動作はきわめて速く、筋肉の収縮だけでは説明が難しい。','本研究ではギンヤンマ終齢幼虫12個体を用い、毎秒4000コマの撮影で射出の全過程を記録した。水温は20℃に保ち、餌にはアカムシを与えた。','射出の開始から到達までは平均18.4ミリ秒で、最大速度は体長の約9倍毎秒に達した。飢餓日数が長いほど射出距離は伸びたが、速度に差はなかった。'],par2=['腹部の内圧は射出の直前に上昇しており、直腸に蓄えた水を利用する機構と、下唇の関節にたわみを蓄える機構がともに働くと考えられる。','シオカラトンボでは到達までの時間が短く、待ち伏せ型の行動とよく対応した。体の小さなイトトンボ類では、水の粘性の影響が無視できない。','今後は野外での捕食行動を記録し、水生植物の密度との関係を調べる。'];
const cv=(a,c)=>`<path d="M${Array.from({length:60},(_,i)=>i/59).map(t=>(40+t*340).toFixed(1)+' '+(172-a*150*(1-Math.exp(-t*4))*(1-.08*t)).toFixed(1)).join('L')}" fill="none" stroke="${c}" stroke-width="2.4"/>`;
const p2=css+`<style>.d{flex:1;background:#565b5f;display:flex;gap:18px;justify-content:center;padding:16px 0 0;overflow:hidden}.g{width:508px;background:#fff;padding:26px 32px;color:#1c2024;height:760px;box-shadow:0 2px 10px rgba(0,0,0,.35)}h1{font:700 18px/26px "Noto Serif CJK JP",${J};text-align:center}h2{font:700 12.5px/20px ${J};margin:0 0 4px}.by{text-align:center;font-size:11px;color:#555;margin:6px 0 12px}.k{columns:2;column-gap:18px;font:11.6px/18.6px "Noto Serif CJK JP",${J};text-align:justify}.k p{text-indent:1em}.im{display:flex;gap:4px;margin-top:12px}.im img{width:145px;height:145px;object-fit:cover}.cap{font-size:10.5px;color:#444;margin-top:5px}</style><div class="w"><div class="t" style="background:#3a3e42;color:#e6e8ea">${dots}<b>水圏生態学ノート 第31巻</b></div><div class="d"><div class="g"><h1>ギンヤンマ幼虫の下唇による<br>捕食行動の高速度解析</h1><div class="by">沢村・三枝・水野</div><div class="k"><h2>はじめに</h2>${para.map(t=>`<p>${t}</p>`).join('')}</div><div class="im">${['gin_00','oni_04','aka_06'].map(k=>`<img src="${img(k)}">`).join('')}</div><div class="cap">図1  左からギンヤンマ、オニヤンマ、シオカラトンボの終齢幼虫</div></div><div class="g"><svg width="444" height="206"><g stroke="#e6e8ea">${[0,1,2,3].map(i=>`<path d="M40 ${172-i*48}H384"/>`).join('')}</g>${cv(.95,'#c0302a')}${cv(.70,'#1f5a96')}${cv(.44,'#1f7a48')}<path d="M40 14V172H388" fill="none" stroke="#333"/><g font-size="11" fill="#444"><text x="214" y="190" text-anchor="middle">時間 (ms)</text><text x="392" y="46" fill="#c0302a">ギン</text><text x="392" y="80" fill="#1f5a96">オニ</text><text x="392" y="116" fill="#1f7a48">シオカラ</text></g></svg><div class="cap" style="margin:0 0 14px">図2  下唇の射出距離の時間変化</div><div class="k"><h2>考察</h2>${par2.map(t=>`<p>${t}</p>`).join('')}</div></div></div></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:639},deviceScaleFactor:1.5});for(const[i,h]of[p0,p1,p2].entries()){await p.setContent('<!doctype html><meta charset=utf8>'+h);await p.waitForTimeout(300);await p.screenshot({path:`${D}/w/pc${i}.png`});}await b.close();})();
