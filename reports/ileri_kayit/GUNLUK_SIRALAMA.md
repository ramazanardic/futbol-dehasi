# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-23

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 11 | 11 | 4 | 6 / 7 | %85.7 | %48.7 – %97.4 | %90.4 | %43.2 | 0.1239 |
| MS 1 | 3 | 11 | 33 | 6 | 24 / 27 | %88.9 | %71.9 – %96.1 | %85.2 | %43.2 | 0.0983 |
| MS 1 | 5 | 11 | 55 | 10 | 38 / 45 | %84.4 | %71.2 – %92.3 | %81.6 | %43.2 | 0.1239 |
| MS 1 | 10 | 11 | 110 | 21 | 67 / 89 | %75.3 | %65.4 – %83.1 | %75.1 | %43.2 | 0.1607 |
| MS X | 1 | 11 | 11 | 4 | 4 / 7 | %57.1 | %25.0 – %84.2 | %34.6 | %24.1 | 0.2960 |
| MS X | 3 | 11 | 33 | 8 | 12 / 25 | %48.0 | %30.0 – %66.5 | %33.0 | %24.1 | 0.2730 |
| MS X | 5 | 11 | 55 | 12 | 14 / 43 | %32.6 | %20.5 – %47.5 | %32.5 | %24.1 | 0.2170 |
| MS X | 10 | 11 | 110 | 25 | 28 / 85 | %32.9 | %23.9 – %43.5 | %31.0 | %24.1 | 0.2205 |
| MS 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.7 | 0.0151 |
| MS 2 | 3 | 11 | 33 | 1 | 28 / 32 | %87.5 | %71.9 – %95.0 | %82.5 | %32.7 | 0.1046 |
| MS 2 | 5 | 11 | 55 | 3 | 41 / 52 | %78.8 | %66.0 – %87.8 | %77.5 | %32.7 | 0.1434 |
| MS 2 | 10 | 11 | 110 | 16 | 63 / 94 | %67.0 | %57.0 – %75.7 | %68.8 | %32.7 | 0.1808 |
| 2.5 Üst | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %79.1 | %54.2 | 0.2300 |
| 2.5 Üst | 3 | 11 | 33 | 2 | 22 / 31 | %71.0 | %53.4 – %83.9 | %76.1 | %54.2 | 0.2028 |
| 2.5 Üst | 5 | 11 | 55 | 4 | 36 / 51 | %70.6 | %57.0 – %81.3 | %74.1 | %54.2 | 0.2115 |
| 2.5 Üst | 10 | 11 | 110 | 9 | 65 / 101 | %64.4 | %54.6 – %73.0 | %70.0 | %54.2 | 0.2206 |
| KG Var | 1 | 11 | 11 | 1 | 6 / 10 | %60.0 | %31.3 – %83.2 | %67.8 | %56.0 | 0.2575 |
| KG Var | 3 | 11 | 33 | 3 | 18 / 30 | %60.0 | %42.3 – %75.4 | %66.6 | %56.0 | 0.2492 |
| KG Var | 5 | 11 | 55 | 5 | 30 / 50 | %60.0 | %46.2 – %72.4 | %65.7 | %56.0 | 0.2494 |
| KG Var | 10 | 11 | 110 | 15 | 57 / 95 | %60.0 | %49.9 – %69.3 | %63.3 | %56.0 | 0.2409 |
| 2.5 Üst & KG Var | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %58.8 | %43.6 | 0.2458 |
| 2.5 Üst & KG Var | 3 | 11 | 33 | 4 | 17 / 29 | %58.6 | %40.7 – %74.5 | %58.0 | %43.6 | 0.2582 |
| 2.5 Üst & KG Var | 5 | 11 | 55 | 6 | 28 / 49 | %57.1 | %43.3 – %70.0 | %56.6 | %43.6 | 0.2463 |
| 2.5 Üst & KG Var | 10 | 11 | 110 | 12 | 51 / 98 | %52.0 | %42.3 – %61.7 | %53.6 | %43.6 | 0.2531 |
| MS 1 & 2.5 Üst | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %69.2 | %26.5 | 0.2314 |
| MS 1 & 2.5 Üst | 3 | 11 | 33 | 3 | 18 / 30 | %60.0 | %42.3 – %75.4 | %62.0 | %26.5 | 0.2352 |
| MS 1 & 2.5 Üst | 5 | 11 | 55 | 6 | 27 / 49 | %55.1 | %41.3 – %68.1 | %58.5 | %26.5 | 0.2363 |
| MS 1 & 2.5 Üst | 10 | 11 | 110 | 12 | 46 / 98 | %46.9 | %37.4 – %56.7 | %51.5 | %26.5 | 0.2307 |
| MS X & 2.5 Üst | 1 | 11 | 11 | 0 | 1 / 11 | %9.1 | %1.6 – %37.7 | %10.3 | %7.6 | 0.0810 |
| MS X & 2.5 Üst | 3 | 11 | 33 | 2 | 1 / 31 | %3.2 | %0.6 – %16.2 | %10.0 | %7.6 | 0.0351 |
| MS X & 2.5 Üst | 5 | 11 | 55 | 4 | 5 / 51 | %9.8 | %4.3 – %21.0 | %9.8 | %7.6 | 0.0863 |
| MS X & 2.5 Üst | 10 | 11 | 110 | 15 | 9 / 95 | %9.5 | %5.1 – %17.0 | %9.1 | %7.6 | 0.0849 |
| MS 2 & 2.5 Üst | 1 | 11 | 11 | 0 | 9 / 11 | %81.8 | %52.3 – %94.9 | %66.5 | %20.1 | 0.1651 |
| MS 2 & 2.5 Üst | 3 | 11 | 33 | 1 | 20 / 32 | %62.5 | %45.3 – %77.1 | %57.8 | %20.1 | 0.2146 |
| MS 2 & 2.5 Üst | 5 | 11 | 55 | 3 | 30 / 52 | %57.7 | %44.2 – %70.1 | %52.7 | %20.1 | 0.2286 |
| MS 2 & 2.5 Üst | 10 | 11 | 110 | 10 | 43 / 100 | %43.0 | %33.7 – %52.8 | %44.1 | %20.1 | 0.2173 |
| İY 1 | 1 | 11 | 11 | 4 | 4 / 7 | %57.1 | %25.0 – %84.2 | %71.9 | %34.6 | 0.2683 |
| İY 1 | 3 | 11 | 33 | 6 | 18 / 27 | %66.7 | %47.8 – %81.4 | %65.4 | %34.6 | 0.2381 |
| İY 1 | 5 | 11 | 55 | 11 | 30 / 44 | %68.2 | %53.4 – %80.0 | %62.4 | %34.6 | 0.2294 |
| İY 1 | 10 | 11 | 110 | 23 | 51 / 87 | %58.6 | %48.1 – %68.4 | %57.2 | %34.6 | 0.2309 |
| İY X | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %50.2 | %36.8 | 0.2337 |
| İY X | 3 | 11 | 33 | 9 | 14 / 24 | %58.3 | %38.8 – %75.5 | %48.9 | %36.8 | 0.2417 |
| İY X | 5 | 11 | 55 | 15 | 21 / 40 | %52.5 | %37.5 – %67.1 | %48.0 | %36.8 | 0.2383 |
| İY X | 10 | 11 | 110 | 32 | 38 / 78 | %48.7 | %37.9 – %59.6 | %46.6 | %36.8 | 0.2442 |
| İY 2 | 1 | 11 | 11 | 1 | 8 / 10 | %80.0 | %49.0 – %94.3 | %71.0 | %28.6 | 0.1827 |
| İY 2 | 3 | 11 | 33 | 1 | 22 / 32 | %68.8 | %51.4 – %82.0 | %62.5 | %28.6 | 0.2021 |
| İY 2 | 5 | 11 | 55 | 3 | 31 / 52 | %59.6 | %46.1 – %71.8 | %57.8 | %28.6 | 0.2094 |
| İY 2 | 10 | 11 | 110 | 16 | 50 / 94 | %53.2 | %43.2 – %63.0 | %50.9 | %28.6 | 0.2169 |
| İY 1.5 Üst | 1 | 11 | 11 | 1 | 5 / 10 | %50.0 | %23.7 – %76.3 | %56.5 | %36.6 | 0.2833 |
| İY 1.5 Üst | 3 | 11 | 33 | 3 | 14 / 30 | %46.7 | %30.2 – %63.9 | %53.4 | %36.6 | 0.2499 |
| İY 1.5 Üst | 5 | 11 | 55 | 6 | 21 / 49 | %42.9 | %30.0 – %56.7 | %51.5 | %36.6 | 0.2512 |
| İY 1.5 Üst | 10 | 11 | 110 | 12 | 41 / 98 | %41.8 | %32.6 – %51.7 | %48.2 | %36.6 | 0.2466 |
| İY KG Var | 1 | 11 | 11 | 3 | 1 / 8 | %12.5 | %2.2 – %47.1 | %29.2 | %20.5 | 0.1440 |
| İY KG Var | 3 | 11 | 33 | 7 | 5 / 26 | %19.2 | %8.5 – %37.9 | %28.6 | %20.5 | 0.1746 |
| İY KG Var | 5 | 11 | 55 | 9 | 10 / 46 | %21.7 | %12.3 – %35.6 | %27.8 | %20.5 | 0.1763 |
| İY KG Var | 10 | 11 | 110 | 17 | 20 / 93 | %21.5 | %14.4 – %30.9 | %26.1 | %20.5 | 0.1740 |
| İki Yarıda KG Var | 1 | 11 | 11 | 3 | 0 / 8 | %0.0 | %0.0 – %32.4 | %11.7 | %5.8 | 0.0145 |
| İki Yarıda KG Var | 3 | 11 | 33 | 7 | 2 / 26 | %7.7 | %2.1 – %24.1 | %11.2 | %5.8 | 0.0758 |
| İki Yarıda KG Var | 5 | 11 | 55 | 9 | 4 / 46 | %8.7 | %3.4 – %20.3 | %10.7 | %5.8 | 0.0804 |
| İki Yarıda KG Var | 10 | 11 | 110 | 17 | 6 / 93 | %6.5 | %3.0 – %13.4 | %9.5 | %5.8 | 0.0615 |
| 5.5 Üst | 1 | 11 | 11 | 1 | 1 / 10 | %10.0 | %1.8 – %40.4 | %24.5 | %8.1 | 0.1253 |
| 5.5 Üst | 3 | 11 | 33 | 2 | 8 / 31 | %25.8 | %13.7 – %43.2 | %21.2 | %8.1 | 0.1955 |
| 5.5 Üst | 5 | 11 | 55 | 4 | 9 / 51 | %17.6 | %9.6 – %30.3 | %19.3 | %8.1 | 0.1428 |
| 5.5 Üst | 10 | 11 | 110 | 10 | 16 / 100 | %16.0 | %10.1 – %24.4 | %16.1 | %8.1 | 0.1304 |
| İY 1 & İY 1.5 Üst | 1 | 4 | 4 | 1 | 0 / 3 | %0.0 | %0.0 – %56.2 | %35.2 | %11.0 | 0.1315 |
| İY 1 & İY 1.5 Üst | 3 | 4 | 12 | 3 | 0 / 9 | %0.0 | %0.0 – %29.9 | %30.4 | %11.0 | 0.0994 |
| İY 1 & İY 1.5 Üst | 5 | 4 | 20 | 5 | 0 / 15 | %0.0 | %0.0 – %20.4 | %27.8 | %11.0 | 0.0843 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 11 | 4 / 29 | %13.8 | %5.5 – %30.6 | %24.4 | %11.0 | 0.1451 |
| İY X & İY 1.5 Üst | 1 | 4 | 4 | 1 | 0 / 3 | %0.0 | %0.0 – %56.2 | %14.4 | %8.9 | 0.0208 |
| İY X & İY 1.5 Üst | 3 | 4 | 12 | 3 | 1 / 9 | %11.1 | %2.0 – %43.5 | %14.0 | %8.9 | 0.1017 |
| İY X & İY 1.5 Üst | 5 | 4 | 20 | 4 | 1 / 16 | %6.2 | %1.1 – %28.3 | %13.8 | %8.9 | 0.0653 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 10 | 1 / 30 | %3.3 | %0.6 – %16.7 | %13.3 | %8.9 | 0.0425 |
| İY 2 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %38.0 | %11.0 | 0.2883 |
| İY 2 & İY 1.5 Üst | 3 | 4 | 12 | 1 | 4 / 11 | %36.4 | %15.2 – %64.6 | %30.3 | %11.0 | 0.2127 |
| İY 2 & İY 1.5 Üst | 5 | 4 | 20 | 2 | 6 / 18 | %33.3 | %16.3 – %56.3 | %26.4 | %11.0 | 0.2038 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 8 | 8 / 32 | %25.0 | %13.3 – %42.1 | %21.5 | %11.0 | 0.1706 |
| İY/MS 1/1 | 1 | 11 | 11 | 4 | 4 / 7 | %57.1 | %25.0 – %84.2 | %70.0 | %25.2 | 0.2624 |
| İY/MS 1/1 | 3 | 11 | 33 | 6 | 18 / 27 | %66.7 | %47.8 – %81.4 | %62.7 | %25.2 | 0.2416 |
| İY/MS 1/1 | 5 | 11 | 55 | 10 | 27 / 45 | %60.0 | %45.5 – %73.0 | %58.8 | %25.2 | 0.2428 |
| İY/MS 1/1 | 10 | 11 | 110 | 22 | 46 / 88 | %52.3 | %42.0 – %62.4 | %52.7 | %25.2 | 0.2354 |
| İY/MS 1/0 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %6.3 | %5.9 | 0.1007 |
| İY/MS 1/0 | 3 | 11 | 33 | 7 | 1 / 26 | %3.8 | %0.7 – %18.9 | %6.3 | %5.9 | 0.0374 |
| İY/MS 1/0 | 5 | 11 | 55 | 10 | 1 / 45 | %2.2 | %0.4 – %11.6 | %6.2 | %5.9 | 0.0232 |
| İY/MS 1/0 | 10 | 11 | 110 | 24 | 5 / 86 | %5.8 | %2.5 – %12.9 | %6.1 | %5.9 | 0.0548 |
| İY/MS 1/2 | 1 | 11 | 11 | 3 | 1 / 8 | %12.5 | %2.2 – %47.1 | %4.7 | %3.4 | 0.1155 |
| İY/MS 1/2 | 3 | 11 | 33 | 7 | 1 / 26 | %3.8 | %0.7 – %18.9 | %4.5 | %3.4 | 0.0369 |
| İY/MS 1/2 | 5 | 11 | 55 | 10 | 3 / 45 | %6.7 | %2.3 – %17.9 | %4.3 | %3.4 | 0.0627 |
| İY/MS 1/2 | 10 | 11 | 110 | 17 | 3 / 93 | %3.2 | %1.1 – %9.1 | %4.0 | %3.4 | 0.0311 |
| İY/MS 0/1 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %22.1 | %15.4 | 0.0490 |
| İY/MS 0/1 | 3 | 11 | 33 | 5 | 6 / 28 | %21.4 | %10.2 – %39.5 | %21.2 | %15.4 | 0.1705 |
| İY/MS 0/1 | 5 | 11 | 55 | 11 | 10 / 44 | %22.7 | %12.8 – %37.0 | %20.7 | %15.4 | 0.1771 |
| İY/MS 0/1 | 10 | 11 | 110 | 21 | 18 / 89 | %20.2 | %13.2 – %29.7 | %19.8 | %15.4 | 0.1617 |
| İY/MS 0/0 | 1 | 11 | 11 | 1 | 4 / 10 | %40.0 | %16.8 – %68.7 | %23.1 | %12.1 | 0.2595 |
| İY/MS 0/0 | 3 | 11 | 33 | 10 | 7 / 23 | %30.4 | %15.6 – %50.9 | %22.0 | %12.1 | 0.2142 |
| İY/MS 0/0 | 5 | 11 | 55 | 16 | 8 / 39 | %20.5 | %10.8 – %35.5 | %21.4 | %12.1 | 0.1592 |
| İY/MS 0/0 | 10 | 11 | 110 | 30 | 16 / 80 | %20.0 | %12.7 – %30.0 | %19.8 | %12.1 | 0.1581 |
| İY/MS 0/2 | 1 | 11 | 11 | 1 | 1 / 10 | %10.0 | %1.8 – %40.4 | %22.6 | %9.3 | 0.1056 |
| İY/MS 0/2 | 3 | 11 | 33 | 5 | 6 / 28 | %21.4 | %10.2 – %39.5 | %21.6 | %9.3 | 0.1691 |
| İY/MS 0/2 | 5 | 11 | 55 | 5 | 11 / 50 | %22.0 | %12.8 – %35.2 | %20.8 | %9.3 | 0.1729 |
| İY/MS 0/2 | 10 | 11 | 110 | 17 | 19 / 93 | %20.4 | %13.5 – %29.7 | %19.7 | %9.3 | 0.1625 |
| İY/MS 2/1 | 1 | 11 | 11 | 4 | 0 / 7 | %0.0 | %0.0 – %35.4 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 3 | 11 | 33 | 11 | 0 / 22 | %0.0 | %0.0 – %14.9 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 5 | 11 | 55 | 14 | 0 / 41 | %0.0 | %0.0 – %8.6 | %4.3 | %2.6 | 0.0019 |
| İY/MS 2/1 | 10 | 11 | 110 | 25 | 4 / 85 | %4.7 | %1.8 – %11.5 | %4.1 | %2.6 | 0.0451 |
| İY/MS 2/0 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %6.1 | %6.2 | 0.0037 |
| İY/MS 2/0 | 3 | 11 | 33 | 7 | 3 / 26 | %11.5 | %4.0 – %29.0 | %6.1 | %6.2 | 0.1049 |
| İY/MS 2/0 | 5 | 11 | 55 | 9 | 3 / 46 | %6.5 | %2.2 – %17.5 | %6.0 | %6.2 | 0.0608 |
| İY/MS 2/0 | 10 | 11 | 110 | 25 | 6 / 85 | %7.1 | %3.3 – %14.6 | %5.9 | %6.2 | 0.0657 |
| İY/MS 2/2 | 1 | 11 | 11 | 1 | 8 / 10 | %80.0 | %49.0 – %94.3 | %69.1 | %19.8 | 0.1879 |
| İY/MS 2/2 | 3 | 11 | 33 | 1 | 20 / 32 | %62.5 | %45.3 – %77.1 | %59.4 | %19.8 | 0.2135 |
| İY/MS 2/2 | 5 | 11 | 55 | 3 | 28 / 52 | %53.8 | %40.5 – %66.7 | %54.0 | %19.8 | 0.2118 |
| İY/MS 2/2 | 10 | 11 | 110 | 17 | 42 / 93 | %45.2 | %35.4 – %55.3 | %46.1 | %19.8 | 0.2109 |

