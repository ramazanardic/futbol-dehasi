# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-25

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 13 | 13 | 3 | 8 / 10 | %80.0 | %49.0 – %94.3 | %89.5 | %42.9 | 0.1674 |
| MS 1 | 3 | 13 | 39 | 3 | 32 / 36 | %88.9 | %74.7 – %95.6 | %84.8 | %42.9 | 0.1023 |
| MS 1 | 5 | 13 | 65 | 4 | 51 / 61 | %83.6 | %72.4 – %90.8 | %80.6 | %42.9 | 0.1331 |
| MS 1 | 10 | 13 | 130 | 13 | 86 / 117 | %73.5 | %64.9 – %80.7 | %73.5 | %42.9 | 0.1597 |
| MS X | 1 | 13 | 13 | 3 | 6 / 10 | %60.0 | %31.3 – %83.2 | %34.5 | %24.3 | 0.2996 |
| MS X | 3 | 13 | 39 | 4 | 15 / 35 | %42.9 | %28.0 – %59.1 | %33.2 | %24.3 | 0.2532 |
| MS X | 5 | 13 | 65 | 8 | 18 / 57 | %31.6 | %21.0 – %44.5 | %32.6 | %24.3 | 0.2129 |
| MS X | 10 | 13 | 130 | 16 | 35 / 114 | %30.7 | %23.0 – %39.7 | %31.0 | %24.3 | 0.2097 |
| MS 2 | 1 | 13 | 13 | 2 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.8 | 0.0151 |
| MS 2 | 3 | 13 | 39 | 4 | 31 / 35 | %88.6 | %74.0 – %95.5 | %81.3 | %32.8 | 0.1043 |
| MS 2 | 5 | 13 | 65 | 4 | 47 / 61 | %77.0 | %65.1 – %85.8 | %75.2 | %32.8 | 0.1519 |
| MS 2 | 10 | 13 | 130 | 11 | 75 / 119 | %63.0 | %54.1 – %71.2 | %65.8 | %32.8 | 0.1928 |
| 2.5 Üst | 1 | 13 | 13 | 0 | 9 / 13 | %69.2 | %42.4 – %87.3 | %78.2 | %54.3 | 0.2184 |
| 2.5 Üst | 3 | 13 | 39 | 1 | 27 / 38 | %71.1 | %55.2 – %83.0 | %74.8 | %54.3 | 0.2070 |
| 2.5 Üst | 5 | 13 | 65 | 2 | 44 / 63 | %69.8 | %57.6 – %79.8 | %72.4 | %54.3 | 0.2111 |
| 2.5 Üst | 10 | 12 | 120 | 5 | 76 / 115 | %66.1 | %57.0 – %74.1 | %69.1 | %54.4 | 0.2169 |
| KG Var | 1 | 13 | 13 | 0 | 9 / 13 | %69.2 | %42.4 – %87.3 | %66.4 | %55.6 | 0.2315 |
| KG Var | 3 | 13 | 39 | 2 | 23 / 37 | %62.2 | %46.1 – %75.9 | %65.2 | %55.6 | 0.2392 |
| KG Var | 5 | 13 | 65 | 3 | 39 / 62 | %62.9 | %50.5 – %73.8 | %64.3 | %55.6 | 0.2379 |
| KG Var | 10 | 12 | 120 | 9 | 67 / 111 | %60.4 | %51.1 – %69.0 | %62.5 | %55.7 | 0.2382 |
| 2.5 Üst & KG Var | 1 | 13 | 13 | 0 | 10 / 13 | %76.9 | %49.7 – %91.8 | %57.4 | %43.4 | 0.2409 |
| 2.5 Üst & KG Var | 3 | 13 | 39 | 2 | 23 / 37 | %62.2 | %46.1 – %75.9 | %56.2 | %43.4 | 0.2537 |
| 2.5 Üst & KG Var | 5 | 13 | 65 | 4 | 35 / 61 | %57.4 | %44.9 – %69.0 | %55.0 | %43.4 | 0.2433 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 7 | 60 / 113 | %53.1 | %43.9 – %62.0 | %52.7 | %43.5 | 0.2527 |
| MS 1 & 2.5 Üst | 1 | 13 | 13 | 0 | 9 / 13 | %69.2 | %42.4 – %87.3 | %68.8 | %26.1 | 0.2176 |
| MS 1 & 2.5 Üst | 3 | 13 | 39 | 2 | 21 / 37 | %56.8 | %40.9 – %71.3 | %61.2 | %26.1 | 0.2375 |
| MS 1 & 2.5 Üst | 5 | 13 | 65 | 4 | 31 / 61 | %50.8 | %38.6 – %62.9 | %56.4 | %26.1 | 0.2279 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 5 | 50 / 115 | %43.5 | %34.8 – %52.6 | %49.7 | %26.2 | 0.2185 |
| MS X & 2.5 Üst | 1 | 13 | 13 | 0 | 2 / 13 | %15.4 | %4.3 – %42.2 | %10.1 | %8.0 | 0.1328 |
| MS X & 2.5 Üst | 3 | 13 | 39 | 3 | 2 / 36 | %5.6 | %1.5 – %18.1 | %9.8 | %8.0 | 0.0540 |
| MS X & 2.5 Üst | 5 | 13 | 65 | 3 | 7 / 62 | %11.3 | %5.6 – %21.5 | %9.4 | %8.0 | 0.0987 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 8 | 12 / 112 | %10.7 | %6.2 – %17.8 | %8.9 | %7.9 | 0.0959 |
| MS 2 & 2.5 Üst | 1 | 13 | 13 | 0 | 10 / 13 | %76.9 | %49.7 – %91.8 | %61.3 | %20.3 | 0.1768 |
| MS 2 & 2.5 Üst | 3 | 13 | 39 | 2 | 23 / 37 | %62.2 | %46.1 – %75.9 | %54.9 | %20.3 | 0.2279 |
| MS 2 & 2.5 Üst | 5 | 13 | 65 | 2 | 34 / 63 | %54.0 | %41.8 – %65.7 | %49.0 | %20.3 | 0.2248 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 4 | 48 / 116 | %41.4 | %32.8 – %50.5 | %42.3 | %20.3 | 0.2138 |
| İY 1 | 1 | 13 | 13 | 3 | 7 / 10 | %70.0 | %39.7 – %89.2 | %71.1 | %34.8 | 0.2178 |
| İY 1 | 3 | 13 | 39 | 3 | 26 / 36 | %72.2 | %56.0 – %84.2 | %65.4 | %34.8 | 0.2201 |
| İY 1 | 5 | 13 | 65 | 5 | 43 / 60 | %71.7 | %59.2 – %81.5 | %61.5 | %34.8 | 0.2177 |
| İY 1 | 10 | 13 | 130 | 14 | 68 / 116 | %58.6 | %49.5 – %67.2 | %55.8 | %34.8 | 0.2224 |
| İY X | 1 | 13 | 13 | 0 | 9 / 13 | %69.2 | %42.4 – %87.3 | %50.0 | %36.9 | 0.2335 |
| İY X | 3 | 13 | 39 | 5 | 22 / 34 | %64.7 | %47.9 – %78.5 | %48.9 | %36.9 | 0.2450 |
| İY X | 5 | 13 | 65 | 11 | 31 / 54 | %57.4 | %44.2 – %69.7 | %48.0 | %36.9 | 0.2405 |
| İY X | 10 | 13 | 130 | 22 | 55 / 108 | %50.9 | %41.6 – %60.2 | %46.4 | %36.9 | 0.2437 |
| İY 2 | 1 | 13 | 13 | 2 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %28.3 | 0.1955 |
| İY 2 | 3 | 13 | 39 | 4 | 23 / 35 | %65.7 | %49.2 – %79.2 | %61.3 | %28.3 | 0.2095 |
| İY 2 | 5 | 13 | 65 | 4 | 36 / 61 | %59.0 | %46.5 – %70.5 | %55.8 | %28.3 | 0.2188 |
| İY 2 | 10 | 13 | 130 | 12 | 61 / 118 | %51.7 | %42.8 – %60.5 | %48.6 | %28.3 | 0.2253 |
| İY 1.5 Üst | 1 | 13 | 13 | 0 | 8 / 13 | %61.5 | %35.5 – %82.3 | %55.7 | %37.4 | 0.2692 |
| İY 1.5 Üst | 3 | 13 | 39 | 2 | 20 / 37 | %54.1 | %38.4 – %69.0 | %52.4 | %37.4 | 0.2570 |
| İY 1.5 Üst | 5 | 13 | 65 | 4 | 29 / 61 | %47.5 | %35.5 – %59.8 | %50.1 | %37.4 | 0.2557 |
| İY 1.5 Üst | 10 | 12 | 120 | 7 | 51 / 113 | %45.1 | %36.3 – %54.3 | %47.4 | %37.3 | 0.2518 |
| İY KG Var | 1 | 13 | 13 | 2 | 3 / 11 | %27.3 | %9.7 – %56.6 | %28.1 | %21.1 | 0.2161 |
| İY KG Var | 3 | 13 | 39 | 5 | 10 / 34 | %29.4 | %16.8 – %46.2 | %27.5 | %21.1 | 0.2246 |
| İY KG Var | 5 | 13 | 65 | 7 | 16 / 58 | %27.6 | %17.8 – %40.2 | %26.8 | %21.1 | 0.2058 |
| İY KG Var | 10 | 12 | 120 | 12 | 27 / 108 | %25.0 | %17.8 – %33.9 | %25.6 | %21.0 | 0.1922 |
| İki Yarıda KG Var | 1 | 13 | 13 | 2 | 1 / 11 | %9.1 | %1.6 – %37.7 | %10.9 | %6.0 | 0.0891 |
| İki Yarıda KG Var | 3 | 13 | 39 | 5 | 3 / 34 | %8.8 | %3.0 – %23.0 | %10.4 | %6.0 | 0.0841 |
| İki Yarıda KG Var | 5 | 13 | 65 | 7 | 6 / 58 | %10.3 | %4.8 – %20.8 | %10.0 | %6.0 | 0.0942 |
| İki Yarıda KG Var | 10 | 12 | 120 | 12 | 8 / 108 | %7.4 | %3.8 – %13.9 | %9.1 | %5.9 | 0.0696 |
| 5.5 Üst | 1 | 13 | 13 | 0 | 2 / 13 | %15.4 | %4.3 – %42.2 | %23.5 | %8.2 | 0.1405 |
| 5.5 Üst | 3 | 13 | 39 | 1 | 10 / 38 | %26.3 | %15.0 – %42.0 | %20.2 | %8.2 | 0.1984 |
| 5.5 Üst | 5 | 13 | 65 | 2 | 11 / 63 | %17.5 | %10.0 – %28.6 | %18.1 | %8.2 | 0.1398 |
| 5.5 Üst | 10 | 12 | 120 | 5 | 19 / 115 | %16.5 | %10.8 – %24.4 | %15.5 | %8.3 | 0.1335 |
| İY 1 & İY 1.5 Üst | 1 | 6 | 6 | 0 | 3 / 6 | %50.0 | %18.8 – %81.2 | %38.0 | %12.0 | 0.2431 |
| İY 1 & İY 1.5 Üst | 3 | 6 | 18 | 2 | 4 / 16 | %25.0 | %10.2 – %49.5 | %31.9 | %12.0 | 0.1665 |
| İY 1 & İY 1.5 Üst | 5 | 6 | 30 | 3 | 4 / 27 | %14.8 | %5.9 – %32.5 | %27.6 | %12.0 | 0.1202 |
| İY 1 & İY 1.5 Üst | 10 | 5 | 50 | 5 | 7 / 45 | %15.6 | %7.7 – %28.8 | %23.7 | %11.6 | 0.1303 |
| İY X & İY 1.5 Üst | 1 | 6 | 6 | 0 | 1 / 6 | %16.7 | %3.0 – %56.4 | %13.9 | %10.3 | 0.1414 |
| İY X & İY 1.5 Üst | 3 | 6 | 18 | 2 | 2 / 16 | %12.5 | %3.5 – %36.0 | %13.5 | %10.3 | 0.1101 |
| İY X & İY 1.5 Üst | 5 | 6 | 30 | 3 | 4 / 27 | %14.8 | %5.9 – %32.5 | %13.3 | %10.3 | 0.1275 |
| İY X & İY 1.5 Üst | 10 | 5 | 50 | 4 | 5 / 46 | %10.9 | %4.7 – %23.0 | %12.9 | %9.9 | 0.0985 |
| İY 2 & İY 1.5 Üst | 1 | 6 | 6 | 0 | 3 / 6 | %50.0 | %18.8 – %81.2 | %30.8 | %12.0 | 0.3066 |
| İY 2 & İY 1.5 Üst | 3 | 6 | 18 | 2 | 6 / 16 | %37.5 | %18.5 – %61.4 | %26.6 | %12.0 | 0.2371 |
| İY 2 & İY 1.5 Üst | 5 | 6 | 30 | 2 | 9 / 28 | %32.1 | %17.9 – %50.7 | %22.5 | %12.0 | 0.2055 |
| İY 2 & İY 1.5 Üst | 10 | 5 | 50 | 3 | 13 / 47 | %27.7 | %16.9 – %41.8 | %19.5 | %12.2 | 0.1941 |
| İY/MS 1/1 | 1 | 13 | 13 | 3 | 7 / 10 | %70.0 | %39.7 – %89.2 | %69.0 | %25.4 | 0.2190 |
| İY/MS 1/1 | 3 | 13 | 39 | 3 | 26 / 36 | %72.2 | %56.0 – %84.2 | %62.5 | %25.4 | 0.2276 |
| İY/MS 1/1 | 5 | 13 | 65 | 4 | 40 / 61 | %65.6 | %53.0 – %76.3 | %57.9 | %25.4 | 0.2324 |
| İY/MS 1/1 | 10 | 13 | 130 | 14 | 61 / 116 | %52.6 | %43.6 – %61.4 | %51.2 | %25.4 | 0.2230 |
| İY/MS 1/0 | 1 | 13 | 13 | 2 | 2 / 11 | %18.2 | %5.1 – %47.7 | %6.3 | %6.1 | 0.1625 |
| İY/MS 1/0 | 3 | 13 | 39 | 6 | 2 / 33 | %6.1 | %1.7 – %19.6 | %6.3 | %6.1 | 0.0568 |
| İY/MS 1/0 | 5 | 13 | 65 | 8 | 2 / 57 | %3.5 | %1.0 – %11.9 | %6.2 | %6.1 | 0.0344 |
| İY/MS 1/0 | 10 | 13 | 130 | 18 | 6 / 112 | %5.4 | %2.5 – %11.2 | %6.1 | %6.1 | 0.0507 |
| İY/MS 1/2 | 1 | 13 | 13 | 2 | 2 / 11 | %18.2 | %5.1 – %47.7 | %4.6 | %3.3 | 0.1679 |
| İY/MS 1/2 | 3 | 13 | 39 | 5 | 2 / 34 | %5.9 | %1.6 – %19.1 | %4.4 | %3.3 | 0.0556 |
| İY/MS 1/2 | 5 | 13 | 65 | 7 | 4 / 58 | %6.9 | %2.7 – %16.4 | %4.2 | %3.3 | 0.0648 |
| İY/MS 1/2 | 10 | 13 | 130 | 13 | 4 / 117 | %3.4 | %1.3 – %8.5 | %3.9 | %3.3 | 0.0328 |
| İY/MS 0/1 | 1 | 13 | 13 | 2 | 0 / 11 | %0.0 | %0.0 – %25.9 | %21.9 | %15.0 | 0.0483 |
| İY/MS 0/1 | 3 | 13 | 39 | 3 | 6 / 36 | %16.7 | %7.9 – %31.9 | %21.1 | %15.0 | 0.1420 |
| İY/MS 0/1 | 5 | 13 | 65 | 7 | 12 / 58 | %20.7 | %12.3 – %32.8 | %20.5 | %15.0 | 0.1658 |
| İY/MS 0/1 | 10 | 13 | 130 | 14 | 20 / 116 | %17.2 | %11.4 – %25.1 | %19.5 | %15.0 | 0.1433 |
| İY/MS 0/0 | 1 | 13 | 13 | 0 | 5 / 13 | %38.5 | %17.7 – %64.5 | %23.1 | %12.5 | 0.2510 |
| İY/MS 0/0 | 3 | 13 | 39 | 6 | 9 / 33 | %27.3 | %15.1 – %44.2 | %22.1 | %12.5 | 0.1964 |
| İY/MS 0/0 | 5 | 13 | 65 | 11 | 11 / 54 | %20.4 | %11.8 – %32.9 | %21.4 | %12.5 | 0.1583 |
| İY/MS 0/0 | 10 | 13 | 130 | 21 | 21 / 109 | %19.3 | %13.0 – %27.7 | %19.8 | %12.5 | 0.1530 |
| İY/MS 0/2 | 1 | 13 | 13 | 1 | 1 / 12 | %8.3 | %1.5 – %35.4 | %22.6 | %9.4 | 0.0968 |
| İY/MS 0/2 | 3 | 13 | 39 | 5 | 8 / 34 | %23.5 | %12.4 – %40.0 | %21.5 | %9.4 | 0.1820 |
| İY/MS 0/2 | 5 | 13 | 65 | 6 | 13 / 59 | %22.0 | %13.4 – %34.1 | %20.7 | %9.4 | 0.1737 |
| İY/MS 0/2 | 10 | 13 | 130 | 14 | 25 / 116 | %21.6 | %15.0 – %29.9 | %19.5 | %9.4 | 0.1699 |
| İY/MS 2/1 | 1 | 13 | 13 | 2 | 0 / 11 | %0.0 | %0.0 – %25.9 | %4.5 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 13 | 39 | 8 | 0 / 31 | %0.0 | %0.0 – %11.0 | %4.4 | %2.6 | 0.0019 |
| İY/MS 2/1 | 5 | 13 | 65 | 10 | 0 / 55 | %0.0 | %0.0 – %6.5 | %4.2 | %2.6 | 0.0018 |
| İY/MS 2/1 | 10 | 13 | 130 | 16 | 5 / 114 | %4.4 | %1.9 – %9.9 | %4.0 | %2.6 | 0.0421 |
| İY/MS 2/0 | 1 | 13 | 13 | 2 | 0 / 11 | %0.0 | %0.0 – %25.9 | %6.1 | %5.9 | 0.0037 |
| İY/MS 2/0 | 3 | 13 | 39 | 6 | 3 / 33 | %9.1 | %3.1 – %23.6 | %6.0 | %5.9 | 0.0834 |
| İY/MS 2/0 | 5 | 13 | 65 | 7 | 3 / 58 | %5.2 | %1.8 – %14.1 | %6.0 | %5.9 | 0.0489 |
| İY/MS 2/0 | 10 | 13 | 130 | 18 | 7 / 112 | %6.2 | %3.1 – %12.3 | %5.9 | %5.9 | 0.0586 |
| İY/MS 2/2 | 1 | 13 | 13 | 2 | 8 / 11 | %72.7 | %43.4 – %90.3 | %67.6 | %19.9 | 0.1963 |
| İY/MS 2/2 | 3 | 13 | 39 | 4 | 21 / 35 | %60.0 | %43.6 – %74.4 | %58.0 | %19.9 | 0.2188 |
| İY/MS 2/2 | 5 | 13 | 65 | 4 | 32 / 61 | %52.5 | %40.2 – %64.5 | %51.7 | %19.9 | 0.2201 |
| İY/MS 2/2 | 10 | 13 | 130 | 13 | 50 / 117 | %42.7 | %34.1 – %51.8 | %43.3 | %19.9 | 0.2148 |

