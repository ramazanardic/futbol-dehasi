# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-24

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 12 | 12 | 4 | 6 / 8 | %75.0 | %40.9 – %92.9 | %90.1 | %43.0 | 0.2042 |
| MS 1 | 3 | 12 | 36 | 4 | 28 / 32 | %87.5 | %71.9 – %95.0 | %85.5 | %43.0 | 0.1091 |
| MS 1 | 5 | 12 | 60 | 5 | 45 / 55 | %81.8 | %69.7 – %89.8 | %81.3 | %43.0 | 0.1389 |
| MS 1 | 10 | 12 | 120 | 12 | 80 / 108 | %74.1 | %65.1 – %81.4 | %74.2 | %43.0 | 0.1626 |
| MS X | 1 | 12 | 12 | 3 | 5 / 9 | %55.6 | %26.7 – %81.1 | %34.3 | %24.1 | 0.2877 |
| MS X | 3 | 12 | 36 | 4 | 13 / 32 | %40.6 | %25.5 – %57.7 | %33.0 | %24.1 | 0.2465 |
| MS X | 5 | 12 | 60 | 8 | 15 / 52 | %28.8 | %18.3 – %42.3 | %32.5 | %24.1 | 0.2037 |
| MS X | 10 | 12 | 120 | 15 | 32 / 105 | %30.5 | %22.5 – %39.8 | %30.9 | %24.1 | 0.2100 |
| MS 2 | 1 | 12 | 12 | 1 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.9 | 0.0151 |
| MS 2 | 3 | 12 | 36 | 3 | 29 / 33 | %87.9 | %72.7 – %95.2 | %82.3 | %32.9 | 0.1030 |
| MS 2 | 5 | 12 | 60 | 4 | 44 / 56 | %78.6 | %66.2 – %87.3 | %76.6 | %32.9 | 0.1469 |
| MS 2 | 10 | 12 | 120 | 9 | 72 / 111 | %64.9 | %55.6 – %73.1 | %66.7 | %32.9 | 0.1924 |
| 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %79.1 | %54.4 | 0.1992 |
| 2.5 Üst | 3 | 12 | 36 | 0 | 26 / 36 | %72.2 | %56.0 – %84.2 | %75.5 | %54.4 | 0.2013 |
| 2.5 Üst | 5 | 12 | 60 | 0 | 43 / 60 | %71.7 | %59.2 – %81.5 | %73.1 | %54.4 | 0.2076 |
| 2.5 Üst | 10 | 12 | 120 | 6 | 75 / 114 | %65.8 | %56.7 – %73.9 | %69.3 | %54.4 | 0.2164 |
| KG Var | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %66.8 | %55.6 | 0.2384 |
| KG Var | 3 | 12 | 36 | 1 | 22 / 35 | %62.9 | %46.3 – %76.8 | %65.7 | %55.6 | 0.2413 |
| KG Var | 5 | 12 | 60 | 1 | 38 / 59 | %64.4 | %51.7 – %75.4 | %64.9 | %55.6 | 0.2392 |
| KG Var | 10 | 12 | 120 | 10 | 67 / 110 | %60.9 | %51.6 – %69.5 | %62.6 | %55.6 | 0.2381 |
| 2.5 Üst & KG Var | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %58.0 | %43.4 | 0.2402 |
| 2.5 Üst & KG Var | 3 | 12 | 36 | 1 | 22 / 35 | %62.9 | %46.3 – %76.8 | %56.8 | %43.4 | 0.2560 |
| 2.5 Üst & KG Var | 5 | 12 | 60 | 2 | 34 / 58 | %58.6 | %45.8 – %70.4 | %55.6 | %43.4 | 0.2461 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 8 | 59 / 112 | %52.7 | %43.5 – %61.7 | %52.9 | %43.4 | 0.2515 |
| MS 1 & 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %69.6 | %26.2 | 0.2063 |
| MS 1 & 2.5 Üst | 3 | 12 | 36 | 1 | 21 / 35 | %60.0 | %43.6 – %74.4 | %62.1 | %26.2 | 0.2383 |
| MS 1 & 2.5 Üst | 5 | 12 | 60 | 2 | 31 / 58 | %53.4 | %40.8 – %65.7 | %57.4 | %26.2 | 0.2312 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 6 | 50 / 114 | %43.9 | %35.1 – %53.0 | %50.0 | %26.2 | 0.2202 |
| MS X & 2.5 Üst | 1 | 12 | 12 | 0 | 1 / 12 | %8.3 | %1.5 – %35.4 | %10.2 | %7.7 | 0.0748 |
| MS X & 2.5 Üst | 3 | 12 | 36 | 1 | 1 / 35 | %2.9 | %0.5 – %14.5 | %9.8 | %7.7 | 0.0318 |
| MS X & 2.5 Üst | 5 | 12 | 60 | 1 | 6 / 59 | %10.2 | %4.7 – %20.5 | %9.5 | %7.7 | 0.0896 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 10 | 11 / 110 | %10.0 | %5.7 – %17.0 | %8.9 | %7.7 | 0.0895 |
| MS 2 & 2.5 Üst | 1 | 12 | 12 | 0 | 10 / 12 | %83.3 | %55.2 – %95.3 | %64.0 | %20.4 | 0.1847 |
| MS 2 & 2.5 Üst | 3 | 12 | 36 | 0 | 23 / 36 | %63.9 | %47.6 – %77.5 | %55.6 | %20.4 | 0.2319 |
| MS 2 & 2.5 Üst | 5 | 12 | 60 | 1 | 34 / 59 | %57.6 | %44.9 – %69.4 | %51.1 | %20.4 | 0.2367 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 6 | 48 / 114 | %42.1 | %33.4 – %51.3 | %42.6 | %20.4 | 0.2163 |
| İY 1 | 1 | 12 | 12 | 4 | 5 / 8 | %62.5 | %30.6 – %86.3 | %71.6 | %34.9 | 0.2465 |
| İY 1 | 3 | 12 | 36 | 4 | 22 / 32 | %68.8 | %51.4 – %82.0 | %65.8 | %34.9 | 0.2279 |
| İY 1 | 5 | 12 | 60 | 6 | 38 / 54 | %70.4 | %57.2 – %80.9 | %62.2 | %34.9 | 0.2217 |
| İY 1 | 10 | 12 | 120 | 13 | 62 / 107 | %57.9 | %48.5 – %66.9 | %56.3 | %34.9 | 0.2239 |
| İY X | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %50.0 | %36.7 | 0.2329 |
| İY X | 3 | 12 | 36 | 5 | 20 / 31 | %64.5 | %46.9 – %78.9 | %48.8 | %36.7 | 0.2455 |
| İY X | 5 | 12 | 60 | 11 | 27 / 49 | %55.1 | %41.3 – %68.1 | %47.9 | %36.7 | 0.2393 |
| İY X | 10 | 12 | 120 | 22 | 50 / 98 | %51.0 | %41.3 – %60.7 | %46.4 | %36.7 | 0.2441 |
| İY 2 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %28.5 | 0.1955 |
| İY 2 | 3 | 12 | 36 | 3 | 22 / 33 | %66.7 | %49.6 – %80.2 | %62.3 | %28.5 | 0.2058 |
| İY 2 | 5 | 12 | 60 | 4 | 34 / 56 | %60.7 | %47.6 – %72.4 | %57.0 | %28.5 | 0.2170 |
| İY 2 | 10 | 12 | 120 | 10 | 59 / 110 | %53.6 | %44.4 – %62.7 | %49.3 | %28.5 | 0.2280 |
| İY 1.5 Üst | 1 | 12 | 12 | 0 | 7 / 12 | %58.3 | %32.0 – %80.7 | %56.6 | %37.2 | 0.2672 |
| İY 1.5 Üst | 3 | 12 | 36 | 1 | 18 / 35 | %51.4 | %35.6 – %67.0 | %52.9 | %37.2 | 0.2527 |
| İY 1.5 Üst | 5 | 12 | 60 | 2 | 27 / 58 | %46.6 | %34.3 – %59.2 | %50.7 | %37.2 | 0.2558 |
| İY 1.5 Üst | 10 | 12 | 120 | 8 | 50 / 112 | %44.6 | %35.8 – %53.9 | %47.6 | %37.2 | 0.2499 |
| İY KG Var | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %28.5 | %20.9 | 0.1800 |
| İY KG Var | 3 | 12 | 36 | 4 | 9 / 32 | %28.1 | %15.6 – %45.4 | %27.8 | %20.9 | 0.2194 |
| İY KG Var | 5 | 12 | 60 | 5 | 15 / 55 | %27.3 | %17.3 – %40.2 | %27.2 | %20.9 | 0.2053 |
| İY KG Var | 10 | 12 | 120 | 13 | 27 / 107 | %25.2 | %18.0 – %34.2 | %25.7 | %20.9 | 0.1937 |
| İki Yarıda KG Var | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %11.2 | %5.9 | 0.0133 |
| İki Yarıda KG Var | 3 | 12 | 36 | 4 | 2 / 32 | %6.2 | %1.7 – %20.1 | %10.6 | %5.9 | 0.0629 |
| İki Yarıda KG Var | 5 | 12 | 60 | 5 | 5 / 55 | %9.1 | %3.9 – %19.6 | %10.2 | %5.9 | 0.0838 |
| İki Yarıda KG Var | 10 | 12 | 120 | 13 | 8 / 107 | %7.5 | %3.8 – %14.1 | %9.2 | %5.9 | 0.0702 |
| 5.5 Üst | 1 | 12 | 12 | 0 | 2 / 12 | %16.7 | %4.7 – %44.8 | %24.4 | %8.3 | 0.1509 |
| 5.5 Üst | 3 | 12 | 36 | 0 | 10 / 36 | %27.8 | %15.8 – %44.0 | %20.7 | %8.3 | 0.2087 |
| 5.5 Üst | 5 | 12 | 60 | 0 | 11 / 60 | %18.3 | %10.6 – %29.9 | %18.6 | %8.3 | 0.1463 |
| 5.5 Üst | 10 | 12 | 120 | 6 | 19 / 114 | %16.7 | %10.9 – %24.6 | %15.6 | %8.3 | 0.1347 |
| İY 1 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 2 / 5 | %40.0 | %11.8 – %76.9 | %38.8 | %11.2 | 0.2040 |
| İY 1 & İY 1.5 Üst | 3 | 5 | 15 | 1 | 3 / 14 | %21.4 | %7.6 – %47.6 | %33.0 | %11.2 | 0.1573 |
| İY 1 & İY 1.5 Üst | 5 | 5 | 25 | 1 | 3 / 24 | %12.5 | %4.3 – %31.0 | %28.5 | %11.2 | 0.1154 |
| İY 1 & İY 1.5 Üst | 10 | 5 | 50 | 6 | 7 / 44 | %15.9 | %7.9 – %29.4 | %24.0 | %11.2 | 0.1332 |
| İY X & İY 1.5 Üst | 1 | 5 | 5 | 0 | 0 / 5 | %0.0 | %0.0 – %43.4 | %14.0 | %9.6 | 0.0196 |
| İY X & İY 1.5 Üst | 3 | 5 | 15 | 1 | 1 / 14 | %7.1 | %1.3 – %31.5 | %13.7 | %9.6 | 0.0715 |
| İY X & İY 1.5 Üst | 5 | 5 | 25 | 1 | 3 / 24 | %12.5 | %4.3 – %31.0 | %13.5 | %9.6 | 0.1113 |
| İY X & İY 1.5 Üst | 10 | 5 | 50 | 6 | 5 / 44 | %11.4 | %5.0 – %24.0 | %13.0 | %9.6 | 0.1025 |
| İY 2 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.1 | %12.4 | 0.3637 |
| İY 2 & İY 1.5 Üst | 3 | 5 | 15 | 0 | 6 / 15 | %40.0 | %19.8 – %64.3 | %27.4 | %12.4 | 0.2515 |
| İY 2 & İY 1.5 Üst | 5 | 5 | 25 | 1 | 9 / 24 | %37.5 | %21.2 – %57.3 | %24.7 | %12.4 | 0.2378 |
| İY 2 & İY 1.5 Üst | 10 | 5 | 50 | 5 | 13 / 45 | %28.9 | %17.7 – %43.4 | %19.9 | %12.4 | 0.2020 |
| İY/MS 1/1 | 1 | 12 | 12 | 4 | 5 / 8 | %62.5 | %30.6 – %86.3 | %69.6 | %25.4 | 0.2436 |
| İY/MS 1/1 | 3 | 12 | 36 | 4 | 22 / 32 | %68.8 | %51.4 – %82.0 | %63.1 | %25.4 | 0.2322 |
| İY/MS 1/1 | 5 | 12 | 60 | 5 | 35 / 55 | %63.6 | %50.4 – %75.1 | %58.6 | %25.4 | 0.2355 |
| İY/MS 1/1 | 10 | 12 | 120 | 13 | 56 / 107 | %52.3 | %43.0 – %61.6 | %51.9 | %25.4 | 0.2282 |
| İY/MS 1/0 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %6.3 | %6.1 | 0.1784 |
| İY/MS 1/0 | 3 | 12 | 36 | 6 | 2 / 30 | %6.7 | %1.8 – %21.3 | %6.3 | %6.1 | 0.0621 |
| İY/MS 1/0 | 5 | 12 | 60 | 8 | 2 / 52 | %3.8 | %1.1 – %13.0 | %6.2 | %6.1 | 0.0374 |
| İY/MS 1/0 | 10 | 12 | 120 | 18 | 6 / 102 | %5.9 | %2.7 – %12.2 | %6.1 | %6.1 | 0.0553 |
| İY/MS 1/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.4 | 0.1846 |
| İY/MS 1/2 | 3 | 12 | 36 | 4 | 2 / 32 | %6.2 | %1.7 – %20.1 | %4.4 | %3.4 | 0.0590 |
| İY/MS 1/2 | 5 | 12 | 60 | 6 | 4 / 54 | %7.4 | %2.9 – %17.6 | %4.3 | %3.4 | 0.0695 |
| İY/MS 1/2 | 10 | 12 | 120 | 11 | 4 / 109 | %3.7 | %1.4 – %9.1 | %4.0 | %3.4 | 0.0351 |
| İY/MS 0/1 | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %21.9 | %15.0 | 0.0481 |
| İY/MS 0/1 | 3 | 12 | 36 | 3 | 6 / 33 | %18.2 | %8.6 – %34.4 | %21.1 | %15.0 | 0.1510 |
| İY/MS 0/1 | 5 | 12 | 60 | 7 | 11 / 53 | %20.8 | %12.0 – %33.5 | %20.6 | %15.0 | 0.1659 |
| İY/MS 0/1 | 10 | 12 | 120 | 13 | 19 / 107 | %17.8 | %11.7 – %26.1 | %19.7 | %15.0 | 0.1468 |
| İY/MS 0/0 | 1 | 12 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %23.0 | %12.3 | 0.2247 |
| İY/MS 0/0 | 3 | 12 | 36 | 6 | 8 / 30 | %26.7 | %14.2 – %44.4 | %21.9 | %12.3 | 0.1935 |
| İY/MS 0/0 | 5 | 12 | 60 | 11 | 9 / 49 | %18.4 | %10.0 – %31.4 | %21.3 | %12.3 | 0.1469 |
| İY/MS 0/0 | 10 | 12 | 120 | 21 | 19 / 99 | %19.2 | %12.6 – %28.0 | %19.8 | %12.3 | 0.1532 |
| İY/MS 0/2 | 1 | 12 | 12 | 1 | 1 / 11 | %9.1 | %1.6 – %37.7 | %22.6 | %9.4 | 0.1006 |
| İY/MS 0/2 | 3 | 12 | 36 | 5 | 7 / 31 | %22.6 | %11.4 – %39.8 | %21.5 | %9.4 | 0.1762 |
| İY/MS 0/2 | 5 | 12 | 60 | 5 | 12 / 55 | %21.8 | %12.9 – %34.4 | %20.7 | %9.4 | 0.1725 |
| İY/MS 0/2 | 10 | 12 | 120 | 12 | 23 / 108 | %21.3 | %14.6 – %29.9 | %19.5 | %9.4 | 0.1681 |
| İY/MS 2/1 | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %4.5 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 12 | 36 | 8 | 0 / 28 | %0.0 | %0.0 – %12.1 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 5 | 12 | 60 | 10 | 0 / 50 | %0.0 | %0.0 – %7.1 | %4.3 | %2.6 | 0.0018 |
| İY/MS 2/1 | 10 | 12 | 120 | 15 | 5 / 105 | %4.8 | %2.1 – %10.7 | %4.0 | %2.6 | 0.0456 |
| İY/MS 2/0 | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %6.1 | %5.9 | 0.0037 |
| İY/MS 2/0 | 3 | 12 | 36 | 6 | 3 / 30 | %10.0 | %3.5 – %25.6 | %6.1 | %5.9 | 0.0914 |
| İY/MS 2/0 | 5 | 12 | 60 | 7 | 3 / 53 | %5.7 | %1.9 – %15.4 | %6.0 | %5.9 | 0.0533 |
| İY/MS 2/0 | 10 | 12 | 120 | 18 | 6 / 102 | %5.9 | %2.7 – %12.2 | %5.9 | %5.9 | 0.0553 |
| İY/MS 2/2 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %67.6 | %20.0 | 0.1963 |
| İY/MS 2/2 | 3 | 12 | 36 | 3 | 20 / 33 | %60.6 | %43.7 – %75.3 | %59.2 | %20.0 | 0.2155 |
| İY/MS 2/2 | 5 | 12 | 60 | 4 | 30 / 56 | %53.6 | %40.7 – %66.0 | %53.1 | %20.0 | 0.2188 |
| İY/MS 2/2 | 10 | 12 | 120 | 11 | 48 / 109 | %44.0 | %35.1 – %53.4 | %44.2 | %20.0 | 0.2182 |

