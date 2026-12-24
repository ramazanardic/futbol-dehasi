# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-24

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 12 | 12 | 4 | 6 / 8 | %75.0 | %40.9 – %92.9 | %90.1 | %43.2 | 0.2042 |
| MS 1 | 3 | 12 | 36 | 5 | 27 / 31 | %87.1 | %71.1 – %94.9 | %85.3 | %43.2 | 0.1123 |
| MS 1 | 5 | 12 | 60 | 8 | 43 / 52 | %82.7 | %70.3 – %90.6 | %81.7 | %43.2 | 0.1375 |
| MS 1 | 10 | 12 | 120 | 19 | 77 / 101 | %76.2 | %67.1 – %83.5 | %75.3 | %43.2 | 0.1626 |
| MS X | 1 | 12 | 12 | 4 | 4 / 8 | %50.0 | %21.5 – %78.5 | %34.2 | %24.1 | 0.2710 |
| MS X | 3 | 12 | 36 | 7 | 12 / 29 | %41.4 | %25.5 – %59.3 | %32.8 | %24.1 | 0.2492 |
| MS X | 5 | 12 | 60 | 12 | 14 / 48 | %29.2 | %18.2 – %43.2 | %32.3 | %24.1 | 0.2045 |
| MS X | 10 | 12 | 120 | 22 | 29 / 98 | %29.6 | %21.5 – %39.3 | %30.7 | %24.1 | 0.2068 |
| MS 2 | 1 | 12 | 12 | 1 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.7 | 0.0151 |
| MS 2 | 3 | 12 | 36 | 3 | 29 / 33 | %87.9 | %72.7 – %95.2 | %82.3 | %32.7 | 0.1030 |
| MS 2 | 5 | 12 | 60 | 5 | 43 / 55 | %78.2 | %65.6 – %87.1 | %77.0 | %32.7 | 0.1458 |
| MS 2 | 10 | 12 | 120 | 14 | 68 / 106 | %64.2 | %54.7 – %72.6 | %67.5 | %32.7 | 0.1904 |
| 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %79.1 | %54.2 | 0.1992 |
| 2.5 Üst | 3 | 12 | 36 | 2 | 24 / 34 | %70.6 | %53.8 – %83.2 | %76.3 | %54.2 | 0.2044 |
| 2.5 Üst | 5 | 12 | 60 | 3 | 40 / 57 | %70.2 | %57.3 – %80.5 | %73.8 | %54.2 | 0.2103 |
| 2.5 Üst | 10 | 12 | 120 | 12 | 70 / 108 | %64.8 | %55.4 – %73.2 | %70.0 | %54.2 | 0.2187 |
| KG Var | 1 | 12 | 12 | 1 | 7 / 11 | %63.6 | %35.4 – %84.8 | %67.5 | %55.5 | 0.2455 |
| KG Var | 3 | 12 | 36 | 4 | 19 / 32 | %59.4 | %42.3 – %74.5 | %66.3 | %55.5 | 0.2487 |
| KG Var | 5 | 12 | 60 | 5 | 34 / 55 | %61.8 | %48.6 – %73.5 | %65.2 | %55.5 | 0.2446 |
| KG Var | 10 | 12 | 120 | 16 | 62 / 104 | %59.6 | %50.0 – %68.5 | %62.8 | %55.5 | 0.2412 |
| 2.5 Üst & KG Var | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %58.6 | %43.1 | 0.2403 |
| 2.5 Üst & KG Var | 3 | 12 | 36 | 4 | 19 / 32 | %59.4 | %42.3 – %74.5 | %57.5 | %43.1 | 0.2557 |
| 2.5 Üst & KG Var | 5 | 12 | 60 | 6 | 30 / 54 | %55.6 | %42.4 – %68.0 | %56.1 | %43.1 | 0.2449 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 14 | 54 / 106 | %50.9 | %41.6 – %60.3 | %53.2 | %43.1 | 0.2517 |
| MS 1 & 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %69.6 | %26.3 | 0.2063 |
| MS 1 & 2.5 Üst | 3 | 12 | 36 | 2 | 20 / 34 | %58.8 | %42.2 – %73.6 | %62.6 | %26.3 | 0.2364 |
| MS 1 & 2.5 Üst | 5 | 12 | 60 | 5 | 30 / 55 | %54.5 | %41.5 – %67.0 | %59.0 | %26.3 | 0.2369 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 12 | 49 / 108 | %45.4 | %36.3 – %54.8 | %51.6 | %26.3 | 0.2283 |
| MS X & 2.5 Üst | 1 | 12 | 12 | 1 | 1 / 11 | %9.1 | %1.6 – %37.7 | %10.3 | %7.8 | 0.0810 |
| MS X & 2.5 Üst | 3 | 12 | 36 | 3 | 1 / 33 | %3.0 | %0.5 – %15.3 | %9.9 | %7.8 | 0.0334 |
| MS X & 2.5 Üst | 5 | 12 | 60 | 5 | 6 / 55 | %10.9 | %5.1 – %21.8 | %9.6 | %7.8 | 0.0956 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 16 | 11 / 104 | %10.6 | %6.0 – %18.0 | %9.0 | %7.8 | 0.0943 |
| MS 2 & 2.5 Üst | 1 | 12 | 12 | 1 | 9 / 11 | %81.8 | %52.3 – %94.9 | %66.5 | %20.1 | 0.1651 |
| MS 2 & 2.5 Üst | 3 | 12 | 36 | 3 | 20 / 33 | %60.6 | %43.7 – %75.3 | %57.4 | %20.1 | 0.2149 |
| MS 2 & 2.5 Üst | 5 | 12 | 60 | 4 | 31 / 56 | %55.4 | %42.4 – %67.6 | %51.9 | %20.1 | 0.2269 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 12 | 44 / 108 | %40.7 | %31.9 – %50.2 | %43.4 | %20.1 | 0.2116 |
| İY 1 | 1 | 12 | 12 | 4 | 5 / 8 | %62.5 | %30.6 – %86.3 | %71.6 | %35.2 | 0.2465 |
| İY 1 | 3 | 12 | 36 | 5 | 21 / 31 | %67.7 | %50.1 – %81.4 | %65.7 | %35.2 | 0.2327 |
| İY 1 | 5 | 12 | 60 | 9 | 36 / 51 | %70.6 | %57.0 – %81.3 | %62.5 | %35.2 | 0.2246 |
| İY 1 | 10 | 12 | 120 | 20 | 60 / 100 | %60.0 | %50.2 – %69.1 | %57.2 | %35.2 | 0.2294 |
| İY X | 1 | 12 | 12 | 1 | 7 / 11 | %63.6 | %35.4 – %84.8 | %49.9 | %36.3 | 0.2323 |
| İY X | 3 | 12 | 36 | 8 | 17 / 28 | %60.7 | %42.4 – %76.4 | %48.6 | %36.3 | 0.2449 |
| İY X | 5 | 12 | 60 | 14 | 24 / 46 | %52.2 | %38.1 – %65.9 | %47.7 | %36.3 | 0.2385 |
| İY X | 10 | 12 | 120 | 29 | 44 / 91 | %48.4 | %38.4 – %58.5 | %46.3 | %36.3 | 0.2434 |
| İY 2 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %28.6 | 0.1955 |
| İY 2 | 3 | 12 | 36 | 3 | 22 / 33 | %66.7 | %49.6 – %80.2 | %62.3 | %28.6 | 0.2058 |
| İY 2 | 5 | 12 | 60 | 5 | 33 / 55 | %60.0 | %46.8 – %71.9 | %57.3 | %28.6 | 0.2145 |
| İY 2 | 10 | 12 | 120 | 15 | 56 / 105 | %53.3 | %43.8 – %62.6 | %49.9 | %28.6 | 0.2255 |
| İY 1.5 Üst | 1 | 12 | 12 | 0 | 7 / 12 | %58.3 | %32.0 – %80.7 | %56.6 | %36.8 | 0.2672 |
| İY 1.5 Üst | 3 | 12 | 36 | 3 | 16 / 33 | %48.5 | %32.5 – %64.8 | %53.6 | %36.8 | 0.2471 |
| İY 1.5 Üst | 5 | 12 | 60 | 6 | 23 / 54 | %42.6 | %30.3 – %55.8 | %51.5 | %36.8 | 0.2478 |
| İY 1.5 Üst | 10 | 12 | 120 | 14 | 45 / 106 | %42.5 | %33.5 – %52.0 | %48.1 | %36.8 | 0.2458 |
| İY KG Var | 1 | 12 | 12 | 3 | 1 / 9 | %11.1 | %2.0 – %43.5 | %29.0 | %20.4 | 0.1365 |
| İY KG Var | 3 | 12 | 36 | 7 | 6 / 29 | %20.7 | %9.8 – %38.4 | %28.3 | %20.4 | 0.1814 |
| İY KG Var | 5 | 12 | 60 | 9 | 11 / 51 | %21.6 | %12.5 – %34.6 | %27.5 | %20.4 | 0.1752 |
| İY KG Var | 10 | 12 | 120 | 19 | 22 / 101 | %21.8 | %14.8 – %30.8 | %25.9 | %20.4 | 0.1755 |
| İki Yarıda KG Var | 1 | 12 | 12 | 3 | 0 / 9 | %0.0 | %0.0 – %29.9 | %11.5 | %5.7 | 0.0140 |
| İki Yarıda KG Var | 3 | 12 | 36 | 7 | 2 / 29 | %6.9 | %1.9 – %22.0 | %11.0 | %5.7 | 0.0688 |
| İki Yarıda KG Var | 5 | 12 | 60 | 9 | 4 / 51 | %7.8 | %3.1 – %18.5 | %10.4 | %5.7 | 0.0731 |
| İki Yarıda KG Var | 10 | 12 | 120 | 19 | 6 / 101 | %5.9 | %2.8 – %12.4 | %9.3 | %5.7 | 0.0571 |
| 5.5 Üst | 1 | 12 | 12 | 0 | 2 / 12 | %16.7 | %4.7 – %44.8 | %24.4 | %8.3 | 0.1509 |
| 5.5 Üst | 3 | 12 | 36 | 2 | 9 / 34 | %26.5 | %14.6 – %43.1 | %21.3 | %8.3 | 0.1958 |
| 5.5 Üst | 5 | 12 | 60 | 4 | 10 / 56 | %17.9 | %10.0 – %29.8 | %19.3 | %8.3 | 0.1413 |
| 5.5 Üst | 10 | 12 | 120 | 12 | 18 / 108 | %16.7 | %10.8 – %24.8 | %16.0 | %8.3 | 0.1340 |
| İY 1 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 2 / 5 | %40.0 | %11.8 – %76.9 | %38.8 | %11.7 | 0.2040 |
| İY 1 & İY 1.5 Üst | 3 | 5 | 15 | 2 | 3 / 13 | %23.1 | %8.2 – %50.3 | %33.7 | %11.7 | 0.1650 |
| İY 1 & İY 1.5 Üst | 5 | 5 | 25 | 4 | 3 / 21 | %14.3 | %5.0 – %34.6 | %30.5 | %11.7 | 0.1282 |
| İY 1 & İY 1.5 Üst | 10 | 5 | 50 | 12 | 7 / 38 | %18.4 | %9.2 – %33.4 | %26.0 | %11.7 | 0.1516 |
| İY X & İY 1.5 Üst | 1 | 5 | 5 | 1 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.2 | %8.8 | 0.0203 |
| İY X & İY 1.5 Üst | 3 | 5 | 15 | 3 | 1 / 12 | %8.3 | %1.5 – %35.4 | %13.8 | %8.8 | 0.0806 |
| İY X & İY 1.5 Üst | 5 | 5 | 25 | 5 | 1 / 20 | %5.0 | %0.9 – %23.6 | %13.7 | %8.8 | 0.0557 |
| İY X & İY 1.5 Üst | 10 | 5 | 50 | 12 | 3 / 38 | %7.9 | %2.7 – %20.8 | %13.1 | %8.8 | 0.0769 |
| İY 2 & İY 1.5 Üst | 1 | 5 | 5 | 1 | 2 / 4 | %50.0 | %15.0 – %85.0 | %38.0 | %11.1 | 0.2883 |
| İY 2 & İY 1.5 Üst | 3 | 5 | 15 | 3 | 4 / 12 | %33.3 | %13.8 – %60.9 | %29.9 | %11.1 | 0.2002 |
| İY 2 & İY 1.5 Üst | 5 | 5 | 25 | 4 | 7 / 21 | %33.3 | %17.2 – %54.6 | %25.7 | %11.1 | 0.2065 |
| İY 2 & İY 1.5 Üst | 10 | 5 | 50 | 11 | 10 / 39 | %25.6 | %14.6 – %41.1 | %20.7 | %11.1 | 0.1792 |
| İY/MS 1/1 | 1 | 12 | 12 | 4 | 5 / 8 | %62.5 | %30.6 – %86.3 | %69.6 | %25.6 | 0.2436 |
| İY/MS 1/1 | 3 | 12 | 36 | 5 | 21 / 31 | %67.7 | %50.1 – %81.4 | %62.9 | %25.6 | 0.2367 |
| İY/MS 1/1 | 5 | 12 | 60 | 8 | 33 / 52 | %63.5 | %49.9 – %75.2 | %58.9 | %25.6 | 0.2391 |
| İY/MS 1/1 | 10 | 12 | 120 | 20 | 54 / 100 | %54.0 | %44.3 – %63.4 | %52.8 | %25.6 | 0.2357 |
| İY/MS 1/0 | 1 | 12 | 12 | 3 | 1 / 9 | %11.1 | %2.0 – %43.5 | %6.3 | %6.1 | 0.1007 |
| İY/MS 1/0 | 3 | 12 | 36 | 8 | 1 / 28 | %3.6 | %0.6 – %17.7 | %6.3 | %6.1 | 0.0350 |
| İY/MS 1/0 | 5 | 12 | 60 | 11 | 1 / 49 | %2.0 | %0.4 – %10.7 | %6.2 | %6.1 | 0.0216 |
| İY/MS 1/0 | 10 | 12 | 120 | 24 | 5 / 96 | %5.2 | %2.2 – %11.6 | %6.1 | %6.1 | 0.0494 |
| İY/MS 1/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.4 | 0.1846 |
| İY/MS 1/2 | 3 | 12 | 36 | 6 | 2 / 30 | %6.7 | %1.8 – %21.3 | %4.5 | %3.4 | 0.0628 |
| İY/MS 1/2 | 5 | 12 | 60 | 9 | 4 / 51 | %7.8 | %3.1 – %18.5 | %4.3 | %3.4 | 0.0735 |
| İY/MS 1/2 | 10 | 12 | 120 | 16 | 4 / 104 | %3.8 | %1.5 – %9.5 | %4.0 | %3.4 | 0.0368 |
| İY/MS 0/1 | 1 | 12 | 12 | 3 | 0 / 9 | %0.0 | %0.0 – %29.9 | %22.1 | %15.0 | 0.0490 |
| İY/MS 0/1 | 3 | 12 | 36 | 5 | 6 / 31 | %19.4 | %9.2 – %36.3 | %21.2 | %15.0 | 0.1583 |
| İY/MS 0/1 | 5 | 12 | 60 | 11 | 10 / 49 | %20.4 | %11.5 – %33.6 | %20.7 | %15.0 | 0.1635 |
| İY/MS 0/1 | 10 | 12 | 120 | 20 | 18 / 100 | %18.0 | %11.7 – %26.7 | %19.9 | %15.0 | 0.1485 |
| İY/MS 0/0 | 1 | 12 | 12 | 1 | 4 / 11 | %36.4 | %15.2 – %64.6 | %22.8 | %12.1 | 0.2397 |
| İY/MS 0/0 | 3 | 12 | 36 | 9 | 7 / 27 | %25.9 | %13.2 – %44.7 | %21.7 | %12.1 | 0.1888 |
| İY/MS 0/0 | 5 | 12 | 60 | 15 | 8 / 45 | %17.8 | %9.3 – %31.3 | %21.1 | %12.1 | 0.1431 |
| İY/MS 0/0 | 10 | 12 | 120 | 28 | 17 / 92 | %18.5 | %11.9 – %27.6 | %19.6 | %12.1 | 0.1490 |
| İY/MS 0/2 | 1 | 12 | 12 | 1 | 1 / 11 | %9.1 | %1.6 – %37.7 | %22.6 | %9.2 | 0.1006 |
| İY/MS 0/2 | 3 | 12 | 36 | 5 | 7 / 31 | %22.6 | %11.4 – %39.8 | %21.5 | %9.2 | 0.1762 |
| İY/MS 0/2 | 5 | 12 | 60 | 7 | 11 / 53 | %20.8 | %12.0 – %33.5 | %20.8 | %9.2 | 0.1657 |
| İY/MS 0/2 | 10 | 12 | 120 | 18 | 21 / 102 | %20.6 | %13.9 – %29.4 | %19.7 | %9.2 | 0.1634 |
| İY/MS 2/1 | 1 | 12 | 12 | 3 | 0 / 9 | %0.0 | %0.0 – %29.9 | %4.5 | %2.7 | 0.0020 |
| İY/MS 2/1 | 3 | 12 | 36 | 10 | 0 / 26 | %0.0 | %0.0 – %12.9 | %4.4 | %2.7 | 0.0020 |
| İY/MS 2/1 | 5 | 12 | 60 | 13 | 0 / 47 | %0.0 | %0.0 – %7.6 | %4.3 | %2.7 | 0.0018 |
| İY/MS 2/1 | 10 | 12 | 120 | 21 | 5 / 99 | %5.1 | %2.2 – %11.3 | %4.0 | %2.7 | 0.0483 |
| İY/MS 2/0 | 1 | 12 | 12 | 3 | 0 / 9 | %0.0 | %0.0 – %29.9 | %6.1 | %6.0 | 0.0037 |
| İY/MS 2/0 | 3 | 12 | 36 | 8 | 3 / 28 | %10.7 | %3.7 – %27.2 | %6.1 | %6.0 | 0.0977 |
| İY/MS 2/0 | 5 | 12 | 60 | 10 | 3 / 50 | %6.0 | %2.1 – %16.2 | %6.0 | %6.0 | 0.0562 |
| İY/MS 2/0 | 10 | 12 | 120 | 25 | 6 / 95 | %6.3 | %2.9 – %13.1 | %5.9 | %6.0 | 0.0591 |
| İY/MS 2/2 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %67.6 | %19.9 | 0.1963 |
| İY/MS 2/2 | 3 | 12 | 36 | 3 | 20 / 33 | %60.6 | %43.7 – %75.3 | %59.2 | %19.9 | 0.2155 |
| İY/MS 2/2 | 5 | 12 | 60 | 5 | 29 / 55 | %52.7 | %39.8 – %65.3 | %53.4 | %19.9 | 0.2146 |
| İY/MS 2/2 | 10 | 12 | 120 | 16 | 45 / 104 | %43.3 | %34.2 – %52.9 | %44.9 | %19.9 | 0.2133 |

