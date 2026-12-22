from PIL import Image,ImageFilter
import os
K='konbini super ramen izakaya yakiniku bar karaoke pachinko laundry sushi stairs bakery cafe books wine flower gallery select patis trattoria salon gym hospital police'.split()
A=Image.new('RGB',(2048,1728));H=os.path.dirname(os.path.abspath(__file__))
for i,k in enumerate(K):
    f=f'{H}/room/{k}.png'
    if not os.path.exists(f):print('missing',k);f=f'{H}/room/cafe.png' if os.path.exists(f'{H}/room/cafe.png') else f'{H}/room/bakery.png'
    A.paste(Image.open(f).convert('RGB').resize((512,288),Image.LANCZOS),(i%4*512,i//4*288))
A.save('/home/user/-/public/onope/town/rooms.webp',quality=84,method=6);print(os.path.getsize('/home/user/-/public/onope/town/rooms.webp')//1024,'KB');A.resize((1536,1296)).save(H+'/rooms.jpg')