### 2026-12-23 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %87.5 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %87.3 | Eksik |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %86.1 | Eksik |
| 4 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %85.5 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %78.0 | Eksik |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %77.4 | Eksik |
| 7 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %76.9 | Eksik |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %74.9 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %74.6 | Eksik |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %72.3 | Eksik |

</details>

<details><summary>MS X • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %31.0 | Eksik |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Eksik |
| 3 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %29.5 | Tutmadı |
| 4 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %29.1 | Eksik |
| 5 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %28.7 | Eksik |
| 6 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %28.0 | Eksik |
| 7 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %27.7 | Eksik |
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
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %63.6 | Eksik |
| 5 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %63.5 | Tutmadı |
| 6 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %62.3 | Eksik |
| 7 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %61.3 | Eksik |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %56.5 | Tuttu |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %50.8 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %48.3 | Eksik |

</details>

<details><summary>2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %82.3 | Eksik |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %78.4 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %75.6 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %70.0 | Eksik |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %64.3 | Eksik |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %64.2 | Eksik |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %63.6 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %61.5 | Tutmadı |
| 9 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %61.0 | Tutmadı |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %60.5 | Tutmadı |

</details>

<details><summary>KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %64.6 | Eksik |
| 2 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %60.5 | Tuttu |
| 3 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %59.8 | Eksik |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %59.7 | Eksik |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %59.2 | Eksik |
| 6 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %58.9 | Tuttu |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %57.0 | Tutmadı |
| 8 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %56.3 | Tutmadı |
| 9 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %55.9 | Tutmadı |
| 10 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %55.8 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %57.0 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %51.6 | Eksik |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %50.5 | Eksik |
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
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %75.3 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %70.2 | Eksik |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %57.2 | Eksik |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %55.3 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %51.8 | Eksik |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %46.0 | Eksik |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %44.4 | Eksik |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %44.3 | Tutmadı |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %39.9 | Eksik |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %39.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %8.6 | Tutmadı |
| 2 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %8.5 | Eksik |
| 3 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %8.5 | Tutmadı |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %8.4 | Eksik |
| 5 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %8.3 | Eksik |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %7.4 | Eksik |
| 7 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %7.4 | Tutmadı |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.3 | Eksik |
| 9 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %7.2 | Tutmadı |
| 10 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %7.1 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %74.0 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %55.7 | Tutmadı |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.2 | Eksik |
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %46.0 | Eksik |
| 5 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %45.5 | Tutmadı |
| 6 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %44.8 | Tutmadı |
| 7 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %34.4 | Tutmadı |
| 8 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %31.0 | Eksik |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %30.6 | Eksik |
| 10 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %30.5 | Eksik |

