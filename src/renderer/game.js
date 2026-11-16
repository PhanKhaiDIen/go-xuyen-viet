// Làng Gõ - logic game
(function () {
  const { R, BUILDINGS, PETS, DECOR, drawVillager, drawLevelMarks, drawChest } = ART;

  // ---------------- HẰNG SỐ ----------------
  const W = 340, H = 66, GY = 56;
  const SLOTS = 10;
  const SLOT_ORDER = [5, 4, 6, 3, 7, 2, 8, 1, 9, 0];
  const slotX = (i) => 22 + i * 33;
  const BUILD_SEQ = ['nhatranh', 'gieng', 'nhangoi', 'cayda', 'caphe', 'banhmi', 'nhangoi', 'vanphong', 'nhatranh', 'cayda'];
  const MAX_LVL = 3;
  const CHEST_EVERY = 150;   // cứ 150 phím được tung xúc xắc 1 lần
  const CHEST_CHANCE = 0.3;  // 30% ra rương
  const DAILY_GOAL = 200;    // gõ đủ 200 phím/ngày để giữ chuỗi
  const DUPE_BONUS = 60;

  const RARITY = [
    { name: 'Thường', color: '#b8c4b0' },
    { name: 'Hiếm', color: '#4aa3ff' },
    { name: 'Sử thi', color: '#b07cff' },
    { name: 'Huyền thoại', color: '#ffc93c' },
  ];
  const ODDS_NORMAL = [60, 28, 10, 2];
  const ODDS_RARE = [0, 55, 35, 10];

  const ITEMS = [
    { id: 'denlong', name: 'Đèn lồng đỏ', r: 0, kind: 'decor' },
    { id: 'chauhoa', name: 'Chậu hoa', r: 0, kind: 'decor' },
    { id: 'ghenda', name: 'Ghế đá', r: 0, kind: 'decor' },
    { id: 'butre', name: 'Bụi tre', r: 0, kind: 'decor' },
    { id: 'hangrao', name: 'Hàng rào gỗ', r: 0, kind: 'decor' },
    { id: 'ga', name: 'Gà trống', r: 0, kind: 'pet' },
    { id: 'nonla', name: 'Nón lá', r: 1, kind: 'hat' },
    { id: 'mubaohiem', name: 'Mũ bảo hiểm', r: 1, kind: 'hat' },
    { id: 'caymai', name: 'Cây mai', r: 1, kind: 'decor' },
    { id: 'caydao', name: 'Cây đào', r: 1, kind: 'decor' },
    { id: 'xedap', name: 'Xe đạp', r: 1, kind: 'decor' },
    { id: 'meo', name: 'Mèo mướp', r: 1, kind: 'pet' },
    { id: 'noncoi', name: 'Nón cối', r: 2, kind: 'hat' },
    { id: 'xemay', name: 'Xe máy', r: 2, kind: 'decor' },
    { id: 'trau', name: 'Trâu', r: 2, kind: 'pet' },
    { id: 'bp_chua', name: 'Bản vẽ: Chùa', r: 2, kind: 'blueprint', building: 'chua' },
    { id: 'vuongmien', name: 'Vương miện', r: 3, kind: 'hat' },
    { id: 'lan', name: 'Múa lân', r: 3, kind: 'pet' },
    { id: 'bp_thap', name: 'Bản vẽ: Tháp đồng hồ', r: 3, kind: 'blueprint', building: 'thap' },
  ];
  const ITEM = Object.fromEntries(ITEMS.map((i) => [i.id, i]));

  const NAMES = ['Tí', 'Tèo', 'Bin', 'Na', 'Mít', 'Su', 'Bơ', 'Cún', 'Bống', 'Khoai', 'Sóc', 'Bi'];
  const SHIRTS = ['#e74c3c', '#3498db', '#27ae60', '#f39c12', '#9b59b6', '#16a085', '#e67e22', '#ecf0f1', '#ff6fa8'];
  const HAIRS = ['#2c2c2c', '#3d2b1f', '#5a3a22', '#1b1b2f'];
  const SKINS = ['#f2c8a0', '#e8b48a', '#d9a273', '#f6d5b5'];

  const LINES_WORK = ['Gõ tiếp đi, sắp xong rồi!', 'Nhanh tay quá trời!', 'Cộc cộc cộc...', 'Nhà mới đẹp lắm nè!', 'Thêm vài phím nữa thôi!'];
  const LINES_IDLE = ['Cà phê sữa đá không?', 'Nhớ uống nước nha!', 'Làng mình ngày càng đẹp!', 'Hôm nay trời đẹp ghê.', 'Có rương kìa, bấm thử đi!', 'Ăn trưa chưa đó?'];
  const LINES_NIGHT = ['Khuya rồi, nghỉ sớm nha!', 'Đèn lồng sáng đẹp quá...', 'Mai làm tiếp nhé!'];

  // ---------------- API (Electron hoặc bản thử trên trình duyệt) ----------------
  const isMock = !window.langgo;
  const api = window.langgo || {
    onKeys(cb) { window.addEventListener('keydown', () => cb(1)); },
    onOpenCollection() {}, onResetRequest() {},
    loadState: async () => null, saveState: async () => true,
    hookStatus: async () => true, setMouse() {}, dragBy() {},
  };

  // ---------------- TIỆN ÍCH ----------------
  const $ = (id) => document.getElementById(id);
  const rand = (a, b) => a + Math.random() * (b - a);
  const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];
  const fmt = (n) => n.toLocaleString('vi-VN');
  const pad = (n) => String(n).padStart(2, '0');
  const dayStr = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  const today = () => dayStr(new Date());
  const yesterdayOf = (s) => {
    const [y, m, d] = s.split('-').map(Number);
    return dayStr(new Date(y, m - 1, d - 1));
  };

  function newVillager(used) {
    const free = NAMES.filter((n) => !used.includes(n));
    return { name: pick(free.length ? free : NAMES), shirt: pick(SHIRTS), hair: pick(HAIRS), skin: pick(SKINS), hat: null };
  }

  function freshState() {
    const a = newVillager([]);
    const b = newVillager([a.name]);
    return {
      v: 1, totalKeys: 0, keysToday: 0, day: today(), streak: 0, lastGoalDay: null, bestDay: 0,
      completed: 0, progress: 0, buildings: [], nextBlueprint: null,
      villagers: [a, b], inventory: {}, decor: [], pets: [], chests: [], chestMeter: 0,
    };
  }

  // ---------------- TRẠNG THÁI ----------------
  let S = freshState();
  let dirty = false;
  const rt = {
    vill: [], pets: [], particles: [], bubbles: [], recent: [],
    lastKey: 0, cheerUntil: 0, minuteKeys: 0, activeMin: 0, idleMin: 0, lastRest: 0,
    nextChat: performance.now() + 20000, hover: null, interactive: false, dragging: false,
  };

  function buildRuntime() {
    rt.vill = S.villagers.map((ref, i) => makeVillEntity(ref, i));
    rt.pets = S.pets.map((id) => makePetEntity(id));
    rt.particles = [];
    rt.bubbles.forEach((b) => b.el.remove());
    rt.bubbles = [];
  }
  function makeVillEntity(ref, idx) {
    const x = rand(30, W - 30);
    return { ref, idx, x, dir: 1, state: 'idle', target: x, pauseUntil: 0, phase: rand(0, 10), speed: rand(9, 14), swing: 6 };
  }
  function makePetEntity(id) {
    const x = rand(20, W - 20);
    const speed = { ga: 7, meo: 9, trau: 3, lan: 12 }[id] || 6;
    return { id, x, dir: 1, target: x, pauseUntil: 0, speed };
  }

  // ---------------- CÔNG TRÌNH ----------------
  const cost = () => Math.min(1500, 250 + 60 * S.completed);

  function currentSite() {
    if (S.buildings.length < SLOTS) {
      const type = S.nextBlueprint || BUILD_SEQ[S.buildings.length % BUILD_SEQ.length];
      return { kind: 'new', slot: SLOT_ORDER[S.buildings.length], type, lvl: 1 };
    }
    let low = null;
    for (const b of S.buildings) if (!BUILDINGS[b.type].special && (!low || b.lvl < low.lvl)) low = b;
    if (S.nextBlueprint && low) return { kind: 'replace', slot: low.slot, type: S.nextBlueprint, lvl: 1, ref: low };
    let up = null;
    for (const b of S.buildings) if (b.lvl < MAX_LVL && (!up || b.lvl < up.lvl)) up = b;
    if (up) return { kind: 'upgrade', slot: up.slot, type: up.type, lvl: up.lvl + 1, ref: up };
    return { kind: 'done', slot: null };
  }
  BUILDINGS.chua.special = true;
  BUILDINGS.thap.special = true;

  function completeBuild() {
    const site = currentSite();
    S.progress -= cost();
    S.completed++;
    let msg;
    if (site.kind === 'new') {
      S.buildings.push({ slot: site.slot, type: site.type, lvl: 1 });
      if (site.type === S.nextBlueprint) S.nextBlueprint = null;
      msg = `Xây xong ${BUILDINGS[site.type].name}!`;
    } else if (site.kind === 'replace') {
      site.ref.type = site.type;
      site.ref.lvl = 1;
      S.nextBlueprint = null;
      msg = `Xây xong ${BUILDINGS[site.type].name}!`;
    } else if (site.kind === 'upgrade') {
      site.ref.lvl++;
      msg = `${BUILDINGS[site.type].name} lên cấp ${site.ref.lvl}!`;
    } else {
      msg = 'Lễ hội làng! Nhận thêm 1 rương.';
    }
    rt.cheerUntil = performance.now() + 2200;
    const cx = site.slot != null ? slotX(site.slot) : W / 2;
    burst(cx, GY - 18, 26, ['#ffd84a', '#ff6fa8', '#4aa3ff', '#7ee081', '#ffffff'], 'confetti');
    spawnChest(true);
    toast({ title: msg, sub: 'Một chiếc rương vừa rơi xuống làng', color: '#ffd57a', icon: (c) => iconBuilding(c, site.type || 'nhatranh', site.ref ? site.ref.lvl : 1) });
    checkVillagers();
    flashHud();
  }

  function checkVillagers() {
    const want = Math.min(7, 2 + Math.floor(S.buildings.length / 2));
    while (S.villagers.length < want) {
      const v = newVillager(S.villagers.map((x) => x.name));
      S.villagers.push(v);
      const e = makeVillEntity(v, rt.vill.length);
      rt.vill.push(e);
      say(e, 'Chào cả làng!', 3500);
      toast({ title: `Cư dân mới: ${v.name}`, sub: 'vừa chuyển đến làng', color: '#7ee081', icon: (c) => iconVillager(c, v) });
    }
  }

  // ---------------- RƯƠNG & VẬT PHẨM ----------------
  function spawnChest(guaranteed) {
    if (S.chests.length >= (guaranteed ? 6 : 4)) return;
    let x = 0;
    for (let tries = 0; tries < 20; tries++) {
      x = Math.round(rand(14, W - 14));
      if (S.chests.every((c) => Math.abs(c.x - x) > 14)) break;
    }
    S.chests.push({ x, rare: Math.random() < 0.15 });
    dirty = true;
  }

  function rollItem(rare) {
    const odds = rare ? ODDS_RARE : ODDS_NORMAL;
    let roll = Math.random() * odds.reduce((a, b) => a + b, 0);
    let r = 0;
    for (; r < odds.length; r++) { roll -= odds[r]; if (roll < 0) break; }
    r = Math.min(r, 3);
    return pick(ITEMS.filter((i) => i.r === r));
  }

  function openChest(idx) {
    const c = S.chests[idx];
    if (!c) return;
    S.chests.splice(idx, 1);
    const item = rollItem(c.rare);
    const had = S.inventory[item.id] || 0;
    S.inventory[item.id] = had + 1;
    let sub;
    if (had === 0) {
      sub = 'Vật phẩm mới!';
      if (item.kind === 'decor') S.decor.push({ id: item.id, x: findDecorX() });
      if (item.kind === 'pet') { S.pets.push(item.id); rt.pets.push(makePetEntity(item.id)); }
      if (item.kind === 'hat') { const v = giveHat(item.id); if (v) sub = `${v.name} đã đội ${item.name.toLowerCase()}`; }
      if (item.kind === 'blueprint') { S.nextBlueprint = item.building; sub = 'Công trình tiếp theo sẽ là ' + BUILDINGS[item.building].name; }
    } else {
      S.progress += DUPE_BONUS;
      sub = `Trùng! +${DUPE_BONUS} tiến độ xây`;
    }
    const col = RARITY[item.r].color;
    burst(c.x, GY - 6, 14 + item.r * 8, [col, '#ffffff', '#ffd84a'], 'spark');
    toast({ title: item.name, rarity: item.r, sub, color: col, icon: (cv) => iconItem(cv, item, false) });
    while (S.progress >= cost()) completeBuild();
    dirty = true;
    updateHud();
  }

  function giveHat(id) {
    const rank = (h) => (h ? ITEM[h].r : -1);
    let target = S.villagers.find((v) => !v.hat);
    if (!target) {
      target = S.villagers.reduce((a, b) => (rank(b.hat) < rank(a.hat) ? b : a));
      if (rank(target.hat) >= ITEM[id].r) return null;
    }
    target.hat = id;
    return target;
  }

  function findDecorX() {
    let best = rand(12, W - 12), bestD = -1;
    for (let i = 0; i < 30; i++) {
      const x = Math.round(rand(10, W - 10));
      const d = Math.min(999, ...S.decor.map((o) => Math.abs(o.x - x)));
      if (d > bestD) { bestD = d; best = x; }
    }
    return best;
  }

  // ---------------- GÕ PHÍM ----------------
  function rollDay() {
    const t = today();
    if (S.day !== t) { S.day = t; S.keysToday = 0; dirty = true; }
  }
  const streakNow = () => (S.lastGoalDay === S.day || S.lastGoalDay === yesterdayOf(S.day) ? S.streak : 0);

  function keyIn(n) {
    rollDay();
    const now = performance.now();
    S.totalKeys += n;
    S.keysToday += n;
    S.progress += n;
    S.chestMeter += n;
    if (S.keysToday > S.bestDay) S.bestDay = S.keysToday;
    if (S.keysToday >= DAILY_GOAL && S.lastGoalDay !== S.day) {
      S.streak = S.lastGoalDay === yesterdayOf(S.day) ? S.streak + 1 : 1;
      S.lastGoalDay = S.day;
      toast({ title: `Chuỗi ${S.streak} ngày!`, sub: `Đã gõ đủ ${DAILY_GOAL} phím hôm nay`, color: '#ff9f43', icon: iconFlame });
    }
    rt.lastKey = now;
    rt.recent.push([now, n]);
    rt.minuteKeys += n;
    const site = currentSite();
    if (site.slot != null) {
      const cx = slotX(site.slot);
      for (let i = 0; i < Math.min(n, 3); i++)
        rt.particles.push({ x: cx + rand(-10, 10), y: GY - rand(2, 14), vx: rand(-20, 20), vy: rand(-35, -10), life: 0.5, max: 0.5, c: pick(['#ffd84a', '#fff3b0', '#d9a066']), type: 'spark' });
    }
    while (S.chestMeter >= CHEST_EVERY) {
      S.chestMeter -= CHEST_EVERY;
      if (Math.random() < CHEST_CHANCE) spawnChest(false);
    }
    let guard = 0;
    while (S.progress >= cost() && guard++ < 5) completeBuild();
    dirty = true;
    updateHud();
  }

  // ---------------- HIỆU ỨNG ----------------
  function burst(x, y, n, colors, type) {
    for (let i = 0; i < n; i++)
      rt.particles.push({ x, y, vx: rand(-45, 45), vy: rand(-70, -20), life: rand(0.8, 1.5), max: 1.5, c: pick(colors), type });
  }

  function say(v, text, ms = 3000, cls = '') {
    const old = rt.bubbles.find((b) => b.v === v);
    if (old) { old.el.remove(); rt.bubbles.splice(rt.bubbles.indexOf(old), 1); }
    const el = document.createElement('div');
    el.className = 'bubble ' + cls;
    el.textContent = text;
    $('bubbles').appendChild(el);
    rt.bubbles.push({ v, el, until: performance.now() + ms });
  }

  const toastQueue = [];
  let toastBusy = false;
  function toast(t) { toastQueue.push(t); if (!toastBusy) nextToast(); }
  function nextToast() {
    const t = toastQueue.shift();
    const el = $('toast');
    if (!t) { el.hidden = true; toastBusy = false; return; }
    toastBusy = true;
    el.innerHTML = '';
    el.style.borderColor = t.color || '#b8c4b0';
    if (t.icon) { const c = document.createElement('canvas'); t.icon(c); el.appendChild(c); }
    const box = document.createElement('div');
    if (t.rarity != null) {
      const r = document.createElement('div');
      r.className = 'rar'; r.style.color = RARITY[t.rarity].color; r.textContent = RARITY[t.rarity].name;
      box.appendChild(r);
    }
    const nm = document.createElement('div'); nm.className = 'nm'; nm.textContent = t.title; box.appendChild(nm);
    if (t.sub) { const s = document.createElement('div'); s.className = 'sub'; s.textContent = t.sub; box.appendChild(s); }
    el.appendChild(box);
    el.hidden = false;
    el.style.animation = 'none'; void el.offsetWidth; el.style.animation = '';
    setTimeout(nextToast, 3200);
  }

  function flashHud() {
    $('hud').classList.add('flash');
    clearTimeout(flashHud.t);
    flashHud.t = setTimeout(() => $('hud').classList.remove('flash'), 2500);
  }

  // ---------------- BIỂU TƯỢNG ----------------
  function prepIcon(c, w, h) {
    c.width = w * 2; c.height = h * 2;
    const ctx = c.getContext('2d');
    ctx.setTransform(2, 0, 0, 2, 0, 0);
    ctx.imageSmoothingEnabled = false;
    return ctx;
  }
  function silhouette(ctx, c) {
    ctx.globalCompositeOperation = 'source-in';
    ctx.fillStyle = '#3a3e48';
    ctx.fillRect(0, 0, c.width, c.height);
    ctx.globalCompositeOperation = 'source-over';
  }
  function iconItem(c, item, locked) {
    if (item.kind === 'blueprint') return iconBuilding(c, item.building, 1, locked);
    const ctx = prepIcon(c, 22, 22);
    const env = { night: false, date: new Date(), seed: 0 };
    if (item.kind === 'decor') DECOR[item.id](ctx, 11, 20, 0, env);
    if (item.kind === 'pet') PETS[item.id](ctx, item.id === 'lan' ? 13 : 11, 19, 1, 0);
    if (item.kind === 'hat') drawVillager(ctx, { x: 11, dir: 1, shirt: '#3498db', hair: '#2c2c2c', hat: item.id, state: 'idle', phase: 0 }, 20, 0);
    if (locked) silhouette(ctx, c);
  }
  function iconBuilding(c, type, lvl, locked) {
    const def = BUILDINGS[type];
    const h = def.h(lvl) + 6;
    const s = Math.max(30, h + 2);
    const ctx = prepIcon(c, s, s);
    def.draw(ctx, s / 2, s - 1, lvl, { night: false, date: new Date(), seed: 0 });
    if (locked) silhouette(ctx, c);
  }
  function iconVillager(c, v) {
    const ctx = prepIcon(c, 20, 20);
    drawVillager(ctx, { x: 10, dir: 1, shirt: v.shirt, hair: v.hair, skin: v.skin, hat: v.hat, state: 'idle', phase: 0 }, 19, 0);
  }
  function iconFlame(c) {
    const ctx = prepIcon(c, 12, 12);
    [[5, 1, 2, 2], [4, 3, 4, 2], [3, 5, 6, 3], [3, 8, 6, 3]].forEach(([x, y, w, h]) => R(ctx, x, y, w, h, '#ff7a1a'));
    R(ctx, 5, 6, 2, 4, '#ffd84a');
  }

  // ---------------- HUD & BỘ SƯU TẬP ----------------
  function updateHud() {
    $('today').textContent = fmt(S.keysToday);
    $('streak').textContent = streakNow();
    const owned = ITEMS.filter((i) => S.inventory[i.id]).length;
    $('colCount').textContent = `${owned}/${ITEMS.length}`;
    const site = currentSite();
    const c = cost();
    const pct = Math.min(100, Math.floor((S.progress / c) * 100));
    const left = Math.max(0, c - S.progress);
    let label, tag;
    if (site.kind === 'done') { label = 'Làng đã hoàn thiện · rương lễ hội'; tag = `còn ${fmt(left)}`; }
    else if (site.kind === 'upgrade') { label = `Nâng ${BUILDINGS[site.type].name} lên cấp ${site.lvl}`; tag = `${pct}% · còn ${fmt(left)}`; }
    else { label = `Đang xây ${BUILDINGS[site.type].name}`; tag = `${pct}% · còn ${fmt(left)}`; }
    $('buildLabel').textContent = label;
    $('buildPct').textContent = tag;
    $('build').title = `${label} · ${pct}% · còn ${fmt(left)} phím`;
    $('barFill').style.width = pct + '%';
  }

  function openCollection() {
    const grid = $('grid');
    grid.innerHTML = '';
    const owned = ITEMS.filter((i) => S.inventory[i.id]).length;
    $('panelCount').textContent = `${owned}/${ITEMS.length}`;
    $('panelStats').textContent = `Tổng ${fmt(S.totalKeys)} phím · Kỷ lục ngày ${fmt(S.bestDay)} · ${S.buildings.length} công trình · ${S.villagers.length} cư dân`;
    for (const item of ITEMS) {
      const n = S.inventory[item.id] || 0;
      const cell = document.createElement('div');
      cell.className = 'cell' + (n ? '' : ' locked');
      cell.style.setProperty('--rc', RARITY[item.r].color);
      const cv = document.createElement('canvas');
      iconItem(cv, item, !n);
      cell.appendChild(cv);
      const info = document.createElement('div');
      info.style.minWidth = '0';
      info.innerHTML = `<div class="nm"></div><div class="rr"></div><div class="cnt"></div>`;
      info.querySelector('.nm').textContent = n ? item.name : '???';
      info.querySelector('.rr').textContent = RARITY[item.r].name;
      info.querySelector('.cnt').textContent = n > 1 ? `x${n}` : '';
      cell.appendChild(info);
      grid.appendChild(cell);
    }
    $('panel').hidden = false;
    setInteractive(true);
  }

  // ---------------- CẬP NHẬT ----------------
  function workSpot(siteX, idx) {
    const offs = [-11, 11, -16, 16, -21, 21, -7];
    return Math.max(6, Math.min(W - 6, siteX + offs[idx % offs.length]));
  }

  function update(dt, now) {
    rt.recent = rt.recent.filter(([t]) => now - t < 2000);
    const rate = rt.recent.reduce((a, [, n]) => a + n, 0) / 2;
    const idle = (now - rt.lastKey) / 1000;
    const site = currentSite();
    const siteX = site.slot != null ? slotX(site.slot) : null;
    const cheering = rt.cheerUntil > now;

    for (const v of rt.vill) {
      if (cheering) { v.state = 'cheer'; continue; }
      if (idle < 2.5 && rt.lastKey && siteX != null) {
        const spot = workSpot(siteX, v.idx);
        if (Math.abs(v.x - spot) > 1) {
          v.dir = spot > v.x ? 1 : -1;
          v.x += v.dir * v.speed * 2.2 * dt;
          v.state = 'walk';
        } else {
          v.state = 'work';
          v.dir = siteX > v.x ? 1 : -1;
          v.swing = 4 + Math.min(rate, 14) * 0.7;
        }
        continue;
      }
      if (idle > 45 && rt.lastKey) {
        if (v.state !== 'sleep') v.state = 'sleep';
        if (Math.random() < dt * 0.6)
          rt.particles.push({ x: v.x + 2, y: GY - 10, vx: 4, vy: -6, life: 2, max: 2, c: '#cfe3ff', type: 'z' });
        continue;
      }
      // đi dạo
      if (Math.abs(v.x - v.target) < 1) {
        v.state = 'idle';
        if (!v.pauseUntil) v.pauseUntil = now + rand(1200, 4500);
        if (now > v.pauseUntil) { v.target = rand(8, W - 8); v.pauseUntil = 0; }
      } else {
        v.dir = v.target > v.x ? 1 : -1;
        v.x += v.dir * v.speed * dt;
        v.state = 'walk';
      }
    }

    for (const p of rt.pets) {
      if (Math.abs(p.x - p.target) < 1) {
        if (!p.pauseUntil) p.pauseUntil = now + rand(1500, 6000);
        if (now > p.pauseUntil) { p.target = rand(10, W - 10); p.pauseUntil = 0; }
      } else {
        p.dir = p.target > p.x ? 1 : -1;
        p.x += p.dir * p.speed * dt;
      }
    }

    for (const p of rt.particles) {
      p.life -= dt;
      p.x += p.vx * dt;
      p.y += p.vy * dt;
      if (p.type !== 'z') p.vy += 120 * dt;
    }
    rt.particles = rt.particles.filter((p) => p.life > 0 && p.y < GY + 2);
    if (rt.particles.length > 300) rt.particles.splice(0, rt.particles.length - 300);

    // bong bóng lời thoại
    for (const b of rt.bubbles) {
      if (now > b.until) { b.el.remove(); b.dead = true; continue; }
      b.el.style.left = b.v.x * 2 + 'px';
      b.el.style.top = (GY - (b.v.state === 'sleep' ? 13 : 18)) * 2 + 'px';
    }
    rt.bubbles = rt.bubbles.filter((b) => !b.dead);

    // trò chuyện ngẫu nhiên
    if (now > rt.nextChat) {
      rt.nextChat = now + rand(40000, 90000);
      const awake = rt.vill.filter((v) => v.state !== 'sleep');
      if (awake.length) {
        const h = new Date().getHours();
        const lines = idle < 2.5 ? LINES_WORK : h >= 22 || h < 5 ? LINES_NIGHT : LINES_IDLE;
        say(pick(awake), pick(lines), 3500);
      }
    }
  }

  // nhắc nghỉ tay: gõ đều 45 phút liên tục
  setInterval(() => {
    if (rt.minuteKeys >= 40) { rt.activeMin++; rt.idleMin = 0; }
    else if (rt.minuteKeys < 5) { rt.idleMin++; if (rt.idleMin >= 3) rt.activeMin = 0; }
    rt.minuteKeys = 0;
    const now = performance.now();
    if (rt.activeMin >= 45 && now - rt.lastRest > 30 * 60000 && rt.vill.length) {
      rt.lastRest = now;
      say(pick(rt.vill), 'Gõ 45 phút rồi, nghỉ tay 5 phút nhé!', 10000, 'rest');
      flashHud();
    }
    rollDay();
    updateHud();
  }, 60000);

  // ---------------- VẼ ----------------
  const canvas = $('village');
  // canvas có độ phân giải gấp đôi để sprite hiện rõ nét; toạ độ logic vẫn là W x H
  canvas.width = W * 2; canvas.height = H * 2;
  const ctx = canvas.getContext('2d');
  ctx.setTransform(2, 0, 0, 2, 0, 0);
  ctx.imageSmoothingEnabled = false;
  const TUFTS = [18, 47, 83, 121, 150, 188, 222, 259, 297, 324];

  function drawGround() {
    R(ctx, 5, GY, 330, 1, '#6fd055');
    R(ctx, 3, GY + 1, 334, 2, '#4caa3c');
    R(ctx, 4, GY + 3, 332, 4, '#8a5a36');
    R(ctx, 8, GY + 7, 324, 2, '#6e4529');
    R(ctx, 16, GY + 9, 308, 1, '#5a381f');
    for (const x of TUFTS) { R(ctx, x, GY - 1, 1, 1, '#6fd055'); R(ctx, x + 2, GY - 2, 1, 2, '#5cc048'); }
    R(ctx, 60, GY + 4, 2, 1, '#a57449');
    R(ctx, 170, GY + 5, 3, 1, '#a57449');
    R(ctx, 260, GY + 4, 2, 1, '#a57449');
  }

  function drawScaffold(cx, h) {
    const c = '#b07a45';
    R(ctx, cx - 14, GY - h - 2, 1, h + 2, c);
    R(ctx, cx + 13, GY - h - 2, 1, h + 2, c);
    for (let y = GY - 6; y > GY - h - 2; y -= 7) R(ctx, cx - 14, y, 28, 1, c);
  }

  function render(now) {
    const t = now / 1000;
    const d = new Date();
    const hr = d.getHours();
    const env = { night: hr >= 18 || hr < 6, date: d, seed: 1, blink: Math.floor(t) % 2 === 0 };
    ctx.clearRect(0, 0, W, H);
    drawGround();

    const site = currentSite();
    const frac = Math.min(1, S.progress / cost());

    for (const b of S.buildings) {
      const def = BUILDINGS[b.type];
      const cx = slotX(b.slot);
      if (site.ref === b && site.kind === 'replace') { ctx.globalAlpha = 0.35; def.draw(ctx, cx, GY, b.lvl, env); ctx.globalAlpha = 1; continue; }
      if (site.ref === b && site.kind === 'upgrade' && def.ownLevels) {
        ctx.globalAlpha = 0.18; def.draw(ctx, cx, GY, b.lvl + 1, env); ctx.globalAlpha = 1;
      }
      def.draw(ctx, cx, GY, b.lvl, env);
      drawLevelMarks(ctx, def, cx, GY, b.lvl, t);
    }

    if (site.slot != null) {
      const def = BUILDINGS[site.type];
      const cx = slotX(site.slot);
      const h = def.h(site.lvl);
      if (site.kind !== 'upgrade') {
        ctx.globalAlpha = 0.16; def.draw(ctx, cx, GY, 1, env); ctx.globalAlpha = 1;
        const vis = Math.ceil(h * frac);
        if (vis > 0) {
          ctx.save(); ctx.beginPath(); ctx.rect(cx - 22, GY - vis, 44, vis + 1); ctx.clip();
          def.draw(ctx, cx, GY, 1, env); ctx.restore();
        }
      }
      drawScaffold(cx, h);
      R(ctx, cx - 10, GY - h - 7, 20, 2, 'rgba(0,0,0,0.5)');
      R(ctx, cx - 10, GY - h - 7, Math.round(20 * frac), 2, '#ffd84a');
    }

    for (const dcr of S.decor) DECOR[dcr.id](ctx, dcr.x, GY, t, env);
    S.chests.forEach((c) => drawChest(ctx, c.x, GY, t + c.x, c.rare));
    for (const p of rt.pets) PETS[p.id](ctx, Math.round(p.x), GY, p.dir, t);
    for (const v of rt.vill)
      drawVillager(ctx, { x: v.x, dir: v.dir, shirt: v.ref.shirt, hair: v.ref.hair, skin: v.ref.skin, hat: v.ref.hat, state: v.state, phase: v.phase, swing: v.swing }, GY, t);

    if (env.night) {
      ctx.globalCompositeOperation = 'source-atop';
      ctx.fillStyle = 'rgba(25, 35, 90, 0.22)';
      ctx.fillRect(0, 0, W, H);
      ctx.globalCompositeOperation = 'source-over';
    }

    for (const p of rt.particles) {
      ctx.globalAlpha = Math.max(0, Math.min(1, p.life / (p.max * 0.5)));
      if (p.type === 'z') {
        R(ctx, p.x, p.y, 3, 1, p.c); R(ctx, p.x + 1, p.y + 1, 1, 1, p.c); R(ctx, p.x, p.y + 2, 3, 1, p.c);
      } else R(ctx, p.x, p.y, p.type === 'confetti' ? 2 : 1, 1, p.c);
    }
    ctx.globalAlpha = 1;
  }

  let last = performance.now();
  let acc = 0;
  function frame(now) {
    const dt = Math.min(0.1, (now - last) / 1000);
    last = now;
    update(dt, now);
    acc += dt;
    if (acc >= 1 / 30) { acc = 0; render(now); }
    requestAnimationFrame(frame);
  }

  // ---------------- CHUỘT ----------------
  function setInteractive(on) {
    if (rt.interactive === on) return;
    rt.interactive = on;
    api.setMouse(on);
  }

  function hitTest(clientX, clientY) {
    const r = canvas.getBoundingClientRect();
    const lx = (clientX - r.left) / 2, ly = (clientY - r.top) / 2;
    if (lx < 0 || ly < 0 || lx > W || ly > H) return null;
    for (let i = 0; i < S.chests.length; i++) {
      const c = S.chests[i];
      if (Math.abs(lx - c.x) <= 6 && ly >= GY - 11 && ly <= GY + 1) return { type: 'chest', i, x: c.x };
    }
    for (const v of rt.vill) if (Math.abs(lx - v.x) <= 5 && ly >= GY - 15 && ly <= GY) return { type: 'villager', v };
    const site = currentSite();
    if (site.slot != null) {
      const cx = slotX(site.slot), h = BUILDINGS[site.type].h(site.lvl);
      if (Math.abs(lx - cx) <= 14 && ly >= GY - h - 8 && ly <= GY) return { type: 'site', x: cx, h };
    }
    for (const b of S.buildings) {
      const cx = slotX(b.slot), h = BUILDINGS[b.type].h(b.lvl);
      if (Math.abs(lx - cx) <= 12 && ly >= GY - h && ly <= GY) return { type: 'building', b, x: cx, h };
    }
    return null;
  }

  function showTooltip(text, x, y) {
    const tt = $('tooltip');
    tt.textContent = text;
    tt.style.left = Math.max(60, Math.min(620, x * 2)) + 'px';
    tt.style.top = Math.max(16, y * 2 - 4) + 'px';
    tt.hidden = false;
  }

  document.addEventListener('mousemove', (e) => {
    if (rt.dragging) return;
    const overUi = !!(e.target.closest && e.target.closest('.hit'));
    const panelOpen = !$('panel').hidden || !$('confirm').hidden;
    const hit = overUi ? null : hitTest(e.clientX, e.clientY);
    setInteractive(panelOpen || overUi || !!hit);
    canvas.style.cursor = hit && (hit.type === 'chest' || hit.type === 'villager') ? 'pointer' : 'default';
    if (hit && hit.type === 'building') {
      const def = BUILDINGS[hit.b.type];
      showTooltip(`${def.name} · cấp ${hit.b.lvl}`, hit.x, GY - hit.h - 2);
    } else if (hit && hit.type === 'site') {
      const site = currentSite();
      const left = Math.max(0, cost() - S.progress);
      showTooltip(`${site.kind === 'upgrade' ? 'Nâng cấp' : 'Đang xây'} ${BUILDINGS[site.type].name} · còn ${fmt(left)} phím`, hit.x, GY - hit.h - 8);
    } else if (hit && hit.type === 'chest') {
      showTooltip(S.chests[hit.i].rare ? 'Rương quý · bấm để mở' : 'Rương · bấm để mở', hit.x, GY - 12);
    } else $('tooltip').hidden = true;
  });
  document.addEventListener('mouseleave', () => {
    if (!rt.dragging && $('panel').hidden && $('confirm').hidden) setInteractive(false);
    $('tooltip').hidden = true;
  });

  canvas.addEventListener('click', (e) => {
    const hit = hitTest(e.clientX, e.clientY);
    if (!hit) return;
    if (hit.type === 'chest') { openChest(hit.i); $('tooltip').hidden = true; }
    if (hit.type === 'villager') {
      const v = hit.v;
      if (v.state === 'sleep') say(v, 'Zzz... để mình ngủ chút...', 2500);
      else say(v, Math.random() < 0.4 ? `Mình là ${v.ref.name}!` : pick(rt.lastKey && performance.now() - rt.lastKey < 2500 ? LINES_WORK : LINES_IDLE), 2800);
    }
  });

  // kéo làng
  let dragLast = null;
  $('grip').addEventListener('mousedown', (e) => {
    rt.dragging = true;
    dragLast = [e.screenX, e.screenY];
    setInteractive(true);
    e.preventDefault();
  });
  window.addEventListener('mousemove', (e) => {
    if (!rt.dragging) return;
    const dx = e.screenX - dragLast[0], dy = e.screenY - dragLast[1];
    if (dx || dy) { api.dragBy(dx, dy); dragLast = [e.screenX, e.screenY]; }
  });
  window.addEventListener('mouseup', () => { rt.dragging = false; });

  // nút bấm
  $('btnCollection').addEventListener('click', openCollection);
  document.querySelectorAll('[data-close]').forEach((b) =>
    b.addEventListener('click', () => { $(b.dataset.close).hidden = true; })
  );
  $('btnReset').addEventListener('click', () => {
    S = freshState();
    buildRuntime();
    dirty = true;
    save();
    updateHud();
    $('confirm').hidden = true;
    say(rt.vill[0], 'Bắt đầu lại nào!', 3000);
  });

  // ---------------- LƯU ----------------
  function save() {
    if (!dirty) return;
    dirty = false;
    api.saveState(S);
  }
  setInterval(save, 10000);
  window.addEventListener('beforeunload', save);

  // ---------------- KHỞI ĐỘNG ----------------
  async function init() {
    const loaded = await api.loadState();
    if (loaded && loaded.v === 1) S = Object.assign(freshState(), loaded);
    rollDay();
    buildRuntime();
    checkVillagers();
    updateHud();

    api.onKeys(keyIn);
    api.onOpenCollection(openCollection);
    api.onResetRequest(() => { $('confirm').hidden = false; setInteractive(true); });

    const hookOk = await api.hookStatus();
    if (!hookOk && !isMock) {
      $('hookWarn').hidden = false;
      window.addEventListener('keydown', () => keyIn(1));
    }

    const params = new URLSearchParams(location.search);
    const demo = Number(params.get('demo')) || 0;
    if (demo) setInterval(() => keyIn(Math.max(1, Math.round(demo / 10))), 100);

    if (!loaded) setTimeout(() => say(rt.vill[0], 'Gõ phím để xây làng nhé!', 6000), 800);
    requestAnimationFrame(frame);

    // dùng cho kiểm thử
    window.__langgo = { keyIn, openChest, openCollection, get state() { return S; }, rt, spawnChest };
  }
  init();
})();
