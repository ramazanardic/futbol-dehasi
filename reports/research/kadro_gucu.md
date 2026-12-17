# Kadro gücü: oyuncu düzeyinde ilk 11 kapanış fiyatına bir şey ekliyor mu

Üretim: `python scripts/kadro_gucu_testi.py`. Yalnız araştırma, tahminleri değiştirmez.

## Veri

- ESPN oyuncu-maç kayıtları 2026-07-03 – 2026-12-13; kadro gücü bilinen takım-maç: 4,325.
- Betfair borsa kapanışıyla eşleşen ve iki takımın da kadro sapması bilinen maç: 551.
- Oyuncu katkısı: maç başı gol + asist + 0,3 × isabetli şut, en az 3 ilk 11; sapma = ilk 11 toplamı − takımın son ilk 11'lerinin üstel ortalaması.

## Sonuç

- Betfair kapanış: 551 maç, son 221 maç test. Log-loss piyasa 0.97767, yeniden kalibre 0.97807, kadro eklenmiş 0.99101. Kadro − kalibre farkı +0.01294 [+0.00098, +0.02564] (eksi daha iyi).
- Gol farkı kalıntısı: Δsapma katsayısı -0.0127 gol (SE 0.0700, t = -0.18), 551 maç.

## Karar

Kadro gücü fiyata ölçülebilir bir şey eklemiyor; üretime bağlanmadı. Oyuncu verisi yalnız 5 aylık, daha uzun geçmiş olmadan güçlü bir sonuç çıkmaz.
