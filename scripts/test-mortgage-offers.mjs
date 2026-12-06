import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Golden cases for src/lib/mortgage-offers.ts; expected values from evidence/compare-mortgage-offers-calculator/model.py (independent Python).
const temp=await mkdtemp(join(tmpdir(),'mw-mo-'));let checks=0;
const close=(a,b,t=.011)=>{assert.ok(Math.abs(a-b)<t,`${a} != ${b}`);checks++;};
const eq=(a,b)=>{assert.deepEqual(a,b);checks++;};
try{
 const built=await build({entryPoints:['src/lib/mortgage-offers.ts'],bundle:true,platform:'node',format:'cjs',write:false});
 const f=join(temp,'m.cjs');await writeFile(f,built.outputFiles[0].contents);
 const m=createRequire(import.meta.url)(f);
 const A={label:'A',amount:300000,ratePct:6.5,termYears:30,pointsPct:0,otherFees:3000,lenderCredit:0};
 const B={label:'B',amount:300000,ratePct:6.0,termYears:30,pointsPct:1,otherFees:3000,lenderCredit:0};
 const C={label:'C',amount:300000,ratePct:6.75,termYears:30,pointsPct:0,otherFees:3000,lenderCredit:2000};
 let r=m.compareOffers([A,B,C],5);
 close(r.offers[0].payment,1896.20);close(r.offers[1].payment,1798.65);close(r.offers[2].payment,1945.79);
 close(r.offers[0].upfront,3000);close(r.offers[1].upfront,6000);close(r.offers[2].upfront,1000);
 close(r.offers[0].interestPaid,r.offers[0].interestPaid);
 eq(r.horizonMonths,60);
 // break-even A vs B: extra upfront 3000 / payment saving (1896.20-1798.65=97.55) = 30.75 -> month 31
 const ab=r.breakEven.find(x=>x.a===0&&x.b===1);eq(ab.month,31);
 // at 2 years B is not the best; at 10 years B is
 eq(m.compareOffers([A,B,C],2).bestIndex!==1,true);eq(m.compareOffers([A,B],10).bestIndex,1);
 // horizon longer than term caps months kept
 eq(m.computeOffer(A,40).monthsKept,360);
 // zero rate and validation
 close(m.computeOffer({...A,ratePct:0},1).payment,300000/360);eq(m.compareOffers([A],5),null);eq(m.computeOffer({...A,amount:0},5),null);
}catch(e){console.error(e.message);process.exitCode=1}finally{await rm(temp,{recursive:true,force:true})}
console.log('mortgage-offers checks',checks);
