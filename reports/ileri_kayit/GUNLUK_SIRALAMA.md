# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-22

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 10 | 10 | 5 | 4 / 5 | %80.0 | %37.6 – %96.4 | %91.3 | %43.3 | 0.1679 |
| MS 1 | 3 | 10 | 30 | 8 | 19 / 22 | %86.4 | %66.7 – %95.3 | %85.5 | %43.3 | 0.1143 |
| MS 1 | 5 | 10 | 50 | 12 | 32 / 38 | %84.2 | %69.6 – %92.6 | %81.9 | %43.3 | 0.1246 |
| MS 1 | 10 | 10 | 100 | 28 | 54 / 72 | %75.0 | %63.9 – %83.6 | %75.8 | %43.3 | 0.1639 |
| MS X | 1 | 10 | 10 | 5 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.2 | %24.2 | 0.3135 |
| MS X | 3 | 10 | 30 | 12 | 8 / 18 | %44.4 | %24.6 – %66.3 | %33.0 | %24.2 | 0.2639 |
| MS X | 5 | 10 | 50 | 19 | 11 / 31 | %35.5 | %21.1 – %53.1 | %32.7 | %24.2 | 0.2299 |
| MS X | 10 | 10 | 100 | 33 | 22 / 67 | %32.8 | %22.8 – %44.7 | %31.0 | %24.2 | 0.2217 |
| MS 2 | 1 | 10 | 10 | 0 | 10 / 10 | %100.0 | %72.2 – %100.0 | %89.0 | %32.5 | 0.0156 |
| MS 2 | 3 | 10 | 30 | 5 | 22 / 25 | %88.0 | %70.0 – %95.8 | %83.5 | %32.5 | 0.1073 |
| MS 2 | 5 | 10 | 50 | 8 | 35 / 42 | %83.3 | %69.4 – %91.7 | %78.1 | %32.5 | 0.1272 |
| MS 2 | 10 | 10 | 100 | 23 | 55 / 77 | %71.4 | %60.5 – %80.3 | %70.0 | %32.5 | 0.1706 |
| 2.5 Üst | 1 | 10 | 10 | 1 | 6 / 9 | %66.7 | %35.4 – %87.9 | %79.7 | %55.5 | 0.2482 |
| 2.5 Üst | 3 | 10 | 30 | 1 | 21 / 29 | %72.4 | %54.3 – %85.3 | %76.1 | %55.5 | 0.1933 |
| 2.5 Üst | 5 | 10 | 50 | 4 | 32 / 46 | %69.6 | %55.2 – %80.9 | %74.3 | %55.5 | 0.2136 |
| 2.5 Üst | 10 | 10 | 100 | 12 | 60 / 88 | %68.2 | %57.9 – %77.0 | %70.5 | %55.5 | 0.2087 |
| KG Var | 1 | 10 | 10 | 1 | 6 / 9 | %66.7 | %35.4 – %87.9 | %67.5 | %56.7 | 0.2318 |
| KG Var | 3 | 10 | 30 | 4 | 15 / 26 | %57.7 | %38.9 – %74.5 | %66.6 | %56.7 | 0.2547 |
| KG Var | 5 | 10 | 50 | 5 | 27 / 45 | %60.0 | %45.5 – %73.0 | %65.6 | %56.7 | 0.2482 |
| KG Var | 10 | 10 | 100 | 16 | 52 / 84 | %61.9 | %51.2 – %71.6 | %63.4 | %56.7 | 0.2362 |
| 2.5 Üst & KG Var | 1 | 10 | 10 | 0 | 7 / 10 | %70.0 | %39.7 – %89.2 | %58.8 | %44.5 | 0.2458 |
| 2.5 Üst & KG Var | 3 | 10 | 30 | 4 | 15 / 26 | %57.7 | %38.9 – %74.5 | %57.8 | %44.5 | 0.2608 |
| 2.5 Üst & KG Var | 5 | 10 | 50 | 6 | 26 / 44 | %59.1 | %44.4 – %72.3 | %56.7 | %44.5 | 0.2473 |
| 2.5 Üst & KG Var | 10 | 10 | 100 | 14 | 47 / 86 | %54.7 | %44.2 – %64.7 | %54.0 | %44.5 | 0.2536 |
| MS 1 & 2.5 Üst | 1 | 10 | 10 | 1 | 6 / 9 | %66.7 | %35.4 – %87.9 | %69.2 | %27.2 | 0.2463 |
| MS 1 & 2.5 Üst | 3 | 10 | 30 | 3 | 15 / 27 | %55.6 | %37.3 – %72.4 | %62.0 | %27.2 | 0.2441 |
| MS 1 & 2.5 Üst | 5 | 10 | 50 | 5 | 24 / 45 | %53.3 | %39.1 – %67.1 | %58.3 | %27.2 | 0.2388 |
| MS 1 & 2.5 Üst | 10 | 10 | 100 | 18 | 39 / 82 | %47.6 | %37.1 – %58.2 | %52.7 | %27.2 | 0.2356 |
| MS X & 2.5 Üst | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %10.4 | %7.5 | 0.0966 |
| MS X & 2.5 Üst | 3 | 10 | 30 | 3 | 1 / 27 | %3.7 | %0.7 – %18.3 | %10.0 | %7.5 | 0.0388 |
| MS X & 2.5 Üst | 5 | 10 | 50 | 5 | 5 / 45 | %11.1 | %4.8 – %23.5 | %9.7 | %7.5 | 0.0964 |
| MS X & 2.5 Üst | 10 | 10 | 100 | 18 | 8 / 82 | %9.8 | %5.0 – %18.1 | %9.2 | %7.5 | 0.0863 |
| MS 2 & 2.5 Üst | 1 | 10 | 10 | 1 | 9 / 9 | %100.0 | %70.1 – %100.0 | %67.5 | %20.8 | 0.1135 |
| MS 2 & 2.5 Üst | 3 | 10 | 30 | 4 | 19 / 26 | %73.1 | %53.9 – %86.3 | %58.6 | %20.8 | 0.1928 |
| MS 2 & 2.5 Üst | 5 | 10 | 50 | 7 | 28 / 43 | %65.1 | %50.2 – %77.6 | %52.8 | %20.8 | 0.2184 |
| MS 2 & 2.5 Üst | 10 | 10 | 100 | 18 | 39 / 82 | %47.6 | %37.1 – %58.2 | %44.5 | %20.8 | 0.2160 |
| İY 1 | 1 | 10 | 10 | 6 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %35.5 | 0.4033 |
| İY 1 | 3 | 10 | 30 | 8 | 14 / 22 | %63.6 | %43.0 – %80.3 | %65.7 | %35.5 | 0.2498 |
| İY 1 | 5 | 10 | 50 | 12 | 25 / 38 | %65.8 | %49.9 – %78.8 | %62.5 | %35.5 | 0.2380 |
| İY 1 | 10 | 10 | 100 | 28 | 42 / 72 | %58.3 | %46.8 – %69.0 | %57.3 | %35.5 | 0.2366 |
| İY X | 1 | 10 | 10 | 3 | 5 / 7 | %71.4 | %35.9 – %91.8 | %50.4 | %35.0 | 0.2358 |
| İY X | 3 | 10 | 30 | 12 | 10 / 18 | %55.6 | %33.7 – %75.4 | %49.0 | %35.0 | 0.2383 |
| İY X | 5 | 10 | 50 | 21 | 14 / 29 | %48.3 | %31.4 – %65.6 | %48.0 | %35.0 | 0.2354 |
| İY X | 10 | 10 | 100 | 39 | 29 / 61 | %47.5 | %35.5 – %59.8 | %46.7 | %35.0 | 0.2448 |
| İY 2 | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %71.1 | %29.5 | 0.1491 |
| İY 2 | 3 | 10 | 30 | 4 | 20 / 26 | %76.9 | %57.9 – %89.0 | %63.4 | %29.5 | 0.1863 |
| İY 2 | 5 | 10 | 50 | 8 | 28 / 42 | %66.7 | %51.6 – %79.0 | %58.5 | %29.5 | 0.1963 |
| İY 2 | 10 | 10 | 100 | 23 | 44 / 77 | %57.1 | %46.0 – %67.6 | %51.7 | %29.5 | 0.2082 |
| İY 1.5 Üst | 1 | 10 | 10 | 1 | 4 / 9 | %44.4 | %18.9 – %73.3 | %57.0 | %38.4 | 0.2887 |
| İY 1.5 Üst | 3 | 10 | 30 | 2 | 13 / 28 | %46.4 | %29.5 – %64.2 | %53.5 | %38.4 | 0.2487 |
| İY 1.5 Üst | 5 | 10 | 50 | 6 | 18 / 44 | %40.9 | %27.7 – %55.6 | %51.7 | %38.4 | 0.2501 |
| İY 1.5 Üst | 10 | 10 | 100 | 14 | 37 / 86 | %43.0 | %33.1 – %53.6 | %48.5 | %38.4 | 0.2488 |
| İY KG Var | 1 | 10 | 10 | 3 | 1 / 7 | %14.3 | %2.6 – %51.3 | %29.0 | %21.1 | 0.1513 |
| İY KG Var | 3 | 10 | 30 | 7 | 3 / 23 | %13.0 | %4.5 – %32.1 | %28.5 | %21.1 | 0.1499 |
| İY KG Var | 5 | 10 | 50 | 9 | 7 / 41 | %17.1 | %8.5 – %31.3 | %27.9 | %21.1 | 0.1555 |
| İY KG Var | 10 | 10 | 100 | 18 | 16 / 82 | %19.5 | %12.4 – %29.4 | %26.3 | %21.1 | 0.1654 |
| İki Yarıda KG Var | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %11.7 | %5.7 | 0.0145 |
| İki Yarıda KG Var | 3 | 10 | 30 | 7 | 1 / 23 | %4.3 | %0.8 – %21.0 | %11.1 | %5.7 | 0.0488 |
| İki Yarıda KG Var | 5 | 10 | 50 | 9 | 3 / 41 | %7.3 | %2.5 – %19.4 | %10.7 | %5.7 | 0.0692 |
| İki Yarıda KG Var | 10 | 10 | 100 | 19 | 5 / 81 | %6.2 | %2.7 – %13.6 | %9.6 | %5.7 | 0.0595 |
| 5.5 Üst | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %25.2 | %8.4 | 0.1355 |
| 5.5 Üst | 3 | 10 | 30 | 1 | 8 / 29 | %27.6 | %14.7 – %45.7 | %21.3 | %8.4 | 0.2062 |
| 5.5 Üst | 5 | 10 | 50 | 4 | 9 / 46 | %19.6 | %10.7 – %33.2 | %19.6 | %8.4 | 0.1549 |
| 5.5 Üst | 10 | 10 | 100 | 12 | 16 / 88 | %18.2 | %11.5 – %27.5 | %16.5 | %8.4 | 0.1454 |
| İY 1 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 0 / 3 | %0.0 | %0.0 – %56.2 | %35.2 | %13.5 | 0.1315 |
| İY 1 & İY 1.5 Üst | 3 | 3 | 9 | 1 | 0 / 8 | %0.0 | %0.0 – %32.4 | %29.8 | %13.5 | 0.0962 |
| İY 1 & İY 1.5 Üst | 5 | 3 | 15 | 1 | 0 / 14 | %0.0 | %0.0 – %21.5 | %27.4 | %13.5 | 0.0826 |
| İY 1 & İY 1.5 Üst | 10 | 3 | 30 | 9 | 2 / 21 | %9.5 | %2.7 – %28.9 | %25.6 | %13.5 | 0.1269 |
| İY X & İY 1.5 Üst | 1 | 3 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %13.9 | %7.7 | 0.0193 |
| İY X & İY 1.5 Üst | 3 | 3 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %13.9 | %7.7 | 0.0195 |
| İY X & İY 1.5 Üst | 5 | 3 | 15 | 3 | 0 / 12 | %0.0 | %0.0 – %24.3 | %13.8 | %7.7 | 0.0192 |
| İY X & İY 1.5 Üst | 10 | 3 | 30 | 8 | 0 / 22 | %0.0 | %0.0 – %14.9 | %13.5 | %7.7 | 0.0183 |
| İY 2 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 2 / 3 | %66.7 | %20.8 – %93.9 | %35.8 | %12.5 | 0.3177 |
| İY 2 & İY 1.5 Üst | 3 | 3 | 9 | 1 | 4 / 8 | %50.0 | %21.5 – %78.5 | %28.9 | %12.5 | 0.2468 |
| İY 2 & İY 1.5 Üst | 5 | 3 | 15 | 2 | 5 / 13 | %38.5 | %17.7 – %64.5 | %24.8 | %12.5 | 0.2090 |
| İY 2 & İY 1.5 Üst | 10 | 3 | 30 | 9 | 6 / 21 | %28.6 | %13.8 – %50.0 | %20.6 | %12.5 | 0.1752 |
| İY/MS 1/1 | 1 | 10 | 10 | 6 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %25.8 | 0.3836 |
| İY/MS 1/1 | 3 | 10 | 30 | 8 | 14 / 22 | %63.6 | %43.0 – %80.3 | %63.0 | %25.8 | 0.2515 |
| İY/MS 1/1 | 5 | 10 | 50 | 11 | 22 / 39 | %56.4 | %41.0 – %70.7 | %58.8 | %25.8 | 0.2511 |
| İY/MS 1/1 | 10 | 10 | 100 | 29 | 35 / 71 | %49.3 | %38.0 – %60.7 | %53.5 | %25.8 | 0.2403 |
| İY/MS 1/0 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.3 | %6.2 | 0.0040 |
| İY/MS 1/0 | 3 | 10 | 30 | 7 | 0 / 23 | %0.0 | %0.0 – %14.3 | %6.3 | %6.2 | 0.0040 |
| İY/MS 1/0 | 5 | 10 | 50 | 12 | 0 / 38 | %0.0 | %0.0 – %9.2 | %6.2 | %6.2 | 0.0039 |
| İY/MS 1/0 | 10 | 10 | 100 | 27 | 3 / 73 | %4.1 | %1.4 – %11.4 | %6.1 | %6.2 | 0.0399 |
| İY/MS 1/2 | 1 | 10 | 10 | 3 | 1 / 7 | %14.3 | %2.6 – %51.3 | %4.7 | %3.4 | 0.1317 |
| İY/MS 1/2 | 3 | 10 | 30 | 7 | 1 / 23 | %4.3 | %0.8 – %21.0 | %4.5 | %3.4 | 0.0414 |
| İY/MS 1/2 | 5 | 10 | 50 | 11 | 2 / 39 | %5.1 | %1.4 – %16.9 | %4.3 | %3.4 | 0.0486 |
| İY/MS 1/2 | 10 | 10 | 100 | 21 | 3 / 79 | %3.8 | %1.3 – %10.6 | %4.0 | %3.4 | 0.0363 |
| İY/MS 0/1 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.3 | %14.9 | 0.0499 |
| İY/MS 0/1 | 3 | 10 | 30 | 4 | 6 / 26 | %23.1 | %11.0 – %42.1 | %21.2 | %14.9 | 0.1801 |
| İY/MS 0/1 | 5 | 10 | 50 | 12 | 9 / 38 | %23.7 | %13.0 – %39.2 | %20.7 | %14.9 | 0.1828 |
| İY/MS 0/1 | 10 | 10 | 100 | 28 | 16 / 72 | %22.2 | %14.2 – %33.1 | %19.9 | %14.9 | 0.1744 |
| İY/MS 0/0 | 1 | 10 | 10 | 2 | 3 / 8 | %37.5 | %13.7 – %69.4 | %23.2 | %11.2 | 0.2517 |
| İY/MS 0/0 | 3 | 10 | 30 | 13 | 4 / 17 | %23.5 | %9.6 – %47.3 | %22.0 | %11.2 | 0.1745 |
| İY/MS 0/0 | 5 | 10 | 50 | 23 | 4 / 27 | %14.8 | %5.9 – %32.5 | %21.4 | %11.2 | 0.1255 |
| İY/MS 0/0 | 10 | 10 | 100 | 37 | 10 / 63 | %15.9 | %8.9 – %26.8 | %19.8 | %11.2 | 0.1331 |
| İY/MS 0/2 | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %22.5 | %8.9 | 0.0509 |
| İY/MS 0/2 | 3 | 10 | 30 | 10 | 4 / 20 | %20.0 | %8.1 – %41.6 | %21.7 | %8.9 | 0.1632 |
| İY/MS 0/2 | 5 | 10 | 50 | 13 | 8 / 37 | %21.6 | %11.4 – %37.2 | %21.0 | %8.9 | 0.1725 |
| İY/MS 0/2 | 10 | 10 | 100 | 25 | 14 / 75 | %18.7 | %11.5 – %28.9 | %19.8 | %8.9 | 0.1525 |
| İY/MS 2/1 | 1 | 10 | 10 | 4 | 0 / 6 | %0.0 | %0.0 – %39.0 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 3 | 10 | 30 | 11 | 0 / 19 | %0.0 | %0.0 – %16.8 | %4.5 | %2.6 | 0.0020 |
| İY/MS 2/1 | 5 | 10 | 50 | 17 | 0 / 33 | %0.0 | %0.0 – %10.4 | %4.4 | %2.6 | 0.0019 |
| İY/MS 2/1 | 10 | 10 | 100 | 28 | 4 / 72 | %5.6 | %2.2 – %13.4 | %4.1 | %2.6 | 0.0530 |
| İY/MS 2/0 | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %6.1 | %6.8 | 0.0038 |
| İY/MS 2/0 | 3 | 10 | 30 | 7 | 3 / 23 | %13.0 | %4.5 – %32.1 | %6.1 | %6.8 | 0.1181 |
| İY/MS 2/0 | 5 | 10 | 50 | 11 | 3 / 39 | %7.7 | %2.7 – %20.3 | %6.0 | %6.8 | 0.0711 |
| İY/MS 2/0 | 10 | 10 | 100 | 28 | 6 / 72 | %8.3 | %3.9 – %17.0 | %5.9 | %6.8 | 0.0769 |
| İY/MS 2/2 | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %69.2 | %20.1 | 0.1579 |
| İY/MS 2/2 | 3 | 10 | 30 | 4 | 18 / 26 | %69.2 | %50.0 – %83.5 | %60.4 | %20.1 | 0.2043 |
| İY/MS 2/2 | 5 | 10 | 50 | 8 | 25 / 42 | %59.5 | %44.5 – %73.0 | %54.8 | %20.1 | 0.2041 |
| İY/MS 2/2 | 10 | 10 | 100 | 24 | 38 / 76 | %50.0 | %39.0 – %61.0 | %47.3 | %20.1 | 0.2099 |

