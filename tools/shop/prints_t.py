# Aldenmoor, an old grey town that never was: shop boards, street plates, lit windows, books, pictures, the airfield, the football ground. Every name is invented
_q=open('prints_q.py').read();exec(_q[:_q.index("def front(")])
for k,v in dict(eb='ECook',ef='EFell',ei='EFellI',es='EFellSC',ez='ECinz',ec='ECaud',ek='ESlab').items():FN[k]=v
SC[0]=1.12;GD='#c9a24a';GDl='#e6c878';OWH='#efe6d0';INKB='#1c1a18';np_=np
def aged(im,s=6,seed=0,am=1.):   # fifty winters of rain
    a=np.asarray(im).astype(float);r=np.random.default_rng(seed);from scipy import ndimage as ni;h,w=a.shape[:2];n=ni.gaussian_filter(r.normal(size=(h,w)),9*Q/3);n/=n.std();m=ni.gaussian_filter1d(ni.gaussian_filter(r.normal(size=(h,w)),1.5),40,axis=0);m/=m.std();f=ni.gaussian_filter(r.normal(size=(h,w)),1.2);f/=f.std();k=1+(-.05*np.clip(n,0,3)-.045*np.clip(m,0,3)+f*.02)*am;chip=np.clip(f*.5+n*.8-2.4,0,1)[...,None]*am
    a=a*k[...,None]*(1-chip*.55)+np.array([90,82,70])*chip*.55*.6;return Image.fromarray(np.uint8(np.clip(a,0,255)))
def orn(d,x0,y0,x1,y1,c,w=2,r=10):   # painted border with notched corners
    p=[(x0+r,y0),(x1-r,y0),(x1-r,y0+r*.5),(x1-r*.5,y0+r*.5),(x1-r*.5,y0+r),(x1,y0+r),(x1,y1-r),(x1-r*.5,y1-r),(x1-r*.5,y1-r*.5),(x1-r,y1-r*.5),(x1-r,y1),(x0+r,y1),(x0+r,y1-r*.5),(x0+r*.5,y1-r*.5),(x0+r*.5,y1-r),(x0,y1-r),(x0,y0+r),(x0+r*.5,y0+r),(x0+r*.5,y0+r*.5),(x0+r,y0+r*.5),(x0+r,y0)];d.line([(a*Q,b*Q) for a,b in p],fill=hx(c),width=int(w*Q),joint='curve')
def scroll(d,x,y,s,c,k=1,w=2):   # a curl
    P_=[(x+k*(s*t*math.cos(t*5.2)),y+s*t*math.sin(t*5.2)*.8) for t in np.linspace(.08,1,26)];d.line([(a*Q,b*Q) for a,b in P_],fill=hx(c),width=int(w*Q))
def fascia(n,w,h,bg,t,f,sz,c,sub=None,ln=GD,seed=0):
    im,d=new(w,h,mix(bg,'#ffffff',.05),mix(bg,'#000000',.18));orn(d,5,5,w-5,h-5,ln,1.6,9);y=h*.5 if not sub else h*.375;L=F(f,sz*Q).getlength(t)/Q;z=sz*min(1,(w-70)/L);T(d,w/2+1.4,y+1.6,t,f,z,mix(bg,'#000000',.6));T(d,w/2,y,t,f,z,c)
    if sub:T(d,w/2,h*.835,sub,'es',h*.17,mix(c,ln,.4))
    e=min(L,w-70)/2+22;[scroll(d,w/2+q*e,y,h*.17,ln,q,1.5) for q in(-1,1)] if e<w/2-24 else None;put(n,aged(im,seed=seed))
# ---------------------------------------------------------------- shop boards
fascia('s_bk',560,74,'#1d2a26','Moth & Candle','eb',46,GDl,'Old Books, bought, sold & forgotten',seed=1)
fascia('s_an',440,66,'#2c1a1c','The Thirteenth Hour','ef',36,OWH,'Clocks · Curiosities · Things Without Names',seed=2)
fascia('s_cf',420,66,'#23333c','The Copper Kettle','ei',40,'#f0c48a','Tea Room',seed=3)
for i,(t,f,z,bg,c,s) in enumerate((('A. Fennimore & Daughter','ef',34,'#16241c',OWH,'Apothecary'),('Quillon & Sons','ez',32,'#241c2c',GDl,'Paper, Ink & Sealing Wax'),('The Crooked Lantern','eb',36,'#2a0f10',GDl,'Ales & Fireside'),('Wick & Tallow','es',38,'#15181c',OWH,'Chandlers since 1702'),('Hobb & Nettle','ei',38,'#2b3318','#e8e2b8','Herbs, Roots & Seeds'),('Ashdown','ez',36,'#1a2230',OWH,'Coats for Bad Weather'),('Brindle\'s','eb',42,'#3a2412','#f2d9a0','Cheese & Smoked Fish'),('Marrowby Instruments','ef',34,'#1c1c1a',GDl,'Fiddles mended'))):fascia(f's_{i}',400,60,bg,t,f,z,c,s,seed=10+i)
# hanging boards
def hang(n,bg,c,draw,t,seed):
    im,d=new(150,190,mix(bg,'#ffffff',.06),mix(bg,'#000000',.2));orn(d,6,6,144,184,c,2,12);draw(d);T(d,75,160,t,'es',19,c);put(n,aged(im,seed=seed))