### 2026-12-25 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %81.1 | Tuttu |
| 2 | 202612251215-cong-an-ha-noi-bac-ninh-fc | 25.12 06.26 | 15.15 | %73.8 | Tuttu |
| 3 | 202612251200-maccabi-netanya-hapoel-kfar-saba | 25.12 09.53 | 15.00 | %71.5 | Tuttu |
| 4 | 202612251300-stade-tunisien-js-omrane | 25.12 06.26 | 16.00 | %66.9 | Tuttu |
| 5 | 202612251200-chainat-hornbill-police-tero-f-c | 25.12 10.53 | 15.00 | %57.4 | Tuttu |
| 6 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %53.4 | Tutmadı |
| 7 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %46.8 | Eksik |
| 8 | 202612251200-hapoel-kfar-shelem-hapoel-afula | 25.12 09.37 | 15.00 | %44.5 | Tutmadı |
| 9 | 202612251250-al-arabi-umm-al-quwain-forte-virtus-fc | 25.12 08.37 | 15.50 | %44.2 | Eksik |
| 10 | 202612251230-proxy-work-club-el-dakhleya-sc | 25.12 06.26 | 15.30 | %40.4 | Tutmadı |

</details>

<details><summary>MS X • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251300-club-athletic-bizertin-sa-sakiet-eddaier | 25.12 08.37 | 16.00 | %36.2 | Tuttu |
| 2 | 202612251230-el-seka-elhadeed-pharco-fc | 25.12 06.26 | 15.30 | %35.8 | Tutmadı |
| 3 | 202612251230-proxy-work-club-el-dakhleya-sc | 25.12 06.26 | 15.30 | %33.8 | Tuttu |
| 4 | 202612251400-al-ramtha-al-wehdat | 25.12 09.37 | 17.00 | %32.2 | Tuttu |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %32.0 | Eksik |
| 6 | 202612251230-delta-united-el-mansoura | 25.12 06.26 | 15.30 | %29.6 | Eksik |
| 7 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %27.0 | Tutmadı |
| 8 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %26.4 | Tutmadı |
| 9 | 202612251250-al-arabi-umm-al-quwain-forte-virtus-fc | 25.12 08.37 | 15.50 | %26.2 | Eksik |
| 10 | 202612251230-dayrout-tersana-sc | 25.12 06.26 | 15.30 | %25.9 | Tutmadı |

