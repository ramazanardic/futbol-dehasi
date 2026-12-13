# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 198 | 92 | 54 | 47.66 | 54 |
| Yarı · İY | 198 | 114 | 70 | 76.53 | 32 |
| Pro · MS | 113 | 57 | 30 | 28.78 | 30 |
| Yarı · 2Y | 85 | 42 | 35 | 27.83 | 27 |

Henüz sonuçlanmış değerli seçim yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta 1,30 ve üstü en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 511, sonuçlanan 199, tutan 109 (beklenen 105.36). Oynansaydı kâr/zarar -31.55 birim, kapanışa göre CLV %-18,2 (435 seçim).

