# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-21

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 9 | 9 | 4 | 4 / 5 | %80.0 | %37.6 – %96.4 | %91.3 | %43.2 | 0.1679 |
| MS 1 | 3 | 9 | 27 | 6 | 18 / 21 | %85.7 | %65.4 – %95.0 | %85.7 | %43.2 | 0.1180 |
| MS 1 | 5 | 9 | 45 | 9 | 30 / 36 | %83.3 | %68.1 – %92.1 | %82.3 | %43.2 | 0.1277 |
| MS 1 | 10 | 9 | 90 | 24 | 50 / 66 | %75.8 | %64.2 – %84.5 | %77.2 | %43.2 | 0.1608 |
| MS X | 1 | 9 | 9 | 4 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.2 | %24.8 | 0.3135 |
| MS X | 3 | 9 | 27 | 10 | 8 / 17 | %47.1 | %26.2 – %69.0 | %33.1 | %24.8 | 0.2732 |
| MS X | 5 | 9 | 45 | 17 | 11 / 28 | %39.3 | %23.6 – %57.6 | %32.9 | %24.8 | 0.2443 |
| MS X | 10 | 9 | 90 | 29 | 22 / 61 | %36.1 | %25.2 – %48.6 | %31.2 | %24.8 | 0.2350 |
| MS 2 | 1 | 9 | 9 | 0 | 9 / 9 | %100.0 | %70.1 – %100.0 | %90.3 | %32.0 | 0.0119 |
| MS 2 | 3 | 9 | 27 | 5 | 19 / 22 | %86.4 | %66.7 – %95.3 | %85.1 | %32.0 | 0.1081 |
| MS 2 | 5 | 9 | 45 | 8 | 31 / 37 | %83.8 | %68.9 – %92.3 | %80.3 | %32.0 | 0.1236 |
| MS 2 | 10 | 9 | 90 | 19 | 51 / 71 | %71.8 | %60.5 – %81.0 | %71.1 | %32.0 | 0.1726 |
| 2.5 Üst | 1 | 9 | 9 | 2 | 4 / 7 | %57.1 | %25.0 – %84.2 | %82.1 | %55.4 | 0.2948 |
| 2.5 Üst | 3 | 9 | 27 | 3 | 18 / 24 | %75.0 | %55.1 – %88.0 | %78.0 | %55.4 | 0.1870 |
| 2.5 Üst | 5 | 9 | 45 | 6 | 27 / 39 | %69.2 | %53.6 – %81.4 | %76.1 | %55.4 | 0.2138 |
| 2.5 Üst | 10 | 9 | 90 | 16 | 52 / 74 | %70.3 | %59.1 – %79.5 | %72.5 | %55.4 | 0.2045 |
| KG Var | 1 | 9 | 9 | 2 | 5 / 7 | %71.4 | %35.9 – %91.8 | %68.6 | %56.7 | 0.2109 |
| KG Var | 3 | 9 | 27 | 5 | 13 / 22 | %59.1 | %38.7 – %76.7 | %67.5 | %56.7 | 0.2502 |
| KG Var | 5 | 9 | 45 | 7 | 24 / 38 | %63.2 | %47.3 – %76.6 | %66.6 | %56.7 | 0.2407 |
| KG Var | 10 | 9 | 90 | 19 | 45 / 71 | %63.4 | %51.8 – %73.6 | %64.5 | %56.7 | 0.2312 |
| 2.5 Üst & KG Var | 1 | 9 | 9 | 1 | 6 / 8 | %75.0 | %40.9 – %92.9 | %60.2 | %44.1 | 0.2319 |
| 2.5 Üst & KG Var | 3 | 9 | 27 | 5 | 13 / 22 | %59.1 | %38.7 – %76.7 | %59.1 | %44.1 | 0.2576 |
| 2.5 Üst & KG Var | 5 | 9 | 45 | 8 | 22 / 37 | %59.5 | %43.5 – %73.7 | %58.1 | %44.1 | 0.2399 |
| 2.5 Üst & KG Var | 10 | 9 | 90 | 18 | 39 / 72 | %54.2 | %42.7 – %65.2 | %55.5 | %44.1 | 0.2505 |
| MS 1 & 2.5 Üst | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %70.6 | %27.2 | 0.2545 |
| MS 1 & 2.5 Üst | 3 | 9 | 27 | 3 | 13 / 24 | %54.2 | %35.1 – %72.1 | %63.9 | %27.2 | 0.2479 |
| MS 1 & 2.5 Üst | 5 | 9 | 45 | 6 | 21 / 39 | %53.8 | %38.6 – %68.4 | %61.0 | %27.2 | 0.2414 |
| MS 1 & 2.5 Üst | 10 | 9 | 90 | 17 | 35 / 73 | %47.9 | %36.9 – %59.2 | %54.7 | %27.2 | 0.2365 |
| MS X & 2.5 Üst | 1 | 9 | 9 | 2 | 1 / 7 | %14.3 | %2.6 – %51.3 | %10.6 | %7.7 | 0.1215 |
| MS X & 2.5 Üst | 3 | 9 | 27 | 5 | 1 / 22 | %4.5 | %0.8 – %21.8 | %10.2 | %7.7 | 0.0456 |
| MS X & 2.5 Üst | 5 | 9 | 45 | 7 | 5 / 38 | %13.2 | %5.8 – %27.3 | %9.9 | %7.7 | 0.1127 |
| MS X & 2.5 Üst | 10 | 9 | 90 | 19 | 8 / 71 | %11.3 | %5.8 – %20.7 | %9.3 | %7.7 | 0.0986 |
| MS 2 & 2.5 Üst | 1 | 9 | 9 | 2 | 7 / 7 | %100.0 | %64.6 – %100.0 | %68.6 | %20.5 | 0.1071 |
| MS 2 & 2.5 Üst | 3 | 9 | 27 | 5 | 16 / 22 | %72.7 | %51.8 – %86.8 | %60.6 | %20.5 | 0.1912 |
| MS 2 & 2.5 Üst | 5 | 9 | 45 | 9 | 24 / 36 | %66.7 | %50.3 – %79.8 | %55.5 | %20.5 | 0.2169 |
| MS 2 & 2.5 Üst | 10 | 9 | 90 | 18 | 34 / 72 | %47.2 | %36.1 – %58.6 | %46.2 | %20.5 | 0.2147 |
| İY 1 | 1 | 9 | 9 | 5 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %35.9 | 0.4033 |
| İY 1 | 3 | 9 | 27 | 6 | 13 / 21 | %61.9 | %40.9 – %79.2 | %66.0 | %35.9 | 0.2540 |
| İY 1 | 5 | 9 | 45 | 9 | 24 / 36 | %66.7 | %50.3 – %79.8 | %62.9 | %35.9 | 0.2398 |
| İY 1 | 10 | 9 | 90 | 25 | 40 / 65 | %61.5 | %49.4 – %72.4 | %58.6 | %35.9 | 0.2405 |
| İY X | 1 | 9 | 9 | 2 | 5 / 7 | %71.4 | %35.9 – %91.8 | %50.4 | %34.8 | 0.2358 |
| İY X | 3 | 9 | 27 | 10 | 9 / 17 | %52.9 | %31.0 – %73.8 | %49.1 | %34.8 | 0.2359 |
| İY X | 5 | 9 | 45 | 18 | 12 / 27 | %44.4 | %27.6 – %62.7 | %48.2 | %34.8 | 0.2317 |
| İY X | 10 | 9 | 90 | 35 | 25 / 55 | %45.5 | %33.0 – %58.5 | %47.0 | %34.8 | 0.2426 |
| İY 2 | 1 | 9 | 9 | 0 | 8 / 9 | %88.9 | %56.5 – %98.0 | %71.1 | %29.3 | 0.1491 |
| İY 2 | 3 | 9 | 27 | 4 | 18 / 23 | %78.3 | %58.1 – %90.3 | %64.7 | %29.3 | 0.1912 |
| İY 2 | 5 | 9 | 45 | 8 | 26 / 37 | %70.3 | %54.2 – %82.5 | %60.2 | %29.3 | 0.2046 |
| İY 2 | 10 | 9 | 90 | 21 | 41 / 69 | %59.4 | %47.6 – %70.2 | %53.1 | %29.3 | 0.2152 |
| İY 1.5 Üst | 1 | 9 | 9 | 2 | 2 / 7 | %28.6 | %8.2 – %64.1 | %59.5 | %38.3 | 0.2951 |
| İY 1.5 Üst | 3 | 9 | 27 | 4 | 11 / 23 | %47.8 | %29.2 – %67.0 | %55.2 | %38.3 | 0.2548 |
| İY 1.5 Üst | 5 | 9 | 45 | 8 | 14 / 37 | %37.8 | %24.1 – %53.9 | %53.3 | %38.3 | 0.2469 |
| İY 1.5 Üst | 10 | 9 | 90 | 18 | 31 / 72 | %43.1 | %32.3 – %54.6 | %50.2 | %38.3 | 0.2524 |
| İY KG Var | 1 | 9 | 9 | 4 | 1 / 5 | %20.0 | %3.6 – %62.4 | %30.2 | %21.1 | 0.1848 |
| İY KG Var | 3 | 9 | 27 | 8 | 2 / 19 | %10.5 | %2.9 – %31.4 | %29.3 | %21.1 | 0.1400 |
| İY KG Var | 5 | 9 | 45 | 11 | 6 / 34 | %17.6 | %8.3 – %33.5 | %28.8 | %21.1 | 0.1598 |
| İY KG Var | 10 | 9 | 90 | 21 | 13 / 69 | %18.8 | %11.4 – %29.6 | %27.1 | %21.1 | 0.1618 |
| İki Yarıda KG Var | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %12.5 | %5.7 | 0.0163 |
| İki Yarıda KG Var | 3 | 9 | 27 | 8 | 1 / 19 | %5.3 | %0.9 – %24.6 | %11.7 | %5.7 | 0.0576 |
| İki Yarıda KG Var | 5 | 9 | 45 | 11 | 3 / 34 | %8.8 | %3.0 – %23.0 | %11.3 | %5.7 | 0.0821 |
| İki Yarıda KG Var | 10 | 9 | 90 | 22 | 5 / 68 | %7.4 | %3.2 – %16.1 | %10.1 | %5.7 | 0.0699 |
| 5.5 Üst | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %27.8 | %8.3 | 0.0794 |
| 5.5 Üst | 3 | 9 | 27 | 3 | 6 / 24 | %25.0 | %12.0 – %44.9 | %23.0 | %8.3 | 0.1877 |
| 5.5 Üst | 5 | 9 | 45 | 6 | 7 / 39 | %17.9 | %9.0 – %32.7 | %21.0 | %8.3 | 0.1447 |
| 5.5 Üst | 10 | 9 | 90 | 16 | 14 / 74 | %18.9 | %11.6 – %29.3 | %17.9 | %8.3 | 0.1524 |
| İY 1 & İY 1.5 Üst | 1 | 2 | 2 | 0 | 0 / 2 | %0.0 | %0.0 – %65.8 | %36.7 | %13.8 | 0.1449 |
| İY 1 & İY 1.5 Üst | 3 | 2 | 6 | 1 | 0 / 5 | %0.0 | %0.0 – %43.4 | %32.3 | %13.8 | 0.1131 |
| İY 1 & İY 1.5 Üst | 5 | 2 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %31.6 | %13.8 | 0.1067 |
| İY 1 & İY 1.5 Üst | 10 | 2 | 20 | 8 | 1 / 12 | %8.3 | %1.5 – %35.4 | %30.3 | %13.8 | 0.1304 |
| İY X & İY 1.5 Üst | 1 | 2 | 2 | 2 | 0 / 0 | — | — | — | %8.0 | — |
| İY X & İY 1.5 Üst | 3 | 2 | 6 | 4 | 0 / 2 | %0.0 | %0.0 – %65.8 | %15.2 | %8.0 | 0.0232 |
| İY X & İY 1.5 Üst | 5 | 2 | 10 | 5 | 0 / 5 | %0.0 | %0.0 – %43.4 | %14.9 | %8.0 | 0.0222 |
| İY X & İY 1.5 Üst | 10 | 2 | 20 | 10 | 0 / 10 | %0.0 | %0.0 – %27.8 | %14.6 | %8.0 | 0.0215 |
| İY 2 & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.6 | %10.3 | 0.1265 |
| İY 2 & İY 1.5 Üst | 3 | 2 | 6 | 2 | 2 / 4 | %50.0 | %15.0 – %85.0 | %32.2 | %10.3 | 0.2750 |
| İY 2 & İY 1.5 Üst | 5 | 2 | 10 | 4 | 3 / 6 | %50.0 | %18.8 – %81.2 | %29.5 | %10.3 | 0.2961 |
| İY 2 & İY 1.5 Üst | 10 | 2 | 20 | 9 | 4 / 11 | %36.4 | %15.2 – %64.6 | %24.0 | %10.3 | 0.2472 |
| İY/MS 1/1 | 1 | 9 | 9 | 5 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %26.0 | 0.3836 |
| İY/MS 1/1 | 3 | 9 | 27 | 6 | 13 / 21 | %61.9 | %40.9 – %79.2 | %63.3 | %26.0 | 0.2544 |
| İY/MS 1/1 | 5 | 9 | 45 | 8 | 21 / 37 | %56.8 | %40.9 – %71.3 | %59.3 | %26.0 | 0.2541 |
| İY/MS 1/1 | 10 | 9 | 90 | 25 | 33 / 65 | %50.8 | %38.9 – %62.5 | %54.8 | %26.0 | 0.2449 |
| İY/MS 1/0 | 1 | 9 | 9 | 4 | 0 / 5 | %0.0 | %0.0 – %43.4 | %6.4 | %6.4 | 0.0040 |
| İY/MS 1/0 | 3 | 9 | 27 | 9 | 0 / 18 | %0.0 | %0.0 – %17.6 | %6.3 | %6.4 | 0.0040 |
| İY/MS 1/0 | 5 | 9 | 45 | 13 | 0 / 32 | %0.0 | %0.0 – %10.7 | %6.3 | %6.4 | 0.0039 |
| İY/MS 1/0 | 10 | 9 | 90 | 26 | 3 / 64 | %4.7 | %1.6 – %12.9 | %6.2 | %6.4 | 0.0450 |
| İY/MS 1/2 | 1 | 9 | 9 | 3 | 1 / 6 | %16.7 | %3.0 – %56.4 | %4.8 | %3.5 | 0.1533 |
| İY/MS 1/2 | 3 | 9 | 27 | 6 | 1 / 21 | %4.8 | %0.8 – %22.7 | %4.5 | %3.5 | 0.0452 |
| İY/MS 1/2 | 5 | 9 | 45 | 10 | 2 / 35 | %5.7 | %1.6 – %18.6 | %4.4 | %3.5 | 0.0540 |
| İY/MS 1/2 | 10 | 9 | 90 | 19 | 3 / 71 | %4.2 | %1.4 – %11.7 | %4.1 | %3.5 | 0.0403 |
| İY/MS 0/1 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.3 | %14.7 | 0.0499 |
| İY/MS 0/1 | 3 | 9 | 27 | 3 | 5 / 24 | %20.8 | %9.2 – %40.5 | %21.3 | %14.7 | 0.1666 |
| İY/MS 0/1 | 5 | 9 | 45 | 10 | 8 / 35 | %22.9 | %12.1 – %39.0 | %20.8 | %14.7 | 0.1778 |
| İY/MS 0/1 | 10 | 9 | 90 | 24 | 14 / 66 | %21.2 | %13.1 – %32.5 | %20.1 | %14.7 | 0.1682 |
| İY/MS 0/0 | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %23.2 | %11.4 | 0.2517 |
| İY/MS 0/0 | 3 | 9 | 27 | 11 | 4 / 16 | %25.0 | %10.2 – %49.5 | %22.2 | %11.4 | 0.1829 |
| İY/MS 0/0 | 5 | 9 | 45 | 20 | 4 / 25 | %16.0 | %6.4 – %34.7 | %21.5 | %11.4 | 0.1323 |
| İY/MS 0/0 | 10 | 9 | 90 | 33 | 10 / 57 | %17.5 | %9.8 – %29.4 | %20.1 | %11.4 | 0.1437 |
| İY/MS 0/2 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.8 | %8.7 | 0.0519 |
| İY/MS 0/2 | 3 | 9 | 27 | 9 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.9 | %8.7 | 0.1421 |
| İY/MS 0/2 | 5 | 9 | 45 | 11 | 6 / 34 | %17.6 | %8.3 – %33.5 | %21.2 | %8.7 | 0.1467 |
| İY/MS 0/2 | 10 | 9 | 90 | 22 | 12 / 68 | %17.6 | %10.4 – %28.4 | %20.1 | %8.7 | 0.1463 |
| İY/MS 2/1 | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 3 | 9 | 27 | 9 | 0 / 18 | %0.0 | %0.0 – %17.6 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 5 | 9 | 45 | 13 | 0 / 32 | %0.0 | %0.0 – %10.7 | %4.4 | %2.6 | 0.0019 |
| İY/MS 2/1 | 10 | 9 | 90 | 24 | 3 / 66 | %4.5 | %1.6 – %12.5 | %4.2 | %2.6 | 0.0436 |
| İY/MS 2/0 | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.2 | %7.1 | 0.0038 |
| İY/MS 2/0 | 3 | 9 | 27 | 9 | 3 / 18 | %16.7 | %5.8 – %39.2 | %6.1 | %7.1 | 0.1499 |
| İY/MS 2/0 | 5 | 9 | 45 | 12 | 3 / 33 | %9.1 | %3.1 – %23.6 | %6.0 | %7.1 | 0.0834 |
| İY/MS 2/0 | 10 | 9 | 90 | 27 | 6 / 63 | %9.5 | %4.4 – %19.3 | %5.9 | %7.1 | 0.0874 |
| İY/MS 2/2 | 1 | 9 | 9 | 0 | 8 / 9 | %88.9 | %56.5 – %98.0 | %69.2 | %19.7 | 0.1579 |
| İY/MS 2/2 | 3 | 9 | 27 | 4 | 16 / 23 | %69.6 | %49.1 – %84.4 | %61.9 | %19.7 | 0.2116 |
| İY/MS 2/2 | 5 | 9 | 45 | 8 | 23 / 37 | %62.2 | %46.1 – %75.9 | %56.8 | %19.7 | 0.2159 |
| İY/MS 2/2 | 10 | 9 | 90 | 21 | 35 / 69 | %50.7 | %39.2 – %62.2 | %48.5 | %19.7 | 0.2153 |