</details>

<details><summary>İY 1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %69.3 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %68.0 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %66.9 | Eksik |
| 4 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %63.9 | Eksik |
| 5 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %58.2 | Eksik |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %57.5 | Eksik |
| 7 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %57.3 | Eksik |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %55.9 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %53.3 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %50.7 | Eksik |

</details>

<details><summary>İY X • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %46.7 | Eksik |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %45.2 | Eksik |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %44.7 | Eksik |
| 4 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %44.3 | Eksik |
| 5 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %44.1 | Eksik |
| 6 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %44.0 | Eksik |
| 7 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %43.6 | Eksik |
| 8 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %43.5 | Eksik |
| 9 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %43.4 | Eksik |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %43.2 | Eksik |

</details>

<details><summary>İY 2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %69.7 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %56.8 | Tutmadı |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %47.3 | Tutmadı |
| 4 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %46.6 | Tutmadı |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %46.5 | Eksik |
| 6 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %45.7 | Eksik |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %41.8 | Eksik |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %40.3 | Tutmadı |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %36.7 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %35.9 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %60.3 | Eksik |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %54.8 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %53.1 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.5 | Eksik |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %43.6 | Eksik |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %43.0 | Eksik |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %42.3 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %41.0 | Tutmadı |
| 9 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %41.0 | Eksik |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %40.6 | Tutmadı |

