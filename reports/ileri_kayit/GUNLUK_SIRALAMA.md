# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-22

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 10 | 10 | 5 | 4 / 5 | %80.0 | %37.6 – %96.4 | %91.3 | %43.2 | 0.1679 |
| MS 1 | 3 | 10 | 30 | 9 | 18 / 21 | %85.7 | %65.4 – %95.0 | %85.7 | %43.2 | 0.1180 |
| MS 1 | 5 | 10 | 50 | 13 | 31 / 37 | %83.8 | %68.9 – %92.3 | %81.9 | %43.2 | 0.1269 |
| MS 1 | 10 | 10 | 100 | 30 | 52 / 70 | %74.3 | %63.0 – %83.1 | %76.0 | %43.2 | 0.1654 |
| MS X | 1 | 10 | 10 | 5 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.2 | %24.5 | 0.3135 |
| MS X | 3 | 10 | 30 | 12 | 8 / 18 | %44.4 | %24.6 – %66.3 | %33.0 | %24.5 | 0.2639 |
| MS X | 5 | 10 | 50 | 21 | 11 / 29 | %37.9 | %22.7 – %56.0 | %32.9 | %24.5 | 0.2395 |
| MS X | 10 | 10 | 100 | 35 | 22 / 65 | %33.8 | %23.5 – %46.0 | %31.1 | %24.5 | 0.2257 |
| MS 2 | 1 | 10 | 10 | 1 | 9 / 9 | %100.0 | %70.1 – %100.0 | %90.3 | %32.4 | 0.0119 |
| MS 2 | 3 | 10 | 30 | 7 | 20 / 23 | %87.0 | %67.9 – %95.5 | %85.2 | %32.4 | 0.1041 |
| MS 2 | 5 | 10 | 50 | 12 | 32 / 38 | %84.2 | %69.6 – %92.6 | %80.5 | %32.4 | 0.1208 |
| MS 2 | 10 | 10 | 100 | 27 | 52 / 73 | %71.2 | %60.0 – %80.3 | %70.8 | %32.4 | 0.1697 |
| 2.5 Üst | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %81.3 | %55.3 | 0.2652 |
| 2.5 Üst | 3 | 10 | 30 | 4 | 19 / 26 | %73.1 | %53.9 – %86.3 | %77.6 | %55.3 | 0.1929 |
| 2.5 Üst | 5 | 10 | 50 | 8 | 29 / 42 | %69.0 | %54.0 – %80.9 | %75.5 | %55.3 | 0.2155 |
| 2.5 Üst | 10 | 10 | 100 | 17 | 56 / 83 | %67.5 | %56.8 – %76.6 | %71.1 | %55.3 | 0.2095 |
| KG Var | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.4 | %56.5 | 0.2409 |
| KG Var | 3 | 10 | 30 | 6 | 14 / 24 | %58.3 | %38.8 – %75.5 | %67.2 | %56.5 | 0.2550 |
| KG Var | 5 | 10 | 50 | 9 | 25 / 41 | %61.0 | %45.7 – %74.3 | %66.4 | %56.5 | 0.2482 |
| KG Var | 10 | 10 | 100 | 21 | 49 / 79 | %62.0 | %51.0 – %71.9 | %63.8 | %56.5 | 0.2355 |
| 2.5 Üst & KG Var | 1 | 10 | 10 | 1 | 6 / 9 | %66.7 | %35.4 – %87.9 | %59.9 | %44.2 | 0.2435 |
| 2.5 Üst & KG Var | 3 | 10 | 30 | 6 | 14 / 24 | %58.3 | %38.8 – %75.5 | %58.6 | %44.2 | 0.2618 |
| 2.5 Üst & KG Var | 5 | 10 | 50 | 10 | 23 / 40 | %57.5 | %42.2 – %71.5 | %57.7 | %44.2 | 0.2444 |
| 2.5 Üst & KG Var | 10 | 10 | 100 | 20 | 43 / 80 | %53.8 | %42.9 – %64.3 | %54.7 | %44.2 | 0.2522 |
| MS 1 & 2.5 Üst | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %70.6 | %27.2 | 0.2545 |
| MS 1 & 2.5 Üst | 3 | 10 | 30 | 4 | 14 / 26 | %53.8 | %35.5 – %71.2 | %62.2 | %27.2 | 0.2465 |
| MS 1 & 2.5 Üst | 5 | 10 | 50 | 7 | 23 / 43 | %53.5 | %38.9 – %67.5 | %58.8 | %27.2 | 0.2422 |
| MS 1 & 2.5 Üst | 10 | 10 | 100 | 20 | 38 / 80 | %47.5 | %36.9 – %58.3 | %52.9 | %27.2 | 0.2374 |
| MS X & 2.5 Üst | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %10.6 | %7.6 | 0.1077 |
| MS X & 2.5 Üst | 3 | 10 | 30 | 5 | 1 / 25 | %4.0 | %0.7 – %19.5 | %10.1 | %7.6 | 0.0413 |
| MS X & 2.5 Üst | 5 | 10 | 50 | 9 | 5 / 41 | %12.2 | %5.3 – %25.5 | %9.9 | %7.6 | 0.1052 |
| MS X & 2.5 Üst | 10 | 10 | 100 | 22 | 8 / 78 | %10.3 | %5.3 – %19.0 | %9.2 | %7.6 | 0.0905 |
| MS 2 & 2.5 Üst | 1 | 10 | 10 | 2 | 8 / 8 | %100.0 | %67.6 – %100.0 | %68.8 | %20.5 | 0.1048 |
| MS 2 & 2.5 Üst | 3 | 10 | 30 | 7 | 17 / 23 | %73.9 | %53.5 – %87.5 | %61.0 | %20.5 | 0.1867 |
| MS 2 & 2.5 Üst | 5 | 10 | 50 | 11 | 25 / 39 | %64.1 | %48.4 – %77.3 | %54.6 | %20.5 | 0.2074 |
| MS 2 & 2.5 Üst | 10 | 10 | 100 | 23 | 36 / 77 | %46.8 | %36.0 – %57.8 | %45.3 | %20.5 | 0.2127 |
| İY 1 | 1 | 10 | 10 | 6 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %35.4 | 0.4033 |
| İY 1 | 3 | 10 | 30 | 9 | 13 / 21 | %61.9 | %40.9 – %79.2 | %66.0 | %35.4 | 0.2540 |
| İY 1 | 5 | 10 | 50 | 13 | 24 / 37 | %64.9 | %48.8 – %78.2 | %62.6 | %35.4 | 0.2401 |
| İY 1 | 10 | 10 | 100 | 30 | 40 / 70 | %57.1 | %45.5 – %68.1 | %57.5 | %35.4 | 0.2364 |
| İY X | 1 | 10 | 10 | 3 | 5 / 7 | %71.4 | %35.9 – %91.8 | %50.4 | %34.9 | 0.2358 |
| İY X | 3 | 10 | 30 | 13 | 9 / 17 | %52.9 | %31.0 – %73.8 | %49.1 | %34.9 | 0.2359 |
| İY X | 5 | 10 | 50 | 22 | 13 / 28 | %46.4 | %29.5 – %64.2 | %48.1 | %34.9 | 0.2339 |
| İY X | 10 | 10 | 100 | 41 | 27 / 59 | %45.8 | %33.7 – %58.3 | %46.7 | %34.9 | 0.2428 |
| İY 2 | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %71.1 | %29.7 | 0.1491 |
| İY 2 | 3 | 10 | 30 | 6 | 19 / 24 | %79.2 | %59.5 – %90.8 | %64.8 | %29.7 | 0.1881 |
| İY 2 | 5 | 10 | 50 | 12 | 27 / 38 | %71.1 | %55.2 – %83.0 | %60.4 | %29.7 | 0.2023 |
| İY 2 | 10 | 10 | 100 | 27 | 43 / 73 | %58.9 | %47.4 – %69.5 | %52.3 | %29.7 | 0.2119 |
| İY 1.5 Üst | 1 | 10 | 10 | 2 | 3 / 8 | %37.5 | %13.7 – %69.4 | %58.6 | %38.5 | 0.2865 |
| İY 1.5 Üst | 3 | 10 | 30 | 5 | 12 / 25 | %48.0 | %30.0 – %66.5 | %54.7 | %38.5 | 0.2521 |
| İY 1.5 Üst | 5 | 10 | 50 | 10 | 16 / 40 | %40.0 | %26.3 – %55.4 | %52.7 | %38.5 | 0.2490 |
| İY 1.5 Üst | 10 | 10 | 100 | 19 | 35 / 81 | %43.2 | %33.0 – %54.1 | %49.0 | %38.5 | 0.2496 |
| İY KG Var | 1 | 10 | 10 | 4 | 1 / 6 | %16.7 | %3.0 – %56.4 | %30.0 | %21.4 | 0.1676 |
| İY KG Var | 3 | 10 | 30 | 9 | 3 / 21 | %14.3 | %5.0 – %34.6 | %29.0 | %21.4 | 0.1592 |
| İY KG Var | 5 | 10 | 50 | 13 | 7 / 37 | %18.9 | %9.5 – %34.2 | %28.5 | %21.4 | 0.1671 |
| İY KG Var | 10 | 10 | 100 | 23 | 16 / 77 | %20.8 | %13.2 – %31.1 | %26.6 | %21.4 | 0.1731 |
| İki Yarıda KG Var | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %12.3 | %5.8 | 0.0158 |
| İki Yarıda KG Var | 3 | 10 | 30 | 9 | 1 / 21 | %4.8 | %0.8 – %22.7 | %11.5 | %5.8 | 0.0530 |
| İki Yarıda KG Var | 5 | 10 | 50 | 13 | 3 / 37 | %8.1 | %2.8 – %21.3 | %11.2 | %5.8 | 0.0762 |
| İki Yarıda KG Var | 10 | 10 | 100 | 24 | 5 / 76 | %6.6 | %2.8 – %14.5 | %9.8 | %5.8 | 0.0631 |
| 5.5 Üst | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %26.8 | %8.3 | 0.1506 |
| 5.5 Üst | 3 | 10 | 30 | 4 | 7 / 26 | %26.9 | %13.7 – %46.1 | %22.5 | %8.3 | 0.1990 |
| 5.5 Üst | 5 | 10 | 50 | 8 | 8 / 42 | %19.0 | %10.0 – %33.3 | %20.5 | %8.3 | 0.1504 |
| 5.5 Üst | 10 | 10 | 100 | 17 | 15 / 83 | %18.1 | %11.3 – %27.7 | %16.9 | %8.3 | 0.1444 |
| İY 1 & İY 1.5 Üst | 1 | 3 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %36.7 | %13.4 | 0.1449 |
| İY 1 & İY 1.5 Üst | 3 | 3 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %29.4 | %13.4 | 0.0950 |
| İY 1 & İY 1.5 Üst | 5 | 3 | 15 | 3 | 0 / 12 | %0.0 | %0.0 – %24.3 | %27.6 | %13.4 | 0.0842 |
| İY 1 & İY 1.5 Üst | 10 | 3 | 30 | 11 | 2 / 19 | %10.5 | %2.9 – %31.4 | %25.6 | %13.4 | 0.1326 |
| İY X & İY 1.5 Üst | 1 | 3 | 3 | 2 | 0 / 1 | %0.0 | %0.0 – %79.3 | %14.6 | %8.2 | 0.0214 |
| İY X & İY 1.5 Üst | 3 | 3 | 9 | 5 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.5 | %8.2 | 0.0211 |
| İY X & İY 1.5 Üst | 5 | 3 | 15 | 7 | 0 / 8 | %0.0 | %0.0 – %32.4 | %14.5 | %8.2 | 0.0211 |
| İY X & İY 1.5 Üst | 10 | 3 | 30 | 12 | 0 / 18 | %0.0 | %0.0 – %17.6 | %13.7 | %8.2 | 0.0190 |
| İY 2 & İY 1.5 Üst | 1 | 3 | 3 | 1 | 1 / 2 | %50.0 | %9.5 – %90.5 | %38.3 | %12.4 | 0.2377 |
| İY 2 & İY 1.5 Üst | 3 | 3 | 9 | 4 | 3 / 5 | %60.0 | %23.1 – %88.2 | %33.9 | %12.4 | 0.2897 |
| İY 2 & İY 1.5 Üst | 5 | 3 | 15 | 6 | 4 / 9 | %44.4 | %18.9 – %73.3 | %27.6 | %12.4 | 0.2421 |
| İY 2 & İY 1.5 Üst | 10 | 3 | 30 | 15 | 5 / 15 | %33.3 | %15.2 – %58.3 | %22.9 | %12.4 | 0.2085 |
| İY/MS 1/1 | 1 | 10 | 10 | 6 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %25.6 | 0.3836 |
| İY/MS 1/1 | 3 | 10 | 30 | 9 | 13 / 21 | %61.9 | %40.9 – %79.2 | %63.3 | %25.6 | 0.2544 |
| İY/MS 1/1 | 5 | 10 | 50 | 12 | 21 / 38 | %55.3 | %39.7 – %69.9 | %58.9 | %25.6 | 0.2527 |
| İY/MS 1/1 | 10 | 10 | 100 | 31 | 33 / 69 | %47.8 | %36.5 – %59.4 | %53.7 | %25.6 | 0.2386 |
| İY/MS 1/0 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.3 | %6.3 | 0.0040 |
| İY/MS 1/0 | 3 | 10 | 30 | 9 | 0 / 21 | %0.0 | %0.0 – %15.5 | %6.3 | %6.3 | 0.0040 |
| İY/MS 1/0 | 5 | 10 | 50 | 14 | 0 / 36 | %0.0 | %0.0 – %9.6 | %6.3 | %6.3 | 0.0039 |
| İY/MS 1/0 | 10 | 10 | 100 | 30 | 3 / 70 | %4.3 | %1.5 – %11.9 | %6.2 | %6.3 | 0.0415 |
| İY/MS 1/2 | 1 | 10 | 10 | 3 | 1 / 7 | %14.3 | %2.6 – %51.3 | %4.7 | %3.5 | 0.1317 |
| İY/MS 1/2 | 3 | 10 | 30 | 8 | 1 / 22 | %4.5 | %0.8 – %21.8 | %4.5 | %3.5 | 0.0432 |
| İY/MS 1/2 | 5 | 10 | 50 | 13 | 2 / 37 | %5.4 | %1.5 – %17.7 | %4.4 | %3.5 | 0.0512 |
| İY/MS 1/2 | 10 | 10 | 100 | 26 | 3 / 74 | %4.1 | %1.4 – %11.3 | %4.1 | %3.5 | 0.0387 |
| İY/MS 0/1 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.3 | %14.9 | 0.0499 |
| İY/MS 0/1 | 3 | 10 | 30 | 5 | 6 / 25 | %24.0 | %11.5 – %43.4 | %21.3 | %14.9 | 0.1856 |
| İY/MS 0/1 | 5 | 10 | 50 | 13 | 9 / 37 | %24.3 | %13.4 – %40.1 | %20.8 | %14.9 | 0.1866 |
| İY/MS 0/1 | 10 | 10 | 100 | 29 | 16 / 71 | %22.5 | %14.4 – %33.5 | %19.9 | %14.9 | 0.1763 |
| İY/MS 0/0 | 1 | 10 | 10 | 2 | 3 / 8 | %37.5 | %13.7 – %69.4 | %23.2 | %11.3 | 0.2517 |
| İY/MS 0/0 | 3 | 10 | 30 | 14 | 4 / 16 | %25.0 | %10.2 – %49.5 | %22.2 | %11.3 | 0.1829 |
| İY/MS 0/0 | 5 | 10 | 50 | 24 | 4 / 26 | %15.4 | %6.1 – %33.5 | %21.5 | %11.3 | 0.1288 |
| İY/MS 0/0 | 10 | 10 | 100 | 39 | 10 / 61 | %16.4 | %9.2 – %27.6 | %19.9 | %11.3 | 0.1363 |
| İY/MS 0/2 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.8 | %8.6 | 0.0519 |
| İY/MS 0/2 | 3 | 10 | 30 | 12 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.9 | %8.6 | 0.1421 |
| İY/MS 0/2 | 5 | 10 | 50 | 16 | 6 / 34 | %17.6 | %8.3 – %33.5 | %21.2 | %8.6 | 0.1467 |
| İY/MS 0/2 | 10 | 10 | 100 | 30 | 12 / 70 | %17.1 | %10.1 – %27.6 | %20.0 | %8.6 | 0.1429 |
| İY/MS 2/1 | 1 | 10 | 10 | 4 | 0 / 6 | %0.0 | %0.0 – %39.0 | %4.5 | %2.7 | 0.0021 |
| İY/MS 2/1 | 3 | 10 | 30 | 12 | 0 / 18 | %0.0 | %0.0 – %17.6 | %4.5 | %2.7 | 0.0021 |
| İY/MS 2/1 | 5 | 10 | 50 | 18 | 0 / 32 | %0.0 | %0.0 – %10.7 | %4.4 | %2.7 | 0.0019 |
| İY/MS 2/1 | 10 | 10 | 100 | 30 | 4 / 70 | %5.7 | %2.2 – %13.8 | %4.1 | %2.7 | 0.0544 |
| İY/MS 2/0 | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %6.1 | %6.9 | 0.0038 |
| İY/MS 2/0 | 3 | 10 | 30 | 9 | 3 / 21 | %14.3 | %5.0 – %34.6 | %6.1 | %6.9 | 0.1290 |
| İY/MS 2/0 | 5 | 10 | 50 | 13 | 3 / 37 | %8.1 | %2.8 – %21.3 | %6.0 | %6.9 | 0.0748 |
| İY/MS 2/0 | 10 | 10 | 100 | 31 | 6 / 69 | %8.7 | %4.0 – %17.7 | %5.9 | %6.9 | 0.0801 |
| İY/MS 2/2 | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %69.2 | %20.1 | 0.1579 |
| İY/MS 2/2 | 3 | 10 | 30 | 6 | 17 / 24 | %70.8 | %50.8 – %85.1 | %62.0 | %20.1 | 0.2082 |
| İY/MS 2/2 | 5 | 10 | 50 | 12 | 24 / 38 | %63.2 | %47.3 – %76.6 | %57.0 | %20.1 | 0.2136 |
| İY/MS 2/2 | 10 | 10 | 100 | 28 | 37 / 72 | %51.4 | %40.1 – %62.6 | %48.1 | %20.1 | 0.2152 |

