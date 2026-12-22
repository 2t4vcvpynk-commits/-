# invented packages: 16x16 fronts on one sheet (no real products)
import numpy as np,random;from PIL import Image,ImageDraw,ImageFont
random.seed(5);F='../iz/fonts/';N=16;C=128;im=Image.new('RGB',(N*C,N*C));fs=[F+'DelaGothicOne-Regular.ttf',F+'ZenMaruGothic-Bold.ttf',F+'YuseiMagic-Regular.ttf',F+'ReggaeOne-Regular.ttf']
W='しお味 のり塩 うすしお コンソメ チョコ いちご 抹茶 バニラ 緑茶 麦茶 紅茶 珈琲 牛乳 みかん りんご ぶどう カレー ラーメン うどん そば 焼そば せんべい クッキー グミ のど飴 ガム 天然水 炭酸 レモン 洗剤 石鹸 歯みがき 電池 おにぎり 鮭 梅 昆布 ツナ 弁当 唐揚げ パン メロン あんぱん ドーナツ 納豆 豆腐 ヨーグルト チーズ バター 味噌 醤油 酢 砂糖 塩 小麦粉 パスタ サラダ スープ'.split()
P=[('#c8322a','#fff4e0'),('#e8b820','#3a1a08'),('#1f6fb0','#ffffff'),('#2f8a4a','#fdf6d8'),('#f2efe6','#b0241c'),('#f4f1ea','#1c4a80'),('#e07a24','#fff'),('#6a3a22','#f4dcb0'),('#d8648a','#fff'),('#1c1c20','#d8b45a'),('#8a5aa8','#fff'),('#7ab8d8','#103050'),('#b8c850','#234010'),('#efe2c4','#5a3018')]
for i in range(N*N):
    a,b=random.choice(P);c=Image.new('RGB',(C,C),a);d=ImageDraw.Draw(c);k=random.randrange(6);t=random.choice(W);f=ImageFont.truetype(random.choice(fs),random.choice([30,36,42]) if len(t)<4 else 24)
    if k==0:d.ellipse((24,56,104,124),fill=random.choice(P)[0]);d.ellipse((38,66,90,112),fill=b)
    if k==1:d.rectangle((0,70,C,C),fill=b);d.rectangle((0,66,C,69),fill=random.choice(P)[0])
    if k==2:
        for q in range(5):
            x=random.randrange(90);d.ellipse((x,58+random.randrange(40),x+34,126),fill=random.choice(['#d89a50','#b86a2a','#e8c888','#8a4a20']))
    if k==3:d.polygon([(0,C),(C,60),(C,C)],fill=random.choice(P)[0])
    if k==4:d.rectangle((14,54,114,118),fill=random.choice(P)[0]);d.rectangle((20,60,108,112),outline=b,width=2)
    w=d.textlength(t,font=f);d.text(((C-w)/2,8),t,font=f,fill=b,stroke_width=1,stroke_fill=a)
    for y in range(3):d.rectangle((30,120-y*4-(k==1)*20,30+random.randrange(20,70),121-y*4-(k==1)*20),fill=b)
    n=np.asarray(c).astype(float);sh=1-.22*(np.abs(np.linspace(-1,1,C))**4)[None,:,None];n=n*sh+8*np.exp(-((np.linspace(-1,1,C)-.4)/.12)**2)[None,:,None];im.paste(Image.fromarray(np.clip(n,0,255).astype('u1')),((i%N)*C,(i//N)*C))
im.save('room/goods.png')
sp=Image.new('RGB',(8*96,512));d=ImageDraw.Draw(sp) # book spines
for x in range(0,768,1):pass
x=0
while x<768:
    w=random.randrange(10,26);a,b=random.choice(P);d.rectangle((x,0,x+w-1,512),fill=a);d.rectangle((x,40,x+w-1,46),fill=b);d.rectangle((x+w//3,90,x+2*w//3,random.randrange(200,340)),fill=b);d.line((x,0,x,512),fill='#201a16');x+=w
sp.save('room/spines.png')