### 2026-12-22 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %90.5 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %80.7 | Tuttu |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %78.6 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %68.4 | Tuttu |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %65.7 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %63.7 | Tutmadı |
| 7 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %59.0 | Eksik |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %56.7 | Tuttu |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %54.1 | Eksik |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %53.7 | Eksik |

</details>

<details><summary>MS X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %37.5 | Eksik |
| 2 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %34.0 | Eksik |
| 3 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %32.4 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %30.6 | Tutmadı |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %29.4 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %28.4 | Tutmadı |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %28.1 | Eksik |
| 8 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %27.2 | Eksik |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %27.0 | Eksik |
| 10 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %26.3 | Tutmadı |

</details>

<details><summary>MS 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %77.9 | Tuttu |
| 2 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %77.6 | Eksik |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %51.0 | Tuttu |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %48.4 | Tuttu |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %44.2 | Tutmadı |
| 6 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %41.4 | Eksik |
| 7 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %39.6 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %37.0 | Eksik |
| 9 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %35.5 | Eksik |
| 10 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %34.5 | Tutmadı |

</details>

<details><summary>2.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %66.5 | Tuttu |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %64.7 | Tuttu |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %59.5 | Tutmadı |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %57.1 | Tuttu |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %57.1 | Tuttu |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %55.5 | Tuttu |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %55.0 | Tuttu |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %53.0 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %50.5 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %49.0 | Tutmadı |

