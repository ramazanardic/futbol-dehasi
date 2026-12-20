# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-20

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 8 | 8 | 3 | 4 / 5 | %80.0 | %37.6 – %96.4 | %91.3 | %43.5 | 0.1679 |
| MS 1 | 3 | 8 | 24 | 5 | 16 / 19 | %84.2 | %62.4 – %94.5 | %86.8 | %43.5 | 0.1240 |
| MS 1 | 5 | 8 | 40 | 8 | 27 / 32 | %84.4 | %68.2 – %93.1 | %84.0 | %43.5 | 0.1217 |
| MS 1 | 10 | 8 | 80 | 19 | 47 / 61 | %77.0 | %65.1 – %85.8 | %78.2 | %43.5 | 0.1589 |
| MS X | 1 | 8 | 8 | 3 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.2 | %24.7 | 0.3135 |
| MS X | 3 | 8 | 24 | 7 | 8 / 17 | %47.1 | %26.2 – %69.0 | %33.1 | %24.7 | 0.2732 |
| MS X | 5 | 8 | 40 | 12 | 11 / 28 | %39.3 | %23.6 – %57.6 | %32.9 | %24.7 | 0.2443 |
| MS X | 10 | 8 | 80 | 21 | 22 / 59 | %37.3 | %26.1 – %50.0 | %31.3 | %24.7 | 0.2403 |
| MS 2 | 1 | 8 | 8 | 0 | 8 / 8 | %100.0 | %67.6 – %100.0 | %90.2 | %31.8 | 0.0123 |
| MS 2 | 3 | 8 | 24 | 3 | 18 / 21 | %85.7 | %65.4 – %95.0 | %84.8 | %31.8 | 0.1129 |
| MS 2 | 5 | 8 | 40 | 5 | 29 / 35 | %82.9 | %67.3 – %91.9 | %80.1 | %31.8 | 0.1287 |
| MS 2 | 10 | 8 | 80 | 12 | 49 / 68 | %72.1 | %60.4 – %81.3 | %71.0 | %31.8 | 0.1744 |
| 2.5 Üst | 1 | 8 | 8 | 1 | 4 / 7 | %57.1 | %25.0 – %84.2 | %82.1 | %55.6 | 0.2948 |
| 2.5 Üst | 3 | 8 | 24 | 1 | 17 / 23 | %73.9 | %53.5 – %87.5 | %78.3 | %55.6 | 0.1917 |
| 2.5 Üst | 5 | 8 | 40 | 3 | 26 / 37 | %70.3 | %54.2 – %82.5 | %76.5 | %55.6 | 0.2116 |
| 2.5 Üst | 10 | 8 | 80 | 9 | 50 / 71 | %70.4 | %59.0 – %79.8 | %72.8 | %55.6 | 0.2040 |
| KG Var | 1 | 8 | 8 | 1 | 5 / 7 | %71.4 | %35.9 – %91.8 | %68.6 | %57.0 | 0.2109 |
| KG Var | 3 | 8 | 24 | 2 | 13 / 22 | %59.1 | %38.7 – %76.7 | %67.5 | %57.0 | 0.2502 |
| KG Var | 5 | 8 | 40 | 3 | 23 / 37 | %62.2 | %46.1 – %75.9 | %66.7 | %57.0 | 0.2436 |
| KG Var | 10 | 8 | 80 | 11 | 44 / 69 | %63.8 | %52.0 – %74.1 | %64.5 | %57.0 | 0.2304 |
| 2.5 Üst & KG Var | 1 | 8 | 8 | 0 | 6 / 8 | %75.0 | %40.9 – %92.9 | %60.2 | %44.4 | 0.2319 |
| 2.5 Üst & KG Var | 3 | 8 | 24 | 2 | 13 / 22 | %59.1 | %38.7 – %76.7 | %59.1 | %44.4 | 0.2576 |
| 2.5 Üst & KG Var | 5 | 8 | 40 | 4 | 21 / 36 | %58.3 | %42.2 – %72.9 | %58.3 | %44.4 | 0.2405 |
| 2.5 Üst & KG Var | 10 | 8 | 80 | 10 | 38 / 70 | %54.3 | %42.7 – %65.4 | %55.6 | %44.4 | 0.2505 |
| MS 1 & 2.5 Üst | 1 | 8 | 8 | 1 | 4 / 7 | %57.1 | %25.0 – %84.2 | %73.9 | %27.3 | 0.2525 |
| MS 1 & 2.5 Üst | 3 | 8 | 24 | 3 | 12 / 21 | %57.1 | %36.5 – %75.5 | %66.5 | %27.3 | 0.2518 |
| MS 1 & 2.5 Üst | 5 | 8 | 40 | 5 | 20 / 35 | %57.1 | %40.9 – %72.0 | %62.8 | %27.3 | 0.2450 |
| MS 1 & 2.5 Üst | 10 | 8 | 80 | 12 | 34 / 68 | %50.0 | %38.4 – %61.6 | %55.6 | %27.3 | 0.2399 |
| MS X & 2.5 Üst | 1 | 8 | 8 | 1 | 1 / 7 | %14.3 | %2.6 – %51.3 | %10.6 | %7.7 | 0.1215 |
| MS X & 2.5 Üst | 3 | 8 | 24 | 2 | 1 / 22 | %4.5 | %0.8 – %21.8 | %10.2 | %7.7 | 0.0456 |
| MS X & 2.5 Üst | 5 | 8 | 40 | 3 | 4 / 37 | %10.8 | %4.3 – %24.7 | %9.9 | %7.7 | 0.0937 |
| MS X & 2.5 Üst | 10 | 8 | 80 | 11 | 7 / 69 | %10.1 | %5.0 – %19.5 | %9.3 | %7.7 | 0.0895 |
| MS 2 & 2.5 Üst | 1 | 8 | 8 | 1 | 7 / 7 | %100.0 | %64.6 – %100.0 | %68.6 | %20.6 | 0.1071 |
| MS 2 & 2.5 Üst | 3 | 8 | 24 | 3 | 15 / 21 | %71.4 | %50.0 – %86.2 | %60.2 | %20.6 | 0.1957 |
| MS 2 & 2.5 Üst | 5 | 8 | 40 | 5 | 23 / 35 | %65.7 | %49.2 – %79.2 | %55.2 | %20.6 | 0.2203 |
| MS 2 & 2.5 Üst | 10 | 8 | 80 | 10 | 33 / 70 | %47.1 | %35.9 – %58.7 | %46.0 | %20.6 | 0.2176 |
| İY 1 | 1 | 8 | 8 | 4 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %36.1 | 0.4033 |
| İY 1 | 3 | 8 | 24 | 5 | 11 / 19 | %57.9 | %36.3 – %76.9 | %67.2 | %36.1 | 0.2587 |
| İY 1 | 5 | 8 | 40 | 8 | 21 / 32 | %65.6 | %48.3 – %79.6 | %64.5 | %36.1 | 0.2405 |
| İY 1 | 10 | 8 | 80 | 20 | 37 / 60 | %61.7 | %49.0 – %72.9 | %59.5 | %36.1 | 0.2426 |
| İY X | 1 | 8 | 8 | 1 | 5 / 7 | %71.4 | %35.9 – %91.8 | %50.4 | %34.9 | 0.2358 |
| İY X | 3 | 8 | 24 | 7 | 9 / 17 | %52.9 | %31.0 – %73.8 | %49.1 | %34.9 | 0.2359 |
| İY X | 5 | 8 | 40 | 14 | 12 / 26 | %46.2 | %28.8 – %64.5 | %48.4 | %34.9 | 0.2335 |
| İY X | 10 | 8 | 80 | 26 | 25 / 54 | %46.3 | %33.7 – %59.4 | %47.1 | %34.9 | 0.2437 |
| İY 2 | 1 | 8 | 8 | 0 | 7 / 8 | %87.5 | %52.9 – %97.8 | %71.5 | %29.0 | 0.1550 |
| İY 2 | 3 | 8 | 24 | 2 | 17 / 22 | %77.3 | %56.6 – %89.9 | %64.5 | %29.0 | 0.1953 |
| İY 2 | 5 | 8 | 40 | 5 | 24 / 35 | %68.6 | %52.0 – %81.4 | %60.1 | %29.0 | 0.2076 |
| İY 2 | 10 | 8 | 80 | 14 | 39 / 66 | %59.1 | %47.0 – %70.1 | %53.0 | %29.0 | 0.2178 |
| İY 1.5 Üst | 1 | 8 | 8 | 1 | 2 / 7 | %28.6 | %8.2 – %64.1 | %59.5 | %38.2 | 0.2951 |
| İY 1.5 Üst | 3 | 8 | 24 | 2 | 10 / 22 | %45.5 | %26.9 – %65.3 | %55.5 | %38.2 | 0.2546 |
| İY 1.5 Üst | 5 | 8 | 40 | 5 | 13 / 35 | %37.1 | %23.2 – %53.7 | %53.7 | %38.2 | 0.2478 |
| İY 1.5 Üst | 10 | 8 | 80 | 11 | 29 / 69 | %42.0 | %31.1 – %53.8 | %50.4 | %38.2 | 0.2518 |
| İY KG Var | 1 | 8 | 8 | 3 | 1 / 5 | %20.0 | %3.6 – %62.4 | %30.2 | %21.0 | 0.1848 |
| İY KG Var | 3 | 8 | 24 | 5 | 2 / 19 | %10.5 | %2.9 – %31.4 | %29.3 | %21.0 | 0.1400 |
| İY KG Var | 5 | 8 | 40 | 7 | 6 / 33 | %18.2 | %8.6 – %34.4 | %28.9 | %21.0 | 0.1626 |
| İY KG Var | 10 | 8 | 80 | 13 | 12 / 67 | %17.9 | %10.6 – %28.7 | %27.2 | %21.0 | 0.1574 |
| İki Yarıda KG Var | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %12.5 | %5.6 | 0.0163 |
| İki Yarıda KG Var | 3 | 8 | 24 | 5 | 1 / 19 | %5.3 | %0.9 – %24.6 | %11.7 | %5.6 | 0.0576 |
| İki Yarıda KG Var | 5 | 8 | 40 | 7 | 2 / 33 | %6.1 | %1.7 – %19.6 | %11.4 | %5.6 | 0.0596 |
| İki Yarıda KG Var | 10 | 8 | 80 | 14 | 4 / 66 | %6.1 | %2.4 – %14.6 | %10.1 | %5.6 | 0.0594 |
| 5.5 Üst | 1 | 8 | 8 | 1 | 0 / 7 | %0.0 | %0.0 – %35.4 | %27.8 | %8.0 | 0.0794 |
| 5.5 Üst | 3 | 8 | 24 | 1 | 6 / 23 | %26.1 | %12.5 – %46.5 | %23.3 | %8.0 | 0.1948 |
| 5.5 Üst | 5 | 8 | 40 | 3 | 7 / 37 | %18.9 | %9.5 – %34.2 | %21.4 | %8.0 | 0.1514 |
| 5.5 Üst | 10 | 8 | 80 | 9 | 13 / 71 | %18.3 | %11.0 – %28.8 | %18.1 | %8.0 | 0.1469 |
| İY 1 & İY 1.5 Üst | 1 | 1 | 1 | 0 | 0 / 1 | %0.0 | %0.0 – %79.3 | %46.9 | %15.0 | 0.2200 |
| İY 1 & İY 1.5 Üst | 3 | 1 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %43.5 | %15.0 | 0.1905 |
| İY 1 & İY 1.5 Üst | 5 | 1 | 5 | 1 | 0 / 4 | %0.0 | %0.0 – %49.0 | %39.0 | %15.0 | 0.1551 |
| İY 1 & İY 1.5 Üst | 10 | 1 | 10 | 3 | 1 / 7 | %14.3 | %2.6 – %51.3 | %35.6 | %15.0 | 0.1859 |
| İY X & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %7.5 | — |
| İY X & İY 1.5 Üst | 3 | 1 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %15.2 | %7.5 | 0.0232 |
| İY X & İY 1.5 Üst | 5 | 1 | 5 | 1 | 0 / 4 | %0.0 | %0.0 – %49.0 | %15.2 | %7.5 | 0.0230 |
| İY X & İY 1.5 Üst | 10 | 1 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %14.9 | %7.5 | 0.0222 |
| İY 2 & İY 1.5 Üst | 1 | 1 | 1 | 0 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.6 | %8.8 | 0.1265 |
| İY 2 & İY 1.5 Üst | 3 | 1 | 3 | 0 | 1 / 3 | %33.3 | %6.1 – %79.2 | %29.5 | %8.8 | 0.2480 |
| İY 2 & İY 1.5 Üst | 5 | 1 | 5 | 0 | 2 / 5 | %40.0 | %11.8 – %76.9 | %27.3 | %8.8 | 0.2841 |
| İY 2 & İY 1.5 Üst | 10 | 1 | 10 | 2 | 2 / 8 | %25.0 | %7.1 – %59.1 | %24.4 | %8.8 | 0.1921 |
| İY/MS 1/1 | 1 | 8 | 8 | 4 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %25.9 | 0.3836 |
| İY/MS 1/1 | 3 | 8 | 24 | 5 | 11 / 19 | %57.9 | %36.3 – %76.9 | %64.7 | %25.9 | 0.2553 |
| İY/MS 1/1 | 5 | 8 | 40 | 7 | 18 / 33 | %54.5 | %38.0 – %70.2 | %61.0 | %25.9 | 0.2534 |
| İY/MS 1/1 | 10 | 8 | 80 | 20 | 30 / 60 | %50.0 | %37.7 – %62.3 | %55.8 | %25.9 | 0.2467 |
| İY/MS 1/0 | 1 | 8 | 8 | 3 | 0 / 5 | %0.0 | %0.0 – %43.4 | %6.4 | %6.5 | 0.0040 |
| İY/MS 1/0 | 3 | 8 | 24 | 6 | 0 / 18 | %0.0 | %0.0 – %17.6 | %6.3 | %6.5 | 0.0040 |
| İY/MS 1/0 | 5 | 8 | 40 | 9 | 0 / 31 | %0.0 | %0.0 – %11.0 | %6.3 | %6.5 | 0.0039 |
| İY/MS 1/0 | 10 | 8 | 80 | 18 | 3 / 62 | %4.8 | %1.7 – %13.3 | %6.2 | %6.5 | 0.0464 |
| İY/MS 1/2 | 1 | 8 | 8 | 2 | 1 / 6 | %16.7 | %3.0 – %56.4 | %4.8 | %3.6 | 0.1533 |
| İY/MS 1/2 | 3 | 8 | 24 | 4 | 1 / 20 | %5.0 | %0.9 – %23.6 | %4.5 | %3.6 | 0.0474 |
| İY/MS 1/2 | 5 | 8 | 40 | 6 | 2 / 34 | %5.9 | %1.6 – %19.1 | %4.4 | %3.6 | 0.0556 |
| İY/MS 1/2 | 10 | 8 | 80 | 11 | 3 / 69 | %4.3 | %1.5 – %12.0 | %4.1 | %3.6 | 0.0414 |
| İY/MS 0/1 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %22.4 | %15.0 | 0.0502 |
| İY/MS 0/1 | 3 | 8 | 24 | 3 | 5 / 21 | %23.8 | %10.6 – %45.1 | %21.4 | %15.0 | 0.1841 |
| İY/MS 0/1 | 5 | 8 | 40 | 9 | 8 / 31 | %25.8 | %13.7 – %43.2 | %20.9 | %15.0 | 0.1956 |
| İY/MS 0/1 | 10 | 8 | 80 | 19 | 14 / 61 | %23.0 | %14.2 – %34.9 | %20.2 | %15.0 | 0.1790 |
| İY/MS 0/0 | 1 | 8 | 8 | 0 | 3 / 8 | %37.5 | %13.7 – %69.4 | %23.2 | %11.4 | 0.2517 |
| İY/MS 0/0 | 3 | 8 | 24 | 8 | 4 / 16 | %25.0 | %10.2 – %49.5 | %22.2 | %11.4 | 0.1829 |
| İY/MS 0/0 | 5 | 8 | 40 | 16 | 4 / 24 | %16.7 | %6.7 – %35.9 | %21.7 | %11.4 | 0.1367 |
| İY/MS 0/0 | 10 | 8 | 80 | 25 | 10 / 55 | %18.2 | %10.2 – %30.3 | %20.2 | %11.4 | 0.1480 |
| İY/MS 0/2 | 1 | 8 | 8 | 1 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.8 | %8.5 | 0.0519 |
| İY/MS 0/2 | 3 | 8 | 24 | 6 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.9 | %8.5 | 0.1421 |
| İY/MS 0/2 | 5 | 8 | 40 | 7 | 6 / 33 | %18.2 | %8.6 – %34.4 | %21.2 | %8.5 | 0.1498 |
| İY/MS 0/2 | 10 | 8 | 80 | 15 | 12 / 65 | %18.5 | %10.9 – %29.6 | %20.1 | %8.5 | 0.1512 |
| İY/MS 2/1 | 1 | 8 | 8 | 3 | 0 / 5 | %0.0 | %0.0 – %43.4 | %4.6 | %2.6 | 0.0021 |
| İY/MS 2/1 | 3 | 8 | 24 | 7 | 0 / 17 | %0.0 | %0.0 – %18.4 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 5 | 8 | 40 | 11 | 0 / 29 | %0.0 | %0.0 – %11.7 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 10 | 8 | 80 | 18 | 3 / 62 | %4.8 | %1.7 – %13.3 | %4.2 | %2.6 | 0.0464 |
| İY/MS 2/0 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.2 | %6.9 | 0.0038 |
| İY/MS 2/0 | 3 | 8 | 24 | 6 | 3 / 18 | %16.7 | %5.8 – %39.2 | %6.1 | %6.9 | 0.1499 |
| İY/MS 2/0 | 5 | 8 | 40 | 8 | 3 / 32 | %9.4 | %3.2 – %24.2 | %6.0 | %6.9 | 0.0859 |
| İY/MS 2/0 | 10 | 8 | 80 | 19 | 5 / 61 | %8.2 | %3.6 – %17.8 | %6.0 | %6.9 | 0.0756 |
| İY/MS 2/2 | 1 | 8 | 8 | 0 | 7 / 8 | %87.5 | %52.9 – %97.8 | %69.6 | %19.6 | 0.1636 |
| İY/MS 2/2 | 3 | 8 | 24 | 2 | 15 / 22 | %68.2 | %47.3 – %83.6 | %61.7 | %19.6 | 0.2161 |
| İY/MS 2/2 | 5 | 8 | 40 | 5 | 21 / 35 | %60.0 | %43.6 – %74.4 | %56.7 | %19.6 | 0.2181 |
| İY/MS 2/2 | 10 | 8 | 80 | 14 | 33 / 66 | %50.0 | %38.3 – %61.7 | %48.4 | %19.6 | 0.2179 |

