# Karar günlüğü

## 2026-12-13 — Statik web yığını

HTML5 ve CSS Grid kullanıyoruz. GitHub Pages, web/ içeriğini derleme veya paket kurulumu gerektirmeden sunabilir. Yerleşik video oynatıcı ile zaman çizelgesi geniş ekranda yan yana, telefonda alt alta görünür. Senkronizasyon aşamasında yalın JavaScript ile HTMLMediaElement.currentTime okunabilir ve seeked ile timeupdate olayları izlenebilir. Bu iskelette betik ve video işleme yoktur.

## 2026-12-13 — Veri kaynağının sürümü

[NLR veri sayfasının](https://www.nlr.gov/transportation/battery-failure) Şubat 2024 için sunduğu `battery-failure-databank-revision2-feb24.xlsx` dosyasını kullanıyoruz. Dosya adı Revision 2, içindeki ReadMe başlığı ise Revision 1 diyor. Farkın nedeni doğrulanmadı.

## 2026-12-14 — Hatalı video bağlantısı

Şubat 2024 dosyasında Battery Failure Databank!B186 hücresindeki DLS18_Feb_Run024 bağlantısı `fhttps://` ile başlıyor. Kaynak adresi değiştirmeden bu kaydı envanter ve seçim dışında tutuyoruz. Kaynakta bağlantı düzeltilirse kayıt tekrar değerlendirilir.

## 2026-12-14 — Video erişimi

Manifestteki 12 testin tamamı YouTube bağlantısı içeriyor. Astra'ya yalnızca kaynak bağlantılarını vereceğiz. Bağlantılar üzerinden görüntü erişimi ve kare düzeyinde analiz henüz doğrulanmadı. YouTube'dan video indirmiyoruz. Web atlasında gömme adresini `youtube_id` alanından üreteceğiz.

- [ ] TODO: NLR'den 12 test için resmî doğrudan video indirme bağlantılarını ve yerel analiz için kullanım koşullarını iste. Video sahipliğini ve lisansını doğrula.

## 2026-12-14 — Olay başlangıçlarında ±50 ms tolerans

Aynı testte ve aynı zaman referansında iki etiketleyicinin de gözlediği her türün ilk başlangıcını karşılaştırıyoruz. Astra − insan farkı −50 ms ile +50 ms arasındaysa (sınırlar dahil) sonuç tolerans içindedir. Pilotun zaman referansı videodaki deney sayacıdır. Bu ölçüt yalnızca zaman uyumunu değerlendirir.

Karşılaştırma komutunda `--tol-ms 50` kullanılır. Parametre verilmezse tolerans değerlendirilmez. `not_observed` (görülmedi), `out_of_view` (kadraj dışı) ve etiketi eksik olaylar için fark veya tolerans sonucu hesaplanmaz.
