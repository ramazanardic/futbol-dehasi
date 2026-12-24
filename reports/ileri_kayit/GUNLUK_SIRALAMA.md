# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-24

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 12 | 12 | 3 | 7 / 9 | %77.8 | %45.3 – %93.7 | %90.4 | %43.0 | 0.1821 |
| MS 1 | 3 | 12 | 36 | 3 | 29 / 33 | %87.9 | %72.7 – %95.2 | %85.7 | %43.0 | 0.1060 |
| MS 1 | 5 | 12 | 60 | 4 | 46 / 56 | %82.1 | %70.2 – %90.0 | %81.5 | %43.0 | 0.1365 |
| MS 1 | 10 | 12 | 120 | 11 | 81 / 109 | %74.3 | %65.4 – %81.6 | %74.4 | %43.0 | 0.1611 |
| MS X | 1 | 12 | 12 | 3 | 5 / 9 | %55.6 | %26.7 – %81.1 | %34.3 | %24.1 | 0.2877 |
| MS X | 3 | 12 | 36 | 4 | 13 / 32 | %40.6 | %25.5 – %57.7 | %33.0 | %24.1 | 0.2465 |
| MS X | 5 | 12 | 60 | 7 | 15 / 53 | %28.3 | %18.0 – %41.6 | %32.5 | %24.1 | 0.2019 |
| MS X | 10 | 12 | 120 | 13 | 32 / 107 | %29.9 | %22.1 – %39.2 | %31.0 | %24.1 | 0.2080 |
| MS 2 | 1 | 12 | 12 | 1 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.9 | 0.0151 |
| MS 2 | 3 | 12 | 36 | 3 | 29 / 33 | %87.9 | %72.7 – %95.2 | %82.3 | %32.9 | 0.1030 |
| MS 2 | 5 | 12 | 60 | 3 | 44 / 57 | %77.2 | %64.8 – %86.2 | %76.2 | %32.9 | 0.1497 |
| MS 2 | 10 | 12 | 120 | 8 | 72 / 112 | %64.3 | %55.1 – %72.6 | %66.6 | %32.9 | 0.1934 |
| 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %79.1 | %54.4 | 0.1992 |
| 2.5 Üst | 3 | 12 | 36 | 0 | 26 / 36 | %72.2 | %56.0 – %84.2 | %75.5 | %54.4 | 0.2013 |
| 2.5 Üst | 5 | 12 | 60 | 0 | 43 / 60 | %71.7 | %59.2 – %81.5 | %73.1 | %54.4 | 0.2076 |
| 2.5 Üst | 10 | 12 | 120 | 5 | 76 / 115 | %66.1 | %57.0 – %74.1 | %69.1 | %54.4 | 0.2169 |
| KG Var | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %66.8 | %55.7 | 0.2384 |
| KG Var | 3 | 12 | 36 | 1 | 22 / 35 | %62.9 | %46.3 – %76.8 | %65.7 | %55.7 | 0.2413 |
| KG Var | 5 | 12 | 60 | 1 | 38 / 59 | %64.4 | %51.7 – %75.4 | %64.9 | %55.7 | 0.2392 |
| KG Var | 10 | 12 | 120 | 9 | 67 / 111 | %60.4 | %51.1 – %69.0 | %62.5 | %55.7 | 0.2382 |
| 2.5 Üst & KG Var | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %58.0 | %43.5 | 0.2402 |
| 2.5 Üst & KG Var | 3 | 12 | 36 | 1 | 22 / 35 | %62.9 | %46.3 – %76.8 | %56.8 | %43.5 | 0.2560 |
| 2.5 Üst & KG Var | 5 | 12 | 60 | 2 | 34 / 58 | %58.6 | %45.8 – %70.4 | %55.6 | %43.5 | 0.2461 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 7 | 60 / 113 | %53.1 | %43.9 – %62.0 | %52.7 | %43.5 | 0.2527 |
| MS 1 & 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %69.6 | %26.2 | 0.2063 |
| MS 1 & 2.5 Üst | 3 | 12 | 36 | 1 | 21 / 35 | %60.0 | %43.6 – %74.4 | %62.1 | %26.2 | 0.2383 |
| MS 1 & 2.5 Üst | 5 | 12 | 60 | 2 | 31 / 58 | %53.4 | %40.8 – %65.7 | %57.4 | %26.2 | 0.2312 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 5 | 50 / 115 | %43.5 | %34.8 – %52.6 | %49.7 | %26.2 | 0.2185 |
| MS X & 2.5 Üst | 1 | 12 | 12 | 0 | 1 / 12 | %8.3 | %1.5 – %35.4 | %10.2 | %7.9 | 0.0748 |
| MS X & 2.5 Üst | 3 | 12 | 36 | 1 | 1 / 35 | %2.9 | %0.5 – %14.5 | %9.8 | %7.9 | 0.0318 |
| MS X & 2.5 Üst | 5 | 12 | 60 | 1 | 6 / 59 | %10.2 | %4.7 – %20.5 | %9.5 | %7.9 | 0.0896 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 8 | 12 / 112 | %10.7 | %6.2 – %17.8 | %8.9 | %7.9 | 0.0959 |
| MS 2 & 2.5 Üst | 1 | 12 | 12 | 0 | 10 / 12 | %83.3 | %55.2 – %95.3 | %64.0 | %20.3 | 0.1847 |
| MS 2 & 2.5 Üst | 3 | 12 | 36 | 0 | 23 / 36 | %63.9 | %47.6 – %77.5 | %55.6 | %20.3 | 0.2319 |
| MS 2 & 2.5 Üst | 5 | 12 | 60 | 0 | 34 / 60 | %56.7 | %44.1 – %68.4 | %50.8 | %20.3 | 0.2344 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 4 | 48 / 116 | %41.4 | %32.8 – %50.5 | %42.3 | %20.3 | 0.2138 |
| İY 1 | 1 | 12 | 12 | 3 | 6 / 9 | %66.7 | %35.4 – %87.9 | %72.3 | %34.9 | 0.2247 |
| İY 1 | 3 | 12 | 36 | 3 | 23 / 33 | %69.7 | %52.7 – %82.6 | %66.2 | %34.9 | 0.2225 |
| İY 1 | 5 | 12 | 60 | 5 | 39 / 55 | %70.9 | %57.9 – %81.2 | %62.5 | %34.9 | 0.2185 |
| İY 1 | 10 | 12 | 120 | 12 | 63 / 108 | %58.3 | %48.9 – %67.2 | %56.5 | %34.9 | 0.2223 |
| İY X | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %50.0 | %36.6 | 0.2329 |
| İY X | 3 | 12 | 36 | 5 | 20 / 31 | %64.5 | %46.9 – %78.9 | %48.8 | %36.6 | 0.2455 |
| İY X | 5 | 12 | 60 | 10 | 28 / 50 | %56.0 | %42.3 – %68.8 | %47.9 | %36.6 | 0.2398 |
| İY X | 10 | 12 | 120 | 20 | 51 / 100 | %51.0 | %41.3 – %60.6 | %46.4 | %36.6 | 0.2440 |
| İY 2 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %28.5 | 0.1955 |
| İY 2 | 3 | 12 | 36 | 3 | 22 / 33 | %66.7 | %49.6 – %80.2 | %62.3 | %28.5 | 0.2058 |
| İY 2 | 5 | 12 | 60 | 3 | 34 / 57 | %59.6 | %46.7 – %71.4 | %56.7 | %28.5 | 0.2159 |
| İY 2 | 10 | 12 | 120 | 9 | 59 / 111 | %53.2 | %43.9 – %62.2 | %49.2 | %28.5 | 0.2273 |
| İY 1.5 Üst | 1 | 12 | 12 | 0 | 7 / 12 | %58.3 | %32.0 – %80.7 | %56.6 | %37.3 | 0.2672 |
| İY 1.5 Üst | 3 | 12 | 36 | 1 | 18 / 35 | %51.4 | %35.6 – %67.0 | %52.9 | %37.3 | 0.2527 |
| İY 1.5 Üst | 5 | 12 | 60 | 2 | 27 / 58 | %46.6 | %34.3 – %59.2 | %50.7 | %37.3 | 0.2558 |
| İY 1.5 Üst | 10 | 12 | 120 | 7 | 51 / 113 | %45.1 | %36.3 – %54.3 | %47.4 | %37.3 | 0.2518 |
| İY KG Var | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %28.5 | %21.0 | 0.1800 |
| İY KG Var | 3 | 12 | 36 | 4 | 9 / 32 | %28.1 | %15.6 – %45.4 | %27.8 | %21.0 | 0.2194 |
| İY KG Var | 5 | 12 | 60 | 5 | 15 / 55 | %27.3 | %17.3 – %40.2 | %27.2 | %21.0 | 0.2053 |
| İY KG Var | 10 | 12 | 120 | 12 | 27 / 108 | %25.0 | %17.8 – %33.9 | %25.6 | %21.0 | 0.1922 |
| İki Yarıda KG Var | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %11.2 | %5.9 | 0.0133 |
| İki Yarıda KG Var | 3 | 12 | 36 | 4 | 2 / 32 | %6.2 | %1.7 – %20.1 | %10.6 | %5.9 | 0.0629 |
| İki Yarıda KG Var | 5 | 12 | 60 | 5 | 5 / 55 | %9.1 | %3.9 – %19.6 | %10.2 | %5.9 | 0.0838 |
| İki Yarıda KG Var | 10 | 12 | 120 | 12 | 8 / 108 | %7.4 | %3.8 – %13.9 | %9.1 | %5.9 | 0.0696 |
| 5.5 Üst | 1 | 12 | 12 | 0 | 2 / 12 | %16.7 | %4.7 – %44.8 | %24.4 | %8.3 | 0.1509 |
| 5.5 Üst | 3 | 12 | 36 | 0 | 10 / 36 | %27.8 | %15.8 – %44.0 | %20.7 | %8.3 | 0.2087 |
| 5.5 Üst | 5 | 12 | 60 | 0 | 11 / 60 | %18.3 | %10.6 – %29.9 | %18.6 | %8.3 | 0.1463 |
| 5.5 Üst | 10 | 12 | 120 | 5 | 19 / 115 | %16.5 | %10.8 – %24.4 | %15.5 | %8.3 | 0.1335 |
| İY 1 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 2 / 5 | %40.0 | %11.8 – %76.9 | %38.8 | %11.6 | 0.2040 |
| İY 1 & İY 1.5 Üst | 3 | 5 | 15 | 1 | 3 / 14 | %21.4 | %7.6 – %47.6 | %33.0 | %11.6 | 0.1573 |
| İY 1 & İY 1.5 Üst | 5 | 5 | 25 | 1 | 3 / 24 | %12.5 | %4.3 – %31.0 | %28.5 | %11.6 | 0.1154 |
| İY 1 & İY 1.5 Üst | 10 | 5 | 50 | 5 | 7 / 45 | %15.6 | %7.7 – %28.8 | %23.7 | %11.6 | 0.1303 |
| İY X & İY 1.5 Üst | 1 | 5 | 5 | 0 | 0 / 5 | %0.0 | %0.0 – %43.4 | %14.0 | %9.9 | 0.0196 |
| İY X & İY 1.5 Üst | 3 | 5 | 15 | 1 | 1 / 14 | %7.1 | %1.3 – %31.5 | %13.7 | %9.9 | 0.0715 |
| İY X & İY 1.5 Üst | 5 | 5 | 25 | 1 | 3 / 24 | %12.5 | %4.3 – %31.0 | %13.5 | %9.9 | 0.1113 |
| İY X & İY 1.5 Üst | 10 | 5 | 50 | 4 | 5 / 46 | %10.9 | %4.7 – %23.0 | %12.9 | %9.9 | 0.0985 |
| İY 2 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.1 | %12.2 | 0.3637 |
| İY 2 & İY 1.5 Üst | 3 | 5 | 15 | 0 | 6 / 15 | %40.0 | %19.8 – %64.3 | %27.4 | %12.2 | 0.2515 |
| İY 2 & İY 1.5 Üst | 5 | 5 | 25 | 0 | 9 / 25 | %36.0 | %20.2 – %55.5 | %24.3 | %12.2 | 0.2292 |
| İY 2 & İY 1.5 Üst | 10 | 5 | 50 | 3 | 13 / 47 | %27.7 | %16.9 – %41.8 | %19.5 | %12.2 | 0.1941 |
| İY/MS 1/1 | 1 | 12 | 12 | 3 | 6 / 9 | %66.7 | %35.4 – %87.9 | %70.3 | %25.4 | 0.2230 |
| İY/MS 1/1 | 3 | 12 | 36 | 3 | 23 / 33 | %69.7 | %52.7 – %82.6 | %63.5 | %25.4 | 0.2270 |
| İY/MS 1/1 | 5 | 12 | 60 | 4 | 36 / 56 | %64.3 | %51.2 – %75.5 | %58.9 | %25.4 | 0.2324 |
| İY/MS 1/1 | 10 | 12 | 120 | 12 | 57 / 108 | %52.8 | %43.4 – %61.9 | %52.1 | %25.4 | 0.2266 |
| İY/MS 1/0 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %6.3 | %6.2 | 0.1784 |
| İY/MS 1/0 | 3 | 12 | 36 | 5 | 2 / 31 | %6.5 | %1.8 – %20.7 | %6.3 | %6.2 | 0.0602 |
| İY/MS 1/0 | 5 | 12 | 60 | 7 | 2 / 53 | %3.8 | %1.0 – %12.8 | %6.2 | %6.2 | 0.0368 |
| İY/MS 1/0 | 10 | 12 | 120 | 16 | 6 / 104 | %5.8 | %2.7 – %12.0 | %6.1 | %6.2 | 0.0543 |
| İY/MS 1/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.3 | 0.1846 |
| İY/MS 1/2 | 3 | 12 | 36 | 4 | 2 / 32 | %6.2 | %1.7 – %20.1 | %4.4 | %3.3 | 0.0590 |
| İY/MS 1/2 | 5 | 12 | 60 | 6 | 4 / 54 | %7.4 | %2.9 – %17.6 | %4.3 | %3.3 | 0.0695 |
| İY/MS 1/2 | 10 | 12 | 120 | 10 | 4 / 110 | %3.6 | %1.4 – %9.0 | %4.0 | %3.3 | 0.0348 |
| İY/MS 0/1 | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %21.9 | %15.1 | 0.0481 |
| İY/MS 0/1 | 3 | 12 | 36 | 3 | 6 / 33 | %18.2 | %8.6 – %34.4 | %21.1 | %15.1 | 0.1510 |
| İY/MS 0/1 | 5 | 12 | 60 | 7 | 11 / 53 | %20.8 | %12.0 – %33.5 | %20.6 | %15.1 | 0.1659 |
| İY/MS 0/1 | 10 | 12 | 120 | 12 | 19 / 108 | %17.6 | %11.6 – %25.8 | %19.6 | %15.1 | 0.1456 |
| İY/MS 0/0 | 1 | 12 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %23.0 | %12.2 | 0.2247 |
| İY/MS 0/0 | 3 | 12 | 36 | 6 | 8 / 30 | %26.7 | %14.2 – %44.4 | %21.9 | %12.2 | 0.1935 |
| İY/MS 0/0 | 5 | 12 | 60 | 10 | 9 / 50 | %18.0 | %9.8 – %30.8 | %21.3 | %12.2 | 0.1449 |
| İY/MS 0/0 | 10 | 12 | 120 | 19 | 19 / 101 | %18.8 | %12.4 – %27.5 | %19.8 | %12.2 | 0.1511 |
| İY/MS 0/2 | 1 | 12 | 12 | 1 | 1 / 11 | %9.1 | %1.6 – %37.7 | %22.6 | %9.3 | 0.1006 |
| İY/MS 0/2 | 3 | 12 | 36 | 4 | 7 / 32 | %21.9 | %11.0 – %38.8 | %21.5 | %9.3 | 0.1718 |
| İY/MS 0/2 | 5 | 12 | 60 | 4 | 12 / 56 | %21.4 | %12.7 – %33.8 | %20.7 | %9.3 | 0.1700 |
| İY/MS 0/2 | 10 | 12 | 120 | 11 | 23 / 109 | %21.1 | %14.5 – %29.7 | %19.5 | %9.3 | 0.1669 |
| İY/MS 2/1 | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %4.5 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 12 | 36 | 8 | 0 / 28 | %0.0 | %0.0 – %12.1 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 5 | 12 | 60 | 9 | 0 / 51 | %0.0 | %0.0 – %7.0 | %4.3 | %2.6 | 0.0018 |
| İY/MS 2/1 | 10 | 12 | 120 | 14 | 5 / 106 | %4.7 | %2.0 – %10.6 | %4.0 | %2.6 | 0.0452 |
| İY/MS 2/0 | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %6.1 | %5.9 | 0.0037 |
| İY/MS 2/0 | 3 | 12 | 36 | 5 | 3 / 31 | %9.7 | %3.3 – %24.9 | %6.0 | %5.9 | 0.0886 |
| İY/MS 2/0 | 5 | 12 | 60 | 6 | 3 / 54 | %5.6 | %1.9 – %15.1 | %6.0 | %5.9 | 0.0523 |
| İY/MS 2/0 | 10 | 12 | 120 | 16 | 6 / 104 | %5.8 | %2.7 – %12.0 | %5.9 | %5.9 | 0.0543 |
| İY/MS 2/2 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %67.6 | %20.0 | 0.1963 |
| İY/MS 2/2 | 3 | 12 | 36 | 3 | 20 / 33 | %60.6 | %43.7 – %75.3 | %59.2 | %20.0 | 0.2155 |
| İY/MS 2/2 | 5 | 12 | 60 | 3 | 30 / 57 | %52.6 | %39.9 – %65.0 | %52.7 | %20.0 | 0.2169 |
| İY/MS 2/2 | 10 | 12 | 120 | 10 | 48 / 110 | %43.6 | %34.7 – %53.0 | %44.1 | %20.0 | 0.2172 |