### 2026-12-20 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %91.5 | Tuttu |
| 2 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %91.1 | Eksik |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %87.4 | Tuttu |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %84.9 | Tuttu |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %81.1 | Tutmadı |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %76.9 | Eksik |
| 7 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %76.4 | Eksik |
| 8 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %75.9 | Eksik |
| 9 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %75.9 | Tuttu |
| 10 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %75.9 | Tuttu |

</details>

<details><summary>MS X • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %33.0 | Tutmadı |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %32.6 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %32.3 | Eksik |
| 4 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %31.9 | Tuttu |
| 5 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %31.8 | Tutmadı |
| 6 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %31.8 | Eksik |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %31.6 | Tuttu |
| 8 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %31.2 | Tutmadı |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %31.1 | Tutmadı |
| 10 | 202612201130-dolomiti-bellunesi-us-pergolettese-crema | 20.12 03.38 | 14.30 | %30.8 | Eksik |

</details>

<details><summary>MS 2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %93.3 | Tuttu |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %91.2 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %91.0 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %87.8 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %87.2 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %81.6 | Tuttu |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %75.3 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %66.9 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %61.3 | Tutmadı |
| 10 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %59.7 | Tuttu |

</details>

<details><summary>2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %82.0 | Tutmadı |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %72.8 | Tuttu |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %71.4 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %71.4 | Tutmadı |
| 5 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %70.5 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %70.5 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %69.9 | Tuttu |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %69.0 | Tuttu |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %68.8 | Tuttu |
| 10 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %68.5 | Tuttu |

