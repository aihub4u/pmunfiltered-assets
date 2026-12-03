// College to PM, Episode 1: "PM = Boss? No."
import React from 'react';
import {AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig, spring, Easing} from 'remotion';
import {C, FONT, clamp, Camera, BurstBG, PaperBG, Kinetic, Pop, SlideIn, Draw, Stamp, Sticker, Card, Pill, Confetti, Ring, SpeedLines, Sfx, Typewriter} from '../kit/kit';
import {Figure} from '../kit/figure';
import {SceneWrap, Captions, SeriesBar, Bug, Flash, Tr} from '../kit/frame';
import T from '../data/college-ep1.json';

const at = (D: number, p: number) => Math.round(D * p);

// ---------- Scene 0: hook ----------
const Hook: React.FC<{D: number}> = ({D}) => {
  const no = at(D, 0.5); const f = useCurrentFrame();
  return (
    <>
      <Camera dur={D} zoom={[1.06, 1.0]} shakes={[10, no]} punch={[10, no]}>
        <BurstBG />
        {f >= no && f < no + 10 && <SpeedLines o={0.35} />}
        <Kinetic text="PM = BOSS?" y={400} size={210} gap={3} hi={['BOSS']} drop={0} />
        <div style={{position: 'absolute', inset: 0, transform: 'translateY(40px)'}}><Chair /></div>
        <Figure x={540} y={1120} s={1.0} pose="boss" mood="smug" acc={['glasses', 'tie']} />
        <Pop delay={14} x={830} y={860}><Sticker e="👑" size={130} seed={2} /></Pop>
        <Pop delay={18} x={240} y={880}><Sticker e="📢" size={120} seed={4} /></Pop>
        <Stamp text="NO." x={540} y={1000} delay={no} size={230} rot={-10} />
        <Ring at={no + 3} x={540} y={1010} color={C.coral} />
      </Camera>
      <SeriesBar step={1} />
      <Sfx at={0} name="pop" vol={0.5} /><Sfx at={5} name="pop" vol={0.5} /><Sfx at={10} name="boom" vol={0.7} />
      <Sfx at={no} name="stamp" vol={0.9} /><Sfx at={no - 2} name="scratch" vol={0.35} />
    </>
  );
};

// ---------- Scene 1: the myth ----------
const Chair: React.FC = () => (
  <svg width={1080} height={1920} style={{position: 'absolute'}}>
    <rect x={330} y={760} width={420} height={470} rx={70} fill={C.coral} stroke={C.navy} strokeWidth={10} />
    <rect x={300} y={1080} width={480} height={90} rx={40} fill="#E04A40" stroke={C.navy} strokeWidth={10} />
    <path d="M540 1170 L540 1290 M440 1300 L640 1300" stroke={C.navy} strokeWidth={14} strokeLinecap="round" />
  </svg>
);
const Myth: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame(); const x1 = at(D, 0.58);
  const planes = [0, 1, 2, 3, 4, 5];
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.1]} shakes={[x1]} punch={[x1]}>
        <BurstBG c1="#22324D" ray="rgba(255,255,255,0.04)" />
        <Pop delay={2} x={540} y={330}><Pill text="THE MYTH" bg={C.coral} fg={C.white} size={56} /></Pop>
        <Chair />
        <Figure x={540} y={1080} s={1.0} pose="boss" mood="smug" acc={['glasses', 'tie']} color={C.navy} />
        {planes.map(i => {
          const st = at(D, 0.18) + i * 5; const k = f - st; if (k < 0) return null;
          const dir = i % 2 ? 1 : -1; const px = 540 + dir * k * 30; const py = 760 - k * 6 + Math.sin(k / 3 + i) * 20;
          return <div key={i} style={{position: 'absolute', left: px, top: py - i * 40, transform: `rotate(${dir * (20 + k)}deg)`, opacity: interpolate(k, [20, 32], [1, 0], clamp)}}><Sticker e="📄" size={90} float={false} /></div>;
        })}
        <Pop delay={at(D, 0.12)} x={760} y={560} rot={6}>
          <div style={{background: C.white, border: `7px solid ${C.navy}`, borderRadius: 40, padding: '24px 40px', fontFamily: FONT, fontWeight: 900, fontSize: 70, color: C.navy, boxShadow: '0 12px 0 rgba(0,0,0,0.25)'}}>Do it. <span style={{color: C.coral}}>NOW.</span></div>
        </Pop>
        <Draw d="M300 650 L780 1260" delay={x1} dur={7} w={46} />
        <Draw d="M780 650 L300 1260" delay={x1 + 5} dur={7} w={46} />
      </Camera>
      <Sfx at={2} name="pop" /><Sfx at={at(D, 0.12)} name="pop" />
      {planes.map(i => <Sfx key={i} at={at(D, 0.18) + i * 5} name="whoosh" vol={0.15} />)}
      <Sfx at={x1} name="buzz" vol={0.55} />
    </>
  );
};

