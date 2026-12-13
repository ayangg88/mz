import os
f=os.listdir('/input')[0]
t=open('/input/'+f).read().split()
o='';i=1
while t[i:]:
 R,C=map(int,t[i:i+2]);i+=2;C+=2
 g='#'*C+'#'+'##'.join(t[i:i+R])+'#'+'#'*C;i+=R
 d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-C,x+C:
   if g[y]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=f'{d.get(g.index("E"),-1)}\n'
open('/output/'+f[:-3]+'.out','w').write(o)