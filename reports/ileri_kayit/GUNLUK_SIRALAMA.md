# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-28

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 16 | 16 | 4 | 9 / 12 | %75.0 | %46.8 – %91.1 | %88.6 | %42.5 | 0.1973 |
| MS 1 | 3 | 16 | 48 | 6 | 36 / 42 | %85.7 | %72.2 – %93.3 | %84.0 | %42.5 | 0.1205 |
| MS 1 | 5 | 16 | 80 | 8 | 57 / 72 | %79.2 | %68.4 – %86.9 | %79.8 | %42.5 | 0.1571 |
| MS 1 | 10 | 16 | 160 | 22 | 98 / 138 | %71.0 | %63.0 – %77.9 | %73.2 | %42.5 | 0.1753 |
| MS X | 1 | 16 | 16 | 4 | 6 / 12 | %50.0 | %25.4 – %74.6 | %34.9 | %24.9 | 0.2722 |
| MS X | 3 | 16 | 48 | 6 | 18 / 42 | %42.9 | %29.1 – %57.8 | %33.6 | %24.9 | 0.2528 |
| MS X | 5 | 16 | 80 | 10 | 25 / 70 | %35.7 | %25.5 – %47.4 | %32.9 | %24.9 | 0.2282 |
| MS X | 10 | 16 | 160 | 23 | 47 / 137 | %34.3 | %26.9 – %42.6 | %31.2 | %24.9 | 0.2240 |
| MS 2 | 1 | 16 | 16 | 2 | 13 / 14 | %92.9 | %68.5 – %98.7 | %85.6 | %32.6 | 0.0561 |
| MS 2 | 3 | 16 | 48 | 7 | 35 / 41 | %85.4 | %71.6 – %93.1 | %79.6 | %32.6 | 0.1221 |
| MS 2 | 5 | 16 | 80 | 9 | 54 / 71 | %76.1 | %65.0 – %84.5 | %73.7 | %32.6 | 0.1602 |
| MS 2 | 10 | 16 | 160 | 21 | 86 / 139 | %61.9 | %53.6 – %69.5 | %64.6 | %32.6 | 0.1986 |
| 2.5 Üst | 1 | 16 | 16 | 1 | 11 / 15 | %73.3 | %48.0 – %89.1 | %78.0 | %54.1 | 0.1966 |
| 2.5 Üst | 3 | 16 | 48 | 3 | 32 / 45 | %71.1 | %56.6 – %82.3 | %74.0 | %54.1 | 0.2086 |
| 2.5 Üst | 5 | 16 | 80 | 5 | 52 / 75 | %69.3 | %58.2 – %78.6 | %71.3 | %54.1 | 0.2113 |
| 2.5 Üst | 10 | 15 | 150 | 16 | 87 / 134 | %64.9 | %56.5 – %72.5 | %68.6 | %54.2 | 0.2192 |
| KG Var | 1 | 16 | 16 | 1 | 10 / 15 | %66.7 | %41.7 – %84.8 | %66.2 | %55.5 | 0.2409 |
| KG Var | 3 | 16 | 48 | 5 | 27 / 43 | %62.8 | %47.9 – %75.6 | %64.8 | %55.5 | 0.2392 |
| KG Var | 5 | 16 | 80 | 7 | 46 / 73 | %63.0 | %51.5 – %73.2 | %63.8 | %55.5 | 0.2371 |
| KG Var | 10 | 15 | 150 | 20 | 76 / 130 | %58.5 | %49.9 – %66.6 | %62.4 | %55.5 | 0.2440 |
| 2.5 Üst & KG Var | 1 | 16 | 16 | 1 | 11 / 15 | %73.3 | %48.0 – %89.1 | %57.1 | %43.0 | 0.2471 |
| 2.5 Üst & KG Var | 3 | 16 | 48 | 4 | 27 / 44 | %61.4 | %46.6 – %74.3 | %55.7 | %43.0 | 0.2528 |
| 2.5 Üst & KG Var | 5 | 16 | 80 | 7 | 42 / 73 | %57.5 | %46.1 – %68.2 | %54.3 | %43.0 | 0.2429 |
| 2.5 Üst & KG Var | 10 | 15 | 150 | 18 | 69 / 132 | %52.3 | %43.8 – %60.6 | %52.6 | %43.0 | 0.2526 |
| MS 1 & 2.5 Üst | 1 | 16 | 16 | 1 | 10 / 15 | %66.7 | %41.7 – %84.8 | %68.7 | %26.4 | 0.2221 |
| MS 1 & 2.5 Üst | 3 | 16 | 48 | 4 | 24 / 44 | %54.5 | %40.1 – %68.3 | %60.4 | %26.4 | 0.2370 |
| MS 1 & 2.5 Üst | 5 | 16 | 80 | 7 | 35 / 73 | %47.9 | %36.9 – %59.2 | %55.5 | %26.4 | 0.2260 |
| MS 1 & 2.5 Üst | 10 | 15 | 150 | 15 | 57 / 135 | %42.2 | %34.2 – %50.7 | %49.9 | %26.6 | 0.2207 |
| MS X & 2.5 Üst | 1 | 16 | 16 | 1 | 2 / 15 | %13.3 | %3.7 – %37.9 | %10.1 | %7.8 | 0.1165 |
| MS X & 2.5 Üst | 3 | 16 | 48 | 5 | 3 / 43 | %7.0 | %2.4 – %18.6 | %9.6 | %7.8 | 0.0656 |
| MS X & 2.5 Üst | 5 | 16 | 80 | 7 | 8 / 73 | %11.0 | %5.7 – %20.2 | %9.3 | %7.8 | 0.0963 |
| MS X & 2.5 Üst | 10 | 15 | 150 | 19 | 13 / 131 | %9.9 | %5.9 – %16.2 | %8.9 | %7.7 | 0.0895 |
| MS 2 & 2.5 Üst | 1 | 16 | 16 | 1 | 11 / 15 | %73.3 | %48.0 – %89.1 | %59.7 | %19.9 | 0.1841 |
| MS 2 & 2.5 Üst | 3 | 16 | 48 | 3 | 26 / 45 | %57.8 | %43.3 – %71.0 | %51.6 | %19.9 | 0.2319 |
| MS 2 & 2.5 Üst | 5 | 16 | 80 | 5 | 37 / 75 | %49.3 | %38.3 – %60.4 | %46.9 | %19.9 | 0.2217 |
| MS 2 & 2.5 Üst | 10 | 15 | 150 | 14 | 54 / 136 | %39.7 | %31.9 – %48.1 | %41.1 | %19.9 | 0.2146 |
| İY 1 | 1 | 16 | 16 | 4 | 8 / 12 | %66.7 | %39.1 – %86.2 | %70.1 | %33.8 | 0.2230 |
| İY 1 | 3 | 16 | 48 | 6 | 29 / 42 | %69.0 | %54.0 – %80.9 | %64.5 | %33.8 | 0.2234 |
| İY 1 | 5 | 16 | 80 | 11 | 47 / 69 | %68.1 | %56.4 – %77.9 | %61.1 | %33.8 | 0.2220 |
| İY 1 | 10 | 16 | 160 | 23 | 76 / 137 | %55.5 | %47.1 – %63.5 | %55.4 | %33.8 | 0.2263 |
| İY X | 1 | 16 | 16 | 0 | 10 / 16 | %62.5 | %38.6 – %81.5 | %50.3 | %38.0 | 0.2358 |
| İY X | 3 | 16 | 48 | 7 | 26 / 41 | %63.4 | %48.1 – %76.4 | %49.1 | %38.0 | 0.2455 |
| İY X | 5 | 16 | 80 | 14 | 39 / 66 | %59.1 | %47.0 – %70.1 | %48.3 | %38.0 | 0.2427 |
| İY X | 10 | 16 | 160 | 29 | 67 / 131 | %51.1 | %42.7 – %59.5 | %46.6 | %38.0 | 0.2440 |
| İY 2 | 1 | 16 | 16 | 2 | 9 / 14 | %64.3 | %38.8 – %83.7 | %66.1 | %28.2 | 0.2034 |
| İY 2 | 3 | 16 | 48 | 6 | 27 / 42 | %64.3 | %49.2 – %77.0 | %59.3 | %28.2 | 0.2154 |
| İY 2 | 5 | 16 | 80 | 9 | 41 / 71 | %57.7 | %46.2 – %68.5 | %54.5 | %28.2 | 0.2211 |
| İY 2 | 10 | 16 | 160 | 22 | 69 / 138 | %50.0 | %41.8 – %58.2 | %47.6 | %28.2 | 0.2245 |
| İY 1.5 Üst | 1 | 16 | 16 | 1 | 8 / 15 | %53.3 | %30.1 – %75.2 | %55.5 | %37.5 | 0.2725 |
| İY 1.5 Üst | 3 | 16 | 48 | 4 | 22 / 44 | %50.0 | %35.8 – %64.2 | %51.7 | %37.5 | 0.2556 |
| İY 1.5 Üst | 5 | 16 | 80 | 7 | 33 / 73 | %45.2 | %34.3 – %56.6 | %49.3 | %37.5 | 0.2523 |
| İY 1.5 Üst | 10 | 15 | 150 | 18 | 58 / 132 | %43.9 | %35.8 – %52.5 | %47.1 | %37.5 | 0.2498 |
| İY KG Var | 1 | 16 | 16 | 3 | 4 / 13 | %30.8 | %12.7 – %57.6 | %28.0 | %21.9 | 0.2327 |
| İY KG Var | 3 | 16 | 48 | 7 | 13 / 41 | %31.7 | %19.6 – %47.0 | %27.2 | %21.9 | 0.2320 |
| İY KG Var | 5 | 16 | 80 | 10 | 20 / 70 | %28.6 | %19.3 – %40.1 | %26.5 | %21.9 | 0.2080 |
| İY KG Var | 10 | 15 | 150 | 23 | 34 / 127 | %26.8 | %19.8 – %35.1 | %25.5 | %21.9 | 0.2000 |
| İki Yarıda KG Var | 1 | 16 | 16 | 3 | 1 / 13 | %7.7 | %1.4 – %33.3 | %10.8 | %5.8 | 0.0769 |
| İki Yarıda KG Var | 3 | 16 | 48 | 7 | 3 / 41 | %7.3 | %2.5 – %19.4 | %10.2 | %5.8 | 0.0712 |
| İki Yarıda KG Var | 5 | 16 | 80 | 10 | 7 / 70 | %10.0 | %4.9 – %19.2 | %9.7 | %5.8 | 0.0916 |
| İki Yarıda KG Var | 10 | 15 | 150 | 23 | 10 / 127 | %7.9 | %4.3 – %13.9 | %9.0 | %5.7 | 0.0739 |
| 5.5 Üst | 1 | 16 | 16 | 1 | 2 / 15 | %13.3 | %3.7 – %37.9 | %23.2 | %7.7 | 0.1279 |
| 5.5 Üst | 3 | 16 | 48 | 3 | 11 / 45 | %24.4 | %14.2 – %38.7 | %19.4 | %7.7 | 0.1889 |
| 5.5 Üst | 5 | 16 | 80 | 5 | 12 / 75 | %16.0 | %9.4 – %25.9 | %17.3 | %7.7 | 0.1310 |
| 5.5 Üst | 10 | 15 | 150 | 16 | 20 / 134 | %14.9 | %9.9 – %21.9 | %15.1 | %7.7 | 0.1229 |
| İY 1 & İY 1.5 Üst | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %38.7 | %13.8 | 0.2245 |
| İY 1 & İY 1.5 Üst | 3 | 9 | 27 | 4 | 6 / 23 | %26.1 | %12.5 – %46.5 | %32.0 | %13.8 | 0.1778 |
| İY 1 & İY 1.5 Üst | 5 | 9 | 45 | 6 | 6 / 39 | %15.4 | %7.2 – %29.7 | %27.9 | %13.8 | 0.1281 |
| İY 1 & İY 1.5 Üst | 10 | 8 | 80 | 15 | 12 / 65 | %18.5 | %10.9 – %29.6 | %25.0 | %13.7 | 0.1506 |
| İY X & İY 1.5 Üst | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %14.0 | %11.5 | 0.1111 |
| İY X & İY 1.5 Üst | 3 | 9 | 27 | 4 | 3 / 23 | %13.0 | %4.5 – %32.1 | %13.6 | %11.5 | 0.1134 |
| İY X & İY 1.5 Üst | 5 | 9 | 45 | 6 | 6 / 39 | %15.4 | %7.2 – %29.7 | %13.3 | %11.5 | 0.1312 |
| İY X & İY 1.5 Üst | 10 | 8 | 80 | 15 | 7 / 65 | %10.8 | %5.3 – %20.6 | %13.1 | %11.4 | 0.0975 |
| İY 2 & İY 1.5 Üst | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %29.6 | %10.6 | 0.2465 |
| İY 2 & İY 1.5 Üst | 3 | 9 | 27 | 3 | 6 / 24 | %25.0 | %12.0 – %44.9 | %24.0 | %10.6 | 0.1714 |
| İY 2 & İY 1.5 Üst | 5 | 9 | 45 | 5 | 9 / 40 | %22.5 | %12.3 – %37.5 | %21.2 | %10.6 | 0.1548 |
| İY 2 & İY 1.5 Üst | 10 | 8 | 80 | 13 | 15 / 67 | %22.4 | %14.1 – %33.7 | %18.9 | %10.7 | 0.1645 |
| İY/MS 1/1 | 1 | 16 | 16 | 4 | 8 / 12 | %66.7 | %39.1 – %86.2 | %67.8 | %24.7 | 0.2222 |
| İY/MS 1/1 | 3 | 16 | 48 | 6 | 28 / 42 | %66.7 | %51.6 – %79.0 | %61.5 | %24.7 | 0.2300 |
| İY/MS 1/1 | 5 | 16 | 80 | 9 | 43 / 71 | %60.6 | %48.9 – %71.1 | %57.2 | %24.7 | 0.2337 |
| İY/MS 1/1 | 10 | 16 | 160 | 23 | 67 / 137 | %48.9 | %40.7 – %57.2 | %50.8 | %24.7 | 0.2251 |
| İY/MS 1/0 | 1 | 16 | 16 | 3 | 2 / 13 | %15.4 | %4.3 – %42.2 | %6.4 | %5.9 | 0.1382 |
| İY/MS 1/0 | 3 | 16 | 48 | 8 | 2 / 40 | %5.0 | %1.4 – %16.5 | %6.3 | %5.9 | 0.0475 |
| İY/MS 1/0 | 5 | 16 | 80 | 12 | 2 / 68 | %2.9 | %0.8 – %10.1 | %6.2 | %5.9 | 0.0295 |
| İY/MS 1/0 | 10 | 16 | 160 | 26 | 8 / 134 | %6.0 | %3.1 – %11.3 | %6.1 | %5.9 | 0.0561 |
| İY/MS 1/2 | 1 | 16 | 16 | 3 | 3 / 13 | %23.1 | %8.2 – %50.3 | %4.6 | %3.1 | 0.2126 |
| İY/MS 1/2 | 3 | 16 | 48 | 7 | 3 / 41 | %7.3 | %2.5 – %19.4 | %4.3 | %3.1 | 0.0687 |
| İY/MS 1/2 | 5 | 16 | 80 | 11 | 5 / 69 | %7.2 | %3.1 – %15.9 | %4.2 | %3.1 | 0.0680 |
| İY/MS 1/2 | 10 | 16 | 160 | 22 | 5 / 138 | %3.6 | %1.6 – %8.2 | %3.9 | %3.1 | 0.0347 |
| İY/MS 0/1 | 1 | 16 | 16 | 3 | 0 / 13 | %0.0 | %0.0 – %22.8 | %21.9 | %15.4 | 0.0479 |
| İY/MS 0/1 | 3 | 16 | 48 | 6 | 7 / 42 | %16.7 | %8.3 – %30.6 | %21.1 | %15.4 | 0.1418 |
| İY/MS 0/1 | 5 | 16 | 80 | 11 | 15 / 69 | %21.7 | %13.6 – %32.8 | %20.5 | %15.4 | 0.1718 |
| İY/MS 0/1 | 10 | 16 | 160 | 22 | 27 / 138 | %19.6 | %13.8 – %27.0 | %19.6 | %15.4 | 0.1574 |
| İY/MS 0/0 | 1 | 16 | 16 | 0 | 5 / 16 | %31.2 | %14.2 – %55.6 | %23.5 | %13.0 | 0.2160 |
| İY/MS 0/0 | 3 | 16 | 48 | 8 | 11 / 40 | %27.5 | %16.1 – %42.8 | %22.4 | %13.0 | 0.1989 |
| İY/MS 0/0 | 5 | 16 | 80 | 14 | 16 / 66 | %24.2 | %15.5 – %35.8 | %21.7 | %13.0 | 0.1806 |
| İY/MS 0/0 | 10 | 16 | 160 | 28 | 30 / 132 | %22.7 | %16.4 – %30.6 | %20.0 | %13.0 | 0.1735 |
| İY/MS 0/2 | 1 | 16 | 16 | 1 | 1 / 15 | %6.7 | %1.2 – %29.8 | %22.3 | %9.6 | 0.0863 |
| İY/MS 0/2 | 3 | 16 | 48 | 8 | 8 / 40 | %20.0 | %10.5 – %34.8 | %21.3 | %9.6 | 0.1610 |
| İY/MS 0/2 | 5 | 16 | 80 | 11 | 14 / 69 | %20.3 | %12.5 – %31.2 | %20.6 | %9.6 | 0.1634 |
| İY/MS 0/2 | 10 | 16 | 160 | 24 | 28 / 136 | %20.6 | %14.6 – %28.1 | %19.4 | %9.6 | 0.1643 |
| İY/MS 2/1 | 1 | 16 | 16 | 3 | 0 / 13 | %0.0 | %0.0 – %22.8 | %4.5 | %2.4 | 0.0020 |
| İY/MS 2/1 | 3 | 16 | 48 | 12 | 0 / 36 | %0.0 | %0.0 – %9.6 | %4.4 | %2.4 | 0.0019 |
| İY/MS 2/1 | 5 | 16 | 80 | 16 | 0 / 64 | %0.0 | %0.0 – %5.7 | %4.2 | %2.4 | 0.0018 |
| İY/MS 2/1 | 10 | 16 | 160 | 27 | 5 / 133 | %3.8 | %1.6 – %8.5 | %4.0 | %2.4 | 0.0363 |
| İY/MS 2/0 | 1 | 16 | 16 | 3 | 1 / 13 | %7.7 | %1.4 – %33.3 | %6.1 | %6.1 | 0.0709 |
| İY/MS 2/0 | 3 | 16 | 48 | 8 | 4 / 40 | %10.0 | %4.0 – %23.1 | %6.0 | %6.1 | 0.0913 |
| İY/MS 2/0 | 5 | 16 | 80 | 11 | 4 / 69 | %5.8 | %2.3 – %14.0 | %6.0 | %6.1 | 0.0544 |
| İY/MS 2/0 | 10 | 16 | 160 | 26 | 9 / 134 | %6.7 | %3.6 – %12.3 | %5.9 | %6.1 | 0.0626 |
| İY/MS 2/2 | 1 | 16 | 16 | 2 | 9 / 14 | %64.3 | %38.8 – %83.7 | %63.4 | %19.7 | 0.1996 |
| İY/MS 2/2 | 3 | 16 | 48 | 6 | 24 / 42 | %57.1 | %42.2 – %70.9 | %55.7 | %19.7 | 0.2227 |
| İY/MS 2/2 | 5 | 16 | 80 | 9 | 36 / 71 | %50.7 | %39.3 – %62.0 | %50.2 | %19.7 | 0.2218 |
| İY/MS 2/2 | 10 | 16 | 160 | 23 | 57 / 137 | %41.6 | %33.7 – %50.0 | %42.2 | %19.7 | 0.2150 |

