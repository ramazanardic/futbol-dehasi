# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-29

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 17 | 17 | 3 | 11 / 14 | %78.6 | %52.4 – %92.4 | %86.4 | %42.6 | 0.1793 |
| MS 1 | 3 | 17 | 51 | 4 | 40 / 47 | %85.1 | %72.3 – %92.6 | %82.6 | %42.6 | 0.1239 |
| MS 1 | 5 | 17 | 85 | 7 | 61 / 78 | %78.2 | %67.8 – %85.9 | %79.0 | %42.6 | 0.1594 |
| MS 1 | 10 | 17 | 170 | 20 | 103 / 150 | %68.7 | %60.9 – %75.5 | %72.3 | %42.6 | 0.1798 |
| MS X | 1 | 17 | 17 | 4 | 6 / 13 | %46.2 | %23.2 – %70.9 | %34.9 | %24.6 | 0.2612 |
| MS X | 3 | 17 | 51 | 5 | 19 / 46 | %41.3 | %28.3 – %55.7 | %33.7 | %24.6 | 0.2485 |
| MS X | 5 | 17 | 85 | 9 | 27 / 76 | %35.5 | %25.7 – %46.7 | %33.0 | %24.6 | 0.2284 |
| MS X | 10 | 17 | 170 | 20 | 52 / 150 | %34.7 | %27.5 – %42.6 | %31.2 | %24.6 | 0.2261 |
| MS 2 | 1 | 17 | 17 | 3 | 13 / 14 | %92.9 | %68.5 – %98.7 | %85.6 | %32.9 | 0.0561 |
| MS 2 | 3 | 17 | 51 | 7 | 37 / 44 | %84.1 | %70.6 – %92.1 | %78.4 | %32.9 | 0.1272 |
| MS 2 | 5 | 17 | 85 | 9 | 58 / 76 | %76.3 | %65.6 – %84.5 | %72.9 | %32.9 | 0.1624 |
| MS 2 | 10 | 17 | 170 | 19 | 93 / 151 | %61.6 | %53.6 – %69.0 | %63.6 | %32.9 | 0.2001 |
| 2.5 Üst | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %77.8 | %54.1 | 0.2190 |
| 2.5 Üst | 3 | 17 | 51 | 3 | 34 / 48 | %70.8 | %56.8 – %81.8 | %73.8 | %54.1 | 0.2113 |
| 2.5 Üst | 5 | 17 | 85 | 5 | 55 / 80 | %68.8 | %57.9 – %77.8 | %71.1 | %54.1 | 0.2139 |
| 2.5 Üst | 10 | 16 | 160 | 15 | 93 / 145 | %64.1 | %56.1 – %71.5 | %68.3 | %54.2 | 0.2218 |
| KG Var | 1 | 17 | 17 | 1 | 10 / 16 | %62.5 | %38.6 – %81.5 | %66.6 | %55.1 | 0.2583 |
| KG Var | 3 | 17 | 51 | 5 | 28 / 46 | %60.9 | %46.5 – %73.6 | %64.9 | %55.1 | 0.2465 |
| KG Var | 5 | 17 | 85 | 7 | 49 / 78 | %62.8 | %51.7 – %72.7 | %63.9 | %55.1 | 0.2389 |
| KG Var | 10 | 16 | 160 | 19 | 82 / 141 | %58.2 | %49.9 – %66.0 | %62.4 | %55.2 | 0.2457 |
| 2.5 Üst & KG Var | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %57.5 | %42.8 | 0.2576 |
| 2.5 Üst & KG Var | 3 | 17 | 51 | 4 | 29 / 47 | %61.7 | %47.4 – %74.2 | %55.9 | %42.8 | 0.2543 |
| 2.5 Üst & KG Var | 5 | 17 | 85 | 7 | 45 / 78 | %57.7 | %46.6 – %68.0 | %54.4 | %42.8 | 0.2444 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 17 | 75 / 143 | %52.4 | %44.3 – %60.5 | %52.6 | %42.8 | 0.2530 |
| MS 1 & 2.5 Üst | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %67.9 | %26.8 | 0.2207 |
| MS 1 & 2.5 Üst | 3 | 17 | 51 | 3 | 26 / 48 | %54.2 | %40.3 – %67.4 | %59.5 | %26.8 | 0.2378 |
| MS 1 & 2.5 Üst | 5 | 17 | 85 | 6 | 38 / 79 | %48.1 | %37.4 – %58.9 | %54.9 | %26.8 | 0.2282 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 15 | 60 / 145 | %41.4 | %33.7 – %49.5 | %49.4 | %26.9 | 0.2196 |
| MS X & 2.5 Üst | 1 | 17 | 17 | 1 | 2 / 16 | %12.5 | %3.5 – %36.0 | %10.2 | %7.6 | 0.1101 |
| MS X & 2.5 Üst | 3 | 17 | 51 | 5 | 3 / 46 | %6.5 | %2.2 – %17.5 | %9.7 | %7.6 | 0.0620 |
| MS X & 2.5 Üst | 5 | 17 | 85 | 6 | 9 / 79 | %11.4 | %6.1 – %20.3 | %9.4 | %7.6 | 0.1000 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 17 | 14 / 143 | %9.8 | %5.9 – %15.8 | %8.9 | %7.5 | 0.0884 |
| MS 2 & 2.5 Üst | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %58.6 | %19.8 | 0.1834 |
| MS 2 & 2.5 Üst | 3 | 17 | 51 | 3 | 27 / 48 | %56.2 | %42.3 – %69.3 | %50.9 | %19.8 | 0.2310 |
| MS 2 & 2.5 Üst | 5 | 17 | 85 | 5 | 39 / 80 | %48.8 | %38.1 – %59.5 | %46.3 | %19.8 | 0.2232 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 13 | 57 / 147 | %38.8 | %31.3 – %46.8 | %40.4 | %19.8 | 0.2122 |
| İY 1 | 1 | 17 | 17 | 3 | 10 / 14 | %71.4 | %45.4 – %88.3 | %67.9 | %33.5 | 0.2207 |
| İY 1 | 3 | 17 | 51 | 4 | 33 / 47 | %70.2 | %56.0 – %81.3 | %63.2 | %33.5 | 0.2234 |
| İY 1 | 5 | 17 | 85 | 9 | 51 / 76 | %67.1 | %55.9 – %76.6 | %60.1 | %33.5 | 0.2217 |
| İY 1 | 10 | 17 | 170 | 22 | 81 / 148 | %54.7 | %46.7 – %62.5 | %54.7 | %33.5 | 0.2253 |
| İY X | 1 | 17 | 17 | 1 | 10 / 16 | %62.5 | %38.6 – %81.5 | %50.3 | %38.3 | 0.2358 |
| İY X | 3 | 17 | 51 | 6 | 29 / 45 | %64.4 | %49.8 – %76.8 | %49.2 | %38.3 | 0.2462 |
| İY X | 5 | 17 | 85 | 12 | 45 / 73 | %61.6 | %50.2 – %71.9 | %48.3 | %38.3 | 0.2450 |
| İY X | 10 | 17 | 170 | 26 | 75 / 144 | %52.1 | %44.0 – %60.1 | %46.6 | %38.3 | 0.2445 |
| İY 2 | 1 | 17 | 17 | 3 | 9 / 14 | %64.3 | %38.8 – %83.7 | %66.1 | %28.2 | 0.2034 |
| İY 2 | 3 | 17 | 51 | 6 | 29 / 45 | %64.4 | %49.8 – %76.8 | %58.4 | %28.2 | 0.2179 |
| İY 2 | 5 | 17 | 85 | 9 | 43 / 76 | %56.6 | %45.4 – %67.1 | %53.8 | %28.2 | 0.2209 |
| İY 2 | 10 | 17 | 170 | 21 | 73 / 149 | %49.0 | %41.1 – %56.9 | %46.9 | %28.2 | 0.2237 |
| İY 1.5 Üst | 1 | 17 | 17 | 1 | 8 / 16 | %50.0 | %28.0 – %72.0 | %55.3 | %36.9 | 0.2723 |
| İY 1.5 Üst | 3 | 17 | 51 | 4 | 22 / 47 | %46.8 | %33.3 – %60.8 | %51.5 | %36.9 | 0.2541 |
| İY 1.5 Üst | 5 | 17 | 85 | 7 | 33 / 78 | %42.3 | %32.0 – %53.4 | %49.1 | %36.9 | 0.2500 |
| İY 1.5 Üst | 10 | 16 | 160 | 17 | 59 / 143 | %41.3 | %33.5 – %49.5 | %46.8 | %36.9 | 0.2464 |
| İY KG Var | 1 | 17 | 17 | 3 | 4 / 14 | %28.6 | %11.7 – %54.6 | %28.3 | %21.4 | 0.2238 |
| İY KG Var | 3 | 17 | 51 | 7 | 13 / 44 | %29.5 | %18.2 – %44.2 | %27.3 | %21.4 | 0.2217 |
| İY KG Var | 5 | 17 | 85 | 10 | 20 / 75 | %26.7 | %18.0 – %37.6 | %26.5 | %21.4 | 0.1991 |
| İY KG Var | 10 | 16 | 160 | 22 | 35 / 138 | %25.4 | %18.8 – %33.2 | %25.5 | %21.5 | 0.1930 |
| İki Yarıda KG Var | 1 | 17 | 17 | 3 | 1 / 14 | %7.1 | %1.3 – %31.5 | %11.0 | %5.7 | 0.0730 |
| İki Yarıda KG Var | 3 | 17 | 51 | 7 | 3 / 44 | %6.8 | %2.3 – %18.2 | %10.2 | %5.7 | 0.0673 |
| İki Yarıda KG Var | 5 | 17 | 85 | 10 | 7 / 75 | %9.3 | %4.6 – %18.0 | %9.7 | %5.7 | 0.0862 |
| İki Yarıda KG Var | 10 | 16 | 160 | 22 | 10 / 138 | %7.2 | %4.0 – %12.8 | %9.0 | %5.7 | 0.0687 |
| 5.5 Üst | 1 | 17 | 17 | 1 | 2 / 16 | %12.5 | %3.5 – %36.0 | %22.9 | %7.6 | 0.1221 |
| 5.5 Üst | 3 | 17 | 51 | 3 | 11 / 48 | %22.9 | %13.3 – %36.5 | %19.2 | %7.6 | 0.1786 |
| 5.5 Üst | 5 | 17 | 85 | 5 | 12 / 80 | %15.0 | %8.8 – %24.4 | %17.1 | %7.6 | 0.1241 |
| 5.5 Üst | 10 | 16 | 160 | 15 | 20 / 145 | %13.8 | %9.1 – %20.3 | %14.8 | %7.6 | 0.1146 |
| İY 1 & İY 1.5 Üst | 1 | 10 | 10 | 1 | 3 / 9 | %33.3 | %12.1 – %64.6 | %37.8 | %13.6 | 0.2097 |
| İY 1 & İY 1.5 Üst | 3 | 10 | 30 | 3 | 6 / 27 | %22.2 | %10.6 – %40.8 | %31.2 | %13.6 | 0.1620 |
| İY 1 & İY 1.5 Üst | 5 | 10 | 50 | 5 | 6 / 45 | %13.3 | %6.3 – %26.2 | %27.6 | %13.6 | 0.1196 |
| İY 1 & İY 1.5 Üst | 10 | 9 | 90 | 15 | 12 / 75 | %16.0 | %9.4 – %25.9 | %24.7 | %13.5 | 0.1376 |
| İY X & İY 1.5 Üst | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %14.2 | %11.0 | 0.1015 |
| İY X & İY 1.5 Üst | 3 | 10 | 30 | 4 | 3 / 26 | %11.5 | %4.0 – %29.0 | %13.7 | %11.0 | 0.1028 |
| İY X & İY 1.5 Üst | 5 | 10 | 50 | 5 | 7 / 45 | %15.6 | %7.7 – %28.8 | %13.4 | %11.0 | 0.1325 |
| İY X & İY 1.5 Üst | 10 | 9 | 90 | 14 | 8 / 76 | %10.5 | %5.4 – %19.4 | %13.2 | %10.9 | 0.0957 |
| İY 2 & İY 1.5 Üst | 1 | 10 | 10 | 1 | 3 / 9 | %33.3 | %12.1 – %64.6 | %28.6 | %9.9 | 0.2241 |
| İY 2 & İY 1.5 Üst | 3 | 10 | 30 | 3 | 6 / 27 | %22.2 | %10.6 – %40.8 | %23.6 | %9.9 | 0.1569 |
| İY 2 & İY 1.5 Üst | 5 | 10 | 50 | 5 | 10 / 45 | %22.2 | %12.5 – %36.3 | %20.9 | %9.9 | 0.1567 |
| İY 2 & İY 1.5 Üst | 10 | 9 | 90 | 12 | 16 / 78 | %20.5 | %13.0 – %30.8 | %18.4 | %10.1 | 0.1537 |
| İY/MS 1/1 | 1 | 17 | 17 | 3 | 10 / 14 | %71.4 | %45.4 – %88.3 | %65.2 | %24.8 | 0.2266 |
| İY/MS 1/1 | 3 | 17 | 51 | 4 | 32 / 47 | %68.1 | %53.8 – %79.6 | %60.0 | %24.8 | 0.2322 |
| İY/MS 1/1 | 5 | 17 | 85 | 7 | 47 / 78 | %60.3 | %49.2 – %70.4 | %56.1 | %24.8 | 0.2326 |
| İY/MS 1/1 | 10 | 17 | 170 | 21 | 71 / 149 | %47.7 | %39.8 – %55.6 | %50.0 | %24.8 | 0.2212 |
| İY/MS 1/0 | 1 | 17 | 17 | 3 | 2 / 14 | %14.3 | %4.0 – %39.9 | %6.3 | %5.6 | 0.1286 |
| İY/MS 1/0 | 3 | 17 | 51 | 8 | 2 / 43 | %4.7 | %1.3 – %15.5 | %6.3 | %5.6 | 0.0445 |
| İY/MS 1/0 | 5 | 17 | 85 | 11 | 2 / 74 | %2.7 | %0.7 – %9.3 | %6.2 | %5.6 | 0.0274 |
| İY/MS 1/0 | 10 | 17 | 170 | 24 | 8 / 146 | %5.5 | %2.8 – %10.4 | %6.1 | %5.6 | 0.0518 |
| İY/MS 1/2 | 1 | 17 | 17 | 3 | 3 / 14 | %21.4 | %7.6 – %47.6 | %4.5 | %3.1 | 0.1976 |
| İY/MS 1/2 | 3 | 17 | 51 | 8 | 3 / 43 | %7.0 | %2.4 – %18.6 | %4.3 | %3.1 | 0.0655 |
| İY/MS 1/2 | 5 | 17 | 85 | 12 | 5 / 73 | %6.8 | %3.0 – %15.1 | %4.2 | %3.1 | 0.0643 |
| İY/MS 1/2 | 10 | 17 | 170 | 20 | 6 / 150 | %4.0 | %1.8 – %8.5 | %3.9 | %3.1 | 0.0382 |
| İY/MS 0/1 | 1 | 17 | 17 | 2 | 0 / 15 | %0.0 | %0.0 – %20.4 | %21.7 | %15.3 | 0.0473 |
| İY/MS 0/1 | 3 | 17 | 51 | 4 | 7 / 47 | %14.9 | %7.4 – %27.7 | %21.0 | %15.3 | 0.1309 |
| İY/MS 0/1 | 5 | 17 | 85 | 9 | 15 / 76 | %19.7 | %12.3 – %30.0 | %20.5 | %15.3 | 0.1596 |
| İY/MS 0/1 | 10 | 17 | 170 | 19 | 27 / 151 | %17.9 | %12.6 – %24.8 | %19.5 | %15.3 | 0.1468 |
| İY/MS 0/0 | 1 | 17 | 17 | 1 | 5 / 16 | %31.2 | %14.2 – %55.6 | %23.5 | %13.1 | 0.2160 |
| İY/MS 0/0 | 3 | 17 | 51 | 7 | 12 / 44 | %27.3 | %16.3 – %41.8 | %22.5 | %13.1 | 0.1984 |
| İY/MS 0/0 | 5 | 17 | 85 | 12 | 19 / 73 | %26.0 | %17.3 – %37.1 | %21.7 | %13.1 | 0.1925 |
| İY/MS 0/0 | 10 | 17 | 170 | 25 | 35 / 145 | %24.1 | %17.9 – %31.7 | %20.0 | %13.1 | 0.1827 |
| İY/MS 0/2 | 1 | 17 | 17 | 2 | 1 / 15 | %6.7 | %1.2 – %29.8 | %22.3 | %9.8 | 0.0863 |
| İY/MS 0/2 | 3 | 17 | 51 | 8 | 9 / 43 | %20.9 | %11.4 – %35.2 | %21.2 | %9.8 | 0.1668 |
| İY/MS 0/2 | 5 | 17 | 85 | 11 | 16 / 74 | %21.6 | %13.8 – %32.3 | %20.5 | %9.8 | 0.1717 |
| İY/MS 0/2 | 10 | 17 | 170 | 21 | 31 / 149 | %20.8 | %15.1 – %28.0 | %19.2 | %9.8 | 0.1658 |
| İY/MS 2/1 | 1 | 17 | 17 | 3 | 0 / 14 | %0.0 | %0.0 – %21.5 | %4.5 | %2.5 | 0.0020 |
| İY/MS 2/1 | 3 | 17 | 51 | 12 | 1 / 39 | %2.6 | %0.5 – %13.2 | %4.4 | %2.5 | 0.0253 |
| İY/MS 2/1 | 5 | 17 | 85 | 15 | 1 / 70 | %1.4 | %0.3 – %7.7 | %4.2 | %2.5 | 0.0148 |
| İY/MS 2/1 | 10 | 17 | 170 | 25 | 6 / 145 | %4.1 | %1.9 – %8.7 | %4.0 | %2.5 | 0.0397 |
| İY/MS 2/0 | 1 | 17 | 17 | 3 | 1 / 14 | %7.1 | %1.3 – %31.5 | %6.1 | %5.9 | 0.0661 |
| İY/MS 2/0 | 3 | 17 | 51 | 8 | 4 / 43 | %9.3 | %3.7 – %21.6 | %6.0 | %5.9 | 0.0851 |
| İY/MS 2/0 | 5 | 17 | 85 | 10 | 4 / 75 | %5.3 | %2.1 – %12.9 | %6.0 | %5.9 | 0.0503 |
| İY/MS 2/0 | 10 | 17 | 170 | 24 | 9 / 146 | %6.2 | %3.3 – %11.3 | %5.9 | %5.9 | 0.0578 |
| İY/MS 2/2 | 1 | 17 | 17 | 3 | 9 / 14 | %64.3 | %38.8 – %83.7 | %63.4 | %19.8 | 0.1996 |
| İY/MS 2/2 | 3 | 17 | 51 | 6 | 26 / 45 | %57.8 | %43.3 – %71.0 | %54.6 | %19.8 | 0.2263 |
| İY/MS 2/2 | 5 | 17 | 85 | 9 | 38 / 76 | %50.0 | %39.0 – %61.0 | %49.4 | %19.8 | 0.2212 |
| İY/MS 2/2 | 10 | 17 | 170 | 21 | 60 / 149 | %40.3 | %32.7 – %48.3 | %41.3 | %19.8 | 0.2109 |

