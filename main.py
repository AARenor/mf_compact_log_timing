import os,re
f,=os.listdir( '/input')
e=sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+f).read())))
open('/output/'+f[:-2]+'out','w').write(str(e))