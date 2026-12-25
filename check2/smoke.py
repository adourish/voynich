import time, numpy as np
from common import *
t=time.time()
B=manuscript("B")
P=Prepared(B)
print(len(P.tok), len(P.inl_l), len(P.le_l), time.time()-t)
t=time.time(); r=P.measure(50, 1); print({k:round(v,4) for k,v in r.items()}, time.time()-t)
tab,p0=space_table(B); fr=sign_freq(B); print('p0',p0, [ (SIGN_NAME[s],c) for s,c in fr.most_common(22)])
from make_compare_texts import read
lat=read("latin_1484_travel"); signs=[s for s,_ in fr.most_common(20)]
rng=np.random.default_rng(3)
for k in "abcd":
  t=time.time(); F=cipher_fake(k,lat,layout(B),tab,p0,signs,rng); Q=Prepared(F); r=Q.measure(50,2)
  print(k,len(Q.tok),{kk:round(v,4) for kk,v in r.items() if '_' not in kk}, round(time.time()-t,1))
  print('  ', ' '.join(''.join(SIGN_NAME[s] for s in w) for w in F[0][0].words))
F=selfcopy_fake(layout(B),tab,p0,fr,rng); Q=Prepared(F); print('e',{kk:round(v,4) for kk,v in Q.measure(50,2).items() if '_' not in kk})
print('  ', ' '.join(''.join(SIGN_NAME[s] for s in w) for w in F[0][1].words))
