# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-28

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 16 | 16 | 3 | 10 / 13 | %76.9 | %49.7 – %91.8 | %87.3 | %42.4 | 0.1881 |
| MS 1 | 3 | 16 | 48 | 3 | 38 / 45 | %84.4 | %71.2 – %92.3 | %83.0 | %42.4 | 0.1264 |
| MS 1 | 5 | 16 | 80 | 4 | 59 / 76 | %77.6 | %67.1 – %85.5 | %79.1 | %42.4 | 0.1618 |
| MS 1 | 10 | 16 | 160 | 13 | 101 / 147 | %68.7 | %60.8 – %75.6 | %72.4 | %42.4 | 0.1802 |
| MS X | 1 | 16 | 16 | 3 | 6 / 13 | %46.2 | %23.2 – %70.9 | %34.9 | %24.7 | 0.2612 |
| MS X | 3 | 16 | 48 | 4 | 18 / 44 | %40.9 | %27.7 – %55.6 | %33.7 | %24.7 | 0.2471 |
| MS X | 5 | 16 | 80 | 7 | 26 / 73 | %35.6 | %25.6 – %47.1 | %33.0 | %24.7 | 0.2287 |
| MS X | 10 | 16 | 160 | 15 | 50 / 145 | %34.5 | %27.2 – %42.5 | %31.2 | %24.7 | 0.2252 |
| MS 2 | 1 | 16 | 16 | 2 | 13 / 14 | %92.9 | %68.5 – %98.7 | %85.6 | %32.9 | 0.0561 |
| MS 2 | 3 | 16 | 48 | 5 | 36 / 43 | %83.7 | %70.0 – %91.9 | %78.6 | %32.9 | 0.1281 |
| MS 2 | 5 | 16 | 80 | 5 | 57 / 75 | %76.0 | %65.2 – %84.2 | %72.9 | %32.9 | 0.1634 |
| MS 2 | 10 | 16 | 160 | 12 | 91 / 148 | %61.5 | %53.5 – %68.9 | %63.7 | %32.9 | 0.1999 |
| 2.5 Üst | 1 | 16 | 16 | 0 | 11 / 16 | %68.8 | %44.4 – %85.8 | %77.8 | %54.2 | 0.2190 |
| 2.5 Üst | 3 | 16 | 48 | 0 | 34 / 48 | %70.8 | %56.8 – %81.8 | %73.8 | %54.2 | 0.2113 |
| 2.5 Üst | 5 | 16 | 80 | 0 | 55 / 80 | %68.8 | %57.9 – %77.8 | %71.1 | %54.2 | 0.2139 |
| 2.5 Üst | 10 | 15 | 150 | 6 | 93 / 144 | %64.6 | %56.5 – %71.9 | %68.4 | %54.3 | 0.2209 |
| KG Var | 1 | 16 | 16 | 0 | 10 / 16 | %62.5 | %38.6 – %81.5 | %66.6 | %55.3 | 0.2583 |
| KG Var | 3 | 16 | 48 | 2 | 28 / 46 | %60.9 | %46.5 – %73.6 | %64.9 | %55.3 | 0.2465 |
| KG Var | 5 | 16 | 80 | 2 | 49 / 78 | %62.8 | %51.7 – %72.7 | %63.9 | %55.3 | 0.2389 |
| KG Var | 10 | 15 | 150 | 10 | 82 / 140 | %58.6 | %50.3 – %66.4 | %62.5 | %55.4 | 0.2448 |
| 2.5 Üst & KG Var | 1 | 16 | 16 | 0 | 11 / 16 | %68.8 | %44.4 – %85.8 | %57.5 | %43.0 | 0.2576 |
| 2.5 Üst & KG Var | 3 | 16 | 48 | 1 | 29 / 47 | %61.7 | %47.4 – %74.2 | %55.9 | %43.0 | 0.2543 |
| 2.5 Üst & KG Var | 5 | 16 | 80 | 2 | 45 / 78 | %57.7 | %46.6 – %68.0 | %54.4 | %43.0 | 0.2444 |
| 2.5 Üst & KG Var | 10 | 15 | 150 | 8 | 75 / 142 | %52.8 | %44.6 – %60.8 | %52.6 | %43.0 | 0.2530 |
| MS 1 & 2.5 Üst | 1 | 16 | 16 | 0 | 11 / 16 | %68.8 | %44.4 – %85.8 | %67.9 | %26.8 | 0.2207 |
| MS 1 & 2.5 Üst | 3 | 16 | 48 | 1 | 26 / 47 | %55.3 | %41.2 – %68.6 | %59.7 | %26.8 | 0.2374 |
| MS 1 & 2.5 Üst | 5 | 16 | 80 | 2 | 38 / 78 | %48.7 | %37.9 – %59.6 | %55.0 | %26.8 | 0.2279 |
| MS 1 & 2.5 Üst | 10 | 15 | 150 | 6 | 60 / 144 | %41.7 | %33.9 – %49.8 | %49.4 | %26.9 | 0.2194 |
| MS X & 2.5 Üst | 1 | 16 | 16 | 0 | 2 / 16 | %12.5 | %3.5 – %36.0 | %10.2 | %7.7 | 0.1101 |
| MS X & 2.5 Üst | 3 | 16 | 48 | 2 | 3 / 46 | %6.5 | %2.2 – %17.5 | %9.7 | %7.7 | 0.0620 |
| MS X & 2.5 Üst | 5 | 16 | 80 | 2 | 9 / 78 | %11.5 | %6.2 – %20.5 | %9.4 | %7.7 | 0.1012 |
| MS X & 2.5 Üst | 10 | 15 | 150 | 9 | 14 / 141 | %9.9 | %6.0 – %16.0 | %8.9 | %7.6 | 0.0895 |
| MS 2 & 2.5 Üst | 1 | 16 | 16 | 0 | 11 / 16 | %68.8 | %44.4 – %85.8 | %58.6 | %19.8 | 0.1834 |
| MS 2 & 2.5 Üst | 3 | 16 | 48 | 0 | 27 / 48 | %56.2 | %42.3 – %69.3 | %50.9 | %19.8 | 0.2310 |
| MS 2 & 2.5 Üst | 5 | 16 | 80 | 0 | 39 / 80 | %48.8 | %38.1 – %59.5 | %46.3 | %19.8 | 0.2232 |
| MS 2 & 2.5 Üst | 10 | 15 | 150 | 4 | 56 / 146 | %38.4 | %30.9 – %46.4 | %40.5 | %19.8 | 0.2104 |
| İY 1 | 1 | 16 | 16 | 3 | 9 / 13 | %69.2 | %42.4 – %87.3 | %68.9 | %33.5 | 0.2220 |
| İY 1 | 3 | 16 | 48 | 3 | 31 / 45 | %68.9 | %54.3 – %80.5 | %63.6 | %33.5 | 0.2243 |
| İY 1 | 5 | 16 | 80 | 6 | 49 / 74 | %66.2 | %54.9 – %76.0 | %60.3 | %33.5 | 0.2222 |
| İY 1 | 10 | 16 | 160 | 14 | 79 / 146 | %54.1 | %46.0 – %62.0 | %54.7 | %33.5 | 0.2256 |
| İY X | 1 | 16 | 16 | 0 | 10 / 16 | %62.5 | %38.6 – %81.5 | %50.3 | %38.1 | 0.2358 |
| İY X | 3 | 16 | 48 | 5 | 27 / 43 | %62.8 | %47.9 – %75.6 | %49.2 | %38.1 | 0.2458 |
| İY X | 5 | 16 | 80 | 10 | 42 / 70 | %60.0 | %48.3 – %70.7 | %48.3 | %38.1 | 0.2446 |
| İY X | 10 | 16 | 160 | 21 | 71 / 139 | %51.1 | %42.9 – %59.2 | %46.6 | %38.1 | 0.2442 |
| İY 2 | 1 | 16 | 16 | 2 | 9 / 14 | %64.3 | %38.8 – %83.7 | %66.1 | %28.4 | 0.2034 |
| İY 2 | 3 | 16 | 48 | 4 | 28 / 44 | %63.6 | %48.9 – %76.2 | %58.6 | %28.4 | 0.2172 |
| İY 2 | 5 | 16 | 80 | 5 | 42 / 75 | %56.0 | %44.7 – %66.7 | %53.8 | %28.4 | 0.2205 |
| İY 2 | 10 | 16 | 160 | 13 | 72 / 147 | %49.0 | %41.0 – %57.0 | %47.0 | %28.4 | 0.2241 |
| İY 1.5 Üst | 1 | 16 | 16 | 0 | 8 / 16 | %50.0 | %28.0 – %72.0 | %55.3 | %37.2 | 0.2723 |
| İY 1.5 Üst | 3 | 16 | 48 | 1 | 22 / 47 | %46.8 | %33.3 – %60.8 | %51.5 | %37.2 | 0.2541 |
| İY 1.5 Üst | 5 | 16 | 80 | 2 | 33 / 78 | %42.3 | %32.0 – %53.4 | %49.1 | %37.2 | 0.2500 |
| İY 1.5 Üst | 10 | 15 | 150 | 8 | 59 / 142 | %41.5 | %33.8 – %49.8 | %46.8 | %37.1 | 0.2469 |
| İY KG Var | 1 | 16 | 16 | 2 | 4 / 14 | %28.6 | %11.7 – %54.6 | %28.3 | %21.6 | 0.2238 |
| İY KG Var | 3 | 16 | 48 | 4 | 13 / 44 | %29.5 | %18.2 – %44.2 | %27.3 | %21.6 | 0.2217 |
| İY KG Var | 5 | 16 | 80 | 5 | 20 / 75 | %26.7 | %18.0 – %37.6 | %26.5 | %21.6 | 0.1991 |
| İY KG Var | 10 | 15 | 150 | 13 | 35 / 137 | %25.5 | %19.0 – %33.4 | %25.5 | %21.6 | 0.1940 |
| İki Yarıda KG Var | 1 | 16 | 16 | 2 | 1 / 14 | %7.1 | %1.3 – %31.5 | %11.0 | %5.8 | 0.0730 |
| İki Yarıda KG Var | 3 | 16 | 48 | 4 | 3 / 44 | %6.8 | %2.3 – %18.2 | %10.2 | %5.8 | 0.0673 |
| İki Yarıda KG Var | 5 | 16 | 80 | 5 | 7 / 75 | %9.3 | %4.6 – %18.0 | %9.7 | %5.8 | 0.0862 |
| İki Yarıda KG Var | 10 | 15 | 150 | 13 | 10 / 137 | %7.3 | %4.0 – %12.9 | %9.0 | %5.7 | 0.0691 |
| 5.5 Üst | 1 | 16 | 16 | 0 | 2 / 16 | %12.5 | %3.5 – %36.0 | %22.9 | %7.7 | 0.1221 |
| 5.5 Üst | 3 | 16 | 48 | 0 | 11 / 48 | %22.9 | %13.3 – %36.5 | %19.2 | %7.7 | 0.1786 |
| 5.5 Üst | 5 | 16 | 80 | 0 | 12 / 80 | %15.0 | %8.8 – %24.4 | %17.1 | %7.7 | 0.1241 |
| 5.5 Üst | 10 | 15 | 150 | 6 | 20 / 144 | %13.9 | %9.2 – %20.5 | %14.9 | %7.7 | 0.1154 |
| İY 1 & İY 1.5 Üst | 1 | 9 | 9 | 0 | 3 / 9 | %33.3 | %12.1 – %64.6 | %37.8 | %13.7 | 0.2097 |
| İY 1 & İY 1.5 Üst | 3 | 9 | 27 | 1 | 6 / 26 | %23.1 | %11.0 – %42.1 | %31.3 | %13.7 | 0.1653 |
| İY 1 & İY 1.5 Üst | 5 | 9 | 45 | 1 | 6 / 44 | %13.6 | %6.4 – %26.7 | %27.6 | %13.7 | 0.1206 |
| İY 1 & İY 1.5 Üst | 10 | 8 | 80 | 6 | 12 / 74 | %16.2 | %9.5 – %26.2 | %24.7 | %13.6 | 0.1385 |
| İY X & İY 1.5 Üst | 1 | 9 | 9 | 0 | 1 / 9 | %11.1 | %2.0 – %43.5 | %14.2 | %11.1 | 0.1015 |
| İY X & İY 1.5 Üst | 3 | 9 | 27 | 1 | 3 / 26 | %11.5 | %4.0 – %29.0 | %13.7 | %11.1 | 0.1028 |
| İY X & İY 1.5 Üst | 5 | 9 | 45 | 1 | 7 / 44 | %15.9 | %7.9 – %29.4 | %13.4 | %11.1 | 0.1351 |
| İY X & İY 1.5 Üst | 10 | 8 | 80 | 5 | 8 / 75 | %10.7 | %5.5 – %19.7 | %13.2 | %11.0 | 0.0967 |
| İY 2 & İY 1.5 Üst | 1 | 9 | 9 | 0 | 3 / 9 | %33.3 | %12.1 – %64.6 | %28.6 | %10.2 | 0.2241 |
| İY 2 & İY 1.5 Üst | 3 | 9 | 27 | 0 | 6 / 27 | %22.2 | %10.6 – %40.8 | %23.6 | %10.2 | 0.1569 |
| İY 2 & İY 1.5 Üst | 5 | 9 | 45 | 0 | 10 / 45 | %22.2 | %12.5 – %36.3 | %20.9 | %10.2 | 0.1567 |
| İY 2 & İY 1.5 Üst | 10 | 8 | 80 | 3 | 16 / 77 | %20.8 | %13.2 – %31.1 | %18.5 | %10.4 | 0.1554 |
| İY/MS 1/1 | 1 | 16 | 16 | 3 | 9 / 13 | %69.2 | %42.4 – %87.3 | %66.3 | %24.7 | 0.2251 |
| İY/MS 1/1 | 3 | 16 | 48 | 3 | 30 / 45 | %66.7 | %52.1 – %78.6 | %60.5 | %24.7 | 0.2315 |
| İY/MS 1/1 | 5 | 16 | 80 | 4 | 45 / 76 | %59.2 | %48.0 – %69.6 | %56.3 | %24.7 | 0.2322 |
| İY/MS 1/1 | 10 | 16 | 160 | 14 | 69 / 146 | %47.3 | %39.3 – %55.3 | %50.1 | %24.7 | 0.2214 |
| İY/MS 1/0 | 1 | 16 | 16 | 2 | 2 / 14 | %14.3 | %4.0 – %39.9 | %6.3 | %5.7 | 0.1286 |
| İY/MS 1/0 | 3 | 16 | 48 | 5 | 2 / 43 | %4.7 | %1.3 – %15.5 | %6.3 | %5.7 | 0.0445 |
| İY/MS 1/0 | 5 | 16 | 80 | 7 | 2 / 73 | %2.7 | %0.8 – %9.5 | %6.2 | %5.7 | 0.0278 |
| İY/MS 1/0 | 10 | 16 | 160 | 17 | 8 / 143 | %5.6 | %2.9 – %10.7 | %6.1 | %5.7 | 0.0528 |
| İY/MS 1/2 | 1 | 16 | 16 | 2 | 3 / 14 | %21.4 | %7.6 – %47.6 | %4.5 | %3.1 | 0.1976 |
| İY/MS 1/2 | 3 | 16 | 48 | 5 | 3 / 43 | %7.0 | %2.4 – %18.6 | %4.3 | %3.1 | 0.0655 |
| İY/MS 1/2 | 5 | 16 | 80 | 7 | 5 / 73 | %6.8 | %3.0 – %15.1 | %4.2 | %3.1 | 0.0643 |
| İY/MS 1/2 | 10 | 16 | 160 | 13 | 5 / 147 | %3.4 | %1.5 – %7.7 | %3.9 | %3.1 | 0.0326 |
| İY/MS 0/1 | 1 | 16 | 16 | 2 | 0 / 14 | %0.0 | %0.0 – %21.5 | %21.8 | %15.3 | 0.0477 |
| İY/MS 0/1 | 3 | 16 | 48 | 3 | 7 / 45 | %15.6 | %7.7 – %28.8 | %21.0 | %15.3 | 0.1349 |
| İY/MS 0/1 | 5 | 16 | 80 | 7 | 15 / 73 | %20.5 | %12.9 – %31.2 | %20.5 | %15.3 | 0.1645 |
| İY/MS 0/1 | 10 | 16 | 160 | 14 | 27 / 146 | %18.5 | %13.0 – %25.6 | %19.5 | %15.3 | 0.1505 |
| İY/MS 0/0 | 1 | 16 | 16 | 0 | 5 / 16 | %31.2 | %14.2 – %55.6 | %23.5 | %13.0 | 0.2160 |
| İY/MS 0/0 | 3 | 16 | 48 | 6 | 11 / 42 | %26.2 | %15.3 – %41.1 | %22.5 | %13.0 | 0.1923 |
| İY/MS 0/0 | 5 | 16 | 80 | 10 | 18 / 70 | %25.7 | %16.9 – %37.0 | %21.7 | %13.0 | 0.1907 |
| İY/MS 0/0 | 10 | 16 | 160 | 20 | 33 / 140 | %23.6 | %17.3 – %31.2 | %20.0 | %13.0 | 0.1793 |
| İY/MS 0/2 | 1 | 16 | 16 | 1 | 1 / 15 | %6.7 | %1.2 – %29.8 | %22.3 | %9.8 | 0.0863 |
| İY/MS 0/2 | 3 | 16 | 48 | 6 | 9 / 42 | %21.4 | %11.7 – %35.9 | %21.2 | %9.8 | 0.1697 |
| İY/MS 0/2 | 5 | 16 | 80 | 7 | 16 / 73 | %21.9 | %14.0 – %32.7 | %20.5 | %9.8 | 0.1734 |
| İY/MS 0/2 | 10 | 16 | 160 | 15 | 31 / 145 | %21.4 | %15.5 – %28.7 | %19.2 | %9.8 | 0.1694 |
| İY/MS 2/1 | 1 | 16 | 16 | 2 | 0 / 14 | %0.0 | %0.0 – %21.5 | %4.5 | %2.5 | 0.0020 |
| İY/MS 2/1 | 3 | 16 | 48 | 9 | 1 / 39 | %2.6 | %0.5 – %13.2 | %4.4 | %2.5 | 0.0253 |
| İY/MS 2/1 | 5 | 16 | 80 | 11 | 1 / 69 | %1.4 | %0.3 – %7.8 | %4.2 | %2.5 | 0.0150 |
| İY/MS 2/1 | 10 | 16 | 160 | 17 | 6 / 143 | %4.2 | %1.9 – %8.9 | %4.0 | %2.5 | 0.0402 |
| İY/MS 2/0 | 1 | 16 | 16 | 2 | 1 / 14 | %7.1 | %1.3 – %31.5 | %6.1 | %6.0 | 0.0661 |
| İY/MS 2/0 | 3 | 16 | 48 | 5 | 4 / 43 | %9.3 | %3.7 – %21.6 | %6.0 | %6.0 | 0.0851 |
| İY/MS 2/0 | 5 | 16 | 80 | 6 | 4 / 74 | %5.4 | %2.1 – %13.1 | %6.0 | %6.0 | 0.0509 |
| İY/MS 2/0 | 10 | 16 | 160 | 17 | 9 / 143 | %6.3 | %3.3 – %11.5 | %5.9 | %6.0 | 0.0589 |
| İY/MS 2/2 | 1 | 16 | 16 | 2 | 9 / 14 | %64.3 | %38.8 – %83.7 | %63.4 | %19.9 | 0.1996 |
| İY/MS 2/2 | 3 | 16 | 48 | 4 | 25 / 44 | %56.8 | %42.2 – %70.3 | %54.9 | %19.9 | 0.2247 |
| İY/MS 2/2 | 5 | 16 | 80 | 5 | 37 / 75 | %49.3 | %38.3 – %60.4 | %49.4 | %19.9 | 0.2202 |
| İY/MS 2/2 | 10 | 16 | 160 | 14 | 59 / 146 | %40.4 | %32.8 – %48.5 | %41.4 | %19.9 | 0.2119 |

