# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-27

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 15 | 15 | 3 | 9 / 12 | %75.0 | %46.8 – %91.1 | %88.6 | %42.4 | 0.1973 |
| MS 1 | 3 | 15 | 45 | 3 | 36 / 42 | %85.7 | %72.2 – %93.3 | %84.0 | %42.4 | 0.1205 |
| MS 1 | 5 | 15 | 75 | 4 | 56 / 71 | %78.9 | %68.0 – %86.8 | %80.0 | %42.4 | 0.1571 |
| MS 1 | 10 | 15 | 150 | 13 | 97 / 137 | %70.8 | %62.7 – %77.8 | %73.3 | %42.4 | 0.1754 |
| MS X | 1 | 15 | 15 | 3 | 6 / 12 | %50.0 | %25.4 – %74.6 | %34.9 | %24.7 | 0.2722 |
| MS X | 3 | 15 | 45 | 4 | 18 / 41 | %43.9 | %29.9 – %59.0 | %33.5 | %24.7 | 0.2559 |
| MS X | 5 | 15 | 75 | 8 | 23 / 67 | %34.3 | %24.1 – %46.3 | %32.9 | %24.7 | 0.2227 |
| MS X | 10 | 15 | 150 | 18 | 44 / 132 | %33.3 | %25.9 – %41.7 | %31.2 | %24.7 | 0.2202 |
| MS 2 | 1 | 15 | 15 | 3 | 12 / 12 | %100.0 | %75.7 – %100.0 | %87.6 | %32.9 | 0.0210 |
| MS 2 | 3 | 15 | 45 | 6 | 34 / 39 | %87.2 | %73.3 – %94.4 | %79.9 | %32.9 | 0.1146 |
| MS 2 | 5 | 15 | 75 | 6 | 53 / 69 | %76.8 | %65.6 – %85.2 | %73.7 | %32.9 | 0.1571 |
| MS 2 | 10 | 15 | 150 | 14 | 85 / 136 | %62.5 | %54.1 – %70.2 | %64.6 | %32.9 | 0.1975 |
| 2.5 Üst | 1 | 15 | 15 | 0 | 11 / 15 | %73.3 | %48.0 – %89.1 | %78.0 | %54.3 | 0.1966 |
| 2.5 Üst | 3 | 15 | 45 | 0 | 32 / 45 | %71.1 | %56.6 – %82.3 | %74.0 | %54.3 | 0.2086 |
| 2.5 Üst | 5 | 15 | 75 | 0 | 52 / 75 | %69.3 | %58.2 – %78.6 | %71.3 | %54.3 | 0.2113 |
| 2.5 Üst | 10 | 14 | 140 | 8 | 87 / 132 | %65.9 | %57.5 – %73.4 | %68.8 | %54.4 | 0.2171 |
| KG Var | 1 | 15 | 15 | 0 | 10 / 15 | %66.7 | %41.7 – %84.8 | %66.2 | %55.4 | 0.2409 |
| KG Var | 3 | 15 | 45 | 4 | 26 / 41 | %63.4 | %48.1 – %76.4 | %65.0 | %55.4 | 0.2375 |
| KG Var | 5 | 15 | 75 | 4 | 45 / 71 | %63.4 | %51.8 – %73.6 | %63.9 | %55.4 | 0.2361 |
| KG Var | 10 | 14 | 140 | 12 | 75 / 128 | %58.6 | %49.9 – %66.8 | %62.4 | %55.4 | 0.2436 |
| 2.5 Üst & KG Var | 1 | 15 | 15 | 0 | 11 / 15 | %73.3 | %48.0 – %89.1 | %57.1 | %43.1 | 0.2471 |
| 2.5 Üst & KG Var | 3 | 15 | 45 | 2 | 27 / 43 | %62.8 | %47.9 – %75.6 | %55.8 | %43.1 | 0.2529 |
| 2.5 Üst & KG Var | 5 | 15 | 75 | 3 | 42 / 72 | %58.3 | %46.8 – %69.0 | %54.4 | %43.1 | 0.2427 |
| 2.5 Üst & KG Var | 10 | 14 | 140 | 10 | 68 / 130 | %52.3 | %43.8 – %60.7 | %52.6 | %43.1 | 0.2524 |
| MS 1 & 2.5 Üst | 1 | 15 | 15 | 0 | 10 / 15 | %66.7 | %41.7 – %84.8 | %68.7 | %26.4 | 0.2221 |
| MS 1 & 2.5 Üst | 3 | 15 | 45 | 1 | 24 / 44 | %54.5 | %40.1 – %68.3 | %60.4 | %26.4 | 0.2370 |
| MS 1 & 2.5 Üst | 5 | 15 | 75 | 2 | 35 / 73 | %47.9 | %36.9 – %59.2 | %55.5 | %26.4 | 0.2260 |
| MS 1 & 2.5 Üst | 10 | 14 | 140 | 7 | 56 / 133 | %42.1 | %34.1 – %50.6 | %50.1 | %26.5 | 0.2202 |
| MS X & 2.5 Üst | 1 | 15 | 15 | 1 | 2 / 14 | %14.3 | %4.0 – %39.9 | %10.2 | %7.8 | 0.1242 |
| MS X & 2.5 Üst | 3 | 15 | 45 | 3 | 3 / 42 | %7.1 | %2.5 – %19.0 | %9.6 | %7.8 | 0.0669 |
| MS X & 2.5 Üst | 5 | 15 | 75 | 4 | 8 / 71 | %11.3 | %5.8 – %20.7 | %9.3 | %7.8 | 0.0988 |
| MS X & 2.5 Üst | 10 | 14 | 140 | 12 | 13 / 128 | %10.2 | %6.0 – %16.6 | %8.9 | %7.7 | 0.0914 |
| MS 2 & 2.5 Üst | 1 | 15 | 15 | 1 | 11 / 14 | %78.6 | %52.4 – %92.4 | %60.6 | %20.1 | 0.1809 |
| MS 2 & 2.5 Üst | 3 | 15 | 45 | 1 | 26 / 44 | %59.1 | %44.4 – %72.3 | %51.7 | %20.1 | 0.2320 |
| MS 2 & 2.5 Üst | 5 | 15 | 75 | 2 | 37 / 73 | %50.7 | %39.5 – %61.8 | %47.2 | %20.1 | 0.2237 |
| MS 2 & 2.5 Üst | 10 | 14 | 140 | 9 | 53 / 131 | %40.5 | %32.4 – %49.0 | %41.7 | %20.1 | 0.2149 |
| İY 1 | 1 | 15 | 15 | 3 | 8 / 12 | %66.7 | %39.1 – %86.2 | %70.1 | %33.6 | 0.2230 |
| İY 1 | 3 | 15 | 45 | 3 | 29 / 42 | %69.0 | %54.0 – %80.9 | %64.5 | %33.6 | 0.2234 |
| İY 1 | 5 | 15 | 75 | 6 | 47 / 69 | %68.1 | %56.4 – %77.9 | %61.1 | %33.6 | 0.2220 |
| İY 1 | 10 | 15 | 150 | 14 | 75 / 136 | %55.1 | %46.8 – %63.3 | %55.5 | %33.6 | 0.2256 |
| İY X | 1 | 15 | 15 | 0 | 10 / 15 | %66.7 | %41.7 – %84.8 | %50.3 | %38.0 | 0.2340 |
| İY X | 3 | 15 | 45 | 6 | 25 / 39 | %64.1 | %48.4 – %77.3 | %49.1 | %38.0 | 0.2450 |
| İY X | 5 | 15 | 75 | 11 | 38 / 64 | %59.4 | %47.1 – %70.5 | %48.2 | %38.0 | 0.2423 |
| İY X | 10 | 15 | 150 | 24 | 65 / 126 | %51.6 | %42.9 – %60.1 | %46.6 | %38.0 | 0.2442 |
| İY 2 | 1 | 15 | 15 | 3 | 8 / 12 | %66.7 | %39.1 – %86.2 | %68.1 | %28.4 | 0.2010 |
| İY 2 | 3 | 15 | 45 | 5 | 26 / 40 | %65.0 | %49.5 – %77.9 | %59.6 | %28.4 | 0.2153 |
| İY 2 | 5 | 15 | 75 | 6 | 40 / 69 | %58.0 | %46.2 – %68.9 | %54.5 | %28.4 | 0.2212 |
| İY 2 | 10 | 15 | 150 | 15 | 68 / 135 | %50.4 | %42.0 – %58.7 | %47.7 | %28.4 | 0.2256 |
| İY 1.5 Üst | 1 | 15 | 15 | 0 | 8 / 15 | %53.3 | %30.1 – %75.2 | %55.5 | %37.7 | 0.2725 |
| İY 1.5 Üst | 3 | 15 | 45 | 1 | 22 / 44 | %50.0 | %35.8 – %64.2 | %51.7 | %37.7 | 0.2556 |
| İY 1.5 Üst | 5 | 15 | 75 | 2 | 33 / 73 | %45.2 | %34.3 – %56.6 | %49.3 | %37.7 | 0.2523 |
| İY 1.5 Üst | 10 | 14 | 140 | 10 | 58 / 130 | %44.6 | %36.3 – %53.2 | %47.2 | %37.6 | 0.2513 |
| İY KG Var | 1 | 15 | 15 | 2 | 4 / 13 | %30.8 | %12.7 – %57.6 | %28.0 | %22.0 | 0.2327 |
| İY KG Var | 3 | 15 | 45 | 5 | 13 / 40 | %32.5 | %20.1 – %48.0 | %27.3 | %22.0 | 0.2363 |
| İY KG Var | 5 | 15 | 75 | 6 | 20 / 69 | %29.0 | %19.6 – %40.6 | %26.5 | %22.0 | 0.2101 |
| İY KG Var | 10 | 14 | 140 | 15 | 33 / 125 | %26.4 | %19.5 – %34.7 | %25.5 | %22.0 | 0.1979 |
| İki Yarıda KG Var | 1 | 15 | 15 | 2 | 1 / 13 | %7.7 | %1.4 – %33.3 | %10.8 | %5.7 | 0.0769 |
| İki Yarıda KG Var | 3 | 15 | 45 | 5 | 3 / 40 | %7.5 | %2.6 – %19.9 | %10.2 | %5.7 | 0.0728 |
| İki Yarıda KG Var | 5 | 15 | 75 | 7 | 6 / 68 | %8.8 | %4.1 – %17.9 | %9.8 | %5.7 | 0.0815 |
| İki Yarıda KG Var | 10 | 14 | 140 | 15 | 9 / 125 | %7.2 | %3.8 – %13.1 | %9.0 | %5.7 | 0.0681 |
| 5.5 Üst | 1 | 15 | 15 | 0 | 2 / 15 | %13.3 | %3.7 – %37.9 | %23.2 | %7.7 | 0.1279 |
| 5.5 Üst | 3 | 15 | 45 | 0 | 11 / 45 | %24.4 | %14.2 – %38.7 | %19.4 | %7.7 | 0.1889 |
| 5.5 Üst | 5 | 15 | 75 | 0 | 12 / 75 | %16.0 | %9.4 – %25.9 | %17.3 | %7.7 | 0.1310 |
| 5.5 Üst | 10 | 14 | 140 | 8 | 20 / 132 | %15.2 | %10.0 – %22.2 | %15.2 | %7.7 | 0.1246 |
| İY 1 & İY 1.5 Üst | 1 | 8 | 8 | 0 | 3 / 8 | %37.5 | %13.7 – %69.4 | %38.7 | %13.7 | 0.2245 |
| İY 1 & İY 1.5 Üst | 3 | 8 | 24 | 1 | 6 / 23 | %26.1 | %12.5 – %46.5 | %32.0 | %13.7 | 0.1778 |
| İY 1 & İY 1.5 Üst | 5 | 8 | 40 | 1 | 6 / 39 | %15.4 | %7.2 – %29.7 | %27.9 | %13.7 | 0.1281 |
| İY 1 & İY 1.5 Üst | 10 | 7 | 70 | 7 | 11 / 63 | %17.5 | %10.0 – %28.6 | %25.2 | %13.6 | 0.1443 |
| İY X & İY 1.5 Üst | 1 | 8 | 8 | 0 | 1 / 8 | %12.5 | %2.2 – %47.1 | %14.0 | %11.7 | 0.1111 |
| İY X & İY 1.5 Üst | 3 | 8 | 24 | 3 | 3 / 21 | %14.3 | %5.0 – %34.6 | %13.6 | %11.7 | 0.1226 |
| İY X & İY 1.5 Üst | 5 | 8 | 40 | 3 | 6 / 37 | %16.2 | %7.7 – %31.1 | %13.3 | %11.7 | 0.1373 |
| İY X & İY 1.5 Üst | 10 | 7 | 70 | 8 | 7 / 62 | %11.3 | %5.6 – %21.5 | %13.1 | %11.6 | 0.1014 |
| İY 2 & İY 1.5 Üst | 1 | 8 | 8 | 1 | 3 / 7 | %42.9 | %15.8 – %75.0 | %30.3 | %10.7 | 0.2729 |
| İY 2 & İY 1.5 Üst | 3 | 8 | 24 | 1 | 6 / 23 | %26.1 | %12.5 – %46.5 | %24.0 | %10.7 | 0.1762 |
| İY 2 & İY 1.5 Üst | 5 | 8 | 40 | 3 | 9 / 37 | %24.3 | %13.4 – %40.1 | %21.5 | %10.7 | 0.1649 |
| İY 2 & İY 1.5 Üst | 10 | 7 | 70 | 8 | 15 / 62 | %24.2 | %15.2 – %36.2 | %19.3 | %10.9 | 0.1760 |
| İY/MS 1/1 | 1 | 15 | 15 | 3 | 8 / 12 | %66.7 | %39.1 – %86.2 | %67.8 | %24.6 | 0.2222 |
| İY/MS 1/1 | 3 | 15 | 45 | 3 | 28 / 42 | %66.7 | %51.6 – %79.0 | %61.5 | %24.6 | 0.2300 |
| İY/MS 1/1 | 5 | 15 | 75 | 4 | 43 / 71 | %60.6 | %48.9 – %71.1 | %57.2 | %24.6 | 0.2337 |
| İY/MS 1/1 | 10 | 15 | 150 | 14 | 66 / 136 | %48.5 | %40.3 – %56.9 | %50.9 | %24.6 | 0.2239 |
| İY/MS 1/0 | 1 | 15 | 15 | 2 | 2 / 13 | %15.4 | %4.3 – %42.2 | %6.4 | %5.9 | 0.1382 |
| İY/MS 1/0 | 3 | 15 | 45 | 6 | 2 / 39 | %5.1 | %1.4 – %16.9 | %6.3 | %5.9 | 0.0486 |
| İY/MS 1/0 | 5 | 15 | 75 | 8 | 2 / 67 | %3.0 | %0.8 – %10.2 | %6.2 | %5.9 | 0.0299 |
| İY/MS 1/0 | 10 | 15 | 150 | 20 | 7 / 130 | %5.4 | %2.6 – %10.7 | %6.1 | %5.9 | 0.0509 |
| İY/MS 1/2 | 1 | 15 | 15 | 2 | 3 / 13 | %23.1 | %8.2 – %50.3 | %4.6 | %3.1 | 0.2126 |
| İY/MS 1/2 | 3 | 15 | 45 | 5 | 3 / 40 | %7.5 | %2.6 – %19.9 | %4.4 | %3.1 | 0.0703 |
| İY/MS 1/2 | 5 | 15 | 75 | 8 | 5 / 67 | %7.5 | %3.2 – %16.3 | %4.2 | %3.1 | 0.0700 |
| İY/MS 1/2 | 10 | 15 | 150 | 16 | 5 / 134 | %3.7 | %1.6 – %8.4 | %3.9 | %3.1 | 0.0357 |
| İY/MS 0/1 | 1 | 15 | 15 | 2 | 0 / 13 | %0.0 | %0.0 – %22.8 | %21.9 | %15.3 | 0.0479 |
| İY/MS 0/1 | 3 | 15 | 45 | 3 | 7 / 42 | %16.7 | %8.3 – %30.6 | %21.1 | %15.3 | 0.1418 |
| İY/MS 0/1 | 5 | 15 | 75 | 7 | 15 / 68 | %22.1 | %13.8 – %33.3 | %20.6 | %15.3 | 0.1738 |
| İY/MS 0/1 | 10 | 15 | 150 | 15 | 27 / 135 | %20.0 | %14.1 – %27.5 | %19.6 | %15.3 | 0.1601 |
| İY/MS 0/0 | 1 | 15 | 15 | 0 | 5 / 15 | %33.3 | %15.2 – %58.3 | %23.4 | %12.9 | 0.2263 |
| İY/MS 0/0 | 3 | 15 | 45 | 6 | 11 / 39 | %28.2 | %16.5 – %43.8 | %22.3 | %12.9 | 0.2025 |
| İY/MS 0/0 | 5 | 15 | 75 | 11 | 15 / 64 | %23.4 | %14.7 – %35.1 | %21.7 | %12.9 | 0.1761 |
| İY/MS 0/0 | 10 | 15 | 150 | 24 | 28 / 126 | %22.2 | %15.8 – %30.2 | %20.0 | %12.9 | 0.1707 |
| İY/MS 0/2 | 1 | 15 | 15 | 2 | 1 / 13 | %7.7 | %1.4 – %33.3 | %22.5 | %9.8 | 0.0929 |
| İY/MS 0/2 | 3 | 15 | 45 | 7 | 8 / 38 | %21.1 | %11.1 – %36.3 | %21.4 | %9.8 | 0.1672 |
| İY/MS 0/2 | 5 | 15 | 75 | 8 | 14 / 67 | %20.9 | %12.9 – %32.1 | %20.6 | %9.8 | 0.1669 |
| İY/MS 0/2 | 10 | 15 | 150 | 17 | 28 / 133 | %21.1 | %15.0 – %28.7 | %19.3 | %9.8 | 0.1671 |
| İY/MS 2/1 | 1 | 15 | 15 | 2 | 0 / 13 | %0.0 | %0.0 – %22.8 | %4.5 | %2.5 | 0.0020 |
| İY/MS 2/1 | 3 | 15 | 45 | 9 | 0 / 36 | %0.0 | %0.0 – %9.6 | %4.4 | %2.5 | 0.0019 |
| İY/MS 2/1 | 5 | 15 | 75 | 11 | 0 / 64 | %0.0 | %0.0 – %5.7 | %4.2 | %2.5 | 0.0018 |
| İY/MS 2/1 | 10 | 15 | 150 | 17 | 5 / 133 | %3.8 | %1.6 – %8.5 | %4.0 | %2.5 | 0.0363 |
| İY/MS 2/0 | 1 | 15 | 15 | 2 | 1 / 13 | %7.7 | %1.4 – %33.3 | %6.1 | %6.0 | 0.0709 |
| İY/MS 2/0 | 3 | 15 | 45 | 6 | 4 / 39 | %10.3 | %4.1 – %23.6 | %6.0 | %6.0 | 0.0935 |
| İY/MS 2/0 | 5 | 15 | 75 | 7 | 4 / 68 | %5.9 | %2.3 – %14.2 | %6.0 | %6.0 | 0.0551 |
| İY/MS 2/0 | 10 | 15 | 150 | 21 | 9 / 129 | %7.0 | %3.7 – %12.7 | %5.9 | %6.0 | 0.0649 |
| İY/MS 2/2 | 1 | 15 | 15 | 3 | 8 / 12 | %66.7 | %39.1 – %86.2 | %65.8 | %19.9 | 0.1977 |
| İY/MS 2/2 | 3 | 15 | 45 | 5 | 23 / 40 | %57.5 | %42.2 – %71.5 | %56.1 | %19.9 | 0.2233 |
| İY/MS 2/2 | 5 | 15 | 75 | 6 | 35 / 69 | %50.7 | %39.2 – %62.2 | %50.2 | %19.9 | 0.2221 |
| İY/MS 2/2 | 10 | 15 | 150 | 16 | 56 / 134 | %41.8 | %33.8 – %50.3 | %42.2 | %19.9 | 0.2162 |