</details>

<details><summary>MS 2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251000-fk-zaqatala-sahdag | 25.12 07.36 | 13.00 | %84.0 | Eksik |
| 2 | 202612251200-ironi-modiin-hapoel-ramat-gan | 25.12 07.36 | 15.00 | %64.9 | Tuttu |
| 3 | 202612251230-dayrout-tersana-sc | 25.12 06.26 | 15.30 | %64.2 | Tuttu |
| 4 | 202612251200-fc-kafr-qasim-maccabi-petah-tikva | 25.12 08.37 | 15.00 | %59.5 | Tuttu |
| 5 | 202612251200-msk-kiryat-yam-hapoel-ironi-kiryat-shmona | 25.12 11.53 | 15.00 | %56.2 | Tutmadı |
| 6 | 202612251200-hapoel-ironi-rishon-lezion-hapoel-petah-tikva | 25.12 09.37 | 15.00 | %54.5 | Eksik |
| 7 | 202612251230-delta-united-el-mansoura | 25.12 06.26 | 15.30 | %50.5 | Eksik |
| 8 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %42.8 | Tutmadı |
| 9 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %42.5 | Tutmadı |
| 10 | 202612251400-al-ramtha-al-wehdat | 25.12 09.37 | 17.00 | %42.4 | Tutmadı |

</details>

<details><summary>2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %67.0 | Tutmadı |
| 2 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %58.8 | Tuttu |
| 3 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %57.0 | Eksik |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %47.2 | Tutmadı |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %40.1 | Eksik |

</details>

<details><summary>KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %61.4 | Tuttu |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %59.2 | Eksik |
| 3 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %50.6 | Tutmadı |
| 4 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %49.5 | Eksik |
| 5 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %48.0 | Tutmadı |

</details>

<details><summary>2.5 Üst &amp; KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %50.1 | Tuttu |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %48.1 | Eksik |
| 3 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %42.1 | Tutmadı |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %37.9 | Tutmadı |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %34.1 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %59.4 | Tutmadı |
| 2 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %30.7 | Tutmadı |
| 3 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %30.6 | Eksik |
| 4 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %21.2 | Tutmadı |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %17.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %8.9 | Tuttu |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %8.0 | Eksik |
| 3 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %6.0 | Eksik |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %5.9 | Tutmadı |
| 5 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %3.6 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %28.6 | Tutmadı |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %18.4 | Eksik |
| 3 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %17.1 | Eksik |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %10.6 | Tutmadı |
| 5 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %3.9 | Tutmadı |