</details>

<details><summary>KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %70.0 | Eksik |
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %69.8 | Tutmadı |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %69.0 | Tuttu |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %68.8 | Tuttu |
| 5 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %68.6 | Tutmadı |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %68.1 | Tuttu |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %67.8 | Tuttu |
| 8 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.6 | Eksik |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %66.0 | Tuttu |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %65.9 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %61.5 | Tutmadı |
| 2 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %61.1 | Eksik |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %59.9 | Tuttu |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %59.3 | Tuttu |
| 5 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %58.9 | Tuttu |
| 6 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %58.8 | Tutmadı |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %57.9 | Tuttu |
| 8 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %57.8 | Tutmadı |
| 9 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %57.7 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %57.0 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %75.0 | Tutmadı |
| 2 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %65.0 | Eksik |
| 3 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %64.6 | Tuttu |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %60.6 | Tuttu |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %59.5 | Tutmadı |
| 6 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %58.4 | Tutmadı |
| 7 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.2 | Eksik |
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.7 | Tuttu |
| 9 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %54.2 | Tuttu |
| 10 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %52.9 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %11.8 | Eksik |
| 2 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %11.8 | Tutmadı |
| 3 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %11.7 | Tutmadı |
| 4 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %11.7 | Tuttu |
| 5 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.5 | Tuttu |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.3 | Eksik |
| 7 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %11.2 | Tutmadı |
| 8 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %11.2 | Tutmadı |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.6 | Tuttu |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %9.9 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %64.2 | Tuttu |
| 2 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %50.7 | Tuttu |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %49.3 | Tuttu |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.3 | Tutmadı |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.4 | Tuttu |
| 6 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %39.0 | Tuttu |
| 7 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %37.0 | Eksik |
| 8 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %36.7 | Tutmadı |
| 9 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %36.4 | Tutmadı |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %34.9 | Eksik |

</details>

<details><summary>İY 1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %70.9 | Eksik |
| 2 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %70.6 | Tuttu |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %68.9 | Tutmadı |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %63.7 | Tutmadı |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %60.8 | Tuttu |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.6 | Eksik |
| 7 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %57.3 | Tuttu |
| 8 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %57.2 | Eksik |
| 9 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %56.1 | Eksik |
| 10 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.9 | Tuttu |

</details>

<details><summary>İY X • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %50.4 | Tuttu |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %48.5 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %48.5 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %48.4 | Eksik |
| 5 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %46.9 | Tutmadı |
| 6 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %46.7 | Tutmadı |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %46.6 | Tuttu |
| 8 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %46.0 | Tuttu |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %45.7 | Tuttu |
| 10 | 202612201130-dolomiti-bellunesi-us-pergolettese-crema | 20.12 03.38 | 14.30 | %45.5 | Eksik |