def moth(d,x=75,y=80,s=1.,c=GDl):
    for k in(-1,1):poly(d,[(x+k*3*s,y-8*s),(x+k*30*s,y-36*s),(x+k*54*s,y-30*s),(x+k*46*s,y-4*s),(x+k*26*s,y+4*s),(x+k*38*s,y+22*s),(x+k*22*s,y+34*s),(x+k*4*s,y+12*s)],c);E(d,x+k*36*s,y-20*s,7*s,7*s,'#1d2a26');E(d,x+k*36*s,y-20*s,3*s,3*s,c);d.line([(x*Q,(y-16*s)*Q),((x+k*12*s)*Q,(y-40*s)*Q)],fill=hx(c),width=int(2*s*Q))
    E(d,x,y+4*s,5*s,22*s,c);E(d,x,y-16*s,5*s,6*s,c)
def clockf(d,x=75,y=78,r=48,c=OWH,bg='#2c1a1c'):
    E(d,x,y,r,r,c);E(d,x,y,r-5,r-5,bg);E(d,x,y,r-8,r-8,c);[T(d,x+math.sin(k*2*pi_/13)*(r-16),y-math.cos(k*2*pi_/13)*(r-16),RM[k-1],'ec',r*.17,bg) for k in range(1,14)];d.line([(x*Q,y*Q),((x+r*.36)*Q,(y-r*.30)*Q)],fill=hx(bg),width=int(3.4*Q));d.line([(x*Q,y*Q),((x-r*.10)*Q,(y-r*.62)*Q)],fill=hx(bg),width=int(2.4*Q));E(d,x,y,4,4,bg)
pi_=math.pi;RM=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII']
def kettle(d,x=75,y=84,c='#f0c48a'):
    E(d,x,y+8,34,28,c);R(d,x-26,y+20,x+26,y+36,c,5);poly(d,[(x+28,y+6),(x+54,y-18),(x+60,y-14),(x+36,y+22)],c);d.arc(((x-30)*Q,(y-46)*Q,(x+30)*Q,(y+14)*Q),190,350,fill=hx(c),width=5*Q);R(d,x-14,y-24,x+14,y-18,c,2);E(d,x,y-27,5,5,c)
hang('h_bk','#1d2a26',GDl,moth,'Books',31);hang('h_an','#2c1a1c',OWH,clockf,'Antiques',32);hang('h_cf','#23333c','#f0c48a',kettle,'Tea',33)
hang('h_pb','#2a0f10',GDl,lambda d:(poly(d,[(52,50),(98,50),(92,112),(58,112)],GDl),poly(d,[(58,56),(92,56),(87,106),(63,106)],'#2a0f10'),E(d,75,84,10,16,'#f2b04a'),R(d,48,42,102,50,GDl,2),d.arc((56*Q,16*Q,94*Q,60*Q),180,360,fill=hx(GDl),width=4*Q)),'Crooked Lantern',34)
hang('h_ap','#16241c',OWH,lambda d:(poly(d,[(50,52),(100,52),(92,98),(58,98)],OWH),R(d,66,98,84,116,OWH),R(d,54,114,96,122,OWH,2),d.line([(84*Q,50*Q),(110*Q,20*Q)],fill=hx(OWH),width=8*Q)),'Apothecary',35)
# street plates: cast iron, white letters
for n,t in(('p_rb','RAVEN BRAE'),('p_fs','FOUNTAIN SQUARE'),('p_cc',"CAT'S CLOSE"),('p_ms',"MONK'S STEPS"),('p_lw','LANTERN WYND'),('p_vp','THE OVERLOOK')):
    im,d=new(260,50,'#22262a','#15181b');R(d,3,3,257,47,None,3,'#b8b6ac',2);fitT(d,130,25,t,'ec',25,'#e8e6dc',232);put(n,aged(im,seed=len(t)))
