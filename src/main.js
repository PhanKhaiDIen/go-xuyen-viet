// Làng Gõ - tiến trình chính (Electron)
// Quyền riêng tư: ứng dụng CHỈ ĐẾM số lần nhấn phím. Không đọc mã phím,
// không ghi lại nội dung bạn gõ, không gửi dữ liệu đi đâu cả.

const { app, BrowserWindow, Tray, Menu, ipcMain, screen, nativeImage, shell, dialog, clipboard, ClipboardItem, powerMonitor } = require('electron');
const path = require('path');
const fs = require('fs');

const WIN_W = 850; // khớp W = 425 logic trong game.js (x2)
const WIN_H = 164;
// Nút ẩn trên HUD thu làng thành một nút ngôi nhà nhỏ (không ẩn hẳn) để người dùng không rành máy
// vẫn thấy chỗ bấm mở lại; nút neo theo góc phải dưới của làng.
const MINI = 48;
let mini = false;
let fullPos = null; // chỗ làng đứng trước khi thu nhỏ → mở lại đúng chỗ (tránh lệch dần do làm tròn DPI)

let win = null;
let tray = null;
let pendingKeys = 0;
let hookOk = false;
let uIOhook = null;

const saveFile = () => path.join(app.getPath('userData'), 'lang-go-save.json');
const bakFile = () => saveFile().replace(/\.json$/, '.bak.json');
const settingsFile = () => path.join(app.getPath('userData'), 'settings.json');

// Chỉ cho chạy một bản duy nhất
if (!app.requestSingleInstanceLock()) {
  app.exit(0); // bản thứ hai: thoát ngay (quit() vẫn chạy tiếp code bên dưới)
}
// Hồ sơ chuyển vùng (roaming): cache của Chromium không nên đi theo %APPDATA% giữa các máy
try {
  const local = process.env.LOCALAPPDATA || app.getPath('temp');
  app.setPath('sessionData', path.join(local, 'Lang Go'));
} catch (err) { console.error(err); }

// ---- cài đặt nhỏ của main (vị trí làng, chống lộ khi chia sẻ màn hình) ----
let settings = { pos: null, protect: false };
try { settings = { ...settings, ...JSON.parse(fs.readFileSync(settingsFile(), 'utf8')) }; } catch {}
let settingsTimer = null;
function saveSettings() {
  clearTimeout(settingsTimer);
  settingsTimer = setTimeout(() => {
    try { fs.writeFileSync(settingsFile(), JSON.stringify(settings)); } catch {}
  }, 500);
}

const winSize = () => (mini ? { width: MINI, height: MINI } : { width: WIN_W, height: WIN_H });

// Kẹp khung cửa sổ vào vùng làm việc của màn hình gần nhất (không để làng rơi ra ngoài màn / màn đã rút)
function clampBounds(b) {
  const d = screen.getDisplayMatching(b) || screen.getPrimaryDisplay();
  const wa = d.workArea;
  const x = Math.min(Math.max(b.x, wa.x), wa.x + wa.width - b.width);
  const y = Math.min(Math.max(b.y, wa.y), wa.y + wa.height - b.height);
  return { x, y, width: b.width, height: b.height };
}

function placeWindow(corner) {
  const { width, height } = winSize();
  fullPos = null;
  if (!corner && settings.pos && Number.isFinite(settings.pos.x) && Number.isFinite(settings.pos.y)) {
    win.setBounds(clampBounds({ ...settings.pos, width, height }));
    return;
  }
  // Góc phải dưới, nằm ngay trên thanh taskbar của màn hình chính
  const { workArea } = screen.getPrimaryDisplay();
  const x = workArea.x + workArea.width - width - 12;
  const y = workArea.y + workArea.height - height;
  win.setBounds({ x, y, width, height });
  settings.pos = { x, y };
  saveSettings();
}
// Màn hình đổi (rút / cắm, đổi DPI): giữ chỗ cũ nếu còn nhìn thấy, chỉ kẹp vào màn gần nhất
function onDisplayChanged() {
  if (!win || win.isDestroyed()) return;
  win.setBounds(clampBounds(win.getBounds()));
}