### 2026-12-28 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %72.1 | Eksik |
| 2 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %69.3 | Eksik |
| 3 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %67.5 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %59.8 | Eksik |
| 5 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %59.8 | Tuttu |
| 6 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %59.5 | Eksik |
| 7 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %57.0 | Eksik |
| 8 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %54.2 | Eksik |
| 9 | 202612281500-morecambe-marine | 28.12 10.17 | 18.00 | %52.2 | Eksik |
| 10 | 202612281500-hednesford-town-chorley | 28.12 06.00 | 18.00 | %51.2 | Eksik |

</details>

<details><summary>MS X • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-el-mokawloon-el-arab-sc-abo-qir-semad-sc | 28.12 10.17 | 18.00 | %36.0 | Eksik |
| 2 | 202612281230-ethiopian-medhin-halaba-ketema | 28.12 08.16 | 15.30 | %35.4 | Tutmadı |
| 3 | 202612281500-el-gouna-sc-ghazl-el-mahalla-sc | 28.12 10.17 | 18.00 | %35.3 | Eksik |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %32.0 | Eksik |
| 5 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %29.3 | Tuttu |
| 6 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %29.0 | Eksik |
| 7 | 202612281450-al-anwar-club-al-raed-buraidah | 28.12 10.17 | 17.50 | %28.8 | Eksik |
| 8 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %28.8 | Eksik |
| 9 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %28.4 | Eksik |
| 10 | 202612281500-oxford-city-hereford-united | 28.12 10.17 | 18.00 | %27.6 | Eksik |