### 2026-12-24 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %92.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %89.0 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %84.4 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %73.1 | Eksik |
| 5 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %63.9 | Eksik |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %62.2 | Eksik |
| 7 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %43.1 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %41.0 | Eksik |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %40.7 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %38.3 | Eksik |

</details>

<details><summary>MS X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %35.1 | Eksik |
| 2 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %35.1 | Eksik |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %34.3 | Eksik |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %33.2 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %33.1 | Eksik |
| 6 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %32.8 | Eksik |
| 8 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %32.6 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %31.9 | Eksik |

</details>

<details><summary>MS 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %93.4 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %68.5 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %67.3 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %55.2 | Eksik |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %54.2 | Eksik |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %52.2 | Eksik |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %50.5 | Eksik |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %48.2 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %46.2 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %45.6 | Eksik |

</details>

<details><summary>2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %75.6 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %64.5 | Eksik |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %58.6 | Eksik |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %58.5 | Eksik |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %57.0 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %57.0 | Eksik |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %56.8 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %50.0 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %47.1 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %45.9 | Eksik |

</details>

<details><summary>KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %60.0 | Eksik |
| 2 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %59.5 | Eksik |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %59.2 | Eksik |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %59.1 | Tuttu |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %58.8 | Eksik |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %58.7 | Eksik |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %55.7 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %52.9 | Eksik |
| 9 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %51.6 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %50.2 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %51.1 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %48.3 | Eksik |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %47.9 | Eksik |
| 4 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %47.9 | Eksik |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %47.8 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %47.3 | Eksik |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %46.9 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %42.4 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %39.0 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %37.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %68.3 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %45.1 | Eksik |
| 3 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %24.3 | Eksik |
| 4 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %21.1 | Eksik |
| 5 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %18.0 | Eksik |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %17.1 | Tutmadı |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %15.3 | Eksik |
| 8 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %15.3 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %15.2 | Eksik |
| 10 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %14.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %8.3 | Eksik |
| 2 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %8.1 | Eksik |
| 3 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %8.0 | Tutmadı |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.0 | Eksik |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.8 | Eksik |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %7.7 | Eksik |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %7.5 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %6.6 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.2 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.7 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %36.7 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %35.3 | Eksik |
| 3 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %33.6 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %31.9 | Tutmadı |
| 6 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %30.5 | Eksik |
| 7 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %19.5 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %18.1 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %18.1 | Eksik |
| 10 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %18.0 | Eksik |