</details>

<details><summary>İY 2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %77.1 | Tuttu |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %73.8 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %73.5 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %68.7 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %68.0 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %60.6 | Tuttu |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %53.6 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %49.3 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %46.7 | Tutmadı |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.8 | Tuttu |

</details>

<details><summary>İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %60.1 | Tutmadı |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %49.1 | Tutmadı |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.9 | Tutmadı |
| 4 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %48.7 | Tutmadı |
| 5 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %48.7 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %48.3 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %47.5 | Tutmadı |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %47.2 | Tutmadı |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %47.1 | Tutmadı |
| 10 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %46.9 | Tuttu |

</details>

<details><summary>İY KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %30.6 | Eksik |
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %30.5 | Tutmadı |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %29.6 | Tutmadı |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %29.6 | Tutmadı |
| 5 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %29.3 | Tutmadı |
| 6 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %29.2 | Tutmadı |
| 7 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %28.5 | Eksik |
| 8 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %28.5 | Tutmadı |
| 9 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %28.4 | Tuttu |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %28.0 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %12.8 | Tutmadı |
| 2 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %12.8 | Eksik |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %12.1 | Tutmadı |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %11.9 | Tutmadı |
| 5 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %11.7 | Tutmadı |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %11.7 | Tutmadı |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.2 | Tutmadı |
| 8 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.2 | Eksik |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %10.9 | Tutmadı |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %10.6 | Tutmadı |

</details>

<details><summary>5.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %27.7 | Tutmadı |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %16.5 | Tutmadı |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %16.0 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %15.7 | Tutmadı |
| 5 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %15.4 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %15.4 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %14.9 | Tutmadı |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %14.2 | Tutmadı |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %14.2 | Tutmadı |
| 10 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %13.9 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %46.9 | Tutmadı |
| 2 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %40.5 | Eksik |
| 3 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %40.1 | Tutmadı |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %35.3 | Tutmadı |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %33.9 | Tutmadı |
| 6 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %32.9 | Tutmadı |
| 7 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %32.0 | Eksik |
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %30.4 | Tuttu |
| 9 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %29.8 | Tutmadı |
| 10 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %29.0 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %15.4 | Eksik |
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %15.3 | Tutmadı |
| 3 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %15.2 | Tutmadı |
| 4 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %15.1 | Tutmadı |
| 5 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %15.1 | Tutmadı |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %14.9 | Tutmadı |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.8 | Tutmadı |
| 8 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %14.8 | Eksik |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %14.5 | Tutmadı |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %14.3 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %35.6 | Tutmadı |
| 2 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %26.7 | Tutmadı |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %26.1 | Tuttu |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %26.1 | Tutmadı |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %22.0 | Tuttu |
| 6 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %19.9 | Tutmadı |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %19.7 | Tutmadı |
| 8 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %19.6 | Tutmadı |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %18.5 | Eksik |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %17.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %69.6 | Eksik |
| 2 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %69.4 | Tuttu |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %66.2 | Tutmadı |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %61.1 | Tutmadı |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %57.4 | Tutmadı |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %53.3 | Eksik |
| 7 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %52.7 | Tuttu |
| 8 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %52.6 | Eksik |
| 9 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %52.1 | Eksik |
| 10 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %51.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201400-odisha-fc-kerala-blasters-fc | 20.12 09.55 | 17.00 | %6.6 | Tutmadı |
| 2 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %6.5 | Tutmadı |
| 3 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.5 | Tutmadı |
| 4 | 202612201400-venezia-fc-ac-monza | 20.12 09.55 | 17.00 | %6.5 | Tutmadı |
| 5 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %6.5 | Tutmadı |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.4 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %6.3 | Tuttu |
| 8 | 202612201200-budapest-honved-fc-wkw-eto-fc-gyor | 20.12 03.38 | 15.00 | %6.3 | Eksik |
| 9 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.3 | Tutmadı |
| 10 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %6.3 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %4.8 | Tutmadı |
| 2 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %4.4 | Tutmadı |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %4.4 | Tutmadı |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %4.4 | Tutmadı |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %4.3 | Tutmadı |
| 6 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %4.3 | Tutmadı |
| 7 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %4.3 | Tutmadı |
| 8 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %4.2 | Tutmadı |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %4.2 | Tutmadı |
| 10 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %4.1 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201315-neftchi-baku-pfc-gabala-fk | 20.12 04.29 | 16.15 | %21.7 | Eksik |
| 2 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %21.2 | Tuttu |
| 3 | 202612201345-olympique-lyonnais-as-nancy | 20.12 08.55 | 16.45 | %20.7 | Tutmadı |
| 4 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %20.6 | Eksik |
| 5 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %20.5 | Tuttu |
| 6 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %20.3 | Tutmadı |
| 7 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %20.3 | Tuttu |
| 8 | 202612201300-aek-larnaca-nea-salamis | 20.12 08.39 | 16.00 | %20.2 | Tutmadı |
| 9 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %20.0 | Tutmadı |
| 10 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %20.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %22.6 | Tutmadı |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %21.8 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %21.3 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %20.9 | Eksik |
| 5 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %20.3 | Tutmadı |
| 6 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %20.0 | Tuttu |
| 7 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %19.9 | Tutmadı |
| 8 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %19.5 | Tutmadı |
| 9 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %19.4 | Tutmadı |
| 10 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.2 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %21.9 | Tutmadı |
| 2 | 202612201330-stellenbosch-fc-mamelodi-sundowns | 20.12 08.39 | 16.30 | %21.2 | Eksik |
| 3 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %20.7 | Tutmadı |
| 4 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %20.2 | Tutmadı |
| 5 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %19.7 | Eksik |
| 6 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %19.0 | Tutmadı |
| 7 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %18.9 | Tutmadı |
| 8 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %18.8 | Eksik |
| 9 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %18.7 | Tutmadı |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %18.6 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %4.5 | Tutmadı |
| 2 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %4.5 | Tutmadı |
| 3 | 202612201115-nec-ado-den-haag | 20.12 03.38 | 14.15 | %4.4 | Tutmadı |
| 4 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %4.4 | Eksik |
| 5 | 202612201500-sint-truidense-kortrijk | 20.12 10.09 | 18.00 | %4.4 | Tutmadı |
| 6 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %4.4 | Tutmadı |
| 7 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %4.3 | Tutmadı |
| 8 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %4.3 | Tutmadı |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %4.2 | Tutmadı |
| 10 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %4.1 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %6.3 | Tutmadı |
| 2 | 202612201400-odisha-fc-kerala-blasters-fc | 20.12 09.55 | 17.00 | %6.3 | Tutmadı |
| 3 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.3 | Tuttu |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %6.3 | Tutmadı |
| 5 | 202612201400-venezia-fc-ac-monza | 20.12 09.55 | 17.00 | %6.2 | Tutmadı |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.2 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %6.1 | Tutmadı |
| 8 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %6.1 | Eksik |
| 9 | 202612201200-budapest-honved-fc-wkw-eto-fc-gyor | 20.12 03.38 | 15.00 | %6.1 | Eksik |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %75.5 | Tuttu |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %71.8 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %71.5 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %66.1 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %65.3 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %57.2 | Tuttu |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %49.6 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %43.5 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %39.6 | Tutmadı |
| 10 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %35.8 | Tuttu |

</details>

