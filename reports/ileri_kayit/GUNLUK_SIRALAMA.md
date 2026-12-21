# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-21

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 9 | 9 | 4 | 4 / 5 | %80.0 | %37.6 – %96.4 | %91.3 | %43.4 | 0.1679 |
| MS 1 | 3 | 9 | 27 | 7 | 17 / 20 | %85.0 | %64.0 – %94.8 | %86.2 | %43.4 | 0.1211 |
| MS 1 | 5 | 9 | 45 | 12 | 28 / 33 | %84.8 | %69.1 – %93.3 | %83.7 | %43.4 | 0.1200 |
| MS 1 | 10 | 9 | 90 | 28 | 48 / 62 | %77.4 | %65.6 – %86.0 | %78.1 | %43.4 | 0.1574 |
| MS X | 1 | 9 | 9 | 4 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.2 | %24.6 | 0.3135 |
| MS X | 3 | 9 | 27 | 10 | 8 / 17 | %47.1 | %26.2 – %69.0 | %33.1 | %24.6 | 0.2732 |
| MS X | 5 | 9 | 45 | 17 | 11 / 28 | %39.3 | %23.6 – %57.6 | %32.9 | %24.6 | 0.2443 |
| MS X | 10 | 9 | 90 | 29 | 22 / 61 | %36.1 | %25.2 – %48.6 | %31.2 | %24.6 | 0.2350 |
| MS 2 | 1 | 9 | 9 | 0 | 9 / 9 | %100.0 | %70.1 – %100.0 | %90.3 | %32.1 | 0.0119 |
| MS 2 | 3 | 9 | 27 | 5 | 19 / 22 | %86.4 | %66.7 – %95.3 | %85.1 | %32.1 | 0.1081 |
| MS 2 | 5 | 9 | 45 | 9 | 30 / 36 | %83.3 | %68.1 – %92.1 | %80.4 | %32.1 | 0.1254 |
| MS 2 | 10 | 9 | 90 | 21 | 50 / 69 | %72.5 | %61.0 – %81.6 | %71.3 | %32.1 | 0.1720 |
| 2.5 Üst | 1 | 9 | 9 | 2 | 4 / 7 | %57.1 | %25.0 – %84.2 | %82.1 | %55.5 | 0.2948 |
| 2.5 Üst | 3 | 9 | 27 | 3 | 18 / 24 | %75.0 | %55.1 – %88.0 | %78.0 | %55.5 | 0.1870 |
| 2.5 Üst | 5 | 9 | 45 | 7 | 27 / 38 | %71.1 | %55.2 – %83.0 | %76.4 | %55.5 | 0.2081 |
| 2.5 Üst | 10 | 9 | 90 | 18 | 51 / 72 | %70.8 | %59.5 – %80.1 | %72.8 | %55.5 | 0.2023 |
| KG Var | 1 | 9 | 9 | 2 | 5 / 7 | %71.4 | %35.9 – %91.8 | %68.6 | %56.8 | 0.2109 |
| KG Var | 3 | 9 | 27 | 5 | 13 / 22 | %59.1 | %38.7 – %76.7 | %67.5 | %56.8 | 0.2502 |
| KG Var | 5 | 9 | 45 | 8 | 23 / 37 | %62.2 | %46.1 – %75.9 | %66.7 | %56.8 | 0.2436 |
| KG Var | 10 | 9 | 90 | 21 | 44 / 69 | %63.8 | %52.0 – %74.1 | %64.5 | %56.8 | 0.2304 |
| 2.5 Üst & KG Var | 1 | 9 | 9 | 1 | 6 / 8 | %75.0 | %40.9 – %92.9 | %60.2 | %44.3 | 0.2319 |
| 2.5 Üst & KG Var | 3 | 9 | 27 | 5 | 13 / 22 | %59.1 | %38.7 – %76.7 | %59.1 | %44.3 | 0.2576 |
| 2.5 Üst & KG Var | 5 | 9 | 45 | 9 | 21 / 36 | %58.3 | %42.2 – %72.9 | %58.3 | %44.3 | 0.2405 |
| 2.5 Üst & KG Var | 10 | 9 | 90 | 20 | 38 / 70 | %54.3 | %42.7 – %65.4 | %55.6 | %44.3 | 0.2505 |
| MS 1 & 2.5 Üst | 1 | 9 | 9 | 2 | 4 / 7 | %57.1 | %25.0 – %84.2 | %73.9 | %27.2 | 0.2525 |
| MS 1 & 2.5 Üst | 3 | 9 | 27 | 5 | 12 / 22 | %54.5 | %34.7 – %73.1 | %65.5 | %27.2 | 0.2493 |
| MS 1 & 2.5 Üst | 5 | 9 | 45 | 9 | 20 / 36 | %55.6 | %39.6 – %70.5 | %62.3 | %27.2 | 0.2436 |
| MS 1 & 2.5 Üst | 10 | 9 | 90 | 21 | 34 / 69 | %49.3 | %37.8 – %60.8 | %55.4 | %27.2 | 0.2393 |
| MS X & 2.5 Üst | 1 | 9 | 9 | 2 | 1 / 7 | %14.3 | %2.6 – %51.3 | %10.6 | %7.6 | 0.1215 |
| MS X & 2.5 Üst | 3 | 9 | 27 | 5 | 1 / 22 | %4.5 | %0.8 – %21.8 | %10.2 | %7.6 | 0.0456 |
| MS X & 2.5 Üst | 5 | 9 | 45 | 8 | 4 / 37 | %10.8 | %4.3 – %24.7 | %9.9 | %7.6 | 0.0937 |
| MS X & 2.5 Üst | 10 | 9 | 90 | 21 | 7 / 69 | %10.1 | %5.0 – %19.5 | %9.3 | %7.6 | 0.0895 |
| MS 2 & 2.5 Üst | 1 | 9 | 9 | 2 | 7 / 7 | %100.0 | %64.6 – %100.0 | %68.6 | %20.7 | 0.1071 |
| MS 2 & 2.5 Üst | 3 | 9 | 27 | 5 | 16 / 22 | %72.7 | %51.8 – %86.8 | %60.6 | %20.7 | 0.1912 |
| MS 2 & 2.5 Üst | 5 | 9 | 45 | 9 | 24 / 36 | %66.7 | %50.3 – %79.8 | %55.5 | %20.7 | 0.2169 |
| MS 2 & 2.5 Üst | 10 | 9 | 90 | 19 | 34 / 71 | %47.9 | %36.7 – %59.3 | %46.3 | %20.7 | 0.2159 |
| İY 1 | 1 | 9 | 9 | 5 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %36.0 | 0.4033 |
| İY 1 | 3 | 9 | 27 | 7 | 12 / 20 | %60.0 | %38.7 – %78.1 | %66.5 | %36.0 | 0.2567 |
| İY 1 | 5 | 9 | 45 | 12 | 22 / 33 | %66.7 | %49.6 – %80.2 | %64.1 | %36.0 | 0.2399 |
| İY 1 | 10 | 9 | 90 | 29 | 38 / 61 | %62.3 | %49.7 – %73.4 | %59.4 | %36.0 | 0.2423 |
| İY X | 1 | 9 | 9 | 2 | 5 / 7 | %71.4 | %35.9 – %91.8 | %50.4 | %34.8 | 0.2358 |
| İY X | 3 | 9 | 27 | 10 | 9 / 17 | %52.9 | %31.0 – %73.8 | %49.1 | %34.8 | 0.2359 |
| İY X | 5 | 9 | 45 | 18 | 12 / 27 | %44.4 | %27.6 – %62.7 | %48.2 | %34.8 | 0.2317 |
| İY X | 10 | 9 | 90 | 35 | 25 / 55 | %45.5 | %33.0 – %58.5 | %47.0 | %34.8 | 0.2426 |
| İY 2 | 1 | 9 | 9 | 0 | 8 / 9 | %88.9 | %56.5 – %98.0 | %71.1 | %29.2 | 0.1491 |
| İY 2 | 3 | 9 | 27 | 4 | 18 / 23 | %78.3 | %58.1 – %90.3 | %64.7 | %29.2 | 0.1912 |
| İY 2 | 5 | 9 | 45 | 9 | 25 / 36 | %69.4 | %53.1 – %82.0 | %60.4 | %29.2 | 0.2047 |
| İY 2 | 10 | 9 | 90 | 23 | 40 / 67 | %59.7 | %47.7 – %70.6 | %53.2 | %29.2 | 0.2161 |
| İY 1.5 Üst | 1 | 9 | 9 | 2 | 2 / 7 | %28.6 | %8.2 – %64.1 | %59.5 | %38.3 | 0.2951 |
| İY 1.5 Üst | 3 | 9 | 27 | 4 | 11 / 23 | %47.8 | %29.2 – %67.0 | %55.2 | %38.3 | 0.2548 |
| İY 1.5 Üst | 5 | 9 | 45 | 9 | 14 / 36 | %38.9 | %24.8 – %55.1 | %53.5 | %38.3 | 0.2481 |
| İY 1.5 Üst | 10 | 9 | 90 | 20 | 30 / 70 | %42.9 | %31.9 – %54.5 | %50.4 | %38.3 | 0.2519 |
| İY KG Var | 1 | 9 | 9 | 4 | 1 / 5 | %20.0 | %3.6 – %62.4 | %30.2 | %20.9 | 0.1848 |
| İY KG Var | 3 | 9 | 27 | 8 | 2 / 19 | %10.5 | %2.9 – %31.4 | %29.3 | %20.9 | 0.1400 |
| İY KG Var | 5 | 9 | 45 | 12 | 6 / 33 | %18.2 | %8.6 – %34.4 | %28.9 | %20.9 | 0.1626 |
| İY KG Var | 10 | 9 | 90 | 23 | 12 / 67 | %17.9 | %10.6 – %28.7 | %27.2 | %20.9 | 0.1574 |
| İki Yarıda KG Var | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %12.5 | %5.5 | 0.0163 |
| İki Yarıda KG Var | 3 | 9 | 27 | 8 | 1 / 19 | %5.3 | %0.9 – %24.6 | %11.7 | %5.5 | 0.0576 |
| İki Yarıda KG Var | 5 | 9 | 45 | 12 | 2 / 33 | %6.1 | %1.7 – %19.6 | %11.4 | %5.5 | 0.0596 |
| İki Yarıda KG Var | 10 | 9 | 90 | 24 | 4 / 66 | %6.1 | %2.4 – %14.6 | %10.1 | %5.5 | 0.0594 |
| 5.5 Üst | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %27.8 | %8.0 | 0.0794 |
| 5.5 Üst | 3 | 9 | 27 | 3 | 6 / 24 | %25.0 | %12.0 – %44.9 | %23.0 | %8.0 | 0.1877 |
| 5.5 Üst | 5 | 9 | 45 | 7 | 7 / 38 | %18.4 | %9.2 – %33.4 | %21.3 | %8.0 | 0.1481 |
| 5.5 Üst | 10 | 9 | 90 | 18 | 13 / 72 | %18.1 | %10.9 – %28.5 | %18.0 | %8.0 | 0.1452 |
| İY 1 & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %46.9 | %14.6 | 0.2200 |
| İY 1 & İY 1.5 Üst | 3 | 2 | 6 | 3 | 0 / 3 | %0.0 | %0.0 – %56.2 | %37.0 | %14.6 | 0.1459 |
| İY 1 & İY 1.5 Üst | 5 | 2 | 10 | 5 | 0 / 5 | %0.0 | %0.0 – %43.4 | %36.0 | %14.6 | 0.1354 |
| İY 1 & İY 1.5 Üst | 10 | 2 | 20 | 12 | 1 / 8 | %12.5 | %2.2 – %47.1 | %34.1 | %14.6 | 0.1698 |
| İY X & İY 1.5 Üst | 1 | 2 | 2 | 2 | 0 / 0 | — | — | — | %7.3 | — |
| İY X & İY 1.5 Üst | 3 | 2 | 6 | 4 | 0 / 2 | %0.0 | %0.0 – %65.8 | %15.2 | %7.3 | 0.0232 |
| İY X & İY 1.5 Üst | 5 | 2 | 10 | 6 | 0 / 4 | %0.0 | %0.0 – %49.0 | %15.2 | %7.3 | 0.0230 |
| İY X & İY 1.5 Üst | 10 | 2 | 20 | 12 | 0 / 8 | %0.0 | %0.0 – %32.4 | %14.9 | %7.3 | 0.0222 |
| İY 2 & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.6 | %9.8 | 0.1265 |
| İY 2 & İY 1.5 Üst | 3 | 2 | 6 | 2 | 2 / 4 | %50.0 | %15.0 – %85.0 | %32.2 | %9.8 | 0.2750 |
| İY 2 & İY 1.5 Üst | 5 | 2 | 10 | 4 | 3 / 6 | %50.0 | %18.8 – %81.2 | %29.5 | %9.8 | 0.2961 |
| İY 2 & İY 1.5 Üst | 10 | 2 | 20 | 11 | 3 / 9 | %33.3 | %12.1 – %64.6 | %26.2 | %9.8 | 0.2103 |
| İY/MS 1/1 | 1 | 9 | 9 | 5 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %25.9 | 0.3836 |
| İY/MS 1/1 | 3 | 9 | 27 | 7 | 12 / 20 | %60.0 | %38.7 – %78.1 | %63.9 | %25.9 | 0.2554 |
| İY/MS 1/1 | 5 | 9 | 45 | 11 | 19 / 34 | %55.9 | %39.5 – %71.1 | %60.6 | %25.9 | 0.2535 |
| İY/MS 1/1 | 10 | 9 | 90 | 29 | 31 / 61 | %50.8 | %38.6 – %62.9 | %55.7 | %25.9 | 0.2469 |
| İY/MS 1/0 | 1 | 9 | 9 | 4 | 0 / 5 | %0.0 | %0.0 – %43.4 | %6.4 | %6.5 | 0.0040 |
| İY/MS 1/0 | 3 | 9 | 27 | 9 | 0 / 18 | %0.0 | %0.0 – %17.6 | %6.3 | %6.5 | 0.0040 |
| İY/MS 1/0 | 5 | 9 | 45 | 13 | 0 / 32 | %0.0 | %0.0 – %10.7 | %6.3 | %6.5 | 0.0039 |
| İY/MS 1/0 | 10 | 9 | 90 | 27 | 3 / 63 | %4.8 | %1.6 – %13.1 | %6.2 | %6.5 | 0.0457 |
| İY/MS 1/2 | 1 | 9 | 9 | 3 | 1 / 6 | %16.7 | %3.0 – %56.4 | %4.8 | %3.6 | 0.1533 |
| İY/MS 1/2 | 3 | 9 | 27 | 7 | 1 / 20 | %5.0 | %0.9 – %23.6 | %4.5 | %3.6 | 0.0474 |
| İY/MS 1/2 | 5 | 9 | 45 | 11 | 2 / 34 | %5.9 | %1.6 – %19.1 | %4.4 | %3.6 | 0.0556 |
| İY/MS 1/2 | 10 | 9 | 90 | 21 | 3 / 69 | %4.3 | %1.5 – %12.0 | %4.1 | %3.6 | 0.0414 |
| İY/MS 0/1 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.3 | %14.9 | 0.0499 |
| İY/MS 0/1 | 3 | 9 | 27 | 5 | 5 / 22 | %22.7 | %10.1 – %43.4 | %21.4 | %14.9 | 0.1779 |
| İY/MS 0/1 | 5 | 9 | 45 | 13 | 8 / 32 | %25.0 | %13.3 – %42.1 | %21.0 | %14.9 | 0.1910 |
| İY/MS 0/1 | 10 | 9 | 90 | 27 | 14 / 63 | %22.2 | %13.7 – %33.9 | %20.1 | %14.9 | 0.1744 |
| İY/MS 0/0 | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %23.2 | %11.3 | 0.2517 |
| İY/MS 0/0 | 3 | 9 | 27 | 11 | 4 / 16 | %25.0 | %10.2 – %49.5 | %22.2 | %11.3 | 0.1829 |
| İY/MS 0/0 | 5 | 9 | 45 | 20 | 4 / 25 | %16.0 | %6.4 – %34.7 | %21.5 | %11.3 | 0.1323 |
| İY/MS 0/0 | 10 | 9 | 90 | 33 | 10 / 57 | %17.5 | %9.8 – %29.4 | %20.1 | %11.3 | 0.1437 |
| İY/MS 0/2 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.8 | %8.6 | 0.0519 |
| İY/MS 0/2 | 3 | 9 | 27 | 9 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.9 | %8.6 | 0.1421 |
| İY/MS 0/2 | 5 | 9 | 45 | 11 | 6 / 34 | %17.6 | %8.3 – %33.5 | %21.2 | %8.6 | 0.1467 |
| İY/MS 0/2 | 10 | 9 | 90 | 24 | 12 / 66 | %18.2 | %10.7 – %29.1 | %20.1 | %8.6 | 0.1495 |
| İY/MS 2/1 | 1 | 9 | 9 | 4 | 0 / 5 | %0.0 | %0.0 – %43.4 | %4.6 | %2.6 | 0.0021 |
| İY/MS 2/1 | 3 | 9 | 27 | 10 | 0 / 17 | %0.0 | %0.0 – %18.4 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 5 | 9 | 45 | 16 | 0 / 29 | %0.0 | %0.0 – %11.7 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 10 | 9 | 90 | 28 | 3 / 62 | %4.8 | %1.7 – %13.3 | %4.2 | %2.6 | 0.0464 |
| İY/MS 2/0 | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.2 | %6.8 | 0.0038 |
| İY/MS 2/0 | 3 | 9 | 27 | 9 | 3 / 18 | %16.7 | %5.8 – %39.2 | %6.1 | %6.8 | 0.1499 |
| İY/MS 2/0 | 5 | 9 | 45 | 12 | 3 / 33 | %9.1 | %3.1 – %23.6 | %6.0 | %6.8 | 0.0834 |
| İY/MS 2/0 | 10 | 9 | 90 | 28 | 5 / 62 | %8.1 | %3.5 – %17.5 | %6.0 | %6.8 | 0.0745 |
| İY/MS 2/2 | 1 | 9 | 9 | 0 | 8 / 9 | %88.9 | %56.5 – %98.0 | %69.2 | %19.8 | 0.1579 |
| İY/MS 2/2 | 3 | 9 | 27 | 4 | 16 / 23 | %69.6 | %49.1 – %84.4 | %61.9 | %19.8 | 0.2116 |
| İY/MS 2/2 | 5 | 9 | 45 | 9 | 22 / 36 | %61.1 | %44.9 – %75.2 | %57.0 | %19.8 | 0.2151 |
| İY/MS 2/2 | 10 | 9 | 90 | 23 | 34 / 67 | %50.7 | %39.1 – %62.3 | %48.7 | %19.8 | 0.2164 |

