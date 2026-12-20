import os,re
f, = os.listdir('/input')
n=re.findall(rb'took=(\d{1,30})ms',open('/input/'+f,'rb').read())
print(sum(map(int,n)),file=open('/output/'+f[:-2]+'out','w'))
