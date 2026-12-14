# Termal Kaçak Röntgen Atlası

Atlas, silindirik Li-ion hücrelerin termal kaçak testlerinde röntgende görülen olayları ısı ölçümleriyle aynı zaman ekseninde göstermeyi amaçlar.

## Demo GIF

TODO: [Demo GIF’ini ekle](docs/demo.gif.md).

## Ne yapıyor?

Bu depo şu anda bir iskelettir. İlk sürümün hedefleri aşağıdadır.

- Gaz çıkışı, sargı çökmesi, malzeme fışkırması ve kabuk yırtılmasını zaman çizelgesinde gösterir.
- Röntgen videosunu olay etiketleri ve ısı ölçümleriyle eşleştirir.
- Testleri hücre tipine ve tetikleme yöntemine göre karşılaştırır.

## Veri kaynağı ve atıf

NREL/NASA Battery Failure Databank yüksek hızlı röntgen videoları ile ısı ve kütle ölçümleri sağlar. [Manifest](data/manifest.csv) seçilen 12 testin ölçümlerini ve video bağlantılarını içerir.

[Kaynak bildirimi, atıf ve hesaplama yöntemleri](DATA_LICENSE.md)

## Repo yapısı

- `pipeline/` Excel dosyasını indirir ve video envanterini oluşturur.
- `data/raw/` yerel ham dosyalara, `data/labels/` küçük JSON etiketlerine ayrılır.
- `schema/` etiket biçimini, `tests/` şema testini içerir.
- `web/` statik sayfayı, `docs/` kararları, `scripts/` güvenlik taramasını içerir.

## Kurulum ve çalıştırma

Python 3.11+ ile depo kökünde çalıştırın.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
python -m pytest
bash scripts/check_secrets.sh
python -m http.server 3000 --directory web
```

[Yerel sayfayı açın](http://localhost:3000/). Derleme gerekmez. GitHub Pages için yayın kökü olarak `web/` içeriğini kullanın. Video oynatma, filtreler ve senkronizasyon henüz etkin değildir.

```bash
# Excel ve tam envanter yalnızca data/raw/ altında tutulur.
python -m pipeline.fetch
python -m pipeline.inventory

# Aşağıdaki iki komut henüz işlem yapmaz.
python -m pipeline.label_events
python -m pipeline.align_thermal
```

## Yol haritası

- [x] v1 için 18650, 21700 ve D-cell tiplerinden dörder test seç (toplam 12).
- [ ] Dört olay türünü etiketle ve insan doğrulamasını ayrı kaydet.
- [ ] Isı ölçümlerini zaman çizelgesine bağla ve video ile senkronize et.
- [ ] Hücre tipi ve tetikleme yöntemiyle karşılaştırmayı etkinleştir.
- [ ] Katı hal verisi v2

Veri bankasında katı hal hücresi yoktur. TODO: Katı hal hücreleri hakkında kısa bir literatür notu ekle.

## Katkı kuralları

[AGENTS.md](AGENTS.md) kurallarını izleyin. Yeni dal ve PR kullanın. Her push öncesi `bash scripts/check_secrets.sh` çalıştırın.

## Lisans

Kod [MIT](LICENSE) lisanslıdır. Veriler [kaynağın lisansına](DATA_LICENSE.md) tabidir.