</details>

<details><summary>KG Var • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %60.1 | Tuttu |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %59.3 | Tuttu |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %58.6 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %57.2 | Tuttu |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %55.3 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %54.3 | Tutmadı |
| 7 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %53.3 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %53.1 | Eksik |
| 9 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %50.9 | Tuttu |
| 10 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %50.5 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %48.4 | Tuttu |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %48.1 | Tutmadı |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %47.3 | Tuttu |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %45.4 | Tuttu |
| 5 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %44.3 | Tuttu |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %41.3 | Tutmadı |
| 7 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %41.0 | Tuttu |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %40.9 | Tutmadı |
| 9 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %40.9 | Tutmadı |
| 10 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %40.4 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %57.5 | Tuttu |
| 2 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %45.1 | Tuttu |
| 3 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %39.9 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %38.8 | Tutmadı |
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
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %8.6 | Tutmadı |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %8.4 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.8 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %7.6 | Tutmadı |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %7.6 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %7.2 | Tutmadı |
| 7 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %6.6 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.6 | Eksik |
| 9 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.8 | Eksik |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %5.5 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %57.2 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %33.0 | Tuttu |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %29.3 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %23.6 | Tuttu |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %20.7 | Tutmadı |
| 6 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %19.9 | Eksik |
| 7 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %19.3 | Tutmadı |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %14.4 | Tutmadı |
| 9 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %14.4 | Eksik |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %13.6 | Eksik |