### 2026-12-28 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %72.1 | Tuttu |
| 2 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %69.3 | Tuttu |
| 3 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %67.5 | Tutmadı |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %59.8 | Tutmadı |
| 5 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %59.8 | Tuttu |
| 6 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %59.5 | Tuttu |
| 7 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %57.0 | Tutmadı |
| 8 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %54.2 | Tutmadı |
| 9 | 202612281500-morecambe-marine | 28.12 10.17 | 18.00 | %52.2 | Tutmadı |
| 10 | 202612281500-hednesford-town-chorley | 28.12 06.00 | 18.00 | %51.2 | Tutmadı |

</details>

<details><summary>MS X • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-el-mokawloon-el-arab-sc-abo-qir-semad-sc | 28.12 10.17 | 18.00 | %36.0 | Tutmadı |
| 2 | 202612281230-ethiopian-medhin-halaba-ketema | 28.12 08.16 | 15.30 | %35.4 | Tutmadı |
| 3 | 202612281500-el-gouna-sc-ghazl-el-mahalla-sc | 28.12 10.17 | 18.00 | %35.3 | Tutmadı |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %32.0 | Tuttu |
| 5 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %29.3 | Tuttu |
| 6 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %29.0 | Tuttu |
| 7 | 202612281450-al-anwar-club-al-raed-buraidah | 28.12 10.17 | 17.50 | %28.8 | Tutmadı |
| 8 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %28.8 | Tuttu |
| 9 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %28.4 | Tutmadı |
| 10 | 202612281500-oxford-city-hereford-united | 28.12 10.17 | 18.00 | %27.6 | Tutmadı |

