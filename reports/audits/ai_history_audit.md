# Beş yapay zekânın tüm erişilebilir geçmişine ilişkin veri ve tahmin denetimi

Sonuçlar yalnızca bağımsız skor referansı bulunan maçlar için puanlandı.
Eski CSV'lerdeki TUTTU/YATTI etiketleri ve yazılı skorlar, referans kabul edilmedi.
Git'e sonradan yüklenen maç tahminleri ileriye dönük performans kanıtı değildir.

## Ana tercih özeti

| Yapay zekâ | Ham kayıt | Sonuçlanan tercih | Doğru | İsabet | 1 birim ROI | Kazanan negatif EV | Kaybeden pozitif EV |
|---|---:|---:|---:|---:|---:|---:|---:|
| antigravitytahmin | 455 | 198 | 131 | %66.2 | %-17.4 | 131 | 0 |
| chatgbttahmin | 629 | 412 | 254 | %61.7 | %-16.3 | 254 | 0 |
| claudetahmin | 0 | 0 | 0 | - | - | 0 | 0 |
| geminitahmin | 758 | 88 | 45 | %51.1 | %-33.6 | 44 | 3 |
| grokbottahmin | 666 | 189 | 136 | %72.0 | %-10.7 | 136 | 0 |

## Ham verisi GitHub'da bulunmayan / ikincil ortak skor raporları

Buradaki skorlar ham CSV'den yeniden hesaplanmadı. Günler ve yöntemler farklıdır; yukarıdaki ana tahmin tablosuna EKLENMEZ. Ara raporlar geçici olabilir.

| AI | Gün | Raporlanan doğru / puanlanan | 1 birim getiri | Durum |
|---|---|---:|---:|---|
| claudetahmin | 2026-11-20 | 66/93 | -4.130000000000001 | dosyadaki |
| claudetahmin | 2026-11-21 | 300/442 | -71.02 | dosyadaki |
| geminitahmin | 2026-11-20 | 0/0 | 0.0 | dosyadaki |
| geminitahmin | 2026-11-21 | 0/0 | 0.0 | dosyadaki |
| geminitahmin | 2026-11-24 | 0/0 | 0.0 | dosyadaki |
| geminitahmin | 2026-11-25 | 0/0 | 0.0 | dosyadaki |
| chatgbttahmin | 2026-11-21 | 254/412 | -67.04 | dosyadaki |
| chatgbttahmin | 2026-11-22 | 0/0 | 0.0 | ara |
| grokbottahmin | 2026-11-21 | 0/0 | 0.0 | dosyadaki |
| grokbottahmin | 2026-11-22 | 136/189 | -20.260000000000005 | ara |
| antigravitytahmin | 2026-11-22 | 131/198 | -34.52 | ara |
| antigravitytahmin | 2026-11-24 | 31/48 | -9.709999999999999 | dosyadaki |
| antigravitytahmin | 2026-11-25 | 27/45 | -11.469999999999999 | dosyadaki |

## Tüm maçların 1X2 olasılık kalitesi (ana seçim olmayanlar dahil)

| Yapay zekâ | Sonucu bilinen 1X2 dağılımı | Brier (düşük iyi) | Log-loss (düşük iyi) |
|---|---:|---:|---:|
| antigravitytahmin | 395 | 0.5583 | 0.9407 |
| chatgbttahmin | 613 | 0.5842 | 0.9802 |
| claudetahmin | 0 | - | - |
| geminitahmin | 75 | 0.6675 | 1.0981 |
| grokbottahmin | 606 | 0.5749 | 0.9655 |

## Veri kalitesi, tarihe göre

### antigravitytahmin

- 2026-11-22: 455 satır; 198 sonuçlanabilen ana tercih; 210 boş ana tercih; 0 yalnız isim eşleşmesi; 83 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 33 kupon, 8 doğrulanabilir, 0 kazanan, 75 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.

### chatgbttahmin

