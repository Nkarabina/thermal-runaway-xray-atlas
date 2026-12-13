1. .gitignore şunları dışlar: .env, .env.* (.env.example hariç), *.key, *.pem, data/raw/, büyük video/ham dosyalar (*.mp4, *.avi, *.tif, *.h5, *.mat vb.).
2. Her push'tan önce scripts/check_secrets.sh çalıştırılır. Gömülü anahtar/şifre bulunursa: dosya ve satırı göster, DUR, push etme.
3. API anahtarları yalnızca .env'den okunur. Koda, teste, nota, commit mesajına anahtar yazılmaz.
4. main'e doğrudan commit/push yok. Her iş: yeni branch + PR. Kullanıcı açıkça "birleştir" demeden merge yok.
5. Bu repoya yalnızca açık veri girer. Kullanıcının batarya ana hattının çekirdeği, Turkcell içeriği ve staj firmasına ait hiçbir veri/görüntü girmez.
6. Her veri dosyası lisans ve atıf bilgisini taşır (schema.source.license/attribution).
7. Kapsam: ilk sürüm 12 test. Kapsamı büyüten bir iş varsa yapmadan önce PR açıklamasında belirt.
8. Etiket doğruluğu: Astra etiketleri labeler="astra" olarak işaretlenir; insan doğrulaması ayrı tutulur.
