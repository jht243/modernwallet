import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Golden cases for src/lib/usda-loan.ts; expected values from the independent Python model (evidence/usda-loan-calculator/model.py).
const temp=await mkdtemp(join(tmpdir(),'mw-usda-'));let checks=0;
const close=(a,b,t=.011)=>{assert.ok(Math.abs(a-b)<t,`${a} != ${b}`);checks++;};
const eq=(a,b)=>{assert.deepEqual(a,b);checks++;};
try{
 const built=await build({entryPoints:['src/lib/usda-loan.ts'],bundle:true,platform:'node',format:'cjs',write:false});
 const f=join(temp,'m.cjs');await writeFile(f,built.outputFiles[0].contents);
 const m=createRequire(import.meta.url)(f);
 const base={price:250000,downPayment:0,ratePct:6.5,termYears:30,upfrontFeePct:1,annualFeePct:0.35,addUpfrontToLoan:false,annualPropertyTax:3000,annualInsurance:1200};
 let r=m.computeUsda(base);
 close(r.upfrontFee,2500);close(r.loanAmount,250000);close(r.principalAndInterest,1580.17);close(r.firstYearMonthlyFee,72.55);close(r.lastYearMonthlyFee,2.92);
 close(r.firstYearPayment,2002.72);close(r.lastYearPayment,1933.09);close(r.totalAnnualFees,17169.45,.05);close(r.years[14].monthlyFee,54.01);eq(r.years.length,30);eq(r.cashDueAtClosingForFee,2500);
 r=m.computeUsda({...base,addUpfrontToLoan:true});
 close(r.loanAmount,252500);close(r.principalAndInterest,1595.97);close(r.firstYearMonthlyFee,73.27);close(r.firstYearPayment,2019.24);eq(r.cashDueAtClosingForFee,0);
 r=m.computeUsda({...base,annualFeePct:0.5});close(r.firstYearMonthlyFee,103.64);close(r.firstYearPayment,2033.81);eq(r.annualOverCap,false);
 eq(m.computeUsda({...base,annualFeePct:0.6}).annualOverCap,true);eq(m.computeUsda({...base,upfrontFeePct:4}).upfrontOverCap,true);
 // zero rate: level payment is loan / n
 close(m.computeUsda({...base,ratePct:0}).principalAndInterest,250000/360);
 // down payment reduces fee base
 close(m.computeUsda({...base,downPayment:25000}).upfrontFee,2250);
 eq(m.computeUsda({...base,downPayment:250000}),null);eq(m.computeUsda({...base,price:0}),null);eq(m.computeUsda({...base,termYears:0}),null);eq(m.computeUsda({...base,ratePct:25}),null);
}catch(e){console.error(e.message);process.exitCode=1}finally{await rm(temp,{recursive:true,force:true})}
console.log('usda checks',checks);
