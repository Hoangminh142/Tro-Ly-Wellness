// Lịch nhắc lại cách quãng, dùng cho mọi môn. Không đụng giao diện hay nơi lưu.
// state là một đối tượng thường, lưu bằng JSON được: { items: { [id]: { box, due, last, miss } } }
(function (root) {
  const STEPS = [1, 3, 7, 16, 35]; // số ngày chờ sau mỗi lần nhớ đúng

  // Số thứ tự của ngày theo giờ trên máy người chơi, để qua nửa đêm là sang ngày mới.
  const dayNum = (d = new Date()) => Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5);
  const newState = () => ({ items: {} });

  // Ghi lần trả lời đầu tiên của một câu trong lượt. Trong cùng ngày, đúng lại không làm câu lên hộp.
  function answer(state, id, ok, today) {
    const it = state.items[id];
    if (!it) return state.items[id] = { box: 1, due: today + STEPS[0], last: today, miss: ok ? 0 : 1 };
    if (!ok) { it.box = 1; it.miss++; it.due = today + STEPS[0]; it.last = today; }
    else if (it.last !== today) { it.box = Math.min(it.box + 1, STEPS.length); it.due = today + STEPS[it.box - 1]; it.last = today; }
    return it;
  }

  // Chọn câu cho một lượt: câu đến hạn (từng sai nhiều đứng trước), bài mới, rồi câu lâu chưa gặp.
  function pick(state, ids, today, size = 10, maxNew = 3) {
    const known = ids.filter(id => state.items[id]), get = id => state.items[id];
    const due = known.filter(id => get(id).due <= today).sort((a, b) => get(b).miss - get(a).miss || get(a).due - get(b).due);
    const fresh = ids.filter(id => !state.items[id]).slice(0, maxNew);
    const rest = known.filter(id => get(id).due > today).sort((a, b) => get(a).last - get(b).last);
    return [...due, ...fresh, ...rest].slice(0, size);
  }

  const report = (state, today) => {
    const all = Object.entries(state.items), names = l => l.map(([id]) => id);
    return {
      firm: names(all.filter(([, v]) => v.box >= 3)),
      weak: names(all.filter(([, v]) => v.miss > 0 && v.box < 3).sort((a, b) => b[1].miss - a[1].miss)),
      due: names(all.filter(([, v]) => v.due <= today)),
    };
  };

  const api = { STEPS, dayNum, newState, answer, pick, report };
  root.LichOn = api;
  if (typeof module !== 'undefined') module.exports = api;
})(typeof self !== 'undefined' ? self : globalThis);
