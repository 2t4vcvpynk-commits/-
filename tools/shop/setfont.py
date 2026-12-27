import os
from fontTools.ttLib import TTFont
from fontTools import merge
F='../npm/f/'
def go(fs,o):
    t=[]
    for i,f in enumerate(fs):
        q=TTFont(f);q.flavor=None
        for tb in('GSUB','GPOS','GDEF','vhea','vmtx','VORG','BASE','DSIG','gasp','meta','kern'):
            if tb in q:del q[tb]
        q.save(f'shop/tmp/{i}.ttf');t.append(f'shop/tmp/{i}.ttf')
    if len(t)>1:
        try:merge.Merger().merge(t).save(f'shop/fonts/{o}.ttf')
        except Exception as e:print('merge',e);TTFont(t[0]).save(f'shop/fonts/{o}.ttf')
    else:TTFont(t[0]).save(f'shop/fonts/{o}.ttf')
    c=TTFont(f'shop/fonts/{o}.ttf').getBestCmap();print(o,len(c),[h for h in 'Aa1検搭乗券出国審査免税便名' if ord(h) not in c])
for w in(500,700,900):go([f'{F}noto/package/files/noto-sans-jp-japanese-{w}-normal.woff2',f'{F}noto/package/files/noto-sans-jp-latin-{w}-normal.woff2'],f'Noto{w}')
for w in(600,):go([f'{F}barlow/package/files/barlow-latin-{w}-normal.woff2'],f'Barlow{w}')