### 2026-12-21 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %85.5 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %76.4 | Eksik |
| 3 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %74.2 | Tuttu |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %64.9 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %60.2 | Eksik |
| 6 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %50.5 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %50.3 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %47.4 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %46.5 | Eksik |
| 10 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %46.3 | Eksik |

</details>

<details><summary>MS X • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %29.9 | Eksik |
| 2 | 202612211200-al-jeel-al-bukayriyah | 21.12 10.25 | 15.00 | %29.8 | Eksik |
| 3 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %29.6 | Eksik |
| 4 | 202612211300-asteras-tripolis-ii-panionios-gss | 21.12 04.40 | 16.00 | %28.8 | Eksik |
| 5 | 202612211100-hai-phong-tp-ho-chi-minh-city-police-fc | 21.12 04.40 | 14.00 | %28.8 | Eksik |
| 6 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %28.6 | Eksik |
| 7 | 202612211100-bac-ninh-fc-dong-a-thanh-hoa | 21.12 04.40 | 14.00 | %28.4 | Tutmadı |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %28.2 | Eksik |
| 9 | 202612211215-ha-noi-fc-nam-dinh | 21.12 07.55 | 15.15 | %27.4 | Tutmadı |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %26.4 | Eksik |

</details>

<details><summary>MS 2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %90.9 | Tuttu |
| 2 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %87.4 | Eksik |
| 3 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %77.5 | Eksik |
| 4 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %75.6 | Eksik |
| 5 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %75.1 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %74.7 | Eksik |
| 7 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %63.4 | Eksik |
| 8 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %61.6 | Eksik |
| 9 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %57.1 | Eksik |
| 10 | 202612211300-asteras-tripolis-ii-panionios-gss | 21.12 04.40 | 16.00 | %52.9 | Eksik |