### 2026-12-27 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %86.4 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %75.5 | Tuttu |
| 3 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %72.6 | Tutmadı |
| 4 | 202612271300-club-sportif-sfaxien-es-metlaoui | 27.12 05.58 | 16.00 | %71.8 | Tutmadı |
| 5 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %71.1 | Tutmadı |
| 6 | 202612271215-kuching-city-star-city-fc | 27.12 05.58 | 15.15 | %68.8 | Eksik |
| 7 | 202612271300-club-africain-club-sportif-de-hammam-lif | 27.12 08.58 | 16.00 | %68.6 | Tuttu |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %65.6 | Tutmadı |
| 9 | 202612271300-union-sportive-monastirienne-olympique-beja | 27.12 08.58 | 16.00 | %65.1 | Tuttu |
| 10 | 202612271400-mantova-1911-calcio-padova | 27.12 05.58 | 17.00 | %63.8 | Tuttu |

</details>

<details><summary>MS X • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271500-sharkia-enppi-national-bank-of-egypt-club | 27.12 10.44 | 18.00 | %36.3 | Tutmadı |
| 2 | 202612271500-sidama-bunna-saint-george-fc | 27.12 10.44 | 18.00 | %36.1 | Tuttu |
| 3 | 202612271200-negele-arsi-ketema-fasil-kane-fc | 27.12 05.58 | 15.00 | %36.0 | Tuttu |
| 4 | 202612271230-ethiopia-nigd-bank-wolayita-decha-fc | 27.12 07.58 | 15.30 | %35.4 | Tutmadı |
| 5 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %34.7 | Eksik |
| 6 | 202612271400-fc-sudtirol-carrarese-calcio | 27.12 05.58 | 17.00 | %33.3 | Tutmadı |
| 7 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %31.8 | Eksik |
| 8 | 202612271400-ss-arezzo-l-r-vicenza | 27.12 05.58 | 17.00 | %31.3 | Tuttu |
| 9 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %31.1 | Eksik |
| 10 | 202612271400-virtus-entella-benevento | 27.12 05.58 | 17.00 | %30.6 | Tutmadı |

