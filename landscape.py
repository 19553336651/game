from PIL import Image,ImageDraw,ImageColor
import numpy as np,random as r
from pathlib import Path
Path('public').mkdir(exist_ok=True)
r.seed(41)
def poly(p,c): d.polygon(p,c)
def line(p,c,w=2):d.line(p,c,w)
def pine(x,y,h,c):
 w=h*.19
 line([(x,y),(x,y-h*.65)],c,max(1,int(h*.028)))
 for i in range(13):
  a=(i+2)/15
  b=y-h+h*a*.9
  for s in [-1,1]:
   t=w*a*s*r.uniform(.65,1.2)
   poly([(x,b-h*(.14+.12*a)),(x+t,b),(x+t*.55,b-h*.03),(x+t*.83,b+h*.025),(x,b)],c)
def ridge(points,c,rough=15,trees=0):
 seq=[]
 for (x,y),(u,v) in zip(points,points[1:]):
  noise=0
  for i in range(x,u,3):
   noise=noise*.91+r.uniform(-rough,rough)*.35
   j=y+(v-y)*(i-x)/(u-x)+noise
   seq.append((i,j))
   if trees and r.random()<.55:pine(i,j+4,trees*r.uniform(.15,1),c)
 poly(seq+[(W+5,H),(-5,H)],c)
def house(x,y,s):
 def p(a,c):poly([(x+i*s,y+j*s) for i,j in a],c)
 p([(-50,0),(-50,-35),(-28,-60),(50,-35),(50,0)],'#a64f30')
 p([(-6,0),(-6,-35),(50,-35),(50,0)],'#59382c')
 p([(-60,-31),(-29,-70),(35,-70),(60,-31),(-5,-31),(-29,-59),(-51,-31)],'#233638')
 p([(19,-65),(19,-82),(28,-82),(28,-65)],'#233638')
 for i in [-41,-21,9,31]:p([(i,-24),(i+10,-24),(i+10,-10),(i,-10)],'#ffda83')
def birds(x,y):
 for i,j,s in [(0,0,18),(44,-27,13),(79,6,10),(-24,36,8),(105,-22,7)]:
  line([(x+i-s,y+j-s*.48),(x+i-s*.3,y+j-s*.29),(x+i,y+j),(x+i+s*.42,y+j-s*.6),(x+i+s,y+j-s*.8)],'#203d42',3)
def sun(x,y,a,c):d.ellipse((x-a,y-a,x+a,y+a),c)
def lake(y,c):
 d.rectangle((0,y,W,H),c)
 for i in range(W*2):
  x=r.randrange(W);a=r.randrange(y,H)
  line([(x,a),(x+r.randrange(5,110),a)],r.choice(['#fff1cb64','#ffffff42','#25586a20']),r.randrange(1,5))
for n in range(7):
 W,H=(3000,900) if not n else (1200,740)
 im=Image.new('RGB',(W,H))
 d=ImageDraw.Draw(im,'RGBA')
 a,b=[('#f8f5e9','#f9e7c8'),('#f8c179','#ffe7ad'),('#79b2c2','#fff6dc'),('#f39361','#ffe4a9'),('#d9e1dd','#faf2dc'),('#8ca39a','#ffdb95'),('#335373','#fea974')][n]
 for y in range(H):line([(0,y),(W,y)],tuple(int(i+(j-i)*y/H) for i,j in zip(ImageColor.getrgb(a),ImageColor.getrgb(b))))
 if n==0:
  sun(2180,247,131,'#ee803f')
  birds(1580,222)
  for x,y in [(2040,207),(2360,143),(1800,320),(2680,87),(1190,450)]:
   for i in range(25):
    t=r.gauss(0,80);z=r.gauss(0,9)
    d.ellipse((x+t-93,y+z-4,x+t+93,y+z+4),'#fff8df53')
  ridge([(0,525),(410,616),(990,560),(1410,452),(1540,457),(1750,343),(1840,377),(2080,287),(2310,383),(2650,258),(3010,330)],'#b5c6be')
  ridge([(0,578),(750,760),(1150,570),(1440,540),(1610,490),(1820,393),(1920,434),(2140,370),(2240,391),(2560,153),(2620,216),(2720,182),(3010,410)],'#729da0',21)
  for x,y,w in [(2560,150,170),(2720,180,94),(1820,392,70)]:
   poly([(x-w,y+w*.78),(x,y),(x+w*.55,y+w*.6),(x+18,y+35),(x+34,y+78),(x-10,y+38),(x-50,y+90),(x-36,y+54)],'#f9f0db')
  ridge([(0,525),(360,694),(1000,728),(1290,611),(1580,575),(1880,498),(2050,533),(2290,449),(2430,473),(2720,306),(3010,270)],'#477880',13,23)
  lake(635,'#92babc')
  for i in range(260):
   x=r.gauss(2010,90);y=r.randrange(637,900);line([(x,y),(x+r.randrange(10,95),y)],'#ffebafb0',3)
  ridge([(0,519),(370,722),(850,790),(1370,865),(1720,905),(1900,930),(2370,743),(2670,674),(3010,450)],'#295962',10,70)
  ridge([(0,657),(320,813),(900,910),(1900,950),(2320,764),(2690,762),(3010,605)],'#143c43',9,48)
  for i in range(110):
   x=r.choice([r.randrange(290),r.randrange(2630,3020)]);pine(x,950,r.uniform(230,710)*(1-min(x,3000-x)/570),'#11363b')
  for x in [2500,2550,2600,2200]:pine(x,823,r.randrange(130,290),'#153b3e')
  house(2380,761,1.56)
 elif n==2:
  sun(851,231,105,'#ffefc9');birds(335,188)
  ridge([(0,374),(220,428),(560,496),(1205,400)],'#548095')
  lake(446,'#33758a')
  ridge([(0,768),(370,704),(600,505),(940,454),(1205,520)],'#223f48')
  poly([(734,474),(762,218),(824,218),(858,474)],'#fff2d3')
  for y in [238,355]:poly([(754,y),(830,y),(837,y+40),(748,y+40)],'#c05334')
  d.rectangle((754,166,831,222),'#203744');d.rectangle((769,179,816,210),'#ffbc65')
  poly([(740,166),(793,122),(846,166)],'#a43e2b');house(911,475,1.2)
 else:
  sun(750,240,125,'#fff2c2');birds(410,160)
  for k,c in enumerate(['#bd8262','#965b42','#533e35','#282e29'] if n==1 else ['#a79789','#74747a','#405669','#1d3846']):
   ridge([(x,300+k*126+r.randint(-105,89)) for x in range(0,1301,130)],c,14,10+k*18)
  if n in [1,4,5]:
   for x in range(0,W,23):
    if x<380 or x>930:pine(x,751,r.randrange(230,690),'#172e2c')
   house(641,631,2.85)
  else:
   for x in range(790,1240,33):pine(x,790,r.randrange(90,420),'#182d39')
 arr=np.asarray(im).astype('int16')+np.random.default_rng(n).normal(0,7,(H,W,1))
 Image.fromarray(arr.clip(0,255).astype('uint8')).save(f'public/{n}.webp',quality=88)