</details>

<details><summary>İY 1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %60.6 | Tuttu |
| 2 | 202612251215-cong-an-ha-noi-bac-ninh-fc | 25.12 06.26 | 15.15 | %54.6 | Tuttu |
| 3 | 202612251200-maccabi-netanya-hapoel-kfar-saba | 25.12 09.53 | 15.00 | %53.2 | Tuttu |
| 4 | 202612251300-stade-tunisien-js-omrane | 25.12 06.26 | 16.00 | %46.5 | Tuttu |
| 5 | 202612251200-chainat-hornbill-police-tero-f-c | 25.12 10.53 | 15.00 | %41.7 | Tutmadı |
| 6 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %39.3 | Tutmadı |
| 7 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %36.4 | Eksik |
| 8 | 202612251200-hapoel-kfar-shelem-hapoel-afula | 25.12 09.37 | 15.00 | %34.9 | Tutmadı |
| 9 | 202612251250-al-arabi-umm-al-quwain-forte-virtus-fc | 25.12 08.37 | 15.50 | %34.6 | Eksik |
| 10 | 202612251500-manama-club-al-najma | 25.12 10.53 | 18.00 | %31.0 | Tuttu |

</details>

<details><summary>İY X • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251300-club-athletic-bizertin-sa-sakiet-eddaier | 25.12 08.37 | 16.00 | %50.9 | Tuttu |
| 2 | 202612251230-el-seka-elhadeed-pharco-fc | 25.12 06.26 | 15.30 | %50.9 | Tuttu |
| 3 | 202612251230-proxy-work-club-el-dakhleya-sc | 25.12 06.26 | 15.30 | %48.8 | Tutmadı |
| 4 | 202612251400-al-ramtha-al-wehdat | 25.12 09.37 | 17.00 | %47.6 | Tuttu |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %46.6 | Eksik |
| 6 | 202612251230-delta-united-el-mansoura | 25.12 06.26 | 15.30 | %46.6 | Eksik |
| 7 | 202612251230-dayrout-tersana-sc | 25.12 06.26 | 15.30 | %46.0 | Tutmadı |
| 8 | 202612251300-stade-tunisien-js-omrane | 25.12 06.26 | 16.00 | %43.2 | Tutmadı |
| 9 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %42.2 | Tutmadı |
| 10 | 202612251200-chainat-hornbill-police-tero-f-c | 25.12 10.53 | 15.00 | %41.3 | Tuttu |

</details>

<details><summary>İY 2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251000-fk-zaqatala-sahdag | 25.12 07.36 | 13.00 | %63.3 | Eksik |
| 2 | 202612251200-ironi-modiin-hapoel-ramat-gan | 25.12 07.36 | 15.00 | %46.1 | Tutmadı |
| 3 | 202612251230-dayrout-tersana-sc | 25.12 06.26 | 15.30 | %42.6 | Tuttu |
| 4 | 202612251200-fc-kafr-qasim-maccabi-petah-tikva | 25.12 08.37 | 15.00 | %42.2 | Tuttu |
| 5 | 202612251200-msk-kiryat-yam-hapoel-ironi-kiryat-shmona | 25.12 11.53 | 15.00 | %40.3 | Tutmadı |
| 6 | 202612251200-hapoel-ironi-rishon-lezion-hapoel-petah-tikva | 25.12 09.37 | 15.00 | %38.9 | Eksik |
| 7 | 202612251230-delta-united-el-mansoura | 25.12 06.26 | 15.30 | %35.0 | Eksik |
| 8 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %33.2 | Tutmadı |
| 9 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %32.6 | Tutmadı |
| 10 | 202612251500-manama-club-al-najma | 25.12 10.53 | 18.00 | %30.6 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %45.9 | Tuttu |
| 2 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %39.2 | Tuttu |
| 3 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %37.9 | Eksik |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %31.4 | Tutmadı |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %26.9 | Eksik |

</details>

<details><summary>İY KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %24.0 | Tuttu |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %22.8 | Eksik |
| 3 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %19.3 | Tutmadı |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %17.8 | Tutmadı |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %16.4 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %8.0 | Tuttu |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %7.2 | Eksik |
| 3 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %4.8 | Tutmadı |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %4.4 | Tutmadı |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %3.7 | Eksik |

</details>

