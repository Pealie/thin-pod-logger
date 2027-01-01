from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from fem import fem
from contextlib import redirect_stdout
import csv
root=Path(__file__).resolve().parent
with (root/'replay.csv').open('w') as out, (root/'replay.txt').open('w') as log:
 w=csv.writer(out)
 w.writerow(['Side','Mesh spacing mm','Housing width mm','Grip C/A','Spread 0.05 C/A','Spread 0.10 C/A','Spread 0.25 C/A','Spread 0.50 C/A','Spread 1.0 C/A'])
 for h in [.20,.12,.08]:
  for width in ([2.49,2.54,2.59] if h==.12 else [2.54]):
   for side in ['left','right']:
    os.environ['SIDE']=side
    with redirect_stdout(log):
     print('Side',side,'width',width,'mesh',h)
     a=fem('A',h,width=width)
     c=fem('C',h,width=width)
    vals=[round(float(c[1,4]/a[1,4]),5)]+[round(float(v),5)for v in c[2:,2]/a[2:,2]]
    print(side,h,width,vals,flush=True)
    w.writerow([side,h,width]+vals)
    assert min(vals)>1
