# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-21

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 9 | 9 | 4 | 4 / 5 | %80.0 | %37.6 – %96.4 | %91.3 | %43.1 | 0.1679 |
| MS 1 | 3 | 9 | 27 | 6 | 18 / 21 | %85.7 | %65.4 – %95.0 | %85.7 | %43.1 | 0.1180 |
| MS 1 | 5 | 9 | 45 | 9 | 30 / 36 | %83.3 | %68.1 – %92.1 | %82.3 | %43.1 | 0.1277 |
| MS 1 | 10 | 9 | 90 | 24 | 50 / 66 | %75.8 | %64.2 – %84.5 | %77.2 | %43.1 | 0.1608 |
| MS X | 1 | 9 | 9 | 4 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.2 | %24.7 | 0.3135 |
| MS X | 3 | 9 | 27 | 10 | 8 / 17 | %47.1 | %26.2 – %69.0 | %33.1 | %24.7 | 0.2732 |
| MS X | 5 | 9 | 45 | 17 | 11 / 28 | %39.3 | %23.6 – %57.6 | %32.9 | %24.7 | 0.2443 |
| MS X | 10 | 9 | 90 | 29 | 22 / 61 | %36.1 | %25.2 – %48.6 | %31.2 | %24.7 | 0.2350 |
| MS 2 | 1 | 9 | 9 | 0 | 9 / 9 | %100.0 | %70.1 – %100.0 | %90.3 | %32.2 | 0.0119 |
| MS 2 | 3 | 9 | 27 | 4 | 20 / 23 | %87.0 | %67.9 – %95.5 | %85.2 | %32.2 | 0.1041 |
| MS 2 | 5 | 9 | 45 | 7 | 32 / 38 | %84.2 | %69.6 – %92.6 | %80.5 | %32.2 | 0.1208 |
| MS 2 | 10 | 9 | 90 | 18 | 52 / 72 | %72.2 | %61.0 – %81.2 | %71.3 | %32.2 | 0.1704 |
| 2.5 Üst | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %81.3 | %55.4 | 0.2652 |
| 2.5 Üst | 3 | 9 | 27 | 1 | 19 / 26 | %73.1 | %53.9 – %86.3 | %77.6 | %55.4 | 0.1929 |
| 2.5 Üst | 5 | 9 | 45 | 4 | 28 / 41 | %68.3 | %53.0 – %80.4 | %75.9 | %55.4 | 0.2163 |
| 2.5 Üst | 10 | 9 | 90 | 14 | 53 / 76 | %69.7 | %58.7 – %78.9 | %72.5 | %55.4 | 0.2061 |
| KG Var | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.4 | %56.6 | 0.2409 |
| KG Var | 3 | 9 | 27 | 4 | 13 / 23 | %56.5 | %36.8 – %74.4 | %67.5 | %56.6 | 0.2589 |
| KG Var | 5 | 9 | 45 | 6 | 24 / 39 | %61.5 | %45.9 – %75.1 | %66.7 | %56.6 | 0.2461 |
| KG Var | 10 | 9 | 90 | 18 | 45 / 72 | %62.5 | %51.0 – %72.8 | %64.5 | %56.6 | 0.2342 |
| 2.5 Üst & KG Var | 1 | 9 | 9 | 0 | 6 / 9 | %66.7 | %35.4 – %87.9 | %59.9 | %44.1 | 0.2435 |
| 2.5 Üst & KG Var | 3 | 9 | 27 | 4 | 13 / 23 | %56.5 | %36.8 – %74.4 | %59.1 | %44.1 | 0.2611 |
| 2.5 Üst & KG Var | 5 | 9 | 45 | 7 | 22 / 38 | %57.9 | %42.2 – %72.1 | %58.1 | %44.1 | 0.2425 |
| 2.5 Üst & KG Var | 10 | 9 | 90 | 16 | 40 / 74 | %54.1 | %42.8 – %64.9 | %55.4 | %44.1 | 0.2524 |
| MS 1 & 2.5 Üst | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %70.6 | %27.1 | 0.2545 |
| MS 1 & 2.5 Üst | 3 | 9 | 27 | 3 | 13 / 24 | %54.2 | %35.1 – %72.1 | %63.9 | %27.1 | 0.2479 |
| MS 1 & 2.5 Üst | 5 | 9 | 45 | 6 | 21 / 39 | %53.8 | %38.6 – %68.4 | %61.0 | %27.1 | 0.2414 |
| MS 1 & 2.5 Üst | 10 | 9 | 90 | 17 | 35 / 73 | %47.9 | %36.9 – %59.2 | %54.7 | %27.1 | 0.2365 |
| MS X & 2.5 Üst | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %10.6 | %7.7 | 0.1077 |
| MS X & 2.5 Üst | 3 | 9 | 27 | 4 | 1 / 23 | %4.3 | %0.8 – %21.0 | %10.2 | %7.7 | 0.0441 |
| MS X & 2.5 Üst | 5 | 9 | 45 | 6 | 5 / 39 | %12.8 | %5.6 – %26.7 | %9.9 | %7.7 | 0.1101 |
| MS X & 2.5 Üst | 10 | 9 | 90 | 18 | 8 / 72 | %11.1 | %5.7 – %20.4 | %9.3 | %7.7 | 0.0974 |
| MS 2 & 2.5 Üst | 1 | 9 | 9 | 1 | 8 / 8 | %100.0 | %67.6 – %100.0 | %68.8 | %20.6 | 0.1048 |
| MS 2 & 2.5 Üst | 3 | 9 | 27 | 4 | 17 / 23 | %73.9 | %53.5 – %87.5 | %61.0 | %20.6 | 0.1867 |
| MS 2 & 2.5 Üst | 5 | 9 | 45 | 7 | 25 / 38 | %65.8 | %49.9 – %78.8 | %55.5 | %20.6 | 0.2117 |
| MS 2 & 2.5 Üst | 10 | 9 | 90 | 16 | 35 / 74 | %47.3 | %36.3 – %58.5 | %46.4 | %20.6 | 0.2121 |
| İY 1 | 1 | 9 | 9 | 5 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %35.8 | 0.4033 |
| İY 1 | 3 | 9 | 27 | 6 | 13 / 21 | %61.9 | %40.9 – %79.2 | %66.0 | %35.8 | 0.2540 |
| İY 1 | 5 | 9 | 45 | 9 | 24 / 36 | %66.7 | %50.3 – %79.8 | %62.9 | %35.8 | 0.2398 |
| İY 1 | 10 | 9 | 90 | 25 | 40 / 65 | %61.5 | %49.4 – %72.4 | %58.6 | %35.8 | 0.2405 |
| İY X | 1 | 9 | 9 | 2 | 5 / 7 | %71.4 | %35.9 – %91.8 | %50.4 | %34.7 | 0.2358 |
| İY X | 3 | 9 | 27 | 10 | 9 / 17 | %52.9 | %31.0 – %73.8 | %49.1 | %34.7 | 0.2359 |
| İY X | 5 | 9 | 45 | 18 | 12 / 27 | %44.4 | %27.6 – %62.7 | %48.2 | %34.7 | 0.2317 |
| İY X | 10 | 9 | 90 | 35 | 25 / 55 | %45.5 | %33.0 – %58.5 | %47.0 | %34.7 | 0.2426 |
| İY 2 | 1 | 9 | 9 | 0 | 8 / 9 | %88.9 | %56.5 – %98.0 | %71.1 | %29.6 | 0.1491 |
| İY 2 | 3 | 9 | 27 | 3 | 19 / 24 | %79.2 | %59.5 – %90.8 | %64.8 | %29.6 | 0.1881 |
| İY 2 | 5 | 9 | 45 | 7 | 27 / 38 | %71.1 | %55.2 – %83.0 | %60.4 | %29.6 | 0.2023 |
| İY 2 | 10 | 9 | 90 | 19 | 43 / 71 | %60.6 | %48.9 – %71.1 | %53.1 | %29.6 | 0.2159 |
| İY 1.5 Üst | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %58.6 | %38.3 | 0.2865 |
| İY 1.5 Üst | 3 | 9 | 27 | 2 | 12 / 25 | %48.0 | %30.0 – %66.5 | %54.7 | %38.3 | 0.2521 |
| İY 1.5 Üst | 5 | 9 | 45 | 6 | 15 / 39 | %38.5 | %24.9 – %54.1 | %53.1 | %38.3 | 0.2456 |
| İY 1.5 Üst | 10 | 9 | 90 | 16 | 32 / 74 | %43.2 | %32.6 – %54.6 | %50.2 | %38.3 | 0.2516 |
| İY KG Var | 1 | 9 | 9 | 3 | 1 / 6 | %16.7 | %3.0 – %56.4 | %30.0 | %21.2 | 0.1676 |
| İY KG Var | 3 | 9 | 27 | 7 | 2 / 20 | %10.0 | %2.8 – %30.1 | %29.3 | %21.2 | 0.1371 |
| İY KG Var | 5 | 9 | 45 | 10 | 6 / 35 | %17.1 | %8.1 – %32.7 | %28.8 | %21.2 | 0.1576 |
| İY KG Var | 10 | 9 | 90 | 20 | 13 / 70 | %18.6 | %11.2 – %29.2 | %27.1 | %21.2 | 0.1607 |
| İki Yarıda KG Var | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %12.3 | %5.8 | 0.0158 |
| İki Yarıda KG Var | 3 | 9 | 27 | 7 | 1 / 20 | %5.0 | %0.9 – %23.6 | %11.7 | %5.8 | 0.0554 |
| İki Yarıda KG Var | 5 | 9 | 45 | 10 | 3 / 35 | %8.6 | %3.0 – %22.4 | %11.3 | %5.8 | 0.0802 |
| İki Yarıda KG Var | 10 | 9 | 90 | 21 | 5 / 69 | %7.2 | %3.1 – %15.9 | %10.1 | %5.8 | 0.0691 |
| 5.5 Üst | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %26.8 | %8.4 | 0.1506 |
| 5.5 Üst | 3 | 9 | 27 | 1 | 7 / 26 | %26.9 | %13.7 – %46.1 | %22.5 | %8.4 | 0.1990 |
| 5.5 Üst | 5 | 9 | 45 | 4 | 8 / 41 | %19.5 | %10.2 – %34.0 | %20.8 | %8.4 | 0.1539 |
| 5.5 Üst | 10 | 9 | 90 | 14 | 15 / 76 | %19.7 | %12.3 – %30.0 | %17.8 | %8.4 | 0.1572 |
| İY 1 & İY 1.5 Üst | 1 | 2 | 2 | 0 | 0 / 2 | %0.0 | %0.0 – %65.8 | %36.7 | %13.5 | 0.1449 |
| İY 1 & İY 1.5 Üst | 3 | 2 | 6 | 1 | 0 / 5 | %0.0 | %0.0 – %43.4 | %32.3 | %13.5 | 0.1131 |
| İY 1 & İY 1.5 Üst | 5 | 2 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %31.6 | %13.5 | 0.1067 |
| İY 1 & İY 1.5 Üst | 10 | 2 | 20 | 8 | 1 / 12 | %8.3 | %1.5 – %35.4 | %30.3 | %13.5 | 0.1304 |
| İY X & İY 1.5 Üst | 1 | 2 | 2 | 1 | 0 / 1 | %0.0 | %0.0 – %79.3 | %14.6 | %7.9 | 0.0214 |
| İY X & İY 1.5 Üst | 3 | 2 | 6 | 3 | 0 / 3 | %0.0 | %0.0 – %56.2 | %15.0 | %7.9 | 0.0226 |
| İY X & İY 1.5 Üst | 5 | 2 | 10 | 4 | 0 / 6 | %0.0 | %0.0 – %39.0 | %14.8 | %7.9 | 0.0221 |
| İY X & İY 1.5 Üst | 10 | 2 | 20 | 9 | 0 / 11 | %0.0 | %0.0 – %25.9 | %14.6 | %7.9 | 0.0215 |
| İY 2 & İY 1.5 Üst | 1 | 2 | 2 | 0 | 1 / 2 | %50.0 | %9.5 – %90.5 | %38.3 | %11.2 | 0.2377 |
| İY 2 & İY 1.5 Üst | 3 | 2 | 6 | 1 | 3 / 5 | %60.0 | %23.1 – %88.2 | %33.9 | %11.2 | 0.2897 |
| İY 2 & İY 1.5 Üst | 5 | 2 | 10 | 2 | 4 / 8 | %50.0 | %21.5 – %78.5 | %29.8 | %11.2 | 0.2710 |
| İY 2 & İY 1.5 Üst | 10 | 2 | 20 | 7 | 5 / 13 | %38.5 | %17.7 – %64.5 | %25.1 | %11.2 | 0.2393 |
| İY/MS 1/1 | 1 | 9 | 9 | 5 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %25.9 | 0.3836 |
| İY/MS 1/1 | 3 | 9 | 27 | 6 | 13 / 21 | %61.9 | %40.9 – %79.2 | %63.3 | %25.9 | 0.2544 |
| İY/MS 1/1 | 5 | 9 | 45 | 8 | 21 / 37 | %56.8 | %40.9 – %71.3 | %59.3 | %25.9 | 0.2541 |
| İY/MS 1/1 | 10 | 9 | 90 | 25 | 33 / 65 | %50.8 | %38.9 – %62.5 | %54.8 | %25.9 | 0.2449 |
| İY/MS 1/0 | 1 | 9 | 9 | 4 | 0 / 5 | %0.0 | %0.0 – %43.4 | %6.4 | %6.4 | 0.0040 |
| İY/MS 1/0 | 3 | 9 | 27 | 9 | 0 / 18 | %0.0 | %0.0 – %17.6 | %6.3 | %6.4 | 0.0040 |
| İY/MS 1/0 | 5 | 9 | 45 | 13 | 0 / 32 | %0.0 | %0.0 – %10.7 | %6.3 | %6.4 | 0.0039 |
| İY/MS 1/0 | 10 | 9 | 90 | 25 | 3 / 65 | %4.6 | %1.6 – %12.7 | %6.2 | %6.4 | 0.0444 |
| İY/MS 1/2 | 1 | 9 | 9 | 2 | 1 / 7 | %14.3 | %2.6 – %51.3 | %4.7 | %3.5 | 0.1317 |
| İY/MS 1/2 | 3 | 9 | 27 | 5 | 1 / 22 | %4.5 | %0.8 – %21.8 | %4.5 | %3.5 | 0.0432 |
| İY/MS 1/2 | 5 | 9 | 45 | 8 | 2 / 37 | %5.4 | %1.5 – %17.7 | %4.4 | %3.5 | 0.0512 |
| İY/MS 1/2 | 10 | 9 | 90 | 17 | 3 / 73 | %4.1 | %1.4 – %11.4 | %4.1 | %3.5 | 0.0392 |
| İY/MS 0/1 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.3 | %14.7 | 0.0499 |
| İY/MS 0/1 | 3 | 9 | 27 | 3 | 5 / 24 | %20.8 | %9.2 – %40.5 | %21.3 | %14.7 | 0.1666 |
| İY/MS 0/1 | 5 | 9 | 45 | 10 | 8 / 35 | %22.9 | %12.1 – %39.0 | %20.8 | %14.7 | 0.1778 |
| İY/MS 0/1 | 10 | 9 | 90 | 24 | 14 / 66 | %21.2 | %13.1 – %32.5 | %20.1 | %14.7 | 0.1682 |
| İY/MS 0/0 | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %23.2 | %11.3 | 0.2517 |
| İY/MS 0/0 | 3 | 9 | 27 | 11 | 4 / 16 | %25.0 | %10.2 – %49.5 | %22.2 | %11.3 | 0.1829 |
| İY/MS 0/0 | 5 | 9 | 45 | 20 | 4 / 25 | %16.0 | %6.4 – %34.7 | %21.5 | %11.3 | 0.1323 |
| İY/MS 0/0 | 10 | 9 | 90 | 33 | 10 / 57 | %17.5 | %9.8 – %29.4 | %20.1 | %11.3 | 0.1437 |
| İY/MS 0/2 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.8 | %8.6 | 0.0519 |
| İY/MS 0/2 | 3 | 9 | 27 | 9 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.9 | %8.6 | 0.1421 |
| İY/MS 0/2 | 5 | 9 | 45 | 11 | 6 / 34 | %17.6 | %8.3 – %33.5 | %21.2 | %8.6 | 0.1467 |
| İY/MS 0/2 | 10 | 9 | 90 | 21 | 12 / 69 | %17.4 | %10.2 – %28.0 | %20.1 | %8.6 | 0.1447 |
| İY/MS 2/1 | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 3 | 9 | 27 | 9 | 0 / 18 | %0.0 | %0.0 – %17.6 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 5 | 9 | 45 | 13 | 0 / 32 | %0.0 | %0.0 – %10.7 | %4.4 | %2.6 | 0.0019 |
| İY/MS 2/1 | 10 | 9 | 90 | 24 | 3 / 66 | %4.5 | %1.6 – %12.5 | %4.2 | %2.6 | 0.0436 |
| İY/MS 2/0 | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.2 | %7.0 | 0.0038 |
| İY/MS 2/0 | 3 | 9 | 27 | 9 | 3 / 18 | %16.7 | %5.8 – %39.2 | %6.1 | %7.0 | 0.1499 |
| İY/MS 2/0 | 5 | 9 | 45 | 12 | 3 / 33 | %9.1 | %3.1 – %23.6 | %6.0 | %7.0 | 0.0834 |
| İY/MS 2/0 | 10 | 9 | 90 | 26 | 6 / 64 | %9.4 | %4.4 – %19.0 | %5.9 | %7.0 | 0.0861 |
| İY/MS 2/2 | 1 | 9 | 9 | 0 | 8 / 9 | %88.9 | %56.5 – %98.0 | %69.2 | %20.0 | 0.1579 |
| İY/MS 2/2 | 3 | 9 | 27 | 3 | 17 / 24 | %70.8 | %50.8 – %85.1 | %62.0 | %20.0 | 0.2082 |
| İY/MS 2/2 | 5 | 9 | 45 | 7 | 24 / 38 | %63.2 | %47.3 – %76.6 | %57.0 | %20.0 | 0.2136 |
| İY/MS 2/2 | 10 | 9 | 90 | 19 | 37 / 71 | %52.1 | %40.7 – %63.3 | %48.5 | %20.0 | 0.2178 |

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
| 2 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %87.4 | Tuttu |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %76.0 | Tuttu |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %72.0 | Tuttu |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %68.6 | Tutmadı |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %67.1 | Tutmadı |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %58.0 | Tutmadı |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %55.1 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %54.2 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %53.4 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %53.1 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %52.8 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %49.1 | Eksik |
| 8 | 202612211400-mardin-1969-spor-pendikspor | 21.12 09.56 | 17.00 | %45.6 | Eksik |
| 9 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %44.9 | Tuttu |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %10.6 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %70.3 | Tuttu |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %68.8 | Tuttu |
| 3 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %51.9 | Eksik |
| 4 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %51.1 | Eksik |
| 5 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %38.8 | Tutmadı |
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
| 2 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %66.1 | Tuttu |
| 3 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %55.0 | Eksik |
| 4 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %55.0 | Tuttu |
| 5 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %54.0 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %53.8 | Eksik |
| 7 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %44.2 | Eksik |
| 8 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %43.2 | Eksik |
| 9 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.9 | Tutmadı |
| 10 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %39.7 | Tuttu |