### 2026-12-29 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %74.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %73.6 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %70.5 | Eksik |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %68.3 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.1 | Eksik |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %63.9 | Eksik |
| 7 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %63.6 | Eksik |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %62.9 | Eksik |
| 9 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %59.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %56.8 | Eksik |

</details>

<details><summary>MS X • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %36.2 | Eksik |
| 2 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %34.0 | Tutmadı |
| 3 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %33.3 | Tuttu |
| 4 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %33.3 | Eksik |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %32.2 | Tutmadı |
| 6 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %29.7 | Eksik |
| 7 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %29.7 | Eksik |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %29.4 | Eksik |
| 9 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %29.1 | Tuttu |
| 10 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %28.9 | Tutmadı |

</details>

<details><summary>MS 2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %73.3 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %70.8 | Eksik |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %70.7 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %65.7 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %59.8 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %56.1 | Eksik |
| 7 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %52.8 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %52.8 | Eksik |
| 9 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %51.9 | Eksik |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %50.5 | Tuttu |

</details>

<details><summary>2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %71.0 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.3 | Eksik |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %66.0 | Eksik |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %65.5 | Eksik |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %65.4 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.6 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %61.9 | Eksik |
| 8 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %60.1 | Eksik |
| 9 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %60.0 | Eksik |
| 10 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %59.9 | Tutmadı |

