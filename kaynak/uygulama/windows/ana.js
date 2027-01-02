// Windows uygulaması: oyun dosyalarını bilgisayardan okur, internet istemez. Çift ekran kartlı dizüstünde güçlü kartı ister.
const { app, BrowserWindow, protocol, net, Menu, shell } = require('electron'); const path = require('node:path'), { pathToFileURL } = require('node:url');
app.commandLine.appendSwitch('force_high_performance_gpu'); app.commandLine.appendSwitch('ignore-gpu-blocklist'); app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required');
protocol.registerSchemesAsPrivileged([{ scheme: 'oyun', privileges: { standard: true, secure: true, supportFetchAPI: true, stream: true, corsEnabled: true } }]);
const KOK = path.join(__dirname, 'oyun'); let p = null; if (!app.requestSingleInstanceLock()) app.quit(); app.on('second-instance', () => { if (p) { p.isMinimized() && p.restore(); p.focus(); } });
app.whenReady().then(() => {
  protocol.handle('oyun', r => { const u = new URL(r.url); let y = decodeURIComponent(u.pathname); if (y.endsWith('/')) y += 'index.html'; const d = path.normalize(path.join(KOK, y)); if (!d.startsWith(KOK)) return new Response('yok', { status: 404 }); return net.fetch(pathToFileURL(d).toString()); });
  Menu.setApplicationMenu(null); p = new BrowserWindow({ width: 1280, height: 760, minWidth: 800, minHeight: 500, backgroundColor: '#22303a', show: false, icon: path.join(KOK, 'simge-512.png'), webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true, backgroundThrottling: true } }); p.maximize(); p.show();
  p.webContents.setWindowOpenHandler(({ url }) => { if (/^https:/.test(url)) shell.openExternal(url); return { action: 'deny' }; }); p.webContents.on('before-input-event', (e, g) => { if (g.type === 'keyDown' && (g.key === 'F11' || (g.alt && g.key === 'Enter'))) { p.setFullScreen(!p.isFullScreen()); e.preventDefault(); } }); p.loadURL('oyun://bakimci/oyna/index.html');
}); app.on('window-all-closed', () => app.quit());
