# Futbol Dehası | 10 Aralık 2026

Bu kayıt bugün üretilen maç önü ve canlı tahminlerin anlık kopyasıdır. Saatler Türkiye saatiyle, skorlar ev sahibi–deplasman yönündedir. Veri kaynağı ESPN ve bağlantılı fiyat sağlayıcısıdır. Olasılıklar model çıktısıdır. Canlı oranı doğrulanmayan pazarların kupon statüsü yoktur.

## Kayıtlar

| Veri saati | Kapsam | Dosyalar |
| --- | --- | --- |
| 22.52 | 85 maçlık bülten, 18 maç önü tahmini | [Rapor](mac-onu.md) · [JSON](mac-onu.json) |
| 22.52 | 18 maç için ilk yarı beraberliği ve devre skorları | [Rapor](ilk-yari-beraberlik.md) · [JSON](ilk-yari-beraberlik.json) |
| 23.06 | 18 maç için canlı maç sonu beraberliği | [JSON](canli-ms-x.json) |
| 23.09 | 17 UEFA maçı için canlı galibiyet ve gol pazarı taraması | [JSON](canli-tercihler.json) |
| 23.11 | 17 UEFA maçı için en olası üç tam skor | [JSON](canli-tam-skor.json) |
| 23.17 | 17 UEFA maçı ve Leicester–Sheffield Wednesday için devre öncesi ikinci yarı analizi | [JSON](ikinci-yari.json) |

## Canlı tahminlerde öne çıkanlar

- **23.06 MS X:** Hajduk–Nordsjælland %27,7, Mjällby–Pafos %27,5, Lyon–Union SG %26,6, Milan–Sunderland %26,2, AGF–Twente %26,0.
- **23.09 taraması:** Benfica MS 1 %98,9, Sociedad MS 1 %90,6, Hajduk–Nordsjælland 4,5 Alt %89,4, Mjällby–Pafos 4,5 Alt %89,2, Bournemouth MS 1 %86,9, Brighton MS 1 %86,6. Yüzdeler repo düzeltmesinden sonraki değerler.
- **23.11 tam skor:** Benfica 4–0 %16,5, Sociedad 3–0 %16,0, Levski 2–0 %15,2, Egnatia 2–0 %14,4. İlk sıradaki skor 17 maçın 13’ünde iki hesapta da aynı kaldı.

## İkinci yarı ön tahmini

Aralık, maç önü toplam gol çizgisini tam kullanan model ile önceki maç önü gol hızlarını koruyan model arasındaki farktır. İlk 45 dakikada atılan goller, ikinci yarı gol pazarlarının sayacına dahil değildir.

| Maç | 23.17 anlığı | Tercih | İki hesap |
| --- | --- | --- | --- |
| Benfica – OFI Crete | 16′ · 2–0 | 2Y KG Yok | %86,2–%94,4 |
| Real Sociedad – Torreense | 16′ · 0–0 | 2Y KG Yok | %83,7–%93,7 |
| Egnatia – Kauno Zalgiris | 16′ · 0–0 | 2Y 0.5 Üst | %83,2–%83,4 |
| Levski Sofia – Lillestrom | 16′ · 1–0 | 2Y 2.5 Alt | %82,9–%83,3 |
| AFC Bournemouth – Viktoria Plzen | 16′ · 1–0 | 2Y 0.5 Üst | %82,2–%82,4 |
| Mjällby AIF – Pafos | 15′ · 0–0 | 2Y 2.5 Alt | %82,0–%82,2 |
| Hajduk Split – FC Nordsjælland | 17′ · 0–0 | 2Y 2.5 Alt | %81,5–%81,8 |
| AC Milan – Sunderland | 15′ · 1–0 | 2Y 2.5 Alt | %81,3–%81,7 |
| Lech Poznan – Ferencvaros | 17′ · 1–0 | 2Y 0.5 Üst | %81,0–%81,2 |
| AGF – FC Twente | 16′ · 0–0 | 2Y 0.5 Üst | %80,0–%80,0 |
| Brighton & Hove Albion – AS Monaco | 17′ · 1–0 | 2Y 0.5 Üst | %79,8–%80,0 |
| Lyon – Union St.-Gilloise | 16′ · 0–0 | 2Y 0.5 Üst | %79,5–%79,6 |
| Bayer Leverkusen – Besiktas | 1′ · 0–0 | 2Y 0.5 Üst | %78,1–%87,4 |

Motor revizyonu [5e378a1](https://github.com/ramazanardic/futbol-dehasi/commit/5e378a1).
