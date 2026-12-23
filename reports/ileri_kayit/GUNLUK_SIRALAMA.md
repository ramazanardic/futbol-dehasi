# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-23

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 11 | 11 | 4 | 6 / 7 | %85.7 | %48.7 – %97.4 | %90.4 | %43.5 | 0.1239 |
| MS 1 | 3 | 11 | 33 | 4 | 26 / 29 | %89.7 | %73.6 – %96.4 | %85.3 | %43.5 | 0.0927 |
| MS 1 | 5 | 11 | 55 | 6 | 41 / 49 | %83.7 | %71.0 – %91.5 | %81.8 | %43.5 | 0.1273 |
| MS 1 | 10 | 11 | 110 | 15 | 72 / 95 | %75.8 | %66.3 – %83.3 | %75.6 | %43.5 | 0.1586 |
| MS X | 1 | 11 | 11 | 3 | 4 / 8 | %50.0 | %21.5 – %78.5 | %34.2 | %24.1 | 0.2710 |
| MS X | 3 | 11 | 33 | 6 | 12 / 27 | %44.4 | %27.6 – %62.7 | %32.8 | %24.1 | 0.2597 |
| MS X | 5 | 11 | 55 | 9 | 14 / 46 | %30.4 | %19.1 – %44.8 | %32.3 | %24.1 | 0.2088 |
| MS X | 10 | 11 | 110 | 21 | 28 / 89 | %31.5 | %22.8 – %41.7 | %30.9 | %24.1 | 0.2146 |
| MS 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.4 | 0.0151 |
| MS 2 | 3 | 11 | 33 | 1 | 28 / 32 | %87.5 | %71.9 – %95.0 | %82.5 | %32.4 | 0.1046 |
| MS 2 | 5 | 11 | 55 | 2 | 42 / 53 | %79.2 | %66.5 – %88.0 | %77.3 | %32.4 | 0.1432 |
| MS 2 | 10 | 11 | 110 | 12 | 64 / 98 | %65.3 | %55.5 – %74.0 | %68.4 | %32.4 | 0.1849 |
| 2.5 Üst | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %79.4 | %54.3 | 0.2119 |
| 2.5 Üst | 3 | 11 | 33 | 1 | 23 / 32 | %71.9 | %54.6 – %84.4 | %76.3 | %54.3 | 0.1974 |
| 2.5 Üst | 5 | 11 | 55 | 1 | 39 / 54 | %72.2 | %59.1 – %82.4 | %74.0 | %54.3 | 0.2043 |
| 2.5 Üst | 10 | 11 | 110 | 5 | 69 / 105 | %65.7 | %56.2 – %74.1 | %70.0 | %54.3 | 0.2158 |
| KG Var | 1 | 11 | 11 | 0 | 7 / 11 | %63.6 | %35.4 – %84.8 | %67.5 | %56.0 | 0.2455 |
| KG Var | 3 | 11 | 33 | 2 | 19 / 31 | %61.3 | %43.8 – %76.3 | %66.5 | %56.0 | 0.2452 |
| KG Var | 5 | 11 | 55 | 3 | 32 / 52 | %61.5 | %48.0 – %73.5 | %65.6 | %56.0 | 0.2454 |
| KG Var | 10 | 11 | 110 | 13 | 59 / 97 | %60.8 | %50.9 – %69.9 | %63.2 | %56.0 | 0.2390 |
| 2.5 Üst & KG Var | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %58.6 | %43.5 | 0.2403 |
| 2.5 Üst & KG Var | 3 | 11 | 33 | 1 | 19 / 32 | %59.4 | %42.3 – %74.5 | %57.5 | %43.5 | 0.2557 |
| 2.5 Üst & KG Var | 5 | 11 | 55 | 3 | 30 / 52 | %57.7 | %44.2 – %70.1 | %56.4 | %43.5 | 0.2455 |
| 2.5 Üst & KG Var | 10 | 11 | 110 | 9 | 53 / 101 | %52.5 | %42.8 – %61.9 | %53.6 | %43.5 | 0.2525 |
| MS 1 & 2.5 Üst | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %26.4 | 0.2159 |
| MS 1 & 2.5 Üst | 3 | 11 | 33 | 1 | 19 / 32 | %59.4 | %42.3 – %74.5 | %62.2 | %26.4 | 0.2326 |
| MS 1 & 2.5 Üst | 5 | 11 | 55 | 2 | 29 / 53 | %54.7 | %41.5 – %67.3 | %58.6 | %26.4 | 0.2346 |
| MS 1 & 2.5 Üst | 10 | 11 | 110 | 7 | 48 / 103 | %46.6 | %37.3 – %56.2 | %51.7 | %26.4 | 0.2294 |
| MS X & 2.5 Üst | 1 | 11 | 11 | 0 | 1 / 11 | %9.1 | %1.6 – %37.7 | %10.3 | %7.6 | 0.0810 |
| MS X & 2.5 Üst | 3 | 11 | 33 | 2 | 1 / 31 | %3.2 | %0.6 – %16.2 | %10.0 | %7.6 | 0.0351 |
| MS X & 2.5 Üst | 5 | 11 | 55 | 3 | 6 / 52 | %11.5 | %5.4 – %23.0 | %9.7 | %7.6 | 0.1008 |
| MS X & 2.5 Üst | 10 | 11 | 110 | 13 | 10 / 97 | %10.3 | %5.7 – %17.9 | %9.1 | %7.6 | 0.0919 |
| MS 2 & 2.5 Üst | 1 | 11 | 11 | 0 | 9 / 11 | %81.8 | %52.3 – %94.9 | %66.5 | %20.2 | 0.1651 |
| MS 2 & 2.5 Üst | 3 | 11 | 33 | 0 | 20 / 33 | %60.6 | %43.7 – %75.3 | %57.4 | %20.2 | 0.2149 |
| MS 2 & 2.5 Üst | 5 | 11 | 55 | 1 | 31 / 54 | %57.4 | %44.2 – %69.7 | %52.4 | %20.2 | 0.2296 |
| MS 2 & 2.5 Üst | 10 | 11 | 110 | 7 | 44 / 103 | %42.7 | %33.6 – %52.4 | %44.0 | %20.2 | 0.2169 |
| İY 1 | 1 | 11 | 11 | 3 | 5 / 8 | %62.5 | %30.6 – %86.3 | %71.6 | %35.0 | 0.2465 |
| İY 1 | 3 | 11 | 33 | 4 | 20 / 29 | %69.0 | %50.8 – %82.7 | %65.6 | %35.0 | 0.2287 |
| İY 1 | 5 | 11 | 55 | 7 | 34 / 48 | %70.8 | %56.8 – %81.8 | %62.6 | %35.0 | 0.2209 |
| İY 1 | 10 | 11 | 110 | 17 | 56 / 93 | %60.2 | %50.1 – %69.6 | %57.5 | %35.0 | 0.2270 |
| İY X | 1 | 11 | 11 | 0 | 7 / 11 | %63.6 | %35.4 – %84.8 | %49.9 | %36.5 | 0.2323 |
| İY X | 3 | 11 | 33 | 6 | 16 / 27 | %59.3 | %40.7 – %75.5 | %48.5 | %36.5 | 0.2454 |
| İY X | 5 | 11 | 55 | 11 | 23 / 44 | %52.3 | %37.9 – %66.2 | %47.8 | %36.5 | 0.2398 |
| İY X | 10 | 11 | 110 | 25 | 42 / 85 | %49.4 | %39.0 – %59.8 | %46.4 | %36.5 | 0.2458 |
| İY 2 | 1 | 11 | 11 | 1 | 8 / 10 | %80.0 | %49.0 – %94.3 | %71.0 | %28.5 | 0.1827 |
| İY 2 | 3 | 11 | 33 | 1 | 22 / 32 | %68.8 | %51.4 – %82.0 | %62.5 | %28.5 | 0.2021 |
| İY 2 | 5 | 11 | 55 | 2 | 32 / 53 | %60.4 | %46.9 – %72.4 | %57.5 | %28.5 | 0.2109 |
| İY 2 | 10 | 11 | 110 | 12 | 52 / 98 | %53.1 | %43.3 – %62.6 | %50.6 | %28.5 | 0.2191 |
| İY 1.5 Üst | 1 | 11 | 11 | 0 | 6 / 11 | %54.5 | %28.0 – %78.7 | %56.8 | %36.7 | 0.2718 |
| İY 1.5 Üst | 3 | 11 | 33 | 2 | 15 / 31 | %48.4 | %32.0 – %65.2 | %53.7 | %36.7 | 0.2469 |
| İY 1.5 Üst | 5 | 11 | 55 | 3 | 22 / 52 | %42.3 | %29.9 – %55.8 | %51.5 | %36.7 | 0.2478 |
| İY 1.5 Üst | 10 | 11 | 110 | 7 | 44 / 103 | %42.7 | %33.6 – %52.4 | %48.1 | %36.7 | 0.2467 |
| İY KG Var | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %29.0 | %20.4 | 0.1365 |
| İY KG Var | 3 | 11 | 33 | 4 | 6 / 29 | %20.7 | %9.8 – %38.4 | %28.3 | %20.4 | 0.1814 |
| İY KG Var | 5 | 11 | 55 | 6 | 11 / 49 | %22.4 | %13.0 – %35.9 | %27.7 | %20.4 | 0.1802 |
| İY KG Var | 10 | 11 | 110 | 14 | 21 / 96 | %21.9 | %14.8 – %31.1 | %26.1 | %20.4 | 0.1760 |
| İki Yarıda KG Var | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %11.5 | %5.7 | 0.0140 |
| İki Yarıda KG Var | 3 | 11 | 33 | 4 | 2 / 29 | %6.9 | %1.9 – %22.0 | %11.0 | %5.7 | 0.0688 |
| İki Yarıda KG Var | 5 | 11 | 55 | 6 | 4 / 49 | %8.2 | %3.2 – %19.2 | %10.5 | %5.7 | 0.0759 |
| İki Yarıda KG Var | 10 | 11 | 110 | 14 | 6 / 96 | %6.2 | %2.9 – %13.0 | %9.4 | %5.7 | 0.0598 |
| 5.5 Üst | 1 | 11 | 11 | 0 | 2 / 11 | %18.2 | %5.1 – %47.7 | %24.8 | %8.4 | 0.1610 |
| 5.5 Üst | 3 | 11 | 33 | 1 | 9 / 32 | %28.1 | %15.6 – %45.4 | %21.4 | %8.4 | 0.2056 |
| 5.5 Üst | 5 | 11 | 55 | 1 | 10 / 54 | %18.5 | %10.4 – %30.8 | %19.3 | %8.4 | 0.1450 |
| 5.5 Üst | 10 | 11 | 110 | 5 | 18 / 105 | %17.1 | %11.1 – %25.5 | %16.0 | %8.4 | 0.1370 |
| İY 1 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 1 / 4 | %25.0 | %4.6 – %69.9 | %38.3 | %11.9 | 0.1678 |
| İY 1 & İY 1.5 Üst | 3 | 4 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %32.2 | %11.9 | 0.1468 |
| İY 1 & İY 1.5 Üst | 5 | 4 | 20 | 1 | 2 / 19 | %10.5 | %2.9 – %31.4 | %29.3 | %11.9 | 0.1138 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 7 | 6 / 33 | %18.2 | %8.6 – %34.4 | %25.7 | %11.9 | 0.1547 |
| İY X & İY 1.5 Üst | 1 | 4 | 4 | 0 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.2 | %8.8 | 0.0203 |
| İY X & İY 1.5 Üst | 3 | 4 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %14.0 | %8.8 | 0.0934 |
| İY X & İY 1.5 Üst | 5 | 4 | 20 | 3 | 1 / 17 | %5.9 | %1.0 – %27.0 | %13.8 | %8.8 | 0.0626 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 8 | 1 / 32 | %3.1 | %0.6 – %15.7 | %13.3 | %8.8 | 0.0409 |
| İY 2 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %38.0 | %10.7 | 0.2883 |
| İY 2 & İY 1.5 Üst | 3 | 4 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %29.9 | %10.7 | 0.2002 |
| İY 2 & İY 1.5 Üst | 5 | 4 | 20 | 0 | 7 / 20 | %35.0 | %18.1 – %56.7 | %26.2 | %10.7 | 0.2155 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 5 | 9 / 35 | %25.7 | %14.2 – %42.1 | %21.5 | %10.7 | 0.1750 |
| İY/MS 1/1 | 1 | 11 | 11 | 3 | 5 / 8 | %62.5 | %30.6 – %86.3 | %69.6 | %25.4 | 0.2436 |
| İY/MS 1/1 | 3 | 11 | 33 | 4 | 20 / 29 | %69.0 | %50.8 – %82.7 | %62.9 | %25.4 | 0.2333 |
| İY/MS 1/1 | 5 | 11 | 55 | 6 | 31 / 49 | %63.3 | %49.3 – %75.3 | %59.0 | %25.4 | 0.2353 |
| İY/MS 1/1 | 10 | 11 | 110 | 16 | 50 / 94 | %53.2 | %43.2 – %63.0 | %53.1 | %25.4 | 0.2329 |
| İY/MS 1/0 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %6.3 | %6.0 | 0.1007 |
| İY/MS 1/0 | 3 | 11 | 33 | 6 | 1 / 27 | %3.7 | %0.7 – %18.3 | %6.3 | %6.0 | 0.0362 |
| İY/MS 1/0 | 5 | 11 | 55 | 9 | 1 / 46 | %2.2 | %0.4 – %11.3 | %6.2 | %6.0 | 0.0228 |
| İY/MS 1/0 | 10 | 11 | 110 | 23 | 5 / 87 | %5.7 | %2.5 – %12.8 | %6.1 | %6.0 | 0.0542 |
| İY/MS 1/2 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %4.7 | %3.5 | 0.1030 |
| İY/MS 1/2 | 3 | 11 | 33 | 5 | 1 / 28 | %3.6 | %0.6 – %17.7 | %4.5 | %3.5 | 0.0344 |
| İY/MS 1/2 | 5 | 11 | 55 | 8 | 3 / 47 | %6.4 | %2.2 – %17.2 | %4.3 | %3.5 | 0.0601 |
| İY/MS 1/2 | 10 | 11 | 110 | 14 | 3 / 96 | %3.1 | %1.1 – %8.8 | %4.0 | %3.5 | 0.0302 |
| İY/MS 0/1 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %22.1 | %15.3 | 0.0490 |
| İY/MS 0/1 | 3 | 11 | 33 | 4 | 6 / 29 | %20.7 | %9.8 – %38.4 | %21.3 | %15.3 | 0.1664 |
| İY/MS 0/1 | 5 | 11 | 55 | 9 | 10 / 46 | %21.7 | %12.3 – %35.6 | %20.8 | %15.3 | 0.1715 |
| İY/MS 0/1 | 10 | 11 | 110 | 16 | 18 / 94 | %19.1 | %12.5 – %28.3 | %19.9 | %15.3 | 0.1555 |
| İY/MS 0/0 | 1 | 11 | 11 | 0 | 4 / 11 | %36.4 | %15.2 – %64.6 | %22.8 | %12.1 | 0.2397 |
| İY/MS 0/0 | 3 | 11 | 33 | 7 | 7 / 26 | %26.9 | %13.7 – %46.1 | %21.6 | %12.1 | 0.1937 |
| İY/MS 0/0 | 5 | 11 | 55 | 13 | 8 / 42 | %19.0 | %10.0 – %33.3 | %21.2 | %12.1 | 0.1504 |
| İY/MS 0/0 | 10 | 11 | 110 | 24 | 17 / 86 | %19.8 | %12.7 – %29.4 | %19.7 | %12.1 | 0.1570 |
| İY/MS 0/2 | 1 | 11 | 11 | 0 | 1 / 11 | %9.1 | %1.6 – %37.7 | %22.6 | %9.1 | 0.1006 |
| İY/MS 0/2 | 3 | 11 | 33 | 4 | 6 / 29 | %20.7 | %9.8 – %38.4 | %21.6 | %9.1 | 0.1650 |
| İY/MS 0/2 | 5 | 11 | 55 | 4 | 11 / 51 | %21.6 | %12.5 – %34.6 | %20.8 | %9.1 | 0.1705 |
| İY/MS 0/2 | 10 | 11 | 110 | 14 | 19 / 96 | %19.8 | %13.1 – %28.9 | %19.7 | %9.1 | 0.1586 |
| İY/MS 2/1 | 1 | 11 | 11 | 3 | 0 / 8 | %0.0 | %0.0 – %32.4 | %4.5 | %2.8 | 0.0021 |
| İY/MS 2/1 | 3 | 11 | 33 | 9 | 0 / 24 | %0.0 | %0.0 – %13.8 | %4.4 | %2.8 | 0.0020 |
| İY/MS 2/1 | 5 | 11 | 55 | 11 | 0 / 44 | %0.0 | %0.0 – %8.0 | %4.3 | %2.8 | 0.0019 |
| İY/MS 2/1 | 10 | 11 | 110 | 21 | 5 / 89 | %5.6 | %2.4 – %12.5 | %4.1 | %2.8 | 0.0535 |
| İY/MS 2/0 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %6.1 | %6.0 | 0.0037 |
| İY/MS 2/0 | 3 | 11 | 33 | 6 | 3 / 27 | %11.1 | %3.9 – %28.1 | %6.1 | %6.0 | 0.1011 |
| İY/MS 2/0 | 5 | 11 | 55 | 8 | 3 / 47 | %6.4 | %2.2 – %17.2 | %6.0 | %6.0 | 0.0596 |
| İY/MS 2/0 | 10 | 11 | 110 | 24 | 6 / 86 | %7.0 | %3.2 – %14.4 | %5.9 | %6.0 | 0.0649 |
| İY/MS 2/2 | 1 | 11 | 11 | 1 | 8 / 10 | %80.0 | %49.0 – %94.3 | %69.1 | %19.7 | 0.1879 |
| İY/MS 2/2 | 3 | 11 | 33 | 1 | 20 / 32 | %62.5 | %45.3 – %77.1 | %59.4 | %19.7 | 0.2135 |
| İY/MS 2/2 | 5 | 11 | 55 | 2 | 29 / 53 | %54.7 | %41.5 – %67.3 | %53.7 | %19.7 | 0.2146 |
| İY/MS 2/2 | 10 | 11 | 110 | 13 | 43 / 97 | %44.3 | %34.8 – %54.2 | %45.7 | %19.7 | 0.2096 |

