# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-23

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 11 | 11 | 3 | 6 / 8 | %75.0 | %40.9 – %92.9 | %90.1 | %43.2 | 0.2042 |
| MS 1 | 3 | 11 | 33 | 3 | 26 / 30 | %86.7 | %70.3 – %94.7 | %85.4 | %43.2 | 0.1152 |
| MS 1 | 5 | 11 | 55 | 4 | 42 / 51 | %82.4 | %69.7 – %90.4 | %81.6 | %43.2 | 0.1397 |
| MS 1 | 10 | 11 | 110 | 10 | 76 / 100 | %76.0 | %66.8 – %83.3 | %75.2 | %43.2 | 0.1640 |
| MS X | 1 | 11 | 11 | 3 | 4 / 8 | %50.0 | %21.5 – %78.5 | %34.2 | %24.1 | 0.2710 |
| MS X | 3 | 11 | 33 | 4 | 12 / 29 | %41.4 | %25.5 – %59.3 | %32.8 | %24.1 | 0.2492 |
| MS X | 5 | 11 | 55 | 7 | 14 / 48 | %29.2 | %18.2 – %43.2 | %32.3 | %24.1 | 0.2045 |
| MS X | 10 | 11 | 110 | 14 | 28 / 96 | %29.2 | %21.0 – %38.9 | %30.8 | %24.1 | 0.2052 |
| MS 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.7 | 0.0151 |
| MS 2 | 3 | 11 | 33 | 0 | 29 / 33 | %87.9 | %72.7 – %95.2 | %82.3 | %32.7 | 0.1030 |
| MS 2 | 5 | 11 | 55 | 0 | 43 / 55 | %78.2 | %65.6 – %87.1 | %77.0 | %32.7 | 0.1458 |
| MS 2 | 10 | 11 | 110 | 6 | 68 / 104 | %65.4 | %55.8 – %73.8 | %67.7 | %32.7 | 0.1885 |
| 2.5 Üst | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %79.4 | %54.1 | 0.2119 |
| 2.5 Üst | 3 | 11 | 33 | 0 | 23 / 33 | %69.7 | %52.7 – %82.6 | %76.3 | %54.1 | 0.2088 |
| 2.5 Üst | 5 | 11 | 55 | 0 | 39 / 55 | %70.9 | %57.9 – %81.2 | %74.0 | %54.1 | 0.2110 |
| 2.5 Üst | 10 | 11 | 110 | 4 | 69 / 106 | %65.1 | %55.6 – %73.5 | %70.0 | %54.1 | 0.2192 |
| KG Var | 1 | 11 | 11 | 0 | 7 / 11 | %63.6 | %35.4 – %84.8 | %67.5 | %55.4 | 0.2455 |
| KG Var | 3 | 11 | 33 | 2 | 19 / 31 | %61.3 | %43.8 – %76.3 | %66.5 | %55.4 | 0.2452 |
| KG Var | 5 | 11 | 55 | 2 | 32 / 53 | %60.4 | %46.9 – %72.4 | %65.5 | %55.4 | 0.2475 |
| KG Var | 10 | 11 | 110 | 11 | 59 / 99 | %59.6 | %49.7 – %68.7 | %63.1 | %55.4 | 0.2409 |
| 2.5 Üst & KG Var | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %58.6 | %43.1 | 0.2403 |
| 2.5 Üst & KG Var | 3 | 11 | 33 | 1 | 19 / 32 | %59.4 | %42.3 – %74.5 | %57.5 | %43.1 | 0.2557 |
| 2.5 Üst & KG Var | 5 | 11 | 55 | 3 | 30 / 52 | %57.7 | %44.2 – %70.1 | %56.4 | %43.1 | 0.2455 |
| 2.5 Üst & KG Var | 10 | 11 | 110 | 8 | 53 / 102 | %52.0 | %42.4 – %61.4 | %53.5 | %43.1 | 0.2523 |
| MS 1 & 2.5 Üst | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %26.2 | 0.2159 |
| MS 1 & 2.5 Üst | 3 | 11 | 33 | 0 | 19 / 33 | %57.6 | %40.8 – %72.8 | %62.5 | %26.2 | 0.2405 |
| MS 1 & 2.5 Üst | 5 | 11 | 55 | 1 | 29 / 54 | %53.7 | %40.6 – %66.3 | %58.8 | %26.2 | 0.2394 |
| MS 1 & 2.5 Üst | 10 | 11 | 110 | 4 | 48 / 106 | %45.3 | %36.1 – %54.8 | %51.8 | %26.2 | 0.2314 |
| MS X & 2.5 Üst | 1 | 11 | 11 | 0 | 1 / 11 | %9.1 | %1.6 – %37.7 | %10.3 | %7.9 | 0.0810 |
| MS X & 2.5 Üst | 3 | 11 | 33 | 2 | 1 / 31 | %3.2 | %0.6 – %16.2 | %10.0 | %7.9 | 0.0351 |
| MS X & 2.5 Üst | 5 | 11 | 55 | 2 | 6 / 53 | %11.3 | %5.3 – %22.6 | %9.7 | %7.9 | 0.0990 |
| MS X & 2.5 Üst | 10 | 11 | 110 | 10 | 11 / 100 | %11.0 | %6.3 – %18.6 | %9.0 | %7.9 | 0.0979 |
| MS 2 & 2.5 Üst | 1 | 11 | 11 | 0 | 9 / 11 | %81.8 | %52.3 – %94.9 | %66.5 | %20.0 | 0.1651 |
| MS 2 & 2.5 Üst | 3 | 11 | 33 | 0 | 20 / 33 | %60.6 | %43.7 – %75.3 | %57.4 | %20.0 | 0.2149 |
| MS 2 & 2.5 Üst | 5 | 11 | 55 | 0 | 31 / 55 | %56.4 | %43.3 – %68.6 | %52.3 | %20.0 | 0.2292 |
| MS 2 & 2.5 Üst | 10 | 11 | 110 | 5 | 44 / 105 | %41.9 | %32.9 – %51.5 | %43.9 | %20.0 | 0.2156 |
| İY 1 | 1 | 11 | 11 | 3 | 5 / 8 | %62.5 | %30.6 – %86.3 | %71.6 | %35.1 | 0.2465 |
| İY 1 | 3 | 11 | 33 | 3 | 20 / 30 | %66.7 | %48.8 – %80.8 | %65.7 | %35.1 | 0.2365 |
| İY 1 | 5 | 11 | 55 | 5 | 35 / 50 | %70.0 | %56.2 – %80.9 | %62.4 | %35.1 | 0.2267 |
| İY 1 | 10 | 11 | 110 | 11 | 59 / 99 | %59.6 | %49.7 – %68.7 | %57.1 | %35.1 | 0.2305 |
| İY X | 1 | 11 | 11 | 0 | 7 / 11 | %63.6 | %35.4 – %84.8 | %49.9 | %36.4 | 0.2323 |
| İY X | 3 | 11 | 33 | 5 | 17 / 28 | %60.7 | %42.4 – %76.4 | %48.6 | %36.4 | 0.2449 |
| İY X | 5 | 11 | 55 | 9 | 24 / 46 | %52.2 | %38.1 – %65.9 | %47.7 | %36.4 | 0.2385 |
| İY X | 10 | 11 | 110 | 21 | 43 / 89 | %48.3 | %38.2 – %58.5 | %46.4 | %36.4 | 0.2435 |
| İY 2 | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %28.5 | 0.1955 |
| İY 2 | 3 | 11 | 33 | 0 | 22 / 33 | %66.7 | %49.6 – %80.2 | %62.3 | %28.5 | 0.2058 |
| İY 2 | 5 | 11 | 55 | 0 | 33 / 55 | %60.0 | %46.8 – %71.9 | %57.3 | %28.5 | 0.2145 |
| İY 2 | 10 | 11 | 110 | 6 | 55 / 104 | %52.9 | %43.4 – %62.2 | %50.1 | %28.5 | 0.2238 |
| İY 1.5 Üst | 1 | 11 | 11 | 0 | 6 / 11 | %54.5 | %28.0 – %78.7 | %56.8 | %36.8 | 0.2718 |
| İY 1.5 Üst | 3 | 11 | 33 | 1 | 15 / 32 | %46.9 | %30.9 – %63.6 | %53.6 | %36.8 | 0.2481 |
| İY 1.5 Üst | 5 | 11 | 55 | 2 | 22 / 53 | %41.5 | %29.3 – %54.9 | %51.5 | %36.8 | 0.2484 |
| İY 1.5 Üst | 10 | 11 | 110 | 6 | 44 / 104 | %42.3 | %33.3 – %51.9 | %48.2 | %36.8 | 0.2470 |
| İY KG Var | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %29.0 | %20.5 | 0.1365 |
| İY KG Var | 3 | 11 | 33 | 4 | 6 / 29 | %20.7 | %9.8 – %38.4 | %28.3 | %20.5 | 0.1814 |
| İY KG Var | 5 | 11 | 55 | 6 | 11 / 49 | %22.4 | %13.0 – %35.9 | %27.7 | %20.5 | 0.1802 |
| İY KG Var | 10 | 11 | 110 | 13 | 21 / 97 | %21.6 | %14.6 – %30.8 | %26.1 | %20.5 | 0.1748 |
| İki Yarıda KG Var | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %11.5 | %5.7 | 0.0140 |
| İki Yarıda KG Var | 3 | 11 | 33 | 4 | 2 / 29 | %6.9 | %1.9 – %22.0 | %11.0 | %5.7 | 0.0688 |
| İki Yarıda KG Var | 5 | 11 | 55 | 6 | 4 / 49 | %8.2 | %3.2 – %19.2 | %10.5 | %5.7 | 0.0759 |
| İki Yarıda KG Var | 10 | 11 | 110 | 13 | 6 / 97 | %6.2 | %2.9 – %12.8 | %9.4 | %5.7 | 0.0593 |
| 5.5 Üst | 1 | 11 | 11 | 0 | 2 / 11 | %18.2 | %5.1 – %47.7 | %24.8 | %8.3 | 0.1610 |
| 5.5 Üst | 3 | 11 | 33 | 0 | 9 / 33 | %27.3 | %15.1 – %44.2 | %21.4 | %8.3 | 0.2005 |
| 5.5 Üst | 5 | 11 | 55 | 0 | 10 / 55 | %18.2 | %10.2 – %30.3 | %19.3 | %8.3 | 0.1431 |
| 5.5 Üst | 10 | 11 | 110 | 4 | 18 / 106 | %17.0 | %11.0 – %25.3 | %16.1 | %8.3 | 0.1361 |
| İY 1 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 1 / 4 | %25.0 | %4.6 – %69.9 | %38.3 | %11.2 | 0.1678 |
| İY 1 & İY 1.5 Üst | 3 | 4 | 12 | 0 | 2 / 12 | %16.7 | %4.7 – %44.8 | %33.1 | %11.2 | 0.1496 |
| İY 1 & İY 1.5 Üst | 5 | 4 | 20 | 0 | 2 / 20 | %10.0 | %2.8 – %30.1 | %30.0 | %11.2 | 0.1171 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 4 | 6 / 36 | %16.7 | %7.9 – %31.9 | %26.1 | %11.2 | 0.1501 |
| İY X & İY 1.5 Üst | 1 | 4 | 4 | 0 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.2 | %8.9 | 0.0203 |
| İY X & İY 1.5 Üst | 3 | 4 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %14.0 | %8.9 | 0.0934 |
| İY X & İY 1.5 Üst | 5 | 4 | 20 | 2 | 1 / 18 | %5.6 | %1.0 – %25.8 | %13.8 | %8.9 | 0.0601 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 5 | 2 / 35 | %5.7 | %1.6 – %18.6 | %13.2 | %8.9 | 0.0604 |
| İY 2 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %38.0 | %11.2 | 0.2883 |
| İY 2 & İY 1.5 Üst | 3 | 4 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %29.9 | %11.2 | 0.2002 |
| İY 2 & İY 1.5 Üst | 5 | 4 | 20 | 0 | 7 / 20 | %35.0 | %18.1 – %56.7 | %26.2 | %11.2 | 0.2155 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 4 | 9 / 36 | %25.0 | %13.8 – %41.1 | %21.3 | %11.2 | 0.1708 |
| İY/MS 1/1 | 1 | 11 | 11 | 3 | 5 / 8 | %62.5 | %30.6 – %86.3 | %69.6 | %25.6 | 0.2436 |
| İY/MS 1/1 | 3 | 11 | 33 | 3 | 20 / 30 | %66.7 | %48.8 – %80.8 | %62.9 | %25.6 | 0.2398 |
| İY/MS 1/1 | 5 | 11 | 55 | 4 | 32 / 51 | %62.7 | %49.0 – %74.7 | %58.8 | %25.6 | 0.2410 |
| İY/MS 1/1 | 10 | 11 | 110 | 11 | 53 / 99 | %53.5 | %43.8 – %63.0 | %52.7 | %25.6 | 0.2367 |
| İY/MS 1/0 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %6.3 | %6.1 | 0.1007 |
| İY/MS 1/0 | 3 | 11 | 33 | 5 | 1 / 28 | %3.6 | %0.6 – %17.7 | %6.3 | %6.1 | 0.0350 |
| İY/MS 1/0 | 5 | 11 | 55 | 7 | 1 / 48 | %2.1 | %0.4 – %10.9 | %6.2 | %6.1 | 0.0220 |
| İY/MS 1/0 | 10 | 11 | 110 | 17 | 5 / 93 | %5.4 | %2.3 – %12.0 | %6.1 | %6.1 | 0.0509 |
| İY/MS 1/2 | 1 | 11 | 11 | 1 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.4 | 0.1846 |
| İY/MS 1/2 | 3 | 11 | 33 | 3 | 2 / 30 | %6.7 | %1.8 – %21.3 | %4.5 | %3.4 | 0.0628 |
| İY/MS 1/2 | 5 | 11 | 55 | 4 | 4 / 51 | %7.8 | %3.1 – %18.5 | %4.3 | %3.4 | 0.0735 |
| İY/MS 1/2 | 10 | 11 | 110 | 7 | 4 / 103 | %3.9 | %1.5 – %9.6 | %4.0 | %3.4 | 0.0371 |
| İY/MS 0/1 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %22.1 | %15.0 | 0.0490 |
| İY/MS 0/1 | 3 | 11 | 33 | 3 | 6 / 30 | %20.0 | %9.5 – %37.3 | %21.3 | %15.0 | 0.1624 |
| İY/MS 0/1 | 5 | 11 | 55 | 7 | 10 / 48 | %20.8 | %11.7 – %34.3 | %20.8 | %15.0 | 0.1662 |
| İY/MS 0/1 | 10 | 11 | 110 | 11 | 18 / 99 | %18.2 | %11.8 – %26.9 | %19.9 | %15.0 | 0.1497 |
| İY/MS 0/0 | 1 | 11 | 11 | 0 | 4 / 11 | %36.4 | %15.2 – %64.6 | %22.8 | %12.2 | 0.2397 |
| İY/MS 0/0 | 3 | 11 | 33 | 6 | 7 / 27 | %25.9 | %13.2 – %44.7 | %21.7 | %12.2 | 0.1888 |
| İY/MS 0/0 | 5 | 11 | 55 | 10 | 8 / 45 | %17.8 | %9.3 – %31.3 | %21.1 | %12.2 | 0.1431 |
| İY/MS 0/0 | 10 | 11 | 110 | 20 | 17 / 90 | %18.9 | %12.1 – %28.2 | %19.7 | %12.2 | 0.1517 |
| İY/MS 0/2 | 1 | 11 | 11 | 0 | 1 / 11 | %9.1 | %1.6 – %37.7 | %22.6 | %9.2 | 0.1006 |
| İY/MS 0/2 | 3 | 11 | 33 | 3 | 6 / 30 | %20.0 | %9.5 – %37.3 | %21.6 | %9.2 | 0.1609 |
| İY/MS 0/2 | 5 | 11 | 55 | 3 | 11 / 52 | %21.2 | %12.2 – %34.0 | %20.8 | %9.2 | 0.1681 |
| İY/MS 0/2 | 10 | 11 | 110 | 10 | 21 / 100 | %21.0 | %14.2 – %30.0 | %19.7 | %9.2 | 0.1661 |
| İY/MS 2/1 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %4.5 | %2.7 | 0.0020 |
| İY/MS 2/1 | 3 | 11 | 33 | 8 | 0 / 25 | %0.0 | %0.0 – %13.3 | %4.4 | %2.7 | 0.0020 |
| İY/MS 2/1 | 5 | 11 | 55 | 9 | 0 / 46 | %0.0 | %0.0 – %7.7 | %4.3 | %2.7 | 0.0019 |
| İY/MS 2/1 | 10 | 11 | 110 | 13 | 5 / 97 | %5.2 | %2.2 – %11.5 | %4.1 | %2.7 | 0.0492 |
| İY/MS 2/0 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %6.1 | %5.9 | 0.0037 |
| İY/MS 2/0 | 3 | 11 | 33 | 5 | 3 / 28 | %10.7 | %3.7 – %27.2 | %6.1 | %5.9 | 0.0977 |
| İY/MS 2/0 | 5 | 11 | 55 | 6 | 3 / 49 | %6.1 | %2.1 – %16.5 | %6.0 | %5.9 | 0.0573 |
| İY/MS 2/0 | 10 | 11 | 110 | 18 | 6 / 92 | %6.5 | %3.0 – %13.5 | %5.9 | %5.9 | 0.0609 |
| İY/MS 2/2 | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %67.6 | %19.9 | 0.1963 |
| İY/MS 2/2 | 3 | 11 | 33 | 0 | 20 / 33 | %60.6 | %43.7 – %75.3 | %59.2 | %19.9 | 0.2155 |
| İY/MS 2/2 | 5 | 11 | 55 | 0 | 29 / 55 | %52.7 | %39.8 – %65.3 | %53.4 | %19.9 | 0.2146 |
| İY/MS 2/2 | 10 | 11 | 110 | 7 | 45 / 103 | %43.7 | %34.5 – %53.3 | %45.1 | %19.9 | 0.2145 |

