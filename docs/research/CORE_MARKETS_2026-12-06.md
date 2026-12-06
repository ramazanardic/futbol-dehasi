# 6 Aralık: takım kimliği ve üç çekirdek pazar

## Düzeltilen veri hatası

Nesine’nin `Atl Madrid` adı, sezon xG ve Dixon–Coles arşiv yollarında farklı bir Madrid takımına kayabiliyordu. Ortak doğrulama, bilinen sağlayıcı adlarını kulüp ve kadro düzeyinde karşılaştırır. A takım, B/C, yaş grubu ve kadın takımı ayrıdır. Arşivde doğrulanmış tek bir eşleşme yoksa sistem o girdiyi kullanmaz. Diğer takımların mevcut eşleme kuralı değişmedi. Bu değişiklik eski tahmin kayıtlarını geriye dönük değiştirmez.

6 Aralık Atlético–Betis kontrolü: sezon xG **Ath Madrid–Betis 1,976–1,180**; Dixon–Coles **Ath Madrid–Betis 1,78–0,70**. İki algoritmanın farklı beklenen golleri aynı takım adlarını kullanır. Real Madrid ayrı kontrol olarak kalır.

## Tekrarlanabilir arşiv testi

```text
python scripts/backtest_core_markets.py --cutoff 2026-12-06 --out reports/research/core_markets_2020plus_2026-12-06.json
```

Sonuç skoru geçerli ve geçmiş lig/takım verisi yeterli **75.690** maçta iki futbol referansı aynı maçlara uygulandı: son 365 günün lig gol ortalamaları ve ev/deplasman takım formunu lig ortalamasına doğru düzelten Poisson modeli. Aynı günün sonuçları hiçbir maçın tahmin girdisine katılmadı. Yıl ayrımı ve örneklem sayıları raporda. Brier ve log-loss için düşük daha iyi.

| Pazar | Lig ortalaması Brier | Takım modeli Brier | Arşiv piyasasıyla kıyas |
|---|---:|---:|---|
| 1X2 | 0,650892 | 0,622124 | Aynı 39.977 maçta piyasa 0,597586; takım 0,618638 |
| 2,5 Alt/Üst | 0,493186 | 0,500525 | Aynı 39.889 maçta piyasa 0,484077; takım 0,501814 |
| KG Var/Yok | 0,496149 | 0,503512 | Doğrudan KG fiyat alanı yok; türetilmedi |

2,5 golde takım modeli biraz daha çok doğru tarafı seçse de olasılık kalitesi kötüleşti. Bu test **canlı birleşik modelin geçmiş performansı** veya kârlılık testi değildir. Arşiv fiyatlarının kesin gözlem zamanı bilinmiyor; kapanış kolonları kullanılmadı. 1X2 ve Alt/Üst için fiyat kıyası yalnız eşleşen maçlarda yapıldı. KG için piyasa üstünlüğü iddia edilemez. 2026 için 2,5 gol piyasası eşleşmesi yalnız 160 maçta mevcut; bu kesitte basit lig referansı piyasadan düşük Brier verdi (0,498154 ve 0,512175). Genel arşiv sonucu 2026 canlı üstünlüğü olarak okunmamalı.

## Yayın kararı

- 1X2: Takım verisi lig ortalamasını geçti ama arşiv piyasa referansını geçmedi.
- 2,5 Alt/Üst ve KG: Basit takım formunu canlı motora taşımak için kanıt yok.
- Yeni model ağırlığı, oran eşiği, kupon kuralı ve geçmiş tahmin değiştirilmedi. `promotion_allowed=false`.
- Sonraki geçerli kıyas: `mac_onu_uc_karsilastirma.py` ile aynı maç, aynı zaman kesiti, aynı pazar için sızıntısız kayıt. KG ve 2,5 gol piyasası karşılaştırmasında iki tarafı da doğrudan ve güncel alıntıyla doğrulanmayan maç kapsam dışı. 1X2 oranından KG uydurulmaz.