- 2026-11-21: 629 satır; 412 sonuçlanabilen ana tercih; 214 boş ana tercih; 0 yalnız isim eşleşmesi; 556 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 6 kupon, 6 doğrulanabilir, 1 kazanan, 0 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.

### claudetahmin

- Ham tarihli dosya yok; yokluk başarısızlık değildir.
### geminitahmin

- 2026-11-20: 103 satır; 75 sonuçlanabilen ana tercih; 0 boş ana tercih; 75 yalnız isim eşleşmesi; 103 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 9 kupon, 3 doğrulanabilir, 0 kazanan, 11 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.
- 2026-11-21: 47 satır; 13 sonuçlanabilen ana tercih; 0 boş ana tercih; 13 yalnız isim eşleşmesi; 47 satırın başlama saati Git'te ilk yayından önce; 11 skor ve 6 TUTTU/YATTI çelişkisi.
  Kupon: 2 kupon, 0 doğrulanabilir, 0 kazanan, 0 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.
- 2026-11-24: 40 satır; 0 sonuçlanabilen ana tercih; 40 boş ana tercih; 0 yalnız isim eşleşmesi; 2 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 55 kupon, 0 doğrulanabilir, 0 kazanan, 30 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.
- 2026-11-25: 32 satır; 0 sonuçlanabilen ana tercih; 32 boş ana tercih; 0 yalnız isim eşleşmesi; 32 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 57 kupon, 0 doğrulanabilir, 0 kazanan, 0 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.
- 2026-11-26: 47 satır; 0 sonuçlanabilen ana tercih; 47 boş ana tercih; 0 yalnız isim eşleşmesi; 47 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 5 kupon, 0 doğrulanabilir, 0 kazanan, 0 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.
- 2026-12-05: 489 satır; 0 sonuçlanabilen ana tercih; 132 boş ana tercih; 0 yalnız isim eşleşmesi; 0 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 0 kupon, 0 doğrulanabilir, 0 kazanan, 0 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.

### grokbottahmin

- 2026-11-21: 188 satır; 0 sonuçlanabilen ana tercih; 188 boş ana tercih; 0 yalnız isim eşleşmesi; 188 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 0 kupon, 0 doğrulanabilir, 0 kazanan, 0 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.
- 2026-11-22: 478 satır; 189 sonuçlanabilen ana tercih; 252 boş ana tercih; 0 yalnız isim eşleşmesi; 0 satırın başlama saati Git'te ilk yayından önce; 0 skor ve 0 TUTTU/YATTI çelişkisi.
  Kupon: 0 kupon, 0 doğrulanabilir, 0 kazanan, 0 kuponlar arası tekrarlanan maç. Maç önü karar ve fiyat zamanı kanıtı: 0.

## Tüm fiyatlanan bahis pazarları (yalnız ana seçimler değil)

Bu tarama nesine_global.json kayıtlarındaki bütün sunulan pazarları kapsar. Aynı maçın farklı bahisleri bağımsız değildir. Ham fair_prob son kupon kalibrasyonu değildir.

- antigravitytahmin 2026-11-22: 495 bülten maçı, 28400 pazar seçimi, 23655 skorla karara bağlanabilen seçim.
  - Kombine (A & B): 923/7014 tercih; 119 farklı maç; varsayımsal ROI %-32.3.
  - İlk yarı: 1137/2403 tercih; 232 farklı maç; varsayımsal ROI %-19.1.
  - Handikap: 538/1913 tercih; 370 farklı maç; varsayımsal ROI %-28.8.
  - Yarı özel: 603/1705 tercih; 119 farklı maç; varsayımsal ROI %-20.6.
  - Ev sahibi golleri: 684/1397 tercih; 369 farklı maç; varsayımsal ROI %-18.5.
  - Deplasman golleri: 668/1385 tercih; 370 farklı maç; varsayımsal ROI %-21.1.
  - Alt/Üst: 636/1377 tercih; 395 farklı maç; varsayımsal ROI %-20.6.
  - Maç sonucu: 394/1211 tercih; 409 farklı maç; varsayımsal ROI %-23.1.