// Đổi giữa làng đầy đủ và nút thu nhỏ, giữ nguyên góc phải dưới (chỗ người dùng đã kéo làng tới).
function setMini(on) {
  if (!win) return;
  if (mini !== on) {
    const b = win.getBounds();
    const right = b.x + b.width, bottom = b.y + b.height;
    if (on) fullPos = { x: b.x, y: b.y };
    mini = on;
    win.webContents.send('mini', on); // renderer đổi giao diện trước khi cửa sổ đổi cỡ
    const { width, height } = winSize();
    const pos = !on && fullPos ? fullPos : { x: right - width, y: bottom - height };
    fullPos = on ? fullPos : null;
    win.setBounds(clampBounds({ ...pos, width, height }));
    win.setIgnoreMouseEvents(true, { forward: true }); // renderer bật lại khi rê chuột vào nút / làng
  }
  win.show();
}
const toggleVillage = () => setMini(win.isVisible() && !mini);

function createWindow() {
  win = new BrowserWindow({
    width: WIN_W,
    height: WIN_H,
    frame: false,
    transparent: true,
    resizable: false,
    skipTaskbar: true,
    hasShadow: false,
    // KHÔNG nhận focus: bấm vào làng thì chữ gõ tiếp vẫn vào Word / Outlook đang mở
    focusable: false,
    alwaysOnTop: true,
    backgroundColor: '#00000000',
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
      backgroundThrottling: false,
      spellcheck: false, // không tải từ điển từ mạng
    },
  });
  win.setAlwaysOnTop(true, 'screen-saver');
  win.setVisibleOnAllWorkspaces(true);
  // Không lộ làng khi chia sẻ màn hình / ghi hình (tắt được ở menu khay cho người muốn quay clip)
  win.setContentProtection(settings.protect === true);
  // Vùng trong suốt cho chuột đi xuyên qua; renderer bật lại khi rê vào làng
  win.setIgnoreMouseEvents(true, { forward: true });
  // Kéo thả file vào làng / link lạ không được đổi trang hay mở cửa sổ mới
  win.webContents.on('will-navigate', (e) => e.preventDefault());
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
  placeWindow();
  win.loadFile(path.join(__dirname, 'renderer', 'index.html'));
}

// ---- bộ đếm phím ----
// Đếm lúc NHẢ phím (keyup): giữ phím không bị lặp tự động; vẫn không đọc mã phím.
// Bộ gõ tiếng Việt (Unikey / EVKey) bỏ dấu bằng cách bơm thêm Backspace + ký tự giả, LỒNG trong lúc phím thật đang giữ:
// cặp nhấn → nhả của phím bơm (1) cùng hoặc kề bước đồng hồ sự kiện (e.time nhảy ~15,6 ms) VÀ (2) tới JS sát nhau
// < 2 ms (đo bằng đồng hồ chính xác lúc nhận). Phím người thật giữ ≥ 30 ms nên luôn trượt ít nhất một điều kiện.
// Mỗi lần nhả xét lần nhấn MỚI NHẤT trước (phím bơm), không phải thì ghép với lần nhấn CŨ NHẤT (gõ chồng phím vẫn đủ).
// Mô phỏng: docs/sim-dem-phim.js (quy tắc B, `node docs/sim-dem-phim.js`) — đúng 100 % khi main rảnh; ghi save đã chuyển sang bất đồng bộ
// để main hầu như không bận.
const { performance } = require('perf_hooks');
const downs = []; // mốc nhấn chưa được nhả: {t: e.time, r: lúc nhận} (không biết phím nào — chỉ thời gian)
const evTime = (e) => (e && Number.isFinite(e.time) ? e.time : Date.now());
function startKeyHook() {
  try {
    uIOhook = require('uiohook-napi').uIOhook;
    uIOhook.on('keydown', (e) => {
      downs.push({ t: evTime(e), r: performance.now() });
      if (downs.length > 8) downs.shift(); // giữ phím lặp tự động: chỉ giữ các mốc mới
    });
    uIOhook.on('keyup', (e) => {
      const t = evTime(e), r = performance.now();
      while (downs.length && (t - downs[0].t > 1500 || t - downs[0].t < -1000)) downs.shift(); // mốc quá cũ / đồng hồ quay vòng
      const last = downs[downs.length - 1];
      if (last && t - last.t >= 0 && t - last.t <= 16 && r - last.r < 2) { downs.pop(); return; } // phím bơm của bộ gõ
      downs.shift(); // phím người thật: ghép với lần nhấn cũ nhất
      if (downs.length > 3) downs.length = 0; // còn > 3 mốc chưa nhả = mốc lặp của phím vừa giữ, bỏ hết
      pendingKeys++;
    });
    uIOhook.start();
    hookOk = true;
  } catch (err) {
    console.error('Không bật được bộ đếm phím toàn hệ thống:', err);
    hookOk = false;
  }
  // Gửi số phím theo lô, 20 lần mỗi giây
  setInterval(() => {
    if (pendingKeys > 0 && win && !win.isDestroyed()) {
      win.webContents.send('keys', pendingKeys);
      pendingKeys = 0;
    }
  }, 50);
}
// Windows có thể gỡ hook bàn phím sau khi máy ngủ / mở khoá → gắn lại
function restartKeyHook() {
  if (!uIOhook) return;
  try { uIOhook.stop(); } catch {}
  try { uIOhook.start(); hookOk = true; } catch (err) { console.error(err); hookOk = false; }
  if (win && !win.isDestroyed()) win.webContents.send('hook', hookOk);
}