</details>

<details><summary>MS 2 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %69.7 | Eksik |
| 2 | 202612271300-al-gharafa-sc-al-ahli | 27.12 08.58 | 16.00 | %67.6 | Tuttu |
| 3 | 202612271300-kelantan-red-warrior-fc-melaka-fc | 27.12 08.58 | 16.00 | %61.5 | Tuttu |
| 4 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %58.3 | Tuttu |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %51.0 | Tutmadı |
| 6 | 202612271245-dibba-al-fujairah-al-oruba | 27.12 10.44 | 15.45 | %46.1 | Tuttu |
| 7 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %45.2 | Eksik |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %43.3 | Tutmadı |
| 9 | 202612271400-virtus-entella-benevento | 27.12 05.58 | 17.00 | %42.9 | Tutmadı |
| 10 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %42.2 | Tuttu |

</details>

<details><summary>2.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %78.5 | Tuttu |
| 2 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %68.5 | Tutmadı |
| 3 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %64.2 | Tuttu |
| 4 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %62.4 | Tuttu |
| 5 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %60.7 | Tuttu |
| 6 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %59.7 | Eksik |
| 7 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %59.5 | Tutmadı |
| 8 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %59.5 | Eksik |
| 9 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %59.3 | Tutmadı |
| 10 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %59.2 | Tutmadı |

</details>

<details><summary>KG Var • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %62.0 | Tuttu |
| 2 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %61.6 | Eksik |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %59.3 | Eksik |
| 4 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %58.8 | Tuttu |
| 5 | 202612271400-avs-futebol-sad-fc-porto-b | 27.12 05.58 | 17.00 | %58.6 | Tuttu |
| 6 | 202612271400-cremonese-ascoli | 27.12 05.58 | 17.00 | %58.2 | Tuttu |
| 7 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %58.0 | Tutmadı |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %58.0 | Tutmadı |
| 9 | 202612271130-modena-fc-2018-palermo-fc | 27.12 05.58 | 14.30 | %57.5 | Tuttu |
| 10 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %57.2 | Tutmadı |

</details>

<details><summary>2.5 Üst &amp; KG Var • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %51.6 | Tuttu |
| 2 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %50.4 | Tutmadı |
| 3 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %50.3 | Eksik |
| 4 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %48.7 | Tuttu |
| 5 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %48.5 | Tuttu |
| 6 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %47.0 | Tutmadı |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %46.7 | Eksik |
| 8 | 202612271400-avs-futebol-sad-fc-porto-b | 27.12 05.58 | 17.00 | %46.4 | Tuttu |
| 9 | 202612271400-cremonese-ascoli | 27.12 05.58 | 17.00 | %45.9 | Tutmadı |
| 10 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %45.8 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %71.6 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %54.1 | Tuttu |
| 3 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %54.0 | Tutmadı |
| 4 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %48.9 | Tutmadı |
| 5 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %43.3 | Tutmadı |
| 6 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %42.7 | Tutmadı |
| 7 | 202612271400-mantova-1911-calcio-padova | 27.12 05.58 | 17.00 | %42.2 | Tutmadı |
| 8 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %41.1 | Tutmadı |
| 9 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %38.5 | Eksik |
| 10 | 202612271100-chonburi-fc-sukhothai-fc | 27.12 05.58 | 14.00 | %38.1 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %9.3 | Eksik |
| 2 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %9.1 | Tuttu |
| 3 | 202612271130-modena-fc-2018-palermo-fc | 27.12 05.58 | 14.30 | %8.7 | Tutmadı |
| 4 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %8.6 | Eksik |
| 5 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %8.5 | Tutmadı |
| 6 | 202612271400-cremonese-ascoli | 27.12 05.58 | 17.00 | %8.3 | Tutmadı |
| 7 | 202612271400-avs-futebol-sad-fc-porto-b | 27.12 05.58 | 17.00 | %8.2 | Tutmadı |
| 8 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %7.8 | Eksik |
| 9 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %7.6 | Tutmadı |
| 10 | 202612271400-us-catanzaro-1929-empoli-fc | 27.12 05.58 | 17.00 | %7.6 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %47.7 | Eksik |
| 2 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %40.6 | Tuttu |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %27.4 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %25.2 | Eksik |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %24.9 | Tutmadı |
| 6 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %24.1 | Eksik |
| 7 | 202612271400-virtus-entella-benevento | 27.12 05.58 | 17.00 | %23.7 | Tutmadı |
| 8 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %22.1 | Eksik |
| 9 | 202612271400-avs-futebol-sad-fc-porto-b | 27.12 05.58 | 17.00 | %20.5 | Tuttu |
| 10 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %19.7 | Eksik |

</details>

<details><summary>İY 1 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %67.4 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %56.1 | Tutmadı |
| 3 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %54.0 | Tutmadı |
| 4 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %53.2 | Tutmadı |
| 5 | 202612271215-kuching-city-star-city-fc | 27.12 05.58 | 15.15 | %50.9 | Eksik |
| 6 | 202612271300-club-sportif-sfaxien-es-metlaoui | 27.12 05.58 | 16.00 | %50.6 | Tutmadı |
| 7 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %48.2 | Tutmadı |
| 8 | 202612271300-club-africain-club-sportif-de-hammam-lif | 27.12 08.58 | 16.00 | %47.8 | Tuttu |
| 9 | 202612271400-mantova-1911-calcio-padova | 27.12 05.58 | 17.00 | %47.3 | Tutmadı |
| 10 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %46.9 | Tutmadı |

</details>

<details><summary>İY X • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271500-sharkia-enppi-national-bank-of-egypt-club | 27.12 10.44 | 18.00 | %50.4 | Tutmadı |
| 2 | 202612271230-ethiopia-nigd-bank-wolayita-decha-fc | 27.12 07.58 | 15.30 | %50.3 | Tuttu |
| 3 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %50.1 | Eksik |
| 4 | 202612271200-negele-arsi-ketema-fasil-kane-fc | 27.12 05.58 | 15.00 | %50.0 | Tuttu |
| 5 | 202612271500-sidama-bunna-saint-george-fc | 27.12 10.44 | 18.00 | %49.4 | Tuttu |
| 6 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %47.2 | Eksik |
| 7 | 202612271400-fc-sudtirol-carrarese-calcio | 27.12 05.58 | 17.00 | %46.5 | Tutmadı |
| 8 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %46.4 | Tuttu |
| 9 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %45.8 | Eksik |
| 10 | 202612271400-ss-arezzo-l-r-vicenza | 27.12 05.58 | 17.00 | %45.5 | Tuttu |

</details>

