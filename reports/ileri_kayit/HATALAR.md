# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 402 | 182 | 102 | 96.08 | 102 |
| Yarı · İY | 402 | 222 | 160 | 155.87 | 65 |
| Pro · MS | 146 | 67 | 35 | 36.71 | 35 |
| Yarı · 2Y | 241 | 121 | 75 | 79.35 | 57 |

Sonuçlanan 2 değerli seçimden 0 tuttu; beklenen 0.77 (z = -1.12). Kâr/zarar -2.00 birim, getiri %-100,0, kapanışa göre CLV %-29,5.

## Kayıpların nedenleri

Bir kayıp birden çok nedene girebilir. Yalnız `varyans` etiketli kayıp, fiyatın doğru ve değerli olduğu, yani hata sayılmayan kayıptır.

| Neden | Kayıp | Açıklama |
|---|---|---|
| eski_fiyat | 2 | seçim anındaki keskin fiyat 2 saatten eskiydi |
| borsa_fiyati | 2 | keskin fiyat Pinnacle değil, borsa |
| uzun_oran | 2 | beklenen olasılık %40'ın altında, kayıp zaten daha olasıydı |

## Son gün: 2026-12-11

2 sonuçlanan seçim, 0 tuttu (beklenen 0.77). Kâr/zarar -2.00 birim.

| Maç | Tür | Seçim | Oran | Beklenen | EV | CLV | Nedenler |
|---|---|---|---|---|---|---|---|
| 202612111700-mosta-fc-gzira-united-fc | deger | MS 1 | 2.75 | %38,7 | %+6,5 | – | eski_fiyat, borsa_fiyati, uzun_oran |
| 202612111700-mosta-fc-gzira-united-fc | motor_deger | MS 1 | 2.75 | %38,7 | %+6,5 | – | eski_fiyat, borsa_fiyati, uzun_oran |

## Tekrarlayan hata kalıpları

En az 30 sonuçlanmış seçimde, tutan sayısı beklenenden anlamlı az (z ≤ −1,96) ya da kapanış CLV'si %95 güvenle eksi olan gruplar.

Şimdilik yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta 1,30 ve üstü en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 534, sonuçlanan 384, tutan 207 (beklenen 199.27). Oynansaydı kâr/zarar -60.41 birim, kapanışa göre CLV %-18,3 (449 seçim).

