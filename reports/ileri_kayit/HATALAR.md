# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 876 | 400 | 231 | 207.69 | 230 |
| Yarı · İY | 862 | 461 | 323 | 333.33 | 128 |
| Pro · MS | 187 | 85 | 44 | 46.93 | 44 |
| Yarı · 2Y | 650 | 342 | 216 | 213.01 | 163 |

Sonuçlanan 5 değerli seçimden 1 tuttu; beklenen 1.47 (z = -0.49). Kâr/zarar -2.95 birim, getiri %-59,0, kapanışa göre CLV %-24,9.

## Kayıpların nedenleri

Bir kayıp birden çok nedene girebilir. Yalnız `varyans` etiketli kayıp, fiyatın doğru ve değerli olduğu, yani hata sayılmayan kayıptır.

| Neden | Kayıp | Açıklama |
|---|---|---|
| uzun_oran | 3 | beklenen olasılık %40'ın altında, kayıp zaten daha olasıydı |
| borsa_fiyati | 2 | keskin fiyat Pinnacle değil, borsa |
| kapanis_aleyhte | 2 | fiyat kapanışa kadar aleyhe döndü (CLV < 0) |
| eski_fiyat | 1 | seçim anındaki keskin fiyat 2 saatten eskiydi |

## Son gün: 2026-12-17

2 sonuçlanan seçim, 0 tuttu (beklenen 0.23). Kâr/zarar -2.00 birim.

| Maç | Tür | Seçim | Oran | Beklenen | EV | CLV | Nedenler |
|---|---|---|---|---|---|---|---|
| 202612172000-inter-club-d-escaldes-agf-aarhus | deger | MS 1 | 7.13 | %10,6 | %+4,9 | %-24,1 | kapanis_aleyhte, uzun_oran |
| 202612172000-inter-club-d-escaldes-agf-aarhus | yari_deger | İY 1 | 6.55 | %12,0 | %+8,8 | %-21,2 | kapanis_aleyhte, uzun_oran |

## Tekrarlayan hata kalıpları

Aynı maç ve seçim genel hesapta bir kez sayılır. Tür kırılımları çakışabilir; toplanmaz.

En az 30 sonuçlanmış seçimde, tutan sayısı beklenenden anlamlı az (z ≤ −1,96) ya da kapanış CLV'si %95 güvenle eksi olan gruplar.

Şimdilik yok.

## Pas tercihleri (oynanmaz)

Maç başına en güvenli tercih değer değil, değerli seçimi olmayan maçta en olası seçenek; raporda Pas yazar. Yukarıdaki nedenlere ve kalıplara girmez.

Kayıtlı 1052, sonuçlanan 834, tutan 417 (beklenen 440.21). Oynansaydı kâr/zarar -187.12 birim, kapanışa göre CLV %-18,0 (955 seçim).

