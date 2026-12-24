from PIL import Image
import numpy as np,os
O='V/pk/';M=['day','dusk','night'];P=20.48
def cut(im,a,b,y0=0,y1=512):return im.crop((round(a*P),y0,round(b*P),y1))
for m in M:
    A=Image.open(f'V/line_stAW_{m}.png');E=Image.open(f'V/line_stAE_{m}.png')
    im={'aw':A,'ae':E}
    for k,L in (('u',[(100,143,23),(143,181,134),(77,100,177)]),('e',[(143,181,28),(77,143,134)])):
        S=Image.open(f'V/line_st{k.upper()}W_{m}.png');n=Image.new('RGBA',S.size,(0,0,0,0));n.paste(S.crop((0,512,4096,768)),(0,512))
        n.paste(cut(S,66,134),(round(66*P),0));n.paste(A.crop((0,768,4096,896)),(0,768));n.paste(cut(S,66,134,768,896),(round(66*P),768))
        for a,b,x in L:n.paste(cut(A,a,b),(round(x*P),0))
        im[k+'w']=n
    for k,i in im.items():i.save(f'{O}line_{k}_{m}.webp',quality=80,method=5,alpha_quality=70)
    for s in 'konbini konbini2 super salon boutique ramen stA stU stE'.split():
        Image.open(f'V/{s}_{m}.png').convert('RGB').save(f'{O}out_{s}_{m}.webp',quality=82,method=5)
        Image.open(f'V/{s}_{m}_g.png').convert('RGB').save(f'{O}gnd_{s}_{m}.webp',quality=76,method=5)