</details>

<details><summary>MS 2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %78.1 | Tuttu |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %59.2 | Tuttu |
| 3 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %58.2 | Tutmadı |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %57.8 | Tuttu |
| 5 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %55.8 | Tuttu |
| 6 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %51.2 | Tuttu |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %47.3 | Tutmadı |
| 8 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %40.3 | Tuttu |
| 9 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %38.3 | Tutmadı |
| 10 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %38.0 | Tutmadı |

</details>

<details><summary>2.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %74.5 | Tutmadı |
| 2 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %69.5 | Tuttu |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %67.5 | Tuttu |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %67.0 | Tuttu |
| 5 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %63.0 | Tutmadı |
| 6 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %63.0 | Tuttu |
| 7 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %62.0 | Tuttu |
| 8 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %61.5 | Tuttu |
| 9 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %61.0 | Tutmadı |
| 10 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %61.0 | Tutmadı |

</details>

<details><summary>KG Var • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %72.1 | Tutmadı |
| 2 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %64.1 | Tuttu |
| 3 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %63.7 | Tutmadı |
| 4 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %63.5 | Tuttu |
| 5 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %63.0 | Tuttu |
| 6 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %62.4 | Tutmadı |
| 7 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %62.2 | Tuttu |
| 8 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %61.8 | Tutmadı |
| 9 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %61.7 | Tuttu |
| 10 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %60.7 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %64.5 | Tutmadı |
| 2 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %55.0 | Tuttu |
| 3 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %54.3 | Tuttu |
| 4 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %53.4 | Tutmadı |
| 5 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %53.2 | Tuttu |
| 6 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %51.5 | Tutmadı |
| 7 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %51.3 | Tutmadı |
| 8 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %51.2 | Tuttu |
| 9 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %51.1 | Tuttu |
| 10 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %51.0 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %55.2 | Tuttu |
| 2 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %47.1 | Tutmadı |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %44.6 | Tuttu |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %44.6 | Tutmadı |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %41.0 | Tuttu |
| 6 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %38.3 | Tutmadı |
| 7 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %37.8 | Tutmadı |
| 8 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %37.5 | Tutmadı |
| 9 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %33.7 | Tutmadı |
| 10 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %33.3 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %12.2 | Tutmadı |
| 2 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %10.0 | Tutmadı |
| 3 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %9.5 | Tutmadı |
| 4 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %9.3 | Tutmadı |
| 5 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %9.3 | Tuttu |
| 6 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %8.9 | Tutmadı |
| 7 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %8.8 | Tutmadı |
| 8 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %8.7 | Tutmadı |
| 9 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %8.7 | Tutmadı |
| 10 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %8.6 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %41.6 | Tutmadı |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %41.2 | Tuttu |
| 3 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %36.3 | Tutmadı |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %36.3 | Tutmadı |
| 5 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %33.0 | Tuttu |
| 6 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %26.6 | Tutmadı |
| 7 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %25.2 | Tutmadı |
| 8 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %24.0 | Tutmadı |
| 9 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %23.9 | Tutmadı |
| 10 | 202612281500-horsham-fc-tonbridge-angels | 28.12 10.17 | 18.00 | %23.1 | Tutmadı |

</details>

<details><summary>İY 1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %54.2 | Tuttu |
| 2 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %49.8 | Tutmadı |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %49.6 | Tuttu |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %45.6 | Tutmadı |
| 5 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %45.5 | Tutmadı |
| 6 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %44.0 | Tuttu |
| 7 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %42.3 | Tuttu |
| 8 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %41.7 | Tutmadı |
| 9 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %39.4 | Tutmadı |
| 10 | 202612281300-al-arabi-doha-lusail | 28.12 10.17 | 16.00 | %39.3 | Tutmadı |

</details>

