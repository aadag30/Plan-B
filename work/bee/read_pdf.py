# The PDF of the government's list -> /tmp/bee/rows.json. usage: python3 -I read_pdf.py <pdf> [pages]
import pdfplumber,json,sys,time,logging
from multiprocessing import Pool
logging.disable(50)
F=sys.argv[1]
def f(r):
    o=[]
    with pdfplumber.open(F) as d:
        for i in range(*r):
            p=d.pages[i]
            for t in p.extract_tables(): o+=[[i+1]+[(c or '').replace('\n',' ').strip() for c in x] for x in t]
            p.close()
    return o
if __name__=='__main__':
    n=int(sys.argv[2]) if len(sys.argv)>2 else len(pdfplumber.open(F).pages);t=time.time()
    with Pool(2) as P: R=P.map(f,[(a,min(a+20,n)) for a in range(0,n,20)],chunksize=1)
    R=[x for r in R for x in r];json.dump(R,open('/tmp/bee/rows.json','w'));print(len(R),time.time()-t)