### 2026-12-23 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %87.5 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %87.3 | Tuttu |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %86.1 | Tuttu |
| 4 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %85.5 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %78.0 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %77.4 | Tuttu |
| 7 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %76.9 | Tuttu |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %74.9 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %74.6 | Eksik |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %72.3 | Eksik |

</details>

<details><summary>MS X • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %31.0 | Tutmadı |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Tutmadı |
| 3 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %29.5 | Tutmadı |
| 4 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %29.1 | Tutmadı |
| 5 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %28.7 | Eksik |
| 6 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %28.0 | Eksik |
| 7 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %27.7 | Tutmadı |
| 8 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %27.4 | Eksik |
| 9 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %27.2 | Eksik |
| 10 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %27.1 | Eksik |

</details>

<details><summary>MS 2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %89.7 | Tuttu |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %79.0 | Tuttu |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %65.2 | Tutmadı |
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %63.6 | Tuttu |
| 5 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %63.5 | Tutmadı |
| 6 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %62.3 | Tutmadı |
| 7 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %61.3 | Tutmadı |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %56.5 | Tuttu |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %50.8 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %48.3 | Tutmadı |

</details>

<details><summary>2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %82.3 | Tuttu |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %78.4 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %75.6 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %70.0 | Tuttu |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %64.3 | Tuttu |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %64.2 | Tuttu |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %63.6 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %61.5 | Tutmadı |
| 9 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %61.0 | Tutmadı |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %60.5 | Tutmadı |

