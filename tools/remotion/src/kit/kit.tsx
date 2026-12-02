// PM Unfiltered motion kit: reusable, frame-driven building blocks for Reels.
import React from 'react';
import {
  AbsoluteFill, Audio, Easing, interpolate, random, Sequence, spring, staticFile,
  useCurrentFrame, useVideoConfig,
} from 'remotion';
import {noise2D} from '@remotion/noise';

export const C = {
  navy: '#0F1B2D', navy2: '#182840', amber: '#FFB020', green: '#22C55E', coral: '#FF5A4E',
  paper: '#F7F5F0', white: '#FFFFFF', muted: '#A0ACBE', ink: '#0F1B2D', sky: '#5AB8FF', pink: '#FF7AB6',
};
export const FONT = '"Inter Display", "Inter", "Poppins", sans-serif';
export const EMOJI = '"Noto Color Emoji"';

export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

/** spring 0->1 starting at `delay` frames */
export const useSpring = (delay = 0, cfg: any = {damping: 12, stiffness: 160, mass: 0.7}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return spring({frame: f - delay, fps, config: cfg});
};

/** Pop-in with overshoot + optional rotation wobble */
export const Pop: React.FC<{delay?: number; x?: number; y?: number; rot?: number; from?: number;
  children: React.ReactNode; style?: React.CSSProperties; out?: number}> =
  ({delay = 0, x = 0, y = 0, rot = 0, from = 0, children, style, out}) => {
    const f = useCurrentFrame();
    const s = useSpring(delay, {damping: 9, stiffness: 180, mass: 0.6});
    const o = out !== undefined ? interpolate(f, [out, out + 6], [1, 0], clamp) : 1;
    const sc = from + (1 - from) * s;
    const wob = Math.sin((f - delay) / 4) * 3 * Math.max(0, 1 - (f - delay) / 20);
    if (f < delay) return null;
    return (
      <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${sc * o}) rotate(${rot + wob}deg)`, ...style}}>
        {children}
      </div>
    );
  };

/** Slide in from a side with spring */
export const SlideIn: React.FC<{delay?: number; x: number; y: number; dir?: 'l' | 'r' | 'u' | 'd'; dist?: number; children: React.ReactNode}> =
  ({delay = 0, x, y, dir = 'l', dist = 900, children}) => {
    const s = useSpring(delay, {damping: 14, stiffness: 140});
    const f = useCurrentFrame(); if (f < delay) return null;
    const d = (1 - s) * dist; const dx = dir === 'l' ? -d : dir === 'r' ? d : 0; const dy = dir === 'u' ? -d : dir === 'd' ? d : 0;
    return <div style={{position: 'absolute', left: x, top: y, transform: `translate(calc(-50% + ${dx}px), calc(-50% + ${dy}px))`}}>{children}</div>;
  };

/** Camera: slow push + organic drift + optional shake impulses (frames). Wrap a whole scene. */
export const Camera: React.FC<{dur: number; zoom?: [number, number]; drift?: number; shakes?: number[]; punch?: number[]; children: React.ReactNode}> =
  ({dur, zoom = [1.0, 1.08], drift = 14, shakes = [], punch = [], children}) => {
    const f = useCurrentFrame();
    let z = interpolate(f, [0, dur], zoom, {...clamp, easing: Easing.inOut(Easing.sin)});
    for (const p of punch) { const k = f - p; if (k >= 0 && k < 14) z += 0.09 * Math.exp(-k / 3.5) * (k < 2 ? k / 2 : 1); }
    const dx = noise2D('cx', f / 70, 0) * drift; const dy = noise2D('cy', 0, f / 70) * drift;
    let sx = 0, sy = 0, sr = 0;
    for (const s of shakes) { const k = f - s; if (k >= 0 && k < 12) { const a = 26 * Math.exp(-k / 3); sx += noise2D('sx', k, s) * a; sy += noise2D('sy', s, k) * a; sr += noise2D('sr', k, k) * a / 18; } }
    return <AbsoluteFill style={{transform: `translate(${dx + sx}px, ${dy + sy}px) scale(${z}) rotate(${sr}deg)`}}>{children}</AbsoluteFill>;
  };

/** Background: navy radial with rotating burst rays */
export const BurstBG: React.FC<{c1?: string; c2?: string; ray?: string; speed?: number}> = ({c1 = C.navy2, c2 = C.navy, ray = 'rgba(255,176,32,0.07)', speed = 0.25}) => {
  const f = useCurrentFrame();
  const rays = Array.from({length: 18}, (_, i) => i);
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 42%, ${c1} 0%, ${c2} 70%)`}}>
      <svg width={1080} height={1920} style={{position: 'absolute'}}>
        <g transform={`translate(540 820) rotate(${f * speed})`}>
          {rays.map(i => <path key={i} d="M0 0 L-90 -1600 L90 -1600 Z" fill={ray} transform={`rotate(${i * 20})`} />)}
        </g>
      </svg>
      <Grain />
    </AbsoluteFill>
  );
};

