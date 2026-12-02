"""Monte Carlo retirement model (Python replica of src/lib/monte-carlo-retirement.ts logic, seeded)."""
import json, math, os
def mulberry32(a):
    a &= 0xFFFFFFFF
    def f():
        nonlocal a
        a=(a+0x6D2B79F5)&0xFFFFFFFF
        t=a
        t=((t^(t>>15))*(1|t))&0xFFFFFFFF
        t=((t+(((t^(t>>7))*(61|t))&0xFFFFFFFF))&0xFFFFFFFF)^t
        return (((t^(t>>14))&0xFFFFFFFF))/4294967296
    return f
def run(bal,w,mean,vol,infl,years,trials=2000,seed=20261202):
    m,s,i=mean/100,vol/100,infl/100
    sig2=math.log(1+s*s/((1+m)**2)); mu=math.log(1+m)-sig2/2; sig=math.sqrt(sig2)
    rnd=mulberry32(seed)
    def normal():
        u1=max(rnd(),1e-12); u2=rnd()
        return math.sqrt(-2*math.log(u1))*math.cos(2*math.pi*u2)
    ends=[]; ok=0
    for _ in range(trials):
        b=bal; failed=0
        for y in range(1,years+1):
            if b>0:
                b-=w*(1+i)**(y-1)
                if b<=0:
                    b=0; failed=failed or y
                else:
                    b*=math.exp(mu+sig*normal())
            else: normal()
        if not failed and b>0: ok+=1
        ends.append(b)
    ends.sort()
    q=lambda p: ends[min(len(ends)-1,max(0,int(math.floor(p*(len(ends)-1)))))]
    line=bal; depleted=0
    for y in range(1,years+1):
        if line>0:
            line-=w*(1+i)**(y-1)
            if line<=0: line=0; depleted=depleted or y
            else: line*=1+m
    return dict(success_rate=round(ok/trials,4),p10=round(q(.1),2),p50=round(q(.5),2),p90=round(q(.9),2),straight_line_end=round(line,2),straight_line_runs_out_year=depleted or None)
out={
 "default_1m_40k_6mean_12vol_3infl_30y":run(1_000_000,40000,6,12,3,30),
 "vol_0_reproduces_straight_line":run(1_000_000,40000,6,0,3,30),
 "vol_8":run(1_000_000,40000,6,8,3,30),
 "vol_12":run(1_000_000,40000,6,12,3,30),
 "vol_18":run(1_000_000,40000,6,18,3,30),
 "counterexample_favorable_average_still_fails_in_many_paths_vol_20_withdraw_60k":run(1_000_000,60000,7,20,3,30),
}
here=os.path.dirname(os.path.abspath(__file__))
json.dump(out,open(os.path.join(here,"output.json"),"w"),indent=1,sort_keys=True)
print(json.dumps(out,indent=1,sort_keys=True))