</details>

<details><summary>2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %76.0 | Eksik |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %72.0 | Tuttu |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %68.6 | Eksik |
| 4 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %65.6 | Eksik |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %64.8 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %63.6 | Eksik |
| 7 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %62.9 | Eksik |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %62.5 | Eksik |
| 9 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %61.0 | Eksik |
| 10 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %58.8 | Eksik |

</details>

<details><summary>KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %67.1 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %64.9 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %64.4 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %64.2 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %63.5 | Eksik |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %61.8 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %60.2 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %57.5 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %57.4 | Eksik |
| 10 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %57.1 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %58.0 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %55.1 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %54.2 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %53.4 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %53.1 | Eksik |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %52.8 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %49.1 | Eksik |
| 8 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %45.6 | Eksik |
| 9 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %44.9 | Eksik |
| 10 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %44.3 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %48.1 | Eksik |
| 2 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %44.3 | Tutmadı |
| 3 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %44.3 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %42.5 | Eksik |
| 5 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %34.0 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %33.0 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %32.8 | Eksik |
| 8 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %32.7 | Eksik |
| 9 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %32.3 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %28.8 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %10.6 | Eksik |
| 2 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.2 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.5 | Eksik |
| 6 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.5 | Eksik |
| 7 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.3 | Eksik |
| 8 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %8.2 | Eksik |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %8.2 | Eksik |
| 10 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %7.4 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %70.3 | Eksik |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %68.8 | Tuttu |
| 3 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %51.9 | Eksik |
| 4 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %51.1 | Eksik |
| 5 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %38.8 | Eksik |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %35.8 | Eksik |
| 7 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %34.5 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.8 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.7 | Eksik |
| 10 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %21.1 | Eksik |