</details>

<details><summary>İY 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %73.9 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %59.8 | Tuttu |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %57.9 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %50.1 | Tutmadı |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %47.8 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %46.5 | Tutmadı |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %43.0 | Tuttu |
| 8 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %42.8 | Eksik |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %42.0 | Eksik |
| 10 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %39.6 | Tutmadı |

</details>

<details><summary>İY X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %52.5 | Eksik |
| 2 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %48.6 | Eksik |
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %47.3 | Tuttu |
| 4 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %45.7 | Tuttu |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %43.3 | Eksik |
| 6 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %43.1 | Eksik |
| 7 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %42.9 | Tuttu |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %42.2 | Tutmadı |
| 9 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %42.2 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %42.1 | Eksik |

</details>

<details><summary>İY 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %56.9 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %56.6 | Tuttu |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %37.7 | Tutmadı |
| 4 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %34.1 | Tutmadı |
| 5 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %33.6 | Tutmadı |
| 6 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %32.7 | Eksik |
| 7 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %30.7 | Eksik |
| 8 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %29.9 | Eksik |
| 9 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %27.0 | Tutmadı |
| 10 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %27.0 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %44.6 | Tuttu |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %44.0 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %39.9 | Tutmadı |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %38.3 | Tuttu |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %38.0 | Tuttu |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %36.9 | Tuttu |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %36.4 | Tutmadı |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %35.4 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %33.6 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %32.6 | Tutmadı |

</details>

<details><summary>İY KG Var • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %23.1 | Tutmadı |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %22.9 | Tutmadı |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %22.5 | Tuttu |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %21.4 | Tutmadı |
| 5 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %20.3 | Tutmadı |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %19.7 | Tutmadı |
| 7 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %19.4 | Tutmadı |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %19.3 | Tutmadı |
| 9 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %19.0 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %18.9 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %7.4 | Tutmadı |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.2 | Tutmadı |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %7.1 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.3 | Tutmadı |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %5.4 | Tutmadı |
| 6 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %5.4 | Tutmadı |
| 7 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.3 | Tutmadı |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %5.1 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.0 | Eksik |
| 10 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %4.9 | Tutmadı |

</details>

