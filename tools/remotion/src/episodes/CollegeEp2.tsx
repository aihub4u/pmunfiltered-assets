// College to PM, Episode 2: "Nobody hires a fresher PM" — the side doors in.
import React from 'react';
import {AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {C, FONT, clamp, Camera, BurstBG, PaperBG, Kinetic, Pop, SlideIn, Stamp, Sticker, Card, Pill, Confetti, Ring, SpeedLines, Sfx, Typewriter} from '../kit/kit';
import {Figure} from '../kit/figure';
import {SceneWrap, Captions, SeriesBar, Bug, Flash, Tr} from '../kit/frame';
import T from '../data/college-ep2.json';

const at = (D: number, p: number) => Math.round(D * p);
export const SAVE_DUR2 = 120;

// A door that swings open (open: 0 closed .. 1 open), with light behind it
const Door: React.FC<{x: number; y: number; w?: number; h?: number; label: string; open: number; color?: string; locked?: boolean; size?: number}> =
  ({x, y, w = 260, h = 440, label, open, color = C.coral, locked = false, size = 40}) => (
    <div style={{position: 'absolute', left: x - w / 2, top: y - h / 2, width: w, height: h, perspective: 1200}}>
      <div style={{position: 'absolute', inset: 0, borderRadius: 18, background: `radial-gradient(circle, rgba(255,244,190,${open}) 0%, rgba(255,176,32,${open * 0.7}) 60%, rgba(255,176,32,${open * 0.15}) 100%)`, boxShadow: `0 0 ${120 * open}px rgba(255,200,80,${open})`, border: `8px solid ${C.navy}`}} />
      <div style={{position: 'absolute', inset: 0, background: color, border: `8px solid ${C.navy}`, borderRadius: 18, transformOrigin: '0% 50%', transform: `rotateY(${-80 * open}deg)`, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: 14, boxSizing: 'border-box', fontFamily: FONT, fontWeight: 900, fontSize: size, color: C.white, lineHeight: 1.05, whiteSpace: 'pre-line'}}>
        {label}
        <div style={{position: 'absolute', right: 22, top: h / 2 - 14, width: 26, height: 26, borderRadius: 13, background: C.amber, border: `5px solid ${C.navy}`}} />
        {locked && <div style={{position: 'absolute', left: '50%', bottom: 40, transform: 'translateX(-50%)', fontFamily: '"Noto Color Emoji"', fontSize: 90}}>🔒</div>}
      </div>
    </div>
  );

// ---------- Scene 0: hook ----------
const Hook: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame(); const no = at(D, 0.55);
  const push = Math.sin(f / 2.5) * 6 * (f < no ? 1 : 0);
  return (
    <>
      <Camera dur={D} zoom={[1.06, 1.0]} shakes={[no]} punch={[8, no]}>
        <BurstBG />
        {f >= no && f < no + 10 && <SpeedLines o={0.35} />}
        <Kinetic text="NOBODY HIRES A FRESHER PM" y={330} size={128} gap={3} hi={['FRESHER']} drop={0} />
        <Door x={600} y={1030} w={330} h={540} label="PROJECT MANAGER" open={0} locked size={46} />
        <div style={{position: 'absolute', left: 0, top: 0, transform: `translateX(${push}px)`}}>
          <Figure x={330} y={1150} s={0.95} pose="point" mood={f < no ? 'stress' : 'shock'} acc={['cap']} sweat />
        </div>
        <Stamp text="NOT YET 🙏" x={560} y={1030} delay={no} size={110} rot={-10} />
        <Ring at={no + 3} x={560} y={1030} color={C.coral} />
      </Camera>
      <SeriesBar step={2} />
      <Sfx at={0} name="pop" vol={0.5} /><Sfx at={8} name="boom" vol={0.6} />
      {[14, 22, 30].map(t => <Sfx key={t} at={t} name="click" vol={0.4} />)}
      <Sfx at={no} name="stamp" vol={0.9} /><Sfx at={no - 2} name="scratch" vol={0.35} />
    </>
  );
};