### 2026-12-21 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %85.5 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %76.4 | Tuttu |
| 3 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %74.2 | Tuttu |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %64.9 | Tutmadı |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %60.2 | Tuttu |
| 6 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %50.5 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %50.3 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %47.4 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %46.5 | Tutmadı |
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
| 4 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %75.6 | Tuttu |
| 5 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %75.1 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %74.7 | Eksik |
| 7 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %63.4 | Eksik |
| 8 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %61.6 | Eksik |
| 9 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %57.1 | Tutmadı |
| 10 | 202612211300-asteras-tripolis-ii-panionios-gss | 21.12 04.40 | 16.00 | %52.9 | Eksik |

</details>

<details><summary>2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %76.0 | Eksik |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %72.0 | Tuttu |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %68.6 | Eksik |
| 4 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %65.6 | Tutmadı |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %64.8 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %63.6 | Eksik |
| 7 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %62.9 | Eksik |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %62.5 | Tuttu |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %63.5 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %61.8 | Tutmadı |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %53.1 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %52.8 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %49.1 | Eksik |
| 8 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %45.6 | Eksik |
| 9 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %44.9 | Eksik |
| 10 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %44.3 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %48.1 | Tuttu |
| 2 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %44.3 | Tutmadı |
| 3 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %44.3 | Tutmadı |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %42.5 | Tutmadı |
| 5 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %34.0 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %33.0 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %32.8 | Tutmadı |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.5 | Tuttu |
| 6 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.5 | Eksik |
| 7 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.3 | Tutmadı |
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
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %35.8 | Tutmadı |
| 7 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %34.5 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.8 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.7 | Eksik |
| 10 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %21.1 | Eksik |

