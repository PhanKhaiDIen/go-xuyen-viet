// Làng Gõ - tiến trình chính (Electron)
// Quyền riêng tư: ứng dụng CHỈ ĐẾM số lần nhấn phím. Không đọc mã phím,
// không ghi lại nội dung bạn gõ, không gửi dữ liệu đi đâu cả.

const { app, BrowserWindow, Tray, Menu, ipcMain, screen, nativeImage, shell, dialog, clipboard, ClipboardItem } = require('electron');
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

const saveFile = () => path.join(app.getPath('userData'), 'lang-go-save.json');

// Chỉ cho chạy một bản duy nhất
if (!app.requestSingleInstanceLock()) {
  app.quit();
}

const winSize = () => (mini ? { width: MINI, height: MINI } : { width: WIN_W, height: WIN_H });

function placeWindow() {
  const { workArea } = screen.getPrimaryDisplay();
  const { width, height } = winSize();
  fullPos = null;
  // Góc phải dưới, nằm ngay trên thanh taskbar
  const x = workArea.x + workArea.width - width - 12;
  const y = workArea.y + workArea.height - height;
  win.setBounds({ x, y, width, height });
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
    win.setBounds({ ...pos, width, height });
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
    focusable: true,
    alwaysOnTop: true,
    backgroundColor: '#00000000',
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
      backgroundThrottling: false,
    },
  });
  win.setAlwaysOnTop(true, 'screen-saver');
  win.setVisibleOnAllWorkspaces(true);
  // Vùng trong suốt cho chuột đi xuyên qua; renderer bật lại khi rê vào làng
  win.setIgnoreMouseEvents(true, { forward: true });
  placeWindow();
  win.loadFile(path.join(__dirname, 'renderer', 'index.html'));
}

function startKeyHook() {
  try {
    const { uIOhook } = require('uiohook-napi');
    uIOhook.on('keydown', () => {
      // Cố ý không đọc e.keycode: chỉ đếm số lần nhấn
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

function makeTrayIcon() {
  const p = path.join(__dirname, '..', 'assets', 'tray.png');
  const img = nativeImage.createFromPath(p);
  return img.isEmpty() ? nativeImage.createEmpty() : img;
}

// Giới thiệu: phiên bản, tác giả, bản quyền, cam kết riêng tư
function showAbout() {
  dialog.showMessageBox({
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
      { label: 'Ẩn hẳn (bấm biểu tượng này để hiện lại)', click: () => win.hide() },
      { label: 'Bộ sưu tập', click: () => { setMini(false); send('open-collection')(); } },
      { label: 'Xem thử các tỉnh', click: () => { setMini(false); send('open-preview')(); } },
      { label: 'Đưa làng về góc phải', click: placeWindow },
      { type: 'separator' },
      {
        label: 'Khởi động cùng Windows',
        type: 'checkbox',
        checked: app.getLoginItemSettings().openAtLogin,
        click: (item) => app.setLoginItemSettings({ openAtLogin: item.checked }),
      },
      { label: 'Xây lại làng từ đầu', click: send('reset-request') },
      { type: 'separator' },
      { label: 'Giới thiệu Làng Gõ', click: showAbout },
      { label: 'Thoát', click: () => app.quit() },
    ])
  );
  tray.on('click', toggleVillage);
}

// ---- IPC ----
ipcMain.handle('load-state', () => {
  try {
    return JSON.parse(fs.readFileSync(saveFile(), 'utf8'));
  } catch {
    return null;
  }
});

ipcMain.handle('save-state', (_e, state) => {
  try {
    const tmp = saveFile() + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(state));
    fs.renameSync(tmp, saveFile());
    return true;
  } catch (err) {
    console.error(err);
    return false;
  }
});

ipcMain.handle('hook-status', () => hookOk);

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
ipcMain.on('open-wiki', (_e, title) => {
  if (typeof title !== 'string' || !title || title.length > 200) return;
  shell.openExternal('https://vi.wikipedia.org/wiki/' + encodeURIComponent(title.replace(/ /g, '_')));
});

// Bấm công trình đã xây → mở trình duyệt mặc định ở tab Hình ảnh của Google.
// Chỉ nhận chuỗi tên (không nhận URL) để renderer không mở được địa chỉ tuỳ ý.
ipcMain.on('search-images', (_e, query) => {
  if (typeof query !== 'string') return;
  const q = query.replace(/\s+/g, ' ').trim().slice(0, 120);
  if (!q) return;
  shell.openExternal('https://www.google.com/search?tbm=isch&q=' + encodeURIComponent(q));
});

// Hộ chiếu: renderer vẽ ảnh PNG rồi gửi sang để LƯU ra file người dùng chọn hoặc CHÉP vào clipboard.
// Ảnh không rời khỏi máy; chỉ nhận đúng data URL PNG, giải mã lại qua nativeImage trước khi ghi.
const pngOf = (dataUrl) => {
  if (typeof dataUrl !== 'string' || !dataUrl.startsWith('data:image/png;base64,') || dataUrl.length > 8e6) return null;
  const img = nativeImage.createFromDataURL(dataUrl);
  return img.isEmpty() ? null : img;
};
ipcMain.handle('save-passport', async (_e, dataUrl, kind) => {
  const img = pngOf(dataUrl);
  if (!img || !win) return null;
  const d = new Date();
  const ymd = `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}`;
  const r = await dialog.showSaveDialog(win, {
    title: kind === 'week' ? 'Lưu ảnh tổng kết tuần Làng Gõ' : 'Lưu ảnh hộ chiếu Làng Gõ',
    defaultPath: path.join(app.getPath('pictures'), `${kind === 'week' ? 'tong-ket-tuan' : 'ho-chieu'}-lang-go-${ymd}.png`),
    filters: [{ name: 'Ảnh PNG', extensions: ['png'] }],
  });
  if (r.canceled || !r.filePath) return null;
  try {
    fs.writeFileSync(r.filePath, img.toPNG());
    shell.showItemInFolder(r.filePath);
    return r.filePath;
  } catch (err) {
    console.error(err);
    return null;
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

// Kéo làng sang trái/phải bằng tay cầm
ipcMain.on('drag-by', (_e, dx, dy) => {
  if (!win) return;
  const b = win.getBounds();
  win.setBounds({ x: Math.round(b.x + dx), y: Math.round(b.y + dy), ...winSize() });
});

app.whenReady().then(() => {
  if (process.platform === 'win32') app.setAppUserModelId('com.phankhaidien.langgo');
  createWindow();
  createTray();
  startKeyHook();
  screen.on('display-metrics-changed', placeWindow);
});

// Mở lại Làng Gõ từ Start menu / shortcut khi đang chạy → hiện làng đầy đủ
app.on('second-instance', () => setMini(false));

app.on('before-quit', () => {
  try {
    require('uiohook-napi').uIOhook.stop();
  } catch {}
});

app.on('window-all-closed', () => app.quit());
