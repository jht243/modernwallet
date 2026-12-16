"""Deterministic worked examples for the 2026-12-16 tool-usage briefs (PMI, 1031, lease vs buy).
Pure arithmetic from stated inputs; no network. Output: tool-models.out.json"""
import json, math

def pmt(p, r_annual, n):
    r = r_annual/12
    return p/n if r == 0 else p*r/(1-(1+r)**-n)

# ---------- 1) PMI: when does it end (HPA 1998: request at 80%, auto at 78%, midpoint cap) ----------
def pmi_case(price, down, rate, term_yrs, pmi_rate, extra=0.0, lump=0.0):
    loan = price-down-lump  # lump = one-time principal prepayment at month 1
    n = term_yrs*12; pay = pmt(price-down, rate, n)
    bal = price-down-lump; r = rate/12
    pm = (price-down)*pmi_rate/12  # PMI on original loan amount (tool convention)
    req=auto=None; paid=0.0
    for m in range(1, n+1):
        bal = bal*(1+r) - pay - extra
        if bal < 0: bal = 0
        if req is None and bal <= 0.80*price: req = m
        if auto is None and bal <= 0.78*price: auto = m
        if req is not None and m <= (auto or n): pass
    # PMI is paid until request month (borrower requests) ; worst case auto month ; hard stop = midpoint
    mid = n//2 + 1
    def stop(x): return min(x or mid, mid)
    return {"price":price,"down":down,"loan":price-down,"ltv_pct":round(100*(price-down)/price,2),
            "rate":rate,"pmi_rate":pmi_rate,"monthly_pmi":round(pm,2),"monthly_pi":round(pmt(price-down,rate,n),2),
            "extra_per_month":extra,"lump":lump,
            "request_month_80pct":req,"auto_month_78pct":auto,"midpoint_month":mid,
            "pmi_total_if_request":round(pm*(stop(req)),2),"pmi_total_if_auto":round(pm*(stop(auto)),2)}

pmi = [
 pmi_case(425000,60000,0.0675,30,0.006),
 pmi_case(425000,60000,0.0675,30,0.006,extra=200),
 pmi_case(425000,60000,0.0675,30,0.010),
]
# counterexample: value-based removal needs appraisal; here show 20% down -> no PMI
pmi_no = {"price":425000,"down":85000,"ltv_pct":80.0,"note":"20% down: loan-to-value 80%, no PMI needed on a conventional loan"}

# ---------- 2) 1031 exchange: realized/recognized/deferred, tax priced like src/lib/rental-sale-tax.ts ----------
LTCG_TOPS={"mfj":(98900,613700)}
def sale_tax(gain_recognized, depreciation, other_income, status="mfj"):
    g=max(0,gain_recognized); rec=min(depreciation,g); rem=g-rec
    t0,t15=LTCG_TOPS[status]; start=other_income+rec; end=start+rem
    sl=lambda lo,hi:max(0,min(end,hi)-max(start,lo))
    return round(rec*0.25 + sl(t0,t15)*0.15 + sl(t15,1e18)*0.20,2), round(rec,2), round(rem,2)

def x1031(sale, sell_pct, basis_cost, improv, depr, other_income, repl_price, old_mortgage, new_mortgage, cash_in_hand):
    amount_realized = sale*(1-sell_pct/100)
    adj_basis = basis_cost+improv-depr
    realized = amount_realized-adj_basis
    # boot: cash received + net mortgage relief (old debt paid off minus new debt placed, floored at 0 each side netted with cash paid in)
    cash_paid_in = max(0.0, repl_price - (amount_realized - old_mortgage) - new_mortgage) if cash_in_hand==0 else 0.0
    net_relief = max(0.0, old_mortgage - new_mortgage - cash_paid_in)
    boot = cash_in_hand + net_relief
    recognized = max(0.0, min(realized, boot))
    deferred = realized-recognized
    tax_sale, rec_a, rem_a = sale_tax(realized, depr, other_income)
    tax_ex, rec_b, rem_b = sale_tax(recognized, depr, other_income)
    new_basis = repl_price - deferred if recognized>=0 else None
    return {"amount_realized":round(amount_realized,2),"adjusted_basis":round(adj_basis,2),"realized_gain":round(realized,2),
            "cash_received":cash_in_hand,"net_mortgage_relief":round(net_relief,2),"boot":round(boot,2),
            "recognized_gain":round(recognized,2),"deferred_gain":round(deferred,2),
            "tax_if_sold_no_exchange":tax_sale,"tax_this_year_with_exchange":tax_ex,"tax_deferred":round(tax_sale-tax_ex,2),
            "replacement_basis_carryover":round(repl_price-deferred,2),"replacement_price":repl_price}
