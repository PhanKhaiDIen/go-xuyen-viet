// Làng Gõ - logic game
(function () {
  const { R, BUILDINGS, PETS, DECOR, drawVillager, drawLevelMarks, drawChest } = ART;
  const PV = PROVINCES;

  // ---------------- HẰNG SỐ ----------------
  // W = 425 (cửa sổ 850 px, người dùng 11/2026: "dài hơn 1 xíu, giữ chiều cao"); bố cục cũ thiết kế cho 340 nên
  // các toạ độ cũ nhân WIDE. Phải khớp WIDE trong art-src/build_province.py và WIN_W trong main.js.
  const W = 425, H = 66, GY = 56;
  const WIDE = W / 340;
  // 25 ô xây mỗi tỉnh, 2 hàng: ô 0-11 hàng trước (nhà thấp), ô 12-24 hàng sau (công trình cao, đứng cao hơn BACK_DY)
  const SLOTS = 25;
  const BACK_DY = 5;
  const SLOT_POS = [...Array(12)].map((_, i) => ({ x: Math.round((17 + i * 28) * WIDE), row: 'front' }))
    .concat([...Array(13)].map((_, j) => ({ x: Math.round((14 + j * 26) * WIDE), row: 'back' })));
  const ROW_ORDER = { front: [5, 6, 4, 7, 3, 8, 2, 9, 1, 10, 0, 11], back: [18, 17, 19, 16, 20, 15, 21, 14, 22, 13, 23, 12, 24] };
  const slotX = (i) => SLOT_POS[i].x;
  const slotBase = (i) => (SLOT_POS[i].row === 'back' ? GY - BACK_DY : GY);
  // tỉnh chưa có hình riêng: xen kẽ nhà chung hàng sau / hàng trước
  const GENERIC_BACK = ['nhangoi', 'cayda', 'vanphong', 'nhangoi', 'cayda', 'vanphong', 'nhangoi', 'cayda', 'vanphong', 'nhangoi', 'cayda', 'vanphong', 'nhangoi'];
  const GENERIC_FRONT = ['nhatranh', 'gieng', 'caphe', 'banhmi', 'nhatranh', 'gieng', 'caphe', 'banhmi', 'nhatranh', 'gieng', 'caphe', 'banhmi'];
  const GENERIC_PLAN = [...Array(25)].map((_, i) => (i % 2 === 0
    ? { type: GENERIC_BACK[i / 2], row: 'back' }
    : { type: GENERIC_FRONT[(i - 1) / 2], row: 'front' }));
  const MAX_LVL = 3;
  const CHEST_EVERY = 150;   // cứ 150 phím được tung xúc xắc 1 lần
  const CHEST_CHANCE = 0.3;  // 30% ra rương
  const DAILY_GOAL = 200;    // gõ đủ 200 phím/ngày để giữ chuỗi
  const DUPE_BONUS = 60;
  const CHEST_BANK = 30;     // làng đầy rương thì để dành tối đa 30 cái, mở bớt là rơi tiếp
  const MAX_CARRY = 1200;     // tiến độ tối đa mang sang tỉnh mới / giữ khi chờ tàu (= giá nâng cấp sau khi xong 63 tỉnh)

  const RARITY = [
    { name: 'Thường', color: '#b8c4b0' },
    { name: 'Hiếm', color: '#4aa3ff' },
    { name: 'Sử thi', color: '#b07cff' },
    { name: 'Huyền thoại', color: '#ffc93c' },
    { name: 'Thần thoại', color: '#ff5a6e' },
    { name: 'Độc nhất', color: '#5ff0d8' },
  ];
  // tỉ lệ ra từng bậc (%, rương thường / rương tím). Bậc 4-5 chỉ có kỷ vật (art-src/kyvat.py).
  const ODDS_NORMAL = [55, 27, 12, 4.6, 1.2, 0.2];
  const ODDS_RARE = [0, 46, 30, 17, 6, 1];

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
  // KỶ VẬT / ĐẶC SẢN 63 tỉnh (kyvat.js, SINH bởi art-src/build_kyvat.py): chỉ để sưu tập, không bày ra làng
  const KV = window.KYVAT || { img: null, frames: {}, list: [] };
  for (const k of KV.list) ITEMS.push({ id: 'kv_' + k.id, name: k.name, r: k.r, kind: 'kyvat', prov: k.prov, kv: k.id });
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
    onOpenCollection() {}, onResetRequest() {}, onOpenPreview() {},
    loadState: async () => ({ state: null, note: 'missing' }), saveState: async () => true,
    hookStatus: async () => true, setMouse() {}, dragBy() {},
    // bản thử trên trình duyệt: không đổi cỡ cửa sổ được, chỉ đổi giao diện sang nút ngôi nhà
    onMini(cb) { this.miniCb = cb; },
    hideWindow() { this.miniCb && this.miniCb(true); },
    showWindow() { this.miniCb && this.miniCb(false); },
    async openWiki(title) { window.open('https://vi.wikipedia.org/wiki/' + encodeURIComponent(title.replace(/ /g, '_')), '_blank', 'noopener'); return true; },
    async searchImages(q) { window.open('https://www.google.com/search?tbm=isch&q=' + encodeURIComponent(q), '_blank', 'noopener'); return true; },
    // bản thử trên trình duyệt: lưu = tải file xuống, chép = clipboard của trình duyệt
    async savePassport(url, kind) {
      const el = document.createElement('a');
      el.href = url; el.download = (kind === 'week' ? 'tong-ket-tuan' : 'ho-chieu') + '-lang-go.png'; el.click();
      return 'thư mục Tải xuống';
    },
    async copyPassport(url) {
      try {
        const blob = await (await fetch(url)).blob();
        await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]);
        return true;
      } catch { return false; }
    },
  };
  // công trình / món ăn có bài Wikipedia tiếng Việt (art-src/make_wiki.py) → bấm để mở
  const wikiOf = (b) => (window.WIKI || {})[b.type] || null;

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
  const addDays = (s, n) => {
    const [y, m, d] = s.split('-').map(Number);
    return dayStr(new Date(y, m - 1, d + n));
  };
  const weekStart = (s) => { // thứ Hai của tuần chứa ngày s
    const [y, m, d] = s.split('-').map(Number);
    return addDays(s, -((new Date(y, m - 1, d).getDay() + 6) % 7));
  };

  function newVillager(used) {
    const free = NAMES.filter((n) => !used.includes(n));
    return { name: pick(free.length ? free : NAMES), shirt: pick(SHIRTS), hair: pick(HAIRS), skin: pick(SKINS), hat: null };
  }

  function freshState() {
    const a = newVillager([]);
    const b = newVillager([a.name]);
    return {
      v: 3, totalKeys: 0, keysToday: 0, day: today(), streak: 0, lastGoalDay: null, bestDay: 0,
      completed: 0, progress: 0, buildings: [], nextBlueprint: null,
      villagers: [a, b], inventory: {}, decor: [], pets: [], chests: [], chestMeter: 0,
      journey: freshJourney(),
      music: 0, // nhạc nền lo-fi: 0 tắt (mặc định) · 1 nhỏ · 2 vừa
      market: { day: null }, order: null, // chợ phiên: trạng thái phiên hôm nay + hàng đã đặt
      sound: 0, // âm thanh: 0 tắt (mặc định) · 1 nhỏ · 2 vừa
      days: {}, weekSeen: null, // tổng kết tuần: {ngày: {k phím, b công trình, c rương, n kỷ vật mới, p tỉnh}}
    };
  }
  // hành trình: home = quê, cur = tỉnh đang xây, visited = các tỉnh đã đặt chân (gồm cur),
  // stamps = dấu hộ chiếu của tỉnh đã xây xong, pending = xây xong, chờ lên tàu
  function freshJourney() {
    return { home: null, cur: null, visited: [], stamps: {}, keysHere: 0, pending: false, done: false };
  }

  // ---------------- TRẠNG THÁI ----------------
  let S = freshState();
  let dirty = false;
  const rt = {
    vill: [], pets: [], particles: [], bubbles: [], recent: [],
    lastKey: 0, cheerUntil: 0, minuteKeys: 0, activeMin: 0, idleMin: 0, lastRest: 0,
    nextChat: performance.now() + 20000, hover: null, interactive: false, dragging: false, visit: null,
    npcs: [], npcFor: null,
  };

  // NPC bản địa của tỉnh đang xem (art-src/npc_<vùng>.py → npc.js); chỉ runtime, không lưu
  function syncNpcs() {
    const id = rt.train ? null : viewProv();
    if (rt.npcFor === id) return;
    rt.npcFor = id;
    rt.bubbles = rt.bubbles.filter((b) => { if (rt.npcs.includes(b.v)) { b.el.remove(); return false; } return true; });
    const list = id ? ART.npcList(id) : [];
    rt.npcs = list.map((n, i) => {
      const [w, h] = ART.npcSize(n.key);
      const home = Math.round(W * (list.length === 1 ? 0.5 : 0.1 + 0.8 * i / (list.length - 1)));
      return { ...n, w, h, x: home, home, target: home, dir: i % 2 ? -1 : 1, state: 'idle', phase: rand(0, 10), pauseUntil: 0 };
    });
  }
  function updateNpcs(dt, now) {
    syncNpcs();
    for (const n of rt.npcs) {
      if (!n.walk) { if (now > n.pauseUntil) { n.pauseUntil = now + rand(5000, 12000); if (Math.random() < 0.3) n.dir *= -1; } continue; }
      if (Math.abs(n.x - n.target) < 0.5) {
        if (!n.pauseUntil) n.pauseUntil = now + rand(3000, 9000);
        if (now > n.pauseUntil) { n.target = n.home + rand(-18, 18); n.pauseUntil = 0; }
      } else {
        n.dir = n.target > n.x ? 1 : -1;
        n.x += n.dir * 5 * dt;
      }
    }
  }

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
  // keyup + lọc phím giả (11/2026) đếm ít hơn keydown ~30 % với người gõ tiếng Việt → hạ giá tương ứng (≈ 11.500 / tỉnh)
  // tỉnh ĐẦU rẻ hơn một nửa (≈ 5.500 phím) để người gõ ít có chuyến tàu đầu tiên trong tuần đầu
  const cost = () => (S.buildings.length >= SLOTS ? 1200
    : Object.keys(S.journey.stamps).length ? 230 + 20 * S.buildings.length : 120 + 9 * S.buildings.length);

  function provincePlan(id) {
    const A = ART.provinceArt(id);
    return A ? A.buildings.map((b) => ({ type: b.key, row: b.row, pos: b.pos })) : GENERIC_PLAN;
  }
  function freeSlot(row) {
    const used = new Set(S.buildings.map((b) => b.slot));
    const other = row === 'back' ? 'front' : 'back';
    for (const s of ROW_ORDER[row].concat(ROW_ORDER[other])) if (!used.has(s)) return s;
    return null;
  }

  function currentSite() {
    if (rt.train) return { kind: 'train', slot: null };
    if (S.buildings.length < SLOTS) {
      const plan = provincePlan(S.journey.cur)[S.buildings.length] || GENERIC_PLAN[S.buildings.length];
      let { type, row } = plan;
      // bản vẽ hiếm chỉ dùng ở tỉnh chưa có hình riêng
      if (S.nextBlueprint && !ART.provinceArt(S.journey.cur)) { type = S.nextBlueprint; row = 'back'; }
      // tỉnh có hình riêng đặt sẵn vị trí từng công trình (pos tính từ trái trong hàng)
      let slot = plan.pos != null && type === plan.type ? (row === 'front' ? plan.pos : 12 + plan.pos) : null;
      if (slot == null || S.buildings.some((b) => b.slot === slot)) slot = freeSlot(row);
      return { kind: 'new', slot, type, lvl: 1 };
    }
    if (!S.journey.done) return { kind: 'station', slot: null };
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
    bumpDay('b');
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
    SFX.play('build');
    const cx = site.slot != null ? slotX(site.slot) : W / 2;
    burst(cx, GY - 18, 26, ['#ffd84a', '#ff6fa8', '#4aa3ff', '#7ee081', '#ffffff'], 'confetti');
    if (site.slot != null && site.type && !viewing()) buildPoof(site.type, site.lvl, site.slot);
    const dropped = spawnChest(true);
    toast({ title: msg, sub: dropped === true ? 'Một chiếc rương vừa rơi xuống làng' : dropped ? `Làng đầy rương, đã để dành (${S.chestBank} rương chờ mở)` : 'Làng đầy rương rồi, mở bớt để nhận thêm', color: '#ffd57a', icon: (c) => iconBuilding(c, site.type || 'nhatranh', site.ref ? site.ref.lvl : 1) });
    checkVillagers();
    flashHud();
    if (site.kind === 'new' && S.buildings.length >= SLOTS && !S.journey.done) finishProvince();
  }

  // ---------------- HÀNH TRÌNH 63 TỈNH ----------------
  const provName = (id) => (PV.BY_ID[id] ? PV.BY_ID[id].name : '?');
  const canBuild = () => { const k = currentSite().kind; return k !== 'station' && k !== 'train'; };

  function finishProvince() {
    const J = S.journey;
    if (!J.cur) return;
    if (J.stamps[J.cur]) { if (!J.done) J.pending = true; dirty = true; updateHud(); return; } // đã đóng dấu từ trước (save cũ)
    J.stamps[J.cur] = { day: today(), keys: J.keysHere };
    bumpDay('p');
    celebrate(8);
    SFX.play('stamp');
    const n = Object.keys(J.stamps).length;
    if (J.visited.length >= PV.LIST.length) {
      J.done = true;
      toast({ title: 'Hoàn thành hành trình 63 tỉnh!', sub: 'Làng tiếp tục nâng cấp và mở lễ hội', color: '#ffc93c', icon: iconStamp });
    } else {
      J.pending = true;
      toast({ title: `Đóng dấu ${provName(J.cur)}!`, sub: `Hộ chiếu ${n}/${PV.LIST.length} tỉnh · bấm "Lên tàu" để đi tiếp`, color: '#ff8f6b', icon: iconStamp });
    }
    dirty = true;
  }

  // save v2: 10 ô một hàng → xếp lại vào 2 hàng; tỉnh đang chờ tàu với 10 nhà thì xây tiếp tới 25
  function migrateRows() {
    const old = S.buildings;
    S.buildings = [];
    for (const b of old) {
      const tall = ['nhangoi', 'vanphong', 'chua', 'thap', 'cayda'].includes(b.type);
      const slot = freeSlot(tall ? 'back' : 'front');
      if (slot != null) S.buildings.push({ slot, type: b.type, lvl: b.lvl });
    }
    if (S.journey.pending && S.buildings.length < SLOTS) S.journey.pending = false;
  }

  function startJourney(id) {
    const J = S.journey;
    J.home = id; J.cur = id; J.visited = [id]; J.keysHere = 0;
    ART.provAtlas(id);
    // save cũ đã đủ công trình thì đóng dấu quê luôn
    if (S.buildings.length >= SLOTS && !J.stamps[id]) finishProvince();
    dirty = true;
    save();
    updateHud();
    if (rt.vill[0]) say(rt.vill[0], `Quê mình ở ${provName(id)}! Gõ phím ở Word, Zalo... là làng tự xây nhé!`, 7000);
    if (api.firstRun) Promise.resolve(api.firstRun()).then((f) => { if (f) toast({ title: 'Làng sẽ tự mở mỗi khi bật máy', sub: 'Không muốn thì chuột phải ngôi nhà cạnh đồng hồ, bỏ chọn Khởi động cùng Windows', color: '#7ee081' }); }).catch(() => {});
  }

  const TRAIN_MS = 7000;
  // mode: 'move' = sang tỉnh mới xây tiếp · 'visit' = ghé thăm tỉnh đã đóng dấu · 'return' = về tỉnh đang xây
  function boardTrain(toId, mode = 'move') {
    const J = S.journey;
    if (rt.train) return;
    if (rt.preview) return;
    if (mode === 'move' && (!J.pending || rt.visit)) return;
    if (mode === 'visit' && (!J.stamps[toId] || toId === viewProv())) return;
    const from = viewProv();
    const km = PV.distKm(PV.BY_ID[from], PV.BY_ID[toId]);
    rt.train = { t0: performance.now(), from, to: toId, swapped: false, mode };
    SFX.play('train');
    ART.provAtlas(toId); // nạp sẵn ảnh tỉnh tới trong lúc tàu chạy, tới nơi là có hình ngay
    const sub = mode === 'visit' ? `${fmt(km)} km · ghé thăm làng cũ, phím gõ vẫn xây ${provName(J.cur)}`
      : mode === 'return' ? `${fmt(km)} km · về lại công trường` : `${fmt(km)} km · cả làng cùng lên tàu`;
    toast({ title: `Tàu xuyên Việt: ${provName(from)} đi ${provName(toId)}`, sub, color: '#4aa3ff', icon: iconTrain });
    rt.bubbles.forEach((b) => b.el.remove());
    rt.bubbles = [];
    $('tooltip').hidden = true;
    updateHud();
  }

  const viewProv = () => (rt.preview && rt.preview.id) || rt.visit || S.journey.cur;
  const viewing = () => !!(rt.visit || rt.preview);
  const visitCache = {};
  function viewBuildings() {
    if (rt.preview) return fullVillage(rt.preview.id).slice(0, rt.preview.step);
    if (!rt.visit) return S.buildings;
    return fullVillage(rt.visit);
  }
  // làng đủ 25 công trình của một tỉnh, dựng lại theo kế hoạch (thứ tự xây)
  function fullVillage(id) {
    if (visitCache[id]) return visitCache[id];
    const used = new Set();
    const list = [];
    for (const p of provincePlan(id)) {
      let slot = p.pos != null ? (p.row === 'front' ? p.pos : 12 + p.pos) : null;
      if (slot == null || used.has(slot)) slot = ROW_ORDER[p.row].concat(ROW_ORDER[p.row === 'back' ? 'front' : 'back']).find((x) => !used.has(x));
      if (slot == null) break;
      used.add(slot);
      list.push({ slot, type: p.type, lvl: 1 });
    }
    return (visitCache[id] = list);
  }

  // giữa chuyến tàu: dọn làng cũ, sang tỉnh mới (cư dân, thú, đồ sưu tập đi theo)
  function arrive(toId) {
    const J = S.journey;
    J.cur = toId;
    if (!J.visited.includes(toId)) J.visited.push(toId);
    J.keysHere = 0;
    J.pending = false;
    S.buildings = [];
    S.progress = Math.min(S.progress, MAX_CARRY); // giữ phím gõ trong lúc chờ tàu
    for (const v of rt.vill) { v.x = v.target = rand(30, W - 30); v.state = 'idle'; }
    for (const p of rt.pets) p.x = p.target = rand(20, W - 20);
    dirty = true;
    save();
  }

  function updateTrain(now) {
    const tr = rt.train;
    if (!tr) return;
    const k = (now - tr.t0) / TRAIN_MS;
    if (k >= 0.5 && !tr.swapped) {
      tr.swapped = true;
      if (tr.mode === 'visit') rt.visit = tr.to;
      else if (tr.mode === 'return') rt.visit = null;
      else arrive(tr.to);
      for (const v of rt.vill) { v.x = v.target = rand(30, W - 30); v.state = 'idle'; }
      for (const p of rt.pets) p.x = p.target = rand(20, W - 20);
    }
    if (k >= 1) {
      rt.train = null;
      rt.cheerUntil = now + 2200;
      SFX.play('arrive');
      burst(W / 2, GY - 18, 30, ['#ffd84a', '#ff6fa8', '#4aa3ff', '#7ee081', '#ffffff'], 'confetti');
      const p = PV.BY_ID[tr.to];
      const st = S.journey.stamps[tr.to];
      if (tr.mode === 'visit') {
        if (rt.vill[0]) say(rt.vill[0], `Nhớ ${p.name} quá!`, 4000);
        toast({ title: `Ghé thăm ${p.name}`, sub: `Đóng dấu ngày ${st ? st.day.split('-').reverse().join('/') : '?'} · bấm "Về ${provName(S.journey.cur)}" để quay lại`, color: '#7ee081', icon: iconStamp });
      } else {
        if (rt.vill[0]) say(rt.vill[0], tr.mode === 'return' ? 'Về xây tiếp thôi!' : `Xin chào ${p.name}!`, 4000);
        toast({ title: tr.mode === 'return' ? `Về lại ${p.name}` : `Đã tới ${p.name}`, sub: `${PV.REGIONS[p.region]} · nổi tiếng với ${p.mark}`, color: '#7ee081', icon: iconTrain });
      }
      updateHud();
    }
  }

  // tàu chạy qua làng: đường ray + đầu máy + 4 toa khách (vẽ bằng code)
  function drawTrain(ctx, now) {
    const tr = rt.train;
    for (let x = 2; x < W; x += 5) R(ctx, x, GY - 1, 3, 1, '#6b4a2f');
    R(ctx, 0, GY - 2, W, 1, '#9aa3ad');
    const k = Math.min(1, (now - tr.t0) / TRAIN_MS);
    const ease = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
    const CAR = 40, N = 4, len = 36 + CAR * N;
    const lx = Math.round(W + 10 - ease * (W + len + 20));
    const puff = Math.floor(now / 160) % 2;
    // đầu máy
    R(ctx, lx + 2, GY - 13, 4, 10, '#a93226');
    R(ctx, lx + 4, GY - 17, 30, 14, '#c0392b');
    R(ctx, lx + 4, GY - 17, 30, 2, '#e74c3c');
    R(ctx, lx + 7, GY - 14, 7, 5, '#cfeaff');
    R(ctx, lx + 4, GY - 8, 30, 2, '#f1c40f');
    R(ctx, lx + 1, GY - 7, 2, 2, '#ffe08a');
    R(ctx, lx + 24, GY - 21, 4, 4, '#555');
    R(ctx, lx + 23 + puff * 3, GY - 25 - puff, 5, 3, 'rgba(220,220,220,0.65)');
    // toa khách xanh sọc kem
    for (let i = 0; i < N; i++) {
      const cx = lx + 36 + i * CAR;
      R(ctx, cx - 3, GY - 9, 3, 1, '#333');
      R(ctx, cx, GY - 16, CAR - 3, 13, '#2e5fa8');
      R(ctx, cx, GY - 16, CAR - 3, 1, '#4a7fd0');
      R(ctx, cx, GY - 8, CAR - 3, 2, '#f4f1ea');
      for (let w = 0; w < 5; w++) R(ctx, cx + 3 + w * 7, GY - 14, 5, 4, '#cfeaff');
    }
    for (let x = lx + 6; x < lx + len; x += 9) R(ctx, x, GY - 3, 4, 2, '#222');
  }

  // người dùng 16/11/2026: "4 npc, 3 thợ xây" → cư dân (thợ xây) tối đa 3, mỗi tỉnh thêm 4 NPC bản địa
  const MAX_VILL = 3;
  function trimVillagers() {
    if (S.villagers.length <= MAX_VILL) return;
    // giữ người có mũ trước, rồi theo thứ tự đến làng
    const keep = [...S.villagers].sort((a, b) => (b.hat ? 1 : 0) - (a.hat ? 1 : 0)).slice(0, MAX_VILL);
    S.villagers = S.villagers.filter((v) => keep.includes(v));
    dirty = true;
  }
  function checkVillagers() {
    const want = Math.min(MAX_VILL, 2 + Math.floor(S.buildings.length / 10));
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
  // trả về true = rơi xuống làng, 'bank' = làng đầy nên để dành, false = kho để dành cũng đầy
  function spawnChest(guaranteed, rare) {
    if (S.chests.length >= (guaranteed ? 6 : 4)) {
      if ((S.chestBank || 0) >= CHEST_BANK) return false;
      S.chestBank = (S.chestBank || 0) + 1; dirty = true;
      return 'bank';
    }
    let x = 0;
    for (let tries = 0; tries < 20; tries++) {
      x = Math.round(rand(14, W - 14));
      if (S.chests.every((c) => Math.abs(c.x - x) > 14) && !(marketOpen() && nearStall(x))) break;
    }
    S.chests.push({ x, rare: !!rare || Math.random() < 0.15 });
    dirty = true;
    return true;
  }

  function rollItem(rare) {
    const odds = rare ? ODDS_RARE : ODDS_NORMAL;
    let roll = Math.random() * odds.reduce((a, b) => a + b, 0);
    let r = 0;
    for (; r < odds.length; r++) { roll -= odds[r]; if (roll < 0) break; }
    r = Math.min(r, RARITY.length - 1);
    let pool = [];
    for (; r >= 0 && !pool.length; r--) pool = ITEMS.filter((i) => i.r === r);
    return pick(pool);
  }

  function openChest(idx) {
    const c = S.chests[idx];
    if (!c) return;
    S.chests.splice(idx, 1);
    if (S.chestBank > 0) { S.chestBank--; spawnChest(true); } // rương để dành rơi tiếp
    const item = rollItem(c.rare);
    const had = S.inventory[item.id] || 0;
    S.inventory[item.id] = had + 1;
    bumpDay('c');
    if (!had) bumpDay('n');
    let sub;
    if (had === 0) {
      sub = 'Vật phẩm mới!';
      if (item.kind === 'decor') S.decor.push({ id: item.id, x: findDecorX() });
      if (item.kind === 'pet') { S.pets.push(item.id); rt.pets.push(makePetEntity(item.id)); }
      if (item.kind === 'hat') { const v = giveHat(item.id); if (v) sub = `${v.name} đã đội ${item.name.toLowerCase()}`; }
      if (item.kind === 'blueprint') { S.nextBlueprint = item.building; sub = 'Công trình tiếp theo sẽ là ' + BUILDINGS[item.building].name; }
      if (item.kind === 'kyvat') sub = `Kỷ vật mới của ${provName(item.prov)}!`;
    } else {
      const bonus = DUPE_BONUS * (1 + item.r); // món càng hiếm, trùng càng được nhiều
      S.progress += bonus;
      sub = `Đã có món này · +${bonus} tiến độ xây · để dành đổi ở chợ phiên`;
    }
    const col = RARITY[item.r].color;
    chestFx(c.x, item.r, col);
    SFX.play('chest', item.r);
    toast({ title: item.name, rarity: item.r, sub, color: col, icon: (cv) => iconItem(cv, item, false) });
    for (let g = 0; canBuild() && S.progress >= cost() && g < 5; g++) completeBuild();
    if (!canBuild()) S.progress = Math.min(S.progress, MAX_CARRY);
    dirty = true;
    updateHud();
  }

  // HIỆU ỨNG MỞ RƯƠNG theo bậc: càng hiếm càng nhiều lớp (tia lấp lánh → vòng sáng → cột sáng → pháo hoa → cầu vồng)
  function chestFx(x, r, col) {
    const y = GY - 6;
    const fx = (rt.fx = rt.fx || []);
    burst(x, y, 14 + r * 8, [col, '#ffffff', '#ffd84a'], 'spark');
    if (r >= 1)
      for (let i = 0; i < 4 + r * 3; i++)
        rt.particles.push({ type: 'twinkle', x: x + rand(-14 - r * 4, 14 + r * 4), y: y - rand(2, 16 + r * 5), vx: 0, vy: -2, life: rand(0.6, 1.1), max: 1.1, g: 0, c: i % 2 ? col : '#ffffff', wait: rand(0, 0.5 + r * 0.2) });
    if (r >= 2) fx.push({ type: 'ring', x, y, t: 0, dur: 0.6, r1: 16 + r * 5, c: col });
    if (r >= 3) {
      fx.push({ type: 'beam', x, t: 0, dur: 1 + r * 0.35, c: col, rainbow: r >= 5, w: r >= 4 ? 5 : 3 });
      burst(x, y, 20, [col, '#ffffff', '#ffd84a'], 'confetti');
    }
    if (r >= 4) {
      fx.push({ type: 'ring', x, y, t: -0.2, dur: 0.7, r1: 42, c: '#ffffff' });
      celebrate(r === 4 ? 3 : 7);
    }
    if (r >= 5) {
      for (let i = 0; i < 40; i++)
        rt.particles.push({ type: 'twinkle', x: rand(4, W - 4), y: rand(4, GY - 4), vx: 0, vy: -1, life: rand(0.7, 1.2), max: 1.2, g: 0, c: pick(RAINBOW), wait: rand(0, 2.6) });
      fx.push({ type: 'ring', x, y, t: -0.45, dur: 0.9, r1: 70, c: col });
      flashHud();
    }
  }
  function updateFx(dt) {
    if (!rt.fx || !rt.fx.length) return;
    for (const f of rt.fx) f.t += dt;
    rt.fx = rt.fx.filter((f) => f.t < f.dur);
  }
  function drawFx() {
    if (!rt.fx) return;
    for (const f of rt.fx) {
      if (f.t < 0) continue;
      const k = f.t / f.dur;
      if (f.type === 'ring') {
        // vòng sáng nở ra, mờ theo 4 bậc
        ctx.globalAlpha = [1, 0.8, 0.55, 0.3][Math.min(3, Math.floor(k * 4))];
        const rad = Math.max(2, Math.round(f.r1 * k)), n = rad * 5;
        for (let i = 0; i < n; i++) {
          const a = (i / n) * Math.PI * 2;
          R(ctx, f.x + Math.round(Math.cos(a) * rad), f.y + Math.round(Math.sin(a) * rad * 0.6), 1, 1, f.c);
        }
      } else if (f.type === 'beam') {
        // cột sáng từ rương lên trời: hiện nhanh, tan dần; bậc Độc nhất đổi màu cầu vồng
        const c = f.rainbow ? RAINBOW[Math.floor(f.t * 10) % RAINBOW.length] : f.c;
        const a = k < 0.12 ? k / 0.12 : 1 - k;
        ctx.globalAlpha = 0.5 * Math.round(a * 5) / 5;
        R(ctx, f.x - Math.floor(f.w / 2) - 1, 0, f.w + 2, GY - 4, c);
        ctx.globalAlpha = 0.85 * Math.round(a * 5) / 5;
        R(ctx, f.x - Math.floor(f.w / 2), 0, f.w, GY - 4, c);
        R(ctx, f.x, 0, 1, GY - 4, '#ffffff');
      }
    }
    ctx.globalAlpha = 1;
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
    if (S.day !== t) { S.day = t; S.keysToday = 0; dirty = true; pruneDays(); checkWeek(); }
  }
  // ---------------- TỔNG KẾT TUẦN: đếm theo ngày (chỉ số đếm, không lưu phím nào) ----------------
  function bumpDay(f, n = 1) {
    const d = S.days[S.day] || (S.days[S.day] = { k: 0, b: 0, c: 0, n: 0, p: 0 });
    d[f] = (d[f] || 0) + n;
  }
  function pruneDays() {
    const keep = addDays(S.day, -35);
    for (const d of Object.keys(S.days)) if (d < keep) delete S.days[d];
  }
  function weekStats(mon) {
    const days = [...Array(7)].map((_, i) => {
      const day = addDays(mon, i);
      return { day, k: 0, b: 0, c: 0, n: 0, p: 0, ...(S.days[day] || {}) };
    });
    const sum = (f) => days.reduce((a, d) => a + d[f], 0);
    return { mon, days, k: sum('k'), b: sum('b'), c: sum('c'), n: sum('n'), p: sum('p'), active: days.filter((d) => d.k > 0).length };
  }
  // sang tuần mới: báo một lần nếu tuần trước có gõ
  function checkWeek() {
    const mon = weekStart(today());
    if (S.weekSeen === mon) return;
    const had = S.weekSeen != null;
    S.weekSeen = mon; dirty = true;
    const last = weekStats(addDays(mon, -7));
    if (had && last.k > 0)
      { SFX.play('chime'); toast({ title: 'Tổng kết tuần trước đã có!', sub: `${fmt(last.k)} phím · ${last.b} công trình · bấm tên tỉnh trên thanh gỗ, chọn Tổng kết tuần`, color: '#6fc3ff', icon: iconFlame }); }
  }
  const streakNow = () => (S.lastGoalDay === S.day || S.lastGoalDay === yesterdayOf(S.day) ? S.streak : 0);

  function keyIn(n) {
    if (!Number.isFinite(n) || n <= 0) return;
    n = Math.min(n, 60); // một lô 50 ms không thể có hơn 60 phím người thật
    rollDay();
    const now = performance.now();
    if (!S.journey.cur) { // chưa chọn quê: chỉ đếm, chưa xây (nếu không sẽ đóng dấu tỉnh "null")
      S.totalKeys += n; S.keysToday += n; bumpDay('k', n); rt.lastKey = now; dirty = true; updateHud();
      return;
    }
    if (Math.floor((S.totalKeys + n) / KEY_MILE) > Math.floor(S.totalKeys / KEY_MILE) && S.journey.cur) {
      celebrate(4);
      toast({ title: `Mốc ${fmt(Math.floor((S.totalKeys + n) / KEY_MILE) * KEY_MILE)} phím!`, sub: 'Cả làng bắn pháo hoa mừng bạn', color: '#ffd57a' });
    }
    S.totalKeys += n;
    S.keysToday += n;
    bumpDay('k', n);
    S.progress += n;
    S.journey.keysHere += n;
    S.chestMeter += n;
    if (S.order) orderProgress(n); // hàng đặt ở chợ phiên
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
    if (site.slot != null && !viewing()) {
      const cx = slotX(site.slot);
      for (let i = 0; i < Math.min(n, 3); i++)
        rt.particles.push({ x: cx + rand(-10, 10), y: GY - rand(2, 14), vx: rand(-20, 20), vy: rand(-35, -10), life: 0.5, max: 0.5, c: pick(['#ffd84a', '#fff3b0', '#d9a066']), type: 'spark' });
    }
    for (let g = 0; S.chestMeter >= CHEST_EVERY && g < 10; g++) {
      S.chestMeter -= CHEST_EVERY;
      if (Math.random() < CHEST_CHANCE) spawnChest(false);
    }
    let guard = 0;
    while (canBuild() && S.progress >= cost() && guard++ < 5) completeBuild();
    if (!canBuild()) S.progress = Math.min(S.progress, MAX_CARRY);
    dirty = true;
    updateHud();
  }

  // ---------------- HIỆU ỨNG ----------------
  function burst(x, y, n, colors, type) {
    for (let i = 0; i < n; i++)
      rt.particles.push({ x, y, vx: rand(-45, 45), vy: rand(-70, -20), life: rand(0.8, 1.5), max: 1.5, c: pick(colors), type });
  }

  // ---- khói / bụi công trường: cụm ô vuông pixel, to dần rồi nhạt dần theo bậc (không gradient) ----
  // Tính theo toạ độ + kích thước công trình (cx, đáy, h, w) chứ không theo ô / khổ W.
  const SMOKE_C = ['#ffffff', '#efebe3', '#d9d4ca', '#bdb7ac'];
  const DUST_C = ['#eadbb4', '#d8c398', '#c0a77a', '#a68e66'];
  const DEBRIS_C = ['#8a5a32', '#b07a45', '#9a9488', '#6e6a62', '#c9b48a'];
  const SPARK_C = ['#fff6c8', '#ffd84a'];
  const siteBox = (type, lvl, slot) => {
    const def = BUILDINGS[type];
    return { cx: slotX(slot), base: slotBase(slot), h: def.h(lvl), w: def.w ? def.w(lvl) : 24 };
  };
  // s → s2: cỡ cụm lúc đầu → lúc cuối; g: trọng lực (âm = bốc lên); drag: lực cản; wait: trễ trước khi hiện
  function cloud(type, x, y, vx, vy, life, s, s2, g, drag, wait = 0) {
    rt.particles.push({ type, x, y, vx, vy, life, max: life, s, s2, g, drag, wait, pal: type === 'smoke' ? SMOKE_C : DUST_C });
  }
  // lúc đang xây: bụi ở chân + khói ở mép đang mọc lên, thỉnh thoảng một mảnh vụn
  function siteSmoke(site, frac) {
    const b = siteBox(site.type, site.lvl, site.slot), hw = b.w / 2;
    const top = site.kind === 'upgrade' ? b.base - b.h : b.base - Math.max(2, Math.ceil(b.h * frac));
    const r = Math.random();
    if (r < 0.5) {
      const s = Math.random() < 0.5 ? -1 : 1;
      cloud('dust', b.cx + s * rand(hw * 0.4, hw + 2), b.base - rand(0, 2), s * rand(5, 14), rand(-5, -2), rand(0.7, 1.1), 2, rand(3, 5), -3, 1.6);
    } else if (r < 0.9) {
      cloud('smoke', b.cx + rand(-hw + 3, hw - 3), top - 1, rand(-3, 5), rand(-14, -8), rand(1.1, 1.7), 2, rand(4, 7), 0, 0.7);
    } else {
      rt.particles.push({ type: 'debris', x: b.cx + rand(-hw + 2, hw - 2), y: top, vx: rand(-25, 25), vy: rand(-40, -20), life: 0.9, max: 0.9, g: 150, floor: b.base, c: pick(DEBRIS_C) });
    }
  }
  // lúc xây xong: vành bụi tỏa hai bên chân, khói trùm thân rồi bốc lên, mảnh vụn văng, tia lấp lánh
  function buildPoof(type, lvl, slot) {
    const b = siteBox(type, lvl, slot), hw = b.w / 2;
    for (let i = 0; i < 20; i++) {
      const s = i % 2 ? 1 : -1;
      cloud('dust', b.cx + s * rand(hw * 0.2, hw), b.base - rand(0, 4), s * rand(14, 42), rand(-8, -1), rand(1, 1.7), 3, rand(5, 9), -2, 2.2);
    }
    // khói trùm thân: số cụm theo chiều cao (tháp cao nhiều khói hơn nhà thấp)
    const n = 8 + Math.round(b.h / 3);
    for (let i = 0; i < n; i++)
      cloud('smoke', b.cx + rand(-hw + 2, hw - 2), b.base - 2 - (b.h - 2) * (i + Math.random()) / n, rand(-5, 5), rand(-15, -5), rand(1.3, 2.2), 4, rand(7, 10), 0, 0.8, rand(0, 0.2));
    for (let i = 0; i < 4; i++)
      cloud('smoke', b.cx + rand(-hw / 2, hw / 2), b.base - b.h - rand(0, 3), rand(-4, 4), rand(-20, -12), rand(1.2, 1.8), 3, rand(6, 8), 0, 0.9, rand(0.05, 0.3));
    for (let i = 0; i < 8; i++)
      rt.particles.push({ type: 'debris', x: b.cx + rand(-hw, hw), y: b.base - rand(b.h * 0.3, b.h), vx: rand(-34, 34), vy: rand(-48, -20), life: 1.3, max: 1.3, g: 150, floor: b.base, c: pick(DEBRIS_C) });
    for (let i = 0; i < 7; i++)
      rt.particles.push({ type: 'twinkle', x: b.cx + rand(-hw, hw), y: b.base - rand(4, b.h + 2), vx: 0, vy: -2, life: rand(0.6, 1.1), max: 1.1, g: 0, c: pick(SPARK_C), wait: rand(0.15, 0.8) });
  }
  // một cụm khói / bụi cỡ sz: vuông cắt góc, cỡ ≥ 4 có chấm sáng góc trên
  function drawPuff(x, y, sz, c, hi) {
    x = Math.round(x - sz / 2); y = Math.round(y - sz / 2);
    if (sz <= 2) { R(ctx, x, y, sz, sz, c); return; }
    R(ctx, x + 1, y, sz - 2, sz, c);
    R(ctx, x, y + 1, sz, sz - 2, c);
    if (sz >= 4) R(ctx, x + 1, y + 1, 1, 1, hi);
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
  let toastBusy = false, toastTimer = 0;
  // bấm vào thông báo → sang cái kế (không phải chờ)
  $('toast').addEventListener('click', () => { clearTimeout(toastTimer); nextToast(); });
  function toast(t) {
    if (toastQueue.some((q) => q.title === t.title && q.sub === t.sub)) return; // đang chờ cái y hệt
    if (toastQueue.length >= 8) toastQueue.shift();
    toastQueue.push(t);
    if (!toastBusy) nextToast();
  }
  function nextToast() {
    const t = toastQueue.shift();
    const el = $('toast');
    if (!t) { el.hidden = true; toastBusy = false; return; }
    toastBusy = true;
    el.innerHTML = '';
    el.style.setProperty('--tc', t.color || '#b8c4b0');
    el.className = t.rarity >= 2 ? 'rz' + t.rarity : '';
    if (t.rarity != null) el.style.setProperty('--rc', RARITY[t.rarity].color);
    if (t.icon) { const c = document.createElement('canvas'); t.icon(c); el.appendChild(c); }
    const box = document.createElement('div');
    if (t.rarity != null) {
      const r = document.createElement('div');
      r.className = 'rar'; r.style.background = RARITY[t.rarity].color; r.textContent = RARITY[t.rarity].name;
      box.appendChild(r);
    }
    const nm = document.createElement('div'); nm.className = 'nm'; nm.textContent = t.title; box.appendChild(nm);
    if (t.sub) { const s = document.createElement('div'); s.className = 'sub'; s.textContent = t.sub; box.appendChild(s); }
    el.appendChild(box);
    el.hidden = false;
    el.style.animation = 'none'; void el.offsetWidth; el.style.animation = '';
    clearTimeout(toastTimer);
    toastTimer = setTimeout(nextToast, t.rarity >= 3 ? 3200 + (t.rarity - 2) * 900 : 3200);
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
  let kvImg = null;
  if (KV.img) {
    kvImg = new Image();
    kvImg.onload = () => { if (!$('panel').hidden) openCollection(); };
    kvImg.src = KV.img;
  }
  // kỷ vật: sprite 2x trong kyvat.png; món chưa có hình thì vẽ hộp quà
  function drawKyvat(g, id, cx, by) {
    const f = KV.frames[id];
    if (f && kvImg && kvImg.complete && kvImg.naturalWidth) {
      g.drawImage(kvImg, f[0], f[1], f[2], f[3], Math.round(cx - f[2] / 4), by - f[3] / 2, f[2] / 2, f[3] / 2);
      return;
    }
    R(g, cx - 6, by - 10, 12, 10, '#c8322b'); R(g, cx - 7, by - 13, 14, 3, '#e8665d');
    R(g, cx - 1, by - 13, 2, 13, '#ffd84a'); R(g, cx - 3, by - 15, 2, 2, '#ffd84a'); R(g, cx + 1, by - 15, 2, 2, '#ffd84a');
  }
  function iconItem(c, item, locked) {
    if (item.kind === 'blueprint') return iconBuilding(c, item.building, 1, locked);
    const ctx = prepIcon(c, 22, 22);
    const env = { night: false, date: new Date(), seed: 0 };
    if (item.kind === 'kyvat') drawKyvat(ctx, item.kv, 11, 21);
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
  function iconStamp(c) {
    const ctx = prepIcon(c, 16, 16);
    ART.ring(ctx, 8, 8, 6, '#d63031');
    ART.ring(ctx, 8, 8, 5, '#d63031');
    R(ctx, 5, 6, 6, 1, '#d63031'); R(ctx, 4, 8, 8, 1, '#d63031'); R(ctx, 5, 10, 6, 1, '#d63031');
  }
  function iconTrain(c) {
    const ctx = prepIcon(c, 16, 16);
    R(ctx, 2, 4, 12, 8, '#2e5fa8'); R(ctx, 2, 4, 12, 1, '#4a7fd0');
    R(ctx, 4, 6, 3, 2, '#cfeaff'); R(ctx, 9, 6, 3, 2, '#cfeaff');
    R(ctx, 2, 9, 12, 1, '#f4f1ea');
    R(ctx, 3, 12, 3, 2, '#222'); R(ctx, 10, 12, 3, 2, '#222');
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
    const J = S.journey;
    $('provName').textContent = J.cur ? provName(viewProv()) : 'Chọn quê';
    $('provChip').classList.toggle('visit', !!rt.visit);
    $('hud').classList.toggle('preview', !!rt.preview);
    if (rt.preview) {
      const i = PV.LIST.findIndex((p) => p.id === rt.preview.id);
      $('pvInfo').textContent = `${i + 1}/${PV.LIST.length} · ${rt.preview.step}/${SLOTS} công trình`;
      $('pvStep').classList.toggle('on', !!rt.preview.auto);
    }
    $('btnBack').hidden = !(rt.visit && !rt.train);
    if (J.cur) $('btnBackName').textContent = provName(J.cur);
    $('provCount').textContent = `${Object.keys(J.stamps).length}/${PV.LIST.length}`;
    $('provChip').title = J.cur ? `${provName(J.cur)} · ${PV.BY_ID[J.cur].mark} · đã đóng dấu ${Object.keys(J.stamps).length}/${PV.LIST.length} tỉnh · bấm: Hành trình, Hộ chiếu, Tổng kết tuần` : 'Bấm để chọn quê';
    $('btnTrain').hidden = !(J.pending && !rt.train && !rt.visit);
    const site = currentSite();
    if (site.kind === 'station' || site.kind === 'train') {
      $('buildLabel').textContent = site.kind === 'train' ? 'Tàu đang chạy' : 'Xong tỉnh · bấm Lên tàu';
      $('buildPct').textContent = '';
      $('build').title = $('buildLabel').textContent;
      $('barFill').style.width = '100%';
      $('miniFill').style.width = '100%';
      $('mini').title = `Mở lại làng · ${$('buildLabel').textContent}`;
      return;
    }
    const c = cost();
    const pct = Math.min(100, Math.floor((S.progress / c) * 100));
    const left = Math.max(0, c - S.progress);
    let label, tag;
    if (site.kind === 'done') { label = 'Lễ hội làng'; tag = `${pct}%`; }
    else if (site.kind === 'upgrade') { label = `${BUILDINGS[site.type].name} lên cấp ${site.lvl}`; tag = `${pct}%`; }
    else { label = BUILDINGS[site.type].name; tag = `${pct}%`; }
    $('buildLabel').textContent = rt.visit ? `${provName(J.cur)}: ${label}` : label;
    $('buildPct').textContent = tag;
    $('build').title = `Đang xây ${label} · ${pct}% · còn ${fmt(left)} phím`;
    $('barFill').style.width = pct + '%';
    $('miniFill').style.width = pct + '%';
    $('mini').title = `Mở lại làng · đang xây ${label} ${pct}%`;
  }

  function openCollection() {
    if ($('travelClose').hidden === false) $('travel').hidden = true; // bảng đóng được thì nhường chỗ (bảng chọn quê thì giữ)
    const grid = $('grid');
    grid.innerHTML = '';
    const owned = ITEMS.filter((i) => S.inventory[i.id]).length;
    $('panelCount').textContent = `${owned}/${ITEMS.length}`;
    $('panelStats').textContent = `Tổng ${fmt(S.totalKeys)} phím · Kỷ lục ngày ${fmt(S.bestDay)} · ${S.buildings.length} công trình · ${S.villagers.length} cư dân`;
    // hàng lọc theo bậc hiếm (rt.colFilter: null = tất cả)
    const bar = document.createElement('div');
    bar.className = 'colFilter';
    const chip = (label, r) => {
      const of = ITEMS.filter((i) => r == null || i.r === r);
      const b = document.createElement('button');
      b.className = 'key pv' + (rt.colFilter === r || (r == null && rt.colFilter == null) ? ' on' : '');
      if (r != null) b.style.setProperty('--rc', RARITY[r].color);
      b.innerHTML = (r != null ? '<i class="dot"></i>' : '') + '<span></span>';
      b.querySelector('span').textContent = `${label} ${of.filter((i) => S.inventory[i.id]).length}/${of.length}`;
      b.addEventListener('click', () => { rt.colFilter = r; openCollection(); });
      bar.appendChild(b);
    };
    chip('Tất cả', null);
    RARITY.forEach((x, r) => chip(x.name, r));
    grid.appendChild(bar);
    // món đã có xếp trước, còn lại giữ thứ tự gốc
    const shown = ITEMS.filter((i) => rt.colFilter == null || i.r === rt.colFilter);
    for (const item of shown.filter((i) => S.inventory[i.id]).concat(shown.filter((i) => !S.inventory[i.id]))) {
      const n = S.inventory[item.id] || 0;
      const cell = document.createElement('div');
      cell.className = 'cell' + (n ? ' rz' + item.r : ' locked');
      cell.style.setProperty('--rc', RARITY[item.r].color);
      const where = item.prov ? provName(item.prov) : '';
      cell.title = n ? item.name + (where ? ` · kỷ vật ${where}` : '') : where ? `Chưa có · kỷ vật của ${where}` : 'Chưa có';
      const cv = document.createElement('canvas');
      iconItem(cv, item, !n);
      cell.appendChild(cv);
      const info = document.createElement('div');
      info.style.minWidth = '0';
      info.innerHTML = `<div class="nm"></div><div class="rr"></div><div class="cnt"></div>`;
      info.querySelector('.nm').textContent = n ? item.name : '???';
      info.querySelector('.rr').textContent = RARITY[item.r].name + (where ? ' · ' + where : '');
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
    const siteX = site.slot != null && !viewing() ? slotX(site.slot) : null;
    updatePreview(now);
    const cheering = rt.cheerUntil > now;
    updateTrain(now);

    for (const v of rt.vill) {
      if (rt.train) continue;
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
      if (rt.train) continue;
      if (Math.abs(p.x - p.target) < 1) {
        if (!p.pauseUntil) p.pauseUntil = now + rand(1500, 6000);
        if (now > p.pauseUntil) { p.target = rand(10, W - 10); p.pauseUntil = 0; }
      } else {
        p.dir = p.target > p.x ? 1 : -1;
        p.x += p.dir * p.speed * dt;
      }
    }

    updateNpcs(dt, now);

    // khói / bụi lúc đang xây: nhịp phun theo tốc độ gõ, có trần để không tụt khung hình
    if (siteX != null && !rt.train && rt.lastKey && idle < 1.2 && site.type) {
      rt.smokeAcc = (rt.smokeAcc || 0) + dt * Math.min(9, 1.5 + rate * 0.12);
      const frac = Math.min(1, S.progress / cost());
      while (rt.smokeAcc >= 1) { rt.smokeAcc -= 1; siteSmoke(site, frac); }
    }

    updateSeason(dt);
    updateFx(dt);
    updateEvents(dt, now);

    for (const p of rt.particles) {
      if (p.wait > 0) { p.wait -= dt; continue; }
      p.life -= dt;
      if (p.drag) { const k = Math.max(0, 1 - p.drag * dt); p.vx *= k; p.vy *= k; }
      p.x += p.vx * dt;
      p.y += p.vy * dt;
      p.vy += (p.g != null ? p.g : p.type === 'z' ? 0 : 120) * dt;
      if (p.floor != null && p.y > p.floor) { p.y = p.floor; p.vy = -Math.abs(p.vy) * 0.3; p.vx *= 0.5; }
    }
    rt.particles = rt.particles.filter((p) => p.life > 0 && p.y < GY + 2 && p.y > -6);
    if (rt.particles.length > 300) rt.particles.splice(0, rt.particles.length - 300);

    // bong bóng lời thoại
    for (const b of rt.bubbles) {
      if (now > b.until) { b.el.remove(); b.dead = true; continue; }
      const bw = b.el.offsetWidth / 2 + 4;
      b.el.style.left = Math.max(bw, Math.min(W * 2 - bw, b.v.x * 2)) + 'px';
      b.el.style.top = (GY - (b.v.state === 'sleep' ? 13 : 18)) * 2 + 'px';
    }
    rt.bubbles = rt.bubbles.filter((b) => !b.dead);

    // trò chuyện ngẫu nhiên
    if (now > rt.nextChat) {
      rt.nextChat = now + rand(40000, 90000);
      const awake = rt.vill.filter((v) => v.state !== 'sleep');
      if (awake.length) {
        const h = new Date().getHours();
        const sn = season();
        const lines = raining() ? RAIN_LINES : sn && Math.random() < 0.5 ? seasonLines(sn) : idle < 2.5 ? LINES_WORK : h >= 22 || h < 5 ? LINES_NIGHT : LINES_IDLE;
        say(pick(awake), pick(lines), 3500);
      }
    }
  }

  // nhắc nghỉ tay: gõ đều 45 phút liên tục
  let lastTick = performance.now();
  setInterval(() => {
    const nowT = performance.now();
    if (nowT - lastTick > 180000) rt.activeMin = 0; // máy ngủ / khoá quá 3 phút = đã nghỉ
    lastTick = nowT;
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
  const TUFTS = [18, 47, 83, 121, 150, 188, 222, 259, 297, 324].map((x) => Math.round(x * WIDE));

  function drawGround() {
    const A = S.journey && ART.provinceArt(viewProv());
    const g = A && A.ground;
    if (g && g.type === 'pavement') return drawPavement(g);
    if (g && g.type === 'village') return drawVillageRoad(g);
    if (g && g.type === 'paddy') return drawPaddy(g);
    if (g && g.type === 'river') return drawRiver(g);
    if (g && g.type === 'beach') return drawBeach(g);
    // dải đất hàng sau
    R(ctx, 2, GY - BACK_DY, W - 4, BACK_DY, '#7cc75e');
    R(ctx, 2, GY - BACK_DY, W - 4, 1, '#94d870');
    R(ctx, 5, GY, W - 10, 1, '#6fd055');
    R(ctx, 3, GY + 1, W - 6, 2, '#4caa3c');
    R(ctx, 4, GY + 3, W - 8, 4, '#8a5a36');
    R(ctx, 8, GY + 7, W - 16, 2, '#6e4529');
    R(ctx, 16, GY + 9, W - 32, 1, '#5a381f');
    for (const x of TUFTS) { R(ctx, x, GY - 1, 1, 1, '#6fd055'); R(ctx, x + 2, GY - 2, 1, 2, '#5cc048'); }
    R(ctx, Math.round(60 * WIDE), GY + 4, 2, 1, '#a57449');
    R(ctx, Math.round(W / 2), GY + 5, 3, 1, '#a57449');
    R(ctx, Math.round(260 * WIDE), GY + 4, 2, 1, '#a57449');
  }

  // vỉa hè phố: hàng sau là sân lát đá, hàng trước vỉa hè gạch đỏ, dưới cùng lòng đường nhựa
  function drawPavement(g) {
    const top = GY - BACK_DY;
    R(ctx, 0, top, W, BACK_DY, g.plaza || '#d8cba9');
    R(ctx, 0, top, W, 1, g.plazaLt || '#e9dfc3');
    for (let x = 3; x < W; x += 9) R(ctx, x, top + 2, 1, BACK_DY - 2, g.plazaDk || '#c4b48f');
    R(ctx, 0, GY, W, 1, g.curbLt || '#d9d4ca');
    R(ctx, 0, GY + 1, W, 4, g.brick || '#b5533c');
    for (let r = 0; r < 2; r++)
      for (let x = (r ? 3 : 0); x < W; x += 6) R(ctx, x, GY + 1 + r * 2, 1, 2, g.brickDk || '#8e3d2c');
    R(ctx, 0, GY + 3, W, 1, g.brickDk || '#8e3d2c');
    R(ctx, 0, GY + 5, W, 1, g.curbDk || '#8d877c');
    R(ctx, 0, GY + 6, W, H - GY - 6, g.road || '#4a4d52');
    for (let x = 10; x < W; x += 24) R(ctx, x, GY + 8, 10, 1, g.mark || '#d9d4ca');
  }

  // dải cỏ hàng sau dùng chung cho nền làng / ruộng / sông
  function backGrass(c, lt) {
    const top = GY - BACK_DY;
    R(ctx, 0, top, W, BACK_DY, c);
    R(ctx, 0, top, W, 1, lt);
    for (const x of TUFTS) R(ctx, x + 5, top + 2, 1, 1, lt);
  }

  // đường làng lát gạch nghiêng, hai bên cỏ
  function drawVillageRoad(g) {
    const grass = g.grass || '#6fc05a';
    backGrass(grass, '#94d870');
    R(ctx, 0, GY, W, 1, g.pathDk || '#8e3d2c');
    R(ctx, 0, GY + 1, W, 4, g.path || '#b5523b');
    for (let x = 0; x < W; x += 4) {
      R(ctx, x, GY + 1 + ((x / 4) % 2), 2, 1, g.pathDk || '#8e3d2c');
      R(ctx, x + 2, GY + 3 + ((x / 4) % 2), 1, 1, g.pathDk || '#8e3d2c');
    }
    R(ctx, 0, GY + 5, W, 1, '#94d870');
    R(ctx, 0, GY + 6, W, H - GY - 6, grass);
    R(ctx, 0, H - 2, W, 2, '#4f9a40');
    for (const x of TUFTS) { R(ctx, x, GY + 7, 1, 1, '#94d870'); R(ctx, x + 6, GY + 8, 1, 1, '#ffd84a'); }
  }

  // bờ đê đất + ruộng lúa có hàng mạ và nước loáng
  function drawPaddy(g) {
    backGrass('#74c25c', '#9ad874');
    R(ctx, 0, GY, W, 3, g.dike || '#b8a27e');
    R(ctx, 0, GY, W, 1, '#cdb894');
    R(ctx, 0, GY + 3, W, 1, '#8c7859');
    R(ctx, 0, GY + 4, W, H - GY - 4, g.water || '#6aa36a');
    for (let r = 0; r < 3; r++)
      for (let x = (r % 2) * 3; x < W; x += 6) R(ctx, x, GY + 5 + r * 2, 1, 2, r ? '#9bd36e' : '#b6e384');
    for (let x = 11; x < W; x += 37) R(ctx, x, GY + 8, 4, 1, '#a9d6d0');
  }

  // bờ cỏ kè đá + mặt sông gợn sóng (Tràng An, miền Tây...)
  function drawRiver(g) {
    backGrass('#70c25b', '#96d872');
    R(ctx, 0, GY, W, 2, '#6fc05a');
    R(ctx, 0, GY, W, 1, '#94d870');
    for (let x = 0; x < W; x += 7) R(ctx, x, GY + 2, 6, 2, (x / 7) % 2 ? '#9a9488' : '#aea898');
    R(ctx, 0, GY + 4, W, H - GY - 4, g.water || '#3f8fa0');
    const sh = Math.floor(performance.now() / 400) % 8;
    for (let r = 0; r < 3; r++)
      for (let x = (r * 13 + sh) % 24; x < W; x += 24) R(ctx, x, GY + 5 + r * 2, 5, 1, g.ripple || '#7cc3cf');
  }

  // bãi biển (Nha Trang, Mũi Né...): cát cả hai hàng, mép sóng bọt trắng, biển gợn ở dưới cùng
  function drawBeach(g) {
    const sand = g.sand || '#ecdcae', lt = g.sandLt || '#f6ead0', dk = g.sandDk || '#d6c08d';
    const top = GY - BACK_DY;
    R(ctx, 0, top, W, GY + 5 - top, sand);
    R(ctx, 0, top, W, 1, lt);
    for (const x of TUFTS) { R(ctx, x + 5, top + 2, 2, 1, dk); R(ctx, x + 1, GY + 2, 1, 1, dk); R(ctx, x + 9, GY + 3, 2, 1, lt); }
    const sh = Math.floor(performance.now() / 500) % 6;
    R(ctx, 0, GY + 5, W, H - GY - 5, g.water || '#36b3c4');
    for (let x = -sh; x < W; x += 6) R(ctx, x, GY + 5 + ((x + sh) % 12 ? 0 : 1), 4, 1, g.foam || '#d9f4f4');
    for (let r = 0; r < 2; r++)
      for (let x = (r * 11 + sh * 2) % 22; x < W; x += 22) R(ctx, x, GY + 8 + r * 2, 5, 1, g.foam || '#d9f4f4');
  }

  function drawScaffold(cx, h, base) {
    const c = '#b07a45';
    R(ctx, cx - 14, base - h - 2, 1, h + 2, c);
    R(ctx, cx + 13, base - h - 2, 1, h + 2, c);
    for (let y = base - 6; y > base - h - 2; y -= 7) R(ctx, cx - 14, y, 28, 1, c);
  }

  function render(now) {
    const t = now / 1000;
    const d = new Date();
    const hr = d.getHours();
    const env = { night: hr >= 18 || hr < 6, date: d, seed: 1, blink: Math.floor(t) % 2 === 0 };
    ctx.clearRect(0, 0, W, H);
    drawGround();
    if (rt.train) drawTrain(ctx, now);
    else drawVillage(ctx, now, t, env);

    if (env.night) {
      ctx.globalCompositeOperation = 'source-atop';
      ctx.fillStyle = 'rgba(25, 35, 90, 0.22)';
      ctx.fillRect(0, 0, W, H);
      ctx.globalCompositeOperation = 'source-over';
    }
    drawParticles();
  }

  function drawVillage(ctx, now, t, env) {
    const site = currentSite();
    const frac = Math.min(1, S.progress / cost());
    if (viewProv()) ART.drawBackdrop(ctx, viewProv(), GY - BACK_DY + 1);
    drawRainbow(now);

    for (const row of ['back', 'front']) {
      for (const b of viewBuildings()) {
        if (SLOT_POS[b.slot].row !== row) continue;
        const def = BUILDINGS[b.type];
        const cx = slotX(b.slot), base = slotBase(b.slot);
        if (site.ref === b && site.kind === 'replace') { ctx.globalAlpha = 0.35; def.draw(ctx, cx, base, b.lvl, env); ctx.globalAlpha = 1; continue; }
        if (site.ref === b && site.kind === 'upgrade' && def.ownLevels) {
          ctx.globalAlpha = 0.18; def.draw(ctx, cx, base, b.lvl + 1, env); ctx.globalAlpha = 1;
        }
        def.draw(ctx, cx, base, b.lvl, env);
        drawLevelMarks(ctx, def, cx, base, b.lvl, t);
      }
      if (!viewing() && site.slot != null && SLOT_POS[site.slot].row === row) drawSite(ctx, site, frac, env);
    }

    drawSeason(t, env);
    for (const dcr of S.decor) DECOR[dcr.id](ctx, dcr.x, GY, t, env);
    S.chests.forEach((c) => drawChest(ctx, c.x, GY, t + c.x, c.rare));
    for (const p of rt.pets) PETS[p.id](ctx, Math.round(p.x), GY, p.dir, t);
    for (const n of rt.npcs) {
      const moving = n.walk && Math.abs(n.x - n.target) >= 0.5;
      const lift = moving ? Math.floor(t * 6 + n.phase) % 2 : (Math.floor(t * 1.5 + n.phase) % 4 === 0 ? 1 : 0);
      ART.drawNpc(ctx, n.key, Math.round(n.x), GY, n.dir, lift);
    }
    drawGuest(t);
    drawLion(t);
    for (const v of rt.vill)
      drawVillager(ctx, { x: v.x, dir: v.dir, shirt: v.ref.shirt, hair: v.ref.hair, skin: v.ref.skin, hat: v.ref.hat, state: v.state, phase: v.phase, swing: v.swing }, GY, t);
    drawStalls(t); // gian chợ ở mép đường, gần mắt nhất
  }

  function drawSite(ctx, site, frac, env) {
    const def = BUILDINGS[site.type];
    const cx = slotX(site.slot), base = slotBase(site.slot);
    const h = def.h(site.lvl);
    if (site.kind !== 'upgrade') {
      ctx.globalAlpha = 0.16; def.draw(ctx, cx, base, 1, env); ctx.globalAlpha = 1;
      const vis = Math.ceil(h * frac);
      if (vis > 0) {
        ctx.save(); ctx.beginPath(); ctx.rect(cx - 24, base - vis, 48, vis + 1); ctx.clip();
        def.draw(ctx, cx, base, 1, env); ctx.restore();
      }
    }
    drawScaffold(cx, h, base);
    R(ctx, cx - 10, base - h - 7, 20, 2, 'rgba(0,0,0,0.5)');
    R(ctx, cx - 10, base - h - 7, Math.round(20 * frac), 2, '#ffd84a');
  }

  // ---------------- TRANG TRÍ THEO MÙA (vẽ bằng code, chỉ runtime; không đổi save ngoài `seasonSeen`) ----------------
  // App không tính lịch âm → tra bảng ngày DƯƠNG của mùng 1 Tết và rằm tháng 8 (giờ Việt Nam). Hết bảng thì thêm năm.
  const TET_DAY = { 2026: '02-17', 2027: '02-06', 2028: '01-26', 2029: '02-13', 2030: '02-02', 2031: '01-23', 2032: '02-11', 2033: '01-31', 2034: '02-19', 2035: '02-08' };
  const RAM_T8 = { 2026: '09-25', 2027: '09-15', 2028: '10-03', 2029: '09-22', 2030: '09-12', 2031: '10-01', 2032: '09-19', 2033: '09-08', 2034: '09-27', 2035: '09-16' };
  const NORTH = new Set(['db', 'tb', 'dbsh']); // miền chơi đào; Bắc Trung Bộ: Thanh Hoá, Nghệ An, Hà Tĩnh chơi đào, Quảng Bình trở vào chơi mai
  const NORTH_BTB = new Set(['thanh-hoa', 'nghe-an', 'ha-tinh']);
  const SEASON_NAME = { tet: 'Tết Nguyên đán', trungthu: 'Tết Trung thu', le: 'Ngày lễ' };
  function seasonOf(d) {
    const y = d.getFullYear(), md = (d.getMonth() + 1) * 100 + d.getDate();
    // số ngày CÒN LẠI tới ngày lễ (âm = đã qua)
    const left = (mmdd) => (mmdd ? Math.round((new Date(y, +mmdd.slice(0, 2) - 1, +mmdd.slice(3)) - new Date(y, d.getMonth(), d.getDate())) / 864e5) : 99);
    const t = left(TET_DAY[y]);
    if (t <= 10 && t >= -7) return { id: 'tet', fw: t <= 1 && t >= -2 }; // 23 tháng Chạp → mùng 8; pháo hoa giao thừa → mùng 3
    if (md === 430 || md === 501) return { id: 'le', what: '30/4', fw: md === 430 };
    if (md >= 901 && md <= 903) return { id: 'le', what: '2/9', fw: md === 902 };
    const m = left(RAM_T8[y]);
    if (m <= 7 && m >= -1) return { id: 'trungthu' };
    return null;
  }
  const seasonCache = { day: '', v: null };
  function season() {
    if (rt.seasonForce !== undefined) return rt.seasonForce;
    const day = today();
    if (seasonCache.day !== day) { seasonCache.day = day; seasonCache.v = seasonOf(new Date()); }
    return seasonCache.v;
  }
  // thử: setSeason('tet' | 'trungthu' | 'le' | 'none'); setSeason() = theo lịch thật
  function setSeason(id) {
    rt.seasonForce = id === undefined ? undefined : SEASON_NAME[id] ? { id, what: '2/9', fw: id !== 'trungthu', test: true } : null;
    rt.particles = rt.particles.filter((q) => q.type !== 'petal' && q.type !== 'fw');
  }
  const isNorth = () => { const pv = PV.BY_ID[viewProv() || S.journey.cur]; return !!pv && (NORTH.has(pv.region) || NORTH_BTB.has(pv.id)); };
  function seasonLines(sn) {
    if (sn.id === 'tet') return ['Chúc mừng năm mới!', 'Năm mới gõ phím ra tiền nha!', isNorth() ? 'Nhà mình gói bánh chưng chưa?' : 'Nhà mình gói bánh tét chưa?', isNorth() ? 'Đào năm nay nở đẹp ghê!' : 'Mai năm nay nở đúng mùng Một!', 'Lì xì đâu, lì xì đâu?'];
    if (sn.id === 'trungthu') return ['Rước đèn ông sao thôi!', 'Bánh trung thu nhân gì ngon nhất?', 'Trăng rằm tháng Tám sáng quá!', 'Tối nay phá cỗ nha!'];
    return sn.what === '30/4' ? ['Mừng ngày thống nhất 30/4!', 'Nghỉ lễ rồi mà vẫn gõ hả?', 'Cờ treo khắp làng rồi!'] : ['Mừng Quốc khánh 2/9!', 'Nghỉ lễ rồi mà vẫn gõ hả?', 'Cờ treo khắp làng rồi!'];
  }
  // cọc treo đồ: 4 khe giữa các ô hàng trước
  const POLE_X = [1, 4, 7, 10].map((i) => Math.round((slotX(i) + slotX(i + 1)) / 2));
  const FW_C = ['#ff5a5a', '#ffd84a', '#7ee081', '#6fc3ff', '#ff9ec0', '#ffffff'];
  // far = pháo mùa lễ bắn suốt đêm: tiếng nhỏ như ở xa
  function firework(far) {
    SFX.play('firework', far);
    const x = rand(30, W - 30), y = rand(5, 20), c = pick(FW_C);
    for (let i = 0; i < 22; i++) {
      const a = (i / 22) * Math.PI * 2, sp = rand(16, 32);
      rt.particles.push({ type: 'fw', x, y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp * 0.8, g: 20, drag: 1.6, life: rand(0.7, 1.1), max: 1.1, c: i % 5 ? c : '#ffffff' });
    }
  }
  function updateSeason(dt) {
    const sn = season();
    if (!sn || rt.train || rt.mini) return;
    if (!sn.test && S.journey.cur) {
      const key = sn.id + (sn.what || '') + '-' + new Date().getFullYear();
      if (S.seasonSeen !== key) {
        S.seasonSeen = key; dirty = true;
        const sub = sn.id === 'tet' ? `Làng đã bày ${isNorth() ? 'đào' : 'mai'} và treo đèn lồng đỏ`
          : sn.id === 'trungthu' ? 'Làng treo đèn ông sao, tối có trăng rằm' : `Làng treo cờ mừng ${sn.what}`;
        SFX.play('chime');
        toast({ title: sn.id === 'le' ? `Mừng ngày lễ ${sn.what}!` : `${SEASON_NAME[sn.id]} tới rồi!`, sub, color: '#e8b04a' });
      }
    }
    if (sn.id === 'tet') {
      rt.petalAcc = (rt.petalAcc || 0) + dt * 4;
      const cs = isNorth() ? ['#ff9ec0', '#ffd0e0', '#ff7fae'] : ['#ffd84a', '#fff0a0', '#f5b82e'];
      while (rt.petalAcc >= 1) {
        rt.petalAcc -= 1;
        rt.particles.push({ type: 'petal', x: rand(0, W + 20), y: -4, vx: rand(-7, 1), vy: rand(7, 13), g: 0, life: 7, max: 3, c: pick(cs) });
      }
    }
    const hr = new Date().getHours();
    if (sn.fw && (sn.test || hr >= 18 || hr < 6)) {
      rt.fwNext = (rt.fwNext == null ? 1 : rt.fwNext) - dt;
      if (rt.fwNext <= 0) {
        rt.fwNext = rand(2.5, 6);
        firework(true);
      }
    }
  }
  function drawLantern(x, y, body, lt, sway) {
    R(ctx, x, y, 1, 2, '#3a2a1a');                       // dây
    R(ctx, x - 1, y + 2, 3, 1, '#ffd84a');               // nắp
    R(ctx, x - 1, y + 3, 3, 3, body); R(ctx, x - 1, y + 3, 1, 3, lt);
    R(ctx, x - 1, y + 6, 3, 1, '#ffd84a');
    R(ctx, x + sway, y + 7, 1, 2, '#ffd84a');            // tua
  }
  // chậu đào (hồng) / mai (vàng) cao ~16 px
  const BLOSSOM = [[-4, -9], [-3, -11], [-2, -13], [-1, -10], [0, -15], [1, -12], [2, -14], [3, -10], [4, -12], [-5, -12], [5, -9], [0, -11], [-2, -8], [3, -7], [1, -16], [-3, -14]];
  function drawBlossomTree(x, north) {
    const a = north ? '#ff9ec0' : '#ffd84a', b = north ? '#ffd0e0' : '#fff0a0';
    R(ctx, x - 3, GY - 4, 7, 4, '#b5523b'); R(ctx, x - 4, GY - 4, 9, 1, '#d77a5c'); R(ctx, x - 3, GY - 1, 7, 1, '#8e3d2c');
    R(ctx, x, GY - 10, 1, 6, '#5a3a22');
    for (const [dx, dy] of [[-1, -9], [-2, -10], [-3, -11], [1, -10], [2, -11], [3, -12], [0, -12], [0, -13], [-1, -13], [1, -14]]) R(ctx, x + dx, GY + dy + 1, 1, 1, '#5a3a22');
    BLOSSOM.forEach(([dx, dy], i) => R(ctx, x + dx, GY + dy, 1, 1, i % 3 ? a : b));
  }
  const STAR = ['...#...', '..###..', '#######', '.#####.', '..###..', '.##.##.', '##...##'];
  function drawSeason(t, env) {
    const sn = season();
    if (!sn) return;
    const sway = Math.floor(t * 1.5) % 2 ? 0 : -1;
    if (sn.id === 'tet') {
      const north = isNorth();
      drawBlossomTree(7, north); drawBlossomTree(W - 8, north);
      for (const x of POLE_X) {
        R(ctx, x, GY - 17, 1, 17, '#6b4a2b'); R(ctx, x - 3, GY - 17, 7, 1, '#6b4a2b');
        drawLantern(x - 3, GY - 16, '#d8322b', '#ff7a6a', sway);
        drawLantern(x + 3, GY - 16, '#d8322b', '#ff7a6a', sway ? 0 : 1);
      }
    } else if (sn.id === 'trungthu') {
      const cols = [['#e8452f', '#ff8a6a'], ['#3fae6a', '#8fe0a8'], ['#3f8fd8', '#9ed4ff'], ['#e86aa8', '#ffb0d4']];
      POLE_X.forEach((x, i) => {
        R(ctx, x, GY - 18, 1, 18, '#6b4a2b'); R(ctx, x - 3, GY - 18, 7, 1, '#6b4a2b');
        // đèn ông sao bên trái, đèn lồng màu bên phải
        const sx = x - 6, sy = GY - 15 + (sway ? 0 : 1);
        R(ctx, x - 3, GY - 17, 1, sy - (GY - 17), '#3a2a1a');
        STAR.forEach((row, ry) => [...row].forEach((ch, rx) => { if (ch === '#') R(ctx, sx + rx, sy + ry, 1, 1, '#ffd84a'); }));
        R(ctx, sx + 3, sy + 3, 1, 1, '#e8452f');
        if (env.night && env.blink) { ctx.globalAlpha = 0.35; R(ctx, sx - 1, sy - 1, 9, 9, '#fff3b0'); ctx.globalAlpha = 1; }
        const c = cols[i % cols.length];
        drawLantern(x + 3, GY - 17, c[0], c[1], sway);
      });
      if (env.night) {
        const mx = W - 24, my = 4;
        [3, 5, 7, 7, 7, 5, 3].forEach((w, r) => R(ctx, mx + (7 - w) / 2, my + r, w, 1, '#fff3b0'));
        R(ctx, mx + 2, my + 2, 2, 1, '#e6d48a'); R(ctx, mx + 4, my + 4, 1, 1, '#e6d48a');
      }
    } else {
      const wave = Math.floor(t * 3) % 2;
      for (const x of POLE_X) {
        R(ctx, x, GY - 20, 1, 20, '#c9c9c9'); R(ctx, x, GY - 21, 1, 1, '#ffd84a');
        R(ctx, x + 1, GY - 20, 4, 5, '#da251d'); R(ctx, x + 5, GY - 20 + wave, 4, 5, '#da251d');
        R(ctx, x + 4, GY - 19 + (wave ? 0 : 0), 1, 3, '#ffd84a'); R(ctx, x + 3, GY - 18, 3, 1, '#ffd84a');
      }
    }
  }

  // ---------------- SỰ KIỆN BẤT NGỜ (chỉ runtime: mưa → cầu vồng, pháo hoa mừng mốc, khách phương xa) ----------------
  // Mục đích: làng không ngày nào giống ngày nào, có khoảnh khắc đáng chụp. Giờ hẹn tính bằng performance.now().
  const EV = { rainUntil: 0, rainbowUntil: 0, nextRain: 0, nextGuest: 0, guest: null, fwLeft: 0, fwWait: 0, rainAcc: 0 };
  const MIN = 60000;
  const RAIN_LINES = ['Mưa rồi, mát quá!', 'Ai phơi đồ thì cất nha!', 'Mưa thế này lúa tốt lắm.', 'Nghe mưa gõ phím cho vui tai.'];
  const KEY_MILE = 8000; // cứ 8.000 phím bắn pháo hoa một lần
  const raining = () => performance.now() < EV.rainUntil;
  function celebrate(n) { EV.fwLeft += n; }
  function startRain(now, secs) {
    EV.rainUntil = now + (secs || rand(90, 180)) * 1000;
    EV.rainbowUntil = 0;
    const awake = rt.vill.filter((v) => v.state !== 'sleep');
    if (awake.length) say(pick(awake), 'Mưa rồi!', 3500);
  }
  function startRainbow(now) {
    EV.rainbowUntil = now + 75000;
    SFX.play('rainbow');
    toast({ title: 'Cầu vồng sau mưa', sub: 'Bấm tên tỉnh, chọn Hộ chiếu để chụp lúc này cho đẹp', color: '#6fc3ff' });
  }
  function startGuest() {
    const J = S.journey;
    const pool = PV.LIST.filter((q) => q.id !== J.cur && ART.npcList(q.id).some((n) => n.walk));
    if (!pool.length) return false;
    const pv = pick(pool), n = pick(ART.npcList(pv.id).filter((q) => q.walk));
    const [w, h] = ART.npcSize(n.key);
    SFX.play('guest');
    EV.guest = { ...n, w, h, x: -w, dir: 1, phase: rand(0, 10), guest: true, gift: true, prov: pv.name, stopUntil: 0 };
    toast({ title: 'Khách phương xa ghé làng', sub: `${n.name} từ ${pv.name} · bấm vào để nhận quà`, color: '#e8b04a' });
    return true;
  }
  function clickGuest(g) {
    g.stopUntil = performance.now() + 4000; // đứng lại nói chuyện
    if (g.gift) {
      g.gift = false;
      const before = S.chests.length;
      spawnChest(true);
      say(g, S.chests.length > before ? `Mình từ ${g.prov} tới, tặng làng chiếc rương!` : `Mình từ ${g.prov} tới chơi, làng đẹp quá!`, 4000);
      burst(g.x, GY - g.h, 14, ['#ffd84a', '#fff3b0', '#ffffff'], 'confetti');
    } else {
      g.line = ((g.line == null ? -1 : g.line) + 1) % g.lines.length;
      say(g, g.lines[g.line], 3500);
    }
  }
  function updateEvents(dt, now) {
    SFX.setRain(!rt.mini && !rt.train && now < EV.rainUntil); // tiếng mưa theo trận mưa
    const hr = new Date().getHours();
    MUSIC.setMood({ night: hr >= 20 || hr < 6, rain: now < EV.rainUntil }); // nhạc chậm lại ban đêm, mờ khi mưa
    if (rt.mini) return;
    // pháo hoa mừng (xong tỉnh, đạt mốc phím): bắn lần lượt, cách nhau chưa tới 1 giây
    if (EV.fwLeft > 0 && !rt.train) {
      EV.fwWait -= dt;
      if (EV.fwWait <= 0) { EV.fwWait = rand(0.35, 0.9); EV.fwLeft--; firework(); }
    }
    if (!S.journey.cur) return;
    checkMarket();
    updateLion(dt, now);
    // mưa: 25-60 phút một trận, kéo 1,5-3 phút; tạnh mà còn sáng trời thì có cầu vồng
    if (!EV.nextRain) EV.nextRain = now + rand(25, 60) * MIN;
    if (now > EV.nextRain && !rt.train) { EV.nextRain = now + rand(25, 60) * MIN; startRain(now); }
    if (EV.rainUntil) {
      if (now < EV.rainUntil) {
        if (!rt.train) {
          EV.rainAcc += dt * 70;
          while (EV.rainAcc >= 1) {
            EV.rainAcc -= 1;
            rt.particles.push({ type: 'rain', x: rand(0, W + 14), y: -4, vx: -26, vy: rand(140, 170), g: 0, life: 0.6, max: 0.6, c: '#9ed4ff' });
          }
        }
      } else {
        EV.rainUntil = 0;
        const hr = new Date().getHours();
        if (hr >= 6 && hr < 18 && !rt.train) startRainbow(now);
      }
    }
    // khách phương xa: 15-40 phút một người, đi ngang làng từ trái sang phải
    if (!EV.nextGuest) EV.nextGuest = now + rand(15, 40) * MIN;
    if (now > EV.nextGuest && !EV.guest && !rt.train && !viewing()) { EV.nextGuest = now + rand(15, 40) * MIN; startGuest(); }
    const g = EV.guest;
    if (g && !rt.train) {
      if (now > g.stopUntil) g.x += 7 * dt;
      if (g.x > W + g.w) {
        rt.bubbles = rt.bubbles.filter((b) => { if (b.v === g) { b.el.remove(); return false; } return true; });
        EV.guest = null;
      }
    }
  }
  // ---------------- CHỢ PHIÊN + ĐOÀN LÂN (người dùng 19/11/2026) ----------------
  // Họp 5 ngày một lần (đếm từ 1/1/2026), cả ngày. 3 gian vẽ bằng code ở mép trước làng: đổi đồ trùng lấy rương quý,
  // ông đồ cho chữ lấy may, đặt hàng đặc sản (gõ đủ phím là hàng về). Đoàn lân đi ngang một lần mỗi phiên (mùa Tết thêm).
  const MARKET_EVERY = 5, MARKET_TRADES = 3, TRADE_COST = 3, CHU_BONUS = 100;
  const dayNum = (s) => { const [y, m, d] = s.split('-').map(Number); return Math.round((Date.UTC(y, m - 1, d) - Date.UTC(2026, 0, 1)) / 86400000); };
  const isMarketDay = (s) => ((dayNum(s) % MARKET_EVERY) + MARKET_EVERY) % MARKET_EVERY === 0;
  const nextMarket = (s) => { let d = addDays(s, 1); while (!isMarketDay(d)) d = addDays(d, 1); return d; };
  const marketOpen = () => !!S.journey.cur && (rt.marketTest || isMarketDay(S.day)) && !rt.train && !viewing();
  const STALLS = [
    { id: 'doi', x: Math.round(W * 0.3), name: 'Gian đổi đồ cũ', aw: ['#3b6fd1', '#f4ead2'], goods: ['#c0392b', '#f1c40f', '#27ae60', '#8e44ad'], shirt: '#2e86de' },
    { id: 'ongdo', x: Math.round(W * 0.5), name: 'Ông đồ cho chữ' },
    { id: 'dacsan', x: Math.round(W * 0.7), name: 'Gian đặc sản', aw: ['#c0392b', '#f4ead2'], goods: ['#e67e22', '#27ae60', '#f6d365', '#6d4c41'], shirt: '#e84393' },
    { id: 'hoa', x: Math.round(W * 0.9), name: 'Hàng hoa', deco: true }, // chỉ trang trí, chỉ có khi đã có hình Codex
  ];
  const CHU = [['Phúc', 'may mắn, hạnh phúc'], ['Lộc', 'tài lộc dồi dào'], ['Thọ', 'sống lâu, khoẻ mạnh'], ['An', 'bình an'],
    ['Tâm', 'tấm lòng tốt'], ['Nhẫn', 'nhẫn một chút, mọi việc êm'], ['Chí', 'ý chí bền bỉ'], ['Đức', 'sống có đức'],
    ['Nghĩa', 'trọng tình nghĩa'], ['Hiếu', 'hiếu thảo'], ['Trí', 'sáng dạ, sáng suốt'], ['Tín', 'giữ chữ tín'],
    ['Kiên', 'kiên trì gõ tiếp'], ['Hoà', 'gia đình hoà thuận'], ['Vui', 'vui vẻ mỗi ngày'], ['Nhàn', 'làm xong việc sớm']];
  const dupeCount = () => Object.entries(S.inventory).reduce((a, [id, n]) => a + (ITEM[id] ? Math.max(0, n - 1) : 0), 0);
  // món đặc sản để đặt: kỷ vật CHƯA có, tối đa bậc Huyền thoại (Thần thoại / Độc nhất chỉ có trong rương),
  // ưu tiên tỉnh đang xây → cùng vùng → bất kỳ
  function pickOrder() {
    const reg = (PV.BY_ID[S.journey.cur] || {}).region;
    const kv = ITEMS.filter((i) => i.kind === 'kyvat' && i.r <= 3 && !S.inventory[i.id]);
    const pool = [kv.filter((i) => i.prov === S.journey.cur), kv.filter((i) => PV.BY_ID[i.prov] && PV.BY_ID[i.prov].region === reg), kv]
      .find((a) => a.length);
    return pool ? pick(pool) : null;
  }
  const ORDER_NEED = [600, 1200, 2000, 3200]; // số phím phải gõ để hàng về, theo bậc
  const orderNeed = (item) => ORDER_NEED[Math.min(item.r, 3)];
  function checkMarket() {
    if (!marketOpen()) return;
    if (S.market.day === S.day) { if (!rt.chestsMoved) { rt.chestsMoved = true; moveChests(); } return; } // mở lại app giữa phiên
    const dn = dayNum(S.day);
    if (Number.isFinite(S.market.maxDay) && dn <= S.market.maxDay && !rt.marketTest) return; // đổi giờ máy lùi: không họp lại phiên cũ
    const offer = pickOrder();
    S.market = { day: S.day, maxDay: dn, trades: 0, ordered: false, chu: null, lion: false, offer: offer ? offer.id : null };
    EV.nextLion = 0;
    moveChests();
    dirty = true;
    SFX.play('chime');
    toast({ title: `Phiên chợ ${provName(S.journey.cur)} họp rồi!`, sub: 'Bấm vào các gian hàng · chợ họp 5 ngày một lần', color: '#e8b04a' });
    const awake = rt.vill.filter((v) => v.state !== 'sleep');
    if (awake.length) say(pick(awake), 'Đi chợ phiên thôi!', 3500);
  }
  function tradeDupes() {
    const M = S.market;
    if (M.trades >= MARKET_TRADES || dupeCount() < TRADE_COST) return;
    if (S.chests.length >= 6) { toast({ title: 'Làng đầy rương rồi', sub: 'Mở bớt rương rồi quay lại đổi nhé', color: '#b8c4b0' }); return; }
    const given = [];
    for (let k = 0; k < TRADE_COST; k++) { // đưa món trùng bậc thấp nhất trước
      const id = Object.keys(S.inventory).filter((i) => S.inventory[i] > 1 && ITEM[i])
        .sort((a, b) => ITEM[a].r - ITEM[b].r || S.inventory[b] - S.inventory[a])[0];
      S.inventory[id]--;
      given.push(ITEM[id].name);
    }
    M.trades++;
    spawnChest(true, true);
    SFX.play('chest', 2);
    burst(STALLS[0].x, GY - 8, 16, ['#4aa3ff', '#ffffff', '#ffd84a'], 'spark');
    toast({ title: 'Đổi được một rương quý!', sub: `Đã đưa: ${[...new Set(given)].join(', ')}`, color: '#4aa3ff' });
    dirty = true;
  }
  function askChu() {
    const M = S.market;
    if (M.chu) return;
    const [w, mean] = pick(CHU);
    M.chu = w;
    S.progress += CHU_BONUS;
    for (let g = 0; canBuild() && S.progress >= cost() && g < 5; g++) completeBuild();
    if (!canBuild()) S.progress = Math.min(S.progress, MAX_CARRY);
    SFX.play('chime');
    burst(STALLS[1].x, GY - 8, 14, ['#d63031', '#ffd84a', '#ffffff'], 'confetti');
    toast({ title: `Ông đồ cho chữ "${w}"`, sub: `${mean} · +${CHU_BONUS} tiến độ xây`, color: '#d63031' });
    dirty = true;
    updateHud();
  }
  function placeOrder() {
    const M = S.market, item = ITEM[M.offer];
    if (S.order || M.ordered || !item || S.inventory[item.id]) return;
    S.order = { id: item.id, need: orderNeed(item), got: 0 };
    M.ordered = true;
    toast({ title: `Đã đặt ${item.name}`, sub: `Gõ ${fmt(S.order.need)} phím là hàng về`, color: RARITY[item.r].color, icon: (c) => iconItem(c, item, false) });
    dirty = true;
  }
  function orderProgress(n) {
    const o = S.order;
    o.got += n;
    if (o.got < o.need) return;
    S.order = null;
    const item = ITEM[o.id];
    if (!item) return;
    const had = S.inventory[item.id] || 0;
    S.inventory[item.id] = had + 1;
    if (!had) bumpDay('n');
    if (had) S.progress += DUPE_BONUS;
    chestFx(marketOpen() ? STALLS[2].x : W / 2, item.r, RARITY[item.r].color);
    SFX.play('chest', item.r);
    toast({ title: item.name, rarity: item.r, sub: had ? `Hàng đặt đã về · trùng, +${DUPE_BONUS} tiến độ` : 'Hàng đặt ở chợ phiên đã về!', color: RARITY[item.r].color, icon: (c) => iconItem(c, item, false) });
  }
  function openMarket() {
    if (!marketOpen()) return;
    checkMarket();
    const M = S.market;
    const nm = nextMarket(S.day).split('-').reverse().slice(0, 2).join('/');
    const body = travelPanel(`Phiên chợ ${provName(S.journey.cur)}`, `Họp 5 ngày một lần · phiên sau ngày ${nm}`, true);
    body.className = 'stations market';
    const card = (col, lines, ok, fn) => {
      const b = document.createElement('button');
      b.className = 'station' + (ok ? '' : ' dis');
      b.style.setProperty('--sc', col);
      b.innerHTML = '<div class="snm"></div><div class="srg"></div><div class="smk"></div><div class="skm"></div>';
      ['.snm', '.srg', '.smk', '.skm'].forEach((q, i) => { b.querySelector(q).textContent = lines[i]; });
      if (ok) b.addEventListener('click', () => { fn(); openMarket(); });
      body.appendChild(b);
    };
    const dup = dupeCount(), left = MARKET_TRADES - M.trades;
    card('#3b6fd1', ['Đổi đồ cũ', `Món trùng đang có: ${dup}`, `${TRADE_COST} món trùng đổi 1 rương quý`,
      left <= 0 ? 'Hết lượt đổi phiên này' : dup < TRADE_COST ? `Cần thêm ${TRADE_COST - dup} món trùng` : `Bấm để đổi · còn ${left} lượt`],
    left > 0 && dup >= TRADE_COST, tradeDupes);
    const chu = M.chu && CHU.find((c) => c[0] === M.chu);
    card('#d63031', chu ? [`Chữ "${chu[0]}"`, chu[1], 'Treo chữ lấy may cả phiên', 'Đã xin chữ phiên này']
      : ['Ông đồ cho chữ', 'Xin một chữ lấy may', `Được +${CHU_BONUS} tiến độ xây`, 'Bấm để xin chữ'], !chu, askChu);
    const o = S.order && ITEM[S.order.id], off = ITEM[M.offer];
    if (o) card('#e84393', [`Đã đặt: ${o.name}`, `${provName(o.prov)} · ${RARITY[o.r].name}`, `Đã gõ ${fmt(S.order.got)} / ${fmt(S.order.need)} phím`, 'Gõ đủ là hàng về'], false);
    else if (off && !S.inventory[off.id] && !M.ordered)
      card('#e84393', [`Đặc sản ${provName(off.prov)}`, `${off.name} · ${RARITY[off.r].name}`, `Gõ ${fmt(orderNeed(off))} phím là hàng về`, 'Bấm để đặt hàng'], true, placeOrder);
    else card('#e84393', ['Gian đặc sản', M.ordered ? 'Đã nhận hàng phiên này' : 'Đã có đủ đặc sản', 'Phiên sau ghé lại nhé', 'Hết hàng'], false);
  }
  // 3 gian ở mép đường phía trước (gần mắt nhất): vẽ SAU cư dân / rương / lân, vẽ ở độ phân giải 2x như sprite
  // (đơn vị = 1 điểm ảnh thật, khung 40×30, đáy = mép dưới canvas). Rương được dời khỏi chỗ đặt gian (moveChests).
  const px = (x, y, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(x / 2, y / 2, w / 2, h / 2); };
  const shade = (hex, k) => '#' + [1, 3, 5].map((i) => Math.round(parseInt(hex.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');
  // hình Codex (cho.js / cho.png, SINH bởi art-src/build_cho.py); chưa có thì vẽ bằng code bên dưới
  const CHO = window.CHO_ART || null;
  let choImg = null;
  if (CHO && CHO.img) { choImg = new Image(); choImg.src = CHO.img; }
  function stallSprite(s) {
    const f = CHO && choImg && choImg.complete && choImg.naturalWidth && CHO.frames['cho_' + s.id];
    if (!f) return false;
    const [fx, fy, fw, fh] = f;
    ctx.drawImage(choImg, fx, fy, fw, fh, Math.round(s.x - fw / 4), H - fh / 2, fw / 2, fh / 2);
    return true;
  }
  function drawStalls(t) {
    if (!marketOpen()) return;
    const T = H * 2 - 30;
    for (const s of STALLS) {
      if (stallSprite(s)) continue;
      if (s.deco) continue;
      const X = s.x * 2 - 20;
      if (s.id === 'ongdo') { drawOngDo(X, T, t); continue; }
      const [a, b] = s.aw, aD = shade(a, 0.72), bD = shade(b, 0.82), K = '#2b2118';
      // cột tre
      px(X + 2, T + 8, 2, 22, '#5e3b1f'); px(X + 3, T + 8, 1, 22, '#8a5a32');
      px(X + 36, T + 8, 2, 22, '#5e3b1f'); px(X + 36, T + 8, 1, 22, '#8a5a32');
      // mái vải sọc: viền, 8 sọc, mép tối, diềm răng cưa lay theo gió
      px(X, T, 40, 1, K);
      for (let i = 0; i < 8; i++) {
        const c = i % 2 ? b : a, cD = i % 2 ? bD : aD, x = X + i * 5;
        px(x, T + 1, 5, 5, c); px(x, T + 6, 5, 2, cD);
        const f = Math.floor(t * 2 + i * 0.7) % 4 === 0 ? 1 : 0;
        px(x + 1, T + 8, 3, 1 + f, cD); px(x + 2, T + 9 + f, 1, 1, cD);
      }
      px(X, T + 1, 1, 7, K); px(X + 39, T + 1, 1, 7, K);
      // đèn lồng nhỏ treo hai bên
      for (const lx of [X + 7, X + 31]) { px(lx, T + 9, 1, 2, K); px(lx - 1, T + 11, 3, 4, '#e74c3c'); px(lx - 1, T + 11, 3, 1, '#f1c40f'); px(lx, T + 15, 1, 1, '#f1c40f'); }
      // người bán đội nón lá, đứng sau quầy
      const sx = X + 20, bob = Math.floor(t * 1.5 + s.x) % 5 === 0 ? 1 : 0;
      px(sx - 1, T + 10 + bob, 2, 1, '#e8d49a'); px(sx - 3, T + 11 + bob, 6, 1, '#e8d49a'); px(sx - 5, T + 12 + bob, 10, 1, '#e8d49a');
      px(sx - 6, T + 13 + bob, 12, 1, '#c9b170');
      px(sx - 3, T + 14 + bob, 6, 3, '#f2c8a0'); px(sx - 2, T + 15 + bob, 1, 1, K); px(sx + 1, T + 15 + bob, 1, 1, K);
      px(sx - 4, T + 17, 8, 4, s.shirt); px(sx + 2, T + 17, 2, 4, shade(s.shirt, 0.75));
      // hàng hoá: 4 thúng (2 trái, 2 phải), mỗi thúng một màu, có điểm sáng
      [X + 4, X + 11, X + 23, X + 30].forEach((gx, i) => {
        const c = s.goods[i];
        px(gx + 1, T + 15, 4, 1, c); px(gx, T + 16, 6, 2, c); px(gx + 1, T + 15, 1, 1, '#fff3b0'); px(gx + 4, T + 17, 2, 1, shade(c, 0.7));
        px(gx, T + 18, 6, 3, '#a0703c'); px(gx, T + 19, 6, 1, '#7a5230'); px(gx - 1, T + 18, 8, 1, '#c08850');
      });
      // quầy gỗ: mặt sáng, thân 2 tấm ván, chân tối
      px(X + 1, T + 21, 38, 2, '#c08850'); px(X + 1, T + 23, 38, 6, '#8a5a32'); px(X + 1, T + 25, 38, 1, '#6b4426');
      px(X + 1, T + 23, 1, 6, '#5e3b1f'); px(X + 38, T + 23, 1, 6, '#5e3b1f'); px(X + 1, T + 29, 38, 1, '#4a2e17');
    }
  }
  // ông đồ áo the khăn xếp ngồi chiếu đỏ, giá tre treo câu đối, bàn thấp có giấy + nghiên mực
  function drawOngDo(X, T, t) {
    const K = '#2b2118', BAM = '#c9a35a', BAMD = '#9c7a3a';
    px(X + 2, T + 3, 2, 26, BAMD); px(X + 2, T + 3, 1, 26, BAM); // giá tre
    px(X + 2, T + 3, 22, 2, BAMD); px(X + 2, T + 3, 22, 1, BAM);
    for (const [cx, n] of [[X + 6, 0], [X + 13, 1]]) { // 2 câu đối đỏ, nét chữ đen
      px(cx, T + 5, 5, 1, '#e8b04a'); px(cx, T + 6, 5, 13, '#c0392b'); px(cx + 4, T + 6, 1, 13, '#962a20');
      for (let k = 0; k < 3; k++) { px(cx + 1, T + 8 + k * 4, 3, 1, K); px(cx + 2 - (k + n) % 2, T + 9 + k * 4, 1, 1, K); }
      px(cx, T + 19, 5, 1, '#e8b04a');
    }
    px(X, T + 27, 40, 3, '#a83228'); px(X, T + 27, 40, 1, '#d4483a'); px(X, T + 29, 40, 1, '#7a2019'); // chiếu đỏ
    px(X + 8, T + 21, 15, 2, '#6b4426'); px(X + 8, T + 21, 15, 1, '#8a5a32'); // bàn thấp
    px(X + 9, T + 23, 2, 4, '#4a2e17'); px(X + 20, T + 23, 2, 4, '#4a2e17');
    px(X + 10, T + 20, 8, 1, '#f4ead2'); px(X + 12, T + 20, 1, 1, K); px(X + 15, T + 20, 2, 1, K); // giấy đỏ đang viết
    px(X + 19, T + 19, 2, 2, K); // nghiên mực
    const ox = X + 29; // ông đồ
    px(ox - 3, T + 10, 7, 3, '#1c1c24'); px(ox - 3, T + 11, 7, 1, '#34343f'); // khăn xếp
    px(ox - 2, T + 13, 5, 4, '#f2c8a0'); px(ox - 1, T + 14, 1, 1, K); px(ox + 2, T + 14, 1, 1, K);
    px(ox - 1, T + 17, 3, 2, '#f4f4f4'); // râu bạc
    px(ox - 4, T + 18, 9, 9, '#2c3e6b'); px(ox + 3, T + 18, 2, 9, '#1f2c4d'); px(ox - 1, T + 18, 1, 9, '#3d5590'); // áo the
    px(ox - 6, T + 25, 13, 2, '#1f2c4d'); // vạt áo xoè khi ngồi
    const k = Math.floor(t * 2) % 2; // tay đưa bút lông qua lại
    px(ox - 9 - k, T + 20, 6, 2, '#2c3e6b'); px(ox - 10 - k, T + 20, 2, 2, '#f2c8a0');
    px(ox - 11 - k, T + 17, 1, 4, '#6b4426'); px(ox - 11 - k, T + 21, 1, 1, K);
  }
  // rương đang nằm chỗ đặt gian thì dời đi (gian che mất)
  const nearStall = (x) => STALLS.some((s) => Math.abs(s.x - x) < 15);
  function moveChests() {
    for (const c of S.chests) {
      if (!nearStall(c.x)) continue;
      for (let k = 0; k < 30; k++) {
        const x = Math.round(rand(14, W - 14));
        if (!nearStall(x) && S.chests.every((o) => o === c || Math.abs(o.x - x) > 14)) { c.x = x; break; }
      }
    }
  }
  const lionGift = () => { const sn = season(); return sn && sn.id === 'tet' ? 'lì xì' : 'quà'; };
  function startLion() {
    EV.lion = { x: -12, dir: 1, gift: true, stopUntil: 0, nextStop: rand(60, 140), beat: 0, n: 0 };
    toast({ title: 'Đoàn lân về làng!', sub: `Bấm vào lân để nhận ${lionGift()}`, color: '#e74c3c' });
  }
  function clickLion() {
    const L = EV.lion;
    L.stopUntil = performance.now() + 3000; // dừng lại múa
    if (!L.gift) return;
    const got = spawnChest(true, true);
    if (!got) { say(L, 'Làng nhiều rương quá, mở bớt rồi mình tặng!', 3500); return; }
    L.gift = false;
    burst(L.x, GY - 10, 22, ['#e74c3c', '#ffd84a', '#ffffff'], 'confetti');
    toast({ title: lionGift() === 'lì xì' ? 'Lì xì từ đoàn lân' : 'Quà của đoàn lân', sub: (got === true ? 'Một rương quý vừa rơi xuống làng' : 'Một rương quý được để dành') + ' · chúc làng phát tài!', color: '#e74c3c' });
    dirty = true;
  }
  function updateLion(dt, now) {
    if (marketOpen() && !S.market.lion) { // mỗi phiên một lần, 3-15 phút sau khi mở chợ
      if (!EV.nextLion) EV.nextLion = now + rand(3, 15) * MIN;
      if (now > EV.nextLion && !EV.lion) { S.market.lion = true; dirty = true; EV.nextLion = 0; startLion(); }
    }
    const sn = season(); // mùa Tết: 20-40 phút một lượt
    if (sn && sn.id === 'tet' && !EV.lion && !rt.train && !viewing()) {
      if (!EV.nextTetLion) EV.nextTetLion = now + rand(20, 40) * MIN;
      if (now > EV.nextTetLion) { EV.nextTetLion = 0; startLion(); }
    }
    const L = EV.lion;
    if (!L || rt.train || viewing()) return;
    const dancing = now < L.stopUntil;
    if (!dancing) {
      L.x += 9 * dt;
      if (L.x > L.nextStop) { L.stopUntil = now + 2500; L.nextStop = L.x + rand(80, 160); }
    }
    L.beat -= dt; // trống: tùng tùng tùng cắc, múa thì dồn nhanh
    if (L.beat <= 0 && L.x > -6 && L.x < W + 6) { L.beat = dancing ? 0.22 : 0.42; SFX.play('drum', L.n++ % 4 === 3); }
    if (L.x > W + 14) EV.lion = null;
  }
  function drawLion(t) {
    const L = EV.lion;
    if (!L || rt.train || viewing()) return;
    const dancing = performance.now() < L.stopUntil;
    const hop = dancing ? (Math.floor(t * 8) % 2) * 2 : Math.floor(t * 6) % 2;
    PETS.lan(ctx, Math.round(L.x), GY - hop, L.dir, t);
    if (L.gift) {
      const y = GY - 22 + (Math.floor(t * 3) % 2), x = Math.round(L.x);
      R(ctx, x - 1, y - 1, 3, 6, '#2b2118'); R(ctx, x, y, 1, 2, '#ffd84a'); R(ctx, x, y + 3, 1, 1, '#ffd84a');
    }
  }

  const RAINBOW = ['#ff6b6b', '#ffa94d', '#ffe066', '#8ce99a', '#74c0fc', '#b197fc'];
  // cầu vồng nằm SAU hàng nhà (vẽ ngay sau cảnh xa), mờ dần lúc hiện và lúc tan
  function drawRainbow(now) {
    if (!EV.rainbowUntil) return;
    const left = EV.rainbowUntil - now;
    if (left <= 0) { EV.rainbowUntil = 0; return; }
    const age = 75000 - left;
    ctx.globalAlpha = 0.6 * Math.min(1, age / 4000, left / 6000);
    const cx = Math.round(W * 0.7), base = GY - BACK_DY;
    RAINBOW.forEach((c, i) => {
      const r = 44 - i;
      for (let k = 0; k <= r * 4; k++) {
        const a = Math.PI * (k / (r * 4));
        R(ctx, cx + Math.round(Math.cos(a) * r), base - Math.round(Math.sin(a) * r), 1, 1, c);
      }
    });
    ctx.globalAlpha = 1;
  }
  function drawGuest(t) {
    const g = EV.guest;
    if (!g) return;
    const moving = performance.now() > g.stopUntil;
    ART.drawNpc(ctx, g.key, Math.round(g.x), GY, 1, moving ? Math.floor(t * 6 + g.phase) % 2 : 0);
    if (g.gift) { // dấu chấm than vàng nhấp nháy: còn quà
      const y = GY - g.h - 7 + (Math.floor(t * 3) % 2);
      R(ctx, Math.round(g.x) - 1, y - 1, 3, 6, '#2b2118');
      R(ctx, Math.round(g.x), y, 1, 2, '#ffd84a'); R(ctx, Math.round(g.x), y + 3, 1, 1, '#ffd84a');
    }
  }
  // thử: event('rain' | 'rainbow' | 'guest' | 'fw' | 'market' | 'lion')
  function testEvent(kind) {
    const now = performance.now();
    if (kind === 'rain') startRain(now, 20);
    else if (kind === 'rainbow') { EV.rainUntil = 0; startRainbow(now); }
    else if (kind === 'guest') { EV.guest = null; return startGuest(); }
    else if (kind === 'fw') celebrate(6);
    else if (kind === 'market') { rt.marketTest = true; S.market.day = null; checkMarket(); }
    else if (kind === 'lion') { EV.lion = null; startLion(); }
    return EV;
  }

  function drawParticles() {
    drawFx();
    for (const p of rt.particles) {
      if (p.wait > 0) continue;
      if (p.type === 'smoke' || p.type === 'dust') {
        // bậc: 0 → 3 theo tuổi; cỡ to dần, màu nhạt dần, độ đục giảm theo bậc
        const age = 1 - p.life / p.max, st = Math.min(3, Math.floor(age * 4));
        ctx.globalAlpha = [0.95, 0.85, 0.65, 0.4][st];
        drawPuff(p.x, p.y, Math.round(p.s + (p.s2 - p.s) * age), p.pal[st], st ? p.pal[st - 1] : '#ffffff');
        continue;
      }
      if (p.type === 'twinkle') {
        // ngôi sao 4 cánh nháy: to → nhỏ → chấm
        ctx.globalAlpha = 1;
        const k = p.life / p.max, x = Math.round(p.x), y = Math.round(p.y);
        R(ctx, x, y, 1, 1, '#ffffff');
        if (k > 0.35) { R(ctx, x - 1, y, 1, 1, p.c); R(ctx, x + 1, y, 1, 1, p.c); R(ctx, x, y - 1, 1, 1, p.c); R(ctx, x, y + 1, 1, 1, p.c); }
        if (k > 0.7) { R(ctx, x - 2, y, 1, 1, p.c); R(ctx, x + 2, y, 1, 1, p.c); R(ctx, x, y - 2, 1, 1, p.c); R(ctx, x, y + 2, 1, 1, p.c); }
        continue;
      }
      ctx.globalAlpha = Math.max(0, Math.min(1, p.life / (p.max * 0.5)));
      if (p.type === 'debris') { R(ctx, p.x, p.y - 1, 2, 1, p.c); continue; }
      if (p.type === 'rain') { ctx.globalAlpha = 0.75; R(ctx, p.x, p.y, 1, 2, p.c); continue; }
      if (p.type === 'z') {
        R(ctx, p.x, p.y, 3, 1, p.c); R(ctx, p.x + 1, p.y + 1, 1, 1, p.c); R(ctx, p.x, p.y + 2, 3, 1, p.c);
      } else R(ctx, p.x, p.y, p.type === 'confetti' || p.type === 'petal' ? 2 : 1, 1, p.c);
    }
    ctx.globalAlpha = 1;
  }

  let last = performance.now();
  let acc = 0;
  let frameErrAt = 0, lastWall = Date.now();
  function frame(now) {
    const gap = now - last;
    const wall = Date.now(), wallGap = wall - lastWall; lastWall = wall; // performance.now có thể đứng khi máy ngủ
    if (wallGap > 30000 || gap > 30000) afterSleep(Math.max(gap, 0)); // máy vừa ngủ / khoá: không dồn mưa + khách + lân vào một lúc
    const dt = Math.min(0.1, gap / 1000);
    last = now;
    try {
      update(dt, now);
      acc += dt;
      if (acc >= 1 / 30) { acc = 0; if (!rt.mini) render(now); }
    } catch (err) {
      if (now - frameErrAt > 5000) { frameErrAt = now; console.error('Lỗi khung hình:', err); }
    }
    requestAnimationFrame(frame);
  }
  function afterSleep(gap) {
    for (const k of ['nextRain', 'nextGuest', 'nextLion', 'nextTetLion']) if (EV[k]) EV[k] += gap;
    if (EV.rainUntil) EV.rainUntil = 0;
    if (EV.rainbowUntil) EV.rainbowUntil = 0;
    if (rt.nextChat) rt.nextChat += gap;
    if (rt.train) rt.train.t0 += gap;
    rt.activeMin = 0;
  }

  // ---------------- CHUỘT ----------------
  function setInteractive(on) {
    if (rt.interactive === on) return;
    rt.interactive = on;
    api.setMouse(on);
  }

  function hitTest(clientX, clientY) {
    if (rt.train) return null;
    const r = canvas.getBoundingClientRect();
    const lx = (clientX - r.left) / 2, ly = (clientY - r.top) / 2;
    if (lx < 0 || ly < 0 || lx > W || ly > H) return null;
    for (let i = 0; i < S.chests.length; i++) {
      const c = S.chests[i];
      if (Math.abs(lx - c.x) <= 6 && ly >= GY - 11 && ly <= GY + 1) return { type: 'chest', i, x: c.x };
    }
    if (EV.lion && !viewing() && Math.abs(lx - EV.lion.x) <= 8 && ly >= GY - 22 && ly <= GY) return { type: 'lion' };
    for (const v of rt.vill) if (Math.abs(lx - v.x) <= 5 && ly >= GY - 15 && ly <= GY) return { type: 'villager', v };
    if (marketOpen()) for (const s of STALLS) if (!s.deco && Math.abs(lx - s.x) <= 11 && ly >= H - 17) return { type: 'stall', s };
    if (EV.guest && Math.abs(lx - EV.guest.x) <= EV.guest.w / 2 + 1 && ly >= GY - EV.guest.h - 8 && ly <= GY) return { type: 'npc', n: EV.guest };
    for (const n of rt.npcs) if (Math.abs(lx - n.x) <= n.w / 2 && ly >= GY - n.h - 1 && ly <= GY) return { type: 'npc', n };
    const site = currentSite();
    for (const row of ['front', 'back']) {
      if (!viewing() && site.slot != null && SLOT_POS[site.slot].row === row) {
        const cx = slotX(site.slot), base = slotBase(site.slot), h = BUILDINGS[site.type].h(site.lvl);
        if (Math.abs(lx - cx) <= 13 && ly >= base - h - 8 && ly <= base) return { type: 'site', x: cx, h, base };
      }
      for (const b of viewBuildings()) {
        if (SLOT_POS[b.slot].row !== row) continue;
        const cx = slotX(b.slot), base = slotBase(b.slot), h = BUILDINGS[b.type].h(b.lvl);
        if (Math.abs(lx - cx) <= 12 && ly >= base - h && ly <= base) return { type: 'building', b, x: cx, h, base };
      }
    }
    return null;
  }

  function showTooltip(text, x, y) {
    const tt = $('tooltip');
    tt.textContent = text;
    tt.style.left = Math.max(60, Math.min(W * 2 - 60, x * 2)) + 'px';
    tt.style.top = Math.max(16, y * 2 - 4) + 'px';
    tt.hidden = false;
  }

  document.addEventListener('mousemove', (e) => {
    if (rt.dragging) return;
    const overUi = !!(e.target.closest && e.target.closest('.hit'));
    if (rt.mini) { setInteractive(overUi); return; } // canvas đang ẩn, chỉ còn nút ngôi nhà
    const panelOpen = !$('panel').hidden || !$('confirm').hidden || !$('travel').hidden;
    let hit = overUi ? null : hitTest(e.clientX, e.clientY);
    const slow = hit && (hit.type === 'building' || hit.type === 'npc' || hit.type === 'stall' || hit.type === 'site');
    const nowH = performance.now();
    if (slow) { if (!rt.hoverSince) rt.hoverSince = nowH; } else rt.hoverSince = 0;
    const grab = !slow || nowH - rt.hoverSince >= 200;
    clearTimeout(rt.hoverT);
    // đứng yên trên công trình / NPC: không có mousemove mới nên tự bắt chuột khi đủ 200 ms
    if (slow && !grab) { // khi bắn thì xét lại chỗ chuột: NPC có thể đã đi khỏi
      const cx = e.clientX, cy = e.clientY;
      rt.hoverT = setTimeout(() => { if (rt.hoverSince && !rt.mini && hitTest(cx, cy)) setInteractive(true); }, 200 - (nowH - rt.hoverSince));
    }
    setInteractive(panelOpen || overUi || (!!hit && grab));
    canvas.style.cursor = hit && (hit.type === 'chest' || hit.type === 'stall' || hit.type === 'lion' || hit.type === 'villager' || hit.type === 'npc' || searchQuery(hit)) ? 'pointer' : 'default';
    if (hit && hit.type === 'building') {
      const def = BUILDINGS[hit.b.type];
      const label = (viewing() || ART.provinceArt(S.journey.cur)) && !S.journey.done ? def.name : `${def.name} · cấp ${hit.b.lvl}`;
      const hint = wikiOf(hit.b) ? ' · bấm xem Wikipedia' : searchQuery(hit) ? ' · bấm xem ảnh' : '';
      showTooltip(label + hint, hit.x, hit.base - hit.h - 2);
    } else if (hit && hit.type === 'site') {
      const site = currentSite();
      const left = Math.max(0, cost() - S.progress);
      showTooltip(`${site.kind === 'upgrade' ? 'Nâng cấp' : 'Đang xây'} ${BUILDINGS[site.type].name} · còn ${fmt(left)} phím`, hit.x, hit.base - hit.h - 8);
    } else if (hit && hit.type === 'npc') {
      showTooltip(hit.n.guest ? `${hit.n.name} · khách từ ${hit.n.prov}${hit.n.gift ? ' · bấm nhận quà' : ''}` : `${hit.n.name} · người ${provName(rt.npcFor)}`, hit.n.x, GY - hit.n.h - 2);
    } else if (hit && hit.type === 'stall') {
      showTooltip(`${hit.s.name} · bấm vào chợ`, hit.s.x, H - 17);
    } else if (hit && hit.type === 'lion') {
      showTooltip(EV.lion.gift ? `Đoàn lân · bấm nhận ${lionGift()}` : 'Đoàn lân · bấm xem múa', EV.lion.x, GY - 24);
    } else if (hit && hit.type === 'chest') {
      showTooltip((S.chests[hit.i].rare ? 'Rương quý · bấm để mở' : 'Rương · bấm để mở') + (S.chestBank ? ` · còn ${S.chestBank} rương để dành` : ''), hit.x, GY - 12);
    } else $('tooltip').hidden = true;
  });
  document.addEventListener('mouseleave', () => {
    rt.hoverSince = 0; clearTimeout(rt.hoverT);
    if (!rt.dragging && $('panel').hidden && $('confirm').hidden && $('travel').hidden) setInteractive(false);
    $('tooltip').hidden = true;
  });

  // Bấm công trình đã xây của tỉnh → tìm "<tên> <tỉnh>" ở tab Hình ảnh của Google (trình duyệt mặc định).
  // Nhà chung (không có "/" trong key) không có tên riêng nên bỏ qua.
  function searchQuery(hit) {
    if (!hit || hit.type !== 'building' || !hit.b.type.includes('/')) return null;
    const prov = provName(hit.b.type.split('/')[0]);
    const name = BUILDINGS[hit.b.type].name;
    return name.includes(prov) ? name : `${name} ${prov}`;
  }

  canvas.addEventListener('click', (e) => {
    const hit = hitTest(e.clientX, e.clientY);
    if (!hit) return;
    if (hit.type === 'chest') { openChest(hit.i); $('tooltip').hidden = true; }
    if (hit.type === 'stall') { openMarket(); $('tooltip').hidden = true; }
    if (hit.type === 'lion') { clickLion(); $('tooltip').hidden = true; }
    // có bài Wikipedia thì mở Wikipedia, chưa có thì tìm ảnh Google ("Wiki, không có thì Google")
    const openOk = (p) => Promise.resolve(p).then((ok) => { if (ok === false) toast({ title: 'Không mở được trình duyệt', sub: 'Máy này chặn mở trang web từ ứng dụng khác', color: '#b8c4b0' }); });
    if (hit.type === 'building' && wikiOf(hit.b)) { openOk(api.openWiki(wikiOf(hit.b))); $('tooltip').hidden = true; }
    else if (searchQuery(hit)) { openOk(api.searchImages(searchQuery(hit))); $('tooltip').hidden = true; }
    if (hit.type === 'npc' || hit.type === 'villager') SFX.play('talk');
    if (hit.type === 'npc') {
      const n = hit.n;
      if (n.guest) clickGuest(n);
      else {
        n.line = ((n.line == null ? -1 : n.line) + 1) % n.lines.length;
        say(n, n.lines[n.line], 3500);
      }
      $('tooltip').hidden = true;
    }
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
  // âm thanh: bấm đổi Tắt → Nhỏ → Vừa → Tắt
  const SOUND_NAME = ['Âm thanh: tắt', 'Âm thanh: nhỏ', 'Âm thanh: vừa'];
  function updateSoundBtn() {
    const b = $('btnSound');
    b.title = SOUND_NAME[S.sound] + ' · bấm: bật / tắt · chuột phải: nhỏ / vừa';
    b.innerHTML = pxIcon(['mute', 'sound1', 'sound2'][S.sound]);
    b.classList.toggle('off', !S.sound);
  }
  function setSound(lv) { S.sound = lv; if (lv) S.soundLv = lv; SFX.setLevel(lv); updateSoundBtn(); dirty = true; }
  $('btnSound').addEventListener('click', () => { setSound(S.sound ? 0 : S.soundLv || 1); if (S.sound) SFX.play('chime'); });
  $('btnSound').addEventListener('contextmenu', (e) => { e.preventDefault(); setSound(S.sound === 2 ? 1 : 2); SFX.play('chime'); });
  // khay / phím nhanh: tắt hết tiếng một lần, bấm lại là trả về như cũ
  function toggleMute() {
    const musicOn = S.music && !(rt.mini ? rt.musicWasPaused : MUSIC.info().paused);
    if (S.sound || musicOn) { S.muteWas = [S.sound, S.music, !musicOn]; setSound(0); setMusic(0); toast({ title: 'Đã tắt tiếng', sub: 'Bật lại: chuột phải biểu tượng ngôi nhà cạnh đồng hồ, chọn Tắt / bật tiếng', color: '#b8c4b0' }); }
    else if (Array.isArray(S.muteWas)) {
      const [a, b, p] = S.muteWas; S.muteWas = null;
      setSound([1, 2].includes(a) ? a : 0);
      const lv = [1, 2].includes(b) ? b : 0;
      if (rt.mini) { S.music = lv; if (lv) S.musicLv = lv; rt.musicWasPaused = !!p; } // mở lại làng mới phát
      else { setMusic(lv); if (p) MUSIC.pause(); }
      toast({ title: 'Đã bật lại tiếng', color: '#b8c4b0' });
    }
    else toast({ title: 'Làng đang im lặng sẵn', sub: 'Bật tiếng bằng nút loa / nốt nhạc trên làng', color: '#b8c4b0' });
    dirty = true;
  }
  // nhạc nền: 10 bài chạy luân phiên. Nút nốt nhạc mở / đóng máy hát (#radio); đang tắt thì bấm là bật luôn (Nhỏ).
  // Máy hát: bài trước · tạm dừng / phát · bỏ qua · Nhỏ / Vừa · Tắt. Tạm dừng chỉ trong lúc chạy, Tắt thì lưu.
  let radioHide = 0;
  function updateMusicBtn() {
    const m = MUSIC.info(), b = $('btnMusic'), on = m.level && !m.paused;
    b.title = !m.level ? 'Nhạc nền: tắt · bấm để bật · chuột phải: máy hát' : `Nhạc nền: ${m.name}${m.paused ? ' (tạm dừng)' : ''} · bấm: phát / dừng · chuột phải: máy hát`;
    b.classList.toggle('off', !on);
    b.classList.toggle('on', !!on);
    $('radio').classList.toggle('off', !on);
    $('radioNo').textContent = `${m.song + 1}/${m.count}`;
    $('radioTitle').textContent = m.name;
    const p = $('radioPlay');
    p.innerHTML = pxIcon(on ? 'pause' : 'play');
    p.title = on ? 'Tạm dừng' : 'Phát';
    $('radioVol').textContent = m.level === 2 ? 'Vừa' : 'Nhỏ';
    $('radioOff').hidden = !m.level;
    if (S.musicSong !== m.song) { S.musicSong = m.song; dirty = true; }
    if (!rt.mini && !!S.musicPaused !== !!m.paused && m.level) { S.musicPaused = !!m.paused; dirty = true; } // nhớ tạm dừng qua lần mở sau
  }
  MUSIC.onChange(updateMusicBtn);
  function setMusic(lv) { S.music = lv; if (lv) S.musicLv = lv; MUSIC.setLevel(lv); dirty = true; }
  // máy hát tự cất sau 5 giây không rê chuột (đỡ che nóc nhà)
  function radioIdle() { clearTimeout(radioHide); radioHide = setTimeout(() => { $('radio').hidden = true; }, 5000); }
  $('radio').addEventListener('mouseenter', () => clearTimeout(radioHide));
  $('radio').addEventListener('mouseleave', radioIdle);
  // bấm nốt nhạc = bật / tạm dừng ngay (một click là im); chuột phải = mở máy hát
  $('btnMusic').addEventListener('click', () => {
    if (!S.music) setMusic(S.musicLv || 1);
    else MUSIC.toggle();
    $('radio').hidden = true;
  });
  $('btnMusic').addEventListener('contextmenu', (e) => {
    e.preventDefault();
    const r = $('radio');
    r.hidden = !r.hidden;
    if (!r.hidden) radioIdle();
  });
  $('radioPlay').addEventListener('click', () => { if (!S.music) setMusic(1); else MUSIC.toggle(); });
  $('radioNext').addEventListener('click', () => { if (!S.music) setMusic(1); MUSIC.next(); });
  $('radioPrev').addEventListener('click', () => { if (!S.music) setMusic(1); MUSIC.prev(); });
  $('radioVol').addEventListener('click', () => { setMusic(S.music === 2 ? 1 : 2); MUSIC.resume(); });
  $('radioOff').addEventListener('click', () => setMusic(0));
  document.addEventListener('mousedown', (e) => { // bấm ra ngoài thì cất máy hát
    if (!e.target.closest('#radio, #btnMusic')) $('radio').hidden = true;
  }, true);
  // tiếng "tách" khi bấm nút giao diện (trừ nút âm thanh, đã có tiếng riêng)
  document.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (b && b.id !== 'btnSound' && !b.closest('#panel, #travel, #radio')) SFX.play('click'); // chỉ nút trên HUD
  }, true);
  // Thu nhỏ: main co cửa sổ còn 48×48 ở góc phải dưới và báo 'mini'; bấm nút ngôi nhà để mở lại.
  function setMini(on) {
    rt.mini = on;
    if (on) { rt.musicWasPaused = MUSIC.info().paused; MUSIC.pause(); } // thu nhỏ = im lặng tạm, mở lại phát tiếp đúng chỗ
    else { if (MUSIC.info().level !== S.music) MUSIC.setLevel(S.music); if (!rt.musicWasPaused) MUSIC.resume(); else MUSIC.pause(); }
    SFX.setLevel(on ? 0 : S.sound);
    document.body.classList.toggle('mini', on);
    $('tooltip').hidden = true;
    rt.interactive = null; // main vừa cho chuột đi xuyên → đồng bộ lại ở lần rê chuột tới
    if (!on) render(performance.now());
  }
  if (api.onMini) api.onMini(setMini);
  $('btnHide').addEventListener('click', () => api.hideWindow());
  $('mini').addEventListener('click', () => (api.showWindow ? api.showWindow() : setMini(false)));
  document.querySelectorAll('[data-close]').forEach((b) =>
    b.addEventListener('click', () => { $(b.dataset.close).hidden = true; })
  );
  $('btnReset').addEventListener('click', () => {
    S = freshState();
    rt.visit = null; rt.train = null; rt.preview = null; rt.marketTest = false;
    EV.lion = null; EV.guest = null; EV.fwLeft = 0; EV.rainUntil = 0; EV.rainbowUntil = 0;
    rt.bubbles.forEach((b) => b.el.remove()); rt.bubbles = [];
    SFX.setLevel(0); MUSIC.setLevel(0); updateSoundBtn(); updateMusicBtn();
    buildRuntime();
    dirty = true;
    save();
    updateHud();
    $('confirm').hidden = true;
    say(rt.vill[0], 'Bắt đầu lại nào!', 3000);
    openHomePick();
  });

  // ---------------- BẢNG HÀNH TRÌNH (chọn quê / chọn ga) ----------------
  function travelPanel(title, sub, closable) {
    $('travelTitle').textContent = title;
    $('travelSub').textContent = sub;
    $('travelClose').hidden = !closable;
    const body = $('travelBody');
    body.innerHTML = '';
    $('panel').hidden = true;
    $('travel').hidden = false;
    setInteractive(true);
    return body;
  }
  function closeTravel() { $('travel').hidden = true; if (!S.journey.cur && !rt.preview) openHomePick(); }

  function openHomePick() {
    const body = travelPanel('Quê bạn ở đâu?', 'Làng đầu tiên sẽ dựng ở quê, rồi lên tàu đi khắp 63 tỉnh thành', false);
    body.className = 'homePick';
    for (const [rid, rname] of Object.entries(PV.REGIONS)) {
      const head = document.createElement('div');
      head.className = 'region';
      head.textContent = rname;
      body.appendChild(head);
      const row = document.createElement('div');
      row.className = 'chips';
      for (const p of PV.LIST.filter((x) => x.region === rid)) {
        const b = document.createElement('button');
        b.className = 'key pv';
        b.textContent = p.name;
        b.title = p.mark;
        b.addEventListener('click', () => { startJourney(p.id); closeTravel(); });
        row.appendChild(b);
      }
      body.appendChild(row);
    }
  }

  function openStations() {
    const J = S.journey;
    if (!J.pending || rt.train) return;
    const opts = PV.nextStations(J.cur, J.visited, 3);
    const body = travelPanel(`Rời ga ${provName(J.cur)}`, `Chọn ga tiếp theo · còn ${PV.LIST.length - J.visited.length} tỉnh chưa đến`, true);
    body.className = 'stations';
    for (const { p, km } of opts) {
      const b = document.createElement('button');
      b.className = 'station';
      b.innerHTML = '<div class="snm"></div><div class="srg"></div><div class="smk"></div><div class="skm"></div>';
      b.querySelector('.snm').textContent = p.name;
      b.querySelector('.srg').textContent = PV.REGIONS[p.region];
      b.querySelector('.smk').textContent = p.mark;
      b.querySelector('.skm').textContent = `${fmt(km)} km`;
      b.addEventListener('click', () => { closeTravel(); boardTrain(p.id); });
      body.appendChild(b);
    }
  }
  $('btnTrain').addEventListener('click', openStations);
  // bấm biển tên tỉnh: danh sách tỉnh đã đóng dấu để ghé thăm (+ lên tàu nếu đang chờ)
  function openJourney() {
    const J = S.journey;
    if (!J.cur || rt.train) return;
    const done = Object.keys(J.stamps);
    const body = travelPanel('Hành trình', `Đang xây ở ${provName(J.cur)} · đã đóng dấu ${done.length}/${PV.LIST.length} tỉnh`, true);
    body.className = 'homePick';
    if (J.pending && !rt.visit) {
      const go = document.createElement('button');
      go.className = 'key gold';
      go.innerHTML = pxIcon('train') + '<span></span>';
      go.querySelector('span').textContent = `Làng ${provName(J.cur)} đã xong · lên tàu đi tiếp`;
      go.addEventListener('click', openStations);
      body.appendChild(go);
    }
    const pv = document.createElement('button');
    pv.className = 'key';
    pv.innerHTML = pxIcon('house') + '<span>Xem thử các tỉnh</span>';
    pv.title = 'Xem làng đủ 25 công trình của bất kỳ tỉnh nào (không đổi tiến độ)';
    pv.style.margin = '2px 8px 8px 0';
    pv.addEventListener('click', openPreviewList);
    const pp = document.createElement('button');
    pp.className = 'key gold';
    pp.innerHTML = pxIcon('book') + '<span>Hộ chiếu</span>';
    pp.title = 'Ảnh ghi lại hành trình: dấu các tỉnh, số phím, làng đang xây — lưu hoặc gửi bạn bè';
    pp.style.margin = '2px 8px 8px 0';
    pp.addEventListener('click', openPassport);
    body.appendChild(pp);
    const wk = document.createElement('button');
    wk.className = 'key';
    wk.innerHTML = pxIcon('chart') + '<span>Tổng kết tuần</span>';
    wk.title = 'Tuần này / tuần trước bạn gõ bao nhiêu phím, xây bao nhiêu công trình — lưu thành ảnh để khoe';
    wk.style.margin = '2px 8px 8px 0';
    wk.addEventListener('click', () => openWeekly());
    body.appendChild(wk);
    body.appendChild(pv);
    const head = document.createElement('div');
    head.className = 'region';
    head.textContent = done.length ? 'Ghé thăm làng đã xây xong' : 'Chưa có tỉnh nào xây xong — xây đủ 25 công trình để đóng dấu';
    body.appendChild(head);
    const row = document.createElement('div');
    row.className = 'chips';
    for (const id of done) {
      const b = document.createElement('button');
      b.className = 'key pv' + (id === viewProv() ? ' on' : '');
      b.textContent = provName(id);
      b.title = `${PV.BY_ID[id].mark} · đóng dấu ${J.stamps[id].day.split('-').reverse().join('/')}`;
      b.addEventListener('click', () => {
        closeTravel();
        if (id === J.cur) { if (rt.visit) boardTrain(id, 'return'); }
        else if (id !== viewProv()) boardTrain(id, 'visit');
      });
      row.appendChild(b);
    }
    body.appendChild(row);
  }
  // ---------------- HỘ CHIẾU (ảnh chia sẻ, vẽ ra canvas ẩn 1080×1080; không gửi đi đâu) ----------------
  const dmy = (day) => day.split('-').reverse().join('/');
  // thẻ ảnh 1080×1080: khung gỗ nổi khối + ruột giấy, vẽ bằng màu của giao diện
  async function paperCard() {
    try { await Promise.all([16, 24, 48, 72].map((n) => document.fonts.load(n + "px 'Tiny5'", 'Hộ chiếu'))); } catch {}
    const PW = 1080, PH = 1080;
    const c = document.createElement('canvas');
    c.width = PW; c.height = PH;
    const g = c.getContext('2d');
    g.imageSmoothingEnabled = false;
    const css = getComputedStyle(document.documentElement);
    const col = (n) => css.getPropertyValue('--' + n).trim();
    const box = (x, y, w, h, fill) => { g.fillStyle = fill; g.fillRect(x, y, w, h); };
    const frame = (x, y, w, h, t, color) => {
      box(x, y, w, t, color); box(x, y + h - t, w, t, color); box(x, y, t, h, color); box(x + w - t, y, t, h, color);
    };
    const text = (str, x, y, size, color, align = 'left', maxW) => {
      g.font = size + "px 'Tiny5', monospace";
      g.fillStyle = color; g.textAlign = align; g.textBaseline = 'top';
      g.fillText(str, x, y, maxW);
    };
    box(0, 0, PW, PH, col('line'));
    box(3, 3, PW - 6, PH - 6, col('wood'));
    box(3, 3, PW - 6, 6, col('wood-lt')); box(3, 3, 6, PH - 6, col('wood-lt'));
    box(3, PH - 9, PW - 6, 6, col('wood-sh')); box(PW - 9, 3, 6, PH - 6, col('wood-sh'));
    box(24, 24, PW - 48, PH - 48, col('line'));
    box(27, 27, PW - 54, PH - 54, col('paper'));
    box(27, 27, PW - 54, 6, col('paper-lt')); box(27, PH - 33, PW - 54, 6, col('paper-dk'));
    // dán ảnh làng đang hiện (canvas trong suốt → lót trời) vào thẻ
    const village = (vy) => {
      const src = $('village'), vx = (PW - src.width) / 2, sky = 28;
      const hr = new Date().getHours(), night = hr >= 18 || hr < 6;
      box(vx - 3, vy - 3, src.width + 6, src.height + sky + 6, col('line'));
      box(vx, vy, src.width, src.height + sky, night ? '#27336b' : '#bfe6f7');
      box(vx, vy, src.width, 10, night ? '#1e2857' : '#a9dbf2');
      g.drawImage(src, vx, vy + sky);
      return vy + src.height + sky;
    };
    return { c, g, PW, PH, col, box, frame, text, village };
  }
  async function drawPassport() {
    const J = S.journey;
    const { c, PW, PH, col, box, frame, text, village } = await paperCard();

    const done = Object.keys(J.stamps).length;
    const view = viewProv();
    text('HỘ CHIẾU LÀNG GÕ', 57, 52, 48, col('ink'));
    text(`${done}/${PV.LIST.length}`, PW - 57, 52, 48, col('stamp'), 'right');
    text(`Quê ${provName(J.home || J.cur)} · ${fmt(S.totalKeys)} phím · kỷ lục ngày ${fmt(S.bestDay)}` + (streakNow() ? ` · chuỗi ${streakNow()} ngày` : ''),
      57, 114, 24, col('ink-mid'), 'left', PW - 114);

    // làng đang hiện trên màn hình
    const vb = village(158);
    text(`Làng ${provName(view)} · ${viewBuildings().length}/${SLOTS} công trình · ${PV.BY_ID[view].mark}`,
      PW / 2, vb + 12, 16, col('ink-mid'), 'center', PW - 114);

    // 63 ô dấu, 7 cột × 9 hàng theo thứ tự Bắc → Nam
    const gy = 404, COLS = 7, cw = 138, ch = 64, gx = (PW - COLS * cw) / 2;
    text('Dấu đóng khi xây xong 25 công trình của tỉnh', 57, gy - 34, 24, col('ink'));
    PV.LIST.forEach((p, i) => {
      const x = gx + (i % COLS) * cw + 4, y = gy + Math.floor(i / COLS) * ch + 4, w = cw - 8, h = ch - 8;
      const st = J.stamps[p.id];
      if (st) {
        box(x, y, w, h, col('paper-lt'));
        frame(x, y, w, h, 3, col('stamp')); frame(x + 5, y + 5, w - 10, h - 10, 1, col('stamp'));
        text(p.name, x + w / 2, y + 11, 16, col('stamp'), 'center', w - 16);
        text((p.id === J.home ? 'quê · ' : '') + dmy(st.day), x + w / 2, y + 31, 16, col('ink-mid'), 'center', w - 16);
      } else if (p.id === J.cur) {
        box(x, y, w, h, col('paper-lt'));
        frame(x, y, w, h, 3, col('gold'));
        text(p.name, x + w / 2, y + 11, 16, col('ink'), 'center', w - 16);
        text(`đang xây ${S.buildings.length}/${SLOTS}`, x + w / 2, y + 31, 16, col('ink-mid'), 'center', w - 16);
      } else {
        frame(x, y, w, h, 2, col('paper-dk'));
        text(p.name, x + w / 2, y + 20, 16, col('paper-dk'), 'center', w - 16);
      }
    });
    text('Làng Gõ · gõ phím xây làng qua 63 tỉnh thành', 57, PH - 66, 16, col('ink-mid'));
    text(dmy(today()), PW - 57, PH - 66, 16, col('ink-mid'), 'right');
    return c;
  }
  // ---------------- THẺ TỔNG KẾT TUẦN (ảnh 1080×1080 để khoe; số liệu từ S.days) ----------------
  const THU = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'];
  const THU_DAI = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy', 'Chủ Nhật'];
  const dm = (day) => day.slice(8) + '/' + day.slice(5, 7);
  async function drawWeekly(mon) {
    const J = S.journey;
    const w = weekStats(mon), prev = weekStats(addDays(mon, -7));
    const { c, PW, PH, col, box, frame, text, village } = await paperCard();
    const thisWeek = mon === weekStart(today());
    text('TỔNG KẾT TUẦN', 57, 52, 48, col('ink'));
    text(`${dm(mon)} – ${dm(addDays(mon, 6))}/${addDays(mon, 6).slice(0, 4)}`, PW - 57, 60, 32, col('stamp'), 'right');
    text((thisWeek ? 'Tuần này (đang chạy) · ' : '') + `Quê ${provName(J.home || J.cur)} · đang xây ${provName(J.cur)} · gõ ${w.active}/7 ngày`,
      57, 114, 24, col('ink-mid'), 'left', PW - 114);

    // 4 ô số lớn
    const pct = prev.k > 0 ? Math.round((w.k - prev.k) / prev.k * 100) : null;
    const cards = [
      ['Phím đã gõ', fmt(w.k), pct == null ? 'tuần đầu tiên' : (pct >= 0 ? 'tăng ' : 'giảm ') + Math.abs(pct) + '% so với tuần trước', pct == null || pct >= 0 ? col('leaf') : col('stamp')],
      ['Công trình', fmt(w.b), 'xây xong trong tuần', col('ink-mid')],
      ['Tỉnh đóng dấu', fmt(w.p), `tổng ${Object.keys(J.stamps).length}/${PV.LIST.length} tỉnh`, col('ink-mid')],
      ['Rương mở', fmt(w.c), w.n ? `${w.n} kỷ vật / vật phẩm mới` : 'chưa có món mới', col('ink-mid')],
    ];
    const cy = 168, cw = 234, chh = 150, cg = (PW - 114 - cw * 4) / 3;
    cards.forEach(([lab, val, sub, sc], i) => {
      const x = 57 + i * (cw + cg);
      box(x, cy, cw, chh, col('paper-lt')); frame(x, cy, cw, chh, 3, i ? col('paper-dk') : col('gold'));
      text(lab, x + 16, cy + 14, 24, col('ink-mid'), 'left', cw - 32);
      text(val, x + 16, cy + 48, i ? 48 : 48, i ? col('ink') : col('stamp'), 'left', cw - 32);
      text(sub, x + 16, cy + 110, 16, sc, 'left', cw - 32);
    });

    // biểu đồ cột 7 ngày
    const gy = 360, gh = 250, bx = 57, bw = PW - 114;
    text('Phím mỗi ngày', bx, gy, 24, col('ink'));
    const max = Math.max(1, ...w.days.map((d) => d.k));
    const best = w.days.reduce((a, d) => (d.k > a.k ? d : a), w.days[0]);
    const colW = bw / 7, base = gy + 40 + gh;
    box(bx, base, bw, 3, col('line'));
    w.days.forEach((d, i) => {
      const x = bx + i * colW + colW * 0.2, ww = colW * 0.6;
      const h = d.k ? Math.max(6, Math.round(d.k / max * (gh - 40))) : 0;
      const isBest = d.k > 0 && d === best, future = d.day > today();
      if (h) {
        box(x, base - h, ww, h, col('line'));
        box(x + 3, base - h + 3, ww - 6, h - 3, isBest ? col('gold') : col('leaf'));
        box(x + 3, base - h + 3, ww - 6, 6, isBest ? col('paper-lt') : col('paper-lt'));
        text(fmt(d.k), x + ww / 2, base - h - 26, 16, col('ink'), 'center', colW);
      } else text(future ? '·' : '0', x + ww / 2, base - 26, 16, col('paper-dk'), 'center', colW);
      text(THU[i], x + ww / 2, base + 12, 24, d.day === today() ? col('stamp') : col('ink-mid'), 'center', colW);
    });

    // vài dòng vui
    const fy = base + 56;
    const pages = Math.round(w.k / 3000);
    const lines = [
      best.k ? `Ngày chăm nhất: ${THU_DAI[w.days.indexOf(best)]} ${dm(best.day)} · ${fmt(best.k)} phím` : 'Tuần này chưa gõ phím nào',
      (pages ? `Khoảng ${fmt(pages)} trang giấy A4 chữ (3.000 ký tự / trang)` : 'Chưa tới một trang giấy A4') + (streakNow() ? ` · chuỗi hiện tại ${streakNow()} ngày` : ''),
    ];
    lines.forEach((l, i) => text(l, 57, fy + i * 34, 24, col('ink'), 'left', PW - 114));

    // làng đang hiện
    const vb = village(fy + 82);
    text(`Làng ${provName(viewProv())} · ${viewBuildings().length}/${SLOTS} công trình`, PW / 2, vb + 10, 16, col('ink-mid'), 'center', PW - 114);
    text('Làng Gõ · gõ phím xây làng qua 63 tỉnh thành', 57, PH - 66, 16, col('ink-mid'));
    text(dmy(today()), PW - 57, PH - 66, 16, col('ink-mid'), 'right');
    return c;
  }
  // bảng ảnh chung: ảnh bên trái, ghi chú + nút Lưu / Chép / (thêm) / Quay lại bên phải
  function picPanel(body, pic, noteText, kind, extra) {
    pic.className = 'ppPic';
    const side = document.createElement('div');
    side.className = 'ppSide';
    const note = document.createElement('div');
    note.className = 'ppNote';
    note.textContent = noteText;
    const mk = (cls, icon, label, fn) => {
      const b = document.createElement('button');
      b.className = cls;
      b.innerHTML = pxIcon(icon) + '<span></span>';
      b.querySelector('span').textContent = label;
      b.addEventListener('click', async () => { note.textContent = await fn(pic.toDataURL('image/png')); });
      return b;
    };
    const row = document.createElement('div');
    row.className = 'ppRow';
    row.appendChild(mk('key gold', 'book', 'Lưu ảnh', async (url) => {
      const where = await api.savePassport(url, kind);
      if (where && typeof where === 'object') return where.error || 'Không lưu được ảnh.';
      return where ? `Đã lưu vào ${where}` : 'Chưa lưu (bạn đã huỷ).';
    }));
    row.appendChild(mk('key', 'check', 'Chép ảnh', async (url) =>
      (await api.copyPassport(url)) ? 'Đã chép ảnh. Mở Zalo / Facebook rồi bấm Ctrl+V để dán.' : 'Không chép được, hãy dùng Lưu ảnh.'));
    for (const b of extra || []) row.appendChild(b);
    const back = document.createElement('button');
    back.className = 'key';
    back.textContent = 'Quay lại';
    back.addEventListener('click', openJourney);
    row.appendChild(back);
    side.appendChild(note); side.appendChild(row);
    body.appendChild(pic); body.appendChild(side);
  }
  // mặc định: tuần trước nếu có số liệu, không thì tuần này
  async function openWeekly(mon) {
    const J = S.journey;
    if (!J.cur || rt.train) return;
    const cur = weekStart(today()), last = addDays(cur, -7);
    if (!mon) mon = weekStats(last).k > 0 ? last : cur;
    const body = travelPanel('Tổng kết tuần', 'Số liệu tuần của bạn · chỉ nằm trên máy, bạn tự lưu hoặc dán vào chỗ muốn gửi', true);
    body.className = 'passport';
    const pic = await drawWeekly(mon);
    if (body.className !== 'passport' || body.firstChild || $('travel').hidden) return;
    const w = weekStats(mon);
    const other = document.createElement('button');
    other.className = 'key';
    const toLast = mon === cur;
    other.textContent = toLast ? 'Tuần trước' : 'Tuần này';
    other.addEventListener('click', () => openWeekly(toLast ? last : cur));
    picPanel(body, pic, `Ảnh 1080×1080 tuần ${dm(mon)} – ${dm(addDays(mon, 6))}: ${fmt(w.k)} phím, ${w.b} công trình, ${w.c} rương.`
      + (S.days[addDays(mon, -1)] || mon === cur ? '' : ' Bạn bắt đầu chơi giữa tuần nên tuần này chưa đủ 7 ngày.'), 'week', [other]);
  }
  async function openPassport() {
    const J = S.journey;
    if (!J.cur || rt.train) return;
    const body = travelPanel('Hộ chiếu', 'Ảnh hành trình của bạn · chỉ nằm trên máy, bạn tự lưu hoặc dán vào chỗ muốn gửi', true);
    body.className = 'passport';
    const pic = await drawPassport();
    if (body.className !== 'passport' || body.firstChild || $('travel').hidden) return; // đã đóng / mở bảng khác trong lúc vẽ
    picPanel(body, pic, `Ảnh 1080×1080: ${Object.keys(J.stamps).length}/${PV.LIST.length} dấu tỉnh, ${fmt(S.totalKeys)} phím và làng ${provName(viewProv())} lúc này.`, 'passport');
  }

  // ---------------- XEM THỬ CÁC TỈNH (chỉ để soát hình, không đổi tiến độ thật) ----------------
  function openPreviewList() {
    if (rt.train) return;
    const body = travelPanel('Xem thử các tỉnh', `Xem trước làng của ${PV.LIST.length} tỉnh · chỉ xem, không đổi tiến độ`, true);
    body.className = 'homePick';
    for (const [rid, rname] of Object.entries(PV.REGIONS)) {
      const head = document.createElement('div');
      head.className = 'region';
      head.textContent = rname;
      body.appendChild(head);
      const row = document.createElement('div');
      row.className = 'chips';
      for (const p of PV.LIST.filter((x) => x.region === rid)) {
        const b = document.createElement('button');
        b.className = 'key pv' + (ART.provinceArt(p.id) ? ' has' : '');
        b.textContent = p.name;
        b.title = p.mark;
        b.addEventListener('click', () => { startPreview(p.id); closeTravel(); });
        row.appendChild(b);
      }
      body.appendChild(row);
    }
  }
  function startPreview(id, auto = false) {
    rt.preview = { id, step: auto ? 0 : SLOTS, auto, next: 0 };
    ART.provAtlas(id);
    $('tooltip').hidden = true;
    setInteractive(true);
    updateHud();
  }
  function shiftPreview(d) {
    if (!rt.preview) return;
    const i = PV.LIST.findIndex((p) => p.id === rt.preview.id);
    startPreview(PV.LIST[(i + d + PV.LIST.length) % PV.LIST.length].id, rt.preview.auto);
  }
  function stopPreview() { rt.preview = null; updateHud(); if (!S.journey.cur) openHomePick(); }
  // "xây từng bước": hiện thêm 1 công trình mỗi 0,35 giây theo đúng thứ tự xây
  function updatePreview(now) {
    const pv = rt.preview;
    if (!pv || !pv.auto || pv.step >= SLOTS || now < pv.next) return;
    pv.step++;
    pv.next = now + 350;
    updateHud();
  }
  $('btnPreview').addEventListener('click', openPreviewList);
  $('pvPrev').addEventListener('click', () => shiftPreview(-1));
  $('pvNext').addEventListener('click', () => shiftPreview(1));
  $('pvList').addEventListener('click', openPreviewList);
  $('pvExit').addEventListener('click', stopPreview);
  $('pvStep').addEventListener('click', () => {
    if (!rt.preview) return;
    rt.preview.auto = !rt.preview.auto;
    if (rt.preview.auto && rt.preview.step >= SLOTS) rt.preview.step = 0;
    if (!rt.preview.auto) rt.preview.step = SLOTS;
    updateHud();
  });

  $('provChip').addEventListener('click', () => (!S.journey.cur ? openHomePick() : rt.preview ? openPreviewList() : openJourney()));
  $('btnBack').addEventListener('click', () => { if (rt.visit) boardTrain(S.journey.cur, 'return'); });
  $('travelClose').addEventListener('click', closeTravel);

  // ---------------- LƯU ----------------
  let stateReady = false;
  function save() {
    if (!dirty || !stateReady) return;
    dirty = false;
    Promise.resolve(api.saveState(S)).then((ok) => { if (ok === false) dirty = true; }).catch(() => { dirty = true; });
  }
  setInterval(save, 10000);
  window.addEventListener('beforeunload', save);

  // ---------------- KHỞI ĐỘNG ----------------
  // Dọn save trước khi dùng: file hợp lệ nhưng sai kiểu / số lạ / id không còn trong game không được làm app chết
  // hay treo. Mọi trường về đúng kiểu, số kẹp trong khoảng hợp lý, id lạ bị bỏ.
  function sanitize(S) {
    const num = (v, lo, hi, d = 0) => { if (typeof v === 'string' && v.trim()) v = Number(v); return Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : d; };
    const arr = (v) => (Array.isArray(v) ? v : []);
    const obj = (v) => (v && typeof v === 'object' && !Array.isArray(v) ? v : {});
    const str = (v) => (typeof v === 'string' ? v : null);
    const BIG = 1e9;
    S.totalKeys = num(S.totalKeys, 0, BIG); S.keysToday = num(S.keysToday, 0, BIG); S.bestDay = num(S.bestDay, 0, BIG);
    S.completed = num(S.completed, 0, BIG); S.progress = num(S.progress, 0, 1e6); S.chestMeter = num(S.chestMeter, 0, CHEST_EVERY);
    S.streak = num(S.streak, 0, 1e5);
    S.day = /^\d{4}-\d{2}-\d{2}$/.test(str(S.day) || '') ? S.day : today();
    S.lastGoalDay = /^\d{4}-\d{2}-\d{2}$/.test(str(S.lastGoalDay) || '') ? S.lastGoalDay : null;
    S.nextBlueprint = ITEMS.some((i) => i.kind === 'blueprint' && i.building === S.nextBlueprint) ? S.nextBlueprint : null;
    // công trình: đúng ô, đúng loại, không trùng ô
    const seen = new Set();
    S.buildings = arr(S.buildings).filter((b) => b && Number.isInteger(b.slot) && b.slot >= 0 && b.slot < SLOTS && BUILDINGS[b.type] && !seen.has(b.slot) && seen.add(b.slot))
      .map((b) => ({ slot: b.slot, type: b.type, lvl: num(b.lvl, 1, MAX_LVL, 1) }));
    S.villagers = arr(S.villagers).filter((v) => v && typeof v === 'object' && typeof v.name === 'string')
      .map((v) => ({ ...v, hat: v.hat && ITEM[v.hat] && ITEM[v.hat].kind === 'hat' ? v.hat : null }));
    const inv = {};
    for (const [id, n] of Object.entries(obj(S.inventory))) if (ITEM[id] && Number.isFinite(n) && n >= 1) inv[id] = Math.min(1e6, Math.floor(n));
    S.inventory = inv;
    S.decor = arr(S.decor).filter((d) => d && DECOR[d.id] && Number.isFinite(d.x)).slice(0, 60);
    S.pets = arr(S.pets).filter((id) => PETS[id]).slice(0, 12);
    S.chests = arr(S.chests).filter((c) => c && Number.isFinite(c.x)).slice(0, 6).map((c) => ({ x: num(c.x, 14, W - 14), rare: !!c.rare }));
    const J = (S.journey = Object.assign(freshJourney(), obj(S.journey)));
    const pv = (id) => (typeof id === 'string' && PV.BY_ID[id] ? id : null);
    J.home = pv(J.home); J.cur = pv(J.cur);
    J.visited = [...new Set(arr(J.visited).map(pv).filter(Boolean))];
    if (J.cur && !J.visited.includes(J.cur)) J.visited.push(J.cur);
    const st = {};
    for (const [id, v] of Object.entries(obj(J.stamps))) if (pv(id) && v && typeof v === 'object') st[id] = { day: str(v.day) || today(), keys: num(v.keys, 0, BIG) };
    J.stamps = st; // dấu "null" (gõ trước khi chọn quê ở bản cũ) bị bỏ
    J.keysHere = num(J.keysHere, 0, BIG); J.pending = !!J.pending && !!J.cur; J.done = Object.keys(st).length >= PV.LIST.length;
    S.days = obj(S.days);
    for (const [d, v] of Object.entries(S.days)) if (!/^\d{4}-\d{2}-\d{2}$/.test(d) || !v || typeof v !== 'object') delete S.days[d];
    S.weekSeen = str(S.weekSeen);
    S.market = obj(S.market); S.market.day = str(S.market.day);
    S.market.trades = num(S.market.trades, 0, 99); S.market.maxDay = Number.isFinite(S.market.maxDay) ? S.market.maxDay : undefined;
    S.market.chu = str(S.market.chu); S.market.offer = ITEM[S.market.offer] ? S.market.offer : null;
    for (const v of Object.values(S.days)) for (const k of ['k', 'b', 'c', 'n', 'p']) if (k in v) v[k] = num(v[k], 0, BIG);
    S.soundLv = [1, 2].includes(S.soundLv) ? S.soundLv : 1; S.musicLv = [1, 2].includes(S.musicLv) ? S.musicLv : 1;
    S.musicPaused = !!S.musicPaused; S.muteWas = Array.isArray(S.muteWas) ? S.muteWas : null;
    if (J.cur && !J.done && S.buildings.length >= SLOTS) { // không bao giờ kẹt ở 25 nhà
      if (!J.stamps[J.cur]) J.stamps[J.cur] = { day: today(), keys: J.keysHere };
      J.done = Object.keys(J.stamps).length >= PV.LIST.length;
      J.pending = !J.done;
    }
    S.chestBank = num(S.chestBank, 0, CHEST_BANK);
    S.order = S.order && ITEM[S.order.id] && !S.inventory[S.order.id] ? { id: S.order.id, need: num(S.order.need, 1, 1e6, 1000), got: num(S.order.got, 0, 1e6) } : null;
    S.sound = [0, 1, 2].includes(S.sound) ? S.sound : 0;
    S.music = [0, 1, 2].includes(S.music) ? S.music : 0;
    S.musicSong = Number.isInteger(S.musicSong) ? S.musicSong : 0;
    return S;
  }

  async function init() {
    // Đăng ký nút "Xây lại" và bộ đếm TRƯỚC khi đụng tới save: save lỗi thì người dùng vẫn reset được
    api.onResetRequest(() => { $('confirm').hidden = false; setInteractive(true); });
    api.onKeys((n) => keyIn(n));
    api.onOpenCollection(() => openCollection());
    if (api.onOpenPreview) api.onOpenPreview(() => openPreviewList());
    if (api.onToggleMute) api.onToggleMute(() => toggleMute());
    if (api.onFlush) api.onFlush(() => { dirty = true; save(); });
    if (api.onHook) api.onHook((ok) => { $('hookWarn').hidden = !!ok; });

    let loaded = null, note = null;
    try {
      const r = await api.loadState();
      if (r && typeof r === 'object' && 'state' in r) { loaded = r.state; note = r.note; } else loaded = r;
    } catch (err) { console.error(err); note = 'corrupt'; }
    try {
      if (loaded && typeof loaded === 'object' && Number.isFinite(loaded.v) && loaded.v >= 1) {
        S = Object.assign(freshState(), loaded);
        S.journey = Object.assign(freshJourney(), loaded.journey || {});
        if (loaded.v < 3 && Array.isArray(S.buildings)) migrateRows();
        sanitize(S);
        trimVillagers();
        S.v = Math.max(3, loaded.v); // save của bản mới hơn: giữ số phiên bản, không hạ cấp
      } else if (loaded) note = 'corrupt'; // kể cả khi đọc từ .bak: dữ liệu không dùng được
    } catch (err) {
      console.error('Save không đọc được, bắt đầu làng mới:', err);
      S = freshState();
      note = 'corrupt';
    }
    if (note === 'corrupt' && loaded && api.quarantineSave) { try { await api.quarantineSave(); } catch {} } // giữ file cũ, không ghi đè
    stateReady = true;
    SFX.setLevel(S.sound);
    updateSoundBtn();
    MUSIC.setSong(S.musicSong); // bật app thì phát tiếp bài đang nghe dở
    const wasPaused = S.musicPaused;
    MUSIC.setLevel(S.music);
    if (wasPaused) MUSIC.pause();
    updateMusicBtn();
    rollDay();
    pruneDays();
    checkWeek();
    if (S.journey.cur) ART.provAtlas(S.journey.cur);
    buildRuntime();
    checkVillagers();
    updateHud();
    if (note === 'bak') toast({ title: 'Đã khôi phục từ bản sao lưu', sub: 'File lưu bị hỏng, làng dùng bản lưu trước đó', color: '#ffd57a' });
    else if (note === 'corrupt') toast({ title: 'File lưu bị hỏng, bắt đầu làng mới', sub: 'Bản cũ được giữ trong thư mục lưu với đuôi .hong', color: '#ff9f43' });

    const hookOk = await api.hookStatus();
    if (!hookOk && !isMock) $('hookWarn').hidden = false;

    const params = new URLSearchParams(location.search);
    if (params.has('xem') && S.journey.cur) openPreviewList();
    if (params.has('mua')) setSeason(params.get('mua')); // ?mua=tet | trungthu | le: xem thử trang trí theo mùa
    const demo = Number(params.get('demo')) || 0;
    if (demo) setInterval(() => keyIn(Math.max(1, Math.round(demo / 10))), 100);

    if (!S.journey.cur) openHomePick();
    else if (!loaded) setTimeout(() => say(rt.vill[0], 'Gõ phím để xây làng nhé!', 6000), 800);
    requestAnimationFrame(frame);

    // dùng cho kiểm thử
    window.__langgo = { keyIn, openChest, openCollection, get state() { return S; }, rt, spawnChest, startJourney, openStations, boardTrain, chestFx, toast, setSeason, season, seasonOf, event: testEvent, openHomePick, openJourney, openPassport, drawPassport, openWeekly, drawWeekly, weekStats, sfx: SFX, music: MUSIC, sanitize, toggleMute, openMarket, isMarketDay, render, ev: EV, openPreviewList, startPreview, shiftPreview, stopPreview };
  }
  init();
})();
