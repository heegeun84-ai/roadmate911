// Renders video.html (1080x1920, 20s @30fps) to an H.264 mp4.
// The page pauses every CSS animation; each frame is produced by seeking
// the global timeline via window.__seek(ms), so output is deterministic.
//
//   node render.mjs                          -> output/chuseok_promo_9x16.mp4
//   node render.mjs --preview 0.5,2.5,5.5    -> preview/t*.png stills only
//   node render.mjs --ffmpeg /path/to/ffmpeg
import { chromium } from 'playwright';
import { spawn, execSync } from 'node:child_process';
import { mkdirSync, existsSync, renameSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const FPS = 30;
const DUR = 20.0;
const W = 1080, H = 1920;

const args = process.argv.slice(2);
const getArg = (n) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : null; };
const preview = getArg('--preview');
let ffmpeg = getArg('--ffmpeg');
if (!ffmpeg) {
  try { ffmpeg = execSync('python3 -c "import imageio_ffmpeg,sys;sys.stdout.write(imageio_ffmpeg.get_ffmpeg_exe())"').toString().trim(); }
  catch { ffmpeg = 'ffmpeg'; }
}

const browser = await chromium.launch({
  executablePath: '/opt/pw-browsers/chromium',
  args: ['--force-color-profile=srgb', '--disable-lcd-text'],
});
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await page.goto('file://' + join(HERE, 'video.html'));
await page.evaluate(() => window.__ready);
await page.waitForTimeout(200);

if (preview) {
  mkdirSync(join(HERE, 'preview'), { recursive: true });
  for (const ts of preview.split(',')) {
    const t = parseFloat(ts);
    await page.evaluate((ms) => window.__seek(ms), t * 1000);
    await page.screenshot({ path: join(HERE, 'preview', `t${t.toFixed(2)}.png`) });
    console.log('preview t=' + t);
  }
} else {
  mkdirSync(join(HERE, 'output'), { recursive: true });
  const out = join(HERE, 'output', 'chuseok_promo_9x16.mp4');
  const enc = spawn(ffmpeg, [
    '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18',
    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out,
  ], { stdio: ['pipe', 'inherit', 'inherit'] });

  const frames = Math.round(DUR * FPS);
  for (let i = 0; i < frames; i++) {
    await page.evaluate((ms) => window.__seek(ms), (i * 1000) / FPS);
    const buf = await page.screenshot({ type: 'png' });
    if (!enc.stdin.write(buf)) await new Promise((r) => enc.stdin.once('drain', r));
    if (i % 60 === 0) console.log(`frame ${i}/${frames}`);
  }
  enc.stdin.end();
  await new Promise((res, rej) => enc.on('close', (c) => (c === 0 ? res() : rej(new Error('ffmpeg exit ' + c)))));
  // mux the soundtrack in, if it has been generated (audio/make_audio.py)
  const wav = join(HERE, 'audio', 'audio.wav');
  if (existsSync(wav)) {
    const tmp = out.replace(/\.mp4$/, '.tmp.mp4');
    execSync([ffmpeg, '-y', '-i', JSON.stringify(out), '-i', JSON.stringify(wav),
      '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest',
      '-movflags', '+faststart', JSON.stringify(tmp)].join(' '), { stdio: 'ignore' });
    renameSync(tmp, out);
    console.log('muxed audio from', wav);
  }
  console.log('wrote', out);
}
await browser.close();
