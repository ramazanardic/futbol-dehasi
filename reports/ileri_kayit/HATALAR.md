# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 1328 | 610 | 332 | 315.83 | 330 |
| Yarı · İY | 1312 | 701 | 494 | 507.76 | 191 |
| Pro · MS | 273 | 125 | 68 | 68.34 | 68 |
| Yarı · 2Y | 1100 | 576 | 345 | 362.10 | 250 |

Sonuçlanan 6 değerli seçimden 2 tuttu; beklenen 1.68 (z = 0.31). Kâr/zarar -0.11 birim, getiri %-1,8, kapanışa göre CLV %-22,9.

## Kayıpların nedenleri

Bir kayıp birden çok nedene girebilir. Yalnız `varyans` etiketli kayıp, fiyatın doğru ve değerli olduğu, yani hata sayılmayan kayıptır.

| Neden | Kayıp | Açıklama |
|---|---|---|
| uzun_oran | 3 | beklenen olasılık %40'ın altında, kayıp zaten daha olasıydı |
| borsa_fiyati | 2 | keskin fiyat Pinnacle değil, borsa |
| kapanis_aleyhte | 2 | fiyat kapanışa kadar aleyhe döndü (CLV < 0) |
| eski_fiyat | 1 | seçim anındaki keskin fiyat 2 saatten eskiydi |

## Son gün: 2026-12-21

1 sonuçlanan seçim, 1 tuttu (beklenen 0.22). Kâr/zarar +2.84 birim.

## Tekrarlayan hata kalıpları

Aynı maç ve seçim genel hesapta bir kez sayılır. Tür kırılımları çakışabilir; toplanmaz.

En az 30 sonuçlanmış seçimde, tutan sayısı beklenenden anlamlı az (z ≤ −1,96) ya da kapanış CLV'si %95 güvenle eksi olan gruplar.

Şimdilik yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 1332, sonuçlanan 1249, tutan 667 (beklenen 683.74). Oynansaydı kâr/zarar -247.72 birim, kapanışa göre CLV %-17,7 (1221 seçim).

