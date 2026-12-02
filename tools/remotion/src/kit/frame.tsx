// Reel chrome: scene transitions, karaoke captions, series progress, brand bug.
import React from 'react';
import {AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig, spring} from 'remotion';
import {C, FONT, clamp} from './kit';

export type Tr = 'whip' | 'zoom' | 'circle' | 'slideUp' | 'glitch' | 'none';
const TF = 8; // transition frames

/** Wrap a scene: applies enter transition at start and exit transition at end. */
export const SceneWrap: React.FC<{dur: number; enter?: Tr; exit?: Tr; children: React.ReactNode}> = ({dur, enter = 'none', exit = 'none', children}) => {
  const f = useCurrentFrame();
  const ein = interpolate(f, [0, TF], [1, 0], {...clamp, easing: Easing.out(Easing.cubic)}); // 1 -> 0 during entry
  const eout = interpolate(f, [dur - TF, dur], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)}); // 0 -> 1 during exit
  let tx = 0, ty = 0, sc = 1, blur = 0, clip: string | undefined, hue = 0;
  const jit = (p: number) => (Math.floor(f / 1.5) % 2 ? 1 : -1) * 60 * p;
  // exit, p: 0 -> 1
  const po = eout;
  if (po > 0) {
    if (exit === 'whip') { tx = -po * 1300; blur = po * 40; }
    if (exit === 'zoom') { sc = 1 + po * 2.5; blur = po * 22; }
    if (exit === 'slideUp') { ty = -po * 1950; }
    if (exit === 'glitch') { tx = jit(po); hue = po * 160; }
  }
  // enter, p: 1 -> 0
  const pi = ein;
  if (pi > 0) {
    if (enter === 'whip') { tx = pi * 1300; blur = pi * 40; }
    if (enter === 'zoom') { sc = 1 + pi * 0.7; blur = pi * 22; }
    if (enter === 'slideUp') { ty = pi * 1950; }
    if (enter === 'circle') { clip = `circle(${(1 - pi) * 120}% at 50% 50%)`; }
    if (enter === 'glitch') { tx = jit(pi); hue = pi * 160; }
  }
  return (
    <AbsoluteFill style={{transform: `translate(${tx}px, ${ty}px) scale(${sc})`, filter: `blur(${blur}px) hue-rotate(${hue}deg)`, clipPath: clip, overflow: 'hidden'}}>
      {children}
    </AbsoluteFill>
  );
};

/** Flash frame at cuts (white, 3 frames) */
export const Flash: React.FC<{at: number[]; color?: string}> = ({at, color = '#fff'}) => {
  const f = useCurrentFrame();
  const o = Math.max(0, ...at.map(a => interpolate(f - a, [-1, 0, 4], [0, 0.55, 0], clamp)));
  return <AbsoluteFill style={{background: color, opacity: o, pointerEvents: 'none'}} />;
};

export type Word = {w: string; s: number; e: number; line: number};

/** Karaoke captions: 2-4 words at a time, active word amber with pop. Positioned in safe zone. */
export const Captions: React.FC<{words: Word[]; y?: number}> = ({words, y = 1395}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const t = f / fps;
  // chunk by line, max 3 words
  const chunks: Word[][] = [];
  let cur: Word[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const next = words[i + 1];
    if (cur.length >= 3 || !next || next.line !== w.line || /[.,:?!]$/.test(w.w)) { chunks.push(cur); cur = []; }
  });
  const ch = chunks.find(c => t >= c[0].s - 0.05 && t < (c[c.length - 1].e + 0.12));
  if (!ch) return null;
  const st = Math.round(ch[0].s * fps);
  const s = spring({frame: f - st, fps, config: {damping: 12, stiffness: 220, mass: 0.5}});
  return (
    <div style={{position: 'absolute', top: y, left: 0, width: 1080, display: 'flex', justifyContent: 'center', gap: 34, flexWrap: 'wrap', padding: '0 60px', boxSizing: 'border-box', transform: `scale(${0.7 + 0.3 * s})`}}>
      {ch.map((w, i) => {
        const active = t >= w.s && t < w.e + 0.05; const ws = Math.round(w.s * fps);
        const p = spring({frame: f - ws, fps, config: {damping: 10, stiffness: 260, mass: 0.4}});
        return (
          <span key={i} style={{fontFamily: FONT, fontWeight: 900, fontSize: 84, color: active ? C.amber : C.white, WebkitTextStroke: `12px ${C.navy}`, paintOrder: 'stroke fill',
            transform: `scale(${active ? 1 + 0.12 * p : 1}) translateY(${active ? -6 : 0}px)`, display: 'inline-block', letterSpacing: -1, textTransform: 'uppercase'}}>{w.w}</span>
        );
      })}
    </div>
  );
};

/** Series progress: "COLLEGE → PM" + 10 segments, current one fills */
export const SeriesBar: React.FC<{step: number; total?: number; label?: string; dark?: boolean}> = ({step, total = 10, label = 'COLLEGE → PM', dark = true}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - 4, fps, config: {damping: 14}});
  return (
    <div style={{position: 'absolute', top: 120, left: 90, width: 900, transform: `translateY(${(1 - s) * -200}px)`}}>
      <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: FONT, fontWeight: 800, fontSize: 34, color: dark ? C.white : C.navy, marginBottom: 14, letterSpacing: 2}}>
        <span>{label}</span><span style={{color: C.amber}}>STEP {step}/{total}</span>
      </div>
      <div style={{display: 'flex', gap: 10}}>
        {Array.from({length: total}, (_, i) => {
          const fill = i < step - 1 ? 1 : i === step - 1 ? interpolate(f, [10, 40], [0, 1], clamp) : 0;
          return <div key={i} style={{flex: 1, height: 14, borderRadius: 7, background: dark ? 'rgba(255,255,255,0.18)' : 'rgba(15,27,45,0.15)', overflow: 'hidden'}}><div style={{width: `${fill * 100}%`, height: '100%', background: C.amber}} /></div>;
        })}
      </div>
    </div>
  );
};

/** Small brand bug bottom-left */
export const Bug: React.FC<{dark?: boolean}> = ({dark = true}) => (
  <div style={{position: 'absolute', left: 60, bottom: 70, fontFamily: FONT, fontWeight: 800, fontSize: 30, color: dark ? 'rgba(255,255,255,0.55)' : 'rgba(15,27,45,0.5)'}}>@pmunfiltered.in</div>
);
