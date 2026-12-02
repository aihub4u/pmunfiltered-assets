// Brand stick figure as SVG, posable per frame.
import React from 'react';
import {useCurrentFrame} from 'remotion';
import {C} from './kit';

export type Limb = [number, number]; // [upper angle, lower angle relative], degrees, 0 = straight down
export type Pose = {la: Limb; ra: Limb; ll: Limb; rl: Limb; lean?: number};
export const POSES: Record<string, Pose> = {
  stand: {la: [15, 10], ra: [-15, -10], ll: [8, 0], rl: [-8, 0]},
  point: {la: [15, 10], ra: [-100, -5], ll: [8, 0], rl: [-8, 0]},
  shrug: {la: [60, -110], ra: [-60, 110], ll: [8, 0], rl: [-8, 0]},
  cheer: {la: [150, 15], ra: [-150, -15], ll: [12, 0], rl: [-12, 0]},
  clip: {la: [25, 95], ra: [-30, -80], ll: [8, 0], rl: [-8, 0]},   // holding clipboard in front
  hips: {la: [40, -100], ra: [-40, 100], ll: [10, 0], rl: [-10, 0]},
  sit: {la: [30, 60], ra: [-30, -60], ll: [80, -80], rl: [70, -70]},
  boss: {la: [140, 110], ra: [-140, -110], ll: [95, -10], rl: [80, -5], lean: -12}, // hands behind head, feet up
  panic: {la: [160, 40], ra: [-160, -40], ll: [20, 0], rl: [-20, 0]},
  walk: {la: [25, 10], ra: [-25, -10], ll: [20, 0], rl: [-20, 0]},
};

const rad = (d: number) => (d * Math.PI) / 180;
const seg = (x: number, y: number, a: number, l: number): [number, number] => [x + Math.sin(rad(a)) * l, y + Math.cos(rad(a)) * l];

