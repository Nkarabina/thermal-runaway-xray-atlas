# Elle etiketleme · v1.1

1. Her test için `data/labels/TEMPLATE_human.json` dosyasını `<test_id>_human.json` adıyla kopyala. Manifestten test kimliğini, hücre tipini, tetikleme yöntemini ve her iki `video_url` alanını doldur. Kimya bilinmiyorsa `unknown` değerini koru.
2. Astra etiketlerine bakmadan aynı videoyu baştan izle. Oynatma zamanını saniye cinsinden kullan. İlk kare 0'dır. Oynatılan videonun kare hızı bilinmiyorsa `video_fps` için `null` bırak.
3. [Tanımlara](event_definitions.md) göre gözlediğin her olayı `events` dizisine ayrı kaydet. `type`, ilk görünür an `t_start_s`, bitiş `t_end_s`, `frame_start` ve `frame_end` alanlarını yaz. Belirsiz bitiş veya kareler için `null` kullan. Görmediğin olayı ekleme.
4. Her olaya `"labeler": "human"`, `"labeler_version": "nini-v1"`, 0–1 arası `confidence` ve gözlemini açıklayan `note` ekle. Kaynak ve atıf bilgilerini kontrol et.
5. Depo kökünde `python -m pipeline.compare_labels a.json b.json` çalıştır. İlk dosya Astra, ikincisi insan etiketlerini içerir. Her türün en erken başlangıcı karşılaştırılır. Pozitif fark Astra'nın daha geç işaretlediğini gösterir. Bilinmeyen farklar CSV'de boştur. Yalnızca `--tol-ms` verilirse mutlak zaman farkı eşikle karşılaştırılır (eşitlik dahil).