<details><summary>5.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %12.0 | Tutmadı |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %11.5 | Tuttu |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %8.7 | Tutmadı |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %7.7 | Tutmadı |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %7.6 | Tutmadı |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %7.0 | Tutmadı |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.7 | Tutmadı |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %6.1 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %5.3 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %4.9 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %32.3 | Tutmadı |
| 2 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %23.9 | Tutmadı |
| 3 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %20.6 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %20.2 | Tutmadı |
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
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %13.1 | Tutmadı |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %12.9 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.5 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %12.3 | Tutmadı |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %11.9 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %11.7 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %11.4 | Eksik |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %11.4 | Tutmadı |
| 9 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %10.5 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %10.5 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 17 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %30.9 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %16.3 | Tutmadı |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %14.7 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %11.1 | Tutmadı |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %10.5 | Tutmadı |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %9.5 | Tutmadı |
| 7 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %9.3 | Eksik |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %7.2 | Tutmadı |
| 9 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.1 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.8 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %71.7 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %56.4 | Tuttu |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %54.5 | Eksik |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %44.9 | Tutmadı |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %42.3 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %40.7 | Tutmadı |
| 7 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %36.6 | Eksik |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %35.8 | Tuttu |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %34.2 | Eksik |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %32.5 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %6.3 | Tutmadı |
| 2 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %6.2 | Tutmadı |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %6.0 | Tutmadı |
| 4 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %6.0 | Eksik |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %6.0 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.9 | Tutmadı |
| 7 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.8 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %5.7 | Eksik |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.6 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.6 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %4.1 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %4.1 | Tutmadı |
| 3 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %4.0 | Eksik |
| 4 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %3.6 | Eksik |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %3.6 | Tutmadı |
| 6 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %3.4 | Tutmadı |
| 7 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %2.9 | Eksik |
| 8 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %2.7 | Tutmadı |
| 9 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %2.5 | Tutmadı |
| 10 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %2.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %21.2 | Eksik |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %20.6 | Tutmadı |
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
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %20.0 | Tutmadı |
| 4 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %20.0 | Tutmadı |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.4 | Eksik |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %17.2 | Tutmadı |
| 7 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %16.9 | Eksik |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %16.7 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %16.0 | Eksik |
| 10 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %15.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %20.9 | Tutmadı |
| 2 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %20.6 | Eksik |
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %18.6 | Tuttu |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %17.0 | Tuttu |
| 5 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %16.3 | Eksik |
| 6 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %15.1 | Eksik |
| 7 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %14.9 | Tutmadı |
| 8 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %13.4 | Tutmadı |
| 9 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %12.5 | Tutmadı |
| 10 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %12.1 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %4.5 | Eksik |
| 2 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %3.9 | Eksik |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %3.8 | Tutmadı |
| 4 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %3.8 | Eksik |
| 5 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %3.7 | Eksik |
| 6 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %3.7 | Tutmadı |
| 7 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %3.6 | Tutmadı |
| 8 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %3.6 | Eksik |
| 9 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %3.4 | Tutmadı |
| 10 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %3.2 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %6.1 | Tutmadı |
| 2 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %5.9 | Tutmadı |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %5.8 | Tutmadı |
| 4 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %5.7 | Tutmadı |
| 5 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %5.7 | Eksik |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.7 | Tutmadı |
| 7 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.6 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %5.5 | Eksik |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.4 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.4 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %52.9 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %52.8 | Tuttu |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %30.4 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %27.2 | Tutmadı |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %25.9 | Tutmadı |
| 6 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %23.4 | Eksik |
| 7 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %22.8 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %21.5 | Eksik |
| 9 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %18.8 | Tutmadı |
| 10 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %18.7 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-22

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 11 | 11 | 3 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %41.6 | 0.0169 |
| MS 1 | 3 | 11 | 33 | 7 | 23 / 26 | %88.5 | %71.0 – %96.0 | %83.9 | %41.6 | 0.1000 |
| MS 1 | 5 | 11 | 55 | 11 | 37 / 44 | %84.1 | %70.6 – %92.1 | %80.5 | %41.6 | 0.1178 |
| MS 1 | 10 | 11 | 110 | 24 | 65 / 86 | %75.6 | %65.5 – %83.4 | %73.2 | %41.6 | 0.1531 |
| MS X | 1 | 11 | 11 | 4 | 3 / 7 | %42.9 | %15.8 – %75.0 | %33.1 | %25.1 | 0.2722 |
| MS X | 3 | 11 | 33 | 11 | 11 / 22 | %50.0 | %30.7 – %69.3 | %31.8 | %25.1 | 0.2904 |
| MS X | 5 | 11 | 55 | 18 | 17 / 37 | %45.9 | %31.0 – %61.6 | %30.9 | %25.1 | 0.2722 |
| MS X | 10 | 11 | 110 | 24 | 36 / 86 | %41.9 | %32.0 – %52.4 | %29.3 | %25.1 | 0.2601 |
| MS 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %86.2 | %33.3 | 0.0296 |
| MS 2 | 3 | 11 | 33 | 4 | 26 / 29 | %89.7 | %73.6 – %96.4 | %81.6 | %33.3 | 0.1015 |
| MS 2 | 5 | 11 | 55 | 9 | 38 / 46 | %82.6 | %69.3 – %90.9 | %76.4 | %33.3 | 0.1316 |
| MS 2 | 10 | 11 | 110 | 23 | 57 / 87 | %65.5 | %55.1 – %74.7 | %66.0 | %33.3 | 0.1818 |
| 2.5 Üst | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %80.8 | %55.6 | 0.2046 |
| 2.5 Üst | 3 | 11 | 33 | 3 | 20 / 30 | %66.7 | %48.8 – %80.8 | %77.5 | %55.6 | 0.2215 |
| 2.5 Üst | 5 | 11 | 55 | 7 | 31 / 48 | %64.6 | %50.4 – %76.6 | %75.6 | %55.6 | 0.2324 |
| 2.5 Üst | 10 | 11 | 110 | 14 | 64 / 96 | %66.7 | %56.8 – %75.3 | %71.5 | %55.6 | 0.2218 |
| KG Var | 1 | 11 | 11 | 3 | 3 / 8 | %37.5 | %13.7 – %69.4 | %70.8 | %53.8 | 0.3363 |
| KG Var | 3 | 11 | 33 | 7 | 17 / 26 | %65.4 | %46.2 – %80.6 | %68.2 | %53.8 | 0.2363 |
| KG Var | 5 | 11 | 55 | 9 | 25 / 46 | %54.3 | %40.2 – %67.8 | %66.6 | %53.8 | 0.2606 |
| KG Var | 10 | 11 | 110 | 17 | 62 / 93 | %66.7 | %56.6 – %75.4 | %64.2 | %53.8 | 0.2319 |
| 2.5 Üst & KG Var | 1 | 11 | 11 | 3 | 4 / 8 | %50.0 | %21.5 – %78.5 | %62.9 | %40.7 | 0.2743 |
| 2.5 Üst & KG Var | 3 | 11 | 33 | 7 | 12 / 26 | %46.2 | %28.8 – %64.5 | %60.2 | %40.7 | 0.2733 |
| 2.5 Üst & KG Var | 5 | 11 | 55 | 9 | 21 / 46 | %45.7 | %32.2 – %59.8 | %58.3 | %40.7 | 0.2671 |
| 2.5 Üst & KG Var | 10 | 11 | 110 | 14 | 50 / 96 | %52.1 | %42.2 – %61.8 | %55.0 | %40.7 | 0.2603 |
| MS 1 & 2.5 Üst | 1 | 11 | 11 | 0 | 7 / 11 | %63.6 | %35.4 – %84.8 | %68.9 | %25.9 | 0.2451 |
| MS 1 & 2.5 Üst | 3 | 11 | 33 | 3 | 16 / 30 | %53.3 | %36.1 – %69.8 | %62.7 | %25.9 | 0.2388 |
| MS 1 & 2.5 Üst | 5 | 11 | 55 | 6 | 27 / 49 | %55.1 | %41.3 – %68.1 | %57.9 | %25.9 | 0.2343 |
| MS 1 & 2.5 Üst | 10 | 11 | 110 | 18 | 44 / 92 | %47.8 | %37.9 – %57.9 | %51.3 | %25.9 | 0.2208 |
| MS X & 2.5 Üst | 1 | 11 | 11 | 3 | 3 / 8 | %37.5 | %13.7 – %69.4 | %11.5 | %7.4 | 0.3013 |
| MS X & 2.5 Üst | 3 | 11 | 33 | 6 | 4 / 27 | %14.8 | %5.9 – %32.5 | %10.4 | %7.4 | 0.1250 |
| MS X & 2.5 Üst | 5 | 11 | 55 | 9 | 8 / 46 | %17.4 | %9.1 – %30.7 | %9.9 | %7.4 | 0.1463 |
| MS X & 2.5 Üst | 10 | 11 | 110 | 21 | 12 / 89 | %13.5 | %7.9 – %22.1 | %9.2 | %7.4 | 0.1158 |
| MS 2 & 2.5 Üst | 1 | 11 | 11 | 1 | 9 / 10 | %90.0 | %59.6 – %98.2 | %66.6 | %22.2 | 0.1521 |
| MS 2 & 2.5 Üst | 3 | 11 | 33 | 5 | 20 / 28 | %71.4 | %52.9 – %84.7 | %57.5 | %22.2 | 0.1982 |
| MS 2 & 2.5 Üst | 5 | 11 | 55 | 9 | 30 / 46 | %65.2 | %50.8 – %77.3 | %51.5 | %22.2 | 0.2219 |
| MS 2 & 2.5 Üst | 10 | 11 | 110 | 18 | 47 / 92 | %51.1 | %41.0 – %61.1 | %42.3 | %22.2 | 0.2226 |
| İY 1 | 1 | 11 | 11 | 3 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %36.8 | 0.2428 |
| İY 1 | 3 | 11 | 33 | 5 | 19 / 28 | %67.9 | %49.3 – %82.1 | %64.5 | %36.8 | 0.2279 |
| İY 1 | 5 | 11 | 55 | 12 | 27 / 43 | %62.8 | %47.9 – %75.6 | %61.3 | %36.8 | 0.2386 |
| İY 1 | 10 | 11 | 110 | 23 | 50 / 87 | %57.5 | %47.0 – %67.3 | %55.1 | %36.8 | 0.2352 |
| İY X | 1 | 11 | 11 | 2 | 4 / 9 | %44.4 | %18.9 – %73.3 | %49.1 | %33.4 | 0.2341 |
| İY X | 3 | 11 | 33 | 9 | 11 / 24 | %45.8 | %27.9 – %64.9 | %47.6 | %33.4 | 0.2361 |
| İY X | 5 | 11 | 55 | 19 | 15 / 36 | %41.7 | %27.1 – %57.8 | %46.9 | %33.4 | 0.2367 |
| İY X | 10 | 11 | 110 | 30 | 32 / 80 | %40.0 | %30.0 – %51.0 | %44.7 | %33.4 | 0.2326 |
| İY 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %67.5 | %29.8 | 0.1174 |
| İY 2 | 3 | 11 | 33 | 2 | 25 / 31 | %80.6 | %63.7 – %90.8 | %60.8 | %29.8 | 0.1968 |
| İY 2 | 5 | 11 | 55 | 10 | 31 / 45 | %68.9 | %54.3 – %80.5 | %57.1 | %29.8 | 0.2141 |
| İY 2 | 10 | 11 | 110 | 24 | 48 / 86 | %55.8 | %45.3 – %65.8 | %48.9 | %29.8 | 0.2255 |
| İY 1.5 Üst | 1 | 11 | 11 | 0 | 5 / 11 | %45.5 | %21.3 – %72.0 | %57.8 | %34.7 | 0.2724 |
| İY 1.5 Üst | 3 | 11 | 33 | 2 | 14 / 31 | %45.2 | %29.2 – %62.2 | %54.4 | %34.7 | 0.2480 |
| İY 1.5 Üst | 5 | 11 | 55 | 7 | 18 / 48 | %37.5 | %25.2 – %51.6 | %52.9 | %34.7 | 0.2485 |
| İY 1.5 Üst | 10 | 11 | 110 | 15 | 38 / 95 | %40.0 | %30.7 – %50.1 | %49.4 | %34.7 | 0.2427 |
| İY KG Var | 1 | 11 | 11 | 3 | 2 / 8 | %25.0 | %7.1 – %59.1 | %31.9 | %16.4 | 0.2006 |
| İY KG Var | 3 | 11 | 33 | 8 | 5 / 25 | %20.0 | %8.9 – %39.1 | %30.4 | %16.4 | 0.1698 |
| İY KG Var | 5 | 11 | 55 | 10 | 9 / 45 | %20.0 | %10.9 – %33.8 | %29.1 | %16.4 | 0.1658 |
| İY KG Var | 10 | 11 | 110 | 14 | 21 / 96 | %21.9 | %14.8 – %31.1 | %27.1 | %16.4 | 0.1723 |
| İki Yarıda KG Var | 1 | 11 | 11 | 3 | 1 / 8 | %12.5 | %2.2 – %47.1 | %13.7 | %5.2 | 0.1067 |
| İki Yarıda KG Var | 3 | 11 | 33 | 8 | 3 / 25 | %12.0 | %4.2 – %30.0 | %12.5 | %5.2 | 0.1061 |
| İki Yarıda KG Var | 5 | 11 | 55 | 10 | 4 / 45 | %8.9 | %3.5 – %20.7 | %11.5 | %5.2 | 0.0821 |
| İki Yarıda KG Var | 10 | 11 | 110 | 15 | 6 / 95 | %6.3 | %2.9 – %13.1 | %10.1 | %5.2 | 0.0609 |
| 5.5 Üst | 1 | 11 | 11 | 0 | 3 / 11 | %27.3 | %9.7 – %56.6 | %25.9 | %8.9 | 0.2208 |
| 5.5 Üst | 3 | 11 | 33 | 3 | 7 / 30 | %23.3 | %11.8 – %40.9 | %22.3 | %8.9 | 0.1767 |
| 5.5 Üst | 5 | 11 | 55 | 7 | 9 / 48 | %18.8 | %10.2 – %31.9 | %20.3 | %8.9 | 0.1470 |
| 5.5 Üst | 10 | 11 | 110 | 15 | 18 / 95 | %18.9 | %12.3 – %28.0 | %17.0 | %8.9 | 0.1553 |
| İY 1 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 1 / 3 | %33.3 | %6.1 – %79.2 | %38.2 | %12.7 | 0.2113 |
| İY 1 & İY 1.5 Üst | 3 | 3 | 9 | 2 | 1 / 7 | %14.3 | %2.6 – %51.3 | %33.3 | %12.7 | 0.1434 |
| İY 1 & İY 1.5 Üst | 5 | 3 | 15 | 4 | 2 / 11 | %18.2 | %5.1 – %47.7 | %30.5 | %12.7 | 0.1517 |
| İY 1 & İY 1.5 Üst | 10 | 3 | 30 | 7 | 4 / 23 | %17.4 | %7.0 – %37.1 | %25.0 | %12.7 | 0.1368 |
| İY X & İY 1.5 Üst | 1 | 3 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %14.9 | %3.6 | 0.0224 |
| İY X & İY 1.5 Üst | 3 | 3 | 9 | 4 | 0 / 5 | %0.0 | %0.0 – %43.4 | %14.3 | %3.6 | 0.0205 |
| İY X & İY 1.5 Üst | 5 | 3 | 15 | 4 | 0 / 11 | %0.0 | %0.0 – %25.9 | %14.0 | %3.6 | 0.0195 |
| İY X & İY 1.5 Üst | 10 | 3 | 30 | 7 | 1 / 23 | %4.3 | %0.8 – %21.0 | %13.3 | %3.6 | 0.0498 |
| İY 2 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 2 / 3 | %66.7 | %20.8 – %93.9 | %32.6 | %14.5 | 0.3643 |
| İY 2 & İY 1.5 Üst | 3 | 3 | 9 | 1 | 4 / 8 | %50.0 | %21.5 – %78.5 | %25.6 | %14.5 | 0.3054 |
| İY 2 & İY 1.5 Üst | 5 | 3 | 15 | 3 | 4 / 12 | %33.3 | %13.8 – %60.9 | %22.6 | %14.5 | 0.2134 |
| İY 2 & İY 1.5 Üst | 10 | 3 | 30 | 9 | 8 / 21 | %38.1 | %20.8 – %59.1 | %17.6 | %14.5 | 0.2733 |
| İY/MS 1/1 | 1 | 11 | 11 | 3 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %26.9 | 0.2415 |
| İY/MS 1/1 | 3 | 11 | 33 | 5 | 18 / 28 | %64.3 | %45.8 – %79.3 | %61.6 | %26.9 | 0.2409 |
| İY/MS 1/1 | 5 | 11 | 55 | 13 | 24 / 42 | %57.1 | %42.2 – %70.9 | %58.2 | %26.9 | 0.2456 |
| İY/MS 1/1 | 10 | 11 | 110 | 23 | 42 / 87 | %48.3 | %38.1 – %58.6 | %50.3 | %26.9 | 0.2304 |
| İY/MS 1/0 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %6.3 | %6.3 | 0.1013 |
| İY/MS 1/0 | 3 | 11 | 33 | 7 | 2 / 26 | %7.7 | %2.1 – %24.1 | %6.3 | %6.3 | 0.0714 |
| İY/MS 1/0 | 5 | 11 | 55 | 12 | 4 / 43 | %9.3 | %3.7 – %21.6 | %6.2 | %6.3 | 0.0856 |
| İY/MS 1/0 | 10 | 11 | 110 | 30 | 6 / 80 | %7.5 | %3.5 – %15.4 | %6.1 | %6.3 | 0.0697 |
| İY/MS 1/2 | 1 | 11 | 11 | 3 | 2 / 8 | %25.0 | %7.1 – %59.1 | %4.7 | %3.6 | 0.2278 |
| İY/MS 1/2 | 3 | 11 | 33 | 7 | 2 / 26 | %7.7 | %2.1 – %24.1 | %4.5 | %3.6 | 0.0715 |
| İY/MS 1/2 | 5 | 11 | 55 | 12 | 3 / 43 | %7.0 | %2.4 – %18.6 | %4.4 | %3.6 | 0.0652 |
| İY/MS 1/2 | 10 | 11 | 110 | 23 | 4 / 87 | %4.6 | %1.8 – %11.2 | %4.0 | %3.6 | 0.0436 |
| İY/MS 0/1 | 1 | 11 | 11 | 1 | 3 / 10 | %30.0 | %10.8 – %60.3 | %21.7 | %12.0 | 0.2204 |
| İY/MS 0/1 | 3 | 11 | 33 | 6 | 8 / 27 | %29.6 | %15.9 – %48.5 | %21.0 | %12.0 | 0.2171 |
| İY/MS 0/1 | 5 | 11 | 55 | 11 | 11 / 44 | %25.0 | %14.6 – %39.4 | %20.5 | %12.0 | 0.1877 |
| İY/MS 0/1 | 10 | 11 | 110 | 24 | 20 / 86 | %23.3 | %15.6 – %33.2 | %19.5 | %12.0 | 0.1779 |
| İY/MS 0/0 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.1 | %11.5 | 0.1089 |
| İY/MS 0/0 | 3 | 11 | 33 | 9 | 5 / 24 | %20.8 | %9.2 – %40.5 | %20.7 | %11.5 | 0.1628 |
| İY/MS 0/0 | 5 | 11 | 55 | 18 | 6 / 37 | %16.2 | %7.7 – %31.1 | %19.9 | %11.5 | 0.1343 |
| İY/MS 0/0 | 10 | 11 | 110 | 27 | 13 / 83 | %15.7 | %9.4 – %25.0 | %18.2 | %11.5 | 0.1297 |
| İY/MS 0/2 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.5 | %9.9 | 0.1116 |
| İY/MS 0/2 | 3 | 11 | 33 | 9 | 4 / 24 | %16.7 | %6.7 – %35.9 | %21.3 | %9.9 | 0.1426 |
| İY/MS 0/2 | 5 | 11 | 55 | 13 | 8 / 42 | %19.0 | %10.0 – %33.3 | %20.6 | %9.9 | 0.1565 |
| İY/MS 0/2 | 10 | 11 | 110 | 29 | 15 / 81 | %18.5 | %11.6 – %28.3 | %19.1 | %9.9 | 0.1508 |
| İY/MS 2/1 | 1 | 11 | 11 | 1 | 0 / 10 | %0.0 | %0.0 – %27.8 | %4.7 | %2.9 | 0.0022 |
| İY/MS 2/1 | 3 | 11 | 33 | 5 | 1 / 28 | %3.6 | %0.6 – %17.7 | %4.5 | %2.9 | 0.0350 |
| İY/MS 2/1 | 5 | 11 | 55 | 9 | 2 / 46 | %4.3 | %1.2 – %14.5 | %4.4 | %2.9 | 0.0418 |
| İY/MS 2/1 | 10 | 11 | 110 | 23 | 3 / 87 | %3.4 | %1.2 – %9.7 | %4.2 | %2.9 | 0.0334 |
| İY/MS 2/0 | 1 | 11 | 11 | 1 | 1 / 10 | %10.0 | %1.8 – %40.4 | %6.1 | %6.8 | 0.0912 |
| İY/MS 2/0 | 3 | 11 | 33 | 6 | 3 / 27 | %11.1 | %3.9 – %28.1 | %6.0 | %6.8 | 0.1011 |
| İY/MS 2/0 | 5 | 11 | 55 | 13 | 5 / 42 | %11.9 | %5.2 – %25.0 | %6.0 | %6.8 | 0.1080 |
| İY/MS 2/0 | 10 | 11 | 110 | 30 | 8 / 80 | %10.0 | %5.2 – %18.5 | %5.9 | %6.8 | 0.0916 |
| İY/MS 2/2 | 1 | 11 | 11 | 0 | 10 / 11 | %90.9 | %62.3 – %98.4 | %64.9 | %20.1 | 0.1480 |
| İY/MS 2/2 | 3 | 11 | 33 | 3 | 22 / 30 | %73.3 | %55.6 – %85.8 | %58.2 | %20.1 | 0.2225 |
| İY/MS 2/2 | 5 | 11 | 55 | 10 | 27 / 45 | %60.0 | %45.5 – %73.0 | %53.1 | %20.1 | 0.2186 |
| İY/MS 2/2 | 10 | 11 | 110 | 25 | 39 / 85 | %45.9 | %35.7 – %56.4 | %43.6 | %20.1 | 0.2129 |

