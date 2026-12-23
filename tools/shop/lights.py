import json,os
from lib import SH,D,pi
L=[]
def area(p,w,h,e,c=(1,1,1),d=(0,-1,0),k=0,s=pi):L.append(dict(t='a',p=p,w=w,h=h,e=e,c=c,d=d,k=k,s=s))
def point(p,r,e,c=(1,1,1),k=0):L.append(dict(t='p',p=p,r=r,e=e,c=c,k=k))
def save():os.makedirs(D+'w/'+SH,exist_ok=True);json.dump(L,open(D+'w/'+SH+'/lights.json','w'))