</details>

<details><summary>KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %69.0 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %62.8 | Eksik |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.5 | Eksik |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %62.5 | Eksik |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %61.8 | Eksik |
| 6 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %61.6 | Tutmadı |
| 7 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %60.9 | Eksik |
| 8 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %60.8 | Eksik |
| 9 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %60.7 | Eksik |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %60.5 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %60.3 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %54.0 | Eksik |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %52.2 | Eksik |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %51.5 | Eksik |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %51.1 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %51.0 | Eksik |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %51.0 | Eksik |
| 8 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %50.6 | Eksik |
| 9 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %50.1 | Eksik |
| 10 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %50.0 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %51.8 | Eksik |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.3 | Eksik |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %47.0 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %43.6 | Eksik |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %42.9 | Eksik |
| 7 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %41.4 | Eksik |
| 8 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %40.3 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %39.4 | Eksik |
| 10 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %38.6 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %11.5 | Eksik |
| 2 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %9.5 | Eksik |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %9.2 | Eksik |
| 4 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %9.1 | Tutmadı |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %9.0 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %9.0 | Eksik |
| 7 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %8.9 | Eksik |
| 8 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %8.7 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %8.7 | Eksik |
| 10 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %8.6 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %48.1 | Eksik |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.2 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %45.2 | Eksik |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %39.8 | Eksik |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %37.0 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %36.8 | Eksik |
| 7 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %34.1 | Eksik |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %33.7 | Eksik |
| 9 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %32.0 | Tuttu |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %30.0 | Eksik |

</details>

<details><summary>İY 1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %54.9 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %54.9 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %53.0 | Eksik |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.8 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %50.0 | Eksik |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %48.4 | Eksik |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %47.2 | Eksik |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %46.0 | Eksik |
| 9 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.2 | Eksik |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %42.6 | Eksik |

</details>

