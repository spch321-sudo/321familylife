import json,os,re,copy
FA=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
SKIP={'ref','more','memT','v','mem','passages','w'}
def pack(w): return (w-1)//13+1
def load(src,w):
    return json.load(open('%s/%s-s%d.json'%(FA,src,pack(w))))[str(w)]
def walk(o,path=()):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in SKIP: continue
            yield from walk(v,path+(k,))
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,path+(i,))
    elif isinstance(o,str): yield path,o
def items(w):
    z=load('zh',w);e=load('en',w)
    a=list(walk(z));b=list(walk(e))
    assert [p for p,_ in a]==[p for p,_ in b],'path mismatch %d'%w
    return z,a,b
def setp(o,path,val):
    for k in path[:-1]: o=o[k]
    o[path[-1]]=val
