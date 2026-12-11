from glob import*
from bisect import*
i,=glob('/input/*');o=[]
for s in open(i).readlines()[2::2]:
 d=[]
 for x in map(int,s.split()):j=bisect_left(d,x);d[j:j+1]=x,
 o+=len(d),
open('/output/'+i[7:-2]+'out','w').write('\n'.join(map(str,o)))
