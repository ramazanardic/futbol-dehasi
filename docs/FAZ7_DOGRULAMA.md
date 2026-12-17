# Faz 7: Katı walk-forward doğrulama (2026-12-17)

Komut: `python scripts/faz7_dogrulama.py`. Önce `python scripts/ozellik_uret.py` çalıştırılmalı.
Tam tablolar: `reports/research/faz7_dogrulama.md`.

## Yöntem

Rastgele bölme yok; her model yalnız önceki maçlarla eğitildi.

- **Taban modeller:** 2022'den itibaren walk-forward. Dixon-Coles lig başına aylık, LightGBM 6 aylık bloklar.
- **Stacking:** 2023'ten itibaren 3 aylık bloklar.
- **Kademe eşikleri:** her çeyrekte yalnız geçmişten öğrenildi.
- **Kıyas kümesi:** dört varyantın da tahmin ürettiği 21.844 maç (2023+). Fiyatsız senaryo 47.971 maç.

## Sonuçlar (log-loss, düşük iyi)

| Pazar | İlk Motor (DC) | Pinnacle kapanışı | Açılış fiyatı | Stack T-60 | Stack + kapanış |
|---|---:|---:|---:|---:|---:|
| MS 1X2 | 1,01835 | **0,99403** | 0,99759 | 0,99751 | 0,99417 |
| 2,5 Üst | 0,69020 | **0,67328** | 0,67582 | 0,67587 | 0,67330 |
| KG Var | 0,69046 | **0,68332** | 0,68434 | 0,68446 | 0,68345 |
| İY 1 | 0,61775 | **0,60936** | 0,61087 | 0,61092 | 0,60939 |
| 2Y 1,5 Üst | 0,68765 | **0,67866** | 0,67976 | 0,67997 | 0,67886 |

Çeyrek, yarı ve korner pazarlarının hepsi raporda. Bulgular:

1. **Keskin kapanış fiyatı en iyisi.** Fiyatlı maçta Kapanış Motoru doğru seçim. Stacking kapanışın üstüne bir şey
   eklemiyor (0,99417 / 0,99403).
2. **T-60 stacking açılış fiyatıyla eşit** (0,99751 / 0,99759). İstatistik modeller fiyatın bilmediği bir bilgi
   taşımıyor.
3. **Fiyatsız maçta yeni motor belirgin iyi.** Dixon-Coles + LightGBM stacking İlk Motor'u (DC) geçiyor:

   | Pazar | İlk Motor (DC) | Yeni |
   |---|---:|---:|
   | MS 1X2 | 1,02235 | 1,01442 |
   | 2,5 | 0,68716 | 0,67826 |

   Fiyatlı alt kümede T-60 stacking 22 ligin 21'inde DC'den iyi.
4. **Kalibrasyon.** MS ECE: kapanış 0,004, stack 0,006, DC 0,010.
5. **Güven kademesi gerçekleşen isabetleri** (Kapanış olasılıklarıyla, 2023-07+, eşikler yalnız geçmişten):

   | Kademe | MS 1X2 isabeti | Kapsama |
   |---|---:|---:|
   | A | %80,7 | %7,3 |
   | B | %69,9 | %6,7 |
   | C | %59,3 | %17,7 |

   2,5'te B %68,0, C %58,3. Tier A boş kaldı, çünkü 2,5'te %75 isabet veren olasılık bölgesi geçmişte yeterince
   yoktu.
6. **Değer, CLV ve ROI** (açılış fiyatına karşı %4+ avantaj, sabit 1 birim):

   | Model | Seçim | ROI | Ham CLV | Adil CLV |
   |---|---:|---:|---:|---:|
   | Stack T-60 | 510 | %−6,2 | +%1,22 (seçimlerin %61'inde pozitif) | %−2,0 |
   | İlk Motor (DC) | 16.103 | %−8,6 | | |

   Stack'in en büyük düşüşü 42,8 birim, DC'ninki 1.418 birim. Stack'te fiyat seçim yönünde kısalıyor (ham CLV
   pozitif), ama adil CLV negatif. Yani Pinnacle'a karşı kârlı bir avantaj **yok**. DC tek başına bahis için
   kullanılmamalı.
7. **Korner.** LightGBM + Negatif Binom, eski takım oranı modelini geçiyor: 9,5'te 0,6870 → 0,6850, ECE 0,023 →
   0,002. Üretim modeliyle aynı seviyede.

## Lig kırılımı

Stack T-60'ın DC'ye göre en çok kazandığı ligler T1, D1, P1 (log-loss −0,045 ile −0,028). En az kazandığı ligler
E2, EC, E1. SC3'te kazanç yok (+0,002). Tam tablo raporda.

## Kararlar

- Fiyatlı maçlar Kapanış Motoru'nda kalır.
- Güven kademesi günlük rapora eklendi. Değer onayı değildir.
- Fiyatsız maç için DC + LightGBM stacking, İlk Motor'un yerine **aday**. `AGENTS.md` gereği önce gölge kayıtla
  canlı ölçülmeli; otomatik üretime alınmadı.
- Bahis kuralları değişmez. Model avantajı keskin fiyata karşı ölçülmeye devam eder.