function makeTrayIcon() {
  const p = path.join(__dirname, '..', 'assets', 'tray.png');
  const img = nativeImage.createFromPath(p);
  return img.isEmpty() ? nativeImage.createEmpty() : img;
}

// Giới thiệu: phiên bản, tác giả, bản quyền, cam kết riêng tư
function showAbout() {
  dialog.showMessageBox(win, {
    type: 'info',
    title: 'Giới thiệu Làng Gõ',
    message: `Làng Gõ ${app.getVersion()}`,
    detail: [
      'Ngôi làng pixel trên taskbar, lớn lên theo từng phím bạn gõ.',
      '',
      'Tác giả: PhanKhaiDIen',
      '© 2026 PhanKhaiDIen. Bảo lưu mọi quyền.',
      'Được tải và dùng miễn phí cho mục đích cá nhân. Không được sao chép, sửa đổi hay phát hành lại khi chưa có sự đồng ý của tác giả.',
      '',
      'Quyền riêng tư: Làng Gõ chỉ ĐẾM số lần nhấn phím, không đọc phím nào được bấm, không lưu nội dung bạn gõ và không gửi dữ liệu đi đâu. Tiến độ lưu trong máy bạn.',
      'Lưu ý: Windows không cho đếm phím gõ vào cửa sổ đang chạy quyền Quản trị (Run as administrator).',
      '',
      'Phông chữ Tiny5 (SIL Open Font License).',
    ].join('\n'),
    buttons: ['Đóng'],
  });
}

function createTray() {
  tray = new Tray(makeTrayIcon());
  tray.setToolTip('Làng Gõ');
  const send = (ch) => () => win && win.webContents.send(ch);
  tray.setContextMenu(
    Menu.buildFromTemplate([
      { label: 'Hiện / Thu nhỏ làng', click: toggleVillage },
      { label: 'Ẩn hẳn (bấm ngôi nhà cạnh đồng hồ để hiện lại)', click: () => { if (!mini) setMini(true); win.hide(); } },
      { label: 'Tắt / bật tiếng', click: send('toggle-mute') },
      { label: 'Bộ sưu tập', click: () => { setMini(false); send('open-collection')(); } },
      { label: 'Xem thử các tỉnh', click: () => { setMini(false); send('open-preview')(); } },
      { label: 'Đưa làng về góc phải', click: () => placeWindow(true) },
      { type: 'separator' },
      {
        label: 'Khởi động cùng Windows',
        type: 'checkbox',
        checked: app.getLoginItemSettings().openAtLogin,
        click: (item) => app.setLoginItemSettings({ openAtLogin: item.checked }),
      },
      {
        label: 'Ẩn làng khi chia sẻ / chụp màn hình',
        type: 'checkbox',
        checked: settings.protect === true,
        click: (item) => { settings.protect = item.checked; saveSettings(); if (win) win.setContentProtection(item.checked); },
      },
      { label: 'Xây lại làng từ đầu', click: () => { setMini(false); send('reset-request')(); } },
      { type: 'separator' },
      { label: 'Giới thiệu Làng Gõ', click: showAbout },
      { label: 'Thoát', click: () => app.quit() },
    ])
  );
  tray.on('click', toggleVillage);
}

// ---- IPC ----
// Đọc save: file hỏng thì đổi tên giữ lại rồi thử bản sao lưu; trả về {state, note} để renderer báo cho người dùng
ipcMain.handle('load-state', () => {
  const read = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
  if (!fs.existsSync(saveFile())) { // file chính mất (OneDrive / diệt virus) mà còn .bak thì dùng .bak
    try { return { state: read(bakFile()), note: 'bak' }; } catch { return { state: null, note: 'missing' }; }
  }
  try {
    return { state: read(saveFile()), note: null };
  } catch (err) {
    console.error('Save hỏng:', err);
    try { fs.renameSync(saveFile(), saveFile().replace(/\.json$/, `.hong-${Date.now()}.json`)); } catch {}
    try {
      return { state: read(bakFile()), note: 'bak' };
    } catch {
      return { state: null, note: 'corrupt' };
    }
  }
});

