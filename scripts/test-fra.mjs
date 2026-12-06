import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Golden cases for src/lib/fra.ts (42 U.S.C. 416(l) + day-before attainment). Expected values derived by hand from the statute.
const temp=await mkdtemp(join(tmpdir(),'mw-fra-'));let checks=0;
const eq=(a,b)=>{assert.deepEqual(a,b);checks++;};
try{
 const built=await build({entryPoints:['src/lib/fra.ts'],bundle:true,platform:'node',format:'cjs',write:false});
 const f=join(temp,'m.cjs');await writeFile(f,built.outputFiles[0].contents);
 const m=createRequire(import.meta.url)(f);
 const fra=(y,mo,d)=>{const r=m.computeFra({year:y,month:mo,day:d});return r?[r.fraYears,r.fraMonths]:null;};
 // mid-year births, by statute year-of-attaining-62
 eq(fra(1938,6,15),[65,2]);eq(fra(1939,6,15),[65,4]);eq(fra(1940,6,15),[65,6]);eq(fra(1941,6,15),[65,8]);eq(fra(1942,6,15),[65,10]);
 eq(fra(1943,6,15),[66,0]);eq(fra(1954,6,15),[66,0]);
 eq(fra(1955,6,15),[66,2]);eq(fra(1956,6,15),[66,4]);eq(fra(1957,6,15),[66,6]);eq(fra(1958,6,15),[66,8]);eq(fra(1959,6,15),[66,10]);
 eq(fra(1960,6,15),[67,0]);eq(fra(1975,3,3),[67,0]);
 // January 1 births take the prior year's FRA (attains 62 on Dec 31 of the prior year)
 eq(fra(1960,1,1),[66,10]);eq(fra(1955,1,1),[66,0]);eq(fra(1943,1,1),[65,10]);eq(fra(1959,1,1),[66,8]);
 // Jan 2 is not shifted
 eq(fra(1960,1,2),[67,0]);
 // worked example: born June 15, 1962 -> FRA 67 attained June 14, 2029; age 62 month July 2024; age 70 month June 2032
 let r=m.computeFra({year:1962,month:6,day:15});
 eq([r.fraAttainedIso,r.fraMonthIso,r.age62MonthIso,r.age70MonthIso,r.monthsEarlyAt62],['2029-06-14','2029-06','2024-07','2032-06',59]);
 // born on the 1st: attains on last day of prior month; benefit month = month of birth
 r=m.computeFra({year:1962,month:6,day:1});
 eq([r.fraAttainedIso,r.fraMonthIso,r.age62MonthIso,r.usedFirstOfMonthRule],['2029-05-31','2029-05','2024-06',true]);
 // born on the 2nd: age 62 throughout the month of the birthday
 r=m.computeFra({year:1962,month:6,day:2}); eq([r.age62MonthIso,r.fraMonthIso],['2024-06','2029-06']);
 // POMS example: born June 1, 1935 attains FRA (65) May 31, 2000 -> checked via attain helper pattern on 1938 analog: June 1, 1938 -> 65+2 attained Jul... 
 r=m.computeFra({year:1962,month:1,day:1}); eq([r.fraBasisYear,r.usedPriorYearRule],[1961,true]);
 // Feb 29 birth
 eq(m.computeFra({year:1964,month:2,day:29}).fraAttainedIso,'2031-02-27');
 // validation
 eq(m.computeFra({year:1900,month:1,day:1}),null);eq(m.computeFra({year:1970,month:2,day:30}),null);eq(m.computeFra({year:1970,month:13,day:1}),null);eq(m.computeFra({year:1970.5,month:1,day:1}),null);
}catch(e){console.error(e.message);process.exitCode=1}finally{await rm(temp,{recursive:true,force:true})}
console.log('fra checks',checks);