</details>

<details><summary>İY 1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %67.0 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %55.3 | Eksik |
| 3 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %53.1 | Tuttu |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %47.6 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %46.2 | Eksik |
| 6 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Eksik |
| 7 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %38.4 | Eksik |
| 8 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %37.4 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %37.2 | Eksik |
| 10 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %36.9 | Eksik |

</details>

<details><summary>İY X • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211300-asteras-tripolis-ii-panionios-gss | 21.12 04.40 | 16.00 | %46.2 | Eksik |
| 2 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %45.2 | Eksik |
| 3 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %44.0 | Eksik |
| 4 | 202612211200-al-jeel-al-bukayriyah | 21.12 10.25 | 15.00 | %43.1 | Eksik |
| 5 | 202612211100-bac-ninh-fc-dong-a-thanh-hoa | 21.12 04.40 | 14.00 | %42.8 | Tutmadı |
| 6 | 202612211100-hai-phong-tp-ho-chi-minh-city-police-fc | 21.12 04.40 | 14.00 | %42.0 | Eksik |
| 7 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %41.9 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %41.5 | Eksik |
| 9 | 202612211225-al-orubah-al-wehda-mecca | 21.12 07.55 | 15.25 | %41.1 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %41.1 | Eksik |

</details>

<details><summary>İY 2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %68.1 | Tuttu |
| 2 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %66.1 | Eksik |
| 3 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %55.0 | Eksik |
| 4 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %55.0 | Eksik |
| 5 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %54.0 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %53.8 | Eksik |
| 7 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %44.2 | Eksik |
| 8 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %43.2 | Eksik |
| 9 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.9 | Eksik |
| 10 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %39.7 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %52.5 | Eksik |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %49.0 | Tuttu |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %46.6 | Eksik |
| 4 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %45.1 | Eksik |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %43.6 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %42.9 | Eksik |
| 7 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %42.5 | Eksik |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %42.0 | Eksik |
| 9 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %40.5 | Eksik |
| 10 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Eksik |

</details>

<details><summary>İY KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %28.5 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %26.7 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %26.3 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %26.1 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %25.9 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %25.7 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %23.1 | Eksik |
| 8 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %21.6 | Eksik |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.2 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %20.8 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %11.1 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %9.6 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %9.3 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.1 | Eksik |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.9 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %7.6 | Eksik |
| 8 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %6.4 | Eksik |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.2 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.1 | Eksik |

</details>