</details>

<details><summary>MS 2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %78.1 | Tuttu |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %59.2 | Eksik |
| 3 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %58.2 | Eksik |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %57.8 | Eksik |
| 5 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %55.8 | Eksik |
| 6 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %51.2 | Eksik |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %47.3 | Eksik |
| 8 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %40.3 | Eksik |
| 9 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %38.3 | Eksik |
| 10 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %38.0 | Eksik |

</details>

<details><summary>2.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %74.5 | Eksik |
| 2 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %69.5 | Eksik |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %67.5 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %67.0 | Eksik |
| 5 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %63.0 | Eksik |
| 6 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %63.0 | Eksik |
| 7 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %62.0 | Eksik |
| 8 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %61.5 | Eksik |
| 9 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %61.0 | Eksik |
| 10 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %61.0 | Eksik |

</details>

<details><summary>KG Var • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %72.1 | Eksik |
| 2 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %64.1 | Eksik |
| 3 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %63.7 | Eksik |
| 4 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %63.5 | Eksik |
| 5 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %63.0 | Eksik |
| 6 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %62.4 | Eksik |
| 7 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %62.2 | Eksik |
| 8 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %61.8 | Eksik |
| 9 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %61.7 | Eksik |
| 10 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %60.7 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %64.5 | Eksik |
| 2 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %55.0 | Eksik |
| 3 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %54.3 | Eksik |
| 4 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %53.4 | Eksik |
| 5 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %53.2 | Eksik |
| 6 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %51.5 | Eksik |
| 7 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %51.3 | Eksik |
| 8 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %51.2 | Eksik |
| 9 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %51.1 | Eksik |
| 10 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %51.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %55.2 | Eksik |
| 2 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %47.1 | Eksik |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %44.6 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %44.6 | Eksik |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %41.0 | Eksik |
| 6 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %38.3 | Eksik |
| 7 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %37.8 | Eksik |
| 8 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %37.5 | Tutmadı |
| 9 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %33.7 | Eksik |
| 10 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %33.3 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %12.2 | Eksik |
| 2 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %10.0 | Eksik |
| 3 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %9.5 | Eksik |
| 4 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %9.3 | Eksik |
| 5 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %9.3 | Eksik |
| 6 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %8.9 | Eksik |
| 7 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %8.8 | Eksik |
| 8 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %8.7 | Eksik |
| 9 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %8.7 | Eksik |
| 10 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %8.6 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %41.6 | Eksik |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %41.2 | Eksik |
| 3 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %36.3 | Eksik |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %36.3 | Eksik |
| 5 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %33.0 | Eksik |
| 6 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %26.6 | Eksik |
| 7 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %25.2 | Eksik |
| 8 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %24.0 | Eksik |
| 9 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %23.9 | Eksik |
| 10 | 202612281500-horsham-fc-tonbridge-angels | 28.12 10.17 | 18.00 | %23.1 | Eksik |

</details>

<details><summary>İY 1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %54.2 | Eksik |
| 2 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %49.8 | Eksik |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %49.6 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %45.6 | Eksik |
| 5 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %45.5 | Eksik |
| 6 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %44.0 | Tuttu |
| 7 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %42.3 | Eksik |
| 8 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %41.7 | Eksik |
| 9 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %39.4 | Eksik |
| 10 | 202612281300-al-arabi-doha-lusail | 28.12 10.17 | 16.00 | %39.3 | Eksik |

</details>

<details><summary>İY X • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-ethiopian-medhin-halaba-ketema | 28.12 08.16 | 15.30 | %51.4 | Tutmadı |
| 2 | 202612281500-el-gouna-sc-ghazl-el-mahalla-sc | 28.12 10.17 | 18.00 | %50.9 | Eksik |
| 3 | 202612281500-el-mokawloon-el-arab-sc-abo-qir-semad-sc | 28.12 10.17 | 18.00 | %50.5 | Eksik |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %46.5 | Eksik |
| 5 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %44.0 | Eksik |
| 6 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %43.9 | Eksik |
| 7 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %43.2 | Tutmadı |
| 8 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %43.0 | Eksik |
| 9 | 202612281450-al-anwar-club-al-raed-buraidah | 28.12 10.17 | 17.50 | %42.9 | Eksik |
| 10 | 202612281500-hednesford-town-chorley | 28.12 06.00 | 18.00 | %42.3 | Eksik |

</details>

<details><summary>İY 2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %57.1 | Tuttu |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %43.3 | Eksik |
| 3 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %43.0 | Eksik |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %41.5 | Eksik |
| 5 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %40.6 | Eksik |
| 6 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %37.5 | Eksik |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %34.2 | Eksik |
| 8 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %31.3 | Eksik |
| 9 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %30.5 | Eksik |
| 10 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %30.3 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %51.9 | Eksik |
| 2 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %47.2 | Eksik |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %45.4 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %45.0 | Eksik |
| 5 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %42.4 | Eksik |
| 6 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %42.1 | Eksik |
| 7 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %41.0 | Eksik |
| 8 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %41.0 | Eksik |
| 9 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %40.8 | Eksik |
| 10 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %40.8 | Eksik |

</details>

<details><summary>İY KG Var • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %32.9 | Eksik |
| 2 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %26.3 | Eksik |
| 3 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %25.9 | Eksik |
| 4 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %25.9 | Eksik |
| 5 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %25.4 | Eksik |
| 6 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %24.7 | Eksik |
| 7 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %24.7 | Eksik |
| 8 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %24.6 | Eksik |
| 9 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %24.3 | Eksik |
| 10 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %24.2 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %14.6 | Eksik |
| 2 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %9.6 | Eksik |
| 3 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %9.4 | Eksik |
| 4 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %9.2 | Eksik |
| 5 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %9.2 | Eksik |
| 6 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %8.4 | Eksik |
| 7 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %8.4 | Eksik |
| 8 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %8.4 | Eksik |
| 9 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %8.2 | Eksik |
| 10 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %8.0 | Eksik |

