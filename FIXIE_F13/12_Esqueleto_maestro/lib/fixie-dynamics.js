/* Fixie F13 · Movimiento de cuerpo completo v1.3.0 · Sin dependencias externas. */
(function (global, factory) {
  'use strict';
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./fixie-engine.js'));
  else global.FixieDynamics = factory(global.FixieEngine);
})(typeof globalThis !== 'undefined' ? globalThis : this, function (Base) {
  'use strict';
  const DEG = 180 / Math.PI, RAD = Math.PI / 180;
  const clone = value => JSON.parse(JSON.stringify(value));
  const own = (value, key) => Object.prototype.hasOwnProperty.call(value, key);
  const object = value => value !== null && typeof value === 'object' && !Array.isArray(value);
  const clamp = (x, lo, hi) => Math.max(lo, Math.min(hi, x));
  const compiled = new WeakSet();
  const SIDES = ['R', 'L'];
  const FRAME = Object.freeze([-80, -70, 1440, 1800]);
  const {caderaX,caderaY,muslo:A,tibia:B}=require('../rig.json').piernas;
  const HIP={R:[543-caderaX,758+caderaY],L:[543+caderaX,758+caderaY]};
  const L1 = Math.hypot(...A), L2 = Math.hypot(...B);
  const AA = Math.atan2(A[1], A[0]), AB = Math.atan2(B[1], B[0]);
  function finite(value, label) {
    if (typeof value !== 'number' || !Number.isFinite(value)) throw Error(label + ': se necesita un número finito');
    return value;
  }
  function intensityValue(value) {
    finite(value, 'intensity');
    if (value < 0 || value > 1) throw Error('intensity debe estar entre 0 y 1');
    return value;
  }
  function prepareData(source) {
    const data = clone(source);
    if (String(data.canvas) !== '1280,1600' || String(data.root_origin) !== '97,75') throw Error('Esta calibración corresponde al maestro frontal Fixie F13');
    for (const side of SIDES) {
      data.controls['hip_' + side] = {...data.controls['hip_' + side], min: -40, max: 40};
      data.controls['knee_' + side] = {...data.controls['knee_' + side], min: -90, max: 35};
      data.controls['ankle_' + side] = {...data.controls['ankle_' + side], min: -60, max: 60};
    }
    return data;
  }
  function homeFoot(side, data) {
    const m = side === 'R' ? 1 : -1, origin = data.root_origin;
    return [origin[0] + HIP[side][0] + m * (A[0] + B[0]), origin[1] + HIP[side][1] + A[1] + B[1]];
  }
  function rotate(v, degrees) {
    const a = degrees * RAD, c = Math.cos(a), s = Math.sin(a);
    return [c * v[0] - s * v[1], s * v[0] + c * v[1]];
  }
  function forwardFoot(params, side, data) {
    const m = side === 'R' ? 1 : -1;
    const b = rotate(B, params['knee_' + side]);
    const q = rotate([m * (A[0] + b[0]), A[1] + b[1]], params['hip_' + side]);
    return {x: data.root_origin[0] + params.root_x + HIP[side][0] + q[0],
      y: data.root_origin[1] + params.root_y + HIP[side][1] + q[1],
      angle: params['hip_' + side] + m * (params['knee_' + side] + params['ankle_' + side])};
  }
  function solveLeg(params, side, target, data) {
    if (!SIDES.includes(side)) throw Error('Lado de pierna desconocido: ' + side);
    for (const key of ['x', 'y', 'angle']) finite(target[key], 'Pie ' + key);
    const m = side === 'R' ? 1 : -1;
    let x = m * (target.x - data.root_origin[0] - params.root_x - HIP[side][0]);
    let y = target.y - data.root_origin[1] - params.root_y - HIP[side][1];
    const distance = Math.hypot(x, y), d = clamp(distance, Math.abs(L1 - L2) + 1e-7, L1 + L2 - 1e-7);
    if (distance < 1e-9) {x = 0; y = d;} else {x *= d / distance; y *= d / distance;}
    // Rama constante: rodilla hacia afuera en la vista frontal, sin saltos de lado.
    const bend = -Math.acos(clamp((d*d - L1*L1 - L2*L2) / (2*L1*L2), -1, 1));
    const theta = Math.atan2(y, x) - Math.atan2(L2*Math.sin(bend), L1 + L2*Math.cos(bend));
    const hip = m * (theta - AA) * DEG, knee = (bend - AB + AA) * DEG;
    const ankle = m * (target.angle - hip) - knee;
    return {params: {['hip_' + side]: hip, ['knee_' + side]: knee, ['ankle_' + side]: ankle},
      reachable: Math.abs(distance - d) < 1e-5, error: Math.abs(distance - d)};
  }
  function fitFeet(params, targets, data) {
    const result = {...params}, diagnostics = {};
    for (const side of SIDES) {
      const solution = solveLeg(result, side, targets[side], data);
      Object.assign(result, solution.params);
      diagnostics[side] = {reachable: solution.reachable, error: solution.error, target: {...targets[side]}};
    }
    Base.validateControls(result, data);
    return {params: result, diagnostics};
  }
  function makeTrack(points, seconds, label) {
    if (!Array.isArray(points) || points.length < 2) throw Error(label + ': se necesitan al menos dos claves');
    let last = -1;
    const p = points.map(pair => {
      if (!Array.isArray(pair) || pair.length !== 2) throw Error(label + ': cada clave es [tiempo, valor]');
      const t = finite(pair[0], label), value = finite(pair[1], label);
      if (t <= last || t < 0 || t > seconds) throw Error(label + ': tiempos crecientes entre 0 y seconds');
      last = t; return [t, value];
    });
    if (p[0][0] !== 0 || p[p.length-1][0] !== seconds) throw Error(label + ': primera clave en 0 y última en seconds');
    const slopes = p.map(() => 0);
    for (let i=1; i<p.length-1; i++) {
      const h0=p[i][0]-p[i-1][0], h1=p[i+1][0]-p[i][0];
      const d0=(p[i][1]-p[i-1][1])/h0, d1=(p[i+1][1]-p[i][1])/h1;
      if (d0*d1>0) {const w1=2*h1+h0,w2=h1+2*h0;slopes[i]=(w1+w2)/(w1/d0+w2/d1);}
    }
    return {points:p,slopes};
  }
  function trackAt(track, time) {
    const p=track.points;
    if (time<=0) return p[0][1];
    if (time>=p[p.length-1][0]) return p[p.length-1][1];
    let i=0;while(i<p.length-2 && p[i+1][0]<time)i++;
    const h=p[i+1][0]-p[i][0],u=(time-p[i][0])/h;
    if(p[i][1]===p[i+1][1])return p[i][1]; // Evita redondeos fuera de rango en mesetas.
    return (2*u**3-3*u*u+1)*p[i][1]+(u**3-2*u*u+u)*h*track.slopes[i]
      +(-2*u**3+3*u*u)*p[i+1][1]+(u**3-u*u)*h*track.slopes[i+1];
  }
  function normalizeCues(cues, seconds, validate, label) {
    if (!Array.isArray(cues) || cues.length<2) throw Error(label + ': faltan claves de inicio y cierre');
    let previous=-1;
    const result=cues.map(pair=>{
      if (!Array.isArray(pair) || pair.length!==2) throw Error(label + ': cada clave es [tiempo, estado]');
      const t=finite(pair[0],label);
      if(t<=previous || t<0 || t>seconds)throw Error(label + ': tiempos inválidos');
      previous=t;validate(pair[1]);return [t,clone(pair[1])];
    });
    if(result[0][0]!==0 || result[result.length-1][0]!==seconds)throw Error(label + ': faltan 0 y seconds');
    return result;
  }
  function normalizeAction(spec, data) {
    if (object(spec) && compiled.has(spec)) return spec;
    if (!object(spec) || spec.kind!=='fixie-dynamic') throw Error('Acción dinámica: kind debe ser fixie-dynamic');
    const allowed=['kind','id','name','seconds','fps','legacy','tracks','feet','expressions','hands','blinks','note'];
    for(const key of Object.keys(spec))if(!allowed.includes(key))throw Error('Propiedad de acción desconocida: '+key);
    if(typeof spec.id!=='string' || !/^[A-Za-z][A-Za-z0-9_-]{0,63}$/.test(spec.id))throw Error('Identificador de acción inválido');
    const seconds=finite(spec.seconds,'seconds'),fps=finite(spec.fps??30,'fps');
    if(seconds<=0 || seconds>120 || !Number.isInteger(fps) || fps<1 || fps>60)throw Error('Duración 0..120 s y fps entero 1..60');
    if(!object(spec.tracks??{}))throw Error('tracks debe ser un objeto');
    const defaults={...data.default,root_y:8},tracks={};
    for(const [key,points]of Object.entries(spec.tracks??{})){
      if(!own(defaults,key) || /^(hip|knee|ankle)_/.test(key))throw Error('Canal no editable con IK: '+key);
      tracks[key]=makeTrack(points,seconds,key);
      for(const [,value]of tracks[key].points)Base.validateControls({[key]:value},data);
    }
    const feet={};
    if(!object(spec.feet??{}))throw Error('feet debe ser un objeto');
    for(const side of Object.keys(spec.feet??{}))if(!SIDES.includes(side))throw Error('Pie desconocido: '+side);
    for(const side of SIDES){
      const source=spec.feet?.[side]??{};
      if(!object(source))throw Error('Cada pie debe ser un objeto');
      feet[side]={};
      for(const [key,points]of Object.entries(source)){
        if(!['x','y','angle'].includes(key))throw Error('Canal de pie desconocido: '+key);
        feet[side][key]=makeTrack(points,seconds,'Pie '+side+' '+key);
      }
    }
    const expressions=normalizeCues(spec.expressions??[[0,'E01'],[seconds,'E01']],seconds,value=>{
      if(!own(data.expressions,value))throw Error('Expresión desconocida: '+value);
    },'expressions');
    const hands=normalizeCues(spec.hands??[[0,{R:'relaxed',L:'relaxed'}],[seconds,{R:'relaxed',L:'relaxed'}]],seconds,value=>{
      if(!object(value) || Object.keys(value).sort().join(',')!=='L,R' || Object.values(value).some(v=>!own(data.hands,v)))throw Error('Estado de manos inválido');
    },'hands');
    const blinks=clone(spec.blinks??[]);
    if(!Array.isArray(blinks))throw Error('blinks debe ser una lista');
    for(const pair of blinks){
      if(!Array.isArray(pair)||pair.length!==2)throw Error('Parpadeo: [inicio, fin]');
      const start=finite(pair[0],'blink'),end=finite(pair[1],'blink');
      if(start<0||end<=start||end>seconds)throw Error('Intervalo de parpadeo inválido');
    }
    const result={kind:spec.kind,id:spec.id,name:spec.name??spec.id,seconds,fps,legacy:spec.legacy,defaults,tracks,feet,expressions,hands,blinks};
    compiled.add(result);return result;
  }
  function cueAt(cues,time){let result=cues[0][1];for(const [t,value]of cues){if(t>time)break;result=value;}return clone(result);}
  function sampleAction(spec,time,data,{intensity=1}={}){
    const action=normalizeAction(spec,data),t=clamp(finite(time,'tiempo'),0,action.seconds),energy=intensityValue(intensity);
    const params={...action.defaults};
    for(const [key,track]of Object.entries(action.tracks))params[key]=action.defaults[key]+energy*(trackAt(track,t)-action.defaults[key]);
    for(const [start,end]of action.blinks)if(t>=start && t<=end)params.blink=Math.max(params.blink,Math.sin(Math.PI*(t-start)/(end-start))**2);
    const targets={};
    for(const side of SIDES){
      const home=homeFoot(side,data),foot=action.feet[side];
      targets[side]={x:home[0]+energy*(foot.x?trackAt(foot.x,t):0),y:home[1]+energy*(foot.y?trackAt(foot.y,t):0),angle:energy*(foot.angle?trackAt(foot.angle,t):0)};
    }
    const fitted=fitFeet(params,targets,data);
    return {params:fitted.params,expression:cueAt(action.expressions,t),hands:cueAt(action.hands,t),
      motion:{id:action.id,time:t,intensity:energy,feet:fitted.diagnostics}};
  }
  function blendStates(from,to,u,data){
    const v=(1-Math.cos(Math.PI*clamp(finite(u,'mezcla'),0,1)))/2,params={},targets={};
    for(const key of Object.keys(data.default))params[key]=from.params[key]+v*(to.params[key]-from.params[key]);
    for(const side of SIDES){
      const a=forwardFoot(from.params,side,data),b=forwardFoot(to.params,side,data);
      targets[side]={x:a.x+v*(b.x-a.x),y:a.y+v*(b.y-a.y),angle:a.angle+v*(b.angle-a.angle)};
    }
    const fitted=fitFeet(params,targets,data),state=v<.5?from:to;
    if(from.expression!==to.expression)params.blink=Math.max(params.blink,Math.exp(-(((u-.5)/.09)**2)));
    fitted.params.blink=params.blink;
    return {params:fitted.params,expression:state.expression,hands:clone(state.hands),motion:{transition:true,feet:fitted.diagnostics}};
  }
  class DynamicController extends Base.Controller{
    constructor(svg,data,actions={}){
      super(svg,prepareData(data));this.intensity=1;this._actionToken=0;
      // Margen de cámara: los barridos amplios de manos no recortan el cuerpo.
      svg.setAttribute('viewBox',FRAME.join(' '));
      for(const action of Object.values(actions))this.addAction(action);
    }
    addAction(spec){const action=normalizeAction(spec,this.data);this.clips.set(action.id,action);return this;}
    _resolve(ref){
      if(ref?.kind==='fixie-dynamic')return normalizeAction(ref,this.data);
      if(ref?.kind==='fixie-transition')return ref;
      return super._resolve(ref);
    }
    _sampleClip(clip,time){
      if(clip.kind==='fixie-dynamic')return sampleAction(clip,time,this.data,{intensity:this.intensity});
      if(clip.kind==='fixie-transition')return blendStates(clip.from,clip.to,time/clip.seconds,this.data);
      return super._sampleClip(clip,time);
    }
    sample(ref,time){const clip=this._resolve(ref);return this._sampleClip(clip,clamp(finite(time,'tiempo'),0,clip.seconds));}
    setIntensity(value){
      this.intensity=intensityValue(value);
      if(!this.playing && this._active?.kind==='fixie-dynamic')this.renderAt(this._active,this.time);
      return this;
    }
    async playAction(id,{loop=true,speed=1,transitionSeconds=.32}={}){
      const clip=this._resolve(id),token=++this._actionToken;
      finite(transitionSeconds,'transitionSeconds');
      if(transitionSeconds<0 || transitionSeconds>3)throw Error('Transición entre 0 y 3 segundos');
      if(transitionSeconds>0){
        const transition={kind:'fixie-transition',seconds:transitionSeconds,from:this.getState(),to:this._sampleClip(clip,0)};
        const result=await this.playOnce(transition,{speed});
        if(!result.finished || token!==this._actionToken)return {finished:false};
      }
      this.renderAt(clip,0);this.play(clip,{loop,speed});return {finished:true,playing:true};
    }
  }
  return {version:'1.3.0',frame:FRAME,prepareData,normalizeAction,sampleAction,forwardFoot,solveLeg,blendStates,trackAt,
    createController:(svg,data,actions)=>new DynamicController(svg,data,actions),DynamicController};
});
