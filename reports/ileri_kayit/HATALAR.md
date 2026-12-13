# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 156 | 68 | 39 | 37.77 | 39 |
| Yarı · İY | 156 | 89 | 53 | 60.25 | 26 |
| Pro · MS | 88 | 45 | 22 | 22.43 | 22 |
| Yarı · 2Y | 43 | 22 | 21 | 13.99 | 16 |

Henüz sonuçlanmış değerli seçim yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta 1,30 ve üstü en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 495, sonuçlanan 160, tutan 87 (beklenen 84.73). Oynansaydı kâr/zarar -25.40 birim, kapanışa göre CLV %-18,3 (373 seçim).