<details><summary>İY 2 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %50.1 | Eksik |
| 2 | 202612271300-al-gharafa-sc-al-ahli | 27.12 08.58 | 16.00 | %48.5 | Tuttu |
| 3 | 202612271300-kelantan-red-warrior-fc-melaka-fc | 27.12 08.58 | 16.00 | %44.5 | Tutmadı |
| 4 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %43.0 | Tuttu |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %34.8 | Tutmadı |
| 6 | 202612271245-dibba-al-fujairah-al-oruba | 27.12 10.44 | 15.45 | %34.2 | Tutmadı |
| 7 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %33.9 | Tuttu |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %33.4 | Tutmadı |
| 9 | 202612271400-virtus-entella-benevento | 27.12 05.58 | 17.00 | %32.0 | Tutmadı |
| 10 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %31.8 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %56.3 | Tutmadı |
| 2 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %47.3 | Tutmadı |
| 3 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %43.6 | Tuttu |
| 4 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %42.3 | Tuttu |
| 5 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %40.5 | Tutmadı |
| 6 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %40.2 | Tutmadı |
| 7 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %40.0 | Eksik |
| 8 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %39.9 | Tutmadı |
| 9 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %39.8 | Tutmadı |
| 10 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %39.7 | Eksik |

</details>

<details><summary>İY KG Var • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %25.1 | Tuttu |
| 2 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %24.3 | Eksik |
| 3 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %24.3 | Tutmadı |
| 4 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %23.1 | Tutmadı |
| 5 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %23.1 | Tutmadı |
| 6 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %22.3 | Eksik |
| 7 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %22.2 | Tutmadı |
| 8 | 202612271400-cremonese-ascoli | 27.12 05.58 | 17.00 | %22.1 | Tutmadı |
| 9 | 202612271400-avs-futebol-sad-fc-porto-b | 27.12 05.58 | 17.00 | %22.1 | Tuttu |
| 10 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %21.9 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %8.5 | Tutmadı |
| 2 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %8.1 | Eksik |
| 3 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %7.8 | Tutmadı |
| 4 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %7.3 | Tutmadı |
| 5 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %6.9 | Eksik |
| 6 | 202612271400-avs-futebol-sad-fc-porto-b | 27.12 05.58 | 17.00 | %6.8 | Tuttu |
| 7 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %6.8 | Tutmadı |
| 8 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %6.7 | Tutmadı |
| 9 | 202612271400-cremonese-ascoli | 27.12 05.58 | 17.00 | %6.7 | Tutmadı |
| 10 | 202612271400-us-catanzaro-1929-empoli-fc | 27.12 05.58 | 17.00 | %6.5 | Tutmadı |

</details>

<details><summary>5.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %23.1 | Tutmadı |
| 2 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %13.9 | Tutmadı |
| 3 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %11.2 | Tuttu |
| 4 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %10.2 | Tutmadı |
| 5 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %9.1 | Tutmadı |
| 6 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %8.8 | Eksik |
| 7 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %8.7 | Tutmadı |
| 8 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %8.6 | Tutmadı |
| 9 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %8.6 | Tutmadı |
| 10 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %8.5 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %43.8 | Tutmadı |
| 2 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %30.1 | Tutmadı |
| 3 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %29.8 | Tutmadı |
| 4 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %26.3 | Tutmadı |
| 5 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %22.7 | Tutmadı |
| 6 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %22.7 | Tutmadı |
| 7 | 202612271400-mantova-1911-calcio-padova | 27.12 05.58 | 17.00 | %22.3 | Tutmadı |
| 8 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %21.5 | Tutmadı |
| 9 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %20.3 | Tuttu |
| 10 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %20.0 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %13.4 | Tutmadı |
| 2 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %13.4 | Eksik |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %12.9 | Eksik |
| 4 | 202612271400-avs-futebol-sad-fc-porto-b | 27.12 05.58 | 17.00 | %12.7 | Tuttu |
| 5 | 202612271400-cremonese-ascoli | 27.12 05.58 | 17.00 | %12.7 | Tutmadı |
| 6 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %12.6 | Tutmadı |
| 7 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %12.6 | Tutmadı |
| 8 | 202612271130-modena-fc-2018-palermo-fc | 27.12 05.58 | 14.30 | %12.5 | Tutmadı |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %12.3 | Eksik |
| 10 | 202612271400-us-catanzaro-1929-empoli-fc | 27.12 05.58 | 17.00 | %12.3 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 36 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %24.8 | Eksik |
| 2 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %20.7 | Tutmadı |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %13.7 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %12.4 | Eksik |
| 5 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %12.1 | Eksik |
| 6 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %11.7 | Tutmadı |
| 7 | 202612271400-virtus-entella-benevento | 27.12 05.58 | 17.00 | %11.4 | Tutmadı |
| 8 | 202612271400-avs-futebol-sad-fc-porto-b | 27.12 05.58 | 17.00 | %10.3 | Tutmadı |
| 9 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %10.3 | Eksik |
| 10 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %9.8 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %64.6 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %51.8 | Tutmadı |
| 3 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %48.6 | Tutmadı |
| 4 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %48.5 | Tutmadı |
| 5 | 202612271300-club-sportif-sfaxien-es-metlaoui | 27.12 05.58 | 16.00 | %46.8 | Tutmadı |
| 6 | 202612271215-kuching-city-star-city-fc | 27.12 05.58 | 15.15 | %45.5 | Eksik |
| 7 | 202612271300-club-africain-club-sportif-de-hammam-lif | 27.12 08.58 | 16.00 | %43.7 | Tuttu |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %42.5 | Tutmadı |
| 9 | 202612271400-mantova-1911-calcio-padova | 27.12 05.58 | 17.00 | %41.3 | Tutmadı |
| 10 | 202612271300-union-sportive-monastirienne-olympique-beja | 27.12 08.58 | 16.00 | %40.8 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271130-modena-fc-2018-palermo-fc | 27.12 05.58 | 14.30 | %6.6 | Tutmadı |
| 2 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %6.4 | Eksik |
| 3 | 202612271400-fc-sudtirol-carrarese-calcio | 27.12 05.58 | 17.00 | %6.3 | Tutmadı |
| 4 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.3 | Tutmadı |
| 5 | 202612271500-sidama-bunna-saint-george-fc | 27.12 10.44 | 18.00 | %6.3 | Tutmadı |
| 6 | 202612271300-esperance-sportive-de-zarzis-etoile-sportive-du-sahel | 27.12 08.58 | 16.00 | %6.2 | Tutmadı |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %6.2 | Eksik |
| 8 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %6.1 | Eksik |
| 9 | 202612271200-negele-arsi-ketema-fasil-kane-fc | 27.12 05.58 | 15.00 | %6.1 | Tutmadı |
| 10 | 202612271500-sharkia-enppi-national-bank-of-egypt-club | 27.12 10.44 | 18.00 | %6.1 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271300-kelantan-red-warrior-fc-melaka-fc | 27.12 08.58 | 16.00 | %4.2 | Tutmadı |
| 2 | 202612271300-al-gharafa-sc-al-ahli | 27.12 08.58 | 16.00 | %4.1 | Tutmadı |
| 3 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %4.1 | Tutmadı |
| 4 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %4.0 | Tutmadı |
| 5 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %3.9 | Eksik |
| 6 | 202612271245-dibba-al-fujairah-al-oruba | 27.12 10.44 | 15.45 | %3.2 | Tutmadı |
| 7 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %3.2 | Tutmadı |
| 8 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %3.0 | Eksik |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %3.0 | Eksik |
| 10 | 202612271400-virtus-entella-benevento | 27.12 05.58 | 17.00 | %2.7 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271300-club-sportif-sfaxien-es-metlaoui | 27.12 05.58 | 16.00 | %22.5 | Tutmadı |
| 2 | 202612271300-club-africain-club-sportif-de-hammam-lif | 27.12 08.58 | 16.00 | %22.5 | Tutmadı |
| 3 | 202612271300-union-sportive-monastirienne-olympique-beja | 27.12 08.58 | 16.00 | %21.5 | Tuttu |
| 4 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %20.4 | Tutmadı |
| 5 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %19.9 | Tuttu |
| 6 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %19.4 | Tutmadı |
| 7 | 202612271215-kuching-city-star-city-fc | 27.12 05.58 | 15.15 | %19.3 | Eksik |
| 8 | 202612271400-mantova-1911-calcio-padova | 27.12 05.58 | 17.00 | %18.9 | Tuttu |
| 9 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %18.6 | Eksik |
| 10 | 202612271100-khonkaen-united-fc-uttaradit-fc | 27.12 08.58 | 14.00 | %18.5 | Tuttu |

</details>

