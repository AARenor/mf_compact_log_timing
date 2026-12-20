import os,re
f, = os.listdir('/input')
n=sum(map(int,re.findall(rb'took=(\d{1,30})ms',open('/input/'+f,'rb').read())))
print(n,file=open('/output/%sout'%f[:-2],'w'))