## 18.00 • 2026-12-12 – 2026-12-20

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 9 | 9 | 1 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %42.0 | 0.0169 |
| MS 1 | 3 | 9 | 27 | 3 | 21 / 24 | %87.5 | %69.0 – %95.7 | %84.2 | %42.0 | 0.1049 |
| MS 1 | 5 | 9 | 45 | 6 | 33 / 39 | %84.6 | %70.3 – %92.8 | %81.4 | %42.0 | 0.1151 |
| MS 1 | 10 | 9 | 90 | 16 | 56 / 74 | %75.7 | %64.8 – %84.0 | %74.7 | %42.0 | 0.1510 |
| MS X | 1 | 9 | 9 | 2 | 3 / 7 | %42.9 | %15.8 – %75.0 | %33.1 | %25.3 | 0.2722 |
| MS X | 3 | 9 | 27 | 7 | 10 / 20 | %50.0 | %29.9 – %70.1 | %32.0 | %25.3 | 0.2911 |
| MS X | 5 | 9 | 45 | 11 | 16 / 34 | %47.1 | %31.5 – %63.3 | %31.2 | %25.3 | 0.2776 |
| MS X | 10 | 9 | 90 | 14 | 30 / 76 | %39.5 | %29.2 – %50.7 | %29.8 | %25.3 | 0.2476 |
| MS 2 | 1 | 9 | 9 | 0 | 9 / 9 | %100.0 | %70.1 – %100.0 | %89.1 | %32.7 | 0.0158 |
| MS 2 | 3 | 9 | 27 | 2 | 22 / 25 | %88.0 | %70.0 – %95.8 | %83.0 | %32.7 | 0.1045 |
| MS 2 | 5 | 9 | 45 | 5 | 32 / 40 | %80.0 | %65.2 – %89.5 | %77.8 | %32.7 | 0.1329 |
| MS 2 | 10 | 9 | 90 | 15 | 50 / 75 | %66.7 | %55.4 – %76.3 | %67.8 | %32.7 | 0.1849 |
| 2.5 Üst | 1 | 9 | 9 | 0 | 6 / 9 | %66.7 | %35.4 – %87.9 | %81.5 | %55.1 | 0.2386 |
| 2.5 Üst | 3 | 9 | 27 | 2 | 17 / 25 | %68.0 | %48.4 – %82.8 | %78.6 | %55.1 | 0.2223 |
| 2.5 Üst | 5 | 9 | 45 | 3 | 27 / 42 | %64.3 | %49.2 – %77.0 | %76.3 | %55.1 | 0.2367 |
| 2.5 Üst | 10 | 9 | 90 | 10 | 54 / 80 | %67.5 | %56.6 – %76.8 | %73.1 | %55.1 | 0.2206 |
| KG Var | 1 | 9 | 9 | 2 | 3 / 7 | %42.9 | %15.8 – %75.0 | %71.4 | %53.0 | 0.3199 |
| KG Var | 3 | 9 | 27 | 4 | 15 / 23 | %65.2 | %44.9 – %81.2 | %68.8 | %53.0 | 0.2351 |
| KG Var | 5 | 9 | 45 | 6 | 21 / 39 | %53.8 | %38.6 – %68.4 | %67.4 | %53.0 | 0.2616 |
| KG Var | 10 | 9 | 90 | 11 | 52 / 79 | %65.8 | %54.8 – %75.3 | %65.0 | %53.0 | 0.2312 |
| 2.5 Üst & KG Var | 1 | 9 | 9 | 2 | 4 / 7 | %57.1 | %25.0 – %84.2 | %63.6 | %39.7 | 0.2654 |
| 2.5 Üst & KG Var | 3 | 9 | 27 | 4 | 10 / 23 | %43.5 | %25.6 – %63.2 | %60.9 | %39.7 | 0.2754 |
| 2.5 Üst & KG Var | 5 | 9 | 45 | 6 | 17 / 39 | %43.6 | %29.3 – %59.0 | %59.3 | %39.7 | 0.2699 |
| 2.5 Üst & KG Var | 10 | 9 | 90 | 9 | 40 / 81 | %49.4 | %38.8 – %60.0 | %56.1 | %39.7 | 0.2582 |
| MS 1 & 2.5 Üst | 1 | 9 | 9 | 0 | 5 / 9 | %55.6 | %26.7 – %81.1 | %71.2 | %26.0 | 0.2590 |
| MS 1 & 2.5 Üst | 3 | 9 | 27 | 2 | 13 / 25 | %52.0 | %33.5 – %70.0 | %64.5 | %26.0 | 0.2517 |
| MS 1 & 2.5 Üst | 5 | 9 | 45 | 5 | 22 / 40 | %55.0 | %39.8 – %69.3 | %60.4 | %26.0 | 0.2406 |
| MS 1 & 2.5 Üst | 10 | 9 | 90 | 12 | 39 / 78 | %50.0 | %39.2 – %60.8 | %53.1 | %26.0 | 0.2304 |
| MS X & 2.5 Üst | 1 | 9 | 9 | 2 | 3 / 7 | %42.9 | %15.8 – %75.0 | %11.6 | %7.3 | 0.3428 |
| MS X & 2.5 Üst | 3 | 9 | 27 | 4 | 4 / 23 | %17.4 | %7.0 – %37.1 | %10.5 | %7.3 | 0.1450 |
| MS X & 2.5 Üst | 5 | 9 | 45 | 6 | 7 / 39 | %17.9 | %9.0 – %32.7 | %10.1 | %7.3 | 0.1503 |
| MS X & 2.5 Üst | 10 | 9 | 90 | 13 | 10 / 77 | %13.0 | %7.2 – %22.3 | %9.2 | %7.3 | 0.1111 |
| MS 2 & 2.5 Üst | 1 | 9 | 9 | 1 | 7 / 8 | %87.5 | %52.9 – %97.8 | %69.2 | %21.8 | 0.1369 |
| MS 2 & 2.5 Üst | 3 | 9 | 27 | 4 | 16 / 23 | %69.6 | %49.1 – %84.4 | %60.1 | %21.8 | 0.1829 |
| MS 2 & 2.5 Üst | 5 | 9 | 45 | 7 | 25 / 38 | %65.8 | %49.9 – %78.8 | %54.5 | %21.8 | 0.2107 |
| MS 2 & 2.5 Üst | 10 | 9 | 90 | 11 | 41 / 79 | %51.9 | %41.1 – %62.6 | %44.4 | %21.8 | 0.2221 |
| İY 1 | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %36.9 | 0.2428 |
| İY 1 | 3 | 9 | 27 | 2 | 17 / 25 | %68.0 | %48.4 – %82.8 | %64.9 | %36.9 | 0.2261 |
| İY 1 | 5 | 9 | 45 | 7 | 24 / 38 | %63.2 | %47.3 – %76.6 | %62.1 | %36.9 | 0.2373 |
| İY 1 | 10 | 9 | 90 | 16 | 43 / 74 | %58.1 | %46.7 – %68.7 | %56.5 | %36.9 | 0.2365 |
| İY X | 1 | 9 | 9 | 0 | 4 / 9 | %44.4 | %18.9 – %73.3 | %49.1 | %34.5 | 0.2341 |
| İY X | 3 | 9 | 27 | 5 | 10 / 22 | %45.5 | %26.9 – %65.3 | %47.8 | %34.5 | 0.2372 |
| İY X | 5 | 9 | 45 | 11 | 14 / 34 | %41.2 | %26.4 – %57.8 | %47.0 | %34.5 | 0.2374 |
| İY X | 10 | 9 | 90 | 19 | 29 / 71 | %40.8 | %30.2 – %52.5 | %45.2 | %34.5 | 0.2347 |
| İY 2 | 1 | 9 | 9 | 0 | 9 / 9 | %100.0 | %70.1 – %100.0 | %70.4 | %28.7 | 0.0952 |
| İY 2 | 3 | 9 | 27 | 1 | 21 / 26 | %80.8 | %62.1 – %91.5 | %62.8 | %28.7 | 0.1947 |
| İY 2 | 5 | 9 | 45 | 6 | 26 / 39 | %66.7 | %51.0 – %79.4 | %58.4 | %28.7 | 0.2120 |
| İY 2 | 10 | 9 | 90 | 16 | 41 / 74 | %55.4 | %44.1 – %66.2 | %50.3 | %28.7 | 0.2248 |
| İY 1.5 Üst | 1 | 9 | 9 | 0 | 3 / 9 | %33.3 | %12.1 – %64.6 | %58.6 | %34.5 | 0.2866 |
| İY 1.5 Üst | 3 | 9 | 27 | 1 | 12 / 26 | %46.2 | %28.8 – %64.5 | %55.2 | %34.5 | 0.2542 |
| İY 1.5 Üst | 5 | 9 | 45 | 3 | 16 / 42 | %38.1 | %25.0 – %53.2 | %53.4 | %34.5 | 0.2538 |
| İY 1.5 Üst | 10 | 9 | 90 | 11 | 33 / 79 | %41.8 | %31.5 – %52.8 | %50.7 | %34.5 | 0.2501 |
| İY KG Var | 1 | 9 | 9 | 2 | 2 / 7 | %28.6 | %8.2 – %64.1 | %32.4 | %15.9 | 0.2176 |
| İY KG Var | 3 | 9 | 27 | 5 | 5 / 22 | %22.7 | %10.1 – %43.4 | %30.9 | %15.9 | 0.1831 |
| İY KG Var | 5 | 9 | 45 | 7 | 9 / 38 | %23.7 | %13.0 – %39.2 | %29.8 | %15.9 | 0.1842 |
| İY KG Var | 10 | 9 | 90 | 9 | 18 / 81 | %22.2 | %14.5 – %32.4 | %27.7 | %15.9 | 0.1733 |
| İki Yarıda KG Var | 1 | 9 | 9 | 2 | 1 / 7 | %14.3 | %2.6 – %51.3 | %14.1 | %4.7 | 0.1202 |
| İki Yarıda KG Var | 3 | 9 | 27 | 5 | 3 / 22 | %13.6 | %4.7 – %33.3 | %12.9 | %4.7 | 0.1193 |
| İki Yarıda KG Var | 5 | 9 | 45 | 7 | 3 / 38 | %7.9 | %2.7 – %20.8 | %12.0 | %4.7 | 0.0742 |
| İki Yarıda KG Var | 10 | 9 | 90 | 9 | 5 / 81 | %6.2 | %2.7 – %13.6 | %10.5 | %4.7 | 0.0602 |
| 5.5 Üst | 1 | 9 | 9 | 0 | 1 / 9 | %11.1 | %2.0 – %43.5 | %26.9 | %7.8 | 0.1322 |
| 5.5 Üst | 3 | 9 | 27 | 2 | 5 / 25 | %20.0 | %8.9 – %39.1 | %23.4 | %7.8 | 0.1602 |
| 5.5 Üst | 5 | 9 | 45 | 3 | 7 / 42 | %16.7 | %8.3 – %30.6 | %21.0 | %7.8 | 0.1368 |
| 5.5 Üst | 10 | 9 | 90 | 11 | 13 / 79 | %16.5 | %9.9 – %26.1 | %18.1 | %7.8 | 0.1381 |
| İY 1 & İY 1.5 Üst | 1 | 1 | 1 | 0 | 0 / 1 | %0.0 | %0.0 – %79.3 | %46.9 | %17.1 | 0.2200 |
| İY 1 & İY 1.5 Üst | 3 | 1 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %41.1 | %17.1 | 0.1722 |
| İY 1 & İY 1.5 Üst | 5 | 1 | 5 | 1 | 1 / 4 | %25.0 | %4.6 – %69.9 | %35.6 | %17.1 | 0.2294 |
| İY 1 & İY 1.5 Üst | 10 | 1 | 10 | 1 | 3 / 9 | %33.3 | %12.1 – %64.6 | %29.3 | %17.1 | 0.2436 |
| İY X & İY 1.5 Üst | 1 | 1 | 1 | 0 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %2.9 | 0.0233 |
| İY X & İY 1.5 Üst | 3 | 1 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %15.0 | %2.9 | 0.0226 |
| İY X & İY 1.5 Üst | 5 | 1 | 5 | 1 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.7 | %2.9 | 0.0217 |
| İY X & İY 1.5 Üst | 10 | 1 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %14.1 | %2.9 | 0.1017 |
| İY 2 & İY 1.5 Üst | 1 | 1 | 1 | 0 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.6 | %5.7 | 0.1265 |
| İY 2 & İY 1.5 Üst | 3 | 1 | 3 | 0 | 1 / 3 | %33.3 | %6.1 – %79.2 | %27.9 | %5.7 | 0.2677 |
| İY 2 & İY 1.5 Üst | 5 | 1 | 5 | 0 | 1 / 5 | %20.0 | %3.6 – %62.4 | %24.6 | %5.7 | 0.1762 |
| İY 2 & İY 1.5 Üst | 10 | 1 | 10 | 2 | 2 / 8 | %25.0 | %7.1 – %59.1 | %20.7 | %5.7 | 0.2062 |
| İY/MS 1/1 | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %26.7 | 0.2415 |
| İY/MS 1/1 | 3 | 9 | 27 | 2 | 16 / 25 | %64.0 | %44.5 – %79.8 | %62.1 | %26.7 | 0.2398 |
| İY/MS 1/1 | 5 | 9 | 45 | 8 | 21 / 37 | %56.8 | %40.9 – %71.3 | %59.2 | %26.7 | 0.2438 |
| İY/MS 1/1 | 10 | 9 | 90 | 16 | 35 / 74 | %47.3 | %36.3 – %58.5 | %52.0 | %26.7 | 0.2292 |
| İY/MS 1/0 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.3 | %6.3 | 0.0040 |
| İY/MS 1/0 | 3 | 9 | 27 | 4 | 1 / 23 | %4.3 | %0.8 – %21.0 | %6.3 | %6.3 | 0.0421 |
| İY/MS 1/0 | 5 | 9 | 45 | 8 | 2 / 37 | %5.4 | %1.5 – %17.7 | %6.2 | %6.3 | 0.0512 |
| İY/MS 1/0 | 10 | 9 | 90 | 20 | 4 / 70 | %5.7 | %2.2 – %13.8 | %6.1 | %6.3 | 0.0540 |
| İY/MS 1/2 | 1 | 9 | 9 | 3 | 2 / 6 | %33.3 | %9.7 – %70.0 | %4.8 | %3.9 | 0.3031 |
| İY/MS 1/2 | 3 | 9 | 27 | 6 | 2 / 21 | %9.5 | %2.7 – %28.9 | %4.6 | %3.9 | 0.0881 |
| İY/MS 1/2 | 5 | 9 | 45 | 8 | 3 / 37 | %8.1 | %2.8 – %21.3 | %4.4 | %3.9 | 0.0755 |
| İY/MS 1/2 | 10 | 9 | 90 | 14 | 4 / 76 | %5.3 | %2.1 – %12.8 | %4.1 | %3.9 | 0.0497 |
| İY/MS 0/1 | 1 | 9 | 9 | 0 | 3 / 9 | %33.3 | %12.1 – %64.6 | %21.7 | %12.8 | 0.2397 |
| İY/MS 0/1 | 3 | 9 | 27 | 4 | 8 / 23 | %34.8 | %18.8 – %55.1 | %21.1 | %12.8 | 0.2478 |
| İY/MS 0/1 | 5 | 9 | 45 | 7 | 11 / 38 | %28.9 | %17.0 – %44.8 | %20.6 | %12.8 | 0.2114 |
| İY/MS 0/1 | 10 | 9 | 90 | 17 | 20 / 73 | %27.4 | %18.5 – %38.6 | %19.8 | %12.8 | 0.2038 |
| İY/MS 0/0 | 1 | 9 | 9 | 0 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.1 | %11.8 | 0.1089 |
| İY/MS 0/0 | 3 | 9 | 27 | 5 | 4 / 22 | %18.2 | %7.3 – %38.5 | %20.9 | %11.8 | 0.1479 |
| İY/MS 0/0 | 5 | 9 | 45 | 11 | 5 / 34 | %14.7 | %6.4 – %30.1 | %20.2 | %11.8 | 0.1263 |
| İY/MS 0/0 | 10 | 9 | 90 | 17 | 11 / 73 | %15.1 | %8.6 – %25.0 | %18.6 | %11.8 | 0.1265 |
| İY/MS 0/2 | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.5 | %9.9 | 0.1194 |
| İY/MS 0/2 | 3 | 9 | 27 | 6 | 4 / 21 | %19.0 | %7.7 – %40.0 | %21.4 | %9.9 | 0.1571 |
| İY/MS 0/2 | 5 | 9 | 45 | 9 | 7 / 36 | %19.4 | %9.8 – %35.0 | %20.8 | %9.9 | 0.1579 |
| İY/MS 0/2 | 10 | 9 | 90 | 20 | 14 / 70 | %20.0 | %12.3 – %30.8 | %19.4 | %9.9 | 0.1603 |
| İY/MS 2/1 | 1 | 9 | 9 | 1 | 0 / 8 | %0.0 | %0.0 – %32.4 | %4.7 | %2.7 | 0.0022 |
| İY/MS 2/1 | 3 | 9 | 27 | 3 | 1 / 24 | %4.2 | %0.7 – %20.2 | %4.6 | %2.7 | 0.0405 |
| İY/MS 2/1 | 5 | 9 | 45 | 5 | 2 / 40 | %5.0 | %1.4 – %16.5 | %4.4 | %2.7 | 0.0478 |
| İY/MS 2/1 | 10 | 9 | 90 | 14 | 2 / 76 | %2.6 | %0.7 – %9.1 | %4.2 | %2.7 | 0.0259 |
| İY/MS 2/0 | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %6.1 | %6.7 | 0.1131 |
| İY/MS 2/0 | 3 | 9 | 27 | 4 | 3 / 23 | %13.0 | %4.5 – %32.1 | %6.1 | %6.7 | 0.1181 |
| İY/MS 2/0 | 5 | 9 | 45 | 9 | 5 / 36 | %13.9 | %6.1 – %28.7 | %6.0 | %6.7 | 0.1255 |
| İY/MS 2/0 | 10 | 9 | 90 | 20 | 7 / 70 | %10.0 | %4.9 – %19.2 | %5.9 | %6.7 | 0.0916 |
| İY/MS 2/2 | 1 | 9 | 9 | 0 | 8 / 9 | %88.9 | %56.5 – %98.0 | %68.2 | %19.3 | 0.1218 |
| İY/MS 2/2 | 3 | 9 | 27 | 1 | 18 / 26 | %69.2 | %50.0 – %83.5 | %59.7 | %19.3 | 0.2153 |
| İY/MS 2/2 | 5 | 9 | 45 | 6 | 22 / 39 | %56.4 | %41.0 – %70.7 | %54.5 | %19.3 | 0.2119 |
| İY/MS 2/2 | 10 | 9 | 90 | 18 | 32 / 72 | %44.4 | %33.5 – %55.9 | %45.4 | %19.3 | 0.2077 |

