# Geç kalan Nesine fiyatı

Betik: `scripts/gec_fiyat_olcum.py` (veri biriktikçe yeniden çalıştırılır). Değerler yüzde; ± %95 aralık.

Kayıt: 2026-12-11T22:07:26+00:00 – 2026-12-17T23:00:05+00:00, 16977 Nesine satırı, 534 maç, 24169 global gözlem × taraf.

## Nesine'nin marjı

- Global adil fiyata göre ortalama beklenen değer: -19.6.
- Kapanışın adil fiyatına göre pozitif olan Nesine fiyatı: %0.48 (kapanışı önceden bilsek bile oynanabilecek fiyatların payı).

- Taban, x12: 1542 seçim, şimdiki adil fiyata göre -19.9, CLV -20.2 ± 0.4, CLV > 0 %0.9, getiri -21.3 ± 6.6 (1452 sonuçlu)
- Taban, ou25: 930 seçim, şimdiki adil fiyata göre -19.0, CLV -19.0 ± 0.4, CLV > 0 %0.2, getiri -19.5 ± 5.6 (882 sonuçlu)

Nesine fiyat yaşına göre (şimdiki adil fiyata göre beklenen değer):

- 0-1 saat: 6485 gözlem, -19.3, pozitif %0.0
- 1-6 saat: 9218 gözlem, -19.6, pozitif %0.0
- 6-24 saat: 6579 gözlem, -20.0, pozitif %0.03
- 24-+ saat: 1887 gözlem, -19.4, pozitif %0.0

## Global oynadı, Nesine eski fiyatta

- x12, global ≥ +2 puan: 225 seçim, şimdiki adil fiyata göre -16.6, CLV -17.1 ± 1.1, CLV > 0 %2.2, getiri -15.5 ± 15.0 (209 sonuçlu)
- ou25, global ≥ +2 puan: 163 seçim, şimdiki adil fiyata göre -16.8, CLV -17.1 ± 0.8, CLV > 0 %0.0, getiri -14.1 ± 13.2 (156 sonuçlu)
- x12, global ≥ +4 puan: 73 seçim, şimdiki adil fiyata göre -15.2, CLV -16.3 ± 1.8, CLV > 0 %4.1, getiri -24.0 ± 22.3 (70 sonuçlu)
- ou25, global ≥ +4 puan: 42 seçim, şimdiki adil fiyata göre -16.5, CLV -17.4 ± 1.5, CLV > 0 %0.0, getiri -29.2 ± 26.0 (39 sonuçlu)
- x12, global ≥ +6 puan: 24 seçim, şimdiki adil fiyata göre -12.0, CLV -13.9 ± 3.3, CLV > 0 %4.2, getiri -25.8 ± 35.4 (23 sonuçlu)
- ou25, global ≥ +6 puan: 16 seçim, şimdiki adil fiyata göre -15.1, CLV -16.5 ± 2.8, CLV > 0 %0.0, getiri -47.1 ± 36.9 (16 sonuçlu)
- x12, global ≥ +8 puan: 11 seçim, şimdiki adil fiyata göre -10.0, CLV -14.0 ± 6.2, CLV > 0 %9.1, getiri -22.2 ± 58.3 (10 sonuçlu)
- ou25, global ≥ +8 puan: 4 seçim, şimdiki adil fiyata göre -11.1, CLV -14.7 ± 5.8, CLV > 0 %0.0, getiri -31.2 ± 79.4 (4 sonuçlu)

Zaman bölme (eğitim < 2026-12-15): seçilen eşik 0.06.
- Test: 15 seçim, şimdiki adil fiyata göre -11.7, CLV -13.5 ± 4.5, CLV > 0 %6.7, getiri -17.4 ± 48.8 (14 sonuçlu)

## İlk 11 sonrası