</details>

<details><summary>İY 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %77.6 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %71.8 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %65.4 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %54.0 | Eksik |
| 5 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %47.0 | Eksik |
| 6 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %46.8 | Eksik |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %32.4 | Eksik |
| 8 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %30.9 | Eksik |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %30.8 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %30.2 | Eksik |

</details>

<details><summary>İY X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %51.1 | Eksik |
| 2 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %49.7 | Eksik |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %49.0 | Eksik |
| 4 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %48.6 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %48.4 | Eksik |
| 6 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %48.4 | Eksik |
| 7 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %48.1 | Eksik |
| 8 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %47.6 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %46.2 | Eksik |
| 10 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %45.8 | Eksik |

</details>

<details><summary>İY 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %77.3 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %48.1 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %47.8 | Eksik |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %40.1 | Eksik |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %39.1 | Eksik |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.9 | Eksik |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %37.8 | Eksik |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %36.2 | Tuttu |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %35.2 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %31.9 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %53.5 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %43.7 | Eksik |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %38.9 | Eksik |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.8 | Eksik |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %37.8 | Eksik |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %37.8 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %37.7 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %33.2 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.1 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %30.5 | Eksik |

</details>

<details><summary>İY KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %24.4 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %22.9 | Eksik |
| 3 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %22.8 | Eksik |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %22.7 | Eksik |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %22.6 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %22.4 | Eksik |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %22.1 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %20.2 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %18.5 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %17.3 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %8.1 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %7.2 | Eksik |
| 3 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %7.2 | Eksik |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %7.1 | Tutmadı |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.1 | Eksik |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %7.0 | Eksik |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %6.2 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.7 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %4.8 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.1 | Eksik |

