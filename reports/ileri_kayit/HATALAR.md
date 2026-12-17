# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 691 | 314 | 177 | 164.90 | 176 |
| Yarı · İY | 678 | 361 | 259 | 263.22 | 100 |
| Pro · MS | 169 | 78 | 41 | 42.51 | 41 |
| Yarı · 2Y | 467 | 237 | 156 | 153.75 | 115 |

Sonuçlanan 3 değerli seçimden 1 tuttu; beklenen 1.24 (z = -0.28). Kâr/zarar -0.95 birim, getiri %-31,7, kapanışa göre CLV %-29,5.

## Kayıpların nedenleri

Bir kayıp birden çok nedene girebilir. Yalnız `varyans` etiketli kayıp, fiyatın doğru ve değerli olduğu, yani hata sayılmayan kayıptır.

| Neden | Kayıp | Açıklama |
|---|---|---|
| borsa_fiyati | 2 | keskin fiyat Pinnacle değil, borsa |
| eski_fiyat | 1 | seçim anındaki keskin fiyat 2 saatten eskiydi |
| uzun_oran | 1 | beklenen olasılık %40'ın altında, kayıp zaten daha olasıydı |

## Son gün: 2026-12-11

3 sonuçlanan seçim, 1 tuttu (beklenen 1.24). Kâr/zarar -0.95 birim.

| Maç | Tür | Seçim | Oran | Beklenen | EV | CLV | Nedenler |
|---|---|---|---|---|---|---|---|
| 202612111700-mosta-fc-gzira-united-fc | deger | MS 1 | 2.75 | %38,7 | %+6,5 | – | eski_fiyat, borsa_fiyati, uzun_oran |
| 202612111900-derby-county-u21-brentford-u21 | deger | MS 2 | 2.23 | %50,7 | %+13,1 | – | borsa_fiyati |

## Tekrarlayan hata kalıpları

Aynı maç ve seçim genel hesapta bir kez sayılır. Tür kırılımları çakışabilir; toplanmaz.

En az 30 sonuçlanmış seçimde, tutan sayısı beklenenden anlamlı az (z ≤ −1,96) ya da kapanış CLV'si %95 güvenle eksi olan gruplar.

Şimdilik yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta 1,25 ve üstü en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 685, sonuçlanan 625, tutan 315 (beklenen 321.53). Oynansaydı kâr/zarar -129.65 birim, kapanışa göre CLV %-18,4 (601 seçim).