</details>

<details><summary>İY 1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %67.0 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %55.3 | Tuttu |
| 3 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %53.1 | Tuttu |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %47.6 | Tutmadı |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %46.2 | Tuttu |
| 6 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Eksik |
| 7 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %38.4 | Eksik |
| 8 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %37.4 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %37.2 | Tutmadı |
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
| 4 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %55.0 | Tuttu |
| 5 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %54.0 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %53.8 | Eksik |
| 7 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %44.2 | Eksik |
| 8 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %43.2 | Eksik |
| 9 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.9 | Tutmadı |
| 10 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %39.7 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %52.5 | Eksik |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %49.0 | Tuttu |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %46.6 | Eksik |
| 4 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %45.1 | Tutmadı |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %43.6 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %42.9 | Eksik |
| 7 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %42.5 | Eksik |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %42.0 | Tuttu |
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
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %25.9 | Tutmadı |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %25.7 | Tuttu |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.1 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.9 | Tutmadı |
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
| 4 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %12.0 | Tutmadı |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %10.8 | Eksik |
| 7 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.5 | Eksik |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.2 | Tuttu |
| 9 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %9.0 | Eksik |
| 10 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.4 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %26.4 | Tutmadı |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %24.1 | Tutmadı |
| 3 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %23.8 | Tutmadı |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %22.1 | Tutmadı |
| 5 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %17.7 | Eksik |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %17.4 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %17.4 | Tutmadı |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %13.8 | Tutmadı |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %13.3 | Tutmadı |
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
| 7 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %17.7 | Tutmadı |
| 8 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.8 | Tuttu |
| 10 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %10.8 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %64.0 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %51.6 | Tuttu |
| 3 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %49.2 | Tuttu |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %41.8 | Tutmadı |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %39.2 | Tuttu |
| 6 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %30.8 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %30.7 | Eksik |
| 8 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %28.5 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %28.5 | Tutmadı |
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
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.9 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %4.4 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %4.1 | Tutmadı |
| 3 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %4.0 | Eksik |
| 4 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %3.9 | Eksik |
| 5 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %3.9 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %3.9 | Eksik |
| 7 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %3.8 | Eksik |
| 8 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %3.6 | Tutmadı |
| 9 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %3.5 | Eksik |
| 10 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %3.4 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211400-mumbai-city-inter-kashi | 21.12 05.40 | 17.00 | %22.0 | Tutmadı |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %21.6 | Tutmadı |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %19.4 | Tutmadı |
| 4 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %17.6 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %16.9 | Tutmadı |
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
| 6 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %20.7 | Tutmadı |
| 7 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %20.5 | Eksik |
| 8 | 202612211300-asteras-tripolis-ii-panionios-gss | 21.12 04.40 | 16.00 | %19.8 | Eksik |
| 9 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.7 | Eksik |
| 10 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %19.0 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %4.2 | Tutmadı |
| 2 | 202612211235-al-ula-fc-al-tai-fc | 21.12 04.40 | 15.35 | %4.0 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %3.7 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %3.7 | Tutmadı |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %3.7 | Tutmadı |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %3.7 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %3.7 | Eksik |
| 8 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %3.4 | Eksik |
| 9 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %3.2 | Tutmadı |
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
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.7 | Tuttu |
| 10 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %66.6 | Tuttu |
| 2 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %63.8 | Eksik |
| 3 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %51.5 | Eksik |
| 4 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %50.8 | Tuttu |
| 5 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %49.9 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %49.6 | Eksik |
| 7 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %38.9 | Eksik |
| 8 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %37.6 | Eksik |
| 9 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %34.5 | Tutmadı |
| 10 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %31.3 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-21

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 10 | 10 | 2 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %41.8 | 0.0169 |
| MS 1 | 3 | 10 | 30 | 5 | 22 / 25 | %88.0 | %70.0 – %95.8 | %83.9 | %41.8 | 0.1029 |
| MS 1 | 5 | 10 | 50 | 8 | 35 / 42 | %83.3 | %69.4 – %91.7 | %80.4 | %41.8 | 0.1220 |
| MS 1 | 10 | 10 | 100 | 22 | 58 / 78 | %74.4 | %63.7 – %82.7 | %74.1 | %41.8 | 0.1542 |
| MS X | 1 | 10 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %33.1 | %25.6 | 0.2722 |
| MS X | 3 | 10 | 30 | 10 | 10 / 20 | %50.0 | %29.9 – %70.1 | %32.0 | %25.6 | 0.2911 |
| MS X | 5 | 10 | 50 | 16 | 16 / 34 | %47.1 | %31.5 – %63.3 | %31.2 | %25.6 | 0.2776 |
| MS X | 10 | 10 | 100 | 21 | 33 / 79 | %41.8 | %31.5 – %52.8 | %29.6 | %25.6 | 0.2598 |
| MS 2 | 1 | 10 | 10 | 1 | 9 / 9 | %100.0 | %70.1 – %100.0 | %89.1 | %32.6 | 0.0158 |
| MS 2 | 3 | 10 | 30 | 4 | 23 / 26 | %88.5 | %71.0 – %96.0 | %82.7 | %32.6 | 0.1027 |
| MS 2 | 5 | 10 | 50 | 9 | 33 / 41 | %80.5 | %66.0 – %89.8 | %77.7 | %32.6 | 0.1311 |
| MS 2 | 10 | 10 | 100 | 22 | 51 / 78 | %65.4 | %54.3 – %75.0 | %67.5 | %32.6 | 0.1858 |
| 2.5 Üst | 1 | 10 | 10 | 1 | 6 / 9 | %66.7 | %35.4 – %87.9 | %81.5 | %54.9 | 0.2386 |
| 2.5 Üst | 3 | 10 | 30 | 4 | 17 / 26 | %65.4 | %46.2 – %80.6 | %78.1 | %54.9 | 0.2303 |
| 2.5 Üst | 5 | 10 | 50 | 7 | 27 / 43 | %62.8 | %47.9 – %75.6 | %76.0 | %54.9 | 0.2412 |
| 2.5 Üst | 10 | 10 | 100 | 16 | 56 / 84 | %66.7 | %56.1 – %75.8 | %72.5 | %54.9 | 0.2231 |
| KG Var | 1 | 10 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %71.4 | %52.8 | 0.3199 |
| KG Var | 3 | 10 | 30 | 7 | 15 / 23 | %65.2 | %44.9 – %81.2 | %68.8 | %52.8 | 0.2351 |
| KG Var | 5 | 10 | 50 | 10 | 22 / 40 | %55.0 | %39.8 – %69.3 | %67.3 | %52.8 | 0.2584 |
| KG Var | 10 | 10 | 100 | 19 | 53 / 81 | %65.4 | %54.6 – %74.9 | %64.9 | %52.8 | 0.2318 |
| 2.5 Üst & KG Var | 1 | 10 | 10 | 3 | 4 / 7 | %57.1 | %25.0 – %84.2 | %63.6 | %39.5 | 0.2654 |
| 2.5 Üst & KG Var | 3 | 10 | 30 | 7 | 10 / 23 | %43.5 | %25.6 – %63.2 | %60.9 | %39.5 | 0.2754 |
| 2.5 Üst & KG Var | 5 | 10 | 50 | 10 | 18 / 40 | %45.0 | %30.7 – %60.2 | %59.2 | %39.5 | 0.2686 |
| 2.5 Üst & KG Var | 10 | 10 | 100 | 17 | 41 / 83 | %49.4 | %38.9 – %59.9 | %56.0 | %39.5 | 0.2580 |
| MS 1 & 2.5 Üst | 1 | 10 | 10 | 0 | 6 / 10 | %60.0 | %31.3 – %83.2 | %68.9 | %25.9 | 0.2599 |
| MS 1 & 2.5 Üst | 3 | 10 | 30 | 2 | 14 / 28 | %50.0 | %32.6 – %67.4 | %62.4 | %25.9 | 0.2478 |
| MS 1 & 2.5 Üst | 5 | 10 | 50 | 7 | 23 / 43 | %53.5 | %38.9 – %67.5 | %59.3 | %25.9 | 0.2388 |
| MS 1 & 2.5 Üst | 10 | 10 | 100 | 18 | 40 / 82 | %48.8 | %38.3 – %59.4 | %52.6 | %25.9 | 0.2283 |
| MS X & 2.5 Üst | 1 | 10 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %11.6 | %7.4 | 0.3428 |
| MS X & 2.5 Üst | 3 | 10 | 30 | 7 | 4 / 23 | %17.4 | %7.0 – %37.1 | %10.5 | %7.4 | 0.1450 |
| MS X & 2.5 Üst | 5 | 10 | 50 | 10 | 8 / 40 | %20.0 | %10.5 – %34.8 | %10.0 | %7.4 | 0.1670 |
| MS X & 2.5 Üst | 10 | 10 | 100 | 21 | 11 / 79 | %13.9 | %8.0 – %23.2 | %9.2 | %7.4 | 0.1187 |
| MS 2 & 2.5 Üst | 1 | 10 | 10 | 2 | 7 / 8 | %87.5 | %52.9 – %97.8 | %69.2 | %21.5 | 0.1369 |
| MS 2 & 2.5 Üst | 3 | 10 | 30 | 7 | 16 / 23 | %69.6 | %49.1 – %84.4 | %60.1 | %21.5 | 0.1829 |
| MS 2 & 2.5 Üst | 5 | 10 | 50 | 11 | 25 / 39 | %64.1 | %48.4 – %77.3 | %54.0 | %21.5 | 0.2086 |
| MS 2 & 2.5 Üst | 10 | 10 | 100 | 19 | 41 / 81 | %50.6 | %40.0 – %61.2 | %44.0 | %21.5 | 0.2187 |
| İY 1 | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %36.7 | 0.2428 |
| İY 1 | 3 | 10 | 30 | 4 | 18 / 26 | %69.2 | %50.0 – %83.5 | %64.5 | %36.7 | 0.2251 |
| İY 1 | 5 | 10 | 50 | 9 | 26 / 41 | %63.4 | %48.1 – %76.4 | %61.2 | %36.7 | 0.2374 |
| İY 1 | 10 | 10 | 100 | 22 | 45 / 78 | %57.7 | %46.6 – %68.0 | %56.0 | %36.7 | 0.2353 |
| İY X | 1 | 10 | 10 | 1 | 4 / 9 | %44.4 | %18.9 – %73.3 | %49.1 | %34.4 | 0.2341 |
| İY X | 3 | 10 | 30 | 8 | 10 / 22 | %45.5 | %26.9 – %65.3 | %47.8 | %34.4 | 0.2372 |
| İY X | 5 | 10 | 50 | 16 | 14 / 34 | %41.2 | %26.4 – %57.8 | %47.0 | %34.4 | 0.2374 |
| İY X | 10 | 10 | 100 | 27 | 30 / 73 | %41.1 | %30.5 – %52.6 | %45.1 | %34.4 | 0.2354 |
| İY 2 | 1 | 10 | 10 | 1 | 9 / 9 | %100.0 | %70.1 – %100.0 | %70.4 | %28.9 | 0.0952 |
| İY 2 | 3 | 10 | 30 | 3 | 22 / 27 | %81.5 | %63.3 – %91.8 | %62.5 | %28.9 | 0.1950 |
| İY 2 | 5 | 10 | 50 | 10 | 27 / 40 | %67.5 | %52.0 – %79.9 | %58.3 | %28.9 | 0.2118 |
| İY 2 | 10 | 10 | 100 | 24 | 42 / 76 | %55.3 | %44.1 – %65.9 | %50.2 | %28.9 | 0.2238 |
| İY 1.5 Üst | 1 | 10 | 10 | 1 | 3 / 9 | %33.3 | %12.1 – %64.6 | %58.6 | %34.5 | 0.2866 |
| İY 1.5 Üst | 3 | 10 | 30 | 3 | 12 / 27 | %44.4 | %27.6 – %62.7 | %54.8 | %34.5 | 0.2523 |
| İY 1.5 Üst | 5 | 10 | 50 | 7 | 16 / 43 | %37.2 | %24.4 – %52.1 | %53.2 | %34.5 | 0.2526 |
| İY 1.5 Üst | 10 | 10 | 100 | 17 | 34 / 83 | %41.0 | %31.0 – %51.7 | %50.2 | %34.5 | 0.2480 |
| İY KG Var | 1 | 10 | 10 | 3 | 2 / 7 | %28.6 | %8.2 – %64.1 | %32.4 | %16.2 | 0.2176 |
| İY KG Var | 3 | 10 | 30 | 8 | 5 / 22 | %22.7 | %10.1 – %43.4 | %30.9 | %16.2 | 0.1831 |
| İY KG Var | 5 | 10 | 50 | 11 | 9 / 39 | %23.1 | %12.6 – %38.3 | %29.7 | %16.2 | 0.1812 |
| İY KG Var | 10 | 10 | 100 | 17 | 19 / 83 | %22.9 | %15.2 – %33.0 | %27.7 | %16.2 | 0.1766 |
| İki Yarıda KG Var | 1 | 10 | 10 | 3 | 1 / 7 | %14.3 | %2.6 – %51.3 | %14.1 | %4.9 | 0.1202 |
| İki Yarıda KG Var | 3 | 10 | 30 | 8 | 3 / 22 | %13.6 | %4.7 – %33.3 | %12.9 | %4.9 | 0.1193 |
| İki Yarıda KG Var | 5 | 10 | 50 | 11 | 4 / 39 | %10.3 | %4.1 – %23.6 | %11.9 | %4.9 | 0.0935 |
| İki Yarıda KG Var | 10 | 10 | 100 | 17 | 6 / 83 | %7.2 | %3.4 – %14.9 | %10.4 | %4.9 | 0.0688 |
| 5.5 Üst | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %26.9 | %8.2 | 0.1322 |
| 5.5 Üst | 3 | 10 | 30 | 4 | 5 / 26 | %19.2 | %8.5 – %37.9 | %22.9 | %8.2 | 0.1546 |
| 5.5 Üst | 5 | 10 | 50 | 7 | 7 / 43 | %16.3 | %8.1 – %30.0 | %20.8 | %8.2 | 0.1339 |
| 5.5 Üst | 10 | 10 | 100 | 17 | 15 / 83 | %18.1 | %11.3 – %27.7 | %17.7 | %8.2 | 0.1519 |
| İY 1 & İY 1.5 Üst | 1 | 2 | 2 | 0 | 0 / 2 | %0.0 | %0.0 – %65.8 | %36.7 | %15.0 | 0.1449 |
| İY 1 & İY 1.5 Üst | 3 | 2 | 6 | 1 | 0 / 5 | %0.0 | %0.0 – %43.4 | %31.0 | %15.0 | 0.1042 |
| İY 1 & İY 1.5 Üst | 5 | 2 | 10 | 3 | 1 / 7 | %14.3 | %2.6 – %51.3 | %30.7 | %15.0 | 0.1563 |
| İY 1 & İY 1.5 Üst | 10 | 2 | 20 | 7 | 3 / 13 | %23.1 | %8.2 – %50.3 | %27.2 | %15.0 | 0.1846 |
| İY X & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %5.0 | 0.0233 |
| İY X & İY 1.5 Üst | 3 | 2 | 6 | 4 | 0 / 2 | %0.0 | %0.0 – %65.8 | %15.0 | %5.0 | 0.0226 |
| İY X & İY 1.5 Üst | 5 | 2 | 10 | 5 | 0 / 5 | %0.0 | %0.0 – %43.4 | %14.6 | %5.0 | 0.0212 |
| İY X & İY 1.5 Üst | 10 | 2 | 20 | 9 | 1 / 11 | %9.1 | %1.6 – %37.7 | %14.0 | %5.0 | 0.0866 |
| İY 2 & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.6 | %7.5 | 0.1265 |
| İY 2 & İY 1.5 Üst | 3 | 2 | 6 | 3 | 1 / 3 | %33.3 | %6.1 – %79.2 | %27.9 | %7.5 | 0.2677 |
| İY 2 & İY 1.5 Üst | 5 | 2 | 10 | 4 | 1 / 6 | %16.7 | %3.0 – %56.4 | %23.5 | %7.5 | 0.1521 |
| İY 2 & İY 1.5 Üst | 10 | 2 | 20 | 10 | 3 / 10 | %30.0 | %10.8 – %60.3 | %19.4 | %7.5 | 0.2476 |
| İY/MS 1/1 | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %26.8 | 0.2415 |
| İY/MS 1/1 | 3 | 10 | 30 | 4 | 17 / 26 | %65.4 | %46.2 – %80.6 | %61.6 | %26.8 | 0.2396 |
| İY/MS 1/1 | 5 | 10 | 50 | 10 | 23 / 40 | %57.5 | %42.2 – %71.5 | %58.1 | %26.8 | 0.2450 |
| İY/MS 1/1 | 10 | 10 | 100 | 22 | 37 / 78 | %47.4 | %36.7 – %58.4 | %51.4 | %26.8 | 0.2285 |
| İY/MS 1/0 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.3 | %6.2 | 0.0040 |
| İY/MS 1/0 | 3 | 10 | 30 | 7 | 1 / 23 | %4.3 | %0.8 – %21.0 | %6.3 | %6.2 | 0.0421 |
| İY/MS 1/0 | 5 | 10 | 50 | 13 | 2 / 37 | %5.4 | %1.5 – %17.7 | %6.2 | %6.2 | 0.0512 |
| İY/MS 1/0 | 10 | 10 | 100 | 29 | 4 / 71 | %5.6 | %2.2 – %13.6 | %6.1 | %6.2 | 0.0533 |
| İY/MS 1/2 | 1 | 10 | 10 | 4 | 2 / 6 | %33.3 | %9.7 – %70.0 | %4.8 | %3.8 | 0.3031 |
| İY/MS 1/2 | 3 | 10 | 30 | 8 | 2 / 22 | %9.1 | %2.5 – %27.8 | %4.6 | %3.8 | 0.0841 |
| İY/MS 1/2 | 5 | 10 | 50 | 12 | 3 / 38 | %7.9 | %2.7 – %20.8 | %4.4 | %3.8 | 0.0736 |
| İY/MS 1/2 | 10 | 10 | 100 | 22 | 4 / 78 | %5.1 | %2.0 – %12.5 | %4.1 | %3.8 | 0.0484 |
| İY/MS 0/1 | 1 | 10 | 10 | 0 | 3 / 10 | %30.0 | %10.8 – %60.3 | %21.7 | %12.6 | 0.2204 |
| İY/MS 0/1 | 3 | 10 | 30 | 5 | 8 / 25 | %32.0 | %17.2 – %51.6 | %21.1 | %12.6 | 0.2314 |
| İY/MS 0/1 | 5 | 10 | 50 | 9 | 11 / 41 | %26.8 | %15.7 – %41.9 | %20.5 | %12.6 | 0.1986 |
| İY/MS 0/1 | 10 | 10 | 100 | 23 | 20 / 77 | %26.0 | %17.5 – %36.7 | %19.7 | %12.6 | 0.1950 |
| İY/MS 0/0 | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.1 | %11.8 | 0.1089 |
| İY/MS 0/0 | 3 | 10 | 30 | 8 | 4 / 22 | %18.2 | %7.3 – %38.5 | %20.9 | %11.8 | 0.1479 |
| İY/MS 0/0 | 5 | 10 | 50 | 15 | 5 / 35 | %14.3 | %6.3 – %29.4 | %20.0 | %11.8 | 0.1233 |
| İY/MS 0/0 | 10 | 10 | 100 | 24 | 12 / 76 | %15.8 | %9.3 – %25.6 | %18.4 | %11.8 | 0.1317 |
| İY/MS 0/2 | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.5 | %10.0 | 0.1194 |
| İY/MS 0/2 | 3 | 10 | 30 | 8 | 4 / 22 | %18.2 | %7.3 – %38.5 | %21.4 | %10.0 | 0.1519 |
| İY/MS 0/2 | 5 | 10 | 50 | 12 | 7 / 38 | %18.4 | %9.2 – %33.4 | %20.7 | %10.0 | 0.1517 |
| İY/MS 0/2 | 10 | 10 | 100 | 27 | 14 / 73 | %19.2 | %11.8 – %29.7 | %19.4 | %10.0 | 0.1552 |
| İY/MS 2/1 | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %4.7 | %2.6 | 0.0022 |
| İY/MS 2/1 | 3 | 10 | 30 | 5 | 1 / 25 | %4.0 | %0.7 – %19.5 | %4.6 | %2.6 | 0.0390 |
| İY/MS 2/1 | 5 | 10 | 50 | 9 | 2 / 41 | %4.9 | %1.3 – %16.1 | %4.4 | %2.6 | 0.0467 |
| İY/MS 2/1 | 10 | 10 | 100 | 21 | 2 / 79 | %2.5 | %0.7 – %8.8 | %4.2 | %2.6 | 0.0250 |
| İY/MS 2/0 | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %6.1 | %7.1 | 0.1131 |
| İY/MS 2/0 | 3 | 10 | 30 | 7 | 3 / 23 | %13.0 | %4.5 – %32.1 | %6.1 | %7.1 | 0.1181 |
| İY/MS 2/0 | 5 | 10 | 50 | 14 | 5 / 36 | %13.9 | %6.1 – %28.7 | %6.0 | %7.1 | 0.1255 |
| İY/MS 2/0 | 10 | 10 | 100 | 29 | 8 / 71 | %11.3 | %5.8 – %20.7 | %5.9 | %7.1 | 0.1028 |
| İY/MS 2/2 | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %68.2 | %19.2 | 0.1218 |
| İY/MS 2/2 | 3 | 10 | 30 | 3 | 19 / 27 | %70.4 | %51.5 – %84.1 | %59.3 | %19.2 | 0.2163 |
| İY/MS 2/2 | 5 | 10 | 50 | 10 | 23 / 40 | %57.5 | %42.2 – %71.5 | %54.4 | %19.2 | 0.2126 |
| İY/MS 2/2 | 10 | 10 | 100 | 25 | 33 / 75 | %44.0 | %33.3 – %55.3 | %45.1 | %19.2 | 0.2053 |