</details>

<details><summary>İY KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %27.6 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %25.1 | Eksik |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %23.8 | Eksik |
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
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %10.3 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %7.9 | Eksik |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %7.7 | Eksik |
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
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %28.1 | Eksik |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %21.9 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.9 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %14.6 | Eksik |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %11.2 | Eksik |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %10.9 | Eksik |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %10.3 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %9.4 | Tutmadı |
| 9 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %9.2 | Eksik |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %9.2 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %47.4 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %42.5 | Eksik |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %33.4 | Eksik |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %30.7 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %28.7 | Eksik |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %24.7 | Eksik |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %23.9 | Eksik |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %23.4 | Tutmadı |
| 9 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %20.8 | Eksik |
| 10 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.6 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %13.8 | Eksik |
| 2 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %13.1 | Tuttu |
| 3 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %13.0 | Eksik |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %12.9 | Eksik |
| 5 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %12.8 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %12.5 | Eksik |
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
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %24.9 | Eksik |
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %23.8 | Eksik |
| 5 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %23.4 | Tutmadı |
| 6 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %23.1 | Tutmadı |
| 7 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %16.8 | Tutmadı |
| 8 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %15.3 | Eksik |
| 9 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %15.3 | Eksik |
| 10 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %15.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %66.5 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %65.5 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %63.9 | Eksik |
| 4 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %61.7 | Eksik |
| 5 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %53.7 | Eksik |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %53.7 | Eksik |
| 7 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %53.5 | Eksik |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %51.3 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %49.5 | Eksik |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %46.8 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %6.2 | Tutmadı |
| 2 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %6.1 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.0 | Eksik |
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
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %4.8 | Eksik |
| 2 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %4.4 | Eksik |
| 3 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %4.1 | Tutmadı |
| 4 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %4.1 | Tutmadı |
| 5 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %3.9 | Tutmadı |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %3.5 | Eksik |
| 7 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %3.5 | Eksik |
| 8 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %3.5 | Tutmadı |
| 9 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %3.5 | Eksik |
| 10 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %3.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %22.8 | Eksik |
| 2 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %22.1 | Eksik |
| 3 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %22.1 | Eksik |
| 4 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %21.9 | Eksik |
| 5 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %21.6 | Eksik |
| 6 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %21.3 | Eksik |
| 7 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %21.1 | Eksik |
| 8 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %20.1 | Eksik |
| 9 | 202612231225-al-jabalain-al-adalah | 23.12 07.16 | 15.25 | %19.8 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.6 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %20.5 | Eksik |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %18.6 | Eksik |
| 3 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %17.8 | Eksik |
| 4 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %17.6 | Eksik |
| 5 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %17.5 | Eksik |
| 6 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %17.4 | Tutmadı |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %17.4 | Eksik |
| 8 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %17.1 | Eksik |
| 9 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %16.8 | Eksik |
| 10 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %16.5 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %22.6 | Eksik |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %21.8 | Tuttu |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %19.6 | Tutmadı |
| 4 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %19.2 | Tuttu |
| 5 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %19.0 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %18.8 | Eksik |
| 7 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %18.5 | Tuttu |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %17.8 | Eksik |
| 9 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %17.5 | Eksik |
| 10 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %17.1 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %4.5 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %4.2 | Eksik |
| 3 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %4.1 | Tutmadı |
| 4 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %4.0 | Tutmadı |
| 5 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %3.9 | Eksik |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %3.8 | Eksik |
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
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %5.8 | Eksik |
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
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %40.4 | Eksik |
| 6 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %39.0 | Eksik |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %37.0 | Eksik |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %33.9 | Tutmadı |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %29.9 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %28.4 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-22

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 11 | 11 | 1 | 10 / 10 | %100.0 | %72.2 – %100.0 | %88.5 | %42.1 | 0.0148 |
| MS 1 | 3 | 11 | 33 | 2 | 28 / 31 | %90.3 | %75.1 – %96.7 | %84.2 | %42.1 | 0.0875 |
| MS 1 | 5 | 11 | 55 | 3 | 42 / 52 | %80.8 | %68.1 – %89.2 | %79.8 | %42.1 | 0.1362 |
| MS 1 | 10 | 11 | 110 | 6 | 77 / 104 | %74.0 | %64.9 – %81.5 | %72.2 | %42.1 | 0.1620 |
| MS X | 1 | 11 | 11 | 3 | 4 / 8 | %50.0 | %21.5 – %78.5 | %33.6 | %25.0 | 0.2870 |
| MS X | 3 | 11 | 33 | 8 | 12 / 25 | %48.0 | %30.0 – %66.5 | %32.0 | %25.0 | 0.2793 |
| MS X | 5 | 11 | 55 | 11 | 21 / 44 | %47.7 | %33.8 – %62.1 | %30.9 | %25.0 | 0.2768 |
| MS X | 10 | 11 | 110 | 13 | 40 / 97 | %41.2 | %32.0 – %51.2 | %29.4 | %25.0 | 0.2557 |
| MS 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %86.2 | %32.9 | 0.0296 |
| MS 2 | 3 | 11 | 33 | 2 | 28 / 31 | %90.3 | %75.1 – %96.7 | %81.3 | %32.9 | 0.0987 |
| MS 2 | 5 | 11 | 55 | 6 | 40 / 49 | %81.6 | %68.6 – %90.0 | %75.2 | %32.9 | 0.1308 |
| MS 2 | 10 | 11 | 110 | 13 | 60 / 97 | %61.9 | %51.9 – %70.9 | %65.2 | %32.9 | 0.1882 |
| 2.5 Üst | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %80.8 | %55.1 | 0.2046 |
| 2.5 Üst | 3 | 11 | 33 | 1 | 22 / 32 | %68.8 | %51.4 – %82.0 | %77.0 | %55.1 | 0.2135 |
| 2.5 Üst | 5 | 11 | 55 | 2 | 35 / 53 | %66.0 | %52.6 – %77.3 | %74.7 | %55.1 | 0.2248 |
| 2.5 Üst | 10 | 11 | 110 | 5 | 69 / 105 | %65.7 | %56.2 – %74.1 | %70.9 | %55.1 | 0.2248 |
| KG Var | 1 | 11 | 11 | 2 | 4 / 9 | %44.4 | %18.9 – %73.3 | %70.0 | %54.4 | 0.3137 |
| KG Var | 3 | 11 | 33 | 4 | 20 / 29 | %69.0 | %50.8 – %82.7 | %67.9 | %54.4 | 0.2246 |
| KG Var | 5 | 11 | 55 | 4 | 28 / 51 | %54.9 | %41.4 – %67.7 | %66.5 | %54.4 | 0.2601 |
| KG Var | 10 | 11 | 110 | 9 | 67 / 101 | %66.3 | %56.7 – %74.8 | %63.9 | %54.4 | 0.2340 |
| 2.5 Üst & KG Var | 1 | 11 | 11 | 2 | 5 / 9 | %55.6 | %26.7 – %81.1 | %61.9 | %41.0 | 0.2678 |
| 2.5 Üst & KG Var | 3 | 11 | 33 | 3 | 15 / 30 | %50.0 | %33.2 – %66.8 | %59.5 | %41.0 | 0.2643 |
| 2.5 Üst & KG Var | 5 | 11 | 55 | 4 | 24 / 51 | %47.1 | %34.1 – %60.5 | %57.8 | %41.0 | 0.2621 |
| 2.5 Üst & KG Var | 10 | 11 | 110 | 7 | 53 / 103 | %51.5 | %41.9 – %60.9 | %54.9 | %41.0 | 0.2597 |
| MS 1 & 2.5 Üst | 1 | 11 | 11 | 0 | 7 / 11 | %63.6 | %35.4 – %84.8 | %68.9 | %25.3 | 0.2451 |
| MS 1 & 2.5 Üst | 3 | 11 | 33 | 0 | 18 / 33 | %54.5 | %38.0 – %70.2 | %61.8 | %25.3 | 0.2415 |
| MS 1 & 2.5 Üst | 5 | 11 | 55 | 0 | 29 / 55 | %52.7 | %39.8 – %65.3 | %57.1 | %25.3 | 0.2324 |
| MS 1 & 2.5 Üst | 10 | 11 | 110 | 4 | 49 / 106 | %46.2 | %37.0 – %55.7 | %49.9 | %25.3 | 0.2215 |
| MS X & 2.5 Üst | 1 | 11 | 11 | 2 | 3 / 9 | %33.3 | %12.1 – %64.6 | %11.2 | %7.7 | 0.2689 |
| MS X & 2.5 Üst | 3 | 11 | 33 | 4 | 4 / 29 | %13.8 | %5.5 – %30.6 | %10.4 | %7.7 | 0.1170 |
| MS X & 2.5 Üst | 5 | 11 | 55 | 4 | 8 / 51 | %15.7 | %8.2 – %28.0 | %9.9 | %7.7 | 0.1329 |
| MS X & 2.5 Üst | 10 | 11 | 110 | 10 | 13 / 100 | %13.0 | %7.8 – %21.0 | %9.1 | %7.7 | 0.1127 |
| MS 2 & 2.5 Üst | 1 | 11 | 11 | 0 | 9 / 11 | %81.8 | %52.3 – %94.9 | %64.7 | %22.0 | 0.1577 |
| MS 2 & 2.5 Üst | 3 | 11 | 33 | 2 | 21 / 31 | %67.7 | %50.1 – %81.4 | %56.4 | %22.0 | 0.2008 |
| MS 2 & 2.5 Üst | 5 | 11 | 55 | 3 | 33 / 52 | %63.5 | %49.9 – %75.2 | %50.2 | %22.0 | 0.2270 |
| MS 2 & 2.5 Üst | 10 | 11 | 110 | 7 | 50 / 103 | %48.5 | %39.1 – %58.1 | %41.2 | %22.0 | 0.2163 |
| İY 1 | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %69.9 | %37.5 | 0.2047 |
| İY 1 | 3 | 11 | 33 | 2 | 21 / 31 | %67.7 | %50.1 – %81.4 | %64.6 | %37.5 | 0.2265 |
| İY 1 | 5 | 11 | 55 | 3 | 33 / 52 | %63.5 | %49.9 – %75.2 | %60.5 | %37.5 | 0.2357 |
| İY 1 | 10 | 11 | 110 | 6 | 61 / 104 | %58.7 | %49.0 – %67.6 | %54.6 | %37.5 | 0.2354 |
| İY X | 1 | 11 | 11 | 1 | 5 / 10 | %50.0 | %23.7 – %76.3 | %49.5 | %33.3 | 0.2333 |
| İY X | 3 | 11 | 33 | 7 | 13 / 26 | %50.0 | %32.1 – %67.9 | %47.8 | %33.3 | 0.2368 |
| İY X | 5 | 11 | 55 | 13 | 18 / 42 | %42.9 | %29.1 – %57.8 | %46.8 | %33.3 | 0.2351 |
| İY X | 10 | 11 | 110 | 18 | 38 / 92 | %41.3 | %31.8 – %51.5 | %44.7 | %33.3 | 0.2329 |
| İY 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %67.5 | %29.2 | 0.1174 |
| İY 2 | 3 | 11 | 33 | 1 | 25 / 32 | %78.1 | %61.2 – %89.0 | %60.6 | %29.2 | 0.2005 |
| İY 2 | 5 | 11 | 55 | 7 | 32 / 48 | %66.7 | %52.5 – %78.3 | %56.2 | %29.2 | 0.2151 |
| İY 2 | 10 | 11 | 110 | 13 | 52 / 97 | %53.6 | %43.7 – %63.2 | %48.1 | %29.2 | 0.2262 |
| İY 1.5 Üst | 1 | 11 | 11 | 0 | 5 / 11 | %45.5 | %21.3 – %72.0 | %57.8 | %34.7 | 0.2724 |
| İY 1.5 Üst | 3 | 11 | 33 | 0 | 15 / 33 | %45.5 | %29.8 – %62.0 | %54.0 | %34.7 | 0.2457 |
| İY 1.5 Üst | 5 | 11 | 55 | 2 | 22 / 53 | %41.5 | %29.3 – %54.9 | %52.2 | %34.7 | 0.2497 |
| İY 1.5 Üst | 10 | 11 | 110 | 5 | 41 / 105 | %39.0 | %30.3 – %48.6 | %48.9 | %34.7 | 0.2401 |
| İY KG Var | 1 | 11 | 11 | 2 | 2 / 9 | %22.2 | %6.3 – %54.7 | %31.3 | %16.8 | 0.1858 |
| İY KG Var | 3 | 11 | 33 | 4 | 7 / 29 | %24.1 | %12.2 – %42.1 | %29.9 | %16.8 | 0.1847 |
| İY KG Var | 5 | 11 | 55 | 4 | 11 / 51 | %21.6 | %12.5 – %34.6 | %28.8 | %16.8 | 0.1706 |
| İY KG Var | 10 | 11 | 110 | 7 | 23 / 103 | %22.3 | %15.4 – %31.3 | %27.0 | %16.8 | 0.1732 |
| İki Yarıda KG Var | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %13.3 | %5.3 | 0.0958 |
| İki Yarıda KG Var | 3 | 11 | 33 | 4 | 4 / 29 | %13.8 | %5.5 – %30.6 | %12.1 | %5.3 | 0.1206 |
| İki Yarıda KG Var | 5 | 11 | 55 | 4 | 5 / 51 | %9.8 | %4.3 – %21.0 | %11.3 | %5.3 | 0.0893 |
| İki Yarıda KG Var | 10 | 11 | 110 | 7 | 7 / 103 | %6.8 | %3.3 – %13.4 | %10.0 | %5.3 | 0.0646 |
| 5.5 Üst | 1 | 11 | 11 | 0 | 3 / 11 | %27.3 | %9.7 – %56.6 | %25.9 | %8.6 | 0.2208 |
| 5.5 Üst | 3 | 11 | 33 | 1 | 7 / 32 | %21.9 | %11.0 – %38.8 | %21.9 | %8.6 | 0.1673 |
| 5.5 Üst | 5 | 11 | 55 | 2 | 11 / 53 | %20.8 | %12.0 – %33.5 | %19.7 | %8.6 | 0.1628 |
| 5.5 Üst | 10 | 11 | 110 | 5 | 18 / 105 | %17.1 | %11.1 – %25.5 | %16.5 | %8.6 | 0.1421 |
| İY 1 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 1 / 3 | %33.3 | %6.1 – %79.2 | %38.2 | %12.9 | 0.2113 |
| İY 1 & İY 1.5 Üst | 3 | 3 | 9 | 0 | 1 / 9 | %11.1 | %2.0 – %43.5 | %32.2 | %12.9 | 0.1296 |
| İY 1 & İY 1.5 Üst | 5 | 3 | 15 | 1 | 2 / 14 | %14.3 | %4.0 – %39.9 | %29.2 | %12.9 | 0.1324 |
| İY 1 & İY 1.5 Üst | 10 | 3 | 30 | 2 | 5 / 28 | %17.9 | %7.9 – %35.6 | %23.4 | %12.9 | 0.1436 |
| İY X & İY 1.5 Üst | 1 | 3 | 3 | 0 | 0 / 3 | %0.0 | %0.0 – %56.2 | %14.5 | %5.7 | 0.0212 |
| İY X & İY 1.5 Üst | 3 | 3 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %14.1 | %5.7 | 0.0199 |
| İY X & İY 1.5 Üst | 5 | 3 | 15 | 2 | 0 / 13 | %0.0 | %0.0 – %22.8 | %13.8 | %5.7 | 0.0193 |
| İY X & İY 1.5 Üst | 10 | 3 | 30 | 4 | 1 / 26 | %3.8 | %0.7 – %18.9 | %13.2 | %5.7 | 0.0458 |
| İY 2 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 2 / 3 | %66.7 | %20.8 – %93.9 | %32.6 | %14.3 | 0.3643 |
| İY 2 & İY 1.5 Üst | 3 | 3 | 9 | 1 | 4 / 8 | %50.0 | %21.5 – %78.5 | %25.6 | %14.3 | 0.3054 |
| İY 2 & İY 1.5 Üst | 5 | 3 | 15 | 1 | 5 / 14 | %35.7 | %16.3 – %61.2 | %21.3 | %14.3 | 0.2317 |
| İY 2 & İY 1.5 Üst | 10 | 3 | 30 | 5 | 9 / 25 | %36.0 | %20.2 – %55.5 | %16.7 | %14.3 | 0.2581 |
| İY/MS 1/1 | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %67.6 | %27.4 | 0.2054 |
| İY/MS 1/1 | 3 | 11 | 33 | 2 | 20 / 31 | %64.5 | %46.9 – %78.9 | %61.7 | %27.4 | 0.2385 |
| İY/MS 1/1 | 5 | 11 | 55 | 3 | 31 / 52 | %59.6 | %46.1 – %71.8 | %56.9 | %27.4 | 0.2444 |
| İY/MS 1/1 | 10 | 11 | 110 | 5 | 53 / 105 | %50.5 | %41.1 – %59.9 | %49.6 | %27.4 | 0.2331 |
| İY/MS 1/0 | 1 | 11 | 11 | 1 | 2 / 10 | %20.0 | %5.7 – %51.0 | %6.3 | %6.3 | 0.1786 |
| İY/MS 1/0 | 3 | 11 | 33 | 4 | 3 / 29 | %10.3 | %3.6 – %26.4 | %6.2 | %6.3 | 0.0944 |
| İY/MS 1/0 | 5 | 11 | 55 | 7 | 5 / 48 | %10.4 | %4.5 – %22.2 | %6.2 | %6.3 | 0.0952 |
| İY/MS 1/0 | 10 | 11 | 110 | 14 | 9 / 96 | %9.4 | %5.0 – %16.9 | %6.1 | %6.3 | 0.0862 |
| İY/MS 1/2 | 1 | 11 | 11 | 2 | 2 / 9 | %22.2 | %6.3 – %54.7 | %4.7 | %3.8 | 0.2028 |
| İY/MS 1/2 | 3 | 11 | 33 | 6 | 2 / 27 | %7.4 | %2.1 – %23.4 | %4.5 | %3.8 | 0.0689 |
| İY/MS 1/2 | 5 | 11 | 55 | 8 | 3 / 47 | %6.4 | %2.2 – %17.2 | %4.4 | %3.8 | 0.0598 |
| İY/MS 1/2 | 10 | 11 | 110 | 14 | 4 / 96 | %4.2 | %1.6 – %10.2 | %4.0 | %3.8 | 0.0396 |
| İY/MS 0/1 | 1 | 11 | 11 | 0 | 3 / 11 | %27.3 | %9.7 – %56.6 | %21.6 | %11.9 | 0.2041 |
| İY/MS 0/1 | 3 | 11 | 33 | 2 | 9 / 31 | %29.0 | %16.1 – %46.6 | %20.9 | %11.9 | 0.2129 |
| İY/MS 0/1 | 5 | 11 | 55 | 3 | 11 / 52 | %21.2 | %12.2 – %34.0 | %20.4 | %11.9 | 0.1650 |
| İY/MS 0/1 | 10 | 11 | 110 | 6 | 21 / 104 | %20.2 | %13.6 – %28.9 | %19.4 | %11.9 | 0.1594 |
| İY/MS 0/0 | 1 | 11 | 11 | 1 | 2 / 10 | %20.0 | %5.7 – %51.0 | %22.5 | %11.9 | 0.1526 |
| İY/MS 0/0 | 3 | 11 | 33 | 6 | 6 / 27 | %22.2 | %10.6 – %40.8 | %21.0 | %11.9 | 0.1683 |
| İY/MS 0/0 | 5 | 11 | 55 | 11 | 9 / 44 | %20.5 | %11.2 – %34.5 | %19.9 | %11.9 | 0.1578 |
| İY/MS 0/0 | 10 | 11 | 110 | 17 | 16 / 93 | %17.2 | %10.9 – %26.1 | %18.2 | %11.9 | 0.1380 |
| İY/MS 0/2 | 1 | 11 | 11 | 1 | 2 / 10 | %20.0 | %5.7 – %51.0 | %22.2 | %9.5 | 0.1641 |
| İY/MS 0/2 | 3 | 11 | 33 | 5 | 6 / 28 | %21.4 | %10.2 – %39.5 | %21.1 | %9.5 | 0.1706 |
| İY/MS 0/2 | 5 | 11 | 55 | 7 | 10 / 48 | %20.8 | %11.7 – %34.3 | %20.3 | %9.5 | 0.1669 |
| İY/MS 0/2 | 10 | 11 | 110 | 18 | 16 / 92 | %17.4 | %11.0 – %26.4 | %19.0 | %9.5 | 0.1432 |
| İY/MS 2/1 | 1 | 11 | 11 | 0 | 0 / 11 | %0.0 | %0.0 – %25.9 | %4.6 | %3.0 | 0.0022 |
| İY/MS 2/1 | 3 | 11 | 33 | 2 | 1 / 31 | %3.2 | %0.6 – %16.2 | %4.5 | %3.0 | 0.0318 |
| İY/MS 2/1 | 5 | 11 | 55 | 5 | 2 / 50 | %4.0 | %1.1 – %13.5 | %4.4 | %3.0 | 0.0386 |
| İY/MS 2/1 | 10 | 11 | 110 | 10 | 3 / 100 | %3.0 | %1.0 – %8.5 | %4.1 | %3.0 | 0.0293 |
| İY/MS 2/0 | 1 | 11 | 11 | 1 | 1 / 10 | %10.0 | %1.8 – %40.4 | %6.1 | %6.3 | 0.0912 |
| İY/MS 2/0 | 3 | 11 | 33 | 4 | 3 / 29 | %10.3 | %3.6 – %26.4 | %6.0 | %6.3 | 0.0944 |
| İY/MS 2/0 | 5 | 11 | 55 | 7 | 5 / 48 | %10.4 | %4.5 – %22.2 | %6.0 | %6.3 | 0.0949 |
| İY/MS 2/0 | 10 | 11 | 110 | 15 | 8 / 95 | %8.4 | %4.3 – %15.7 | %5.9 | %6.3 | 0.0777 |
| İY/MS 2/2 | 1 | 11 | 11 | 0 | 10 / 11 | %90.9 | %62.3 – %98.4 | %64.9 | %19.8 | 0.1480 |
| İY/MS 2/2 | 3 | 11 | 33 | 2 | 22 / 31 | %71.0 | %53.4 – %83.9 | %58.0 | %19.8 | 0.2240 |
| İY/MS 2/2 | 5 | 11 | 55 | 7 | 28 / 48 | %58.3 | %44.3 – %71.2 | %52.0 | %19.8 | 0.2192 |
| İY/MS 2/2 | 10 | 11 | 110 | 15 | 42 / 95 | %44.2 | %34.6 – %54.2 | %42.8 | %19.8 | 0.2124 |

