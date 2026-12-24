# the laboratory: reagent labels, posters, screens, notices (all made up)
from pl import *
import yago
SC[0]=1.36
INK='#24262a';WH='#ffffff';RED='#c0302a';BL='#1f5a96';GR='#1f7a48';NV='#1f3a5c';YE='#f2c62c';GY='#70767c'
r=random.Random(12)
J='maru';D_='maru'
# ---- reagent bottles
def ghs(d,x,y,s,k):
    d.polygon([(x*Q,(y-s)*Q),((x+s)*Q,y*Q),(x*Q,(y+s)*Q),((x-s)*Q,y*Q)],fill=hx('#fff'),outline=hx('#d8221c'));d.line([(x*Q,(y-s)*Q),((x+s)*Q,y*Q),(x*Q,(y+s)*Q),((x-s)*Q,y*Q),(x*Q,(y-s)*Q)],fill=hx('#d8221c'),width=int(1.6*Q))
    if k=='fire':d.polygon([((x+a*s)*Q,(y+b*s)*Q) for a,b in((0,-.55),(.28,-.1),(.22,.3),(-.22,.3),(-.3,-.02),(-.12,-.15))],fill=hx('#111'))
    elif k=='cor':R(d,x-s*.42,y+s*.16,x+s*.42,y+s*.26,'#111');d.line([((x-s*.3)*Q,(y-s*.3)*Q),((x-s*.05)*Q,(y+s*.1)*Q)],fill=(17,17,17),width=int(2.4*Q));d.line([((x+s*.3)*Q,(y-s*.3)*Q),((x+s*.1)*Q,(y+s*.1)*Q)],fill=(17,17,17),width=int(2.4*Q))
    elif k=='ex':R(d,x-s*.07,y-s*.45,x+s*.07,y+s*.12,'#111');E(d,x,y+s*.3,s*.08,s*.08,'#111')
    else:E(d,x,y-s*.12,s*.26,s*.24,'#111');R(d,x-s*.14,y+.06*s,x+s*.14,y+s*.24,'#111');[E(d,x+q*s*.1,y-s*.1,s*.06,s*.07,'#fff') for q in(-1,1)];d.line([((x-s*.35)*Q,(y+s*.25)*Q),((x+s*.35)*Q,(y+s*.42)*Q)],fill=(17,17,17),width=int(1.6*Q));d.line([((x+s*.35)*Q,(y+s*.25)*Q),((x-s*.35)*Q,(y+s*.42)*Q)],fill=(17,17,17),width=int(1.6*Q))
RG=[('塩酸','Hydrochloric Acid','HCl','36.46','500mL','cor','#c8322a'),('硫酸','Sulfuric Acid','H₂SO₄','98.08','500mL','cor','#c8322a'),('硝酸','Nitric Acid','HNO₃','63.01','500mL','cor','#c8322a'),('エタノール(99.5)','Ethanol','C₂H₅OH','46.07','500mL','fire','#d8781c'),('アセトン','Acetone','CH₃COCH₃','58.08','500mL','fire','#d8781c'),('メタノール','Methanol','CH₃OH','32.04','500mL','fire','#d8781c'),('クロロホルム','Chloroform','CHCl₃','119.38','500mL','tox','#6a3a8a'),('ホルマリン液','Formaldehyde sol.','HCHO','30.03','500mL','tox','#6a3a8a'),
 ('水酸化ナトリウム','Sodium Hydroxide','NaOH','40.00','500g','cor','#1f5a96'),('塩化ナトリウム','Sodium Chloride','NaCl','58.44','500g','','#1f7a48'),('塩化カルシウム','Calcium Chloride','CaCl₂','110.98','500g','ex','#1f7a48'),('硫酸銅(II)五水和物','Copper Sulfate','CuSO₄·5H₂O','249.69','500g','ex','#1f5a96'),('炭酸水素ナトリウム','Sodium Bicarbonate','NaHCO₃','84.01','500g','','#1f7a48'),('グルコース','D-Glucose','C₆H₁₂O₆','180.16','500g','','#1f7a48'),('リン酸緩衝液','PBS (−) pH 7.4','10×','','1L','','#2a8a9a'),('過酸化水素水','Hydrogen Peroxide','H₂O₂','34.01','500mL','cor','#c8322a')]