<details><summary>İY X • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-ethiopian-medhin-halaba-ketema | 28.12 08.16 | 15.30 | %51.4 | Tutmadı |
| 2 | 202612281500-el-gouna-sc-ghazl-el-mahalla-sc | 28.12 10.17 | 18.00 | %50.9 | Tutmadı |
| 3 | 202612281500-el-mokawloon-el-arab-sc-abo-qir-semad-sc | 28.12 10.17 | 18.00 | %50.5 | Tuttu |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %46.5 | Tuttu |
| 5 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %44.0 | Tuttu |
| 6 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %43.9 | Tutmadı |
| 7 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %43.2 | Tutmadı |
| 8 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %43.0 | Tuttu |
| 9 | 202612281450-al-anwar-club-al-raed-buraidah | 28.12 10.17 | 17.50 | %42.9 | Tutmadı |
| 10 | 202612281500-hednesford-town-chorley | 28.12 06.00 | 18.00 | %42.3 | Tutmadı |

</details>

<details><summary>İY 2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %57.1 | Tuttu |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %43.3 | Tuttu |
| 3 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %43.0 | Tutmadı |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %41.5 | Tutmadı |
| 5 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %40.6 | Tutmadı |
| 6 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %37.5 | Tuttu |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %34.2 | Tuttu |
| 8 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %31.3 | Tutmadı |
| 9 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %30.5 | Tutmadı |
| 10 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %30.3 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %51.9 | Tutmadı |
| 2 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %47.2 | Tutmadı |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %45.4 | Tutmadı |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %45.0 | Tutmadı |
| 5 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %42.4 | Tutmadı |
| 6 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %42.1 | Tuttu |
| 7 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %41.0 | Tutmadı |
| 8 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %41.0 | Tutmadı |
| 9 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %40.8 | Tutmadı |
| 10 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %40.8 | Tutmadı |

</details>

<details><summary>İY KG Var • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %32.9 | Tutmadı |
| 2 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %26.3 | Tutmadı |
| 3 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %25.9 | Tutmadı |
| 4 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %25.9 | Tutmadı |
| 5 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %25.4 | Tutmadı |
| 6 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %24.7 | Tutmadı |
| 7 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %24.7 | Tutmadı |
| 8 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %24.6 | Tuttu |
| 9 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %24.3 | Tutmadı |
| 10 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %24.2 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %14.6 | Tutmadı |
| 2 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %9.6 | Tutmadı |
| 3 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %9.4 | Tutmadı |
| 4 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %9.2 | Tutmadı |
| 5 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %9.2 | Tutmadı |
| 6 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %8.4 | Tutmadı |
| 7 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %8.4 | Tutmadı |
| 8 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %8.4 | Tutmadı |
| 9 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %8.2 | Tutmadı |
| 10 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %8.0 | Tutmadı |

</details>