<details><summary>5.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %12.9 | Tutmadı |
| 2 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %8.3 | Tutmadı |
| 3 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %7.6 | Eksik |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %4.3 | Tutmadı |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %2.8 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %33.8 | Tuttu |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %15.7 | Eksik |
| 3 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %15.3 | Tutmadı |
| 4 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %11.3 | Tutmadı |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %8.3 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %13.4 | Tuttu |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %12.8 | Eksik |
| 3 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %10.7 | Tutmadı |
| 4 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %10.6 | Eksik |
| 5 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %9.3 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %14.5 | Tutmadı |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %9.4 | Eksik |
| 3 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %8.0 | Eksik |
| 4 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %5.4 | Tutmadı |
| 5 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %2.8 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %57.2 | Tuttu |
| 2 | 202612251215-cong-an-ha-noi-bac-ninh-fc | 25.12 06.26 | 15.15 | %50.0 | Tuttu |
| 3 | 202612251200-maccabi-netanya-hapoel-kfar-saba | 25.12 09.53 | 15.00 | %48.1 | Tuttu |
| 4 | 202612251300-stade-tunisien-js-omrane | 25.12 06.26 | 16.00 | %42.1 | Tuttu |
| 5 | 202612251200-chainat-hornbill-police-tero-f-c | 25.12 10.53 | 15.00 | %35.4 | Tutmadı |
| 6 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %32.5 | Tutmadı |
| 7 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %28.3 | Eksik |
| 8 | 202612251200-hapoel-kfar-shelem-hapoel-afula | 25.12 09.37 | 15.00 | %26.6 | Tutmadı |
| 9 | 202612251250-al-arabi-umm-al-quwain-forte-virtus-fc | 25.12 08.37 | 15.50 | %26.3 | Eksik |
| 10 | 202612251230-proxy-work-club-el-dakhleya-sc | 25.12 06.26 | 15.30 | %22.9 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251500-manama-club-al-najma | 25.12 10.53 | 18.00 | %6.1 | Tutmadı |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %6.0 | Eksik |
| 3 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %6.0 | Tutmadı |
| 4 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %5.9 | Tutmadı |
| 5 | 202612251300-club-athletic-bizertin-sa-sakiet-eddaier | 25.12 08.37 | 16.00 | %5.9 | Tutmadı |
| 6 | 202612251230-el-seka-elhadeed-pharco-fc | 25.12 06.26 | 15.30 | %5.8 | Tutmadı |
| 7 | 202612251250-al-arabi-umm-al-quwain-forte-virtus-fc | 25.12 08.37 | 15.50 | %5.8 | Eksik |
| 8 | 202612251230-proxy-work-club-el-dakhleya-sc | 25.12 06.26 | 15.30 | %5.8 | Tutmadı |
| 9 | 202612251200-hapoel-kfar-shelem-hapoel-afula | 25.12 09.37 | 15.00 | %5.8 | Tutmadı |
| 10 | 202612251400-al-ramtha-al-wehdat | 25.12 09.37 | 17.00 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251200-ironi-modiin-hapoel-ramat-gan | 25.12 07.36 | 15.00 | %3.8 | Tutmadı |
| 2 | 202612251200-msk-kiryat-yam-hapoel-ironi-kiryat-shmona | 25.12 11.53 | 15.00 | %3.6 | Tutmadı |
| 3 | 202612251000-fk-zaqatala-sahdag | 25.12 07.36 | 13.00 | %3.6 | Eksik |
| 4 | 202612251200-fc-kafr-qasim-maccabi-petah-tikva | 25.12 08.37 | 15.00 | %3.6 | Tutmadı |
| 5 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %3.4 | Tutmadı |
| 6 | 202612251200-hapoel-ironi-rishon-lezion-hapoel-petah-tikva | 25.12 09.37 | 15.00 | %3.4 | Eksik |
| 7 | 202612251500-manama-club-al-najma | 25.12 10.53 | 18.00 | %3.2 | Tutmadı |
| 8 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %3.1 | Tutmadı |
| 9 | 202612251230-delta-united-el-mansoura | 25.12 06.26 | 15.30 | %2.6 | Eksik |
| 10 | 202612251200-hapoel-kfar-shelem-hapoel-afula | 25.12 09.37 | 15.00 | %2.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251300-stade-tunisien-js-omrane | 25.12 06.26 | 16.00 | %22.3 | Tutmadı |
| 2 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %20.1 | Tutmadı |
| 3 | 202612251215-cong-an-ha-noi-bac-ninh-fc | 25.12 06.26 | 15.15 | %20.0 | Tutmadı |
| 4 | 202612251200-maccabi-netanya-hapoel-kfar-saba | 25.12 09.53 | 15.00 | %19.1 | Tutmadı |
| 5 | 202612251200-chainat-hornbill-police-tero-f-c | 25.12 10.53 | 15.00 | %18.9 | Tuttu |
| 6 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %17.9 | Tutmadı |
| 7 | 202612251230-proxy-work-club-el-dakhleya-sc | 25.12 06.26 | 15.30 | %15.4 | Tutmadı |
| 8 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %15.1 | Eksik |
| 9 | 202612251250-al-arabi-umm-al-quwain-forte-virtus-fc | 25.12 08.37 | 15.50 | %14.7 | Eksik |
| 10 | 202612251300-club-athletic-bizertin-sa-sakiet-eddaier | 25.12 08.37 | 16.00 | %14.7 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251300-club-athletic-bizertin-sa-sakiet-eddaier | 25.12 08.37 | 16.00 | %24.7 | Tuttu |
| 2 | 202612251230-el-seka-elhadeed-pharco-fc | 25.12 06.26 | 15.30 | %24.4 | Tutmadı |
| 3 | 202612251230-proxy-work-club-el-dakhleya-sc | 25.12 06.26 | 15.30 | %22.4 | Tutmadı |
| 4 | 202612251400-al-ramtha-al-wehdat | 25.12 09.37 | 17.00 | %20.8 | Tuttu |
| 5 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %20.2 | Eksik |
| 6 | 202612251230-delta-united-el-mansoura | 25.12 06.26 | 15.30 | %19.3 | Eksik |
| 7 | 202612251230-dayrout-tersana-sc | 25.12 06.26 | 15.30 | %18.2 | Tutmadı |
| 8 | 202612251300-stade-tunisien-js-omrane | 25.12 06.26 | 16.00 | %16.8 | Tutmadı |
| 9 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %16.1 | Tutmadı |
| 10 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %15.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251230-dayrout-tersana-sc | 25.12 06.26 | 15.30 | %23.4 | Tutmadı |
| 2 | 202612251200-ironi-modiin-hapoel-ramat-gan | 25.12 07.36 | 15.00 | %20.4 | Tuttu |
| 3 | 202612251000-fk-zaqatala-sahdag | 25.12 07.36 | 13.00 | %20.0 | Eksik |
| 4 | 202612251200-fc-kafr-qasim-maccabi-petah-tikva | 25.12 08.37 | 15.00 | %19.8 | Tutmadı |
| 5 | 202612251230-delta-united-el-mansoura | 25.12 06.26 | 15.30 | %19.1 | Eksik |
| 6 | 202612251200-msk-kiryat-yam-hapoel-ironi-kiryat-shmona | 25.12 11.53 | 15.00 | %18.8 | Tutmadı |
| 7 | 202612251200-hapoel-ironi-rishon-lezion-hapoel-petah-tikva | 25.12 09.37 | 15.00 | %18.7 | Eksik |
| 8 | 202612251400-al-ramtha-al-wehdat | 25.12 09.37 | 17.00 | %16.6 | Tutmadı |
| 9 | 202612251230-el-seka-elhadeed-pharco-fc | 25.12 06.26 | 15.30 | %15.8 | Tuttu |
| 10 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %15.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251200-maccabi-netanya-hapoel-kfar-saba | 25.12 09.53 | 15.00 | %4.3 | Tutmadı |
| 2 | 202612251215-cong-an-ha-noi-bac-ninh-fc | 25.12 06.26 | 15.15 | %3.9 | Tutmadı |
| 3 | 202612251250-al-jazira-al-dhafra-ssc | 25.12 06.26 | 15.50 | %3.8 | Tutmadı |
| 4 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %3.4 | Eksik |
| 5 | 202612251200-hapoel-kfar-shelem-hapoel-afula | 25.12 09.37 | 15.00 | %3.2 | Tutmadı |
| 6 | 202612251200-chainat-hornbill-police-tero-f-c | 25.12 10.53 | 15.00 | %3.2 | Tutmadı |
| 7 | 202612251250-al-arabi-umm-al-quwain-forte-virtus-fc | 25.12 08.37 | 15.50 | %3.1 | Eksik |
| 8 | 202612251500-al-ittifaq-maqaba-aali-club | 25.12 10.53 | 18.00 | %3.1 | Tutmadı |
| 9 | 202612251500-manama-club-al-najma | 25.12 10.53 | 18.00 | %3.0 | Tutmadı |
| 10 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %2.7 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251500-manama-club-al-najma | 25.12 10.53 | 18.00 | %5.9 | Tutmadı |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %5.8 | Eksik |
| 3 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %5.8 | Tutmadı |
| 4 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %5.7 | Tutmadı |
| 5 | 202612251300-club-athletic-bizertin-sa-sakiet-eddaier | 25.12 08.37 | 16.00 | %5.6 | Tutmadı |
| 6 | 202612251250-al-arabi-umm-al-quwain-forte-virtus-fc | 25.12 08.37 | 15.50 | %5.6 | Eksik |
| 7 | 202612251230-el-seka-elhadeed-pharco-fc | 25.12 06.26 | 15.30 | %5.6 | Tutmadı |
| 8 | 202612251230-proxy-work-club-el-dakhleya-sc | 25.12 06.26 | 15.30 | %5.6 | Tuttu |
| 9 | 202612251200-hapoel-kfar-shelem-hapoel-afula | 25.12 09.37 | 15.00 | %5.6 | Tutmadı |
| 10 | 202612251400-al-ramtha-al-wehdat | 25.12 09.37 | 17.00 | %5.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251000-fk-zaqatala-sahdag | 25.12 07.36 | 13.00 | %60.3 | Eksik |
| 2 | 202612251200-ironi-modiin-hapoel-ramat-gan | 25.12 07.36 | 15.00 | %40.6 | Tutmadı |
| 3 | 202612251230-dayrout-tersana-sc | 25.12 06.26 | 15.30 | %38.3 | Tuttu |
| 4 | 202612251200-fc-kafr-qasim-maccabi-petah-tikva | 25.12 08.37 | 15.00 | %36.2 | Tuttu |
| 5 | 202612251200-msk-kiryat-yam-hapoel-ironi-kiryat-shmona | 25.12 11.53 | 15.00 | %33.8 | Tutmadı |
| 6 | 202612251200-hapoel-ironi-rishon-lezion-hapoel-petah-tikva | 25.12 09.37 | 15.00 | %32.4 | Eksik |
| 7 | 202612251230-delta-united-el-mansoura | 25.12 06.26 | 15.30 | %28.7 | Eksik |
| 8 | 202612251245-emirates-club-dubba-al-husun | 25.12 10.53 | 15.45 | %24.8 | Tutmadı |
| 9 | 202612251200-hapoel-jerusalem-hapoel-haifa | 25.12 09.37 | 15.00 | %24.6 | Tutmadı |
| 10 | 202612251400-al-ramtha-al-wehdat | 25.12 09.37 | 17.00 | %23.4 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-25

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 14 | 14 | 1 | 12 / 13 | %92.3 | %66.7 – %98.6 | %88.3 | %42.5 | 0.0731 |
| MS 1 | 3 | 14 | 42 | 3 | 35 / 39 | %89.7 | %76.4 – %95.9 | %84.0 | %42.5 | 0.0959 |
| MS 1 | 5 | 14 | 70 | 5 | 52 / 65 | %80.0 | %68.7 – %87.9 | %79.1 | %42.5 | 0.1429 |
| MS 1 | 10 | 13 | 130 | 3 | 92 / 127 | %72.4 | %64.1 – %79.5 | %71.2 | %42.5 | 0.1698 |
| MS X | 1 | 14 | 14 | 3 | 5 / 11 | %45.5 | %21.3 – %72.0 | %33.2 | %24.8 | 0.2689 |
| MS X | 3 | 14 | 42 | 7 | 14 / 35 | %40.0 | %25.6 – %56.4 | %31.6 | %24.8 | 0.2491 |
| MS X | 5 | 14 | 70 | 12 | 24 / 58 | %41.4 | %29.6 – %54.2 | %30.7 | %24.8 | 0.2545 |
| MS X | 10 | 13 | 130 | 8 | 45 / 122 | %36.9 | %28.8 – %45.7 | %29.1 | %24.8 | 0.2381 |
| MS 2 | 1 | 14 | 14 | 2 | 11 / 12 | %91.7 | %64.6 – %98.5 | %84.2 | %32.7 | 0.0594 |
| MS 2 | 3 | 14 | 42 | 4 | 31 / 38 | %81.6 | %66.6 – %90.8 | %76.8 | %32.7 | 0.1328 |
| MS 2 | 5 | 14 | 70 | 9 | 44 / 61 | %72.1 | %59.8 – %81.8 | %71.1 | %32.7 | 0.1553 |
| MS 2 | 10 | 13 | 130 | 6 | 71 / 124 | %57.3 | %48.5 – %65.6 | %61.0 | %32.7 | 0.2015 |
| 2.5 Üst | 1 | 14 | 14 | 1 | 10 / 13 | %76.9 | %49.7 – %91.8 | %79.6 | %54.8 | 0.1852 |
| 2.5 Üst | 3 | 14 | 42 | 4 | 27 / 38 | %71.1 | %55.2 – %83.0 | %75.5 | %54.8 | 0.2115 |
| 2.5 Üst | 5 | 13 | 65 | 2 | 43 / 63 | %68.3 | %56.0 – %78.4 | %72.6 | %54.8 | 0.2202 |
| 2.5 Üst | 10 | 12 | 120 | 5 | 76 / 115 | %66.1 | %57.0 – %74.1 | %70.2 | %54.4 | 0.2236 |
| KG Var | 1 | 14 | 14 | 3 | 6 / 11 | %54.5 | %28.0 – %78.7 | %69.1 | %54.1 | 0.2790 |
| KG Var | 3 | 14 | 42 | 7 | 24 / 35 | %68.6 | %52.0 – %81.4 | %66.3 | %54.1 | 0.2197 |
| KG Var | 5 | 13 | 65 | 4 | 34 / 61 | %55.7 | %43.3 – %67.5 | %64.7 | %54.1 | 0.2532 |
| KG Var | 10 | 12 | 120 | 7 | 73 / 113 | %64.6 | %55.4 – %72.8 | %63.0 | %54.0 | 0.2359 |
| 2.5 Üst & KG Var | 1 | 14 | 14 | 3 | 7 / 11 | %63.6 | %35.4 – %84.8 | %60.8 | %40.9 | 0.2542 |
| 2.5 Üst & KG Var | 3 | 14 | 42 | 6 | 19 / 36 | %52.8 | %37.0 – %68.0 | %57.8 | %40.9 | 0.2593 |
| 2.5 Üst & KG Var | 5 | 13 | 65 | 4 | 30 / 61 | %49.2 | %37.1 – %61.4 | %55.7 | %40.9 | 0.2590 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 6 | 59 / 114 | %51.8 | %42.7 – %60.7 | %53.8 | %40.6 | 0.2589 |
| MS 1 & 2.5 Üst | 1 | 14 | 14 | 1 | 8 / 13 | %61.5 | %35.5 – %82.3 | %66.6 | %24.6 | 0.2201 |
| MS 1 & 2.5 Üst | 3 | 14 | 42 | 3 | 20 / 39 | %51.3 | %36.2 – %66.1 | %59.1 | %24.6 | 0.2275 |
| MS 1 & 2.5 Üst | 5 | 13 | 65 | 1 | 32 / 64 | %50.0 | %38.1 – %61.9 | %54.9 | %24.6 | 0.2330 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 4 | 51 / 116 | %44.0 | %35.3 – %53.0 | %49.7 | %24.7 | 0.2185 |
| MS X & 2.5 Üst | 1 | 14 | 14 | 3 | 4 / 11 | %36.4 | %15.2 – %64.6 | %10.9 | %8.1 | 0.2974 |
| MS X & 2.5 Üst | 3 | 14 | 42 | 7 | 6 / 35 | %17.1 | %8.1 – %32.7 | %9.9 | %8.1 | 0.1462 |
| MS X & 2.5 Üst | 5 | 13 | 65 | 4 | 11 / 61 | %18.0 | %10.4 – %29.5 | %9.5 | %8.1 | 0.1542 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 8 | 15 / 112 | %13.4 | %8.3 – %20.9 | %8.8 | %7.9 | 0.1162 |
| MS 2 & 2.5 Üst | 1 | 14 | 14 | 1 | 10 / 13 | %76.9 | %49.7 – %91.8 | %61.4 | %22.1 | 0.1788 |
| MS 2 & 2.5 Üst | 3 | 14 | 42 | 3 | 23 / 39 | %59.0 | %43.4 – %72.9 | %51.6 | %22.1 | 0.1972 |
| MS 2 & 2.5 Üst | 5 | 13 | 65 | 1 | 36 / 64 | %56.2 | %44.1 – %67.7 | %46.0 | %22.1 | 0.2180 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 5 | 51 / 115 | %44.3 | %35.6 – %53.5 | %38.9 | %21.8 | 0.2064 |
| İY 1 | 1 | 14 | 14 | 1 | 10 / 13 | %76.9 | %49.7 – %91.8 | %69.9 | %37.7 | 0.1790 |
| İY 1 | 3 | 14 | 42 | 3 | 28 / 39 | %71.8 | %56.2 – %83.5 | %64.7 | %37.7 | 0.2158 |
| İY 1 | 5 | 14 | 70 | 5 | 43 / 65 | %66.2 | %54.0 – %76.5 | %60.2 | %37.7 | 0.2280 |
| İY 1 | 10 | 13 | 130 | 3 | 75 / 127 | %59.1 | %50.4 – %67.2 | %53.9 | %37.7 | 0.2299 |
| İY X | 1 | 14 | 14 | 3 | 5 / 11 | %45.5 | %21.3 – %72.0 | %49.2 | %33.8 | 0.2318 |
| İY X | 3 | 14 | 42 | 7 | 18 / 35 | %51.4 | %35.6 – %67.0 | %47.4 | %33.8 | 0.2377 |
| İY X | 5 | 14 | 70 | 15 | 27 / 55 | %49.1 | %36.4 – %61.9 | %46.5 | %33.8 | 0.2417 |
| İY X | 10 | 13 | 130 | 13 | 51 / 117 | %43.6 | %34.9 – %52.6 | %44.4 | %33.8 | 0.2353 |
| İY 2 | 1 | 14 | 14 | 2 | 11 / 12 | %91.7 | %64.6 – %98.5 | %65.7 | %28.4 | 0.1250 |
| İY 2 | 3 | 14 | 42 | 4 | 26 / 38 | %68.4 | %52.5 – %80.9 | %57.5 | %28.4 | 0.1986 |
| İY 2 | 5 | 14 | 70 | 10 | 35 / 60 | %58.3 | %45.7 – %69.9 | %52.8 | %28.4 | 0.2107 |
| İY 2 | 10 | 13 | 130 | 8 | 59 / 122 | %48.4 | %39.7 – %57.1 | %45.4 | %28.4 | 0.2201 |
| İY 1.5 Üst | 1 | 14 | 14 | 1 | 7 / 13 | %53.8 | %29.1 – %76.8 | %56.9 | %34.8 | 0.2671 |
| İY 1.5 Üst | 3 | 14 | 42 | 3 | 18 / 39 | %46.2 | %31.6 – %61.4 | %52.8 | %34.8 | 0.2459 |
| İY 1.5 Üst | 5 | 13 | 65 | 2 | 27 / 63 | %42.9 | %31.4 – %55.1 | %50.6 | %34.8 | 0.2511 |
| İY 1.5 Üst | 10 | 12 | 120 | 6 | 44 / 114 | %38.6 | %30.2 – %47.8 | %48.4 | %34.4 | 0.2391 |
| İY KG Var | 1 | 14 | 14 | 3 | 2 / 11 | %18.2 | %5.1 – %47.7 | %30.6 | %17.1 | 0.1656 |
| İY KG Var | 3 | 14 | 42 | 7 | 9 / 35 | %25.7 | %14.2 – %42.1 | %28.8 | %17.1 | 0.1952 |
| İY KG Var | 5 | 13 | 65 | 5 | 13 / 60 | %21.7 | %13.1 – %33.6 | %27.7 | %17.1 | 0.1712 |
| İY KG Var | 10 | 12 | 120 | 7 | 25 / 113 | %22.1 | %15.5 – %30.6 | %26.4 | %16.9 | 0.1724 |
| İki Yarıda KG Var | 1 | 14 | 14 | 3 | 1 / 11 | %9.1 | %1.6 – %37.7 | %12.7 | %5.2 | 0.0803 |
| İki Yarıda KG Var | 3 | 14 | 42 | 7 | 5 / 35 | %14.3 | %6.3 – %29.4 | %11.3 | %5.2 | 0.1262 |
| İki Yarıda KG Var | 5 | 13 | 65 | 5 | 6 / 60 | %10.0 | %4.7 – %20.1 | %10.6 | %5.2 | 0.0914 |
| İki Yarıda KG Var | 10 | 12 | 120 | 7 | 9 / 113 | %8.0 | %4.2 – %14.4 | %9.6 | %5.3 | 0.0749 |
| 5.5 Üst | 1 | 14 | 14 | 1 | 4 / 13 | %30.8 | %12.7 – %57.6 | %24.9 | %8.5 | 0.2276 |
| 5.5 Üst | 3 | 14 | 42 | 4 | 8 / 38 | %21.1 | %11.1 – %36.3 | %20.7 | %8.5 | 0.1567 |
| 5.5 Üst | 5 | 13 | 65 | 2 | 12 / 63 | %19.0 | %11.2 – %30.4 | %18.4 | %8.5 | 0.1468 |
| 5.5 Üst | 10 | 12 | 120 | 5 | 20 / 115 | %17.4 | %11.5 – %25.3 | %16.1 | %8.6 | 0.1424 |
| İY 1 & İY 1.5 Üst | 1 | 6 | 6 | 1 | 3 / 5 | %60.0 | %23.1 – %88.2 | %35.9 | %12.9 | 0.3188 |
| İY 1 & İY 1.5 Üst | 3 | 6 | 18 | 3 | 3 / 15 | %20.0 | %7.0 – %45.2 | %29.6 | %12.9 | 0.1609 |
| İY 1 & İY 1.5 Üst | 5 | 5 | 25 | 2 | 4 / 23 | %17.4 | %7.0 – %37.1 | %27.1 | %12.9 | 0.1413 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 4 | 6 / 36 | %16.7 | %7.9 – %31.9 | %24.7 | %11.5 | 0.1343 |
| İY X & İY 1.5 Üst | 1 | 6 | 6 | 1 | 0 / 5 | %0.0 | %0.0 – %43.4 | %14.3 | %7.5 | 0.0206 |
| İY X & İY 1.5 Üst | 3 | 6 | 18 | 5 | 1 / 13 | %7.7 | %1.4 – %33.3 | %13.4 | %7.5 | 0.0765 |
| İY X & İY 1.5 Üst | 5 | 5 | 25 | 3 | 1 / 22 | %4.5 | %0.8 – %21.8 | %13.1 | %7.5 | 0.0519 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 4 | 3 / 36 | %8.3 | %2.9 – %21.8 | %12.7 | %6.9 | 0.0793 |
| İY 2 & İY 1.5 Üst | 1 | 6 | 6 | 1 | 2 / 5 | %40.0 | %11.8 – %76.9 | %28.5 | %12.9 | 0.2387 |
| İY 2 & İY 1.5 Üst | 3 | 6 | 18 | 3 | 5 / 15 | %33.3 | %15.2 – %58.3 | %21.0 | %12.9 | 0.2189 |
| İY 2 & İY 1.5 Üst | 5 | 5 | 25 | 0 | 6 / 25 | %24.0 | %11.5 – %43.4 | %17.7 | %12.9 | 0.1645 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 5 | 9 / 35 | %25.7 | %14.2 – %42.1 | %14.5 | %12.6 | 0.1877 |
| İY/MS 1/1 | 1 | 14 | 14 | 1 | 10 / 13 | %76.9 | %49.7 – %91.8 | %67.5 | %27.7 | 0.1836 |
| İY/MS 1/1 | 3 | 14 | 42 | 3 | 27 / 39 | %69.2 | %53.6 – %81.4 | %61.7 | %27.7 | 0.2294 |
| İY/MS 1/1 | 5 | 14 | 70 | 5 | 40 / 65 | %61.5 | %49.4 – %72.4 | %56.5 | %27.7 | 0.2320 |
| İY/MS 1/1 | 10 | 13 | 130 | 2 | 65 / 128 | %50.8 | %42.2 – %59.3 | %48.9 | %27.7 | 0.2273 |
| İY/MS 1/0 | 1 | 14 | 14 | 2 | 2 / 12 | %16.7 | %4.7 – %44.8 | %6.3 | %6.3 | 0.1495 |
| İY/MS 1/0 | 3 | 14 | 42 | 8 | 3 / 34 | %8.8 | %3.0 – %23.0 | %6.2 | %6.3 | 0.0810 |
| İY/MS 1/0 | 5 | 14 | 70 | 11 | 6 / 59 | %10.2 | %4.7 – %20.5 | %6.1 | %6.3 | 0.0932 |
| İY/MS 1/0 | 10 | 13 | 130 | 13 | 10 / 117 | %8.5 | %4.7 – %15.0 | %6.0 | %6.3 | 0.0789 |
| İY/MS 1/2 | 1 | 14 | 14 | 4 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.8 | 0.1827 |
| İY/MS 1/2 | 3 | 14 | 42 | 9 | 2 / 33 | %6.1 | %1.7 – %19.6 | %4.4 | %3.8 | 0.0566 |
| İY/MS 1/2 | 5 | 14 | 70 | 11 | 3 / 59 | %5.1 | %1.7 – %13.9 | %4.2 | %3.8 | 0.0479 |
| İY/MS 1/2 | 10 | 13 | 130 | 9 | 4 / 121 | %3.3 | %1.3 – %8.2 | %3.8 | %3.8 | 0.0317 |
| İY/MS 0/1 | 1 | 14 | 14 | 2 | 3 / 12 | %25.0 | %8.9 – %53.2 | %21.4 | %12.2 | 0.1904 |
| İY/MS 0/1 | 3 | 14 | 42 | 5 | 10 / 37 | %27.0 | %15.4 – %43.0 | %20.7 | %12.2 | 0.2026 |
| İY/MS 0/1 | 5 | 14 | 70 | 8 | 13 / 62 | %21.0 | %12.7 – %32.6 | %20.1 | %12.2 | 0.1659 |
| İY/MS 0/1 | 10 | 13 | 130 | 6 | 24 / 124 | %19.4 | %13.4 – %27.2 | %19.0 | %12.2 | 0.1557 |
| İY/MS 0/0 | 1 | 14 | 14 | 2 | 2 / 12 | %16.7 | %4.7 – %44.8 | %22.2 | %12.2 | 0.1345 |
| İY/MS 0/0 | 3 | 14 | 42 | 6 | 8 / 36 | %22.2 | %11.7 – %38.1 | %20.6 | %12.2 | 0.1701 |
| İY/MS 0/0 | 5 | 14 | 70 | 13 | 12 / 57 | %21.1 | %12.5 – %33.3 | %19.8 | %12.2 | 0.1644 |
| İY/MS 0/0 | 10 | 13 | 130 | 13 | 19 / 117 | %16.2 | %10.6 – %24.0 | %18.0 | %12.2 | 0.1323 |
| İY/MS 0/2 | 1 | 14 | 14 | 1 | 2 / 13 | %15.4 | %4.3 – %42.2 | %21.9 | %9.5 | 0.1361 |
| İY/MS 0/2 | 3 | 14 | 42 | 4 | 9 / 38 | %23.7 | %13.0 – %39.2 | %20.7 | %9.5 | 0.1854 |
| İY/MS 0/2 | 5 | 14 | 70 | 9 | 13 / 61 | %21.3 | %12.9 – %33.1 | %19.9 | %9.5 | 0.1692 |
| İY/MS 0/2 | 10 | 13 | 130 | 11 | 19 / 119 | %16.0 | %10.5 – %23.6 | %18.2 | %9.5 | 0.1323 |
| İY/MS 2/1 | 1 | 14 | 14 | 1 | 0 / 13 | %0.0 | %0.0 – %22.8 | %4.6 | %2.9 | 0.0021 |
| İY/MS 2/1 | 3 | 14 | 42 | 3 | 1 / 39 | %2.6 | %0.5 – %13.2 | %4.4 | %2.9 | 0.0256 |
| İY/MS 2/1 | 5 | 14 | 70 | 7 | 3 / 63 | %4.8 | %1.6 – %13.1 | %4.3 | %2.9 | 0.0456 |
| İY/MS 2/1 | 10 | 13 | 130 | 6 | 4 / 124 | %3.2 | %1.3 – %8.0 | %4.0 | %2.9 | 0.0313 |
| İY/MS 2/0 | 1 | 14 | 14 | 2 | 1 / 12 | %8.3 | %1.5 – %35.4 | %6.1 | %6.1 | 0.0766 |
| İY/MS 2/0 | 3 | 14 | 42 | 7 | 3 / 35 | %8.6 | %3.0 – %22.4 | %6.0 | %6.1 | 0.0788 |
| İY/MS 2/0 | 5 | 14 | 70 | 11 | 6 / 59 | %10.2 | %4.7 – %20.5 | %5.9 | %6.1 | 0.0929 |
| İY/MS 2/0 | 10 | 13 | 130 | 13 | 8 / 117 | %6.8 | %3.5 – %12.9 | %5.8 | %6.1 | 0.0636 |
| İY/MS 2/2 | 1 | 14 | 14 | 2 | 10 / 12 | %83.3 | %55.2 – %95.3 | %62.8 | %19.5 | 0.1483 |
| İY/MS 2/2 | 3 | 14 | 42 | 4 | 23 / 38 | %60.5 | %44.7 – %74.4 | %53.7 | %19.5 | 0.2107 |
| İY/MS 2/2 | 5 | 14 | 70 | 10 | 29 / 60 | %48.3 | %36.2 – %60.7 | %48.2 | %19.5 | 0.2017 |
| İY/MS 2/2 | 10 | 13 | 130 | 9 | 47 / 121 | %38.8 | %30.6 – %47.7 | %39.6 | %19.5 | 0.2029 |