// ---------- Scene 1: cricket debut ----------
const Cricket: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame(); const swap = at(D, 0.55);
  const ballX = interpolate(f, [at(D, 0.2), at(D, 0.42)], [540, 900], clamp);
  const ballY = interpolate(f, [at(D, 0.2), at(D, 0.31), at(D, 0.42)], [900, 700, 1080], clamp);
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.08]} punch={[swap]}>
        <PaperBG tint="#EAF6E2" dots="rgba(34,197,94,0.15)" />
        <svg width={1080} height={1920} style={{position: 'absolute'}}>
          <ellipse cx={540} cy={1000} rx={520} ry={330} fill="#7CCB6B" stroke={C.navy} strokeWidth={8} />
          <rect x={490} y={820} width={100} height={300} rx={10} fill="#E8D7A8" stroke={C.navy} strokeWidth={6} />
        </svg>
        {f < swap ? <Kinetic text="First match? Fine leg." y={230} size={86} maxW={980} color={C.navy} hi={['Fine', 'leg.']} hiColor={C.coral} />
          : <Kinetic text="Enter through a SIDE DOOR" y={230} size={86} maxW={980} color={C.navy} hi={['SIDE', 'DOOR']} hiColor={C.green} delay={swap} />}
        <Pop delay={4} x={420} y={640}><Pill text="👑 CAPTAIN" size={44} /></Pop>
        <Figure x={420} y={980} s={0.75} pose="hips" mood="smug" acc={['cap']} />
        <Pop delay={10} x={880} y={890}><Pill text="YOU 🧢" bg={C.white} size={40} /></Pop>
        <Figure x={880} y={1220} s={0.6} pose="panic" mood="shock" acc={['cap']} />
        {f >= at(D, 0.2) && f < at(D, 0.45) && <div style={{position: 'absolute', left: ballX - 22, top: ballY - 22, width: 44, height: 44, borderRadius: 22, background: '#D7263D', border: `5px solid ${C.navy}`}} />}
        <Pop delay={at(D, 0.42)} x={760} y={1150}><Sticker e="🏏" size={110} /></Pop>
      </Camera>
      <Sfx at={4} name="pop" /><Sfx at={10} name="pop" vol={0.4} />
      <Sfx at={at(D, 0.2)} name="whoosh" vol={0.4} /><Sfx at={at(D, 0.42)} name="pop" />
      <Sfx at={swap} name="whoosh" vol={0.4} /><Sfx at={swap + 6} name="ding" vol={0.4} />
    </>
  );
};

// ---------- Scenes 2 and 3: the doors ----------
const Doors: React.FC<{D: number; which: 1 | 2}> = ({D, which}) => {
  const f = useCurrentFrame();
  const o1 = which === 1 ? interpolate(f, [at(D, 0.08), at(D, 0.25)], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)}) : 1;
  const o2 = which === 2 ? interpolate(f, [at(D, 0.08), at(D, 0.25)], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)}) : 0;
  const items: [string, string][] = which === 1 ? [['📊', 'Trackers'], ['📝', 'Notes'], ['📈', 'Reports']] : [['🔍', 'BA'], ['🔄', 'Scrum'], ['💻', 'Dev'], ['🐞', 'QA']];
  const t0 = at(D, 0.3);
  return (
    <>
      <Camera dur={D} zoom={[1.02, 1.08]}>
        <BurstBG c1="#22324D" ray="rgba(255,176,32,0.08)" />
        <Pop delay={2} x={540} y={250}><Pill text={which === 1 ? 'DOOR 1' : 'DOOR 2'} bg={C.amber} size={60} /></Pop>
        <Door x={200} y={720} w={250} h={420} label={'COORD-\nINATOR\n/ PMO'} open={o1} color={which === 1 ? C.green : '#3A4A66'} size={36} />
        <Door x={540} y={720} w={250} h={420} label={'BA / SCRUM\n/ DEV / QA'} open={o2} color={which === 2 ? C.sky : '#3A4A66'} size={36} />
        <Door x={880} y={720} w={250} h={420} label="PM" open={0} color="#3A4A66" locked size={60} />
        <div style={{position: 'absolute', left: 60, top: 1010, width: 960, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 20}}>
          {items.map(([e, l], i) => {
            const st = t0 + i * 7; const s = interpolate(f, [st, st + 8], [0, 1], {...clamp, easing: Easing.out(Easing.back(2))});
            return <div key={i} style={{transform: `scale(${s})`, background: C.white, border: `6px solid ${C.navy}`, borderRadius: 26, padding: '18px 26px', fontFamily: FONT, fontWeight: 900, fontSize: 48, color: C.navy, boxShadow: '0 10px 0 rgba(0,0,0,0.25)', display: 'flex', alignItems: 'center', gap: 14}}><span style={{fontFamily: '"Noto Color Emoji"'}}>{e}</span>{l}</div>;
          })}
        </div>
      </Camera>
      <Sfx at={2} name="pop" /><Sfx at={at(D, 0.08)} name="riser" vol={0.25} /><Sfx at={at(D, 0.25)} name="ding" vol={0.35} />
      {items.map((_, i) => <Sfx key={i} at={t0 + i * 7} name="pop" vol={0.35} />)}
    </>
  );
};
const Door1: React.FC<{D: number}> = ({D}) => <Doors D={D} which={1} />;
const Door2: React.FC<{D: number}> = ({D}) => <Doors D={D} which={2} />;

