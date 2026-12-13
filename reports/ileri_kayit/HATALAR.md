# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 166 | 73 | 41 | 39.92 | 41 |
| Yarı · İY | 166 | 95 | 55 | 63.90 | 27 |
| Pro · MS | 90 | 45 | 22 | 22.83 | 22 |
| Yarı · 2Y | 53 | 28 | 24 | 17.08 | 19 |

Henüz sonuçlanmış değerli seçim yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta 1,30 ve üstü en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 523, sonuçlanan 169, tutan 90 (beklenen 89.45). Oynansaydı kâr/zarar -30.17 birim, kapanışa göre CLV %-18,2 (447 seçim).