<details><summary>5.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.4 | Eksik |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %15.9 | Tutmadı |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %13.8 | Eksik |
| 4 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %12.0 | Eksik |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %10.8 | Eksik |
| 7 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.5 | Eksik |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.2 | Eksik |
| 9 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %9.0 | Eksik |
| 10 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.4 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %26.4 | Eksik |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %24.1 | Eksik |
| 3 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %23.8 | Tutmadı |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %22.1 | Eksik |
| 5 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %17.7 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %17.4 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %17.4 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %17.3 | Eksik |
| 9 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %16.4 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %14.5 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %14.6 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %14.2 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %14.0 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %14.0 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %13.8 | Eksik |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %13.3 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %12.8 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %12.5 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %12.4 | Eksik |
| 10 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %12.3 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %40.9 | Eksik |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %40.3 | Tuttu |
| 3 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %27.5 | Eksik |
| 4 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %27.2 | Eksik |
| 5 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %20.6 | Eksik |
| 6 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %17.9 | Eksik |
| 7 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %17.7 | Eksik |
| 8 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.8 | Eksik |
| 10 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %10.8 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %64.0 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %51.6 | Eksik |
| 3 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %49.2 | Tuttu |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %41.8 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %39.2 | Eksik |
| 6 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %30.8 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %30.7 | Eksik |
| 8 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %28.5 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %28.5 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %28.4 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %6.3 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.3 | Eksik |
| 3 | 202612211200-al-jeel-al-bukayriyah | 21.12 10.25 | 15.00 | %6.3 | Eksik |
| 4 | 202612211100-hai-phong-tp-ho-chi-minh-city-police-fc | 21.12 04.40 | 14.00 | %6.2 | Eksik |
| 5 | 202612211215-ha-noi-fc-nam-dinh | 21.12 07.55 | 15.15 | %6.2 | Tutmadı |
| 6 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.2 | Eksik |
| 7 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %6.0 | Eksik |
| 8 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %6.0 | Eksik |
| 9 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %6.0 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.9 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %4.4 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %4.1 | Eksik |
| 3 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %4.0 | Eksik |
| 4 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %3.9 | Eksik |
| 5 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %3.9 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %3.9 | Eksik |
| 7 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %3.8 | Eksik |
| 8 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %3.6 | Eksik |
| 9 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %3.5 | Eksik |
| 10 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %3.4 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %22.0 | Tutmadı |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %21.6 | Eksik |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %19.4 | Eksik |
| 4 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %17.6 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %16.9 | Eksik |
| 6 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %16.3 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %15.9 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.8 | Eksik |
| 9 | 202612211100-bac-ninh-fc-dong-a-thanh-hoa | 21.12 04.40 | 14.00 | %15.0 | Tutmadı |
| 10 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %14.8 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211300-asteras-tripolis-ii-panionios-gss | 21.12 04.40 | 16.00 | %18.8 | Eksik |
| 2 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %18.4 | Eksik |
| 3 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %18.0 | Eksik |
| 4 | 202612211200-al-jeel-al-bukayriyah | 21.12 10.25 | 15.00 | %17.5 | Eksik |
| 5 | 202612211100-bac-ninh-fc-dong-a-thanh-hoa | 21.12 04.40 | 14.00 | %16.8 | Tutmadı |
| 6 | 202612211100-hai-phong-tp-ho-chi-minh-city-police-fc | 21.12 04.40 | 14.00 | %16.5 | Eksik |
| 7 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %16.4 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %16.0 | Eksik |
| 9 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.2 | Eksik |
| 10 | 202612211215-ha-noi-fc-nam-dinh | 21.12 07.55 | 15.15 | %15.2 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %22.5 | Eksik |
| 2 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %21.5 | Eksik |
| 3 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %21.3 | Eksik |
| 4 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %21.1 | Eksik |
| 5 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %21.1 | Tutmadı |
| 6 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %20.7 | Eksik |
| 7 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %20.5 | Eksik |
| 8 | 202612211300-asteras-tripolis-ii-panionios-gss | 21.12 04.40 | 16.00 | %19.8 | Eksik |
| 9 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.7 | Eksik |
| 10 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %19.0 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %4.2 | Eksik |
| 2 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %4.0 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %3.7 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %3.7 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %3.7 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %3.7 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %3.7 | Eksik |
| 8 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %3.4 | Eksik |
| 9 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %3.2 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %3.1 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %6.0 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.0 | Eksik |
| 3 | 202612211200-al-jeel-al-bukayriyah | 21.12 10.25 | 15.00 | %6.0 | Eksik |
| 4 | 202612211100-hai-phong-tp-ho-chi-minh-city-police-fc | 21.12 04.40 | 14.00 | %6.0 | Eksik |
| 5 | 202612211215-ha-noi-fc-nam-dinh | 21.12 07.55 | 15.15 | %6.0 | Tutmadı |
| 6 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.0 | Eksik |
| 7 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %5.8 | Eksik |
| 8 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %5.8 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.7 | Eksik |
| 10 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %66.6 | Tuttu |
| 2 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %63.8 | Eksik |
| 3 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %51.5 | Eksik |
| 4 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %50.8 | Eksik |
| 5 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %49.9 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %49.6 | Eksik |
| 7 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %38.9 | Eksik |
| 8 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %37.6 | Eksik |
| 9 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %34.5 | Eksik |
| 10 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %31.3 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-21

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 10 | 10 | 2 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %42.0 | 0.0169 |
| MS 1 | 3 | 10 | 30 | 6 | 21 / 24 | %87.5 | %69.0 – %95.7 | %84.2 | %42.0 | 0.1049 |
| MS 1 | 5 | 10 | 50 | 11 | 33 / 39 | %84.6 | %70.3 – %92.8 | %81.4 | %42.0 | 0.1151 |
| MS 1 | 10 | 10 | 100 | 26 | 56 / 74 | %75.7 | %64.8 – %84.0 | %74.7 | %42.0 | 0.1510 |
| MS X | 1 | 10 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %33.1 | %25.3 | 0.2722 |
| MS X | 3 | 10 | 30 | 10 | 10 / 20 | %50.0 | %29.9 – %70.1 | %32.0 | %25.3 | 0.2911 |
| MS X | 5 | 10 | 50 | 16 | 16 / 34 | %47.1 | %31.5 – %63.3 | %31.2 | %25.3 | 0.2776 |
| MS X | 10 | 10 | 100 | 24 | 30 / 76 | %39.5 | %29.2 – %50.7 | %29.8 | %25.3 | 0.2476 |
| MS 2 | 1 | 10 | 10 | 1 | 9 / 9 | %100.0 | %70.1 – %100.0 | %89.1 | %32.7 | 0.0158 |
| MS 2 | 3 | 10 | 30 | 5 | 22 / 25 | %88.0 | %70.0 – %95.8 | %83.0 | %32.7 | 0.1045 |
| MS 2 | 5 | 10 | 50 | 10 | 32 / 40 | %80.0 | %65.2 – %89.5 | %77.8 | %32.7 | 0.1329 |
| MS 2 | 10 | 10 | 100 | 25 | 50 / 75 | %66.7 | %55.4 – %76.3 | %67.8 | %32.7 | 0.1849 |
| 2.5 Üst | 1 | 10 | 10 | 1 | 6 / 9 | %66.7 | %35.4 – %87.9 | %81.5 | %55.1 | 0.2386 |
| 2.5 Üst | 3 | 10 | 30 | 5 | 17 / 25 | %68.0 | %48.4 – %82.8 | %78.6 | %55.1 | 0.2223 |
| 2.5 Üst | 5 | 10 | 50 | 8 | 27 / 42 | %64.3 | %49.2 – %77.0 | %76.3 | %55.1 | 0.2367 |
| 2.5 Üst | 10 | 10 | 100 | 20 | 54 / 80 | %67.5 | %56.6 – %76.8 | %73.1 | %55.1 | 0.2206 |
| KG Var | 1 | 10 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %71.4 | %53.0 | 0.3199 |
| KG Var | 3 | 10 | 30 | 7 | 15 / 23 | %65.2 | %44.9 – %81.2 | %68.8 | %53.0 | 0.2351 |
| KG Var | 5 | 10 | 50 | 11 | 21 / 39 | %53.8 | %38.6 – %68.4 | %67.4 | %53.0 | 0.2616 |
| KG Var | 10 | 10 | 100 | 21 | 52 / 79 | %65.8 | %54.8 – %75.3 | %65.0 | %53.0 | 0.2312 |
| 2.5 Üst & KG Var | 1 | 10 | 10 | 3 | 4 / 7 | %57.1 | %25.0 – %84.2 | %63.6 | %39.7 | 0.2654 |
| 2.5 Üst & KG Var | 3 | 10 | 30 | 7 | 10 / 23 | %43.5 | %25.6 – %63.2 | %60.9 | %39.7 | 0.2754 |
| 2.5 Üst & KG Var | 5 | 10 | 50 | 11 | 17 / 39 | %43.6 | %29.3 – %59.0 | %59.3 | %39.7 | 0.2699 |
| 2.5 Üst & KG Var | 10 | 10 | 100 | 19 | 40 / 81 | %49.4 | %38.8 – %60.0 | %56.1 | %39.7 | 0.2582 |
| MS 1 & 2.5 Üst | 1 | 10 | 10 | 1 | 5 / 9 | %55.6 | %26.7 – %81.1 | %71.2 | %26.0 | 0.2590 |
| MS 1 & 2.5 Üst | 3 | 10 | 30 | 5 | 13 / 25 | %52.0 | %33.5 – %70.0 | %64.5 | %26.0 | 0.2517 |
| MS 1 & 2.5 Üst | 5 | 10 | 50 | 10 | 22 / 40 | %55.0 | %39.8 – %69.3 | %60.4 | %26.0 | 0.2406 |
| MS 1 & 2.5 Üst | 10 | 10 | 100 | 22 | 39 / 78 | %50.0 | %39.2 – %60.8 | %53.1 | %26.0 | 0.2304 |
| MS X & 2.5 Üst | 1 | 10 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %11.6 | %7.3 | 0.3428 |
| MS X & 2.5 Üst | 3 | 10 | 30 | 7 | 4 / 23 | %17.4 | %7.0 – %37.1 | %10.5 | %7.3 | 0.1450 |
| MS X & 2.5 Üst | 5 | 10 | 50 | 11 | 7 / 39 | %17.9 | %9.0 – %32.7 | %10.1 | %7.3 | 0.1503 |
| MS X & 2.5 Üst | 10 | 10 | 100 | 23 | 10 / 77 | %13.0 | %7.2 – %22.3 | %9.2 | %7.3 | 0.1111 |
| MS 2 & 2.5 Üst | 1 | 10 | 10 | 2 | 7 / 8 | %87.5 | %52.9 – %97.8 | %69.2 | %21.8 | 0.1369 |
| MS 2 & 2.5 Üst | 3 | 10 | 30 | 7 | 16 / 23 | %69.6 | %49.1 – %84.4 | %60.1 | %21.8 | 0.1829 |
| MS 2 & 2.5 Üst | 5 | 10 | 50 | 12 | 25 / 38 | %65.8 | %49.9 – %78.8 | %54.5 | %21.8 | 0.2107 |
| MS 2 & 2.5 Üst | 10 | 10 | 100 | 21 | 41 / 79 | %51.9 | %41.1 – %62.6 | %44.4 | %21.8 | 0.2221 |
| İY 1 | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %36.9 | 0.2428 |
| İY 1 | 3 | 10 | 30 | 5 | 17 / 25 | %68.0 | %48.4 – %82.8 | %64.9 | %36.9 | 0.2261 |
| İY 1 | 5 | 10 | 50 | 12 | 24 / 38 | %63.2 | %47.3 – %76.6 | %62.1 | %36.9 | 0.2373 |
| İY 1 | 10 | 10 | 100 | 26 | 43 / 74 | %58.1 | %46.7 – %68.7 | %56.5 | %36.9 | 0.2365 |
| İY X | 1 | 10 | 10 | 1 | 4 / 9 | %44.4 | %18.9 – %73.3 | %49.1 | %34.5 | 0.2341 |
| İY X | 3 | 10 | 30 | 8 | 10 / 22 | %45.5 | %26.9 – %65.3 | %47.8 | %34.5 | 0.2372 |
| İY X | 5 | 10 | 50 | 16 | 14 / 34 | %41.2 | %26.4 – %57.8 | %47.0 | %34.5 | 0.2374 |
| İY X | 10 | 10 | 100 | 29 | 29 / 71 | %40.8 | %30.2 – %52.5 | %45.2 | %34.5 | 0.2347 |
| İY 2 | 1 | 10 | 10 | 1 | 9 / 9 | %100.0 | %70.1 – %100.0 | %70.4 | %28.7 | 0.0952 |
| İY 2 | 3 | 10 | 30 | 4 | 21 / 26 | %80.8 | %62.1 – %91.5 | %62.8 | %28.7 | 0.1947 |
| İY 2 | 5 | 10 | 50 | 11 | 26 / 39 | %66.7 | %51.0 – %79.4 | %58.4 | %28.7 | 0.2120 |
| İY 2 | 10 | 10 | 100 | 26 | 41 / 74 | %55.4 | %44.1 – %66.2 | %50.3 | %28.7 | 0.2248 |
| İY 1.5 Üst | 1 | 10 | 10 | 1 | 3 / 9 | %33.3 | %12.1 – %64.6 | %58.6 | %34.5 | 0.2866 |
| İY 1.5 Üst | 3 | 10 | 30 | 4 | 12 / 26 | %46.2 | %28.8 – %64.5 | %55.2 | %34.5 | 0.2542 |
| İY 1.5 Üst | 5 | 10 | 50 | 8 | 16 / 42 | %38.1 | %25.0 – %53.2 | %53.4 | %34.5 | 0.2538 |
| İY 1.5 Üst | 10 | 10 | 100 | 21 | 33 / 79 | %41.8 | %31.5 – %52.8 | %50.7 | %34.5 | 0.2501 |
| İY KG Var | 1 | 10 | 10 | 3 | 2 / 7 | %28.6 | %8.2 – %64.1 | %32.4 | %15.9 | 0.2176 |
| İY KG Var | 3 | 10 | 30 | 8 | 5 / 22 | %22.7 | %10.1 – %43.4 | %30.9 | %15.9 | 0.1831 |
| İY KG Var | 5 | 10 | 50 | 12 | 9 / 38 | %23.7 | %13.0 – %39.2 | %29.8 | %15.9 | 0.1842 |
| İY KG Var | 10 | 10 | 100 | 19 | 18 / 81 | %22.2 | %14.5 – %32.4 | %27.7 | %15.9 | 0.1733 |
| İki Yarıda KG Var | 1 | 10 | 10 | 3 | 1 / 7 | %14.3 | %2.6 – %51.3 | %14.1 | %4.7 | 0.1202 |
| İki Yarıda KG Var | 3 | 10 | 30 | 8 | 3 / 22 | %13.6 | %4.7 – %33.3 | %12.9 | %4.7 | 0.1193 |
| İki Yarıda KG Var | 5 | 10 | 50 | 12 | 3 / 38 | %7.9 | %2.7 – %20.8 | %12.0 | %4.7 | 0.0742 |
| İki Yarıda KG Var | 10 | 10 | 100 | 19 | 5 / 81 | %6.2 | %2.7 – %13.6 | %10.5 | %4.7 | 0.0602 |
| 5.5 Üst | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %26.9 | %7.8 | 0.1322 |
| 5.5 Üst | 3 | 10 | 30 | 5 | 5 / 25 | %20.0 | %8.9 – %39.1 | %23.4 | %7.8 | 0.1602 |
| 5.5 Üst | 5 | 10 | 50 | 8 | 7 / 42 | %16.7 | %8.3 – %30.6 | %21.0 | %7.8 | 0.1368 |
| 5.5 Üst | 10 | 10 | 100 | 21 | 13 / 79 | %16.5 | %9.9 – %26.1 | %18.1 | %7.8 | 0.1381 |
| İY 1 & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %46.9 | %17.1 | 0.2200 |
| İY 1 & İY 1.5 Üst | 3 | 2 | 6 | 4 | 0 / 2 | %0.0 | %0.0 – %65.8 | %41.1 | %17.1 | 0.1722 |
| İY 1 & İY 1.5 Üst | 5 | 2 | 10 | 6 | 1 / 4 | %25.0 | %4.6 – %69.9 | %35.6 | %17.1 | 0.2294 |
| İY 1 & İY 1.5 Üst | 10 | 2 | 20 | 11 | 3 / 9 | %33.3 | %12.1 – %64.6 | %29.3 | %17.1 | 0.2436 |
| İY X & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %2.9 | 0.0233 |
| İY X & İY 1.5 Üst | 3 | 2 | 6 | 4 | 0 / 2 | %0.0 | %0.0 – %65.8 | %15.0 | %2.9 | 0.0226 |
| İY X & İY 1.5 Üst | 5 | 2 | 10 | 6 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.7 | %2.9 | 0.0217 |
| İY X & İY 1.5 Üst | 10 | 2 | 20 | 11 | 1 / 9 | %11.1 | %2.0 – %43.5 | %14.1 | %2.9 | 0.1017 |
| İY 2 & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.6 | %5.7 | 0.1265 |
| İY 2 & İY 1.5 Üst | 3 | 2 | 6 | 3 | 1 / 3 | %33.3 | %6.1 – %79.2 | %27.9 | %5.7 | 0.2677 |
| İY 2 & İY 1.5 Üst | 5 | 2 | 10 | 5 | 1 / 5 | %20.0 | %3.6 – %62.4 | %24.6 | %5.7 | 0.1762 |
| İY 2 & İY 1.5 Üst | 10 | 2 | 20 | 12 | 2 / 8 | %25.0 | %7.1 – %59.1 | %20.7 | %5.7 | 0.2062 |
| İY/MS 1/1 | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %26.7 | 0.2415 |
| İY/MS 1/1 | 3 | 10 | 30 | 5 | 16 / 25 | %64.0 | %44.5 – %79.8 | %62.1 | %26.7 | 0.2398 |
| İY/MS 1/1 | 5 | 10 | 50 | 13 | 21 / 37 | %56.8 | %40.9 – %71.3 | %59.2 | %26.7 | 0.2438 |
| İY/MS 1/1 | 10 | 10 | 100 | 26 | 35 / 74 | %47.3 | %36.3 – %58.5 | %52.0 | %26.7 | 0.2292 |
| İY/MS 1/0 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.3 | %6.3 | 0.0040 |
| İY/MS 1/0 | 3 | 10 | 30 | 7 | 1 / 23 | %4.3 | %0.8 – %21.0 | %6.3 | %6.3 | 0.0421 |
| İY/MS 1/0 | 5 | 10 | 50 | 13 | 2 / 37 | %5.4 | %1.5 – %17.7 | %6.2 | %6.3 | 0.0512 |
| İY/MS 1/0 | 10 | 10 | 100 | 30 | 4 / 70 | %5.7 | %2.2 – %13.8 | %6.1 | %6.3 | 0.0540 |
| İY/MS 1/2 | 1 | 10 | 10 | 4 | 2 / 6 | %33.3 | %9.7 – %70.0 | %4.8 | %3.9 | 0.3031 |
| İY/MS 1/2 | 3 | 10 | 30 | 9 | 2 / 21 | %9.5 | %2.7 – %28.9 | %4.6 | %3.9 | 0.0881 |
| İY/MS 1/2 | 5 | 10 | 50 | 13 | 3 / 37 | %8.1 | %2.8 – %21.3 | %4.4 | %3.9 | 0.0755 |
| İY/MS 1/2 | 10 | 10 | 100 | 24 | 4 / 76 | %5.3 | %2.1 – %12.8 | %4.1 | %3.9 | 0.0497 |
| İY/MS 0/1 | 1 | 10 | 10 | 1 | 3 / 9 | %33.3 | %12.1 – %64.6 | %21.7 | %12.8 | 0.2397 |
| İY/MS 0/1 | 3 | 10 | 30 | 7 | 8 / 23 | %34.8 | %18.8 – %55.1 | %21.1 | %12.8 | 0.2478 |
| İY/MS 0/1 | 5 | 10 | 50 | 12 | 11 / 38 | %28.9 | %17.0 – %44.8 | %20.6 | %12.8 | 0.2114 |
| İY/MS 0/1 | 10 | 10 | 100 | 27 | 20 / 73 | %27.4 | %18.5 – %38.6 | %19.8 | %12.8 | 0.2038 |
| İY/MS 0/0 | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.1 | %11.8 | 0.1089 |
| İY/MS 0/0 | 3 | 10 | 30 | 8 | 4 / 22 | %18.2 | %7.3 – %38.5 | %20.9 | %11.8 | 0.1479 |
| İY/MS 0/0 | 5 | 10 | 50 | 16 | 5 / 34 | %14.7 | %6.4 – %30.1 | %20.2 | %11.8 | 0.1263 |
| İY/MS 0/0 | 10 | 10 | 100 | 27 | 11 / 73 | %15.1 | %8.6 – %25.0 | %18.6 | %11.8 | 0.1265 |
| İY/MS 0/2 | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.5 | %9.9 | 0.1194 |
| İY/MS 0/2 | 3 | 10 | 30 | 9 | 4 / 21 | %19.0 | %7.7 – %40.0 | %21.4 | %9.9 | 0.1571 |
| İY/MS 0/2 | 5 | 10 | 50 | 14 | 7 / 36 | %19.4 | %9.8 – %35.0 | %20.8 | %9.9 | 0.1579 |
| İY/MS 0/2 | 10 | 10 | 100 | 30 | 14 / 70 | %20.0 | %12.3 – %30.8 | %19.4 | %9.9 | 0.1603 |
| İY/MS 2/1 | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %4.7 | %2.7 | 0.0022 |
| İY/MS 2/1 | 3 | 10 | 30 | 6 | 1 / 24 | %4.2 | %0.7 – %20.2 | %4.6 | %2.7 | 0.0405 |
| İY/MS 2/1 | 5 | 10 | 50 | 10 | 2 / 40 | %5.0 | %1.4 – %16.5 | %4.4 | %2.7 | 0.0478 |
| İY/MS 2/1 | 10 | 10 | 100 | 24 | 2 / 76 | %2.6 | %0.7 – %9.1 | %4.2 | %2.7 | 0.0259 |
| İY/MS 2/0 | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %6.1 | %6.7 | 0.1131 |
| İY/MS 2/0 | 3 | 10 | 30 | 7 | 3 / 23 | %13.0 | %4.5 – %32.1 | %6.1 | %6.7 | 0.1181 |
| İY/MS 2/0 | 5 | 10 | 50 | 14 | 5 / 36 | %13.9 | %6.1 – %28.7 | %6.0 | %6.7 | 0.1255 |
| İY/MS 2/0 | 10 | 10 | 100 | 30 | 7 / 70 | %10.0 | %4.9 – %19.2 | %5.9 | %6.7 | 0.0916 |
| İY/MS 2/2 | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %68.2 | %19.3 | 0.1218 |
| İY/MS 2/2 | 3 | 10 | 30 | 4 | 18 / 26 | %69.2 | %50.0 – %83.5 | %59.7 | %19.3 | 0.2153 |
| İY/MS 2/2 | 5 | 10 | 50 | 11 | 22 / 39 | %56.4 | %41.0 – %70.7 | %54.5 | %19.3 | 0.2119 |
| İY/MS 2/2 | 10 | 10 | 100 | 28 | 32 / 72 | %44.4 | %33.5 – %55.9 | %45.4 | %19.3 | 0.2077 |

