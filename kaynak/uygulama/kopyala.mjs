// Sitedeki oyunu uygulama klasörüne kopyalar: node kopyala.mjs <site kökü> <hedef>
import fs from 'node:fs'; import path from 'node:path';
const [, , kok, hedef] = process.argv; fs.rmSync(hedef, { recursive: true, force: true }); fs.mkdirSync(hedef, { recursive: true });
for (const ad of fs.readdirSync(kok)) if (/^(oyna|assets|v|LISANSLAR\.txt|simge.*\.(png|svg)|archivo.*\.woff2)$/.test(ad)) fs.cpSync(path.join(kok, ad), path.join(hedef, ad), { recursive: true });
fs.writeFileSync(path.join(hedef, 'index.html'), '<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Bakımcı Simülatör</title><style>html{background:#22303a}</style><script>location.replace("oyna/index.html")</script></html>');
