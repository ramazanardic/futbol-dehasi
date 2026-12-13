# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 159 | 70 | 40 | 38.56 | 40 |
| Yarı · İY | 159 | 91 | 54 | 61.48 | 26 |
| Pro · MS | 88 | 45 | 22 | 22.43 | 22 |
| Yarı · 2Y | 46 | 24 | 23 | 15.04 | 18 |

Henüz sonuçlanmış değerli seçim yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta 1,30 ve üstü en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 498, sonuçlanan 162, tutan 87 (beklenen 85.89). Oynansaydı kâr/zarar -27.40 birim, kapanışa göre CLV %-18,3 (388 seçim).

