// Làng Gõ - tiến trình chính (Electron)
// Quyền riêng tư: ứng dụng CHỈ ĐẾM số lần nhấn phím. Không đọc mã phím,
// không ghi lại nội dung bạn gõ, không gửi dữ liệu đi đâu cả.

const { app, BrowserWindow, Tray, Menu, ipcMain, screen, nativeImage, shell } = require('electron');
const path = require('path');
const fs = require('fs');

const WIN_W = 850; // khớp W = 425 logic trong game.js (x2)
const WIN_H = 164;

let win = null;
let tray = null;
let pendingKeys = 0;
let hookOk = false;

const saveFile = () => path.join(app.getPath('userData'), 'lang-go-save.json');

// Chỉ cho chạy một bản duy nhất
if (!app.requestSingleInstanceLock()) {
  app.quit();
}

function placeWindow() {
  const { workArea } = screen.getPrimaryDisplay();
  // Góc phải dưới, nằm ngay trên thanh taskbar
  const x = workArea.x + workArea.width - WIN_W - 12;
  const y = workArea.y + workArea.height - WIN_H;
  win.setBounds({ x, y, width: WIN_W, height: WIN_H });
}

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

function createTray() {
  tray = new Tray(makeTrayIcon());
  tray.setToolTip('Làng Gõ');
  const send = (ch) => () => win && win.webContents.send(ch);
  tray.setContextMenu(
    Menu.buildFromTemplate([
      { label: 'Hiện / Ẩn làng', click: () => (win.isVisible() ? win.hide() : win.show()) },
      { label: 'Bộ sưu tập', click: send('open-collection') },
      { label: 'Xem thử các tỉnh', click: () => { win.show(); send('open-preview')(); } },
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
      { label: 'Thoát', click: () => app.quit() },
    ])
  );
  tray.on('click', () => (win.isVisible() ? win.hide() : win.show()));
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

// Nút ẩn trên HUD: ẩn cửa sổ, vẫn đếm phím. Lần đầu mỗi phiên nhắc cách hiện lại qua khay.
let hideHinted = false;
ipcMain.on('hide-window', () => {
  if (!win) return;
  win.setIgnoreMouseEvents(true, { forward: true }); // hiện lại thì không chặn chuột vùng trong suốt
  win.hide();
  if (!hideHinted && tray) {
    hideHinted = true;
    tray.displayBalloon({ title: 'Làng Gõ đã ẩn', content: 'Vẫn đếm phím. Bấm biểu tượng Làng Gõ ở khay để hiện lại.' });
  }
});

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

// Kéo làng sang trái/phải bằng tay cầm
ipcMain.on('drag-by', (_e, dx, dy) => {
  if (!win) return;
  const b = win.getBounds();
  win.setBounds({ x: Math.round(b.x + dx), y: Math.round(b.y + dy), width: WIN_W, height: WIN_H });
});

app.whenReady().then(() => {
  if (process.platform === 'win32') app.setAppUserModelId('com.letranlaw.langgo');
  createWindow();
  createTray();
  startKeyHook();
  screen.on('display-metrics-changed', placeWindow);
});

app.on('second-instance', () => win && win.show());

app.on('before-quit', () => {
  try {
    require('uiohook-napi').uIOhook.stop();
  } catch {}
});

app.on('window-all-closed', () => app.quit());