<details><summary>İY/MS 0/0 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271500-sharkia-enppi-national-bank-of-egypt-club | 27.12 10.44 | 18.00 | %24.4 | Tutmadı |
| 2 | 202612271200-negele-arsi-ketema-fasil-kane-fc | 27.12 05.58 | 15.00 | %24.0 | Tuttu |
| 3 | 202612271230-ethiopia-nigd-bank-wolayita-decha-fc | 27.12 07.58 | 15.30 | %23.9 | Tutmadı |
| 4 | 202612271500-sidama-bunna-saint-george-fc | 27.12 10.44 | 18.00 | %23.8 | Tuttu |
| 5 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %23.3 | Eksik |
| 6 | 202612271400-fc-sudtirol-carrarese-calcio | 27.12 05.58 | 17.00 | %20.9 | Tutmadı |
| 7 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %19.7 | Eksik |
| 8 | 202612271400-ss-arezzo-l-r-vicenza | 27.12 05.58 | 17.00 | %19.7 | Tuttu |
| 9 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %19.5 | Eksik |
| 10 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %19.2 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %20.7 | Eksik |
| 2 | 202612271300-al-gharafa-sc-al-ahli | 27.12 08.58 | 16.00 | %20.3 | Tutmadı |
| 3 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %19.5 | Tutmadı |
| 4 | 202612271300-kelantan-red-warrior-fc-melaka-fc | 27.12 08.58 | 16.00 | %19.0 | Tuttu |
| 5 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %18.1 | Tutmadı |
| 6 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %17.6 | Eksik |
| 7 | 202612271245-dibba-al-fujairah-al-oruba | 27.12 10.44 | 15.45 | %16.3 | Tuttu |
| 8 | 202612271400-virtus-entella-benevento | 27.12 05.58 | 17.00 | %15.9 | Tutmadı |
| 9 | 202612271230-ethiopia-nigd-bank-wolayita-decha-fc | 27.12 07.58 | 15.30 | %15.6 | Tutmadı |
| 10 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %14.9 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271500-krc-genk-lommel-sk | 27.12 10.44 | 18.00 | %4.3 | Tutmadı |
| 2 | 202612271215-kuching-city-star-city-fc | 27.12 05.58 | 15.15 | %4.1 | Eksik |
| 3 | 202612271100-ratchaburi-fc-rasisalai-united | 27.12 05.58 | 14.00 | %4.1 | Tutmadı |
| 4 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %3.9 | Tutmadı |
| 5 | 202612271230-anderlecht-sint-truidense | 27.12 05.58 | 15.30 | %3.9 | Tutmadı |
| 6 | 202612271130-sisaket-united-fc-pattani-fc | 27.12 05.58 | 14.30 | %3.9 | Tutmadı |
| 7 | 202612271200-hearts-hibernian | 27.12 05.58 | 15.00 | %3.8 | Tutmadı |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %3.7 | Tutmadı |
| 9 | 202612271100-chonburi-fc-sukhothai-fc | 27.12 05.58 | 14.00 | %3.7 | Tutmadı |
| 10 | 202612271200-persib-bandung-psim-yogyakarta | 27.12 05.58 | 15.00 | %3.7 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271130-modena-fc-2018-palermo-fc | 27.12 05.58 | 14.30 | %6.4 | Tuttu |
| 2 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %6.1 | Eksik |
| 3 | 202612271400-fc-sudtirol-carrarese-calcio | 27.12 05.58 | 17.00 | %6.1 | Tutmadı |
| 4 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.1 | Tutmadı |
| 5 | 202612271500-sidama-bunna-saint-george-fc | 27.12 10.44 | 18.00 | %6.0 | Tutmadı |
| 6 | 202612271300-esperance-sportive-de-zarzis-etoile-sportive-du-sahel | 27.12 08.58 | 16.00 | %5.9 | Tuttu |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %5.9 | Eksik |
| 8 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %5.9 | Eksik |
| 9 | 202612271200-negele-arsi-ketema-fasil-kane-fc | 27.12 05.58 | 15.00 | %5.8 | Tutmadı |
| 10 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %5.8 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 51 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %45.2 | Eksik |
| 2 | 202612271300-al-gharafa-sc-al-ahli | 27.12 08.58 | 16.00 | %43.2 | Tuttu |
| 3 | 202612271300-kelantan-red-warrior-fc-melaka-fc | 27.12 08.58 | 16.00 | %38.4 | Tutmadı |
| 4 | 202612271400-coventry-chelsea | 27.12 05.58 | 17.00 | %36.2 | Tuttu |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %28.8 | Tutmadı |
| 6 | 202612271245-dibba-al-fujairah-al-oruba | 27.12 10.44 | 15.45 | %26.6 | Tutmadı |
| 7 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %25.2 | Tutmadı |
| 8 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %25.1 | Eksik |
| 9 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %25.0 | Tuttu |
| 10 | 202612271400-virtus-entella-benevento | 27.12 05.58 | 17.00 | %24.4 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-27

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 16 | 16 | 1 | 13 / 15 | %86.7 | %62.1 – %96.3 | %84.5 | %42.3 | 0.0829 |
| MS 1 | 3 | 16 | 48 | 2 | 40 / 46 | %87.0 | %74.3 – %93.9 | %80.4 | %42.3 | 0.1133 |
| MS 1 | 5 | 16 | 80 | 4 | 58 / 76 | %76.3 | %65.6 – %84.5 | %75.1 | %42.3 | 0.1493 |
| MS 1 | 10 | 15 | 150 | 10 | 98 / 140 | %70.0 | %62.0 – %77.0 | %69.1 | %42.4 | 0.1684 |
| MS X | 1 | 16 | 16 | 3 | 6 / 13 | %46.2 | %23.2 – %70.9 | %33.4 | %24.8 | 0.2696 |
| MS X | 3 | 16 | 48 | 8 | 17 / 40 | %42.5 | %28.5 – %57.8 | %31.7 | %24.8 | 0.2563 |
| MS X | 5 | 16 | 80 | 13 | 27 / 67 | %40.3 | %29.4 – %52.3 | %30.4 | %24.8 | 0.2467 |
| MS X | 10 | 15 | 150 | 16 | 48 / 134 | %35.8 | %28.2 – %44.2 | %28.9 | %24.8 | 0.2319 |
| MS 2 | 1 | 16 | 16 | 2 | 13 / 14 | %92.9 | %68.5 – %98.7 | %82.4 | %32.9 | 0.0627 |
| MS 2 | 3 | 16 | 48 | 5 | 34 / 43 | %79.1 | %64.8 – %88.6 | %75.0 | %32.9 | 0.1365 |
| MS 2 | 5 | 16 | 80 | 9 | 50 / 71 | %70.4 | %59.0 – %79.8 | %68.6 | %32.9 | 0.1621 |
| MS 2 | 10 | 15 | 150 | 13 | 78 / 137 | %56.9 | %48.6 – %64.9 | %59.9 | %32.8 | 0.2021 |
| 2.5 Üst | 1 | 16 | 16 | 1 | 11 / 15 | %73.3 | %48.0 – %89.1 | %77.4 | %54.6 | 0.2038 |
| 2.5 Üst | 3 | 16 | 48 | 4 | 31 / 44 | %70.5 | %55.8 – %81.8 | %73.4 | %54.6 | 0.2093 |
| 2.5 Üst | 5 | 15 | 75 | 5 | 47 / 70 | %67.1 | %55.5 – %77.0 | %71.7 | %54.6 | 0.2221 |
| 2.5 Üst | 10 | 14 | 140 | 12 | 82 / 128 | %64.1 | %55.5 – %71.9 | %68.8 | %54.3 | 0.2237 |
| KG Var | 1 | 16 | 16 | 3 | 7 / 13 | %53.8 | %29.1 – %76.8 | %68.0 | %53.6 | 0.2810 |
| KG Var | 3 | 16 | 48 | 7 | 26 / 41 | %63.4 | %48.1 – %76.4 | %65.3 | %53.6 | 0.2290 |
| KG Var | 5 | 15 | 75 | 8 | 36 / 67 | %53.7 | %41.9 – %65.1 | %64.5 | %53.6 | 0.2571 |
| KG Var | 10 | 14 | 140 | 15 | 77 / 125 | %61.6 | %52.8 – %69.7 | %62.3 | %53.4 | 0.2388 |
| 2.5 Üst & KG Var | 1 | 16 | 16 | 3 | 8 / 13 | %61.5 | %35.5 – %82.3 | %59.4 | %40.4 | 0.2591 |
| 2.5 Üst & KG Var | 3 | 16 | 48 | 7 | 21 / 41 | %51.2 | %36.5 – %65.7 | %56.7 | %40.4 | 0.2567 |
| 2.5 Üst & KG Var | 5 | 15 | 75 | 8 | 32 / 67 | %47.8 | %36.3 – %59.5 | %55.3 | %40.4 | 0.2593 |
| 2.5 Üst & KG Var | 10 | 14 | 140 | 13 | 62 / 127 | %48.8 | %40.3 – %57.4 | %52.9 | %40.1 | 0.2547 |
| MS 1 & 2.5 Üst | 1 | 16 | 16 | 0 | 10 / 16 | %62.5 | %38.6 – %81.5 | %61.5 | %24.5 | 0.2257 |
| MS 1 & 2.5 Üst | 3 | 16 | 48 | 2 | 22 / 46 | %47.8 | %34.1 – %61.9 | %55.1 | %24.5 | 0.2172 |
| MS 1 & 2.5 Üst | 5 | 15 | 75 | 4 | 34 / 71 | %47.9 | %36.7 – %59.3 | %52.6 | %24.6 | 0.2249 |
| MS 1 & 2.5 Üst | 10 | 14 | 140 | 11 | 54 / 129 | %41.9 | %33.7 – %50.5 | %47.0 | %24.7 | 0.2092 |
| MS X & 2.5 Üst | 1 | 16 | 16 | 3 | 4 / 13 | %30.8 | %12.7 – %57.6 | %10.6 | %7.8 | 0.2529 |
| MS X & 2.5 Üst | 3 | 16 | 48 | 7 | 6 / 41 | %14.6 | %6.9 – %28.4 | %9.7 | %7.8 | 0.1260 |
| MS X & 2.5 Üst | 5 | 15 | 75 | 8 | 11 / 67 | %16.4 | %9.4 – %27.1 | %9.4 | %7.8 | 0.1411 |
| MS X & 2.5 Üst | 10 | 14 | 140 | 15 | 15 / 125 | %12.0 | %7.4 – %18.9 | %8.6 | %7.7 | 0.1047 |
| MS 2 & 2.5 Üst | 1 | 16 | 16 | 1 | 12 / 15 | %80.0 | %54.8 – %93.0 | %58.1 | %22.3 | 0.2131 |
| MS 2 & 2.5 Üst | 3 | 16 | 48 | 3 | 26 / 45 | %57.8 | %43.3 – %71.0 | %49.4 | %22.3 | 0.2053 |
| MS 2 & 2.5 Üst | 5 | 15 | 75 | 4 | 39 / 71 | %54.9 | %43.4 – %66.0 | %45.3 | %22.2 | 0.2164 |
| MS 2 & 2.5 Üst | 10 | 14 | 140 | 13 | 55 / 127 | %43.3 | %35.0 – %52.0 | %38.2 | %21.9 | 0.2026 |
| İY 1 | 1 | 16 | 16 | 1 | 10 / 15 | %66.7 | %41.7 – %84.8 | %66.6 | %37.0 | 0.1834 |
| İY 1 | 3 | 16 | 48 | 2 | 30 / 46 | %65.2 | %50.8 – %77.3 | %61.6 | %37.0 | 0.2249 |
| İY 1 | 5 | 16 | 80 | 4 | 46 / 76 | %60.5 | %49.3 – %70.8 | %57.2 | %37.0 | 0.2283 |
| İY 1 | 10 | 15 | 150 | 10 | 78 / 140 | %55.7 | %47.4 – %63.7 | %52.4 | %37.1 | 0.2265 |
| İY X | 1 | 16 | 16 | 3 | 6 / 13 | %46.2 | %23.2 – %70.9 | %49.2 | %34.5 | 0.2325 |
| İY X | 3 | 16 | 48 | 7 | 23 / 41 | %56.1 | %41.0 – %70.1 | %47.5 | %34.5 | 0.2415 |
| İY X | 5 | 16 | 80 | 15 | 34 / 65 | %52.3 | %40.4 – %64.0 | %46.2 | %34.5 | 0.2447 |
| İY X | 10 | 15 | 150 | 21 | 58 / 129 | %45.0 | %36.6 – %53.6 | %44.2 | %34.4 | 0.2367 |
| İY 2 | 1 | 16 | 16 | 2 | 13 / 14 | %92.9 | %68.5 – %98.7 | %63.7 | %28.5 | 0.1404 |
| İY 2 | 3 | 16 | 48 | 5 | 29 / 43 | %67.4 | %52.5 – %79.5 | %56.1 | %28.5 | 0.1990 |
| İY 2 | 5 | 16 | 80 | 10 | 40 / 70 | %57.1 | %45.5 – %68.1 | %50.9 | %28.5 | 0.2080 |
| İY 2 | 10 | 15 | 150 | 15 | 65 / 135 | %48.1 | %39.9 – %56.5 | %44.5 | %28.5 | 0.2188 |
| İY 1.5 Üst | 1 | 16 | 16 | 1 | 7 / 15 | %46.7 | %24.8 – %69.9 | %54.9 | %34.9 | 0.2553 |
| İY 1.5 Üst | 3 | 16 | 48 | 3 | 21 / 45 | %46.7 | %32.9 – %60.9 | %51.2 | %34.9 | 0.2434 |
| İY 1.5 Üst | 5 | 15 | 75 | 5 | 32 / 70 | %45.7 | %34.6 – %57.3 | %49.8 | %35.1 | 0.2552 |
| İY 1.5 Üst | 10 | 14 | 140 | 13 | 50 / 127 | %39.4 | %31.3 – %48.1 | %47.4 | %34.7 | 0.2380 |
| İY KG Var | 1 | 16 | 16 | 3 | 2 / 13 | %15.4 | %4.3 – %42.2 | %29.7 | %17.3 | 0.1496 |
| İY KG Var | 3 | 16 | 48 | 8 | 10 / 40 | %25.0 | %14.2 – %40.2 | %28.1 | %17.3 | 0.1900 |
| İY KG Var | 5 | 15 | 75 | 9 | 14 / 66 | %21.2 | %13.1 – %32.5 | %27.4 | %17.3 | 0.1685 |
| İY KG Var | 10 | 14 | 140 | 14 | 28 / 126 | %22.2 | %15.8 – %30.2 | %25.9 | %17.1 | 0.1729 |
| İki Yarıda KG Var | 1 | 16 | 16 | 3 | 1 / 13 | %7.7 | %1.4 – %33.3 | %12.0 | %5.0 | 0.0690 |
| İki Yarıda KG Var | 3 | 16 | 48 | 8 | 5 / 40 | %12.5 | %5.5 – %26.1 | %10.9 | %5.0 | 0.1113 |
| İki Yarıda KG Var | 5 | 15 | 75 | 9 | 6 / 66 | %9.1 | %4.2 – %18.4 | %10.4 | %5.0 | 0.0837 |
| İki Yarıda KG Var | 10 | 14 | 140 | 14 | 9 / 126 | %7.1 | %3.8 – %13.0 | %9.3 | %5.1 | 0.0677 |
| 5.5 Üst | 1 | 16 | 16 | 1 | 4 / 15 | %26.7 | %10.9 – %52.0 | %23.0 | %8.6 | 0.1988 |
| 5.5 Üst | 3 | 16 | 48 | 4 | 9 / 44 | %20.5 | %11.2 – %34.5 | %19.2 | %8.6 | 0.1544 |
| 5.5 Üst | 5 | 15 | 75 | 5 | 13 / 70 | %18.6 | %11.2 – %29.2 | %17.6 | %8.6 | 0.1444 |
| 5.5 Üst | 10 | 14 | 140 | 12 | 22 / 128 | %17.2 | %11.6 – %24.7 | %15.3 | %8.7 | 0.1416 |
| İY 1 & İY 1.5 Üst | 1 | 8 | 8 | 0 | 3 / 8 | %37.5 | %13.7 – %69.4 | %30.3 | %11.7 | 0.2173 |
| İY 1 & İY 1.5 Üst | 3 | 8 | 24 | 2 | 4 / 22 | %18.2 | %7.3 – %38.5 | %25.7 | %11.7 | 0.1506 |
| İY 1 & İY 1.5 Üst | 5 | 7 | 35 | 5 | 5 / 30 | %16.7 | %7.3 – %33.6 | %24.7 | %11.9 | 0.1380 |
| İY 1 & İY 1.5 Üst | 10 | 6 | 60 | 11 | 7 / 49 | %14.3 | %7.1 – %26.7 | %21.4 | %10.7 | 0.1176 |
| İY X & İY 1.5 Üst | 1 | 8 | 8 | 1 | 0 / 7 | %0.0 | %0.0 – %35.4 | %14.1 | %9.0 | 0.0199 |
| İY X & İY 1.5 Üst | 3 | 8 | 24 | 5 | 1 / 19 | %5.3 | %0.9 – %24.6 | %13.2 | %9.0 | 0.0577 |
| İY X & İY 1.5 Üst | 5 | 7 | 35 | 7 | 1 / 28 | %3.6 | %0.6 – %17.7 | %13.1 | %9.2 | 0.0446 |
| İY X & İY 1.5 Üst | 10 | 6 | 60 | 11 | 4 / 49 | %8.2 | %3.2 – %19.2 | %12.5 | %8.7 | 0.0780 |
| İY 2 & İY 1.5 Üst | 1 | 8 | 8 | 1 | 3 / 7 | %42.9 | %15.8 – %75.0 | %25.9 | %13.5 | 0.2427 |
| İY 2 & İY 1.5 Üst | 3 | 8 | 24 | 3 | 6 / 21 | %28.6 | %13.8 – %50.0 | %20.2 | %13.5 | 0.1872 |
| İY 2 & İY 1.5 Üst | 5 | 7 | 35 | 4 | 9 / 31 | %29.0 | %16.1 – %46.6 | %18.4 | %13.8 | 0.1958 |
| İY 2 & İY 1.5 Üst | 10 | 6 | 60 | 13 | 12 / 47 | %25.5 | %15.3 – %39.5 | %14.9 | %13.6 | 0.1831 |
| İY/MS 1/1 | 1 | 16 | 16 | 1 | 10 / 15 | %66.7 | %41.7 – %84.8 | %63.7 | %27.4 | 0.1806 |
| İY/MS 1/1 | 3 | 16 | 48 | 2 | 29 / 46 | %63.0 | %48.6 – %75.5 | %58.2 | %27.4 | 0.2352 |
| İY/MS 1/1 | 5 | 16 | 80 | 4 | 43 / 76 | %56.6 | %45.4 – %67.1 | %53.1 | %27.4 | 0.2308 |
| İY/MS 1/1 | 10 | 15 | 150 | 9 | 68 / 141 | %48.2 | %40.1 – %56.4 | %47.2 | %27.5 | 0.2230 |
| İY/MS 1/0 | 1 | 16 | 16 | 2 | 2 / 14 | %14.3 | %4.0 – %39.9 | %6.3 | %6.0 | 0.1287 |
| İY/MS 1/0 | 3 | 16 | 48 | 8 | 3 / 40 | %7.5 | %2.6 – %19.9 | %6.2 | %6.0 | 0.0694 |
| İY/MS 1/0 | 5 | 16 | 80 | 11 | 6 / 69 | %8.7 | %4.0 – %17.7 | %6.1 | %6.0 | 0.0802 |
| İY/MS 1/0 | 10 | 15 | 150 | 21 | 10 / 129 | %7.8 | %4.3 – %13.7 | %6.0 | %6.0 | 0.0718 |
| İY/MS 1/2 | 1 | 16 | 16 | 4 | 2 / 12 | %16.7 | %4.7 – %44.8 | %4.7 | %3.6 | 0.1526 |
| İY/MS 1/2 | 3 | 16 | 48 | 8 | 2 / 40 | %5.0 | %1.4 – %16.5 | %4.3 | %3.6 | 0.0470 |
| İY/MS 1/2 | 5 | 16 | 80 | 11 | 3 / 69 | %4.3 | %1.5 – %12.0 | %4.1 | %3.6 | 0.0411 |
| İY/MS 1/2 | 10 | 15 | 150 | 16 | 4 / 134 | %3.0 | %1.2 – %7.4 | %3.8 | %3.6 | 0.0287 |
| İY/MS 0/1 | 1 | 16 | 16 | 2 | 4 / 14 | %28.6 | %11.7 – %54.6 | %21.0 | %12.3 | 0.2087 |
| İY/MS 0/1 | 3 | 16 | 48 | 4 | 13 / 44 | %29.5 | %18.2 – %44.2 | %20.3 | %12.3 | 0.2163 |
| İY/MS 0/1 | 5 | 16 | 80 | 7 | 16 / 73 | %21.9 | %14.0 – %32.7 | %19.5 | %12.3 | 0.1695 |
| İY/MS 0/1 | 10 | 15 | 150 | 13 | 27 / 137 | %19.7 | %13.9 – %27.2 | %18.7 | %12.4 | 0.1564 |
| İY/MS 0/0 | 1 | 16 | 16 | 2 | 3 / 14 | %21.4 | %7.6 – %47.6 | %22.3 | %12.5 | 0.1605 |
| İY/MS 0/0 | 3 | 16 | 48 | 7 | 11 / 41 | %26.8 | %15.7 – %41.9 | %20.8 | %12.5 | 0.1960 |
| İY/MS 0/0 | 5 | 16 | 80 | 13 | 15 / 67 | %22.4 | %14.1 – %33.7 | %19.5 | %12.5 | 0.1701 |
| İY/MS 0/0 | 10 | 15 | 150 | 21 | 22 / 129 | %17.1 | %11.5 – %24.5 | %17.9 | %12.4 | 0.1367 |
| İY/MS 0/2 | 1 | 16 | 16 | 1 | 2 / 15 | %13.3 | %3.7 – %37.9 | %21.9 | %9.6 | 0.1243 |
| İY/MS 0/2 | 3 | 16 | 48 | 4 | 10 / 44 | %22.7 | %12.8 – %37.0 | %20.5 | %9.6 | 0.1791 |
| İY/MS 0/2 | 5 | 16 | 80 | 9 | 15 / 71 | %21.1 | %13.2 – %32.0 | %19.5 | %9.6 | 0.1695 |
| İY/MS 0/2 | 10 | 15 | 150 | 19 | 21 / 131 | %16.0 | %10.7 – %23.3 | %18.1 | %9.5 | 0.1330 |
| İY/MS 2/1 | 1 | 16 | 16 | 0 | 0 / 16 | %0.0 | %0.0 – %19.4 | %4.5 | %2.7 | 0.0020 |
| İY/MS 2/1 | 3 | 16 | 48 | 2 | 1 / 46 | %2.2 | %0.4 – %11.3 | %4.3 | %2.7 | 0.0219 |
| İY/MS 2/1 | 5 | 16 | 80 | 6 | 3 / 74 | %4.1 | %1.4 – %11.3 | %4.1 | %2.7 | 0.0390 |
| İY/MS 2/1 | 10 | 15 | 150 | 12 | 4 / 138 | %2.9 | %1.1 – %7.2 | %3.9 | %2.8 | 0.0282 |
| İY/MS 2/0 | 1 | 16 | 16 | 2 | 1 / 14 | %7.1 | %1.3 – %31.5 | %6.1 | %6.0 | 0.0661 |
| İY/MS 2/0 | 3 | 16 | 48 | 7 | 3 / 41 | %7.3 | %2.5 – %19.4 | %6.0 | %6.0 | 0.0678 |
| İY/MS 2/0 | 5 | 16 | 80 | 11 | 6 / 69 | %8.7 | %4.0 – %17.7 | %5.9 | %6.0 | 0.0799 |
| İY/MS 2/0 | 10 | 15 | 150 | 21 | 9 / 129 | %7.0 | %3.7 – %12.7 | %5.7 | %6.0 | 0.0650 |
| İY/MS 2/2 | 1 | 16 | 16 | 2 | 12 / 14 | %85.7 | %60.1 – %96.0 | %60.5 | %19.7 | 0.1674 |
| İY/MS 2/2 | 3 | 16 | 48 | 5 | 26 / 43 | %60.5 | %45.6 – %73.6 | %52.0 | %19.7 | 0.2125 |
| İY/MS 2/2 | 5 | 16 | 80 | 10 | 33 / 70 | %47.1 | %35.9 – %58.7 | %46.0 | %19.7 | 0.1999 |
| İY/MS 2/2 | 10 | 15 | 150 | 16 | 52 / 134 | %38.8 | %31.0 – %47.3 | %38.6 | %19.7 | 0.2039 |

