# Nesine marjı ve kârlı fiyatların ortak özelliği

Geç fiyat ölçümünün (`gec_nesine.md`) devamı. Tek seferlik ölçüm.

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