</details>

<details><summary>5.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %20.0 | Tutmadı |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %11.3 | Eksik |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %8.1 | Eksik |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.1 | Eksik |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %7.5 | Eksik |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %7.5 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %7.5 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.1 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.2 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %4.0 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %40.9 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %24.1 | Eksik |
| 3 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %12.2 | Eksik |
| 4 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %10.4 | Eksik |
| 5 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %9.6 | Eksik |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %9.1 | Tutmadı |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %8.4 | Eksik |
| 8 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.3 | Eksik |
| 9 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.8 | Eksik |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %7.5 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %12.9 | Eksik |
| 2 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %12.8 | Tutmadı |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %12.8 | Eksik |
| 4 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %12.7 | Eksik |
| 5 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %12.7 | Eksik |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %12.6 | Eksik |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %12.0 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %11.4 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %10.7 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %10.6 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %18.4 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %17.7 | Eksik |
| 3 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %16.8 | Eksik |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %15.9 | Tutmadı |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %15.5 | Eksik |
| 6 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %15.2 | Eksik |
| 7 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %9.2 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %9.0 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %8.7 | Eksik |
| 10 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %8.4 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %75.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %69.3 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %62.3 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %49.3 | Eksik |
| 5 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %40.9 | Eksik |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %40.4 | Eksik |
| 7 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %24.3 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %24.0 | Eksik |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %23.3 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %22.0 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %6.3 | Eksik |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %6.3 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.1 | Eksik |
| 4 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %6.0 | Eksik |
| 5 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %6.0 | Eksik |
| 6 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %5.9 | Eksik |
| 7 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.9 | Eksik |
| 8 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %5.8 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %5.8 | Eksik |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %4.2 | Eksik |
| 2 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %3.9 | Eksik |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %3.8 | Eksik |
| 4 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %3.8 | Eksik |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %3.7 | Eksik |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %3.6 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %3.5 | Eksik |
| 8 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %3.5 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %3.2 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %2.4 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %20.0 | Eksik |
| 2 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %19.3 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %18.2 | Tutmadı |
| 4 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %17.6 | Eksik |
| 5 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %16.8 | Eksik |
| 6 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %15.6 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %15.3 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %14.2 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %13.8 | Eksik |
| 10 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %13.1 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %24.4 | Eksik |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %22.8 | Eksik |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %22.6 | Eksik |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %22.5 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %21.7 | Eksik |
| 6 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %21.6 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %21.3 | Eksik |
| 8 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %21.0 | Eksik |
| 9 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %20.2 | Eksik |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %20.0 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %21.7 | Eksik |
| 2 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %20.9 | Eksik |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %19.3 | Eksik |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %18.0 | Eksik |
| 5 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %17.8 | Eksik |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %17.4 | Eksik |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %16.9 | Eksik |
| 8 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %16.6 | Eksik |
| 9 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %16.1 | Tutmadı |
| 10 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %15.5 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %4.2 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %4.2 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %4.0 | Tutmadı |
| 4 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %3.9 | Eksik |
| 5 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %3.8 | Eksik |
| 6 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %3.7 | Eksik |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %2.8 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %2.5 | Eksik |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %2.4 | Eksik |
| 10 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %2.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %6.1 | Eksik |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %6.1 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %5.8 | Eksik |
| 4 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.8 | Eksik |
| 5 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %5.7 | Eksik |
| 6 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %5.6 | Eksik |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %5.6 | Eksik |
| 8 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.6 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %5.6 | Eksik |
| 10 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %5.5 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %75.7 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %43.3 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %42.6 | Eksik |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %32.9 | Eksik |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %31.5 | Eksik |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %30.2 | Eksik |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %28.5 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %27.2 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %25.3 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-23

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %87.9 | %42.4 | 0.0788 |
| MS 1 | 3 | 12 | 36 | 0 | 32 / 36 | %88.9 | %74.7 – %95.6 | %83.9 | %42.4 | 0.1014 |
| MS 1 | 5 | 12 | 60 | 0 | 48 / 60 | %80.0 | %68.2 – %88.2 | %79.9 | %42.4 | 0.1452 |
| MS 1 | 10 | 12 | 120 | 2 | 86 / 118 | %72.9 | %64.2 – %80.1 | %72.5 | %42.4 | 0.1694 |
| MS X | 1 | 12 | 12 | 2 | 5 / 10 | %50.0 | %23.7 – %76.3 | %33.3 | %25.0 | 0.2848 |
| MS X | 3 | 12 | 36 | 3 | 14 / 33 | %42.4 | %27.2 – %59.2 | %31.6 | %25.0 | 0.2578 |
| MS X | 5 | 12 | 60 | 6 | 24 / 54 | %44.4 | %32.0 – %57.6 | %30.6 | %25.0 | 0.2659 |
| MS X | 10 | 12 | 120 | 7 | 44 / 113 | %38.9 | %30.5 – %48.2 | %29.1 | %25.0 | 0.2463 |
| MS 2 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %84.2 | %32.5 | 0.0594 |
| MS 2 | 3 | 12 | 36 | 0 | 30 / 36 | %83.3 | %68.1 – %92.1 | %77.7 | %32.5 | 0.1273 |
| MS 2 | 5 | 12 | 60 | 3 | 42 / 57 | %73.7 | %61.0 – %83.4 | %72.1 | %32.5 | 0.1492 |
| MS 2 | 10 | 12 | 120 | 5 | 66 / 115 | %57.4 | %48.3 – %66.0 | %61.6 | %32.5 | 0.1969 |
| 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %80.9 | %54.4 | 0.1902 |
| 2.5 Üst | 3 | 12 | 36 | 1 | 24 / 35 | %68.6 | %52.0 – %81.4 | %76.9 | %54.4 | 0.2150 |
| 2.5 Üst | 5 | 12 | 60 | 2 | 39 / 58 | %67.2 | %54.4 – %77.9 | %74.3 | %54.4 | 0.2226 |
| 2.5 Üst | 10 | 12 | 120 | 5 | 76 / 115 | %66.1 | %57.0 – %74.1 | %70.2 | %54.4 | 0.2236 |
| KG Var | 1 | 12 | 12 | 2 | 5 / 10 | %50.0 | %23.7 – %76.3 | %69.5 | %54.0 | 0.2949 |
| KG Var | 3 | 12 | 36 | 4 | 22 / 32 | %68.8 | %51.4 – %82.0 | %67.0 | %54.0 | 0.2231 |
| KG Var | 5 | 12 | 60 | 4 | 31 / 56 | %55.4 | %42.4 – %67.6 | %65.6 | %54.0 | 0.2570 |
| KG Var | 10 | 12 | 120 | 7 | 73 / 113 | %64.6 | %55.4 – %72.8 | %63.0 | %54.0 | 0.2359 |
| 2.5 Üst & KG Var | 1 | 12 | 12 | 2 | 6 / 10 | %60.0 | %31.3 – %83.2 | %61.4 | %40.6 | 0.2595 |
| 2.5 Üst & KG Var | 3 | 12 | 36 | 3 | 17 / 33 | %51.5 | %35.2 – %67.5 | %58.7 | %40.6 | 0.2636 |
| 2.5 Üst & KG Var | 5 | 12 | 60 | 4 | 27 / 56 | %48.2 | %35.7 – %61.0 | %56.9 | %40.6 | 0.2616 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 6 | 59 / 114 | %51.8 | %42.7 – %60.7 | %53.8 | %40.6 | 0.2589 |
| MS 1 & 2.5 Üst | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %69.4 | %24.7 | 0.2297 |
| MS 1 & 2.5 Üst | 3 | 12 | 36 | 0 | 20 / 36 | %55.6 | %39.6 – %70.5 | %62.3 | %24.7 | 0.2423 |
| MS 1 & 2.5 Üst | 5 | 12 | 60 | 0 | 31 / 60 | %51.7 | %39.3 – %63.8 | %57.3 | %24.7 | 0.2336 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 4 | 51 / 116 | %44.0 | %35.3 – %53.0 | %49.7 | %24.7 | 0.2185 |
| MS X & 2.5 Üst | 1 | 12 | 12 | 2 | 4 / 10 | %40.0 | %16.8 – %68.7 | %11.0 | %7.9 | 0.3260 |
| MS X & 2.5 Üst | 3 | 12 | 36 | 4 | 6 / 32 | %18.8 | %8.9 – %35.3 | %10.1 | %7.9 | 0.1593 |
| MS X & 2.5 Üst | 5 | 12 | 60 | 4 | 10 / 56 | %17.9 | %10.0 – %29.8 | %9.7 | %7.9 | 0.1516 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 8 | 15 / 112 | %13.4 | %8.3 – %20.9 | %8.8 | %7.9 | 0.1162 |
| MS 2 & 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %63.3 | %21.8 | 0.1631 |
| MS 2 & 2.5 Üst | 3 | 12 | 36 | 0 | 21 / 36 | %58.3 | %42.2 – %72.9 | %52.9 | %21.8 | 0.1890 |
| MS 2 & 2.5 Üst | 5 | 12 | 60 | 1 | 33 / 59 | %55.9 | %43.3 – %67.8 | %47.3 | %21.8 | 0.2104 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 5 | 51 / 115 | %44.3 | %35.6 – %53.5 | %38.9 | %21.8 | 0.2064 |
| İY 1 | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %69.3 | %37.7 | 0.1897 |
| İY 1 | 3 | 12 | 36 | 0 | 25 / 36 | %69.4 | %53.1 – %82.0 | %64.4 | %37.7 | 0.2243 |
| İY 1 | 5 | 12 | 60 | 0 | 39 / 60 | %65.0 | %52.4 – %75.8 | %60.7 | %37.7 | 0.2326 |
| İY 1 | 10 | 12 | 120 | 2 | 70 / 118 | %59.3 | %50.3 – %67.8 | %54.8 | %37.7 | 0.2336 |
| İY X | 1 | 12 | 12 | 1 | 5 / 11 | %45.5 | %21.3 – %72.0 | %49.2 | %33.8 | 0.2318 |
| İY X | 3 | 12 | 36 | 3 | 17 / 33 | %51.5 | %35.2 – %67.5 | %47.4 | %33.8 | 0.2376 |
| İY X | 5 | 12 | 60 | 9 | 24 / 51 | %47.1 | %34.1 – %60.5 | %46.5 | %33.8 | 0.2397 |
| İY X | 10 | 12 | 120 | 12 | 47 / 108 | %43.5 | %34.5 – %52.9 | %44.5 | %33.8 | 0.2355 |
| İY 2 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %65.7 | %28.5 | 0.1250 |
| İY 2 | 3 | 12 | 36 | 0 | 25 / 36 | %69.4 | %53.1 – %82.0 | %58.4 | %28.5 | 0.1964 |
| İY 2 | 5 | 12 | 60 | 4 | 33 / 56 | %58.9 | %45.9 – %70.8 | %53.7 | %28.5 | 0.2079 |
| İY 2 | 10 | 12 | 120 | 7 | 55 / 113 | %48.7 | %39.7 – %57.8 | %45.9 | %28.5 | 0.2186 |
| İY 1.5 Üst | 1 | 12 | 12 | 0 | 6 / 12 | %50.0 | %25.4 – %74.6 | %58.0 | %34.4 | 0.2628 |
| İY 1.5 Üst | 3 | 12 | 36 | 0 | 16 / 36 | %44.4 | %29.5 – %60.4 | %53.9 | %34.4 | 0.2437 |
| İY 1.5 Üst | 5 | 12 | 60 | 2 | 24 / 58 | %41.4 | %29.6 – %54.2 | %51.9 | %34.4 | 0.2492 |
| İY 1.5 Üst | 10 | 12 | 120 | 6 | 44 / 114 | %38.6 | %30.2 – %47.8 | %48.4 | %34.4 | 0.2391 |
| İY KG Var | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %30.9 | %16.9 | 0.1749 |
| İY KG Var | 3 | 12 | 36 | 4 | 8 / 32 | %25.0 | %13.3 – %42.1 | %29.3 | %16.9 | 0.1915 |
| İY KG Var | 5 | 12 | 60 | 5 | 12 / 55 | %21.8 | %12.9 – %34.4 | %28.4 | %16.9 | 0.1729 |
| İY KG Var | 10 | 12 | 120 | 7 | 25 / 113 | %22.1 | %15.5 – %30.6 | %26.4 | %16.9 | 0.1724 |
| İki Yarıda KG Var | 1 | 12 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %13.0 | %5.3 | 0.0873 |
| İki Yarıda KG Var | 3 | 12 | 36 | 4 | 5 / 32 | %15.6 | %6.9 – %31.8 | %11.7 | %5.3 | 0.1375 |
| İki Yarıda KG Var | 5 | 12 | 60 | 5 | 6 / 55 | %10.9 | %5.1 – %21.8 | %11.0 | %5.3 | 0.0993 |
| İki Yarıda KG Var | 10 | 12 | 120 | 7 | 9 / 113 | %8.0 | %4.2 – %14.4 | %9.6 | %5.3 | 0.0749 |
| 5.5 Üst | 1 | 12 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %26.1 | %8.6 | 0.2455 |
| 5.5 Üst | 3 | 12 | 36 | 1 | 8 / 35 | %22.9 | %12.1 – %39.0 | %21.8 | %8.6 | 0.1695 |
| 5.5 Üst | 5 | 12 | 60 | 2 | 12 / 58 | %20.7 | %12.3 – %32.8 | %19.4 | %8.6 | 0.1590 |
| 5.5 Üst | 10 | 12 | 120 | 5 | 20 / 115 | %17.4 | %11.5 – %25.3 | %16.1 | %8.6 | 0.1424 |
| İY 1 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %40.5 | %11.5 | 0.2277 |
| İY 1 & İY 1.5 Üst | 3 | 4 | 12 | 0 | 2 / 12 | %16.7 | %4.7 – %44.8 | %34.2 | %11.5 | 0.1432 |
| İY 1 & İY 1.5 Üst | 5 | 4 | 20 | 1 | 3 / 19 | %15.8 | %5.5 – %37.6 | %30.7 | %11.5 | 0.1342 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 4 | 6 / 36 | %16.7 | %7.9 – %31.9 | %24.7 | %11.5 | 0.1343 |
| İY X & İY 1.5 Üst | 1 | 4 | 4 | 0 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.4 | %6.9 | 0.0207 |
| İY X & İY 1.5 Üst | 3 | 4 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %13.6 | %6.9 | 0.0946 |
| İY X & İY 1.5 Üst | 5 | 4 | 20 | 3 | 1 / 17 | %5.9 | %1.0 – %27.0 | %13.4 | %6.9 | 0.0629 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 4 | 3 / 36 | %8.3 | %2.9 – %21.8 | %12.7 | %6.9 | 0.0793 |
| İY 2 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %30.7 | %12.6 | 0.2887 |
| İY 2 & İY 1.5 Üst | 3 | 4 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %21.9 | %12.6 | 0.2119 |
| İY 2 & İY 1.5 Üst | 5 | 4 | 20 | 0 | 5 / 20 | %25.0 | %11.2 – %46.9 | %18.4 | %12.6 | 0.1675 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 5 | 9 / 35 | %25.7 | %14.2 – %42.1 | %14.5 | %12.6 | 0.1877 |
| İY/MS 1/1 | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %66.8 | %27.7 | 0.1941 |
| İY/MS 1/1 | 3 | 12 | 36 | 0 | 24 / 36 | %66.7 | %50.3 – %79.8 | %61.5 | %27.7 | 0.2371 |
| İY/MS 1/1 | 5 | 12 | 60 | 0 | 37 / 60 | %61.7 | %49.0 – %72.9 | %57.1 | %27.7 | 0.2420 |
| İY/MS 1/1 | 10 | 12 | 120 | 1 | 61 / 119 | %51.3 | %42.4 – %60.1 | %49.8 | %27.7 | 0.2332 |
| İY/MS 1/0 | 1 | 12 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %6.3 | %6.3 | 0.1627 |
| İY/MS 1/0 | 3 | 12 | 36 | 5 | 3 / 31 | %9.7 | %3.3 – %24.9 | %6.2 | %6.3 | 0.0885 |
| İY/MS 1/0 | 5 | 12 | 60 | 6 | 6 / 54 | %11.1 | %5.2 – %22.2 | %6.1 | %6.3 | 0.1015 |
| İY/MS 1/0 | 10 | 12 | 120 | 12 | 10 / 108 | %9.3 | %5.1 – %16.2 | %6.0 | %6.3 | 0.0852 |
| İY/MS 1/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.7 | 0.1827 |
| İY/MS 1/2 | 3 | 12 | 36 | 5 | 2 / 31 | %6.5 | %1.8 – %20.7 | %4.4 | %3.7 | 0.0602 |
| İY/MS 1/2 | 5 | 12 | 60 | 5 | 3 / 55 | %5.5 | %1.9 – %14.9 | %4.2 | %3.7 | 0.0513 |
| İY/MS 1/2 | 10 | 12 | 120 | 8 | 4 / 112 | %3.6 | %1.4 – %8.8 | %3.9 | %3.7 | 0.0341 |
| İY/MS 0/1 | 1 | 12 | 12 | 1 | 3 / 11 | %27.3 | %9.7 – %56.6 | %21.6 | %12.0 | 0.2041 |
| İY/MS 0/1 | 3 | 12 | 36 | 2 | 9 / 34 | %26.5 | %14.6 – %43.1 | %20.9 | %12.0 | 0.1982 |
| İY/MS 0/1 | 5 | 12 | 60 | 3 | 11 / 57 | %19.3 | %11.1 – %31.3 | %20.4 | %12.0 | 0.1543 |
| İY/MS 0/1 | 10 | 12 | 120 | 5 | 21 / 115 | %18.3 | %12.3 – %26.3 | %19.4 | %12.0 | 0.1478 |
| İY/MS 0/0 | 1 | 12 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %22.3 | %12.4 | 0.1425 |
| İY/MS 0/0 | 3 | 12 | 36 | 2 | 8 / 34 | %23.5 | %12.4 – %40.0 | %20.6 | %12.4 | 0.1776 |
| İY/MS 0/0 | 5 | 12 | 60 | 7 | 12 / 53 | %22.6 | %13.5 – %35.5 | %19.7 | %12.4 | 0.1738 |
| İY/MS 0/0 | 10 | 12 | 120 | 12 | 19 / 108 | %17.6 | %11.6 – %25.8 | %18.1 | %12.4 | 0.1407 |
| İY/MS 0/2 | 1 | 12 | 12 | 0 | 2 / 12 | %16.7 | %4.7 – %44.8 | %22.0 | %9.4 | 0.1440 |
| İY/MS 0/2 | 3 | 12 | 36 | 1 | 9 / 35 | %25.7 | %14.2 – %42.1 | %20.8 | %9.4 | 0.1980 |
| İY/MS 0/2 | 5 | 12 | 60 | 4 | 12 / 56 | %21.4 | %12.7 – %33.8 | %19.9 | %9.4 | 0.1697 |
| İY/MS 0/2 | 10 | 12 | 120 | 10 | 18 / 110 | %16.4 | %10.6 – %24.4 | %18.2 | %9.4 | 0.1347 |
| İY/MS 2/1 | 1 | 12 | 12 | 0 | 0 / 12 | %0.0 | %0.0 – %24.3 | %4.6 | %3.0 | 0.0022 |
| İY/MS 2/1 | 3 | 12 | 36 | 0 | 1 / 36 | %2.8 | %0.5 – %14.2 | %4.5 | %3.0 | 0.0276 |
| İY/MS 2/1 | 5 | 12 | 60 | 2 | 3 / 58 | %5.2 | %1.8 – %14.1 | %4.4 | %3.0 | 0.0494 |
| İY/MS 2/1 | 10 | 12 | 120 | 6 | 4 / 114 | %3.5 | %1.4 – %8.7 | %4.1 | %3.0 | 0.0340 |
| İY/MS 2/0 | 1 | 12 | 12 | 1 | 1 / 11 | %9.1 | %1.6 – %37.7 | %6.1 | %6.1 | 0.0832 |
| İY/MS 2/0 | 3 | 12 | 36 | 4 | 3 / 32 | %9.4 | %3.2 – %24.2 | %6.0 | %6.1 | 0.0858 |
| İY/MS 2/0 | 5 | 12 | 60 | 6 | 6 / 54 | %11.1 | %5.2 – %22.2 | %5.9 | %6.1 | 0.1011 |
| İY/MS 2/0 | 10 | 12 | 120 | 12 | 8 / 108 | %7.4 | %3.8 – %13.9 | %5.8 | %6.1 | 0.0687 |
| İY/MS 2/2 | 1 | 12 | 12 | 0 | 10 / 12 | %83.3 | %55.2 – %95.3 | %62.8 | %19.4 | 0.1483 |
| İY/MS 2/2 | 3 | 12 | 36 | 0 | 22 / 36 | %61.1 | %44.9 – %75.2 | %54.6 | %19.4 | 0.2086 |
| İY/MS 2/2 | 5 | 12 | 60 | 4 | 28 / 56 | %50.0 | %37.3 – %62.7 | %49.1 | %19.4 | 0.2032 |
| İY/MS 2/2 | 10 | 12 | 120 | 8 | 44 / 112 | %39.3 | %30.7 – %48.5 | %40.2 | %19.4 | 0.2020 |