SUB=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')
def formula(d,x,y,s,sz,c):
    for ch in s:
        n=ch.translate(SUB);k=n!=ch;f=F(D_,sz*Q*(.62 if k else 1));d.text((x*Q,(y+(sz*.22 if k else 0))*Q),n,font=f,fill=hx(c),anchor='lm');x+=f.getlength(n)/Q
for i,(a,e,f,m,v,g,c) in enumerate(RG):
    im,d=new(150,104,'#fbfaf5');R(d,0,0,150,15,c);T(d,6,7.5,'港化学工業','maru',8.5,WH,'lm');T(d,144,7.5,'試薬特級','maru',8.5,WH,'rm');fitT(d,6,30,a,D_,19,INK,136 if not g else 108,'lm');fitT(d,6,46,e,'maru',9.5,GY,104,'lm');formula(d,6,64,f,15 if len(f)<9 else 11.5,c);m and T(d,6,81,'M.W. '+m,'maru',8,GY,'lm');T(d,6,94,v,D_,11,INK,'lm');g and ghs(d,128,48,16,g)
    for k in range(26):
        if r.random()<.6:R(d,88+k*2.1,80,88+k*2.1+r.choice((.8,1.3)),97,'#222')
    put('rg%d'%i,im)
for i,(t,c) in enumerate((('70% EtOH','#2a6ab0'),('純水','#2a9a6a'),('アセトン','#c8322a'))):   # wash bottles
    im,d=new(84,50,'#ffffff');R(d,2,2,82,48,None,4,c,2.4);fitT(d,42,26,t,D_,17,c,74);put('wb%d'%i,im)
for i,t in enumerate(('1N HCl  7/2','染色液 A','廃液(酸)','Buffer 6/28','DW','標準液 10ppm')):   # hand-written tape
    im,d=new(96,24,['#f6f3e6','#fbe9a0','#f9c7c0','#d6ecd2','#f6f3e6','#cfe2f4'][i]);fitT(d,48,12,t,'pen',14,INK,88);put('tp%d'%i,im)
YL=[('ギンヤンマ','終齢','みなと川 6/12'),('オニヤンマ','F-1','裏沢 5/30'),('シオカラトンボ','F-0','学内池 6/20'),('アオモンイトトンボ','終齢','学内池 6/20'),('アカムシ(餌)','','冷蔵')]
for i,(a,b,c) in enumerate(YL):
    im,d=new(170,74,'#fdfcf6');R(d,0,0,170,6,['#7a8a3a','#8a5a2a','#c09030','#4a9a6a','#a04040'][i]);fitT(d,8,25,a,'pen',22,INK,154,'lm');T(d,8,53,b,'pen',17,RED,'lm');fitT(d,162,54,c,'pen',15,INK,96,'rm');put('yl%d'%i,im)
for i in range(6):
    im,d=new(60,22,'#fff6c8' if i%2 else '#ffffff');T(d,30,11,['A-1','A-2','A-3','B-1','B-2','B-3'][i],'pen',14,INK);put('pd%d'%i,im)
# ---- line drawings of the nymphs, from above
def nymph(im,cx,cy,L,k,c='#2c2a24',fill=1,rot=0.):
    P=yago.parts(k,0,2);d=ImageDraw.Draw(im);co,si=math.cos(rot),math.sin(rot);T3=[]
    for tg,V,F_,col,l in P:
        for f in F_:T3.append((V[f][:,1].mean()+(0 if tg!='wing' else .05),V[f],np.asarray(col),tg))
    for y,v,col,tg in sorted(T3,key=lambda e:e[0]):
        n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)+1e-12
        if n[1]<0 and tg not in('leg','ant'):continue
        s=.62+.5*max(0,n@np.array([-.45,.8,.35]));p=[((cx+(x*co-z*si)*L)*Q,(cy-(x*si+z*co)*L)*Q) for x,_,z in v];c=np.clip(col*1.25*s,0,1)*255;d.polygon(p,fill=tuple(int(q) for q in c))