### 2026-12-22 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %90.5 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %80.7 | Eksik |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %78.6 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %68.4 | Tuttu |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %65.7 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %63.7 | Tutmadı |
| 7 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %59.0 | Eksik |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %56.7 | Eksik |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %54.1 | Eksik |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %53.7 | Eksik |

</details>

<details><summary>MS X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %37.5 | Eksik |
| 2 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %34.0 | Eksik |
| 3 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %32.4 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %30.6 | Eksik |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %29.4 | Eksik |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %28.4 | Tutmadı |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %28.1 | Eksik |
| 8 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %27.2 | Eksik |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %27.0 | Eksik |
| 10 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %26.3 | Tutmadı |

</details>

<details><summary>MS 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %77.9 | Eksik |
| 2 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %77.6 | Eksik |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %51.0 | Eksik |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %48.4 | Eksik |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %44.2 | Eksik |
| 6 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %41.4 | Eksik |
| 7 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %39.6 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %37.0 | Eksik |
| 9 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %35.5 | Eksik |
| 10 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %34.5 | Tutmadı |

</details>

<details><summary>2.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %66.5 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %64.7 | Eksik |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %59.5 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %57.1 | Tuttu |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %57.1 | Eksik |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %55.5 | Tuttu |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %55.0 | Eksik |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %53.0 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %50.5 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %49.0 | Tutmadı |