### 2026-12-24 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %92.8 | Tuttu |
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
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %33.1 | Tutmadı |
| 6 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %32.8 | Tuttu |
| 8 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %32.6 | Tuttu |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %31.9 | Tutmadı |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %31.9 | Tutmadı |

</details>

<details><summary>MS 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %93.4 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %68.5 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %67.3 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %55.2 | Tutmadı |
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
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %47.1 | Tuttu |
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
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %50.2 | Tutmadı |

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
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %37.0 | Tuttu |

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
| 8 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %15.3 | Tutmadı |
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
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.2 | Tutmadı |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.7 | Tuttu |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %36.7 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %35.3 | Tuttu |
| 3 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %33.6 | Tuttu |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.9 | Tutmadı |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %31.9 | Tutmadı |
| 6 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %30.5 | Tuttu |
| 7 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %19.5 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %18.1 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %18.1 | Tutmadı |
| 10 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %18.0 | Tutmadı |

</details>

<details><summary>İY 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %77.6 | Tuttu |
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
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %48.4 | Tuttu |
| 6 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %48.4 | Tuttu |
| 7 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %48.1 | Tuttu |
| 8 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %47.6 | Tuttu |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %46.2 | Tutmadı |
| 10 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %45.8 | Tutmadı |

</details>

<details><summary>İY 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %77.3 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %48.1 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %47.8 | Eksik |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %40.1 | Tuttu |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %39.1 | Tutmadı |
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
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.1 | Tuttu |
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
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %17.3 | Tutmadı |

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
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.1 | Tutmadı |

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
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.2 | Tutmadı |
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
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %7.5 | Tutmadı |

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
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %10.7 | Tutmadı |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %10.6 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %18.4 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %17.7 | Tuttu |
| 3 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %16.8 | Tutmadı |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %15.9 | Tutmadı |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %15.5 | Tutmadı |
| 6 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %15.2 | Tuttu |
| 7 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %9.2 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %9.0 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %8.7 | Tutmadı |
| 10 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %8.4 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %75.8 | Tuttu |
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
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.1 | Tutmadı |
| 4 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %6.0 | Eksik |
| 5 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %6.0 | Tutmadı |
| 6 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %5.9 | Tutmadı |
| 7 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.9 | Tutmadı |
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
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %3.2 | Tutmadı |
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
| 10 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %13.1 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %24.4 | Tutmadı |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %22.8 | Tuttu |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %22.6 | Tutmadı |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %22.5 | Tutmadı |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %21.7 | Tutmadı |
| 6 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %21.6 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %21.3 | Tuttu |
| 8 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %21.0 | Tutmadı |
| 9 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %20.2 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %20.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %21.7 | Eksik |
| 2 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %20.9 | Eksik |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %19.3 | Tutmadı |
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
| 4 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %3.9 | Tutmadı |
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
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %5.8 | Tutmadı |
| 4 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.8 | Eksik |
| 5 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %5.7 | Tutmadı |
| 6 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %5.6 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %5.6 | Tutmadı |
| 8 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.6 | Tutmadı |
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
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %32.8 | Tutmadı |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %31.5 | Tuttu |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %30.2 | Tutmadı |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %28.5 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %27.2 | Tuttu |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %25.3 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-24

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 13 | 13 | 0 | 12 / 13 | %92.3 | %66.7 – %98.6 | %88.3 | %42.5 | 0.0731 |
| MS 1 | 3 | 13 | 39 | 0 | 35 / 39 | %89.7 | %76.4 – %95.9 | %84.0 | %42.5 | 0.0959 |
| MS 1 | 5 | 13 | 65 | 0 | 52 / 65 | %80.0 | %68.7 – %87.9 | %79.1 | %42.5 | 0.1429 |
| MS 1 | 10 | 13 | 130 | 3 | 92 / 127 | %72.4 | %64.1 – %79.5 | %71.2 | %42.5 | 0.1698 |
| MS X | 1 | 13 | 13 | 2 | 5 / 11 | %45.5 | %21.3 – %72.0 | %33.2 | %24.8 | 0.2689 |
| MS X | 3 | 13 | 39 | 4 | 14 / 35 | %40.0 | %25.6 – %56.4 | %31.6 | %24.8 | 0.2491 |
| MS X | 5 | 13 | 65 | 7 | 24 / 58 | %41.4 | %29.6 – %54.2 | %30.7 | %24.8 | 0.2545 |
| MS X | 10 | 13 | 130 | 8 | 45 / 122 | %36.9 | %28.8 – %45.7 | %29.1 | %24.8 | 0.2381 |
| MS 2 | 1 | 13 | 13 | 1 | 11 / 12 | %91.7 | %64.6 – %98.5 | %84.2 | %32.7 | 0.0594 |
| MS 2 | 3 | 13 | 39 | 1 | 31 / 38 | %81.6 | %66.6 – %90.8 | %76.8 | %32.7 | 0.1328 |
| MS 2 | 5 | 13 | 65 | 4 | 44 / 61 | %72.1 | %59.8 – %81.8 | %71.1 | %32.7 | 0.1553 |
| MS 2 | 10 | 13 | 130 | 6 | 71 / 124 | %57.3 | %48.5 – %65.6 | %61.0 | %32.7 | 0.2015 |
| 2.5 Üst | 1 | 13 | 13 | 0 | 10 / 13 | %76.9 | %49.7 – %91.8 | %79.6 | %54.8 | 0.1852 |
| 2.5 Üst | 3 | 13 | 39 | 1 | 27 / 38 | %71.1 | %55.2 – %83.0 | %75.5 | %54.8 | 0.2115 |
| 2.5 Üst | 5 | 13 | 65 | 2 | 43 / 63 | %68.3 | %56.0 – %78.4 | %72.6 | %54.8 | 0.2202 |
| 2.5 Üst | 10 | 12 | 120 | 5 | 76 / 115 | %66.1 | %57.0 – %74.1 | %70.2 | %54.4 | 0.2236 |
| KG Var | 1 | 13 | 13 | 2 | 6 / 11 | %54.5 | %28.0 – %78.7 | %69.1 | %54.1 | 0.2790 |
| KG Var | 3 | 13 | 39 | 4 | 24 / 35 | %68.6 | %52.0 – %81.4 | %66.3 | %54.1 | 0.2197 |
| KG Var | 5 | 13 | 65 | 4 | 34 / 61 | %55.7 | %43.3 – %67.5 | %64.7 | %54.1 | 0.2532 |
| KG Var | 10 | 12 | 120 | 7 | 73 / 113 | %64.6 | %55.4 – %72.8 | %63.0 | %54.0 | 0.2359 |
| 2.5 Üst & KG Var | 1 | 13 | 13 | 2 | 7 / 11 | %63.6 | %35.4 – %84.8 | %60.8 | %40.9 | 0.2542 |
| 2.5 Üst & KG Var | 3 | 13 | 39 | 3 | 19 / 36 | %52.8 | %37.0 – %68.0 | %57.8 | %40.9 | 0.2593 |
| 2.5 Üst & KG Var | 5 | 13 | 65 | 4 | 30 / 61 | %49.2 | %37.1 – %61.4 | %55.7 | %40.9 | 0.2590 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 6 | 59 / 114 | %51.8 | %42.7 – %60.7 | %53.8 | %40.6 | 0.2589 |
| MS 1 & 2.5 Üst | 1 | 13 | 13 | 0 | 8 / 13 | %61.5 | %35.5 – %82.3 | %66.6 | %24.6 | 0.2201 |
| MS 1 & 2.5 Üst | 3 | 13 | 39 | 0 | 20 / 39 | %51.3 | %36.2 – %66.1 | %59.1 | %24.6 | 0.2275 |
| MS 1 & 2.5 Üst | 5 | 13 | 65 | 1 | 32 / 64 | %50.0 | %38.1 – %61.9 | %54.9 | %24.6 | 0.2330 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 4 | 51 / 116 | %44.0 | %35.3 – %53.0 | %49.7 | %24.7 | 0.2185 |
| MS X & 2.5 Üst | 1 | 13 | 13 | 2 | 4 / 11 | %36.4 | %15.2 – %64.6 | %10.9 | %8.1 | 0.2974 |
| MS X & 2.5 Üst | 3 | 13 | 39 | 4 | 6 / 35 | %17.1 | %8.1 – %32.7 | %9.9 | %8.1 | 0.1462 |
| MS X & 2.5 Üst | 5 | 13 | 65 | 4 | 11 / 61 | %18.0 | %10.4 – %29.5 | %9.5 | %8.1 | 0.1542 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 8 | 15 / 112 | %13.4 | %8.3 – %20.9 | %8.8 | %7.9 | 0.1162 |
| MS 2 & 2.5 Üst | 1 | 13 | 13 | 0 | 10 / 13 | %76.9 | %49.7 – %91.8 | %61.4 | %22.1 | 0.1788 |
| MS 2 & 2.5 Üst | 3 | 13 | 39 | 0 | 23 / 39 | %59.0 | %43.4 – %72.9 | %51.6 | %22.1 | 0.1972 |
| MS 2 & 2.5 Üst | 5 | 13 | 65 | 1 | 36 / 64 | %56.2 | %44.1 – %67.7 | %46.0 | %22.1 | 0.2180 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 5 | 51 / 115 | %44.3 | %35.6 – %53.5 | %38.9 | %21.8 | 0.2064 |
| İY 1 | 1 | 13 | 13 | 0 | 10 / 13 | %76.9 | %49.7 – %91.8 | %69.9 | %37.7 | 0.1790 |
| İY 1 | 3 | 13 | 39 | 0 | 28 / 39 | %71.8 | %56.2 – %83.5 | %64.7 | %37.7 | 0.2158 |
| İY 1 | 5 | 13 | 65 | 0 | 43 / 65 | %66.2 | %54.0 – %76.5 | %60.2 | %37.7 | 0.2280 |
| İY 1 | 10 | 13 | 130 | 3 | 75 / 127 | %59.1 | %50.4 – %67.2 | %53.9 | %37.7 | 0.2299 |
| İY X | 1 | 13 | 13 | 2 | 5 / 11 | %45.5 | %21.3 – %72.0 | %49.2 | %33.8 | 0.2318 |
| İY X | 3 | 13 | 39 | 4 | 18 / 35 | %51.4 | %35.6 – %67.0 | %47.4 | %33.8 | 0.2377 |
| İY X | 5 | 13 | 65 | 10 | 27 / 55 | %49.1 | %36.4 – %61.9 | %46.5 | %33.8 | 0.2417 |
| İY X | 10 | 13 | 130 | 13 | 51 / 117 | %43.6 | %34.9 – %52.6 | %44.4 | %33.8 | 0.2353 |
| İY 2 | 1 | 13 | 13 | 1 | 11 / 12 | %91.7 | %64.6 – %98.5 | %65.7 | %28.4 | 0.1250 |
| İY 2 | 3 | 13 | 39 | 1 | 26 / 38 | %68.4 | %52.5 – %80.9 | %57.5 | %28.4 | 0.1986 |
| İY 2 | 5 | 13 | 65 | 5 | 35 / 60 | %58.3 | %45.7 – %69.9 | %52.8 | %28.4 | 0.2107 |
| İY 2 | 10 | 13 | 130 | 8 | 59 / 122 | %48.4 | %39.7 – %57.1 | %45.4 | %28.4 | 0.2201 |
| İY 1.5 Üst | 1 | 13 | 13 | 0 | 7 / 13 | %53.8 | %29.1 – %76.8 | %56.9 | %34.8 | 0.2671 |
| İY 1.5 Üst | 3 | 13 | 39 | 0 | 18 / 39 | %46.2 | %31.6 – %61.4 | %52.8 | %34.8 | 0.2459 |
| İY 1.5 Üst | 5 | 13 | 65 | 2 | 27 / 63 | %42.9 | %31.4 – %55.1 | %50.6 | %34.8 | 0.2511 |
| İY 1.5 Üst | 10 | 12 | 120 | 6 | 44 / 114 | %38.6 | %30.2 – %47.8 | %48.4 | %34.4 | 0.2391 |
| İY KG Var | 1 | 13 | 13 | 2 | 2 / 11 | %18.2 | %5.1 – %47.7 | %30.6 | %17.1 | 0.1656 |
| İY KG Var | 3 | 13 | 39 | 4 | 9 / 35 | %25.7 | %14.2 – %42.1 | %28.8 | %17.1 | 0.1952 |
| İY KG Var | 5 | 13 | 65 | 5 | 13 / 60 | %21.7 | %13.1 – %33.6 | %27.7 | %17.1 | 0.1712 |
| İY KG Var | 10 | 12 | 120 | 7 | 25 / 113 | %22.1 | %15.5 – %30.6 | %26.4 | %16.9 | 0.1724 |
| İki Yarıda KG Var | 1 | 13 | 13 | 2 | 1 / 11 | %9.1 | %1.6 – %37.7 | %12.7 | %5.2 | 0.0803 |
| İki Yarıda KG Var | 3 | 13 | 39 | 4 | 5 / 35 | %14.3 | %6.3 – %29.4 | %11.3 | %5.2 | 0.1262 |
| İki Yarıda KG Var | 5 | 13 | 65 | 5 | 6 / 60 | %10.0 | %4.7 – %20.1 | %10.6 | %5.2 | 0.0914 |
| İki Yarıda KG Var | 10 | 12 | 120 | 7 | 9 / 113 | %8.0 | %4.2 – %14.4 | %9.6 | %5.3 | 0.0749 |
| 5.5 Üst | 1 | 13 | 13 | 0 | 4 / 13 | %30.8 | %12.7 – %57.6 | %24.9 | %8.5 | 0.2276 |
| 5.5 Üst | 3 | 13 | 39 | 1 | 8 / 38 | %21.1 | %11.1 – %36.3 | %20.7 | %8.5 | 0.1567 |
| 5.5 Üst | 5 | 13 | 65 | 2 | 12 / 63 | %19.0 | %11.2 – %30.4 | %18.4 | %8.5 | 0.1468 |
| 5.5 Üst | 10 | 12 | 120 | 5 | 20 / 115 | %17.4 | %11.5 – %25.3 | %16.1 | %8.6 | 0.1424 |
| İY 1 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 3 / 5 | %60.0 | %23.1 – %88.2 | %35.9 | %12.9 | 0.3188 |
| İY 1 & İY 1.5 Üst | 3 | 5 | 15 | 0 | 3 / 15 | %20.0 | %7.0 – %45.2 | %29.6 | %12.9 | 0.1609 |
| İY 1 & İY 1.5 Üst | 5 | 5 | 25 | 2 | 4 / 23 | %17.4 | %7.0 – %37.1 | %27.1 | %12.9 | 0.1413 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 4 | 6 / 36 | %16.7 | %7.9 – %31.9 | %24.7 | %11.5 | 0.1343 |
| İY X & İY 1.5 Üst | 1 | 5 | 5 | 0 | 0 / 5 | %0.0 | %0.0 – %43.4 | %14.3 | %7.5 | 0.0206 |
| İY X & İY 1.5 Üst | 3 | 5 | 15 | 2 | 1 / 13 | %7.7 | %1.4 – %33.3 | %13.4 | %7.5 | 0.0765 |
| İY X & İY 1.5 Üst | 5 | 5 | 25 | 3 | 1 / 22 | %4.5 | %0.8 – %21.8 | %13.1 | %7.5 | 0.0519 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 4 | 3 / 36 | %8.3 | %2.9 – %21.8 | %12.7 | %6.9 | 0.0793 |
| İY 2 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 2 / 5 | %40.0 | %11.8 – %76.9 | %28.5 | %12.9 | 0.2387 |
| İY 2 & İY 1.5 Üst | 3 | 5 | 15 | 0 | 5 / 15 | %33.3 | %15.2 – %58.3 | %21.0 | %12.9 | 0.2189 |
| İY 2 & İY 1.5 Üst | 5 | 5 | 25 | 0 | 6 / 25 | %24.0 | %11.5 – %43.4 | %17.7 | %12.9 | 0.1645 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 5 | 9 / 35 | %25.7 | %14.2 – %42.1 | %14.5 | %12.6 | 0.1877 |
| İY/MS 1/1 | 1 | 13 | 13 | 0 | 10 / 13 | %76.9 | %49.7 – %91.8 | %67.5 | %27.7 | 0.1836 |
| İY/MS 1/1 | 3 | 13 | 39 | 0 | 27 / 39 | %69.2 | %53.6 – %81.4 | %61.7 | %27.7 | 0.2294 |
| İY/MS 1/1 | 5 | 13 | 65 | 0 | 40 / 65 | %61.5 | %49.4 – %72.4 | %56.5 | %27.7 | 0.2320 |
| İY/MS 1/1 | 10 | 13 | 130 | 2 | 65 / 128 | %50.8 | %42.2 – %59.3 | %48.9 | %27.7 | 0.2273 |
| İY/MS 1/0 | 1 | 13 | 13 | 1 | 2 / 12 | %16.7 | %4.7 – %44.8 | %6.3 | %6.3 | 0.1495 |
| İY/MS 1/0 | 3 | 13 | 39 | 5 | 3 / 34 | %8.8 | %3.0 – %23.0 | %6.2 | %6.3 | 0.0810 |
| İY/MS 1/0 | 5 | 13 | 65 | 6 | 6 / 59 | %10.2 | %4.7 – %20.5 | %6.1 | %6.3 | 0.0932 |
| İY/MS 1/0 | 10 | 13 | 130 | 13 | 10 / 117 | %8.5 | %4.7 – %15.0 | %6.0 | %6.3 | 0.0789 |
| İY/MS 1/2 | 1 | 13 | 13 | 3 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.8 | 0.1827 |
| İY/MS 1/2 | 3 | 13 | 39 | 6 | 2 / 33 | %6.1 | %1.7 – %19.6 | %4.4 | %3.8 | 0.0566 |
| İY/MS 1/2 | 5 | 13 | 65 | 6 | 3 / 59 | %5.1 | %1.7 – %13.9 | %4.2 | %3.8 | 0.0479 |
| İY/MS 1/2 | 10 | 13 | 130 | 9 | 4 / 121 | %3.3 | %1.3 – %8.2 | %3.8 | %3.8 | 0.0317 |
| İY/MS 0/1 | 1 | 13 | 13 | 1 | 3 / 12 | %25.0 | %8.9 – %53.2 | %21.4 | %12.2 | 0.1904 |
| İY/MS 0/1 | 3 | 13 | 39 | 2 | 10 / 37 | %27.0 | %15.4 – %43.0 | %20.7 | %12.2 | 0.2026 |
| İY/MS 0/1 | 5 | 13 | 65 | 3 | 13 / 62 | %21.0 | %12.7 – %32.6 | %20.1 | %12.2 | 0.1659 |
| İY/MS 0/1 | 10 | 13 | 130 | 6 | 24 / 124 | %19.4 | %13.4 – %27.2 | %19.0 | %12.2 | 0.1557 |
| İY/MS 0/0 | 1 | 13 | 13 | 1 | 2 / 12 | %16.7 | %4.7 – %44.8 | %22.2 | %12.2 | 0.1345 |
| İY/MS 0/0 | 3 | 13 | 39 | 3 | 8 / 36 | %22.2 | %11.7 – %38.1 | %20.6 | %12.2 | 0.1701 |
| İY/MS 0/0 | 5 | 13 | 65 | 8 | 12 / 57 | %21.1 | %12.5 – %33.3 | %19.8 | %12.2 | 0.1644 |
| İY/MS 0/0 | 10 | 13 | 130 | 13 | 19 / 117 | %16.2 | %10.6 – %24.0 | %18.0 | %12.2 | 0.1323 |
| İY/MS 0/2 | 1 | 13 | 13 | 0 | 2 / 13 | %15.4 | %4.3 – %42.2 | %21.9 | %9.5 | 0.1361 |
| İY/MS 0/2 | 3 | 13 | 39 | 1 | 9 / 38 | %23.7 | %13.0 – %39.2 | %20.7 | %9.5 | 0.1854 |
| İY/MS 0/2 | 5 | 13 | 65 | 4 | 13 / 61 | %21.3 | %12.9 – %33.1 | %19.9 | %9.5 | 0.1692 |
| İY/MS 0/2 | 10 | 13 | 130 | 11 | 19 / 119 | %16.0 | %10.5 – %23.6 | %18.2 | %9.5 | 0.1323 |
| İY/MS 2/1 | 1 | 13 | 13 | 0 | 0 / 13 | %0.0 | %0.0 – %22.8 | %4.6 | %2.9 | 0.0021 |
| İY/MS 2/1 | 3 | 13 | 39 | 0 | 1 / 39 | %2.6 | %0.5 – %13.2 | %4.4 | %2.9 | 0.0256 |
| İY/MS 2/1 | 5 | 13 | 65 | 2 | 3 / 63 | %4.8 | %1.6 – %13.1 | %4.3 | %2.9 | 0.0456 |
| İY/MS 2/1 | 10 | 13 | 130 | 6 | 4 / 124 | %3.2 | %1.3 – %8.0 | %4.0 | %2.9 | 0.0313 |
| İY/MS 2/0 | 1 | 13 | 13 | 1 | 1 / 12 | %8.3 | %1.5 – %35.4 | %6.1 | %6.1 | 0.0766 |
| İY/MS 2/0 | 3 | 13 | 39 | 4 | 3 / 35 | %8.6 | %3.0 – %22.4 | %6.0 | %6.1 | 0.0788 |
| İY/MS 2/0 | 5 | 13 | 65 | 6 | 6 / 59 | %10.2 | %4.7 – %20.5 | %5.9 | %6.1 | 0.0929 |
| İY/MS 2/0 | 10 | 13 | 130 | 13 | 8 / 117 | %6.8 | %3.5 – %12.9 | %5.8 | %6.1 | 0.0636 |
| İY/MS 2/2 | 1 | 13 | 13 | 1 | 10 / 12 | %83.3 | %55.2 – %95.3 | %62.8 | %19.5 | 0.1483 |
| İY/MS 2/2 | 3 | 13 | 39 | 1 | 23 / 38 | %60.5 | %44.7 – %74.4 | %53.7 | %19.5 | 0.2107 |
| İY/MS 2/2 | 5 | 13 | 65 | 5 | 29 / 60 | %48.3 | %36.2 – %60.7 | %48.2 | %19.5 | 0.2017 |
| İY/MS 2/2 | 10 | 13 | 130 | 9 | 47 / 121 | %38.8 | %30.6 – %47.7 | %39.6 | %19.5 | 0.2029 |

