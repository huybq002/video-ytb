// usage: node html2png.js in.html out.png [width height]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const w = +process.argv[4] || 1920, h = +process.argv[5] || 1080;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto('file://' + path.resolve(process.argv[2]));
  await p.waitForTimeout(300);
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
