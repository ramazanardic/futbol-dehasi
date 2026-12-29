# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-29

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 17 | 17 | 3 | 11 / 14 | %78.6 | %52.4 – %92.4 | %86.4 | %42.5 | 0.1793 |
| MS 1 | 3 | 17 | 51 | 4 | 40 / 47 | %85.1 | %72.3 – %92.6 | %82.6 | %42.5 | 0.1239 |
| MS 1 | 5 | 17 | 85 | 7 | 61 / 78 | %78.2 | %67.8 – %85.9 | %79.0 | %42.5 | 0.1594 |
| MS 1 | 10 | 17 | 170 | 18 | 105 / 152 | %69.1 | %61.3 – %75.9 | %72.2 | %42.5 | 0.1796 |
| MS X | 1 | 17 | 17 | 3 | 6 / 14 | %42.9 | %21.4 – %67.4 | %35.0 | %24.7 | 0.2519 |
| MS X | 3 | 17 | 51 | 4 | 19 / 47 | %40.4 | %27.6 – %54.7 | %33.7 | %24.7 | 0.2460 |
| MS X | 5 | 17 | 85 | 7 | 28 / 78 | %35.9 | %26.1 – %47.0 | %33.0 | %24.7 | 0.2299 |
| MS X | 10 | 17 | 170 | 17 | 54 / 153 | %35.3 | %28.2 – %43.1 | %31.2 | %24.7 | 0.2286 |
| MS 2 | 1 | 17 | 17 | 3 | 13 / 14 | %92.9 | %68.5 – %98.7 | %85.6 | %32.8 | 0.0561 |
| MS 2 | 3 | 17 | 51 | 6 | 38 / 45 | %84.4 | %71.2 – %92.3 | %78.3 | %32.8 | 0.1262 |
| MS 2 | 5 | 17 | 85 | 8 | 59 / 77 | %76.6 | %66.0 – %84.7 | %72.8 | %32.8 | 0.1614 |
| MS 2 | 10 | 17 | 170 | 18 | 94 / 152 | %61.8 | %53.9 – %69.2 | %63.6 | %32.8 | 0.1993 |
| 2.5 Üst | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %77.8 | %53.9 | 0.2190 |
| 2.5 Üst | 3 | 17 | 51 | 3 | 34 / 48 | %70.8 | %56.8 – %81.8 | %73.8 | %53.9 | 0.2113 |
| 2.5 Üst | 5 | 17 | 85 | 4 | 56 / 81 | %69.1 | %58.4 – %78.1 | %71.0 | %53.9 | 0.2127 |
| 2.5 Üst | 10 | 16 | 160 | 14 | 94 / 146 | %64.4 | %56.3 – %71.7 | %68.3 | %54.0 | 0.2211 |
| KG Var | 1 | 17 | 17 | 1 | 10 / 16 | %62.5 | %38.6 – %81.5 | %66.6 | %55.0 | 0.2583 |
| KG Var | 3 | 17 | 51 | 4 | 28 / 47 | %59.6 | %45.3 – %72.4 | %64.9 | %55.0 | 0.2496 |
| KG Var | 5 | 17 | 85 | 6 | 49 / 79 | %62.0 | %51.0 – %71.9 | %63.9 | %55.0 | 0.2409 |
| KG Var | 10 | 16 | 160 | 18 | 82 / 142 | %57.7 | %49.5 – %65.6 | %62.4 | %55.1 | 0.2468 |
| 2.5 Üst & KG Var | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %57.5 | %42.6 | 0.2576 |
| 2.5 Üst & KG Var | 3 | 17 | 51 | 3 | 29 / 48 | %60.4 | %46.3 – %73.0 | %55.8 | %42.6 | 0.2551 |
| 2.5 Üst & KG Var | 5 | 17 | 85 | 6 | 45 / 79 | %57.0 | %46.0 – %67.3 | %54.4 | %42.6 | 0.2450 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 16 | 75 / 144 | %52.1 | %44.0 – %60.1 | %52.6 | %42.6 | 0.2532 |
| MS 1 & 2.5 Üst | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %67.9 | %26.6 | 0.2207 |
| MS 1 & 2.5 Üst | 3 | 17 | 51 | 3 | 26 / 48 | %54.2 | %40.3 – %67.4 | %59.5 | %26.6 | 0.2378 |
| MS 1 & 2.5 Üst | 5 | 17 | 85 | 6 | 38 / 79 | %48.1 | %37.4 – %58.9 | %54.9 | %26.6 | 0.2282 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 13 | 61 / 147 | %41.5 | %33.8 – %49.6 | %49.3 | %26.8 | 0.2200 |
| MS X & 2.5 Üst | 1 | 17 | 17 | 1 | 2 / 16 | %12.5 | %3.5 – %36.0 | %10.2 | %7.6 | 0.1101 |
| MS X & 2.5 Üst | 3 | 17 | 51 | 5 | 3 / 46 | %6.5 | %2.2 – %17.5 | %9.7 | %7.6 | 0.0620 |
| MS X & 2.5 Üst | 5 | 17 | 85 | 6 | 9 / 79 | %11.4 | %6.1 – %20.3 | %9.4 | %7.6 | 0.1000 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 17 | 14 / 143 | %9.8 | %5.9 – %15.8 | %8.9 | %7.5 | 0.0884 |
| MS 2 & 2.5 Üst | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %58.0 | %19.7 | 0.1884 |
| MS 2 & 2.5 Üst | 3 | 17 | 51 | 2 | 28 / 49 | %57.1 | %43.3 – %70.0 | %50.8 | %19.7 | 0.2318 |
| MS 2 & 2.5 Üst | 5 | 17 | 85 | 4 | 40 / 81 | %49.4 | %38.8 – %60.0 | %46.3 | %19.7 | 0.2238 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 12 | 58 / 148 | %39.2 | %31.7 – %47.2 | %40.4 | %19.7 | 0.2125 |
| İY 1 | 1 | 17 | 17 | 3 | 10 / 14 | %71.4 | %45.4 – %88.3 | %67.9 | %33.4 | 0.2207 |
| İY 1 | 3 | 17 | 51 | 4 | 33 / 47 | %70.2 | %56.0 – %81.3 | %63.2 | %33.4 | 0.2234 |
| İY 1 | 5 | 17 | 85 | 9 | 51 / 76 | %67.1 | %55.9 – %76.6 | %60.1 | %33.4 | 0.2217 |
| İY 1 | 10 | 17 | 170 | 20 | 82 / 150 | %54.7 | %46.7 – %62.4 | %54.6 | %33.4 | 0.2259 |
| İY X | 1 | 17 | 17 | 0 | 11 / 17 | %64.7 | %41.3 – %82.7 | %50.5 | %38.6 | 0.2353 |
| İY X | 3 | 17 | 51 | 5 | 30 / 46 | %65.2 | %50.8 – %77.3 | %49.3 | %38.6 | 0.2458 |
| İY X | 5 | 17 | 85 | 10 | 47 / 75 | %62.7 | %51.4 – %72.7 | %48.4 | %38.6 | 0.2450 |
| İY X | 10 | 17 | 170 | 23 | 78 / 147 | %53.1 | %45.0 – %60.9 | %46.7 | %38.6 | 0.2449 |
| İY 2 | 1 | 17 | 17 | 3 | 9 / 14 | %64.3 | %38.8 – %83.7 | %66.1 | %28.0 | 0.2034 |
| İY 2 | 3 | 17 | 51 | 5 | 30 / 46 | %65.2 | %50.8 – %77.3 | %58.2 | %28.0 | 0.2184 |
| İY 2 | 5 | 17 | 85 | 8 | 44 / 77 | %57.1 | %46.0 – %67.6 | %53.8 | %28.0 | 0.2212 |
| İY 2 | 10 | 17 | 170 | 20 | 74 / 150 | %49.3 | %41.4 – %57.3 | %47.0 | %28.0 | 0.2239 |
| İY 1.5 Üst | 1 | 17 | 17 | 1 | 8 / 16 | %50.0 | %28.0 – %72.0 | %55.3 | %37.1 | 0.2723 |
| İY 1.5 Üst | 3 | 17 | 51 | 4 | 22 / 47 | %46.8 | %33.3 – %60.8 | %51.5 | %37.1 | 0.2541 |
| İY 1.5 Üst | 5 | 17 | 85 | 6 | 34 / 79 | %43.0 | %32.7 – %54.0 | %49.0 | %37.1 | 0.2508 |
| İY 1.5 Üst | 10 | 16 | 160 | 16 | 60 / 144 | %41.7 | %33.9 – %49.8 | %46.8 | %37.1 | 0.2468 |
| İY KG Var | 1 | 17 | 17 | 3 | 4 / 14 | %28.6 | %11.7 – %54.6 | %28.3 | %21.7 | 0.2238 |
| İY KG Var | 3 | 17 | 51 | 6 | 13 / 45 | %28.9 | %17.7 – %43.4 | %27.2 | %21.7 | 0.2182 |
| İY KG Var | 5 | 17 | 85 | 9 | 20 / 76 | %26.3 | %17.7 – %37.2 | %26.5 | %21.7 | 0.1974 |
| İY KG Var | 10 | 16 | 160 | 21 | 35 / 139 | %25.2 | %18.7 – %33.0 | %25.5 | %21.7 | 0.1921 |
| İki Yarıda KG Var | 1 | 17 | 17 | 3 | 1 / 14 | %7.1 | %1.3 – %31.5 | %11.0 | %5.9 | 0.0730 |
| İki Yarıda KG Var | 3 | 17 | 51 | 6 | 3 / 45 | %6.7 | %2.3 – %17.9 | %10.2 | %5.9 | 0.0659 |
| İki Yarıda KG Var | 5 | 17 | 85 | 9 | 7 / 76 | %9.2 | %4.5 – %17.8 | %9.7 | %5.9 | 0.0852 |
| İki Yarıda KG Var | 10 | 16 | 160 | 21 | 10 / 139 | %7.2 | %4.0 – %12.7 | %9.0 | %5.8 | 0.0683 |
| 5.5 Üst | 1 | 17 | 17 | 1 | 2 / 16 | %12.5 | %3.5 – %36.0 | %22.9 | %7.7 | 0.1221 |
| 5.5 Üst | 3 | 17 | 51 | 3 | 11 / 48 | %22.9 | %13.3 – %36.5 | %19.2 | %7.7 | 0.1786 |
| 5.5 Üst | 5 | 17 | 85 | 4 | 13 / 81 | %16.0 | %9.6 – %25.5 | %17.0 | %7.7 | 0.1321 |
| 5.5 Üst | 10 | 16 | 160 | 14 | 21 / 146 | %14.4 | %9.6 – %21.0 | %14.8 | %7.8 | 0.1192 |
| İY 1 & İY 1.5 Üst | 1 | 10 | 10 | 1 | 3 / 9 | %33.3 | %12.1 – %64.6 | %37.8 | %13.5 | 0.2097 |
| İY 1 & İY 1.5 Üst | 3 | 10 | 30 | 3 | 6 / 27 | %22.2 | %10.6 – %40.8 | %31.2 | %13.5 | 0.1620 |
| İY 1 & İY 1.5 Üst | 5 | 10 | 50 | 5 | 6 / 45 | %13.3 | %6.3 – %26.2 | %27.6 | %13.5 | 0.1196 |
| İY 1 & İY 1.5 Üst | 10 | 9 | 90 | 13 | 13 / 77 | %16.9 | %10.1 – %26.8 | %24.6 | %13.4 | 0.1425 |
| İY X & İY 1.5 Üst | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %14.2 | %11.6 | 0.1015 |
| İY X & İY 1.5 Üst | 3 | 10 | 30 | 4 | 3 / 26 | %11.5 | %4.0 – %29.0 | %13.7 | %11.6 | 0.1028 |
| İY X & İY 1.5 Üst | 5 | 10 | 50 | 5 | 7 / 45 | %15.6 | %7.7 – %28.8 | %13.4 | %11.6 | 0.1325 |
| İY X & İY 1.5 Üst | 10 | 9 | 90 | 13 | 8 / 77 | %10.4 | %5.4 – %19.2 | %13.2 | %11.5 | 0.0947 |
| İY 2 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 4 / 10 | %40.0 | %16.8 – %68.7 | %28.3 | %9.9 | 0.2580 |
| İY 2 & İY 1.5 Üst | 3 | 10 | 30 | 2 | 7 / 28 | %25.0 | %12.7 – %43.4 | %23.6 | %9.9 | 0.1714 |
| İY 2 & İY 1.5 Üst | 5 | 10 | 50 | 4 | 11 / 46 | %23.9 | %13.9 – %37.9 | %21.0 | %9.9 | 0.1655 |
| İY 2 & İY 1.5 Üst | 10 | 9 | 90 | 11 | 17 / 79 | %21.5 | %13.9 – %31.8 | %18.5 | %10.1 | 0.1589 |
| İY/MS 1/1 | 1 | 17 | 17 | 3 | 10 / 14 | %71.4 | %45.4 – %88.3 | %65.2 | %24.7 | 0.2266 |
| İY/MS 1/1 | 3 | 17 | 51 | 4 | 32 / 47 | %68.1 | %53.8 – %79.6 | %60.0 | %24.7 | 0.2322 |
| İY/MS 1/1 | 5 | 17 | 85 | 7 | 47 / 78 | %60.3 | %49.2 – %70.4 | %56.1 | %24.7 | 0.2326 |
| İY/MS 1/1 | 10 | 17 | 170 | 19 | 72 / 151 | %47.7 | %39.9 – %55.6 | %49.8 | %24.7 | 0.2220 |
| İY/MS 1/0 | 1 | 17 | 17 | 2 | 2 / 15 | %13.3 | %3.7 – %37.9 | %6.3 | %5.6 | 0.1203 |
| İY/MS 1/0 | 3 | 17 | 51 | 7 | 2 / 44 | %4.5 | %1.3 – %15.1 | %6.3 | %5.6 | 0.0436 |
| İY/MS 1/0 | 5 | 17 | 85 | 10 | 2 / 75 | %2.7 | %0.7 – %9.2 | %6.2 | %5.6 | 0.0271 |
| İY/MS 1/0 | 10 | 17 | 170 | 23 | 8 / 147 | %5.4 | %2.8 – %10.4 | %6.1 | %5.6 | 0.0515 |
| İY/MS 1/2 | 1 | 17 | 17 | 3 | 3 / 14 | %21.4 | %7.6 – %47.6 | %4.5 | %3.1 | 0.1976 |
| İY/MS 1/2 | 3 | 17 | 51 | 7 | 3 / 44 | %6.8 | %2.3 – %18.2 | %4.3 | %3.1 | 0.0641 |
| İY/MS 1/2 | 5 | 17 | 85 | 11 | 5 / 74 | %6.8 | %2.9 – %14.9 | %4.2 | %3.1 | 0.0635 |
| İY/MS 1/2 | 10 | 17 | 170 | 19 | 6 / 151 | %4.0 | %1.8 – %8.4 | %3.9 | %3.1 | 0.0379 |
| İY/MS 0/1 | 1 | 17 | 17 | 2 | 0 / 15 | %0.0 | %0.0 – %20.4 | %21.7 | %15.4 | 0.0473 |
| İY/MS 0/1 | 3 | 17 | 51 | 4 | 7 / 47 | %14.9 | %7.4 – %27.7 | %21.0 | %15.4 | 0.1309 |
| İY/MS 0/1 | 5 | 17 | 85 | 8 | 16 / 77 | %20.8 | %13.2 – %31.1 | %20.4 | %15.4 | 0.1658 |
| İY/MS 0/1 | 10 | 17 | 170 | 18 | 28 / 152 | %18.4 | %13.1 – %25.3 | %19.5 | %15.4 | 0.1501 |
| İY/MS 0/0 | 1 | 17 | 17 | 0 | 5 / 17 | %29.4 | %13.3 – %53.1 | %23.6 | %13.4 | 0.2072 |
| İY/MS 0/0 | 3 | 17 | 51 | 6 | 12 / 45 | %26.7 | %16.0 – %41.0 | %22.6 | %13.4 | 0.1955 |
| İY/MS 0/0 | 5 | 17 | 85 | 10 | 20 / 75 | %26.7 | %18.0 – %37.6 | %21.8 | %13.4 | 0.1963 |
| İY/MS 0/0 | 10 | 17 | 170 | 22 | 37 / 148 | %25.0 | %18.7 – %32.5 | %20.1 | %13.4 | 0.1881 |
| İY/MS 0/2 | 1 | 17 | 17 | 2 | 1 / 15 | %6.7 | %1.2 – %29.8 | %22.3 | %9.8 | 0.0863 |
| İY/MS 0/2 | 3 | 17 | 51 | 7 | 9 / 44 | %20.5 | %11.2 – %34.5 | %21.2 | %9.8 | 0.1641 |
| İY/MS 0/2 | 5 | 17 | 85 | 10 | 16 / 75 | %21.3 | %13.6 – %31.9 | %20.5 | %9.8 | 0.1700 |
| İY/MS 0/2 | 10 | 17 | 170 | 20 | 31 / 150 | %20.7 | %15.0 – %27.8 | %19.2 | %9.8 | 0.1650 |
| İY/MS 2/1 | 1 | 17 | 17 | 3 | 0 / 14 | %0.0 | %0.0 – %21.5 | %4.5 | %2.5 | 0.0020 |
| İY/MS 2/1 | 3 | 17 | 51 | 11 | 1 / 40 | %2.5 | %0.4 – %12.9 | %4.4 | %2.5 | 0.0247 |
| İY/MS 2/1 | 5 | 17 | 85 | 14 | 1 / 71 | %1.4 | %0.2 – %7.6 | %4.2 | %2.5 | 0.0146 |
| İY/MS 2/1 | 10 | 17 | 170 | 24 | 6 / 146 | %4.1 | %1.9 – %8.7 | %4.0 | %2.5 | 0.0395 |
| İY/MS 2/0 | 1 | 17 | 17 | 2 | 1 / 15 | %6.7 | %1.2 – %29.8 | %6.1 | %5.9 | 0.0619 |
| İY/MS 2/0 | 3 | 17 | 51 | 7 | 4 / 44 | %9.1 | %3.6 – %21.2 | %6.0 | %5.9 | 0.0833 |
| İY/MS 2/0 | 5 | 17 | 85 | 9 | 4 / 76 | %5.3 | %2.1 – %12.8 | %6.0 | %5.9 | 0.0497 |
| İY/MS 2/0 | 10 | 17 | 170 | 23 | 9 / 147 | %6.1 | %3.3 – %11.2 | %5.9 | %5.9 | 0.0574 |
| İY/MS 2/2 | 1 | 17 | 17 | 3 | 9 / 14 | %64.3 | %38.8 – %83.7 | %63.4 | %19.7 | 0.1996 |
| İY/MS 2/2 | 3 | 17 | 51 | 5 | 27 / 46 | %58.7 | %44.3 – %71.7 | %54.5 | %19.7 | 0.2277 |
| İY/MS 2/2 | 5 | 17 | 85 | 8 | 39 / 77 | %50.6 | %39.7 – %61.5 | %49.3 | %19.7 | 0.2222 |
| İY/MS 2/2 | 10 | 17 | 170 | 20 | 61 / 150 | %40.7 | %33.1 – %48.7 | %41.4 | %19.7 | 0.2115 |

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
| 7 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %63.6 | Tuttu |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %62.9 | Eksik |
| 9 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %59.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %56.8 | Tuttu |