</details>

<details><summary>İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %52.5 | Tuttu |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %49.0 | Tuttu |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %46.6 | Tutmadı |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %28.5 | Tutmadı |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %11.1 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.4 | Tuttu |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %15.9 | Tutmadı |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %13.8 | Tutmadı |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %14.6 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %40.9 | Tuttu |
| 2 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %40.3 | Tuttu |
| 3 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %27.5 | Eksik |
| 4 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %27.2 | Eksik |
| 5 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %20.6 | Tutmadı |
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
| 8 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %6.0 | Tutmadı |
| 9 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %6.0 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.9 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %4.4 | Tutmadı |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %4.1 | Tutmadı |
| 3 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %4.0 | Eksik |
| 4 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %3.9 | Tutmadı |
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
| 9 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.7 | Tutmadı |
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
| 7 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %5.8 | Tutmadı |
| 8 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %5.8 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.7 | Tuttu |
| 10 | 202612211300-pyrgos-afc-panthrakikos | 21.12 08.55 | 16.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 34 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211445-al-riyadh-saudi-club-al-hilal-saudi-club | 21.12 09.56 | 17.45 | %66.6 | Tuttu |
| 2 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %63.8 | Tuttu |
| 3 | 202612211030-imisli-fk-sabah-masazir | 21.12 04.40 | 13.30 | %51.5 | Eksik |
| 4 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %50.8 | Tuttu |
| 5 | 202612211400-safa-qarabag-fk | 21.12 09.56 | 17.00 | %49.9 | Eksik |
| 6 | 202612211400-shafa-baku-fc-fk-qarabag | 21.12 09.56 | 17.00 | %49.6 | Eksik |
| 7 | 202612211100-shb-da-nang-cong-an-ha-noi | 21.12 04.40 | 14.00 | %38.9 | Eksik |
| 8 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %37.6 | Eksik |
| 9 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %34.5 | Tutmadı |
| 10 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %31.3 | Tuttu |

