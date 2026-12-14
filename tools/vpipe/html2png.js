// usage: node html2png.js manifest.json width height   (manifest: [{"in":"a.html","out":"a.png"}, ...])
//    or: node html2png.js in.html out.png [width height]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  let jobs, w, h;
  if (process.argv[2].endsWith('.json')) { jobs = JSON.parse(fs.readFileSync(process.argv[2])); w = +process.argv[3] || 1920; h = +process.argv[4] || 1080; }
  else { jobs = [{ in: process.argv[2], out: process.argv[3] }]; w = +process.argv[4] || 1920; h = +process.argv[5] || 1080; }
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: w, height: h } });
  for (const j of jobs) { await p.goto('file://' + path.resolve(j.in)); await p.waitForTimeout(120); await p.screenshot({ path: j.out }); }
  await b.close();
})();
