# picbin.py <webp> <block, e.g. 5x5> : a plain picture -> the same in the GPU's own format next to it (<name>.bin.gz, one level, bottom row first)
import sys,struct,gzip,numpy as np
from PIL import Image
from astc_encoder import ASTCConfig,ASTCContext,ASTCImage,ASTCProfile,ASTCSwizzle,ASTCType
f,blk=sys.argv[1:3];x,y=map(int,blk.split('x'));im=np.ascontiguousarray(np.asarray(Image.open(f).convert('RGBA'))[::-1]);h,w=im.shape[:2]
d=ASTCContext(ASTCConfig(ASTCProfile.LDR,x,y,1,98)).compress(ASTCImage(ASTCType.U8,w,h,1,im.tobytes()),ASTCSwizzle.from_str('RGBA'))
b=struct.pack('<6I',x,y,1,w,h,len(d))+d;open(f.rsplit('.',1)[0]+'.bin.gz','wb').write(gzip.compress(b,9,mtime=0));print(f,w,h,len(b))