### 2026-12-24 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %92.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %89.0 | Tuttu |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %84.4 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %73.1 | Tuttu |
| 5 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %63.9 | Tutmadı |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %62.2 | Tuttu |
| 7 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %43.1 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %41.0 | Eksik |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %40.7 | Tutmadı |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %38.3 | Tutmadı |

</details>

<details><summary>MS X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %35.1 | Tuttu |
| 2 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %35.1 | Tutmadı |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %34.3 | Tutmadı |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %33.2 | Tutmadı |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %33.1 | Eksik |
| 6 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %32.8 | Tuttu |
| 8 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %32.6 | Tuttu |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %31.9 | Tutmadı |

</details>

<details><summary>MS 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %93.4 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %68.5 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %67.3 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %55.2 | Eksik |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %54.2 | Tuttu |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %52.2 | Tuttu |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %50.5 | Tuttu |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %48.2 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %46.2 | Tuttu |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %45.6 | Tutmadı |

</details>

<details><summary>2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %75.6 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %64.5 | Tuttu |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %58.6 | Tuttu |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %58.5 | Tuttu |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %57.0 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %57.0 | Tuttu |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %56.8 | Tuttu |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %50.0 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %47.1 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %45.9 | Tutmadı |

</details>

<details><summary>KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %60.0 | Tuttu |
| 2 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %59.5 | Tuttu |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %59.2 | Tuttu |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %59.1 | Tuttu |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %58.8 | Tuttu |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %58.7 | Tuttu |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %55.7 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %52.9 | Tutmadı |
| 9 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %51.6 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %50.2 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %51.1 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %48.3 | Tuttu |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %47.9 | Tuttu |
| 4 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %47.9 | Tuttu |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %47.8 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %47.3 | Tuttu |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %46.9 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %42.4 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %39.0 | Tutmadı |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %37.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %68.3 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %45.1 | Tuttu |
| 3 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %24.3 | Eksik |
| 4 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %21.1 | Tutmadı |
| 5 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %18.0 | Tutmadı |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %17.1 | Tutmadı |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %15.3 | Tutmadı |
| 8 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %15.3 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %15.2 | Tutmadı |
| 10 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %14.0 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %8.3 | Tutmadı |
| 2 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %8.1 | Tutmadı |
| 3 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %8.0 | Tutmadı |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.0 | Tutmadı |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.8 | Tutmadı |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %7.7 | Tutmadı |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %7.5 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %6.6 | Tutmadı |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.2 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.7 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %36.7 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %35.3 | Tuttu |
| 3 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %33.6 | Tuttu |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %31.9 | Tutmadı |
| 6 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %30.5 | Tuttu |
| 7 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %19.5 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %18.1 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %18.1 | Tutmadı |
| 10 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %18.0 | Tutmadı |

