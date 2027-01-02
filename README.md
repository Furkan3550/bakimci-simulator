# Bakımcı Simülatör

Endüstriyel bakımı oynayarak öğreten, ücretsiz 3B oyun. Kurulum gerekmez, tarayıcıda açılır.

**Oyna:** https://furkan3550.github.io/bakimci-simulator/

- Sekiz fabrika, 29 makine, 112 bakım ve arıza işi
- Her makinede dört bölüm: parçalarını tanı, çalıştır, bakımını yap, arızasını bul
- Her tamirde gerçek sıra: durdur, kilitle, etiketle, enerjinin kesildiğini ölç, tamir et, dene, devreye al
- Çekici ve dorseyle yükleme ve teslimat görevi
- Telefonda, tablette ve bilgisayarda çalışır. Türkçe seslendirme vardır

Oyundaki fabrikalar hayalîdir, gerçek bir şirketle bağlantısı yoktur. Gerçek makinede yetkili kişi ve üreticinin kılavuzu esastır.

## Klasörler

| Klasör | İçinde ne var |
| --- | --- |
| `oyna/`, `assets/`, `v/` | Oyunun yayındaki hali (kod, modeller, sesler) |
| `rehber/` | Makine rehberi ve sözlük sayfaları |
| `kaynak/src` | Oyunun kaynak kodu (three.js) |
| `kaynak/tools` | Modelleri üreten Blender betikleri, paketleme ve ses üretimi |
| `kaynak/site` | Site sayfalarını üreten betik |
| `kaynak/uygulama` | Android ve Windows uygulama kabukları |

Derlemek için: `cd kaynak && npm install && ln -s ../../v statik/v && npx vite build && node site/site.mjs`

Kullanılan açık kaynaklı parçalar ve lisansları [LISANSLAR.txt](LISANSLAR.txt) dosyasındadır.