</details>

<details><summary>MS X • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %36.2 | Tutmadı |
| 2 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %34.0 | Tutmadı |
| 3 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %33.3 | Tuttu |
| 4 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %33.3 | Tuttu |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %32.2 | Tutmadı |
| 6 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %29.7 | Tuttu |
| 7 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %29.7 | Eksik |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %29.4 | Eksik |
| 9 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %29.1 | Tuttu |
| 10 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %28.9 | Tutmadı |

</details>

<details><summary>MS 2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %73.3 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %70.8 | Tuttu |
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
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %65.5 | Tuttu |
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
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %62.8 | Tutmadı |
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
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %54.0 | Tutmadı |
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
| 7 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %41.4 | Tuttu |
| 8 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %40.3 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %39.4 | Eksik |
| 10 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %38.6 | Tutmadı |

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
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %48.1 | Tuttu |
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
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %46.0 | Tutmadı |
| 9 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.2 | Tuttu |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %42.6 | Eksik |

</details>

<details><summary>İY X • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %52.4 | Tuttu |
| 2 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %49.6 | Tuttu |
| 3 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %49.6 | Tuttu |
| 4 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %49.2 | Tuttu |
| 5 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %48.9 | Tuttu |
| 6 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %46.5 | Tuttu |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %45.7 | Tutmadı |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %44.8 | Eksik |
| 9 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %44.6 | Tuttu |
| 10 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %44.3 | Eksik |

