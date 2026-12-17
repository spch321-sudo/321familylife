import sys,os,re,json,copy
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fam_lib import *
B=os.environ.get('BIBLE','/home/claude/spch321-sudo/bible')
NK={'ko':'ko','ja':'ja','id':'idn','ceb':'cbn'}
def books(l):
    s=open('%s/lang-%s.js'%(B,l),encoding='utf8').read()
    m=re.search(r'P\.books = (\{.*?\});\n',s,re.S) or re.search(r'P\.books = (\{.*?\})\s*;',s,re.S)
    d=json.loads(m.group(1)); return {k:v[NK[l]] for k,v in d.items()}
_BK={}
def bk(l):
    if l not in _BK:
        t={}
        for part in ['law','hist','poet','proph','nt']: t.update(json.load(open('%s/bible.%s.%s.json'%(B,l,part))))
        _BK[l]=t
    return _BK[l]
_VC={}
def vs(l,book,ch):
    k=(l,book,ch)
    if k in _VC: return _VC[k]
    out={};cur=None
    for para in bk(l)[book][ch-1]:
        i=1 if (para and isinstance(para[0],str)) else 0
        while i+1<len(para):
            n,t=para[i],para[i+1]
            if isinstance(n,int) and isinstance(t,str):
                if n>0: cur=n
                if cur is not None and (n>0 or para[0]!='d'): out.setdefault(cur,[]).append(t)
                i+=2
            else: i+=1
    _VC[k]={n:('' if l=='ja' else ' ').join(x.strip() for x in t) for n,t in out.items()}
    return _VC[k]
def key(b):
    k=b.replace(' ','')
    return 'Psalms' if k=='Psalm' else k
BKRE=re.compile(r'((?:[123] )?[A-Z][a-z]+) (?=\d)')
def locref(l,ref):
    bn=books(l)
    return BKRE.sub(lambda m: bn[key(m.group(1))]+' ',ref)
warn=[]
def verse_text(l,ref,n):
    m=re.match(r'^((?:[123] )?[A-Z][a-z]+) (\d+):',ref)
    b,c=key(m.group(1)),int(m.group(2))
    t=vs(l,b,c).get(n)
    if t is None: warn.append((l,ref,n))
    return t or ''
def mem_text(l,ref):
    m=re.match(r'^((?:[123] )?[A-Z][a-z]+) (\d+):(\d+)(?:[–-](\d+))?$',ref)
    b,c,v1=key(m.group(1)),int(m.group(2)),int(m.group(3)); v2=int(m.group(4) or v1)
    d=vs(l,b,c); 
    for n in range(v1,v2+1):
        if n not in d: warn.append((l,ref,n))
    return ('' if l=='ja' else ' ').join(d.get(n,'') for n in range(v1,v2+1)).strip()
def assemble(w,l,out_dir=None,zsrc=None):
    z,a,_=items(w); en=load('en',w)
    tr={}
    for ln in open('%s/wk/%s/%d.txt'%(os.path.dirname(os.path.abspath(__file__)),l,w),encoding='utf8').read().split('\n'):
        if not ln.strip(): continue
        i,t=ln.split('\t',1); tr[int(i)]=t.replace('⏎','\n')
    assert sorted(tr)==list(range(len(a))),(l,w,'index mismatch',len(tr),len(a))
    o=copy.deepcopy(z)
    for i,(p,_) in enumerate(a): setp(o,p,tr[i])
    o['mem']['ref']=locref(l,en['mem']['ref'])
    o['mem']['t']=mem_text(l,en['mem']['ref'])
    if 'memT' in o: o['memT']=o['mem']['t']
    for ls,le in zip(o['lessons'],en['lessons']):
        ls['more']=locref(l,le['more'])
        for ps,pe in zip(ls['passages'],le['passages']):
            ps['ref']=locref(l,pe['ref'])
            ps['v']=[[n,verse_text(l,pe['ref'],n)] for n,_ in ps['v']]
    return o
if __name__=='__main__':
    w=int(sys.argv[1]); 
    for l in (sys.argv[2:] or ['ja','id','ceb']):
        o=assemble(w,l)
        fn='%s/%s-s%d.json'%(FA,l,pack(w))
        d=json.load(open(fn)) if os.path.exists(fn) else {}
        d[str(w)]=o
        json.dump(d,open(fn,'w'),ensure_ascii=False,separators=(',',':'))
        print(l,w,'ok')
    if warn: print('WARN missing verses:',warn)
