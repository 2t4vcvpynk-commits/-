# Hanul, a made-up Korean city: shop fronts of the starlight street, stalls, the village on the hill, its airport. Every name is invented
_s=open('prints_p.py').read();exec(_s[:_s.index("    wing(1);wing(-1)")]+_s[_s.index("    wing(1);wing(-1)"):].split('\n')[0]+'\n')
for k,v in dict(kb='KBlack',kd='KDo',kg='KGugi',kj='KJua',kp='KPen',ks='KSong',kn='KNotoB',kr='KNoto').items():FN[k]=v
SC[0]=.9;LINE_='#1f8a78'
def star(d,x,y,r,c,n=5,k=.42,a0=-math.pi/2):poly(d,[(x+math.cos(a0+i*math.pi/n)*r*(1 if i%2==0 else k),y+math.sin(a0+i*math.pi/n)*r*(1 if i%2==0 else k)) for i in range(n*2)],c)
def moon(d,x,y,r,c,b,o=.45):E(d,x,y,r,r,c);E(d,x+r*o,y-r*.18,r*.86,r*.86,b)
def flower(d,x,y,r,c,c2,n=6):[E(d,x+math.cos(i*6.283/n)*r*.55,y+math.sin(i*6.283/n)*r*.55,r*.42,r*.42,c) for i in range(n)];E(d,x,y,r*.30,r*.30,c2)
def rabbit(d,x,y,s,c,ey):E(d,x,y,s*.62,s*.54,c);[E(d,x+k*s*.26,y-s*.72,s*.15,s*.44,c) for k in(-1,1)];[E(d,x+k*s*.22,y-s*.04,s*.07,s*.09,ey) for k in(-1,1)];E(d,x,y+s*.13,s*.07,s*.05,'#e87a8a')
def glow(im,rad=7,k=.75):   # light bleeding out of the letters of a neon sign
    b=im.filter(ImageFilter.GaussianBlur(rad*Q));a=np.asarray(im).astype(float);return Image.fromarray(np.uint8(np.clip(a+np.asarray(b).astype(float)*k,0,255)))
# ================================================================ the fronts (5.6 : 1)
_T0=T
def T(d,x,y,s,f,sz,c,a='mm',o=0,oc=(255,255,255)):   # the Latin faces have no won sign and no Hangul
    if f in('en','enc') and any(ord(ch)>0x2fff or ch=='₩' for ch in s):f='kn' if not re.search('[\u3040-\u9fff]',s) else 'zb';sz*=.86
    _T0(d,x,y,s,f,sz,c,a,o,oc)
import re
def front(n,bg,bg2,kr,f,sz,fg,en,ec,ic=None,w=500,h=90,line=None):
    im,d=new(w,h,bg,bg2);L=F(f,sz*Q).getlength(kr)/Q;ef='zb' if re.search('[\u3040-\u9fff]',en) else 'kn' if re.search('[\uac00-\ud7a3]',en) else 'en';E_=F(ef,17*Q).getlength(en)/Q;iw=62 if ic else 0;x=w/2-(iw+L+22+E_)/2
    if ic:ic(im,d,x+24,h/2)
    T(d,x+iw,h/2+1,kr,f,sz,fg,'lm');T(d,x+iw+L+22,h/2+4,en,ef,17,ec,'lm')
    if line:R(d,0,h-6,w,h,line)
    put(n,im)