### 2026-12-23 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %87.5 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %87.3 | Tuttu |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %85.5 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %80.5 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %78.0 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %77.4 | Tuttu |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %74.6 | Tuttu |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %72.3 | Eksik |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %68.8 | Tutmadı |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %65.3 | Tutmadı |

</details>

<details><summary>MS X • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %31.0 | Tutmadı |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Tutmadı |
| 3 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %27.7 | Tutmadı |
| 4 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %27.1 | Tutmadı |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %26.8 | Tuttu |
| 6 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %26.8 | Tutmadı |
| 7 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %26.7 | Tutmadı |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %26.3 | Tuttu |
| 9 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %26.0 | Tutmadı |
| 10 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %25.6 | Tuttu |

</details>

<details><summary>MS 2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %62.3 | Tutmadı |
| 2 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %61.3 | Tutmadı |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %50.8 | Tuttu |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %45.6 | Tutmadı |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %42.7 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %25.8 | Tutmadı |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %23.2 | Tuttu |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %22.7 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %21.1 | Tutmadı |

</details>

<details><summary>2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %82.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %75.6 | Tutmadı |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %70.0 | Tuttu |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %64.2 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %58.5 | Tuttu |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %58.3 | Tuttu |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %55.5 | Tuttu |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %52.0 | Tuttu |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %51.0 | Tutmadı |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %50.9 | Tutmadı |