### 2026-12-24 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %92.8 | Tuttu |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %89.0 | Tuttu |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %73.1 | Tuttu |
| 4 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %46.1 | Tuttu |
| 5 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %44.7 | Tutmadı |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %42.3 | Tuttu |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %32.2 | Tuttu |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %32.1 | Tutmadı |
| 9 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %30.8 | Eksik |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %30.5 | Tutmadı |

</details>

<details><summary>MS X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %33.1 | Tutmadı |
| 2 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %31.9 | Tutmadı |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %30.9 | Tutmadı |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %30.1 | Tutmadı |
| 6 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %27.3 | Tutmadı |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %27.2 | Tutmadı |
| 8 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %26.4 | Tuttu |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %25.3 | Tutmadı |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %24.9 | Tutmadı |

</details>

<details><summary>MS 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %93.4 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %62.4 | Tuttu |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %56.9 | Tutmadı |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %55.9 | Tuttu |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %55.9 | Tutmadı |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %55.2 | Tutmadı |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %52.2 | Tuttu |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %51.8 | Tuttu |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %50.8 | Tutmadı |
| 10 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %40.6 | Tuttu |

</details>

<details><summary>2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %64.5 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %58.5 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %53.7 | Tuttu |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %47.1 | Tuttu |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %41.1 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %36.2 | Tuttu |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %35.5 | Eksik |