</details>

<details><summary>KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %64.6 | Tuttu |
| 2 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %60.5 | Tuttu |
| 3 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %59.8 | Eksik |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %59.7 | Eksik |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %59.2 | Tuttu |
| 6 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %58.9 | Tuttu |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %57.0 | Tutmadı |
| 8 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %56.3 | Tutmadı |
| 9 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %55.9 | Tutmadı |
| 10 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %55.8 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %57.0 | Tuttu |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %51.6 | Tutmadı |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %50.5 | Tuttu |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %49.0 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %48.1 | Eksik |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %48.1 | Eksik |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %47.2 | Tutmadı |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %46.5 | Tutmadı |
| 9 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %46.4 | Tuttu |
| 10 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %46.3 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %75.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %70.2 | Eksik |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %57.2 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %55.3 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %51.8 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %46.0 | Eksik |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %44.4 | Eksik |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %44.3 | Tutmadı |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %39.9 | Tutmadı |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %39.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %8.6 | Tutmadı |
| 2 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %8.5 | Eksik |
| 3 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %8.5 | Tutmadı |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %8.4 | Eksik |
| 5 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %8.3 | Tuttu |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %7.4 | Eksik |
| 7 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %7.4 | Tutmadı |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.3 | Eksik |
| 9 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %7.2 | Tutmadı |
| 10 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %7.1 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %74.0 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %55.7 | Tutmadı |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.2 | Tutmadı |
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %46.0 | Tuttu |
| 5 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %45.5 | Tutmadı |
| 6 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %44.8 | Tutmadı |
| 7 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %34.4 | Tutmadı |
| 8 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %31.0 | Tutmadı |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %30.6 | Eksik |
| 10 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %30.5 | Eksik |

