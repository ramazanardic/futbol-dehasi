# İlk 11 bilgisi piyasa fiyatına bir şey katıyor mu?

Üretim: `python scripts/ilk11_piyasa_testi.py` → sayılar `ilk11_piyasa.json`. Tahminleri değiştirmez, yalnızca araştırmadır.

## Soru

Kesin ilk 11, piyasanın henüz fiyatlamadığı bilgi olabilir mi? Bunu açılış (Pinnacle `PS*`) ve kapanış (`PSC*`) fiyatlarına karşı ayrı ayrı ölçtüm.

## Veri ve yöntem

- **Örneklem:** ESPN'den 5 büyük lig, 2019/20–2024/25. 10.267 maçın iki ilk 11'i `data/matches.csv` ile eşlendi.
- **Özellikler:** Her takım için yalnızca **önceki** 10 lig maçındaki ilk 11'ler kullanıldı (ileriye bakış yok). Bir oyuncu, ağırlıklı ilk 11 payı en az 0,5 ise "düzenli oyuncu" sayıldı. Ölçülenler:
  - ilk 11'de olmayan düzenli oyuncuların toplam payı, mevki grubuna göre (GK/DEF/MID/FWD),
  - ilk 11'in düzenlilik oranı,
  - kalecinin değişip değişmediği.
- **Değerlendirme:** Katsayılar 2022-07-01 öncesinde öğrenildi. Ölçüm bu tarihten sonraki, modelin görmediği 5.179–5.187 maçta yapıldı. Güven aralıkları %95 bootstrap. Düşük RPS daha iyi.

## Sonuçlar

| Fiyata karşı | 1X2 RPS (fiyat) | İlk 11 ile fark | %95 aralık | Gol log-olabilirlik farkı |
|---|---|---|---|---|
| Açılış | 0,19549 | **−0,00023** | [−0,00049, +0,00004] | +0,0011 [−0,0003, +0,0024] |
| Kapanış | 0,19449 | −0,00003 | [−0,00015, +0,00010] | +0,0001 [−0,0010, +0,0012] |

- **Kapanış fiyatı:** İlk 11 fiyata hiçbir şey eklemiyor. Pinnacle kapanışı ilk 11'i tamamen fiyatlamış.
- **Açılış fiyatı:** Açılıştan kapanışa RPS 0,00100 iyileşiyor. İlk 11 bu farkın yaklaşık **%23'ünü** tek başına yakalıyor, ama aralık sıfırı kıl payı içeriyor.
- **Piyasa hareketi:** Açılıştan kapanışa ev sahibi olasılığındaki hareket, eksik düzenli oyuncu farkıyla korelasyon gösteriyor (0,27). Yani piyasa ilk 11 açıklandıkça bu yöne gidiyor.

**Açılış fiyatının ima ettiği gol oranına göre, eksik bir düzenli oyuncunun etkisi** (%, ± standart hata):

| Eksik oyuncu | Kendi golü | Rakibin golü |
|---|---|---|
| Kaleci | +1,3 ± 2,2 | **+6,3 ± 2,2** |
| Defans | −1,0 ± 0,9 | **+3,3 ± 0,9** |
| Orta saha | −1,0 ± 0,7 | −0,8 ± 0,7 |
| Forvet | −1,0 ± 1,4 | −1,4 ± 1,4 |

Bu sayılar sürpriz kadro değişikliğini ölçer; önceden bilinen sakatlıklar açılış fiyatında zaten vardır. Anlamlı çıkan iki etki savunmada:
- Kaleci yerinde değilse rakip yaklaşık %6 daha fazla gol atıyor.
- Düzenli bir defans oyuncusu yoksa rakip yaklaşık %3 daha fazla gol atıyor.

Hücum oyuncularının yokluğu, yedeği tarafından büyük ölçüde telafi ediliyor (≈ −%1, anlamsız).

Motorun elle seçilmiş eksik-oyuncu katsayıları (`shot_xg_lineup.py`) savunmada bu ölçümle uyumlu: kaleci ≈ %9, stoper ≈ %5. Hücumda ise daha büyük: forvet ≈ −%5,5. Bu test toplam sakatlık etkisini değil yalnızca sürprizi ölçtüğü için katsayılar değiştirilmedi.

## Sonuç

1. Kapanış fiyatını yenmenin yolu ilk 11 değil. Piyasa ilk 11'i fiyatlıyor.
2. İlk 11'in değeri **zamanlamada**: açılış ya da erken fiyatla yapılan tahmin, ilk 11 açıklanınca yenilenmeli. Hafif oran yenilemesi (`global-odds.yml`, `--light`) ve `scripts/post_lineup_recheck.py` bunu yapar.
3. Sürpriz bir kaleci ya da defans değişikliği, piyasa fiyatı güncellenmeden önce rakibin gol beklentisi için gerçek bir işarettir.

Kaynak: ESPN herkese açık maç özeti. Yalnızca ilk 11 oyuncu kimliği ve mevkisi saklanır (`data/cache/espn_ilk11/`, git'e girmez).
