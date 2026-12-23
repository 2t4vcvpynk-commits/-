# the convenience store (from prints_a, without the supermarket's things) and its staff room
import re as _re
from math import pi
_s=open('prints_a.py').read();exec(_s[:_s.index("pack('a')")])
SUP=_re.compile(r"^(g_|q_|pop|ais|no\d|reji|mylogo|meat|soz|fish|kome)")
for k in [k for k in P if SUP.match(k)]:del P[k]
SC[0]=.83
im,d=new(300,96,'#fffdf4');R(d,3,3,297,93,None,4,RED,4);T(d,150,34,'従業員専用','dela',34,RED);T(d,150,72,'関係者以外の立入はご遠慮ください','maru',13,INK);put('staff',im)
for i,(t,p,a,c) in enumerate((('新発売','NEW','#e83020',WH),('おすすめ','イチオシ','#ffe22a','#c01818'),('増量中','20%','#1a7a36',WH),('2個で','50円引','#f07c14',WH),('期間限定','秋冬','#6a2a7a','#ffe8a0'))):
    im,d=new(140,70,a,mix(a,(0,0,0),.12));T(d,70,22,t,'dela',22,c);T(d,70,51,p,'dela',24,c);R(d,3,3,137,67,None,3,c,1.6);put(f'nw{i}',im)
im,d=new(330,230,'#fbfbf7');T(d,165,18,'シフト表  今月','dela',17,INK);r=random.Random(4)
for y in range(9):d.line([(8*Q,(34+y*22)*Q),(322*Q,(34+y*22)*Q)],fill=hx('#888'),width=2)
for x in range(17):X=8 if x==0 else 58+(x-1)*16.5;d.line([(X*Q,34*Q),(X*Q,210*Q)],fill=hx('#999'),width=2)
for j,nm in enumerate(('','佐々木','山本','リン','中村','大野','グエン','小川')):
    T(d,33,45+j*22,nm,'maru',11,INK)
    for k in range(16):
        x=66+k*16.5
        if j==0:T(d,x,45,str(k+1),'maru',9,RED if k%7==6 else INK)
        else:
            q=r.choice('早早遅遅夜休休 ');R(d,x-7,36+j*22,x+7,54+j*22,{'早':'#fff0a8','遅':'#bfe0f8','夜':'#c8c0ec','休':'#f0f0f0'}.get(q,'#fff'));T(d,x,45+j*22,q,'maru',9,INK) if q!=' ' else 0
put('shift',im)
im,d=new(260,170,'#0c1014')
for i in range(4):
    x,y=i%2*130+2,i//2*85+2;R(d,x,y,x+126,y+81,['#59605e','#4a5254','#646a64','#50585c'][i]);d.polygon([(a*Q,b*Q) for a,b in((x,y+81),(x+30,y+30),(x+96,y+30),(x+126,y+81))],fill=hx('#8c918c'))
    for k in range(3):d.polygon([(a*Q,b*Q) for a,b in((x+12+k*40,y+72),(x+30+k*25,y+34),(x+42+k*25,y+34),(x+36+k*40,y+72))],fill=hx(['#3a4040','#454c4a','#33393a'][k]))
    T(d,x+4,y+8,f'CAM {i+1}','maru',8,WH,'lm');T(d,x+122,y+8,'18:24','maru',8,WH,'rm')
put('cams',im)
im,d=new(230,160,'#eef1f4');R(d,0,0,230,20,'#1a7a36');T(d,8,10,'発注システム','maru',11,WH,'lm')
for j in range(8):R(d,8,28+j*16,222,40+j*16,'#fff' if j%2 else '#e2ecf4');T(d,14,34+j*16,['おにぎり 鮭','おにぎり 梅','幕の内弁当','サンドイッチ','牛乳 1L','みどり茶 600','からあげ','肉まん'][j],'maru',9,INK,'lm');T(d,214,34+j*16,str([24,18,8,12,10,36,40,20][j]),'maru',9,INK,'rm')
put('order',im)
for i,(t,L,c) in enumerate((('接客 7大用語',('いらっしゃいませ','はい かしこまりました','少々お待ちください','お待たせしました','恐れ入ります','申し訳ございません','ありがとうございます'),'#1a7a36'),('身だしなみ',('名札をつける','髪をまとめる','爪は短く','手洗い 30秒'),'#1c5aa0'),('今週の目標',('声かけ 一日50回','前進立体陳列','廃棄を減らす'),'#c8501c'))):
    im,d=new(120,168,'#fffef8');R(d,0,0,120,28,c);T(d,60,14,t,'dela',14,WH);[fitT(d,60,48+j*(120/len(L)),q,'maru' if i<2 else 'pen',12 if i<2 else 16,INK,108) for j,q in enumerate(L)];put(f'nt{i}',im)
im,d=new(70,34,'#1a7a36');T(d,35,17,'MINAMO','dela',12,WH);put('ulogo',im)
im,d=new(230,110,'#b99b76','#a98a64');T(d,115,40,'minamo','dela',34,'#1a6a30');T(d,115,80,'取扱注意  天地無用','maru',15,'#5a3414');put('kdan',im)
pack('a')