- geminitahmin 2026-12-05: 410 bülten maçı, 34279 pazar seçimi, 0 skorla karara bağlanabilen seçim.
- grokbottahmin 2026-11-21: 161 bülten maçı, 13690 pazar seçimi, 13668 skorla karara bağlanabilen seçim.
  - Kombine (A & B): 624/5000 tercih; 72 farklı maç; varsayımsal ROI %-22.3.
  - İlk yarı: 609/1288 tercih; 119 farklı maç; varsayımsal ROI %-16.7.
  - Yarı özel: 428/1160 tercih; 72 farklı maç; varsayımsal ROI %-15.1.
  - Handikap: 275/1071 tercih; 142 farklı maç; varsayımsal ROI %-25.4.
  - Alt/Üst: 301/692 tercih; 153 farklı maç; varsayımsal ROI %-25.3.
  - Ev sahibi golleri: 324/684 tercih; 142 farklı maç; varsayımsal ROI %-20.5.
  - Deplasman golleri: 326/680 tercih; 142 farklı maç; varsayımsal ROI %-14.3.
  - İY/MS: 52/468 tercih; 52 farklı maç; varsayımsal ROI %-19.3.
- grokbottahmin 2026-11-22: 476 bülten maçı, 24895 pazar seçimi, 20684 skorla karara bağlanabilen seçim.
  - Kombine (A & B): 784/5621 tercih; 104 farklı maç; varsayımsal ROI %-30.9.
  - İlk yarı: 1064/2245 tercih; 222 farklı maç; varsayımsal ROI %-19.3.
  - Handikap: 455/1582 tercih; 340 farklı maç; varsayımsal ROI %-28.0.
  - Yarı özel: 517/1460 tercih; 104 farklı maç; varsayımsal ROI %-21.5.
  - Ev sahibi golleri: 624/1273 tercih; 339 farklı maç; varsayımsal ROI %-19.8.
  - Deplasman golleri: 614/1260 tercih; 339 farklı maç; varsayımsal ROI %-19.0.
  - Maç sonucu: 399/1228 tercih; 415 farklı maç; varsayımsal ROI %-23.4.
  - Alt/Üst: 562/1211 tercih; 365 farklı maç; varsayımsal ROI %-21.2.

## Alternatif JSON kupon taslakları (CSV kuponlardan ayrı)

Yalnızca legs içeren kupon/ticket taslakları notlanır. Aynı taslağın farklı dosyalarda tekrarı olabilir; toplamlar birleştirilmez. Bunlar oynanmış kupon kanıtı değildir.

- antigravitytahmin 2026-11-22 / kasa_koruma_plani.json: 3 taslak; 3 sonucu bilinen; 2 tam isabet.
- antigravitytahmin 2026-11-22 / kupon_30_maks_oran.json: 30 taslak; 8 sonucu bilinen; 0 tam isabet.
- antigravitytahmin 2026-11-22 / kupon_en_emin_17sonrasi.json: 2 taslak; 0 sonucu bilinen; 0 tam isabet.
- grokbottahmin 2026-11-21 / banko_kupon.json: 4 taslak; 4 sonucu bilinen; 3 tam isabet.
- grokbottahmin 2026-11-21 / kupon_7_banko.json: 4 taslak; 4 sonucu bilinen; 0 tam isabet.
- grokbottahmin 2026-11-22 / gece_kupon_0709.json: 3 taslak; 0 sonucu bilinen; 0 tam isabet.

## Gerçekten oynandığı bildirilen arşiv kayıtları

Yalnız placed_bets dosyaları; öneri kuponları bunlara dahil edilmez. Ekran aktarımı ödeme sisteminden bağımsız kanıt değildir.