### 2026-12-25 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %46.8 | Eksik |
| 2 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %36.1 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %36.0 | Eksik |
| 4 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %34.1 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %13.1 | Eksik |

</details>

<details><summary>MS X • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %34.1 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %32.0 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %32.0 | Eksik |
| 4 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %24.4 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %18.2 | Eksik |

</details>

<details><summary>MS 2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %68.6 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %33.9 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %32.0 | Eksik |
| 4 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %29.8 | Eksik |
| 5 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %28.9 | Eksik |

</details>

<details><summary>2.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %57.0 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %40.1 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %40.0 | Eksik |

</details>

<details><summary>KG Var • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %59.2 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %49.5 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %49.4 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %48.1 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %34.1 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %34.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %30.6 | Eksik |
| 2 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %18.0 | Eksik |
| 3 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %17.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %8.0 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %6.0 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %6.0 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %18.4 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %17.1 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %16.0 | Eksik |

</details>

<details><summary>İY 1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %36.4 | Eksik |
| 2 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %28.4 | Eksik |
| 3 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %28.3 | Eksik |
| 4 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %27.3 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %15.3 | Eksik |

</details>

<details><summary>İY X • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %48.1 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %46.6 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %46.6 | Eksik |
| 4 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %39.0 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %35.3 | Eksik |