</details>

<details><summary>İY 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %77.6 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %71.8 | Tuttu |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %65.4 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %54.0 | Tuttu |
| 5 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %47.0 | Tutmadı |
| 6 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %46.8 | Tutmadı |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %32.4 | Eksik |
| 8 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %30.9 | Tutmadı |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %30.8 | Tutmadı |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %30.2 | Tutmadı |

</details>

<details><summary>İY X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %51.1 | Tuttu |
| 2 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %49.7 | Tuttu |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %49.0 | Tuttu |
| 4 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %48.6 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %48.4 | Eksik |
| 6 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %48.4 | Tuttu |
| 7 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %48.1 | Tuttu |
| 8 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %47.6 | Tuttu |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %46.2 | Eksik |
| 10 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %45.8 | Tutmadı |

</details>

<details><summary>İY 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %77.3 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %48.1 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %47.8 | Eksik |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %40.1 | Tuttu |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %39.1 | Eksik |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.9 | Tuttu |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %37.8 | Tutmadı |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %36.2 | Tuttu |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %35.2 | Tuttu |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %31.9 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %53.5 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %43.7 | Tuttu |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %38.9 | Tuttu |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.8 | Tuttu |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %37.8 | Tuttu |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %37.8 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %37.7 | Tuttu |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %33.2 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.1 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %30.5 | Tutmadı |

