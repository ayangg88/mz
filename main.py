import os
f=os.listdir('/input')[0]
t=open('/input/'+f).read().split()
o='';i=1
while t[i:]:
 r,c=map(int,t[i:i+2]);i+=2;c+=2
 g='#'*c+'#'+'##'.join(t[i:i+r])+'#'+'#'*c;i+=r
 d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-c,x+c:
   if g[y]>'#' and y not in d:d[y]=d[x]+1;q+=y,
 o+=f"{d.get(g.index('E'),-1)}\n"
open('/output/'+f[:-3]+'.out','w').write(o)