### 2026-12-20 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-rc-lens-reipertswiller | 20.12 15.41 | 23.00 | %95.2 | Eksik |
| 2 | 202612202000-racing-club-de-lens-us-reipertswiller | 20.12 15.41 | 23.00 | %94.4 | Tuttu |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %87.4 | Tuttu |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %84.9 | Tuttu |
| 5 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %78.1 | Eksik |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %76.9 | Eksik |
| 7 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %75.9 | Eksik |
| 8 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %75.9 | Tuttu |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %75.1 | Tuttu |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %71.4 | Tuttu |

</details>

<details><summary>MS X • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %33.0 | Tutmadı |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %32.6 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %32.3 | Eksik |
| 4 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %31.9 | Tuttu |
| 5 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %31.8 | Eksik |
| 6 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %31.6 | Tuttu |
| 7 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %31.1 | Tutmadı |
| 8 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %30.9 | Tuttu |
| 9 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %30.6 | Tutmadı |
| 10 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %30.3 | Eksik |

</details>

<details><summary>MS 2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %93.3 | Tuttu |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %81.6 | Tuttu |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %76.5 | Eksik |
| 4 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %62.9 | Eksik |
| 5 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %61.3 | Tutmadı |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %60.3 | Eksik |
| 7 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %58.9 | Eksik |
| 8 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %55.5 | Tuttu |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %55.4 | Eksik |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %54.5 | Tuttu |

