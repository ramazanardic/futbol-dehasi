# Kalıntı modeli: yarı pazarlarına fiyat dışı bilgi eklemek (Benter ikinci aşama)

Üretim: `python scripts/kalinti_modeli_testi.py` → `kalinti_modeli.json`. Yalnız araştırma, tahminleri değiştirmez.

## Yöntem

- Birinci aşama: Kapanış + Yarı Motoru olasılığı (Pinnacle 1X2 + 2.5, sızıntısız ileri-yürüyen; `pazar_karnesi.py` A bölümüyle aynı kurulum).
- İkinci aşama: `logit_k = a·log p_motor,k + b_k + c_k·x`, L2 cezalı, her test sezonu yalnız önceki sezonlarla kurulur (ilk test 2021/22).
- x (maçtan önceki maçlardan, 8 maç yarılanmalı üstel ortalama, lig ortalamasına göre log oran): iki takımın ilk ve ikinci yarı gol beklentisi (atılan + rakibin yediği), isabetli şut ve şut, Elo farkı, dinlenme günü farkı, takımın gollerindeki ilk yarı payı.
- "Sıcaklık": yalnız a ve sabitler (x yok). Kazancın bilgiden mi yeniden kalibrasyondan mı geldiğini ayırır. "Bilgi" = kalıntı − sıcaklık.
- Fark: log-loss, eksi daha iyi; %95 aralık güne göre kümelenmiş bootstrap.

## Sonuç

| Hedef | Maç | Motor | Kalıntı | Fark (kalıntı − motor) | Yalnız sıcaklık | Bilgi payı (kalıntı − sıcaklık) |
|---|---:|---:|---:|---|---|---|
| İY 1X2 | 33,873 | 1.04081 | 1.04092 | +0.00011 [-0.00019, +0.00039] | +0.00005 [-0.00022, +0.00030] | +0.00007 [-0.00005, +0.00019] |
| İY/MS | 33,873 | 1.88310 | 1.88334 | +0.00024 [-0.00017, +0.00069] | +0.00023 [-0.00015, +0.00060] | +0.00002 [-0.00015, +0.00020] |
| 2Y 1X2 | 33,873 | 1.04854 | 1.04879 | +0.00025 [-0.00010, +0.00059] | +0.00024 [-0.00003, +0.00053] | +0.00001 [-0.00018, +0.00018] |
| MS 1X2 | 33,873 | 0.99879 | 0.99862 | -0.00017 [-0.00041, +0.00007] | -0.00010 [-0.00032, +0.00011] | -0.00007 [-0.00019, +0.00004] |

### Sezona göre fark (kalıntı − motor)

| Hedef | 2021/22 | 2022/23 | 2023/24 | 2024/25 | 2025/26 |
|---|---:|---:|---:|---:|---:|
| İY 1X2 | +0.00010 | +0.00005 | +0.00018 | +0.00010 | +0.00015 |
| İY/MS | +0.00127 | +0.00024 | -0.00009 | -0.00011 | -0.00070 |
| 2Y 1X2 | +0.00039 | +0.00020 | -0.00018 | +0.00050 | +0.00046 |
| MS 1X2 | -0.00004 | +0.00010 | -0.00037 | -0.00022 | -0.00063 |

### Ceza taraması (gösterge katsayılarının L2 cezası)

Yukarıdaki tablo `--l2 5000` ile. Aynı test, daha zayıf cezalarla (bilgi payı = kalıntı − yalnız sıcaklık, log-loss, %95 gün kümeli bootstrap):

| Hedef | L2=2 | L2=500 | L2=5000 |
|---|---|---|---|
| İY 1X2 | +0.00064 [+0.00023, +0.00106] | +0.00031 [+0.00002, +0.00060] | +0.00007 [-0.00005, +0.00019] |
| İY/MS | +0.00248 [+0.00165, +0.00333] | +0.00055 [+0.00013, +0.00102] | +0.00002 [-0.00015, +0.00020] |
| 2Y 1X2 | +0.00072 [+0.00021, +0.00119] | +0.00027 [-0.00010, +0.00061] | +0.00001 [-0.00018, +0.00018] |
| MS 1X2 | +0.00054 [+0.00002, +0.00102] | +0.00005 [-0.00029, +0.00036] | -0.00007 [-0.00019, +0.00004] |

Ceza arttıkça bilgi payı sıfıra iner, hiçbir ayarda sıfırın altına (iyileşmeye) geçmez. Yani takımların maç
öncesi yarı/şut/Elo/dinlenme göstergeleri Pinnacle kapanışına bağlanmış motorun bilmediği bir şey taşımıyor;
eğitim döneminde bulunan "kalıntı" örüntüleri test sezonunda tekrar etmiyor (aşırı uyum).

## Karar

Kalıntı modeli üretime alınmadı. Yarı pazarlarında piyasadan ayrışan bir sinyal bu göstergelerle bulunamadı.
Daha önceki `yari_motoru.md` (takım 1. yarı payı İY/MS'yi kötüleştirdi) ve `model_vs_piyasa` (havuz ağırlığı 0)
sonuçlarıyla tutarlı. Yeni bir sinyal ancak piyasanın görmediği bir veriyle (ör. açıklanan ilk 11'in oyuncu
düzeyinde gücü, maç içi veri) mümkün görünüyor.