def axes(d,x,y,w,h,t=None,xl=None,c='#666'):
    R(d,x,y,x+w,y+h,'#ffffff');[d.line([(x*Q,(y+h*i/4)*Q),((x+w)*Q,(y+h*i/4)*Q)],fill=hx('#e4e6e8'),width=1) for i in range(5)];d.line([(x*Q,y*Q),(x*Q,(y+h)*Q),((x+w)*Q,(y+h)*Q)],fill=hx(c),width=int(1.2*Q));t and fitT(d,x+w/2,y-7,t,'maru',9,INK,w+10);xl and T(d,x+w/2,y+h+9,xl,'maru',7.5,GY)
def line(d,x,y,w,h,f,c,wd=2,dots=0):
    p=[((x+w*i/40)*Q,(y+h-h*min(.98,max(.02,f(i/40))))*Q) for i in range(41)];d.line(p,fill=hx(c),width=int(wd*Q),joint='curve');[d.ellipse((a-2.6*Q,b-2.6*Q,a+2.6*Q,b+2.6*Q),fill=hx(c)) for a,b in p[::5]] if dots else None
def bars(d,x,y,w,h,V_,C_):
    n=len(V_);[R(d,x+w*(i+.18)/n,y+h*(1-v),x+w*(i+.82)/n,y+h,C_[i%len(C_)]) for i,v in enumerate(V_)]
def para(d,x,y,w,n,c='#9aa0a6',st=5.2,hh=1.9):
    for i in range(n):R(d,x,y+i*st,x+w*(r.uniform(.93,1) if i<n-1 else .55),y+i*st+hh,c)
# ---- conference posters
def poster(n,title,sub,hd,ks,seed):
    r.seed(seed);im,d=new(300,424,'#fdfdfb');R(d,0,0,300,50,hd);fitT(d,150,19,title,D_,17,WH,284);fitT(d,150,38,sub,'maru',9.5,'#dfe8f0',280)
    y=58
    for x,t in((8,'背景と目的'),(154,'調査地と方法')):R(d,x,y,x+138,y+13,hd);T(d,x+5,y+6.5,t,'maru',9.5,WH,'lm');para(d,x+2,y+19,134,9)
    R(d,206,y+62,288,y+112,'#dce8ea');d.line([((206+i*8.2)*Q,(y+84+10*math.sin(i*.8))*Q) for i in range(11)],fill=hx('#4a90c0'),width=int(5*Q),joint='curve');[E(d,214+i*18,y+84+10*math.sin(i*1.76)+(-7 if i%2 else 7),2.6,2.6,RED) for i in range(4)];para(d,156,y+66,44,8)
    for i,k in enumerate(ks):R(d,10+i*48,y+66,54+i*48,y+112,'#eeeadc');nymph(im,32+i*48,y+88,40,k,rot=.25*(i-1));T(d,32+i*48,y+117,yago.SP[k]['n'][:5],'maru',5.6,INK)
    y=184;R(d,8,y,292,y+13,hd);T(d,13,y+6.5,'結果','maru',9.5,WH,'lm')
    axes(d,26,y+34,112,70,'個体数の季節変化','月');[line(d,26,y+34,112,70,lambda t,a=a,b=b:a*math.exp(-((t-b)/.18)**2)+.08,c,1.8,1) for a,b,c in((.8,.3,'#c8522a'),(.6,.55,'#2a7ab0'),(.45,.75,'#4a9a4a'))]
    axes(d,172,y+34,112,70,'水質と密度','DO (mg/L)');[E(d,172+112*u,y+34+70*(1-min(.95,max(.04,.12+.75*u+r.gauss(0,.09)))),1.9,1.9,'#2a6a9a') for u in [r.random() for _ in range(46)]];line(d,172,y+34,112,70,lambda t:.12+.75*t,RED,1.4)
    axes(d,26,y+132,112,58,'生息環境');bars(d,26,y+132,112,58,[.8,.55,.35,.62,.22],['#5a8ab0','#8ab060','#d0a040']);
    for a in range(6):
        for b in range(9):v=r.random();R(d,176+b*12,y+130+a*10.4,187+b*12,y+139.6+a*10.4,mix('#f4f0e0','#1f5a7a',v))
    y=388;R(d,8,y,292,y+30,'#eef2f4');T(d,14,y+8,'まとめ','maru',9,hd,'lm');para(d,14,y+15,268,3,st=4.6);put(n,im)