### 2026-12-21 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %82.3 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %76.4 | Eksik |
| 3 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %68.0 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %64.9 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %60.2 | Eksik |
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %57.9 | Eksik |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %50.7 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %50.3 | Eksik |
| 9 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %47.4 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %46.5 | Eksik |

</details>

<details><summary>MS X • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %29.9 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %28.6 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %28.2 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %26.4 | Eksik |
| 5 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %25.4 | Eksik |
| 6 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %25.1 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %24.6 | Eksik |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %24.3 | Eksik |
| 9 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %24.1 | Eksik |
| 10 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %24.1 | Eksik |

</details>

<details><summary>MS 2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %87.4 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %75.6 | Eksik |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %70.4 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %61.6 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %59.1 | Eksik |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %57.1 | Eksik |
| 7 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %51.8 | Eksik |
| 8 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %50.9 | Eksik |
| 9 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %50.8 | Eksik |
| 10 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %48.9 | Eksik |

</details>

<details><summary>2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %76.0 | Eksik |
| 2 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %68.6 | Eksik |
| 3 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %65.6 | Eksik |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %64.8 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %63.6 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %62.9 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %62.5 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %58.8 | Eksik |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %56.4 | Eksik |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %55.0 | Eksik |

</details>

<details><summary>KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %67.1 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %64.9 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %64.4 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %64.2 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %63.5 | Eksik |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %61.8 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %60.2 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %57.5 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %57.4 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %55.4 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %58.0 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %55.1 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %54.2 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %53.4 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %53.1 | Eksik |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %52.8 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %49.1 | Eksik |
| 8 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %44.9 | Eksik |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %44.3 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %43.9 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %48.1 | Eksik |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %44.3 | Eksik |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %42.5 | Eksik |
| 4 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %34.0 | Eksik |
| 5 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %33.0 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %32.8 | Eksik |
| 7 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %32.7 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %28.8 | Eksik |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.9 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.6 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %10.6 | Eksik |
| 2 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.2 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.5 | Eksik |
| 6 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.5 | Eksik |
| 7 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.3 | Eksik |
| 8 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %8.2 | Eksik |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %8.2 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %7.2 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %70.3 | Eksik |
| 2 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %43.6 | Eksik |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %38.8 | Eksik |
| 4 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %35.8 | Eksik |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %34.5 | Eksik |
| 6 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.8 | Eksik |
| 7 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.7 | Eksik |
| 8 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %21.1 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %20.1 | Eksik |
| 10 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %19.6 | Eksik |

