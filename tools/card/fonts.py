# cuts each display face into pages of 256 code points: only the pages a name needs are ever loaded
import os,sys,io
sys.path.insert(0,'npm/ftlib')
from fontTools.ttLib import TTFont
from fontTools import subset
B='npm/f/';O=sys.argv[1]
def one(a):
    k,f,w=a;tot=0;pg=[]
    J=B+f+'/package/files/'+f+'-%s-'+w+'-normal.woff2'
    done=set()
    for part in('latin','japanese'):
        c=set(TTFont(J%part).getBestCmap())
        for hi in sorted({x>>8 for x in c}):
            if part=='latin' and hi: continue
            if hi in done or (hi>0x9f and hi!=0xff) or (hi==0 and part=='japanese' and 0 in done):continue
            u=[x for x in c if x>>8==hi]
            if not u:continue
            o=subset.Options();o.flavor='woff2';o.layout_features=['vert','vrt2'];o.hinting=False;o.drop_tables+=['GSUB'] if False else [];o.notdef_outline=False
            t=subset.load_font(J%part,o);s=subset.Subsetter(o);s.populate(unicodes=u);s.subset(t)
            p=f'{O}/{k}_{hi:02x}.woff2';subset.save_font(t,p,o);tot+=os.path.getsize(p);pg.append(hi);done.add(hi)
    return k,len(pg),tot//1024
from multiprocessing import Pool
os.makedirs(O,exist_ok=True)
for r in Pool(2).imap_unordered(one,[('dela','dela-gothic-one','400'),('regg','reggae-one','400'),('ramp','rampart-one','400'),('yuji','yuji-boku','400'),('minc','shippori-mincho-b1','800'),('dot','dotgothic16','400')]):print(r,flush=True)