poster('po0','みなと川水系におけるトンボ目幼虫の分布','みなと大学 総合研究棟  水圏生態学研究室',NV,('gin','oni','aka','ito'),3)
poster('po1','ギンヤンマ幼虫の下唇による捕食行動の高速度解析','みなと大学 総合研究棟  水圏生態学研究室','#2f5a3a',('gin','gin','aka'),8)
# ---- field chart of the nymphs
im,d=new(300,424,'#f4efe0');R(d,0,0,300,40,'#3a4a2c');T(d,150,20,'ヤゴの見分けかた',D_,22,'#f6f0d8')
for i,(k,t) in enumerate((('gin','大きな眼。すらりと長い'),('oni','毛が多く泥にもぐる'),('aka','腹が丸くずんぐり'),('ito','尾に三枚のえら'))):
    x,y=i%2*146+8,i//2*186+48;R(d,x,y,x+138,y+178,'#fffdf4',4,'#c8bf9c',1.2);nymph(im,x+69,y+72,118 if k!='aka' else 92,k,rot=.12);T(d,x+69,y+146,yago.SP[k]['n'],'maru',13,INK);T(d,x+69,y+163,t,'maru',8.6,GY);d.line([((x+104)*Q,(y+128)*Q),((x+128)*Q,(y+128)*Q)],fill=hx(INK),width=int(1.6*Q));T(d,x+116,y+122,'10mm','maru',6.5,INK)
put('chart',im)
# ---- periodic table
EL='H . . . . . . . . . . . . . . . . He Li Be . . . . . . . . . . B C N O F Ne Na Mg . . . . . . . . . . Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split()
im,d=new(480,300,'#fbfbf8');T(d,240,22,'元素周期表',D_,22,INK);z=0
for i,s in enumerate(EL):
    if s=='.':continue
    z=z+1 if i<92 or i>=109 and i!=111 else z+1
    x,y=i%18*25.6+10,i//18*34+42;c=['#f6c8b8','#f8dcb0'][i%18] if i%18<2 else '#cfe0f0' if i%18<12 else '#d6ecc8' if i%18<17 else '#e2d2f0';R(d,x,y,x+24.6,y+32.6,c);T(d,x+12.3,y+18,s,D_,12,INK);
put('ptab',im)
# ---- notices
def sheet(n,w,h,bg,t,tc,tb,L,sz=11,f='maru'):
    im,d=new(w,h,bg);R(d,0,0,w,h*.17,tb);fitT(d,w/2,h*.085,t,D_,h*.1,tc,w-14);[fitT(d,12,h*(.17+.80*(i+.55)/len(L)),q,f,sz,INK,w-22,'lm') for i,q in enumerate(L)];put(n,im)
