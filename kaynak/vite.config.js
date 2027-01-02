import { defineConfig } from 'vite'; import { resolve } from 'node:path';
const S = process.env.SURUM || String(Math.floor(Date.now() / 1000));
export default defineConfig({ base: './', define: { __SURUM__: JSON.stringify(S) }, publicDir: 'statik', server: { fs: { strict: false } }, build: { outDir: 'cikti', emptyOutDir: true, target: 'es2022', chunkSizeWarningLimit: 2000, rollupOptions: { input: { oyna: resolve('oyna/index.html') } } } });