</details>

<details><summary>İY 1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %69.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %68.0 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %66.9 | Tuttu |
| 4 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %63.9 | Tuttu |
| 5 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %58.2 | Tuttu |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %57.5 | Tutmadı |
| 7 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %57.3 | Tuttu |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %55.9 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %53.3 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %50.7 | Eksik |

</details>

<details><summary>İY X • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %46.7 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %45.2 | Tuttu |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %44.7 | Tuttu |
| 4 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %44.3 | Eksik |
| 5 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %44.1 | Tutmadı |
| 6 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %44.0 | Eksik |
| 7 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %43.6 | Tuttu |
| 8 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %43.5 | Eksik |
| 9 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %43.4 | Tutmadı |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %43.2 | Tuttu |

</details>

<details><summary>İY 2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %69.7 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %56.8 | Tutmadı |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %47.3 | Tutmadı |
| 4 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %46.6 | Tutmadı |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %46.5 | Tuttu |
| 6 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %45.7 | Tutmadı |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %41.8 | Tutmadı |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %40.3 | Tutmadı |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %36.7 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %35.9 | Tuttu |

</details>

<details><summary>İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %60.3 | Tuttu |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %54.8 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %53.1 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.5 | Tutmadı |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %43.6 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %43.0 | Tuttu |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %42.3 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %41.0 | Tutmadı |
| 9 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %41.0 | Tuttu |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %40.6 | Tutmadı |

</details>

<details><summary>İY KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %27.6 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %25.1 | Tutmadı |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %23.8 | Tuttu |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %23.4 | Tuttu |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %22.9 | Eksik |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %22.9 | Eksik |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %22.2 | Tutmadı |
| 8 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %22.1 | Tutmadı |
| 9 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %21.9 | Tutmadı |
| 10 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %21.6 | Tuttu |

</details>

<details><summary>İki Yarıda KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %10.3 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %7.9 | Tutmadı |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %7.7 | Tutmadı |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %7.6 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %7.3 | Eksik |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %7.3 | Eksik |
| 7 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %6.8 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %6.7 | Tutmadı |
| 9 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %6.5 | Tutmadı |
| 10 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %6.3 | Tutmadı |

</details>