</details>

<details><summary>İY 2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %49.3 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %26.1 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %25.0 | Eksik |
| 4 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %24.7 | Eksik |
| 5 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %23.7 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %37.9 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %26.9 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %26.8 | Eksik |

</details>

<details><summary>İY KG Var • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %22.8 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %16.4 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %16.4 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %7.2 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %3.7 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %3.7 | Eksik |

</details>

<details><summary>5.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %7.6 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %2.8 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %2.7 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %15.7 | Eksik |
| 2 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %8.7 | Eksik |
| 3 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %8.3 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %12.8 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %10.6 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %10.6 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 3 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %9.4 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %8.0 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %7.5 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %28.3 | Eksik |
| 2 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %20.3 | Eksik |
| 3 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %20.3 | Eksik |
| 4 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %19.1 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %7.0 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %6.1 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %6.0 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %6.0 | Eksik |
| 4 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %5.6 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %4.1 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %4.2 | Eksik |
| 2 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %2.5 | Eksik |
| 3 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %2.1 | Eksik |
| 4 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %2.1 | Eksik |
| 5 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %1.8 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %15.1 | Eksik |
| 2 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %13.7 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %13.5 | Eksik |
| 4 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %12.9 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %4.9 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %22.1 | Eksik |
| 2 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %20.2 | Eksik |
| 3 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %20.2 | Eksik |
| 4 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %13.4 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %10.1 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %20.3 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %13.5 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %12.8 | Eksik |
| 4 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %12.2 | Eksik |
| 5 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %10.5 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %3.4 | Eksik |
| 2 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %2.1 | Eksik |
| 3 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %2.1 | Eksik |
| 4 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %2.0 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %1.2 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %5.9 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %5.8 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %5.8 | Eksik |
| 4 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %5.4 | Eksik |
| 5 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %4.0 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612251630-al-tadamun-al-shabab-club | 25.12 13.53 | 19.30 | %44.2 | Eksik |
| 2 | 202612251600-kawkab-marrakech-fus-de-rabat | 25.12 11.53 | 19.00 | %18.3 | Eksik |
| 3 | 202612251600-kawkab-ac-fath-union-sport | 25.12 15.09 | 19.00 | %17.1 | Eksik |
| 4 | 202612251535-shabab-al-ahli-dubai-al-wahda-fc | 25.12 06.37 | 18.35 | %15.9 | Eksik |
| 5 | 202612251700-usm-alger-mc-alger | 25.12 12.53 | 20.00 | %15.7 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 2 | 1/2 · 1/2 | 0.3142 · 0.3146 |
| 12 | 2.5 Üst | 3 | 6 | 2/6 · 2/6 | 0.2960 · 0.2992 |
| 12 | 2.5 Üst & KG Var | 1 | 2 | 0/2 · 0/2 | 0.2351 · 0.2405 |
| 12 | 2.5 Üst & KG Var | 3 | 6 | 2/6 · 2/6 | 0.2421 · 0.2440 |
| 12 | KG Var | 1 | 2 | 0/2 · 0/2 | 0.3464 · 0.3591 |
| 12 | KG Var | 3 | 6 | 2/6 · 2/6 | 0.2899 · 0.2933 |
| 18 | 2.5 Üst | 1 | 3 | 1/3 · 1/3 | 0.3208 · 0.3238 |
| 18 | 2.5 Üst | 3 | 6 | 2/6 · 2/6 | 0.2960 · 0.2992 |
| 18 | 2.5 Üst & KG Var | 1 | 3 | 0/3 · 0/3 | 0.2361 · 0.2419 |
| 18 | 2.5 Üst & KG Var | 3 | 6 | 2/6 · 2/6 | 0.2421 · 0.2440 |
| 18 | KG Var | 1 | 3 | 1/3 · 1/3 | 0.2823 · 0.2886 |
| 18 | KG Var | 3 | 6 | 2/6 · 2/6 | 0.2899 · 0.2933 |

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
| 12 | İlk 3 | 2/2 | 6 | 0 | 2 / 2 | 0 / 0 |
| 18 | İlk 3 | 2/2 | 6 | 0 | 2 / 2 | 0 / 0 |