<details><summary>İY X • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %52.4 | Eksik |
| 2 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %49.6 | Tuttu |
| 3 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %49.6 | Tuttu |
| 4 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %49.2 | Tuttu |
| 5 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %48.9 | Eksik |
| 6 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %46.5 | Tuttu |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %45.7 | Tutmadı |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %44.8 | Eksik |
| 9 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %44.6 | Eksik |
| 10 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %44.3 | Eksik |

</details>

<details><summary>İY 2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %51.5 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %50.6 | Eksik |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %50.2 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %47.0 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %43.5 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %40.8 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %39.3 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %38.5 | Eksik |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %37.3 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %37.1 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %49.7 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %45.9 | Eksik |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %45.6 | Eksik |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %43.9 | Eksik |
| 5 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.7 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %41.4 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %41.1 | Eksik |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.5 | Eksik |
| 9 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %40.4 | Tutmadı |
| 10 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %40.1 | Eksik |

</details>

<details><summary>İY KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %30.7 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %25.6 | Eksik |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %24.7 | Eksik |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %24.7 | Eksik |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %24.5 | Eksik |
| 6 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %24.3 | Eksik |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %24.1 | Eksik |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %24.0 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %23.9 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %23.6 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %12.4 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %9.2 | Eksik |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %8.6 | Eksik |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.4 | Eksik |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.3 | Eksik |
| 6 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %8.2 | Eksik |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %8.1 | Eksik |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %8.0 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %8.0 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %7.9 | Eksik |

</details>

<details><summary>5.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.9 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %12.3 | Eksik |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %11.9 | Eksik |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %11.9 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %10.1 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %9.9 | Eksik |
| 8 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.9 | Eksik |
| 9 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %8.9 | Tutmadı |
| 10 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.8 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %28.7 | Eksik |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %27.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %27.4 | Eksik |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %25.0 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %23.4 | Eksik |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %22.9 | Eksik |
| 7 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %22.8 | Eksik |
| 8 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %21.7 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %20.4 | Eksik |
| 10 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.8 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.2 | Eksik |
| 2 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %13.6 | Eksik |
| 3 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 5 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %13.4 | Tutmadı |
| 6 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %13.3 | Eksik |
| 7 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 9 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 10 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %13.1 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %25.0 | Eksik |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %24.5 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %22.8 | Eksik |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %20.3 | Eksik |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %18.7 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.1 | Eksik |
| 7 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %16.8 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %16.6 | Eksik |
| 9 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %15.7 | Tutmadı |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %14.6 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %50.1 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %47.7 | Eksik |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %44.9 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %44.7 | Eksik |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %41.8 | Eksik |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.9 | Eksik |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %40.3 | Eksik |
| 9 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %36.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %35.8 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.3 | Eksik |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.2 | Eksik |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.2 | Eksik |
| 4 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %6.2 | Tutmadı |
| 5 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 6 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 7 | 202612291245-al-akhdoud-al-orubah | 29.12 08.00 | 15.45 | %6.1 | Tutmadı |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %6.1 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 10 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %6.0 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %4.1 | Eksik |
| 2 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %4.1 | Eksik |
| 3 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %3.9 | Eksik |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 5 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 7 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %3.7 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %3.7 | Eksik |
| 9 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %3.6 | Eksik |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %3.5 | Tuttu |

</details>

