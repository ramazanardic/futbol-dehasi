# Takım adı karantina kuyruğu (2026-11-29)

`matches.csv` içindeki 1.257 tekil takım adı, `data/arsiv/takimlar.csv.gz` kataloğuyla (15.033 anahtar) `quantfoot.data.takim_karantina.anahtar` üzerinden karşılaştırıldı.

- Eşleşmeyen: **220** ad. Kuyruk: `data/quarantine/takim_eslesme.jsonl`.
- Bunlar çoğunlukla kısaltma ve yazım farkı (ör. `Accrington` / `Argentinos Jrs` / `A. Klagenfurt`); skor veya oran uydurması yok.
- Üretim eşleştirme hattı değiştirilmedi. Yeni eşleşmeme `kaydet()` ile aynı kuyruğa, yinelenmeden yazılır.

Bu bir model katmanı değildir.