### 2026-12-27 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %79.3 | Eksik |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %75.5 | Tuttu |
| 3 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %65.6 | Tutmadı |
| 4 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %59.2 | Eksik |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %54.4 | Eksik |
| 6 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %53.5 | Eksik |
| 7 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %53.1 | Eksik |
| 8 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %50.4 | Tuttu |
| 9 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %46.7 | Eksik |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %44.5 | Eksik |

</details>

<details><summary>MS X • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %34.7 | Eksik |
| 2 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %31.8 | Eksik |
| 3 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %31.1 | Eksik |
| 4 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %30.4 | Eksik |
| 5 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %28.8 | Eksik |
| 6 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %28.4 | Tutmadı |
| 7 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %27.9 | Eksik |
| 8 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %27.8 | Eksik |
| 9 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %27.8 | Tutmadı |
| 10 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %27.5 | Eksik |

</details>

<details><summary>MS 2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %92.2 | Eksik |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %87.1 | Eksik |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %69.7 | Eksik |
| 4 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %52.5 | Eksik |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %51.0 | Tutmadı |
| 6 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %45.2 | Eksik |
| 7 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %43.3 | Tutmadı |
| 8 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %42.2 | Tuttu |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %41.2 | Eksik |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %37.8 | Eksik |

</details>

