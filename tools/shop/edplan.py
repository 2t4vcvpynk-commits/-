from ednet import *;from shapely.geometry import Polygon,Point,LineString,MultiPoint;from shapely.ops import unary_union;from PIL import Image,ImageDraw
import numpy as np
def shp(q):
    if q[0]=='r':
        s,c=math.sin(q[3]),math.cos(q[3]);return Polygon([(q[1]+c*u+s*v,q[2]-s*u+c*v) for u,v in((-q[4],-q[5]),(q[4],-q[5]),(q[4],q[5]),(-q[4],q[5]))])
    _,x0,z0,y0,h0,x1,z1,y1,h1=q;return unary_union([Point(x0,z0).buffer(h0,12),Point(x1,z1).buffer(h1,12)]).union(MultiPoint(list(Point(x0,z0).buffer(h0,12).exterior.coords)+list(Point(x1,z1).buffer(h1,12).exterior.coords)).convex_hull)
if __name__=='__main__':
    U=unary_union([shp(q) for q in OUTS]);k=13;im=Image.new('RGB',(62*k,72*k),'#222');d=ImageDraw.Draw(im);f=lambda p:((p[0]+24)*k,(p[1]+36)*k)
    for G in(U.geoms if U.geom_type!='Polygon' else [U]):d.polygon([f(p) for p in G.exterior.coords],fill='#999');[d.polygon([f(p) for p in i.coords],fill='#444') for i in G.interiors]
    for q in NET:
        if q[0]=='s':d.polygon([f(p) for p in shp(q).exterior.coords],fill='#b87')
        if q[0]=='r':d.polygon([f(p) for p in shp(q).exterior.coords],outline='#fc6')
    for x in range(-22,36,4):
        for z in range(-34,36,3):
            if depth(x,z)>0:d.text(f((x-.6,z-.4)),'%.1f'%gy(x,z),fill='#003')
    im.save('ren/plan.png');print(U.geom_type,U.area)