sheet('no0',150,210,'#fffdf6','実験室のルール',WH,RED,('白衣・保護めがねを着用','飲食は休憩コーナーで','薬品は使ったら戻す','廃液は分別して捨てる','最後の人はガス・水・電気','ひとりで夜間実験をしない'),10.5)
sheet('no1',150,210,'#fffdf6','廃液の分別',INK,YE,('酸  赤タンク','アルカリ  青タンク','有機(ハロゲン)  黄','有機(その他)  緑','重金属  灰','流しに捨てない'),12)
sheet('no2',150,106,'#fffdf6','ヤゴ係 当番',WH,GR,('月水金  アカムシ','火木  水かえ','脱走に注意'),13,'pen')
sheet('no3',150,106,'#fffdf6','緊急時の連絡先',WH,NV,('守衛室  内線 110','保健センター  内線 119','研究室  内線 5502'),12)
im,d=new(180,64,GR);T(d,90,24,'緊急シャワー',D_,20,WH);T(d,90,47,'EMERGENCY SHOWER','maru',11,WH);put('shw',im)
im,d=new(120,120,'#2a62a8');E(d,60,60,50,50,'#2a62a8',WH,3);E(d,42,56,15,12,None,WH,4);E(d,78,56,15,12,None,WH,4);T(d,60,95,'保護めがね着用','maru',11,WH);put('gog',im)
im,d=new(160,44,'#c8322a');T(d,80,22,'医薬用外劇物',D_,20,WH);put('geki',im)
im,d=new(220,64,'#f3f3ef');R(d,0,0,58,64,NV);T(d,29,32,'502','maru',23,WH);T(d,68,23,'水圏生態学研究室','maru',17,INK,'lm');T(d,68,46,'Aquatic Ecology Lab.','maru',10.5,GY,'lm');put('room',im)
im,d=new(220,64,'#f3f3ef');R(d,0,0,58,64,NV);T(d,29,32,'501','maru',23,WH);T(d,68,23,'分析機器室','maru',17,INK,'lm');T(d,68,46,'Instrument Room','maru',10.5,GY,'lm');put('room1',im)
im,d=new(220,64,'#f3f3ef');R(d,0,0,58,64,NV);T(d,29,32,'503','maru',23,WH);T(d,68,23,'標本・資料室','maru',17,INK,'lm');T(d,68,46,'Specimen Room','maru',10.5,GY,'lm');put('room3',im)
im,d=new(120,150,'#eceded');T(d,60,72,'5','maru',96,NV);T(d,60,132,'FLOOR','maru',13,NV);put('f5',im)
im,d=new(170,200,'#fbfbf9');T(d,85,16,'在室表','maru',14,INK)   # who is in
for i,n in enumerate(('教授 沢村','助教 三枝','M2 水野','M1 川辺','B4 池田','B4 浅井')):
    y=34+i*27;d.line([(6*Q,y*Q),(164*Q,y*Q)],fill=hx('#b8bcc0'),width=2);fitT(d,10,y+14,n,'maru',12,INK,64,'lm');[T(d,92+k*30,y+14,q,'maru',8.5,'#a4a9ae') for k,q in enumerate(('在室','講義','帰宅'))];k=[0,1,0,0,2,1][i];E(d,92+k*30,y+14,11,10,[GR,YE,'#888'][k]);T(d,92+k*30,y+14,('在室','講義','帰宅')[k],'maru',8.5,WH)
