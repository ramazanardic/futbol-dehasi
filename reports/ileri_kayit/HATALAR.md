# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 1828 | 858 | 468 | 439.82 | 462 |
| Yarı · İY | 1808 | 949 | 711 | 705.17 | 266 |
| Pro · MS | 387 | 186 | 101 | 96.61 | 101 |
| Yarı · 2Y | 1596 | 854 | 502 | 531.21 | 364 |

Sonuçlanan 6 değerli seçimden 1 tuttu; beklenen 1.66 (z = -0.64). Kâr/zarar -3.95 birim, getiri %-65,8, kapanışa göre CLV %-23,6.

## Kayıpların nedenleri

Bir kayıp birden çok nedene girebilir. Yalnız `varyans` etiketli kayıp, fiyatın doğru ve değerli olduğu, yani hata sayılmayan kayıptır.

| Neden | Kayıp | Açıklama |
|---|---|---|
| uzun_oran | 4 | beklenen olasılık %40'ın altında, kayıp zaten daha olasıydı |
| borsa_fiyati | 3 | keskin fiyat Pinnacle değil, borsa |
| kapanis_aleyhte | 3 | fiyat kapanışa kadar aleyhe döndü (CLV < 0) |
| eski_fiyat | 1 | seçim anındaki keskin fiyat 2 saatten eskiydi |

## Son gün: 2026-12-27

1 sonuçlanan seçim, 0 tuttu (beklenen 0.2). Kâr/zarar -1.00 birim.

| Maç | Tür | Seçim | Oran | Beklenen | EV | CLV | Nedenler |
|---|---|---|---|---|---|---|---|
| 202612270700-melbourne-city-fc-auckland-fc | deger | MS 2 | 4.11 | %19,5 | %+4,3 | %-19,7 | kapanis_aleyhte, borsa_fiyati, uzun_oran |

## Tekrarlayan hata kalıpları

Aynı maç ve seçim genel hesapta bir kez sayılır. Tür kırılımları çakışabilir; toplanmaz.

En az 30 sonuçlanmış seçimde, tutan sayısı beklenenden anlamlı az (z ≤ −1,96) ya da kapanış CLV'si %95 güvenle eksi olan gruplar.

Şimdilik yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 1850, sonuçlanan 1832, tutan 1012 (beklenen 1014.86). Oynansaydı kâr/zarar -328.09 birim, kapanışa göre CLV %-17,6 (1719 seçim).

