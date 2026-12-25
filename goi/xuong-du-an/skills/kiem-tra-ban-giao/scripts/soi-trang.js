// Soi màn hình đầu của một trang trên cỡ điện thoại và laptop.
// node soi-trang.js <thư mục hoặc URL> [thư mục lưu ảnh]   Thoát mã 1 nếu có lỗi.
const http = require('http'), fs = require('fs'), path = require('path');
let pw; try { pw = require('playwright'); } catch { console.error('Thiếu Playwright. Cài: npm i -D playwright && npx playwright install chromium'); process.exit(2); }
const [target, out] = process.argv.slice(2);
if (!target) { console.error('Cách dùng: node soi-trang.js <thư mục hoặc URL> [thư mục lưu ảnh]'); process.exit(2); }
const MIME = { html: 'text/html; charset=utf-8', js: 'text/javascript', mjs: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', webp: 'image/webp', json: 'application/json', woff2: 'font/woff2', webmanifest: 'application/manifest+json' };

function serve(dir) {
  const root = path.resolve(dir);
  const srv = http.createServer((q, r) => {
    let p; try { p = decodeURIComponent(q.url.split('?')[0]); } catch { r.writeHead(400); return r.end(); }
    const f = path.join(root, p.endsWith('/') ? p + 'index.html' : p);
    if (f !== root && !f.startsWith(root + path.sep)) { r.writeHead(403); return r.end(); }
    fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': MIME[f.split('.').pop()] || 'application/octet-stream' }); r.end(e ? '' : d); });
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

// Chạy trong trang: tràn ngang, hình hỏng, nút bị thứ khác đè hoặc quá nhỏ.
function inspect() {
  const bad = [], small = [], name = e => (e.innerText || e.getAttribute('aria-label') || e.id || e.tagName).trim().replace(/\s+/g, ' ').slice(0, 40);
  if (document.documentElement.scrollWidth > innerWidth) bad.push(`tràn ngang: trang rộng ${document.documentElement.scrollWidth}px, màn hình ${innerWidth}px`);
  for (const i of document.images) if (i.complete && !i.naturalWidth) bad.push('hình hỏng: ' + i.src);
  for (const e of document.querySelectorAll('button, a[href], input, select, textarea, [role=button]')) {
    if (e.disabled || !e.checkVisibility({ visibilityProperty: true, opacityProperty: true })) continue;
    e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' });
    const r = e.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const top = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2);
    if (!top) bad.push(`nút ngoài màn hình: "${name(e)}"`);
    else if (!e.contains(top) && !top.contains(e) && ![...(e.labels || [])].some(l => l.contains(top))) bad.push(`nút bị che: "${name(e)}" bị <${top.tagName.toLowerCase()}${top.className && typeof top.className === 'string' ? '.' + top.className.trim().split(/\s+/)[0] : ''}> đè`);
    if (r.height < 44 && e.tagName !== 'A') small.push(`"${name(e)}" cao ${Math.round(r.height)}px`);
  }
  scrollTo(0, 0);
  return { bad, small };
}

(async () => {
  const isUrl = /^https?:\/\//.test(target), srv = isUrl ? null : await serve(target);
  const url = isUrl ? target : `http://127.0.0.1:${srv.address().port}/`;
  if (out) fs.mkdirSync(out, { recursive: true });
  const browser = await pw.chromium.launch(); let failed = false;
  const { defaultBrowserType, ...phone } = pw.devices['iPhone SE'];
  for (const [name, opt] of [['dien-thoai', phone], ['laptop', { viewport: { width: 1366, height: 768 } }]]) {
    const page = await (await browser.newContext(opt)).newPage(), errs = [];
    page.on('pageerror', e => errs.push('lỗi mã: ' + e.message));
    page.on('response', r => r.status() >= 400 && !r.url().endsWith('/favicon.ico') && errs.push(`không tải được (${r.status()}): ${r.url()}`));
    page.on('requestfailed', r => errs.push('không tải được: ' + r.url()));
    const res = await page.goto(url, { waitUntil: 'load' }); await page.waitForTimeout(1000);
    if (res && !res.ok()) errs.push('trang trả về mã ' + res.status());
    if (out) await page.screenshot({ path: path.join(out, name + '.png') });
    const { bad, small } = await page.evaluate(inspect), all = [...new Set([...errs, ...bad])];
    console.log(`${name}: ${all.length ? 'HỎNG' : 'đạt'}`); all.forEach(x => console.log('  - ' + x));
    if (small.length) console.log('  Lưu ý, nút thấp hơn 44px: ' + small.slice(0, 8).join('; '));
    failed ||= all.length > 0;
  }
  await browser.close(); srv?.close(); process.exitCode = failed ? 1 : 0;
})().catch(e => { console.error('HỎNG:', e.message); process.exit(1); });