### 2026-12-21 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %82.3 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %76.4 | Tuttu |
| 3 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %68.0 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %64.9 | Tutmadı |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %60.2 | Tuttu |
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %57.9 | Eksik |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %50.7 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %50.3 | Eksik |
| 9 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %47.4 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %46.5 | Tutmadı |

</details>

<details><summary>MS X • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %29.9 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %28.6 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %28.2 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %26.4 | Eksik |
| 5 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %25.4 | Eksik |
| 6 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %25.1 | Tuttu |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %24.6 | Eksik |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %24.3 | Tuttu |
| 9 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %24.1 | Eksik |
| 10 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %24.1 | Tuttu |

</details>

<details><summary>MS 2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %87.4 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %75.6 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %70.4 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %61.6 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %59.1 | Eksik |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %57.1 | Tutmadı |
| 7 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %51.8 | Eksik |
| 8 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %50.9 | Eksik |
| 9 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %50.8 | Eksik |
| 10 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %48.9 | Tutmadı |

</details>

<details><summary>2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %76.0 | Eksik |
| 2 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %68.6 | Eksik |
| 3 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %65.6 | Tutmadı |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %64.8 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %63.6 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %62.9 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %62.5 | Tuttu |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %58.8 | Eksik |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %56.4 | Tutmadı |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %55.0 | Tuttu |