front('f0','#ff7f86','#f4646f','별꽃당','kj',58,WH,'BYEOLKKOT DANG','#ffe6e4',lambda im,d,x,y:flower(d,x,y,25,WH,'#ffd24a'))
front('f1','#c8481e','#a8320f','별빛찜질방','kb',58,'#fff4e0','24시 SAUNA','#ffd98a',lambda im,d,x,y:[E(d,x,y+10,23,13,'#fff4e0')]+[d.line([((x-11+i*11+math.sin(t*1.6)*3)*Q,(y-2-t*4.4)*Q) for t in range(6)],fill=hx('#fff4e0'),width=4*Q,joint='curve') for i in range(3)])
front('f2','#fdfaf2',None,'노을네컷','kd',58,'#1d1b1a','NOEUL 4CUTS','#e8663a',lambda im,d,x,y:[R(d,x-21,y-29,x+17,y+29,'#1d1b1a',3)]+[R(d,x-17,y-26+i*13.6,x+13,y-15+i*13.6,c,1) for i,c in enumerate(('#ffb066','#ff8a5c','#e8607a','#8a5aa8'))])
front('f3','#141416',None,'모루','kb',66,'#ff7a1a','MORU SNEAKERS','#e8e6e2',lambda im,d,x,y:poly(d,[(x-26,y+18),(x+22,y+18),(x+26,y+6),(x+6,y-2),(x-6,y-18),(x-22,y-10)],'#ff7a1a'))
front('f4','#ffffff',None,'단비약국','kn',52,'#0a8a46','PHARMACY  薬局','#0a8a46',lambda im,d,x,y:[R(d,x-8,y-26,x+8,y+26,'#0a9a4c'),R(d,x-26,y-8,x+26,y+8,'#0a9a4c')],line='#0a9a4c')
front('f5','#ffd63a','#ffc61a','구름양말','kj',58,'#2a2420','CLOUD SOCKS','#6a5010',lambda im,d,x,y:[E(d,x+a,y+b,r,r*.9,WH) for a,b,r in((-14,4,13),(0,-5,17),(14,4,13),(0,8,14))])
front('f6','#b8201c','#96140f','또와식당','kb',56,'#fff2d8','삼겹살 · 김치찌개','#ffd98a',lambda im,d,x,y:[E(d,x,y,26,26,'#ffd98a'),E(d,x,y,20,20,'#5a1510'),[R(d,x-14,y-9+i*8,x+14,y-5+i*8,'#f09a88',2) for i in range(3)]])
front('f7','#1c2c5c','#14204a','하늘면세','kn',52,WH,'TAX FREE  免税','#ffd84a',lambda im,d,x,y:gull(d,x,y-2,24,'#ffd84a'))
front('f8','#f0ddc4','#e6cda8','물결서점','ks',56,'#3a2c20','MULGYEOL BOOKS','#8a6a4a',lambda im,d,x,y:[d.arc(((x-24+i*3)*Q,(y-14+i*11)*Q,(x+20+i*3)*Q,(y+10+i*11)*Q),200,340,fill=hx('#3a6a8a'),width=4*Q) for i in range(3)])
front('f9','#e84a9a','#7a3ae0','두근두근 뽑기','kd',52,WH,'CLAW LAND','#ffe04a',lambda im,d,x,y:star(d,x,y,27,'#ffe04a'))
front('f10','#0e3a36','#0a2c2a','은하신발','kd',56,'#d8f0e4','GALAXY SNEAKERS','#8ac8b4',lambda im,d,x,y:star(d,x,y,26,'#d8f0e4',4,.32))
front('f11','#ffd9a0','#ffb27a','노을 게스트하우스','kj',46,'#5a2a4a','HOSTEL','#a8486a',lambda im,d,x,y:[E(d,x,y,24,24,'#ff7a5a'),R(d,x-26,y+7,x+26,y+26,'#ffbf86'),R(d,x-18,y+10,x+18,y+13,'#ff7a5a'),R(d,x-11,y+17,x+11,y+20,'#ff7a5a')])
front('f12','#2a2622',None,'한모금','ks',60,'#f2e4cc','COFFEE ROASTERS','#c8a878',lambda im,d,x,y:[R(d,x-18,y-12,x+12,y+18,'#f2e4cc',6),d.arc(((x+4)*Q,(y-6)*Q,(x+24)*Q,(y+12)*Q),270,90,fill=hx('#f2e4cc'),width=4*Q)])
front('f13','#f8dfe6','#f4cad8','솜사탕옷장','kj',54,'#b03a6a','COTTON CANDY CLOSET','#b86a8a',lambda im,d,x,y:[E(d,x+a,y+b,r,r,c) for a,b,r,c in((-9,2,14,'#ff9ac0'),(9,2,14,'#9ac8ff'),(0,-9,15,'#ffc0dc'))])
# ================================================================ signs that stand out from the walls, one letter above another
def vert(n,bg,kr,f,fg,top=None,foot=None,fc=None,neon=0,w=70,h=260):
    im,d=new(w,h,bg);y0=8;y1=h-8
    if top:top(im,d,w/2,36);y0=66
    if foot:R(d,0,h-34,w,h,fc or fg);T(d,w/2,h-17,foot,'kn',18,bg if fc is None else WH);y1=h-40
    st=min(w*.86,(y1-y0)/len(kr))
    for i,ch in enumerate(kr):T(d,w/2,y0+(y1-y0)/len(kr)*(i+.5),ch,f,st*.98,fg)
    if neon:im=glow(im,6,.7)
    put(n,im)