### 2026-12-22 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %90.5 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %83.2 | Tuttu |
| 3 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %82.8 | Tuttu |
| 4 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %71.5 | Tutmadı |
| 5 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %68.6 | Tuttu |
| 6 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %66.7 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %56.7 | Tuttu |
| 8 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %54.7 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %53.9 | Eksik |
| 10 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %53.2 | Tutmadı |

</details>

<details><summary>MS X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %37.5 | Tuttu |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %30.4 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %28.6 | Eksik |
| 4 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %28.1 | Tuttu |
| 5 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %27.0 | Eksik |
| 6 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %26.9 | Eksik |
| 7 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %26.6 | Tuttu |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %26.0 | Tuttu |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %25.2 | Tutmadı |
| 10 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %23.4 | Tutmadı |

</details>

<details><summary>MS 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %59.1 | Tuttu |
| 2 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %53.8 | Eksik |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %52.7 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %51.0 | Tuttu |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %35.5 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %27.4 | Tutmadı |
| 7 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %26.1 | Eksik |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %25.8 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %24.5 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %24.3 | Eksik |

</details>

<details><summary>2.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %78.6 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %71.0 | Tuttu |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %64.4 | Tuttu |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %62.5 | Tuttu |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %59.5 | Tutmadı |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %58.6 | Tuttu |
| 7 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %57.8 | Tutmadı |
| 8 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %55.0 | Tuttu |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %52.5 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %48.5 | Eksik |