<details><summary>5.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %18.9 | Tutmadı |
| 2 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %14.6 | Tutmadı |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %13.2 | Tutmadı |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %12.9 | Tutmadı |
| 5 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %10.5 | Tutmadı |
| 6 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %10.2 | Tutmadı |
| 7 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %10.0 | Tutmadı |
| 8 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %9.7 | Tutmadı |
| 9 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %9.5 | Tutmadı |
| 10 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %9.4 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %30.2 | Tutmadı |
| 2 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %24.7 | Tutmadı |
| 3 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %23.7 | Tutmadı |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %23.7 | Tutmadı |
| 5 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %21.9 | Tutmadı |
| 6 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %21.5 | Tutmadı |
| 7 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %19.8 | Tutmadı |
| 8 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %19.2 | Tuttu |
| 9 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %17.8 | Tutmadı |
| 10 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %17.4 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %15.8 | Tutmadı |
| 2 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %13.9 | Tutmadı |
| 3 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %13.9 | Tutmadı |
| 4 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %13.6 | Tutmadı |
| 5 | 202612281500-torquay-united-salisbury-fc | 28.12 10.17 | 18.00 | %13.5 | Tuttu |
| 6 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %13.4 | Tutmadı |
| 7 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %13.4 | Tutmadı |
| 8 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %13.4 | Tutmadı |
| 9 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %13.3 | Tutmadı |
| 10 | 202612281500-horsham-fc-tonbridge-angels | 28.12 10.17 | 18.00 | %13.1 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 31 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %21.3 | Tutmadı |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %20.6 | Tutmadı |
| 3 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %18.1 | Tutmadı |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %17.9 | Tutmadı |
| 5 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %16.0 | Tuttu |
| 6 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %14.2 | Tutmadı |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %12.7 | Tutmadı |
| 8 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %12.5 | Tutmadı |
| 9 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %12.4 | Tutmadı |
| 10 | 202612281500-braintree-town-fc-folkestone-invicta | 28.12 10.17 | 18.00 | %11.8 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %48.9 | Tuttu |
| 2 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %44.9 | Tuttu |
| 3 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %44.1 | Tutmadı |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %38.4 | Tutmadı |
| 5 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %38.2 | Tutmadı |
| 6 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %37.7 | Tuttu |
| 7 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %35.5 | Tutmadı |
| 8 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %34.0 | Tutmadı |
| 9 | 202612281500-morecambe-marine | 28.12 10.17 | 18.00 | %31.9 | Tutmadı |
| 10 | 202612281300-al-arabi-doha-lusail | 28.12 10.17 | 16.00 | %31.5 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %6.2 | Tutmadı |
| 2 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %6.2 | Tutmadı |
| 3 | 202612281500-scarborough-athletic-worksop-town | 28.12 10.17 | 18.00 | %6.2 | Tutmadı |
| 4 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %6.1 | Tutmadı |
| 5 | 202612281500-hampton-richmond-borough-hemel-hempstead-town | 28.12 10.17 | 18.00 | %6.1 | Tutmadı |
| 6 | 202612281500-tamworth-fc-kidderminster-harriers-fc | 28.12 10.17 | 18.00 | %6.1 | Tutmadı |
| 7 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %6.1 | Tutmadı |
| 8 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %6.1 | Tuttu |
| 9 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %6.1 | Tutmadı |
| 10 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %6.1 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %4.2 | Tutmadı |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %4.1 | Tutmadı |
| 3 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %3.9 | Tutmadı |
| 4 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %3.7 | Tutmadı |
| 5 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %3.6 | Tutmadı |
| 6 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %3.5 | Tutmadı |
| 7 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %3.3 | Tutmadı |
| 8 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %3.2 | Tutmadı |
| 9 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %3.1 | Tutmadı |
| 10 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %3.1 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %21.2 | Tutmadı |
| 2 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %19.3 | Tutmadı |
| 3 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %18.7 | Tutmadı |
| 4 | 202612281200-borneo-samarinda-madura-united | 28.12 05.01 | 15.00 | %18.7 | Tutmadı |
| 5 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %17.8 | Tutmadı |
| 6 | 202612281500-hednesford-town-chorley | 28.12 06.00 | 18.00 | %17.3 | Tutmadı |
| 7 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %17.0 | Tutmadı |
| 8 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %16.9 | Tutmadı |
| 9 | 202612281500-morecambe-marine | 28.12 10.17 | 18.00 | %16.8 | Tutmadı |
| 10 | 202612281230-ethiopian-medhin-halaba-ketema | 28.12 08.16 | 15.30 | %16.7 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-ethiopian-medhin-halaba-ketema | 28.12 08.16 | 15.30 | %24.8 | Tutmadı |
| 2 | 202612281500-el-mokawloon-el-arab-sc-abo-qir-semad-sc | 28.12 10.17 | 18.00 | %24.6 | Tutmadı |
| 3 | 202612281500-el-gouna-sc-ghazl-el-mahalla-sc | 28.12 10.17 | 18.00 | %24.1 | Tutmadı |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %20.2 | Tuttu |
| 5 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %17.6 | Tuttu |
| 6 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %17.4 | Tutmadı |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %17.3 | Tutmadı |
| 8 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %17.1 | Tuttu |
| 9 | 202612281450-al-anwar-club-al-raed-buraidah | 28.12 10.17 | 17.50 | %17.0 | Tutmadı |
| 10 | 202612281500-hednesford-town-chorley | 28.12 06.00 | 18.00 | %16.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %21.0 | Tutmadı |
| 2 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %19.1 | Tuttu |
| 3 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %18.5 | Tutmadı |
| 4 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %18.3 | Tuttu |
| 5 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %17.8 | Tutmadı |
| 6 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %17.4 | Tutmadı |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %17.2 | Tutmadı |
| 8 | 202612281500-el-gouna-sc-ghazl-el-mahalla-sc | 28.12 10.17 | 18.00 | %15.2 | Tutmadı |
| 9 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %14.3 | Tuttu |
| 10 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %13.4 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-afc-fylde-gateshead-fc | 28.12 10.17 | 18.00 | %4.5 | Tutmadı |
| 2 | 202612281500-worthing-fc-aldershot-town-fc | 28.12 10.17 | 18.00 | %4.4 | Tuttu |
| 3 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %4.4 | Tutmadı |
| 4 | 202612281500-fc-halifax-town-scunthorpe-united-fc | 28.12 10.17 | 18.00 | %4.4 | Tutmadı |
| 5 | 202612281500-carlisle-united-fc-hartlepool-united-fc | 28.12 10.17 | 18.00 | %4.0 | Tutmadı |
| 6 | 202612281500-maidenhead-united-fc-walton-and-hersham-fc | 28.12 10.17 | 18.00 | %3.9 | Tutmadı |
| 7 | 202612281300-al-arabi-doha-lusail | 28.12 10.17 | 16.00 | %3.8 | Tutmadı |
| 8 | 202612281500-afc-totton-farnborough-fc | 28.12 10.17 | 18.00 | %3.7 | Tutmadı |
| 9 | 202612281500-chesham-united-slough-town | 28.12 10.17 | 18.00 | %3.7 | Tutmadı |
| 10 | 202612281500-buxton-radcliffe-football-club | 28.12 10.17 | 18.00 | %3.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281500-woking-fc-yeovil-town-fc | 28.12 10.17 | 18.00 | %6.0 | Tutmadı |
| 2 | 202612281500-farnham-town-dorking-wanderers | 28.12 10.17 | 18.00 | %6.0 | Tutmadı |
| 3 | 202612281500-scarborough-athletic-worksop-town | 28.12 10.17 | 18.00 | %5.9 | Tutmadı |
| 4 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %5.9 | Tutmadı |
| 5 | 202612281500-hampton-richmond-borough-hemel-hempstead-town | 28.12 10.17 | 18.00 | %5.9 | Tutmadı |
| 6 | 202612281500-tamworth-fc-kidderminster-harriers-fc | 28.12 10.17 | 18.00 | %5.9 | Tutmadı |
| 7 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %5.9 | Tutmadı |
| 8 | 202612281230-al-tai-fc-al-jeel | 28.12 08.16 | 15.30 | %5.9 | Tutmadı |
| 9 | 202612281500-billericay-town-chelmsford-city | 28.12 10.17 | 18.00 | %5.8 | Tutmadı |
| 10 | 202612281500-dagenham-and-redbridge-fc-maidstone-united-fc | 28.12 10.17 | 18.00 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281230-al-jandal-al-ula-fc | 28.12 05.01 | 15.30 | %53.3 | Tuttu |
| 2 | 202612281500-hornchurch-fc-boreham-wood-fc | 28.12 10.17 | 18.00 | %36.6 | Tuttu |
| 3 | 202612281500-dover-athletic-fc-ebbsfleet-united-fc | 28.12 10.17 | 18.00 | %36.2 | Tutmadı |
| 4 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %35.1 | Tutmadı |
| 5 | 202612281500-southport-chester-fc | 28.12 10.17 | 18.00 | %33.8 | Tutmadı |
| 6 | 202612281500-sutton-united-fc-southend-united-fc | 28.12 10.17 | 18.00 | %30.2 | Tuttu |
| 7 | 202612281500-weston-super-mare-truro-city | 28.12 10.17 | 18.00 | %27.1 | Tutmadı |
| 8 | 202612281500-bedford-town-king-s-lynn-town | 28.12 10.17 | 18.00 | %23.0 | Tutmadı |
| 9 | 202612281500-altrincham-fc-barrow-afc | 28.12 10.17 | 18.00 | %21.8 | Tutmadı |
| 10 | 202612281500-spennymoor-town-hebburn-town | 28.12 06.00 | 18.00 | %21.6 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-28

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 17 | 17 | 0 | 15 / 17 | %88.2 | %65.7 – %96.7 | %84.5 | %42.2 | 0.0763 |
| MS 1 | 3 | 17 | 51 | 1 | 43 / 50 | %86.0 | %73.8 – %93.0 | %80.2 | %42.2 | 0.1179 |
| MS 1 | 5 | 17 | 85 | 1 | 63 / 84 | %75.0 | %64.8 – %83.0 | %74.0 | %42.2 | 0.1519 |
| MS 1 | 10 | 15 | 150 | 4 | 103 / 146 | %70.5 | %62.7 – %77.3 | %68.6 | %42.4 | 0.1704 |
| MS X | 1 | 17 | 17 | 2 | 8 / 15 | %53.3 | %30.1 – %75.2 | %33.4 | %25.4 | 0.2929 |
| MS X | 3 | 17 | 51 | 5 | 21 / 46 | %45.7 | %32.2 – %59.8 | %31.6 | %25.4 | 0.2671 |
| MS X | 5 | 17 | 85 | 8 | 33 / 77 | %42.9 | %32.4 – %54.0 | %30.1 | %25.4 | 0.2582 |
| MS X | 10 | 15 | 150 | 9 | 52 / 141 | %36.9 | %29.4 – %45.1 | %29.0 | %25.1 | 0.2358 |
| MS 2 | 1 | 17 | 17 | 1 | 15 / 16 | %93.8 | %71.7 – %98.9 | %81.5 | %32.4 | 0.0664 |
| MS 2 | 3 | 17 | 51 | 2 | 37 / 49 | %75.5 | %61.9 – %85.4 | %73.2 | %32.4 | 0.1369 |
| MS 2 | 5 | 17 | 85 | 5 | 53 / 80 | %66.2 | %55.4 – %75.7 | %66.3 | %32.4 | 0.1581 |
| MS 2 | 10 | 15 | 150 | 6 | 80 / 144 | %55.6 | %47.4 – %63.4 | %60.0 | %32.4 | 0.2013 |
| 2.5 Üst | 1 | 17 | 17 | 0 | 13 / 17 | %76.5 | %52.7 – %90.4 | %77.2 | %54.4 | 0.1866 |
| 2.5 Üst | 3 | 17 | 51 | 2 | 34 / 49 | %69.4 | %55.5 – %80.5 | %72.3 | %54.4 | 0.2084 |
| 2.5 Üst | 5 | 16 | 80 | 2 | 50 / 78 | %64.1 | %53.0 – %73.9 | %70.3 | %54.4 | 0.2213 |
| 2.5 Üst | 10 | 14 | 140 | 5 | 87 / 135 | %64.4 | %56.1 – %72.0 | %68.3 | %54.2 | 0.2246 |
| KG Var | 1 | 17 | 17 | 2 | 7 / 15 | %46.7 | %24.8 – %69.9 | %66.6 | %53.8 | 0.2875 |
| KG Var | 3 | 17 | 51 | 5 | 28 / 46 | %60.9 | %46.5 – %73.6 | %64.2 | %53.8 | 0.2326 |
| KG Var | 5 | 16 | 80 | 4 | 40 / 76 | %52.6 | %41.6 – %63.5 | %63.0 | %53.9 | 0.2573 |
| KG Var | 10 | 14 | 140 | 7 | 83 / 133 | %62.4 | %53.9 – %70.2 | %61.9 | %53.8 | 0.2390 |
| 2.5 Üst & KG Var | 1 | 17 | 17 | 2 | 8 / 15 | %53.3 | %30.1 – %75.2 | %57.6 | %40.4 | 0.2527 |
| 2.5 Üst & KG Var | 3 | 17 | 51 | 4 | 24 / 47 | %51.1 | %37.2 – %64.7 | %55.0 | %40.4 | 0.2556 |
| 2.5 Üst & KG Var | 5 | 16 | 80 | 4 | 35 / 76 | %46.1 | %35.3 – %57.2 | %53.7 | %40.3 | 0.2537 |
| 2.5 Üst & KG Var | 10 | 14 | 140 | 6 | 66 / 134 | %49.3 | %40.9 – %57.6 | %52.5 | %40.2 | 0.2553 |
| MS 1 & 2.5 Üst | 1 | 17 | 17 | 0 | 11 / 17 | %64.7 | %41.3 – %82.7 | %61.9 | %24.8 | 0.2181 |
| MS 1 & 2.5 Üst | 3 | 17 | 51 | 1 | 25 / 50 | %50.0 | %36.6 – %63.4 | %54.2 | %24.8 | 0.2175 |
| MS 1 & 2.5 Üst | 5 | 16 | 80 | 1 | 37 / 79 | %46.8 | %36.2 – %57.7 | %50.6 | %24.9 | 0.2164 |
| MS 1 & 2.5 Üst | 10 | 14 | 140 | 5 | 57 / 135 | %42.2 | %34.2 – %50.7 | %46.2 | %24.9 | 0.2133 |
| MS X & 2.5 Üst | 1 | 17 | 17 | 2 | 4 / 15 | %26.7 | %10.9 – %52.0 | %10.2 | %7.7 | 0.2200 |
| MS X & 2.5 Üst | 3 | 17 | 51 | 5 | 6 / 46 | %13.0 | %6.1 – %25.7 | %9.5 | %7.7 | 0.1129 |
| MS X & 2.5 Üst | 5 | 16 | 80 | 4 | 11 / 76 | %14.5 | %8.3 – %24.1 | %9.1 | %7.7 | 0.1249 |
| MS X & 2.5 Üst | 10 | 14 | 140 | 8 | 15 / 132 | %11.4 | %7.0 – %17.9 | %8.6 | %7.7 | 0.0995 |
| MS 2 & 2.5 Üst | 1 | 17 | 17 | 0 | 13 / 17 | %76.5 | %52.7 – %90.4 | %57.7 | %21.9 | 0.1999 |
| MS 2 & 2.5 Üst | 3 | 17 | 51 | 1 | 27 / 50 | %54.0 | %40.4 – %67.0 | %48.1 | %21.9 | 0.1942 |
| MS 2 & 2.5 Üst | 5 | 16 | 80 | 1 | 40 / 79 | %50.6 | %39.8 – %61.4 | %43.4 | %21.8 | 0.2013 |
| MS 2 & 2.5 Üst | 10 | 14 | 140 | 5 | 57 / 135 | %42.2 | %34.2 – %50.7 | %37.8 | %21.7 | 0.1993 |
| İY 1 | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %66.3 | %36.9 | 0.1772 |
| İY 1 | 3 | 17 | 51 | 1 | 33 / 50 | %66.0 | %52.2 – %77.6 | %61.3 | %36.9 | 0.2232 |
| İY 1 | 5 | 17 | 85 | 1 | 51 / 84 | %60.7 | %50.0 – %70.5 | %56.3 | %36.9 | 0.2267 |
| İY 1 | 10 | 15 | 150 | 4 | 81 / 146 | %55.5 | %47.4 – %63.3 | %52.0 | %37.0 | 0.2257 |
| İY X | 1 | 17 | 17 | 2 | 8 / 15 | %53.3 | %30.1 – %75.2 | %49.1 | %35.0 | 0.2372 |
| İY X | 3 | 17 | 51 | 5 | 28 / 46 | %60.9 | %46.5 – %73.6 | %47.3 | %35.0 | 0.2475 |
| İY X | 5 | 17 | 85 | 11 | 40 / 74 | %54.1 | %42.8 – %64.9 | %45.8 | %35.0 | 0.2488 |
| İY X | 10 | 15 | 150 | 14 | 61 / 136 | %44.9 | %36.7 – %53.2 | %44.3 | %34.6 | 0.2366 |
| İY 2 | 1 | 17 | 17 | 1 | 14 / 16 | %87.5 | %64.0 – %96.5 | %63.1 | %28.1 | 0.1374 |
| İY 2 | 3 | 17 | 51 | 2 | 31 / 49 | %63.3 | %49.3 – %75.3 | %54.9 | %28.1 | 0.1888 |
| İY 2 | 5 | 17 | 85 | 6 | 42 / 79 | %53.2 | %42.3 – %63.8 | %49.4 | %28.1 | 0.1954 |
| İY 2 | 10 | 15 | 150 | 8 | 67 / 142 | %47.2 | %39.2 – %55.4 | %44.6 | %28.4 | 0.2141 |
| İY 1.5 Üst | 1 | 17 | 17 | 0 | 9 / 17 | %52.9 | %31.0 – %73.8 | %54.7 | %34.9 | 0.2508 |
| İY 1.5 Üst | 3 | 17 | 51 | 1 | 23 / 50 | %46.0 | %33.0 – %59.6 | %50.4 | %34.9 | 0.2356 |
| İY 1.5 Üst | 5 | 16 | 80 | 2 | 35 / 78 | %44.9 | %34.3 – %55.9 | %48.7 | %35.0 | 0.2489 |
| İY 1.5 Üst | 10 | 14 | 140 | 6 | 53 / 134 | %39.6 | %31.7 – %48.0 | %47.0 | %34.6 | 0.2379 |
| İY KG Var | 1 | 17 | 17 | 2 | 2 / 15 | %13.3 | %3.7 – %37.9 | %28.6 | %17.6 | 0.1360 |
| İY KG Var | 3 | 17 | 51 | 5 | 14 / 46 | %30.4 | %19.1 – %44.8 | %27.1 | %17.6 | 0.2230 |
| İY KG Var | 5 | 16 | 80 | 5 | 18 / 75 | %24.0 | %15.8 – %34.8 | %26.5 | %17.7 | 0.1850 |
| İY KG Var | 10 | 14 | 140 | 7 | 30 / 133 | %22.6 | %16.3 – %30.4 | %25.7 | %17.3 | 0.1744 |
| İki Yarıda KG Var | 1 | 17 | 17 | 2 | 1 / 15 | %6.7 | %1.2 – %29.8 | %11.3 | %5.0 | 0.0604 |
| İki Yarıda KG Var | 3 | 17 | 51 | 5 | 6 / 46 | %13.0 | %6.1 – %25.7 | %10.2 | %5.0 | 0.1159 |
| İki Yarıda KG Var | 5 | 16 | 80 | 5 | 7 / 75 | %9.3 | %4.6 – %18.0 | %9.7 | %5.1 | 0.0855 |
| İki Yarıda KG Var | 10 | 14 | 140 | 7 | 10 / 133 | %7.5 | %4.1 – %13.3 | %9.1 | %5.2 | 0.0708 |
| 5.5 Üst | 1 | 17 | 17 | 0 | 5 / 17 | %29.4 | %13.3 – %53.1 | %22.7 | %8.7 | 0.2113 |
| 5.5 Üst | 3 | 17 | 51 | 2 | 10 / 49 | %20.4 | %11.5 – %33.6 | %18.5 | %8.7 | 0.1514 |
| 5.5 Üst | 5 | 16 | 80 | 2 | 14 / 78 | %17.9 | %11.0 – %27.9 | %16.8 | %8.7 | 0.1378 |
| 5.5 Üst | 10 | 14 | 140 | 5 | 24 / 135 | %17.8 | %12.2 – %25.1 | %15.0 | %8.9 | 0.1452 |
| İY 1 & İY 1.5 Üst | 1 | 9 | 9 | 0 | 4 / 9 | %44.4 | %18.9 – %73.3 | %31.6 | %11.6 | 0.2309 |
| İY 1 & İY 1.5 Üst | 3 | 9 | 27 | 1 | 5 / 26 | %19.2 | %8.5 – %37.9 | %25.4 | %11.6 | 0.1445 |
| İY 1 & İY 1.5 Üst | 5 | 8 | 40 | 2 | 6 / 38 | %15.8 | %7.4 – %30.4 | %23.2 | %11.8 | 0.1222 |
| İY 1 & İY 1.5 Üst | 10 | 6 | 60 | 5 | 8 / 55 | %14.5 | %7.6 – %26.2 | %20.7 | %10.3 | 0.1213 |
| İY X & İY 1.5 Üst | 1 | 9 | 9 | 0 | 0 / 9 | %0.0 | %0.0 – %29.9 | %13.7 | %9.3 | 0.0189 |
| İY X & İY 1.5 Üst | 3 | 9 | 27 | 3 | 2 / 24 | %8.3 | %2.3 – %25.8 | %12.9 | %9.3 | 0.0812 |
| İY X & İY 1.5 Üst | 5 | 8 | 40 | 3 | 2 / 37 | %5.4 | %1.5 – %17.7 | %12.6 | %9.4 | 0.0579 |
| İY X & İY 1.5 Üst | 10 | 6 | 60 | 4 | 5 / 56 | %8.9 | %3.9 – %19.3 | %12.4 | %8.6 | 0.0839 |
| İY 2 & İY 1.5 Üst | 1 | 9 | 9 | 0 | 4 / 9 | %44.4 | %18.9 – %73.3 | %27.0 | %13.2 | 0.2275 |
| İY 2 & İY 1.5 Üst | 3 | 9 | 27 | 1 | 7 / 26 | %26.9 | %13.7 – %46.1 | %20.2 | %13.2 | 0.1673 |
| İY 2 & İY 1.5 Üst | 5 | 8 | 40 | 0 | 10 / 40 | %25.0 | %14.2 – %40.2 | %17.5 | %13.4 | 0.1630 |
| İY 2 & İY 1.5 Üst | 10 | 6 | 60 | 5 | 13 / 55 | %23.6 | %14.4 – %36.3 | %15.1 | %13.8 | 0.1645 |
| İY/MS 1/1 | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %63.4 | %27.4 | 0.1773 |
| İY/MS 1/1 | 3 | 17 | 51 | 1 | 32 / 50 | %64.0 | %50.1 – %75.9 | %57.9 | %27.4 | 0.2335 |
| İY/MS 1/1 | 5 | 17 | 85 | 1 | 48 / 84 | %57.1 | %46.5 – %67.2 | %52.0 | %27.4 | 0.2304 |
| İY/MS 1/1 | 10 | 15 | 150 | 3 | 71 / 147 | %48.3 | %40.4 – %56.3 | %46.7 | %27.4 | 0.2226 |
| İY/MS 1/0 | 1 | 17 | 17 | 1 | 2 / 16 | %12.5 | %3.5 – %36.0 | %6.3 | %5.8 | 0.1131 |
| İY/MS 1/0 | 3 | 17 | 51 | 6 | 3 / 45 | %6.7 | %2.3 – %17.9 | %6.2 | %5.8 | 0.0621 |
| İY/MS 1/0 | 5 | 17 | 85 | 7 | 6 / 78 | %7.7 | %3.6 – %15.8 | %6.0 | %5.8 | 0.0713 |
| İY/MS 1/0 | 10 | 15 | 150 | 13 | 10 / 137 | %7.3 | %4.0 – %12.9 | %6.0 | %5.9 | 0.0679 |
| İY/MS 1/2 | 1 | 17 | 17 | 3 | 2 / 14 | %14.3 | %4.0 – %39.9 | %4.6 | %3.6 | 0.1310 |
| İY/MS 1/2 | 3 | 17 | 51 | 6 | 2 / 45 | %4.4 | %1.2 – %14.8 | %4.1 | %3.6 | 0.0419 |
| İY/MS 1/2 | 5 | 17 | 85 | 7 | 3 / 78 | %3.8 | %1.3 – %10.7 | %3.9 | %3.6 | 0.0365 |
| İY/MS 1/2 | 10 | 15 | 150 | 9 | 4 / 141 | %2.8 | %1.1 – %7.1 | %3.8 | %3.7 | 0.0273 |
| İY/MS 0/1 | 1 | 17 | 17 | 1 | 4 / 16 | %25.0 | %10.2 – %49.5 | %21.0 | %12.4 | 0.1879 |
| İY/MS 0/1 | 3 | 17 | 51 | 3 | 13 / 48 | %27.1 | %16.6 – %41.0 | %20.3 | %12.4 | 0.2016 |
| İY/MS 0/1 | 5 | 17 | 85 | 5 | 16 / 80 | %20.0 | %12.7 – %30.0 | %19.4 | %12.4 | 0.1577 |
| İY/MS 0/1 | 10 | 15 | 150 | 7 | 28 / 143 | %19.6 | %13.9 – %26.8 | %18.7 | %12.6 | 0.1560 |
| İY/MS 0/0 | 1 | 17 | 17 | 1 | 5 / 16 | %31.2 | %14.2 – %55.6 | %22.3 | %13.2 | 0.2170 |
| İY/MS 0/0 | 3 | 17 | 51 | 4 | 15 / 47 | %31.9 | %20.4 – %46.2 | %20.6 | %13.2 | 0.2264 |
| İY/MS 0/0 | 5 | 17 | 85 | 9 | 20 / 76 | %26.3 | %17.7 – %37.2 | %19.2 | %13.2 | 0.1959 |
| İY/MS 0/0 | 10 | 15 | 150 | 14 | 24 / 136 | %17.6 | %12.2 – %24.9 | %17.9 | %12.8 | 0.1399 |
| İY/MS 0/2 | 1 | 17 | 17 | 0 | 3 / 17 | %17.6 | %6.2 – %41.0 | %21.6 | %9.4 | 0.1507 |
| İY/MS 0/2 | 3 | 17 | 51 | 2 | 11 / 49 | %22.4 | %13.0 – %35.9 | %20.1 | %9.4 | 0.1762 |
| İY/MS 0/2 | 5 | 17 | 85 | 5 | 16 / 80 | %20.0 | %12.7 – %30.0 | %18.9 | %9.4 | 0.1606 |
| İY/MS 0/2 | 10 | 15 | 150 | 11 | 21 / 139 | %15.1 | %10.1 – %22.0 | %18.0 | %9.2 | 0.1269 |
| İY/MS 2/1 | 1 | 17 | 17 | 0 | 0 / 17 | %0.0 | %0.0 – %18.4 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 17 | 51 | 1 | 1 / 50 | %2.0 | %0.4 – %10.5 | %4.2 | %2.6 | 0.0203 |
| İY/MS 2/1 | 5 | 17 | 85 | 3 | 3 / 82 | %3.7 | %1.3 – %10.2 | %4.0 | %2.6 | 0.0353 |
| İY/MS 2/1 | 10 | 15 | 150 | 7 | 4 / 143 | %2.8 | %1.1 – %7.0 | %3.9 | %2.7 | 0.0273 |
| İY/MS 2/0 | 1 | 17 | 17 | 1 | 1 / 16 | %6.2 | %1.1 – %28.3 | %6.0 | %6.1 | 0.0583 |
| İY/MS 2/0 | 3 | 17 | 51 | 5 | 3 / 46 | %6.5 | %2.2 – %17.5 | %5.9 | %6.1 | 0.0608 |
| İY/MS 2/0 | 5 | 17 | 85 | 7 | 6 / 78 | %7.7 | %3.6 – %15.8 | %5.8 | %6.1 | 0.0710 |
| İY/MS 2/0 | 10 | 15 | 150 | 13 | 10 / 137 | %7.3 | %4.0 – %12.9 | %5.7 | %6.2 | 0.0679 |
| İY/MS 2/2 | 1 | 17 | 17 | 1 | 13 / 16 | %81.2 | %57.0 – %93.4 | %59.7 | %19.3 | 0.1585 |
| İY/MS 2/2 | 3 | 17 | 51 | 2 | 28 / 49 | %57.1 | %43.3 – %70.0 | %50.7 | %19.3 | 0.1980 |
| İY/MS 2/2 | 5 | 17 | 85 | 6 | 35 / 79 | %44.3 | %33.9 – %55.3 | %44.4 | %19.3 | 0.1857 |
| İY/MS 2/2 | 10 | 15 | 150 | 9 | 54 / 141 | %38.3 | %30.7 – %46.5 | %38.7 | %19.5 | 0.1985 |