<details><summary>İY/MS 0/1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %20.4 | Tutmadı |
| 2 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %20.3 | Tutmadı |
| 3 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %20.0 | Eksik |
| 4 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.9 | Eksik |
| 5 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %19.7 | Tutmadı |
| 6 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %19.3 | Tutmadı |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.8 | Tutmadı |
| 8 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %18.6 | Eksik |
| 9 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %18.2 | Eksik |
| 10 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %18.0 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %25.7 | Eksik |
| 2 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %22.8 | Tutmadı |
| 3 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %22.4 | Tuttu |
| 4 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %22.1 | Eksik |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %21.8 | Tutmadı |
| 6 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %19.6 | Tuttu |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.9 | Tutmadı |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %18.2 | Eksik |
| 9 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %18.1 | Eksik |
| 10 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %17.9 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %22.3 | Eksik |
| 2 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %21.4 | Tutmadı |
| 3 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %21.0 | Eksik |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %20.1 | Eksik |
| 5 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %18.9 | Eksik |
| 6 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %18.8 | Tutmadı |
| 7 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %18.8 | Eksik |
| 8 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.4 | Eksik |
| 9 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %17.7 | Eksik |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %17.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %4.4 | Eksik |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %4.3 | Eksik |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %4.3 | Eksik |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %4.3 | Eksik |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %4.2 | Tutmadı |
| 6 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %4.2 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %4.0 | Eksik |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 9 | 202612291945-wealdstone-fc-eastleigh-fc | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 10 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %3.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.0 | Eksik |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.0 | Eksik |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.0 | Eksik |
| 4 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %5.9 | Tutmadı |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %5.9 | Eksik |
| 6 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %5.9 | Tutmadı |
| 7 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %5.9 | Eksik |
| 8 | 202612291245-al-akhdoud-al-orubah | 29.12 08.00 | 15.45 | %5.9 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %5.8 | Eksik |
| 10 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %5.8 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.4 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %45.8 | Eksik |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %45.5 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %41.4 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %37.2 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %34.0 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %31.4 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %31.4 | Eksik |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %30.9 | Eksik |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %29.8 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-29

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 18 | 18 | 0 | 16 / 18 | %88.9 | %67.2 – %96.9 | %83.9 | %42.6 | 0.0757 |
| MS 1 | 3 | 18 | 54 | 2 | 45 / 52 | %86.5 | %74.7 – %93.3 | %79.9 | %42.6 | 0.1160 |
| MS 1 | 5 | 18 | 90 | 4 | 65 / 86 | %75.6 | %65.5 – %83.4 | %74.0 | %42.6 | 0.1499 |
| MS 1 | 10 | 16 | 160 | 12 | 105 / 148 | %70.9 | %63.2 – %77.7 | %68.7 | %42.8 | 0.1690 |
| MS X | 1 | 18 | 18 | 3 | 8 / 15 | %53.3 | %30.1 – %75.2 | %33.4 | %25.1 | 0.2929 |
| MS X | 3 | 18 | 54 | 7 | 21 / 47 | %44.7 | %31.4 – %58.8 | %31.6 | %25.1 | 0.2636 |
| MS X | 5 | 18 | 90 | 12 | 33 / 78 | %42.3 | %32.0 – %53.4 | %30.1 | %25.1 | 0.2562 |
| MS X | 10 | 16 | 160 | 17 | 52 / 143 | %36.4 | %28.9 – %44.5 | %29.0 | %24.9 | 0.2338 |
| MS 2 | 1 | 18 | 18 | 2 | 15 / 16 | %93.8 | %71.7 – %98.9 | %81.5 | %32.3 | 0.0664 |
| MS 2 | 3 | 18 | 54 | 5 | 37 / 49 | %75.5 | %61.9 – %85.4 | %73.2 | %32.3 | 0.1369 |
| MS 2 | 5 | 18 | 90 | 10 | 53 / 80 | %66.2 | %55.4 – %75.7 | %66.3 | %32.3 | 0.1581 |
| MS 2 | 10 | 16 | 160 | 16 | 80 / 144 | %55.6 | %47.4 – %63.4 | %60.0 | %32.3 | 0.2013 |
| 2.5 Üst | 1 | 18 | 18 | 1 | 13 / 17 | %76.5 | %52.7 – %90.4 | %77.2 | %54.4 | 0.1866 |
| 2.5 Üst | 3 | 18 | 54 | 5 | 34 / 49 | %69.4 | %55.5 – %80.5 | %72.3 | %54.4 | 0.2084 |
| 2.5 Üst | 5 | 17 | 85 | 7 | 50 / 78 | %64.1 | %53.0 – %73.9 | %70.3 | %54.4 | 0.2213 |
| 2.5 Üst | 10 | 15 | 150 | 15 | 87 / 135 | %64.4 | %56.1 – %72.0 | %68.3 | %54.2 | 0.2246 |
| KG Var | 1 | 18 | 18 | 3 | 7 / 15 | %46.7 | %24.8 – %69.9 | %66.6 | %53.8 | 0.2875 |
| KG Var | 3 | 18 | 54 | 8 | 28 / 46 | %60.9 | %46.5 – %73.6 | %64.2 | %53.8 | 0.2326 |
| KG Var | 5 | 17 | 85 | 9 | 40 / 76 | %52.6 | %41.6 – %63.5 | %63.0 | %53.8 | 0.2573 |
| KG Var | 10 | 15 | 150 | 17 | 83 / 133 | %62.4 | %53.9 – %70.2 | %61.9 | %53.8 | 0.2390 |
| 2.5 Üst & KG Var | 1 | 18 | 18 | 3 | 8 / 15 | %53.3 | %30.1 – %75.2 | %57.6 | %40.5 | 0.2527 |
| 2.5 Üst & KG Var | 3 | 18 | 54 | 7 | 24 / 47 | %51.1 | %37.2 – %64.7 | %55.0 | %40.5 | 0.2556 |
| 2.5 Üst & KG Var | 5 | 17 | 85 | 9 | 35 / 76 | %46.1 | %35.3 – %57.2 | %53.7 | %40.4 | 0.2537 |
| 2.5 Üst & KG Var | 10 | 15 | 150 | 16 | 66 / 134 | %49.3 | %40.9 – %57.6 | %52.5 | %40.3 | 0.2553 |
| MS 1 & 2.5 Üst | 1 | 18 | 18 | 1 | 11 / 17 | %64.7 | %41.3 – %82.7 | %61.9 | %25.0 | 0.2181 |
| MS 1 & 2.5 Üst | 3 | 18 | 54 | 3 | 25 / 51 | %49.0 | %35.9 – %62.3 | %54.1 | %25.0 | 0.2183 |
| MS 1 & 2.5 Üst | 5 | 17 | 85 | 5 | 37 / 80 | %46.2 | %35.7 – %57.1 | %50.6 | %25.1 | 0.2169 |
| MS 1 & 2.5 Üst | 10 | 15 | 150 | 14 | 57 / 136 | %41.9 | %34.0 – %50.3 | %46.3 | %25.0 | 0.2137 |
| MS X & 2.5 Üst | 1 | 18 | 18 | 3 | 4 / 15 | %26.7 | %10.9 – %52.0 | %10.2 | %7.6 | 0.2200 |
| MS X & 2.5 Üst | 3 | 18 | 54 | 8 | 6 / 46 | %13.0 | %6.1 – %25.7 | %9.5 | %7.6 | 0.1129 |
| MS X & 2.5 Üst | 5 | 17 | 85 | 9 | 11 / 76 | %14.5 | %8.3 – %24.1 | %9.1 | %7.7 | 0.1249 |
| MS X & 2.5 Üst | 10 | 15 | 150 | 17 | 15 / 133 | %11.3 | %7.0 – %17.8 | %8.6 | %7.6 | 0.0988 |
| MS 2 & 2.5 Üst | 1 | 18 | 18 | 1 | 13 / 17 | %76.5 | %52.7 – %90.4 | %57.7 | %21.8 | 0.1999 |
| MS 2 & 2.5 Üst | 3 | 18 | 54 | 4 | 27 / 50 | %54.0 | %40.4 – %67.0 | %48.1 | %21.8 | 0.1942 |
| MS 2 & 2.5 Üst | 5 | 17 | 85 | 6 | 40 / 79 | %50.6 | %39.8 – %61.4 | %43.4 | %21.6 | 0.2013 |
| MS 2 & 2.5 Üst | 10 | 15 | 150 | 15 | 57 / 135 | %42.2 | %34.2 – %50.7 | %37.8 | %21.5 | 0.1993 |
| İY 1 | 1 | 18 | 18 | 0 | 13 / 18 | %72.2 | %49.1 – %87.5 | %65.7 | %37.0 | 0.1787 |
| İY 1 | 3 | 18 | 54 | 2 | 35 / 52 | %67.3 | %53.8 – %78.5 | %61.1 | %37.0 | 0.2224 |
| İY 1 | 5 | 18 | 90 | 4 | 53 / 86 | %61.6 | %51.1 – %71.2 | %56.2 | %37.0 | 0.2262 |
| İY 1 | 10 | 16 | 160 | 12 | 83 / 148 | %56.1 | %48.0 – %63.8 | %52.0 | %37.1 | 0.2254 |
| İY X | 1 | 18 | 18 | 3 | 8 / 15 | %53.3 | %30.1 – %75.2 | %49.1 | %35.2 | 0.2372 |
| İY X | 3 | 18 | 54 | 7 | 29 / 47 | %61.7 | %47.4 – %74.2 | %47.3 | %35.2 | 0.2477 |
| İY X | 5 | 18 | 90 | 14 | 41 / 76 | %53.9 | %42.8 – %64.7 | %45.9 | %35.2 | 0.2484 |
| İY X | 10 | 16 | 160 | 22 | 62 / 138 | %44.9 | %36.9 – %53.3 | %44.4 | %34.8 | 0.2365 |
| İY 2 | 1 | 18 | 18 | 2 | 14 / 16 | %87.5 | %64.0 – %96.5 | %63.1 | %27.8 | 0.1374 |
| İY 2 | 3 | 18 | 54 | 5 | 31 / 49 | %63.3 | %49.3 – %75.3 | %54.9 | %27.8 | 0.1888 |
| İY 2 | 5 | 18 | 90 | 11 | 42 / 79 | %53.2 | %42.3 – %63.8 | %49.4 | %27.8 | 0.1954 |
| İY 2 | 10 | 16 | 160 | 18 | 67 / 142 | %47.2 | %39.2 – %55.4 | %44.6 | %28.1 | 0.2141 |
| İY 1.5 Üst | 1 | 18 | 18 | 1 | 9 / 17 | %52.9 | %31.0 – %73.8 | %54.7 | %34.6 | 0.2508 |
| İY 1.5 Üst | 3 | 18 | 54 | 4 | 23 / 50 | %46.0 | %33.0 – %59.6 | %50.4 | %34.6 | 0.2356 |
| İY 1.5 Üst | 5 | 17 | 85 | 7 | 35 / 78 | %44.9 | %34.3 – %55.9 | %48.7 | %34.7 | 0.2489 |
| İY 1.5 Üst | 10 | 15 | 150 | 16 | 53 / 134 | %39.6 | %31.7 – %48.0 | %47.0 | %34.3 | 0.2379 |
| İY KG Var | 1 | 18 | 18 | 3 | 2 / 15 | %13.3 | %3.7 – %37.9 | %28.6 | %17.5 | 0.1360 |
| İY KG Var | 3 | 18 | 54 | 8 | 14 / 46 | %30.4 | %19.1 – %44.8 | %27.1 | %17.5 | 0.2230 |
| İY KG Var | 5 | 17 | 85 | 10 | 18 / 75 | %24.0 | %15.8 – %34.8 | %26.5 | %17.6 | 0.1850 |
| İY KG Var | 10 | 15 | 150 | 17 | 30 / 133 | %22.6 | %16.3 – %30.4 | %25.7 | %17.2 | 0.1744 |
| İki Yarıda KG Var | 1 | 18 | 18 | 3 | 1 / 15 | %6.7 | %1.2 – %29.8 | %11.3 | %5.0 | 0.0604 |
| İki Yarıda KG Var | 3 | 18 | 54 | 8 | 6 / 46 | %13.0 | %6.1 – %25.7 | %10.2 | %5.0 | 0.1159 |
| İki Yarıda KG Var | 5 | 17 | 85 | 10 | 7 / 75 | %9.3 | %4.6 – %18.0 | %9.7 | %5.0 | 0.0855 |
| İki Yarıda KG Var | 10 | 15 | 150 | 17 | 10 / 133 | %7.5 | %4.1 – %13.3 | %9.1 | %5.1 | 0.0708 |
| 5.5 Üst | 1 | 18 | 18 | 1 | 5 / 17 | %29.4 | %13.3 – %53.1 | %22.7 | %8.6 | 0.2113 |
| 5.5 Üst | 3 | 18 | 54 | 5 | 10 / 49 | %20.4 | %11.5 – %33.6 | %18.5 | %8.6 | 0.1514 |
| 5.5 Üst | 5 | 17 | 85 | 7 | 14 / 78 | %17.9 | %11.0 – %27.9 | %16.8 | %8.6 | 0.1378 |
| 5.5 Üst | 10 | 15 | 150 | 15 | 24 / 135 | %17.8 | %12.2 – %25.1 | %15.0 | %8.8 | 0.1452 |
| İY 1 & İY 1.5 Üst | 1 | 10 | 10 | 1 | 4 / 9 | %44.4 | %18.9 – %73.3 | %31.6 | %11.3 | 0.2309 |
| İY 1 & İY 1.5 Üst | 3 | 10 | 30 | 3 | 5 / 27 | %18.5 | %8.2 – %36.7 | %25.5 | %11.3 | 0.1419 |
| İY 1 & İY 1.5 Üst | 5 | 9 | 45 | 6 | 6 / 39 | %15.4 | %7.2 – %29.7 | %23.4 | %11.5 | 0.1210 |
| İY 1 & İY 1.5 Üst | 10 | 7 | 70 | 14 | 8 / 56 | %14.3 | %7.4 – %25.7 | %20.8 | %10.0 | 0.1205 |
| İY X & İY 1.5 Üst | 1 | 10 | 10 | 1 | 0 / 9 | %0.0 | %0.0 – %29.9 | %13.7 | %9.0 | 0.0189 |
| İY X & İY 1.5 Üst | 3 | 10 | 30 | 6 | 2 / 24 | %8.3 | %2.3 – %25.8 | %12.9 | %9.0 | 0.0812 |
| İY X & İY 1.5 Üst | 5 | 9 | 45 | 8 | 2 / 37 | %5.4 | %1.5 – %17.7 | %12.6 | %9.2 | 0.0579 |
| İY X & İY 1.5 Üst | 10 | 7 | 70 | 14 | 5 / 56 | %8.9 | %3.9 – %19.3 | %12.4 | %8.3 | 0.0839 |
| İY 2 & İY 1.5 Üst | 1 | 10 | 10 | 1 | 4 / 9 | %44.4 | %18.9 – %73.3 | %27.0 | %12.8 | 0.2275 |
| İY 2 & İY 1.5 Üst | 3 | 10 | 30 | 4 | 7 / 26 | %26.9 | %13.7 – %46.1 | %20.2 | %12.8 | 0.1673 |
| İY 2 & İY 1.5 Üst | 5 | 9 | 45 | 5 | 10 / 40 | %25.0 | %14.2 – %40.2 | %17.5 | %13.0 | 0.1630 |
| İY 2 & İY 1.5 Üst | 10 | 7 | 70 | 15 | 13 / 55 | %23.6 | %14.4 – %36.3 | %15.1 | %13.3 | 0.1645 |
| İY/MS 1/1 | 1 | 18 | 18 | 0 | 13 / 18 | %72.2 | %49.1 – %87.5 | %62.7 | %27.7 | 0.1810 |
| İY/MS 1/1 | 3 | 18 | 54 | 2 | 34 / 52 | %65.4 | %51.8 – %76.8 | %57.6 | %27.7 | 0.2341 |
| İY/MS 1/1 | 5 | 18 | 90 | 4 | 50 / 86 | %58.1 | %47.6 – %68.0 | %52.0 | %27.7 | 0.2308 |
| İY/MS 1/1 | 10 | 16 | 160 | 11 | 73 / 149 | %49.0 | %41.1 – %56.9 | %46.8 | %27.6 | 0.2229 |
| İY/MS 1/0 | 1 | 18 | 18 | 2 | 2 / 16 | %12.5 | %3.5 – %36.0 | %6.3 | %5.7 | 0.1131 |
| İY/MS 1/0 | 3 | 18 | 54 | 9 | 3 / 45 | %6.7 | %2.3 – %17.9 | %6.2 | %5.7 | 0.0621 |
| İY/MS 1/0 | 5 | 18 | 90 | 11 | 6 / 79 | %7.6 | %3.5 – %15.6 | %6.0 | %5.7 | 0.0704 |
| İY/MS 1/0 | 10 | 16 | 160 | 22 | 10 / 138 | %7.2 | %4.0 – %12.8 | %6.0 | %5.8 | 0.0674 |
| İY/MS 1/2 | 1 | 18 | 18 | 4 | 2 / 14 | %14.3 | %4.0 – %39.9 | %4.6 | %3.6 | 0.1310 |
| İY/MS 1/2 | 3 | 18 | 54 | 9 | 2 / 45 | %4.4 | %1.2 – %14.8 | %4.1 | %3.6 | 0.0419 |
| İY/MS 1/2 | 5 | 18 | 90 | 12 | 3 / 78 | %3.8 | %1.3 – %10.7 | %3.9 | %3.6 | 0.0365 |
| İY/MS 1/2 | 10 | 16 | 160 | 19 | 4 / 141 | %2.8 | %1.1 – %7.1 | %3.8 | %3.7 | 0.0273 |
| İY/MS 0/1 | 1 | 18 | 18 | 2 | 4 / 16 | %25.0 | %10.2 – %49.5 | %21.0 | %12.6 | 0.1879 |
| İY/MS 0/1 | 3 | 18 | 54 | 5 | 13 / 49 | %26.5 | %16.2 – %40.3 | %20.3 | %12.6 | 0.1983 |
| İY/MS 0/1 | 5 | 18 | 90 | 8 | 16 / 82 | %19.5 | %12.4 – %29.4 | %19.4 | %12.6 | 0.1548 |
| İY/MS 0/1 | 10 | 16 | 160 | 14 | 28 / 146 | %19.2 | %13.6 – %26.3 | %18.7 | %12.8 | 0.1536 |
| İY/MS 0/0 | 1 | 18 | 18 | 2 | 5 / 16 | %31.2 | %14.2 – %55.6 | %22.3 | %13.1 | 0.2170 |
| İY/MS 0/0 | 3 | 18 | 54 | 6 | 15 / 48 | %31.2 | %19.9 – %45.3 | %20.6 | %13.1 | 0.2227 |
| İY/MS 0/0 | 5 | 18 | 90 | 12 | 20 / 78 | %25.6 | %17.3 – %36.3 | %19.3 | %13.1 | 0.1919 |
| İY/MS 0/0 | 10 | 16 | 160 | 22 | 24 / 138 | %17.4 | %12.0 – %24.6 | %18.0 | %12.6 | 0.1385 |
| İY/MS 0/2 | 1 | 18 | 18 | 1 | 3 / 17 | %17.6 | %6.2 – %41.0 | %21.6 | %9.5 | 0.1507 |
| İY/MS 0/2 | 3 | 18 | 54 | 5 | 11 / 49 | %22.4 | %13.0 – %35.9 | %20.1 | %9.5 | 0.1762 |
| İY/MS 0/2 | 5 | 18 | 90 | 9 | 16 / 81 | %19.8 | %12.5 – %29.7 | %18.9 | %9.5 | 0.1591 |
| İY/MS 0/2 | 10 | 16 | 160 | 20 | 21 / 140 | %15.0 | %10.0 – %21.8 | %18.0 | %9.3 | 0.1262 |
| İY/MS 2/1 | 1 | 18 | 18 | 1 | 0 / 17 | %0.0 | %0.0 – %18.4 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 18 | 54 | 4 | 1 / 50 | %2.0 | %0.4 – %10.5 | %4.2 | %2.6 | 0.0203 |
| İY/MS 2/1 | 5 | 18 | 90 | 7 | 3 / 83 | %3.6 | %1.2 – %10.1 | %4.0 | %2.6 | 0.0349 |
| İY/MS 2/1 | 10 | 16 | 160 | 16 | 4 / 144 | %2.8 | %1.1 – %6.9 | %3.9 | %2.7 | 0.0271 |
| İY/MS 2/0 | 1 | 18 | 18 | 2 | 1 / 16 | %6.2 | %1.1 – %28.3 | %6.0 | %6.1 | 0.0583 |
| İY/MS 2/0 | 3 | 18 | 54 | 8 | 3 / 46 | %6.5 | %2.2 – %17.5 | %5.9 | %6.1 | 0.0608 |
| İY/MS 2/0 | 5 | 18 | 90 | 11 | 6 / 79 | %7.6 | %3.5 – %15.6 | %5.8 | %6.1 | 0.0701 |
| İY/MS 2/0 | 10 | 16 | 160 | 22 | 10 / 138 | %7.2 | %4.0 – %12.8 | %5.7 | %6.2 | 0.0674 |
| İY/MS 2/2 | 1 | 18 | 18 | 2 | 13 / 16 | %81.2 | %57.0 – %93.4 | %59.7 | %19.1 | 0.1585 |
| İY/MS 2/2 | 3 | 18 | 54 | 5 | 28 / 49 | %57.1 | %43.3 – %70.0 | %50.7 | %19.1 | 0.1980 |
| İY/MS 2/2 | 5 | 18 | 90 | 11 | 35 / 79 | %44.3 | %33.9 – %55.3 | %44.4 | %19.1 | 0.1857 |
| İY/MS 2/2 | 10 | 16 | 160 | 19 | 54 / 141 | %38.3 | %30.7 – %46.5 | %38.7 | %19.3 | 0.1985 |