</details>

<details><summary>KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %64.6 | Tuttu |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %55.7 | Tuttu |
| 3 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %55.0 | Tutmadı |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %53.2 | Tuttu |
| 5 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %53.0 | Tutmadı |
| 6 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %52.9 | Tuttu |
| 7 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %52.3 | Tutmadı |
| 8 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %51.9 | Tutmadı |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %51.8 | Tutmadı |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %51.2 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %57.0 | Tuttu |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %51.6 | Tutmadı |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %43.3 | Tuttu |
| 4 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %43.0 | Tutmadı |
| 5 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %42.8 | Tuttu |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %42.1 | Tuttu |
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %42.1 | Tuttu |
| 8 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %40.6 | Tutmadı |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %40.2 | Tutmadı |
| 10 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %40.0 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %75.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %70.2 | Tutmadı |
| 3 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %55.3 | Tuttu |
| 4 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %51.8 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %46.0 | Tutmadı |
| 6 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %44.4 | Tutmadı |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %39.9 | Tutmadı |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %39.0 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %34.9 | Tutmadı |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %33.6 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %8.3 | Tuttu |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.3 | Tuttu |
| 3 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %6.6 | Tutmadı |
| 4 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.6 | Tutmadı |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %6.6 | Tutmadı |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %6.4 | Tutmadı |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %6.1 | Tutmadı |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %6.0 | Tutmadı |
| 9 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.6 | Tutmadı |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %5.3 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.2 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %31.0 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %16.2 | Tutmadı |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %15.2 | Tutmadı |
| 5 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %12.6 | Tutmadı |
| 6 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %12.6 | Tutmadı |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %10.7 | Tutmadı |
| 8 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.6 | Tutmadı |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %10.1 | Tutmadı |
| 10 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %9.5 | Tuttu |