<details><summary>5.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %28.1 | Tuttu |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %21.9 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.9 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %14.6 | Tutmadı |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %11.2 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %10.9 | Tuttu |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %10.3 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %9.4 | Tutmadı |
| 9 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %9.2 | Tutmadı |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %9.2 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %47.4 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %42.5 | Eksik |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %33.4 | Tuttu |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %30.7 | Tutmadı |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %28.7 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %24.7 | Eksik |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %23.9 | Eksik |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %23.4 | Tutmadı |
| 9 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %20.8 | Eksik |
| 10 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.6 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %13.8 | Tutmadı |
| 2 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %13.1 | Tuttu |
| 3 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %13.0 | Eksik |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %12.9 | Eksik |
| 5 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %12.8 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %12.5 | Tutmadı |
| 7 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %12.2 | Tutmadı |
| 8 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %12.1 | Eksik |
| 9 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %12.1 | Tutmadı |
| 10 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %12.0 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %44.8 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %30.0 | Tutmadı |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %24.9 | Tutmadı |
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %23.8 | Tuttu |
| 5 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %23.4 | Tutmadı |
| 6 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %23.1 | Tutmadı |
| 7 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %16.8 | Tutmadı |
| 8 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %15.3 | Eksik |
| 9 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %15.3 | Tutmadı |
| 10 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %15.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %66.5 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %65.5 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %63.9 | Tuttu |
| 4 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %61.7 | Tuttu |
| 5 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %53.7 | Tuttu |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %53.7 | Tutmadı |
| 7 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %53.5 | Tutmadı |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %51.3 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %49.5 | Eksik |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %46.8 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %6.2 | Tutmadı |
| 2 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %6.1 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.0 | Tutmadı |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %5.9 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %5.9 | Eksik |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %5.9 | Eksik |
| 7 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %5.9 | Eksik |
| 8 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.9 | Eksik |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %5.9 | Eksik |
| 10 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %4.8 | Tutmadı |
| 2 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %4.4 | Tutmadı |
| 3 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %4.1 | Tutmadı |
| 4 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %4.1 | Tutmadı |
| 5 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %3.9 | Tutmadı |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %3.5 | Eksik |
| 7 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %3.5 | Eksik |
| 8 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %3.5 | Tutmadı |
| 9 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %3.5 | Tutmadı |
| 10 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %3.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %22.8 | Eksik |
| 2 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %22.1 | Tutmadı |
| 3 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %22.1 | Eksik |
| 4 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %21.9 | Eksik |
| 5 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %21.6 | Tutmadı |
| 6 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %21.3 | Tutmadı |
| 7 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %21.1 | Tutmadı |
| 8 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %20.1 | Tutmadı |
| 9 | 202612231225-al-jabalain-al-adalah | 23.12 07.16 | 15.25 | %19.8 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.6 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %20.5 | Tutmadı |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %18.6 | Tutmadı |
| 3 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %17.8 | Tutmadı |
| 4 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %17.6 | Eksik |
| 5 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %17.5 | Eksik |
| 6 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %17.4 | Tutmadı |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %17.4 | Tuttu |
| 8 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %17.1 | Tutmadı |
| 9 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %16.8 | Tutmadı |
| 10 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %16.5 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %22.6 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %21.8 | Tuttu |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %19.6 | Tutmadı |
| 4 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %19.2 | Tuttu |
| 5 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %19.0 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %18.8 | Tutmadı |
| 7 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %18.5 | Tuttu |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %17.8 | Eksik |
| 9 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %17.5 | Tutmadı |
| 10 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %17.1 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %4.5 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %4.2 | Tutmadı |
| 3 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %4.1 | Tutmadı |
| 4 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %4.0 | Tutmadı |
| 5 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %3.9 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %3.8 | Tuttu |
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %3.7 | Eksik |
| 8 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %3.6 | Eksik |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %3.6 | Eksik |
| 10 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %3.6 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %5.9 | Tutmadı |
| 2 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %5.9 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %5.8 | Tutmadı |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %5.7 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %5.7 | Eksik |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %5.7 | Eksik |
| 7 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %5.7 | Eksik |
| 8 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.6 | Eksik |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %5.6 | Eksik |
| 10 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %5.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %67.7 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %53.3 | Tutmadı |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %41.5 | Tutmadı |
| 4 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %40.4 | Tutmadı |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %40.4 | Tuttu |
| 6 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %39.0 | Tutmadı |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %37.0 | Tutmadı |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %33.9 | Tutmadı |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %29.9 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %28.4 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-23

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 12 | 12 | 2 | 10 / 10 | %100.0 | %72.2 – %100.0 | %88.5 | %42.3 | 0.0148 |
| MS 1 | 3 | 12 | 36 | 3 | 30 / 33 | %90.9 | %76.4 – %96.9 | %84.3 | %42.3 | 0.0834 |
| MS 1 | 5 | 12 | 60 | 5 | 44 / 55 | %80.0 | %67.6 – %88.4 | %80.0 | %42.3 | 0.1405 |
| MS 1 | 10 | 12 | 120 | 11 | 80 / 109 | %73.4 | %64.4 – %80.8 | %72.5 | %42.3 | 0.1649 |
| MS X | 1 | 12 | 12 | 3 | 4 / 9 | %44.4 | %18.9 – %73.3 | %33.3 | %25.2 | 0.2658 |
| MS X | 3 | 12 | 36 | 8 | 12 / 28 | %42.9 | %26.5 – %60.9 | %31.8 | %25.2 | 0.2589 |
| MS X | 5 | 12 | 60 | 12 | 22 / 48 | %45.8 | %32.6 – %59.7 | %30.8 | %25.2 | 0.2705 |
| MS X | 10 | 12 | 120 | 18 | 42 / 102 | %41.2 | %32.1 – %50.9 | %29.3 | %25.2 | 0.2564 |
| MS 2 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %84.2 | %32.5 | 0.0594 |
| MS 2 | 3 | 12 | 36 | 3 | 28 / 33 | %84.8 | %69.1 – %93.3 | %80.1 | %32.5 | 0.1158 |
| MS 2 | 5 | 12 | 60 | 9 | 40 / 51 | %78.4 | %65.4 – %87.5 | %74.6 | %32.5 | 0.1406 |
| MS 2 | 10 | 12 | 120 | 18 | 60 / 102 | %58.8 | %49.1 – %67.9 | %64.0 | %32.5 | 0.1883 |
| 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %80.9 | %54.8 | 0.1902 |
| 2.5 Üst | 3 | 12 | 36 | 2 | 24 / 34 | %70.6 | %53.8 – %83.2 | %77.0 | %54.8 | 0.2045 |
| 2.5 Üst | 5 | 12 | 60 | 3 | 39 / 57 | %68.4 | %55.5 – %79.0 | %74.3 | %54.8 | 0.2165 |
| 2.5 Üst | 10 | 12 | 120 | 10 | 74 / 110 | %67.3 | %58.1 – %75.3 | %70.7 | %54.8 | 0.2202 |
| KG Var | 1 | 12 | 12 | 2 | 5 / 10 | %50.0 | %23.7 – %76.3 | %69.5 | %54.4 | 0.2949 |
| KG Var | 3 | 12 | 36 | 5 | 21 / 31 | %67.7 | %50.1 – %81.4 | %67.4 | %54.4 | 0.2239 |
| KG Var | 5 | 12 | 60 | 6 | 30 / 54 | %55.6 | %42.4 – %68.0 | %66.0 | %54.4 | 0.2577 |
| KG Var | 10 | 12 | 120 | 14 | 70 / 106 | %66.0 | %56.6 – %74.4 | %63.5 | %54.4 | 0.2337 |
| 2.5 Üst & KG Var | 1 | 12 | 12 | 2 | 6 / 10 | %60.0 | %31.3 – %83.2 | %61.4 | %40.9 | 0.2595 |
| 2.5 Üst & KG Var | 3 | 12 | 36 | 4 | 16 / 32 | %50.0 | %33.6 – %66.4 | %59.1 | %40.9 | 0.2619 |
| 2.5 Üst & KG Var | 5 | 12 | 60 | 6 | 26 / 54 | %48.1 | %35.4 – %61.1 | %57.4 | %40.9 | 0.2619 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 12 | 56 / 108 | %51.9 | %42.5 – %61.0 | %54.5 | %40.9 | 0.2595 |
| MS 1 & 2.5 Üst | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %69.4 | %25.2 | 0.2297 |
| MS 1 & 2.5 Üst | 3 | 12 | 36 | 1 | 20 / 35 | %57.1 | %40.9 – %72.0 | %62.0 | %25.2 | 0.2351 |
| MS 1 & 2.5 Üst | 5 | 12 | 60 | 2 | 31 / 58 | %53.4 | %40.8 – %65.7 | %57.3 | %25.2 | 0.2295 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 10 | 51 / 110 | %46.4 | %37.3 – %55.6 | %50.1 | %25.2 | 0.2197 |
| MS X & 2.5 Üst | 1 | 12 | 12 | 2 | 4 / 10 | %40.0 | %16.8 – %68.7 | %11.0 | %7.7 | 0.3260 |
| MS X & 2.5 Üst | 3 | 12 | 36 | 6 | 5 / 30 | %16.7 | %7.3 – %33.6 | %10.3 | %7.7 | 0.1411 |
| MS X & 2.5 Üst | 5 | 12 | 60 | 6 | 9 / 54 | %16.7 | %9.0 – %28.7 | %9.8 | %7.7 | 0.1413 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 15 | 14 / 105 | %13.3 | %8.1 – %21.1 | %9.0 | %7.7 | 0.1155 |
| MS 2 & 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %63.3 | %21.9 | 0.1631 |
| MS 2 & 2.5 Üst | 3 | 12 | 36 | 2 | 21 / 34 | %61.8 | %45.0 – %76.1 | %54.2 | %21.9 | 0.1933 |
| MS 2 & 2.5 Üst | 5 | 12 | 60 | 5 | 33 / 55 | %60.0 | %46.8 – %71.9 | %49.2 | %21.9 | 0.2209 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 11 | 51 / 109 | %46.8 | %37.7 – %56.1 | %40.1 | %21.9 | 0.2153 |
| İY 1 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.8 | %37.9 | 0.1947 |
| İY 1 | 3 | 12 | 36 | 3 | 23 / 33 | %69.7 | %52.7 – %82.6 | %64.8 | %37.9 | 0.2189 |
| İY 1 | 5 | 12 | 60 | 5 | 35 / 55 | %63.6 | %50.4 – %75.1 | %60.7 | %37.9 | 0.2325 |
| İY 1 | 10 | 12 | 120 | 12 | 64 / 108 | %59.3 | %49.8 – %68.1 | %54.9 | %37.9 | 0.2334 |
| İY X | 1 | 12 | 12 | 1 | 5 / 11 | %45.5 | %21.3 – %72.0 | %49.2 | %33.4 | 0.2318 |
| İY X | 3 | 12 | 36 | 7 | 15 / 29 | %51.7 | %34.4 – %68.6 | %47.6 | %33.4 | 0.2407 |
| İY X | 5 | 12 | 60 | 14 | 21 / 46 | %45.7 | %32.2 – %59.8 | %46.6 | %33.4 | 0.2394 |
| İY X | 10 | 12 | 120 | 22 | 42 / 98 | %42.9 | %33.5 – %52.7 | %44.7 | %33.4 | 0.2354 |
| İY 2 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %65.7 | %28.7 | 0.1250 |
| İY 2 | 3 | 12 | 36 | 2 | 25 / 34 | %73.5 | %56.9 – %85.4 | %59.6 | %28.7 | 0.1999 |
| İY 2 | 5 | 12 | 60 | 10 | 32 / 50 | %64.0 | %50.1 – %75.9 | %55.7 | %28.7 | 0.2142 |
| İY 2 | 10 | 12 | 120 | 18 | 52 / 102 | %51.0 | %41.4 – %60.5 | %47.2 | %28.7 | 0.2202 |
| İY 1.5 Üst | 1 | 12 | 12 | 0 | 6 / 12 | %50.0 | %25.4 – %74.6 | %58.0 | %34.4 | 0.2628 |
| İY 1.5 Üst | 3 | 12 | 36 | 1 | 16 / 35 | %45.7 | %30.5 – %61.8 | %54.0 | %34.4 | 0.2426 |
| İY 1.5 Üst | 5 | 12 | 60 | 4 | 23 / 56 | %41.1 | %29.2 – %54.1 | %52.1 | %34.4 | 0.2465 |
| İY 1.5 Üst | 10 | 12 | 120 | 11 | 42 / 109 | %38.5 | %29.9 – %47.9 | %48.9 | %34.4 | 0.2380 |
| İY KG Var | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %30.9 | %16.7 | 0.1749 |
| İY KG Var | 3 | 12 | 36 | 5 | 7 / 31 | %22.6 | %11.4 – %39.8 | %29.6 | %16.7 | 0.1773 |
| İY KG Var | 5 | 12 | 60 | 7 | 11 / 53 | %20.8 | %12.0 – %33.5 | %28.7 | %16.7 | 0.1668 |
| İY KG Var | 10 | 12 | 120 | 13 | 23 / 107 | %21.5 | %14.8 – %30.2 | %26.8 | %16.7 | 0.1687 |
| İki Yarıda KG Var | 1 | 12 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %13.0 | %5.2 | 0.0873 |
| İki Yarıda KG Var | 3 | 12 | 36 | 5 | 4 / 31 | %12.9 | %5.1 – %28.9 | %11.9 | %5.2 | 0.1133 |
| İki Yarıda KG Var | 5 | 12 | 60 | 7 | 5 / 53 | %9.4 | %4.1 – %20.3 | %11.2 | %5.2 | 0.0862 |
| İki Yarıda KG Var | 10 | 12 | 120 | 13 | 7 / 107 | %6.5 | %3.2 – %12.9 | %9.9 | %5.2 | 0.0624 |
| 5.5 Üst | 1 | 12 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %26.1 | %8.6 | 0.2455 |
| 5.5 Üst | 3 | 12 | 36 | 2 | 8 / 34 | %23.5 | %12.4 – %40.0 | %21.8 | %8.6 | 0.1733 |
| 5.5 Üst | 5 | 12 | 60 | 3 | 12 / 57 | %21.1 | %12.5 – %33.3 | %19.4 | %8.6 | 0.1611 |
| 5.5 Üst | 10 | 12 | 120 | 10 | 19 / 110 | %17.3 | %11.3 – %25.4 | %16.4 | %8.6 | 0.1407 |
| İY 1 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %40.5 | %12.5 | 0.2277 |
| İY 1 & İY 1.5 Üst | 3 | 4 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %33.5 | %12.5 | 0.1398 |
| İY 1 & İY 1.5 Üst | 5 | 4 | 20 | 3 | 3 / 17 | %17.6 | %6.2 – %41.0 | %30.3 | %12.5 | 0.1357 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 9 | 6 / 31 | %19.4 | %9.2 – %36.3 | %24.6 | %12.5 | 0.1444 |
| İY X & İY 1.5 Üst | 1 | 4 | 4 | 0 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.4 | %6.2 | 0.0207 |
| İY X & İY 1.5 Üst | 3 | 4 | 12 | 4 | 0 / 8 | %0.0 | %0.0 – %32.4 | %14.0 | %6.2 | 0.0198 |
| İY X & İY 1.5 Üst | 5 | 4 | 20 | 5 | 0 / 15 | %0.0 | %0.0 – %20.4 | %13.7 | %6.2 | 0.0188 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 10 | 1 / 30 | %3.3 | %0.6 – %16.7 | %13.0 | %6.2 | 0.0415 |
| İY 2 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %30.7 | %12.5 | 0.2887 |
| İY 2 & İY 1.5 Üst | 3 | 4 | 12 | 1 | 4 / 11 | %36.4 | %15.2 – %64.6 | %23.0 | %12.5 | 0.2304 |
| İY 2 & İY 1.5 Üst | 5 | 4 | 20 | 2 | 5 / 18 | %27.8 | %12.5 – %50.9 | %19.6 | %12.5 | 0.1855 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 10 | 9 / 30 | %30.0 | %16.7 – %47.9 | %15.9 | %12.5 | 0.2184 |
| İY/MS 1/1 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %67.5 | %27.4 | 0.1969 |
| İY/MS 1/1 | 3 | 12 | 36 | 3 | 22 / 33 | %66.7 | %49.6 – %80.2 | %61.9 | %27.4 | 0.2314 |
| İY/MS 1/1 | 5 | 12 | 60 | 5 | 33 / 55 | %60.0 | %46.8 – %71.9 | %57.2 | %27.4 | 0.2407 |
| İY/MS 1/1 | 10 | 12 | 120 | 10 | 55 / 110 | %50.0 | %40.8 – %59.2 | %49.9 | %27.4 | 0.2315 |
| İY/MS 1/0 | 1 | 12 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %6.3 | %6.6 | 0.1627 |
| İY/MS 1/0 | 3 | 12 | 36 | 6 | 3 / 30 | %10.0 | %3.5 – %25.6 | %6.2 | %6.6 | 0.0914 |
| İY/MS 1/0 | 5 | 12 | 60 | 10 | 6 / 50 | %12.0 | %5.6 – %23.8 | %6.2 | %6.6 | 0.1093 |
| İY/MS 1/0 | 10 | 12 | 120 | 20 | 10 / 100 | %10.0 | %5.5 – %17.4 | %6.1 | %6.6 | 0.0917 |
| İY/MS 1/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.9 | 0.1827 |
| İY/MS 1/2 | 3 | 12 | 36 | 8 | 2 / 28 | %7.1 | %2.0 – %22.6 | %4.5 | %3.9 | 0.0665 |
| İY/MS 1/2 | 5 | 12 | 60 | 11 | 3 / 49 | %6.1 | %2.1 – %16.5 | %4.3 | %3.9 | 0.0574 |
| İY/MS 1/2 | 10 | 12 | 120 | 20 | 4 / 100 | %4.0 | %1.6 – %9.8 | %4.0 | %3.9 | 0.0381 |
| İY/MS 0/1 | 1 | 12 | 12 | 1 | 3 / 11 | %27.3 | %9.7 – %56.6 | %21.6 | %12.0 | 0.2041 |
| İY/MS 0/1 | 3 | 12 | 36 | 4 | 9 / 32 | %28.1 | %15.6 – %45.4 | %20.9 | %12.0 | 0.2078 |
| İY/MS 0/1 | 5 | 12 | 60 | 6 | 11 / 54 | %20.4 | %11.8 – %32.9 | %20.4 | %12.0 | 0.1606 |
| İY/MS 0/1 | 10 | 12 | 120 | 13 | 21 / 107 | %19.6 | %13.2 – %28.1 | %19.4 | %12.0 | 0.1562 |
| İY/MS 0/0 | 1 | 12 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %22.3 | %12.0 | 0.1425 |
| İY/MS 0/0 | 3 | 12 | 36 | 6 | 7 / 30 | %23.3 | %11.8 – %40.9 | %20.8 | %12.0 | 0.1768 |
| İY/MS 0/0 | 5 | 12 | 60 | 12 | 10 / 48 | %20.8 | %11.7 – %34.3 | %19.8 | %12.0 | 0.1611 |
| İY/MS 0/0 | 10 | 12 | 120 | 21 | 18 / 99 | %18.2 | %11.8 – %26.9 | %18.2 | %12.0 | 0.1449 |
| İY/MS 0/2 | 1 | 12 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %22.3 | %9.3 | 0.1538 |
| İY/MS 0/2 | 3 | 12 | 36 | 6 | 6 / 30 | %20.0 | %9.5 – %37.3 | %21.1 | %9.3 | 0.1619 |
| İY/MS 0/2 | 5 | 12 | 60 | 10 | 10 / 50 | %20.0 | %11.2 – %33.0 | %20.3 | %9.3 | 0.1619 |
| İY/MS 0/2 | 10 | 12 | 120 | 23 | 16 / 97 | %16.5 | %10.4 – %25.1 | %18.7 | %9.3 | 0.1370 |
| İY/MS 2/1 | 1 | 12 | 12 | 1 | 0 / 11 | %0.0 | %0.0 – %25.9 | %4.6 | %3.1 | 0.0022 |
| İY/MS 2/1 | 3 | 12 | 36 | 3 | 1 / 33 | %3.0 | %0.5 – %15.3 | %4.5 | %3.1 | 0.0300 |
| İY/MS 2/1 | 5 | 12 | 60 | 7 | 3 / 53 | %5.7 | %1.9 – %15.4 | %4.4 | %3.1 | 0.0539 |
| İY/MS 2/1 | 10 | 12 | 120 | 16 | 4 / 104 | %3.8 | %1.5 – %9.5 | %4.1 | %3.1 | 0.0371 |
| İY/MS 2/0 | 1 | 12 | 12 | 1 | 1 / 11 | %9.1 | %1.6 – %37.7 | %6.1 | %6.2 | 0.0832 |
| İY/MS 2/0 | 3 | 12 | 36 | 6 | 3 / 30 | %10.0 | %3.5 – %25.6 | %6.0 | %6.2 | 0.0914 |
| İY/MS 2/0 | 5 | 12 | 60 | 10 | 5 / 50 | %10.0 | %4.3 – %21.4 | %5.9 | %6.2 | 0.0913 |
| İY/MS 2/0 | 10 | 12 | 120 | 21 | 8 / 99 | %8.1 | %4.2 – %15.1 | %5.8 | %6.2 | 0.0747 |
| İY/MS 2/2 | 1 | 12 | 12 | 0 | 10 / 12 | %83.3 | %55.2 – %95.3 | %62.8 | %19.4 | 0.1483 |
| İY/MS 2/2 | 3 | 12 | 36 | 3 | 22 / 33 | %66.7 | %49.6 – %80.2 | %56.8 | %19.4 | 0.2192 |
| İY/MS 2/2 | 5 | 12 | 60 | 10 | 28 / 50 | %56.0 | %42.3 – %68.8 | %51.5 | %19.4 | 0.2162 |
| İY/MS 2/2 | 10 | 12 | 120 | 20 | 42 / 100 | %42.0 | %32.8 – %51.8 | %41.8 | %19.4 | 0.2052 |

