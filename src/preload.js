const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('langgo', {
  onKeys: (cb) => ipcRenderer.on('keys', (_e, n) => cb(n)),
  onOpenCollection: (cb) => ipcRenderer.on('open-collection', () => cb()),
  onResetRequest: (cb) => ipcRenderer.on('reset-request', () => cb()),
  onOpenPreview: (cb) => ipcRenderer.on('open-preview', () => cb()),
  onToggleMute: (cb) => ipcRenderer.on('toggle-mute', () => cb()),
  onFlush: (cb) => ipcRenderer.on('flush', () => cb()), // app sắp thoát: lưu ngay
  onHook: (cb) => ipcRenderer.on('hook', (_e, ok) => cb(ok)), // bộ đếm phím vừa gắn lại
  loadState: () => ipcRenderer.invoke('load-state'), // {state, note}
  saveState: (s) => ipcRenderer.invoke('save-state', s),
  hookStatus: () => ipcRenderer.invoke('hook-status'),
  quarantineSave: () => ipcRenderer.invoke('quarantine-save'),
  firstRun: () => ipcRenderer.invoke('first-run'), // lần đầu chạy: main đã bật khởi động cùng Windows
  setMouse: (interactive) => ipcRenderer.send('set-mouse', interactive),
  dragBy: (dx, dy) => ipcRenderer.send('drag-by', dx, dy),
  hideWindow: () => ipcRenderer.send('hide-window'),
  showWindow: () => ipcRenderer.send('show-window'),
  onMini: (cb) => ipcRenderer.on('mini', (_e, on) => cb(on)),
  openWiki: (title) => ipcRenderer.invoke('open-wiki', title),
  searchImages: (q) => ipcRenderer.invoke('search-images', q),
  savePassport: (dataUrl, kind) => ipcRenderer.invoke('save-passport', dataUrl, kind === 'week' ? 'week' : 'passport'),
  copyPassport: (dataUrl) => ipcRenderer.invoke('copy-passport', dataUrl),
});