</details>

<details><summary>KG Var • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %63.5 | Tuttu |
| 2 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %60.7 | Tuttu |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %59.8 | Tuttu |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %58.6 | Tutmadı |
| 5 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %57.5 | Tuttu |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %57.2 | Tuttu |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %56.0 | Tuttu |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %53.1 | Eksik |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %51.6 | Tuttu |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %49.4 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %53.6 | Tuttu |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %53.2 | Tuttu |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %50.3 | Tuttu |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %48.8 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %48.1 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %45.4 | Tuttu |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %43.8 | Tuttu |
| 8 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %43.7 | Tuttu |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %42.3 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %40.1 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %69.0 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %63.9 | Tuttu |
| 3 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %46.2 | Tuttu |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %38.8 | Tutmadı |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %38.4 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %30.8 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %29.8 | Tutmadı |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %29.4 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %28.3 | Eksik |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %14.4 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.5 | Tutmadı |
| 2 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %9.2 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.8 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %7.7 | Tutmadı |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %7.6 | Tutmadı |
| 6 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %7.4 | Tuttu |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.6 | Eksik |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.8 | Tuttu |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %5.5 | Tutmadı |
| 10 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %4.8 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %42.0 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %33.0 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %27.0 | Eksik |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %17.8 | Tutmadı |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %16.5 | Tuttu |
| 6 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %15.3 | Tutmadı |
| 7 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %14.4 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %13.6 | Eksik |
| 9 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.9 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %9.8 | Tutmadı |