// Ghi save: ghi file tạm + fsync, giữ bản cũ làm .bak rồi mới đổi tên (mất điện giữa chừng vẫn còn một bản lành)
// Bất đồng bộ: ghi + fsync không chặn tiến trình chính (bộ đếm phím chạy ở đây, chặn thì sự kiện phím bị dồn)
let saving = Promise.resolve();
ipcMain.handle('save-state', (_e, state) => {
  const myFlush = flushResolve; // lần lưu cuối khi thoát (null với lần lưu định kỳ)
  const job = saving.then(async () => {
    const tmp = saveFile() + '.tmp';
    const fh = await fs.promises.open(tmp, 'w');
    try {
      await fh.writeFile(JSON.stringify(state));
      await fh.sync();
    } finally {
      await fh.close();
    }
    if (fs.existsSync(saveFile())) await fs.promises.copyFile(saveFile(), bakFile());
    await fs.promises.rename(tmp, saveFile());
    if (myFlush) myFlush();
    return true;
  }).catch((err) => { console.error(err); return false; });
  saving = job; // lần lưu sau đợi lần trước xong (không ghi chồng file tạm)
  return job;
});

ipcMain.handle('hook-status', () => hookOk);
ipcMain.handle('first-run', () => { const f = !!settings.firstRun; settings.firstRun = false; saveSettings(); return f; });

// Save đọc được JSON nhưng nội dung không dùng được: đổi tên giữ lại trước khi renderer lưu làng mới đè lên
ipcMain.handle('quarantine-save', () => {
  try { if (fs.existsSync(saveFile())) fs.renameSync(saveFile(), saveFile().replace(/\.json$/, `.hong-${Date.now()}.json`)); return true; } catch (err) { console.error(err); return false; }
});

ipcMain.on('set-mouse', (_e, interactive) => {
  if (!win) return;
  if (interactive) win.setIgnoreMouseEvents(false);
  else win.setIgnoreMouseEvents(true, { forward: true });
});

// Nút ẩn trên HUD → thu thành nút ngôi nhà (vẫn đếm phím); bấm nút ngôi nhà → mở lại làng.
ipcMain.on('hide-window', () => setMini(true));
ipcMain.on('show-window', () => setMini(false));

// Bấm công trình / món ăn → mở bài Wikipedia tiếng Việt trong trình duyệt mặc định.
// Chỉ nhận TÊN BÀI rồi tự dựng URL vi.wikipedia.org, không mở link tuỳ ý từ renderer.
// Trả về false khi trình duyệt bị chặn (policy công ty) để renderer báo.
ipcMain.handle('open-wiki', async (_e, title) => {
  if (typeof title !== 'string' || !title || title.length > 200) return false;
  try { await shell.openExternal('https://vi.wikipedia.org/wiki/' + encodeURIComponent(title.replace(/ /g, '_'))); return true; } catch (err) { console.error(err); return false; }
});

// Bấm công trình đã xây → mở trình duyệt mặc định ở tab Hình ảnh của Google.
// Chỉ nhận chuỗi tên (không nhận URL) để renderer không mở được địa chỉ tuỳ ý.
ipcMain.handle('search-images', async (_e, query) => {
  if (typeof query !== 'string') return false;
  const q = query.replace(/\s+/g, ' ').trim().slice(0, 120);
  if (!q) return false;
  try { await shell.openExternal('https://www.google.com/search?tbm=isch&q=' + encodeURIComponent(q)); return true; } catch (err) { console.error(err); return false; }
});