im,d=new(300,80,'#22262a','#15181b');R(d,3,3,297,77,None,3,'#b8b6ac',2);T(d,130,27,'LANTERN PARK','ec',24,'#e8e6dc');T(d,130,56,'Football Ground  ·  ½ mile','es',18,'#d8d4c4');poly(d,[(262,24),(286,40),(262,56)],'#e8e6dc');put('p_st',aged(im,seed=5))
# ---------------------------------------------------------------- windows at night: what is behind the panes
def win(n,seed,c0,c1,k,W=110,H=170):
    r=random.Random(seed);im,d=new(W,H,c0,c1,.0);a=np.asarray(im).astype(float);y,x=np.mgrid[0:H*Q,0:W*Q];cx,cy=r.uniform(.3,.7)*W*Q,r.uniform(.30,.5)*H*Q;g=np.exp(-(((x-cx)/(W*Q*.42))**2+((y-cy)/(H*Q*.40))**2));a=a*(.42+.85*g[...,None]);im=Image.fromarray(np.uint8(np.clip(a,0,255)));d=ImageDraw.Draw(im);DKs='#2a1408'
    if k=='book':
        for s in range(4):
            y0=22+s*38;R(d,8,y0+30,W-8,y0+34,DKs);xx=10
            while xx<W-14:w=r.uniform(4,9);h=r.uniform(18,28);R(d,xx,y0+30-h,xx+w-1,y0+30,mix(r.choice(['#5a2416','#2e3a22','#3a2a4a','#6a4a1a','#20303a','#7a5a30']),c0,.25));xx+=w
    if k=='plant':
        R(d,W*.36,H-34,W*.64,H-8,'#4a2010');[d.line([(W*.5*Q,(H-34)*Q),((W*.5+math.sin(t)*r.uniform(20,40))*Q,(H-34-math.cos(t)*r.uniform(26,64))*Q)],fill=hx('#1c2410'),width=int(3*Q)) for t in np.linspace(-1.2,1.2,11)];[E(d,W*.5+math.sin(t)*r.uniform(16,40),H-34-math.cos(t)*r.uniform(26,66),7,4,'#1c2812') for t in np.linspace(-1.3,1.3,20)]
    if k=='cat':R(d,0,H-16,W,H,DKs);E(d,W*.58,H-34,15,20,'#120a08');E(d,W*.58,H-60,10,9.5,'#120a08');[poly(d,[(W*.58+q*9,H-62),(W*.58+q*8,H-78),(W*.58+q*1.5,H-68)],'#120a08') for q in(-1,1)];d.line([((W*.58+10)*Q,(H-18)*Q),((W*.58+30)*Q,(H-15)*Q),((W*.58+36)*Q,(H-24)*Q)],fill=hx('#120a08'),width=5*Q)
    if k=='man':E(d,W*.62,H*.44,10,12,DKs);poly(d,[(W*.62-22,H),(W*.62-20,H*.56),(W*.62-6,H*.50),(W*.62+6,H*.50),(W*.62+20,H*.56),(W*.62+22,H)],DKs)
    if k=='cand':R(d,0,H-14,W,H,DKs);[(R(d,x_-3,H-14-h,x_+3,H-14,'#e8d4a0'),E(d,x_,H-22-h,3.4,8,'#fff4c8')) for x_,h in((W*.3,26),(W*.46,38),(W*.70,20))];im=glow(im,9,.35);d=ImageDraw.Draw(im)
    if k=='lamp':poly(d,[(W*.34,H*.52),(W*.66,H*.52),(W*.58,H*.36),(W*.42,H*.36)],'#ffe2a0');R(d,W*.48,H*.52,W*.52,H-14,DKs);R(d,0,H-14,W,H,DKs)
    # curtains
    cc=r.choice(['#8a3a24','#7a5a34','#5a4a3a','#8a6a4a','#4a3a4a']);
    for q in(0,1):
        w=r.uniform(.14,.26)*W
        for i in range(6):x0=(i*w/6 if q==0 else W-(i+1)*w/6);poly(d,[(x0,0),(x0+w/6,0),(x0+w/6*(.7 if q==0 else 1),H),(x0*(.8 if q==0 else 1),H)],mix(cc,'#1a0c06',.25+.4*(i%2)))
    if k in('net',):
        for i in range(24):x0=i*W/24;R(d,x0,0,x0+W/24*.6,H,mix('#f0d8a8',c0,.45))
    put(n,im.filter(ImageFilter.GaussianBlur(1.3*Q)))
for i,(a,b,k) in enumerate((('#e8a050','#9a5a24','book'),('#f0b468','#a8642a','lamp'),('#d88a40','#7a4018','cand'),('#e8a858','#8a5020','plant'),('#e29a4c','#8a4a1c','man'),('#f2c07a','#b87838','net'),('#d89048','#6a3814','cat'),('#e6a24e','#92541e','net'))):win(f'w{i}',40+i,a,b,k)
for i in range(2):
    im,d=new(110,170,'#5a6874','#1a2026');a=np.asarray(im).astype(float);r=np.random.default_rng(i);poly(d,[(0,0),(60+i*30,0),(20+i*20,170),(0,170)],'#3c4852');R(d,0,130,110,170,'#14181c');R(d,30+i*20,60,44+i*20,130,'#2c343c');put(f'd{i}',im.filter(ImageFilter.GaussianBlur(5*Q)))