</details>

## 18.00 • 2026-12-12 – 2026-12-21

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 10 | 10 | 2 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %41.7 | 0.0169 |
| MS 1 | 3 | 10 | 30 | 5 | 22 / 25 | %88.0 | %70.0 – %95.8 | %83.9 | %41.7 | 0.1029 |
| MS 1 | 5 | 10 | 50 | 8 | 35 / 42 | %83.3 | %69.4 – %91.7 | %80.4 | %41.7 | 0.1220 |
| MS 1 | 10 | 10 | 100 | 20 | 59 / 80 | %73.8 | %63.2 – %82.1 | %73.6 | %41.7 | 0.1558 |
| MS X | 1 | 10 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %33.1 | %25.2 | 0.2722 |
| MS X | 3 | 10 | 30 | 10 | 10 / 20 | %50.0 | %29.9 – %70.1 | %32.0 | %25.2 | 0.2911 |
| MS X | 5 | 10 | 50 | 16 | 16 / 34 | %47.1 | %31.5 – %63.3 | %31.2 | %25.2 | 0.2776 |
| MS X | 10 | 10 | 100 | 21 | 33 / 79 | %41.8 | %31.5 – %52.8 | %29.6 | %25.2 | 0.2598 |
| MS 2 | 1 | 10 | 10 | 0 | 10 / 10 | %100.0 | %72.2 – %100.0 | %88.9 | %33.1 | 0.0158 |
| MS 2 | 3 | 10 | 30 | 3 | 24 / 27 | %88.9 | %71.9 – %96.1 | %82.9 | %33.1 | 0.0995 |
| MS 2 | 5 | 10 | 50 | 7 | 35 / 43 | %81.4 | %67.4 – %90.3 | %77.5 | %33.1 | 0.1293 |
| MS 2 | 10 | 10 | 100 | 18 | 54 / 82 | %65.9 | %55.1 – %75.2 | %67.2 | %33.1 | 0.1851 |
| 2.5 Üst | 1 | 10 | 10 | 0 | 7 / 10 | %70.0 | %39.7 – %89.2 | %81.0 | %54.8 | 0.2205 |
| 2.5 Üst | 3 | 10 | 30 | 2 | 18 / 28 | %64.3 | %45.8 – %79.3 | %77.7 | %54.8 | 0.2327 |
| 2.5 Üst | 5 | 10 | 50 | 5 | 28 / 45 | %62.2 | %47.6 – %74.9 | %75.9 | %54.8 | 0.2422 |
| 2.5 Üst | 10 | 10 | 100 | 14 | 57 / 86 | %66.3 | %55.8 – %75.4 | %72.4 | %54.8 | 0.2241 |
| KG Var | 1 | 10 | 10 | 2 | 3 / 8 | %37.5 | %13.7 – %69.4 | %70.8 | %52.8 | 0.3363 |
| KG Var | 3 | 10 | 30 | 6 | 15 / 24 | %62.5 | %42.7 – %78.8 | %68.7 | %52.8 | 0.2440 |
| KG Var | 5 | 10 | 50 | 9 | 22 / 41 | %53.7 | %38.7 – %67.9 | %67.3 | %52.8 | 0.2631 |
| KG Var | 10 | 10 | 100 | 18 | 53 / 82 | %64.6 | %53.8 – %74.1 | %65.0 | %52.8 | 0.2345 |
| 2.5 Üst & KG Var | 1 | 10 | 10 | 2 | 4 / 8 | %50.0 | %21.5 – %78.5 | %62.9 | %39.5 | 0.2743 |
| 2.5 Üst & KG Var | 3 | 10 | 30 | 6 | 10 / 24 | %41.7 | %24.5 – %61.2 | %60.8 | %39.5 | 0.2779 |
| 2.5 Üst & KG Var | 5 | 10 | 50 | 9 | 18 / 41 | %43.9 | %29.9 – %59.0 | %59.1 | %39.5 | 0.2703 |
| 2.5 Üst & KG Var | 10 | 10 | 100 | 15 | 42 / 85 | %49.4 | %39.0 – %59.8 | %55.9 | %39.5 | 0.2594 |
| MS 1 & 2.5 Üst | 1 | 10 | 10 | 0 | 6 / 10 | %60.0 | %31.3 – %83.2 | %68.9 | %25.8 | 0.2599 |
| MS 1 & 2.5 Üst | 3 | 10 | 30 | 2 | 14 / 28 | %50.0 | %32.6 – %67.4 | %62.4 | %25.8 | 0.2478 |
| MS 1 & 2.5 Üst | 5 | 10 | 50 | 7 | 23 / 43 | %53.5 | %38.9 – %67.5 | %59.3 | %25.8 | 0.2388 |
| MS 1 & 2.5 Üst | 10 | 10 | 100 | 18 | 40 / 82 | %48.8 | %38.3 – %59.4 | %52.6 | %25.8 | 0.2283 |
| MS X & 2.5 Üst | 1 | 10 | 10 | 2 | 3 / 8 | %37.5 | %13.7 – %69.4 | %11.5 | %7.4 | 0.3013 |
| MS X & 2.5 Üst | 3 | 10 | 30 | 6 | 4 / 24 | %16.7 | %6.7 – %35.9 | %10.5 | %7.4 | 0.1394 |
| MS X & 2.5 Üst | 5 | 10 | 50 | 9 | 8 / 41 | %19.5 | %10.2 – %34.0 | %10.1 | %7.4 | 0.1632 |
| MS X & 2.5 Üst | 10 | 10 | 100 | 20 | 11 / 80 | %13.8 | %7.9 – %23.0 | %9.2 | %7.4 | 0.1174 |
| MS 2 & 2.5 Üst | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %69.3 | %21.7 | 0.1315 |
| MS 2 & 2.5 Üst | 3 | 10 | 30 | 5 | 17 / 25 | %68.0 | %48.4 – %82.8 | %59.6 | %21.7 | 0.1779 |
| MS 2 & 2.5 Üst | 5 | 10 | 50 | 9 | 26 / 41 | %63.4 | %48.1 – %76.4 | %54.0 | %21.7 | 0.2042 |
| MS 2 & 2.5 Üst | 10 | 10 | 100 | 17 | 42 / 83 | %50.6 | %40.1 – %61.1 | %44.2 | %21.7 | 0.2163 |
| İY 1 | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %36.7 | 0.2428 |
| İY 1 | 3 | 10 | 30 | 4 | 18 / 26 | %69.2 | %50.0 – %83.5 | %64.5 | %36.7 | 0.2251 |
| İY 1 | 5 | 10 | 50 | 9 | 26 / 41 | %63.4 | %48.1 – %76.4 | %61.2 | %36.7 | 0.2374 |
| İY 1 | 10 | 10 | 100 | 20 | 46 / 80 | %57.5 | %46.6 – %67.7 | %55.6 | %36.7 | 0.2353 |
| İY X | 1 | 10 | 10 | 1 | 4 / 9 | %44.4 | %18.9 – %73.3 | %49.1 | %34.1 | 0.2341 |
| İY X | 3 | 10 | 30 | 8 | 10 / 22 | %45.5 | %26.9 – %65.3 | %47.8 | %34.1 | 0.2372 |
| İY X | 5 | 10 | 50 | 16 | 14 / 34 | %41.2 | %26.4 – %57.8 | %47.0 | %34.1 | 0.2374 |
| İY X | 10 | 10 | 100 | 27 | 30 / 73 | %41.1 | %30.5 – %52.6 | %45.1 | %34.1 | 0.2354 |
| İY 2 | 1 | 10 | 10 | 0 | 10 / 10 | %100.0 | %72.2 – %100.0 | %69.9 | %29.2 | 0.0972 |
| İY 2 | 3 | 10 | 30 | 2 | 23 / 28 | %82.1 | %64.4 – %92.1 | %62.6 | %29.2 | 0.1921 |
| İY 2 | 5 | 10 | 50 | 8 | 29 / 42 | %69.0 | %54.0 – %80.9 | %58.1 | %29.2 | 0.2122 |
| İY 2 | 10 | 10 | 100 | 20 | 45 / 80 | %56.2 | %45.3 – %66.6 | %50.1 | %29.2 | 0.2246 |
| İY 1.5 Üst | 1 | 10 | 10 | 0 | 4 / 10 | %40.0 | %16.8 – %68.7 | %58.0 | %34.6 | 0.2805 |
| İY 1.5 Üst | 3 | 10 | 30 | 1 | 13 / 29 | %44.8 | %28.4 – %62.5 | %54.5 | %34.6 | 0.2502 |
| İY 1.5 Üst | 5 | 10 | 50 | 5 | 17 / 45 | %37.8 | %25.1 – %52.4 | %53.1 | %34.6 | 0.2512 |
| İY 1.5 Üst | 10 | 10 | 100 | 15 | 35 / 85 | %41.2 | %31.3 – %51.8 | %50.2 | %34.6 | 0.2473 |
| İY KG Var | 1 | 10 | 10 | 2 | 2 / 8 | %25.0 | %7.1 – %59.1 | %31.9 | %16.4 | 0.2006 |
| İY KG Var | 3 | 10 | 30 | 7 | 5 / 23 | %21.7 | %9.7 – %41.9 | %30.8 | %16.4 | 0.1787 |
| İY KG Var | 5 | 10 | 50 | 10 | 9 / 40 | %22.5 | %12.3 – %37.5 | %29.7 | %16.4 | 0.1787 |
| İY KG Var | 10 | 10 | 100 | 15 | 20 / 85 | %23.5 | %15.8 – %33.6 | %27.6 | %16.4 | 0.1808 |
| İki Yarıda KG Var | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %13.7 | %5.1 | 0.1067 |
| İki Yarıda KG Var | 3 | 10 | 30 | 7 | 3 / 23 | %13.0 | %4.5 – %32.1 | %12.8 | %5.1 | 0.1146 |
| İki Yarıda KG Var | 5 | 10 | 50 | 10 | 4 / 40 | %10.0 | %4.0 – %23.1 | %11.9 | %5.1 | 0.0915 |
| İki Yarıda KG Var | 10 | 10 | 100 | 16 | 6 / 84 | %7.1 | %3.3 – %14.7 | %10.4 | %5.1 | 0.0681 |
| 5.5 Üst | 1 | 10 | 10 | 0 | 2 / 10 | %20.0 | %5.7 – %51.0 | %26.2 | %8.4 | 0.1839 |
| 5.5 Üst | 3 | 10 | 30 | 2 | 6 / 28 | %21.4 | %10.2 – %39.5 | %22.5 | %8.4 | 0.1674 |
| 5.5 Üst | 5 | 10 | 50 | 5 | 8 / 45 | %17.8 | %9.3 – %31.3 | %20.6 | %8.4 | 0.1428 |
| 5.5 Üst | 10 | 10 | 100 | 15 | 16 / 85 | %18.8 | %11.9 – %28.4 | %17.7 | %8.4 | 0.1562 |
| İY 1 & İY 1.5 Üst | 1 | 2 | 2 | 0 | 0 / 2 | %0.0 | %0.0 – %65.8 | %36.7 | %14.3 | 0.1449 |
| İY 1 & İY 1.5 Üst | 3 | 2 | 6 | 1 | 0 / 5 | %0.0 | %0.0 – %43.4 | %31.0 | %14.3 | 0.1042 |
| İY 1 & İY 1.5 Üst | 5 | 2 | 10 | 3 | 1 / 7 | %14.3 | %2.6 – %51.3 | %30.7 | %14.3 | 0.1563 |
| İY 1 & İY 1.5 Üst | 10 | 2 | 20 | 6 | 3 / 14 | %21.4 | %7.6 – %47.6 | %26.1 | %14.3 | 0.1723 |
| İY X & İY 1.5 Üst | 1 | 2 | 2 | 0 | 0 / 2 | %0.0 | %0.0 – %65.8 | %14.9 | %4.8 | 0.0224 |
| İY X & İY 1.5 Üst | 3 | 2 | 6 | 3 | 0 / 3 | %0.0 | %0.0 – %56.2 | %14.9 | %4.8 | 0.0222 |
| İY X & İY 1.5 Üst | 5 | 2 | 10 | 4 | 0 / 6 | %0.0 | %0.0 – %39.0 | %14.6 | %4.8 | 0.0213 |
| İY X & İY 1.5 Üst | 10 | 2 | 20 | 8 | 1 / 12 | %8.3 | %1.5 – %35.4 | %14.0 | %4.8 | 0.0811 |
| İY 2 & İY 1.5 Üst | 1 | 2 | 2 | 0 | 1 / 2 | %50.0 | %9.5 – %90.5 | %38.3 | %9.5 | 0.2377 |
| İY 2 & İY 1.5 Üst | 3 | 2 | 6 | 1 | 2 / 5 | %40.0 | %11.8 – %76.9 | %29.0 | %9.5 | 0.2389 |
| İY 2 & İY 1.5 Üst | 5 | 2 | 10 | 2 | 2 / 8 | %25.0 | %7.1 – %59.1 | %25.3 | %9.5 | 0.1629 |
| İY 2 & İY 1.5 Üst | 10 | 2 | 20 | 8 | 4 / 12 | %33.3 | %13.8 – %60.9 | %21.3 | %9.5 | 0.2390 |
| İY/MS 1/1 | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %26.9 | 0.2415 |
| İY/MS 1/1 | 3 | 10 | 30 | 4 | 17 / 26 | %65.4 | %46.2 – %80.6 | %61.6 | %26.9 | 0.2396 |
| İY/MS 1/1 | 5 | 10 | 50 | 10 | 23 / 40 | %57.5 | %42.2 – %71.5 | %58.1 | %26.9 | 0.2450 |
| İY/MS 1/1 | 10 | 10 | 100 | 20 | 38 / 80 | %47.5 | %36.9 – %58.3 | %50.9 | %26.9 | 0.2290 |
| İY/MS 1/0 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.3 | %6.1 | 0.0040 |
| İY/MS 1/0 | 3 | 10 | 30 | 7 | 1 / 23 | %4.3 | %0.8 – %21.0 | %6.3 | %6.1 | 0.0421 |
| İY/MS 1/0 | 5 | 10 | 50 | 12 | 2 / 38 | %5.3 | %1.5 – %17.3 | %6.2 | %6.1 | 0.0500 |
| İY/MS 1/0 | 10 | 10 | 100 | 28 | 4 / 72 | %5.6 | %2.2 – %13.4 | %6.1 | %6.1 | 0.0526 |
| İY/MS 1/2 | 1 | 10 | 10 | 3 | 2 / 7 | %28.6 | %8.2 – %64.1 | %4.8 | %3.7 | 0.2601 |
| İY/MS 1/2 | 3 | 10 | 30 | 6 | 2 / 24 | %8.3 | %2.3 – %25.8 | %4.6 | %3.7 | 0.0773 |
| İY/MS 1/2 | 5 | 10 | 50 | 9 | 3 / 41 | %7.3 | %2.5 – %19.4 | %4.4 | %3.7 | 0.0683 |
| İY/MS 1/2 | 10 | 10 | 100 | 18 | 4 / 82 | %4.9 | %1.9 – %11.9 | %4.1 | %3.7 | 0.0462 |
| İY/MS 0/1 | 1 | 10 | 10 | 0 | 3 / 10 | %30.0 | %10.8 – %60.3 | %21.7 | %12.4 | 0.2204 |
| İY/MS 0/1 | 3 | 10 | 30 | 5 | 8 / 25 | %32.0 | %17.2 – %51.6 | %21.1 | %12.4 | 0.2314 |
| İY/MS 0/1 | 5 | 10 | 50 | 9 | 11 / 41 | %26.8 | %15.7 – %41.9 | %20.5 | %12.4 | 0.1986 |
| İY/MS 0/1 | 10 | 10 | 100 | 21 | 20 / 79 | %25.3 | %17.0 – %35.9 | %19.6 | %12.4 | 0.1907 |
| İY/MS 0/0 | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.1 | %11.7 | 0.1089 |
| İY/MS 0/0 | 3 | 10 | 30 | 8 | 4 / 22 | %18.2 | %7.3 – %38.5 | %20.9 | %11.7 | 0.1479 |
| İY/MS 0/0 | 5 | 10 | 50 | 15 | 5 / 35 | %14.3 | %6.3 – %29.4 | %20.0 | %11.7 | 0.1233 |
| İY/MS 0/0 | 10 | 10 | 100 | 24 | 12 / 76 | %15.8 | %9.3 – %25.6 | %18.4 | %11.7 | 0.1317 |
| İY/MS 0/2 | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.5 | %10.0 | 0.1194 |
| İY/MS 0/2 | 3 | 10 | 30 | 8 | 4 / 22 | %18.2 | %7.3 – %38.5 | %21.4 | %10.0 | 0.1519 |
| İY/MS 0/2 | 5 | 10 | 50 | 11 | 7 / 39 | %17.9 | %9.0 – %32.7 | %20.7 | %10.0 | 0.1488 |
| İY/MS 0/2 | 10 | 10 | 100 | 24 | 14 / 76 | %18.4 | %11.3 – %28.6 | %19.3 | %10.0 | 0.1503 |
| İY/MS 2/1 | 1 | 10 | 10 | 1 | 0 / 9 | %0.0 | %0.0 – %29.9 | %4.7 | %2.6 | 0.0022 |
| İY/MS 2/1 | 3 | 10 | 30 | 4 | 1 / 26 | %3.8 | %0.7 – %18.9 | %4.5 | %2.6 | 0.0376 |
| İY/MS 2/1 | 5 | 10 | 50 | 7 | 2 / 43 | %4.7 | %1.3 – %15.5 | %4.4 | %2.6 | 0.0446 |
| İY/MS 2/1 | 10 | 10 | 100 | 19 | 2 / 81 | %2.5 | %0.7 – %8.6 | %4.2 | %2.6 | 0.0244 |
| İY/MS 2/0 | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %6.1 | %7.0 | 0.1131 |
| İY/MS 2/0 | 3 | 10 | 30 | 7 | 3 / 23 | %13.0 | %4.5 – %32.1 | %6.1 | %7.0 | 0.1181 |
| İY/MS 2/0 | 5 | 10 | 50 | 13 | 5 / 37 | %13.5 | %5.9 – %28.0 | %6.0 | %7.0 | 0.1222 |
| İY/MS 2/0 | 10 | 10 | 100 | 28 | 8 / 72 | %11.1 | %5.7 – %20.4 | %5.9 | %7.0 | 0.1014 |
| İY/MS 2/2 | 1 | 10 | 10 | 0 | 9 / 10 | %90.0 | %59.6 – %98.2 | %67.8 | %19.6 | 0.1228 |
| İY/MS 2/2 | 3 | 10 | 30 | 2 | 20 / 28 | %71.4 | %52.9 – %84.7 | %59.5 | %19.6 | 0.2132 |
| İY/MS 2/2 | 5 | 10 | 50 | 8 | 25 / 42 | %59.5 | %44.5 – %73.0 | %54.2 | %19.6 | 0.2153 |
| İY/MS 2/2 | 10 | 10 | 100 | 21 | 36 / 79 | %45.6 | %35.0 – %56.5 | %44.9 | %19.6 | 0.2089 |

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
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %57.9 | Tuttu |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %50.7 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %87.4 | Tuttu |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %75.6 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %70.4 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %61.6 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %59.1 | Tuttu |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %57.1 | Tutmadı |
| 7 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %51.8 | Tutmadı |
| 8 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %50.9 | Tuttu |
| 9 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %50.8 | Eksik |
| 10 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %48.9 | Tutmadı |

