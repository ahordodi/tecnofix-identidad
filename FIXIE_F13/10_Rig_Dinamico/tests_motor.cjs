'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const D=require('./fixie-dynamics.js');
const source=require('../08_Animacion_por_codigo/fixie-data.js');
const actions=require('./acciones.json');
const original=JSON.stringify(source),raw=JSON.stringify(actions),data=D.prepareData(source);
let checks=0,states=0,maxFootError=0,maxFootAngleError=0;
const verify=fn=>{fn();checks++;};
verify(()=>assert.equal(Object.keys(actions).length,10));
verify(()=>assert.deepEqual(D.forwardFoot(source.default,'R',data),{x:499,y:1319,angle:0}));
verify(()=>assert.deepEqual(D.forwardFoot(source.default,'L',data),{x:781,y:1319,angle:0}));
for(const action of Object.values(actions)){
  const spec=D.normalizeAction(action,data);
  verify(()=>assert.deepEqual(D.sampleAction(spec,0,data),D.sampleAction(spec,-10,data)));
  for(const intensity of [0,.25,.55,1]){
    const start=D.sampleAction(spec,0,data,{intensity}),end=D.sampleAction(spec,4,data,{intensity});
    verify(()=>assert.deepEqual(start.params,end.params));
    verify(()=>assert.deepEqual([start.expression,start.hands],[end.expression,end.hands]));
    for(let n=0;n<=480;n++){
      const state=D.sampleAction(spec,n/120,data,{intensity});states++;
      for(const side of ['R','L']){
        const foot=D.forwardFoot(state.params,side,data),target=state.motion.feet[side].target;
        const error=Math.hypot(foot.x-target.x,foot.y-target.y),angleError=Math.abs(foot.angle-target.angle);
        maxFootError=Math.max(maxFootError,error);maxFootAngleError=Math.max(maxFootAngleError,angleError);
        assert(state.motion.feet[side].reachable,action.id+' tiene un pie fuera de alcance');
        assert(error<1e-6 && angleError<1e-8,action.id+' desliza o inclina un pie anclado');
      }
    }
  }
  for(const track of Object.values(spec.tracks)){
    const epsilon=1e-5;
    verify(()=>assert(Math.abs((D.trackAt(track,epsilon)-D.trackAt(track,0))/epsilon)<.02));
    verify(()=>assert(Math.abs((D.trackAt(track,4)-D.trackAt(track,4-epsilon))/epsilon)<.02));
    for(let i=1;i<track.points.length-1;i++){
      const t=track.points[i][0];
      const left=(D.trackAt(track,t)-D.trackAt(track,t-epsilon))/epsilon;
      const right=(D.trackAt(track,t+epsilon)-D.trackAt(track,t))/epsilon;
      verify(()=>assert(Math.abs(left-right)<.12,'Cambio brusco de velocidad: '+action.id));
    }
  }
}
verify(()=>{const s=D.sampleAction(actions.D09,.94,data);assert(s.motion.feet.L.target.y<1319);assert.equal(s.motion.feet.R.target.y,1319);});
verify(()=>{const s=D.sampleAction(actions.D09,2.4,data);assert(s.motion.feet.R.target.y<1319);assert.equal(s.motion.feet.L.target.y,1319);});
verify(()=>{const air=D.sampleAction(actions.D10,1.2,data),land=D.sampleAction(actions.D10,1.79,data);for(const side of ['R','L']){assert(air.motion.feet[side].target.y<1319);assert.equal(land.motion.feet[side].target.y,1319);}assert(land.params.root_y>20);});
const from=D.sampleAction(actions.D02,1.2,data),to=D.sampleAction(actions.D06,1.5,data);
for(let n=0;n<=100;n++){
  const state=D.blendStates(from,to,n/100,data);
  for(const side of ['R','L'])verify(()=>{const foot=D.forwardFoot(state.params,side,data);assert(Math.hypot(foot.x-(side==='R'?499:781),foot.y-1319)<1e-6);});
}
function invalid(change){const spec=JSON.parse(JSON.stringify(actions.D02));change(spec);verify(()=>assert.throws(()=>D.normalizeAction(spec,data)));}
invalid(s=>s.tracks.scale_x=[[0,1],[4,2]]);
invalid(s=>s.tracks.hip_R=[[0,0],[4,20]]);
invalid(s=>s.tracks.head=[[0,0],[2,13],[4,0]]);
invalid(s=>s.tracks.head=[[0,0],[2,NaN],[4,0]]);
invalid(s=>s.tracks.head=[[0,0],[0,1],[4,0]]);
invalid(s=>s.feet={X:{}});
invalid(s=>s.feet={R:{scale:[[0,1],[4,2]]}});
invalid(s=>s.expressions=[[0,'E01'],[4,'boca']]);
invalid(s=>s.hands=[[0,{R:'open'}],[4,{R:'open'}]]);
invalid(s=>s.blinks=[[2,1]]);
verify(()=>assert.throws(()=>D.sampleAction(actions.D02,1,data,{intensity:2})));
verify(()=>{const result=D.solveLeg({...data.default},'R',{x:20000,y:20000,angle:0},data);assert.equal(result.reachable,false);assert(Object.values(result.params).every(Number.isFinite));});
verify(()=>assert.equal(JSON.stringify(source),original));
verify(()=>assert.equal(JSON.stringify(actions),raw));
const report={status:'PASS',version:D.version,checks,sampled_states:states,sample_rate_hz:120,intensities:[0,.25,.55,1],max_foot_error_svg_units:maxFootError,max_foot_angle_error_degrees:maxFootAngleError,checks_description:['Diez acciones alcanzables dentro de los límites','Pies y ángulos coinciden con sus objetivos de IK','Bucle con valores y velocidad continuos','Apoyos alternos, vuelo y amortiguación','Transiciones sin deslizamiento de botas','Datos originales sin mutaciones y errores de autoría rechazados']};
if(process.argv.includes('--report'))fs.writeFileSync(path.join(__dirname,'VALIDACION_MOTOR.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report));