</details>

<details><summary>KG Var • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %60.1 | Eksik |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %59.3 | Tuttu |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %58.6 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %57.2 | Eksik |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %55.3 | Eksik |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %54.3 | Tutmadı |
| 7 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %53.3 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %53.1 | Eksik |
| 9 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %50.9 | Eksik |
| 10 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %50.5 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %48.4 | Eksik |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %48.1 | Eksik |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %47.3 | Tuttu |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %45.4 | Eksik |
| 5 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %44.3 | Eksik |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %41.3 | Eksik |
| 7 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %41.0 | Tuttu |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %40.9 | Tutmadı |
| 9 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %40.9 | Tutmadı |
| 10 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %40.4 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %57.5 | Eksik |
| 2 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %45.1 | Tuttu |
| 3 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %39.9 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %38.8 | Eksik |
| 5 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %32.1 | Tutmadı |
| 6 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %29.7 | Eksik |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %29.4 | Eksik |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %28.3 | Eksik |
| 9 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %27.4 | Tutmadı |
| 10 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %26.4 | Tuttu |

</details>

<details><summary>MS X &amp; 2.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %8.6 | Eksik |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %8.4 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.8 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %7.6 | Eksik |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %7.6 | Eksik |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %7.2 | Tutmadı |
| 7 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %6.6 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.6 | Eksik |
| 9 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.8 | Eksik |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %5.5 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %57.2 | Eksik |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %33.0 | Eksik |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %29.3 | Eksik |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %23.6 | Eksik |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %20.7 | Tutmadı |
| 6 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %19.9 | Eksik |
| 7 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %19.3 | Eksik |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %14.4 | Tutmadı |
| 9 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %14.4 | Eksik |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %13.6 | Eksik |

