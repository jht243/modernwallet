import json,sys
def pmt(p,r,n):
    i=r/12; return p*i/(1-(1+i)**-n)
o={}
for y in (10,20,25):
    m=pmt(50000,0.0652,y*12); o[f'{y}y']={'payment':round(m,2),'total_interest':round(m*y*12-50000,2)}
o['note']='Illustrative $50,000 at 6.52% fixed. Term lengths are scenario inputs, not the plan any servicer assigns.'
json.dump(o,open(sys.argv[1],'w'),indent=1); print(json.dumps(o,indent=1))
