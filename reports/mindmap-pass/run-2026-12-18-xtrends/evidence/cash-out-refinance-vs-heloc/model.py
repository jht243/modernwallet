import json,sys
def pmt(p,r,n):
    i=r/12; return p*i/(1-(1+i)**-n)
inp=dict(existing_balance=250000,existing_rate=0.03,existing_years_left=25,cash_needed=50000,
 refi_rate=0.0715,refi_term_years=30,refi_closing_pct=0.03,
 heloc_rate=0.075,heloc_repay_years=20,hel_rate=0.081,hel_term_years=15)
o={}
new=inp['existing_balance']+inp['cash_needed']
o['A_refi_payment']=round(pmt(new,inp['refi_rate'],360),2)
o['A_refi_closing_cost']=round(new*inp['refi_closing_pct'],0)
base=pmt(inp['existing_balance'],inp['existing_rate'],inp['existing_years_left']*12)
o['existing_payment']=round(base,2)
o['B_heloc_payment_amortized']=round(pmt(50000,inp['heloc_rate'],240),2)
o['B_total_monthly']=round(base+o['B_heloc_payment_amortized'],2)
o['C_hel_payment']=round(pmt(50000,inp['hel_rate'],180),2)
o['C_total_monthly']=round(base+o['C_hel_payment'],2)
o['year1_interest_only']={'A_refi':round(new*inp['refi_rate']),'B_keep+heloc':round(inp['existing_balance']*inp['existing_rate']+50000*inp['heloc_rate']),'C_keep+hel':round(inp['existing_balance']*inp['existing_rate']+50000*inp['hel_rate'])}
o['year1_interest_gap_A_minus_B']=o['year1_interest_only']['A_refi']-o['year1_interest_only']['B_keep+heloc']
# breakeven existing rate where refi interest == keep+HELOC interest (year 1, ignoring closing costs)
o['breakeven_existing_rate_pct']=round(((new*inp['refi_rate']-50000*inp['heloc_rate'])/inp['existing_balance'])*100,2)
o['inputs']=inp
o['note']='Freddie Mac PMMS 7.15% (Dec 17 2026) is a survey average that excludes cash-out pricing and fees; HELOC 7.5% and HE loan 8.1% are assumed scenario inputs near Bankrate/Curinos mid-2026 averages and must be re-checked.'
json.dump(o,open(sys.argv[1],'w'),indent=1); print(json.dumps(o,indent=1))