// ---------- Scene 4: this week's homework ----------
const Homework: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame(); const cards = at(D, 0.32); const chips = at(D, 0.62);
  const skills: [string, number][] = [['Excel / Sheets', 9], ['Communication', 8], ['Agile basics', 6]];
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.06]}>
        <PaperBG />
        <Pop delay={2} x={540} y={230}><Pill text="📝 THIS WEEK" size={58} /></Pop>
        <Pop delay={6} x={540} y={380} from={0.7}>
          <div style={{width: 900, background: C.white, border: `6px solid ${C.navy}`, borderRadius: 60, padding: '26px 36px', fontFamily: FONT, fontWeight: 800, fontSize: 50, color: C.navy, display: 'flex', alignItems: 'center', gap: 20, boxShadow: '0 10px 0 rgba(15,27,45,0.15)'}}>
            <span style={{fontFamily: '"Noto Color Emoji"'}}>🔍</span><Typewriter text="project coordinator fresher" delay={10} cps={22} />
          </div>
        </Pop>
        {Array.from({length: 10}, (_, i) => {
          const st = cards + i * 2; if (f < st) return null;
          const s = interpolate(f, [st, st + 7], [0, 1], {...clamp, easing: Easing.out(Easing.back(2))});
          const col = i % 5, row = Math.floor(i / 5);
          return (
            <div key={i} style={{position: 'absolute', left: 70 + col * 190, top: 520 + row * 230, width: 170, height: 210, background: C.white, border: `5px solid ${C.navy}`, borderRadius: 18, transform: `scale(${s}) rotate(${(i % 3 - 1) * 3}deg)`, padding: 16, boxSizing: 'border-box', boxShadow: '0 8px 0 rgba(15,27,45,0.15)'}}>
              <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 22, color: C.navy}}>JD #{i + 1}</div>
              {[0, 1, 2, 3, 4].map(k => <div key={k} style={{height: 12, marginTop: 14, borderRadius: 6, width: `${90 - k * 12}%`, background: k === (i % 3) + 1 && f > chips ? C.amber : '#D8DEE8'}} />)}
            </div>
          );
        })}
        <div style={{position: 'absolute', left: 60, top: 1020, width: 960, display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'center'}}>
          {skills.map(([s, n], i) => {
            const st = chips + i * 8; const sc = interpolate(f, [st, st + 8], [0, 1], {...clamp, easing: Easing.out(Easing.back(2))});
            const cnt = Math.round(interpolate(f, [st, st + 14], [0, n], clamp));
            return <div key={i} style={{transform: `scale(${sc})`, background: C.green, color: C.white, border: `6px solid ${C.navy}`, borderRadius: 999, padding: '14px 36px', fontFamily: FONT, fontWeight: 900, fontSize: 48, boxShadow: '0 8px 0 rgba(0,0,0,0.2)'}}>{s} <span style={{color: C.navy, background: C.amber, borderRadius: 999, padding: '2px 16px', marginLeft: 10}}>in {cnt}/10</span></div>;
          })}
        </div>
      </Camera>
      <Sfx at={2} name="pop" />
      {Array.from({length: 8}, (_, i) => <Sfx key={i} at={10 + i * 5} name="click" vol={0.3} />)}
      {Array.from({length: 10}, (_, i) => <Sfx key={`c${i}`} at={cards + i * 2} name="pop" vol={0.2} />)}
      {skills.map((_, i) => <Sfx key={`s${i}`} at={chips + i * 8} name="ding" vol={0.3} />)}
    </>
  );
};