// ---------- Scene 2: reality = wedding planner ----------
const Garland: React.FC<{y: number; sag?: number}> = ({y, sag = 120}) => {
  const f = useCurrentFrame(); const sw = Math.sin(f / 18) * 12;
  return (
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      {Array.from({length: 24}, (_, i) => {
        const u = i / 23; const x = u * 1080; const yy = y + Math.sin(u * Math.PI) * (sag + sw);
        return <circle key={i} cx={x} cy={yy} r={26} fill={i % 2 ? '#FF9F1C' : '#FFD23F'} stroke="#E07A00" strokeWidth={4} />;
      })}
      {Array.from({length: 10}, (_, i) => {
        const x = 60 + i * 107; const on = (Math.floor(f / 6) + i) % 3 !== 0;
        return <g key={i}><line x1={x} y1={y} x2={x} y2={y + 60 + (i % 3) * 30} stroke="#E07A00" strokeWidth={3} /><circle cx={x} cy={y + 70 + (i % 3) * 30} r={10} fill={on ? '#FFF3A0' : '#C9B26A'} style={{filter: on ? 'drop-shadow(0 0 10px #FFE066)' : undefined}} /></g>;
      })}
    </svg>
  );
};
const Reality: React.FC<{D: number}> = ({D}) => {
  const t1 = at(D, 0.25);
  return (
    <>
      <Camera dur={D} zoom={[1.08, 1.0]} punch={[t1]}>
        <PaperBG tint="#FFF6E6" />
        <Garland y={-40} />
        <Pop delay={2} x={540} y={380}><Pill text="REALITY" bg={C.green} fg={C.white} size={56} /></Pop>
        <Kinetic text="Wedding planner of IT" y={470} size={128} color={C.navy} hi={['planner', 'IT']} hiColor={C.coral} delay={t1} gap={4} />
        <Figure x={540} y={1210} s={1.05} pose="clip" mood="happy" acc={['headset', 'clipboard']} />
        <Pop delay={t1 + 14} x={210} y={1000}><Sticker e="💍" size={130} seed={1} /></Pop>
        <Pop delay={t1 + 18} x={870} y={980}><Sticker e="🎉" size={130} seed={3} /></Pop>
        <Pop delay={t1 + 22} x={860} y={1250}><Sticker e="🪔" size={110} seed={5} /></Pop>
      </Camera>
      <Sfx at={2} name="pop" /><Sfx at={t1} name="ding" vol={0.4} />
      <Sfx at={t1 + 14} name="pop" vol={0.4} /><Sfx at={t1 + 18} name="pop" vol={0.4} /><Sfx at={t1 + 22} name="pop" vol={0.4} />
    </>
  );
};

