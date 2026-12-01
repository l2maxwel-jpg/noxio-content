// Textures for the Blender inserts: renders small HTML snippets (our fonts, our cards) to transparent PNGs.
// node scripts/b3d_textures.mjs <spec.json> <outdir>   spec: [{name, w, h, html}]
import chromium from '@sparticuz/chromium';
import puppeteer from 'puppeteer-core';
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const [spec, out0] = process.argv.slice(2); const out = path.resolve(out0);
const items = JSON.parse(readFileSync(spec, 'utf8'));
const browser = await puppeteer.launch({ args: [...chromium.args, '--allow-file-access-from-files'], executablePath: await chromium.executablePath(), headless: true });
const page = await browser.newPage();
for (const it of items) {
  await page.setViewport({ width: it.w, height: it.h, deviceScaleFactor: 2 });
  const html = `<!doctype html><html><head><link rel="stylesheet" href="file://${root}/template/story_base.css"><style>
    html,body{margin:0;background:transparent;width:${it.w}px;height:${it.h}px;overflow:hidden;font-family:InterFS,Inter,sans-serif}
    ${it.css || ''}</style></head><body>${it.html}</body></html>`;
  const tmp = path.join(out, '_t.html'); writeFileSync(tmp, html); await page.goto('file://' + tmp, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(out, it.name + '.png'), omitBackground: true });
}
await browser.close();