### 2026-12-23 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %87.5 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %87.3 | Tuttu |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %86.1 | Tuttu |
| 4 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %85.5 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %78.0 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %77.4 | Tuttu |
| 7 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %76.9 | Tuttu |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %74.9 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %74.6 | Tuttu |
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
| 6 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %28.0 | Tutmadı |
| 7 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %27.7 | Tutmadı |
| 8 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %27.4 | Tutmadı |
| 9 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %27.2 | Tutmadı |
| 10 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %27.1 | Tutmadı |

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
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %50.8 | Tuttu |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %48.3 | Tutmadı |

</details>

<details><summary>2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %82.3 | Tuttu |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %78.4 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %75.6 | Tutmadı |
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
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %59.7 | Tutmadı |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %59.2 | Tuttu |
| 6 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %58.9 | Tuttu |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %57.0 | Tutmadı |
| 8 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %56.3 | Tutmadı |
| 9 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %55.9 | Tutmadı |
| 10 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %55.8 | Tutmadı |

</details>

<details><summary>2.5 Üst &amp; KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %57.0 | Tuttu |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %51.6 | Tutmadı |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %50.5 | Tuttu |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %49.0 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %48.1 | Eksik |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %48.1 | Tutmadı |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %47.2 | Tutmadı |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %46.5 | Tutmadı |
| 9 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %46.4 | Tuttu |
| 10 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %46.3 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %75.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %70.2 | Tutmadı |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %57.2 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %55.3 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %51.8 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %46.0 | Tutmadı |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %44.4 | Tutmadı |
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
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %8.4 | Tutmadı |
| 5 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %8.3 | Tuttu |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %7.4 | Tutmadı |
| 7 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %7.4 | Tutmadı |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.3 | Tuttu |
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
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %30.6 | Tutmadı |
| 10 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %30.5 | Eksik |