export const Figure: React.FC<{
  x: number; y: number; s?: number; pose?: Pose | string; mood?: 'happy' | 'smug' | 'shock' | 'stress' | 'calm';
  color?: string; acc?: ('glasses' | 'headset' | 'clipboard' | 'tie' | 'cap' | 'notebook' | 'stopwatch')[]; walk?: boolean; flip?: boolean; bob?: boolean; sweat?: boolean;
}> = ({x, y, s = 1, pose = 'stand', mood = 'happy', color = C.navy, acc = [], walk = false, flip = false, bob = true, sweat = false}) => {
  const f = useCurrentFrame();
  const P: Pose = typeof pose === 'string' ? POSES[pose] : pose;
  const w = walk ? Math.sin(f / 3.2) : 0;
  const by = bob ? Math.abs(Math.sin(f / (walk ? 3.2 : 10))) * (walk ? 10 : 4) : 0;
  const la: Limb = [P.la[0] - w * 30, P.la[1]]; const ra: Limb = [P.ra[0] + w * 30, P.ra[1]];
  const ll: Limb = [P.ll[0] + w * 28, P.ll[1] + Math.max(0, w) * -25]; const rl: Limb = [P.rl[0] - w * 28, P.rl[1] + Math.max(0, -w) * -25];
  const sw = 13; const hip: [number, number] = [0, 0]; const neck: [number, number] = [0, -150];
  const shoulder: [number, number] = [0, -130];
  const limb = (o: [number, number], L: Limb, l1: number, l2: number, side: number) => {
    const a1 = L[0] * side; const e = seg(o[0], o[1], a1, l1); const h = seg(e[0], e[1], a1 + L[1] * side, l2);
    return {d: `M${o[0]} ${o[1]} L${e[0]} ${e[1]} L${h[0]} ${h[1]}`, h};
  };
  const LA = limb(shoulder, la, 70, 66, 1); const RA = limb(shoulder, ra, 70, 66, 1);
  const LL = limb(hip, ll, 82, 80, 1); const RL = limb(hip, rl, 82, 80, 1);
  const blink = f % 90 > 86;
  const head = -205;
  const eye = (ex: number) => mood === 'shock'
    ? <circle cx={ex} cy={head - 6} r={9} fill="#fff" stroke={color} strokeWidth={5} />
    : <ellipse cx={ex} cy={head - 6} rx={6} ry={blink ? 1 : 8} fill={color} />;
  const mouth = {
    happy: <path d={`M-20 ${head + 18} Q0 ${head + 38} 20 ${head + 18}`} stroke={color} strokeWidth={6} fill="none" strokeLinecap="round" />,
    smug: <path d={`M-18 ${head + 22} Q8 ${head + 30} 22 ${head + 14}`} stroke={color} strokeWidth={6} fill="none" strokeLinecap="round" />,
    shock: <ellipse cx={0} cy={head + 26} rx={12} ry={16} fill={color} />,
    stress: <path d={`M-20 ${head + 28} Q-10 ${head + 18} 0 ${head + 28} Q10 ${head + 38} 20 ${head + 28}`} stroke={color} strokeWidth={6} fill="none" strokeLinecap="round" />,
    calm: <path d={`M-16 ${head + 24} L16 ${head + 24}`} stroke={color} strokeWidth={6} strokeLinecap="round" />,
  }[mood];
  return (
    <svg width={500 * s} height={600 * s} viewBox="-250 -330 500 600" style={{position: 'absolute', left: x - 250 * s, top: y - 330 * s - by * s, overflow: 'visible', transform: flip ? 'scaleX(-1)' : undefined}}>
      <g transform={`rotate(${P.lean || 0})`} strokeLinecap="round" strokeLinejoin="round">
        <ellipse cx={0} cy={168} rx={90} ry={14} fill="rgba(0,0,0,0.13)" transform={`translate(0 ${by})`} />
        <path d={LL.d} stroke={color} strokeWidth={sw} fill="none" />
        <path d={RL.d} stroke={color} strokeWidth={sw} fill="none" />
        <path d={`M${hip[0]} ${hip[1]} L${neck[0]} ${neck[1]}`} stroke={color} strokeWidth={sw + 2} />
        {acc.includes('tie') && <path d="M0 -140 L-12 -100 L0 -60 L12 -100 Z" fill={C.coral} stroke={color} strokeWidth={4} />}
        <path d={LA.d} stroke={color} strokeWidth={sw} fill="none" />
        <path d={RA.d} stroke={color} strokeWidth={sw} fill="none" />
        {acc.includes('clipboard') && (
          <g transform={`translate(${(LA.h[0] + RA.h[0]) / 2} ${(LA.h[1] + RA.h[1]) / 2 - 10})`}>
            <rect x={-45} y={-60} width={90} height={115} rx={10} fill={C.white} stroke={color} strokeWidth={6} />
            <rect x={-20} y={-70} width={40} height={18} rx={5} fill={C.amber} stroke={color} strokeWidth={5} />
            {[0, 1, 2].map(i => <path key={i} d={`M-28 ${-28 + i * 26} l10 10 l18 -18`} stroke={C.green} strokeWidth={6} fill="none" />)}
          </g>
        )}
        {acc.includes('notebook') && <rect x={RA.h[0] - 35} y={RA.h[1] - 45} width={70} height={90} rx={8} fill={C.amber} stroke={color} strokeWidth={6} />}
        {acc.includes('stopwatch') && <g transform={`translate(${RA.h[0]} ${RA.h[1]})`}><circle r={32} fill={C.white} stroke={color} strokeWidth={6} /><path d={`M0 0 L${Math.sin(f / 3) * 20} ${-Math.cos(f / 3) * 20}`} stroke={C.coral} strokeWidth={6} /><rect x={-8} y={-46} width={16} height={12} fill={color} /></g>}
        <circle cx={0} cy={head} r={56} fill={C.white} stroke={color} strokeWidth={sw} />
        {eye(-20)}{eye(20)}
        {mouth}
        {acc.includes('glasses') && <g><rect x={-46} y={head - 22} width={40} height={26} rx={8} fill={color} /><rect x={6} y={head - 22} width={40} height={26} rx={8} fill={color} /><path d={`M-6 ${head - 12} L6 ${head - 12}`} stroke={color} strokeWidth={6} /><path d={`M-36 ${head - 16} l10 -4`} stroke="#fff" strokeWidth={4} /></g>}
        {acc.includes('headset') && <g><path d={`M-58 ${head} Q-58 ${head - 74} 0 ${head - 74} Q58 ${head - 74} 58 ${head}`} stroke={color} strokeWidth={9} fill="none" /><rect x={-70} y={head - 14} width={20} height={34} rx={8} fill={C.amber} stroke={color} strokeWidth={4} /><path d={`M-60 ${head + 18} Q-50 ${head + 46} -14 ${head + 40}`} stroke={color} strokeWidth={5} fill="none" /></g>}
        {acc.includes('cap') && <path d={`M-60 ${head - 22} Q0 ${head - 100} 60 ${head - 22} Z M40 ${head - 26} L100 ${head - 16}`} fill={C.amber} stroke={color} strokeWidth={7} />}
        {sweat && <path d={`M62 ${head - 30 + (f % 30)} q8 14 0 22 q-8 -8 0 -22`} fill={C.sky} opacity={1 - (f % 30) / 30} />}
      </g>
    </svg>
  );
};
