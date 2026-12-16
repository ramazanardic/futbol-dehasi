# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 642 | 293 | 168 | 153.65 | 167 |
| Yarı · İY | 642 | 340 | 244 | 249.88 | 92 |
| Pro · MS | 168 | 78 | 41 | 42.25 | 41 |
| Yarı · 2Y | 431 | 219 | 146 | 142.54 | 106 |

Sonuçlanan 6 değerli seçimden 2 tuttu; beklenen 2.48 (z = -0.4). Kâr/zarar -1.90 birim, getiri %-31,7, kapanışa göre CLV %-29,5.

## Kayıpların nedenleri

Bir kayıp birden çok nedene girebilir. Yalnız `varyans` etiketli kayıp, fiyatın doğru ve değerli olduğu, yani hata sayılmayan kayıptır.

| Neden | Kayıp | Açıklama |
|---|---|---|
| borsa_fiyati | 4 | keskin fiyat Pinnacle değil, borsa |
| eski_fiyat | 2 | seçim anındaki keskin fiyat 2 saatten eskiydi |
| uzun_oran | 2 | beklenen olasılık %40'ın altında, kayıp zaten daha olasıydı |

## Son gün: 2026-12-11

6 sonuçlanan seçim, 2 tuttu (beklenen 2.48). Kâr/zarar -1.90 birim.

| Maç | Tür | Seçim | Oran | Beklenen | EV | CLV | Nedenler |
|---|---|---|---|---|---|---|---|
| 202612111700-mosta-fc-gzira-united-fc | deger | MS 1 | 2.75 | %38,7 | %+6,5 | – | eski_fiyat, borsa_fiyati, uzun_oran |
| 202612111700-mosta-fc-gzira-united-fc | motor_deger | MS 1 | 2.75 | %38,7 | %+6,5 | – | eski_fiyat, borsa_fiyati, uzun_oran |
| 202612111900-derby-county-u21-brentford-u21 | deger | MS 2 | 2.23 | %50,7 | %+13,1 | – | borsa_fiyati |
| 202612111900-derby-county-u21-brentford-u21 | motor_deger | MS 2 | 2.23 | %50,7 | %+13,1 | – | borsa_fiyati |

## Tekrarlayan hata kalıpları

En az 30 sonuçlanmış seçimde, tutan sayısı beklenenden anlamlı az (z ≤ −1,96) ya da kapanış CLV'si %95 güvenle eksi olan gruplar.

Şimdilik yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta 1,25 ve üstü en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 640, sonuçlanan 571, tutan 289 (beklenen 296.24). Oynansaydı kâr/zarar -118.88 birim, kapanışa göre CLV %-18,3 (555 seçim).

