// Mô phỏng bộ đếm phím: đồng hồ sự kiện nhảy 15,6 ms; JS nhận sự kiện sau 0,1-1 ms (hoặc dồn khi main bận)
const Q = (t) => Math.floor(t / 15.6) * 15.6;
function mk(rule) {
  const downs = []; let n = 0;
  return {
    down(a, r) { downs.push({ t: Q(a), r }); if (downs.length > 8) downs.shift(); },
    up(a, r) { const t = Q(a); while (downs.length && (t - downs[0].t > 1500 || t - downs[0].t < -1000)) downs.shift(); if (rule(downs, t, r)) n++; },
    get n() { return n; },
  };
}
const RULES = {
  // A: chỉ e.time, so mới nhất (bản đang có)
  A(d, t) { const L = d[d.length - 1]; if (L && t - L.t >= 0 && t - L.t < 8) { d.pop(); return false; } d.shift(); if (d.length > 3) d.length = 0; return true; },
  // B: cùng / kề bước đồng hồ VÀ nhận sát nhau
  B(d, t, r) { const L = d[d.length - 1]; if (L && t - L.t >= 0 && t - L.t <= 16 && r - L.r < 2) { d.pop(); return false; } d.shift(); if (d.length > 3) d.length = 0; return true; },
  // C: chỉ thời điểm nhận (hrtime), so mới nhất
  C(d, t, r) { const L = d[d.length - 1]; if (L && r - L.r < 2) { d.pop(); return false; } d.shift(); if (d.length > 3) d.length = 0; return true; },
};
function sim(rule, evts, busy) {
  const flush = evts[evts.length - 1][1] + 5;
  const c = mk(rule);
  for (const [k, a] of evts) c[k](a, busy ? flush + Math.random() * 0.05 : a + 0.1 + Math.random() * 0.9);
  return c.n;
}
const N = 3000;
for (const [name, rule] of Object.entries(RULES)) for (const busy of [false, true]) {
  const bad = {};
  for (let i = 0; i < N; i++) {
    const o = Math.random() * 20; let e;
    e = []; for (let j = 0; j < 7; j++) { const t = o + j * 150; e.push(['down', t], ['up', t + 50 + Math.random() * 60]); }
    if (sim(rule, e, busy) !== 7) bad.thuong = (bad.thuong || 0) + 1;
    e = []; const P = { 4: 2, 6: 3 };
    for (let j = 0; j < 7; j++) { const t = o + j * 150; e.push(['down', t]); const lag = Math.random() * 12; for (let k = 0; k < (P[j] || 0); k++) e.push(['down', t + lag + k * 0.3], ['up', t + lag + 0.2 + k * 0.3]); e.push(['up', t + 50 + Math.random() * 60]); }
    if (sim(rule, e, busy) !== 7) bad.unikey = (bad.unikey || 0) + 1;
    e = [['down', o], ['down', o + 40], ['up', o + 45 + Math.random() * 10], ['up', o + 100]];
    if (sim(rule, e, busy) !== 2) bad.rollover = (bad.rollover || 0) + 1;
  }
  console.log(name, busy ? 'main BAN' : 'binh thuong', JSON.stringify(bad));
}