</details>

<details><summary>İY 1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %63.2 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %55.3 | Eksik |
| 3 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %49.8 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %47.6 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %46.2 | Eksik |
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %44.0 | Eksik |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %39.2 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %37.4 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %37.2 | Eksik |

</details>

<details><summary>İY X • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %45.2 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %41.9 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %41.5 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %41.1 | Eksik |
| 5 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %40.5 | Eksik |
| 6 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %40.4 | Eksik |
| 7 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.1 | Eksik |
| 8 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %38.4 | Eksik |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.4 | Eksik |
| 10 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %37.6 | Eksik |

</details>

<details><summary>İY 2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %66.1 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %55.0 | Eksik |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %49.2 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %43.2 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %42.8 | Eksik |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.9 | Eksik |
| 7 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %39.7 | Eksik |
| 8 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %39.0 | Eksik |
| 9 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %38.0 | Eksik |
| 10 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %36.9 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %52.5 | Eksik |
| 2 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %46.6 | Eksik |
| 3 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %45.1 | Eksik |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %43.6 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %42.9 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %42.5 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %42.0 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Eksik |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %37.6 | Eksik |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %37.2 | Eksik |

</details>

<details><summary>İY KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %28.5 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %26.7 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %26.3 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %26.1 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %25.9 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %25.7 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %23.1 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.2 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %20.8 | Eksik |
| 10 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %20.5 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %11.1 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %9.6 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %9.3 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.1 | Eksik |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.9 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %7.6 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.2 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.1 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %5.7 | Eksik |

