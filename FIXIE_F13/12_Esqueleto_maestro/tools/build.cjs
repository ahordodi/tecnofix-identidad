'use strict';
const fs=require('node:fs'),path=require('node:path');
process.chdir(path.join(__dirname,'..'));
const F=require('../maestro.cjs');
const enumerar=obj=>Object.fromEntries(Object.entries(obj).map(([k,s])=>[k,typeof s[0]==='string'?{enum:s}:{type:'number',minimum:s[0],maximum:s[1],default:s[2]}]));
const keys=group=>({type:'object',required:['t'],additionalProperties:false,properties:{t:{type:'number',minimum:0,maximum:1},...enumerar(group)}});
const schema={
 '$schema':'https://json-schema.org/draft/2020-12/schema',title:'Fixie F13 v2',type:'object',additionalProperties:false,
 required:['version','nombre','base','segundos','bucle','claves'],
 properties:{version:{const:2},nombre:{type:'string',minLength:1,maxLength:90,pattern:'\\S'},base:{enum:['libre',...Object.keys(F.catalogo)]},
 segundos:{type:'number',minimum:.5,maximum:30},bucle:{type:'boolean'},curva:{enum:['lineal','suave']},claves:{type:'array',minItems:2,maxItems:240}},
 if:{properties:{base:{const:'libre'}}},then:{properties:{claves:{items:keys({...F.globales,...F.libre})}}},else:{properties:{claves:{items:keys(F.globales)}}}
};
fs.writeFileSync('clip.schema.json',JSON.stringify(schema,null,2)+'\n');
// Registro estático de módulos locales. El JSON del usuario nunca se ejecuta.
const modules={};
function load(id){
 if(modules[id])return;
 const raw=fs.readFileSync(id,'utf8');
 const body=id.endsWith('.json')?'module.exports='+raw:raw.replace(/require\(['"]([^'"]+)['"]\)/g,(_,file)=>{
  const child=path.posix.join(path.posix.dirname(id),file);load(child);return 'require('+JSON.stringify(child)+')'
 });
 modules[id]=JSON.stringify(id)+':function(module,require){\n'+body+'\n}';
}
load('maestro.cjs');load('corto/escena.cjs');load('corto/taller.json');
const examples=fs.readdirSync('ejemplos').filter(f=>f.endsWith('.json')).map(f=>require('../ejemplos/'+f));
const bundle='const modules={'+Object.values(modules).join(',\n')+'},cache={};function require(id){if(!cache[id]){const m={exports:{}};cache[id]=m;modules[id](m,require)}return cache[id].exports}const F=require("maestro.cjs"),examples='+JSON.stringify(examples)+';';
fs.writeFileSync('ABRIR_FIXIE.html',fs.readFileSync('tools/visor.html','utf8').replace('/*APP*/',()=>bundle.replace(/<\/script/gi,'<\\/script')));