</details>

<details><summary>5.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %18.9 | Eksik |
| 2 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %14.6 | Eksik |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %13.2 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %12.9 | Eksik |
| 5 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %10.5 | Eksik |
| 6 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %10.2 | Eksik |
| 7 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %10.0 | Eksik |
| 8 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %9.7 | Eksik |
| 9 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %9.5 | Eksik |
| 10 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %9.4 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %30.2 | Eksik |
| 2 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %24.7 | Eksik |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %23.7 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %23.7 | Eksik |
| 5 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %21.9 | Eksik |
| 6 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %21.5 | Eksik |
| 7 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %19.8 | Eksik |
| 8 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %19.2 | Tuttu |
| 9 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %17.8 | Eksik |
| 10 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %17.4 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %15.8 | Eksik |
| 2 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %13.9 | Eksik |
| 3 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %13.9 | Eksik |
| 4 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %13.6 | Eksik |
| 5 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %13.5 | Eksik |
| 6 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %13.4 | Eksik |
| 7 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %13.4 | Eksik |
| 8 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %13.4 | Eksik |
| 9 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %13.3 | Eksik |
| 10 | 202612281500-horsham-fc-tonbridge-angels | 28.12 10.17 | 18.00 | %13.1 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %21.3 | Eksik |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %20.6 | Eksik |
| 3 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %18.1 | Eksik |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %17.9 | Eksik |
| 5 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %16.0 | Eksik |
| 6 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %14.2 | Eksik |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %12.7 | Eksik |
| 8 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %12.5 | Eksik |
| 9 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %12.4 | Eksik |
| 10 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %11.8 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %48.9 | Eksik |
| 2 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %44.9 | Eksik |
| 3 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %44.1 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %38.4 | Eksik |
| 5 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %38.2 | Eksik |
| 6 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %37.7 | Tuttu |
| 7 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %35.5 | Eksik |
| 8 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %34.0 | Eksik |
| 9 | 202612281500-morecambe-marine | 28.12 10.17 | 18.00 | %31.9 | Eksik |
| 10 | 202612281300-al-arabi-doha-lusail | 28.12 10.17 | 16.00 | %31.5 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %6.2 | Eksik |
| 2 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %6.2 | Eksik |
| 3 | 202612281500-scarborough-athletic-worksop-town | 28.12 10.17 | 18.00 | %6.2 | Eksik |
| 4 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %6.1 | Eksik |
| 5 | 202612281500-hampton-richmond-borough-hemel-hempstead-town | 28.12 10.17 | 18.00 | %6.1 | Eksik |
| 6 | 202612281500-tamworth-fc-kidderminster-harriers-fc | 28.12 10.17 | 18.00 | %6.1 | Eksik |
| 7 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %6.1 | Eksik |
| 8 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %6.1 | Tuttu |
| 9 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %6.1 | Eksik |
| 10 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %6.1 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %4.2 | Eksik |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %4.1 | Eksik |
| 3 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %3.9 | Tutmadı |
| 4 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %3.7 | Eksik |
| 5 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %3.6 | Eksik |
| 6 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %3.5 | Eksik |
| 7 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %3.3 | Eksik |
| 8 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %3.2 | Eksik |
| 9 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %3.1 | Eksik |
| 10 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %3.1 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %21.2 | Eksik |
| 2 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %19.3 | Eksik |
| 3 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %18.7 | Eksik |
| 4 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %18.7 | Tutmadı |
| 5 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %17.8 | Eksik |
| 6 | 202612281500-hednesford-town-chorley | 28.12 06.00 | 18.00 | %17.3 | Eksik |
| 7 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %17.0 | Eksik |
| 8 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %16.9 | Eksik |
| 9 | 202612281500-morecambe-marine | 28.12 10.17 | 18.00 | %16.8 | Eksik |
| 10 | 202612281230-ethiopian-medhin-halaba-ketema | 28.12 08.16 | 15.30 | %16.7 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-ethiopian-medhin-halaba-ketema | 28.12 08.16 | 15.30 | %24.8 | Tutmadı |
| 2 | 202612281500-el-mokawloon-el-arab-sc-abo-qir-semad-sc | 28.12 10.17 | 18.00 | %24.6 | Eksik |
| 3 | 202612281500-el-gouna-sc-ghazl-el-mahalla-sc | 28.12 10.17 | 18.00 | %24.1 | Eksik |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %20.2 | Eksik |
| 5 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %17.6 | Eksik |
| 6 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %17.4 | Tutmadı |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %17.3 | Eksik |
| 8 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %17.1 | Eksik |
| 9 | 202612281450-al-anwar-club-al-raed-buraidah | 28.12 10.17 | 17.50 | %17.0 | Eksik |
| 10 | 202612281500-hednesford-town-chorley | 28.12 06.00 | 18.00 | %16.0 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %21.0 | Tutmadı |
| 2 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %19.1 | Eksik |
| 3 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %18.5 | Eksik |
| 4 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %18.3 | Eksik |
| 5 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %17.8 | Eksik |
| 6 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %17.4 | Eksik |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %17.2 | Eksik |
| 8 | 202612281500-el-gouna-sc-ghazl-el-mahalla-sc | 28.12 10.17 | 18.00 | %15.2 | Eksik |
| 9 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %14.3 | Eksik |
| 10 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %13.4 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %4.5 | Eksik |
| 2 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %4.4 | Eksik |
| 3 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %4.4 | Eksik |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %4.4 | Eksik |
| 5 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %4.0 | Eksik |
| 6 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %3.9 | Eksik |
| 7 | 202612281300-al-arabi-doha-lusail | 28.12 10.17 | 16.00 | %3.8 | Eksik |
| 8 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %3.7 | Eksik |
| 9 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %3.7 | Eksik |
| 10 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %3.6 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %6.0 | Eksik |
| 2 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %6.0 | Eksik |
| 3 | 202612281500-scarborough-athletic-worksop-town | 28.12 10.17 | 18.00 | %5.9 | Eksik |
| 4 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %5.9 | Eksik |
| 5 | 202612281500-hampton-richmond-borough-hemel-hempstead-town | 28.12 10.17 | 18.00 | %5.9 | Eksik |
| 6 | 202612281500-tamworth-fc-kidderminster-harriers-fc | 28.12 10.17 | 18.00 | %5.9 | Eksik |
| 7 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %5.9 | Eksik |
| 8 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %5.9 | Tutmadı |
| 9 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %5.8 | Eksik |
| 10 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %5.8 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %53.3 | Tuttu |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %36.6 | Eksik |
| 3 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %36.2 | Eksik |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %35.1 | Eksik |
| 5 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %33.8 | Eksik |
| 6 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %30.2 | Eksik |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %27.1 | Eksik |
| 8 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %23.0 | Eksik |
| 9 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %21.8 | Eksik |
| 10 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %21.6 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-27

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 16 | 16 | 0 | 14 / 16 | %87.5 | %64.0 – %96.5 | %84.2 | %42.3 | 0.0804 |
| MS 1 | 3 | 16 | 48 | 1 | 41 / 47 | %87.2 | %74.8 – %94.0 | %80.3 | %42.3 | 0.1118 |
| MS 1 | 5 | 16 | 80 | 1 | 61 / 79 | %77.2 | %66.8 – %85.1 | %74.7 | %42.3 | 0.1489 |
| MS 1 | 10 | 15 | 150 | 4 | 103 / 146 | %70.5 | %62.7 – %77.3 | %68.6 | %42.4 | 0.1704 |
| MS X | 1 | 16 | 16 | 2 | 7 / 14 | %50.0 | %26.8 – %73.2 | %33.5 | %25.1 | 0.2808 |
| MS X | 3 | 16 | 48 | 5 | 19 / 43 | %44.2 | %30.4 – %58.9 | %31.8 | %25.1 | 0.2618 |
| MS X | 5 | 16 | 80 | 8 | 30 / 72 | %41.7 | %31.0 – %53.2 | %30.5 | %25.1 | 0.2514 |
| MS X | 10 | 15 | 150 | 9 | 52 / 141 | %36.9 | %29.4 – %45.1 | %29.0 | %25.1 | 0.2358 |
| MS 2 | 1 | 16 | 16 | 1 | 14 / 15 | %93.3 | %70.2 – %98.8 | %83.0 | %32.6 | 0.0590 |
| MS 2 | 3 | 16 | 48 | 2 | 36 / 46 | %78.3 | %64.4 – %87.7 | %75.5 | %32.6 | 0.1386 |
| MS 2 | 5 | 16 | 80 | 5 | 52 / 75 | %69.3 | %58.2 – %78.6 | %69.0 | %32.6 | 0.1639 |
| MS 2 | 10 | 15 | 150 | 6 | 80 / 144 | %55.6 | %47.4 – %63.4 | %60.0 | %32.4 | 0.2013 |
| 2.5 Üst | 1 | 16 | 16 | 0 | 12 / 16 | %75.0 | %50.5 – %89.8 | %77.5 | %54.6 | 0.1936 |
| 2.5 Üst | 3 | 16 | 48 | 2 | 32 / 46 | %69.6 | %55.2 – %80.9 | %73.3 | %54.6 | 0.2088 |
| 2.5 Üst | 5 | 15 | 75 | 2 | 48 / 73 | %65.8 | %54.3 – %75.6 | %71.5 | %54.6 | 0.2233 |
| 2.5 Üst | 10 | 14 | 140 | 5 | 87 / 135 | %64.4 | %56.1 – %72.0 | %68.3 | %54.2 | 0.2246 |
| KG Var | 1 | 16 | 16 | 2 | 7 / 14 | %50.0 | %26.8 – %73.2 | %67.5 | %54.0 | 0.2880 |
| KG Var | 3 | 16 | 48 | 5 | 27 / 43 | %62.8 | %47.9 – %75.6 | %65.1 | %54.0 | 0.2310 |
| KG Var | 5 | 15 | 75 | 4 | 38 / 71 | %53.5 | %42.0 – %64.6 | %64.1 | %54.0 | 0.2571 |
| KG Var | 10 | 14 | 140 | 7 | 83 / 133 | %62.4 | %53.9 – %70.2 | %61.9 | %53.8 | 0.2390 |
| 2.5 Üst & KG Var | 1 | 16 | 16 | 2 | 8 / 14 | %57.1 | %32.6 – %78.6 | %58.7 | %40.6 | 0.2586 |
| 2.5 Üst & KG Var | 3 | 16 | 48 | 4 | 23 / 44 | %52.3 | %37.9 – %66.2 | %56.1 | %40.6 | 0.2573 |
| 2.5 Üst & KG Var | 5 | 15 | 75 | 4 | 34 / 71 | %47.9 | %36.7 – %59.3 | %54.9 | %40.5 | 0.2586 |
| 2.5 Üst & KG Var | 10 | 14 | 140 | 6 | 66 / 134 | %49.3 | %40.9 – %57.6 | %52.5 | %40.2 | 0.2553 |
| MS 1 & 2.5 Üst | 1 | 16 | 16 | 0 | 10 / 16 | %62.5 | %38.6 – %81.5 | %61.5 | %24.7 | 0.2257 |
| MS 1 & 2.5 Üst | 3 | 16 | 48 | 1 | 23 / 47 | %48.9 | %35.3 – %62.8 | %54.8 | %24.7 | 0.2206 |
| MS 1 & 2.5 Üst | 5 | 15 | 75 | 1 | 35 / 74 | %47.3 | %36.3 – %58.5 | %51.8 | %24.8 | 0.2235 |
| MS 1 & 2.5 Üst | 10 | 14 | 140 | 5 | 57 / 135 | %42.2 | %34.2 – %50.7 | %46.2 | %24.9 | 0.2133 |
| MS X & 2.5 Üst | 1 | 16 | 16 | 2 | 4 / 14 | %28.6 | %11.7 – %54.6 | %10.5 | %7.8 | 0.2354 |
| MS X & 2.5 Üst | 3 | 16 | 48 | 5 | 6 / 43 | %14.0 | %6.6 – %27.3 | %9.7 | %7.8 | 0.1205 |
| MS X & 2.5 Üst | 5 | 15 | 75 | 4 | 11 / 71 | %15.5 | %8.9 – %25.7 | %9.4 | %7.8 | 0.1336 |
| MS X & 2.5 Üst | 10 | 14 | 140 | 8 | 15 / 132 | %11.4 | %7.0 – %17.9 | %8.6 | %7.7 | 0.0995 |
| MS 2 & 2.5 Üst | 1 | 16 | 16 | 0 | 13 / 16 | %81.2 | %57.0 – %93.4 | %59.1 | %22.1 | 0.2042 |
| MS 2 & 2.5 Üst | 3 | 16 | 48 | 1 | 27 / 47 | %57.4 | %43.3 – %70.5 | %49.8 | %22.1 | 0.2030 |
| MS 2 & 2.5 Üst | 5 | 15 | 75 | 1 | 40 / 74 | %54.1 | %42.8 – %64.9 | %45.4 | %22.0 | 0.2126 |
| MS 2 & 2.5 Üst | 10 | 14 | 140 | 5 | 57 / 135 | %42.2 | %34.2 – %50.7 | %37.8 | %21.7 | 0.1993 |
| İY 1 | 1 | 16 | 16 | 0 | 11 / 16 | %68.8 | %44.4 – %85.8 | %66.2 | %36.9 | 0.1822 |
| İY 1 | 3 | 16 | 48 | 1 | 31 / 47 | %66.0 | %51.7 – %77.8 | %61.6 | %36.9 | 0.2236 |
| İY 1 | 5 | 16 | 80 | 1 | 49 / 79 | %62.0 | %51.0 – %71.9 | %56.8 | %36.9 | 0.2302 |
| İY 1 | 10 | 15 | 150 | 4 | 81 / 146 | %55.5 | %47.4 – %63.3 | %52.0 | %37.0 | 0.2257 |
| İY X | 1 | 16 | 16 | 2 | 7 / 14 | %50.0 | %26.8 – %73.2 | %49.3 | %34.7 | 0.2337 |
| İY X | 3 | 16 | 48 | 5 | 25 / 43 | %58.1 | %43.3 – %71.6 | %47.5 | %34.7 | 0.2425 |
| İY X | 5 | 16 | 80 | 11 | 36 / 69 | %52.2 | %40.6 – %63.5 | %46.2 | %34.7 | 0.2441 |
| İY X | 10 | 15 | 150 | 14 | 61 / 136 | %44.9 | %36.7 – %53.2 | %44.3 | %34.6 | 0.2366 |
| İY 2 | 1 | 16 | 16 | 1 | 14 / 15 | %93.3 | %70.2 – %98.8 | %64.5 | %28.4 | 0.1351 |
| İY 2 | 3 | 16 | 48 | 2 | 31 / 46 | %67.4 | %53.0 – %79.1 | %56.6 | %28.4 | 0.1951 |
| İY 2 | 5 | 16 | 80 | 6 | 42 / 74 | %56.8 | %45.4 – %67.4 | %51.3 | %28.4 | 0.2044 |
| İY 2 | 10 | 15 | 150 | 8 | 67 / 142 | %47.2 | %39.2 – %55.4 | %44.6 | %28.4 | 0.2141 |
| İY 1.5 Üst | 1 | 16 | 16 | 0 | 8 / 16 | %50.0 | %28.0 – %72.0 | %55.0 | %34.8 | 0.2512 |
| İY 1.5 Üst | 3 | 16 | 48 | 1 | 22 / 47 | %46.8 | %33.3 – %60.8 | %51.0 | %34.8 | 0.2405 |
| İY 1.5 Üst | 5 | 15 | 75 | 2 | 33 / 73 | %45.2 | %34.3 – %56.6 | %49.6 | %35.0 | 0.2517 |
| İY 1.5 Üst | 10 | 14 | 140 | 6 | 53 / 134 | %39.6 | %31.7 – %48.0 | %47.0 | %34.6 | 0.2379 |
| İY KG Var | 1 | 16 | 16 | 2 | 2 / 14 | %14.3 | %4.0 – %39.9 | %29.3 | %17.4 | 0.1431 |
| İY KG Var | 3 | 16 | 48 | 5 | 12 / 43 | %27.9 | %16.7 – %42.7 | %27.8 | %17.4 | 0.2059 |
| İY KG Var | 5 | 15 | 75 | 5 | 16 / 70 | %22.9 | %14.6 – %34.0 | %27.1 | %17.5 | 0.1774 |
| İY KG Var | 10 | 14 | 140 | 7 | 30 / 133 | %22.6 | %16.3 – %30.4 | %25.7 | %17.3 | 0.1744 |
| İki Yarıda KG Var | 1 | 16 | 16 | 2 | 1 / 14 | %7.1 | %1.3 – %31.5 | %11.8 | %5.1 | 0.0646 |
| İki Yarıda KG Var | 3 | 16 | 48 | 5 | 6 / 43 | %14.0 | %6.6 – %27.3 | %10.6 | %5.1 | 0.1239 |
| İki Yarıda KG Var | 5 | 15 | 75 | 5 | 7 / 70 | %10.0 | %4.9 – %19.2 | %10.2 | %5.1 | 0.0915 |
| İki Yarıda KG Var | 10 | 14 | 140 | 7 | 10 / 133 | %7.5 | %4.1 – %13.3 | %9.1 | %5.2 | 0.0708 |
| 5.5 Üst | 1 | 16 | 16 | 0 | 5 / 16 | %31.2 | %14.2 – %55.6 | %23.1 | %8.7 | 0.2227 |
| 5.5 Üst | 3 | 16 | 48 | 2 | 10 / 46 | %21.7 | %12.3 – %35.6 | %19.1 | %8.7 | 0.1605 |
| 5.5 Üst | 5 | 15 | 75 | 2 | 14 / 73 | %19.2 | %11.8 – %29.7 | %17.5 | %8.8 | 0.1467 |
| 5.5 Üst | 10 | 14 | 140 | 5 | 24 / 135 | %17.8 | %12.2 – %25.1 | %15.0 | %8.9 | 0.1452 |
| İY 1 & İY 1.5 Üst | 1 | 8 | 8 | 0 | 3 / 8 | %37.5 | %13.7 – %69.4 | %30.3 | %11.3 | 0.2173 |
| İY 1 & İY 1.5 Üst | 3 | 8 | 24 | 1 | 4 / 23 | %17.4 | %7.0 – %37.1 | %25.5 | %11.3 | 0.1458 |
| İY 1 & İY 1.5 Üst | 5 | 7 | 35 | 2 | 5 / 33 | %15.2 | %6.7 – %30.9 | %24.0 | %11.5 | 0.1282 |
| İY 1 & İY 1.5 Üst | 10 | 6 | 60 | 5 | 8 / 55 | %14.5 | %7.6 – %26.2 | %20.7 | %10.3 | 0.1213 |
| İY X & İY 1.5 Üst | 1 | 8 | 8 | 0 | 0 / 8 | %0.0 | %0.0 – %32.4 | %14.0 | %8.9 | 0.0196 |
| İY X & İY 1.5 Üst | 3 | 8 | 24 | 3 | 1 / 21 | %4.8 | %0.8 – %22.7 | %13.2 | %8.9 | 0.0539 |
| İY X & İY 1.5 Üst | 5 | 7 | 35 | 3 | 1 / 32 | %3.1 | %0.6 – %15.7 | %13.1 | %9.0 | 0.0410 |
| İY X & İY 1.5 Üst | 10 | 6 | 60 | 4 | 5 / 56 | %8.9 | %3.9 – %19.3 | %12.4 | %8.6 | 0.0839 |
| İY 2 & İY 1.5 Üst | 1 | 8 | 8 | 0 | 4 / 8 | %50.0 | %21.5 – %78.5 | %28.2 | %13.7 | 0.2520 |
| İY 2 & İY 1.5 Üst | 3 | 8 | 24 | 1 | 7 / 23 | %30.4 | %15.6 – %50.9 | %21.4 | %13.7 | 0.1874 |
| İY 2 & İY 1.5 Üst | 5 | 7 | 35 | 0 | 10 / 35 | %28.6 | %16.3 – %45.1 | %19.0 | %13.9 | 0.1850 |
| İY 2 & İY 1.5 Üst | 10 | 6 | 60 | 5 | 13 / 55 | %23.6 | %14.4 – %36.3 | %15.1 | %13.8 | 0.1645 |
| İY/MS 1/1 | 1 | 16 | 16 | 0 | 11 / 16 | %68.8 | %44.4 – %85.8 | %63.2 | %27.4 | 0.1815 |
| İY/MS 1/1 | 3 | 16 | 48 | 1 | 30 / 47 | %63.8 | %49.5 – %76.0 | %58.1 | %27.4 | 0.2344 |
| İY/MS 1/1 | 5 | 16 | 80 | 1 | 46 / 79 | %58.2 | %47.2 – %68.5 | %52.6 | %27.4 | 0.2351 |
| İY/MS 1/1 | 10 | 15 | 150 | 3 | 71 / 147 | %48.3 | %40.4 – %56.3 | %46.7 | %27.4 | 0.2226 |
| İY/MS 1/0 | 1 | 16 | 16 | 1 | 2 / 15 | %13.3 | %3.7 – %37.9 | %6.3 | %5.8 | 0.1204 |
| İY/MS 1/0 | 3 | 16 | 48 | 6 | 3 / 42 | %7.1 | %2.5 – %19.0 | %6.2 | %5.8 | 0.0663 |
| İY/MS 1/0 | 5 | 16 | 80 | 7 | 6 / 73 | %8.2 | %3.8 – %16.8 | %6.1 | %5.8 | 0.0760 |
| İY/MS 1/0 | 10 | 15 | 150 | 13 | 10 / 137 | %7.3 | %4.0 – %12.9 | %6.0 | %5.9 | 0.0679 |
| İY/MS 1/2 | 1 | 16 | 16 | 3 | 2 / 13 | %15.4 | %4.3 – %42.2 | %4.6 | %3.7 | 0.1410 |
| İY/MS 1/2 | 3 | 16 | 48 | 6 | 2 / 42 | %4.8 | %1.3 – %15.8 | %4.3 | %3.7 | 0.0448 |
| İY/MS 1/2 | 5 | 16 | 80 | 7 | 3 / 73 | %4.1 | %1.4 – %11.4 | %4.1 | %3.7 | 0.0390 |
| İY/MS 1/2 | 10 | 15 | 150 | 9 | 4 / 141 | %2.8 | %1.1 – %7.1 | %3.8 | %3.7 | 0.0273 |
| İY/MS 0/1 | 1 | 16 | 16 | 1 | 4 / 15 | %26.7 | %10.9 – %52.0 | %20.9 | %12.5 | 0.1974 |
| İY/MS 0/1 | 3 | 16 | 48 | 3 | 13 / 45 | %28.9 | %17.7 – %43.4 | %20.3 | %12.5 | 0.2124 |
| İY/MS 0/1 | 5 | 16 | 80 | 5 | 16 / 75 | %21.3 | %13.6 – %31.9 | %19.5 | %12.5 | 0.1660 |
| İY/MS 0/1 | 10 | 15 | 150 | 7 | 28 / 143 | %19.6 | %13.9 – %26.8 | %18.7 | %12.6 | 0.1560 |
| İY/MS 0/0 | 1 | 16 | 16 | 1 | 4 / 15 | %26.7 | %10.9 – %52.0 | %22.4 | %12.9 | 0.1890 |
| İY/MS 0/0 | 3 | 16 | 48 | 4 | 13 / 44 | %29.5 | %18.2 – %44.2 | %20.8 | %12.9 | 0.2115 |
| İY/MS 0/0 | 5 | 16 | 80 | 9 | 17 / 71 | %23.9 | %15.5 – %35.0 | %19.6 | %12.9 | 0.1789 |
| İY/MS 0/0 | 10 | 15 | 150 | 14 | 24 / 136 | %17.6 | %12.2 – %24.9 | %17.9 | %12.8 | 0.1399 |
| İY/MS 0/2 | 1 | 16 | 16 | 0 | 2 / 16 | %12.5 | %3.5 – %36.0 | %21.8 | %9.3 | 0.1192 |
| İY/MS 0/2 | 3 | 16 | 48 | 2 | 10 / 46 | %21.7 | %12.3 – %35.6 | %20.5 | %9.3 | 0.1730 |
| İY/MS 0/2 | 5 | 16 | 80 | 5 | 15 / 75 | %20.0 | %12.5 – %30.4 | %19.5 | %9.3 | 0.1623 |
| İY/MS 0/2 | 10 | 15 | 150 | 11 | 21 / 139 | %15.1 | %10.1 – %22.0 | %18.0 | %9.2 | 0.1269 |
| İY/MS 2/1 | 1 | 16 | 16 | 0 | 0 / 16 | %0.0 | %0.0 – %19.4 | %4.5 | %2.7 | 0.0020 |
| İY/MS 2/1 | 3 | 16 | 48 | 1 | 1 / 47 | %2.1 | %0.4 – %11.1 | %4.3 | %2.7 | 0.0215 |
| İY/MS 2/1 | 5 | 16 | 80 | 3 | 3 / 77 | %3.9 | %1.3 – %10.8 | %4.1 | %2.7 | 0.0375 |
| İY/MS 2/1 | 10 | 15 | 150 | 7 | 4 / 143 | %2.8 | %1.1 – %7.0 | %3.9 | %2.7 | 0.0273 |
| İY/MS 2/0 | 1 | 16 | 16 | 1 | 1 / 15 | %6.7 | %1.2 – %29.8 | %6.1 | %6.2 | 0.0620 |
| İY/MS 2/0 | 3 | 16 | 48 | 5 | 3 / 43 | %7.0 | %2.4 – %18.6 | %6.0 | %6.2 | 0.0648 |
| İY/MS 2/0 | 5 | 16 | 80 | 7 | 6 / 73 | %8.2 | %3.8 – %16.8 | %5.9 | %6.2 | 0.0757 |
| İY/MS 2/0 | 10 | 15 | 150 | 13 | 10 / 137 | %7.3 | %4.0 – %12.9 | %5.7 | %6.2 | 0.0679 |
| İY/MS 2/2 | 1 | 16 | 16 | 1 | 13 / 15 | %86.7 | %62.1 – %96.3 | %61.4 | %19.5 | 0.1609 |
| İY/MS 2/2 | 3 | 16 | 48 | 2 | 28 / 46 | %60.9 | %46.5 – %73.6 | %52.6 | %19.5 | 0.2073 |
| İY/MS 2/2 | 5 | 16 | 80 | 6 | 35 / 74 | %47.3 | %36.3 – %58.5 | %46.4 | %19.5 | 0.1959 |
| İY/MS 2/2 | 10 | 15 | 150 | 9 | 54 / 141 | %38.3 | %30.7 – %46.5 | %38.7 | %19.5 | 0.1985 |

