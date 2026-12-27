import re,sys
from fontTools.ttLib import TTFont
from fontTools import subset
T='/home/user/-/public/onope/tex/'
old=set(TTFont(T+'dela.woff2').getBestCmap());new=set(map(ord,'自分背景文字引き継ぎ編集画像で保存完成おまかせコピー復元送る人のカード閉じる'))
o=subset.Options();o.flavor='woff2';o.hinting=False;o.notdef_outline=True;o.layout_features=['vert','vrt2','kern','palt']
J='../npm/f/dela-gothic-one/package/files/dela-gothic-one-%s-400-normal.woff2'
c=set(TTFont(J%'japanese').getBestCmap());print('missing',''.join(chr(x) for x in (old|new)-c))
t=subset.load_font(J%'japanese',o);s=subset.Subsetter(o);s.populate(unicodes=(old|new)&c);s.subset(t);subset.save_font(t,'dela2.woff2',o)