put('who',im)
im,d=new(200,140,'#fdfdfa');T(d,100,12,'5F 避難経路図','maru',11,INK)
for a in((16,30,60,66),(64,30,128,66),(132,30,184,66),(16,88,184,124)):R(d,*a,'#eef0f0',0,'#444',1.2)
d.line([(96*Q,66*Q),(96*Q,77*Q),(24*Q,77*Q)],fill=hx(GR),width=int(3*Q));d.polygon([(24*Q,71*Q),(14*Q,77*Q),(24*Q,83*Q)],fill=hx(GR));E(d,96,54,3.4,3.4,RED);T(d,96,46,'現在地','maru',7,RED);put('evac',im)
im,d=new(150,40,GR);T(d,75,20,'非常口  EXIT',D_,19,WH);put('exit',im)
# ---- whiteboard
im,d=new(560,300,'#f6f8f7');B='#2458a8'
T(d,16,22,'7月ゼミ','pen',22,INK,'lm');d.line([(14*Q,36*Q),(98*Q,38*Q)],fill=hx(RED),width=5)
for i,q in enumerate(('7/3  水野  中間発表','7/10 川辺  論文紹介','7/17 池田  卒論テーマ','7/24 大そうじ!!')):T(d,18,56+i*23,q,'pen',16,B if i<3 else RED,'lm')
T(d,18,166,'羽化ラッシュ予測','pen',18,INK,'lm');d.line([(24*Q,282*Q),(24*Q,180*Q)],fill=hx(INK),width=5);d.line([(24*Q,282*Q),(196*Q,283*Q)],fill=hx(INK),width=5);line(d,26,184,166,96,lambda t:.08+.85*math.exp(-((t-.58)/.17)**2),RED,2.6);line(d,26,184,166,96,lambda t:.10+.5*math.exp(-((t-.36)/.2)**2),B,2.6);T(d,136,186,'今ここ','pen',13,RED);d.line([(122*Q,192*Q),(112*Q,206*Q)],fill=hx(RED),width=4)
nymph(im,300,96,150,'aka',rot=.2);
for x0,y0,x1,y1,t in((338,60,386,44,'翅芽'),(316,40,386,24,'複眼'),(322,130,386,126,'腹部 10節'),(300,168,386,164,'肛錐')):d.line([(x0*Q,y0*Q),(x1*Q,y1*Q)],fill=hx(INK),width=3);T(d,390,y1,t,'pen',15,INK,'lm')
T(d,222,206,'log N = a − b·BOD','pen',20,B,'lm');T(d,222,236,'n = 128   p < 0.01','pen',18,B,'lm');E(d,302,236,98,17,None,RED,2)
T(d,470,40,'買うもの','pen',17,GR,'lm');[(R(d,470,54+i*24,482,66+i*24,None,0,GR,2),T(d,488,60+i*24,q,'pen',14.5,GR,'lm')) for i,q in enumerate(('アカムシ','70%EtOH','電池','コーヒー'))];d.line([(472*Q,60*Q),(477*Q,65*Q),(486*Q,51*Q)],fill=hx(RED),width=5)
T(d,490,206,'水槽3 フタする!!','pen',17,RED,'mm');T(d,490,232,'また脱走した','pen',14,INK);T(d,490,272,'← 消さないで','pen',14,GY);put('board',im)
# ---- screens
def win(w,h,bg,bar,t):
    im,d=new(w,h,bg);R(d,0,0,w,14,bar);[E(d,8+i*9,7,2.8,2.8,c) for i,c in enumerate(('#ff6058','#ffbd2e','#28c840'))];T(d,w/2,7,t,'maru',7.5,'#d8dce0' if sum(hx(bar))<380 else '#50565c');return im,d
im,d=win(320,186,'#1e2127','#2b2f37','nymph_model.R')
CC=('#c678dd','#61afef','#98c379','#e5c07b','#abb2bf','#56b6c2')
for i in range(21):
    x=30+[0,8,8,16,16,8,0][i%7];T(d,20,21+i*7.6,str(i+1),'maru',5,'#5a616c','rm')
    for _ in range(r.randrange(2,6)):
        w=r.uniform(8,34)
        if x+w>172:break
        R(d,x,19+i*7.6,x+w,22.2+i*7.6,r.choice(CC));x+=w+4
R(d,180,14,320,186,'#ffffff');axes(d,196,34,112,58,'幼虫密度 ~ 水温');[E(d,196+112*u,34+58*(1-min(.95,max(.05,.9*math.exp(-((u-.6)/.28)**2)+r.gauss(0,.07)))),1.6,1.6,'#2a6a9a') for u in[r.random() for _ in range(60)]];line(d,196,34,112,58,lambda t:.9*math.exp(-((t-.6)/.28)**2),RED,1.6);axes(d,196,116,112,54,'種ごとの個体数');bars(d,196,116,112,54,[.86,.42,.63,.3,.5,.18],['#7a8a3a','#8a5a2a','#c09030','#4a9a6a']);put('sc0',im)
im,d=win(320,186,'#ffffff','#1f7a48','ヤゴ飼育記録_2024.xls'.replace('_2024',''))
hdr=('日付','水槽','種','体長','水温','DO','備考')
for i in range(20):
    y=16+i*8.4;R(d,0,y,320,y+8.4,'#e6efe9' if i==0 else '#ffffff' if i%2 else '#f6f8f7');X=(4,38,64,122,156,190,222)
    for k,x in enumerate(X):T(d,x,y+4.4,hdr[k] if i==0 else (f'6/{i+3}',f'{i%4+1}',yago.SP[('gin','oni','aka','ito')[i%4]]['n'],f'{r.uniform(12,48):.1f}',f'{r.uniform(17,23):.1f}',f'{r.uniform(6,9):.1f}',('脱皮','','','羽化!','','脱走')[i%6])[k],'maru',5.8,INK if not(i%6==3 and k==6) else RED,'lm')
    d.line([(0,y*Q),(320*Q,y*Q)],fill=hx('#d0d6d2'),width=1)