</details>

<details><summary>İY 2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %51.5 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %50.6 | Tuttu |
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
| 5 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.7 | Tuttu |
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
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %25.6 | Tutmadı |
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
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %9.2 | Tutmadı |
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
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %11.9 | Tuttu |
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
| 8 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %21.7 | Tuttu |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %20.4 | Eksik |
| 10 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.8 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.2 | Eksik |
| 2 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %13.6 | Eksik |
| 3 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 5 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %13.4 | Tutmadı |
| 6 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %13.3 | Tutmadı |
| 7 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 9 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 10 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %13.1 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %25.0 | Tuttu |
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
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %40.3 | Tutmadı |
| 9 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %36.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %35.8 | Tuttu |

</details>

<details><summary>İY/MS 1/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.3 | Tutmadı |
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
| 3 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %3.9 | Tutmadı |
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
| 4 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.9 | Tuttu |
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
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %25.7 | Tutmadı |
| 2 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %22.8 | Tutmadı |
| 3 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %22.4 | Tuttu |
| 4 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %22.1 | Tuttu |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %21.8 | Tutmadı |
| 6 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %19.6 | Tuttu |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.9 | Tutmadı |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %18.2 | Eksik |
| 9 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %18.1 | Tuttu |
| 10 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %17.9 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %22.3 | Eksik |
| 2 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %21.4 | Tutmadı |
| 3 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %21.0 | Tutmadı |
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
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %4.3 | Tutmadı |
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
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.0 | Tutmadı |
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
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %45.8 | Tuttu |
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
| MS 1 | 1 | 18 | 18 | 0 | 16 / 18 | %88.9 | %67.2 – %96.9 | %83.9 | %42.4 | 0.0757 |
| MS 1 | 3 | 18 | 54 | 2 | 45 / 52 | %86.5 | %74.7 – %93.3 | %79.9 | %42.4 | 0.1160 |
| MS 1 | 5 | 18 | 90 | 4 | 65 / 86 | %75.6 | %65.5 – %83.4 | %74.0 | %42.4 | 0.1499 |
| MS 1 | 10 | 16 | 160 | 9 | 107 / 151 | %70.9 | %63.2 – %77.5 | %68.5 | %42.6 | 0.1706 |
| MS X | 1 | 18 | 18 | 2 | 8 / 16 | %50.0 | %28.0 – %72.0 | %33.6 | %25.5 | 0.2828 |
| MS X | 3 | 18 | 54 | 5 | 22 / 49 | %44.9 | %31.9 – %58.7 | %31.7 | %25.5 | 0.2646 |
| MS X | 5 | 18 | 90 | 9 | 35 / 81 | %43.2 | %33.0 – %54.1 | %30.2 | %25.5 | 0.2599 |
| MS X | 10 | 16 | 160 | 14 | 54 / 146 | %37.0 | %29.6 – %45.1 | %29.1 | %25.3 | 0.2363 |
| MS 2 | 1 | 18 | 18 | 2 | 15 / 16 | %93.8 | %71.7 – %98.9 | %81.5 | %32.1 | 0.0664 |
| MS 2 | 3 | 18 | 54 | 4 | 38 / 50 | %76.0 | %62.6 – %85.7 | %73.2 | %32.1 | 0.1359 |
| MS 2 | 5 | 18 | 90 | 9 | 54 / 81 | %66.7 | %55.9 – %76.0 | %66.4 | %32.1 | 0.1572 |
| MS 2 | 10 | 16 | 160 | 15 | 81 / 145 | %55.9 | %47.7 – %63.7 | %60.0 | %32.1 | 0.2005 |
| 2.5 Üst | 1 | 18 | 18 | 1 | 13 / 17 | %76.5 | %52.7 – %90.4 | %77.2 | %54.1 | 0.1866 |
| 2.5 Üst | 3 | 18 | 54 | 5 | 34 / 49 | %69.4 | %55.5 – %80.5 | %72.3 | %54.1 | 0.2084 |
| 2.5 Üst | 5 | 17 | 85 | 6 | 51 / 79 | %64.6 | %53.6 – %74.2 | %70.2 | %54.1 | 0.2200 |
| 2.5 Üst | 10 | 15 | 150 | 14 | 88 / 136 | %64.7 | %56.4 – %72.2 | %68.2 | %53.9 | 0.2238 |
| KG Var | 1 | 18 | 18 | 3 | 7 / 15 | %46.7 | %24.8 – %69.9 | %66.6 | %53.7 | 0.2875 |
| KG Var | 3 | 18 | 54 | 7 | 28 / 47 | %59.6 | %45.3 – %72.4 | %64.2 | %53.7 | 0.2360 |
| KG Var | 5 | 17 | 85 | 8 | 40 / 77 | %51.9 | %41.0 – %62.7 | %63.0 | %53.8 | 0.2591 |
| KG Var | 10 | 15 | 150 | 16 | 83 / 134 | %61.9 | %53.5 – %69.7 | %61.9 | %53.7 | 0.2402 |
| 2.5 Üst & KG Var | 1 | 18 | 18 | 3 | 8 / 15 | %53.3 | %30.1 – %75.2 | %57.6 | %40.3 | 0.2527 |
| 2.5 Üst & KG Var | 3 | 18 | 54 | 6 | 24 / 48 | %50.0 | %36.4 – %63.6 | %55.0 | %40.3 | 0.2563 |
| 2.5 Üst & KG Var | 5 | 17 | 85 | 8 | 35 / 77 | %45.5 | %34.8 – %56.5 | %53.7 | %40.2 | 0.2541 |
| 2.5 Üst & KG Var | 10 | 15 | 150 | 15 | 66 / 135 | %48.9 | %40.6 – %57.2 | %52.5 | %40.1 | 0.2556 |
| MS 1 & 2.5 Üst | 1 | 18 | 18 | 1 | 11 / 17 | %64.7 | %41.3 – %82.7 | %61.9 | %24.7 | 0.2181 |
| MS 1 & 2.5 Üst | 3 | 18 | 54 | 3 | 25 / 51 | %49.0 | %35.9 – %62.3 | %54.1 | %24.7 | 0.2183 |
| MS 1 & 2.5 Üst | 5 | 17 | 85 | 5 | 37 / 80 | %46.2 | %35.7 – %57.1 | %50.6 | %24.8 | 0.2169 |
| MS 1 & 2.5 Üst | 10 | 15 | 150 | 13 | 58 / 137 | %42.3 | %34.4 – %50.7 | %46.2 | %24.8 | 0.2146 |
| MS X & 2.5 Üst | 1 | 18 | 18 | 3 | 4 / 15 | %26.7 | %10.9 – %52.0 | %10.2 | %7.9 | 0.2200 |
| MS X & 2.5 Üst | 3 | 18 | 54 | 8 | 6 / 46 | %13.0 | %6.1 – %25.7 | %9.5 | %7.9 | 0.1129 |
| MS X & 2.5 Üst | 5 | 17 | 85 | 9 | 11 / 76 | %14.5 | %8.3 – %24.1 | %9.1 | %7.9 | 0.1249 |
| MS X & 2.5 Üst | 10 | 15 | 150 | 17 | 15 / 133 | %11.3 | %7.0 – %17.8 | %8.6 | %7.9 | 0.0988 |
| MS 2 & 2.5 Üst | 1 | 18 | 18 | 0 | 14 / 18 | %77.8 | %54.8 – %91.0 | %57.2 | %21.5 | 0.2038 |
| MS 2 & 2.5 Üst | 3 | 18 | 54 | 3 | 28 / 51 | %54.9 | %41.4 – %67.7 | %48.1 | %21.5 | 0.1957 |
| MS 2 & 2.5 Üst | 5 | 17 | 85 | 5 | 41 / 80 | %51.2 | %40.5 – %61.9 | %43.5 | %21.4 | 0.2022 |
| MS 2 & 2.5 Üst | 10 | 15 | 150 | 14 | 58 / 136 | %42.6 | %34.6 – %51.0 | %37.8 | %21.3 | 0.1998 |
| İY 1 | 1 | 18 | 18 | 0 | 13 / 18 | %72.2 | %49.1 – %87.5 | %65.7 | %36.6 | 0.1787 |
| İY 1 | 3 | 18 | 54 | 2 | 35 / 52 | %67.3 | %53.8 – %78.5 | %61.1 | %36.6 | 0.2224 |
| İY 1 | 5 | 18 | 90 | 4 | 53 / 86 | %61.6 | %51.1 – %71.2 | %56.2 | %36.6 | 0.2262 |
| İY 1 | 10 | 16 | 160 | 9 | 84 / 151 | %55.6 | %47.7 – %63.3 | %51.9 | %36.7 | 0.2258 |
| İY X | 1 | 18 | 18 | 2 | 9 / 16 | %56.2 | %33.2 – %76.9 | %49.3 | %35.7 | 0.2365 |
| İY X | 3 | 18 | 54 | 5 | 31 / 49 | %63.3 | %49.3 – %75.3 | %47.5 | %35.7 | 0.2476 |
| İY X | 5 | 18 | 90 | 11 | 43 / 79 | %54.4 | %43.5 – %65.0 | %46.0 | %35.7 | 0.2476 |
| İY X | 10 | 16 | 160 | 18 | 65 / 142 | %45.8 | %37.8 – %54.0 | %44.4 | %35.4 | 0.2369 |
| İY 2 | 1 | 18 | 18 | 2 | 14 / 16 | %87.5 | %64.0 – %96.5 | %63.1 | %27.7 | 0.1374 |
| İY 2 | 3 | 18 | 54 | 4 | 32 / 50 | %64.0 | %50.1 – %75.9 | %54.8 | %27.7 | 0.1899 |
| İY 2 | 5 | 18 | 90 | 10 | 43 / 80 | %53.8 | %42.9 – %64.3 | %49.4 | %27.7 | 0.1960 |
| İY 2 | 10 | 16 | 160 | 17 | 68 / 143 | %47.6 | %39.5 – %55.7 | %44.7 | %28.0 | 0.2143 |
| İY 1.5 Üst | 1 | 18 | 18 | 1 | 9 / 17 | %52.9 | %31.0 – %73.8 | %54.7 | %34.9 | 0.2508 |
| İY 1.5 Üst | 3 | 18 | 54 | 4 | 23 / 50 | %46.0 | %33.0 – %59.6 | %50.4 | %34.9 | 0.2356 |
| İY 1.5 Üst | 5 | 17 | 85 | 6 | 36 / 79 | %45.6 | %35.0 – %56.5 | %48.6 | %35.0 | 0.2497 |
| İY 1.5 Üst | 10 | 15 | 150 | 15 | 54 / 135 | %40.0 | %32.1 – %48.4 | %46.9 | %34.6 | 0.2385 |
| İY KG Var | 1 | 18 | 18 | 3 | 2 / 15 | %13.3 | %3.7 – %37.9 | %28.6 | %17.9 | 0.1360 |
| İY KG Var | 3 | 18 | 54 | 7 | 14 / 47 | %29.8 | %18.7 – %44.0 | %27.1 | %17.9 | 0.2197 |
| İY KG Var | 5 | 17 | 85 | 9 | 18 / 76 | %23.7 | %15.5 – %34.4 | %26.5 | %18.0 | 0.1834 |
| İY KG Var | 10 | 15 | 150 | 16 | 30 / 134 | %22.4 | %16.2 – %30.2 | %25.7 | %17.6 | 0.1736 |
| İki Yarıda KG Var | 1 | 18 | 18 | 3 | 1 / 15 | %6.7 | %1.2 – %29.8 | %11.3 | %5.3 | 0.0604 |
| İki Yarıda KG Var | 3 | 18 | 54 | 7 | 6 / 47 | %12.8 | %6.0 – %25.2 | %10.2 | %5.3 | 0.1137 |
| İki Yarıda KG Var | 5 | 17 | 85 | 9 | 7 / 76 | %9.2 | %4.5 – %17.8 | %9.7 | %5.3 | 0.0845 |
| İki Yarıda KG Var | 10 | 15 | 150 | 16 | 10 / 134 | %7.5 | %4.1 – %13.2 | %9.1 | %5.4 | 0.0703 |
| 5.5 Üst | 1 | 18 | 18 | 1 | 5 / 17 | %29.4 | %13.3 – %53.1 | %22.7 | %9.0 | 0.2113 |
| 5.5 Üst | 3 | 18 | 54 | 5 | 10 / 49 | %20.4 | %11.5 – %33.6 | %18.5 | %9.0 | 0.1514 |
| 5.5 Üst | 5 | 17 | 85 | 6 | 15 / 79 | %19.0 | %11.9 – %29.0 | %16.7 | %9.0 | 0.1458 |
| 5.5 Üst | 10 | 15 | 150 | 14 | 25 / 136 | %18.4 | %12.8 – %25.7 | %14.9 | %9.2 | 0.1498 |
| İY 1 & İY 1.5 Üst | 1 | 10 | 10 | 1 | 4 / 9 | %44.4 | %18.9 – %73.3 | %31.6 | %11.2 | 0.2309 |
| İY 1 & İY 1.5 Üst | 3 | 10 | 30 | 3 | 5 / 27 | %18.5 | %8.2 – %36.7 | %25.5 | %11.2 | 0.1419 |
| İY 1 & İY 1.5 Üst | 5 | 9 | 45 | 6 | 6 / 39 | %15.4 | %7.2 – %29.7 | %23.4 | %11.3 | 0.1210 |
| İY 1 & İY 1.5 Üst | 10 | 7 | 70 | 13 | 9 / 57 | %15.8 | %8.5 – %27.4 | %20.8 | %10.0 | 0.1292 |
| İY X & İY 1.5 Üst | 1 | 10 | 10 | 1 | 0 / 9 | %0.0 | %0.0 – %29.9 | %13.7 | %10.5 | 0.0189 |
| İY X & İY 1.5 Üst | 3 | 10 | 30 | 6 | 2 / 24 | %8.3 | %2.3 – %25.8 | %12.9 | %10.5 | 0.0812 |
| İY X & İY 1.5 Üst | 5 | 9 | 45 | 8 | 2 / 37 | %5.4 | %1.5 – %17.7 | %12.6 | %10.6 | 0.0579 |
| İY X & İY 1.5 Üst | 10 | 7 | 70 | 13 | 5 / 57 | %8.8 | %3.8 – %18.9 | %12.4 | %10.0 | 0.0828 |
| İY 2 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 5 / 10 | %50.0 | %23.7 – %76.3 | %26.8 | %12.6 | 0.2611 |
| İY 2 & İY 1.5 Üst | 3 | 10 | 30 | 3 | 8 / 27 | %29.6 | %15.9 – %48.5 | %20.3 | %12.6 | 0.1820 |
| İY 2 & İY 1.5 Üst | 5 | 9 | 45 | 4 | 11 / 41 | %26.8 | %15.7 – %41.9 | %17.7 | %12.8 | 0.1727 |
| İY 2 & İY 1.5 Üst | 10 | 7 | 70 | 14 | 14 / 56 | %25.0 | %15.5 – %37.7 | %15.3 | %13.1 | 0.1716 |
| İY/MS 1/1 | 1 | 18 | 18 | 0 | 13 / 18 | %72.2 | %49.1 – %87.5 | %62.7 | %27.4 | 0.1810 |
| İY/MS 1/1 | 3 | 18 | 54 | 2 | 34 / 52 | %65.4 | %51.8 – %76.8 | %57.6 | %27.4 | 0.2341 |
| İY/MS 1/1 | 5 | 18 | 90 | 4 | 50 / 86 | %58.1 | %47.6 – %68.0 | %52.0 | %27.4 | 0.2308 |
| İY/MS 1/1 | 10 | 16 | 160 | 8 | 74 / 152 | %48.7 | %40.9 – %56.6 | %46.6 | %27.3 | 0.2234 |
| İY/MS 1/0 | 1 | 18 | 18 | 1 | 2 / 17 | %11.8 | %3.3 – %34.3 | %6.3 | %5.6 | 0.1067 |
| İY/MS 1/0 | 3 | 18 | 54 | 8 | 3 / 46 | %6.5 | %2.2 – %17.5 | %6.2 | %5.6 | 0.0609 |
| İY/MS 1/0 | 5 | 18 | 90 | 10 | 6 / 80 | %7.5 | %3.5 – %15.4 | %6.0 | %5.6 | 0.0696 |
| İY/MS 1/0 | 10 | 16 | 160 | 21 | 10 / 139 | %7.2 | %4.0 – %12.7 | %6.0 | %5.7 | 0.0669 |
| İY/MS 1/2 | 1 | 18 | 18 | 4 | 2 / 14 | %14.3 | %4.0 – %39.9 | %4.6 | %3.5 | 0.1310 |
| İY/MS 1/2 | 3 | 18 | 54 | 9 | 2 / 45 | %4.4 | %1.2 – %14.8 | %4.1 | %3.5 | 0.0419 |
| İY/MS 1/2 | 5 | 18 | 90 | 11 | 3 / 79 | %3.8 | %1.3 – %10.6 | %3.9 | %3.5 | 0.0361 |
| İY/MS 1/2 | 10 | 16 | 160 | 18 | 4 / 142 | %2.8 | %1.1 – %7.0 | %3.8 | %3.6 | 0.0271 |
| İY/MS 0/1 | 1 | 18 | 18 | 1 | 4 / 17 | %23.5 | %9.6 – %47.3 | %21.1 | %12.7 | 0.1799 |
| İY/MS 0/1 | 3 | 18 | 54 | 4 | 13 / 50 | %26.0 | %15.9 – %39.6 | %20.3 | %12.7 | 0.1954 |
| İY/MS 0/1 | 5 | 18 | 90 | 6 | 17 / 84 | %20.2 | %13.0 – %30.0 | %19.4 | %12.7 | 0.1594 |
| İY/MS 0/1 | 10 | 16 | 160 | 11 | 29 / 149 | %19.5 | %13.9 – %26.6 | %18.7 | %12.9 | 0.1553 |
| İY/MS 0/0 | 1 | 18 | 18 | 1 | 5 / 17 | %29.4 | %13.3 – %53.1 | %22.5 | %13.5 | 0.2081 |
| İY/MS 0/0 | 3 | 18 | 54 | 4 | 16 / 50 | %32.0 | %20.8 – %45.8 | %20.7 | %13.5 | 0.2273 |
| İY/MS 0/0 | 5 | 18 | 90 | 10 | 21 / 80 | %26.2 | %17.9 – %36.8 | %19.4 | %13.5 | 0.1956 |
| İY/MS 0/0 | 10 | 16 | 160 | 18 | 26 / 142 | %18.3 | %12.8 – %25.5 | %18.1 | %13.1 | 0.1443 |
| İY/MS 0/2 | 1 | 18 | 18 | 1 | 3 / 17 | %17.6 | %6.2 – %41.0 | %21.6 | %9.5 | 0.1507 |
| İY/MS 0/2 | 3 | 18 | 54 | 4 | 11 / 50 | %22.0 | %12.8 – %35.2 | %20.1 | %9.5 | 0.1736 |
| İY/MS 0/2 | 5 | 18 | 90 | 8 | 16 / 82 | %19.5 | %12.4 – %29.4 | %18.9 | %9.5 | 0.1577 |
| İY/MS 0/2 | 10 | 16 | 160 | 19 | 21 / 141 | %14.9 | %10.0 – %21.7 | %18.0 | %9.3 | 0.1257 |
| İY/MS 2/1 | 1 | 18 | 18 | 1 | 0 / 17 | %0.0 | %0.0 – %18.4 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 18 | 54 | 3 | 1 / 51 | %2.0 | %0.3 – %10.3 | %4.2 | %2.6 | 0.0199 |
| İY/MS 2/1 | 5 | 18 | 90 | 6 | 3 / 84 | %3.6 | %1.2 – %10.0 | %4.0 | %2.6 | 0.0345 |
| İY/MS 2/1 | 10 | 16 | 160 | 15 | 4 / 145 | %2.8 | %1.1 – %6.9 | %3.9 | %2.6 | 0.0269 |
| İY/MS 2/0 | 1 | 18 | 18 | 1 | 1 / 17 | %5.9 | %1.0 – %27.0 | %6.0 | %6.1 | 0.0551 |
| İY/MS 2/0 | 3 | 18 | 54 | 7 | 3 / 47 | %6.4 | %2.2 – %17.2 | %5.9 | %6.1 | 0.0595 |
| İY/MS 2/0 | 5 | 18 | 90 | 10 | 6 / 80 | %7.5 | %3.5 – %15.4 | %5.8 | %6.1 | 0.0693 |
| İY/MS 2/0 | 10 | 16 | 160 | 21 | 10 / 139 | %7.2 | %4.0 – %12.7 | %5.8 | %6.2 | 0.0670 |
| İY/MS 2/2 | 1 | 18 | 18 | 2 | 13 / 16 | %81.2 | %57.0 – %93.4 | %59.7 | %19.0 | 0.1585 |
| İY/MS 2/2 | 3 | 18 | 54 | 4 | 29 / 50 | %58.0 | %44.2 – %70.6 | %50.6 | %19.0 | 0.1999 |
| İY/MS 2/2 | 5 | 18 | 90 | 10 | 36 / 80 | %45.0 | %34.6 – %55.9 | %44.4 | %19.0 | 0.1870 |
| İY/MS 2/2 | 10 | 16 | 160 | 18 | 55 / 142 | %38.7 | %31.1 – %46.9 | %38.8 | %19.1 | 0.1991 |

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
| 6 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %65.8 | Tutmadı |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %63.9 | Eksik |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %63.6 | Tuttu |
| 9 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %62.9 | Eksik |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %56.8 | Tuttu |

