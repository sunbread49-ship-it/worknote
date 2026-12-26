// 11/30 빠른 초안: 영상 렌더 대신 GSAP 타임라인을 시점마다 넘기며 스크린샷만 찍음
// node hf/snap.js <work_dir> <dur> <fps>  → work/snaps/000001.jpg … (fps 간격)
const { chromium } = require('playwright');
(async () => {
  const [work, dur, fps] = [process.argv[2], +process.argv[3], +process.argv[4]];
  const fs = require('fs'); fs.mkdirSync(work + '/snaps', { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.error('PAGEERR', e.message));
  await p.goto('file://' + work + '/index.html');
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))));   // 12/1: 큰 사진이 늦게 떠서 빈칸으로 찍히던 문제
  await p.waitForTimeout(300);
  const n = Math.max(1, Math.ceil(dur * fps));
  for (let i = 0; i < n; i++) {
    const t = Math.min(dur - 0.01, i / fps);
    await p.evaluate((t) => { const tl = window.__timelines.root; tl.seek(0, false); tl.seek(t, false); }, t);
    await p.screenshot({ path: `${work}/snaps/${String(i + 1).padStart(6, '0')}.jpg`, type: 'jpeg', quality: 80 });
  }
  await b.close();
})();
