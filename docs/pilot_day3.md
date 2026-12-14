# Gün 3 pilotu · Astra ve insan etiketleri

Bu pilotta her iki etiketleyici de videonun üstündeki **deney sayacını** kullandı. Başlangıçlar deney saniyesi cinsindendir. Oynatıcıdaki zamanla doğrudan eşleştirilemez. Her olay türü için ilk başlangıç farkı (Astra − insan) × 1000 ile hesaplandı. Pozitif değer Astra'nın daha geç işaretlediğini gösterir.

Tablolarda “—” eksik etiketi veya hesaplanamayan farkı gösterir. CSV dosyalarındaki `False` yalnızca ilgili etiketin bulunmadığını belirtir. Kare numarası ve FPS verilmediği için kare farkları boştur.

## ESRF18_Oct_Run066 · 18650 · Çivi

[Astra](../data/labels/ESRF18_Oct_Run066_astra.json) · [İnsan](../data/labels/ESRF18_Oct_Run066_human.json) · [Karşılaştırma CSV](../data/labels/compare_ESRF18_Oct_Run066.csv)

Tahliye bölgesi kadraj dışındaydı. İnsan etiketleyici gaz çıkışı ve fışkırmayı olası olarak işaretledi (güven sırasıyla 0,3 ve 0,4). Çivi temasının ilk karesindeki bükülme sargı çökmesi sayılmadı. Ekran kaydı yalnızca yerelde tutuldu.

| Olay türü | Astra başlangıcı (s) | İnsan başlangıcı (s) | Fark (ms) |
|---|---:|---:|---:|
| gas_venting | Kadraj dışı | 1,80 | — |
| winding_collapse | 1,787 | 0,80 | +987 |
| ejection | Kadraj dışı | 1,79 | — |
| casing_rupture | — | — | — |

## DLS19_Dec_Run024 · 21700 · Isıl

[Astra](../data/labels/DLS19_Dec_Run024_astra.json) · [İnsan](../data/labels/DLS19_Dec_Run024_human.json) · [Karşılaştırma CSV](../data/labels/compare_DLS19_Dec_Run024.csv)

| Olay türü | Astra başlangıcı (s) | İnsan başlangıcı (s) | Fark (ms) |
|---|---:|---:|---:|
| gas_venting | 0,7720 | 0,77 | +2 |
| winding_collapse | 0,9096 | 0,95 | −40,4 |
| ejection | 1,1733 | 1,16 | +13,3 |
| casing_rupture | — | — | — |

## Üç gözlem

1. İlk testte iki tarafın da işaretlediği tek olay sargı çökmesiydi. Astra başlangıcı insandan 987 ms sonra işaretledi.
2. İkinci testte üç ortak olay arasında en büyük mutlak fark yine sargı çökmesindeydi. Astra bu kez 40,4 ms daha erken işaretledi.
3. İkinci testte gaz çıkışı ve fışkırma etiketlerinin zamanları sırasıyla 2 ve 13,3 ms ayrılıyor. Astra'nın notlarına göre gaz akışı doğrudan ayırt edilemedi ve malzemenin hücre sınırını geçtiği doğrulanamadı.
