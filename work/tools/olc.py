# Plus codes (Open Location Code) to a spot. near(code, lat, lon): a short code, taken as the one closest to a known place
A='23456789CFGHJMPQRVWX'
def dec(c):
    c=c.replace('+','').upper();la=-90.0;lo=-180.0;r=20.0
    for i in range(0,min(10,len(c)),2):
        la+=A.index(c[i])*r;lo+=A.index(c[i+1])*r;h=w=r;r/=20
    for x in c[10:]:
        h/=5;w/=4;n=A.index(x);la+=n//4*h;lo+=n%4*w
    return la+h/2,lo+w/2
def enc4(la,lo):
    o='';la+=90;lo+=180;r=20.0
    for _ in range(2):
        a=int(la/r);b=int(lo/r);o+=A[a]+A[b];la-=a*r;lo-=b*r;r/=20
    return o
def near(code,la,lo):
    p=enc4(la,lo);best=None
    for da in (-1,0,1):
        for db in (-1,0,1):
            x=dec(enc4(la+da,lo+db)+code);d=((x[0]-la)**2+(x[1]-lo)**2)**.5
            if best is None or d<best[0]: best=(d,x)
    return round(best[1][0],6),round(best[1][1],6)
if __name__=='__main__':
    import sys
    print(near(sys.argv[1],float(sys.argv[2]),float(sys.argv[3])))