</details>

<details><summary>İY 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %73.9 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %59.8 | Eksik |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %57.9 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %50.1 | Tutmadı |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %47.8 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %46.5 | Tutmadı |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %43.0 | Eksik |
| 8 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %42.8 | Eksik |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %42.0 | Eksik |
| 10 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %39.6 | Tutmadı |

</details>

<details><summary>İY X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %52.5 | Eksik |
| 2 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %48.6 | Eksik |
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %47.3 | Eksik |
| 4 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %45.7 | Tuttu |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %43.3 | Eksik |
| 6 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %43.1 | Eksik |
| 7 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %42.9 | Eksik |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %42.2 | Tutmadı |
| 9 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %42.2 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %42.1 | Eksik |

</details>

<details><summary>İY 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %56.9 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %56.6 | Eksik |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %37.7 | Eksik |
| 4 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %34.1 | Eksik |
| 5 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %33.6 | Eksik |
| 6 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %32.7 | Eksik |
| 7 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %30.7 | Eksik |
| 8 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %29.9 | Eksik |
| 9 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %27.0 | Tutmadı |
| 10 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %27.0 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %44.6 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %44.0 | Eksik |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %39.9 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %38.3 | Tuttu |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %38.0 | Eksik |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %36.9 | Tuttu |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %36.4 | Eksik |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %35.4 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %33.6 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %32.6 | Tutmadı |

</details>

<details><summary>İY KG Var • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %23.1 | Eksik |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %22.9 | Eksik |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %22.5 | Tuttu |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %21.4 | Eksik |
| 5 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %20.3 | Eksik |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %19.7 | Eksik |
| 7 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %19.4 | Tutmadı |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %19.3 | Tutmadı |
| 9 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %19.0 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %18.9 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %7.4 | Eksik |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.2 | Eksik |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %7.1 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.3 | Eksik |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %5.4 | Eksik |
| 6 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %5.4 | Eksik |
| 7 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.3 | Tutmadı |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %5.1 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.0 | Eksik |
| 10 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %4.9 | Tutmadı |

</details>