### 2026-12-27 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %79.3 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %75.5 | Tuttu |
| 3 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %65.6 | Tutmadı |
| 4 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %59.2 | Tuttu |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %54.4 | Tuttu |
| 6 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %53.5 | Eksik |
| 7 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %53.1 | Tutmadı |
| 8 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %50.4 | Tuttu |
| 9 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %46.7 | Tuttu |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %44.5 | Tuttu |

</details>

<details><summary>MS X • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %34.7 | Tuttu |
| 2 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %31.8 | Tutmadı |
| 3 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %31.1 | Tuttu |
| 4 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %30.4 | Tuttu |
| 5 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %28.8 | Tutmadı |
| 6 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %28.4 | Tutmadı |
| 7 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %27.9 | Tutmadı |
| 8 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %27.8 | Tuttu |
| 9 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %27.8 | Tutmadı |
| 10 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %27.5 | Eksik |

</details>

<details><summary>MS 2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %92.2 | Tuttu |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %87.1 | Tuttu |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %69.7 | Tutmadı |
| 4 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %52.5 | Tutmadı |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %51.0 | Tutmadı |
| 6 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %45.2 | Tutmadı |
| 7 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %43.3 | Tutmadı |
| 8 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %42.2 | Tuttu |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %41.2 | Tutmadı |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %37.8 | Tutmadı |