### 2026-12-29 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %74.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %73.6 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %70.5 | Eksik |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %68.3 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.1 | Eksik |
| 6 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %65.8 | Eksik |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %63.9 | Eksik |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %63.6 | Eksik |
| 9 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %62.9 | Eksik |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %56.8 | Eksik |

</details>

<details><summary>MS X • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %36.2 | Eksik |
| 2 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %33.3 | Eksik |
| 3 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %32.2 | Tutmadı |
| 4 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %29.7 | Eksik |
| 5 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %29.7 | Eksik |
| 6 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %29.4 | Eksik |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %28.9 | Tutmadı |
| 8 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %28.8 | Eksik |
| 9 | 202612291945-wigan-notts-county | 29.12 11.05 | 22.45 | %28.6 | Eksik |
| 10 | 202612291945-derby-sheff-utd | 29.12 11.05 | 22.45 | %28.6 | Eksik |

</details>

<details><summary>MS 2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %73.3 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %70.8 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %65.7 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %60.3 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %59.8 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %56.1 | Eksik |
| 7 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %52.8 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %52.8 | Eksik |
| 9 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %51.9 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %49.2 | Eksik |

</details>

<details><summary>2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %71.0 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.3 | Eksik |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %66.0 | Eksik |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %65.5 | Eksik |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %65.4 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.6 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %61.9 | Eksik |
| 8 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %61.2 | Eksik |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %60.9 | Eksik |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %60.2 | Eksik |

