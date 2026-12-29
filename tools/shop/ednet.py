# Aldenmoor old town: where one can walk and how high it is. c = capsule x0 z0 y0 h0 x1 z1 y1 h1 (h half width), r = room cx cz ry hw hd y. Shared by the scene and the game (ednet.json)
import math,json
def ln(P,kind='c'):return [[kind,*P[i],*P[i+1]] for i in range(len(P)-1)]   # points x z y h
MAIN=[(0,32.2,0,3.0),(0,26,.25,3.0),(0,20,1.5,2.4),(-1.5,14.5,2.7,2.2),(-6.5,11,3.9,2.1),(-9,5.5,5.0,2.0),(-6.8,0,5.8,2.1),(-3.4,-2.8,6.0,2.5)]
UP=[(4.2,-7.2,6.0,2.4),(9.5,-10.5,7.2,1.9),(13.0,-15.0,8.5,1.9),(13.2,-20.5,9.8,1.9),(10.0,-25.5,11.0,1.9),(4.5,-28.0,12.1,1.9),(-1.5,-28.5,12.9,2.1),(-5.2,-28.3,13.2,2.8)]
SQ=[['c',.2,-5.0,6.0,5.4,.8,-5.0,6.0,5.4]];TER=[['c',-6,-28.0,13.2,3.5,-12.2,-27.4,13.2,3.5]]
EAST=[(1.5,19.6,1.55,1.05),(7.2,18.2,1.95,1.05),(10.6,14.6,2.1,2.7)];EST=[(11.2,11.4,2.2,1.0),(10.7,3.2,6.0,1.0)];ES2=[(10.7,3.2,6.0,1.0),(9.0,-.2,6.0,1.15),(4.5,-2.6,6.0,1.3)]
WST=[(-4.4,-6.4,6.0,1.15),(-9.4,-9.0,8.5,1.15)];WS2=[(-9.4,-9.0,8.5,1.2),(-12.6,-11.4,8.8,1.7)];WST3=[(-13.0,-12.6,8.8,1.1),(-13.4,-17.2,11.0,1.1)];WS4=[(-13.4,-17.2,11.0,1.15),(-13.4,-18.9,11.1,1.45)];WST5=[(-13.3,-19.8,11.1,1.1),(-12.4,-24.3,13.2,1.1)]
CAT=[(-9.6,5.4,5.05,.95),(-12.4,5.9,5.15,.95),(-15.3,4.4,5.3,1.75)];CST=[(-15.8,2.9,5.3,.9),(-14.0,-9.4,8.7,.9)];CS2=[(-14.0,-9.4,8.7,.9),(-12.6,-11.4,8.8,1.4)]
LANE=[(13.2,-20.5,9.8,1.7),(18.5,-22.0,10.1,1.6),(24.5,-21.0,10.0,1.7),(30.5,-17.8,9.6,1.7)];POC=[['c',8.3,-22.2,10.75,2.2,8.9,-22.7,10.75,2.2]]
def room(cx,cz,ry,hw,hd,y,dx,dy0,hdoor=.62,dist=.9):
    """a room whose front wall centre is at (cx,cz), looking along ry; the door is dx along the front"""
    s,c=math.sin(ry),math.cos(ry);W=lambda u,v:(cx+c*u+s*v,cz-s*u+c*v);a=W(dx,.75);b=W(dx,-.75);m=W(0,-hd-.12)
    return dict(front=(cx,cz,ry),hw=hw,hd=hd,y=y,dx=dx,S=[['r',m[0],m[1],ry,hw,hd,y],['c',a[0],a[1],dy0,hdoor,b[0],b[1],y,hdoor]])
# bookshop on the bend, looking back down the street; antiques in the east court; tea room above the little landing
_a=math.atan2(-.573,.819);BK=room(-3.0,10.45,_a,2.6,2.7,3.55,-1.75,3.42);AN=room(13.45,14.6,-math.pi/2,2.2,2.3,2.2,1.2,2.1);_b=math.atan2(.62,-.78);CF=room(6.75,-20.25,math.atan2(.64,-.77),2.5,2.3,10.85,-1.5,10.75)
SHOPS=dict(bk=BK,an=AN,cf=CF)
def _w(S,u,v):x,z,r=S['front'];s,c=math.sin(r),math.cos(r);return x+c*u+s*v,z-s*u+c*v
_a,_b=_w(CF,-2.0,1.0),_w(CF,2.0,1.1);POC.append(['c',*_a,10.75,1.0,*_b,10.75,1.0])
OUTS=ln(MAIN)+SQ+ln(UP)+TER+ln(EAST)+ln(EST,'s')+ln(ES2)+ln(WST,'s')+ln(WS2)+ln(WST3,'s')+ln(WS4)+ln(WST5,'s')+ln(CAT)+ln(CST,'s')+ln(CS2)+ln(LANE)+POC
NET=OUTS+sum((s['S'] for s in SHOPS.values()),[])
def dep(q,x,z):
    if q[0]=='r':
        s,c=math.sin(q[3]),math.cos(q[3]);dx,dz=x-q[1],z-q[2];u,v=c*dx-s*dz,s*dx+c*dz;return min(q[4]-abs(u),q[5]-abs(v)),q[6]
    _,x0,z0,y0,h0,x1,z1,y1,h1=q;ux,uz=x1-x0,z1-z0;t=max(0,min(1,((x-x0)*ux+(z-z0)*uz)/(ux*ux+uz*uz)));return h0+(h1-h0)*t-math.hypot(x-x0-ux*t,z-z0-uz*t),y0+(y1-y0)*t
def gy(x,z,N=None):
    W=Y=0;b=-99;by=0
    for q in N or NET:
        d,y=dep(q,x,z)
        if d>b:b=d;by=y
        if d>-.3:w=(d+.3)**2;W+=w;Y+=w*y
    return Y/W if W>0 else by
def depth(x,z,N=None):return max(dep(q,x,z)[0] for q in N or NET)