<details><summary>5.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %12.0 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %11.5 | Eksik |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %8.7 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %7.7 | Tutmadı |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %7.6 | Eksik |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %7.0 | Tutmadı |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.7 | Eksik |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %6.1 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %5.3 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %4.9 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %32.3 | Eksik |
| 2 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %23.9 | Tutmadı |
| 3 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %20.6 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %20.2 | Eksik |
| 5 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %16.1 | Tutmadı |
| 6 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %14.7 | Eksik |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %14.6 | Eksik |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %14.1 | Eksik |
| 9 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %13.7 | Tutmadı |
| 10 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %13.5 | Tuttu |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %13.1 | Eksik |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %12.9 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.5 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %12.3 | Eksik |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %11.9 | Eksik |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %11.7 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %11.4 | Eksik |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %11.4 | Tutmadı |
| 9 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %10.5 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %10.5 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %30.9 | Eksik |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %16.3 | Eksik |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %14.7 | Eksik |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %11.1 | Eksik |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %10.5 | Tutmadı |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %9.5 | Eksik |
| 7 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %9.3 | Eksik |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %7.2 | Tutmadı |
| 9 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.1 | Eksik |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.8 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %71.7 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %56.4 | Eksik |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %54.5 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %44.9 | Tutmadı |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %42.3 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %40.7 | Tutmadı |
| 7 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %36.6 | Eksik |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %35.8 | Eksik |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %34.2 | Eksik |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %32.5 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %6.3 | Tutmadı |
| 2 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %6.2 | Eksik |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %6.0 | Eksik |
| 4 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %6.0 | Eksik |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %6.0 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.9 | Tutmadı |
| 7 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.8 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %5.7 | Eksik |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.6 | Eksik |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.6 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %4.1 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %4.1 | Eksik |
| 3 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %4.0 | Eksik |
| 4 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %3.6 | Eksik |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %3.6 | Eksik |
| 6 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %3.4 | Eksik |
| 7 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %2.9 | Eksik |
| 8 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %2.7 | Tutmadı |
| 9 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %2.5 | Eksik |
| 10 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %2.5 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %21.2 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %20.6 | Eksik |
| 3 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %19.9 | Tuttu |
| 4 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %19.8 | Eksik |
| 5 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %19.6 | Tutmadı |
| 6 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %19.1 | Eksik |
| 7 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %18.3 | Eksik |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.9 | Eksik |
| 9 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %17.7 | Tuttu |
| 10 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %17.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %26.1 | Eksik |
| 2 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %22.4 | Eksik |
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %20.0 | Eksik |
| 4 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %20.0 | Tutmadı |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.4 | Eksik |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %17.2 | Eksik |
| 7 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %16.9 | Eksik |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %16.7 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %16.0 | Eksik |
| 10 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %15.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %20.9 | Eksik |
| 2 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %20.6 | Eksik |
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %18.6 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %17.0 | Eksik |
| 5 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %16.3 | Eksik |
| 6 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %15.1 | Eksik |
| 7 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %14.9 | Eksik |
| 8 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %13.4 | Tutmadı |
| 9 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %12.5 | Eksik |
| 10 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %12.1 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %4.5 | Eksik |
| 2 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %3.9 | Eksik |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %3.8 | Eksik |
| 4 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %3.8 | Eksik |
| 5 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %3.7 | Eksik |
| 6 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %3.7 | Eksik |
| 7 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %3.6 | Tutmadı |
| 8 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %3.6 | Eksik |
| 9 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %3.4 | Tutmadı |
| 10 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %3.2 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %6.1 | Tutmadı |
| 2 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %5.9 | Eksik |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %5.8 | Eksik |
| 4 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %5.7 | Tutmadı |
| 5 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %5.7 | Eksik |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.7 | Tutmadı |
| 7 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.6 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %5.5 | Eksik |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.4 | Eksik |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.4 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %52.9 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %52.8 | Eksik |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %30.4 | Eksik |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %27.2 | Eksik |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %25.9 | Eksik |
| 6 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %23.4 | Eksik |
| 7 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %22.8 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %21.5 | Eksik |
| 9 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %18.8 | Tutmadı |
| 10 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %18.7 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-21

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 10 | 10 | 2 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %41.5 | 0.0169 |
| MS 1 | 3 | 10 | 30 | 5 | 22 / 25 | %88.0 | %70.0 – %95.8 | %83.9 | %41.5 | 0.1029 |
| MS 1 | 5 | 10 | 50 | 8 | 35 / 42 | %83.3 | %69.4 – %91.7 | %80.4 | %41.5 | 0.1220 |
| MS 1 | 10 | 10 | 100 | 19 | 60 / 81 | %74.1 | %63.6 – %82.4 | %73.3 | %41.5 | 0.1569 |
| MS X | 1 | 10 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %33.1 | %25.0 | 0.2722 |
| MS X | 3 | 10 | 30 | 9 | 10 / 21 | %47.6 | %28.3 – %67.6 | %31.8 | %25.0 | 0.2811 |
| MS X | 5 | 10 | 50 | 14 | 16 / 36 | %44.4 | %29.5 – %60.4 | %30.9 | %25.0 | 0.2662 |
| MS X | 10 | 10 | 100 | 18 | 33 / 82 | %40.2 | %30.3 – %51.1 | %29.4 | %25.0 | 0.2528 |
| MS 2 | 1 | 10 | 10 | 0 | 10 / 10 | %100.0 | %72.2 – %100.0 | %88.9 | %33.5 | 0.0158 |
| MS 2 | 3 | 10 | 30 | 2 | 25 / 28 | %89.3 | %72.8 – %96.3 | %82.4 | %33.5 | 0.0991 |
| MS 2 | 5 | 10 | 50 | 6 | 36 / 44 | %81.8 | %68.0 – %90.5 | %77.3 | %33.5 | 0.1283 |
| MS 2 | 10 | 10 | 100 | 17 | 55 / 83 | %66.3 | %55.6 – %75.5 | %67.3 | %33.5 | 0.1840 |
| 2.5 Üst | 1 | 10 | 10 | 0 | 7 / 10 | %70.0 | %39.7 – %89.2 | %81.0 | %55.1 | 0.2205 |
| 2.5 Üst | 3 | 10 | 30 | 2 | 18 / 28 | %64.3 | %45.8 – %79.3 | %77.7 | %55.1 | 0.2327 |
| 2.5 Üst | 5 | 10 | 50 | 5 | 28 / 45 | %62.2 | %47.6 – %74.9 | %75.9 | %55.1 | 0.2422 |
| 2.5 Üst | 10 | 10 | 100 | 12 | 58 / 88 | %65.9 | %55.5 – %75.0 | %72.2 | %55.1 | 0.2254 |
| KG Var | 1 | 10 | 10 | 2 | 3 / 8 | %37.5 | %13.7 – %69.4 | %70.8 | %53.0 | 0.3363 |
| KG Var | 3 | 10 | 30 | 6 | 15 / 24 | %62.5 | %42.7 – %78.8 | %68.7 | %53.0 | 0.2440 |
| KG Var | 5 | 10 | 50 | 8 | 22 / 42 | %52.4 | %37.7 – %66.6 | %67.2 | %53.0 | 0.2666 |
| KG Var | 10 | 10 | 100 | 15 | 55 / 85 | %64.7 | %54.1 – %74.0 | %64.8 | %53.0 | 0.2350 |
| 2.5 Üst & KG Var | 1 | 10 | 10 | 2 | 4 / 8 | %50.0 | %21.5 – %78.5 | %62.9 | %39.9 | 0.2743 |
| 2.5 Üst & KG Var | 3 | 10 | 30 | 6 | 10 / 24 | %41.7 | %24.5 – %61.2 | %60.8 | %39.9 | 0.2779 |
| 2.5 Üst & KG Var | 5 | 10 | 50 | 8 | 18 / 42 | %42.9 | %29.1 – %57.8 | %59.0 | %39.9 | 0.2707 |
| 2.5 Üst & KG Var | 10 | 10 | 100 | 12 | 44 / 88 | %50.0 | %39.8 – %60.2 | %55.6 | %39.9 | 0.2603 |
| MS 1 & 2.5 Üst | 1 | 10 | 10 | 0 | 6 / 10 | %60.0 | %31.3 – %83.2 | %68.9 | %25.8 | 0.2599 |
| MS 1 & 2.5 Üst | 3 | 10 | 30 | 2 | 14 / 28 | %50.0 | %32.6 – %67.4 | %62.4 | %25.8 | 0.2478 |
| MS 1 & 2.5 Üst | 5 | 10 | 50 | 5 | 24 / 45 | %53.3 | %39.1 – %67.1 | %58.2 | %25.8 | 0.2403 |
| MS 1 & 2.5 Üst | 10 | 10 | 100 | 15 | 41 / 85 | %48.2 | %37.9 – %58.7 | %51.8 | %25.8 | 0.2272 |
| MS X & 2.5 Üst | 1 | 10 | 10 | 2 | 3 / 8 | %37.5 | %13.7 – %69.4 | %11.5 | %7.3 | 0.3013 |
| MS X & 2.5 Üst | 3 | 10 | 30 | 5 | 4 / 25 | %16.0 | %6.4 – %34.7 | %10.5 | %7.3 | 0.1343 |
| MS X & 2.5 Üst | 5 | 10 | 50 | 8 | 8 / 42 | %19.0 | %10.0 – %33.3 | %10.1 | %7.3 | 0.1595 |
| MS X & 2.5 Üst | 10 | 10 | 100 | 17 | 11 / 83 | %13.3 | %7.6 – %22.2 | %9.2 | %7.3 | 0.1134 |
| MS 2 & 2.5 Üst | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %69.3 | %22.0 | 0.1315 |
| MS 2 & 2.5 Üst | 3 | 10 | 30 | 4 | 18 / 26 | %69.2 | %50.0 – %83.5 | %59.0 | %22.0 | 0.1833 |
| MS 2 & 2.5 Üst | 5 | 10 | 50 | 8 | 27 / 42 | %64.3 | %49.2 – %77.0 | %53.8 | %22.0 | 0.2070 |
| MS 2 & 2.5 Üst | 10 | 10 | 100 | 14 | 44 / 86 | %51.2 | %40.8 – %61.4 | %43.7 | %22.0 | 0.2200 |
| İY 1 | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %36.3 | 0.2428 |
| İY 1 | 3 | 10 | 30 | 4 | 18 / 26 | %69.2 | %50.0 – %83.5 | %64.5 | %36.3 | 0.2251 |
| İY 1 | 5 | 10 | 50 | 9 | 26 / 41 | %63.4 | %48.1 – %76.4 | %61.2 | %36.3 | 0.2374 |
| İY 1 | 10 | 10 | 100 | 18 | 46 / 82 | %56.1 | %45.3 – %66.3 | %55.2 | %36.3 | 0.2331 |
| İY X | 1 | 10 | 10 | 1 | 4 / 9 | %44.4 | %18.9 – %73.3 | %49.1 | %33.8 | 0.2341 |
| İY X | 3 | 10 | 30 | 7 | 10 / 23 | %43.5 | %25.6 – %63.2 | %47.6 | %33.8 | 0.2345 |
| İY X | 5 | 10 | 50 | 15 | 14 / 35 | %40.0 | %25.6 – %56.4 | %46.8 | %33.8 | 0.2356 |
| İY X | 10 | 10 | 100 | 24 | 30 / 76 | %39.5 | %29.2 – %50.7 | %44.9 | %33.8 | 0.2323 |
| İY 2 | 1 | 10 | 10 | 0 | 10 / 10 | %100.0 | %72.2 – %100.0 | %69.9 | %29.9 | 0.0972 |
| İY 2 | 3 | 10 | 30 | 1 | 24 / 29 | %82.8 | %65.5 – %92.4 | %62.2 | %29.9 | 0.1944 |
| İY 2 | 5 | 10 | 50 | 7 | 30 / 43 | %69.8 | %54.9 – %81.4 | %57.9 | %29.9 | 0.2133 |
| İY 2 | 10 | 10 | 100 | 19 | 46 / 81 | %56.8 | %45.9 – %67.0 | %50.1 | %29.9 | 0.2250 |
| İY 1.5 Üst | 1 | 10 | 10 | 0 | 4 / 10 | %40.0 | %16.8 – %68.7 | %58.0 | %35.0 | 0.2805 |
| İY 1.5 Üst | 3 | 10 | 30 | 1 | 13 / 29 | %44.8 | %28.4 – %62.5 | %54.5 | %35.0 | 0.2502 |
| İY 1.5 Üst | 5 | 10 | 50 | 5 | 17 / 45 | %37.8 | %25.1 – %52.4 | %53.1 | %35.0 | 0.2512 |
| İY 1.5 Üst | 10 | 10 | 100 | 13 | 36 / 87 | %41.4 | %31.6 – %51.9 | %50.0 | %35.0 | 0.2472 |
| İY KG Var | 1 | 10 | 10 | 2 | 2 / 8 | %25.0 | %7.1 – %59.1 | %31.9 | %16.8 | 0.2006 |
| İY KG Var | 3 | 10 | 30 | 7 | 5 / 23 | %21.7 | %9.7 – %41.9 | %30.8 | %16.8 | 0.1787 |
| İY KG Var | 5 | 10 | 50 | 9 | 9 / 41 | %22.0 | %12.0 – %36.7 | %29.6 | %16.8 | 0.1760 |
| İY KG Var | 10 | 10 | 100 | 12 | 21 / 88 | %23.9 | %16.2 – %33.7 | %27.4 | %16.8 | 0.1832 |
| İki Yarıda KG Var | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %13.7 | %5.3 | 0.1067 |
| İki Yarıda KG Var | 3 | 10 | 30 | 7 | 3 / 23 | %13.0 | %4.5 – %32.1 | %12.8 | %5.3 | 0.1146 |
| İki Yarıda KG Var | 5 | 10 | 50 | 9 | 4 / 41 | %9.8 | %3.9 – %22.5 | %11.8 | %5.3 | 0.0894 |
| İki Yarıda KG Var | 10 | 10 | 100 | 13 | 6 / 87 | %6.9 | %3.2 – %14.2 | %10.3 | %5.3 | 0.0660 |
| 5.5 Üst | 1 | 10 | 10 | 0 | 2 / 10 | %20.0 | %5.7 – %51.0 | %26.2 | %8.6 | 0.1839 |
| 5.5 Üst | 3 | 10 | 30 | 2 | 6 / 28 | %21.4 | %10.2 – %39.5 | %22.5 | %8.6 | 0.1674 |
| 5.5 Üst | 5 | 10 | 50 | 5 | 8 / 45 | %17.8 | %9.3 – %31.3 | %20.6 | %8.6 | 0.1428 |
| 5.5 Üst | 10 | 10 | 100 | 13 | 16 / 87 | %18.4 | %11.6 – %27.8 | %17.5 | %8.6 | 0.1528 |
| İY 1 & İY 1.5 Üst | 1 | 2 | 2 | 0 | 0 / 2 | %0.0 | %0.0 – %65.8 | %36.7 | %13.0 | 0.1449 |
| İY 1 & İY 1.5 Üst | 3 | 2 | 6 | 1 | 0 / 5 | %0.0 | %0.0 – %43.4 | %31.0 | %13.0 | 0.1042 |
| İY 1 & İY 1.5 Üst | 5 | 2 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %29.1 | %13.0 | 0.1407 |
| İY 1 & İY 1.5 Üst | 10 | 2 | 20 | 4 | 3 / 16 | %18.8 | %6.6 – %43.0 | %25.0 | %13.0 | 0.1546 |
| İY X & İY 1.5 Üst | 1 | 2 | 2 | 0 | 0 / 2 | %0.0 | %0.0 – %65.8 | %14.9 | %4.3 | 0.0224 |
| İY X & İY 1.5 Üst | 3 | 2 | 6 | 3 | 0 / 3 | %0.0 | %0.0 – %56.2 | %14.9 | %4.3 | 0.0222 |
| İY X & İY 1.5 Üst | 5 | 2 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %14.5 | %4.3 | 0.0210 |
| İY X & İY 1.5 Üst | 10 | 2 | 20 | 5 | 1 / 15 | %6.7 | %1.2 – %29.8 | %13.8 | %4.3 | 0.0683 |
| İY 2 & İY 1.5 Üst | 1 | 2 | 2 | 0 | 1 / 2 | %50.0 | %9.5 – %90.5 | %38.3 | %15.2 | 0.2377 |
| İY 2 & İY 1.5 Üst | 3 | 2 | 6 | 0 | 3 / 6 | %50.0 | %18.8 – %81.2 | %27.9 | %15.2 | 0.2998 |
| İY 2 & İY 1.5 Üst | 5 | 2 | 10 | 1 | 3 / 9 | %33.3 | %12.1 – %64.6 | %24.9 | %15.2 | 0.2120 |
| İY 2 & İY 1.5 Üst | 10 | 2 | 20 | 5 | 7 / 15 | %46.7 | %24.8 – %69.9 | %19.9 | %15.2 | 0.3377 |
| İY/MS 1/1 | 1 | 10 | 10 | 2 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %26.6 | 0.2415 |
| İY/MS 1/1 | 3 | 10 | 30 | 4 | 17 / 26 | %65.4 | %46.2 – %80.6 | %61.6 | %26.6 | 0.2396 |
| İY/MS 1/1 | 5 | 10 | 50 | 10 | 23 / 40 | %57.5 | %42.2 – %71.5 | %58.1 | %26.6 | 0.2450 |
| İY/MS 1/1 | 10 | 10 | 100 | 18 | 38 / 82 | %46.3 | %36.0 – %57.1 | %50.4 | %26.6 | 0.2256 |
| İY/MS 1/0 | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %6.3 | %6.0 | 0.0040 |
| İY/MS 1/0 | 3 | 10 | 30 | 5 | 1 / 25 | %4.0 | %0.7 – %19.5 | %6.3 | %6.0 | 0.0390 |
| İY/MS 1/0 | 5 | 10 | 50 | 10 | 2 / 40 | %5.0 | %1.4 – %16.5 | %6.2 | %6.0 | 0.0477 |
| İY/MS 1/0 | 10 | 10 | 100 | 25 | 4 / 75 | %5.3 | %2.1 – %12.9 | %6.1 | %6.0 | 0.0506 |
| İY/MS 1/2 | 1 | 10 | 10 | 3 | 2 / 7 | %28.6 | %8.2 – %64.1 | %4.8 | %3.7 | 0.2601 |
| İY/MS 1/2 | 3 | 10 | 30 | 6 | 2 / 24 | %8.3 | %2.3 – %25.8 | %4.6 | %3.7 | 0.0773 |
| İY/MS 1/2 | 5 | 10 | 50 | 9 | 3 / 41 | %7.3 | %2.5 – %19.4 | %4.4 | %3.7 | 0.0683 |
| İY/MS 1/2 | 10 | 10 | 100 | 18 | 4 / 82 | %4.9 | %1.9 – %11.9 | %4.1 | %3.7 | 0.0462 |
| İY/MS 0/1 | 1 | 10 | 10 | 0 | 3 / 10 | %30.0 | %10.8 – %60.3 | %21.7 | %12.3 | 0.2204 |
| İY/MS 0/1 | 3 | 10 | 30 | 5 | 8 / 25 | %32.0 | %17.2 – %51.6 | %21.1 | %12.3 | 0.2314 |
| İY/MS 0/1 | 5 | 10 | 50 | 9 | 11 / 41 | %26.8 | %15.7 – %41.9 | %20.5 | %12.3 | 0.1986 |
| İY/MS 0/1 | 10 | 10 | 100 | 20 | 20 / 80 | %25.0 | %16.8 – %35.5 | %19.5 | %12.3 | 0.1886 |
| İY/MS 0/0 | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.1 | %11.6 | 0.1089 |
| İY/MS 0/0 | 3 | 10 | 30 | 7 | 4 / 23 | %17.4 | %7.0 – %37.1 | %20.7 | %11.6 | 0.1427 |
| İY/MS 0/0 | 5 | 10 | 50 | 14 | 5 / 36 | %13.9 | %6.1 – %28.7 | %19.9 | %11.6 | 0.1206 |
| İY/MS 0/0 | 10 | 10 | 100 | 21 | 12 / 79 | %15.2 | %8.9 – %24.7 | %18.3 | %11.6 | 0.1275 |
| İY/MS 0/2 | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.5 | %10.0 | 0.1116 |
| İY/MS 0/2 | 3 | 10 | 30 | 7 | 4 / 23 | %17.4 | %7.0 – %37.1 | %21.4 | %10.0 | 0.1474 |
| İY/MS 0/2 | 5 | 10 | 50 | 10 | 7 / 40 | %17.5 | %8.7 – %32.0 | %20.7 | %10.0 | 0.1463 |
| İY/MS 0/2 | 10 | 10 | 100 | 23 | 14 / 77 | %18.2 | %11.2 – %28.2 | %19.4 | %10.0 | 0.1490 |
| İY/MS 2/1 | 1 | 10 | 10 | 1 | 0 / 9 | %0.0 | %0.0 – %29.9 | %4.7 | %2.8 | 0.0022 |
| İY/MS 2/1 | 3 | 10 | 30 | 4 | 1 / 26 | %3.8 | %0.7 – %18.9 | %4.5 | %2.8 | 0.0376 |
| İY/MS 2/1 | 5 | 10 | 50 | 7 | 2 / 43 | %4.7 | %1.3 – %15.5 | %4.4 | %2.8 | 0.0446 |
| İY/MS 2/1 | 10 | 10 | 100 | 18 | 2 / 82 | %2.4 | %0.7 – %8.5 | %4.2 | %2.8 | 0.0241 |
| İY/MS 2/0 | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %6.1 | %6.9 | 0.1009 |
| İY/MS 2/0 | 3 | 10 | 30 | 5 | 3 / 25 | %12.0 | %4.2 – %30.0 | %6.1 | %6.9 | 0.1089 |
| İY/MS 2/0 | 5 | 10 | 50 | 11 | 5 / 39 | %12.8 | %5.6 – %26.7 | %6.0 | %6.9 | 0.1161 |
| İY/MS 2/0 | 10 | 10 | 100 | 25 | 8 / 75 | %10.7 | %5.5 – %19.7 | %5.9 | %6.9 | 0.0975 |
| İY/MS 2/2 | 1 | 10 | 10 | 0 | 9 / 10 | %90.0 | %59.6 – %98.2 | %67.8 | %20.1 | 0.1228 |
| İY/MS 2/2 | 3 | 10 | 30 | 1 | 21 / 29 | %72.4 | %54.3 – %85.3 | %59.0 | %20.1 | 0.2164 |
| İY/MS 2/2 | 5 | 10 | 50 | 7 | 26 / 43 | %60.5 | %45.6 – %73.6 | %54.0 | %20.1 | 0.2174 |
| İY/MS 2/2 | 10 | 10 | 100 | 20 | 37 / 80 | %46.2 | %35.7 – %57.1 | %44.9 | %20.1 | 0.2101 |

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
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %50.3 | Tuttu |
| 9 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %47.4 | Eksik |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %46.5 | Tutmadı |