</details>

<details><summary>İY KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %24.4 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %22.9 | Tuttu |
| 3 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %22.8 | Tuttu |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %22.7 | Tuttu |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %22.6 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %22.4 | Tuttu |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %22.1 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %20.2 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %18.5 | Tutmadı |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %17.3 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %8.1 | Tutmadı |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %7.2 | Tutmadı |
| 3 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %7.2 | Tutmadı |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %7.1 | Tutmadı |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.1 | Tuttu |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %7.0 | Tuttu |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %6.2 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.7 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %4.8 | Tutmadı |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.1 | Eksik |

</details>

<details><summary>5.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %20.0 | Tutmadı |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %11.3 | Tutmadı |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %8.1 | Tuttu |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.1 | Tutmadı |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %7.5 | Tutmadı |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %7.5 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %7.5 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.1 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.2 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %4.0 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %40.9 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %24.1 | Tutmadı |
| 3 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %12.2 | Eksik |
| 4 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %10.4 | Tutmadı |
| 5 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %9.6 | Tutmadı |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %9.1 | Tutmadı |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %8.4 | Tutmadı |
| 8 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.3 | Tutmadı |
| 9 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.8 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %7.5 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %12.9 | Tutmadı |
| 2 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %12.8 | Tutmadı |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %12.8 | Tutmadı |
| 4 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %12.7 | Tuttu |
| 5 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %12.7 | Tuttu |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %12.6 | Tutmadı |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %12.0 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %11.4 | Tutmadı |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %10.7 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %10.6 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %18.4 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %17.7 | Tuttu |
| 3 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %16.8 | Tutmadı |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %15.9 | Tutmadı |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %15.5 | Eksik |
| 6 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %15.2 | Tuttu |
| 7 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %9.2 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %9.0 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %8.7 | Tutmadı |
| 10 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %8.4 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %75.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %69.3 | Tuttu |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %62.3 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %49.3 | Tuttu |
| 5 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %40.9 | Tutmadı |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %40.4 | Tutmadı |
| 7 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %24.3 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %24.0 | Eksik |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %23.3 | Tutmadı |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %22.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %6.3 | Tuttu |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %6.3 | Tutmadı |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.1 | Eksik |
| 4 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %6.0 | Eksik |
| 5 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %6.0 | Tutmadı |
| 6 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %5.9 | Tutmadı |
| 7 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.9 | Eksik |
| 8 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %5.8 | Tutmadı |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %5.8 | Tutmadı |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %4.2 | Eksik |
| 2 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %3.9 | Tutmadı |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %3.8 | Tutmadı |
| 4 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %3.8 | Eksik |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %3.7 | Tutmadı |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %3.6 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %3.5 | Tutmadı |
| 8 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %3.5 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %3.2 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %2.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %20.0 | Tutmadı |
| 2 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %19.3 | Tutmadı |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %18.2 | Tutmadı |
| 4 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %17.6 | Tuttu |
| 5 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %16.8 | Tutmadı |
| 6 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %15.6 | Tutmadı |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %15.3 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %14.2 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %13.8 | Tutmadı |
| 10 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %13.1 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %24.4 | Tutmadı |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %22.8 | Tuttu |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %22.6 | Tutmadı |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %22.5 | Tutmadı |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %21.7 | Eksik |
| 6 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %21.6 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %21.3 | Tuttu |
| 8 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %21.0 | Tutmadı |
| 9 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %20.2 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %20.0 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %21.7 | Eksik |
| 2 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %20.9 | Eksik |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %19.3 | Eksik |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %18.0 | Tuttu |
| 5 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %17.8 | Tutmadı |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %17.4 | Tutmadı |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %16.9 | Tutmadı |
| 8 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %16.6 | Tuttu |
| 9 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %16.1 | Tutmadı |
| 10 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %15.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %4.2 | Tutmadı |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %4.2 | Tutmadı |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %4.0 | Tutmadı |
| 4 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %3.9 | Eksik |
| 5 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %3.8 | Tutmadı |
| 6 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %3.7 | Tutmadı |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %2.8 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %2.5 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %2.4 | Tutmadı |
| 10 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %2.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %6.1 | Tutmadı |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %6.1 | Tutmadı |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %5.8 | Eksik |
| 4 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.8 | Eksik |
| 5 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %5.7 | Tutmadı |
| 6 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %5.6 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %5.6 | Tutmadı |
| 8 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.6 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %5.6 | Tutmadı |
| 10 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %5.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %75.7 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %43.3 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %42.6 | Eksik |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %32.9 | Tuttu |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %31.5 | Tuttu |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %30.2 | Tutmadı |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %28.5 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %27.2 | Tuttu |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %25.3 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-24

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 13 | 13 | 1 | 11 / 12 | %91.7 | %64.6 – %98.5 | %87.9 | %42.4 | 0.0788 |
| MS 1 | 3 | 13 | 39 | 1 | 34 / 38 | %89.5 | %75.9 – %95.8 | %83.7 | %42.4 | 0.0983 |
| MS 1 | 5 | 13 | 65 | 3 | 50 / 62 | %80.6 | %69.1 – %88.6 | %80.0 | %42.4 | 0.1419 |
| MS 1 | 10 | 13 | 130 | 9 | 89 / 121 | %73.6 | %65.1 – %80.6 | %72.3 | %42.4 | 0.1697 |
| MS X | 1 | 13 | 13 | 3 | 5 / 10 | %50.0 | %23.7 – %76.3 | %33.3 | %24.9 | 0.2848 |
| MS X | 3 | 13 | 39 | 6 | 14 / 33 | %42.4 | %27.2 – %59.2 | %31.6 | %24.9 | 0.2578 |
| MS X | 5 | 13 | 65 | 11 | 24 / 54 | %44.4 | %32.0 – %57.6 | %30.6 | %24.9 | 0.2659 |
| MS X | 10 | 13 | 130 | 15 | 44 / 115 | %38.3 | %29.9 – %47.4 | %29.1 | %24.9 | 0.2432 |
| MS 2 | 1 | 13 | 13 | 1 | 11 / 12 | %91.7 | %64.6 – %98.5 | %84.2 | %32.7 | 0.0594 |
| MS 2 | 3 | 13 | 39 | 3 | 30 / 36 | %83.3 | %68.1 – %92.1 | %77.7 | %32.7 | 0.1273 |
| MS 2 | 5 | 13 | 65 | 6 | 43 / 59 | %72.9 | %60.4 – %82.6 | %71.5 | %32.7 | 0.1527 |
| MS 2 | 10 | 13 | 130 | 11 | 69 / 119 | %58.0 | %49.0 – %66.5 | %61.4 | %32.7 | 0.1984 |
| 2.5 Üst | 1 | 13 | 13 | 1 | 9 / 12 | %75.0 | %46.8 – %91.1 | %80.9 | %54.5 | 0.1902 |
| 2.5 Üst | 3 | 13 | 39 | 3 | 25 / 36 | %69.4 | %53.1 – %82.0 | %76.4 | %54.5 | 0.2138 |
| 2.5 Üst | 5 | 13 | 65 | 6 | 40 / 59 | %67.8 | %55.1 – %78.3 | %74.1 | %54.5 | 0.2217 |
| 2.5 Üst | 10 | 12 | 120 | 5 | 76 / 115 | %66.1 | %57.0 – %74.1 | %70.2 | %54.4 | 0.2236 |
| KG Var | 1 | 13 | 13 | 3 | 5 / 10 | %50.0 | %23.7 – %76.3 | %69.5 | %54.1 | 0.2949 |
| KG Var | 3 | 13 | 39 | 6 | 23 / 33 | %69.7 | %52.7 – %82.6 | %66.8 | %54.1 | 0.2213 |
| KG Var | 5 | 13 | 65 | 8 | 32 / 57 | %56.1 | %43.3 – %68.2 | %65.5 | %54.1 | 0.2554 |
| KG Var | 10 | 12 | 120 | 7 | 73 / 113 | %64.6 | %55.4 – %72.8 | %63.0 | %54.0 | 0.2359 |
| 2.5 Üst & KG Var | 1 | 13 | 13 | 3 | 6 / 10 | %60.0 | %31.3 – %83.2 | %61.4 | %40.7 | 0.2595 |
| 2.5 Üst & KG Var | 3 | 13 | 39 | 5 | 18 / 34 | %52.9 | %36.7 – %68.5 | %58.4 | %40.7 | 0.2637 |
| 2.5 Üst & KG Var | 5 | 13 | 65 | 8 | 28 / 57 | %49.1 | %36.6 – %61.7 | %56.7 | %40.7 | 0.2617 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 6 | 59 / 114 | %51.8 | %42.7 – %60.7 | %53.8 | %40.6 | 0.2589 |
| MS 1 & 2.5 Üst | 1 | 13 | 13 | 1 | 8 / 12 | %66.7 | %39.1 – %86.2 | %69.4 | %24.6 | 0.2297 |
| MS 1 & 2.5 Üst | 3 | 13 | 39 | 2 | 20 / 37 | %54.1 | %38.4 – %69.0 | %61.0 | %24.6 | 0.2364 |
| MS 1 & 2.5 Üst | 5 | 13 | 65 | 4 | 31 / 61 | %50.8 | %38.6 – %62.9 | %56.6 | %24.6 | 0.2301 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 4 | 51 / 116 | %44.0 | %35.3 – %53.0 | %49.7 | %24.7 | 0.2185 |
| MS X & 2.5 Üst | 1 | 13 | 13 | 3 | 4 / 10 | %40.0 | %16.8 – %68.7 | %11.0 | %7.9 | 0.3260 |
| MS X & 2.5 Üst | 3 | 13 | 39 | 6 | 6 / 33 | %18.2 | %8.6 – %34.4 | %10.0 | %7.9 | 0.1547 |
| MS X & 2.5 Üst | 5 | 13 | 65 | 8 | 10 / 57 | %17.5 | %9.8 – %29.4 | %9.6 | %7.9 | 0.1491 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 8 | 15 / 112 | %13.4 | %8.3 – %20.9 | %8.8 | %7.9 | 0.1162 |
| MS 2 & 2.5 Üst | 1 | 13 | 13 | 1 | 9 / 12 | %75.0 | %46.8 – %91.1 | %63.3 | %21.9 | 0.1631 |
| MS 2 & 2.5 Üst | 3 | 13 | 39 | 2 | 22 / 37 | %59.5 | %43.5 – %73.7 | %52.4 | %21.9 | 0.1952 |
| MS 2 & 2.5 Üst | 5 | 13 | 65 | 5 | 34 / 60 | %56.7 | %44.1 – %68.4 | %47.1 | %21.9 | 0.2139 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 5 | 51 / 115 | %44.3 | %35.6 – %53.5 | %38.9 | %21.8 | 0.2064 |
| İY 1 | 1 | 13 | 13 | 1 | 9 / 12 | %75.0 | %46.8 – %91.1 | %69.3 | %37.8 | 0.1897 |
| İY 1 | 3 | 13 | 39 | 1 | 27 / 38 | %71.1 | %55.2 – %83.0 | %64.3 | %37.8 | 0.2202 |
| İY 1 | 5 | 13 | 65 | 3 | 41 / 62 | %66.1 | %53.7 – %76.7 | %60.8 | %37.8 | 0.2298 |
| İY 1 | 10 | 13 | 130 | 9 | 73 / 121 | %60.3 | %51.4 – %68.6 | %54.7 | %37.8 | 0.2346 |
| İY X | 1 | 13 | 13 | 2 | 5 / 11 | %45.5 | %21.3 – %72.0 | %49.2 | %33.6 | 0.2318 |
| İY X | 3 | 13 | 39 | 6 | 17 / 33 | %51.5 | %35.2 – %67.5 | %47.4 | %33.6 | 0.2376 |
| İY X | 5 | 13 | 65 | 14 | 24 / 51 | %47.1 | %34.1 – %60.5 | %46.5 | %33.6 | 0.2397 |
| İY X | 10 | 13 | 130 | 20 | 47 / 110 | %42.7 | %33.9 – %52.1 | %44.4 | %33.6 | 0.2342 |
| İY 2 | 1 | 13 | 13 | 1 | 11 / 12 | %91.7 | %64.6 – %98.5 | %65.7 | %28.6 | 0.1250 |
| İY 2 | 3 | 13 | 39 | 3 | 25 / 36 | %69.4 | %53.1 – %82.0 | %58.4 | %28.6 | 0.1964 |
| İY 2 | 5 | 13 | 65 | 7 | 34 / 58 | %58.6 | %45.8 – %70.4 | %53.2 | %28.6 | 0.2097 |
| İY 2 | 10 | 13 | 130 | 12 | 58 / 118 | %49.2 | %40.3 – %58.1 | %45.5 | %28.6 | 0.2211 |
| İY 1.5 Üst | 1 | 13 | 13 | 1 | 6 / 12 | %50.0 | %25.4 – %74.6 | %58.0 | %34.5 | 0.2628 |
| İY 1.5 Üst | 3 | 13 | 39 | 2 | 17 / 37 | %45.9 | %31.0 – %61.6 | %53.5 | %34.5 | 0.2472 |
| İY 1.5 Üst | 5 | 13 | 65 | 6 | 25 / 59 | %42.4 | %30.6 – %55.1 | %51.6 | %34.5 | 0.2513 |
| İY 1.5 Üst | 10 | 12 | 120 | 6 | 44 / 114 | %38.6 | %30.2 – %47.8 | %48.4 | %34.4 | 0.2391 |
| İY KG Var | 1 | 13 | 13 | 3 | 2 / 10 | %20.0 | %5.7 – %51.0 | %30.9 | %17.1 | 0.1749 |
| İY KG Var | 3 | 13 | 39 | 6 | 9 / 33 | %27.3 | %15.1 – %44.2 | %29.1 | %17.1 | 0.2037 |
| İY KG Var | 5 | 13 | 65 | 9 | 13 / 56 | %23.2 | %14.1 – %35.8 | %28.3 | %17.1 | 0.1804 |
| İY KG Var | 10 | 12 | 120 | 7 | 25 / 113 | %22.1 | %15.5 – %30.6 | %26.4 | %16.9 | 0.1724 |
| İki Yarıda KG Var | 1 | 13 | 13 | 3 | 1 / 10 | %10.0 | %1.8 – %40.4 | %13.0 | %5.3 | 0.0873 |
| İki Yarıda KG Var | 3 | 13 | 39 | 6 | 5 / 33 | %15.2 | %6.7 – %30.9 | %11.6 | %5.3 | 0.1335 |
| İki Yarıda KG Var | 5 | 13 | 65 | 9 | 6 / 56 | %10.7 | %5.0 – %21.5 | %10.9 | %5.3 | 0.0976 |
| İki Yarıda KG Var | 10 | 12 | 120 | 7 | 9 / 113 | %8.0 | %4.2 – %14.4 | %9.6 | %5.3 | 0.0749 |
| 5.5 Üst | 1 | 13 | 13 | 1 | 4 / 12 | %33.3 | %13.8 – %60.9 | %26.1 | %8.6 | 0.2455 |
| 5.5 Üst | 3 | 13 | 39 | 3 | 8 / 36 | %22.2 | %11.7 – %38.1 | %21.4 | %8.6 | 0.1649 |
| 5.5 Üst | 5 | 13 | 65 | 6 | 12 / 59 | %20.3 | %12.0 – %32.3 | %19.2 | %8.6 | 0.1565 |
| 5.5 Üst | 10 | 12 | 120 | 5 | 20 / 115 | %17.4 | %11.5 – %25.3 | %16.1 | %8.6 | 0.1424 |
| İY 1 & İY 1.5 Üst | 1 | 5 | 5 | 1 | 2 / 4 | %50.0 | %15.0 – %85.0 | %40.5 | %11.4 | 0.2277 |
| İY 1 & İY 1.5 Üst | 3 | 5 | 15 | 2 | 2 / 13 | %15.4 | %4.3 – %42.2 | %32.2 | %11.4 | 0.1327 |
| İY 1 & İY 1.5 Üst | 5 | 5 | 25 | 5 | 3 / 20 | %15.0 | %5.2 – %36.0 | %29.5 | %11.4 | 0.1278 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 4 | 6 / 36 | %16.7 | %7.9 – %31.9 | %24.7 | %11.5 | 0.1343 |
| İY X & İY 1.5 Üst | 1 | 5 | 5 | 1 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.4 | %6.8 | 0.0207 |
| İY X & İY 1.5 Üst | 3 | 5 | 15 | 4 | 1 / 11 | %9.1 | %1.6 – %37.7 | %13.5 | %6.8 | 0.0875 |
| İY X & İY 1.5 Üst | 5 | 5 | 25 | 7 | 1 / 18 | %5.6 | %1.0 – %25.8 | %13.4 | %6.8 | 0.0603 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 4 | 3 / 36 | %8.3 | %2.9 – %21.8 | %12.7 | %6.9 | 0.0793 |
| İY 2 & İY 1.5 Üst | 1 | 5 | 5 | 1 | 2 / 4 | %50.0 | %15.0 – %85.0 | %30.7 | %13.6 | 0.2887 |
| İY 2 & İY 1.5 Üst | 3 | 5 | 15 | 2 | 5 / 13 | %38.5 | %17.7 – %64.5 | %21.5 | %13.6 | 0.2477 |
| İY 2 & İY 1.5 Üst | 5 | 5 | 25 | 4 | 6 / 21 | %28.6 | %13.8 – %50.0 | %18.4 | %13.6 | 0.1918 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 5 | 9 / 35 | %25.7 | %14.2 – %42.1 | %14.5 | %12.6 | 0.1877 |
| İY/MS 1/1 | 1 | 13 | 13 | 1 | 9 / 12 | %75.0 | %46.8 – %91.1 | %66.8 | %27.9 | 0.1941 |
| İY/MS 1/1 | 3 | 13 | 39 | 1 | 26 / 38 | %68.4 | %52.5 – %80.9 | %61.3 | %27.9 | 0.2339 |
| İY/MS 1/1 | 5 | 13 | 65 | 3 | 39 / 62 | %62.9 | %50.5 – %73.8 | %57.2 | %27.9 | 0.2399 |
| İY/MS 1/1 | 10 | 13 | 130 | 8 | 64 / 122 | %52.5 | %43.7 – %61.1 | %49.7 | %27.9 | 0.2358 |
| İY/MS 1/0 | 1 | 13 | 13 | 2 | 2 / 11 | %18.2 | %5.1 – %47.7 | %6.3 | %6.2 | 0.1627 |
| İY/MS 1/0 | 3 | 13 | 39 | 7 | 3 / 32 | %9.4 | %3.2 – %24.2 | %6.2 | %6.2 | 0.0859 |
| İY/MS 1/0 | 5 | 13 | 65 | 10 | 6 / 55 | %10.9 | %5.1 – %21.8 | %6.1 | %6.2 | 0.0997 |
| İY/MS 1/0 | 10 | 13 | 130 | 20 | 10 / 110 | %9.1 | %5.0 – %15.9 | %6.0 | %6.2 | 0.0837 |
| İY/MS 1/2 | 1 | 13 | 13 | 3 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.6 | 0.1827 |
| İY/MS 1/2 | 3 | 13 | 39 | 6 | 2 / 33 | %6.1 | %1.7 – %19.6 | %4.4 | %3.6 | 0.0566 |
| İY/MS 1/2 | 5 | 13 | 65 | 8 | 3 / 57 | %5.3 | %1.8 – %14.4 | %4.2 | %3.6 | 0.0495 |
| İY/MS 1/2 | 10 | 13 | 130 | 13 | 4 / 117 | %3.4 | %1.3 – %8.5 | %3.8 | %3.6 | 0.0327 |
| İY/MS 0/1 | 1 | 13 | 13 | 1 | 3 / 12 | %25.0 | %8.9 – %53.2 | %21.4 | %11.9 | 0.1904 |
| İY/MS 0/1 | 3 | 13 | 39 | 3 | 9 / 36 | %25.0 | %13.8 – %41.1 | %20.8 | %11.9 | 0.1889 |
| İY/MS 0/1 | 5 | 13 | 65 | 6 | 11 / 59 | %18.6 | %10.7 – %30.4 | %20.3 | %11.9 | 0.1501 |
| İY/MS 0/1 | 10 | 13 | 130 | 12 | 21 / 118 | %17.8 | %11.9 – %25.7 | %19.3 | %11.9 | 0.1447 |
| İY/MS 0/0 | 1 | 13 | 13 | 2 | 2 / 11 | %18.2 | %5.1 – %47.7 | %22.3 | %12.2 | 0.1425 |
| İY/MS 0/0 | 3 | 13 | 39 | 5 | 8 / 34 | %23.5 | %12.4 – %40.0 | %20.6 | %12.2 | 0.1776 |
| İY/MS 0/0 | 5 | 13 | 65 | 12 | 12 / 53 | %22.6 | %13.5 – %35.5 | %19.7 | %12.2 | 0.1738 |
| İY/MS 0/0 | 10 | 13 | 130 | 20 | 19 / 110 | %17.3 | %11.3 – %25.4 | %18.0 | %12.2 | 0.1386 |
| İY/MS 0/2 | 1 | 13 | 13 | 1 | 2 / 12 | %16.7 | %4.7 – %44.8 | %22.0 | %9.5 | 0.1440 |
| İY/MS 0/2 | 3 | 13 | 39 | 4 | 9 / 35 | %25.7 | %14.2 – %42.1 | %20.8 | %9.5 | 0.1980 |
| İY/MS 0/2 | 5 | 13 | 65 | 7 | 13 / 58 | %22.4 | %13.6 – %34.7 | %19.9 | %9.5 | 0.1760 |
| İY/MS 0/2 | 10 | 13 | 130 | 16 | 19 / 114 | %16.7 | %10.9 – %24.6 | %18.2 | %9.5 | 0.1366 |
| İY/MS 2/1 | 1 | 13 | 13 | 0 | 0 / 13 | %0.0 | %0.0 – %22.8 | %4.6 | %2.9 | 0.0021 |
| İY/MS 2/1 | 3 | 13 | 39 | 1 | 1 / 38 | %2.6 | %0.5 – %13.5 | %4.4 | %2.9 | 0.0263 |
| İY/MS 2/1 | 5 | 13 | 65 | 5 | 3 / 60 | %5.0 | %1.7 – %13.7 | %4.3 | %2.9 | 0.0478 |
| İY/MS 2/1 | 10 | 13 | 130 | 12 | 4 / 118 | %3.4 | %1.3 – %8.4 | %4.1 | %2.9 | 0.0329 |
| İY/MS 2/0 | 1 | 13 | 13 | 2 | 1 / 11 | %9.1 | %1.6 – %37.7 | %6.1 | %6.2 | 0.0832 |
| İY/MS 2/0 | 3 | 13 | 39 | 6 | 3 / 33 | %9.1 | %3.1 – %23.6 | %6.0 | %6.2 | 0.0833 |
| İY/MS 2/0 | 5 | 13 | 65 | 10 | 6 / 55 | %10.9 | %5.1 – %21.8 | %5.9 | %6.2 | 0.0994 |
| İY/MS 2/0 | 10 | 13 | 130 | 20 | 8 / 110 | %7.3 | %3.7 – %13.7 | %5.8 | %6.2 | 0.0675 |
| İY/MS 2/2 | 1 | 13 | 13 | 1 | 10 / 12 | %83.3 | %55.2 – %95.3 | %62.8 | %19.5 | 0.1483 |
| İY/MS 2/2 | 3 | 13 | 39 | 3 | 22 / 36 | %61.1 | %44.9 – %75.2 | %54.6 | %19.5 | 0.2086 |
| İY/MS 2/2 | 5 | 13 | 65 | 7 | 28 / 58 | %48.3 | %35.9 – %60.8 | %48.6 | %19.5 | 0.2001 |
| İY/MS 2/2 | 10 | 13 | 130 | 14 | 46 / 116 | %39.7 | %31.2 – %48.8 | %39.9 | %19.5 | 0.2052 |