### 2026-12-23 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %87.5 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %87.3 | Tuttu |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %85.5 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %80.5 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %78.0 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %77.4 | Tuttu |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %74.6 | Eksik |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %72.3 | Eksik |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %68.8 | Eksik |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %65.3 | Tutmadı |

</details>

<details><summary>MS X • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %31.0 | Tutmadı |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Tutmadı |
| 3 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %27.7 | Tutmadı |
| 4 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %27.1 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %26.8 | Tuttu |
| 6 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %26.8 | Eksik |
| 7 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %26.7 | Eksik |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %26.3 | Eksik |
| 9 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %26.0 | Eksik |
| 10 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %25.6 | Tuttu |

</details>

<details><summary>MS 2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %62.3 | Tutmadı |
| 2 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %61.3 | Tutmadı |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %50.8 | Eksik |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %45.6 | Eksik |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %42.7 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %25.8 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %23.2 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %22.7 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %21.1 | Tutmadı |

</details>

<details><summary>2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %82.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %75.6 | Eksik |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %70.0 | Tuttu |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %64.2 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %58.5 | Tuttu |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %58.3 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %55.5 | Tuttu |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %52.0 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %51.0 | Eksik |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %50.9 | Eksik |

</details>

<details><summary>KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %64.6 | Tuttu |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %55.7 | Eksik |
| 3 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %55.0 | Tutmadı |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %53.2 | Tuttu |
| 5 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %53.0 | Eksik |
| 6 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %52.9 | Tuttu |
| 7 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %52.3 | Eksik |
| 8 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %51.9 | Tutmadı |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %51.8 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %51.2 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %57.0 | Tuttu |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %51.6 | Tutmadı |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %43.3 | Eksik |
| 4 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %43.0 | Eksik |
| 5 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %42.8 | Tuttu |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %42.1 | Tuttu |
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %42.1 | Eksik |
| 8 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %40.6 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %40.2 | Eksik |
| 10 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %40.0 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %75.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %70.2 | Eksik |
| 3 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %55.3 | Tuttu |
| 4 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %51.8 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %46.0 | Eksik |
| 6 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %44.4 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %39.9 | Tutmadı |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %39.0 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %34.9 | Eksik |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %33.6 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %8.3 | Tuttu |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.3 | Eksik |
| 3 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %6.6 | Eksik |
| 4 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.6 | Tutmadı |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %6.6 | Tutmadı |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %6.4 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %6.1 | Tutmadı |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %6.0 | Eksik |
| 9 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.6 | Tutmadı |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %5.3 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.2 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %31.0 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %16.2 | Tutmadı |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %15.2 | Eksik |
| 5 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %12.6 | Eksik |
| 6 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %12.6 | Tutmadı |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %10.7 | Eksik |
| 8 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.6 | Tutmadı |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %10.1 | Eksik |
| 10 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %9.5 | Tuttu |

