// node render.mjs <CompositionId> <out.mp4>            -> full render
// node render.mjs <CompositionId> --stills 10,50,90 dir -> PNG stills
import {bundle} from '@remotion/bundler';
import {renderMedia, renderStill, selectComposition} from '@remotion/renderer';
import path from 'path';
import fs from 'fs';

const BROWSER = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const [id, a2, a3, a4] = process.argv.slice(2);
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
const comp = await selectComposition({serveUrl, id, browserExecutable: BROWSER});
if (a2 === '--stills') {
  fs.mkdirSync(a4, {recursive: true});
  for (const fr of a3.split(',').map(Number)) {
    await renderStill({serveUrl, composition: comp, frame: fr, output: path.join(a4, `f${String(fr).padStart(4, '0')}.png`), browserExecutable: BROWSER, imageFormat: 'png'});
  }
  console.log('stills ->', a4);
} else {
  let last = -1;
  await renderMedia({
    serveUrl, composition: comp, codec: 'h264', outputLocation: a2, browserExecutable: BROWSER, crf: 20,
    concurrency: Number(process.env.CONC || 4), audioCodec: 'aac', imageFormat: 'jpeg', jpegQuality: 92, pixelFormat: 'yuv420p',
    onProgress: ({progress}) => { const p = Math.floor(progress * 10); if (p !== last) { last = p; console.log(`${p * 10}%`); } },
  });
  console.log('video ->', a2, comp.durationInFrames, 'frames');
}
