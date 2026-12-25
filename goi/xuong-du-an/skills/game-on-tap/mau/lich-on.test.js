const test = require('node:test'), assert = require('node:assert'), L = require('./lich-on.js');

test('đúng thì giãn dần 1, 3, 7, 16, 35 ngày rồi giữ ở 35', () => {
  const s = L.newState(); let day = 100;
  for (const gap of [1, 3, 7, 16, 35, 35]) { const it = L.answer(s, 'a', true, day); assert.equal(it.due - day, gap); day = it.due; }
});
test('sai thì về mốc 1 ngày; đúng lại trong ngày không lên hộp', () => {
  const s = L.newState(); L.answer(s, 'a', true, 100); L.answer(s, 'a', true, 101); L.answer(s, 'a', false, 104);
  L.answer(s, 'a', true, 104);
  assert.deepEqual(s.items.a, { box: 1, due: 105, last: 104, miss: 1 });
});
test('câu từng sai đứng trước, bài mới có giới hạn', () => {
  const s = L.newState(); L.answer(s, 'a', true, 100); L.answer(s, 'b', false, 100);
  assert.deepEqual(L.pick(s, ['a', 'b', 'c', 'd', 'e', 'f'], 101, 10, 2), ['b', 'a', 'c', 'd']);
});
test('chơi 60 ngày không bao giờ hết câu, cuối cùng học hết', () => {
  const s = L.newState(), ids = Array.from({ length: 30 }, (_, i) => 'q' + i);
  for (let d = 0; d < 60; d++) { const run = L.pick(s, ids, d); assert.ok(run.length); assert.equal(new Set(run).size, run.length); run.forEach((id, i) => L.answer(s, id, (d + i) % 7 > 0, d)); }
  assert.equal(Object.keys(s.items).length, 30);
});
test('ngày tính theo giờ máy', () => assert.equal(L.dayNum(new Date(2027, 0, 5, 0, 1)) - L.dayNum(new Date(2027, 0, 4, 23, 59)), 1));