vert('v0','#1a0f2a','별밤노래방','kd','#ff7ae0',lambda im,d,x,y:moon(d,x-2,y,21,'#ffe04a','#1a0f2a'),'3F','#ff7ae0',1)
vert('v1','#fff6e4','달토끼치킨','kj','#c8321e',lambda im,d,x,y:rabbit(d,x,y+8,24,'#f2b0a8','#3a1a14'),'2F','#c8321e')
vert('v2','#22402f','온돌찻집','ks','#f0e4c4',lambda im,d,x,y:[R(d,x-16,y-8,x+16,y+16,'#f0e4c4',7),[d.line([((x-8+i*8)*Q,(y-14)*Q),((x-5+i*8)*Q,(y-24)*Q)],fill=hx('#f0e4c4'),width=3*Q) for i in range(3)]],'2F','#b07a3a')
vert('v3','#0a9a4c','약국','kn',WH,lambda im,d,x,y:[R(d,x-7,y-24,x+7,y+24,WH),R(d,x-24,y-7,x+24,y+7,WH)],h=190)
vert('v4','#141416','당구장','kb','#4ad0ff',lambda im,d,x,y:[E(d,x,y,22,22,'#4ad0ff'),E(d,x,y,10,10,'#141416')],'4F','#4ad0ff',1)
vert('v5','#ffcf1a','네일','kd','#2a1a1a',None,'5F','#e8407a',h=170)
vert('v6','#f2f4f6','미소치과','kn','#1a6ac0',lambda im,d,x,y:[E(d,x-8,y-4,13,15,'#6ab4f0'),E(d,x+8,y-4,13,15,'#6ab4f0'),R(d,x-17,y,x-7,y+22,'#6ab4f0',5),R(d,x+7,y,x+17,y+22,'#6ab4f0',5)],'4F','#1a6ac0')
vert('v7','#d8202a','곱창','kb','#ffe04a',None,'골목안','#141416',h=190)
vert('v8','#2a1a5a','사주타로','kd','#ffd84a',lambda im,d,x,y:star(d,x,y,24,'#ffd84a',8,.5),'2F','#a06af0',1)
vert('v9','#0f0f12','포차','kb','#ff4a3a',lambda im,d,x,y:[R(d,x-13,y-14,x+13,y+20,'#3ac46a',4),R(d,x-6,y-26,x+6,y-12,'#3ac46a',2)],None,None,1,h=220)
vert('v10','#ffffff','별꽃당','kj','#f4646f',lambda im,d,x,y:flower(d,x,y,24,'#f4646f','#ffd24a'))
vert('v11','#c8481e','찜질방','kb','#fff4e0',lambda im,d,x,y:[E(d,x,y+10,20,11,'#ffd98a')]+[d.line([((x-10+i*10+math.sin(t*1.6)*3)*Q,(y-2-t*4)*Q) for t in range(6)],fill=hx('#ffd98a'),width=4*Q) for i in range(3)],'5F 24시','#5a1a0a')
# round and square blade signs
im,d=new(130,130,'#1a1410');E(d,65,65,60,60,'#f2e4cc');T(d,65,56,'한모금','ks',36,'#2a2622');T(d,65,90,'COFFEE','en',17,'#8a6a40');put('b0',im)
im,d=new(130,130,'#ff5a8a');T(d,65,46,'옷','kb',62,WH);T(d,65,102,'SALE 50%','enc',26,'#ffe04a');put('b1',im)
im,d=new(130,130,'#101014');star(d,65,50,34,'#ff7a1a');T(d,65,104,'모루','kb',34,WH);put('b2',im)
im,d=new(130,130,'#fff4dc');T(d,65,40,'국밥','kb',50,'#b8201c');T(d,65,88,'24시','kb',36,'#2a1a10');put('b3',im)
# roof hoardings and big pictures
im,d=new(420,210,'#ffb488','#7a4a9a');E(d,290,120,46,46,'#ffe2a8');[d.polygon([(a*Q,b*Q) for a,b in[(0,210)]+[(i*21,168-26*math.sin(i*.5+k)-k*8) for i in range(21)]+[(420,210)]],fill=hx(c)) for k,c in((2,'#6a4a8a'),(1,'#4a3468'),(0,'#2c2148'))];T(d,24,58,'노을이','ks',50,WH,'lm');T(d,24,108,'예쁜 도시','ks',50,WH,'lm');T(d,24,186,'HANUL  하늘시 관광공사','kr',15,'#ffe2c8','lm');put('hb0',im)
im,d=new(420,210,'#f7d2da','#ffeef0');[ (R(d,250+i*44,84-i%2*22,282+i*44,186,c,8),R(d,258+i*44,64-i%2*22,274+i*44,86-i%2*22,'#d8a868',3),T(d,266+i*44,140-i%2*12,'꽃','kj',18,WH)) for i,c in enumerate(('#ff8a94','#f0b0a0','#e86a80','#ffc4b0'))];T(d,24,70,'피부에 피는','kj',38,'#c84a5c','lm');T(d,24,118,'별 하나','kj',56,'#c84a5c','lm');T(d,24,184,'BYEOLKKOT DANG  동백 세럼','kr',15,'#a05a64','lm');put('hb1',im)
# lit storeys seen through their windows
def win(n,wall,seed,kind):
    im,d=new(150,150,wall,mix(wall,'#000000',.25));r=random.Random(seed)
    if kind==0:   # restaurant: hanging lamps, heads of chairs
        R(d,0,0,150,16,mix(wall,'#000000',.4));[ (d.line([(x*Q,0),(x*Q,44*Q)],fill=hx('#201812'),width=2*Q),E(d,x,50,14,9,'#fff2c8'),E(d,x,50,8,5,WH)) for x in(28,75,122)];[R(d,x,108,x+22,150,'#4a2c1a',3) for x in(6,34,64,96,122)];[R(d,x,60,x+26,88,c,1) for x,c in((10,'#c84a30'),(62,'#e8c06a'),(112,'#c84a30'))]
    elif kind==1:   # karaoke: coloured lamps
        [E(d,r.uniform(0,150),r.uniform(0,120),r.uniform(12,34),r.uniform(12,34),mix(wall,r.choice(['#ff4ad0','#4a8aff','#a04aff','#ffb04a']),.65)) for _ in range(12)];R(d,40,60,112,102,'#d8ecff',2);[E(d,x,144,14,20,'#0c0814') for x in(24,60,92,128)];im=im.filter(ImageFilter.GaussianBlur(2*Q))
    elif kind==2:   # office with blinds half down
        R(d,0,0,150,64,'#e8e6dc');[R(d,0,i*8,150,i*8+1.4,'#b8b4a4') for i in range(8)];[R(d,x,74,x+44,80,WH) for x in(10,86)];R(d,0,120,150,150,mix(wall,'#000000',.45));[R(d,x,98,x+24,120,'#2a3038',2) for x in(14,58,104)]
    elif kind==3:   # curtains
        for i in range(24):R(d,i*6.4,0,i*6.4+6.6,150,mix(wall,'#ffffff' if i%2 else '#5a3a20',.10+.12*r.random()))
    elif kind==4:   # nail bar / hair: mirrors with bulbs
        [ (R(d,x,34,x+34,96,'#f0f6fa',16),[E(d,x+17+math.cos(a)*22,65+math.sin(a)*36,2.6,2.6,WH) for a in np.linspace(0,6.28,14)]) for x in(12,58,104)];R(d,0,112,150,120,'#d8b0b8')
    else:R(d,0,0,150,150,'#141a22');[R(d,x,0,x+3,150,'#1f2832') for x in(48,98)];E(d,110,40,30,18,'#2a3644')
    put(n,im.filter(ImageFilter.GaussianBlur(.8*Q)))