</details>

<details><summary>KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %69.0 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %63.6 | Eksik |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %62.8 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.5 | Eksik |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %62.5 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %61.8 | Eksik |
| 7 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %60.9 | Eksik |
| 8 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %60.8 | Eksik |
| 9 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %60.7 | Eksik |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %60.5 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %60.3 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %54.0 | Eksik |
| 3 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %52.5 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %52.2 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %51.5 | Eksik |
| 6 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %51.1 | Eksik |
| 7 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %51.0 | Eksik |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %51.0 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %50.6 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %50.1 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %51.8 | Eksik |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.3 | Eksik |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %47.0 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %43.6 | Eksik |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %42.9 | Eksik |
| 7 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %41.4 | Eksik |
| 8 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %40.3 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %39.4 | Eksik |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %39.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %11.5 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.9 | Eksik |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %9.5 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %9.2 | Eksik |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %9.0 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %9.0 | Eksik |
| 7 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %8.9 | Eksik |
| 8 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %8.7 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %8.7 | Eksik |
| 10 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %8.6 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %48.1 | Eksik |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.2 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %45.2 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %42.2 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %39.8 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %37.0 | Eksik |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %36.8 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %34.1 | Eksik |
| 9 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %33.7 | Eksik |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %30.0 | Eksik |

</details>

<details><summary>İY 1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %54.9 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %54.9 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %53.0 | Eksik |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.8 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %50.0 | Eksik |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %48.4 | Eksik |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %47.2 | Eksik |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %46.0 | Eksik |
| 9 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %45.0 | Eksik |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.2 | Eksik |

</details>

<details><summary>İY X • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %52.4 | Eksik |
| 2 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %49.2 | Tuttu |
| 3 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %48.9 | Eksik |
| 4 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %45.7 | Tutmadı |
| 5 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %44.8 | Eksik |
| 6 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %44.8 | Eksik |
| 7 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %44.6 | Eksik |
| 8 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %44.3 | Eksik |
| 9 | 202612291945-wigan-notts-county | 29.12 11.05 | 22.45 | %44.1 | Eksik |
| 10 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %43.5 | Eksik |

</details>

<details><summary>İY 2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %51.5 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %50.6 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %47.0 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %44.4 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %43.5 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %40.8 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %39.3 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %38.5 | Eksik |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %37.3 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %37.1 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %49.7 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %45.9 | Eksik |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %45.6 | Eksik |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %43.9 | Eksik |
| 5 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.7 | Eksik |
| 6 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %41.6 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %41.4 | Eksik |
| 8 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %41.1 | Eksik |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %40.6 | Eksik |
| 10 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.5 | Eksik |

</details>

<details><summary>İY KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %30.7 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %25.9 | Eksik |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %25.6 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %24.7 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %24.7 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %24.5 | Eksik |
| 7 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %24.3 | Eksik |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %24.1 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %23.9 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %23.6 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %12.4 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %9.2 | Eksik |
| 3 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.0 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %8.6 | Eksik |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.4 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.3 | Eksik |
| 7 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %8.2 | Eksik |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %8.1 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %8.0 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %7.9 | Eksik |

</details>

