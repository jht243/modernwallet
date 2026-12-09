import assert from 'node:assert/strict';
import {build} from 'esbuild';
import {createRequire} from 'node:module';
import {mkdtemp,writeFile,rm,readFile} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
// Golden cases for src/lib/save-our-homes.ts (Fla. Stat. 193.155) and src/lib/home-office.ts (IRS Pub. 587).
// The expected values come from the saved Python models in reports/mindmap-pass/2026-12-09-tool-usage/ (modeled, not measured).
const RUN='reports/mindmap-pass/2026-12-09-tool-usage';
const temp=await mkdtemp(join(tmpdir(),'mw-tu1209-'));let checks=0;
const eq=(a,b,m)=>{assert.deepEqual(a,b,m);checks++;};
const near=(a,b,m,tol=0.011)=>{assert.ok(Math.abs(a-b)<=tol,`${m}: ${a} vs ${b}`);checks++;};
const load=async(entry,name)=>{const built=await build({entryPoints:[entry],bundle:true,platform:'node',format:'cjs',write:false});const f=join(temp,name);await writeFile(f,built.outputFiles[0].contents);return createRequire(import.meta.url)(f);};
try{
 const soh=await load('src/lib/save-our-homes.ts','soh.cjs');
 const ref=JSON.parse(await readFile(`${RUN}/research/save-our-homes-model.out.json`,'utf8'));
 for(const cap of [3,2.7,1.5]){
  const r=soh.computeSaveOurHomes({assessedValue:250000,justValue:400000,justGrowthPct:6,capPct:cap,years:5,mills:17,newJustValue:0});
  const m=ref[{3:'cap_0.03',2.7:'cap_0.027',1.5:'cap_0.015'}[cap]];
  near(r.finalYear.assessed,m.assessed_y5,`assessed ${cap}`,1);near(r.finalYear.just,m.just_y5,`just ${cap}`,1);near(r.finalYear.gap,m.gap,`gap ${cap}`,1);
  near(r.finalYear.taxSaved,m.tax_at_17_mills,`tax ${cap}`,1);
 }
 // portability up and down (193.155(8)(a),(b)) on a 600,000 just / 300,000 assessed prior home
 const up=soh.portableAssessedValue(600000,300000,750000);near(up.newAssessed,ref.portability_up.new_assessed,'port up');eq(up.limitBinds,false);
 const dn=soh.portableAssessedValue(600000,300000,450000);near(dn.newAssessed,ref.portability_down.new_assessed,'port down');
 // $500,000 limit binds going up and going down
 const big=soh.portableAssessedValue(2000000,500000,2500000);eq(big.newAssessed,2000000);eq(big.limitBinds,true);
 const bigDown=soh.portableAssessedValue(1000000,700000,900000);near(bigDown.newAssessed,630000,'pro rata no limit');eq(bigDown.limitBinds,false);
 const bigDown2=soh.portableAssessedValue(4000000,500000,3900000);eq(bigDown2.newAssessed,3400000);eq(bigDown2.limitBinds,true);
 // cap clamps and assessed above just
 const c=soh.computeSaveOurHomes({assessedValue:300000,justValue:200000,justGrowthPct:0,capPct:9,years:3,mills:10,newJustValue:0});
 eq(c.capUsed,3);eq(c.capClamped,true);eq(c.assessedLoweredToJust,true);eq(c.finalYear.assessed,200000);eq(c.finalYear.gap,0);
 eq(soh.computeSaveOurHomes({assessedValue:0,justValue:400000,justGrowthPct:0,capPct:3,years:5,mills:17,newJustValue:0}),null);
 const mv=soh.computeSaveOurHomes({...soh.SOH_DEFAULTS,newJustValue:750000});eq(mv.move.direction,'up');
 // catch-up year when just value is flat: 250,000 x 1.03^n reaches 300,000 in year 7
 const cu=soh.computeSaveOurHomes({assessedValue:250000,justValue:300000,justGrowthPct:0,capPct:3,years:10,mills:17,newJustValue:0});eq(cu.catchUpYear,7);

 const ho=await load('src/lib/home-office.ts','ho.cjs');
 const hm=JSON.parse(await readFile(`${RUN}/evidence/home-office-deduction-calculator/home-office-model.out.json`,'utf8'));
 for(const s of [...hm.scenarios,...hm.counterexamples]){
  const r=ho.computeHomeOffice({employee:s.employee,officeSqft:s.officeSqft,homeSqft:s.homeSqft,monthsUsed:s.monthsUsed,mortgageInterest:s.mortgageInterest,realEstateTaxes:s.realEstateTaxes,operatingExpenses:s.operatingExpenses,depreciation:s.depreciation,grossIncome:s.grossIncome,otherExpenses:s.otherExpenses});
  near(r.simplified,s.simplified,`${s.name} simplified`);near(r.actual,s.actual,`${s.name} actual`);near(r.actualIncremental,s.actualIncremental,`${s.name} incremental`);
  eq(r.winner,s.winner,`${s.name} winner`);eq(r.winnerIfItemizing,s.winnerIfItemizing,`${s.name} itemizing winner`);
  if(!s.employee){near(r.carryoverOperating,s.carryoverOperating,`${s.name} carryover`);near(r.expensePerHomeSqft,s.expensePerHomeSqft,`${s.name} per sqft`);near(r.breakEvenPerSqft,s.breakEvenPerSqft,`${s.name} breakeven`);}
 }
 // 300 sq ft cap, 1,500 maximum
 const cap=ho.computeHomeOffice({...ho.HOME_OFFICE_DEFAULTS,officeSqft:500,homeSqft:2000,grossIncome:100000});near(cap.simplified,1500,'simplified max');
 // average monthly area when the office qualified 4 months: 300 x 4 / 12 = 100 sq ft
 const py=ho.computeHomeOffice({...ho.HOME_OFFICE_DEFAULTS,officeSqft:420,homeSqft:2000,monthsUsed:5});near(py.avgMonthlyArea,125,'Pub. 587 Example 1 (125 sq ft)');
 // depreciation comes last: gross 6,000, unrelated 2,000, 20% office, mortgage+taxes 15,000 -> tier1 3,000, operating 4,000 x 20% = 800 (Pub. 587 example)
 const ex=ho.computeHomeOffice({employee:false,officeSqft:200,homeSqft:1000,monthsUsed:12,mortgageInterest:10000,realEstateTaxes:5000,operatingExpenses:4000,depreciation:1600,grossIncome:6000,otherExpenses:2000});
 near(ex.actualTier1,3000,'Pub. 587 example tier 1');near(ex.actualOperatingAllowed,800,'Pub. 587 example operating');near(ex.actualDepreciationAllowed,200,'Pub. 587 example depreciation');near(ex.carryoverDepreciation,1400,'Pub. 587 example carryover');
 eq(ho.computeHomeOffice({...ho.HOME_OFFICE_DEFAULTS,homeSqft:0}),null);
 console.log(`test-tool-usage-1209: ${checks} checks passed`);
}finally{await rm(temp,{recursive:true,force:true});}