- placed_bets_2026_11_18.csv: 17 kimlikli kupon; 0 kapanmış/ödemesi kayıtlı; 17 eksik, açık veya belirsiz; 12 maç birden fazla kuponda.
  - A: 4 bacak, durum: unknown, tutar: 90.0 TL, net: hesaplanamaz.
  - D: 8 bacak, durum: unknown, tutar: 100.0 TL, net: hesaplanamaz.
  - C: 4 bacak, durum: unknown, tutar: 50.0 TL, net: hesaplanamaz.
  - F: 6 bacak, durum: unknown, tutar: 100.0 TL, net: hesaplanamaz.
  - E: 2 bacak, durum: unknown, tutar: 50.0 TL, net: hesaplanamaz.
  - H: 9 bacak, durum: unknown, tutar: 100.0 TL, net: hesaplanamaz.
  - G: 4 bacak, durum: unknown, tutar: 100.0 TL, net: hesaplanamaz.
  - K: 2 bacak, durum: unknown, tutar: 50.0 TL, net: hesaplanamaz.
  - J: 2 bacak, durum: unknown, tutar: 100.0 TL, net: hesaplanamaz.
  - I: 7 bacak, durum: unknown, tutar: 150.0 TL, net: hesaplanamaz.
  - L: 4 bacak, durum: unknown, tutar: 100.0 TL, net: hesaplanamaz.
  - N: 4 bacak, durum: unknown, tutar: 50.0 TL, net: hesaplanamaz.
  - M: 5 bacak, durum: unknown, tutar: 149.0 TL, net: hesaplanamaz.
  - X: 8 bacak, durum: unknown, tutar: 100.0 TL, net: hesaplanamaz.
  - O: 2 bacak, durum: unknown, tutar: 100.0 TL, net: hesaplanamaz.
  - P: 2 bacak, durum: unknown, tutar: 50.0 TL, net: hesaplanamaz.
  - Q: 2 bacak, durum: unknown, tutar: 50.0 TL, net: hesaplanamaz.
- placed_bets_2026_11_19.csv: 13 kimlikli kupon; 10 kapanmış/ödemesi kayıtlı; 3 eksik, açık veya belirsiz; 17 maç birden fazla kuponda.
  - P01: 5 bacak, durum: yatti, tutar: 80.0 TL, net: -80.00 TL.
  - P02: 5 bacak, durum: kazandi, tutar: 200.0 TL, net: +1078.97 TL.
  - P03: 7 bacak, durum: yatti, tutar: 100.0 TL, net: -100.00 TL.
  - P04: 7 bacak, durum: yatti, tutar: - TL, net: hesaplanamaz.
  - P05: 1 bacak, durum: bekliyor, tutar: - TL, net: hesaplanamaz.
  - P06: 5 bacak, durum: kazandi, tutar: 150.0 TL, net: +644.33 TL.
  - P07: 6 bacak, durum: bekliyor, tutar: 50.0 TL, net: hesaplanamaz.
  - P08: 7 bacak, durum: yatti, tutar: 50.0 TL, net: -50.00 TL.
  - P09: 7 bacak, durum: yatti, tutar: 50.0 TL, net: -50.00 TL.
  - P10: 7 bacak, durum: yatti, tutar: 200.0 TL, net: -200.00 TL.
  - P11: 3 bacak, durum: yatti, tutar: 50.0 TL, net: -50.00 TL.
  - P12: 5 bacak, durum: yatti, tutar: 50.0 TL, net: -50.00 TL.
  - P13: 6 bacak, durum: yatti, tutar: 100.0 TL, net: -100.00 TL.
  - Yalnız tam sonuçlu kayıtlarda toplam: 1030.00 TL tutar, 2073.30 TL ödeme, +1043.30 TL net. Eksik/açık kuponlar hariç; tüm günün toplamı değil.

## Güvenlik ve yöntem

- Sonucu bilinmeyen maç kayıp sayılmaz; aynı kuponun ödemesi her bacakta tekrar sayılmaz.
- Tahmini kaybeden ama pozitif EV olan seçim ile tutan ama negatif EV olan seçim ayrıştırılır.
- Kalibrasyon ve strateji değişiklikleri, sonuç sonrası seçilmiş aynı maçlarla değil bağımsız ileri dönemle onaylanır.
- Kupon tahminleri, ekran görüntülerinden aktarılmış oynanmış kupon kayıtlarından ayrıdır.