### 2026-12-28 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %89.5 | Tuttu |
| 2 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %73.3 | Tutmadı |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %69.3 | Tuttu |
| 4 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %45.9 | Tutmadı |
| 5 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %38.0 | Tutmadı |
| 6 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %17.5 | Tutmadı |

</details>

<details><summary>MS X • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %32.0 | Tuttu |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %28.8 | Tuttu |
| 3 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %24.8 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %20.8 | Tutmadı |
| 5 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %16.1 | Tuttu |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %7.3 | Tutmadı |

</details>

<details><summary>MS 2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %57.8 | Tuttu |
| 2 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %30.0 | Tutmadı |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %25.4 | Tutmadı |
| 4 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %10.6 | Tutmadı |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %9.9 | Tutmadı |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %3.2 | Tutmadı |

</details>

<details><summary>2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %72.6 | Tuttu |
| 2 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %52.6 | Tutmadı |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %49.7 | Tuttu |
| 4 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %44.6 | Tutmadı |
| 5 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %40.1 | Tutmadı |

</details>

<details><summary>KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %53.0 | Tutmadı |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %51.0 | Tuttu |
| 3 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %49.4 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %43.6 | Tutmadı |
| 5 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %41.5 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %41.1 | Tutmadı |
| 2 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %38.0 | Tuttu |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %37.1 | Tutmadı |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %34.0 | Tutmadı |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %33.6 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %68.8 | Tuttu |
| 2 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %41.0 | Tuttu |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %25.1 | Tutmadı |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %19.1 | Tutmadı |
| 5 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %9.8 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %6.4 | Tutmadı |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %6.2 | Tutmadı |
| 3 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %6.0 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %3.9 | Tutmadı |
| 5 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %1.9 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %36.3 | Tutmadı |
| 2 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %14.9 | Tutmadı |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %13.2 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %4.8 | Tutmadı |
| 5 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %1.9 | Tutmadı |