</details>

<details><summary>KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %67.1 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %64.9 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %64.4 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %64.2 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %63.5 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %61.8 | Tutmadı |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %53.1 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %52.8 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %49.1 | Eksik |
| 8 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %44.9 | Eksik |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %44.3 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %43.9 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %48.1 | Tuttu |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %44.3 | Tutmadı |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %42.5 | Tutmadı |
| 4 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %34.0 | Eksik |
| 5 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %33.0 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %32.8 | Tutmadı |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.5 | Tuttu |
| 6 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.5 | Eksik |
| 7 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.3 | Tutmadı |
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
| 4 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %35.8 | Tutmadı |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %34.5 | Eksik |
| 6 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.8 | Eksik |
| 7 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.7 | Eksik |
| 8 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %21.1 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %20.1 | Tutmadı |
| 10 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %19.6 | Eksik |

</details>

<details><summary>İY 1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %63.2 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %55.3 | Tuttu |
| 3 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %49.8 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %47.6 | Tutmadı |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %46.2 | Tuttu |
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %44.0 | Eksik |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %39.2 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %37.4 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %37.2 | Tutmadı |

</details>

<details><summary>İY X • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %45.2 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %41.9 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %41.5 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %41.1 | Eksik |
| 5 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %40.5 | Eksik |
| 6 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %40.4 | Tutmadı |
| 7 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.1 | Tuttu |
| 8 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %38.4 | Eksik |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.4 | Eksik |
| 10 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %37.6 | Eksik |