</details>

<details><summary>İY 1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %69.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %68.0 | Tutmadı |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %66.9 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %61.7 | Tuttu |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %57.5 | Tutmadı |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %57.3 | Tuttu |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %53.3 | Tuttu |
| 8 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %50.7 | Tutmadı |
| 9 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %50.6 | Eksik |
| 10 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %45.8 | Tutmadı |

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
| 7 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %42.5 | Tuttu |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %42.4 | Tutmadı |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %41.8 | Tutmadı |
| 10 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %41.6 | Tuttu |

</details>

<details><summary>İY 2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %45.7 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %41.8 | Tutmadı |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %36.7 | Tutmadı |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %34.0 | Tutmadı |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %33.1 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %24.5 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %22.5 | Tutmadı |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %20.5 | Tuttu |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %20.4 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %18.8 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %60.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %53.1 | Tutmadı |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.5 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %43.6 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %39.5 | Tuttu |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %39.4 | Tutmadı |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %37.0 | Eksik |
| 8 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %34.8 | Tutmadı |
| 9 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %34.6 | Tuttu |
| 10 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %33.9 | Tutmadı |

</details>

<details><summary>İY KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %27.6 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %25.1 | Tutmadı |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %20.5 | Tuttu |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.0 | Eksik |
| 5 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.8 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.7 | Tuttu |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %19.7 | Tutmadı |
| 8 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %19.4 | Tutmadı |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %19.0 | Tutmadı |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %18.8 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %10.3 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %7.9 | Tutmadı |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.8 | Tuttu |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %5.4 | Eksik |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %5.1 | Tutmadı |
| 6 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.1 | Tutmadı |
| 7 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %5.0 | Tutmadı |
| 8 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %4.9 | Tutmadı |
| 9 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %4.9 | Tutmadı |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %4.8 | Tutmadı |