</details>

<details><summary>2.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %79.9 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %64.2 | Tuttu |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %59.7 | Tutmadı |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %59.5 | Tutmadı |
| 5 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %57.1 | Tutmadı |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %55.7 | Tuttu |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %54.7 | Tuttu |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %53.0 | Tutmadı |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %51.3 | Tuttu |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %45.8 | Tuttu |

</details>

<details><summary>KG Var • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %61.6 | Tutmadı |
| 2 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %59.3 | Tuttu |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %58.0 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %56.6 | Tuttu |
| 5 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %54.6 | Tutmadı |
| 6 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %53.3 | Tuttu |
| 7 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %52.8 | Tuttu |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %52.3 | Tuttu |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %52.2 | Tuttu |
| 10 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %51.7 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %50.3 | Tutmadı |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %49.1 | Tuttu |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %46.7 | Tuttu |
| 4 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %44.8 | Tutmadı |
| 5 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %43.7 | Tutmadı |
| 6 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %43.5 | Tuttu |
| 7 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %43.5 | Tuttu |
| 8 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %42.6 | Tutmadı |
| 9 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %42.6 | Tutmadı |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %38.4 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %54.1 | Tuttu |
| 2 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %43.3 | Tutmadı |
| 3 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %38.5 | Tuttu |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %31.9 | Tutmadı |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %30.2 | Tutmadı |
| 6 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %28.0 | Tuttu |
| 7 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %27.8 | Eksik |
| 8 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %27.5 | Tutmadı |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %24.9 | Tuttu |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %22.0 | Tuttu |