- Global ≥ +0 puan: 172 taraf, Nesine'nin açıklama sonrası ilk fiyatıyla CLV -16.0, pozitif %0.0
- Global ≥ +2 puan: 27 taraf, Nesine'nin açıklama sonrası ilk fiyatıyla CLV -13.2, pozitif %0.0
- Global ≥ +4 puan: 6 taraf, Nesine'nin açıklama sonrası ilk fiyatıyla CLV -10.2, pozitif %0.0
- Global ≥ 2 puan oynadığında Nesine aynı yöne güncelledi: %97.9 (47 taraf), hiç değiştirmedi: 6; ilk değişim medyan 6.2 dk (okuma aralığı 10 dk).

## Polymarket yön sinyali

- Eşleşen maç: 20.
- Polymarket global fiyattan ≥ 2 puan yüksek: 5 taraf, kapanış aynı yön %80.0, Nesine o anki fiyatla CLV -19.8
- Polymarket global fiyattan ≥ 4 puan yüksek: 1 taraf, kapanış aynı yön %0.0, Nesine o anki fiyatla CLV -19.0

## Sonuç

Nesine'nin fiyatı global adil fiyatın ortalama %20 altında. Eski kalmış bir fiyatın değerli olması için global olasılığın Nesine son güncellediğinden beri aynı oranda (örneğin %40'tan %48'e) artmış olması gerekir; bu kayıtta böyle hareket çok seyrek ve Nesine büyük hareketleri dakikalar içinde izliyor.

Uyarı kuralı açılmadı: testte CLV aralığı sıfırın üstünde değil. Kayıtlar her gün birikiyor; betik yeniden çalıştırılınca aynı ölçüm güncellenir.

## Nesine marjı ve kârlı fiyatların ortak özelliği

Veri: `data/nesine_kayit`, 330.825 pazar gözlemi (kadın maçları elendi). Marj = Σ 1/oran.

- Ana pazarlarda marj sabit: medyan MS 1,247; 2,5 Alt/Üst 1,246; KG 1,247; 1,5 ve 3,5 Alt/Üst 1,245-1,246; İY 1,247.
  Alt %5'lik dilim 1,20 civarı. Yani Nesine'nin payı %20-25, Pinnacle'ın yaklaşık 10 katı.
- Oran artırımı ya da kampanya fiyatı bulunmadı: hiçbir gözlemde Σ 1/oran 1,02'nin altına inmedi.
- 1,15'in altındaki 265 gözlem (%0,08) iki türde: 17 Aralık 09:57'deki korner Alt/Üst satırları (yarım güncelleme)
  ve 17 Aralık 14:37-16:54 arası birkaç alt lig maçının (Portekiz 3. Lig, Tayland, Fas, Japonya JFL, Suudi) tüm
  pazarlarının bir anda 1,07 marjla görünmesi. İkincisi kısa süreli; adil fiyatla eşleşen maçı yok, ölçülemedi.
  İkisi de sistematik bir indirim gibi durmuyor.
- Kapanış adil fiyatını geçen %0,48'lik anlar (115 olay, 25 maç): pazar türü, saat ve oran düzeyi tabanla aynı
  dağılımda; marjları da normal (1,20-1,25). Tek belirgin ortak özellik lig: genç takım ve rezerv liglerinde
  (U21, Premier Lig 2, Profesyonel Gelişim Ligi) pay %8,2 (524 olayda, 20 maçın 5'inde), kupalarda %1,05,
  diğer liglerde %0,23. 15 Aralık öncesi %4,5, sonrası %16,4: iki parçada da yüksek. Sebep bu liglerde global
  fiyatın kadro haberiyle maç günü çok oynaması; o anki adil fiyata göre değer yalnız 2 kez (1 maç) görüldü.
- Karar: kural yok, izleme etiketi var. `nesine_uyari` bu liglerdeki adayları `izleme="genc_lig"` ile işaretliyor;
  eşik değişmedi. Yeterli örnek birikince (en az 100 etiketli uyarı) CLV ayrı ölçülecek.