### 2026-12-22 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %90.5 | Eksik |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %83.2 | Tuttu |
| 3 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %83.2 | Eksik |
| 4 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %82.8 | Tuttu |
| 5 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %71.5 | Eksik |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %68.6 | Tuttu |
| 7 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %66.7 | Tuttu |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %56.7 | Tuttu |
| 9 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %54.7 | Eksik |
| 10 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %53.9 | Eksik |

</details>

<details><summary>MS X • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %37.5 | Eksik |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %30.4 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %28.6 | Eksik |
| 4 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %28.1 | Eksik |
| 5 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %27.2 | Eksik |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %27.0 | Eksik |
| 7 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %26.9 | Eksik |
| 8 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %26.6 | Tuttu |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %26.0 | Tuttu |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %25.2 | Tutmadı |

</details>

<details><summary>MS 2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %59.1 | Tuttu |
| 2 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %53.8 | Eksik |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %52.7 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %51.0 | Tuttu |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %35.5 | Eksik |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %27.4 | Tutmadı |
| 7 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %26.1 | Eksik |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %25.8 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %24.5 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %24.3 | Eksik |

</details>

<details><summary>2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %78.6 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %71.0 | Tuttu |
| 3 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %70.9 | Eksik |
| 4 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %64.5 | Eksik |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %64.4 | Tuttu |
| 6 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %62.5 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %59.5 | Tutmadı |
| 8 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %58.6 | Tuttu |
| 9 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %57.8 | Tutmadı |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %55.0 | Tuttu |