</details>

<details><summary>MS X • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %29.9 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %28.6 | Tutmadı |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %28.2 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %26.4 | Eksik |
| 5 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %25.4 | Tutmadı |
| 6 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %25.1 | Tuttu |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %24.6 | Tutmadı |
| 8 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %24.3 | Tuttu |
| 9 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %24.1 | Eksik |
| 10 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %24.1 | Tuttu |

</details>

<details><summary>MS 2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %87.4 | Tuttu |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %75.6 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %70.4 | Tuttu |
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
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %62.9 | Tutmadı |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %62.5 | Tuttu |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %58.8 | Tuttu |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %56.4 | Tutmadı |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %55.0 | Tuttu |

</details>

<details><summary>KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %67.1 | Tutmadı |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %64.9 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %64.4 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %64.2 | Tutmadı |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %63.5 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %61.8 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %60.2 | Tuttu |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %57.5 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %57.4 | Tuttu |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %55.4 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %58.0 | Tutmadı |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %55.1 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %54.2 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %53.4 | Tutmadı |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %53.1 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %52.8 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %49.1 | Tuttu |
| 8 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %44.9 | Tuttu |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %44.3 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %43.9 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %48.1 | Tuttu |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %44.3 | Tutmadı |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %42.5 | Tutmadı |
| 4 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %34.0 | Tuttu |
| 5 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %33.0 | Tutmadı |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %32.8 | Tutmadı |
| 7 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %32.7 | Eksik |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %28.8 | Eksik |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.9 | Eksik |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.6 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %10.6 | Tutmadı |
| 2 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.2 | Tutmadı |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.5 | Tuttu |
| 6 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.5 | Tutmadı |
| 7 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.3 | Tutmadı |
| 8 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %8.2 | Tutmadı |
| 9 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %8.2 | Eksik |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %7.2 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %70.3 | Tuttu |
| 2 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %43.6 | Tuttu |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %38.8 | Tutmadı |
| 4 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %35.8 | Tutmadı |
| 5 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %34.5 | Eksik |
| 6 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.8 | Eksik |
| 7 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.7 | Tuttu |
| 8 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %21.1 | Eksik |
| 9 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %20.1 | Tutmadı |
| 10 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %19.6 | Tutmadı |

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
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Tutmadı |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %37.4 | Tutmadı |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %37.2 | Tutmadı |

