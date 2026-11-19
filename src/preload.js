const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('langgo', {
  onKeys: (cb) => ipcRenderer.on('keys', (_e, n) => cb(n)),
  onOpenCollection: (cb) => ipcRenderer.on('open-collection', () => cb()),
  onResetRequest: (cb) => ipcRenderer.on('reset-request', () => cb()),
  onOpenPreview: (cb) => ipcRenderer.on('open-preview', () => cb()),
  loadState: () => ipcRenderer.invoke('load-state'),
  saveState: (s) => ipcRenderer.invoke('save-state', s),
  hookStatus: () => ipcRenderer.invoke('hook-status'),
  setMouse: (interactive) => ipcRenderer.send('set-mouse', interactive),
  dragBy: (dx, dy) => ipcRenderer.send('drag-by', dx, dy),
  hideWindow: () => ipcRenderer.send('hide-window'),
  showWindow: () => ipcRenderer.send('show-window'),
  onMini: (cb) => ipcRenderer.on('mini', (_e, on) => cb(on)),
  openWiki: (title) => ipcRenderer.send('open-wiki', title),
  searchImages: (q) => ipcRenderer.send('search-images', q),
  savePassport: (dataUrl, kind) => ipcRenderer.invoke('save-passport', dataUrl, kind === 'week' ? 'week' : 'passport'),
  copyPassport: (dataUrl) => ipcRenderer.invoke('copy-passport', dataUrl),
});
