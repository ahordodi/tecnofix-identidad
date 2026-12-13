const D=require('./fixie-dynamics.js'),S=require('./fixie-stickers.js');
const data=D.prepareData(S.prepare(require('./fixie-data.js')));
const clips=S.actions(data,require('./acciones.json'));
const normalized=Object.fromEntries(Object.entries(clips).map(([k,v])=>[k,D.normalizeAction(v,data)]));
const at=(id,u)=>D.sampleAction(normalized[id],clips[id].seconds*u,data);
module.exports={D,S,data,at};
