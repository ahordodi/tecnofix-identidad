/* Fixie F13 · Controles de actuación 1.4. Los originales 1.1 y 1.3 se conservan. */
(function(g, factory){
  if (typeof module==='object' && module.exports) module.exports=factory(require('./fixie-dynamics.js'));
  else g.FixieStickers=factory(g.FixieDynamics);
})(globalThis,function(D){
  'use strict';
  const ink='#142C3A',paper='#F7F4ED',orange='#F08A25',metal='#A9C0CA';
  const path=(d,fill=paper,w=8)=>'<path d="'+d+'" fill="'+fill+'" stroke="'+ink+'" stroke-width="'+w+'" stroke-linecap="round" stroke-linejoin="round"/>';
  const circle=(x,y,r,fill=paper)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'" stroke="'+ink+'" stroke-width="6"/>';
  const cuff=path('M-40 -10 Q0 -24 40 -10 L40 19 Q0 30 -40 19Z',ink);
  const palm=path('M-48 24 Q-39 5 9 9 Q45 9 50 39 L48 75 Q-9 99 -52 64Z');
  const touch=cuff+palm+[-30,0,30].map((x,i)=>'<g transform="translate('+x+' 0)">'+path('M-15 66 L-16 '+(104+i%2*12)+' Q-13 '+(139+i%2*12)+' 12 '+(116+i%2*12)+' L15 65Z')+'</g>').join('')+path('M38 28 Q71 38 68 81 Q60 104 45 85 L30 64');
  const think=cuff+path('M-43 13 Q-2 2 36 20 L48 72 Q39 107 6 107 H-29 Q-60 91 -55 54Z')+
    path('M-42 51 Q-52 82 -46 128 Q-43 150 -24 145 Q-11 141 -13 125 L-10 64 Q-11 41 -42 51Z')+
    path('M-7 63 Q20 50 26 76 L25 103 Q9 126 -8 101Z')+path('M24 41 Q68 38 60 82 Q56 98 35 90 L21 70Z');
  // Los accesorios se dibujan entre la palma y los dedos en coordenadas de muñeca.
  const knuckles=[0,1,2].map(i=>'<g transform="translate('+(-i*29+26)+' 0)">'+path('M-13 66Q0 56 16 69L15 103Q-1 122 -14 104Z')+'</g>').join('');
  const thumb=cuff+path('M-52 18Q-41 5 26 10Q52 10 54 42V87L22 108H-42Q-62 88 -52 18Z')+
    path('M38 35 Q51 53 35 89L26 158Q20 182 -1 173Q-12 169 -9 137L-18 90L-12 50Z')+
    [-1,0,1].map(i=>'<g transform="translate(0 '+i*28+')">'+path('M-54 54 Q-79 69 -55 85 H-13 Q6 69 -14 54Z')+'</g>').join('');
  const grip=tool=>cuff+palm+tool+knuckles+path('M36 20 Q72 21 64 63 Q52 88 30 63 L14 44Z');
  const wrench=grip(path('M-15 -67L-15 211Q-72 242 -45 292L-18 261L13 271L24 301Q61 275 42 239L15 212V-67 A27 27 0 1 0 -15 -67Z',metal)+circle(0,-90,10)+path('M0 124V198','none',5));
  const driver=grip(path('M-9 142V274L-15 301H15L9 274V142Z',metal,6)+path('M-31 -14Q0 -35 31 -14L24 119L35 143Q0 161 -35 143L-24 119Z',orange)+path('M-10 5V34M11 5V34','none',5));
  const rad=180/Math.PI;
  // Desplazamiento desde el hombro. X positivo apunta al pecho en ambos lados.
  function arm(side,x,y,angle,branch=-1){
    const {brazo:a,antebrazo:b}=require('../rig.json').brazos, d=Math.hypot(x,y);
    if(!['L','R'].includes(side)||![x,y,angle].every(Number.isFinite)||d>a+b||d<Math.abs(a-b)||![-1,1].includes(branch))throw Error('Objetivo de mano fuera de alcance');
    const e=branch*Math.acos((d*d-a*a-b*b)/(2*a*b));
    const s=Math.atan2(-x,y)-Math.atan2(b*Math.sin(e),a+b*Math.cos(e));
    const w=angle-(s+e)*rad;
    return {['shoulder_'+side]:(side==='R'?1:-1)*s*rad,['elbow_'+side]:e*rad,['wrist_'+side]:w};
  }
  function prepare(source){
    const data=JSON.parse(JSON.stringify(source));
    data.version='1.4.0';
    Object.assign(data.hands,{touch,think,thumb,wrench,driver,half:cuff+palm+knuckles});
    for(const side of ['R','L']){
      for(const [part,max] of [['shoulder',78],['elbow',161],['wrist',85]]){
        Object.assign(data.controls[part+'_'+side],{min:-max,max});
      }
    }
    for(const [key,label,min,max] of [['nod','Asentir',-1,1],['turn','Girar la mirada',-1,1],['lift_R','Elevar hombro derecho',-12,24],['lift_L','Elevar hombro izquierdo',-12,24]]){
      data.default[key]=0;data.controls[key]={label,min,max,unit:'u'};
    }
    const hip=s=>arm(s,18,231,-74);
    const pose=(id,name,expression,params,R='relaxed',L='relaxed')=>{
      data.poses[id]={name,expression,params,hands:{R,L}};
    };
    pose('P05','Piensa','E05',{...arm('R',82,-55,-127),...hip('L'),head:6,gaze_x:-1,gaze_y:-.6},'think','fist');
    pose('P07','Preocupado','E07',{...arm('R',80,65,-99),...arm('L',80,68,-98),head:4,nod:.6,lift_R:10,lift_L:10},'touch','touch');
    pose('P10','Asiente','E08',{nod:1,gaze_y:.6,body:.3});
    pose('P15','Observa arriba','E04',{nod:-1,gaze_y:-.79,turn:.45,head:-3});
    pose('P16','Acompaña','E08',{...arm('R',143,73,-106),body:.8,head:3,nod:.28},'touch');
    pose('P17','Listo para trabajar','E09',{...hip('R'),...hip('L'),nod:-.25,lift_R:6,lift_L:6},'fist','fist');
    pose('P19','Mira a derecha','E02',{turn:1,gaze_x:1.75,body:1.8});
    for(const [id,turn,nod] of [['P04',.58,-.4],['P13',-.58,-.4],['P14',-.22,.73],['P03',.52,0],['P11',-.52,0]]){
      Object.assign(data.poses[id].params,{turn,nod});
    }
    Object.assign(data.poses.P06.params,{shoulder_R:60,shoulder_L:-60,elbow_R:99,elbow_L:99,lift_L:22,lift_R:22});
    pose('P27','Pulgar arriba','E03',{...arm('R',-215,-16,178,1),head:-4,lift_R:10},'thumb');
    pose('P28','Con llave inglesa','E02',{...arm('R',-211,33,166,1),turn:-.45,head:3},'wrench');
    pose('P29','Con destornillador','E06',{...arm('L',-210,23,164,1),turn:.55,head:-3},'relaxed','driver');
    pose('P30','Idea','E04',{...arm('R',-191,-66,171,1),...hip('L'),head:5,nod:-.42},'point','fist');
    pose('P31','Sorpresa','E04',{...arm('R',-84,-105,190,1),...arm('L',-84,-105,190,1),lift_R:9,lift_L:9,nod:-.5},'touch','touch');
    pose('P34','Cansado','E10',{...arm('L',-102,-134,243,1),head:8,nod:.62,body:3},'relaxed','touch');
    pose('P36','¡Arreglado!','E03',{...arm('L',-211,-93,148,1),...arm('R',-218,13,147,1),head:-3,lift_L:17},'fist','wrench');
    pose('P40','Reverencia','E12',{...arm('R',127,239,-53),...arm('L',127,239,-53),nod:1,lift_R:-9,lift_L:-9},'touch','touch');
    return data;
  }
  // Las claves están expresadas en proporción de la duración de cada gesto.
  function actions(data,original){
    const out={},neutral={R:'relaxed',L:'relaxed'};
    const specs=[
      ['D01','P01','Espera',4.4,'Para escuchar una consulta.'],
      ['D02','P02','Saludo',2.6,'Apertura de un reel.'],
      ['D03','P03','Explica',3.2,'Dejá lugar a la derecha para el producto.'],
      ['D04','P06','Celebra',2.4,'Reparación terminada.'],
      ['D05','P05','Piensa',3.6,'Pausa para un diagnóstico.'],
      ['D06','P12','Presenta',3,'Compará dos opciones.'],
      ['D07','P10','Asiente',2,'Confirmación breve.'],
      ['D08','P20','Despedida',3.4,'Cierre tranquilo.'],
      ['D09','P01','Pasos',2.4,'Dos pasos alternados en el lugar.'],
      ['D10','P06','Salto',2.2,'Impulso, vuelo y recuperación.'],
      ['D11','P04','Señala a derecha',2.8,'Título o componente a la derecha.'],
      ['D12','P13','Señala a izquierda',2.8,'Título o componente a la izquierda.'],
      ['D13','P14','Señala abajo',2.6,'Indicá un enlace o un dato de contacto.'],
      ['D14','P27','Pulgar arriba',2.2,'Todo listo para entregar.'],
      ['D15','P07','Preocupado',3,'Presentá la falla.'],
      ['D16','P16','Acompaña',3.2,'Agradecimiento o mensaje de confianza.'],
      ['D17','P17','Listo para trabajar',2.6,'Entrada al taller.'],
      ['D18','P30','Idea',2.4,'Mostrá la solución.'],
      ['D19','P31','Sorpresa',2,'Reacción a un imprevisto.'],
      ['D20','P40','Reverencia',2.8,'Gracias y cierre de video.'],
      ['D21','P15','Mira arriba',2.6,'Revelá un título arriba de Fixie.'],
      ['D22','P19','Mira a derecha',2.4,'Dirigí la atención hacia el equipo.'],
      ['D23','P36','Arreglado',2.4,'Levanta la llave al terminar.'],
      ['D24','P29','Destornillador',2.8,'Presenta la herramienta.'],
    ];
    for(const [id,pid,name,seconds,note] of specs){
      const n=Number(id.slice(1)),p=data.poses[pid],orig=original[id],tracks={},feet={};
      const stamp=u=>Math.round(seconds*u*10000)/10000;
      const pairs=pts=>pts.map(([u,v])=>[stamp(u),v]);
      const set=(k,...pts)=>{const rest=k==='root_y'?8:data.default[k];tracks[k]=pairs([[0,rest],...pts,[1,rest]])};
      const keepTool=n===23||n===24;
      const restHands=keepTool?{...neutral,L:p.hands.L}:neutral;
      const first=.13+(n%4)*.017,last=.84+(n%3)*.025;
      const exp=[1,9].includes(n)?'E01':p.expression;
      const expressions=[[0,'E01'],[stamp(first),exp],[stamp(last),'E01'],[seconds,'E01']];
      const blink=(u,r=.082)=>[stamp(u)-r,stamp(u)+r];
      const blinks=n===1?[blink(.23),blink(.85,.095)]:n===9?[blink(.62)]:[blink(first),blink(last,.072)];
      if([3,5,6,8,15,16,17,22].includes(n))blinks.splice(1,0,blink(.45+(n%5)*.044,.073));
      let activeHands=n===10?{R:'fist',L:'fist'}:p.hands;
      const midHands={...restHands};
      for(const side of ['R','L'])if(restHands[side]!==activeHands[side])midHands[side]='half';
      const hands=pairs([[0,restHands],[.095,midHands],[n===14?.289:.128,activeHands],[n===14?.724:.865,midHands],[.902,restHands],[1,restHands]]);
      if(orig){
        for(const [k,points] of Object.entries(orig.tracks))tracks[k]=pairs(points.map(([t,v])=>[t/4,v]));
        for(const [side,obj] of Object.entries(orig.feet))feet[side]=Object.fromEntries(Object.entries(obj).map(([k,points])=>[k,pairs(points.map(([t,v])=>[t/4,v]))]));
      }else{
        const side=[12,13,14,18].includes(n)?-1:1;
        set('root_x',[.09,-5*side],[.31,13*side],[.68,9*side],[.92,-3*side]);
        set('root_y',[.11,16],[.32,7],[.59,11],[.84,13]);
        set('body',[.1,-1*side],[.31,2*side],[.68,1*side],[.91,-.6*side]);
      }
      if(n>=11||n===5){
        for(const [k,v] of Object.entries(p.params)){
          const lead=k.startsWith('gaze')?-.125:k==='turn'?-.072:k==='head'||k==='nod'?-.025:k.startsWith('wrist')?.05:0;
          const offset=lead+(k.endsWith('_L')&&n!==15?.022:0);
          const rest=data.default[k];
          set(k,[.14+offset,rest],[.345+offset,v],[.65+offset,v],[.92+offset*.7,rest]);
        }
      }
      if([2,3,4,6,8,10].includes(n)){
        for(const side of ([2,3,8].includes(n)?['L']:['L','R']))set('lift_'+side,[.1,-4],[.3,18],[.58,12],[.78,6]);
      }
      switch(n){
        case 2:set('nod',[.12,-.4],[.33,.35],[.64,-.14]);break;
        case 3:set('turn',[.18,.52],[.4,.33],[.56,.62],[.8,.15]);break;
        case 4:
          for(const [s,sign] of [['R',1],['L',-1]]){
            set('shoulder_'+s,[.1,13*sign],[.266,61*sign],[.42,46*sign],[.63,59*sign],[.9,24*sign]);
            set('elbow_'+s,[.12,-22],[.28,100],[.42,117],[.64,97],[.9,-16]);
          }break;
        case 5:
          set('head',[.11,-2],[.34,6],[.6,4],[.72,7],[.94,-.7]);
          set('gaze_x',[.18,-1],[.42,-.7],[.55,1.3],[.8,.5]);break;
        case 7:
          set('nod',[.12,-.38],[.28,1],[.415,-.21],[.51,.77],[.65,-.11],[.8,.04]);
          set('body',[.25,.32],[.42,-.25],[.52,.21]);
          set('head',[.13,-.25],[.29,.25],[.55,-.27]);break;
        case 8:set('wrist_L',[.2,-6],[.36,21],[.59,-17],[.73,6],[.88,0]);set('nod',[.24,-.24],[.57,.54],[.8,.12]);break;
        case 10:{
          // Trayectoria balística, 0,616 s de vuelo. Sin meseta en la cima.
          const arc=Array.from({length:17},(_,i)=>[.21+i*.28/16,-4*94*i/16*(1-i/16)]);
          set('root_y',[.12,33],...arc.map(([u,y])=>[u,y+8]),[.55,34],[.66,6],[.74,12],[.85,8]);
          for(const side of ['L','R']){
            const m=side==='L'?-1:1;
            feet[side]={y:pairs([[0,0],...arc.map(([u,y])=>[u,y*1.26]),[1,0]]),
              angle:pairs([[0,0],[.21,0],[.34,-m*9],[.49,0],[1,0]])};
            set('shoulder_'+side,[.12,8*m],[.32,59*m],[.46,51*m],[.59,19*m],[.76,29*m]);
            set('elbow_'+side,[.13,-27],[.33,103],[.45,112],[.61,-26],[.76,-16]);
          }
          break;
        }
        case 11:case 12:case 13:{
          const key='elbow_'+(n===11?'L':'R'),v=p.params[key];
          set(key,[.12,-20],[.321,v],[.44,v-9],[.54,v],[.7,v],[.93,-16]);break;
        }
        case 14:case 18:case 23:case 24:{
          const side=n<23?'R':'L',k='wrist_'+side,v=p.params[k];
          set(k,[.17,0],[.38,v+6],[.48,v-4],[.64,v+3],[.78,v-3],[.94,0]);break;
        }
        case 16:set('nod',[.15,-.25],[.37,.72],[.58,.21],[.72,.36]);break;
        case 19:set('root_y',[.08,18],[.23,5],[.46,13],[.69,8]);break;
        case 20:set('root_y',[.13,6],[.36,35],[.55,35],[.84,6]);set('root_x',[.5,0]);set('body',[.5,0]);break;
      }
      if(keepTool){
        // La herramienta permanece erguida incluso al bajar el brazo al costado.
        const rest=arm('L',-182,139,138,1);
        for(const k of Object.keys(rest)){
          const v=p.params[k],r=rest[k];
          tracks[k]=pairs([[0,r],[.10,r],[.32,v],[.47,v+(k==='wrist_L'?7:0)],[.63,v-(k==='wrist_L'?4:0)],[.72,v],[.95,r],[1,r]]);
        }
      }
      out[id]={id,kind:'fixie-dynamic',legacy:orig?.legacy||'A01',name,seconds,fps:30,note,tracks,feet,hands,expressions,blinks};
    }
    return out;
  }
  class StickerController extends D.DynamicController {
    constructor(svg,data,actions){
      super(svg,data,actions);
      svg.setAttribute("viewBox","-110 -107.5 1500 1875");
    }
    render(){
      const notify=this.onFrame;
      this.onFrame=null;
      try{super.render()}finally{this.onFrame=notify}
      const p=this.state.params,n=p.nod||0,t=p.turn||0;
      const attr=(el,v)=>el.setAttribute('transform',v);
      const node=id=>this.node(id);
      // Las placas exteriores conservan el mismo ancho y alto. El plano del visor
      // recorre el casco y, al girar, queda visible un panel lateral.
      const head=node('head'),shell=node('head_shell');
      if(!this.face){
        const layer=document.createElementNS(this.svg.namespaceURI,'g');
        shell.insertBefore(layer,shell.children[2]);
        while(layer.nextElementSibling)layer.append(layer.nextElementSibling);
        this.face=layer;
        this.sidePlate=document.createElementNS(this.svg.namespaceURI,'path');
        this.sidePlate.setAttribute('stroke',ink);
        this.sidePlate.setAttribute('stroke-width','1.4');
        this.sidePlate.setAttribute('fill',paper);
        shell.insertBefore(this.sidePlate,layer);
      }
      attr(head,'translate('+(t*30)+' '+(-334+n*16)+') rotate('+p.head+')');
      const x=t*4,y=n*5;
      for(const group of [this.face,node('visor'),node('eyes')])attr(group,'translate('+x+' '+y+')');
      const seam=shell.children[1],dx=t*3.5;
      seam.setAttribute('d','M'+(26.3+dx)+' '+(31.6+y)+' V'+(28.5+y)+' Q'+(26.3+dx)+' 17 37 13.3 M'+(73.7+dx)+' '+(31.6+y)+' V'+(28.5+y)+' Q'+(73.7+dx)+' 17 63 13.3');
      // El aro superior acompaña la extensión sin separar la cabeza del cuello.
      node('neck').children[0].setAttribute('height',35-Math.min(0,n*12));
      attr(node('neck').children[0],'translate(0 '+Math.min(0,n*12)+')');
      attr(node('head_fin'),'translate('+(t*3)+' '+(-n*1.7)+')');
      this.sidePlate.setAttribute('d','M15.5 32 Q'+(15.5+14*Math.abs(t))+' 28 '+(15.5+7*Math.abs(t))+' 44 Q'+(15.5+9*Math.abs(t))+' 59 15.5 54Z');
      attr(this.sidePlate,t<0?'translate(99.4 0) scale(-1 1)':'translate(0 0)');
      this.sidePlate.style.display=Math.abs(t)<.1?'none':'';
      for(const [s,x,m] of [['R',-216,1],['L',215,-1]]){
        const base='translate('+x+' '+(-218-(p['lift_'+s]||0))+') ';
        attr(node('arm_'+s),base+'rotate('+p['shoulder_'+s]+') scale('+m+' 1)');
        attr(node('shoulder_shell_'+s),base+'scale('+m+' 1)');
        // Mover la misma pieza al frente, sin duplicar IDs ni perder el pivote.
        const hand=node('hand_'+s),fore=node('forearm_'+s),torso=node('torso');
        const front=['think','touch','point'].includes(this.state.hands[s]);
        if(front){
          if(hand.parentNode!==torso)torso.append(hand);
          attr(hand,[node('arm_'+s),fore,hand].map(el=>el.getAttribute('transform')).join(' '));
        }else if(hand.parentNode!==fore)fore.append(hand);
      }
      if(notify)notify({state:this.getState(),time:this.time,playing:this.playing});
      return this;
    }
  }
  return {arm,prepare,actions,StickerController};
});
