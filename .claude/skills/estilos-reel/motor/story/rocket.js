// rocket.js: the master brief. The single source of truth for the showcase.
//
// Every style pack tells THIS story. A style may change how a beat looks, never what it says, when it happens or what must be on screen.
// Loaded by the browser (window.ROCKET_STORY) and by Node (import './story/rocket.js' then globalThis.ROCKET_STORY).
(function () {
  const BEAT = 4;                                   // seconds per beat
  const story = {
    id: 'how-a-rocket-reaches-orbit',
    title: 'How a rocket reaches orbit',
    logline: 'Going up is the easy part. A rocket reaches orbit by burning almost everything it is made of, tipping over, throwing half of itself away, and then falling forever.',
    audience: 'Anyone with 24 seconds and no physics background.',
    duration: 6 * BEAT, fps: 30, size: [720, 1280], beat: BEAT,

    // The hero is the same machine in every style. Units: 1 = the radius of the hull; y = 0 is the base of the hull, up is positive.
    hero: {
      description: 'A stubby two-stage toy-proportioned rocket: white hull, red nose cone, red fins, one round blue window on the upper stage, one red band on the lower stage, a dark ring where the stages join.',
      lower: { from: 0, to: 5 }, interstage: { from: 5, to: 5.5 }, upper: { from: 5.5, to: 7.6 }, nose: { from: 7.6, to: 10 },
      window: { y: 6.7, r: 0.42 }, band: { from: 2.9, to: 3.4 }, oxygenTank: { from: 3.05, to: 4.75 }, fuelTank: { from: 0.45, to: 2.8 },
      mustKeep: ['two stages that visibly separate', 'round window on the upper stage only', 'fins on the lower stage only', 'fuel is the warm colour, oxygen is the cool colour'],
    },

    // *word* marks the one emphasised word of a line. There is no voice track: kit/story-kit.js times the words. Add words: [{ word, key, start, end }] to a beat if you record one.
    beats: [
      { id: 'pad', name: 'On the pad', line: 'How does a rocket reach *orbit?*',
        purpose: 'Ask the question and introduce the hero.',
        mustShow: ['the whole rocket, upright, on a launch pad', 'the question'],
        action: 'The rocket stands still. The world around it is alive (vapour, lights, clouds, crowd, cursor, pen). The frame settles into its final composition in the first second.' },
      { id: 'tanks', name: 'Inside the tanks', line: 'About *90%* of its weight is fuel and oxygen.',
        purpose: 'Show that a rocket is mostly propellant, and that it brings its own oxygen.',
        mustShow: ['the two tanks inside the lower stage, one warm, one cool', 'the number 90%'],
        action: 'The hull opens or turns transparent. Both tanks fill from the bottom while a counter runs from 0 to 90%.' },
      { id: 'liftoff', name: 'Lift-off', line: 'Gas blasts *down,* so the rocket goes up.',
        purpose: 'Explain thrust as action and reaction.',
        mustShow: ['exhaust going down', 'the rocket going up'],
        action: 'A short held breath, ignition at 0.35 s, smoke spreads along the ground, the rocket leaves the pad at 0.9 s and accelerates.' },
      { id: 'turn', name: 'The gravity turn', line: 'Then it tips over, to race *sideways.*',
        purpose: 'The surprise: orbit is about sideways speed, not height.',
        mustShow: ['the rocket tilting from vertical towards horizontal', 'its curved path'],
        action: 'The rocket follows an arc and leans over by about 60 degrees. The sky gets darker as the air gets thinner.' },
      { id: 'staging', name: 'Staging', line: 'Tank empty? *Drop it.* Lighter is faster.',
        purpose: 'Explain why rockets have stages.',
        mustShow: ['the lower stage separating and falling away', 'the upper stage lighting its own engine'],
        action: 'The main engine cuts out, the stages separate at 1.2 s, the lower stage tumbles away, the upper engine lights at 2.0 s and the upper stage pulls ahead.' },
      { id: 'orbit', name: 'Orbit', line: 'At *7.8 km/s,* it falls around the Earth.',
        purpose: 'The answer: orbit is falling without ever landing.',
        mustShow: ['the Earth', 'the orbit path', 'the upper stage going around', 'the number 7.8 km/s'],
        action: 'A calm ending. The upper stage coasts along its orbit with the engine off, the speed counter lands on 7.8 km/s, the last half second holds.' },
    ],

    // Times inside a beat, in seconds from the start of that beat. Every style hits these marks, so the videos can be compared side by side.
    marks: { fill: [0.5, 2.4], ignition: 0.35, liftoff: 0.9, tilt: [0.3, 3.4], separation: 1.2, secondEngine: 2.0, speed: [0.4, 2.2] },

    facts: [
      { claim: 'About 90% of the weight of a rocket going to orbit is propellant (fuel plus oxidiser).', source: 'NASA Glenn Research Center, Beginners Guide to Aeronautics, Ideal Rocket Equation', url: 'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/ideal-rocket-equation', checked: '2026-12-11' },
      { claim: 'A low Earth orbit needs a speed of about 7.8 km/s, roughly 28,000 km/h.', source: 'Wikipedia, Low Earth orbit; Smithsonian How Things Fly gives 28,000 km/h', url: 'https://howthingsfly.si.edu/ask-an-explainer/what-happens-if-satellite-changes-its-speed', checked: '2026-12-11' },
    ],
    simplifications: ['Altitude, speed and fuel curves in chart styles are a simplified ascent profile, not a flight log.', 'The rocket is not to scale, and neither is the height of the orbit above the Earth.', 'Real rockets start to tip over within seconds of lift-off; here the turn gets its own beat.'],
  };

  // ---- derived data -------------------------------------------------------------------------------------------------------------
  // A simplified two-stage ascent, q = 0 (lift-off) to 1 (orbit). Used by the chart styles so their lines agree with each other.
  const clamp = (x) => Math.min(1, Math.max(0, x));
  const STAGE_Q = 0.42;                               // separation happens here on the q axis
  story.telemetry = (q) => {
    q = clamp(q); const a = clamp(q / STAGE_Q), b = clamp((q - STAGE_Q) / (1 - STAGE_Q));
    return {
      minutes: +(q * 9).toFixed(2),                   // a typical ride to orbit takes 8 to 10 minutes
      altitude: 70 * Math.pow(a, 1.9) + 130 * (1 - Math.pow(1 - b, 2.2)),       // km, ends at 200
      speed: 2.4 * Math.pow(a, 1.6) + 5.4 * Math.pow(b, 1.45),                  // km/s, ends at 7.8
      weight: q < STAGE_Q ? 100 - 70 * a : 24 - 18 * b,                         // percent of lift-off weight, with a step at separation
      stage: q < STAGE_Q ? 1 : 2,
    };
  };
  story.stageQ = STAGE_Q;
  globalThis.ROCKET_STORY = story;
})();
