import sys
from PIL import Image
K=sys.argv[1].split(',');S=[Image.open(f'ren/{k}.png').convert('RGB') for k in K];w,h=633,292;W=Image.new('RGB',(w*2,h*((len(K)+1)//2)))
for i,s in enumerate(S):W.paste(s.resize((w,h)),((i%2)*w,(i//2)*h))
W.save('ren/sheet.png')