// Hộ chiếu: renderer vẽ ảnh PNG rồi gửi sang để LƯU ra file người dùng chọn hoặc CHÉP vào clipboard.
// Ảnh không rời khỏi máy; chỉ nhận đúng data URL PNG, giải mã lại qua nativeImage trước khi ghi.
const pngOf = (dataUrl) => {
  if (typeof dataUrl !== 'string' || !dataUrl.startsWith('data:image/png;base64,') || dataUrl.length > 8e6) return null;
  const img = nativeImage.createFromDataURL(dataUrl);
  return img.isEmpty() ? null : img;
};
// Trả về: đường dẫn (đã lưu) · null (người dùng huỷ) · {error} (không ghi được: ổ đầy, thư mục bị chặn)
ipcMain.handle('save-passport', async (_e, dataUrl, kind) => {
  const img = pngOf(dataUrl);
  if (!img || !win) return { error: 'Ảnh không hợp lệ' };
  const d = new Date();
  const ymd = `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}`;
  let dir;
  try { dir = app.getPath('pictures'); } catch { dir = app.getPath('home'); }
  let r;
  try {
    r = await dialog.showSaveDialog(win, {
      title: kind === 'week' ? 'Lưu ảnh tổng kết tuần Làng Gõ' : 'Lưu ảnh hộ chiếu Làng Gõ',
      defaultPath: path.join(dir, `${kind === 'week' ? 'tong-ket-tuan' : 'ho-chieu'}-lang-go-${ymd}.png`),
      filters: [{ name: 'Ảnh PNG', extensions: ['png'] }],
    });
  } catch (err) {
    console.error(err);
    return { error: 'Không mở được hộp thoại lưu' };
  }
  if (r.canceled || !r.filePath) return null;
  try {
    fs.writeFileSync(r.filePath, img.toPNG());
    shell.showItemInFolder(r.filePath);
    return r.filePath;
  } catch (err) {
    console.error(err);
    return { error: 'Không ghi được vào thư mục này (bị chặn hoặc ổ đĩa đầy), thử chọn thư mục khác' };
  }
});
ipcMain.handle('copy-passport', async (_e, dataUrl) => {
  const img = pngOf(dataUrl);
  if (!img) return false;
  try {
    // Electron 45 bỏ clipboard.writeImage, thay bằng write([ClipboardItem]) kiểu W3C; giữ lối cũ cho bản Electron cũ
    if (typeof clipboard.writeImage === 'function') clipboard.writeImage(img);
    else await clipboard.write([new ClipboardItem({ 'image/png': new Blob([img.toPNG()], { type: 'image/png' }) })]);
    return true;
  } catch (err) {
    console.error(err);
    return false;
  }
});

// Kéo làng bằng tay cầm; chỉ nhận số hợp lệ, kẹp trong màn hình, nhớ chỗ mới
ipcMain.on('drag-by', (_e, dx, dy) => {
  if (!win || !Number.isFinite(dx) || !Number.isFinite(dy)) return;
  const b = win.getBounds();
  const nb = clampBounds({ x: Math.round(b.x + Math.max(-300, Math.min(300, dx))), y: Math.round(b.y + Math.max(-300, Math.min(300, dy))), ...winSize() });
  win.setBounds(nb);
  if (!mini) { settings.pos = { x: nb.x, y: nb.y }; saveSettings(); }
});

app.whenReady().then(() => {
  if (process.platform === 'win32') app.setAppUserModelId('com.phankhaidien.langgo');
  if (!settings.startupSet && !fs.existsSync(saveFile()) && !fs.existsSync(bakFile())) { // lần đầu: bản zip không có lối tắt, tắt máy là quên game
    try { app.setLoginItemSettings({ openAtLogin: true }); } catch {}
    settings.firstRun = true;
  }
  settings.startupSet = true;
  saveSettings();
  createWindow();
  createTray();
  startKeyHook();
  screen.on('display-metrics-changed', onDisplayChanged);
  screen.on('display-removed', onDisplayChanged);
  screen.on('display-added', onDisplayChanged);
  powerMonitor.on('resume', restartKeyHook);
  powerMonitor.on('unlock-screen', restartKeyHook);
});

// Mở lại Làng Gõ từ Start menu / shortcut khi đang chạy → hiện làng đầy đủ
app.on('second-instance', () => setMini(false));

// Thoát: bảo renderer lưu lần cuối (tối đa 800 ms) rồi mới đóng, để không mất 10 giây phím cuối
let flushed = false;
let flushResolve = null;
let flushing = false;
app.on('before-quit', (e) => {
  if (flushing) { e.preventDefault(); return; } // bấm Thoát lần nữa khi đang chờ lưu
  if (flushed || !win || win.isDestroyed()) return;
  e.preventDefault();
  flushed = true;
  flushing = true;
  const done = new Promise((res) => { flushResolve = res; setTimeout(res, 800); });
  try { win.webContents.send('flush'); } catch {}
  done.then(() => {
    flushResolve = null;
    flushing = false;
    try { uIOhook && uIOhook.stop(); } catch {}
    app.quit();
  });
});

app.on('window-all-closed', () => app.quit());