// ---------- Scene 3: wedding chaos, still on time ----------
const Dots: React.FC = () => { const f = useCurrentFrame(); return <span>{[0, 1, 2].map(i => <span key={i} style={{opacity: (Math.floor(f / 5) % 3) === i ? 1 : 0.3}}>●</span>)}</span>; };
const Chaos: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame();
  const c1 = at(D, 0.03), c2 = at(D, 0.2), c3 = at(D, 0.37), win = at(D, 0.66);
  const guests = Math.round(interpolate(f, [c2 + 6, c2 + 26], [300, 450], clamp));
  const needle = interpolate(f, [c3 + 6, c3 + 22], [-60, 58], {...clamp, easing: Easing.out(Easing.back(2))}) + (f > c3 + 22 ? Math.sin(f / 1.5) * 4 : 0);
  const row = {display: 'flex', alignItems: 'center', gap: 26, fontWeight: 900, fontSize: 62} as React.CSSProperties;
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.06]} shakes={[win]} punch={[win]}>
        <PaperBG tint="#FFF1EE" />
        <SlideIn x={540} y={430} delay={c1} dir="l">
          <Card w={900} tilt={-3}><div style={row}><span style={{fontSize: 80}}>🍛</span><div>Caterer:<br /><span style={{color: C.coral}}>{f < c1 + 14 ? <Dots /> : '2 hrs late 🙏'}</span></div></div></Card>
        </SlideIn>
        <SlideIn x={540} y={740} delay={c2} dir="r">
          <Card w={900} tilt={2}><div style={row}><span style={{fontSize: 80}}>👨‍👩‍👧‍👦</span><div>Guests: <span style={{color: C.coral, fontVariantNumeric: 'tabular-nums'}}>{guests}</span>{f > c2 + 26 ? ' 😱' : ''}</div></div></Card>
        </SlideIn>
        <SlideIn x={540} y={1050} delay={c3} dir="l">
          <Card w={900} tilt={-2}><div style={row}><span style={{fontSize: 80}}>💰</span><div style={{flex: 1}}>Budget: FIXED
            <svg width={300} height={110} viewBox="-150 -110 300 120" style={{display: 'block'}}>
              <path d="M-120 0 A120 120 0 0 1 -40 -113" stroke={C.green} strokeWidth={22} fill="none" />
              <path d="M-40 -113 A120 120 0 0 1 40 -113" stroke={C.amber} strokeWidth={22} fill="none" />
              <path d="M40 -113 A120 120 0 0 1 120 0" stroke={C.coral} strokeWidth={22} fill="none" />
              <line x1={0} y1={0} x2={0} y2={-95} stroke={C.navy} strokeWidth={10} strokeLinecap="round" transform={`rotate(${needle})`} />
              <circle r={14} fill={C.navy} />
            </svg></div></div></Card>
        </SlideIn>
        <AbsoluteFill style={{background: C.paper, opacity: interpolate(f, [win, win + 6], [0, 0.55], clamp)}} />
        <Stamp text="SHAADI ON TIME ✓" x={540} y={760} delay={win} color={C.green} size={92} rot={-8} />
        <Confetti at={win + 2} y={760} />
      </Camera>
      <Sfx at={c1} name="whoosh" vol={0.35} /><Sfx at={c1 + 14} name="click" /><Sfx at={c1 + 15} name="pop" vol={0.4} />
      <Sfx at={c2} name="whoosh" vol={0.35} />
      {Array.from({length: 6}, (_, i) => <Sfx key={i} at={c2 + 6 + i * 3} name="click" vol={0.35} />)}
      <Sfx at={c3} name="whoosh" vol={0.35} /><Sfx at={c3 + 20} name="buzz" vol={0.3} />
      <Sfx at={win} name="stamp" vol={0.85} /><Sfx at={win + 2} name="sparkle" vol={0.6} /><Sfx at={win + 4} name="success" vol={0.5} />
    </>
  );
};

