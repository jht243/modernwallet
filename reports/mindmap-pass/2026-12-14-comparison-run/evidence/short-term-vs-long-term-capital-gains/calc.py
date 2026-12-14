"""2026 single-filer federal tax on a $10,000 capital gain stacked on top of other taxable income.
Inputs from IRS Rev. Proc. 2025-32 (maximum zero/15% rate amounts; IRS 2026 inflation adjustments release for brackets)."""
import json
ORD=[(12400,.10),(50400,.12),(105700,.22),(201775,.24),(256225,.32),(640600,.35),(float("inf"),.37)]
Z0,F15=49450,545500
def ordtax(x):
    t=0;lo=0
    for hi,r in ORD:
        if x>lo: t+=(min(x,hi)-lo)*r
        lo=hi
    return t
def lt(base,g):
    t=0
    for lo,hi,r in[(0,Z0,0),(Z0,F15,.15),(F15,float("inf"),.20)]:
        a=max(base,lo);b=min(base+g,hi)
        if b>a: t+=(b-a)*r
    return t
out=[];G=10000
for base in(30000,90000,250000):
    st=ordtax(base+G)-ordtax(base); l=lt(base,G)
    niit=0.038*max(0,min(G,base+G-200000))  # MAGI approximated as taxable income for illustration
    out.append(dict(otherTaxableIncome=base,gain=G,shortTermFederalTax=round(st,2),longTermFederalTax=round(l,2),niitIfMagiEqualsTaxableIncome=round(niit,2),federalDifference=round(st-l,2)))
json.dump(dict(units="USD, tax year 2026, single filer, federal only",scenarios=out),open(__file__.replace("calc.py","calc-output.json"),"w"),indent=1)
print(json.dumps(out,indent=1))
