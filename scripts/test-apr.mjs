import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Replays golden cases for src/lib/apr.ts (Regulation Z Appendix J actuarial method). Expected values were computed
// independently with a separate Python bisection. Formula-engine checks only; not product testing.
const temp=await mkdtemp(join(tmpdir(),'mw-apr-'));let checks=0;
const close=(a,b,t=.0006)=>{assert.ok(Math.abs(a-b)<t,`${a} != ${b}`);checks++;};
const eq=(a,b)=>{assert.deepEqual(a,b);checks++;};
try{
 const built=await build({entryPoints:['src/lib/apr.ts'],bundle:true,platform:'node',format:'cjs',write:false});
 const f=join(temp,'m.cjs');await writeFile(f,built.outputFiles[0].contents);
 const m=createRequire(import.meta.url)(f);
 const run=(amount,r,n,fees,hold=n)=>m.computeApr({mode:'rate',amount,noteRatePct:r,payment:0,termMonths:n,fees,holdMonths:hold});
 let r=run(10000,6,36,300);
 close(r.payment,304.22,.005);close(r.aprPct,8.0573);close(r.financeCharge,1251.90,.01);close(r.amountFinanced,9700,1e-9);close(r.gapPts,2.0573);
 close(run(10000,6,36,600).aprPct,10.2055);
 close(run(25000,7.5,60,500).aprPct,8.3554);close(run(25000,7.5,60,500).payment,500.95,.005);
 close(run(200000,6.5,360,4000).aprPct,6.6953);
 close(run(5000,0,24,100).aprPct,1.9471);close(run(5000,0,24,100).payment,208.33,.005);
 close(run(3000,24,12,90).aprPct,29.9939);
 // no fees: APR equals the note rate
 close(run(10000,6,36,0).aprPct,6,1e-6);eq(run(10000,6,36,0).noFees,true);
 // repaid after 12 of 36 payments with the $300 fee: effective rate rises
 r=run(10000,6,36,300,12);close(r.effectiveRateIfRepaidPct,9.6725);close(r.aprPct,8.0573);
 // payment mode: a $304.22 payment on $10,000 over 36 months implies about 6%
 r=m.computeApr({mode:'payment',amount:10000,noteRatePct:0,payment:304.22,termMonths:36,fees:300,holdMonths:36});
 close(r.noteRatePct,6.0001,.001);close(r.aprPct,8.0574,.002);
 // validation
 eq(run(10000,6,36,10000),null);eq(run(0,6,36,0),null);eq(run(10000,6,0,0),null);eq(run(10000,61,36,0),null);
 eq(m.computeApr({mode:'payment',amount:10000,noteRatePct:0,payment:100,termMonths:36,fees:0,holdMonths:36}),null); // payment too small to repay the loan
 // hold months outside 1..n falls back to the full term
 close(run(10000,6,36,300,99).effectiveRateIfRepaidPct,8.0573);
}catch(e){console.error(e.message);process.exitCode=1}finally{await rm(temp,{recursive:true,force:true})}
console.log('apr checks',checks);