</details>

<details><summary>5.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.4 | Eksik |
| 2 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %13.8 | Eksik |
| 3 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %12.0 | Eksik |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %10.8 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.5 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.2 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.4 | Eksik |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %7.4 | Eksik |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %6.8 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %26.4 | Eksik |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %24.1 | Eksik |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %22.1 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %17.7 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %17.4 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %17.4 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %17.3 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %14.5 | Eksik |
| 9 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %11.5 | Eksik |
| 10 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %11.3 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %14.6 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %14.2 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %14.0 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %14.0 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %13.8 | Eksik |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %13.3 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %12.8 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %12.5 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %12.4 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %11.9 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %40.9 | Eksik |
| 2 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %22.3 | Eksik |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %20.6 | Eksik |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %17.9 | Eksik |
| 5 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %17.7 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.8 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %10.8 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.8 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %10.7 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %59.7 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %51.6 | Eksik |
| 3 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %44.4 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %41.8 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %39.2 | Eksik |
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %36.9 | Eksik |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %31.3 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %30.7 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %28.5 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %28.5 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %6.3 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.3 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.2 | Eksik |
| 4 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %6.0 | Eksik |
| 5 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %6.0 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.9 | Eksik |
| 7 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %5.9 | Eksik |
| 8 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %5.8 | Eksik |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %5.8 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %4.4 | Eksik |
| 2 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %4.2 | Eksik |
| 3 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %4.1 | Eksik |
| 4 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %4.0 | Eksik |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %4.0 | Eksik |
| 6 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %3.9 | Eksik |
| 7 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %3.9 | Eksik |
| 8 | 202612211900-sunderland-u21-fulham-u21 | 21.12 14.11 | 22.00 | %3.8 | Eksik |
| 9 | 202612211900-nottingham-forest-u21-borussia-dortmund-21 | 21.12 16.27 | 22.00 | %3.8 | Eksik |
| 10 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %3.6 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %21.6 | Eksik |
| 2 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %19.8 | Eksik |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %19.4 | Eksik |
| 4 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %18.5 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %16.9 | Eksik |
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %16.7 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %15.9 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.8 | Eksik |
| 9 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %15.5 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %14.4 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %18.4 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %16.4 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %16.0 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.2 | Eksik |
| 5 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %14.2 | Eksik |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %14.0 | Eksik |
| 7 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %13.8 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %13.3 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %13.1 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %12.6 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %22.2 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %20.7 | Eksik |
| 3 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %20.5 | Eksik |
| 4 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.7 | Eksik |
| 5 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %19.0 | Eksik |
| 6 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %18.6 | Eksik |
| 7 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %16.7 | Eksik |
| 8 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %16.4 | Eksik |
| 9 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %16.1 | Eksik |
| 10 | 202612211900-nottingham-forest-u21-borussia-dortmund-21 | 21.12 16.27 | 22.00 | %15.3 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %4.4 | Eksik |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %4.2 | Eksik |
| 3 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %4.1 | Eksik |
| 4 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %3.9 | Eksik |
| 5 | 202612211900-sunderland-u21-fulham-u21 | 21.12 14.11 | 22.00 | %3.9 | Eksik |
| 6 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %3.7 | Eksik |
| 7 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %3.7 | Eksik |
| 8 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %3.7 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %3.7 | Eksik |
| 10 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %3.7 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %6.0 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.0 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.0 | Eksik |
| 4 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %5.8 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %5.8 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.7 | Eksik |
| 7 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %5.7 | Eksik |
| 8 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %5.6 | Eksik |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %5.6 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %5.5 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %63.8 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %50.8 | Eksik |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %44.7 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %37.6 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %36.4 | Eksik |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %34.5 | Eksik |
| 7 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %31.4 | Eksik |
| 8 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %31.3 | Eksik |
| 9 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %30.5 | Eksik |
| 10 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %28.7 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 1 | 0/0 · 0/0 | — · — |
| 12 | 2.5 Üst | 3 | 3 | 0/0 · 0/0 | — · — |
| 12 | 2.5 Üst & KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 12 | 2.5 Üst & KG Var | 3 | 3 | 0/0 · 0/0 | — · — |
| 12 | KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 12 | KG Var | 3 | 3 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst | 1 | 1 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst | 3 | 3 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst & KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst & KG Var | 3 | 3 | 0/0 · 0/0 | — · — |
| 18 | KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 18 | KG Var | 3 | 3 | 0/0 · 0/0 | — · — |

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
| 12 | İlk 3 | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
| 18 | İlk 3 | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
