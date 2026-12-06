import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Golden cases for home-equity-loan.ts, term-compare.ts and property-tax.ts. Expected values hand-derived or from the Python models in evidence/<slug>/model.py.
const temp=await mkdtemp(join(tmpdir(),'mw-b34-'));let checks=0;
const close=(a,b,t=.011)=>{assert.ok(Math.abs(a-b)<t,`${a} != ${b}`);checks++;};
const eq=(a,b)=>{assert.deepEqual(a,b);checks++;};
const load=async(e)=>{const b=await build({entryPoints:[e],bundle:true,platform:'node',format:'cjs',write:false});const f=join(temp,e.replace(/[^a-z0-9]/gi,'_')+'.cjs');await writeFile(f,b.outputFiles[0].contents);return createRequire(import.meta.url)(f);};
try{
 const he=await load('src/lib/home-equity-loan.ts');
 const b={homeValue:400000,mortgageBalance:250000,maxCltvPct:80,requested:0,ratePct:8,termYears:15,closingCosts:0};
 let r=he.computeHomeEquityLoan(b);close(r.maxLoan,70000);close(r.loan,70000);close(r.payment,668.96);close(r.totalInterest,50412.16,.05);close(r.equityLeft,80000);close(r.cltvAfterPct,80);
 r=he.computeHomeEquityLoan({...b,requested:40000});close(r.loan,40000);close(r.cltvAfterPct,72.5);eq(r.cappedByCltv,false);
 r=he.computeHomeEquityLoan({...b,requested:100000});close(r.loan,70000);eq(r.cappedByCltv,true);
 r=he.computeHomeEquityLoan({...b,maxCltvPct:85});close(r.maxLoan,90000);
 r=he.computeHomeEquityLoan({...b,mortgageBalance:330000});eq(r.maxLoan,0);eq(r.loan,0);
 eq(he.computeHomeEquityLoan({...b,termYears:0}),null);eq(he.computeHomeEquityLoan({...b,maxCltvPct:0}),null);
 const tc=await load('src/lib/term-compare.ts');
 let t=tc.compareTerms({amount:400000,ratePct:6.5,baseTerm:30});
 const row=(y)=>t.find(x=>x.years===y);
 close(row(30).payment,2528.27);close(row(50).payment,2254.87);close(row(30).totalInterest,510178.4,.5);close(row(50).totalInterest,952921,2);close(row(15).payment,3484.43,.02);
 close(row(50).paymentVsBasePct,-10.81,.05);close(row(50).interestVsBasePct,86.78,.1);eq(row(40).exceedsQmTerm,true);eq(row(30).exceedsQmTerm,false);
 eq(tc.compareTerms({amount:400000,ratePct:6.5,baseTerm:35}),null);
 const pt=await load('src/lib/property-tax.ts');
 const p0={marketValue:300000,assessmentRatioPct:100,exemptions:50000,rate:1.1,unit:'percent',annualIncreasePct:0};
 let q=pt.computePropertyTax(p0);close(q.annualBill,2750);close(q.monthlyEscrow,229.17);close(q.taxableValue,250000);
 q=pt.computePropertyTax({...p0,rate:11,unit:'mills'});close(q.annualBill,2750);q=pt.computePropertyTax({...p0,rate:11,unit:'perThousand'});close(q.annualBill,2750);
 // NY example: $150,000 taxable at $50 per $1,000 = $7,500
 q=pt.computePropertyTax({marketValue:150000,assessmentRatioPct:100,exemptions:0,rate:50,unit:'perThousand',annualIncreasePct:0});close(q.annualBill,7500);
 // assessment ratio 50%: $300,000 market -> $150,000 assessed; 20 mills -> $3,000
 q=pt.computePropertyTax({marketValue:300000,assessmentRatioPct:50,exemptions:0,rate:20,unit:'mills',annualIncreasePct:3});close(q.annualBill,3000);close(q.projection[4].bill,3000*Math.pow(1.03,4));eq(q.projection.length,5);
 q=pt.computePropertyTax({...p0,exemptions:400000});eq(q.annualBill,0);
 eq(pt.computePropertyTax({...p0,marketValue:0}),null);eq(pt.computePropertyTax({...p0,rate:11,unit:'percent'}),null);
}catch(e){console.error(e.message);process.exitCode=1}finally{await rm(temp,{recursive:true,force:true})}
console.log('batch34 lib checks',checks);
