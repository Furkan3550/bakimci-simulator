// Windows uygulaması: oyun dosyalarını bilgisayardan okur, internet istemez. Çift ekran kartlı dizüstünde güçlü kartı ister.
const { app, BrowserWindow, protocol, net, Menu, shell } = require('electron');
const path = require('node:path'), fs = require('node:fs'), { pathToFileURL } = require('node:url');
const DENEME = process.argv.includes('--deneme'), KOK = path.join(__dirname, 'oyun');
app.commandLine.appendSwitch('force_high_performance_gpu');
app.commandLine.appendSwitch('ignore-gpu-blocklist');
app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required');
if (DENEME) app.commandLine.appendSwitch('enable-unsafe-swiftshader');
protocol.registerSchemesAsPrivileged([{ scheme: 'oyun', privileges: { standard: true, secure: true, supportFetchAPI: true, stream: true, corsEnabled: true } }]);
let p = null;
if (!app.requestSingleInstanceLock()) app.quit();
app.on('second-instance', () => { if (p) { if (p.isMinimized()) p.restore(); p.focus(); } });
app.whenReady().then(() => {
  protocol.handle('oyun', r => {
    let y = decodeURIComponent(new URL(r.url).pathname); if (y.endsWith('/')) y += 'index.html';
    const d = path.normalize(path.join(KOK, y)); if (!d.startsWith(KOK)) return new Response('yok', { status: 404 });
    return net.fetch(pathToFileURL(d).toString(), { headers: r.headers });
  });
  Menu.setApplicationMenu(null);
  p = new BrowserWindow({ width: 1280, height: 760, minWidth: 800, minHeight: 500, backgroundColor: '#22303a', show: false, icon: path.join(__dirname, 'simge.png'), webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true } });
  if (!DENEME) p.maximize(); p.show();
  p.webContents.setWindowOpenHandler(({ url }) => { if (/^https:/.test(url)) shell.openExternal(url); else if (/LISANSLAR\.txt$/.test(url)) shell.openPath(path.join(KOK, 'LISANSLAR.txt')); return { action: 'deny' }; });
  p.webContents.on('before-input-event', (e, g) => { if (g.type === 'keyDown' && (g.key === 'F11' || (g.alt && g.key === 'Enter'))) { p.setFullScreen(!p.isFullScreen()); e.preventDefault(); } });
  p.loadURL('oyun://bakimci/oyna/index.html'); if (DENEME) deneme();
});
app.on('window-all-closed', () => app.quit());
// Derleme sunucusunda duman testi: oyunu açar, başlatır, ekran görüntüsünü ve durumu dosyaya yazar
async function deneme() {
  const L = [], bek = ms => new Promise(r => setTimeout(r, ms)), js = k => p.webContents.executeJavaScript(k).catch(e => 'HATA ' + e.message), yaz = (ad, v) => fs.writeFileSync(path.join(process.cwd(), ad), v);
  p.webContents.on('console-message', e => { if (e.level === 'error') L.push(e.message); });
  for (let i = 0; i < 180 && !(await js('!!window.hazir')); i++) await bek(500);
  await bek(2500); yaz('deneme1.png', (await p.webContents.capturePage()).toPNG());
  await js("document.querySelector('#menu .dg.ana').click()"); await bek(9000); yaz('deneme2.png', (await p.webContents.capturePage()).toPNG());
  yaz('deneme.txt', JSON.stringify({ hazir: await js('window.hazir'), kip: await js('__o.kip'), fps: await js('Math.round(__o.M.fps)'), kalite: await js('__o.M.kalite'), hata: L }, null, 1)); app.exit(0);
}