</details>

<details><summary>MS X • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %36.2 | Tutmadı |
| 2 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %33.3 | Tuttu |
| 3 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %32.2 | Tutmadı |
| 4 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %29.7 | Tuttu |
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
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %70.8 | Tuttu |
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
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %65.5 | Tuttu |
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
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %62.8 | Tutmadı |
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
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %54.0 | Tutmadı |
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
| 7 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %41.4 | Tuttu |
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
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %48.1 | Tuttu |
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
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %46.0 | Tutmadı |
| 9 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %45.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.2 | Tuttu |

</details>

<details><summary>İY X • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %52.4 | Tuttu |
| 2 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %49.2 | Tuttu |
| 3 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %48.9 | Tuttu |
| 4 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %45.7 | Tutmadı |
| 5 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %44.8 | Tutmadı |
| 6 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %44.8 | Eksik |
| 7 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %44.6 | Tuttu |
| 8 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %44.3 | Eksik |
| 9 | 202612291945-wigan-notts-county | 29.12 11.05 | 22.45 | %44.1 | Eksik |
| 10 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %43.5 | Eksik |

</details>

<details><summary>İY 2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %51.5 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %50.6 | Tuttu |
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
| 5 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.7 | Tuttu |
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
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %25.6 | Tutmadı |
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
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %9.2 | Tutmadı |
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
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %11.9 | Tuttu |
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
| 8 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %21.7 | Tuttu |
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
| 6 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %13.3 | Tutmadı |
| 7 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 9 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %13.1 | Eksik |
| 10 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %13.1 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %25.0 | Tuttu |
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
| 8 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %40.8 | Tutmadı |
| 9 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %40.3 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %35.8 | Tuttu |

