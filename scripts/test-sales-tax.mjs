import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Golden cases for src/lib/sales-tax.ts (integer-cent arithmetic). Formula-engine checks only.
const temp=await mkdtemp(join(tmpdir(),'mw-st-'));let checks=0;
const eq=(a,b)=>{assert.deepEqual(a,b);checks++;};
try{
 const built=await build({entryPoints:['src/lib/sales-tax.ts'],bundle:true,platform:'node',format:'cjs',write:false});
 const f=join(temp,'m.cjs');await writeFile(f,built.outputFiles[0].contents);
 const m=createRequire(import.meta.url)(f);
 const add=(amount,s,l=0,q=1)=>m.computeSalesTax({mode:'add',amount,statePct:s,localPct:l,quantity:q});
 const rem=(amount,s,l=0)=>m.computeSalesTax({mode:'remove',amount,statePct:s,localPct:l,quantity:1});
 let r=add(50,7);eq([r.tax,r.total,r.preTax],[3.5,53.5,50]);
 r=rem(107,7);eq([r.preTax,r.tax,r.total],[100,7,107]);
 r=add(200,4);eq([r.tax,r.total],[8,208]);r=add(200,10);eq([r.tax,r.total],[20,220]);
 r=add(1200,7);eq([r.tax,r.total],[84,1284]);
 // state + local stack: 6.5% + 2.375% = 8.875% on $19.99
 r=add(19.99,6.5,2.375);eq(r.combinedPct,8.875);eq([r.tax,r.total],[1.77,21.76]);
 // rounding per item vs per receipt: 3 x $0.99 at 8.25%: receipt tax 0.2450 -> 0.25 (half up); item tax 0.0817 -> 0.08 x 3 = 0.24
 r=add(0.99,8.25,0,3);eq([r.preTax,r.tax,r.taxPerItemRounded,r.roundingGap],[2.97,0.25,0.24,-0.01]);
 // remove mode with a fractional pre-tax price: $10.00 total at 8.875% -> 9.18 pre-tax, 0.82 tax
 r=rem(10,8.875);eq([r.preTax,r.tax],[9.18,0.82]);
 // zero rate
 r=add(25,0);eq([r.tax,r.total],[0,25]);
 // validation
 eq(add(0,7),null);eq(add(10,26),null);eq(add(10,7,0,0),null);eq(add(10,7,0,1.5),null);eq(add(-5,7),null);
}catch(e){console.error(e.message);process.exitCode=1}finally{await rm(temp,{recursive:true,force:true})}
console.log('sales-tax checks',checks);