<details><summary>2.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %79.9 | Eksik |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %64.2 | Tuttu |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %59.7 | Eksik |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %59.5 | Eksik |
| 5 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %57.1 | Tutmadı |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %55.7 | Eksik |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %54.7 | Eksik |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %53.0 | Tutmadı |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %51.3 | Eksik |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %45.8 | Eksik |

</details>

<details><summary>KG Var • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %61.6 | Eksik |
| 2 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %59.3 | Eksik |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %58.0 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %56.6 | Eksik |
| 5 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %54.6 | Eksik |
| 6 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %53.3 | Eksik |
| 7 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %52.8 | Eksik |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %52.3 | Tuttu |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %52.2 | Eksik |
| 10 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %51.7 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %50.3 | Eksik |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %49.1 | Eksik |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %46.7 | Eksik |
| 4 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %44.8 | Tutmadı |
| 5 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %43.7 | Eksik |
| 6 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %43.5 | Tuttu |
| 7 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %43.5 | Eksik |
| 8 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %42.6 | Eksik |
| 9 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %42.6 | Tutmadı |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %38.4 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %54.1 | Tuttu |
| 2 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %43.3 | Tutmadı |
| 3 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %38.5 | Eksik |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %31.9 | Eksik |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %30.2 | Eksik |
| 6 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %28.0 | Tuttu |
| 7 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %27.8 | Eksik |
| 8 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %27.5 | Eksik |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %24.9 | Eksik |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %22.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %9.3 | Eksik |
| 2 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %8.6 | Eksik |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %8.5 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %7.8 | Eksik |
| 5 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %7.3 | Eksik |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %6.7 | Eksik |
| 7 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %6.6 | Eksik |
| 8 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %6.0 | Eksik |
| 9 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %5.8 | Tutmadı |
| 10 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %5.8 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %73.3 | Eksik |
| 2 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %47.7 | Eksik |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %27.4 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %25.2 | Eksik |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %24.9 | Tutmadı |
| 6 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %24.1 | Eksik |
| 7 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %22.1 | Eksik |
| 8 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %19.7 | Eksik |
| 9 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %18.3 | Eksik |
| 10 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %15.2 | Eksik |

</details>

<details><summary>İY 1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %59.4 | Eksik |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %56.1 | Tutmadı |
| 3 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %48.2 | Tutmadı |
| 4 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %44.1 | Eksik |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %39.6 | Eksik |
| 6 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %38.4 | Eksik |
| 7 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %38.2 | Eksik |
| 8 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %37.2 | Eksik |
| 9 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %37.2 | Tuttu |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %33.9 | Eksik |

</details>

<details><summary>İY X • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %50.1 | Eksik |
| 2 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %47.2 | Eksik |
| 3 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %46.4 | Tuttu |
| 4 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %45.8 | Eksik |
| 5 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %44.6 | Eksik |
| 6 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %44.6 | Eksik |
| 7 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %44.4 | Eksik |
| 8 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %43.6 | Eksik |
| 9 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %43.3 | Tutmadı |
| 10 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %43.1 | Eksik |

</details>

<details><summary>İY 2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %75.3 | Eksik |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %67.2 | Eksik |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %50.1 | Eksik |
| 4 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %38.8 | Eksik |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %34.8 | Tutmadı |
| 6 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %33.9 | Tuttu |
| 7 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %33.4 | Tutmadı |
| 8 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %31.8 | Eksik |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %31.7 | Eksik |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %30.1 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %56.3 | Eksik |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %43.6 | Tuttu |
| 3 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %40.0 | Eksik |
| 4 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %39.7 | Eksik |
| 5 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %38.2 | Tuttu |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %37.4 | Eksik |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %36.4 | Eksik |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %35.5 | Tutmadı |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %34.2 | Eksik |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %30.5 | Eksik |