</details>

<details><summary>2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %76.0 | Tuttu |
| 2 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %68.6 | Tutmadı |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %67.1 | Tutmadı |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %58.0 | Tutmadı |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %55.1 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %54.2 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %53.4 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %53.1 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %52.8 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %49.1 | Eksik |
| 8 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %44.9 | Tuttu |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %10.6 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %70.3 | Tuttu |
| 2 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %43.6 | Eksik |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %38.8 | Tutmadı |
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
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %44.0 | Tuttu |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %39.2 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %66.1 | Tuttu |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %55.0 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %49.2 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %43.2 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %42.8 | Tuttu |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.9 | Tutmadı |
| 7 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %39.7 | Tuttu |
| 8 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %39.0 | Tutmadı |
| 9 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %38.0 | Eksik |
| 10 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %36.9 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %52.5 | Tuttu |
| 2 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %46.6 | Tutmadı |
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
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %28.5 | Tutmadı |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %26.7 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %26.3 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %26.1 | Eksik |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %25.9 | Tutmadı |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %25.7 | Tuttu |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %23.1 | Eksik |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.2 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %20.8 | Eksik |
| 10 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %20.5 | Tuttu |

</details>

<details><summary>İki Yarıda KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %11.1 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.4 | Tuttu |
| 2 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %13.8 | Tutmadı |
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
| 10 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %11.3 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %14.6 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %40.9 | Tuttu |
| 2 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %22.3 | Eksik |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %20.6 | Tutmadı |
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
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %36.9 | Tuttu |
| 7 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %31.3 | Tutmadı |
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
| 5 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %6.0 | Tutmadı |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.9 | Tutmadı |
| 7 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %5.9 | Eksik |
| 8 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %5.8 | Eksik |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %5.8 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %4.4 | Tutmadı |
| 2 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %4.2 | Tutmadı |
| 3 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %4.1 | Tutmadı |
| 4 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %4.0 | Tutmadı |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %4.0 | Eksik |
| 6 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %3.9 | Tutmadı |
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
| 6 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %16.7 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %15.9 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.8 | Eksik |
| 9 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %15.5 | Tutmadı |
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
| 4 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %19.7 | Tutmadı |
| 5 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %19.0 | Tutmadı |
| 6 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %18.6 | Tutmadı |
| 7 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %16.7 | Tutmadı |
| 8 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %16.4 | Eksik |
| 9 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %16.1 | Tutmadı |
| 10 | 202612211900-nottingham-forest-u21-borussia-dortmund-21 | 21.12 16.27 | 22.00 | %15.3 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211900-everton-u21-west-bromwich-albion-fc-u21 | 21.12 14.11 | 22.00 | %4.4 | Tutmadı |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %4.2 | Tutmadı |
| 3 | 202612211530-lusail-al-gharafa-sc | 21.12 16.11 | 18.30 | %4.1 | Eksik |
| 4 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %3.9 | Tutmadı |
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
| 4 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %5.8 | Tutmadı |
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
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %63.8 | Tuttu |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %50.8 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %44.7 | Eksik |
| 4 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %37.6 | Eksik |
| 5 | 202612211900-birmingham-city-u21-reading-u21 | 21.12 12.11 | 22.00 | %36.4 | Tuttu |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %34.5 | Tutmadı |
| 7 | 202612211900-leicester-city-u21-chelsea-u21 | 21.12 14.11 | 22.00 | %31.4 | Tutmadı |
| 8 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %31.3 | Tuttu |
| 9 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %30.5 | Eksik |
| 10 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %28.7 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 1 | 1/1 · 1/1 | 0.0577 · 0.0538 |
| 12 | 2.5 Üst | 3 | 3 | 1/2 · 1/2 | 0.1881 · 0.1940 |
| 12 | 2.5 Üst & KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 12 | 2.5 Üst & KG Var | 3 | 3 | 1/2 · 1/2 | 0.2408 · 0.2373 |
| 12 | KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 12 | KG Var | 3 | 3 | 1/2 · 1/2 | 0.2674 · 0.2638 |
| 18 | 2.5 Üst | 1 | 1 | 1/1 · 1/1 | 0.0577 · 0.0538 |
| 18 | 2.5 Üst | 3 | 3 | 1/2 · 1/2 | 0.1881 · 0.1940 |
| 18 | 2.5 Üst & KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst & KG Var | 3 | 3 | 1/2 · 1/2 | 0.2408 · 0.2373 |
| 18 | KG Var | 1 | 1 | 0/0 · 0/0 | — · — |
| 18 | KG Var | 3 | 3 | 1/2 · 1/2 | 0.2674 · 0.2638 |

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
