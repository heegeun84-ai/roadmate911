// 기상 루틴 1분 — 세로(1080x1920) 강의용 애니메이션 렌더러
// 사용법: node render.mjs [출력.mp4]
// 필요 패키지: playwright-core, @ffmpeg-installer/ffmpeg  (npm i playwright-core @ffmpeg-installer/ffmpeg)
import { chromium } from 'playwright-core';
import { spawn } from 'child_process';
import { createRequire } from 'module';
import path from 'path';
import { fileURLToPath } from 'url';

const require = createRequire(import.meta.url);
const FFMPEG = process.env.FFMPEG_PATH || require('@ffmpeg-installer/ffmpeg').path;
const CHROMIUM = process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium';

const DIR = path.dirname(fileURLToPath(import.meta.url));
const HTML = 'file://' + path.join(DIR, 'animation.html');
const OUT = process.argv[2] || path.join(DIR, 'wake-up-routine_1080x1920.mp4');

const FPS = 30;
const DUR = 58;               // 애니메이션 총 길이(초) — animation.html의 DUR와 동일
const FRAMES = FPS * DUR;

const browser = await chromium.launch({
  executablePath: CHROMIUM,
  args: ['--no-sandbox', '--force-color-profile=srgb', '--disable-lcd-text'],
});
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await page.goto(HTML);
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(400);

const ff = spawn(FFMPEG, [
  '-y',
  '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
  '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
  OUT,
], { stdio: ['pipe', 'inherit', 'inherit'] });

const write = buf => new Promise((res, rej) => {
  ff.stdin.write(buf, err => err ? rej(err) : res());
});

const t0 = Date.now();
for (let f = 0; f < FRAMES; f++) {
  const t = f / FPS;
  await page.evaluate(tt => window.seek(tt), t);
  const buf = await page.screenshot({ type: 'png', clip: { x: 0, y: 0, width: 1080, height: 1920 } });
  await write(buf);
  if (f % 150 === 0) {
    const el = ((Date.now() - t0) / 1000).toFixed(0);
    console.log(`frame ${f}/${FRAMES} (t=${t.toFixed(1)}s, ${el}s elapsed)`);
  }
}
ff.stdin.end();
await new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg exit ' + c))));

// 썸네일 저장
await page.evaluate(tt => window.seek(tt), 2.6);
await page.screenshot({ path: path.join(DIR, 'thumbnail.png'), clip: { x: 0, y: 0, width: 1080, height: 1920 } });

await browser.close();
console.log('done →', OUT);
