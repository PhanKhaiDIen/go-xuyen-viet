// NHẠC NỀN LO-FI TỰ SINH: máy tự soạn trong lúc chạy (không có file nhạc), không bao giờ lặp y hệt.
// Vòng hợp âm jazz nhẹ (Đô trưởng) · piano điện · nền êm · bass · trống nhỏ swing · giai điệu ngũ cung thưa
// · tiếng vang + rung nhẹ kiểu băng cát-xét + tiếng đĩa than rè.
// window.MUSIC.setLevel(0 tắt | 1 nhỏ | 2 vừa) · setMood({night, rain}): đêm thì chậm, bỏ trống; mưa thì mờ, vang hơn.
(() => {
  'use strict';
  const VOL = [0, 0.35, 0.7];
  const LOOK = 1.2; // xếp lịch trước 1,2 giây: hẹn giờ có bị chậm (cửa sổ nền) cũng không hụt nhịp

  let A = null, ac = null, nb = null;
  let out, lp, bus, revG, lfoG, hiss;
  let level = 0, timer = null, stopAt = 0;
  let nextT = 0, step = 0, prog = null, mel = 7, motif = null;
  const mood = { night: false, rain: false };

  const F = (s) => 261.63 * Math.pow(2, s / 12); // nửa cung tính từ Đô 4
  // hợp âm: nốt nền (pad / piano) + nốt bass
  const CH = {
    F: { n: [-7, -3, 0, 4], b: -19 },   // Fmaj7
    Em: { n: [-8, -5, -1, 2], b: -20 }, // Em7
    Dm: { n: [-10, -7, -3, 0], b: -22 }, // Dm7
    C: { n: [-5, -1, 0, 4], b: -24 },   // Cmaj7
    Am: { n: [-3, 0, 4, 7], b: -15 },   // Am7
    G: { n: [-5, -1, 2, 5], b: -17 },   // G7
    E7: { n: [-8, -4, -1, 2], b: -20 }, // E7 (màu buồn nhẹ)
  };
  const PROGS = [
    ['F', 'Em', 'Dm', 'C'], ['Dm', 'G', 'C', 'Am'], ['F', 'G', 'Em', 'Am'],
    ['Am', 'F', 'C', 'G'], ['F', 'E7', 'Am', 'G'], ['C', 'Am', 'Dm', 'G'],
  ];
  const PENTA = [9, 12, 14, 16, 19, 21, 24, 26, 28]; // La 4 → Mi 6, thang ngũ cung Đô

  const pick = (a) => a[Math.floor(Math.random() * a.length)];
  const bpm = () => (mood.night ? 62 : 74);

  function impulse(sec) {
    const len = Math.floor(ac.sampleRate * sec), buf = ac.createBuffer(2, len, ac.sampleRate);
    for (let c = 0; c < 2; c++) {
      const d = buf.getChannelData(c);
      for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2.6);
    }
    return buf;
  }

  function setup() {
    if (ac) return true;
    A = window.SFX && window.SFX.audio();
    if (!A) return false;
    ac = A.ac; nb = A.noise;
    build();
    return true;
  }
  // dựng chuỗi xử lý trên context `ac` hiện tại (thật hoặc OfflineAudioContext khi xuất thử)
  function build() {
    out = ac.createGain(); out.gain.value = 0; out.connect(ac.destination);
    lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 2600; lp.Q.value = 0.3; lp.connect(out);
    const rev = ac.createConvolver(); rev.buffer = impulse(3);
    revG = ac.createGain(); revG.gain.value = 0.32; rev.connect(revG).connect(lp);
    bus = ac.createGain(); bus.connect(lp); bus.connect(rev);
    // rung nhẹ cao độ (wow / flutter của băng cát-xét): một LFO nối vào detune của mọi nốt đàn
    const lfo = ac.createOscillator(); lfo.frequency.value = 0.4;
    lfoG = ac.createGain(); lfoG.gain.value = 7; lfo.connect(lfoG); lfo.start();
    // tiếng xì đĩa than rất nhỏ
    hiss = ac.createGain(); hiss.gain.value = 0.012;
    const hs = ac.createBufferSource(), hf = ac.createBiquadFilter();
    hs.buffer = nb; hs.loop = true; hf.type = 'bandpass'; hf.frequency.value = 5000; hf.Q.value = 0.5;
    hs.connect(hf).connect(hiss).connect(out); hs.start();
  }

  // ---- nhạc cụ ----
  function osc(type, f, t0, wob = true) {
    const o = ac.createOscillator(); o.type = type; o.frequency.setValueAtTime(f, t0);
    if (wob) { const L = lfoG; L.connect(o.detune); o.onended = () => { try { L.disconnect(o.detune); } catch (e) { /* đã gỡ */ } }; } // gỡ để không rò bộ nhớ
    return o;
  }
  function env(t0, a, peak, dur, rel = 0.1) {
    const g = ac.createGain();
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.linearRampToValueAtTime(peak, t0 + a);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur + rel);
    return g;
  }
  // piano điện (Rhodes): sin + bội âm bậc 2 tắt nhanh hơn
  function epiano(s, t0, v, dur) {
    const f = F(s), end = t0 + dur + 0.3;
    const o1 = osc('sine', f, t0), o2 = osc('sine', f * 2, t0), o3 = osc('triangle', f, t0);
    const g1 = env(t0, 0.006, v, dur), g2 = env(t0, 0.004, v * 0.35, dur * 0.35), g3 = env(t0, 0.01, v * 0.18, dur * 0.6);
    o1.connect(g1).connect(bus); o2.connect(g2).connect(bus); o3.connect(g3).connect(bus);
    [o1, o2, o3].forEach((o) => { o.start(t0); o.stop(end); });
  }
  // nền êm: 2 sóng tam giác lệch nhau qua bộ lọc thấp, lên chậm
  function pad(ns, t0, dur, v) {
    const fl = ac.createBiquadFilter(); fl.type = 'lowpass'; fl.frequency.value = 700;
    const g = ac.createGain();
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.linearRampToValueAtTime(v, t0 + dur * 0.35);
    g.gain.linearRampToValueAtTime(0.0001, t0 + dur + 0.4);
    fl.connect(g).connect(bus);
    for (const s of ns) for (const d of [-6, 6]) {
      const o = osc('triangle', F(s), t0); o.detune.value = d;
      o.connect(fl); o.start(t0); o.stop(t0 + dur + 0.5);
    }
  }
  function bass(s, t0, dur, v) {
    const o = osc('sine', F(s), t0, false), o2 = osc('triangle', F(s), t0, false);
    const g = env(t0, 0.02, v, dur, 0.08), g2 = env(t0, 0.02, v * 0.25, dur * 0.5);
    o.connect(g).connect(out); o2.connect(g2).connect(lp); // bass đi thẳng, không vang cho đỡ đục
    [o, o2].forEach((x) => { x.start(t0); x.stop(t0 + dur + 0.2); });
  }
  function lead(s, t0, dur, v) {
    const o = osc('triangle', F(s), t0), o2 = osc('sine', F(s) * 2, t0);
    const g = env(t0, 0.03, v, dur, 0.25), g2 = env(t0, 0.02, v * 0.12, dur * 0.5);
    o.connect(g).connect(bus); o2.connect(g2).connect(bus);
    [o, o2].forEach((x) => { x.start(t0); x.stop(t0 + dur + 0.4); });
  }
  function noiseHit(t0, dur, v, type, f, q = 0.7) {
    const s = ac.createBufferSource(), fl = ac.createBiquadFilter(), g = env(t0, 0.002, v, dur, 0.02);
    s.buffer = nb; fl.type = type; fl.frequency.value = f; fl.Q.value = q;
    s.connect(fl).connect(g).connect(lp);
    s.start(t0, Math.random() * 0.8); s.stop(t0 + dur + 0.05);
  }
  function kick(t0, v) {
    const o = ac.createOscillator(), g = env(t0, 0.003, v, 0.22, 0.05);
    o.type = 'sine';
    o.frequency.setValueAtTime(120, t0); o.frequency.exponentialRampToValueAtTime(42, t0 + 0.16);
    o.connect(g).connect(lp); o.start(t0); o.stop(t0 + 0.35);
  }
  const snare = (t0, v) => { noiseHit(t0, 0.14, v, 'bandpass', 1700, 0.6); noiseHit(t0, 0.05, v * 0.6, 'highpass', 4000); };
  const hat = (t0, v) => noiseHit(t0, 0.03, v, 'highpass', 7500);
  const crackle = (t0) => noiseHit(t0, 0.004, 0.06 + Math.random() * 0.1, 'highpass', 2500);

  // ---- soạn nhạc ----
  // giai điệu: một mô-típ 2 ô nhịp (16 móc đơn, null = nghỉ) lặp lại có biến tấu
  function newMotif() {
    const m = [];
    for (let i = 0; i < 16; i++) {
      const on = i % 2 === 0 ? Math.random() < 0.42 : Math.random() < 0.14;
      if (!on) { m.push(null); continue; }
      mel = Math.max(0, Math.min(PENTA.length - 1, mel + pick([-2, -1, -1, 0, 1, 1, 2])));
      m.push({ s: PENTA[mel], len: pick([1, 2, 2, 3, 4]) });
    }
    return m;
  }

  function playStep(st, t) {
    const d8 = 60 / bpm() / 2, e = st % 8, bar = Math.floor(st / 8);
    if (e === 0 && bar % 8 === 0) { prog = pick(PROGS); motif = newMotif(); }
    if (e === 0 && bar % 4 === 0 && bar % 8 && Math.random() < 0.5) motif = newMotif();
    const ch = CH[prog[bar % 4]];
    const tt = t + (e % 2 ? d8 * 0.18 : 0); // swing
    const night = mood.night, intro = bar < 2;
    const section = Math.floor(bar / 8) % 3; // 0 = có giai điệu · 1 = thưa · 2 = có giai điệu + piano rải
    // nền + piano đầu ô nhịp
    if (e === 0) {
      pad(ch.n, t, d8 * 8, night ? 0.05 : 0.04);
      ch.n.forEach((s, i) => epiano(s, t + i * 0.025 + Math.random() * 0.01, 0.07, d8 * 5));
    }
    // piano nhấn lệch phách
    if (e === 3 && Math.random() < 0.6) ch.n.slice(1).forEach((s, i) => epiano(s, tt + i * 0.02, 0.045, d8 * 2.5));
    if (section === 2 && e % 2 === 1 && Math.random() < 0.35) epiano(pick(ch.n) + 12, tt, 0.035, d8 * 2);
    // bass
    if (!intro) {
      if (e === 0) bass(ch.b, t, d8 * 3, 0.32);
      if (e === 5 && Math.random() < 0.7) bass(ch.b + pick([0, 7, 12]), tt, d8 * 2, 0.25);
    }
    // trống (ban đêm bỏ, chỉ để vài tiếng hat)
    if (!intro && !night) {
      if (e === 0 || (e === 5 && Math.random() < 0.6)) kick(tt, 0.5);
      if (e === 2 || e === 6) snare(tt, 0.12);
      if (Math.random() < 0.85) hat(tt, e % 2 ? 0.025 : 0.04);
    } else if (!intro && night && e % 2 === 0 && Math.random() < 0.4) hat(tt, 0.015);
    // giai điệu
    if (!intro && section !== 1 && motif) {
      const n = motif[(bar % 2) * 8 + e];
      if (n) {
        let s = n.s;
        if (bar % 4 >= 2 && Math.random() < 0.25) s = PENTA[Math.max(0, PENTA.indexOf(s) + pick([-1, 1]))] || s; // biến tấu
        lead(s, tt, d8 * n.len, night ? 0.05 : 0.065);
      }
    }
    // đĩa than lách tách
    if (Math.random() < 0.3) crackle(t + Math.random() * d8);
  }

  let rendering = false; // đang xuất thử: các biến ac / out… tạm trỏ sang OfflineAudioContext
  function tick() {
    if (!ac || rendering) return;
    if (stopAt && ac.currentTime > stopAt) { clearInterval(timer); timer = null; stopAt = 0; return; }
    if (stopAt) return;
    while (nextT < ac.currentTime + LOOK) { playStep(step, nextT); nextT += 60 / bpm() / 2; step++; }
  }

  function applyMood() {
    if (!ac) return;
    const now = ac.currentTime;
    lp.frequency.setTargetAtTime(mood.rain ? 1200 : mood.night ? 1700 : 2600, now, 1.5);
    revG.gain.setTargetAtTime(mood.rain ? 0.55 : 0.32, now, 1.5);
    hiss.gain.setTargetAtTime(mood.rain ? 0.004 : 0.012, now, 1.5); // mưa đã có tiếng rì rào riêng
  }

  function setLevel(n) {
    const lv = Math.max(0, Math.min(2, n | 0));
    if (lv && !setup()) return;
    level = lv;
    if (!ac) return;
    const now = ac.currentTime;
    out.gain.cancelScheduledValues(now);
    out.gain.setValueAtTime(out.gain.value, now);
    if (level) {
      out.gain.linearRampToValueAtTime(VOL[level], now + 3); // to dần trong 3 giây
      stopAt = 0;
      if (timer && nextT < now) nextT = now + 0.1; // bật lại giữa lúc đang tắt dần
      if (!timer) { nextT = now + 0.1; step = 0; applyMood(); timer = setInterval(tick, 200); tick(); }
    } else if (timer) {
      out.gain.linearRampToValueAtTime(0, now + 1.5);
      stopAt = now + 1.6;
    }
  }

  function setMood(m) {
    let ch = false;
    for (const k of ['night', 'rain']) if (k in m && !!m[k] !== mood[k]) { mood[k] = !!m[k]; ch = true; }
    if (ch) applyMood();
  }

  // XUẤT THỬ: soạn `sec` giây vào OfflineAudioContext rồi trả về file WAV (Blob) — để nghe mà không cần chạy app
  async function renderWav(sec = 90, m = {}) {
    if (rendering) throw new Error('đang xuất');
    rendering = true;
    const keep = { ac, nb, out, lp, bus, revG, lfoG, hiss, nextT, step, prog, mel, motif, mood: { ...mood } };
    const sr = 44100;
    ac = new OfflineAudioContext(2, sr * sec, sr);
    nb = ac.createBuffer(1, sr, sr);
    const d = nb.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    Object.assign(mood, { night: false, rain: false }, m);
    build();
    applyMood();
    out.gain.value = VOL[2];
    nextT = 0.1; step = 0;
    while (nextT < sec - 1) { playStep(step, nextT); nextT += 60 / bpm() / 2; step++; }
    let buf;
    try { buf = await ac.startRendering(); } finally {
      ({ ac, nb, out, lp, bus, revG, lfoG, hiss, nextT, step, prog, mel, motif } = keep);
      Object.assign(mood, keep.mood);
      rendering = false;
    }
    // WAV 16 bit stereo
    const n = buf.length, view = new DataView(new ArrayBuffer(44 + n * 4));
    const w = (o, str) => [...str].forEach((c, i) => view.setUint8(o + i, c.charCodeAt(0)));
    w(0, 'RIFF'); view.setUint32(4, 36 + n * 4, true); w(8, 'WAVEfmt '); view.setUint32(16, 16, true);
    view.setUint16(20, 1, true); view.setUint16(22, 2, true); view.setUint32(24, sr, true); view.setUint32(28, sr * 4, true);
    view.setUint16(32, 4, true); view.setUint16(34, 16, true); w(36, 'data'); view.setUint32(40, n * 4, true);
    const L = buf.getChannelData(0), R = buf.getChannelData(1);
    for (let i = 0, o = 44; i < n; i++, o += 4) {
      view.setInt16(o, Math.max(-1, Math.min(1, L[i])) * 32767, true);
      view.setInt16(o + 2, Math.max(-1, Math.min(1, R[i])) * 32767, true);
    }
    return new Blob([view], { type: 'audio/wav' });
  }

  window.MUSIC = { setLevel, renderWav, setMood, get level() { return level; }, get mood() { return { ...mood }; }, get playing() { return !!timer && !stopAt; } };
})();
