const assert=require('node:assert/strict');
const S=require('./fixie-stickers'),D=require('../10_Rig_Dinamico/fixie-dynamics');
const data=D.prepareData(S.prepare(require('../08_Animacion_por_codigo/fixie-data')));
const actions=S.actions(data,require('../10_Rig_Dinamico/acciones.json'));
const base=require('../08_Animacion_por_codigo/fixie-engine');
for(const p of Object.values(data.poses))base.validateControls(p.params,data);
let checks=0;
for(const a of Object.values(actions)){
 try{
  const c=D.normalizeAction(a,data);
  for(const intensity of [0,.25,.6,1]){
    const sample=t=>D.sampleAction(c,t,data,{intensity});
    const start=sample(0),end=sample(c.seconds);
    for(const k of ['params','expression','hands'])assert.deepEqual(start[k],end[k]);
    for(let i=0;i<=Math.round(c.seconds*120);i++){
      const s=sample(i/120);
      for(const side of ['R','L']){
        const foot=D.forwardFoot(s.params,side,data),diag=s.motion.feet[side];
        assert(diag.reachable&&Math.hypot(foot.x-diag.target.x,foot.y-diag.target.y)<1e-6);
      }
      checks++;
    }
  }
 }catch(e){console.log(a.id);throw e}
}
console.log('OK',Object.keys(data.poses).length,Object.keys(actions).length,checks);