/** Background: warm paper with dot grid that slowly drifts */
export const PaperBG: React.FC<{tint?: string; dots?: string}> = ({tint = C.paper, dots = 'rgba(15,27,45,0.09)'}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: tint, backgroundImage: `radial-gradient(${dots} 3px, transparent 3.5px)`, backgroundSize: '54px 54px', backgroundPosition: `${f * 0.6}px ${f * 0.3}px`}}>
      <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 45%, rgba(255,255,255,0.0) 40%, rgba(15,27,45,0.12) 100%)'}} />
      <Grain />
    </AbsoluteFill>
  );
};

/** Animated film grain (cheap: shifting SVG turbulence) */
export const Grain: React.FC<{o?: number}> = ({o = 0.07}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{opacity: o, mixBlendMode: 'overlay', pointerEvents: 'none'}}>
      <svg width={1080} height={1920}>
        <filter id={`g${f % 4}`}><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} seed={f % 4} /></filter>
        <rect width="100%" height="100%" filter={`url(#g${f % 4})`} />
      </svg>
    </AbsoluteFill>
  );
};

/** Kinetic headline: words drop in one by one with squash, optional highlight words */
export const Kinetic: React.FC<{text: string; y: number; size?: number; delay?: number; gap?: number; color?: string; hi?: string[]; hiColor?: string; stroke?: string; maxW?: number; drop?: number}> =
  ({text, y, size = 120, delay = 0, gap = 4, color = C.white, hi = [], hiColor = C.amber, stroke, maxW = 960, drop = 60}) => {
    const f = useCurrentFrame(); const {fps} = useVideoConfig();
    const words = text.split(' ');
    return (
      <div style={{position: 'absolute', top: y, left: 540, transform: 'translateX(-50%)', width: maxW, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: `0 ${size * 0.28}px`, lineHeight: 1.02}}>
        {words.map((w, i) => {
          const d = delay + i * gap; const s = spring({frame: f - d, fps, config: {damping: 10, stiffness: 200, mass: 0.6}});
          const isHi = hi.includes(w.replace(/[^\p{L}\p{N}]/gu, ''));
          const sy = interpolate(s, [0, 0.6, 1], [2.2, 0.85, 1]); const sx = interpolate(s, [0, 0.6, 1], [0.4, 1.12, 1]);
          return (
            <span key={i} style={{display: 'inline-block', fontFamily: FONT, fontWeight: 900, fontSize: size, color: isHi ? hiColor : color,
              opacity: f < d ? 0 : 1, transform: `translateY(${(1 - s) * -drop}px) scale(${drop ? sx : 0.3 + 0.7 * s},${drop ? sy : 0.3 + 0.7 * s})`, transformOrigin: drop ? '50% 100%' : '50% 50%',
              WebkitTextStroke: stroke ? `${size / 22}px ${stroke}` : undefined, paintOrder: 'stroke fill', textShadow: stroke ? undefined : '0 10px 0 rgba(0,0,0,0.25)', letterSpacing: -size * 0.02}}>{w}</span>
          );
        })}
      </div>
    );
  };

