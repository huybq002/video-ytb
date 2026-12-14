// usage: node html2png.js in.html out.png  -> 1920x1080 screenshot (waits 300ms for animations to settle)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.resolve(process.argv[2]));
  await p.waitForTimeout(300);
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
