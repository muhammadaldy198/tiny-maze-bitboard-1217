import os
i=os.listdir('/input')[0];t=open('/input/'+i).read().split();o=open('/output/'+i[:-2]+'out','w');k=1
for _ in range(int(t[0])):
 R,C=map(int,t[k:k+2]);g=''.join(t[k+2:k+2+R]);k+=2+R
 W=sum(1<<j for j,ch in enumerate(g)if ch=='#');E=1<<g.find('E')
 L=sum(1<<r*C for r in range(R));seen=f=1<<g.find('S');d=0
 while f and not f&E:
  f=((f&~(L<<C-1))<<1|(f&~L)>>1|f<<C|f>>C)&~W&~seen&(1<<R*C)-1;seen|=f;d+=1
 print(d if f&E else-1,file=o)
