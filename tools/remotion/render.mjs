// usage: node render.mjs jobs.json
//   jobs: [{html, out, frames, width, height, fps, preset, camera, seed, hook, exit, delay}]
// Bundles the Remotion project once, opens one browser and renders every beat clip (silent H.264).
import path from 'path';
import fs from 'fs';
import {fileURLToPath} from 'url';
import {bundle} from '@remotion/bundler';
import {openBrowser, selectComposition, renderMedia} from '@remotion/renderer';

const here = path.dirname(fileURLToPath(import.meta.url));
const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const exe = process.env.VPIPE_CHROME || ['/opt/pw-browsers/chromium', '/opt/pw-browsers/chromium_headless_shell'].find((p) => fs.existsSync(p));
const conc = parseInt(process.env.VPIPE_REMOTION_CONC || '4', 10);

const serveUrl = await bundle({entryPoint: path.join(here, 'src/index.jsx'), outDir: path.join(process.env.TMPDIR || '/tmp', 'vpipe-remotion-bundle'), onProgress: () => {}});
const browser = await openBrowser('chrome', {browserExecutable: exe || undefined, chromeMode: exe ? undefined : 'headless-shell', chromiumOptions: {args: ['--no-sandbox']}});
let i = 0;
for (const j of jobs) {
  const html = fs.readFileSync(j.html, 'utf8');
  const inputProps = {html, frames: j.frames, width: j.width, height: j.height, fps: j.fps || 30, preset: j.preset, camera: j.camera, seed: j.seed || 0, hook: !!j.hook, exit: !!j.exit, tin: j.tin || '', tout: j.tout || '', delay: j.delay ?? 0.1};
  const comp = await selectComposition({serveUrl, id: 'Beat', inputProps, puppeteerInstance: browser});
  const t0 = Date.now();
  await renderMedia({composition: comp, serveUrl, codec: 'h264', outputLocation: j.out, inputProps, puppeteerInstance: browser, concurrency: conc,
    crf: 20, pixelFormat: 'yuv420p', imageFormat: 'jpeg', jpegQuality: 88, x264Preset: 'veryfast', logLevel: 'error', muted: true, overwrite: true});
  console.log(`[remotion ${++i}/${jobs.length}] ${path.basename(j.out)} ${j.frames}f ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}
await browser.close(true);
