#!/usr/bin/env python3
"""No-state-income-tax take-home model (calculated). Mirrors src/lib/paycheck.ts: 2026 single brackets, $16,100 standard deduction, payroll tax. State tax = 0."""
import json, pathlib
TOPS=[12400,50400,105700,201775,256225,640600]; RATES=[.10,.12,.22,.24,.32,.35,.37]; STD=16100
def tax(g):
    ti=max(0,g-STD); t=0; prev=0
    for r,top in zip(RATES,TOPS+[float("inf")]):
        if ti>prev: t+=(min(ti,top)-prev)*r
        prev=top
    return t
def run(name,g,state_rate=0.0):
    f=tax(g); ss=min(g,184500)*.062; med=g*.0145+max(0,g-200000)*.009; st=g*state_rate
    net=g-f-ss-med-st
    return dict(name=name,gross=g,federal=round(f,2),socialSecurity=round(ss,2),medicare=round(med,2),stateTax=round(st,2),net=round(net,2),biweekly=round(net/26,2),weekly=round(net/52,2),share=round(net/g,4))
out={"assumptions":{"filing":"single","standardDeduction":STD,"stateIncomeTax":"none (nine states: AK FL NV NH SD TN TX WY, and WA which taxes capital gains only)","notModeled":"state/local payroll programs (e.g. Washington long-term care and family leave programs), credits, pre-tax items"},
 "scenarios":[run("A $40,000",40000),run("B $60,000",60000),run("C $100,000",100000)],
 "counterexample":run("D $60,000 in a state with a 5% wage income tax (illustration only)",60000,.05)}
pathlib.Path(__file__).with_name("output.json").write_text(json.dumps(out,indent=2))
for s in out["scenarios"]+[out["counterexample"]]: print(s)