### 2026-12-24 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %92.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %89.0 | Tuttu |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %73.1 | Tuttu |
| 4 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %46.1 | Eksik |
| 5 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %44.7 | Eksik |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %42.3 | Eksik |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %32.2 | Tuttu |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %32.1 | Eksik |
| 9 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %30.8 | Eksik |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %30.5 | Eksik |

</details>

<details><summary>MS X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %33.1 | Eksik |
| 2 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %30.9 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %30.1 | Eksik |
| 6 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %27.3 | Eksik |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %27.2 | Tutmadı |
| 8 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %26.4 | Eksik |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %25.3 | Eksik |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %24.9 | Tutmadı |

</details>

<details><summary>MS 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %93.4 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %62.4 | Eksik |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %56.9 | Eksik |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %55.9 | Tuttu |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %55.9 | Tutmadı |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %55.2 | Eksik |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %52.2 | Tuttu |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %51.8 | Tuttu |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %50.8 | Eksik |
| 10 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %40.6 | Eksik |

</details>

<details><summary>2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %64.5 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %58.5 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %53.7 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %47.1 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %41.1 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %36.2 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %35.5 | Eksik |

</details>

<details><summary>KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %65.3 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %59.2 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %51.4 | Eksik |
| 4 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %50.2 | Eksik |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %49.8 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %46.5 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %45.8 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %55.1 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %48.3 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %40.7 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %37.0 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %34.9 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %30.8 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %30.2 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %32.3 | Eksik |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %15.3 | Eksik |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %15.2 | Tutmadı |
| 4 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %13.8 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %13.7 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %9.4 | Eksik |
| 7 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %8.6 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %10.3 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.0 | Tutmadı |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.2 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.7 | Eksik |
| 5 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %5.6 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.2 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.0 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %39.5 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %35.3 | Tuttu |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %21.9 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %19.5 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %17.2 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %16.7 | Eksik |