# leaded church glass
im,d=new(150,300,'#241c30');r=random.Random(3)
for y in range(0,300,20):
    for x in range(0,150,17):q=math.hypot((x-66)/66,(y-150)/150);c=r.choice(['#d89a48','#c8823a','#d8b070'] if q<.55 else ['#8a4a30','#3a5a80','#b87838','#4a6a5a'] if q<.85 else ['#24406a','#2c4a5c','#5a2c2c']);poly(d,[(x+8.5,y),(x+17,y+10),(x+8.5,y+20),(x,y+10)],mix(c,'#c88a4a',.18+r.random()*.22));d.line([(p[0]*Q,p[1]*Q) for p in((x+8.5,y),(x+17,y+10),(x+8.5,y+20),(x,y+10),(x+8.5,y))],fill=hx('#141014'),width=int(1.6*Q))
E(d,75,90,38,38,'#141014');E(d,75,90,35,35,'#d89a3a');[poly(d,[(75,90),(75+math.cos(a)*34,90+math.sin(a)*34),(75+math.cos(a+.39)*34,90+math.sin(a+.39)*34)],mix(['#8a2a24','#2a4a8a'][i%2],'#ffd8a0',.2)) for i,a in enumerate(np.arange(0,6.28,.785))];moth(d,75,96,.55,'#ffe6a8');put('gw',im)
# ---------------------------------------------------------------- books
BC=['#4a1c18','#22301f','#1c2838','#5a4020','#38203a','#2a2420','#6a4a2a','#3a2416','#1a3434','#6a2a1c','#7a6844','#403c38']
def spines(n,seed,W=330,H=84):
    r=random.Random(seed);im,d=new(W,H,'#100a06');x=0
    while x<W-3:
        w=min(r.choice([7,9,11,13,16]),W-x);h=r.uniform(.70,.98)*H;c=mix(r.choice(BC),r.choice(['#ffffff','#000000']),r.uniform(0,.16));R(d,x+.4,H-h,x+w-.4,H,c);R(d,x+.4,H-h,x+1.6,H,mix(c,'#000000',.45));R(d,x+w*.38,H-h,x+w*.55,H,mix(c,'#ffffff',.13));g=r.choice([GD,GDl,'#d8c8a0',None,GD]);
        if g:
            for t in r.sample([.10,.16,.30,.70,.84,.90],3):R(d,x+1,H-h*(1-t)-.6,x+w-1,H-h*(1-t)+.6,g)
            if w>8:lab=mix(c,'#000000',.4) if r.random()<.6 else '#7a2018';R(d,x+1.4,H-h*.66,x+w-1.4,H-h*.44,lab);[R(d,x+w*.28,H-h*.63+i*2.8,x+w*.72,H-h*.63+i*2.8+1.1,g) for i in range(int(h*.18/2.8))]
        if r.random()<.07:x+=r.uniform(3,9)
        x+=w
    put(n,im)
for i in range(6):spines(f'bs{i}',60+i)
TT=[('The Lamplighter\'s Almanac','moon'),('On Fog','fog'),('A Short History of Doors','door'),('Cats of the Upper Town','cat'),('Letters to the North Wind','star'),('How to Repair a Moon','moon'),('The Tidekeeper','star'),('Maps of Places That Moved','door')]
for i,(t,k) in enumerate(TT):
    c=BC[(i*5+2)%12];im,d=new(100,140,mix(c,'#ffffff',.06),mix(c,'#000000',.2));orn(d,5,5,95,135,GD,1.6,8);w=t.split();L=[];s=''
    for q in w:
        if len(s+q)>11 and s:L.append(s);s=q
        else:s=(s+' '+q).strip()
    L.append(s);[fitT(d,50,26+j*16,q,'ef',15,GDl,80) for j,q in enumerate(L)];y=104
    if k=='moon':moon(d,50,y,15,GD,mix(c,'#000000',.15))
    elif k=='cat':E(d,50,y+8,11,14,GD);E(d,50,y-10,8,7.5,GD);[poly(d,[(50+q*7,y-12),(50+q*6.5,y-23),(50+q*1,y-16)],GD) for q in(-1,1)]
    elif k=='door':R(d,38,y-14,62,y+20,GD,6);R(d,41,y-11,59,y+20,mix(c,'#000000',.3),5);E(d,55,y+5,1.6,1.6,GD)
    elif k=='star':star(d,50,y,17,GD,8,.45)
    else:[R(d,24,y-12+j*8,76-j%2*14,y-9.5+j*8,GD) for j in range(4)]
    put(f'bc{i}',noise(im,3,i))