</details>

<details><summary>İY 1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %69.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %68.0 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %66.9 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %61.7 | Eksik |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %57.5 | Tutmadı |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %57.3 | Tuttu |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %53.3 | Eksik |
| 8 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %50.7 | Eksik |
| 9 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %50.6 | Eksik |
| 10 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %45.8 | Eksik |

</details>

<details><summary>İY X • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %46.7 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %45.2 | Tuttu |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %44.7 | Tuttu |
| 4 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %43.7 | Tuttu |
| 5 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %43.5 | Eksik |
| 6 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %43.2 | Tuttu |
| 7 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %42.5 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %42.4 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %41.8 | Tutmadı |
| 10 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %41.6 | Eksik |

</details>

<details><summary>İY 2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %45.7 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %41.8 | Tutmadı |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %36.7 | Eksik |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %34.0 | Eksik |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %33.1 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %24.5 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %22.5 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %20.5 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %20.4 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %18.8 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %60.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %53.1 | Eksik |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.5 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %43.6 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %39.5 | Eksik |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %39.4 | Tutmadı |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %37.0 | Eksik |
| 8 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %34.8 | Eksik |
| 9 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %34.6 | Eksik |
| 10 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %33.9 | Eksik |

</details>

<details><summary>İY KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %27.6 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %25.1 | Tutmadı |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %20.5 | Eksik |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.0 | Eksik |
| 5 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.8 | Eksik |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.7 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %19.7 | Eksik |
| 8 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %19.4 | Tutmadı |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %19.0 | Tutmadı |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %18.8 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %10.3 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %7.9 | Tutmadı |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.8 | Eksik |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %5.4 | Eksik |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %5.1 | Eksik |
| 6 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.1 | Eksik |
| 7 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %5.0 | Eksik |
| 8 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %4.9 | Tutmadı |
| 9 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %4.9 | Tutmadı |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %4.8 | Eksik |