// ---------- Scene 4: you don't build it, you make it happen ----------
const Blocks: React.FC<{start: number; x: number; base: number}> = ({start, x, base}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const cols = [C.sky, C.amber, C.green, C.pink, C.coral];
  return (
    <>
      {cols.map((c, i) => {
        const st = start + i * 7; const s = spring({frame: f - st, fps, config: {damping: 9, stiffness: 170}});
        if (f < st) return null; const y = base - i * 92 - (1 - s) * 420;
        return <div key={i} style={{position: 'absolute', left: x - 95 + (i % 2 ? 18 : -10), top: y - 88, width: 190, height: 88, background: c, border: `7px solid ${C.navy}`, borderRadius: 14, boxShadow: '0 8px 0 rgba(0,0,0,0.15)'}} />;
      })}
    </>
  );
};
const Build: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame(); const swap = at(D, 0.32); const ticks = [at(D, 0.52), at(D, 0.66), at(D, 0.8)];
  const labels = ['On time', 'In budget', 'Same page'];
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.07]} punch={[swap]}>
        <PaperBG />
        {f < swap ? <Kinetic text="You don't BUILD it." y={240} size={104} color={C.navy} hi={['BUILD']} hiColor={C.coral} />
          : <Kinetic text="You make it HAPPEN." y={240} size={104} color={C.navy} hi={['HAPPEN']} hiColor={C.green} delay={swap} />}
        <Blocks start={6} x={330} base={980} />
        <Figure x={200} y={1000} s={0.62} pose="clip" mood="calm" acc={['cap']} />
        <Figure x={470} y={1010} s={0.62} pose="cheer" mood="happy" acc={['cap']} flip />
        <Figure x={810} y={990} s={0.85} pose="point" mood="smug" acc={['headset', 'stopwatch']} flip />
        <SlideIn x={540} y={1180} delay={ticks[0] - 6} dir="u" dist={400}>
          <div style={{display: 'flex', gap: 20}}>
            {labels.map((l, i) => {
              const on = f >= ticks[i];
              return <div key={i} style={{background: on ? C.green : C.white, color: on ? C.white : C.navy, border: `6px solid ${C.navy}`, borderRadius: 26, padding: '18px 22px', fontFamily: FONT, fontWeight: 900, fontSize: 44, transform: `scale(${on ? 1 + 0.15 * Math.max(0, 1 - (f - ticks[i]) / 8) : 1})`, whiteSpace: 'nowrap', boxShadow: '0 8px 0 rgba(15,27,45,0.2)'}}>{on ? '✓ ' : ''}{l}</div>;
            })}
          </div>
        </SlideIn>
      </Camera>
      {[0, 1, 2, 3, 4].map(i => <Sfx key={i} at={6 + i * 7 + 6} name="click" vol={0.5} />)}
      <Sfx at={swap} name="whoosh" vol={0.4} />
      {ticks.map((t, i) => <Sfx key={i} at={t} name="ding" vol={0.3} />)}
    </>
  );
};

// ---------- Scene 5: this week's action ----------
const Action: React.FC<{D: number}> = ({D}) => {
  const r = [at(D, 0.24), at(D, 0.42), at(D, 0.6)]; const f = useCurrentFrame();
  const items: [string, string][] = [['👑', 'Who decides?'], ['🛠️', 'Who does?'], ['🐢', 'What slipped?']];
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.08]}>
        <BurstBG c1="#2A3B5C" />
        <Pop delay={2} x={540} y={300}><Pill text="📝 THIS WEEK" size={60} /></Pop>
        <Pop delay={6} x={540} y={820} from={0.6}>
          <Card w={880} h={760} tilt={-2} style={{backgroundImage: 'linear-gradient(90deg, transparent 0 70px, rgba(255,90,78,0.45) 70px 75px, transparent 75px)', paddingTop: 50, paddingLeft: 100}}>
            <div style={{fontWeight: 900, fontSize: 58, marginBottom: 40}}>Watch one real project <span style={{color: C.coral}}>(even the college fest)</span></div>
            {items.map(([e, t], i) => (
              <div key={i} style={{display: 'flex', alignItems: 'center', gap: 24, fontWeight: 800, fontSize: 64, height: 120}}>
                {f >= r[i] && <><span style={{fontFamily: '"Noto Color Emoji"'}}>{e}</span><Typewriter text={t} delay={r[i]} cps={26} /></>}
              </div>
            ))}
          </Card>
        </Pop>
        <Pop delay={at(D, 0.2)} x={850} y={1060} rot={10}>
          <div style={{background: C.white, padding: '18px 18px 60px', boxShadow: '0 16px 30px rgba(0,0,0,0.35)', transform: 'rotate(8deg)'}}>
            <div style={{width: 200, height: 170, background: 'linear-gradient(#5AB8FF,#FF7AB6)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: '"Noto Color Emoji"', fontSize: 110}}>🎪</div>
            <div style={{fontFamily: FONT, fontWeight: 800, fontSize: 30, color: C.navy, textAlign: 'center', marginTop: 10}}>college fest</div>
          </div>
        </Pop>
      </Camera>
      <Sfx at={2} name="pop" /><Sfx at={6} name="whoosh" vol={0.3} /><Sfx at={at(D, 0.2)} name="pop" vol={0.4} />
      {r.map((t, i) => <React.Fragment key={i}>{[0, 3, 6, 9, 12].map(k => <Sfx key={k} at={t + k} name="click" vol={0.3} />)}</React.Fragment>)}
    </>
  );
};