im,d=new(200,130,'#e8dcc0','#dccda8');R(d,99,0,101,130,'#b8a888');[(T(d,x+10,16,'Of Fog','es',11,'#4a3420','lm') if x<50 else None,[R(d,x+10,28+i*7.4,x+(90 if i%5<4 else 60),29.6+i*7.4,'#8a7858') for i in range(12)]) for x in(0,100)];put('page',noise(im,3,1))
# ---------------------------------------------------------------- pictures, maps, clocks, rugs, paper on the wall
im,d=new(300,220,'#dcc898','#cdb680');r=random.Random(8);orn(d,6,6,294,214,'#6a4a24',2,12);T(d,150,28,'The Town of Aldenmoor','eb',23,'#4a2c14');T(d,150,48,'as it stood, or was said to stand','ei',12,'#6a4a28')
[(lambda P_:d.line([(a*Q,b*Q) for a,b in P_],fill=hx('#7a5a30'),width=int(w*Q),joint='curve'))(P0) for P0,w in(([(150,205),(148,180),(130,160),(110,140),(125,118),(150,112),(180,108),(198,88),(180,70),(140,66),(104,72)],3.4),([(150,180),(178,172),(188,150),(182,122)],2),([(125,118),(98,106),(92,84),(104,72)],2),([(198,88),(226,92),(252,104)],2))]
for i in range(120):x,y=r.uniform(24,276),r.uniform(60,204);s=r.uniform(3,6);d.polygon([(x*Q,(y-s)*Q),((x+s)*Q,y*Q),((x+s)*Q,(y+s)*Q),((x-s)*Q,(y+s)*Q),((x-s)*Q,y*Q)],outline=hx('#8a6a3c'))
E(d,254,104,12,8,None,'#7a5a30',1.6);star(d,44,186,15,'#6a4a24',8,.3);T(d,44,164,'N','ec',11,'#6a4a24');put('map',noise(im,4,5))
def paint(n,seed,k):
    r=random.Random(seed);H=150;W=190 if k!='port' else 120;im,d=new(W,H,'#5a6a70','#b89a68')
    if k=='sea':R(d,0,90,W,H,'#2c4448');[d.line([(x*Q,(94+i*7)*Q),((x+30)*Q,(94+i*7)*Q)],fill=hx('#6a8488'),width=int(1.6*Q)) for i in range(8) for x in range(-10+i*9%30,W,48)];poly(d,[(80,100),(130,100),(120,112),(88,112)],'#2a1c14');poly(d,[(104,98),(104,44),(134,90)],'#d8c8a0');poly(d,[(100,98),(100,52),(76,90)],'#c4b48c')
    if k=='hill':[poly(d,[(-5,H),(-5,h0)]+[(x,h0+math.sin(x*.03+i)*12) for x in range(0,W+20,10)]+[(W+5,H)],c) for i,(h0,c) in enumerate(((70,'#5a6a68'),(88,'#46543e'),(112,'#333c24')))];R(d,120,58,134,86,'#2a2620');poly(d,[(118,58),(136,58),(127,40)],'#2a2620')
    if k=='port':
        im,d=new(W,H,'#2a1c14','#140c08');E(d,60,58,22,27,'#d0a078');poly(d,[(12,150),(18,106),(44,88),(76,88),(102,106),(108,150)],['#1c2a24','#38181a','#20242e'][seed%3]);poly(d,[(48,88),(72,88),(60,110)],'#d8d0bc');E(d,60,36,25,17,['#c8c0b4','#3a2214','#6a3a1a'][seed%3]);[E(d,60+q*9,58,2.2,1.8,'#1c120c') for q in(-1,1)];d.line([(52*Q,72*Q),(68*Q,72*Q)],fill=hx('#8a4a3a'),width=2*Q);poly(d,[(59,58),(64,68),(58,68)],'#b88860')
        if seed%3==0:poly(d,[(44,70),(76,70),(70,98),(60,104),(50,98)],'#c8c0b4')
    im=im.filter(ImageFilter.GaussianBlur(1.5*Q));put(n,noise(im,3.5,seed,3))