</details>

<details><summary>KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %65.3 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %59.2 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %51.4 | Tutmadı |
| 4 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %50.2 | Tutmadı |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %49.8 | Tuttu |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %46.5 | Tuttu |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %45.8 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %55.1 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %48.3 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %40.7 | Tutmadı |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %37.0 | Tuttu |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %34.9 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %30.8 | Tuttu |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %30.2 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %32.3 | Tutmadı |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %15.3 | Tutmadı |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %15.2 | Tutmadı |
| 4 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %13.8 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %13.7 | Tuttu |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %9.4 | Tutmadı |
| 7 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %8.6 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %10.3 | Tutmadı |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.0 | Tutmadı |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.2 | Tutmadı |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.7 | Tuttu |
| 5 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %5.6 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.2 | Tutmadı |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.0 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %39.5 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %35.3 | Tuttu |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.9 | Tutmadı |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %21.9 | Tuttu |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %19.5 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %17.2 | Tutmadı |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %16.7 | Eksik |

</details>

<details><summary>İY 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %77.6 | Tuttu |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %71.8 | Tuttu |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %54.0 | Tuttu |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %36.4 | Tuttu |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %34.1 | Tutmadı |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %32.1 | Tutmadı |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %27.5 | Tuttu |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %27.4 | Tutmadı |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %25.4 | Tutmadı |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %24.7 | Eksik |

