# Hata analizi: tutmayan seçimler ve tekrarlayan kalıplar

Her saat ileri-kayit işinde yeniden üretilir (saat yazılmaz; içerik değişmezse commit olmaz). Kaynak: `data/ileri_kayit` (yalnız okunur). Hesap: `src/quantfoot/evaluation/hata_analizi.py`. Kalıp bulunsa da hiçbir kural otomatik değişmez.

## Motorların sonuç hataları

Kapsam her motorun kendi zaman damgalı maçlarıdır. Beklenen X, beraberlik olasılıklarının toplamıdır. Kaçan X, en yüksek olasılığın 1 veya 2 olduğu ve beraberlikle biten maçları sayar.

| Motor ve pazar | Maç | Yanlış ilk tercih | Gerçek X | Beklenen X | Kaçan X |
|---|---:|---:|---:|---:|---:|
| Kapanış · MS | 991 | 457 | 258 | 235.93 | 257 |
| Yarı · İY | 977 | 531 | 367 | 378.21 | 150 |
| Pro · MS | 224 | 100 | 53 | 56.60 | 53 |
| Yarı · 2Y | 765 | 404 | 246 | 251.50 | 183 |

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

Kayıtlı 1059, sonuçlanan 960, tutan 492 (beklenen 512.97). Oynansaydı kâr/zarar -203.60 birim, kapanışa göre CLV %-18,0 (961 seçim).

