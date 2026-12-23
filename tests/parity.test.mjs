import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {ask} from '../web/query.mjs';
import {classify} from '../web/router.mjs';
import cases from './cases.json' with {type:'json'};
const db=Object.fromEntries(['catalog','policy','router','facts'].map(k=>[k,JSON.parse(fs.readFileSync('web/'+k+'.json'))]));
test('Python and browser classifier scores agree',()=>{
 for(const row of cases)assert.ok(Math.abs(classify(row.q,db.router).score-row.score)<1e-9,row.q);
});
test('Python and browser resolve the same cells and statuses',()=>{
 for(const row of cases){
  const r=ask(db,row.q);
  assert.equal(r.status,row.status,row.q);
  assert.deepEqual((r.evidence||[]).map(d=>d.id),row.ids,row.q);
 }
});