# persona: $450k sale, 6% costs, basis 250,000 (+7,500 closing already in 250k? tool: price+closing)=257,500 cost basis incl closing; improvements 20,000; depreciation 60,000
base=dict(sale=450000,sell_pct=6,basis_cost=250000+7500,improv=20000,depr=60000,other_income=90000)
x = [
 ("A full deferral: buy $500,000, keep $200,000 debt-equivalent", dict(base,repl_price=500000,old_mortgage=200000,new_mortgage=250000,cash_in_hand=0)),
 ("B boot from cash: buy $450,000, take $50,000 cash", dict(base,repl_price=450000,old_mortgage=200000,new_mortgage=200000,cash_in_hand=50000)),
 ("C mortgage relief: buy $380,000, new mortgage $100,000", dict(base,repl_price=380000,old_mortgage=200000,new_mortgage=100000,cash_in_hand=0)),
]
x1031_out=[{"scenario":n, **x1031(**p)} for n,p in x]

# ---------- 3) lease vs buy over a 36-month hold ----------
def lease_vs_buy(price, cap_reduction, residual_pct, money_factor, term, fees_lease, monthly_tax_pct,
                 loan_down, apr, loan_term, fees_buy, resale_pct, hold):
    resid = price*residual_pct/100
    adj_cap = price - cap_reduction
    dep = (adj_cap - resid)/term; rent=(adj_cap+resid)*money_factor
    pay = dep+rent; pay_tax = pay*(1+monthly_tax_pct/100)
    lease_total = cap_reduction + fees_lease + pay_tax*term
    loan = price-loan_down
    lp = pmt(loan, apr, loan_term); r=apr/12; bal=loan
    for _ in range(hold): bal = bal*(1+r)-lp
    resale = price*resale_pct/100
    buy_total = loan_down + fees_buy + lp*hold - (resale - bal)  # net cost = cash out minus equity at end of hold
    # break-even resale pct: buy_total==lease_total
    cash_out = loan_down + fees_buy + lp*hold
    be_equity = cash_out - lease_total
    be_resale = (be_equity + bal)/price*100
    return {"price":price,"lease_payment_before_tax":round(pay,2),"lease_depreciation_part":round(dep,2),"lease_rent_charge":round(rent,2),
            "equivalent_apr_pct":round(money_factor*2400,2),"lease_total_cost_36mo":round(lease_total,2),
            "loan_payment":round(lp,2),"loan_balance_at_hold_end":round(bal,2),"assumed_resale_pct":resale_pct,"assumed_resale":round(resale,2),
            "buy_net_cost_36mo":round(buy_total,2),"buy_minus_lease":round(buy_total-lease_total,2),
            "break_even_resale_pct":round(be_resale,2)}
lb=[]
for rp in (50,58,66):
    lb.append(lease_vs_buy(35000,3000,60,0.0025,36,1000,0,3000,0.065,60,1000,rp,36))
json.dump({"pmi":pmi,"pmi_no_pmi_case":pmi_no,"x1031":x1031_out,"lease_vs_buy":lb},open("tool-models.out.json","w"),indent=1)
print(json.dumps({"pmi":pmi,"x1031":x1031_out,"lease_vs_buy":lb},indent=1))