</details>

<details><summary>KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %63.7 | Eksik |
| 2 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %63.5 | Tuttu |
| 3 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %60.7 | Tuttu |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %59.8 | Tuttu |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %58.6 | Tutmadı |
| 6 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %57.5 | Tuttu |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %57.2 | Tuttu |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %56.0 | Tuttu |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %53.1 | Eksik |
| 10 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %51.6 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %53.8 | Eksik |
| 2 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %53.6 | Tuttu |
| 3 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %53.2 | Tuttu |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %50.3 | Tuttu |
| 5 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %48.8 | Tutmadı |
| 6 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %48.1 | Tutmadı |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %45.4 | Tuttu |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %43.8 | Tuttu |
| 9 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %43.7 | Tuttu |
| 10 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %43.7 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %69.0 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %63.9 | Tuttu |
| 3 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %63.8 | Eksik |
| 4 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %46.2 | Tuttu |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %38.8 | Tutmadı |
| 6 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %38.4 | Tutmadı |
| 7 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %38.4 | Eksik |
| 8 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %30.8 | Tutmadı |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %29.8 | Tutmadı |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %29.7 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %9.6 | Eksik |
| 2 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.5 | Tutmadı |
| 3 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %9.2 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.8 | Tutmadı |
| 5 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %7.7 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %7.6 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %7.4 | Tuttu |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.6 | Eksik |
| 9 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.8 | Eksik |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %5.5 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %42.0 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %33.0 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %27.0 | Eksik |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %17.8 | Tutmadı |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %16.5 | Tuttu |
| 6 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %16.5 | Eksik |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %15.3 | Tutmadı |
| 8 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %14.4 | Eksik |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %13.6 | Eksik |
| 10 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.9 | Tutmadı |

</details>

<details><summary>İY 1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %73.9 | Eksik |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %64.0 | Tuttu |
| 3 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %63.2 | Tutmadı |
| 4 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %63.2 | Eksik |
| 5 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %52.3 | Eksik |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %50.5 | Tuttu |
| 7 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %49.8 | Tuttu |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %43.0 | Tuttu |
| 9 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %41.6 | Eksik |
| 10 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %41.5 | Eksik |