</details>

<details><summary>5.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %28.1 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.9 | Eksik |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %14.6 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %11.2 | Tutmadı |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %8.3 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %8.1 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %7.0 | Tutmadı |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.8 | Eksik |
| 9 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.4 | Eksik |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %5.4 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %47.4 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %42.5 | Eksik |
| 3 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %30.7 | Tutmadı |
| 4 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %28.7 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %24.7 | Eksik |
| 6 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %23.9 | Eksik |
| 7 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %20.8 | Eksik |
| 8 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.6 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %17.7 | Eksik |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %17.5 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %13.8 | Tutmadı |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %12.0 | Eksik |
| 3 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %11.5 | Eksik |
| 4 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %11.3 | Tutmadı |
| 5 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %11.2 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %11.1 | Tutmadı |
| 7 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %11.1 | Eksik |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %11.0 | Eksik |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %10.6 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.4 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %24.9 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %15.3 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %7.8 | Tutmadı |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.7 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %6.4 | Tutmadı |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %6.3 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.8 | Eksik |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %5.3 | Eksik |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %5.2 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %66.5 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %65.5 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %63.9 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %57.8 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %53.7 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %53.5 | Tutmadı |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %49.5 | Eksik |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %46.8 | Eksik |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %45.4 | Eksik |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %40.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.0 | Tutmadı |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.9 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %5.7 | Eksik |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.7 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %5.5 | Tuttu |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %5.5 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.5 | Eksik |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %5.4 | Eksik |
| 9 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %5.4 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.3 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %4.8 | Tutmadı |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %3.4 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %3.2 | Eksik |
| 4 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %3.1 | Eksik |
| 5 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %2.7 | Tutmadı |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %2.1 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %2.1 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %1.8 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %1.8 | Tutmadı |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %1.5 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %22.8 | Eksik |
| 2 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %22.1 | Tutmadı |
| 3 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %22.1 | Eksik |
| 4 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %21.9 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %21.1 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %20.1 | Tutmadı |
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.6 | Eksik |
| 8 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %19.0 | Eksik |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %18.9 | Eksik |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %18.5 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %20.5 | Tutmadı |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %18.6 | Tutmadı |
| 3 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %17.4 | Tuttu |
| 4 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %17.3 | Tutmadı |
| 5 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %16.5 | Eksik |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %16.2 | Eksik |
| 7 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %16.2 | Eksik |
| 8 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %16.1 | Tuttu |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %15.9 | Tutmadı |
| 10 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %15.4 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %22.6 | Tutmadı |
| 2 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %17.8 | Eksik |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %17.5 | Tutmadı |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %16.1 | Eksik |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %14.5 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %11.9 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %9.8 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %9.3 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %9.0 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %8.7 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %4.6 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %4.2 | Tutmadı |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %3.9 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %3.8 | Tuttu |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %3.7 | Eksik |
| 6 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %3.6 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %3.6 | Eksik |
| 8 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %3.6 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %3.3 | Eksik |
| 10 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %3.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %5.8 | Tutmadı |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.6 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %5.5 | Eksik |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.5 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %5.3 | Tutmadı |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %5.3 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.2 | Eksik |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %5.2 | Eksik |
| 9 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %5.1 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %39.0 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %37.0 | Tutmadı |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %29.9 | Eksik |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %26.4 | Eksik |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %24.8 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %16.3 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %13.8 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %12.1 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %12.0 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.9 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 2 | 1/1 · 1/1 | 0.0577 · 0.0538 |
| 12 | 2.5 Üst | 3 | 6 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 12 | 2.5 Üst & KG Var | 1 | 2 | 0/1 · 0/1 | 0.2853 · 0.2806 |
| 12 | 2.5 Üst & KG Var | 3 | 6 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 12 | KG Var | 1 | 2 | 0/1 · 0/1 | 0.4120 · 0.4226 |
| 12 | KG Var | 3 | 6 | 1/3 · 1/3 | 0.3156 · 0.3167 |
| 18 | 2.5 Üst | 1 | 3 | 1/2 · 1/2 | 0.1959 · 0.1980 |
| 18 | 2.5 Üst | 3 | 6 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 18 | 2.5 Üst & KG Var | 1 | 3 | 0/2 · 0/2 | 0.2617 · 0.2626 |
| 18 | 2.5 Üst & KG Var | 3 | 6 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 18 | KG Var | 1 | 3 | 1/2 · 1/2 | 0.2831 · 0.2852 |
| 18 | KG Var | 3 | 6 | 1/3 · 1/3 | 0.3156 · 0.3167 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 0 | 0 | 0 | 0 |
| 12 | Gol uzmanı v1 (gölge) | 0 | 0 | 0 | 0 |
| 18 | Kapanış | 0 | 0 | 0 | 0 |
| 18 | Gol uzmanı v1 (gölge) | 0 | 0 | 0 | 0 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | İlk 3 | 1/2 | 3 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 1/2 | 3 | 0 | 1 / 1 | 0 / 0 |
