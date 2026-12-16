import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm,readFile} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Golden cases for src/lib/pmi.ts, exchange-1031.ts and lease-vs-buy.ts against the saved Python models
// in reports/mindmap-pass/2026-12-16-tool-usage/evidence/<slug>/output.json (modeled, not measured).
const RUN='reports/mindmap-pass/2026-12-16-tool-usage/evidence';
const temp=await mkdtemp(join(tmpdir(),'mw-tu1216-'));let checks=0;
const eq=(a,b,m)=>{assert.deepEqual(a,b,m);checks++;};
const near=(a,b,m,tol=0.011)=>{assert.ok(Math.abs(a-b)<=tol,`${m}: ${a} vs ${b}`);checks++;};
const load=async(entry,name)=>{const built=await build({entryPoints:[entry],bundle:true,platform:'node',format:'cjs',write:false});const f=join(temp,name);await writeFile(f,built.outputFiles[0].contents);return createRequire(import.meta.url)(f);};
const J=async(slug)=>JSON.parse(await readFile(`${RUN}/${slug}/output.json`,'utf8'));
try{
 const pmi=await load('src/lib/pmi.ts','pmi.cjs');const mp=await J('pmi-calculator');
 const base={price:425000,down:60000,ratePct:6.75,termYears:30};
 const pcases=[[0.6,0],[1.0,0],[0.6,200]];
 mp.scenarios.forEach((s,i)=>{
  const r=pmi.computePmi({...base,pmiRatePct:pcases[i][0],extraMonthly:pcases[i][1]});
  near(r.monthlyPmi,s.monthly_pmi,`pmi ${i}`);eq(r.requestMonthScheduled,s.request_month_scheduled_80pct,`req sched ${i}`);
  eq(r.requestMonthWithExtra,s.request_month_with_extra_80pct,`req extra ${i}`);eq(r.automaticMonth,s.automatic_end_month_78pct_original_schedule,`auto ${i}`);
  eq(r.midpointMonth,s.midpoint_backstop_month,`mid ${i}`);near(r.totalIfRequestScheduled,s.pmi_total_if_request_at_scheduled_80pct,`tot req ${i}`);
  near(r.totalIfRequestWithExtra,s.pmi_total_if_request_granted_early_with_extra,`tot extra ${i}`);near(r.totalAutomatic,s.pmi_total_automatic_worst_case,`tot auto ${i}`);
  near(r.savedIfEarlyRequest,s.pmi_saved_if_early_request_granted,`saved ${i}`);
 });
 // CR-1: extra payments must NOT move the automatic month.
 const withExtra=pmi.computePmi({...base,pmiRatePct:0.6,extraMonthly:200});eq(withExtra.automaticMonth,84,'auto stays 84 with extra');eq(withExtra.requestMonthWithExtra,44,'early request 44');
 const nopmi=pmi.computePmi({price:425000,down:85000,ratePct:6.75,termYears:30,pmiRatePct:0.6,extraMonthly:0});eq(nopmi.pmiApplies,false,'20% down no PMI');eq(nopmi.monthlyPmi,0,'no PMI amount');
 eq(pmi.paymentMonthLabel('2027-01',66),'June 2032','label');
 const fif=pmi.computePmi({...base,termYears:15,pmiRatePct:0.6,extraMonthly:0});eq(fif.requestMonthScheduled,mp.boundary_15yr_term.request_month_scheduled_80pct,'15yr req');eq(fif.automaticMonth,mp.boundary_15yr_term.automatic_end_month_78pct_original_schedule,'15yr auto');
 eq(pmi.computePmi({...base,price:0,pmiRatePct:0.6,extraMonthly:0}).valid,false,'invalid');

 const x=await load('src/lib/exchange-1031.ts','x.cjs');const mx=await J('1031-exchange-calculator');
 const b={salePrice:450000,sellingCostsPct:6,purchasePrice:250000,purchaseClosingCosts:7500,improvements:20000,depreciation:60000,status:'mfj',otherTaxableIncome:90000,oldMortgage:200000};
 const xs=[{replacementPrice:500000,newMortgage:250000,cashTakenOut:0,extraCashAdded:27000},{replacementPrice:450000,newMortgage:277000,cashTakenOut:50000,extraCashAdded:0},{replacementPrice:380000,newMortgage:100000,cashTakenOut:0,extraCashAdded:57000}];
 mx.scenarios.forEach((s,i)=>{
  const r=x.computeExchange({...b,...xs[i]});
  near(r.realizedGain,s.realized_gain,`realized ${i}`);near(r.boot,s.boot,`boot ${i}`);near(r.recognizedGain,s.recognized_gain,`recognized ${i}`);near(r.deferredGain,s.deferred_gain,`deferred ${i}`);
  near(r.replacementBasis,s.replacement_basis,`basis ${i}`);near(r.taxPlainSale,s.tax_plain_sale,`plain ${i}`);near(r.taxNowWithExchange,s.tax_now_with_exchange,`now ${i}`);near(r.taxDeferred,s.tax_deferred,`taxdef ${i}`);
  eq(r.warnings.length,0,`balanced scenario ${i} has no warnings`);near(r.cashAdded,s.sources_and_uses.extra_cash_added,`cash added ${i}`);
 });
 // CR-3: an unbalanced scenario warns, and unspent cash is boot.
 const un=x.computeExchange({...b,replacementPrice:400000,newMortgage:200000,cashTakenOut:0,extraCashAdded:0});near(un.boot,mx.boundary_unspent_cash.boot,'unspent boot');eq(un.warnings.length>0,true,'unspent warns');
 const short=x.computeExchange({...b,replacementPrice:600000,newMortgage:200000,cashTakenOut:0,extraCashAdded:0});eq(short.warnings.length>0,true,'shortfall warns');
 const ng=x.computeExchange({...b,salePrice:200000,replacementPrice:200000,oldMortgage:0,newMortgage:0,cashTakenOut:0,extraCashAdded:0});eq(ng.taxDeferred,0,'no gain no deferral');
 eq(x.addDays('2027-03-01',45),'2027-04-15','45 days');eq(x.addDays('2027-03-01',180),'2027-08-28','180 days');eq(x.addDays('bad',45),'','bad date');

 const l=await load('src/lib/lease-vs-buy.ts','l.cjs');const ml=await J('lease-vs-buy-calculator');
 const lb={price:35000,capReduction:3000,residualPct:60,moneyFactor:0.0025,leaseTermMonths:36,leaseFees:1000,leaseTaxPct:0,down:3000,loanAprPct:6.5,loanTermMonths:60,buyFees:1000,buyTaxPct:0,holdMonths:36};
 ml.scenarios.forEach((s,i)=>{
  const r=l.computeLeaseVsBuy({...lb,resalePct:s.resale_pct});
  near(r.leasePayment,s.lease_payment,`lease pay ${i}`);near(r.leaseTotalCost,s.lease_total_cost,`lease total ${i}`);near(r.loanPayment,s.loan_payment,`loan pay ${i}`);near(r.buyNetCost,s.buy_net_cost,`buy net ${i}`);
  near(r.breakEvenResalePct,s.break_even_resale_pct,`be ${i}`);near(r.depreciationPart,s.lease_depreciation_part,`dep ${i}`);near(r.rentCharge,s.lease_rent_charge,`rent ${i}`);eq(r.warnings.length,0,`no warnings ${i}`);
 });
 const tx=l.computeLeaseVsBuy({...lb,resalePct:58,buyTaxPct:6});near(tx.buyNetCost,ml.boundary_with_6pct_purchase_tax.buy_net_cost,'purchase tax');
 const z=l.computeLeaseVsBuy({...lb,resalePct:58,moneyFactor:0});near(z.leaseTotalCost,ml.boundary_zero_money_factor.lease_total_cost,'zero mf');
 eq(l.computeLeaseVsBuy({...lb,resalePct:58}).cheaper,'lease','58% resale leases cheaper');eq(l.computeLeaseVsBuy({...lb,resalePct:66}).cheaper,'buy','66% buys cheaper');
 console.log(`tool-usage-1216 golden checks passed: ${checks}`);
}finally{await rm(temp,{recursive:true,force:true});}