</details>

<details><summary>MS X &amp; 2.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %9.3 | Tutmadı |
| 2 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %8.6 | Tutmadı |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %8.5 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %7.8 | Tutmadı |
| 5 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %7.3 | Tutmadı |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %6.7 | Tutmadı |
| 7 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %6.6 | Tutmadı |
| 8 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %6.0 | Tutmadı |
| 9 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %5.8 | Tutmadı |
| 10 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %5.8 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %73.3 | Tuttu |
| 2 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %47.7 | Tutmadı |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %27.4 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %25.2 | Tutmadı |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %24.9 | Tutmadı |
| 6 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %24.1 | Tutmadı |
| 7 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %22.1 | Tutmadı |
| 8 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %19.7 | Tuttu |
| 9 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %18.3 | Tutmadı |
| 10 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %15.2 | Tutmadı |

</details>

<details><summary>İY 1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %59.4 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %56.1 | Tutmadı |
| 3 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %48.2 | Tutmadı |
| 4 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %44.1 | Tuttu |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %39.6 | Tuttu |
| 6 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %38.4 | Eksik |
| 7 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %38.2 | Tutmadı |
| 8 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %37.2 | Tutmadı |
| 9 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %37.2 | Tuttu |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %33.9 | Tutmadı |

</details>

<details><summary>İY X • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %50.1 | Tuttu |
| 2 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %47.2 | Tuttu |
| 3 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %46.4 | Tuttu |
| 4 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %45.8 | Tutmadı |
| 5 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %44.6 | Tutmadı |
| 6 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %44.6 | Tutmadı |
| 7 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %44.4 | Eksik |
| 8 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %43.6 | Tuttu |
| 9 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %43.3 | Tutmadı |
| 10 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %43.1 | Tutmadı |

</details>

<details><summary>İY 2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %75.3 | Tuttu |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %67.2 | Tuttu |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %50.1 | Tutmadı |
| 4 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %38.8 | Tutmadı |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %34.8 | Tutmadı |
| 6 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %33.9 | Tuttu |
| 7 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %33.4 | Tutmadı |
| 8 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %31.8 | Tutmadı |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %31.7 | Tutmadı |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %30.1 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %56.3 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %43.6 | Tuttu |
| 3 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %40.0 | Tutmadı |
| 4 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %39.7 | Tutmadı |
| 5 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %38.2 | Tuttu |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %37.4 | Tutmadı |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %36.4 | Tuttu |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %35.5 | Tutmadı |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %34.2 | Tutmadı |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %30.5 | Tuttu |

</details>

<details><summary>İY KG Var • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %24.3 | Tutmadı |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %23.1 | Tuttu |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %22.3 | Tuttu |
| 4 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %21.6 | Tutmadı |
| 5 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %20.8 | Tutmadı |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %20.7 | Tutmadı |
| 7 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %20.1 | Tuttu |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %19.8 | Tuttu |
| 9 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %19.7 | Tutmadı |
| 10 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %18.6 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %8.1 | Tutmadı |
| 2 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %6.9 | Tuttu |
| 3 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %6.8 | Tutmadı |
| 4 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.4 | Tutmadı |
| 5 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %6.0 | Tutmadı |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %5.8 | Tutmadı |
| 7 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %5.4 | Tutmadı |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %5.3 | Tutmadı |
| 9 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %5.1 | Tutmadı |
| 10 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %4.7 | Tutmadı |

</details>