</details>

<details><summary>İY X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %48.6 | Eksik |
| 2 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %48.4 | Tuttu |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %46.2 | Tutmadı |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %45.8 | Tuttu |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %45.6 | Tuttu |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %42.7 | Tutmadı |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %41.2 | Tuttu |
| 8 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %41.1 | Tutmadı |
| 9 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %41.1 | Tutmadı |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %40.8 | Tutmadı |

</details>

<details><summary>İY 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %77.3 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %44.2 | Tuttu |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %40.5 | Tutmadı |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %40.4 | Tutmadı |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %39.8 | Tuttu |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %39.1 | Tutmadı |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.9 | Tuttu |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %37.6 | Tuttu |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %37.0 | Tutmadı |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %31.4 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %43.5 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.8 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %35.4 | Tutmadı |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.1 | Tuttu |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %27.5 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %24.5 | Tuttu |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %24.0 | Eksik |

</details>

<details><summary>İY KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %26.9 | Tutmadı |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %22.9 | Tuttu |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %18.8 | Tutmadı |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %17.3 | Tutmadı |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %16.8 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %14.9 | Tuttu |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %14.6 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %10.0 | Tutmadı |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %7.2 | Tutmadı |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %4.8 | Tutmadı |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.1 | Tutmadı |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %3.9 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %3.1 | Tutmadı |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %2.9 | Eksik |