for i,(c,k) in enumerate((('#e8a860',0),('#3a1a5a',1),('#e4ecec',2),('#f0c890',3),('#fbe4ea',4),('#101820',5),('#c8e0d0',3),('#f2dcb4',0))):win(f'wn{i}',c,i,k)
# ================================================================ inside the shops: back walls
def shelfwall(n,wall,seed,cols,kind,w=420,h=190):
    SC[0]=1.0
    im,d=new(w,h,wall,mix(wall,'#ffffff',.2));r=random.Random(seed)
    for row in range(5):
        y=34+row*36;R(d,8,y,w-8,y+3,mix(wall,'#ffffff',.6));x=12
        while x<w-20:
            c=r.choice(cols);nn=r.randint(3,6)
            if kind==0:   # bottles and jars
                bw=r.choice([5,6,8]);bh=r.uniform(14,26)
                for _ in range(nn):
                    if x>w-18:break
                    R(d,x,y-bh,x+bw,y,c,1.6);R(d,x+bw*.2,y-bh-3,x+bw*.8,y-bh+1,r.choice([WH,'#d8a868','#2a2a2a']));R(d,x+bw*.18,y-bh*.62,x+bw*.82,y-bh*.3,WH);x+=bw+1.4
            elif kind==1:   # shoes on wall steps
                c2=r.choice(['#ffffff','#1a1a1a',c]);poly(d,[(x,y),(x+25,y),(x+27,y-5),(x+17,y-8),(x+10,y-15),(x+1,y-12)],c);R(d,x,y-3,x+27,y,WH if c2!='#ffffff' else '#d8d8d4',1);d.line([((x+10)*Q,(y-12)*Q),((x+18)*Q,(y-7)*Q)],fill=hx(c2),width=int(1.4*Q));x+=33;nn=0
            elif kind==2:   # books
                for _ in range(nn+4):
                    if x>w-16:break
                    bw=r.uniform(3,7);bh=r.uniform(20,29);R(d,x,y-bh,x+bw,y,r.choice(cols));R(d,x+bw*.3,y-bh*.8,x+bw*.7,y-bh*.35,mix(r.choice(cols),WH,.6));x+=bw+.5
            elif kind==3:   # socks on hooks
                R(d,x+2,y-27,x+12,y-24,'#c8a060');R(d,x+3,y-24,x+11,y-8,c,2);R(d,x+3,y-12,x+17,y-4,c,3);R(d,x+3,y-20,x+11,y-17,WH);x+=20
            else:   # soft toys
                rr=r.uniform(7,11);E(d,x+rr,y-rr*.9,rr,rr,c);[E(d,x+rr+k*rr*.6,y-rr*1.75,rr*.36,rr*.36,c) for k in(-1,1)];[E(d,x+rr+k*rr*.32,y-rr,1.1,1.4,'#201818') for k in(-1,1)];x+=rr*2+1
            x+=3 if kind!=2 else 0
    put(n,im)
shelfwall('sw0','#ffd8d4',1,['#ff8a94','#ffc4c0','#fff2ec','#f0606e','#ffb8a0','#f8e0b0'],0)
shelfwall('sw1','#cfe0cc',2,['#5f9a72','#e8f0e0','#8ab890','#f6f2e0','#3a6a4c','#c8b888'],0)
shelfwall('sw2','#26262a',3,['#e8e8e6','#ff7a1a','#2a6ad8','#d8302a','#1a1a1c','#8ad0b0','#f0d040'],1)
shelfwall('sw3','#c8a070',4,['#8a2a22','#2a4a78','#d8caa4','#3a6a48','#c8a040','#5a3a68','#e8e2d2','#1c1c20'],2)
shelfwall('sw4','#fff0b8',5,['#ff7a8a','#4a9ad8','#ffffff','#5ab88a','#f0a030','#8a6ad0'],3)
shelfwall('sw5','#f0c0f0',6,['#ffb0c8','#fff0d8','#a8d0ff','#c8a070','#ffe070','#c0f0d0'],4)
# clothes rail
im,d=new(420,190,'#f6dfe6','#efcbd8');r=random.Random(9)
for row in range(2):
    y=14+row*92;R(d,10,y,410,y+3,'#c8a868');x=16
    while x<396:
        w=r.uniform(12,18);c=r.choice(['#ffffff','#e8a8c0','#a8c0e0','#f0e0c0','#c0a8d8','#5a5a68','#e0d0d8','#b8d8c8']);h=r.uniform(56,76);poly(d,[(x+w*.4,y+3),(x+w*.6,y+3),(x+w,y+14),(x+w*.98,y+h),(x+w*.02,y+h),(x,y+14)],c);d.line([((x+w*.5)*Q,(y+12)*Q),((x+w*.5)*Q,(y+h)*Q)],fill=hx(mix(c,'#000000',.18)),width=Q);x+=w*.72
