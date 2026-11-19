// NHẠC NỀN LO-FI TỰ SINH: máy tự soạn trong lúc chạy (không có file nhạc), không bao giờ lặp y hệt.
// 10 BÀI chạy luân phiên (`SONGS`), mỗi bài ~3 phút: giọng, nhịp, vòng hợp âm, đàn đệm (piano điện / đàn tranh /
// chuông / organ), kiểu đệm (khối / rải / bossa / ngân), giai điệu (sáo / chuông / huýt sáo / đàn bầu), trống
// (swing / boom-bap / half-time / bossa / chổi / shuffle / không) và bass (gốc / ngân / bossa / đi bộ) riêng.
// Chung: nền êm, tiếng vang, rung nhẹ kiểu băng cát-xét, đĩa than rè. Hết bài thì nhỏ dần 2 ô nhịp, nghỉ rồi sang bài kế.
// window.MUSIC.setLevel(0 tắt | 1 nhỏ | 2 vừa) · pause() / resume() / toggle() · next() / prev() · setSong(i)
// · onChange(fn) báo đổi bài / trạng thái · setMood({night, rain}): đêm thì chậm, bỏ trống; mưa thì mờ, vang hơn.
(() => {
  'use strict';
  const VOL = [0, 0.24, 0.48]; // thấp hơn hiệu ứng một chút; có nén ở đầu ra nên không méo
  const LOOK = 1.2; // xếp lịch trước 1,2 giây: hẹn giờ có bị chậm (cửa sổ nền) cũng không hụt nhịp
  const SONG_SEC = 180; // độ dài một bài (làm tròn tới 8 ô nhịp)
  let songSec = SONG_SEC; // xuất thử có thể rút ngắn để nghe chỗ chuyển bài

  let A = null, ac = null, nb = null;
  let out, lp, bus, revG, lfoG, hiss;
  let fade = null, W = null, DRY = null; // nút nhỏ dần RIÊNG của bài đang phát: W → tiếng vang, DRY → thẳng
  let level = 0, paused = false, timer = null, stopAt = 0;
  let nextT = 0, step = 0, bars = 56, prog = null, mel = 7, motif = null, lastBau = null;
  let cur = 0, song = null;
  const mood = { night: false, rain: false };
  const subs = [];

  // ---- nhạc lý (mọi nốt tính bằng nửa cung từ Đô 4, rồi dịch theo giọng của bài) ----
  const F = (s) => 261.63 * Math.pow(2, (s + (song ? song.key : 0)) / 12);
  // hợp âm: nốt nền (pad / đàn đệm) + nốt bass
  const CH = {
    C: { n: [-5, -1, 0, 4], b: -24 },     // Cmaj7
    Dm: { n: [-10, -7, -3, 0], b: -22 },  // Dm7
    Em: { n: [-8, -5, -1, 2], b: -20 },   // Em7
    F: { n: [-7, -3, 0, 4], b: -19 },     // Fmaj7
    Fm: { n: [-7, -4, 0, 2], b: -19 },    // Fm6 (mượn giọng thứ, buồn nhẹ)
    G: { n: [-5, -1, 2, 5], b: -17 },     // G7
    Gs: { n: [-5, 0, 2, 5], b: -17 },     // G7sus4
    Am: { n: [-3, 0, 4, 7], b: -15 },     // Am7
    A7: { n: [-3, 1, 4, 7], b: -15 },     // A7
    E7: { n: [-8, -4, -1, 2], b: -20 },   // E7 (màu buồn nhẹ)
    Bb: { n: [-10, -7, -3, -2], b: -14 }, // Bbmaj7
    Bo: { n: [-10, -7, -3, -1], b: -13 }, // Bm7b5
  };
  const PENTA = [9, 12, 14, 16, 19, 21, 24, 26, 28];          // La 4 → Mi 6, ngũ cung Đô (= ngũ cung La thứ)
  const MAJOR = [11, 12, 14, 16, 17, 19, 21, 23, 24, 26, 28]; // Si 4 → Mi 6, Đô trưởng đủ 7 nốt
  const ARPS = [[0, 1, 2, 3, 2, 1, 2, 3], [0, 2, 1, 3, 0, 2, 1, 3], [3, 2, 1, 0, 1, 2, 3, 2], [0, 1, 3, 1, 2, 1, 3, 2]];

  // keys: đàn đệm · comp: kiểu đệm · lead: giai điệu · drums / bass: kiểu · bpm [ngày, đêm] · dens: độ dày giai điệu
  const SONGS = [
    { name: 'Chiều làng', key: 0, bpm: [74, 62], swing: 0.18, keys: 'ep', comp: 'block', lead: 'flute', drums: 'swing', bass: 'root',
      scale: PENTA, start: 7, dens: 0.42,
      progs: [['F', 'Em', 'Dm', 'C'], ['Dm', 'G', 'C', 'Am'], ['F', 'G', 'Em', 'Am'], ['Am', 'F', 'C', 'G'], ['F', 'E7', 'Am', 'G'], ['C', 'Am', 'Dm', 'G']] },
    { name: 'Mưa mái hiên', key: -2, bpm: [66, 56], swing: 0.12, keys: 'bell', comp: 'arp', lead: 'flute', drums: 'brush', bass: 'long',
      scale: PENTA, start: 2, dens: 0.3, pad: 0.05,
      progs: [['Am', 'Dm', 'Em', 'Am'], ['Am', 'F', 'Dm', 'E7'], ['Dm', 'Am', 'Bb', 'E7'], ['Am', 'G', 'F', 'E7']] },
    { name: 'Phố cổ đèn lồng', key: 2, bpm: [86, 72], swing: 0, keys: 'ep', comp: 'bossa', lead: 'whistle', drums: 'bossa', bass: 'bossa',
      scale: MAJOR, start: 5, dens: 0.4,
      progs: [['Dm', 'G', 'C', 'A7'], ['F', 'Fm', 'C', 'A7'], ['Dm', 'G', 'Em', 'A7'], ['C', 'A7', 'Dm', 'G']] },
    { name: 'Sông quê', key: -3, bpm: [64, 56], swing: 0.1, keys: 'pluck', comp: 'arp', lead: 'bau', drums: 'none', bass: 'long',
      scale: PENTA, start: 4, dens: 0.36, pad: 0.035,
      progs: [['C', 'Am', 'F', 'G'], ['Am', 'Em', 'F', 'C'], ['F', 'C', 'Gs', 'G'], ['C', 'F', 'Am', 'G']] },
    { name: 'Ga tàu sớm', key: 3, bpm: [90, 72], swing: 0.08, keys: 'organ', comp: 'block', lead: 'bell', drums: 'boom', bass: 'root',
      scale: PENTA, start: 5, dens: 0.45, pad: 0.025,
      progs: [['C', 'G', 'Am', 'F'], ['F', 'G', 'C', 'Am'], ['Dm', 'F', 'G', 'C'], ['C', 'Em', 'F', 'G']] },
    { name: 'Đêm trăng', key: 1, bpm: [58, 52], swing: 0.1, keys: 'bell', comp: 'hold', lead: 'flute', drums: 'none', bass: 'long',
      scale: PENTA, start: 5, dens: 0.26, pad: 0.055,
      progs: [['F', 'C', 'Dm', 'Am'], ['Am', 'Em', 'F', 'C'], ['Dm', 'Am', 'Bb', 'F'], ['F', 'G', 'Em', 'Am']] },
    { name: 'Gió đồng', key: -5, bpm: [80, 66], swing: 0.22, keys: 'pluck', comp: 'arp', lead: 'flute', drums: 'shuffle', bass: 'root',
      scale: PENTA, start: 7, dens: 0.45,
      progs: [['C', 'F', 'C', 'G'], ['Am', 'F', 'C', 'G'], ['F', 'G', 'C', 'C'], ['C', 'Am', 'F', 'Gs']] },
    { name: 'Chợ phiên', key: 4, bpm: [96, 78], swing: 0.12, keys: 'pluck', comp: 'bossa', lead: 'bau', drums: 'boom', bass: 'walk',
      scale: PENTA, start: 5, dens: 0.5, pad: 0.03,
      progs: [['C', 'Am', 'F', 'G'], ['Dm', 'G', 'C', 'C'], ['F', 'G', 'Am', 'Am'], ['C', 'G', 'F', 'C']] },
    { name: 'Cà phê vỉa hè', key: -4, bpm: [82, 66], swing: 0.25, keys: 'ep', comp: 'block', lead: 'whistle', drums: 'brush', bass: 'walk',
      scale: MAJOR, start: 6, dens: 0.4,
      progs: [['Dm', 'G', 'C', 'A7'], ['Em', 'A7', 'Dm', 'G'], ['F', 'Bo', 'E7', 'Am'], ['Dm', 'G', 'Em', 'A7']] },
    { name: 'Trở về nhà', key: -1, bpm: [70, 60], swing: 0.15, keys: 'ep', comp: 'arp', lead: 'bau', drums: 'half', bass: 'root',
      scale: PENTA, start: 6, dens: 0.38,
      progs: [['F', 'G', 'Em', 'Am'], ['F', 'C', 'G', 'Am'], ['Dm', 'Em', 'F', 'G'], ['F', 'G', 'C', 'C']] },
  ];

  const pick = (a) => a[Math.floor(Math.random() * a.length)];
  const mod = (i) => ((i % SONGS.length) + SONGS.length) % SONGS.length;
  const bpm = () => (song || SONGS[0]).bpm[mood.night ? 1 : 0];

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
    out = ac.createGain(); out.gain.value = 0;
    const comp = ac.createDynamicsCompressor(); comp.threshold.value = -18; comp.knee.value = 12; comp.ratio.value = 4; comp.attack.value = 0.01; comp.release.value = 0.25;
    out.connect(comp).connect(ac.destination);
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
  // mỗi bài một cặp nút âm lượng riêng: bỏ qua bài thì nhỏ dần đúng bài cũ, các nốt đã xếp lịch của nó tắt theo
  function newFade() {
    const old = fade;
    fade = { w: ac.createGain(), d: ac.createGain() };
    fade.w.connect(bus); fade.d.connect(lp);
    W = fade.w; DRY = fade.d;
    if (old && !rendering) setTimeout(() => { try { old.w.disconnect(); old.d.disconnect(); } catch (e) { /* đã gỡ */ } }, 6000);
  }
  function fadeTo(t, sec) {
    for (const g of [fade.w.gain, fade.d.gain]) {
      if (g.cancelAndHoldAtTime) g.cancelAndHoldAtTime(t); else { g.cancelScheduledValues(t); g.setValueAtTime(g.value, t); }
      g.linearRampToValueAtTime(0.0001, t + sec);
    }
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
  const play = (nodes, t0, end) => nodes.forEach((o) => { o.start(t0); o.stop(end); });
  // piano điện (Rhodes): sin + bội âm bậc 2 tắt nhanh hơn
  function epiano(s, t0, v, dur) {
    const f = F(s);
    const o1 = osc('sine', f, t0), o2 = osc('sine', f * 2, t0), o3 = osc('triangle', f, t0);
    const g1 = env(t0, 0.006, v, dur), g2 = env(t0, 0.004, v * 0.35, dur * 0.35), g3 = env(t0, 0.01, v * 0.18, dur * 0.6);
    o1.connect(g1).connect(W); o2.connect(g2).connect(W); o3.connect(g3).connect(W);
    play([o1, o2, o3], t0, t0 + dur + 0.3);
  }
  // đàn tranh / gảy: răng cưa qua bộ lọc khép nhanh → tiếng "tưng" mộc
  function pluck(s, t0, v, dur) {
    const f = F(s), d = Math.min(dur, 1.4);
    const o = osc('sawtooth', f, t0), o2 = osc('triangle', f * 2, t0);
    const fl = ac.createBiquadFilter(); fl.type = 'lowpass'; fl.Q.value = 1.5;
    fl.frequency.setValueAtTime(Math.min(9000, f * 9), t0); fl.frequency.exponentialRampToValueAtTime(f * 1.6, t0 + 0.22);
    const g = env(t0, 0.003, v * 0.55, d * 0.5, 0.35), g2 = env(t0, 0.002, v * 0.2, 0.1);
    o.connect(fl).connect(g).connect(W); o2.connect(g2).connect(W);
    play([o, o2], t0, t0 + d + 0.5);
  }
  // chuông / vibraphone: sin ngân dài + bội âm cao tắt nhanh
  function bell(s, t0, v, dur) {
    const f = F(s);
    const o1 = osc('sine', f, t0), o2 = osc('sine', f * 4, t0, false), o3 = osc('sine', f * 2.01, t0);
    const g1 = env(t0, 0.004, v, dur + 0.6, 0.4), g2 = env(t0, 0.002, v * 0.18, 0.12), g3 = env(t0, 0.004, v * 0.12, dur * 0.5);
    o1.connect(g1).connect(W); o2.connect(g2).connect(W); o3.connect(g3).connect(W);
    play([o1, o2, o3], t0, t0 + dur + 1.1);
  }
  // organ: cộng 3 sin, giữ đều rồi nhả
  function organ(s, t0, v, dur) {
    const f = F(s), g = ac.createGain();
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.linearRampToValueAtTime(v * 0.7, t0 + 0.05);
    g.gain.setValueAtTime(v * 0.7, t0 + dur);
    g.gain.linearRampToValueAtTime(0.0001, t0 + dur + 0.15);
    g.connect(W);
    const os = [[1, 1], [2, 0.45], [3, 0.2]].map(([k, a]) => {
      const o = osc('sine', f * k, t0), og = ac.createGain(); og.gain.value = a; o.connect(og).connect(g); return o;
    });
    play(os, t0, t0 + dur + 0.2);
  }
  const KEYS = { ep: epiano, pluck, bell, organ };
  const keyNote = (s, t0, v, dur) => KEYS[song.keys](s, t0, song.keys === 'organ' ? v * 0.8 : v, dur);

  // nền êm: 2 sóng tam giác lệch nhau qua bộ lọc thấp, lên chậm
  function pad(ns, t0, dur, v) {
    const fl = ac.createBiquadFilter(); fl.type = 'lowpass'; fl.frequency.value = 700;
    const g = ac.createGain();
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.linearRampToValueAtTime(v, t0 + dur * 0.35);
    g.gain.linearRampToValueAtTime(0.0001, t0 + dur + 0.4);
    fl.connect(g).connect(W);
    for (const s of ns) for (const d of [-6, 6]) {
      const o = osc('triangle', F(s), t0); o.detune.value = d;
      o.connect(fl); o.start(t0); o.stop(t0 + dur + 0.5);
    }
  }
  function bass(s, t0, dur, v) {
    const o = osc('sine', F(s), t0, false), o2 = osc('triangle', F(s), t0, false);
    const g = env(t0, 0.02, v, dur, 0.08), g2 = env(t0, 0.02, v * 0.25, dur * 0.5);
    o.connect(g).connect(DRY); o2.connect(g2).connect(DRY); // bass đi thẳng, không vang cho đỡ đục
    play([o, o2], t0, t0 + dur + 0.2);
  }
  // sáo: tam giác + bội âm nhẹ
  function flute(s, t0, dur, v) {
    const o = osc('triangle', F(s), t0), o2 = osc('sine', F(s) * 2, t0);
    const g = env(t0, 0.03, v, dur, 0.25), g2 = env(t0, 0.02, v * 0.12, dur * 0.5);
    o.connect(g).connect(W); o2.connect(g2).connect(W);
    play([o, o2], t0, t0 + dur + 0.4);
  }
  // huýt sáo: sin trong, lên chậm, rung theo băng
  function whistle(s, t0, dur, v) {
    const o = osc('sine', F(s), t0), g = env(t0, 0.06, v * 1.1, dur, 0.2);
    o.connect(g).connect(W);
    play([o], t0, t0 + dur + 0.35);
  }
  // đàn bầu: luyến từ nốt trước sang, rung (vibrato) vào sau, cuối nốt đôi khi nhấn lên nửa cung
  function bau(s, t0, dur, v) {
    const f = F(s), from = lastBau != null && Math.abs(lastBau - s) <= 7 ? F(lastBau) : f, end = t0 + dur + 0.45;
    const o = osc('sine', from, t0, false), o2 = osc('triangle', from, t0, false);
    const vib = ac.createOscillator(), vg = ac.createGain();
    vib.frequency.value = 5.2;
    vg.gain.setValueAtTime(0, t0); vg.gain.linearRampToValueAtTime(f * 0.014, t0 + Math.min(dur, 0.7));
    vib.connect(vg); vg.connect(o.frequency); vg.connect(o2.frequency);
    const bend = dur > 0.5 && Math.random() < 0.3;
    for (const x of [o, o2]) {
      x.frequency.setValueAtTime(from, t0);
      x.frequency.exponentialRampToValueAtTime(f, t0 + 0.1);
      if (bend) { x.frequency.setValueAtTime(f, t0 + dur * 0.6); x.frequency.exponentialRampToValueAtTime(f * 1.06, t0 + dur * 0.85); }
    }
    const g = env(t0, 0.04, v * 1.05, dur, 0.35), g2 = env(t0, 0.04, v * 0.16, dur, 0.3);
    o.connect(g).connect(W); o2.connect(g2).connect(W);
    play([o, o2, vib], t0, end);
    lastBau = s;
  }
  const LEADS = { flute, whistle, bau, bell: (s, t0, dur, v) => bell(s, t0, v * 0.9, dur) };

  function noiseHit(t0, dur, v, type, f, q = 0.7, dest = DRY) {
    const s = ac.createBufferSource(), fl = ac.createBiquadFilter(), g = env(t0, 0.002, v, dur, 0.02);
    s.buffer = nb; fl.type = type; fl.frequency.value = f; fl.Q.value = q;
    s.connect(fl).connect(g).connect(dest);
    s.start(t0, Math.random() * 0.8); s.stop(t0 + dur + 0.05);
  }
  function kick(t0, v) {
    const o = ac.createOscillator(), g = env(t0, 0.003, v, 0.22, 0.05);
    o.type = 'sine';
    o.frequency.setValueAtTime(120, t0); o.frequency.exponentialRampToValueAtTime(42, t0 + 0.16);
    o.connect(g).connect(DRY); o.start(t0); o.stop(t0 + 0.35);
  }
  const snare = (t0, v) => { noiseHit(t0, 0.14, v, 'bandpass', 1700, 0.6); noiseHit(t0, 0.05, v * 0.6, 'highpass', 4000); };
  const hat = (t0, v) => noiseHit(t0, 0.03, v, 'highpass', 7500);
  const rim = (t0, v) => noiseHit(t0, 0.025, v, 'bandpass', 2600, 4);
  const shaker = (t0, v) => noiseHit(t0, 0.05, v, 'bandpass', 6500, 1.2);
  const brush = (t0, v) => noiseHit(t0, 0.2, v, 'bandpass', 3200, 0.4);
  let noVinyl = false; // xuất video: bỏ tiếng đĩa than lách tách + tiếng xì (nghe qua loa ngoài dễ tưởng là rè)
  const crackle = (t0) => noVinyl || noiseHit(t0, 0.004, 0.06 + Math.random() * 0.1, 'highpass', 2500, 0.7, lp); // chung, không theo bài

  // ---- soạn nhạc ----
  // giai điệu: một mô-típ 2 ô nhịp (16 móc đơn, null = nghỉ) lặp lại có biến tấu
  function newMotif() {
    const m = [], sc = song.scale;
    for (let i = 0; i < 16; i++) {
      const on = i % 2 === 0 ? Math.random() < song.dens : Math.random() < song.dens * 0.33;
      if (!on) { m.push(null); continue; }
      mel = Math.max(0, Math.min(sc.length - 1, mel + pick([-2, -1, -1, 0, 1, 1, 2])));
      m.push({ i: mel, len: pick([1, 2, 2, 3, 4]) });
    }
    return m;
  }
  // phách mạnh: kéo nốt giai điệu về nốt gần nhất thuộc hợp âm (đỡ nghịch tai khi đổi thang / vòng hợp âm)
  function fit(s, ch) {
    const pcs = ch.n.map((n) => ((n % 12) + 12) % 12);
    let best = s, bd = 4;
    for (const c of song.scale) {
      const dd = Math.abs(c - s);
      if (dd < bd && pcs.includes(c % 12)) { best = c; bd = dd; }
    }
    return best;
  }
  const into = (b, n) => b + ((((n - b) % 12) + 12) % 12); // nốt hợp âm `n` đưa về ngay trên bass `b`

  function playStep(st, t) {
    const d8 = 60 / bpm() / 2, e = st % 8, bar = Math.floor(st / 8);
    if (e === 0 && bar % 8 === 0) { prog = pick(song.progs); motif = newMotif(); }
    if (e === 0 && bar % 4 === 0 && bar % 8 && Math.random() < 0.5) motif = newMotif();
    const ch = CH[prog[bar % 4]], nx = CH[prog[(bar + 1) % 4]];
    const tt = t + (e % 2 ? d8 * song.swing : 0);
    const night = mood.night, intro = bar < 2, outro = bar >= bars - 2;
    const section = Math.floor(bar / 8) % 3; // 0 = có giai điệu · 1 = thưa · 2 = có giai điệu + đàn rải thêm
    // nền
    if (e === 0) pad(ch.n, t, d8 * 8, (song.pad || 0.04) * (night ? 1.25 : 1));
    // đàn đệm
    const c = song.comp;
    if (c === 'block') {
      if (e === 0) ch.n.forEach((s, i) => keyNote(s, t + i * 0.025 + Math.random() * 0.01, 0.07, d8 * 5));
      if (e === 3 && Math.random() < 0.6) ch.n.slice(1).forEach((s, i) => keyNote(s, tt + i * 0.02, 0.045, d8 * 2.5));
    } else if (c === 'arp') {
      if (e === 0) keyNote(ch.n[0], t, 0.05, d8 * 6);
      const a = ARPS[(bar >> 3) % ARPS.length];
      if (!(night && e % 2) || Math.random() < 0.5) keyNote(ch.n[a[e]] + (e >= 4 && section === 2 ? 12 : 0), tt, 0.05, d8 * 3);
    } else if (c === 'bossa') {
      const hits = bar % 2 ? [0, 3, 6] : [0, 2, 5];
      if (hits.includes(e)) ch.n.forEach((s, i) => keyNote(s, tt + i * 0.012, e ? 0.045 : 0.06, d8 * (e === 0 ? 2 : 1.5)));
    } else if (c === 'hold') {
      if (e === 0) ch.n.forEach((s, i) => keyNote(s, t + i * 0.06, 0.055, d8 * 7));
      if (e === 4 && Math.random() < 0.5) keyNote(pick(ch.n) + 12, tt, 0.035, d8 * 3);
    }
    if (section === 2 && c !== 'arp' && e % 2 === 1 && Math.random() < 0.3) keyNote(pick(ch.n) + 12, tt, 0.035, d8 * 2);
    // bass
    if (!intro) {
      const b = ch.b, bs = song.bass;
      if (bs === 'root') {
        if (e === 0) bass(b, t, d8 * 3, 0.32);
        if (e === 5 && Math.random() < 0.7) bass(b + pick([0, 7, 12]), tt, d8 * 2, 0.25);
      } else if (bs === 'long') {
        if (e === 0) bass(b, t, d8 * 7, 0.28);
      } else if (bs === 'bossa') {
        if (e === 0) bass(b, t, d8 * 2.6, 0.3);
        if (e === 3) bass(b + 7, tt, d8 * 0.9, 0.24);
        if (e === 4) bass(b + 7, tt, d8 * 2.6, 0.26);
      } else if (bs === 'walk' && e % 2 === 0) {
        const tones = ch.n.map((n) => into(b, n)).filter((x) => x > b).sort((x, y) => x - y);
        const s = e === 0 ? b : e === 2 ? pick(tones.slice(0, 2)) : e === 4 ? (tones.includes(b + 7) ? b + 7 : tones[tones.length - 1]) : nx.b + pick([-1, 1, 2]);
        bass(s > b + 12 ? s - 12 : s, tt, d8 * 1.7, e === 0 ? 0.3 : 0.24);
      }
    }
    // trống (ban đêm bỏ, chỉ để vài tiếng hat)
    const dr = song.drums;
    if (!intro && !outro && !night && dr !== 'none') {
      if (dr === 'swing') {
        if (e === 0 || (e === 5 && Math.random() < 0.6)) kick(tt, 0.5);
        if (e === 2 || e === 6) snare(tt, 0.12);
        if (Math.random() < 0.85) hat(tt, e % 2 ? 0.025 : 0.04);
      } else if (dr === 'boom') {
        if (e === 0 || (e === 3 && Math.random() < 0.5) || (e === 5 && Math.random() < 0.4)) kick(tt, 0.5);
        if (e === 2 || e === 6) snare(tt, 0.14);
        hat(tt, e % 2 ? 0.022 : 0.038);
      } else if (dr === 'half') {
        if (e === 0 || (e === 3 && Math.random() < 0.4)) kick(tt, 0.48);
        if (e === 4) snare(tt, 0.15);
        if (Math.random() < 0.9) hat(tt, e % 2 ? 0.02 : 0.034);
      } else if (dr === 'bossa') {
        if (e === 0 || e === 3 || e === 4 || e === 7) kick(tt, 0.32);
        if ((bar % 2 ? [0, 3, 6] : [2, 4]).includes(e)) rim(tt, 0.09);
        shaker(tt, e % 2 ? 0.03 : 0.018);
      } else if (dr === 'brush') {
        if (e === 0 || e === 4) kick(tt, 0.3);
        if (e % 2 === 0) brush(tt, e === 2 || e === 6 ? 0.05 : 0.03);
        if (e % 2 && Math.random() < 0.4) hat(tt, 0.015);
      } else if (dr === 'shuffle') {
        if (e === 0 || e === 4) kick(tt, 0.42);
        if (e === 2 || e === 6) snare(tt, 0.09);
        hat(tt, e % 2 ? 0.02 : 0.035);
      }
    } else if (!intro && night && dr !== 'none' && e % 2 === 0 && Math.random() < 0.4) hat(tt, 0.015);
    // giai điệu
    if (!intro && !outro && section !== 1 && motif) {
      const n = motif[(bar % 2) * 8 + e];
      if (n) {
        const sc = song.scale;
        let i = n.i;
        if (bar % 4 >= 2 && Math.random() < 0.25) i = Math.max(0, Math.min(sc.length - 1, i + pick([-1, 1]))); // biến tấu
        let s = sc[i];
        if (e % 4 === 0 && Math.random() < 0.6) s = fit(s, ch);
        LEADS[song.lead](s, tt, d8 * n.len, night ? 0.05 : 0.065);
      }
    }
    // đĩa than lách tách
    if (Math.random() < 0.3) crackle(t + Math.random() * d8);
  }

  // bắt đầu bài `i` tại thời điểm `t` (đã xếp lịch)
  function startSong(i, t) {
    cur = mod(i); song = SONGS[cur];
    step = 0; prog = null; motif = null; lastBau = null; mel = song.start;
    bars = Math.max(songSec < SONG_SEC ? 4 : 32, Math.round((songSec * bpm()) / 240 / 8) * 8);
    newFade();
    if (!rendering) setTimeout(emit, Math.max(0, (t - ac.currentTime) * 1000));
  }
  // xếp lịch một bước móc đơn; hết bài: 2 ô nhịp cuối nhỏ dần, nghỉ 1,6 giây rồi sang bài kế
  function schedule() {
    if (step >= bars * 8) { nextT += 1.6; startSong(cur + 1, nextT); }
    if (step === (bars - 2) * 8) fadeTo(nextT, (60 / bpm()) * 8);
    playStep(step, nextT);
    nextT += 60 / bpm() / 2; step++;
  }

  let rendering = false; // đang xuất thử: các biến ac / out… tạm trỏ sang OfflineAudioContext
  function tick() {
    if (!ac || rendering) return;
    if (stopAt && ac.currentTime > stopAt) { clearInterval(timer); timer = null; stopAt = 0; return; }
    if (stopAt) return;
    if (ac.state !== 'running' && !paused) ac.resume().catch(() => {}); // thiết bị âm thanh đổi / máy vừa dậy
    if (nextT < ac.currentTime - 1) nextT = ac.currentTime + 0.1; // JS bị đóng băng lâu: không dồn nốt cũ
    let n = 0;
    while (nextT < ac.currentTime + LOOK && n++ < 64) schedule();
  }

  function applyMood() {
    if (!ac) return;
    const now = ac.currentTime;
    lp.frequency.setTargetAtTime(mood.rain ? 1200 : mood.night ? 1700 : 2600, now, 1.5);
    revG.gain.setTargetAtTime(mood.rain ? 0.55 : 0.32, now, 1.5);
    hiss.gain.setTargetAtTime(noVinyl ? 0 : mood.rain ? 0.004 : 0.012, now, 1.5); // mưa đã có tiếng rì rào riêng
  }

  // bật / tắt / tạm dừng: `fresh` = bật lại từ tắt hẳn → phát bài hiện tại từ đầu; tạm dừng thì đi tiếp chỗ cũ
  function apply(fresh) {
    const on = level > 0 && !paused;
    if (on && !setup()) return;
    if (!ac) return;
    const now = ac.currentTime, wasOn = timer && !stopAt;
    out.gain.cancelScheduledValues(now);
    out.gain.setValueAtTime(out.gain.value, now);
    if (on) {
      out.gain.linearRampToValueAtTime(VOL[level], now + (wasOn ? 0.8 : fresh ? 3 : 1)); // to dần
      stopAt = 0;
      if (fresh || !song) { // vào bài từ đầu; nốt còn xếp lịch của lần phát trước thì cho nhỏ đi
        if (fade) fadeTo(now, 0.3);
        nextT = now + 0.4; startSong(cur, nextT);
      } else if (nextT < now) nextT = now + 0.1; // tạm dừng xong: đi tiếp chỗ cũ
      if (!timer) { applyMood(); timer = setInterval(tick, 200); }
      tick();
    } else if (timer) {
      const sec = paused ? 0.6 : 1.5;
      out.gain.linearRampToValueAtTime(0, now + sec);
      stopAt = now + sec + 0.1;
    }
    emit();
  }

  function setLevel(n) {
    const lv = Math.max(0, Math.min(2, n | 0)), fresh = !level && lv;
    if (lv && !setup()) return;
    level = lv;
    if (!lv) paused = false;
    apply(fresh);
  }
  const pause = () => { if (level && !paused) { paused = true; apply(); } };
  const resume = () => { if (level && paused) { paused = false; apply(); } };
  const toggle = () => (paused ? resume() : pause());

  // sang bài `i`: đang phát thì nhỏ nhanh bài cũ (0,5 s) rồi vào bài mới; đang dừng / tắt thì chỉ ghi nhớ
  function setSong(i) {
    i = mod(i | 0);
    if (!ac || !timer || stopAt) { cur = i; song = null; emit(); return; }
    const now = ac.currentTime;
    fadeTo(now, 0.5);
    nextT = now + 0.7;
    startSong(i, nextT);
    emit();
  }
  const next = () => setSong(cur + 1);
  const prev = () => setSong(cur - 1);

  function setMood(m) {
    let ch = false;
    for (const k of ['night', 'rain']) if (k in m && !!m[k] !== mood[k]) { mood[k] = !!m[k]; ch = true; }
    if (ch) applyMood();
  }

  function info() { return { song: cur, name: SONGS[cur].name, count: SONGS.length, level, paused, playing: !!timer && !stopAt }; }
  function emit() { const s = info(); subs.forEach((f) => { try { f(s); } catch (e) { console.error(e); } }); }
  const onChange = (f) => { subs.push(f); };

  // XUẤT THỬ: soạn `sec` giây từ bài `m.song` (`m.songSec` = độ dài bài, để nghe chỗ chuyển; `m.clean` = bỏ tiếng đĩa than cho video) vào OfflineAudioContext rồi trả về file WAV (Blob) — nghe mà không cần app
  async function renderWav(sec = 90, m = {}) {
    if (rendering) throw new Error('đang xuất');
    rendering = true;
    const keep = { ac, nb, out, lp, bus, revG, lfoG, hiss, fade, W, DRY, nextT, step, bars, prog, mel, motif, lastBau, cur, song, mood: { ...mood } };
    const sr = 44100;
    ac = new OfflineAudioContext(2, sr * sec, sr);
    nb = ac.createBuffer(1, sr, sr);
    const d = nb.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    Object.assign(mood, { night: false, rain: false }, m);
    noVinyl = !!m.clean;
    build();
    applyMood();
    if (noVinyl) { hiss.gain.cancelScheduledValues(0); hiss.gain.value = 0; }
    out.gain.value = VOL[2];
    fade = null; nextT = 0.1; songSec = m.songSec || SONG_SEC;
    startSong(m.song | 0, nextT);
    while (nextT < sec - 1) schedule();
    let buf;
    try { buf = await ac.startRendering(); } finally {
      ({ ac, nb, out, lp, bus, revG, lfoG, hiss, fade, W, DRY, nextT, step, bars, prog, mel, motif, lastBau, cur, song } = keep);
      Object.assign(mood, keep.mood);
      songSec = SONG_SEC;
      noVinyl = false;
      rendering = false;
    }
    if (m.buffer) return buf;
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

  window.MUSIC = {
    setLevel, pause, resume, toggle, next, prev, setSong, onChange, renderWav, setMood, info,
    songs: SONGS.map((s) => s.name),
    get level() { return level; }, get paused() { return paused; }, get song() { return cur; },
    get mood() { return { ...mood }; }, get playing() { return !!timer && !stopAt; },
  };
})();