</details>

<details><summary>5.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %11.4 | Tutmadı |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.1 | Tutmadı |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %6.1 | Tutmadı |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.2 | Tutmadı |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %2.9 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %2.1 | Tutmadı |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %2.0 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %17.3 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.3 | Tutmadı |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %7.5 | Tutmadı |
| 4 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %6.6 | Tutmadı |
| 5 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %6.6 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.0 | Tuttu |
| 7 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %4.8 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %14.3 | Tutmadı |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %12.8 | Tutmadı |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %10.9 | Tutmadı |
| 4 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %10.7 | Tutmadı |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %10.6 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %9.9 | Tuttu |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %9.7 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %19.7 | Tutmadı |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %17.7 | Tuttu |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %15.5 | Tutmadı |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %11.9 | Tutmadı |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %9.2 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %8.0 | Tutmadı |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %7.7 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %75.8 | Tuttu |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %69.3 | Tuttu |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %49.3 | Tuttu |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %27.3 | Tutmadı |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %26.9 | Tutmadı |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %24.5 | Tutmadı |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %18.4 | Tuttu |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %18.3 | Tutmadı |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %16.9 | Tutmadı |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %16.9 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %6.1 | Tutmadı |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.1 | Tutmadı |
| 3 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %6.0 | Tutmadı |
| 4 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %6.0 | Tutmadı |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.9 | Tutmadı |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %5.9 | Tutmadı |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.7 | Eksik |
| 8 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %5.6 | Tutmadı |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %5.5 | Tutmadı |
| 10 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %5.4 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %4.2 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %3.8 | Tutmadı |
| 3 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %3.7 | Tutmadı |
| 4 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %3.6 | Tutmadı |
| 5 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %3.5 | Tutmadı |
| 6 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %3.5 | Tutmadı |
| 7 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %3.4 | Tutmadı |
| 8 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %3.4 | Tutmadı |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %3.2 | Tutmadı |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %3.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %20.0 | Tutmadı |
| 2 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %16.6 | Tuttu |
| 3 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %15.6 | Tutmadı |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %15.4 | Tuttu |
| 5 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %13.7 | Tutmadı |
| 6 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %13.1 | Tutmadı |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %12.2 | Eksik |
| 8 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %11.9 | Tuttu |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %11.6 | Tutmadı |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %11.3 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %21.7 | Tutmadı |
| 2 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %21.6 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %20.0 | Tutmadı |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %19.5 | Tutmadı |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %19.1 | Tutmadı |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %16.2 | Tutmadı |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %15.5 | Tutmadı |
| 8 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %15.4 | Tutmadı |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %14.7 | Tutmadı |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %14.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %20.2 | Tutmadı |
| 2 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %19.3 | Tutmadı |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %19.2 | Tutmadı |
| 4 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %19.0 | Tutmadı |
| 5 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %18.4 | Tuttu |
| 6 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %17.7 | Tutmadı |
| 7 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %17.6 | Tutmadı |
| 8 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %16.9 | Tutmadı |
| 9 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %14.8 | Eksik |
| 10 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %14.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %4.2 | Tutmadı |
| 2 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %3.9 | Tutmadı |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %3.8 | Tutmadı |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %3.7 | Tutmadı |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %2.5 | Tutmadı |
| 6 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %2.5 | Tutmadı |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %2.4 | Tutmadı |
| 8 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %2.4 | Tutmadı |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %2.1 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %1.9 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %5.9 | Tutmadı |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %5.8 | Tutmadı |
| 3 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %5.8 | Tutmadı |
| 4 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %5.8 | Tutmadı |
| 5 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %5.6 | Tutmadı |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.6 | Tutmadı |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.5 | Eksik |
| 8 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %5.4 | Tutmadı |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %5.3 | Tutmadı |
| 10 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %5.2 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %75.7 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %38.5 | Tuttu |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %34.2 | Tutmadı |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %33.8 | Tutmadı |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %33.4 | Tutmadı |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %32.8 | Tutmadı |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %31.5 | Tuttu |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %30.6 | Tuttu |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %29.9 | Tutmadı |
| 10 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %23.2 | Tutmadı |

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
