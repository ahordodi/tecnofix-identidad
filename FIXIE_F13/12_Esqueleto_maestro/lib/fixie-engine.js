/* Fixie F13 · Motor 2D determinista v1.1.1. Sin dependencias. */
(function (global, factory) {
  'use strict';
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else global.FixieEngine = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  const own = (obj, key) => Object.prototype.hasOwnProperty.call(obj, key);
  const object = value => value !== null && typeof value === 'object' && !Array.isArray(value);
  const copy = value => JSON.parse(JSON.stringify(value));
  const curves = {
    smoothstep: u => u * u * (3 - 2 * u),
    linear: u => u,
    easeInQuad: u => u * u,
    easeOutCubic: u => 1 - (1 - u) ** 3,
    easeInOutSine: u => (1 - Math.cos(Math.PI * u)) / 2
  };
  function number(value, label) {
    if (typeof value !== 'number' || !Number.isFinite(value)) throw new Error(label + ': se necesita un número finito');
    return value;
  }
  function validateControls(params, data) {
    if (!object(params)) throw new Error('params debe ser un objeto');
    for (const [key, value] of Object.entries(params)) {
      if (!own(data.default, key)) throw new Error('Control desconocido: ' + key);
      number(value, key);
      const rule = data.controls && data.controls[key];
      if (rule && (value < rule.min || value > rule.max)) throw new Error(`${key}: fuera de ${rule.min}..${rule.max}`);
    }
    return true;
  }
  function normalizeClip(clip, data) {
    if (!object(clip)) throw new Error('La acción debe ser un objeto');
    const seconds = number(clip.seconds, 'seconds'), fps = number(clip.fps ?? 24, 'fps');
    if (!(seconds > 0 && seconds <= 120) || !Number.isInteger(fps) || fps < 1 || fps > 60) throw new Error('Duración 0..120 s y fps entero 1..60');
    const stateMode = clip.stateMode ?? 'midpoint', ease = clip.ease ?? 'smoothstep';
    if (!['midpoint', 'hold'].includes(stateMode)) throw new Error('stateMode debe ser midpoint o hold');
    if (!own(curves, ease)) throw new Error('Curva desconocida: ' + ease);
    if (!Array.isArray(clip.frames) || clip.frames.length < 2) throw new Error('Se necesitan al menos dos keyframes');
    let previous = -1;
    const frames = clip.frames.map(spec => {
      if (!object(spec)) throw new Error('Cada keyframe debe ser un objeto');
      const t = number(spec.t, 't');
      if (t < 0 || t > seconds || t <= previous) throw new Error('Los tiempos deben crecer estrictamente dentro de la duración');
      previous = t;
      let pose = {};
      if (own(spec, 'pose')) {
        if (!own(data.poses, spec.pose)) throw new Error('Pose desconocida: ' + spec.pose);
        pose = data.poses[spec.pose];
      }
      if (spec.params !== undefined && !object(spec.params)) throw new Error('params debe ser un objeto');
      if (spec.hands !== undefined && !object(spec.hands)) throw new Error('hands debe ser un objeto');
      const params = {...data.default, ...pose.params, ...spec.params};
      validateControls(params, data);
      const expression = spec.expression ?? pose.expression ?? 'E01';
      if (!own(data.expressions, expression)) throw new Error('Expresión desconocida: ' + expression);
      const hands = {R: 'relaxed', L: 'relaxed', ...pose.hands, ...spec.hands};
      if (Object.keys(hands).sort().join(',') !== 'L,R' || Object.values(hands).some(h => !own(data.hands, h))) throw new Error('Mano o lado desconocido');
      const arrival = spec.ease ?? ease;
      if (!own(curves, arrival)) throw new Error('Curva desconocida: ' + arrival);
      return {t, params, expression, hands, ease: arrival};
    });
    if (frames[0].t !== 0 || frames[frames.length - 1].t !== seconds) throw new Error('El primer keyframe debe estar en 0 y el último en seconds');
    const blinks = clip.blinks ?? [];
    if (!Array.isArray(blinks)) throw new Error('blinks debe ser una lista');
    for (const interval of blinks) {
      if (!Array.isArray(interval) || interval.length !== 2) throw new Error('Cada parpadeo es [inicio, fin]');
      const start = number(interval[0], 'inicio de parpadeo'), end = number(interval[1], 'fin de parpadeo');
      if (!(start >= 0 && start < end && end <= seconds)) throw new Error('Intervalo de parpadeo inválido');
    }
    return {name: clip.name ?? 'Mi acción', seconds, fps, stateMode, ease, frames, blinks: copy(blinks)};
  }
  function sampleNormalized(clip, time, data) {
    const t = Math.max(0, Math.min(number(time, 'tiempo'), clip.seconds)), keys = clip.frames;
    let lo = keys[0], hi = keys[keys.length - 1];
    for (let i = 0; i < keys.length - 1; i++) if (keys[i].t <= t && t <= keys[i + 1].t) {lo = keys[i]; hi = keys[i + 1]; break;}
    const u = (t - lo.t) / (hi.t - lo.t), v = curves[hi.ease](u), params = {};
    for (const key of Object.keys(data.default)) params[key] = lo.params[key] + (hi.params[key] - lo.params[key]) * v;
    for (const [start, end] of clip.blinks) if (t >= start && t <= end) params.blink = Math.max(params.blink, Math.sin(Math.PI * (t - start) / (end - start)) ** 2);
    const categorical = (clip.stateMode === 'midpoint' ? u >= .5 : t >= hi.t) ? hi : lo;
    return {params, expression: categorical.expression, hands: {...categorical.hands}};
  }
  function sampleClip(clip, time, data) {return sampleNormalized(normalizeClip(clip, data), time, data);}

  const joints = {body: 'torso', head: 'head', shoulder_R: 'arm_R', elbow_R: 'forearm_R', wrist_R: 'hand_R', shoulder_L: 'arm_L', elbow_L: 'forearm_L', wrist_L: 'hand_L', hip_R: 'leg_R', knee_R: 'shin_R', ankle_R: 'foot_R', hip_L: 'leg_L', knee_L: 'shin_L', ankle_L: 'foot_L'};
  let serial = 0;
  function isolateIds(svg) {
    const prefix = `fixie${++serial}_`, renamed = new Map(), nodes = new Map();
    for (const element of svg.querySelectorAll('[id]')) {
      const old = element.id, original = element.getAttribute('data-fixie-id') || old;
      renamed.set(old, prefix + original); nodes.set(original, element);
      element.setAttribute('data-fixie-id', original); element.id = prefix + original;
    }
    for (const element of [svg, ...svg.querySelectorAll('*')]) for (const attr of [...element.attributes]) {
      const value = attr.value.replace(/url\(#([^)]+)\)/g, (match, id) => renamed.has(id) ? `url(#${renamed.get(id)})` : match);
      if (value !== attr.value) element.setAttribute(attr.name, value);
    }
    return nodes;
  }
  function eyeMarkup(e) {
    if (e.kind === 'arc') return `<path d="M${e.cx-e.w/2} ${e.cy+e.h/2} Q${e.cx} ${e.cy-e.h} ${e.cx+e.w/2} ${e.cy+e.h/2}" fill="none" stroke="#F7F4ED" stroke-width="3.4" stroke-linecap="round"/>`;
    return `<rect x="${e.cx-e.w/2}" y="${e.cy-e.h/2}" width="${e.w}" height="${e.h}" rx="${Math.min(e.w/2,e.h/2)}" fill="#F7F4ED"/>`;
  }
  class Controller {
    constructor(svg, data) {
      if (!svg || svg.namespaceURI !== 'http://www.w3.org/2000/svg') throw new Error('Se necesita el SVG del rig, insertado dentro del documento');
      if (svg.__fixieController) throw new Error('Este SVG ya tiene un controlador');
      this.svg = svg; this.data = data; this.nodes = isolateIds(svg); this.clips = new Map();
      for (const [id, clip] of Object.entries(data.animations)) this.clips.set(id, normalizeClip(clip, data));
      this.state = {params: {...data.default}, expression: 'E01', hands: {R: 'relaxed', L: 'relaxed'}};
      this.playing = false; this.time = 0; this.onFrame = null; this._active = null; this._finish = null;
      this._raf = 0; this._blinkRaf = 0; this._manualBlink = 0; this._hands = {R: null, L: null}; this._expression = null;
      svg.__fixieController = this; this.render();
    }
    node(id) {const element = this.nodes.get(id); if (!element) throw new Error('Falta pieza del rig: ' + id); return element;}
    getState() {return copy(this.state);}
    addClip(id, clip) {
      if (typeof id !== 'string' || !/^[A-Za-z][A-Za-z0-9_-]{0,63}$/.test(id)) throw new Error('Identificador de acción inválido');
      this.clips.set(id, normalizeClip(clip, this.data)); return this;
    }
    _resolve(ref) {
      if (ref && ref === this._active) return ref;
      if (typeof ref !== 'string') return normalizeClip(ref, this.data);
      if (!this.clips.has(ref)) throw new Error('Acción desconocida: ' + ref);
      return this.clips.get(ref);
    }
    _cancelBlink() {cancelAnimationFrame(this._blinkRaf); this._blinkRaf = 0; this._manualBlink = 0;}
    pause() {
      cancelAnimationFrame(this._raf); this._raf = 0; this.playing = false;
      if (this._finish) {const resolve = this._finish; this._finish = null; resolve({finished: false});}
      return this;
    }
    setState(state) {
      const params = {...this.data.default, ...state.params}; validateControls(params, this.data);
      if (!own(this.data.expressions, state.expression)) throw new Error('Expresión desconocida: ' + state.expression);
      const hands = {R: 'relaxed', L: 'relaxed', ...state.hands};
      if (Object.keys(hands).sort().join(',') !== 'L,R' || Object.values(hands).some(h => !own(this.data.hands, h))) throw new Error('Mano o lado desconocido');
      this.pause(); this._cancelBlink(); this.state = {params, expression: state.expression, hands}; this._active = null; this.time = 0; return this.render();
    }
    setPose(id) {
      if (!own(this.data.poses, id)) throw new Error('Pose desconocida: ' + id);
      return this.setState(this.data.poses[id]);
    }
    setControls(params) {validateControls(params, this.data); return this.setState({...this.state, params: {...this.state.params, ...params}});}
    setExpression(id) {return this.setState({...this.state, expression: id});}
    setHands(hands) {return this.setState({...this.state, hands: {...this.state.hands, ...hands}});}
    lookAt(x, y) {return this.setControls({gaze_x: x, gaze_y: y});}
    // Punto de extensión del muestreo. Las acciones v1.1 conservan su cálculo.
    _sampleClip(clip, time) {return sampleNormalized(clip, time, this.data);}
    render() {
      const p = this.state.params;
      for (const [key, id] of Object.entries(joints)) {
        const element = this.node(id), d = element.dataset;
        element.setAttribute('transform', `translate(${d.pivotX} ${d.pivotY}) rotate(${p[key]}) scale(${d.mirror} 1)`);
      }
      const origin = this.data.root_origin || [97, 75];
      this.node('fixie_root').setAttribute('transform', `translate(${origin[0]+p.root_x} ${origin[1]+p.root_y})`);
      if (this._expression !== this.state.expression) this.data.expressions[this.state.expression].eyes.forEach((eye, i) => {
        const element = this.node('eye_' + (i === 0 ? 'R' : 'L'));
        element.innerHTML = eyeMarkup(eye); element.setAttribute('transform', `rotate(${eye.rot} ${eye.cx} ${eye.cy})`);
      });
      this._expression = this.state.expression;
      this.node('eyes_gaze').setAttribute('transform', `translate(${p.gaze_x} ${p.gaze_y})`);
      this.node('eyes_blink').setAttribute('transform', `translate(0 44.7) scale(1 ${Math.max(.025,1-Math.max(p.blink,this._manualBlink))}) translate(0 -44.7)`);
      for (const side of ['R', 'L']) if (this._hands[side] !== this.state.hands[side]) {
        this.node('hand_' + side + '_shape').innerHTML = this.data.hands[this.state.hands[side]]; this._hands[side] = this.state.hands[side];
      }
      if (this.onFrame) this.onFrame({state: this.getState(), time: this.time, playing: this.playing});
      return this;
    }
    renderAt(ref, time) {
      const clip = this._resolve(ref); number(time, 'tiempo'); this.pause(); this._cancelBlink();
      this._active = clip; this.time = Math.max(0, Math.min(time, clip.seconds));
      this.state = this._sampleClip(clip, this.time); return this.render();
    }
    seek(time) {if (!this._active) throw new Error('Elegí una acción antes de seek'); return this.renderAt(this._active, time);}
    play(ref = this._active, {loop = true, speed = 1} = {}) {
      const clip = this._resolve(ref); number(speed, 'speed'); if (speed <= 0 || speed > 4) throw new Error('speed debe ser mayor que 0 y hasta 4');
      const offset = this._active === clip && this.time < clip.seconds ? this.time : 0;
      this.pause(); this._cancelBlink(); this._active = clip; this.playing = true;
      const start = performance.now();
      const tick = now => {
        if (!this.playing) return;
        const elapsed = offset + (now - start) / 1000 * speed;
        this.time = loop ? elapsed % clip.seconds : Math.min(elapsed, clip.seconds);
        this.state = this._sampleClip(clip, this.time);
        if (!loop && elapsed >= clip.seconds) {
          this.playing = false; this._raf = 0; this.render();
          if (this._finish) {const resolve = this._finish; this._finish = null; resolve({finished: true});}
        } else {this.render(); this._raf = requestAnimationFrame(tick);}
      };
      this._raf = requestAnimationFrame(tick); return this;
    }
    playOnce(ref, {speed = 1} = {}) {
      return new Promise((resolve, reject) => {
        try {this.renderAt(ref, 0); this.play(this._active, {loop: false, speed}); this._finish = resolve;}
        catch (error) {reject(error);}
      });
    }
    async playSequence(refs, {speed = 1} = {}) {
      for (const ref of refs) if (!(await this.playOnce(ref, {speed})).finished) return {finished: false};
      return {finished: true};
    }
    transitionToPose(id, {seconds = .6, ease = 'smoothstep'} = {}) {
      const clip = {seconds, fps: 24, ease, stateMode: 'midpoint', frames: [{t: 0, ...this.getState()}, {t: seconds, pose: id}], blinks: []};
      return this.playOnce(clip);
    }
    blink({seconds = .19} = {}) {
      number(seconds, 'seconds'); if (!(seconds > 0 && seconds <= 2)) throw new Error('Parpadeo de 0..2 s');
      this._cancelBlink(); const start = performance.now();
      const tick = now => {
        const u = (now - start) / (seconds * 1000); this._manualBlink = u < 1 ? Math.sin(Math.PI * u) ** 2 : 0;
        this.render(); this._blinkRaf = u < 1 ? requestAnimationFrame(tick) : 0;
      };
      this._blinkRaf = requestAnimationFrame(tick); return this;
    }
    getSVG() {
      const result = this.svg.cloneNode(true), [w, h] = this.data.canvas || [1280, 1600];
      result.setAttribute('width', w); result.setAttribute('height', h); result.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
      return new XMLSerializer().serializeToString(result);
    }
    async exportPNG({width = 1280, height = 1600, background = 'transparent'} = {}) {
      if (![width, height].every(n => Number.isInteger(n) && n > 0 && n <= 4096)) throw new Error('Dimensiones enteras de 1..4096 px');
      if (!['transparent', 'paper'].includes(background)) throw new Error('Fondo: transparent o paper');
      const image = new Image(); image.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(this.getSVG()); await image.decode();
      const canvas = document.createElement('canvas'); canvas.width = width; canvas.height = height;
      const context = canvas.getContext('2d'), [w, h] = this.data.canvas || [1280, 1600], scale = Math.min(width/w, height/h);
      if (background === 'paper') {context.fillStyle = '#F7F4ED'; context.fillRect(0, 0, width, height);}
      context.drawImage(image, (width-w*scale)/2, (height-h*scale)/2, w*scale, h*scale);
      return canvas.toDataURL('image/png');
    }
    destroy() {this.pause(); this._cancelBlink(); this.onFrame = null; delete this.svg.__fixieController;}
  }
  return {version: '1.1.1', createController: (svg, data) => new Controller(svg, data), Controller, normalizeClip, sampleClip, validateControls, easing: curves};
});
