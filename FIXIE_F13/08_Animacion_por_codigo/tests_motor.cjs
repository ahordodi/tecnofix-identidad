/* Pruebas del contrato público y casos de error de autoría de acciones. */
'use strict';
const assert = require('node:assert/strict');
const E = require('./fixie-engine.js'), data = require('./fixie-data.js');
const original = JSON.stringify(data);
let checks = 0;
function check(fn) {fn(); checks++;}
function invalid(change) {
  const clip = {seconds: 2, frames: [{t: 0}, {t: 2}], ...change};
  assert.throws(() => E.normalizeClip(clip, data)); checks++;
}
check(() => assert.equal(Object.keys(data.poses).length, 20));
check(() => assert.equal(Object.keys(data.animations).length, 8));
for (const [name, f] of Object.entries(E.easing)) {
  check(() => {assert.equal(f(0), 0); assert.equal(f(1), 1);});
  check(() => {let last = -1; for (let n=0;n<=100;n++){const value=f(n/100);assert(value>=last&&value>=0&&value<=1,name);last=value;}});
}
check(() => assert.equal(E.easing.easeOutCubic(.5), .875));
check(() => assert.equal(E.easing.easeInQuad(.5), .25));
const clip = {seconds: 2, stateMode: 'hold', frames: [{t: 0, pose: 'P01'}, {t: 1, pose: 'P12', params: {head: 8}}, {t: 2, pose: 'P01'}]};
check(() => assert.equal(E.sampleClip(clip, .999, data).expression, 'E01'));
check(() => assert.equal(E.sampleClip(clip, 1, data).expression, 'E02'));
check(() => assert.equal(E.sampleClip(clip, .5, data).params.head, 4));
check(() => assert.equal(E.sampleClip({...clip,stateMode:'midpoint'}, .5, data).expression,'E02'));
check(() => assert.deepEqual(E.sampleClip(clip,-100,data),E.sampleClip(clip,0,data)));
check(() => assert.deepEqual(E.sampleClip(clip,100,data),E.sampleClip(clip,2,data)));
check(() => assert.equal(E.sampleClip({seconds:2,frames:[{t:0,params:{head:10}},{t:2}]},2,data).params.head,0));
check(() => assert.equal(E.sampleClip({...clip,blinks:[[0,1]]},.5,data).params.blink,1));
for (const native of Object.values(data.animations)) {
  check(() => assert.deepEqual(E.sampleClip(native,0,data),E.sampleClip(native,native.seconds,data)));
  check(() => {const state=E.sampleClip(native,1.3,data);state.params.head=999;assert.notEqual(E.sampleClip(native,1.3,data).params.head,999);});
}
invalid({seconds:0}); invalid({seconds:NaN}); invalid({fps:2.5}); invalid({fps:61});
invalid({frames:[{t:0},{t:0},{t:2}]}); invalid({frames:[{t:0},{t:1}]});
invalid({frames:[{t:0},{t:2,pose:'P99'}]}); invalid({frames:[{t:0},{t:2,expression:'boca'}]});
invalid({frames:[{t:0},{t:2,params:{head:13}}]}); invalid({frames:[{t:0},{t:2,params:{scale_x:2}}]});
invalid({frames:[{t:0},{t:2,params:{head:true}}]}); invalid({frames:[{t:0},{t:2,params:[]}]});
invalid({frames:[{t:0},{t:2,hands:{X:'open'}}]}); invalid({frames:[{t:0},{t:2,hands:{R:'cinco_dedos'}}]});
invalid({blinks:[[1,.5]]}); invalid({blinks:[[-1,1]]}); invalid({ease:'elastic'}); invalid({stateMode:'random'});
check(() => assert.equal(JSON.stringify(data), original));
console.log(JSON.stringify({status:'PASS',checks,version:E.version}));
