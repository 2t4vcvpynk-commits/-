import os
from fontTools.ttLib import TTFont
from fontTools import merge
F='../npm/f/';os.makedirs('sgn/fonts',exist_ok=True)
for k,o,w in(('zen-kaku-gothic-new','ZenKakuGothicNew-Bold',700),('zen-kaku-gothic-new','ZenKakuGothicNew-Black',900),('barlow','Barlow-SemiBold',600),('barlow-condensed','BarlowCondensed-Bold',700),('shippori-mincho','ShipporiMincho-ExtraBold',800),('zen-old-mincho','ZenOldMincho-Black',900),('kaisei-opti','KaiseiOpti-Bold',700),('dotgothic16','DotGothic16-Regular',400),('biz-udpgothic','BIZUDPGothic-Bold',700),('playfair-display','PlayfairDisplay%5Bwght%5D',600)):
    fs=[f'{F}{k}/package/files/{k}-{s}-{w}-normal.woff2' for s in('japanese','latin')];fs=[f for f in fs if os.path.exists(f)];t=[]
    for i,f in enumerate(fs):
        q=TTFont(f);q.flavor=None
        for tb in('GSUB','GPOS','GDEF','vhea','vmtx','VORG','BASE','DSIG','gasp','meta','kern'):
            if tb in q:del q[tb]
        q.save(f'shop/tmp/{i}.ttf');t.append(f'shop/tmp/{i}.ttf')
    out=f'sgn/fonts/{o}.ttf'
    try:merge.Merger().merge(t).save(out)
    except Exception as e:print(k,e);TTFont(t[0]).save(out)
    c=TTFont(out).getBestCmap();print(o,len(fs),len(c),[ch for ch in 'Aa1空港検査免税' if ord(ch) not in c])