</details>

<details><summary>İY 1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %69.3 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %68.0 | Tutmadı |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %66.9 | Tuttu |
| 4 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %63.9 | Tuttu |
| 5 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %58.2 | Tuttu |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %57.5 | Tutmadı |
| 7 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %57.3 | Tuttu |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %55.9 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %53.3 | Tuttu |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %50.7 | Tutmadı |

</details>

<details><summary>İY X • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %46.7 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %45.2 | Tuttu |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %44.7 | Tuttu |
| 4 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %44.3 | Eksik |
| 5 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %44.1 | Tutmadı |
| 6 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %44.0 | Tutmadı |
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
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %36.7 | Tutmadı |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %35.9 | Tuttu |

</details>

<details><summary>İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %60.3 | Tuttu |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %54.8 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %53.1 | Tutmadı |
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
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %22.9 | Tutmadı |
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
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %7.3 | Tutmadı |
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
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.9 | Tutmadı |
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
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %42.5 | Tutmadı |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %33.4 | Tuttu |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %30.7 | Tutmadı |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %28.7 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %24.7 | Tutmadı |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %23.9 | Tutmadı |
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
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %12.9 | Tutmadı |
| 5 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %12.8 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %12.5 | Tutmadı |
| 7 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %12.2 | Tutmadı |
| 8 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %12.1 | Tutmadı |
| 9 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %12.1 | Tutmadı |
| 10 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %12.0 | Tuttu |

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
| 8 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %15.3 | Tutmadı |
| 9 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %15.3 | Tutmadı |
| 10 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %15.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %66.5 | Tuttu |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %65.5 | Tutmadı |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %63.9 | Tuttu |
| 4 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %61.7 | Tuttu |
| 5 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %53.7 | Tuttu |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %53.7 | Tutmadı |
| 7 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %53.5 | Tutmadı |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %51.3 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %49.5 | Tuttu |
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
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %5.9 | Tutmadı |
| 7 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %5.9 | Tutmadı |
| 8 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.9 | Eksik |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %5.9 | Tutmadı |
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
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %3.5 | Tutmadı |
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
| 3 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %22.1 | Tutmadı |
| 4 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %21.9 | Eksik |
| 5 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %21.6 | Tutmadı |
| 6 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %21.3 | Tutmadı |
| 7 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %21.1 | Tutmadı |
| 8 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %20.1 | Tutmadı |
| 9 | 202612231225-al-jabalain-al-adalah | 23.12 07.16 | 15.25 | %19.8 | Tutmadı |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %20.5 | Tutmadı |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %18.6 | Tutmadı |
| 3 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %17.8 | Tutmadı |
| 4 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %17.6 | Eksik |
| 5 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %17.5 | Tutmadı |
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
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %17.8 | Tuttu |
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
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %3.7 | Tutmadı |
| 8 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %3.6 | Tutmadı |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %3.6 | Eksik |
| 10 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %3.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %5.9 | Tutmadı |
| 2 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %5.9 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %5.8 | Tutmadı |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %5.7 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %5.7 | Eksik |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %5.7 | Tutmadı |
| 7 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %5.7 | Tutmadı |
| 8 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.6 | Eksik |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %5.6 | Tutmadı |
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
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %29.9 | Tutmadı |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %28.4 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-23

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %87.9 | %42.5 | 0.0788 |
| MS 1 | 3 | 12 | 36 | 0 | 32 / 36 | %88.9 | %74.7 – %95.6 | %83.9 | %42.5 | 0.1014 |
| MS 1 | 5 | 12 | 60 | 0 | 48 / 60 | %80.0 | %68.2 – %88.2 | %79.9 | %42.5 | 0.1452 |
| MS 1 | 10 | 12 | 120 | 2 | 86 / 118 | %72.9 | %64.2 – %80.1 | %72.5 | %42.5 | 0.1694 |
| MS X | 1 | 12 | 12 | 2 | 5 / 10 | %50.0 | %23.7 – %76.3 | %33.3 | %25.1 | 0.2848 |
| MS X | 3 | 12 | 36 | 5 | 13 / 31 | %41.9 | %26.4 – %59.2 | %31.9 | %25.1 | 0.2555 |
| MS X | 5 | 12 | 60 | 8 | 23 / 52 | %44.2 | %31.6 – %57.7 | %30.8 | %25.1 | 0.2640 |
| MS X | 10 | 12 | 120 | 9 | 44 / 111 | %39.6 | %31.0 – %48.9 | %29.3 | %25.1 | 0.2498 |
| MS 2 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %84.2 | %32.4 | 0.0594 |
| MS 2 | 3 | 12 | 36 | 1 | 29 / 35 | %82.9 | %67.3 – %91.9 | %78.5 | %32.4 | 0.1241 |
| MS 2 | 5 | 12 | 60 | 4 | 42 / 56 | %75.0 | %62.3 – %84.5 | %72.8 | %32.4 | 0.1505 |
| MS 2 | 10 | 12 | 120 | 7 | 64 / 113 | %56.6 | %47.4 – %65.4 | %62.0 | %32.4 | 0.1934 |
| 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %80.9 | %54.3 | 0.1902 |
| 2.5 Üst | 3 | 12 | 36 | 1 | 24 / 35 | %68.6 | %52.0 – %81.4 | %76.9 | %54.3 | 0.2150 |
| 2.5 Üst | 5 | 12 | 60 | 2 | 39 / 58 | %67.2 | %54.4 – %77.9 | %74.3 | %54.3 | 0.2226 |
| 2.5 Üst | 10 | 12 | 120 | 5 | 76 / 115 | %66.1 | %57.0 – %74.1 | %70.2 | %54.3 | 0.2236 |
| KG Var | 1 | 12 | 12 | 2 | 5 / 10 | %50.0 | %23.7 – %76.3 | %69.5 | %53.9 | 0.2949 |
| KG Var | 3 | 12 | 36 | 4 | 22 / 32 | %68.8 | %51.4 – %82.0 | %67.0 | %53.9 | 0.2231 |
| KG Var | 5 | 12 | 60 | 4 | 31 / 56 | %55.4 | %42.4 – %67.6 | %65.6 | %53.9 | 0.2570 |
| KG Var | 10 | 12 | 120 | 9 | 72 / 111 | %64.9 | %55.6 – %73.1 | %63.1 | %53.9 | 0.2345 |
| 2.5 Üst & KG Var | 1 | 12 | 12 | 2 | 6 / 10 | %60.0 | %31.3 – %83.2 | %61.4 | %40.5 | 0.2595 |
| 2.5 Üst & KG Var | 3 | 12 | 36 | 3 | 17 / 33 | %51.5 | %35.2 – %67.5 | %58.7 | %40.5 | 0.2636 |
| 2.5 Üst & KG Var | 5 | 12 | 60 | 4 | 27 / 56 | %48.2 | %35.7 – %61.0 | %56.9 | %40.5 | 0.2616 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 7 | 58 / 113 | %51.3 | %42.2 – %60.3 | %53.9 | %40.5 | 0.2583 |
| MS 1 & 2.5 Üst | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %69.4 | %24.7 | 0.2297 |
| MS 1 & 2.5 Üst | 3 | 12 | 36 | 0 | 20 / 36 | %55.6 | %39.6 – %70.5 | %62.3 | %24.7 | 0.2423 |
| MS 1 & 2.5 Üst | 5 | 12 | 60 | 0 | 31 / 60 | %51.7 | %39.3 – %63.8 | %57.3 | %24.7 | 0.2336 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 5 | 51 / 115 | %44.3 | %35.6 – %53.5 | %49.9 | %24.7 | 0.2200 |
| MS X & 2.5 Üst | 1 | 12 | 12 | 2 | 4 / 10 | %40.0 | %16.8 – %68.7 | %11.0 | %8.0 | 0.3260 |
| MS X & 2.5 Üst | 3 | 12 | 36 | 4 | 6 / 32 | %18.8 | %8.9 – %35.3 | %10.1 | %8.0 | 0.1593 |
| MS X & 2.5 Üst | 5 | 12 | 60 | 4 | 10 / 56 | %17.9 | %10.0 – %29.8 | %9.7 | %8.0 | 0.1516 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 10 | 15 / 110 | %13.6 | %8.4 – %21.3 | %8.8 | %8.0 | 0.1182 |
| MS 2 & 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %63.3 | %21.6 | 0.1631 |
| MS 2 & 2.5 Üst | 3 | 12 | 36 | 1 | 21 / 35 | %60.0 | %43.6 – %74.4 | %53.9 | %21.6 | 0.1935 |
| MS 2 & 2.5 Üst | 5 | 12 | 60 | 2 | 33 / 58 | %56.9 | %44.1 – %68.8 | %47.9 | %21.6 | 0.2136 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 6 | 51 / 114 | %44.7 | %35.9 – %53.9 | %39.2 | %21.6 | 0.2082 |
| İY 1 | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %69.3 | %37.7 | 0.1897 |
| İY 1 | 3 | 12 | 36 | 0 | 25 / 36 | %69.4 | %53.1 – %82.0 | %64.4 | %37.7 | 0.2243 |
| İY 1 | 5 | 12 | 60 | 0 | 39 / 60 | %65.0 | %52.4 – %75.8 | %60.7 | %37.7 | 0.2326 |
| İY 1 | 10 | 12 | 120 | 2 | 70 / 118 | %59.3 | %50.3 – %67.8 | %54.8 | %37.7 | 0.2336 |
| İY X | 1 | 12 | 12 | 1 | 5 / 11 | %45.5 | %21.3 – %72.0 | %49.2 | %33.8 | 0.2318 |
| İY X | 3 | 12 | 36 | 5 | 17 / 31 | %54.8 | %37.8 – %70.8 | %47.7 | %33.8 | 0.2413 |
| İY X | 5 | 12 | 60 | 10 | 24 / 50 | %48.0 | %34.8 – %61.5 | %46.6 | %33.8 | 0.2412 |
| İY X | 10 | 12 | 120 | 13 | 47 / 107 | %43.9 | %34.9 – %53.4 | %44.6 | %33.8 | 0.2364 |
| İY 2 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %65.7 | %28.5 | 0.1250 |
| İY 2 | 3 | 12 | 36 | 0 | 25 / 36 | %69.4 | %53.1 – %82.0 | %58.4 | %28.5 | 0.1964 |
| İY 2 | 5 | 12 | 60 | 5 | 33 / 55 | %60.0 | %46.8 – %71.9 | %54.2 | %28.5 | 0.2106 |
| İY 2 | 10 | 12 | 120 | 7 | 55 / 113 | %48.7 | %39.7 – %57.8 | %45.9 | %28.5 | 0.2186 |
| İY 1.5 Üst | 1 | 12 | 12 | 0 | 6 / 12 | %50.0 | %25.4 – %74.6 | %58.0 | %34.4 | 0.2628 |
| İY 1.5 Üst | 3 | 12 | 36 | 0 | 16 / 36 | %44.4 | %29.5 – %60.4 | %53.9 | %34.4 | 0.2437 |
| İY 1.5 Üst | 5 | 12 | 60 | 2 | 24 / 58 | %41.4 | %29.6 – %54.2 | %51.9 | %34.4 | 0.2492 |
| İY 1.5 Üst | 10 | 12 | 120 | 6 | 44 / 114 | %38.6 | %30.2 – %47.8 | %48.4 | %34.4 | 0.2391 |
| İY KG Var | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %30.9 | %16.9 | 0.1749 |
| İY KG Var | 3 | 12 | 36 | 4 | 8 / 32 | %25.0 | %13.3 – %42.1 | %29.3 | %16.9 | 0.1915 |
| İY KG Var | 5 | 12 | 60 | 5 | 12 / 55 | %21.8 | %12.9 – %34.4 | %28.4 | %16.9 | 0.1729 |
| İY KG Var | 10 | 12 | 120 | 8 | 25 / 112 | %22.3 | %15.6 – %30.9 | %26.5 | %16.9 | 0.1736 |
| İki Yarıda KG Var | 1 | 12 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %13.0 | %5.3 | 0.0873 |
| İki Yarıda KG Var | 3 | 12 | 36 | 4 | 5 / 32 | %15.6 | %6.9 – %31.8 | %11.7 | %5.3 | 0.1375 |
| İki Yarıda KG Var | 5 | 12 | 60 | 5 | 6 / 55 | %10.9 | %5.1 – %21.8 | %11.0 | %5.3 | 0.0993 |
| İki Yarıda KG Var | 10 | 12 | 120 | 8 | 8 / 112 | %7.1 | %3.7 – %13.5 | %9.6 | %5.3 | 0.0676 |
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
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 5 | 2 / 35 | %5.7 | %1.6 – %18.6 | %12.7 | %6.9 | 0.0591 |
| İY 2 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %30.7 | %12.6 | 0.2887 |
| İY 2 & İY 1.5 Üst | 3 | 4 | 12 | 1 | 4 / 11 | %36.4 | %15.2 – %64.6 | %23.0 | %12.6 | 0.2304 |
| İY 2 & İY 1.5 Üst | 5 | 4 | 20 | 1 | 5 / 19 | %26.3 | %11.8 – %48.8 | %19.0 | %12.6 | 0.1760 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 6 | 9 / 34 | %26.5 | %14.6 – %43.1 | %14.8 | %12.6 | 0.1932 |
| İY/MS 1/1 | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %66.8 | %27.7 | 0.1941 |
| İY/MS 1/1 | 3 | 12 | 36 | 0 | 24 / 36 | %66.7 | %50.3 – %79.8 | %61.5 | %27.7 | 0.2371 |
| İY/MS 1/1 | 5 | 12 | 60 | 0 | 37 / 60 | %61.7 | %49.0 – %72.9 | %57.1 | %27.7 | 0.2420 |
| İY/MS 1/1 | 10 | 12 | 120 | 1 | 61 / 119 | %51.3 | %42.4 – %60.1 | %49.8 | %27.7 | 0.2332 |
| İY/MS 1/0 | 1 | 12 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %6.3 | %6.3 | 0.1627 |
| İY/MS 1/0 | 3 | 12 | 36 | 5 | 3 / 31 | %9.7 | %3.3 – %24.9 | %6.2 | %6.3 | 0.0885 |
| İY/MS 1/0 | 5 | 12 | 60 | 7 | 6 / 53 | %11.3 | %5.3 – %22.6 | %6.1 | %6.3 | 0.1033 |
| İY/MS 1/0 | 10 | 12 | 120 | 12 | 10 / 108 | %9.3 | %5.1 – %16.2 | %6.0 | %6.3 | 0.0852 |
| İY/MS 1/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.7 | 0.1827 |
| İY/MS 1/2 | 3 | 12 | 36 | 5 | 2 / 31 | %6.5 | %1.8 – %20.7 | %4.4 | %3.7 | 0.0602 |
| İY/MS 1/2 | 5 | 12 | 60 | 6 | 3 / 54 | %5.6 | %1.9 – %15.1 | %4.2 | %3.7 | 0.0522 |
| İY/MS 1/2 | 10 | 12 | 120 | 9 | 4 / 111 | %3.6 | %1.4 – %8.9 | %3.9 | %3.7 | 0.0344 |
| İY/MS 0/1 | 1 | 12 | 12 | 1 | 3 / 11 | %27.3 | %9.7 – %56.6 | %21.6 | %12.0 | 0.2041 |
| İY/MS 0/1 | 3 | 12 | 36 | 2 | 9 / 34 | %26.5 | %14.6 – %43.1 | %20.9 | %12.0 | 0.1982 |
| İY/MS 0/1 | 5 | 12 | 60 | 3 | 11 / 57 | %19.3 | %11.1 – %31.3 | %20.4 | %12.0 | 0.1543 |
| İY/MS 0/1 | 10 | 12 | 120 | 6 | 21 / 114 | %18.4 | %12.4 – %26.5 | %19.4 | %12.0 | 0.1488 |
| İY/MS 0/0 | 1 | 12 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %22.3 | %12.4 | 0.1425 |
| İY/MS 0/0 | 3 | 12 | 36 | 4 | 8 / 32 | %25.0 | %13.3 – %42.1 | %20.9 | %12.4 | 0.1870 |
| İY/MS 0/0 | 5 | 12 | 60 | 8 | 11 / 52 | %21.2 | %12.2 – %34.0 | %19.8 | %12.4 | 0.1629 |
| İY/MS 0/0 | 10 | 12 | 120 | 13 | 19 / 107 | %17.8 | %11.7 – %26.1 | %18.1 | %12.4 | 0.1419 |
| İY/MS 0/2 | 1 | 12 | 12 | 1 | 2 / 11 | %18.2 | %5.1 – %47.7 | %22.3 | %9.4 | 0.1538 |
| İY/MS 0/2 | 3 | 12 | 36 | 3 | 8 / 33 | %24.2 | %12.8 – %41.0 | %20.9 | %9.4 | 0.1879 |
| İY/MS 0/2 | 5 | 12 | 60 | 6 | 12 / 54 | %22.2 | %13.2 – %34.9 | %20.2 | %9.4 | 0.1752 |
| İY/MS 0/2 | 10 | 12 | 120 | 12 | 18 / 108 | %16.7 | %10.8 – %24.8 | %18.3 | %9.4 | 0.1369 |
| İY/MS 2/1 | 1 | 12 | 12 | 0 | 0 / 12 | %0.0 | %0.0 – %24.3 | %4.6 | %3.0 | 0.0022 |
| İY/MS 2/1 | 3 | 12 | 36 | 0 | 1 / 36 | %2.8 | %0.5 – %14.2 | %4.5 | %3.0 | 0.0276 |
| İY/MS 2/1 | 5 | 12 | 60 | 2 | 3 / 58 | %5.2 | %1.8 – %14.1 | %4.4 | %3.0 | 0.0494 |
| İY/MS 2/1 | 10 | 12 | 120 | 6 | 4 / 114 | %3.5 | %1.4 – %8.7 | %4.1 | %3.0 | 0.0340 |
| İY/MS 2/0 | 1 | 12 | 12 | 1 | 1 / 11 | %9.1 | %1.6 – %37.7 | %6.1 | %6.1 | 0.0832 |
| İY/MS 2/0 | 3 | 12 | 36 | 5 | 3 / 31 | %9.7 | %3.3 – %24.9 | %6.0 | %6.1 | 0.0885 |
| İY/MS 2/0 | 5 | 12 | 60 | 7 | 5 / 53 | %9.4 | %4.1 – %20.3 | %5.9 | %6.1 | 0.0863 |
| İY/MS 2/0 | 10 | 12 | 120 | 13 | 8 / 107 | %7.5 | %3.8 – %14.1 | %5.8 | %6.1 | 0.0693 |
| İY/MS 2/2 | 1 | 12 | 12 | 0 | 10 / 12 | %83.3 | %55.2 – %95.3 | %62.8 | %19.4 | 0.1483 |
| İY/MS 2/2 | 3 | 12 | 36 | 1 | 22 / 35 | %62.9 | %46.3 – %76.8 | %55.3 | %19.4 | 0.2120 |
| İY/MS 2/2 | 5 | 12 | 60 | 5 | 28 / 55 | %50.9 | %38.1 – %63.6 | %49.8 | %19.4 | 0.2065 |
| İY/MS 2/2 | 10 | 12 | 120 | 9 | 44 / 111 | %39.6 | %31.0 – %48.9 | %40.2 | %19.4 | 0.2029 |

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