</details>

<details><summary>İY 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %73.9 | Tuttu |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %64.0 | Tuttu |
| 3 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %63.2 | Tutmadı |
| 4 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %52.3 | Tutmadı |
| 5 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %50.5 | Tuttu |
| 6 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %49.8 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %43.0 | Tuttu |
| 8 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %41.6 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %41.5 | Eksik |
| 10 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %41.4 | Tutmadı |

</details>

<details><summary>İY X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %52.5 | Tuttu |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %47.8 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %46.2 | Eksik |
| 4 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %43.6 | Eksik |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %43.3 | Tutmadı |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %42.1 | Eksik |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %40.6 | Tutmadı |
| 8 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %39.8 | Tuttu |
| 9 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %39.2 | Tutmadı |
| 10 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %37.2 | Tutmadı |

</details>

<details><summary>İY 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %43.5 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %37.7 | Tutmadı |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %37.2 | Eksik |
| 4 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %36.9 | Eksik |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %25.5 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %24.4 | Tutmadı |
| 7 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %23.6 | Eksik |
| 8 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %22.6 | Tuttu |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %22.6 | Tutmadı |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %22.2 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %56.3 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %49.2 | Tutmadı |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %43.5 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %41.7 | Tuttu |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %39.9 | Tutmadı |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %39.4 | Tutmadı |
| 7 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %38.2 | Tutmadı |
| 8 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %36.4 | Tutmadı |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %34.9 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %32.2 | Eksik |