</details>

<details><summary>2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %82.0 | Tutmadı |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %72.8 | Tuttu |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %71.4 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %71.4 | Tutmadı |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %69.0 | Tuttu |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %68.5 | Tuttu |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %68.3 | Tuttu |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %67.5 | Eksik |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %67.0 | Tuttu |
| 10 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.0 | Eksik |

</details>

<details><summary>KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %69.8 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %67.8 | Tuttu |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.6 | Eksik |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %66.0 | Tuttu |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %65.9 | Tuttu |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %65.9 | Tutmadı |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %62.7 | Tuttu |
| 8 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %62.4 | Tuttu |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %61.9 | Tuttu |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %60.7 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %61.5 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %57.9 | Tuttu |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %57.8 | Tutmadı |
| 4 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %57.7 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %57.0 | Tuttu |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %55.9 | Tuttu |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %54.3 | Tuttu |
| 8 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %52.3 | Tutmadı |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %52.0 | Tuttu |
| 10 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %51.4 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %75.0 | Tutmadı |
| 2 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %60.6 | Tuttu |
| 3 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.2 | Eksik |
| 4 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.7 | Tuttu |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %54.2 | Tuttu |
| 6 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %51.4 | Tuttu |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %48.5 | Tuttu |
| 8 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %45.2 | Tutmadı |
| 9 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %43.5 | Tuttu |
| 10 | 202612201730-andorra-fc-cadiz | 20.12 10.09 | 20.30 | %38.9 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.5 | Tuttu |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.3 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %11.2 | Tutmadı |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.6 | Tuttu |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %9.9 | Tutmadı |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %9.7 | Tutmadı |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %9.6 | Tutmadı |
| 8 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %9.2 | Tutmadı |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %8.7 | Tutmadı |
| 10 | 202612201630-puskas-akademia-fc-zalaegerszegi-te | 20.12 10.09 | 19.30 | %8.6 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %64.2 | Tuttu |
| 2 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.3 | Tutmadı |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.4 | Tuttu |
| 4 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %39.0 | Tuttu |
| 5 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %37.0 | Eksik |
| 6 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %36.4 | Tutmadı |
| 7 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %31.8 | Eksik |
| 8 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %29.0 | Tutmadı |
| 9 | 202612201830-fortuna-dusseldorf-rot-weiss-essen | 20.12 10.09 | 21.30 | %27.9 | Eksik |
| 10 | 202612201600-muglaspor-keciorengucu | 20.12 10.09 | 19.00 | %27.4 | Tuttu |

</details>

<details><summary>İY 1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-rc-lens-reipertswiller | 20.12 15.41 | 23.00 | %81.8 | Eksik |
| 2 | 202612202000-racing-club-de-lens-us-reipertswiller | 20.12 15.41 | 23.00 | %80.9 | Tuttu |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %68.9 | Tutmadı |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %63.7 | Tutmadı |
| 5 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %59.0 | Eksik |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.6 | Eksik |
| 7 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %57.2 | Eksik |
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.9 | Tuttu |
| 9 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %55.4 | Tutmadı |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %53.7 | Tuttu |

</details>