/** Typewriter text */
export const Typewriter: React.FC<{text: string; delay?: number; cps?: number; style?: React.CSSProperties}> = ({text, delay = 0, cps = 30, style}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const n = Math.max(0, Math.floor((f - delay) / fps * cps));
  const caret = Math.floor(f / 8) % 2 === 0 && n < text.length;
  return <span style={style}>{text.slice(0, n)}{caret ? '|' : ''}</span>;
};

/** Draw an SVG path on (stroke-dashoffset) */
export const Draw: React.FC<{d: string; delay?: number; dur?: number; color?: string; w?: number; len?: number; vb?: string; width?: number; height?: number; style?: React.CSSProperties}> =
  ({d, delay = 0, dur = 12, color = C.coral, w = 28, len = 2000, vb = '0 0 1080 1920', width = 1080, height = 1920, style}) => {
    const f = useCurrentFrame();
    const p = interpolate(f, [delay, delay + dur], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
    if (f < delay) return null;
    return (
      <svg viewBox={vb} width={width} height={height} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', ...style}}>
        <path d={d} fill="none" stroke={color} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />
      </svg>
    );
  };

/** Rubber stamp: slams from big, rotates, leaves dust ring */
export const Stamp: React.FC<{text: string; x: number; y: number; delay?: number; color?: string; rot?: number; size?: number}> =
  ({text, x, y, delay = 0, color = C.coral, rot = -12, size = 110}) => {
    const f = useCurrentFrame(); if (f < delay) return null;
    const k = f - delay; const sc = interpolate(k, [0, 5, 8, 11], [3.2, 0.92, 1.05, 1], clamp);
    const o = interpolate(k, [0, 3], [0, 1], clamp);
    const ring = interpolate(k, [4, 20], [0.6, 1.8], clamp); const ro = interpolate(k, [4, 20], [0.6, 0], clamp);
    return (
      <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(${rot}deg)`}}>
        <div style={{position: 'absolute', left: '50%', top: '50%', width: 520, height: 520, marginLeft: -260, marginTop: -260, borderRadius: '50%', border: `10px solid ${color}`, opacity: ro, transform: `scale(${ring})`}} />
        <div style={{transform: `scale(${sc})`, opacity: o, border: `${size / 11}px solid ${color}`, borderRadius: 24, padding: `${size * 0.08}px ${size * 0.3}px`, color, fontFamily: FONT, fontWeight: 900, fontSize: size, letterSpacing: 4, background: 'rgba(255,255,255,0.94)', whiteSpace: 'nowrap', boxShadow: '0 14px 0 rgba(0,0,0,0.25)'}}>{text}</div>
      </div>
    );
  };

/** Emoji sticker with white die-cut border + drop shadow + gentle float */
export const Sticker: React.FC<{e: string; size?: number; float?: boolean; seed?: number}> = ({e, size = 150, float = true, seed = 1}) => {
  const f = useCurrentFrame();
  const fy = float ? Math.sin(f / 13 + seed) * 8 : 0; const fr = float ? Math.sin(f / 19 + seed * 2) * 4 : 0;
  const s = size / 22;
  const sh = [[s, 0], [-s, 0], [0, s], [0, -s], [s * .7, s * .7], [-s * .7, s * .7], [s * .7, -s * .7], [-s * .7, -s * .7]].map(([a, b]) => `${a}px ${b}px 0 #fff`).join(',');
  return <div style={{fontFamily: EMOJI, fontSize: size, lineHeight: 1, transform: `translateY(${fy}px) rotate(${fr}deg)`, textShadow: sh, filter: 'drop-shadow(0 14px 10px rgba(0,0,0,0.28))'}}>{e}</div>;
};

/** Card with spring pop, used for tiles / notes */
export const Card: React.FC<{w: number; h?: number; bg?: string; children: React.ReactNode; tilt?: number; style?: React.CSSProperties}> = ({w, h, bg = C.white, children, tilt = 0, style}) => (
  <div style={{width: w, height: h, background: bg, borderRadius: 34, boxShadow: '0 22px 0 rgba(15,27,45,0.18), 0 30px 60px rgba(0,0,0,0.18)', border: `6px solid ${C.navy}`, transform: `rotate(${tilt}deg)`, padding: 34, boxSizing: 'border-box', fontFamily: FONT, color: C.navy, ...style}}>{children}</div>
);

/** Pill label */
export const Pill: React.FC<{text: string; bg?: string; fg?: string; size?: number}> = ({text, bg = C.amber, fg = C.navy, size = 40}) => (
  <div style={{background: bg, color: fg, fontFamily: FONT, fontWeight: 800, fontSize: size, padding: `${size * 0.3}px ${size * 0.75}px`, borderRadius: 999, whiteSpace: 'nowrap', boxShadow: '0 8px 0 rgba(0,0,0,0.2)'}}>{text}</div>
);

/** Confetti burst at frame `at` */
export const Confetti: React.FC<{at: number; x?: number; y?: number; n?: number}> = ({at, x = 540, y = 900, n = 70}) => {
  const f = useCurrentFrame(); const k = f - at; if (k < 0 || k > 70) return null;
  const cols = [C.amber, C.coral, C.green, C.sky, C.pink, C.white];
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {Array.from({length: n}, (_, i) => {
        const a = random(`a${i}${at}`) * Math.PI * 2; const v = 18 + random(`v${i}${at}`) * 30;
        const px = x + Math.cos(a) * v * k * 0.9; const py = y + Math.sin(a) * v * k * 0.9 - 0 + 0.6 * k * k;
        const r = k * (10 + random(`r${i}`) * 20); const o = interpolate(k, [45, 70], [1, 0], clamp);
        return <div key={i} style={{position: 'absolute', left: px, top: py, width: 18, height: 30, background: cols[i % cols.length], opacity: o, transform: `rotate(${r}deg) scaleX(${Math.cos(k / 3 + i)})`, borderRadius: 4}} />;
      })}
    </AbsoluteFill>
  );
};

/** Expanding ring "impact" */
export const Ring: React.FC<{at: number; x: number; y: number; color?: string}> = ({at, x, y, color = C.amber}) => {
  const f = useCurrentFrame(); const k = f - at; if (k < 0 || k > 18) return null;
  const s = interpolate(k, [0, 18], [0.2, 1.6], {easing: Easing.out(Easing.cubic)}); const o = interpolate(k, [0, 18], [1, 0]);
  return <div style={{position: 'absolute', left: x - 200, top: y - 200, width: 400, height: 400, borderRadius: '50%', border: `14px solid ${color}`, transform: `scale(${s})`, opacity: o}} />;
};

/** Speed lines (comic) for emphasis */
export const SpeedLines: React.FC<{o?: number; color?: string}> = ({o = 0.5, color = C.white}) => {
  const f = useCurrentFrame();
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', opacity: o}}>
      {Array.from({length: 40}, (_, i) => {
        const a = (i / 40) * Math.PI * 2 + random(`sl${i}`) * 0.1; const r0 = 520 + random(`r${i}${Math.floor(f / 2)}`) * 160;
        return <line key={i} x1={540 + Math.cos(a) * r0} y1={900 + Math.sin(a) * r0} x2={540 + Math.cos(a) * 1500} y2={900 + Math.sin(a) * 1500} stroke={color} strokeWidth={6 + random(`w${i}`) * 10} />;
      })}
    </svg>
  );
};

/** Sound effect at a frame */
export const Sfx: React.FC<{at: number; name: string; vol?: number}> = ({at, name, vol = 0.6}) => (
  <Sequence from={Math.max(0, Math.round(at))} layout="none"><Audio src={staticFile(`sfx/${name}.wav`)} volume={vol} /></Sequence>
);