put('sc1',im)
im,d=win(320,186,'#525659','#3a3d40','Aquatic Ecology Letters')
for k in(0,1):
    x=22+k*142;R(d,x,20,x+132,186,'#ffffff')
    if k==0:fitT(d,x+66,33,'Predatory strike of anisopteran nymphs','maru',7.5,INK,118);para(d,x+16,40,100,2,st=4);[para(d,x+10+q*58,54,52,17,st=4.1,hh=1.4) for q in(0,1)];R(d,x+10,128,x+122,180,'#f0ece0');[nymph(im,x+32+q*32,154,40,kk,rot=.1*q) for q,kk in enumerate(('gin','aka','ito'))]
    else:axes(d,x+20,36,98,50,'Fig. 2');[line(d,x+20,36,98,50,lambda t,a=a:min(.95,a*(1-math.exp(-t*4))),c,1.5) for a,c in((.9,RED),(.65,BL),(.4,GR))];[para(d,x+10+q*58,100,52,20,st=4.1,hh=1.4) for q in(0,1)]
put('sc2',im)
# through the microscope: the rendered still (yago_render.py) on the screen beside it
import os
im=Image.open('w/yago/gin_00.png').convert('RGB').resize((186*2*Q,186*2*Q),Image.LANCZOS);W=Image.new('RGB',(300*2*Q//2*1,186*Q));sq=im.resize((300*Q,300*Q),Image.LANCZOS).crop((0,57*Q,300*Q,243*Q));W.paste(sq,(0,0));d=ImageDraw.Draw(W);R(d,0,0,300,13,'#22262a');T(d,8,6.5,'Live   ×10','maru',7.5,'#d8dce0','lm');E(d,290,6.5,2.8,2.8,'#ff4038');R(d,236,170,284,172.5,WH);T(d,260,163,'5 mm','maru',8,WH);put('scm',W)
im,d=new(320,186,'#2f5a78','#142c40',.6);T(d,160,74,'10:24','maru',44,WH);T(d,160,108,'水曜日','maru',12,WH);put('lock',im)
# ---- faces of the machines
def disp(n,w,h,t,c,bg='#101614',sub=None):
    im,d=new(w,h,bg);T(d,w/2,h*(.5 if not sub else .4),t,'maru',h*.5,c);sub and T(d,w/2,h*.8,sub,'maru',h*.2,'#a8b0b0');put(n,im)
disp('d25',70,34,'25.0','#ff6a40',sub='℃');disp('d80',70,34,'-80','#4ad0ff',sub='℃');disp('dg',90,30,'0.0000 g','#1c2a1c','#b8c8a8');disp('dph',70,34,'7.02','#1c2a1c','#b8c8a8',sub='pH');disp('dcf',90,30,'15000','#40e070',sub='rpm');disp('dhd',80,30,'0.52','#40e070',sub='m/s')
im,d=new(200,70,'#e8eaea');[E(d,24+i*22,24,6,6,c) for i,c in enumerate(('#2a8a4a','#c83a2a','#d8d8d4','#d8d8d4'))];R(d,110,10,190,38,'#101614');T(d,150,24,'ON  0.52 m/s','maru',10,'#40e070');T(d,12,54,'局所排気装置','maru',12,INK,'lm');put('hpan',im)
# keys of a keyboard
im,d=new(240,84,'#26282c')
for b in range(6):
    x=4
    while x<230:
        w=13 if not(b==5 and 60<x<140) else 76;w=min(w,236-x);R(d,x,4+b*13,x+w-1.8,4+b*13+11,'#3a3d42',1.6);x+=w
put('keys',im)
im,d=new(240,84,'#d8dad8')
for b in range(6):
    x=4
    while x<230:
        w=13 if not(b==5 and 60<x<140) else 76;w=min(w,236-x);R(d,x,4+b*13,x+w-1.8,4+b*13+11,'#f4f4f1',1.6);x+=w
put('keyw',im)
# book spines and binders
for n,T_ in(('bk0',('生態学','陸水学','昆虫分類','統計学','水質分析法','行動学','遺伝学','発生学','河川環境','無脊椎動物','R入門','写真図鑑')),('bk1',('日本のトンボ','水生昆虫','淡水生物','トンボの一生','動物行動','生理学','環境学','進化','形態学','生物統計','化学実験','安全の手引'))):
    im,d=new(330,120,'#2a2826');x=2
    for i,t in enumerate(T_*3):
        w=r.uniform(11,24)
        if x+w>328:break
        h=r.uniform(92,117);c=r.choice(('#1f3a5c','#7a2a26','#2f5a3a','#e8e4d8','#c8a040','#4a4a50','#d8d4c8','#8a5a30','#3a6a8a','#f0ece0'));f=INK if sum(hx(c))>420 else '#f4f0e4';R(d,x,120-h,x+w-.8,120,c);R(d,x,120-h+8,x+w-.8,120-h+10,f);V(d,x+w/2-.4,120-h+14,112,t,'maru',min(12,w*.75),f);x+=w
    put(n,im)
im,d=new(330,120,'#2a2826')
for i in range(12):
    x=2+i*27.3;c=['#2a6ab0','#2a6ab0','#d84a3a','#e8b030','#3a9a5a','#f0f0ec'][i//2%6];R(d,x,2,x+26,120,c);R(d,x+4,16,x+22,70,'#fbfbf6');V(d,x+13,18,68,('飼育記録','調査票','予算','実習','論文','分析結果')[i//2%6],'maru',10,INK);E(d,x+13,98,5.5,5.5,'#e8e8e4','#888',1.4)
put('bind',im)
im,d=new(230,160,'#fdfdfa');T(d,115,18,'7月','maru',20,INK)
for k in range(35):
    x,y=12+k%7*30,34+k//7*24;n=k-0;R(d,x,y,x+29,y+23,'#ffffff',0,'#c8ccd0',.8)
    if 0<=n<31:T(d,x+4,y+7,str(n+1),'maru',8,RED if k%7==0 else BL if k%7==6 else INK,'lm')
    if n in(2,9,16):T(d,x+15,y+16,'ゼミ','pen',9,BL)
    if n==20:T(d,x+15,y+16,'採集','pen',9,GR)
put('cal',im)
im,d=new(120,70,'#e8eef2');T(d,60,24,'ラボワイプ',D_,17,BL);T(d,60,48,'200枚','maru',11,INK);R(d,0,60,120,70,BL);put('wipe',im)
im,d=new(120,70,'#3a6ab0');T(d,60,26,'ニトリル手袋',D_,15,WH);T(d,60,48,'M  100枚','maru',11,WH);put('glv',im)
im,d=new(80,100,'#6a3a22');T(d,40,36,'COFFEE','maru',14,'#f0e0c0');T(d,40,62,'深煎り','maru',13,'#f0e0c0');put('cof',im)
im,d=new(120,160,'#f7f5ee')   # field note
for i in range(13):d.line([(8*Q,(18+i*11)*Q),(112*Q,(18+i*11)*Q)],fill=hx('#c4d0dc'),width=1)
for i in range(7):T(d,10,13+i*11,['6/20 くもり 22℃','池の北側 すくい網','シオカラ 14','イトトンボ 9','ギンヤンマ 2 !','','終齢が多い'][i],'pen',8.6,INK,'lm')
nymph(im,76,124,58,'gin',rot=.9);put('note',im)
if __name__=='__main__':pack('j',2048)