</details>

<details><summary>İY 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %77.6 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %71.8 | Tuttu |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %54.0 | Tuttu |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %36.4 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %34.1 | Eksik |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %32.1 | Eksik |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %27.5 | Tuttu |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %27.4 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %25.4 | Eksik |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %24.7 | Eksik |

</details>

<details><summary>İY X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %48.6 | Eksik |
| 2 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %48.4 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %46.2 | Eksik |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %45.8 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %45.6 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %42.7 | Eksik |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %41.2 | Eksik |
| 8 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %41.1 | Eksik |
| 9 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %41.1 | Tutmadı |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %40.8 | Tutmadı |

</details>

<details><summary>İY 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %77.3 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %44.2 | Eksik |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %40.5 | Eksik |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %40.4 | Tutmadı |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %39.8 | Tuttu |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %39.1 | Eksik |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.9 | Tuttu |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %37.6 | Tuttu |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %37.0 | Eksik |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %31.4 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %43.5 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.8 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %35.4 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.1 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %27.5 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %24.5 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %24.0 | Eksik |

</details>

<details><summary>İY KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %26.9 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %22.9 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %18.8 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %17.3 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %16.8 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %14.9 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %14.6 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %10.0 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %7.2 | Tutmadı |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %4.8 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.1 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %3.9 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %3.1 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %2.9 | Eksik |

