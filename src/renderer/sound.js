// ÂM THANH: tổng hợp bằng WebAudio (sóng vuông / tam giác + tiếng ồn), không có file âm thanh nào.
// window.SFX.level: 0 = tắt (mặc định), 1 = nhỏ, 2 = vừa. Game lưu mức vào save (S.sound).
// Thang ngũ cung (C D E G A) cho giai điệu nghe "dân gian" nhẹ nhàng.
(() => {
  'use strict';
  const VOL = [0, 0.12, 0.3];
  let ac = null, master = null, noiseBuf = null, level = 0;
  let rain = null;
  const last = {}; // chống dồn: tên âm → lần phát gần nhất (ms)

  function ctx() {
    if (!ac) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      ac = new AC();
      master = ac.createGain();
      master.gain.value = VOL[level];
      // lọc bớt tiếng chói (sóng vuông) để nghe cả ngày đỡ mệt tai
      const soft = ac.createBiquadFilter(); soft.type = 'lowpass'; soft.frequency.value = 4200; soft.Q.value = 0.5;
      master.connect(soft).connect(ac.destination);
      // 1 giây tiếng ồn trắng dùng chung cho mưa / pháo / bánh tàu
      noiseBuf = ac.createBuffer(1, ac.sampleRate, ac.sampleRate);
      const d = noiseBuf.getChannelData(0);
      for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    }
    if (ac.state === 'suspended') ac.resume();
    return ac;
  }

  // một nốt: tần số f (Hz), bắt đầu sau t giây, dài d giây, âm lượng v, dạng sóng type, trượt về f2
  function tone(f, t, d, v = 0.5, type = 'square', f2) {
    const a = ac, t0 = a.currentTime + t;
    const o = a.createOscillator(), g = a.createGain();
    o.type = type;
    o.frequency.setValueAtTime(f, t0);
    if (f2) o.frequency.exponentialRampToValueAtTime(f2, t0 + d);
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.linearRampToValueAtTime(v, t0 + 0.008);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + d);
    o.connect(g).connect(master);
    o.start(t0);
    o.stop(t0 + d + 0.02);
  }
  // tiếng ồn qua bộ lọc: pháo nổ, bánh tàu, bụi
  function noise(t, d, v = 0.5, freq = 1200, q = 0.8, kind = 'bandpass', f2) {
    const a = ac, t0 = a.currentTime + t;
    const s = a.createBufferSource(), fl = a.createBiquadFilter(), g = a.createGain();
    s.buffer = noiseBuf;
    s.loop = true;
    fl.type = kind;
    fl.frequency.setValueAtTime(freq, t0);
    if (f2) fl.frequency.exponentialRampToValueAtTime(f2, t0 + d);
    fl.Q.value = q;
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.linearRampToValueAtTime(v, t0 + 0.006);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + d);
    s.connect(fl).connect(g).connect(master);
    s.start(t0, Math.random() * 0.5);
    s.stop(t0 + d + 0.02);
  }

  const N = (semi) => 523.25 * Math.pow(2, semi / 12); // tính từ Đô 5
  const PENTA = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24];

  const SOUNDS = {
    // bấm nút giao diện
    click() { tone(N(12), 0, 0.04, 0.16, 'triangle'); },
    // xây xong một công trình: rải 4 nốt đi lên
    build() {
      noise(0, 0.18, 0.35, 300, 0.7, 'lowpass');
      [0, 4, 7, 12].forEach((s, i) => tone(N(s), 0.06 + i * 0.07, 0.16, 0.35, 'square'));
      tone(N(-12), 0.06, 0.4, 0.3, 'triangle');
    },
    // mở rương: bậc càng cao càng nhiều nốt, bậc ≥ 3 thêm lấp lánh, bậc 5 thêm hợp âm dài
    chest(r = 0) {
      noise(0, 0.08, 0.4, 900, 1, 'bandpass');
      tone(N(-5), 0, 0.12, 0.3, 'triangle', N(7));
      const n = 3 + r * 2;
      for (let i = 0; i < n; i++) tone(N(PENTA[Math.min(i, PENTA.length - 1)]), 0.08 + i * 0.06, 0.14, 0.28, 'square');
      if (r >= 3)
        for (let i = 0; i < 6 + r * 2; i++) tone(N(24 + PENTA[(i * 3) % 6]), 0.1 + n * 0.06 + i * 0.045, 0.08, 0.12, 'triangle');
      if (r >= 4) [0, 4, 7, 12].forEach((s) => tone(N(s), 0.12 + n * 0.06, 0.9, 0.14, 'triangle'));
      if (r >= 5) [-12, -5, 0].forEach((s) => tone(N(s), 0.12 + n * 0.06, 1.6, 0.18, 'square'));
    },
    // đóng dấu xong tỉnh: kèn mừng
    stamp() {
      noise(0, 0.12, 0.5, 200, 0.6, 'lowpass');
      const mel = [[0, 0.12], [4, 0.12], [7, 0.12], [12, 0.3], [9, 0.12], [12, 0.5]];
      let t = 0.12;
      for (const [s, d] of mel) { tone(N(s), t, d + 0.05, 0.32, 'square'); tone(N(s - 12), t, d + 0.05, 0.2, 'triangle'); t += d; }
    },
    // tàu: còi hai nốt + bánh xe xình xịch
    train() {
      tone(N(4), 0, 0.5, 0.22, 'square'); tone(N(9), 0, 0.5, 0.16, 'square');
      tone(N(4), 0.6, 0.8, 0.22, 'square'); tone(N(9), 0.6, 0.8, 0.16, 'square');
      for (let i = 0; i < 14; i++) noise(0.4 + i * 0.22, 0.09, i % 2 ? 0.25 : 0.4, 500, 1.2, 'bandpass');
    },
    // tới nơi: còi ngắn
    arrive() { tone(N(9), 0, 0.25, 0.2, 'square'); tone(N(4), 0.28, 0.45, 0.2, 'square'); },
    // pháo hoa: tiếng "đùng" + lẹt đẹt; far = pháo mùa lễ ở xa (nhỏ hơn)
    firework(far) {
      const v = far ? 0.25 : 0.6;
      noise(0, 0.5, v, 1600, 0.5, 'lowpass', 120);
      for (let i = 0; i < 8; i++) noise(0.15 + Math.random() * 0.45, 0.03, v * 0.4, 3000 + Math.random() * 3000, 2, 'bandpass');
    },
    // khách phương xa: câu nhạc ngũ cung
    guest() { [7, 9, 12, 9, 14].forEach((s, i) => tone(N(s), i * 0.1, 0.14, 0.25, 'triangle')); },
    // cư dân / NPC nói: vài tiếng "bíp" ngẫu nhiên
    talk() {
      const n = 3 + Math.floor(Math.random() * 3);
      for (let i = 0; i < n; i++) tone(N(PENTA[2 + Math.floor(Math.random() * 5)]), i * 0.06, 0.05, 0.14, 'square');
    },
    // cầu vồng
    rainbow() { [0, 2, 4, 7, 9, 12, 16].forEach((s, i) => tone(N(s + 12), i * 0.08, 0.3, 0.12, 'triangle')); },
    // trống múa lân: "tùng" trầm, cac = tiếng gõ tang trống "cắc"
    drum(cac) {
      if (cac) { noise(0, 0.04, 0.35, 2600, 3, 'bandpass'); tone(N(19), 0, 0.03, 0.12, 'square'); return; }
      tone(150, 0, 0.18, 0.55, 'sine', 70);
      noise(0, 0.08, 0.3, 400, 0.8, 'lowpass');
    },
    // thông báo nhỏ (tổng kết tuần, mùa lễ)
    chime() { tone(N(12), 0, 0.2, 0.18, 'triangle'); tone(N(19), 0.09, 0.3, 0.16, 'triangle'); },
  };
  const GAP = { firework: 250, talk: 120, click: 40, drum: 90 }; // khoảng cách tối thiểu (ms) giữa hai lần cùng âm

  function play(name, ...args) {
    if (!level || !SOUNDS[name]) return;
    const now = performance.now();
    if (now - (last[name] || 0) < (GAP[name] || 60)) return;
    last[name] = now;
    if (!ctx()) return;
    try { SOUNDS[name](...args); } catch (e) { console.warn('SFX', name, e); } // lỗi âm thanh không làm hỏng game
  }

  // mưa: tiếng ồn lọc thấp phát liên tục, to dần / nhỏ dần
  function setRain(on) {
    if (on && !rain && level && ctx()) {
      const s = ac.createBufferSource(), fl = ac.createBiquadFilter(), g = ac.createGain();
      s.buffer = noiseBuf; s.loop = true;
      fl.type = 'lowpass'; fl.frequency.value = 1400;
      g.gain.setValueAtTime(0.0001, ac.currentTime);
      g.gain.linearRampToValueAtTime(0.12, ac.currentTime + 3);
      s.connect(fl).connect(g).connect(master);
      s.start();
      rain = { s, g };
    } else if (!on && rain) {
      const r = rain; rain = null;
      if (!ac) return;
      r.g.gain.cancelScheduledValues(ac.currentTime);
      r.g.gain.setValueAtTime(r.g.gain.value, ac.currentTime);
      r.g.gain.linearRampToValueAtTime(0.0001, ac.currentTime + 3);
      r.s.stop(ac.currentTime + 3.1);
    }
  }

  function setLevel(n) {
    level = Math.max(0, Math.min(2, n | 0));
    if (level && ctx()) master.gain.setTargetAtTime(VOL[level], ac.currentTime, 0.05);
    else if (master) master.gain.setTargetAtTime(0, ac.currentTime, 0.05);
    if (!level) setRain(false);
  }

  // nhạc nền (music.js) dùng chung AudioContext + tiếng ồn, nhưng đi thẳng ra loa (không qua mức âm hiệu ứng)
  const audio = () => (ctx() ? { ac, noise: noiseBuf } : null);
  window.SFX = { play, setLevel, setRain, audio, get level() { return level; }, get raining() { return !!rain; } };
})();