paint('pt0',1,'sea');paint('pt1',2,'hill');paint('pt2',3,'port');paint('pt3',4,'port');paint('pt4',5,'port');paint('pt5',8,'hill')
def dial(n,bg,fg,h=12,rad=64,seed=0):
    im,d=new(136,136,bg);E(d,68,68,rad,rad,mix(bg,'#ffffff',.14),fg,3);E(d,68,68,rad-18,rad-18,None,fg,1);L=RM[:h];[T(d,68+math.sin((k+1)*2*pi_/h)*(rad-10),68-math.cos((k+1)*2*pi_/h)*(rad-10),L[k],'ec',12,fg) for k in range(h)];[d.line([((68+math.sin(a)*(rad-20))*Q,(68-math.cos(a)*(rad-20))*Q),((68+math.sin(a)*(rad-23))*Q,(68-math.cos(a)*(rad-23))*Q)],fill=hx(fg),width=Q) for a in np.arange(0,6.28,6.2832/60)];a=seed*1.7;b=seed*.9+1;d.line([(68*Q,68*Q),((68+math.sin(a)*24)*Q,(68-math.cos(a)*24)*Q)],fill=hx(fg),width=int(4.6*Q));d.line([(68*Q,68*Q),((68+math.sin(b)*42)*Q,(68-math.cos(b)*42)*Q)],fill=hx(fg),width=int(2.8*Q));E(d,68,68,5,5,fg);put(n,im)
