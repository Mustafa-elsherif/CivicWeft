import test from 'node:test';
import assert from 'node:assert/strict';
import {timeline} from '../web/chart.mjs';
test('null points break a line while zero remains visible',()=>{
 const html=timeline([[0,2,null,40]],['EGY']);
 assert.equal(html.match(/<circle/g).length,3);
 assert.equal(html.match(/stroke-width="3.5"/g).length,1);
 assert.ok(!html.includes('NaN'));
});
