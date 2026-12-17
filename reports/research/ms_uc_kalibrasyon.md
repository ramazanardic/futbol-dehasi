# MS uç olasılık kalibrasyonu: neden uygulanmadı (17 Ara 2026)

## Bulgu
Karnede MS'in en düşük olasılık dilimi (tahmin ~%7) gerçekte daha az tuttu. Neden: Pinnacle kapanış 1X2 fiyatında bilinen favori/sürpriz eğilimi. Marjsız fiyat sürprizi (düşük olasılıklı sonucu) biraz fazla, beraberliği biraz az veriyor.

Düzeltme: q_k ∝ p_k^γ · exp(β·[k=beraberlik]). Yalnız önceki sezonlardan (en az 3 sezon) uydurulan katsayılar sezonlar boyunca kararlı:

| Sezon | γ | β |
|---|---:|---:|
| 2022/23 | 1.019 | 0.020 |
| 2023/24 | 1.037 | 0.021 |
| 2024/25 | 1.041 | 0.035 |
| 2025/26 | 1.037 | 0.038 |
| 2026/27 | 1.039 | 0.046 |

## Ölçüm (scripts/karne_kiyas.py, 50.193 arşiv maçı, sızıntısız)
Fark log-loss × 100.000 (yeni − eski), gün kümeli standart hata. Kural: hiçbir pazar ~2 SE kötüleşmez, toplam kazanç anlamlı.

MS grubu her biçimde anlamlı iyileşiyor: −14,3 ± 5,3. MS 2 tek başına −10,5 ± 4,3. Ama tablo bu 1X2'ye taşınınca başka pazarlar bozuluyor:

1. Tabloyu düzeltilmiş 1X2'ye yeniden kurmak (gol oranlarını yeniden çözmek): 14 pazar anlamlı kötü (deplasman golleri azalıyor).
2. 1X2'yi gol dağılımlarını sabit tutarak taşımak (IPF), KG adımından önce: toplam −68,8 ± 95,9; 11 pazar kötü (Dep 0,5/1,5 Üst, MS skoru 0-2, ÇŞ X2 + Üst/KG Var).
3. Aynısı, KG adımı ham fiyatla, kayma en son: aynı sonuç (−67,6 ± 96,0; 11 kötü). Neden: skor çarpanı kaymış tablodan öğrenilip deplasman gol dağılımını yeniden oynatıyor.
4. Kayma skor çarpanından sonra, en son adımda: deplasman gol pazarları düzeldi; toplam −92,3 ± 97,8 yine anlamsız; 8 pazar kötü (MS skoru 0-2 +8,3 ± 2,3, ÇŞ X2 + KG Var +8,2 ± 3,5, ÇŞ X2 + 2,5/3,5 Üst, İY/2Y skoru 1-2).
5. Düzeltmeyi yalnız 2,5 Alt maçlara vermek: daha kötü (toplam +37,1 ± 116,7; MS skoru grubu +83,5 ± 22,2).

## Sonuç
Eğilim gerçek ve kararlı, ama tek başına 1X2'ye uygulanınca skor ve kombine pazarlarla çelişiyor: fiyat, sürpriz deplasman galibiyetini az gollü maçlarda fazla, çok gollü maçlarda doğru veriyor ve bu ayrım 1X2 kalibrasyonuyla taşınamıyor. Toplam kazanç hiçbir biçimde anlamlı değil, her biçimde 8–14 pazar anlamlı kötüleşiyor. Canlı motora eklenmedi.

Yeniden denemek için: skor tablosunun kendisini (skor hücresi başına, 1X2 ve toplam gol koşullu) öğrenen bir düzeltme gerekir; 1X2 üzerinden giden her biçim yukarıdaki çelişkiye takılıyor. Çalışma dalı: `claude/ms-uc-kalibrasyon`.