<details><summary>İY X • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %50.4 | Tuttu |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %48.5 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %48.5 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %48.4 | Eksik |
| 5 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %48.4 | Tuttu |
| 6 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %46.9 | Tutmadı |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %46.6 | Tuttu |
| 8 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %46.0 | Tuttu |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %45.7 | Tuttu |
| 10 | 202612201515-celta-vigo-atletico-madrid | 20.12 10.09 | 18.15 | %45.3 | Tutmadı |

</details>

<details><summary>İY 2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %77.1 | Tuttu |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %60.6 | Tuttu |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %56.1 | Eksik |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %46.7 | Tutmadı |
| 5 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %45.9 | Eksik |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %43.7 | Eksik |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.8 | Tuttu |
| 8 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %41.7 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %40.9 | Tuttu |
| 10 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %40.7 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %60.1 | Tutmadı |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %49.1 | Tutmadı |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.9 | Tutmadı |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %48.7 | Tutmadı |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %47.2 | Tutmadı |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %46.9 | Tuttu |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %46.5 | Tuttu |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %46.2 | Eksik |
| 9 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %45.5 | Eksik |
| 10 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %45.2 | Tuttu |

</details>

<details><summary>İY KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %30.5 | Tutmadı |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %28.5 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %28.5 | Tutmadı |
| 4 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %28.4 | Tuttu |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %28.0 | Tutmadı |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %27.6 | Tuttu |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %26.3 | Tuttu |
| 8 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %25.5 | Tutmadı |
| 9 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %25.0 | Tutmadı |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %24.7 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %12.8 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.2 | Tutmadı |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.2 | Eksik |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %10.9 | Tutmadı |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %10.6 | Tutmadı |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.3 | Tutmadı |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %9.4 | Tuttu |
| 8 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %8.6 | Tutmadı |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %8.5 | Tutmadı |
| 10 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %8.1 | Tutmadı |

</details>

<details><summary>5.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %27.7 | Tutmadı |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %16.5 | Tutmadı |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %16.0 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %15.7 | Tutmadı |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %14.2 | Tutmadı |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %13.9 | Tuttu |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %13.5 | Tuttu |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %13.2 | Eksik |
| 9 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %13.0 | Eksik |
| 10 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %12.9 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %46.9 | Tutmadı |
| 2 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %35.3 | Tutmadı |
| 3 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %32.0 | Eksik |
| 4 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %30.4 | Tuttu |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %29.8 | Tutmadı |
| 6 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %28.0 | Tuttu |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %26.4 | Tutmadı |
| 8 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %23.7 | Tutmadı |
| 9 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %23.1 | Tuttu |
| 10 | 202612201730-andorra-fc-cadiz | 20.12 10.09 | 20.30 | %19.9 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %15.3 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.8 | Tutmadı |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %14.8 | Eksik |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %14.5 | Tutmadı |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %14.3 | Tutmadı |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %14.1 | Tutmadı |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %13.7 | Tutmadı |
| 8 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %13.3 | Tutmadı |
| 9 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %13.3 | Tutmadı |
| 10 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %13.1 | Tuttu |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %35.6 | Tutmadı |
| 2 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %26.1 | Tutmadı |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %22.0 | Tuttu |
| 4 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %19.9 | Tutmadı |
| 5 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %19.6 | Tutmadı |
| 6 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %18.5 | Eksik |
| 7 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %15.5 | Eksik |
| 8 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.6 | Tuttu |
| 9 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %14.0 | Tutmadı |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %13.9 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-rc-lens-reipertswiller | 20.12 15.41 | 23.00 | %80.6 | Eksik |
| 2 | 202612202000-racing-club-de-lens-us-reipertswiller | 20.12 15.41 | 23.00 | %79.6 | Tuttu |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %66.2 | Tutmadı |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %61.1 | Tutmadı |
| 5 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %54.8 | Eksik |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %53.3 | Eksik |
| 7 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %52.6 | Eksik |
| 8 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %51.6 | Tutmadı |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %51.3 | Tuttu |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %48.4 | Tuttu |

</details>

<details><summary>İY/MS 1/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.5 | Tutmadı |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.4 | Eksik |
| 3 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.3 | Tutmadı |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %6.2 | Tuttu |
| 5 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %6.2 | Tutmadı |
| 6 | 202612201715-merida-ad-cd-extremadura | 20.12 10.09 | 20.15 | %6.2 | Eksik |
| 7 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %6.2 | Tutmadı |
| 8 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %6.1 | Eksik |
| 9 | 202612201630-calcio-lecco-1912-ac-renate | 20.12 10.09 | 19.30 | %6.1 | Eksik |
| 10 | 202612202030-santa-clara-guimaraes | 20.12 12.26 | 23.30 | %6.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %4.8 | Tutmadı |
| 2 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %4.5 | Eksik |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %4.4 | Tutmadı |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %4.4 | Tutmadı |
| 5 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %4.4 | Eksik |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %4.3 | Tutmadı |
| 7 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %4.2 | Tutmadı |
| 8 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %4.2 | Eksik |
| 9 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %4.1 | Tutmadı |
| 10 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %3.8 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %21.2 | Tuttu |
| 2 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %20.5 | Tuttu |
| 3 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %20.3 | Tutmadı |
| 4 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %20.3 | Tuttu |
| 5 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %19.6 | Tutmadı |
| 6 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %19.6 | Tutmadı |
| 7 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %19.5 | Eksik |
| 8 | 202612201900-academia-de-balompie-boliviano-mineros-potosi | 20.12 11.25 | 22.00 | %19.3 | Tuttu |
| 9 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.1 | Tuttu |
| 10 | 202612201800-sc-uniao-torreense-feirense | 20.12 10.09 | 21.00 | %19.1 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %22.6 | Tutmadı |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %21.8 | Tutmadı |
| 3 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %21.4 | Tuttu |
| 4 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %21.3 | Eksik |
| 5 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %20.9 | Eksik |
| 6 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %20.3 | Tutmadı |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %20.0 | Tuttu |
| 8 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %19.5 | Tutmadı |
| 9 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.2 | Tutmadı |
| 10 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %18.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %20.2 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %20.2 | Tutmadı |
| 3 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %19.7 | Eksik |
| 4 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %18.9 | Tutmadı |
| 5 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %18.8 | Eksik |
| 6 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %18.7 | Tutmadı |
| 7 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %18.7 | Eksik |
| 8 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %18.7 | Eksik |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %17.9 | Eksik |
| 10 | 202612201515-celta-vigo-atletico-madrid | 20.12 10.09 | 18.15 | %17.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %4.5 | Tutmadı |
| 2 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %4.5 | Tutmadı |
| 3 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %4.4 | Eksik |
| 4 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %4.3 | Tutmadı |
| 5 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %4.3 | Tutmadı |
| 6 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %4.2 | Eksik |
| 7 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %4.2 | Tutmadı |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %4.1 | Eksik |
| 9 | 202612201900-academia-de-balompie-boliviano-mineros-potosi | 20.12 11.25 | 22.00 | %4.1 | Tutmadı |
| 10 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %3.7 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.3 | Tuttu |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.2 | Eksik |
| 3 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.1 | Tutmadı |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %6.0 | Tutmadı |
| 5 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %6.0 | Tutmadı |
| 6 | 202612201715-merida-ad-cd-extremadura | 20.12 10.09 | 20.15 | %5.9 | Eksik |
| 7 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %5.9 | Tutmadı |
| 8 | 202612201630-calcio-lecco-1912-ac-renate | 20.12 10.09 | 19.30 | %5.8 | Eksik |
| 9 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %5.8 | Eksik |
| 10 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %75.5 | Tuttu |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %57.2 | Tuttu |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %51.9 | Eksik |
| 4 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %39.8 | Eksik |
| 5 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %39.6 | Tutmadı |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %37.4 | Eksik |
| 7 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %35.7 | Eksik |
| 8 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %34.0 | Tuttu |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %33.7 | Eksik |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %33.4 | Tuttu |

</details>
