// Quét thông tin riêng tư trong các tệp git theo dõi hoặc sắp thêm.
// node quet-rieng-tu.js <thư mục kho> [tệp từ cấm, mỗi dòng một từ]   Thoát mã 1 nếu có kết quả.
const { execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const [repo, words] = process.argv.slice(2);
if (!repo) { console.error('Cách dùng: node quet-rieng-tu.js <thư mục kho> [tệp từ cấm]'); process.exit(2); }
const norm = s => s.normalize('NFC').toLowerCase();
const ban = words ? fs.readFileSync(words, 'utf8').split(/\r?\n/).map(s => norm(s.trim())).filter(Boolean) : [];
const RULES = [
  ['email', /[\w.+-]+@(?!example\.|users\.noreply\.)[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}/gi],
  ['số điện thoại', /(?<![\w.])(?:\+84|0)[35789](?:[ .-]?\d){8}(?![\w.])/g],
  ['khóa bí mật', /-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:gh[pousr]_|github_pat_|sk-|xox[abprs]-|AKIA|AIza)[\w-]{16,}/g],
  ['mật khẩu', /(?:password|passwd|mật khẩu|secret|api[_-]?key|token)["']?\s*[:=]\s*["'][^"'\s]{6,}["']/gi],
];
const files = execFileSync('git', ['-C', repo, 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], { encoding: 'utf8', maxBuffer: 1 << 28 }).split('\0').filter(Boolean);
const mask = s => s.length < 7 ? s[0] + '***' : s.slice(0, 3) + '***' + s.slice(-2); // không in lại nguyên thông tin
let hits = 0, images = 0; const say = (where, kind, s) => { hits++; console.log(`${where}  ${kind}: ${mask(s)}`); };
for (const f of files) {
  for (const w of ban) if (norm(f).includes(w)) say(f, 'từ cấm trong tên tệp', w);
  if (/\.(png|jpe?g|webp|gif|heic|pdf|docx|xlsx|zip)$/i.test(f)) images++;
  const full = path.join(repo, f); if (!fs.existsSync(full) || !fs.lstatSync(full).isFile()) continue;
  const buf = fs.readFileSync(full); if (buf.subarray(0, 8000).includes(0)) continue;
  buf.toString('utf8').split('\n').forEach((line, n) => {
    for (const [kind, re] of RULES) for (const m of line.matchAll(re)) say(`${f}:${n + 1}`, kind, m[0]);
    if (ban.length) { const l = norm(line); for (const w of ban) if (l.includes(w)) say(`${f}:${n + 1}`, 'từ cấm', w); }
  });
}
console.log(`Đã quét ${files.length} tệp: ${hits ? hits + ' chỗ cần xem' : 'không thấy gì'}.${images ? ` Có ${images} tệp ảnh hoặc tài liệu, cần tự mở xem.` : ''}`);
process.exitCode = hits ? 1 : 0;