<details><summary>5.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %23.8 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %11.2 | Tuttu |
| 3 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %8.8 | Tutmadı |
| 4 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %8.5 | Tutmadı |
| 5 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %7.7 | Tutmadı |
| 6 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %7.1 | Tutmadı |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %6.7 | Tuttu |
| 8 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.1 | Tutmadı |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %5.5 | Tutmadı |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %4.0 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %29.8 | Tutmadı |
| 2 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %22.7 | Tutmadı |
| 3 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %20.0 | Tutmadı |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %16.7 | Tutmadı |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %15.0 | Tutmadı |
| 6 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %13.8 | Tutmadı |
| 7 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %13.7 | Eksik |
| 8 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %13.6 | Tutmadı |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %12.3 | Tutmadı |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %11.4 | Tuttu |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %13.4 | Tutmadı |
| 2 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %12.9 | Tutmadı |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %12.6 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %12.3 | Tutmadı |
| 5 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %11.6 | Tutmadı |
| 6 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %11.6 | Tutmadı |
| 7 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %11.2 | Tuttu |
| 8 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %10.9 | Tuttu |
| 9 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %10.7 | Tutmadı |
| 10 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %10.7 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 19 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %43.7 | Tuttu |
| 2 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %24.8 | Tutmadı |
| 3 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %13.7 | Tutmadı |
| 4 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %12.4 | Tutmadı |
| 5 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %12.1 | Tutmadı |
| 6 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %11.7 | Tutmadı |
| 7 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %10.3 | Tutmadı |
| 8 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %9.8 | Tutmadı |
| 9 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %9.6 | Tutmadı |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %7.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %55.7 | Tuttu |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %51.8 | Tutmadı |
| 3 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %42.5 | Tutmadı |
| 4 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %37.5 | Tuttu |
| 5 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %33.1 | Tuttu |
| 6 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %32.0 | Eksik |
| 7 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %31.8 | Tutmadı |
| 8 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %30.1 | Tuttu |
| 9 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %28.6 | Tutmadı |
| 10 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %26.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %6.4 | Tutmadı |
| 2 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.3 | Tutmadı |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %6.2 | Tutmadı |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %6.1 | Tutmadı |
| 5 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %6.1 | Tutmadı |
| 6 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %5.9 | Tutmadı |
| 7 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %5.8 | Tutmadı |
| 8 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %5.8 | Tutmadı |
| 9 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %5.6 | Tutmadı |
| 10 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %5.4 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %4.1 | Tutmadı |
| 2 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %4.0 | Tutmadı |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %3.9 | Tutmadı |
| 4 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %3.9 | Tutmadı |
| 5 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %3.6 | Tutmadı |
| 6 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %3.2 | Tutmadı |
| 7 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %3.0 | Tutmadı |
| 8 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %3.0 | Tutmadı |
| 9 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %2.6 | Tutmadı |
| 10 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %2.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %20.0 | Tutmadı |
| 2 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %19.9 | Tuttu |
| 3 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %19.4 | Tutmadı |
| 4 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %18.7 | Eksik |
| 5 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %18.6 | Tutmadı |
| 6 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %18.4 | Tutmadı |
| 7 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %18.1 | Tutmadı |
| 8 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %17.4 | Tutmadı |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %15.6 | Tuttu |
| 10 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %15.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %23.3 | Tuttu |
| 2 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %19.7 | Tuttu |
| 3 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %19.5 | Tutmadı |
| 4 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %19.2 | Tutmadı |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %18.1 | Tutmadı |
| 6 | 202612271800-wydad-casablanca-hassania-agadir | 27.12 11.44 | 21.00 | %17.8 | Tutmadı |
| 7 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %17.6 | Eksik |
| 8 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %17.4 | Tutmadı |
| 9 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %17.1 | Tutmadı |
| 10 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %16.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %20.7 | Tutmadı |
| 2 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %19.5 | Tutmadı |
| 3 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %18.4 | Tutmadı |
| 4 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %17.6 | Tutmadı |
| 5 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %17.0 | Tutmadı |
| 6 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %15.0 | Tutmadı |
| 7 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %14.9 | Tutmadı |
| 8 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %14.6 | Tutmadı |
| 9 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %14.4 | Tutmadı |
| 10 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %13.4 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271600-al-khalidiyah-al-sitra | 27.12 11.44 | 19.00 | %3.9 | Tutmadı |
| 2 | 202612271600-al-muharraq-al-hidd | 27.12 11.44 | 19.00 | %3.7 | Tutmadı |
| 3 | 202612271730-gent-antwerp | 27.12 11.44 | 20.30 | %3.6 | Tutmadı |
| 4 | 202612272000-mount-pleasant-fa-dunbeholden-fc | 27.12 14.59 | 23.00 | %3.6 | Tutmadı |
| 5 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %3.5 | Tutmadı |
| 6 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %3.4 | Tutmadı |
| 7 | 202612271800-pyramids-fc-zamalek | 27.12 11.44 | 21.00 | %2.9 | Tutmadı |
| 8 | 202612271530-santa-clara-estrela-amadora | 27.12 06.57 | 18.30 | %2.9 | Tutmadı |
| 9 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %2.7 | Tutmadı |
| 10 | 202612271800-wydad-athletic-club-hus-agadir | 27.12 17.03 | 21.00 | %2.7 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612271830-sampdoria-verona | 27.12 11.44 | 21.30 | %6.1 | Tutmadı |
| 2 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %6.1 | Tutmadı |
| 3 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %5.9 | Tutmadı |
| 4 | 202612271630-manchester-united-fc-nottingham-forest-fc | 27.12 11.44 | 19.30 | %5.9 | Tutmadı |
| 5 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %5.8 | Tutmadı |
| 6 | 202612272030-sc-farense-portimonense | 27.12 11.44 | 23.30 | %5.7 | Tuttu |
| 7 | 202612271800-felgueiras-1932-academica-de-coimbra | 27.12 11.44 | 21.00 | %5.6 | Tutmadı |
| 8 | 202612271800-wydad-sportif-temara-ir-tanger | 27.12 11.44 | 21.00 | %5.6 | Tutmadı |
| 9 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %5.4 | Tutmadı |
| 10 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %5.2 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 23 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612272000-humble-lion-fc-portmore-united-fc | 27.12 14.59 | 23.00 | %73.5 | Tuttu |
| 2 | 202612272000-treasure-beach-fc-waterhouse | 27.12 14.59 | 23.00 | %64.6 | Tuttu |
| 3 | 202612271900-crystal-palace-arsenal | 27.12 11.44 | 22.00 | %45.2 | Tutmadı |
| 4 | 202612272000-chapelton-maroons-fc-tivoli-gardens | 27.12 14.59 | 23.00 | %31.6 | Tutmadı |
| 5 | 202612271600-us-amal-tiznit-raja-club-athletic | 27.12 11.44 | 19.00 | %28.8 | Tutmadı |
| 6 | 202612271615-cesena-fc-pisa-sc | 27.12 11.44 | 19.15 | %25.2 | Tutmadı |
| 7 | 202612272000-difaa-el-jadida-renaissance-de-berkane | 27.12 11.44 | 23.00 | %25.1 | Tutmadı |
| 8 | 202612271600-al-nassr-riyadh-al-wasl | 27.12 11.44 | 19.00 | %25.0 | Tuttu |
| 9 | 202612271815-kv-mechelen-zulte-waregem | 27.12 11.44 | 21.15 | %23.6 | Tutmadı |
| 10 | 202612271800-hapoel-tel-aviv-maccabi-tel-aviv | 27.12 11.44 | 21.00 | %21.5 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 5 | 2/4 · 2/4 | 0.2900 · 0.2954 |
| 12 | 2.5 Üst | 3 | 15 | 6/12 · 6/12 | 0.2697 · 0.2739 |
| 12 | 2.5 Üst | 5 | 15 | 5/10 · 6/10 | 0.2741 · 0.2380 |
| 12 | 2.5 Üst | 10 | 30 | 9/19 · 10/20 | 0.2623 · 0.2553 |
| 12 | 2.5 Üst & KG Var | 1 | 5 | 1/4 · 0/4 | 0.2612 · 0.2724 |
| 12 | 2.5 Üst & KG Var | 3 | 15 | 5/12 · 5/12 | 0.2451 · 0.2456 |
| 12 | 2.5 Üst & KG Var | 5 | 15 | 4/9 · 4/9 | 0.2509 · 0.2487 |
| 12 | 2.5 Üst & KG Var | 10 | 30 | 8/19 · 7/19 | 0.2450 · 0.2359 |
| 12 | KG Var | 1 | 5 | 1/4 · 1/4 | 0.3240 · 0.3306 |
| 12 | KG Var | 3 | 15 | 4/11 · 4/11 | 0.3010 · 0.2933 |
| 12 | KG Var | 5 | 15 | 4/9 · 3/9 | 0.2919 · 0.3117 |
| 12 | KG Var | 10 | 30 | 10/19 · 10/19 | 0.2601 · 0.2600 |
| 18 | 2.5 Üst | 1 | 5 | 1/5 · 1/5 | 0.3565 · 0.3627 |
| 18 | 2.5 Üst | 3 | 12 | 5/12 · 5/12 | 0.2834 · 0.2860 |
| 18 | 2.5 Üst | 5 | 10 | 5/10 · 5/10 | 0.2707 · 0.2748 |
| 18 | 2.5 Üst & KG Var | 1 | 5 | 0/5 · 0/5 | 0.2482 · 0.2550 |
| 18 | 2.5 Üst & KG Var | 3 | 12 | 3/12 · 3/12 | 0.2397 · 0.2435 |
| 18 | 2.5 Üst & KG Var | 5 | 10 | 3/10 · 3/10 | 0.2418 · 0.2462 |
| 18 | KG Var | 1 | 5 | 2/5 · 1/5 | 0.2718 · 0.3351 |
| 18 | KG Var | 3 | 12 | 5/12 · 5/12 | 0.2775 · 0.2809 |
| 18 | KG Var | 5 | 10 | 4/10 · 4/10 | 0.2769 · 0.2823 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 4 | 0 | 1 | 4 |
| 12 | Gol uzmanı v1 (gölge) | 4 | 0 | 1 | 4 |
| 18 | Kapanış | 3 | 1 | 2 | 4 |
| 18 | Gol uzmanı v1 (gölge) | 3 | 1 | 2 | 4 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 3 | 0 | 5/10 | 11 | 4/7 |
| 12 | 2.5 Üst & KG Var | 48.43% | 3 | 0 | 4/9 | 14 | 4/8 |
| 12 | KG Var | 59.40% | 3 | 0 | 4/9 | 11 | 2/6 |
| 18 | 2.5 Üst | 61.68% | 2 | 1 | 5/10 | 4 | 2/4 |
| 18 | 2.5 Üst & KG Var | 48.43% | 2 | 0 | 3/10 | 4 | 1/4 |
| 18 | KG Var | 59.40% | 2 | 0 | 4/10 | 4 | 2/4 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 1/3 | 4 | 0 | 2 / 2 | 0 / 0 |
| 12 | İlk 3 | 4/5 | 12 | 0 | 5 / 5 | 0 / 0 |
| 12 | İlk 5 | 1/3 | 5 | 0 | 2 / 2 | 0 / 0 |
| 18 | Eleme | 2/2 | 4 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 4/4 | 12 | 0 | 3 / 3 | 0 / 0 |
| 18 | İlk 5 | 2/2 | 10 | 1 | 3 / 3 | 0 / 0 |