dial('ck0','#e8dfc8','#1c1814',12,64,1);dial('ck1','#d8c08a','#2a1a10',13,64,3);dial('ck2','#141a20','#d8c8a0',12,64,5);dial('ck3','#f0e8d8','#3a2418',12,64,8);dial('ckT','#e0dccc','#1a1a1e',12,64,0)
def rug(n,a,b,c,W=240,H=160):
    im,d=new(W,H,a);[R(d,q,q,W-q,H-q,None,0,k,w) for q,k,w in((5,b,3),(12,c,5),(20,b,2))];r=random.Random(len(n)+ord(a[1]));
    for x in range(30,W-24,18):[star(d,x,y,6,[b,c][(x//18+y)%2],4,.45) for y in(28,H-28)]
    for q in(1,.72,.44):poly(d,[(W/2,H/2-44*q),(W/2+74*q,H/2),(W/2,H/2+44*q),(W/2-74*q,H/2)],[b,a,c][int(q*3)%3]);
    [star(d,W/2+x,H/2+y,9,b,8,.5) for x,y in((0,0),(-74,-28),(74,-28),(-74,28),(74,28))];put(n,noise(im,9,3,2))
rug('rg0','#5a1a18','#c8a468','#1c2434');rug('rg1','#1e2e2a','#b89a5a','#6a2a1c')
def damask(n,a,b):
    im,d=new(128,128,a)
    for ox,oy in((32,32),(96,96)):
        for sx in(-1,1):poly(d,[(ox,oy-30),(ox+sx*16,oy-12),(ox+sx*8,oy-2),(ox+sx*18,oy+10),(ox+sx*6,oy+16),(ox,oy+30)],b);E(d,ox+sx*20,oy-22,4,7,b);E(d,ox+sx*22,oy+22,5,4,b)
        E(d,ox,oy-4,4,8,a)
    put(n,noise(im,3,2))
damask('dm0','#4a1e1c','#5c2a24');damask('dm1','#22342e','#2c4238');damask('dm2','#3c3424','#4a4230')
# ---------------------------------------------------------------- boards and notices
im,d=new(190,270,'#1c211f','#141816');R(d,0,0,190,270,None,0,'#5a3c20',7);T(d,95,34,'Today','eb',30,'#f0e8d8')
for i,(a,b) in enumerate((('Pot of tea','4.2'),('Hot chocolate','5.0'),('Warm cider','4.8'),('Scone & cream','3.6'),('Beef & ale pie','7.5'))):T(d,20,72+i*32,a,'ei',21,'#f4ecdc','lm');T(d,172,72+i*32,b,'ef',19,'#f0c48a','rm')
T(d,95,246,'the kettle is always on','ei',15,'#b8c0b8');put('mn',noise(im,7,2,2))
im,d=new(170,240,'#e6d8b4','#d8c698');T(d,85,30,'LANTERN PARK','ek',17,'#1c1814');T(d,85,52,'every day at two o\'clock','ei',14,'#5a3a1c');R(d,14,66,156,68,'#1c1814');T(d,85,92,'ALDENMOOR','ek',22,'#b8701a');T(d,85,114,'LANTERNS','ek',22,'#b8701a');T(d,85,136,'versus','ei',15,'#1c1814');T(d,85,162,'ALL COMERS','ek',21,'#24303c');R(d,14,182,156,184,'#1c1814');T(d,85,204,'Terrace 2,500','es',18,'#1c1814');T(d,85,224,'Kindly stay off the grass','ei',13,'#8a2a1c');put('po0',noise(im,6,4,2))
im,d=new(150,200,'#efe6d0');T(d,75,30,'LOST','ek',32,'#1c1814');E(d,75,104,26,30,'#15120f');E(d,75,72,20,18,'#15120f');[poly(d,[(75+q*18,68),(75+q*17,44),(75+q*3,57)],'#15120f') for q in(-1,1)];[E(d,75+q*8,71,4,3.4,'#e8c040') for q in(-1,1)];T(d,75,154,'one black cat','ei',18,'#1c1814');T(d,75,176,'answers to nothing','ei',14,'#5a4a38');put('po1',noise(im,6,4,2))
im,d=new(150,200,'#2a2440','#141024');moon(d,75,70,30,'#f0dca0','#1e1932');[star(d,x,y,3.4,'#f0dca0',4,.3) for x,y in((24,30),(120,34),(34,100),(126,108),(100,130),(18,150))];T(d,75,152,'Lamplighters\' Ball','eb',19,'#f0dca0');T(d,75,176,'bring your own light','ei',13,'#c8bcd8');put('po2',noise(im,5,4,2))
im,d=new(120,60,'#efe6d0');T(d,60,22,'OPEN','ec',24,'#2a1c14');T(d,60,45,'mind the step','ei',14,'#5a4a38');put('op',im)
im,d=new(150,70,'#1c1a18');T(d,75,24,'Please ask before','ei',16,OWH);T(d,75,46,'waking the clocks','ei',16,OWH);put('nt',im)
for i,t in enumerate(('7','12','13','21','XIII','44')):im,d=new(44,34,'#b8924a','#8a6a30');T(d,22,17,t,'ec',20,'#1c140c');put(f'nm{i}',im)
# ---------------------------------------------------------------- the airfield
def sgn(n,w,t,sub,ar=0,bg='#20302a',c=OWH):
    im,d=new(w,60,bg,mix(bg,'#000000',.15));R(d,3,3,w-3,57,None,3,GD,1.4);x=(52 if ar==-1 else 18);fitT(d,x,24,t,'ec',24,c,w-90,'lm');T(d,x,46,sub,'zb',12,mix(c,bg,.25),'lm')
    if ar:q=26 if ar==-1 else w-28;poly(d,[(q-ar*10,18),(q+ar*12,30),(q-ar*10,42)],GDl)
    put(n,im)
sgn('e_pp',300,'Passports','入国審査');sgn('e_tw',320,'To the Town','町へ',1);sgn('e_dp',320,'Departures','出発',1);sgn('e_ci',300,'Tickets','チェックイン');sgn('e_gt',240,'Gate 1','搭乗口',1)
im,d=new(560,84,'#1a2824','#121c1a');orn(d,5,5,555,79,GD,1.8,10);T(d,280,34,'Aldenmoor Aerodrome','eb',40,GDl);T(d,280,67,'elev. 412 ft  ·  usually fog','es',16,OWH);put('e_nm',im)
im,d=new(230,300,'#dfe6e4','#b8c4c4');[poly(d,[(-5,300),(-5,y0)]+[(x,y0+math.sin(x*.05+i*2)*10) for x in range(0,240,8)]+[(235,300)],c) for i,(y0,c) in enumerate(((150,'#8a9aa0'),(190,'#5a6a70'),(232,'#38444a')))];[(R(d,x,y,x+w,y+80,'#2c363c'),poly(d,[(x-3,y),(x+w+3,y),(x+w/2,y-h)],'#2c363c')) for x,y,w,h in((60,150,16,50),(90,170,30,24),(130,140,14,66),(150,176,34,20))];[R(d,x,y,x+4,y+6,'#f2b458') for x,y in((66,166),(98,184),(110,190),(136,158),(160,190),(172,196))];T(d,115,34,'ALDENMOOR','ez',28,'#24303a');T(d,115,58,'come for the view, stay for the fog','ei',12.5,'#3a464c');put('e_po',noise(im,4,3,2))
for i in range(3):   # what stands outside: fog, and something in it
    im,d=new(200,240,'#c8d2d6','#8f9a9c');R(d,0,186,200,240,'#7d8886')
    if i<2:
        x=-40 if i else 60;C='#8b979c';poly(d,[(x-10,150),(x+30,136),(x+190,136),(x+215,150),(x+190,166),(x+20,166)],C);poly(d,[(x+150,138),(x+186,86),(x+206,86),(x+196,140)],C);poly(d,[(x+176,92),(x+222,88),(x+222,95),(x+180,100)],C);poly(d,[(x+60,158),(x+130,158),(x+165,176),(x+120,174)],'#7c888d');E(d,x+128,132,24,9,'#7c888d');[E(d,x+34+k*13,147,2.6,3.4,'#e8c890') for k in range(9)];[R(d,x+q,166,x+q+3,188,'#6d787c') for q in(24,112)]
    else:R(d,90,60,104,190,'#929ea2');R(d,78,44,116,66,'#8b979c');E(d,97,54,14,6,'#f0c880')
    [E(d,k*34+8,196+(k%2)*5,2.4,1.8,'#f2c070') for k in range(6)];put(f'fg{i}',im.filter(ImageFilter.GaussianBlur(3.2*Q)))
im,d=new(160,100,'#0e1a18','#0a1210');T(d,80,28,'CHECK-IN','ec',20,GDl);T(d,80,52,'チェックイン','zb',14,OWH);R(d,30,68,130,88,'#c9a24a',4);T(d,80,78,'TOUCH','ec',13,'#14201c');put('e_ck',im)
im,d=new(120,120,'#1a2824');[d.arc(((60-r_)*Q,(66-r_)*Q,(60+r_)*Q,(66+r_)*Q),205,335,fill=hx(GDl),width=4*Q) for r_ in(20,34,48)];poly(d,[(52,70),(68,70),(64,104),(56,104)],GDl);put('e_ic',im)
# ---------------------------------------------------------------- the football ground
def crest(d,x,y,s):poly(d,[(x-34*s,y-40*s),(x+34*s,y-40*s),(x+34*s,y+4*s),(x,y+46*s),(x-34*s,y+4*s)],'#14120f');poly(d,[(x-29*s,y-35*s),(x+29*s,y-35*s),(x+29*s,y+2*s),(x,y+39*s),(x-29*s,y+2*s)],'#e39a1e');[poly(d,[(x+q*s,y-35*s),(x+(q+9)*s,y-35*s),(x+(q+9)*s,y+(30-abs(q+4))*s),(x+q*s,y+(30-abs(q+4))*s)],'#14120f') for q in(-23,-4,14)];E(d,x,y-6*s,17*s,17*s,'#efe6d0','#14120f',2*s);poly(d,[(x-7*s,y-14*s),(x+7*s,y-14*s),(x+5*s,y+5*s),(x-5*s,y+5*s)],'#14120f');E(d,x,y-4*s,3*s,6*s,'#f2a92a')
im,d=new(620,90,'#14120f','#1f1b14');crest(d,56,45,.85);T(d,330,36,'LANTERN PARK','ek',50,'#eda52a');T(d,330,74,'home of Aldenmoor Lanterns F.C.  ·  est. 1874','es',18,OWH);crest(d,564,45,.85) if 0 else None;put('f_nm',aged(im,seed=4,am=.6))
im,d=new(140,150,'#efe6d0');crest(d,70,70,1.35);T(d,70,138,'LANTERNS','ek',14,'#14120f');put('f_cr',im)
for i,(t,bg,c,f) in enumerate((('OLD PARISH ALE','#5a1614','#f2dca0','ek'),('Moth & Candle Books','#1d2a26',GDl,'eb'),('GRIMLEY UMBRELLAS','#1a2c4a','#ffffff','ek'),('Wychburn Biscuits','#c8902a','#2a1408','ei'),('COALHOUSE STOVES','#1c1c1e','#e87a2a','ek'),('FERRY TO PORTBRAE  daily','#2a5a6a','#ffffff','ec'),('Hobb & Nettle','#2b3a18','#eee6b8','ei'),('PEAT & SMOKE  kippers','#3a2a24','#f0c48a','ec'))):im,d=new(330,52,bg);fitT(d,165,26,t,f,30,c,300);put(f'a{i}',im)
im,d=new(230,54,'#14120f');T(d,115,28,'TURNSTILES','ek',28,'#eda52a');put('f_tu',im)
im,d=new(180,54,'#14120f');T(d,90,28,'TICKETS','ek',27,'#eda52a');put('f_tk',im)
im,d=new(260,60,'#6a1c16','#4a100c');T(d,130,22,'HOT PIES','ek',27,'#ffe2a0');T(d,130,46,'tea · cider · scarves','ei',16,OWH);put('f_pi',im)
im,d=new(200,130,'#efe6d0');T(d,100,24,'ADMISSION','ek',21,'#14120f');[(T(d,14,54+i*24,a,'es',17,'#14120f','lm'),T(d,186,54+i*24,b,'ec',15,'#8a2a1c','rm')) for i,(a,b) in enumerate((('Terrace','2,500'),('Dogs & children','free'),('Pitch','never')))];put('f_ad',im)
im,d=new(240,40,'#e39a1e');[R(d,x,0,x+20,40,'#14120f') for x in range(0,240,40)];put('f_sc',im)
im,d=new(210,50,'#e8e4d8');T(d,105,16,'NO ENTRY TO THE FIELD OF PLAY','ec',11,'#a81c14');T(d,105,35,'ピッチに入らないでください','zb',12,'#1c1814');put('f_no',im)
if __name__=='__main__':pack('t',2048)