</details>

<details><summary>İY/MS 1/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.3 | Tutmadı |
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
| 4 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %3.9 | Tutmadı |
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
| 1 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %22.7 | Tutmadı |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %20.4 | Tutmadı |
| 3 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %20.0 | Eksik |
| 4 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.9 | Tuttu |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %19.3 | Tutmadı |
| 6 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.8 | Tutmadı |
| 7 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %18.6 | Eksik |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %18.2 | Eksik |
| 9 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %18.0 | Eksik |
| 10 | 202612291800-wrexham-blackburn | 29.12 10.34 | 21.00 | %17.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %25.7 | Tutmadı |
| 2 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %22.1 | Tuttu |
| 3 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %21.8 | Tutmadı |
| 4 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.9 | Tutmadı |
| 5 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %18.2 | Eksik |
| 6 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %18.1 | Tuttu |
| 7 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %17.9 | Eksik |
| 8 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %17.7 | Tutmadı |
| 9 | 202612291945-millwall-portsmouth | 29.12 11.05 | 22.45 | %17.5 | Eksik |
| 10 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %17.3 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %22.3 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %21.0 | Tutmadı |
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
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %4.3 | Tutmadı |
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
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.0 | Tutmadı |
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
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %45.8 | Tuttu |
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
| 12 | 2.5 Üst | 3 | 18 | 10/16 · 9/15 | 0.2290 · 0.2397 |
| 12 | 2.5 Üst | 5 | 20 | 11/16 · 12/16 | 0.2163 · 0.1949 |
| 12 | 2.5 Üst | 10 | 40 | 18/30 · 19/31 | 0.2292 · 0.2267 |
| 12 | 2.5 Üst & KG Var | 1 | 6 | 2/5 · 1/5 | 0.2496 · 0.2576 |
| 12 | 2.5 Üst & KG Var | 3 | 18 | 8/16 · 8/16 | 0.2414 · 0.2422 |
| 12 | 2.5 Üst & KG Var | 5 | 20 | 8/15 · 8/15 | 0.2437 · 0.2425 |
| 12 | 2.5 Üst & KG Var | 10 | 40 | 14/30 · 13/30 | 0.2414 · 0.2349 |
| 12 | KG Var | 1 | 6 | 2/5 · 2/5 | 0.2850 · 0.2898 |
| 12 | KG Var | 3 | 18 | 7/15 · 7/15 | 0.2736 · 0.2678 |
| 12 | KG Var | 5 | 20 | 9/15 · 8/15 | 0.2497 · 0.2610 |
| 12 | KG Var | 10 | 40 | 17/30 · 17/30 | 0.2461 · 0.2451 |
| 18 | 2.5 Üst | 1 | 7 | 2/6 · 2/6 | 0.3096 · 0.3141 |
| 18 | 2.5 Üst | 3 | 18 | 7/16 · 6/15 | 0.2544 · 0.2654 |
| 18 | 2.5 Üst | 5 | 15 | 6/11 · 6/11 | 0.2569 · 0.2611 |
| 18 | 2.5 Üst | 10 | 10 | 1/1 · 1/1 | 0.1190 · 0.1237 |
| 18 | 2.5 Üst & KG Var | 1 | 7 | 0/6 · 0/6 | 0.2351 · 0.2400 |
| 18 | 2.5 Üst & KG Var | 3 | 18 | 4/16 · 4/16 | 0.2412 · 0.2427 |
| 18 | 2.5 Üst & KG Var | 5 | 15 | 3/11 · 3/11 | 0.2463 · 0.2500 |
| 18 | 2.5 Üst & KG Var | 10 | 10 | 0/1 · 0/1 | 0.2913 · 0.2879 |
| 18 | KG Var | 1 | 7 | 2/6 · 1/6 | 0.2732 · 0.3256 |
| 18 | KG Var | 3 | 18 | 7/16 · 7/15 | 0.2867 · 0.2807 |
| 18 | KG Var | 5 | 15 | 4/11 · 4/11 | 0.2875 · 0.2932 |
| 18 | KG Var | 10 | 10 | 0/1 · 0/1 | 0.3938 · 0.4013 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 8 | 1 | 2 | 4 |
| 12 | Gol uzmanı v1 (gölge) | 8 | 1 | 2 | 4 |
| 18 | Kapanış | 3 | 2 | 2 | 4 |
| 18 | Gol uzmanı v1 (gölge) | 3 | 2 | 2 | 4 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 4 | 0 | 11/16 | 16 | 9/12 |
| 12 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 8/15 | 19 | 8/14 |
| 12 | KG Var | 59.40% | 4 | 0 | 9/15 | 16 | 6/11 |
| 18 | 2.5 Üst | 61.68% | 3 | 1 | 6/11 | 9 | 3/5 |
| 18 | 2.5 Üst & KG Var | 48.43% | 3 | 0 | 3/11 | 9 | 1/5 |
| 18 | KG Var | 59.40% | 3 | 0 | 4/11 | 9 | 2/5 |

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