</details>

<details><summary>İY 2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %66.1 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %55.0 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %49.2 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %43.2 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %42.8 | Eksik |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.9 | Tutmadı |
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
| 3 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %45.1 | Tutmadı |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %43.6 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %42.9 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %42.5 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %42.0 | Tuttu |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Eksik |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %37.6 | Tutmadı |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %37.2 | Tutmadı |

</details>

<details><summary>İY KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %28.5 | Eksik |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %26.7 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %26.3 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %26.1 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %25.9 | Tutmadı |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %25.7 | Tuttu |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.1 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.9 | Tutmadı |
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
| 3 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %12.0 | Tutmadı |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %10.8 | Eksik |
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.5 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.2 | Tuttu |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.4 | Eksik |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %7.4 | Tutmadı |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %6.8 | Tuttu |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %26.4 | Tutmadı |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %24.1 | Tutmadı |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %22.1 | Tutmadı |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %17.7 | Eksik |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %17.4 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %17.4 | Tutmadı |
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
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %13.8 | Tutmadı |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %13.3 | Tutmadı |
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
| 5 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %17.7 | Tutmadı |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.8 | Tuttu |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %10.8 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.8 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %10.7 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %59.7 | Eksik |
| 2 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %51.6 | Tuttu |
| 3 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %44.4 | Eksik |
| 4 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %41.8 | Tutmadı |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %39.2 | Tuttu |
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %36.9 | Eksik |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %31.3 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %30.7 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %28.5 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %28.5 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %6.3 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.3 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.2 | Eksik |
| 4 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %6.0 | Eksik |
| 5 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %6.0 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.9 | Tutmadı |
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
| 3 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %4.1 | Tutmadı |
| 4 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %4.0 | Eksik |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %4.0 | Eksik |
| 6 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %3.9 | Eksik |
| 7 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %3.9 | Eksik |
| 8 | 202612211900-sunderland-u21-fulham-u21 | 21.12 14.11 | 22.00 | %3.8 | Eksik |
| 9 | 202612211900-nottingham-forest-u21-borussia-dortmund-21 | 21.12 16.27 | 22.00 | %3.8 | Eksik |
| 10 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %3.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %21.6 | Tutmadı |
| 2 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %19.8 | Eksik |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %19.4 | Tutmadı |
| 4 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %18.5 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %16.9 | Tutmadı |
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %16.7 | Eksik |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %15.9 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.8 | Eksik |
| 9 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %15.5 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %14.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %18.4 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %16.4 | Eksik |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %16.0 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.2 | Eksik |
| 5 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %14.2 | Tutmadı |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %14.0 | Tuttu |
| 7 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %13.8 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %13.3 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %13.1 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %12.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %22.2 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %20.7 | Tutmadı |
| 3 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %20.5 | Eksik |
| 4 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.7 | Eksik |
| 5 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %19.0 | Tutmadı |
| 6 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %18.6 | Eksik |
| 7 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %16.7 | Tutmadı |
| 8 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %16.4 | Eksik |
| 9 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %16.1 | Eksik |
| 10 | 202612211900-nottingham-forest-u21-borussia-dortmund-21 | 21.12 16.27 | 22.00 | %15.3 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %4.4 | Eksik |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %4.2 | Tutmadı |
| 3 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %4.1 | Eksik |
| 4 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %3.9 | Eksik |
| 5 | 202612211900-sunderland-u21-fulham-u21 | 21.12 14.11 | 22.00 | %3.9 | Eksik |
| 6 | 202612211600-al-muharraq-al-ahli-club | 21.12 12.46 | 19.00 | %3.7 | Eksik |
| 7 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %3.7 | Eksik |
| 8 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %3.7 | Tutmadı |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %3.7 | Tutmadı |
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
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.7 | Tuttu |
| 7 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %5.7 | Eksik |
| 8 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %5.6 | Eksik |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %5.6 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %5.5 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %63.8 | Eksik |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %50.8 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %44.7 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %37.6 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %36.4 | Eksik |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %34.5 | Tutmadı |
| 7 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %31.4 | Eksik |
| 8 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %31.3 | Eksik |
| 9 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %30.5 | Eksik |
| 10 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %28.7 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 1 | 0/0 · 0/0 | — · — |
| 12 | 2.5 Üst | 3 | 3 | 0/1 · 0/1 | 0.3185 · 0.3343 |
| 12 | 2.5 Üst & KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 12 | 2.5 Üst & KG Var | 3 | 3 | 0/1 · 0/1 | 0.1784 · 0.1907 |
| 12 | KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 12 | KG Var | 3 | 3 | 0/1 · 0/1 | 0.2724 · 0.2852 |
| 18 | 2.5 Üst | 1 | 1 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst | 3 | 3 | 0/1 · 0/1 | 0.3185 · 0.3343 |
| 18 | 2.5 Üst & KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst & KG Var | 3 | 3 | 0/1 · 0/1 | 0.1784 · 0.1907 |
| 18 | KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 18 | KG Var | 3 | 3 | 0/1 · 0/1 | 0.2724 · 0.2852 |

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
