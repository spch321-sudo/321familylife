import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fam_lib import *
w=int(sys.argv[1]); z,a,b=items(w)
os.makedirs('wk',exist_ok=True)
with open('wk/%d.src.txt'%w,'w',encoding='utf8') as f:
    for i,((p,zs),(_,es)) in enumerate(zip(a,b)):
        f.write('%d\t%s\t%s\n'%(i,zs.replace('\n','⏎'),es.replace('\n','⏎')))
print(w,len(a))