put('sw6',im)
SC[0]=1.0
im,d=new(420,190,'#e8b878','#a86a38');[ (E(d,x,40,24,14,'#f4e6c8'),R(d,x-3,0,x+3,30,'#3a3a3a'),E(d,x,96,38,16,'#c8ccd0'),E(d,x,94,30,11,'#3a1a10'),[R(d,x-22+i*9,88,x-15+i*9,99,'#e87a68',2) for i in range(5)],E(d,x-44,110,12,16,'#2a1a14'),E(d,x+44,110,12,16,'#3a2a20'),R(d,x-60,122,x-28,190,'#5a3a4a',8),R(d,x+28,122,x+60,190,'#34506a',8)) for x in(84,210,336)];[ (R(d,8+i*52,56,44+i*52,74,'#fff4d8'),T(d,26+i*52,65,s,'kj',10,'#8a1a12')) for i,s in enumerate(('삼겹살','목살','갈비','냉면','된장','소주','맥주','볶음밥'))];put('sw7',im.filter(ImageFilter.GaussianBlur(.6*Q)))
def strip(d,x,y,s,seed):
    r=random.Random(seed);W=34*s;R(d,x,y,x+W,y+108*s,r.choice(['#1a1a1c','#ffe0ea','#d8e8ff','#fff6d8']),2)
    for i in range(4):
        yy=y+3*s+i*24*s;c=r.choice(['#ffb0a0','#a8c8f0','#f8d880','#c8b0e8','#b8e0c0']);R(d,x+3*s,yy,x+W-3*s,yy+22*s,c)
        for k in(-1,1):
            q=x+W/2+k*6.5*s;hc=r.choice(['#2a1a14','#5a3420','#1a1412']);E(d,q,yy+11*s,5.4*s,6.4*s,hc);E(d,q,yy+12.4*s,4*s,4.7*s,'#f4d0b4');R(d,q-6*s,yy+18*s,q+6*s,yy+22*s,r.choice(['#ffffff','#3a3a48','#e8607a','#5a8ad0']),2)