</details>

<details><summary>İY X • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %52.5 | Eksik |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %47.8 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %46.2 | Eksik |
| 4 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %43.6 | Eksik |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %43.3 | Eksik |
| 6 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %43.1 | Eksik |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %42.1 | Eksik |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %40.6 | Tutmadı |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %39.8 | Tuttu |
| 10 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %39.2 | Tutmadı |

</details>

<details><summary>İY 2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %43.5 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %37.7 | Tutmadı |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %37.2 | Eksik |
| 4 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %36.9 | Eksik |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %25.5 | Eksik |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %24.4 | Tutmadı |
| 7 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %23.6 | Eksik |
| 8 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %22.6 | Eksik |
| 9 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %22.6 | Tuttu |
| 10 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %22.6 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %56.3 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %49.2 | Tutmadı |
| 3 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %49.2 | Eksik |
| 4 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %43.6 | Eksik |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %43.5 | Tutmadı |
| 6 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %41.7 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %39.9 | Tutmadı |
| 8 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %39.4 | Tutmadı |
| 9 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %38.2 | Tutmadı |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %36.4 | Tutmadı |

</details>

<details><summary>İY KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %26.1 | Eksik |
| 2 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %26.0 | Tutmadı |
| 3 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %25.8 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %23.8 | Tutmadı |
| 5 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %23.1 | Tutmadı |
| 6 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %22.9 | Tutmadı |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %21.4 | Tutmadı |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %20.7 | Tutmadı |
| 9 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %20.2 | Eksik |
| 10 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %20.2 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %9.4 | Eksik |
| 2 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.3 | Tutmadı |
| 3 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %8.6 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %7.8 | Tutmadı |
| 5 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %7.6 | Tutmadı |
| 6 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.2 | Tutmadı |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.3 | Tutmadı |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.9 | Tutmadı |
| 9 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %5.2 | Tutmadı |
| 10 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %5.2 | Eksik |

</details>

<details><summary>5.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %23.2 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %15.8 | Tutmadı |
| 3 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %15.7 | Eksik |
| 4 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %11.4 | Eksik |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %11.3 | Tutmadı |
| 6 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %10.0 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %8.7 | Tutmadı |
| 8 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %8.3 | Tutmadı |
| 9 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %8.0 | Tutmadı |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.7 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %41.3 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %37.2 | Tutmadı |
| 3 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %37.1 | Eksik |
| 4 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %24.6 | Tutmadı |
| 5 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %20.5 | Eksik |
| 6 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %20.5 | Tutmadı |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %20.2 | Tutmadı |
| 8 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %15.8 | Tutmadı |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %15.0 | Tutmadı |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %14.7 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %13.8 | Eksik |
| 2 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %13.7 | Tutmadı |
| 3 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %13.1 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %12.8 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.5 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %12.3 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %12.1 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %11.4 | Eksik |
| 9 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %10.8 | Tutmadı |
| 10 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %10.6 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %21.4 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %16.3 | Tutmadı |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %12.9 | Eksik |
| 4 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %9.4 | Eksik |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.3 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %9.3 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %7.8 | Tutmadı |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.1 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.8 | Eksik |
| 10 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %6.5 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %71.7 | Eksik |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %60.5 | Tuttu |
| 3 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %60.1 | Tutmadı |
| 4 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %60.0 | Eksik |
| 5 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %47.5 | Eksik |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %45.2 | Tuttu |
| 7 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %43.9 | Tuttu |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %35.8 | Tuttu |
| 9 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %34.2 | Eksik |
| 10 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %33.8 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %6.2 | Tuttu |
| 2 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %5.9 | Eksik |
| 3 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.8 | Eksik |
| 4 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %5.8 | Tutmadı |
| 5 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.7 | Tuttu |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.6 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.6 | Eksik |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.4 | Eksik |
| 9 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %5.4 | Tutmadı |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %5.2 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %4.2 | Tutmadı |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %3.6 | Tutmadı |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %3.0 | Eksik |
| 4 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %2.7 | Eksik |
| 5 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %2.6 | Eksik |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %2.4 | Tutmadı |
| 7 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %2.4 | Tutmadı |
| 8 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %2.4 | Eksik |
| 9 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %2.3 | Eksik |
| 10 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %2.1 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %20.3 | Eksik |
| 2 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %19.7 | Tutmadı |
| 3 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %19.5 | Tutmadı |
| 4 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %19.3 | Eksik |
| 5 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %19.3 | Tutmadı |
| 6 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %18.4 | Tutmadı |
| 7 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %18.3 | Eksik |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.9 | Eksik |
| 9 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %17.8 | Tutmadı |
| 10 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %17.1 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %26.1 | Eksik |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %20.8 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %18.8 | Eksik |
| 4 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.4 | Eksik |
| 5 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %16.9 | Eksik |
| 6 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %16.6 | Eksik |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %16.0 | Eksik |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %14.9 | Tutmadı |
| 9 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %14.4 | Tutmadı |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %14.2 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %20.1 | Eksik |
| 2 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %19.0 | Eksik |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %18.1 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %17.0 | Tuttu |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %15.1 | Eksik |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %10.0 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %9.8 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %9.6 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %9.0 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %8.7 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %4.5 | Tutmadı |
| 2 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %4.4 | Tutmadı |
| 3 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %4.2 | Eksik |
| 4 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %4.0 | Eksik |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %4.0 | Tutmadı |
| 6 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %4.0 | Eksik |
| 7 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %3.9 | Tuttu |
| 8 | 202612222045-sporting-estoril | 22.12 12.13 | 23.45 | %3.8 | Eksik |
| 9 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %3.8 | Tutmadı |
| 10 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %3.8 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %6.0 | Tutmadı |
| 2 | 202612222000-inter-milano-lazio-rome | 22.12 12.13 | 23.00 | %5.7 | Eksik |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %5.6 | Tutmadı |
| 4 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.6 | Eksik |
| 5 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.5 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.4 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.4 | Eksik |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.2 | Eksik |
| 9 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %5.2 | Tutmadı |
| 10 | 202612221800-national-bank-olympic-el-qanal | 22.12 09.14 | 21.00 | %5.0 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %36.8 | Tuttu |
| 2 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %31.0 | Eksik |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %30.7 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %30.4 | Tutmadı |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %18.7 | Eksik |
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
| 12 | 2.5 Üst | 1 | 1 | 1/1 · 1/1 | 0.0577 · 0.0538 |
| 12 | 2.5 Üst | 3 | 3 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 12 | 2.5 Üst & KG Var | 1 | 1 | 0/1 · 0/1 | 0.2853 · 0.2806 |
| 12 | 2.5 Üst & KG Var | 3 | 3 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 12 | KG Var | 1 | 1 | 0/1 · 0/1 | 0.4120 · 0.4226 |
| 12 | KG Var | 3 | 3 | 1/3 · 1/3 | 0.3156 · 0.3167 |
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
| 12 | İlk 3 | 1/1 | 3 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 1/1 | 3 | 0 | 1 / 1 | 0 / 0 |
