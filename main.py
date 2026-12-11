import glob
from bisect import*
p=glob.glob('/input/*.in')[0]
d=[*map(int,open(p).read().split())]
i=1
o=[]
for _ in[0]*d[0]:
 n=d[i];i+=1
 s=[]
 for x in d[i:i+n]:
  j=bisect_left(s,x)
  s[j:j+1]=[x]
 i+=n
 o.append(str(len(s)))
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(o))