</details>

<details><summary>5.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %28.1 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.9 | Tutmadı |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %14.6 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %11.2 | Tutmadı |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %8.3 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %8.1 | Tuttu |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %7.0 | Tutmadı |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.8 | Tutmadı |
| 9 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.4 | Tutmadı |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %5.4 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %47.4 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %42.5 | Tutmadı |
| 3 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %30.7 | Tutmadı |
| 4 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %28.7 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %24.7 | Tutmadı |
| 6 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %23.9 | Tutmadı |
| 7 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %20.8 | Eksik |
| 8 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.6 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %17.7 | Tutmadı |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %17.5 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %13.8 | Tutmadı |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %12.0 | Tuttu |
| 3 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %11.5 | Tutmadı |
| 4 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %11.3 | Tutmadı |
| 5 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %11.2 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %11.1 | Tutmadı |
| 7 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %11.1 | Tutmadı |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %11.0 | Tutmadı |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %10.6 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.4 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %24.9 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %15.3 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %7.8 | Tutmadı |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.7 | Tutmadı |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %6.4 | Tutmadı |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %6.3 | Tutmadı |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.8 | Tutmadı |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %5.3 | Tutmadı |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %5.2 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %66.5 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %65.5 | Tutmadı |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %63.9 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %57.8 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %53.7 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %53.5 | Tutmadı |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %49.5 | Tuttu |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %46.8 | Eksik |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %45.4 | Tutmadı |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %40.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.0 | Tutmadı |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.9 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %5.7 | Tutmadı |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.7 | Tutmadı |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %5.5 | Tuttu |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %5.5 | Tutmadı |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.5 | Tutmadı |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %5.4 | Tutmadı |
| 9 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %5.4 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.3 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %4.8 | Tutmadı |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %3.4 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %3.2 | Tutmadı |
| 4 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %3.1 | Tutmadı |
| 5 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %2.7 | Tutmadı |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %2.1 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %2.1 | Tutmadı |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %1.8 | Tutmadı |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %1.8 | Tutmadı |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %1.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %22.8 | Eksik |
| 2 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %22.1 | Tutmadı |
| 3 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %22.1 | Tutmadı |
| 4 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %21.9 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %21.1 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %20.1 | Tutmadı |
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.6 | Tutmadı |
| 8 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %19.0 | Tutmadı |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %18.9 | Eksik |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %18.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %20.5 | Tutmadı |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %18.6 | Tutmadı |
| 3 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %17.4 | Tuttu |
| 4 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %17.3 | Tutmadı |
| 5 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %16.5 | Eksik |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %16.2 | Tutmadı |
| 7 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %16.2 | Tutmadı |
| 8 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %16.1 | Tuttu |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %15.9 | Tutmadı |
| 10 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %15.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %22.6 | Tutmadı |
| 2 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %17.8 | Tuttu |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %17.5 | Tutmadı |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %16.1 | Tutmadı |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %14.5 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %11.9 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %9.8 | Tutmadı |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %9.3 | Tutmadı |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %9.0 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %8.7 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %4.6 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %4.2 | Tutmadı |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %3.9 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %3.8 | Tuttu |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %3.7 | Tutmadı |
| 6 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %3.6 | Tutmadı |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %3.6 | Eksik |
| 8 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %3.6 | Tutmadı |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %3.3 | Tutmadı |
| 10 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %3.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %5.8 | Tutmadı |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.6 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %5.5 | Tutmadı |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.5 | Tutmadı |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %5.3 | Tutmadı |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %5.3 | Tutmadı |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.2 | Tutmadı |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %5.2 | Tutmadı |
| 9 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %5.1 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %39.0 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %37.0 | Tutmadı |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %29.9 | Tutmadı |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %26.4 | Tutmadı |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %24.8 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %16.3 | Tutmadı |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %13.8 | Tutmadı |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %12.1 | Tuttu |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %12.0 | Tutmadı |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.9 | Tutmadı |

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