</details>

<details><summary>İY 1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %68.9 | Tuttu |
| 2 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %54.5 | Tutmadı |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %49.6 | Tuttu |
| 4 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %34.5 | Tutmadı |
| 5 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %29.6 | Tutmadı |
| 6 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %18.2 | Tutmadı |

</details>

<details><summary>İY X • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %46.5 | Tuttu |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %44.0 | Tuttu |
| 3 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %40.3 | Tuttu |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %38.7 | Tutmadı |
| 5 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %32.3 | Tuttu |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %24.8 | Tutmadı |

</details>

<details><summary>İY 2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %41.5 | Tutmadı |
| 2 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %23.9 | Tutmadı |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %21.5 | Tutmadı |
| 4 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %13.2 | Tutmadı |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %11.7 | Tutmadı |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %6.3 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %50.7 | Tuttu |
| 2 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %34.6 | Tutmadı |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %33.2 | Tutmadı |
| 4 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %29.6 | Tuttu |
| 5 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %26.9 | Tutmadı |

</details>

<details><summary>İY KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %19.2 | Tutmadı |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %17.5 | Tuttu |
| 3 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %17.0 | Tuttu |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %16.4 | Tutmadı |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %15.4 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %5.1 | Tutmadı |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %4.3 | Tutmadı |
| 3 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %3.7 | Tutmadı |
| 4 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %3.6 | Tutmadı |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %3.1 | Tutmadı |