// ---------- Scene 6: outro / tomorrow ----------
const Outro: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame(); const open = interpolate(f, [at(D, 0.2), at(D, 0.45)], [0, -78], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const glow = interpolate(f, [at(D, 0.2), at(D, 0.45)], [0, 1], clamp); const cta = at(D, 0.55);
  const walkX = interpolate(f, [at(D, 0.1), at(D, 0.55)], [180, 430], clamp);
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.12]}>
        <BurstBG ray="rgba(255,176,32,0.12)" speed={0.6} />
        <Kinetic text="STEP 2 TOMORROW" y={300} size={150} hi={['2']} />
        <div style={{position: 'absolute', left: 560, top: 640, width: 340, height: 560, perspective: 1200}}>
          <div style={{position: 'absolute', inset: 0, background: `radial-gradient(circle, rgba(255,240,180,${glow}) 0%, rgba(255,176,32,${glow * 0.6}) 60%, rgba(255,176,32,0) 100%)`, borderRadius: 20, boxShadow: `0 0 ${140 * glow}px rgba(255,200,80,${glow})`}} />
          <div style={{position: 'absolute', inset: 0, background: C.coral, border: `10px solid ${C.navy}`, borderRadius: 20, transformOrigin: '0% 50%', transform: `rotateY(${open}deg)`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 64, color: C.white}}>
            JOB<div style={{position: 'absolute', right: 34, top: 280, width: 30, height: 30, borderRadius: 15, background: C.amber, border: `5px solid ${C.navy}`}} />
          </div>
        </div>
        <Figure x={walkX} y={1170} s={0.95} pose="walk" walk={f < at(D, 0.55)} mood="happy" acc={['clipboard']} />
        <Pop delay={cta} x={540} y={1290}><Pill text="📲 Send to a batchmate" size={58} bg={C.white} /></Pop>
      </Camera>
      <Sfx at={at(D, 0.2)} name="riser" vol={0.35} /><Sfx at={at(D, 0.45)} name="ding" vol={0.4} /><Sfx at={cta} name="pop" />
    </>
  );
};