</details>

<details><summary>İY KG Var • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %26.0 | Tutmadı |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %25.8 | Tutmadı |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %23.8 | Tutmadı |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %23.1 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %22.9 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %21.4 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %20.7 | Tutmadı |
| 8 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %20.2 | Tutmadı |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %19.7 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %18.9 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.3 | Tutmadı |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %8.6 | Tutmadı |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %7.8 | Tutmadı |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %7.6 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.2 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.3 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.9 | Tutmadı |
| 8 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %5.2 | Tutmadı |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %5.2 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.0 | Eksik |

</details>

<details><summary>5.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %23.2 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %15.8 | Tutmadı |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %11.3 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %10.0 | Tuttu |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %8.7 | Tutmadı |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %8.3 | Tutmadı |
| 7 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %8.0 | Tutmadı |
| 8 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.7 | Tutmadı |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.9 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %4.7 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %41.3 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %37.2 | Tutmadı |
| 3 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %24.6 | Tutmadı |
| 4 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %20.5 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %20.2 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %15.8 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %15.0 | Tutmadı |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %14.6 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %14.1 | Eksik |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %7.8 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %13.7 | Tutmadı |
| 2 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %13.1 | Tutmadı |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %12.8 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.5 | Tutmadı |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %12.3 | Tutmadı |
| 6 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %12.1 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %11.4 | Eksik |
| 8 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %10.8 | Tutmadı |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %10.6 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %10.5 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %21.4 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %16.3 | Tutmadı |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %12.9 | Eksik |
| 4 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.3 | Tutmadı |
| 5 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %9.3 | Tutmadı |
| 6 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %7.8 | Tutmadı |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.1 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.8 | Eksik |
| 9 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %6.5 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %4.9 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %71.7 | Tuttu |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %60.5 | Tuttu |
| 3 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %60.1 | Tutmadı |
| 4 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %47.5 | Tutmadı |
| 5 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %45.2 | Tuttu |
| 6 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %43.9 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %35.8 | Tuttu |
| 8 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %34.2 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %33.8 | Eksik |
| 10 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %33.3 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %6.2 | Tuttu |
| 2 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.8 | Tutmadı |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %5.8 | Tutmadı |
| 4 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.7 | Tuttu |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.6 | Tutmadı |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.6 | Eksik |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.4 | Tuttu |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %5.4 | Tutmadı |
| 9 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %5.2 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %5.1 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %4.2 | Tutmadı |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %3.6 | Tutmadı |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %3.0 | Eksik |
| 4 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %2.7 | Eksik |
| 5 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %2.6 | Eksik |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %2.4 | Tutmadı |
| 7 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %2.4 | Tutmadı |
| 8 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %2.3 | Eksik |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %2.1 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %1.9 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %20.3 | Tutmadı |
| 2 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %19.7 | Tutmadı |
| 3 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %19.5 | Tutmadı |
| 4 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %19.3 | Tutmadı |
| 5 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %18.4 | Tutmadı |
| 6 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.9 | Tutmadı |
| 7 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %17.8 | Tutmadı |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %17.1 | Tutmadı |
| 9 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %16.5 | Eksik |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %16.4 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %26.1 | Tuttu |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %20.8 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %18.8 | Eksik |
| 4 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.4 | Tutmadı |
| 5 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %16.6 | Eksik |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %16.0 | Eksik |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %14.9 | Tutmadı |
| 8 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %14.4 | Tutmadı |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %14.2 | Tutmadı |
| 10 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %20.1 | Eksik |
| 2 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %19.0 | Eksik |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %18.1 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %17.0 | Tuttu |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %15.1 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %10.0 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %9.8 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %9.6 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %9.0 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %8.7 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %4.5 | Tutmadı |
| 2 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %4.4 | Tutmadı |
| 3 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %4.2 | Eksik |
| 4 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %4.0 | Eksik |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %4.0 | Tutmadı |
| 6 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %3.9 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %3.8 | Tutmadı |
| 8 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %3.8 | Tutmadı |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %3.7 | Tutmadı |
| 10 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %3.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %6.0 | Tutmadı |
| 2 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %5.6 | Tutmadı |
| 3 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.6 | Tutmadı |
| 4 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.5 | Tutmadı |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.4 | Tutmadı |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.4 | Eksik |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.2 | Tutmadı |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %5.2 | Tutmadı |
| 9 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %5.0 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %4.9 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %36.8 | Tuttu |
| 2 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %31.0 | Eksik |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %30.7 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %30.4 | Tutmadı |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %18.7 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %15.0 | Tutmadı |
| 7 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %14.5 | Eksik |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %13.9 | Tutmadı |
| 9 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %13.2 | Eksik |
| 10 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %13.0 | Tuttu |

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
| 18 | 2.5 Üst | 1 | 2 | 1/2 · 1/2 | 0.1959 · 0.1980 |
| 18 | 2.5 Üst | 3 | 3 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 18 | 2.5 Üst & KG Var | 1 | 2 | 0/2 · 0/2 | 0.2617 · 0.2626 |
| 18 | 2.5 Üst & KG Var | 3 | 3 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 18 | KG Var | 1 | 2 | 1/2 · 1/2 | 0.2831 · 0.2852 |
| 18 | KG Var | 3 | 3 | 1/3 · 1/3 | 0.3156 · 0.3167 |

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
| 18 | İlk 3 | 1/1 | 3 | 0 | 1 / 1 | 0 / 0 |
