# Checks that every road in a probe's answers stays inside India. usage: python3 in_india.py /tmp/border.json  (from unclip.py; also reads the answers of ask.py)
import sys,json,math
def dec(s):
    o=[];i=0;v=[0,0]
    while i<len(s):
        for k in (0,1):
            n=0;h=0
            while True:
                c=ord(s[i])-63;i+=1;n|=(c&31)<<h;h+=5
                if c<32:break
            v[k]+=~(n>>1) if n&1 else n>>1
        o.append((v[0]/1e5,v[1]/1e5))
    return o
LAND=dec(open('/home/claude/plan-b/work/data/land.txt').read())
def inside(p):
    c=False;b=LAND[-1]
    for a in LAND:
        if (a[0]>p[0])!=(b[0]>p[0]) and p[1]<(b[1]-a[1])*(p[0]-a[0])/(b[0]-a[0])+a[1]: c=not c
        b=a
    return c
def km(a,b): return math.hypot((b[1]-a[1])*math.cos(math.radians((a[0]+b[0])/2)),b[0]-a[0])*111.19
def away(L):
    """km of this line outside India, and where"""
    o=0;w=None;d=0;nxt=0
    for a,b in zip(L,L[1:]):
        k=km(a,b)
        while nxt<=d+k:
            f=(nxt-d)/k if k else 0;p=(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)
            if not inside(p): o+=2;w=w or tuple(round(x,2) for x in p)
            nxt+=2
        d+=k
    return o,w
if __name__=='__main__':
    J=json.load(open(sys.argv[1]));bad=0;n=0
    if isinstance(J,dict):
        for l in J['lines']: print(l[:230])
        R=[(k,r) for k,l in J['raw'].items() for r in l if r.get('s')]
    else: R=[(r['n'],r) for r in J if r.get('s')]
    for k,r in R:
        n+=1;o,w=away(dec(r['s']))
        if o>6: bad+=1
        if o: print(k,round(r['km']),'km, outside India',o,'km, from',w,'BAD' if o>6 else 'fine')
    print(n,'roads,',bad,'leave India')