</details>

<details><summary>İY X • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %45.2 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %41.9 | Tutmadı |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %41.5 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %41.1 | Eksik |
| 5 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %40.5 | Eksik |
| 6 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %40.4 | Tutmadı |
| 7 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %40.1 | Tuttu |
| 8 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %38.4 | Tutmadı |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.4 | Tutmadı |
| 10 | 202612211530-al-mesaimeer-al-arabi-doha | 21.12 10.25 | 18.30 | %37.6 | Eksik |

</details>

<details><summary>İY 2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %66.1 | Tuttu |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %55.0 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %49.2 | Tuttu |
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
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %42.5 | Tuttu |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %42.0 | Tuttu |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %38.8 | Tutmadı |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %37.6 | Tutmadı |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %37.2 | Tutmadı |

</details>

<details><summary>İY KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %28.5 | Tutmadı |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %26.7 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %26.3 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %26.1 | Tutmadı |
| 5 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %25.9 | Tutmadı |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %25.7 | Tuttu |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %23.1 | Tutmadı |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %21.2 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %20.8 | Tuttu |
| 10 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %20.5 | Tuttu |

</details>

<details><summary>İki Yarıda KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %11.1 | Tutmadı |
| 2 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %9.8 | Eksik |
| 3 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %9.6 | Eksik |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %9.3 | Tutmadı |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %9.1 | Tuttu |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %8.9 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %7.6 | Tutmadı |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.2 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.1 | Tutmadı |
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
| 6 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.5 | Tutmadı |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.2 | Tuttu |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %8.4 | Tutmadı |
| 9 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %7.4 | Tutmadı |
| 10 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %6.8 | Tuttu |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211800-cs-universitatea-craiova-otelul-galati | 21.12 10.25 | 21.00 | %26.4 | Tutmadı |
| 2 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %24.1 | Tutmadı |
| 3 | 202612211700-trabzonspor-kocaelispor | 21.12 10.25 | 20.00 | %22.1 | Tutmadı |
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %17.7 | Tutmadı |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %17.4 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %17.4 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %17.3 | Tutmadı |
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
| 4 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %14.0 | Tutmadı |
| 5 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %13.8 | Tutmadı |
| 6 | 202612211700-hamarkameratene-kongsvinger-il | 21.12 10.25 | 20.00 | %13.3 | Tutmadı |
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %12.8 | Tutmadı |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %12.5 | Eksik |
| 9 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %12.4 | Tutmadı |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %11.9 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %40.9 | Tuttu |
| 2 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %22.3 | Tuttu |
| 3 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %20.6 | Tutmadı |
| 4 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %17.9 | Eksik |
| 5 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %17.7 | Tutmadı |
| 6 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %11.4 | Eksik |
| 7 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %10.8 | Tuttu |
| 8 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %10.8 | Eksik |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %10.8 | Tuttu |
| 10 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %10.7 | Tuttu |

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
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %30.7 | Tutmadı |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %28.5 | Tutmadı |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %28.5 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %6.3 | Tutmadı |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.3 | Tutmadı |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.2 | Eksik |
| 4 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %6.0 | Eksik |
| 5 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %6.0 | Tutmadı |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.9 | Tutmadı |
| 7 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %5.9 | Eksik |
| 8 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %5.8 | Eksik |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %5.8 | Tutmadı |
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
| 7 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %15.9 | Tutmadı |
| 8 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.8 | Eksik |
| 9 | 202612211900-wolves-u21-derby-county-u21 | 21.12 12.11 | 22.00 | %15.5 | Tutmadı |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %14.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %18.4 | Eksik |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %16.4 | Tutmadı |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %16.0 | Eksik |
| 4 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %15.2 | Eksik |
| 5 | 202612211700-ironi-modiin-hapoel-kfar-saba | 21.12 10.25 | 20.00 | %14.2 | Tutmadı |
| 6 | 202612211700-olympiakos-nicosia-paphos-fc | 21.12 10.25 | 20.00 | %14.0 | Tuttu |
| 7 | 202612211600-al-ittifaq-maqaba-al-khalidiyah | 21.12 10.25 | 19.00 | %13.8 | Eksik |
| 8 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %13.3 | Tutmadı |
| 9 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %13.1 | Tutmadı |
| 10 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %12.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %22.2 | Tutmadı |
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
| 10 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %3.7 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612212000-chelsea-aston-villa | 21.12 11.11 | 23.00 | %6.0 | Tutmadı |
| 2 | 202612211930-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.0 | Tutmadı |
| 3 | 202612211930-rc-celta-fortuna-cd-eldense | 21.12 11.11 | 22.30 | %6.0 | Eksik |
| 4 | 202612211830-maccabi-haifa-maccabi-tel-aviv | 21.12 10.25 | 21.30 | %5.8 | Tutmadı |
| 5 | 202612211700-al-ittihad-jeddah-al-shabab-riyadh | 21.12 10.25 | 20.00 | %5.8 | Eksik |
| 6 | 202612211700-al-ittihad-saudi-club-al-shabab-saudi-club | 21.12 10.25 | 20.00 | %5.7 | Tuttu |
| 7 | 202612211700-hapoel-kfar-shelem-bnei-yehuda | 21.12 10.25 | 20.00 | %5.7 | Eksik |
| 8 | 202612211700-krasava-eny-omonia-aradippou | 21.12 10.25 | 20.00 | %5.6 | Eksik |
| 9 | 202612212000-athletic-bilbao-real-betis | 21.12 11.11 | 23.00 | %5.6 | Tutmadı |
| 10 | 202612211700-manisa-futbol-kulubu-sariyer-g-k | 21.12 10.25 | 20.00 | %5.5 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 28 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612211845-rio-ave-benfica | 21.12 10.25 | 21.45 | %63.8 | Tuttu |
| 2 | 202612211700-maccabi-kabilio-jaffa-fc-ashdod | 21.12 10.25 | 20.00 | %50.8 | Tuttu |
| 3 | 202612212045-famalicao-fc-porto | 21.12 12.11 | 23.45 | %44.7 | Tuttu |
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
| 12 | 2.5 Üst | 3 | 3 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 12 | 2.5 Üst & KG Var | 1 | 1 | 0/1 · 0/1 | 0.2853 · 0.2806 |
| 12 | 2.5 Üst & KG Var | 3 | 3 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 12 | KG Var | 1 | 1 | 0/1 · 0/1 | 0.4120 · 0.4226 |
| 12 | KG Var | 3 | 3 | 1/3 · 1/3 | 0.3156 · 0.3167 |
| 18 | 2.5 Üst | 1 | 1 | 1/1 · 1/1 | 0.0577 · 0.0538 |
| 18 | 2.5 Üst | 3 | 3 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 18 | 2.5 Üst & KG Var | 1 | 1 | 0/1 · 0/1 | 0.2853 · 0.2806 |
| 18 | 2.5 Üst & KG Var | 3 | 3 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 18 | KG Var | 1 | 1 | 0/1 · 0/1 | 0.4120 · 0.4226 |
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
| 12 | İlk 3 | 1/1 | 3 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 1/1 | 3 | 0 | 1 / 1 | 0 / 0 |