</details>

<details><summary>İY KG Var • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %24.3 | Eksik |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %23.1 | Eksik |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %22.3 | Eksik |
| 4 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %21.6 | Tutmadı |
| 5 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %20.8 | Eksik |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %20.7 | Eksik |
| 7 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %20.1 | Tuttu |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %19.8 | Tuttu |
| 9 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %19.7 | Eksik |
| 10 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %18.6 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %8.1 | Eksik |
| 2 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %6.9 | Eksik |
| 3 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %6.8 | Eksik |
| 4 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.4 | Tutmadı |
| 5 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %6.0 | Eksik |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %5.8 | Eksik |
| 7 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %5.4 | Tutmadı |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %5.3 | Tutmadı |
| 9 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %5.1 | Eksik |
| 10 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %4.7 | Eksik |

</details>

<details><summary>5.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %23.8 | Eksik |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %11.2 | Tuttu |
| 3 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %8.8 | Eksik |
| 4 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %8.5 | Eksik |
| 5 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %7.7 | Tutmadı |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %7.1 | Eksik |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %6.7 | Eksik |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.1 | Tutmadı |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %5.5 | Eksik |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %4.0 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %29.8 | Tutmadı |
| 2 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %22.7 | Tutmadı |
| 3 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %20.0 | Eksik |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %16.7 | Eksik |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %15.0 | Eksik |
| 6 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %13.8 | Tutmadı |
| 7 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %13.7 | Eksik |
| 8 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %13.6 | Eksik |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %12.3 | Eksik |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %11.4 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %13.4 | Eksik |
| 2 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %12.9 | Eksik |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %12.6 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %12.3 | Eksik |
| 5 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %11.6 | Eksik |
| 6 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %11.6 | Eksik |
| 7 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %11.2 | Eksik |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %10.9 | Tuttu |
| 9 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %10.7 | Eksik |
| 10 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %10.7 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %43.7 | Eksik |
| 2 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %24.8 | Eksik |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %13.7 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %12.4 | Eksik |
| 5 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %12.1 | Eksik |
| 6 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %11.7 | Tutmadı |
| 7 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %10.3 | Eksik |
| 8 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %9.8 | Eksik |
| 9 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %9.6 | Eksik |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %7.0 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %55.7 | Eksik |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %51.8 | Tutmadı |
| 3 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %42.5 | Tutmadı |
| 4 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %37.5 | Eksik |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %33.1 | Eksik |
| 6 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %32.0 | Eksik |
| 7 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %31.8 | Eksik |
| 8 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %30.1 | Tuttu |
| 9 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %28.6 | Eksik |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %26.2 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %6.4 | Eksik |
| 2 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.3 | Tutmadı |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %6.2 | Eksik |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %6.1 | Eksik |
| 5 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %6.1 | Eksik |
| 6 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %5.9 | Eksik |
| 7 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %5.8 | Eksik |
| 8 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %5.8 | Eksik |
| 9 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %5.6 | Tutmadı |
| 10 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %5.4 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %4.1 | Eksik |
| 2 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %4.0 | Tutmadı |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %3.9 | Eksik |
| 4 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %3.9 | Eksik |
| 5 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %3.6 | Eksik |
| 6 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %3.2 | Tutmadı |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %3.0 | Eksik |
| 8 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %3.0 | Eksik |
| 9 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %2.6 | Tutmadı |
| 10 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %2.5 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %20.0 | Eksik |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %19.9 | Tuttu |
| 3 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %19.4 | Tutmadı |
| 4 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %18.7 | Eksik |
| 5 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %18.6 | Eksik |
| 6 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %18.4 | Eksik |
| 7 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %18.1 | Eksik |
| 8 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %17.4 | Tutmadı |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %15.6 | Eksik |
| 10 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %15.0 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %23.3 | Eksik |
| 2 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %19.7 | Eksik |
| 3 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %19.5 | Eksik |
| 4 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %19.2 | Eksik |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %18.1 | Tutmadı |
| 6 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %17.8 | Eksik |
| 7 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %17.6 | Eksik |
| 8 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %17.4 | Eksik |
| 9 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %17.1 | Eksik |
| 10 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %16.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %20.7 | Eksik |
| 2 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %19.5 | Tutmadı |
| 3 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %18.4 | Eksik |
| 4 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %17.6 | Eksik |
| 5 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %17.0 | Eksik |
| 6 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %15.0 | Eksik |
| 7 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %14.9 | Tutmadı |
| 8 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %14.6 | Eksik |
| 9 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %14.4 | Eksik |
| 10 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %13.4 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %3.9 | Tutmadı |
| 2 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %3.7 | Tutmadı |
| 3 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %3.6 | Eksik |
| 4 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %3.6 | Eksik |
| 5 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %3.5 | Eksik |
| 6 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %3.4 | Tutmadı |
| 7 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %2.9 | Eksik |
| 8 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %2.9 | Tutmadı |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %2.7 | Eksik |
| 10 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %2.7 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %6.1 | Eksik |
| 2 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.1 | Tutmadı |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %5.9 | Eksik |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %5.9 | Eksik |
| 5 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %5.8 | Eksik |
| 6 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %5.7 | Eksik |
| 7 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %5.6 | Eksik |
| 8 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %5.6 | Eksik |
| 9 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %5.4 | Tutmadı |
| 10 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %5.2 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %73.5 | Eksik |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %64.6 | Eksik |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %45.2 | Eksik |
| 4 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %31.6 | Eksik |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %28.8 | Tutmadı |
| 6 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %25.2 | Tutmadı |
| 7 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %25.1 | Eksik |
| 8 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %25.0 | Tuttu |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %23.6 | Eksik |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %21.5 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 4 | 2/4 · 2/4 | 0.2900 · 0.2954 |
| 12 | 2.5 Üst | 3 | 12 | 6/12 · 6/12 | 0.2697 · 0.2739 |
| 12 | 2.5 Üst | 5 | 10 | 5/8 · 6/8 | 0.2538 · 0.2105 |
| 12 | 2.5 Üst | 10 | 20 | 8/16 · 9/17 | 0.2548 · 0.2479 |
| 12 | 2.5 Üst & KG Var | 1 | 4 | 1/4 · 0/4 | 0.2612 · 0.2724 |
| 12 | 2.5 Üst & KG Var | 3 | 12 | 5/11 · 5/11 | 0.2444 · 0.2455 |
| 12 | 2.5 Üst & KG Var | 5 | 10 | 4/8 · 4/8 | 0.2507 · 0.2489 |
| 12 | 2.5 Üst & KG Var | 10 | 20 | 7/16 · 7/17 | 0.2432 · 0.2375 |
| 12 | KG Var | 1 | 4 | 1/4 · 1/4 | 0.3240 · 0.3306 |
| 12 | KG Var | 3 | 12 | 4/10 · 4/10 | 0.2931 · 0.2841 |
| 12 | KG Var | 5 | 10 | 4/8 · 3/8 | 0.2809 · 0.3025 |
| 12 | KG Var | 10 | 20 | 9/17 · 9/17 | 0.2573 · 0.2570 |
| 18 | 2.5 Üst | 1 | 5 | 1/4 · 1/4 | 0.3565 · 0.3663 |
| 18 | 2.5 Üst | 3 | 12 | 4/9 · 4/9 | 0.2771 · 0.2824 |
| 18 | 2.5 Üst | 5 | 10 | 3/6 · 3/6 | 0.2603 · 0.2671 |
| 18 | 2.5 Üst & KG Var | 1 | 5 | 0/4 · 0/4 | 0.2471 · 0.2569 |
| 18 | 2.5 Üst & KG Var | 3 | 12 | 3/10 · 3/10 | 0.2433 · 0.2479 |
| 18 | 2.5 Üst & KG Var | 5 | 10 | 2/6 · 2/6 | 0.2454 · 0.2511 |
| 18 | KG Var | 1 | 5 | 2/4 · 1/4 | 0.2448 · 0.3224 |
| 18 | KG Var | 3 | 12 | 4/10 · 4/10 | 0.2762 · 0.2800 |
| 18 | KG Var | 5 | 10 | 2/6 · 2/6 | 0.2808 · 0.2887 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 4 | 0 | 1 | 3 |
| 12 | Gol uzmanı v1 (gölge) | 4 | 0 | 1 | 3 |
| 18 | Kapanış | 2 | 0 | 1 | 3 |
| 18 | Gol uzmanı v1 (gölge) | 2 | 0 | 1 | 3 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 2 | 0 | 5/8 | 7 | 4/7 |
| 12 | 2.5 Üst & KG Var | 48.43% | 2 | 0 | 4/8 | 9 | 4/7 |
| 12 | KG Var | 59.40% | 2 | 0 | 4/8 | 7 | 2/5 |
| 18 | 2.5 Üst | 61.68% | 2 | 1 | 3/6 | 4 | 2/4 |
| 18 | 2.5 Üst & KG Var | 48.43% | 2 | 0 | 2/6 | 4 | 1/3 |
| 18 | KG Var | 59.40% | 2 | 0 | 2/6 | 4 | 2/3 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 0/2 | 0 | 0 | 0 / 0 | 0 / 0 |
| 12 | İlk 3 | 3/4 | 9 | 0 | 4 / 4 | 0 / 0 |
| 12 | İlk 5 | 0/2 | 0 | 0 | 0 / 0 | 0 / 0 |
| 18 | Eleme | 1/2 | 3 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 3/4 | 9 | 0 | 3 / 3 | 0 / 0 |
| 18 | İlk 5 | 1/2 | 5 | 1 | 2 / 2 | 0 / 0 |