// ---------- Scene 7: save card (no voice) ----------
export const SAVE_DUR = 105;
const SaveCard: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame();
  const rows: [string, string][] = [['Gives orders', 'Removes blockers'], ['Asks "why late?"', 'Asks "what\'s blocking you?"'], ['Owns the title', 'Owns the outcome']];
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.04]}>
        <PaperBG tint="#FFF6E6" />
        <Pop delay={2} x={540} y={250}><Pill text="📌 SAVE THIS" size={56} /></Pop>
        <Kinetic text="BOSS vs PM" y={330} size={150} color={C.navy} hi={['PM']} hiColor={C.green} drop={0} delay={4} />
        <div style={{position: 'absolute', left: 70, top: 560, width: 940}}>
          <div style={{display: 'flex', gap: 20, marginBottom: 18}}>
            <div style={{flex: 1, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 52, color: C.coral}}>BOSS 👔</div>
            <div style={{flex: 1, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 52, color: C.green}}>PM 📋</div>
          </div>
          {rows.map(([b, p], i) => {
            const st = 14 + i * 9; const o = interpolate(f, [st, st + 6], [0, 1], clamp); const x = interpolate(f, [st, st + 8], [60, 0], {...clamp, easing: Easing.out(Easing.back(2))});
            return (
              <div key={i} style={{display: 'flex', gap: 20, marginBottom: 20, opacity: o, transform: `translateX(${x}px)`}}>
                <div style={{flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center', background: C.white, border: `6px solid ${C.navy}`, borderRadius: 26, padding: '26px 20px', fontFamily: FONT, fontWeight: 800, fontSize: 44, color: C.navy, textAlign: 'center', textDecoration: f > st + 10 ? 'line-through' : 'none', textDecorationColor: C.coral, textDecorationThickness: 6, boxShadow: '0 10px 0 rgba(15,27,45,0.15)'}}>{b}</div>
                <div style={{flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center', background: C.green, border: `6px solid ${C.navy}`, borderRadius: 26, padding: '26px 20px', fontFamily: FONT, fontWeight: 900, fontSize: 44, color: C.white, textAlign: 'center', boxShadow: '0 10px 0 rgba(15,27,45,0.15)'}}>✓ {p}</div>
              </div>
            );
          })}
        </div>
        <Pop delay={48} x={540} y={1400}>
          <div style={{background: C.navy, color: C.white, borderRadius: 34, padding: '30px 46px', width: 880, boxSizing: 'border-box', fontFamily: FONT, fontWeight: 900, fontSize: 58, textAlign: 'center', boxShadow: '0 14px 0 rgba(0,0,0,0.25)'}}>
            Comment <span style={{color: C.amber}}>PM</span> for the free<br />College to PM Playbook 📘
          </div>
        </Pop>
      </Camera>
      <Sfx at={2} name="pop" /><Sfx at={4} name="stamp" vol={0.5} />
      {rows.map((_, i) => <Sfx key={i} at={14 + i * 9} name="click" vol={0.5} />)}
      <Sfx at={48} name="ding" vol={0.45} />
    </>
  );
};

const SCENES: {C: React.FC<{D: number}>; enter: Tr; exit: Tr; dark: boolean}[] = [
  {C: Hook, enter: 'none', exit: 'whip', dark: true},
  {C: Myth, enter: 'whip', exit: 'zoom', dark: true},
  {C: Reality, enter: 'zoom', exit: 'whip', dark: false},
  {C: Chaos, enter: 'whip', exit: 'slideUp', dark: false},
  {C: Build, enter: 'slideUp', exit: 'none', dark: false},
  {C: Action, enter: 'circle', exit: 'zoom', dark: true},
  {C: Outro, enter: 'zoom', exit: 'zoom', dark: true},
];

export const CollegeEp1: React.FC = () => {
  const {durationInFrames} = useVideoConfig(); const f = useCurrentFrame();
  const cuts = T.scenes.slice(1).map(s => s.start);
  const musicVol = (fr: number) => interpolate(fr, [0, 12, durationInFrames - 30, durationInFrames], [0, 0.13, 0.13, 0], clamp);
  return (
    <AbsoluteFill style={{background: C.navy}}>
      {T.scenes.map((s, i) => {
        const S = SCENES[i];
        return (
          <Sequence key={i} from={s.start} durationInFrames={s.dur}>
            <SceneWrap dur={s.dur} enter={S.enter} exit={S.exit}><S.C D={s.dur} /></SceneWrap>
            <Bug dark={S.dark} />
          </Sequence>
        );
      })}
      <Sequence from={T.total} durationInFrames={SAVE_DUR}>
        <SceneWrap dur={SAVE_DUR} enter="zoom"><SaveCard D={SAVE_DUR} /></SceneWrap>
        <Bug dark={false} />
      </Sequence>
      <Sfx at={T.total - 4} name="whoosh_down" vol={0.45} />
      <Flash at={[...cuts, T.total]} />
      {cuts.map((c, i) => <Sfx key={i} at={c - 4} name={SCENES[i + 1].enter === 'zoom' ? 'whoosh_down' : 'whoosh'} vol={0.45} />)}
      <Captions words={T.words as any} />
      {T.hasVo && T.scenes.map((s, i) => (
        <Sequence key={`vo${i}`} from={s.vo_at} layout="none"><Audio src={staticFile(s.vo as string)} volume={1} /></Sequence>
      ))}
      <Audio src={staticFile('music/far-behind.mp3')} startFrom={12 * 30} volume={musicVol} />
    </AbsoluteFill>
  );
};