<details><summary>5.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.9 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %12.3 | Eksik |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %11.9 | Eksik |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %11.9 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %10.1 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %9.9 | Eksik |
| 8 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.6 | Eksik |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %9.1 | Eksik |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %9.1 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %28.7 | Eksik |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %27.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %27.4 | Eksik |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %25.0 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %23.4 | Eksik |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %22.9 | Eksik |
| 7 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %22.8 | Eksik |
| 8 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %21.7 | Eksik |
| 9 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %20.4 | Eksik |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %20.4 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.2 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %14.1 | Eksik |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %13.6 | Eksik |
| 4 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 6 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %13.3 | Eksik |
| 7 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 9 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 10 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %13.1 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %25.0 | Eksik |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %24.5 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %22.8 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %21.6 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %20.3 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %18.7 | Eksik |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.1 | Eksik |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %16.8 | Eksik |
| 9 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %16.6 | Eksik |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %14.6 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %50.1 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %47.7 | Eksik |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %44.9 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %44.7 | Eksik |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %41.8 | Eksik |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.9 | Eksik |
| 8 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %40.8 | Eksik |
| 9 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %40.3 | Eksik |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %35.8 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.3 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %6.2 | Eksik |
| 3 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.2 | Eksik |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.2 | Eksik |
| 5 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %6.2 | Tutmadı |
| 6 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 7 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 8 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 9 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %6.0 | Eksik |
| 10 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %6.0 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %4.1 | Eksik |
| 2 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %4.1 | Eksik |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %4.1 | Eksik |
| 4 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %3.9 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 6 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %3.7 | Eksik |
| 9 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %3.6 | Eksik |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %3.4 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %22.7 | Eksik |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %20.4 | Tutmadı |
| 3 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %20.0 | Eksik |
| 4 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.9 | Eksik |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %19.3 | Tutmadı |
| 6 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.8 | Tutmadı |
| 7 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %18.6 | Eksik |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %18.2 | Eksik |
| 9 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %18.0 | Eksik |
| 10 | 202612291800-wrexham-blackburn | 29.12 10.34 | 21.00 | %17.9 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %25.7 | Eksik |
| 2 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %22.1 | Eksik |
| 3 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %21.8 | Tutmadı |
| 4 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.9 | Tutmadı |
| 5 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %18.2 | Eksik |
| 6 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %18.1 | Eksik |
| 7 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %17.9 | Eksik |
| 8 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %17.7 | Eksik |
| 9 | 202612291945-millwall-portsmouth | 29.12 11.05 | 22.45 | %17.5 | Eksik |
| 10 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %17.3 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %22.3 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %21.0 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %20.1 | Eksik |
| 4 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %18.9 | Eksik |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %18.8 | Tutmadı |
| 6 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %18.8 | Eksik |
| 7 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %18.4 | Eksik |
| 8 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.4 | Eksik |
| 9 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %17.7 | Eksik |
| 10 | 202612291945-blackpool-bradford | 29.12 11.05 | 22.45 | %17.0 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %4.4 | Eksik |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %4.3 | Eksik |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %4.3 | Eksik |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %4.3 | Eksik |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %4.2 | Tutmadı |
| 6 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %4.2 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %4.0 | Eksik |
| 8 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %3.8 | Eksik |
| 9 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 10 | 202612291945-wealdstone-fc-eastleigh-fc | 29.12 11.05 | 22.45 | %3.8 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.0 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %6.0 | Eksik |
| 3 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.0 | Eksik |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.0 | Eksik |
| 5 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %5.9 | Tutmadı |
| 6 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %5.9 | Eksik |
| 7 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %5.9 | Eksik |
| 8 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %5.8 | Eksik |
| 9 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %5.8 | Eksik |
| 10 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %5.8 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.4 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %45.8 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %41.4 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %37.8 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %37.2 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %34.0 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %31.4 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %31.4 | Eksik |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %30.9 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %29.3 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 6 | 3/5 · 3/5 | 0.2506 · 0.2546 |
| 12 | 2.5 Üst | 3 | 18 | 9/15 · 9/15 | 0.2363 · 0.2397 |
| 12 | 2.5 Üst | 5 | 20 | 10/15 · 11/15 | 0.2228 · 0.1996 |
| 12 | 2.5 Üst | 10 | 40 | 17/29 · 18/30 | 0.2330 · 0.2301 |
| 12 | 2.5 Üst & KG Var | 1 | 6 | 2/5 · 1/5 | 0.2496 · 0.2576 |
| 12 | 2.5 Üst & KG Var | 3 | 18 | 8/15 · 8/15 | 0.2381 · 0.2391 |
| 12 | 2.5 Üst & KG Var | 5 | 20 | 8/14 · 8/14 | 0.2403 · 0.2392 |
| 12 | 2.5 Üst & KG Var | 10 | 40 | 14/29 · 13/29 | 0.2397 · 0.2331 |
| 12 | KG Var | 1 | 6 | 2/5 · 2/5 | 0.2850 · 0.2898 |
| 12 | KG Var | 3 | 18 | 7/14 · 7/14 | 0.2650 · 0.2583 |
| 12 | KG Var | 5 | 20 | 9/14 · 8/14 | 0.2394 · 0.2510 |
| 12 | KG Var | 10 | 40 | 17/29 · 17/29 | 0.2410 · 0.2397 |
| 18 | 2.5 Üst | 1 | 7 | 2/6 · 2/6 | 0.3096 · 0.3141 |
| 18 | 2.5 Üst | 3 | 18 | 6/15 · 6/15 | 0.2634 · 0.2654 |
| 18 | 2.5 Üst | 5 | 15 | 5/10 · 5/10 | 0.2707 · 0.2748 |
| 18 | 2.5 Üst | 10 | 10 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst & KG Var | 1 | 7 | 0/6 · 0/6 | 0.2351 · 0.2400 |
| 18 | 2.5 Üst & KG Var | 3 | 18 | 4/15 · 4/15 | 0.2379 · 0.2397 |
| 18 | 2.5 Üst & KG Var | 5 | 15 | 3/10 · 3/10 | 0.2418 · 0.2462 |
| 18 | 2.5 Üst & KG Var | 10 | 10 | 0/0 · 0/0 | — · — |
| 18 | KG Var | 1 | 7 | 2/6 · 1/6 | 0.2732 · 0.3256 |
| 18 | KG Var | 3 | 18 | 7/15 · 7/15 | 0.2796 · 0.2807 |
| 18 | KG Var | 5 | 15 | 4/10 · 4/10 | 0.2769 · 0.2823 |
| 18 | KG Var | 10 | 10 | 0/0 · 0/0 | — · — |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 8 | 0 | 2 | 4 |
| 12 | Gol uzmanı v1 (gölge) | 8 | 0 | 2 | 4 |
| 18 | Kapanış | 3 | 1 | 2 | 4 |
| 18 | Gol uzmanı v1 (gölge) | 3 | 1 | 2 | 4 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 4 | 0 | 10/15 | 16 | 8/11 |
| 12 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 8/14 | 19 | 8/13 |
| 12 | KG Var | 59.40% | 4 | 0 | 9/14 | 16 | 6/10 |
| 18 | 2.5 Üst | 61.68% | 3 | 1 | 5/10 | 9 | 2/4 |
| 18 | 2.5 Üst & KG Var | 48.43% | 3 | 0 | 3/10 | 9 | 1/4 |
| 18 | KG Var | 59.40% | 3 | 0 | 4/10 | 9 | 2/4 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 2/4 | 9 | 0 | 6 / 6 | 0 / 0 |
| 12 | İlk 3 | 5/6 | 15 | 0 | 8 / 8 | 0 / 0 |
| 12 | İlk 5 | 2/4 | 10 | 0 | 6 / 6 | 0 / 0 |
| 18 | Eleme | 2/3 | 4 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 5/6 | 15 | 0 | 4 / 4 | 0 / 0 |
| 18 | İlk 5 | 2/3 | 10 | 1 | 3 / 3 | 0 / 0 |