im,d=new(420,190,'#fff4ea','#ffd8c0');T(d,82,46,'오늘을 남겨요','kj',22,'#e8663a');[strip(d,160+(i%6)*42,8+(i//6)*0,.86,i) for i in range(6)];[strip(d,160+i*42,102,.80,i+9) for i in range(6)];R(d,20,72,140,186,'#e8663a',6);R(d,30,82,130,150,'#fff8e8',3);T(d,80,116,'4컷','kb',44,'#e8663a');T(d,80,168,'₩5,000','enc',22,WH);put('sw8',im)
im,d=new(150,230,'#2a2422','#120e0c');strip(d,20,14,1.9,31);T(d,112,60,'노을','kd',34,'#ffb066');T(d,112,98,'네컷','kd',34,'#ffb066');R(d,92,130,134,172,WH,4);[R(d,96+i%5*7.4,134+i//5*7.4,102+i%5*7.4,140+i//5*7.4,'#1a1a1a') for i in range(25) if (i*7)%3];T(d,112,192,'↑ 入口','zb',14,WH);put('ps0',im)
SC[0]=.9
im,d=new(150,210,'#ffe2dc','#ffb8b4');flower(d,75,78,46,WH,'#ffd24a');T(d,75,146,'동백 세럼','kj',26,'#c84a5c');T(d,75,172,'1 + 1','enc',30,WH);T(d,75,196,'10매 ₩9,900','kn',12,'#a03a4a');put('ps1',im)
im,d=new(150,210,'#eef4ea','#c8dcc8');[E(d,75+math.cos(a)*30,84+math.sin(a)*34,13,20,'#7ab08a') for a in np.linspace(0,6.28,7)[:-1]];E(d,75,84,20,20,'#f6fbf4');T(d,75,152,'어린쑥 크림','ks',23,'#2f5a44');T(d,75,184,'NEW','enc',26,'#5f9a72');put('ps2',im)
im,d=new(150,210,'#141416');poly(d,[(16,120),(132,120),(140,102),(98,88),(72,56),(22,72)],'#f4f2ee');poly(d,[(30,104),(96,96),(100,90),(74,64),(66,68)],'#ff7a1a');R(d,14,118,140,130,'#ff7a1a',4);T(d,75,32,'달려.','kb',34,WH);T(d,75,166,'MORU 07','enc',30,'#ff7a1a');T(d,75,192,'₩89,000','en',16,WH);put('ps3',im)
im,d=new(150,210,'#b8201c');R(d,10,10,140,150,'#5a1510',6);[lump(im,34+i*28,70+(i%2)*26,18,11,'#e88a70',.3,.1,i) for i in range(4)];T(d,75,172,'삼겹살 1인분','kn',18,'#fff2d8');T(d,75,194,'₩15,000','enc',22,'#ffd98a');put('ps4',im)
im,d=new(150,210,'#20184a','#6a3a9a');star(d,75,66,34,'#ffe04a');T(d,75,128,'별빛거리','kd',32,WH);T(d,75,160,'빛축제','kd',32,'#ffb0e0');T(d,75,194,'11.20 — 1.5','en',17,WH);put('ps5',im)
im,d=new(150,210,'#f4efe4');E(d,75,82,50,50,'#e8a050');E(d,75,82,42,42,'#f8d8a0');T(d,75,84,'달고나','kj',30,'#a85a18');T(d,75,160,'한 모금의 휴식','ks',18,'#4a3424');T(d,75,190,'라떼 ₩5,500','kr',15,'#8a6a40');put('ps6',im)
# ================================================================ stalls
def ban(n,bg,kr,jp,fg,c2,w=220,h=64):im,d=new(w,h,bg);fitT(d,w/2,h*.40,kr,'kb',34,fg,w-12);fitT(d,w/2,h*.80,jp,'zb',13,c2,w-12);put(n,im)
ban('s0','#ffcf1a','호떡','ホットク  Sweet pancake','#8a2a10','#4a2a10');ban('s1','#d8241c','떡볶이','トッポッキ  Spicy rice cake',WH,'#ffe2a0');ban('s2','#f03a5a','탕후루','タンフル  Sugar-glazed fruit',WH,'#ffe0e8');ban('s3','#f08a1a','회오리감자','トルネードポテト  Tornado potato',WH,'#fff0d0');ban('s4','#2a1a14','닭꼬치','タッコチ  Chicken skewer','#ffb03a','#f4e4cc');ban('s5','#fff2cc','계란빵','ケランパン  Egg bread','#b86a10','#6a4a20');ban('s6','#1a5a8a','어묵','オムク  Fish cake & broth',WH,'#d8ecf8');ban('s7','#e85aa0','딸기라떼','いちごラテ  Strawberry milk',WH,'#ffe8f2')
def price(n,kr,won,bg,fg):im,d=new(110,80,bg);R(d,3,3,107,77,None,4,fg,2);fitT(d,55,26,kr,'kj',24,fg,96);T(d,55,56,'₩'+won,'enc',30,fg);put(n,im)
for i,(k,w_,b,f_) in enumerate((('호떡','2,000','#fff8dc','#8a2a10'),('떡볶이','4,000','#fff0e8','#c81a14'),('딸기탕후루','4,000','#ffe8ee','#d82a4a'),('회오리감자','4,000','#fff2dc','#c86a10'),('닭꼬치','4,000','#2a1a14','#ffc86a'),('계란빵','3,000','#fffae8','#a85a10'),('어묵','1,500','#e8f4fa','#1a5a8a'),('딸기라떼','5,000','#fff0f6','#d83a84'))):price(f'p{i}',k,w_,b,f_)
# ================================================================ the station and the street
im,d=new(460,84,LINE_);E(d,46,42,28,28,WH);T(d,46,43,'3','enc',44,LINE_);T(d,92,34,'별빛거리역','kn',36,WH,'lm');T(d,94,66,'ビョルピッコリ  Byeolbit-geori','kr',17,'#d8f4ec','lm');R(d,386,14,446,70,'#ffcf1a',6);T(d,416,43,'2','enc',50,'#1a1a1a');put('m0',im)
im,d=new(460,84,'#1c2226');T(d,24,32,'공항철도','kn',32,WH,'lm');T(d,24,64,'空港鉄道  Airport Railroad','kr',17,'#c8d4d8','lm');train(d,410,38,34,'#ffcf1a','#1c2226');poly(d,[(330,42),(352,22),(352,34),(372,34),(372,50),(352,50),(352,62)],'#ffcf1a');put('m1',im)
im,d=new(300,190,'#eef2ee');R(d,0,0,300,28,LINE_);T(d,10,14,'주변 안내도','kn',15,WH,'lm');T(d,290,14,'周辺案内図','zb',12,WH,'rm');[R(d,*q,'#ffffff') for q in((0,98,300,112),(70,28,80,190),(200,28,212,190))];[R(d,*q,c,3) for q,c in(((8,36,64,92),'#f4d8c4'),((88,36,192,92),'#e4d0e8'),((220,36,292,92),'#cfe4c4'),((8,120,64,182),'#d8dce8'),((88,120,192,182),'#f4e4b8'),((220,120,292,182),'#cfe4c4'))];d.line([(222*Q,150*Q),(240*Q,120*Q),(262*Q,88*Q),(292*Q,60*Q)],fill=hx('#8a7a60'),width=5*Q);[T(d,x,y,t,'kr',11,INK) for x,y,t in((36,64,'시장'),(140,64,'별빛거리'),(256,56,'노을언덕'),(36,152,'은행'),(140,152,'극장'),(256,158,'벽화마을'))];E(d,92,105,8,8,RED,WH,2);put('m2',im)
im,d=new(420,120,'#1a1030','#3a1a5a');r=random.Random(2);[star(d,r.uniform(0,420),r.uniform(0,120),r.uniform(1.5,4),'#ffe9a8',4,.3) for _ in range(46)];T(d,210,48,'별빛거리','kd',58,'#fff2c0');T(d,210,96,'BYEOLBIT STREET   ビョルピッ通り','kr',18,'#ffc8ea');put('gt',glow(im,5,.55))
im,d=new(300,84,'#4a3626');T(d,20,32,'노을언덕 · 성곽길','ks',29,'#fff2d8','lm');T(d,20,62,'ノウルの丘・城壁の道  Fortress Trail','kr',13,'#e0c8a0','lm');poly(d,[(262,20),(284,42),(270,42),(270,64),(254,64),(254,42),(240,42)],'#ffb45a');put('h0',im)
im,d=new(300,84,'#4a3626');T(d,20,32,'별빛거리 내려가는 길','ks',26,'#fff2d8','lm');T(d,20,62,'ビョルピッ通りへ  to Byeolbit Street','kr',13,'#e0c8a0','lm');poly(d,[(262,64),(284,42),(270,42),(270,20),(254,20),(254,42),(240,42)],'#ffb45a');put('h1',im)
im,d=new(260,170,'#efe6d2');R(d,0,0,260,34,'#3a5a44');T(d,14,17,'노을성곽  NOEUL FORTRESS','kn',14,WH,'lm');[R(d,14+(k%6)*39+(k//6%2)*12,48+k//6*15,48+(k%6)*39+(k//6%2)*12,61+k//6*15,mix('#b8a88a','#8a7a60',(k*37%10)/14),2) for k in range(24)];[R(d,14,118+i*11,246-(i*41)%70,122+i*11,'#8a7f6a') for i in range(4)];put('h2',im)
im,d=new(340,90,'#f4ead8');T(d,20,40,'구름 위 다방','kp',58,'#5a3a28','lm');T(d,226,42,'cloud café','pf',22,'#a8784a','lm');T(d,226,66,'옥상 테라스','kj',14,'#5a3a28','lm');put('h3',im)
im,d=new(170,220,'#2e4a3e');T(d,85,26,'메뉴','kj',24,'#ffe9b0');[ (T(d,14,60+i*24,a,'kp',21,WH,'lm'),T(d,156,60+i*24,b,'en',15,'#ffe9b0','rm')) for i,(a,b) in enumerate((('유자차','6.0'),('아메리카노','4.5'),('달고나라떼','6.5'),('식혜','5.0'),('구름빙수','12.0'),('붕어빵','3.0')))];put('h4',im)
im,d=new(130,80,'#ff8a9a');T(d,65,26,'사랑의 자물쇠','kj',18,WH);T(d,65,56,'₩5,000','enc',30,WH);put('h5',im)
# murals of the village
im,d=new(380,220,'#8ac4e0','#f8d8b8');[E(d,60+i*70,46+(i%2)*18,30,12,WH) for i in range(5)];r=random.Random(12)
for i in range(9):x=16+i*41;h=r.uniform(56,120);c=r.choice(['#f0a0a0','#f4d070','#8ac0a8','#a0a8e0','#f0b888','#ffffff']);R(d,x,220-h,x+38,220,c);poly(d,[(x-4,220-h),(x+42,220-h),(x+19,220-h-22)],r.choice(['#c85a4a','#4a6a9a','#8a5a7a']));[R(d,x+7+k*14,232-h,x+16+k*14,244-h,'#fff4c8') for k in(0,1)]
[ (d.line([((40+i*60)*Q,(150-i*12)*Q),((52+i*60)*Q,220*Q)],fill=hx('#6a4a3a'),width=2*Q),E(d,40+i*60,136-i*12,13,16,c)) for i,c in enumerate(('#ff6a6a','#ffd04a','#6ad08a','#6a9aff','#e07ae0','#ff9a4a'))];put('mu0',im)
im,d=new(380,220,'#2a2f6a','#e88a6a');[star(d,random.Random(i).uniform(0,380),random.Random(i+50).uniform(0,120),3+i%3,'#ffe9a8',4,.35) for i in range(30)];poly(d,[(0,220),(0,176),(90,140),(190,170),(280,130),(380,172),(380,220)],'#241a40');E(d,300,70,30,30,'#fff0c0');[ (E(d,x,150,10,11,'#1a1228'),R(d,x-11,160,x+11,200,'#1a1228',6)) for x in(168,196)];T(d,190,26,'우리, 여기서','kp',34,WH);put('mu1',im)
im,d=new(150,200,'#f6d0d8');[E(d,75+k*48,100,50,64,'#ffffff') for k in(-1,1)];[E(d,75+k*48+math.cos(a)*30,100+math.sin(a)*42,12,16,c) for k in(-1,1) for a,c in zip(np.linspace(0,6,7),('#ffb0c0','#ffe0a0','#b0e0ff','#d0c0ff','#c0f0d0','#ffc0a0','#ffd0f0'))];put('mu2',im)
im,d=new(90,60,'#e8e4d8');T(d,45,20,'소원리본','kj',17,'#c84a3a');T(d,45,42,'願いごとリボン','zb',10,'#5a4a3a');put('h6',im)
# ================================================================ the airport of Hanul
AB='#23413c'
def asg(n,w,h,kr,en,jp,ic=None,ar=None,bg=AB,fg=WH,c2='#ffc94a'):
    im,d=new(w,h,bg);x=16
    if ar is not None:poly(d,[(x+18+a*18,h/2+b*18) for a,b in([(0,-1),(.82,-.12),(.18,-.42),(.18,1),(-.18,1),(-.18,-.42),(-.82,-.12)] if ar==0 else [(1,0),(.12,-.82),(.42,-.18),(-1,-.18),(-1,.18),(.42,.18),(.12,.82)] if ar==1 else [(-1,0),(-.12,-.82),(-.42,-.18),(1,-.18),(1,.18),(-.42,.18),(-.12,.82)])],c2);x+=48
    if ic:ic(d,x+20,h/2);x+=50
    T(d,x,h*.34,kr,'kn',h*.36,fg,'lm');T(d,x+1,h*.76,f'{en}   {jp}','kr',h*.20,c2,'lm');put(n,im)
plane=lambda d,x,y:gull(d,x,y-2,20,'#ffc94a')
asg('a0',330,64,'입국심사','Immigration','入国審査',lambda d,x,y:man(d,x,y,46,'#ffc94a'));asg('a1',330,64,'나가는 곳','Exit to city','出口',None,1);asg('a2',330,64,'공항철도','Airport Railroad','空港鉄道',lambda d,x,y:train(d,x,y,20,'#ffc94a',AB),0);asg('a3',330,64,'출국장','Departures','出発',plane,1);asg('a4',330,64,'탑승구 7','Gate 7','搭乗口',plane,0)
asg('a5',330,64,'화장실','Restrooms','お手洗い',lambda d,x,y:[man(d,x-9,y,40,'#ffc94a'),man(d,x+11,y,40,'#ffc94a',1)],2)
im,d=new(520,96,'#f4efe4');T(d,24,40,'하늘국제공항','ks',48,'#2a4a44','lm');T(d,26,78,'HANUL INTERNATIONAL AIRPORT    ハヌル国際空港','kr',16,'#7a8a80','lm');E(d,470,48,30,30,'#e8a050');E(d,470,56,30,12,'#f4efe4');put('a6',im)
im,d=new(300,190,'#ff9a6a','#5a3a7a');E(d,206,92,34,34,'#ffe8b8');[d.polygon([(a*Q,b*Q) for a,b in[(0,190)]+[(i*15,150-20*math.sin(i*.6+k*1.3)-k*9) for i in range(21)]+[(300,190)]],fill=hx(c)) for k,c in((2,'#7a4a80'),(1,'#4a3264'),(0,'#231a3a'))];[R(d,20+i*12,166-(i%3)*3,29+i*12,176-(i%3)*3,'#ffc870') for i in range(22)];T(d,20,38,'어서 오세요','ks',34,WH,'lm');T(d,20,66,'ようこそ ハヌルへ','zb',16,WH,'lm');put('a7',im)
im,d=new(150,150,'#0e1c1a');T(d,75,60,'7','enc',104,'#ffc94a');T(d,75,128,'탑승구 GATE','kr',16,WH);put('a8',im)
im,d=new(230,140,'#0f2422');T(d,115,24,'무인 발권기','kn',19,WH);T(d,115,46,'自動チェックイン','zb',13,'#ffc94a');R(d,20,62,210,92,'#2a9a86',5);T(d,115,77,'みなと  MINATO','zb',14,WH);R(d,20,100,210,128,'#24403c',5);T(d,115,114,'搭乗券を表示','zb',12,WH);put('a9',im)
im,d=new(220,120,'#f8f6f0');T(d,14,20,'환율','kn',14,INK,'lm');T(d,50,20,'外貨両替','zb',13,INK,'lm');[ (R(d,12,34+i*20,208,51+i*20,'#e8e4d8' if i%2 else '#f4f0e4'),T(d,18,43+i*20,a,'kr',12,INK,'lm'),T(d,202,43+i*20,b,'en',13,RED,'rm')) for i,(a,b) in enumerate((('JPY 100','930.40'),('USD 1','1,376.0'),('EUR 1','1,488.2'),('CNY 1','190.55')))];put('a10',im)
im,d=new(200,60,'#e8a050');T(d,100,22,'환전','kb',28,WH);T(d,100,46,'Currency Exchange','en',13,WH);put('a11',im)
im,d=new(300,70,'#2a4a44');T(d,150,24,'외국인  Foreign passports','kn',17,WH);T(d,150,50,'外国人','zb',15,'#ffc94a');put('a12',im)
SC[0]=1;take('p',['ic','fac','mark','kms','brd','kio','tac_d','tac_l','exc','vh0','vh1','vpay','rail'],.8);take('p',[f'can{i}' for i in range(16)]+[f'pet{i}' for i in range(14)],.62)
pack('q')