</details>

<details><summary>5.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %17.2 | Tutmadı |
| 2 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %5.8 | Tutmadı |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %5.0 | Tutmadı |
| 4 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %3.7 | Tutmadı |
| 5 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %2.8 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %41.7 | Tuttu |
| 2 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %21.5 | Tutmadı |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %12.3 | Tutmadı |
| 4 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %9.3 | Tutmadı |
| 5 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %5.4 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %11.2 | Tutmadı |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %10.9 | Tuttu |
| 3 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %10.5 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %8.9 | Tutmadı |
| 5 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %7.4 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %17.9 | Tutmadı |
| 2 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %7.1 | Tutmadı |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %6.4 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %2.7 | Tutmadı |
| 5 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %1.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %67.0 | Tuttu |
| 2 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %49.7 | Tutmadı |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %44.9 | Tuttu |
| 4 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %27.0 | Tutmadı |
| 5 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %21.6 | Tutmadı |
| 6 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %9.4 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %6.0 | Tutmadı |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %5.7 | Tutmadı |
| 3 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %5.2 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %3.9 | Tutmadı |
| 5 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %3.7 | Tutmadı |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %1.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %3.5 | Tutmadı |
| 2 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %2.0 | Tutmadı |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %1.8 | Tutmadı |
| 4 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %1.1 | Tutmadı |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %0.8 | Tutmadı |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %0.3 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %21.2 | Tutmadı |
| 2 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %19.4 | Tutmadı |
| 3 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %19.3 | Tutmadı |
| 4 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %16.2 | Tutmadı |
| 5 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %14.1 | Tutmadı |
| 6 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %6.7 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %20.2 | Tuttu |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %17.6 | Tuttu |
| 3 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %14.5 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %13.1 | Tutmadı |
| 5 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %8.8 | Tuttu |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %4.2 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %19.1 | Tuttu |
| 2 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %12.1 | Tutmadı |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %10.2 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %4.3 | Tutmadı |
| 5 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %4.1 | Tutmadı |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %1.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %4.1 | Tutmadı |
| 2 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %3.3 | Tutmadı |
| 3 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %3.1 | Tutmadı |
| 4 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %2.7 | Tutmadı |
| 5 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %2.2 | Tutmadı |
| 6 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %1.4 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %5.8 | Tutmadı |
| 2 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %5.5 | Tutmadı |
| 3 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %5.0 | Tutmadı |
| 4 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %3.7 | Tutmadı |
| 5 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %3.6 | Tutmadı |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %1.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612281800-maritimo-braga | 28.12 11.17 | 21.00 | %35.1 | Tutmadı |
| 2 | 202612281800-olympic-el-qanal-petrojet | 28.12 11.17 | 21.00 | %16.0 | Tutmadı |
| 3 | 202612281845-vicente-arouca | 28.12 11.17 | 21.45 | %13.3 | Tutmadı |
| 4 | 202612281530-al-shahaniya-al-mesaimeer | 28.12 12.32 | 18.30 | %5.4 | Tutmadı |
| 5 | 202612281800-al-ahly-el-ittihad | 28.12 11.17 | 21.00 | %4.9 | Tutmadı |
| 6 | 202612282045-fc-porto-nacional-da-madeira | 28.12 12.32 | 23.45 | %1.5 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 5 | 3/5 · 3/5 | 0.2506 · 0.2546 |
| 12 | 2.5 Üst | 3 | 15 | 9/15 · 9/15 | 0.2363 · 0.2397 |
| 12 | 2.5 Üst | 5 | 15 | 10/15 · 11/15 | 0.2228 · 0.1996 |
| 12 | 2.5 Üst | 10 | 30 | 17/29 · 18/30 | 0.2330 · 0.2301 |
| 12 | 2.5 Üst & KG Var | 1 | 5 | 2/5 · 1/5 | 0.2496 · 0.2576 |
| 12 | 2.5 Üst & KG Var | 3 | 15 | 8/15 · 8/15 | 0.2381 · 0.2391 |
| 12 | 2.5 Üst & KG Var | 5 | 15 | 8/14 · 8/14 | 0.2403 · 0.2392 |
| 12 | 2.5 Üst & KG Var | 10 | 30 | 14/29 · 13/29 | 0.2397 · 0.2331 |
| 12 | KG Var | 1 | 5 | 2/5 · 2/5 | 0.2850 · 0.2898 |
| 12 | KG Var | 3 | 15 | 7/14 · 7/14 | 0.2650 · 0.2583 |
| 12 | KG Var | 5 | 15 | 9/14 · 8/14 | 0.2394 · 0.2510 |
| 12 | KG Var | 10 | 30 | 17/29 · 17/29 | 0.2410 · 0.2397 |
| 18 | 2.5 Üst | 1 | 6 | 2/6 · 2/6 | 0.3096 · 0.3141 |
| 18 | 2.5 Üst | 3 | 15 | 6/15 · 6/15 | 0.2634 · 0.2654 |
| 18 | 2.5 Üst | 5 | 10 | 5/10 · 5/10 | 0.2707 · 0.2748 |
| 18 | 2.5 Üst & KG Var | 1 | 6 | 0/6 · 0/6 | 0.2351 · 0.2400 |
| 18 | 2.5 Üst & KG Var | 3 | 15 | 4/15 · 4/15 | 0.2379 · 0.2397 |
| 18 | 2.5 Üst & KG Var | 5 | 10 | 3/10 · 3/10 | 0.2418 · 0.2462 |
| 18 | KG Var | 1 | 6 | 2/6 · 1/6 | 0.2732 · 0.3256 |
| 18 | KG Var | 3 | 15 | 7/15 · 7/15 | 0.2796 · 0.2807 |
| 18 | KG Var | 5 | 10 | 4/10 · 4/10 | 0.2769 · 0.2823 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 8 | 0 | 2 | 4 |
| 12 | Gol uzmanı v1 (gölge) | 8 | 0 | 2 | 4 |
| 18 | Kapanış | 3 | 1 | 2 | 4 |
| 18 | Gol uzmanı v1 (gölge) | 3 | 1 | 2 | 4 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 3 | 0 | 10/15 | 11 | 8/11 |
| 12 | 2.5 Üst & KG Var | 48.43% | 3 | 0 | 8/14 | 14 | 8/13 |
| 12 | KG Var | 59.40% | 3 | 0 | 9/14 | 11 | 6/10 |
| 18 | 2.5 Üst | 61.68% | 2 | 1 | 5/10 | 4 | 2/4 |
| 18 | 2.5 Üst & KG Var | 48.43% | 2 | 0 | 3/10 | 4 | 1/4 |
| 18 | KG Var | 59.40% | 2 | 0 | 4/10 | 4 | 2/4 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 2/3 | 9 | 0 | 6 / 6 | 0 / 0 |
| 12 | İlk 3 | 5/5 | 15 | 0 | 8 / 8 | 0 / 0 |
| 12 | İlk 5 | 2/3 | 10 | 0 | 6 / 6 | 0 / 0 |
| 18 | Eleme | 2/2 | 4 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 5/5 | 15 | 0 | 4 / 4 | 0 / 0 |
| 18 | İlk 5 | 2/2 | 10 | 1 | 3 / 3 | 0 / 0 |
