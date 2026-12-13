# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 177 | 78 | 45 | 42.70 | 45 |
| Yarı · İY | 177 | 101 | 61 | 68.36 | 28 |
| Pro · MS | 98 | 49 | 25 | 24.86 | 25 |
| Yarı · 2Y | 64 | 33 | 29 | 20.88 | 23 |

Henüz sonuçlanmış değerli seçim yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta 1,30 ve üstü en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 529, sonuçlanan 178, tutan 96 (beklenen 94.34). Oynansaydı kâr/zarar -29.77 birim, kapanışa göre CLV %-18,2 (451 seçim).

