import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Arithmetic/rule checks for src/lib/ss-payment-dates.ts. Rule engine test only; not a test of SSA systems.
const temp=await mkdtemp(join(tmpdir(),'mw-ssp-'));let checks=0;
const eq=(a,b)=>{assert.deepEqual(a,b);checks++;};
try{
 const built=await build({entryPoints:['src/lib/ss-payment-dates.ts'],bundle:true,platform:'node',format:'cjs',write:false});
 const f=join(temp,'m.cjs');await writeFile(f,built.outputFiles[0].contents);
 const m=createRequire(import.meta.url)(f);
 const dates=(g,b,y)=>m.computePaymentDates({group:g,birthDay:b,year:y}).rows.map(r=>r.isoDate);
 // 2027 federal holidays by 5 USC 6103(a)
 const h=m.federalHolidays(2027);
 eq([...h.keys()].sort(),['2027-01-01','2027-01-18','2027-02-15','2027-05-31','2027-06-19','2027-07-04','2027-09-06','2027-10-11','2027-11-11','2027-11-25','2027-12-25']);
 // Wednesday cycles 2027
 eq(dates('wednesday',5,2027),['2027-01-13','2027-02-10','2027-03-10','2027-04-14','2027-05-12','2027-06-09','2027-07-14','2027-08-11','2027-09-08','2027-10-13','2027-11-10','2027-12-08']);
 eq(dates('wednesday',15,2027),['2027-01-20','2027-02-17','2027-03-17','2027-04-21','2027-05-19','2027-06-16','2027-07-21','2027-08-18','2027-09-15','2027-10-20','2027-11-17','2027-12-15']);
 eq(dates('wednesday',25,2027),['2027-01-27','2027-02-24','2027-03-24','2027-04-28','2027-05-26','2027-06-23','2027-07-28','2027-08-25','2027-09-22','2027-10-27','2027-11-24','2027-12-22']);
 // birth-day boundaries
 for(const [b,o] of [[1,2],[10,2],[11,3],[20,3],[21,4],[31,4]]) eq(m.wednesdayOrdinalFor(b),o);
 // The 3rd, 2027: Jan 3 is a Sunday and Jan 1 a holiday, so the January payment moves to Thursday Dec 31, 2026
 eq(dates('third',1,2027),['2026-12-31','2027-02-03','2027-03-03','2027-04-02','2027-05-03','2027-06-03','2027-07-02','2027-08-03','2027-09-03','2027-10-01','2027-11-03','2027-12-03']);
 // SSI on the 1st, 2027 (20 CFR 416.502): Jan 1 holiday -> Dec 31; May 1 Saturday -> Apr 30; Aug 1 Sunday -> Jul 30
 eq(dates('ssi',1,2027),['2026-12-31','2027-02-01','2027-03-01','2027-04-01','2027-04-30','2027-06-01','2027-07-01','2027-07-30','2027-09-01','2027-10-01','2027-11-01','2027-12-01']);
 // A Wednesday that is a legal holiday moves to the preceding day: 2nd Wednesday of Nov 2026 is Veterans Day
 const nov26=m.computePaymentDates({group:'wednesday',birthDay:3,year:2026}).rows[10];
 eq([nov26.isoDate,nov26.scheduledIso,nov26.shifted,nov26.shiftReason],['2026-11-10','2026-11-11',true,'Veterans Day']);
 eq(dates('third',1,2026)[0],'2026-01-02'); eq(dates('ssi',1,2026)[0],'2025-12-31');
 // Wednesday dates in other years: spot checks against an independent calendar
 eq(dates('wednesday',3,2028).slice(0,3),['2028-01-12','2028-02-09','2028-03-08']);
 // 2027 holidays that touch the schedules: none of the 12 Wednesday dates for any group is shifted
 for(const b of [5,15,25]) eq(m.computePaymentDates({group:'wednesday',birthDay:b,year:2027}).rows.some(r=>r.shifted),false);
 // weekday labels and validation
 eq(m.computePaymentDates({group:'wednesday',birthDay:5,year:2027}).rows[0].weekday,'Wednesday');
 eq(m.computePaymentDates({group:'wednesday',birthDay:0,year:2027}),null);
 eq(m.computePaymentDates({group:'wednesday',birthDay:32,year:2027}),null);
 eq(m.computePaymentDates({group:'ssi',birthDay:0,year:2027}).rows.length,12);
 eq(m.computePaymentDates({group:'ssi',birthDay:1,year:2031}),null);
}catch(e){console.error(e.message);process.exitCode=1}finally{await rm(temp,{recursive:true,force:true})}
console.log('ss-payment-dates checks',checks);