</details>

<details><summary>5.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %11.4 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.1 | Tutmadı |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %6.1 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.2 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %2.9 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %2.1 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %2.0 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %17.3 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.3 | Tutmadı |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %7.5 | Eksik |
| 4 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %6.6 | Eksik |
| 5 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %6.6 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.0 | Eksik |
| 7 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %4.8 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %14.3 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %12.8 | Tutmadı |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %10.9 | Eksik |
| 4 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %10.7 | Eksik |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %10.6 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %9.9 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %9.7 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %19.7 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %17.7 | Tuttu |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %15.5 | Eksik |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %11.9 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %9.2 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %8.0 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %7.7 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %75.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %69.3 | Tuttu |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %49.3 | Tuttu |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %27.3 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %26.9 | Eksik |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %24.5 | Eksik |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %18.4 | Tuttu |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %18.3 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %16.9 | Eksik |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %16.9 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %6.1 | Eksik |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.1 | Eksik |
| 3 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %6.0 | Tutmadı |
| 4 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %6.0 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.9 | Eksik |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %5.9 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.7 | Eksik |
| 8 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %5.6 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %5.5 | Tutmadı |
| 10 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %5.4 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %4.2 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %3.8 | Tutmadı |
| 3 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %3.7 | Tutmadı |
| 4 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %3.6 | Eksik |
| 5 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %3.5 | Eksik |
| 6 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %3.5 | Tutmadı |
| 7 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %3.4 | Tutmadı |
| 8 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %3.4 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %3.2 | Eksik |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %3.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %20.0 | Tutmadı |
| 2 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %16.6 | Eksik |
| 3 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %15.6 | Tutmadı |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %15.4 | Eksik |
| 5 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %13.7 | Eksik |
| 6 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %13.1 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %12.2 | Eksik |
| 8 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %11.9 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %11.6 | Eksik |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %11.3 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %21.7 | Eksik |
| 2 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %21.6 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %20.0 | Eksik |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %19.5 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %19.1 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %16.2 | Eksik |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %15.5 | Eksik |
| 8 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %15.4 | Tutmadı |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %14.7 | Eksik |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %14.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %20.2 | Eksik |
| 2 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %19.3 | Eksik |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %19.2 | Eksik |
| 4 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %19.0 | Tutmadı |
| 5 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %18.4 | Tuttu |
| 6 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %17.7 | Tutmadı |
| 7 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %17.6 | Eksik |
| 8 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %16.9 | Tutmadı |
| 9 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %14.8 | Eksik |
| 10 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %14.8 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %4.2 | Tutmadı |
| 2 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %3.9 | Eksik |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %3.8 | Tutmadı |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %3.7 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %2.5 | Eksik |
| 6 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %2.5 | Tutmadı |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %2.4 | Eksik |
| 8 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %2.4 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %2.1 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %1.9 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %5.9 | Eksik |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %5.8 | Eksik |
| 3 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %5.8 | Tutmadı |
| 4 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %5.8 | Eksik |
| 5 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %5.6 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.6 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.5 | Eksik |
| 8 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %5.4 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %5.3 | Tutmadı |
| 10 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %5.2 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %75.7 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %38.5 | Eksik |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %34.2 | Eksik |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %33.8 | Tutmadı |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %33.4 | Tutmadı |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %31.5 | Tuttu |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %30.6 | Tuttu |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %29.9 | Eksik |
| 10 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %23.2 | Eksik |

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
