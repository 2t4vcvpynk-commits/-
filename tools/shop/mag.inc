# ---------------- magazines, cigarettes, ices, household
r=random.Random(77)
for i,(t,a,b) in enumerate([('みなと散歩','#58a8d8','#f4f0e0'),('車と旅','#1c1c20','#8a8a90'),('CUTE','#f8a8c0','#fff0f4'),('週刊みなと','#f4e020','#e83020'),('釣り日和','#1c6a98','#a8d8e8'),('男の台所','#5a2c14','#c89a58'),('MODE','#e8e4e0','#b8b0a8'),('ねこ通信','#f0d8b0','#c89048'),('月刊ゲーム','#2c1c5a','#8a4ad8'),('山と空','#7ab8e0','#f0f4f0'),('住まい','#d8e0c8','#7a9a6a'),('競馬みなと','#1c5a2c','#c8d8a0')]):
    w,h=138,184;im,d=new(w,h,a,b);
    if i in(0,9,4):d.polygon([(0,150*Q),(40*Q,96*Q),(74*Q,132*Q),(104*Q,86*Q),(w*Q,128*Q),(w*Q,h*Q),(0,h*Q)],fill=hx(['#3a7a48','#1c4a68','#4a6a5a'][[0,4,9].index(i)]));E(d,104,62,14,14,'#fff8d8')
    elif i in(1,11):d.rounded_rectangle((18*Q,104*Q,122*Q,140*Q),14*Q,fill=hx('#c8241c' if i==1 else '#6a3a1c'));d.rounded_rectangle((40*Q,86*Q,100*Q,116*Q),12*Q,fill=hx('#28303a'));E(d,42,140,11,11,'#101010');E(d,98,140,11,11,'#101010')
    elif i in(5,):[lump(im,70+r.uniform(-34,34),112+r.uniform(-20,24),16,11,r.choice(['#b86a2c','#e8b040','#5a8a2c','#d84a28']),r.uniform(0,3),.1,j) for j in range(16)]
    elif i==7:lump(im,70,118,34,28,'#c88038',0,.06,1,.2,.6,.03);d.polygon([(42*Q,102*Q),(46*Q,74*Q),(64*Q,92*Q)],fill=hx('#b87030'));d.polygon([(98*Q,102*Q),(94*Q,74*Q),(76*Q,92*Q)],fill=hx('#b87030'));E(d,57,114,5,6,INK);E(d,83,114,5,6,INK);E(d,70,124,3,2,'#e87a7a')
    elif i==10:R(d,24,92,116,150,WH);d.polygon([(16*Q,94*Q),(70*Q,58*Q),(124*Q,94*Q)],fill=hx('#a85a3a'));[R(d,x,106,x+18,128,'#8ac0d8') for x in(34,62,90)]
    else:
        for j in range(9):x,y,s=r.uniform(10,120),r.uniform(56,160),r.uniform(10,30);d.polygon([(x*Q,(y-s)*Q),((x+s)*Q,y*Q),(x*Q,(y+s)*Q),((x-s)*Q,y*Q)],fill=hx(r.choice([a,b,WH,'#1c1c1c','#e8304c'])))
    fitT(d,69,26,t,'dela' if i%2 else 'anti',44,WH if sum(hx(a))<480 else INK,126,o=1.2,oc=INK if sum(hx(a))<480 else WH);
    for j,(s,y) in enumerate(zip(r.sample(['特集 春の新店','別冊付録つき','保存版100選','読者プレゼント','今月の主役','達人に聞く','大人の休日','徹底比較','最新情報'],3),(58,164,176))):fitT(d,8 if j%2 else 130,y,s,'maru',11,'#ffe840' if sum(hx(a))<480 else RED,110,'lm' if j%2 else 'rm',.8,INK if sum(hx(a))<480 else WH)
    put(f'mag{i}',im)