// ---------- Scene 5: outro ----------
const Outro: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame(); const cta = at(D, 0.45);
  const locked = ['Communication', 'Planning', 'Spreadsheets', 'Risk thinking', 'Basic agile'];
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.1]}>
        <BurstBG ray="rgba(255,176,32,0.12)" speed={0.6} />
        <Kinetic text="STEP 3 TOMORROW" y={280} size={150} hi={['3']} drop={0} />
        <div style={{position: 'absolute', left: 190, top: 650, width: 700}}>
          {locked.map((s, i) => (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 20, marginBottom: 16, background: 'rgba(255,255,255,0.1)', border: '4px solid rgba(255,255,255,0.35)', borderRadius: 22, padding: '16px 26px', fontFamily: FONT, fontWeight: 800, fontSize: 46, color: C.white, filter: `blur(${i === 0 ? 0 : 7}px)`, opacity: interpolate(f, [6 + i * 3, 12 + i * 3], [0, 1], clamp)}}>
              <span style={{fontFamily: '"Noto Color Emoji"'}}>🔒</span>{s}
            </div>
          ))}
        </div>
        <Pop delay={cta} x={540} y={1200}><Pill text="📲 Send to a batchmate" size={58} bg={C.white} /></Pop>
      </Camera>
      {locked.map((_, i) => <Sfx key={i} at={6 + i * 3} name="click" vol={0.3} />)}
      <Sfx at={cta} name="pop" />
    </>
  );
};

// ---------- Scene 6: save card (no voice) ----------
const SaveCard: React.FC<{D: number}> = ({D}) => {
  const f = useCurrentFrame();
  const titles = ['Project Coordinator', 'PMO Analyst', 'PM Trainee', 'Associate Business Analyst', 'Scrum Team Member'];
  return (
    <>
      <Camera dur={D} zoom={[1.0, 1.04]}>
        <PaperBG tint="#FFF6E6" />
        <Pop delay={2} x={540} y={210}><Pill text="📌 SAVE THIS" size={56} /></Pop>
        <Kinetic text="5 job titles to search" y={290} size={104} color={C.navy} hi={['5']} hiColor={C.coral} drop={0} delay={4} />
        <div style={{position: 'absolute', left: 0, width: 1080, top: 530, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 46, color: C.muted}}>
          instead of <span style={{color: C.coral, textDecoration: f > 16 ? 'line-through' : 'none', textDecorationThickness: 6}}>"Project Manager"</span>
        </div>
        <div style={{position: 'absolute', left: 110, top: 620, width: 860}}>
          {titles.map((t, i) => {
            const st = 20 + i * 7; const o = interpolate(f, [st, st + 6], [0, 1], clamp); const x = interpolate(f, [st, st + 8], [70, 0], {...clamp, easing: Easing.out(Easing.back(2))});
            return (
              <div key={i} style={{display: 'flex', alignItems: 'center', gap: 22, marginBottom: 18, opacity: o, transform: `translateX(${x}px)`, background: C.white, border: `6px solid ${C.navy}`, borderRadius: 26, padding: '20px 26px', boxShadow: '0 10px 0 rgba(15,27,45,0.15)'}}>
                <div style={{width: 64, height: 64, borderRadius: 32, background: C.green, color: C.white, fontFamily: FONT, fontWeight: 900, fontSize: 38, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>{i + 1}</div>
                <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 46, color: C.navy}}>{t}</div>
              </div>
            );
          })}
        </div>
        <Pop delay={62} x={540} y={1470}>
          <div style={{background: C.navy, color: C.white, borderRadius: 34, padding: '30px 46px', width: 880, boxSizing: 'border-box', fontFamily: FONT, fontWeight: 900, fontSize: 58, textAlign: 'center', boxShadow: '0 14px 0 rgba(0,0,0,0.25)'}}>
            Comment <span style={{color: C.amber}}>PM</span> for the free<br />College to PM Playbook 📘
          </div>
        </Pop>
      </Camera>
      <Sfx at={2} name="pop" /><Sfx at={16} name="buzz" vol={0.25} />
      {titles.map((_, i) => <Sfx key={i} at={20 + i * 7} name="click" vol={0.5} />)}
      <Sfx at={62} name="ding" vol={0.45} />
    </>
  );
};

const SCENES: {C: React.FC<{D: number}>; enter: Tr; exit: Tr; dark: boolean}[] = [
  {C: Hook, enter: 'none', exit: 'whip', dark: true},
  {C: Cricket, enter: 'whip', exit: 'zoom', dark: false},
  {C: Door1, enter: 'zoom', exit: 'whip', dark: true},
  {C: Door2, enter: 'whip', exit: 'slideUp', dark: true},
  {C: Homework, enter: 'slideUp', exit: 'zoom', dark: false},
  {C: Outro, enter: 'circle', exit: 'zoom', dark: true},
];

export const CollegeEp2: React.FC = () => {
  const {durationInFrames} = useVideoConfig();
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
      <Sequence from={T.total} durationInFrames={SAVE_DUR2}>
        <SceneWrap dur={SAVE_DUR2} enter="zoom"><SaveCard D={SAVE_DUR2} /></SceneWrap>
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
