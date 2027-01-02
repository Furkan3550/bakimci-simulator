// "npx cap add android" sonrası: yatay tam ekran, geri tuşu, simge, açılış rengi, sürüm numarası
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib';
const K = 'android/app/', S = JSON.parse(fs.readFileSync('package.json')).version, no = S.split('.').reduce((a, b) => a * 100 + +b, 0) * 1000 + (+process.env.GITHUB_RUN_NUMBER || 0);
const duzelt = (f, L) => { let t = fs.readFileSync(f, 'utf8'); for (const [a, b] of L) { const y = t.replace(a, b); if (y === t) throw new Error(f + ' içinde bulunamadı: ' + a); t = y; } fs.writeFileSync(f, t); };
duzelt(K + 'build.gradle', [[/versionCode \d+/, 'versionCode ' + no], [/versionName "[^"]+"/, `versionName "${S}"`]]);
duzelt(K + 'src/main/AndroidManifest.xml', [[/<application\b/, '<uses-feature android:glEsVersion="0x00030000" android:required="true" />\n    <application android:appCategory="game"'], [/<activity\b/, '<activity android:screenOrientation="sensorLandscape"']]);
const A = K + 'src/main/java/io/github/furkan3550/bakimci/MainActivity.java'; if (!fs.existsSync(A)) throw new Error('MainActivity yok');
fs.writeFileSync(A, `package io.github.furkan3550.bakimci;

import android.os.Build;
import android.os.Bundle;
import android.view.WindowManager;
import androidx.activity.OnBackPressedCallback;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(p);
        }
        tamEkran();
        // Geri tuşu oyunda Esc gibi çalışır; ana menüdeyken uygulamadan çıkar
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override
            public void handleOnBackPressed() {
                getBridge().getWebView().evaluateJavascript("window.__geri ? window.__geri() : 0", v -> { if (!"1".equals(v)) finish(); });
            }
        });
    }

    @Override
    public void onWindowFocusChanged(boolean odak) {
        super.onWindowFocusChanged(odak);
        if (odak) tamEkran();
    }

    private void tamEkran() {
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        WindowInsetsControllerCompat c = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
        c.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
        c.hide(WindowInsetsCompat.Type.systemBars());
    }
}
`);
// simgeler: simge/<yoğunluk>/*.png -> res/mipmap-<yoğunluk>
for (const d of fs.readdirSync('simge')) for (const f of fs.readdirSync('simge/' + d)) { const h = `${K}src/main/res/mipmap-${d}/`; fs.mkdirSync(h, { recursive: true }); fs.copyFileSync(`simge/${d}/${f}`, h + f); }
const R = K + 'src/main/res/', gez = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? gez(path.join(d, e.name)) : [path.join(d, e.name)]);
for (const f of gez(R)) { if (/ic_launcher_background\.xml$/.test(f) && /values/.test(f)) fs.writeFileSync(f, '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#7A1F2B</color>\n</resources>\n'); }
// açılış ekranı: düz koyu çelik rengi
const duzPng = (r, g, b) => { const crc = b => { let c, t = crc.t ||= Array.from({ length: 256 }, (_, n) => { c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c >>> 0; }); c = 0xffffffff; for (const x of b) c = t[(c ^ x) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; }, p = (ad, v) => { const l = Buffer.alloc(4), q = Buffer.concat([Buffer.from(ad), v]), s = Buffer.alloc(4); l.writeUInt32BE(v.length); s.writeUInt32BE(crc(q)); return Buffer.concat([l, q, s]); }, n = 16, bas = Buffer.alloc(13); bas.writeUInt32BE(n, 0); bas.writeUInt32BE(n, 4); bas[8] = 8; bas[9] = 2; const sat = Buffer.concat([Buffer.from([0]), Buffer.concat(Array(n).fill(Buffer.from([r, g, b])))]); return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), p('IHDR', bas), p('IDAT', zlib.deflateSync(Buffer.concat(Array(n).fill(sat)))), p('IEND', Buffer.alloc(0))]); };
const acilis = duzPng(0x22, 0x30, 0x3a); let n = 0; for (const f of gez(R)) if (/splash\.png$/.test(f)) { fs.writeFileSync(f, acilis); n++; }
console.log('sürüm', S, no, 'açılış resmi', n);
