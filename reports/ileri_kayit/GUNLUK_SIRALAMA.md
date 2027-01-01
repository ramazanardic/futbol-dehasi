# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2027-01-01

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 20 | 20 | 4 | 11 / 16 | %68.8 | %44.4 – %85.8 | %84.5 | %42.5 | 0.2201 |
| MS 1 | 3 | 20 | 60 | 4 | 45 / 56 | %80.4 | %68.2 – %88.7 | %80.4 | %42.5 | 0.1433 |
| MS 1 | 5 | 20 | 100 | 5 | 71 / 95 | %74.7 | %65.2 – %82.4 | %76.7 | %42.5 | 0.1777 |
| MS 1 | 10 | 20 | 200 | 14 | 125 / 186 | %67.2 | %60.2 – %73.5 | %69.6 | %42.5 | 0.1933 |
| MS X | 1 | 20 | 20 | 3 | 7 / 17 | %41.2 | %21.6 – %64.0 | %34.8 | %24.8 | 0.2461 |
| MS X | 3 | 20 | 60 | 5 | 21 / 55 | %38.2 | %26.5 – %51.4 | %33.5 | %24.8 | 0.2388 |
| MS X | 5 | 20 | 100 | 8 | 32 / 92 | %34.8 | %25.8 – %44.9 | %32.7 | %24.8 | 0.2264 |
| MS X | 10 | 20 | 200 | 18 | 61 / 182 | %33.5 | %27.1 – %40.7 | %30.9 | %24.8 | 0.2212 |
| MS 2 | 1 | 20 | 20 | 2 | 16 / 18 | %88.9 | %67.2 – %96.9 | %79.9 | %32.7 | 0.1071 |
| MS 2 | 3 | 20 | 60 | 6 | 44 / 54 | %81.5 | %69.2 – %89.6 | %74.3 | %32.7 | 0.1463 |
| MS 2 | 5 | 20 | 100 | 6 | 68 / 94 | %72.3 | %62.6 – %80.4 | %69.0 | %32.7 | 0.1778 |
| MS 2 | 10 | 20 | 200 | 13 | 110 / 187 | %58.8 | %51.7 – %65.6 | %60.1 | %32.7 | 0.2088 |
| 2.5 Üst | 1 | 20 | 20 | 0 | 14 / 20 | %70.0 | %48.1 – %85.5 | %75.3 | %53.9 | 0.2092 |
| 2.5 Üst | 3 | 20 | 60 | 0 | 43 / 60 | %71.7 | %59.2 – %81.5 | %71.5 | %53.9 | 0.2091 |
| 2.5 Üst | 5 | 20 | 100 | 0 | 69 / 100 | %69.0 | %59.4 – %77.2 | %68.7 | %53.9 | 0.2096 |
| 2.5 Üst | 10 | 17 | 170 | 6 | 107 / 164 | %65.2 | %57.7 – %72.1 | %67.8 | %54.1 | 0.2189 |
| KG Var | 1 | 20 | 20 | 0 | 13 / 20 | %65.0 | %43.3 – %81.9 | %66.1 | %54.8 | 0.2386 |
| KG Var | 3 | 20 | 60 | 2 | 35 / 58 | %60.3 | %47.5 – %71.9 | %64.1 | %54.8 | 0.2421 |
| KG Var | 5 | 20 | 100 | 2 | 62 / 98 | %63.3 | %53.4 – %72.1 | %62.9 | %54.8 | 0.2363 |
| KG Var | 10 | 17 | 170 | 10 | 94 / 160 | %58.8 | %51.0 – %66.1 | %62.4 | %54.9 | 0.2439 |
| 2.5 Üst & KG Var | 1 | 20 | 20 | 0 | 14 / 20 | %70.0 | %48.1 – %85.5 | %56.8 | %42.5 | 0.2429 |
| 2.5 Üst & KG Var | 3 | 20 | 60 | 1 | 35 / 59 | %59.3 | %46.6 – %70.9 | %54.8 | %42.5 | 0.2503 |
| 2.5 Üst & KG Var | 5 | 20 | 100 | 2 | 55 / 98 | %56.1 | %46.3 – %65.5 | %53.1 | %42.5 | 0.2413 |
| 2.5 Üst & KG Var | 10 | 17 | 170 | 8 | 86 / 162 | %53.1 | %45.4 – %60.6 | %52.5 | %42.6 | 0.2516 |
| MS 1 & 2.5 Üst | 1 | 20 | 20 | 0 | 14 / 20 | %70.0 | %48.1 – %85.5 | %63.6 | %26.5 | 0.2322 |
| MS 1 & 2.5 Üst | 3 | 20 | 60 | 1 | 33 / 59 | %55.9 | %43.3 – %67.8 | %56.3 | %26.5 | 0.2475 |
| MS 1 & 2.5 Üst | 5 | 20 | 100 | 2 | 47 / 98 | %48.0 | %38.3 – %57.7 | %51.4 | %26.5 | 0.2289 |
| MS 1 & 2.5 Üst | 10 | 17 | 170 | 6 | 71 / 164 | %43.3 | %35.9 – %50.9 | %48.5 | %26.6 | 0.2245 |
| MS X & 2.5 Üst | 1 | 20 | 20 | 0 | 2 / 20 | %10.0 | %2.8 – %30.1 | %10.2 | %7.5 | 0.0901 |
| MS X & 2.5 Üst | 3 | 20 | 60 | 3 | 3 / 57 | %5.3 | %1.8 – %14.4 | %9.6 | %7.5 | 0.0517 |
| MS X & 2.5 Üst | 5 | 20 | 100 | 3 | 9 / 97 | %9.3 | %5.0 – %16.7 | %9.2 | %7.5 | 0.0829 |
| MS X & 2.5 Üst | 10 | 17 | 170 | 9 | 15 / 161 | %9.3 | %5.7 – %14.8 | %9.0 | %7.6 | 0.0846 |
| MS 2 & 2.5 Üst | 1 | 20 | 20 | 0 | 13 / 20 | %65.0 | %43.3 – %81.9 | %54.4 | %19.9 | 0.1949 |
| MS 2 & 2.5 Üst | 3 | 20 | 60 | 1 | 31 / 59 | %52.5 | %40.0 – %64.7 | %47.9 | %19.9 | 0.2250 |
| MS 2 & 2.5 Üst | 5 | 20 | 100 | 1 | 44 / 99 | %44.4 | %35.0 – %54.3 | %43.3 | %19.9 | 0.2146 |
| MS 2 & 2.5 Üst | 10 | 17 | 170 | 4 | 62 / 166 | %37.3 | %30.4 – %44.9 | %39.8 | %19.9 | 0.2095 |
| İY 1 | 1 | 20 | 20 | 4 | 10 / 16 | %62.5 | %38.6 – %81.5 | %65.8 | %33.2 | 0.2262 |
| İY 1 | 3 | 20 | 60 | 4 | 39 / 56 | %69.6 | %56.7 – %80.1 | %61.2 | %33.2 | 0.2295 |
| İY 1 | 5 | 20 | 100 | 7 | 60 / 93 | %64.5 | %54.4 – %73.5 | %58.0 | %33.2 | 0.2285 |
| İY 1 | 10 | 20 | 200 | 15 | 97 / 185 | %52.4 | %45.3 – %59.5 | %52.5 | %33.2 | 0.2254 |
| İY X | 1 | 20 | 20 | 0 | 13 / 20 | %65.0 | %43.3 – %81.9 | %50.2 | %39.1 | 0.2375 |
| İY X | 3 | 20 | 60 | 5 | 35 / 55 | %63.6 | %50.4 – %75.1 | %49.0 | %39.1 | 0.2447 |
| İY X | 5 | 20 | 100 | 10 | 54 / 90 | %60.0 | %49.7 – %69.5 | %48.1 | %39.1 | 0.2447 |
| İY X | 10 | 20 | 200 | 24 | 93 / 176 | %52.8 | %45.5 – %60.1 | %46.4 | %39.1 | 0.2455 |
| İY 2 | 1 | 20 | 20 | 2 | 11 / 18 | %61.1 | %38.6 – %79.7 | %60.9 | %27.8 | 0.2195 |
| İY 2 | 3 | 20 | 60 | 4 | 34 / 56 | %60.7 | %47.6 – %72.4 | %54.8 | %27.8 | 0.2207 |
| İY 2 | 5 | 20 | 100 | 6 | 49 / 94 | %52.1 | %42.1 – %61.9 | %50.9 | %27.8 | 0.2164 |
| İY 2 | 10 | 20 | 200 | 14 | 88 / 186 | %47.3 | %40.3 – %54.5 | %44.4 | %27.8 | 0.2248 |
| İY 1.5 Üst | 1 | 20 | 20 | 0 | 9 / 20 | %45.0 | %25.8 – %65.8 | %53.3 | %36.7 | 0.2595 |
| İY 1.5 Üst | 3 | 20 | 60 | 1 | 27 / 59 | %45.8 | %33.7 – %58.3 | %49.7 | %36.7 | 0.2489 |
| İY 1.5 Üst | 5 | 20 | 100 | 2 | 40 / 98 | %40.8 | %31.6 – %50.7 | %47.3 | %36.7 | 0.2411 |
| İY 1.5 Üst | 10 | 17 | 170 | 8 | 68 / 162 | %42.0 | %34.6 – %49.7 | %46.3 | %37.1 | 0.2465 |
| İY KG Var | 1 | 20 | 20 | 2 | 5 / 18 | %27.8 | %12.5 – %50.9 | %28.0 | %20.8 | 0.2119 |
| İY KG Var | 3 | 20 | 60 | 4 | 14 / 56 | %25.0 | %15.5 – %37.7 | %26.6 | %20.8 | 0.1942 |
| İY KG Var | 5 | 20 | 100 | 5 | 22 / 95 | %23.2 | %15.8 – %32.6 | %25.8 | %20.8 | 0.1783 |
| İY KG Var | 10 | 17 | 170 | 13 | 38 / 157 | %24.2 | %18.2 – %31.5 | %25.4 | %21.1 | 0.1866 |
| İki Yarıda KG Var | 1 | 20 | 20 | 2 | 2 / 18 | %11.1 | %3.1 – %32.8 | %10.8 | %5.9 | 0.1009 |
| İki Yarıda KG Var | 3 | 20 | 60 | 4 | 4 / 56 | %7.1 | %2.8 – %17.0 | %9.8 | %5.9 | 0.0679 |
| İki Yarıda KG Var | 5 | 20 | 100 | 5 | 8 / 95 | %8.4 | %4.3 – %15.7 | %9.3 | %5.9 | 0.0773 |
| İki Yarıda KG Var | 10 | 17 | 170 | 13 | 11 / 157 | %7.0 | %4.0 – %12.1 | %9.0 | %5.9 | 0.0661 |
| 5.5 Üst | 1 | 20 | 20 | 0 | 3 / 20 | %15.0 | %5.2 – %36.0 | %20.9 | %7.5 | 0.1353 |
| 5.5 Üst | 3 | 20 | 60 | 0 | 13 / 60 | %21.7 | %13.1 – %33.6 | %17.5 | %7.5 | 0.1698 |
| 5.5 Üst | 5 | 20 | 100 | 0 | 15 / 100 | %15.0 | %9.3 – %23.3 | %15.6 | %7.5 | 0.1236 |
| 5.5 Üst | 10 | 17 | 170 | 6 | 23 / 164 | %14.0 | %9.5 – %20.2 | %14.4 | %7.7 | 0.1164 |
| İY 1 & İY 1.5 Üst | 1 | 13 | 13 | 0 | 4 / 13 | %30.8 | %12.7 – %57.6 | %33.9 | %13.6 | 0.1971 |
| İY 1 & İY 1.5 Üst | 3 | 13 | 39 | 1 | 9 / 38 | %23.7 | %13.0 – %39.2 | %28.7 | %13.6 | 0.1673 |
| İY 1 & İY 1.5 Üst | 5 | 13 | 65 | 1 | 10 / 64 | %15.6 | %8.7 – %26.4 | %25.2 | %13.6 | 0.1276 |
| İY 1 & İY 1.5 Üst | 10 | 10 | 100 | 6 | 16 / 94 | %17.0 | %10.8 – %25.9 | %24.2 | %13.6 | 0.1413 |
| İY X & İY 1.5 Üst | 1 | 13 | 13 | 0 | 1 / 13 | %7.7 | %1.4 – %33.3 | %14.1 | %10.4 | 0.0764 |
| İY X & İY 1.5 Üst | 3 | 13 | 39 | 1 | 3 / 38 | %7.9 | %2.7 – %20.8 | %13.5 | %10.4 | 0.0758 |
| İY X & İY 1.5 Üst | 5 | 13 | 65 | 2 | 8 / 63 | %12.7 | %6.6 – %23.1 | %13.2 | %10.4 | 0.1111 |
| İY X & İY 1.5 Üst | 10 | 10 | 100 | 5 | 10 / 95 | %10.5 | %5.8 – %18.3 | %13.2 | %10.6 | 0.0958 |
| İY 2 & İY 1.5 Üst | 1 | 13 | 13 | 0 | 5 / 13 | %38.5 | %17.7 – %64.5 | %25.7 | %10.7 | 0.2508 |
| İY 2 & İY 1.5 Üst | 3 | 13 | 39 | 1 | 9 / 38 | %23.7 | %13.0 – %39.2 | %21.8 | %10.7 | 0.1642 |
| İY 2 & İY 1.5 Üst | 5 | 13 | 65 | 1 | 13 / 64 | %20.3 | %12.3 – %31.7 | %19.3 | %10.7 | 0.1438 |
| İY 2 & İY 1.5 Üst | 10 | 10 | 100 | 3 | 20 / 97 | %20.6 | %13.8 – %29.7 | %18.3 | %11.1 | 0.1537 |
| İY/MS 1/1 | 1 | 20 | 20 | 4 | 10 / 16 | %62.5 | %38.6 – %81.5 | %62.9 | %24.4 | 0.2257 |
| İY/MS 1/1 | 3 | 20 | 60 | 4 | 37 / 56 | %66.1 | %53.0 – %77.1 | %57.7 | %24.4 | 0.2337 |
| İY/MS 1/1 | 5 | 20 | 100 | 5 | 56 / 95 | %58.9 | %48.9 – %68.3 | %53.8 | %24.4 | 0.2394 |
| İY/MS 1/1 | 10 | 20 | 200 | 15 | 84 / 185 | %45.4 | %38.4 – %52.6 | %47.4 | %24.4 | 0.2192 |
| İY/MS 1/0 | 1 | 20 | 20 | 2 | 2 / 18 | %11.1 | %3.1 – %32.8 | %6.3 | %5.8 | 0.1009 |
| İY/MS 1/0 | 3 | 20 | 60 | 5 | 2 / 55 | %3.6 | %1.0 – %12.3 | %6.2 | %5.8 | 0.0356 |
| İY/MS 1/0 | 5 | 20 | 100 | 7 | 2 / 93 | %2.2 | %0.6 – %7.5 | %6.2 | %5.8 | 0.0226 |
| İY/MS 1/0 | 10 | 20 | 200 | 20 | 10 / 180 | %5.6 | %3.0 – %9.9 | %6.1 | %5.8 | 0.0525 |
| İY/MS 1/2 | 1 | 20 | 20 | 2 | 3 / 18 | %16.7 | %5.8 – %39.2 | %4.4 | %3.0 | 0.1540 |
| İY/MS 1/2 | 3 | 20 | 60 | 5 | 3 / 55 | %5.5 | %1.9 – %14.9 | %4.2 | %3.0 | 0.0515 |
| İY/MS 1/2 | 5 | 20 | 100 | 8 | 5 / 92 | %5.4 | %2.3 – %12.1 | %4.0 | %3.0 | 0.0513 |
| İY/MS 1/2 | 10 | 20 | 200 | 14 | 6 / 186 | %3.2 | %1.5 – %6.9 | %3.7 | %3.0 | 0.0310 |
| İY/MS 0/1 | 1 | 20 | 20 | 2 | 0 / 18 | %0.0 | %0.0 – %17.6 | %21.6 | %15.3 | 0.0468 |
| İY/MS 0/1 | 3 | 20 | 60 | 3 | 7 / 57 | %12.3 | %6.1 – %23.2 | %20.9 | %15.3 | 0.1152 |
| İY/MS 0/1 | 5 | 20 | 100 | 8 | 16 / 92 | %17.4 | %11.0 – %26.4 | %20.3 | %15.3 | 0.1451 |
| İY/MS 0/1 | 10 | 20 | 200 | 15 | 31 / 185 | %16.8 | %12.1 – %22.8 | %19.2 | %15.3 | 0.1402 |
| İY/MS 0/0 | 1 | 20 | 20 | 0 | 5 / 20 | %25.0 | %11.2 – %46.9 | %23.4 | %13.6 | 0.1836 |
| İY/MS 0/0 | 3 | 20 | 60 | 6 | 12 / 54 | %22.2 | %13.2 – %34.9 | %22.3 | %13.6 | 0.1702 |
| İY/MS 0/0 | 5 | 20 | 100 | 11 | 20 / 89 | %22.5 | %15.0 – %32.2 | %21.5 | %13.6 | 0.1719 |
| İY/MS 0/0 | 10 | 20 | 200 | 23 | 41 / 177 | %23.2 | %17.6 – %29.9 | %19.8 | %13.6 | 0.1771 |
| İY/MS 0/2 | 1 | 20 | 20 | 1 | 3 / 19 | %15.8 | %5.5 – %37.6 | %21.8 | %10.1 | 0.1414 |
| İY/MS 0/2 | 3 | 20 | 60 | 7 | 11 / 53 | %20.8 | %12.0 – %33.5 | %20.8 | %10.1 | 0.1653 |
| İY/MS 0/2 | 5 | 20 | 100 | 8 | 19 / 92 | %20.7 | %13.6 – %30.0 | %20.0 | %10.1 | 0.1656 |
| İY/MS 0/2 | 10 | 20 | 200 | 16 | 36 / 184 | %19.6 | %14.5 – %25.9 | %18.5 | %10.1 | 0.1583 |
| İY/MS 2/1 | 1 | 20 | 20 | 2 | 0 / 18 | %0.0 | %0.0 – %17.6 | %4.4 | %2.8 | 0.0019 |
| İY/MS 2/1 | 3 | 20 | 60 | 10 | 2 / 50 | %4.0 | %1.1 – %13.5 | %4.3 | %2.8 | 0.0384 |
| İY/MS 2/1 | 5 | 20 | 100 | 12 | 3 / 88 | %3.4 | %1.2 – %9.5 | %4.1 | %2.8 | 0.0330 |
| İY/MS 2/1 | 10 | 20 | 200 | 18 | 9 / 182 | %4.9 | %2.6 – %9.1 | %3.9 | %2.8 | 0.0473 |
| İY/MS 2/0 | 1 | 20 | 20 | 2 | 1 / 18 | %5.6 | %1.0 – %25.8 | %6.1 | %5.5 | 0.0522 |
| İY/MS 2/0 | 3 | 20 | 60 | 5 | 4 / 55 | %7.3 | %2.9 – %17.3 | %6.0 | %5.5 | 0.0673 |
| İY/MS 2/0 | 5 | 20 | 100 | 6 | 4 / 94 | %4.3 | %1.7 – %10.4 | %6.0 | %5.5 | 0.0408 |
| İY/MS 2/0 | 10 | 20 | 200 | 20 | 9 / 180 | %5.0 | %2.7 – %9.2 | %5.9 | %5.5 | 0.0475 |
| İY/MS 2/2 | 1 | 20 | 20 | 2 | 10 / 18 | %55.6 | %33.7 – %75.4 | %57.5 | %19.5 | 0.2008 |
| İY/MS 2/2 | 3 | 20 | 60 | 5 | 31 / 55 | %56.4 | %43.3 – %68.6 | %50.9 | %19.5 | 0.2328 |
| İY/MS 2/2 | 5 | 20 | 100 | 6 | 44 / 94 | %46.8 | %37.0 – %56.8 | %46.0 | %19.5 | 0.2159 |
| İY/MS 2/2 | 10 | 20 | 200 | 15 | 72 / 185 | %38.9 | %32.2 – %46.1 | %38.5 | %19.5 | 0.2106 |

### 2027-01-01 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %81.2 | Eksik |
| 2 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %79.8 | Tuttu |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %74.1 | Tuttu |
| 4 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %71.2 | Tutmadı |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %62.1 | Tuttu |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %61.8 | Tuttu |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %59.2 | Tuttu |
| 8 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %55.8 | Tuttu |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %55.4 | Tuttu |
| 10 | 202701011300-fc-maccabi-kiryat-gat-dudu-ironi-modiin | 01.01 06.19 | 16.00 | %52.1 | Tutmadı |

</details>

<details><summary>MS X • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %34.1 | Tuttu |
| 2 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %29.4 | Eksik |
| 3 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %29.1 | Tuttu |
| 4 | 202701011500-west-brom-stoke | 01.01 06.19 | 18.00 | %28.9 | Tutmadı |
| 5 | 202701011300-hapoel-kfar-saba-maccabi-herzliya | 01.01 06.19 | 16.00 | %28.7 | Tuttu |
| 6 | 202701011500-accrington-stanley-fc-shrewsbury-town-fc | 01.01 06.19 | 18.00 | %28.6 | Tutmadı |
| 7 | 202701011500-crewe-alexandra-fc-oldham-athletic-afc | 01.01 06.19 | 18.00 | %28.5 | Tutmadı |
| 8 | 202701011430-briton-ferry-haverfordwest-county | 01.01 10.13 | 17.30 | %28.5 | Tutmadı |
| 9 | 202701011500-bromley-fc-stevenage-fc | 01.01 06.19 | 18.00 | %28.4 | Tutmadı |
| 10 | 202701011500-port-vale-fc-fleetwood-town-fc | 01.01 06.19 | 18.00 | %28.4 | Tutmadı |

</details>

<details><summary>MS 2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %59.2 | Tuttu |
| 2 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %58.3 | Tuttu |
| 3 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %49.7 | Tuttu |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %47.0 | Tutmadı |
| 5 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %46.5 | Tutmadı |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %43.7 | Tutmadı |
| 7 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %42.3 | Tuttu |
| 8 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %42.3 | Tutmadı |
| 9 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %42.1 | Tutmadı |
| 10 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %41.7 | Tuttu |

</details>

<details><summary>2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %73.3 | Tuttu |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %67.5 | Tutmadı |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %63.8 | Tuttu |
| 4 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %62.3 | Tuttu |
| 5 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %61.8 | Tuttu |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %61.5 | Tuttu |
| 7 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %60.0 | Tutmadı |
| 8 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %59.5 | Tutmadı |
| 9 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %58.0 | Tutmadı |
| 10 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %57.3 | Tuttu |

</details>

<details><summary>KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %71.1 | Tuttu |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %66.7 | Tutmadı |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %63.6 | Tuttu |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %62.9 | Tutmadı |
| 5 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %60.3 | Tuttu |
| 6 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %60.3 | Tuttu |
| 7 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %59.7 | Tuttu |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %59.7 | Tutmadı |
| 9 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %59.5 | Tutmadı |
| 10 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %59.3 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %63.0 | Tuttu |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %57.2 | Tutmadı |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %52.7 | Tuttu |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %51.3 | Tutmadı |
| 5 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %50.3 | Tuttu |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %49.0 | Tuttu |
| 7 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %48.0 | Tutmadı |
| 8 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %47.9 | Tuttu |
| 9 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %47.6 | Tutmadı |
| 10 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %47.6 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %52.9 | Tuttu |
| 2 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %45.1 | Tutmadı |
| 3 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %43.7 | Tuttu |
| 4 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %41.4 | Tuttu |
| 5 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %39.4 | Tuttu |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %39.0 | Tuttu |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %38.2 | Tuttu |
| 8 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %34.6 | Tutmadı |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %32.3 | Tuttu |
| 10 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %30.4 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %12.1 | Tutmadı |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %10.6 | Tutmadı |
| 3 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %9.9 | Tutmadı |
| 4 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %9.8 | Tutmadı |
| 5 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %9.0 | Tutmadı |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %8.7 | Tutmadı |
| 7 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %8.6 | Tutmadı |
| 8 | 202701011500-leyton-orient-fc-oxford-united-fc | 01.01 06.19 | 18.00 | %8.6 | Tutmadı |
| 9 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %8.6 | Tutmadı |
| 10 | 202701011500-crewe-alexandra-fc-oldham-athletic-afc | 01.01 06.19 | 18.00 | %8.5 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %40.7 | Tutmadı |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %37.5 | Tutmadı |
| 3 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %35.4 | Tuttu |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %30.2 | Tutmadı |
| 5 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %28.8 | Tutmadı |
| 6 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %28.6 | Tutmadı |
| 7 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %28.6 | Tutmadı |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %27.6 | Tuttu |
| 9 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %27.4 | Tutmadı |
| 10 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %25.1 | Tutmadı |

</details>

<details><summary>İY 1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %62.2 | Eksik |
| 2 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %60.4 | Tuttu |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %55.4 | Tuttu |
| 4 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %51.7 | Tutmadı |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %46.5 | Tuttu |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %46.4 | Tutmadı |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %44.0 | Tuttu |
| 8 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %42.5 | Tutmadı |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %40.9 | Tutmadı |
| 10 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %40.6 | Tuttu |

</details>

<details><summary>İY X • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %48.3 | Tutmadı |
| 2 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %45.4 | Tutmadı |
| 3 | 202701011500-bromley-fc-stevenage-fc | 01.01 06.19 | 18.00 | %44.4 | Tutmadı |
| 4 | 202701011500-west-brom-stoke | 01.01 06.19 | 18.00 | %43.9 | Tuttu |
| 5 | 202701011500-port-vale-fc-fleetwood-town-fc | 01.01 06.19 | 18.00 | %43.5 | Tutmadı |
| 6 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %43.2 | Eksik |
| 7 | 202701011500-accrington-stanley-fc-shrewsbury-town-fc | 01.01 06.19 | 18.00 | %43.1 | Tuttu |
| 8 | 202701011430-briton-ferry-haverfordwest-county | 01.01 10.13 | 17.30 | %42.7 | Tutmadı |
| 9 | 202701011300-hapoel-kfar-saba-maccabi-herzliya | 01.01 06.19 | 16.00 | %42.6 | Tuttu |
| 10 | 202701011500-wrexham-afc-bolton-wanderers-fc | 01.01 06.19 | 18.00 | %42.4 | Tutmadı |

</details>

<details><summary>İY 2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %43.2 | Tuttu |
| 2 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %41.6 | Tuttu |
| 3 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %38.9 | Tuttu |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %35.2 | Tutmadı |
| 5 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %34.9 | Tutmadı |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %33.6 | Tutmadı |
| 7 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %33.2 | Tuttu |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %32.7 | Tuttu |
| 9 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %32.6 | Tutmadı |
| 10 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %31.2 | Tuttu |

</details>

<details><summary>İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %51.6 | Tutmadı |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %45.7 | Tutmadı |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %43.9 | Tuttu |
| 4 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %41.6 | Tuttu |
| 5 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %41.1 | Tutmadı |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %40.9 | Tuttu |
| 7 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %39.6 | Tutmadı |
| 8 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %39.1 | Tuttu |
| 9 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %39.0 | Tuttu |
| 10 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %38.4 | Tutmadı |

</details>

<details><summary>İY KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %32.5 | Tutmadı |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %28.1 | Tutmadı |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %25.3 | Tutmadı |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %24.4 | Tutmadı |
| 5 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %23.8 | Tuttu |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %23.1 | Tutmadı |
| 7 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %22.7 | Tutmadı |
| 8 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %22.6 | Tuttu |
| 9 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %22.4 | Tutmadı |
| 10 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %22.4 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %13.8 | Tutmadı |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %10.8 | Tutmadı |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %9.0 | Tutmadı |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %8.5 | Tutmadı |
| 5 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %7.9 | Tutmadı |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %7.4 | Tutmadı |
| 7 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %7.3 | Tutmadı |
| 8 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %7.3 | Tutmadı |
| 9 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %7.2 | Tutmadı |
| 10 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %7.1 | Tutmadı |

</details>

<details><summary>5.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %17.8 | Tutmadı |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %13.1 | Tutmadı |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %10.9 | Tuttu |
| 4 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %10.1 | Tutmadı |
| 5 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %9.9 | Tutmadı |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %9.7 | Tutmadı |
| 7 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %9.0 | Tutmadı |
| 8 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %8.5 | Tutmadı |
| 9 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %8.1 | Tutmadı |
| 10 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %7.7 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %29.5 | Tuttu |
| 2 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %24.0 | Tutmadı |
| 3 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %22.9 | Tutmadı |
| 4 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %22.6 | Tutmadı |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %22.0 | Tuttu |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %20.2 | Tutmadı |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %20.0 | Tutmadı |
| 8 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %17.7 | Tutmadı |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %16.5 | Tutmadı |
| 10 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %15.9 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %15.7 | Tutmadı |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %14.6 | Tutmadı |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %13.8 | Tutmadı |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %13.6 | Tutmadı |
| 5 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %13.0 | Tuttu |
| 6 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %12.9 | Tutmadı |
| 7 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %12.9 | Tutmadı |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %12.8 | Tutmadı |
| 9 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %12.8 | Tutmadı |
| 10 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %12.8 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %20.4 | Tuttu |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %19.8 | Tutmadı |
| 3 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %17.8 | Tutmadı |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %14.9 | Tutmadı |
| 5 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %14.6 | Tutmadı |
| 6 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %14.3 | Tutmadı |
| 7 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %14.1 | Tutmadı |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %13.6 | Tutmadı |
| 9 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %13.4 | Tutmadı |
| 10 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %13.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %58.4 | Eksik |
| 2 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %56.6 | Tuttu |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %50.8 | Tuttu |
| 4 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %47.0 | Tutmadı |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %40.2 | Tuttu |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %39.7 | Tutmadı |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %37.5 | Tuttu |
| 8 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %35.0 | Tutmadı |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %34.2 | Tutmadı |
| 10 | 202701011300-fc-maccabi-kiryat-gat-dudu-ironi-modiin | 01.01 06.19 | 16.00 | %31.7 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %6.4 | Tutmadı |
| 2 | 202701011500-crewe-alexandra-fc-oldham-athletic-afc | 01.01 06.19 | 18.00 | %6.3 | Tutmadı |
| 3 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %6.3 | Tutmadı |
| 4 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %6.3 | Tutmadı |
| 5 | 202701011500-leyton-orient-fc-oxford-united-fc | 01.01 06.19 | 18.00 | %6.2 | Tutmadı |
| 6 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %6.1 | Eksik |
| 7 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %6.1 | Tutmadı |
| 8 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %6.1 | Tuttu |
| 9 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %6.1 | Tutmadı |
| 10 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %6.1 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %4.2 | Tutmadı |
| 2 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %4.0 | Tutmadı |
| 3 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %3.5 | Tutmadı |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %3.5 | Tutmadı |
| 5 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %3.4 | Tutmadı |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %3.4 | Tutmadı |
| 7 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %3.3 | Tutmadı |
| 8 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %3.3 | Tutmadı |
| 9 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %3.2 | Tutmadı |
| 10 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %3.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %20.8 | Tutmadı |
| 2 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %19.5 | Tutmadı |
| 3 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %19.3 | Tutmadı |
| 4 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %18.5 | Eksik |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %18.3 | Tutmadı |
| 6 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %18.1 | Tutmadı |
| 7 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %18.0 | Tutmadı |
| 8 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %18.0 | Tutmadı |
| 9 | 202701011300-fc-maccabi-kiryat-gat-dudu-ironi-modiin | 01.01 06.19 | 16.00 | %17.2 | Tutmadı |
| 10 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %16.8 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %22.2 | Tutmadı |
| 2 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %18.1 | Tutmadı |
| 3 | 202701011500-west-brom-stoke | 01.01 06.19 | 18.00 | %17.7 | Tutmadı |
| 4 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %17.3 | Eksik |
| 5 | 202701011500-bromley-fc-stevenage-fc | 01.01 06.19 | 18.00 | %17.2 | Tutmadı |
| 6 | 202701011500-port-vale-fc-fleetwood-town-fc | 01.01 06.19 | 18.00 | %17.2 | Tutmadı |
| 7 | 202701011500-accrington-stanley-fc-shrewsbury-town-fc | 01.01 06.19 | 18.00 | %17.1 | Tutmadı |
| 8 | 202701011300-hapoel-kfar-saba-maccabi-herzliya | 01.01 06.19 | 16.00 | %16.8 | Tuttu |
| 9 | 202701011430-briton-ferry-haverfordwest-county | 01.01 10.13 | 17.30 | %16.7 | Tutmadı |
| 10 | 202701011500-wrexham-afc-bolton-wanderers-fc | 01.01 06.19 | 18.00 | %16.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %19.4 | Tutmadı |
| 2 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %18.6 | Tutmadı |
| 3 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %16.2 | Tutmadı |
| 4 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %16.0 | Tutmadı |
| 5 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %16.0 | Tutmadı |
| 6 | 202701011500-bromley-fc-stevenage-fc | 01.01 06.19 | 18.00 | %15.6 | Tutmadı |
| 7 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %15.1 | Tutmadı |
| 8 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %15.0 | Tutmadı |
| 9 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %14.7 | Tutmadı |
| 10 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %14.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %4.4 | Tutmadı |
| 2 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %4.3 | Eksik |
| 3 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %4.1 | Tuttu |
| 4 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %4.0 | Tuttu |
| 5 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %4.0 | Tutmadı |
| 6 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %3.9 | Tutmadı |
| 7 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %3.7 | Tutmadı |
| 8 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %3.6 | Tutmadı |
| 9 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %3.6 | Tutmadı |
| 10 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %3.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %6.2 | Tutmadı |
| 2 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %6.1 | Tutmadı |
| 3 | 202701011500-crewe-alexandra-fc-oldham-athletic-afc | 01.01 06.19 | 18.00 | %6.1 | Tutmadı |
| 4 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %6.0 | Tutmadı |
| 5 | 202701011500-leyton-orient-fc-oxford-united-fc | 01.01 06.19 | 18.00 | %6.0 | Tutmadı |
| 6 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %5.9 | Tutmadı |
| 7 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %5.9 | Eksik |
| 8 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %5.9 | Tutmadı |
| 9 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %5.9 | Tutmadı |
| 10 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %5.9 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %36.6 | Tuttu |
| 2 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %35.5 | Tuttu |
| 3 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %30.5 | Tuttu |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %27.5 | Tutmadı |
| 5 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %27.3 | Tutmadı |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %25.3 | Tutmadı |
| 7 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %24.3 | Tuttu |
| 8 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %24.3 | Tutmadı |
| 9 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %24.3 | Tuttu |
| 10 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %23.3 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2027-01-01

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 21 | 21 | 0 | 18 / 21 | %85.7 | %65.4 – %95.0 | %81.7 | %41.7 | 0.0970 |
| MS 1 | 3 | 21 | 63 | 1 | 53 / 62 | %85.5 | %74.7 – %92.2 | %76.7 | %41.7 | 0.1369 |
| MS 1 | 5 | 21 | 105 | 1 | 76 / 104 | %73.1 | %63.8 – %80.7 | %70.7 | %41.7 | 0.1668 |
| MS 1 | 10 | 17 | 170 | 6 | 116 / 164 | %70.7 | %63.4 – %77.2 | %68.2 | %41.7 | 0.1756 |
| MS X | 1 | 21 | 21 | 2 | 9 / 19 | %47.4 | %27.3 – %68.3 | %32.9 | %26.8 | 0.2691 |
| MS X | 3 | 21 | 63 | 6 | 24 / 57 | %42.1 | %30.2 – %55.0 | %31.2 | %26.8 | 0.2533 |
| MS X | 5 | 21 | 105 | 10 | 39 / 95 | %41.1 | %31.7 – %51.1 | %29.8 | %26.8 | 0.2512 |
| MS X | 10 | 17 | 170 | 11 | 62 / 159 | %39.0 | %31.8 – %46.7 | %29.1 | %26.6 | 0.2450 |
| MS 2 | 1 | 21 | 21 | 1 | 16 / 20 | %80.0 | %58.4 – %91.9 | %77.6 | %31.5 | 0.1325 |
| MS 2 | 3 | 21 | 63 | 2 | 42 / 61 | %68.9 | %56.4 – %79.1 | %69.9 | %31.5 | 0.1664 |
| MS 2 | 5 | 21 | 105 | 5 | 59 / 100 | %59.0 | %49.2 – %68.1 | %63.2 | %31.5 | 0.1753 |
| MS 2 | 10 | 17 | 170 | 6 | 91 / 164 | %55.5 | %47.8 – %62.9 | %59.8 | %31.7 | 0.2097 |
| 2.5 Üst | 1 | 21 | 21 | 0 | 16 / 21 | %76.2 | %54.9 – %89.4 | %75.5 | %54.7 | 0.1875 |
| 2.5 Üst | 3 | 20 | 60 | 2 | 42 / 58 | %72.4 | %59.8 – %82.2 | %71.2 | %54.5 | 0.2022 |
| 2.5 Üst | 5 | 19 | 95 | 2 | 63 / 93 | %67.7 | %57.7 – %76.4 | %69.0 | %54.5 | 0.2167 |
| 2.5 Üst | 10 | 16 | 160 | 5 | 102 / 155 | %65.8 | %58.0 – %72.8 | %67.6 | %54.1 | 0.2195 |
| KG Var | 1 | 21 | 21 | 2 | 10 / 19 | %52.6 | %31.7 – %72.7 | %66.6 | %53.7 | 0.2684 |
| KG Var | 3 | 20 | 60 | 5 | 33 / 55 | %60.0 | %46.8 – %71.9 | %64.1 | %53.5 | 0.2346 |
| KG Var | 5 | 19 | 95 | 4 | 50 / 91 | %54.9 | %44.7 – %64.8 | %62.7 | %53.5 | 0.2533 |
| KG Var | 10 | 16 | 160 | 7 | 96 / 153 | %62.7 | %54.9 – %70.0 | %61.9 | %53.5 | 0.2367 |
| 2.5 Üst & KG Var | 1 | 21 | 21 | 2 | 11 / 19 | %57.9 | %36.3 – %76.9 | %57.4 | %40.6 | 0.2466 |
| 2.5 Üst & KG Var | 3 | 20 | 60 | 4 | 29 / 56 | %51.8 | %39.0 – %64.3 | %54.7 | %40.4 | 0.2527 |
| 2.5 Üst & KG Var | 5 | 19 | 95 | 4 | 44 / 91 | %48.4 | %38.4 – %58.5 | %53.2 | %40.4 | 0.2553 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 6 | 78 / 154 | %50.6 | %42.8 – %58.4 | %52.4 | %40.1 | 0.2529 |
| MS 1 & 2.5 Üst | 1 | 21 | 21 | 0 | 14 / 21 | %66.7 | %45.4 – %82.8 | %59.3 | %24.9 | 0.2271 |
| MS 1 & 2.5 Üst | 3 | 20 | 60 | 1 | 32 / 59 | %54.2 | %41.7 – %66.3 | %52.4 | %25.0 | 0.2350 |
| MS 1 & 2.5 Üst | 5 | 19 | 95 | 1 | 46 / 94 | %48.9 | %39.1 – %58.9 | %48.7 | %25.0 | 0.2313 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 6 | 66 / 154 | %42.9 | %35.3 – %50.8 | %45.6 | %24.5 | 0.2156 |
| MS X & 2.5 Üst | 1 | 21 | 21 | 2 | 4 / 19 | %21.1 | %8.5 – %43.3 | %10.3 | %8.2 | 0.1762 |
| MS X & 2.5 Üst | 3 | 20 | 60 | 5 | 6 / 55 | %10.9 | %5.1 – %21.8 | %9.5 | %8.0 | 0.0960 |
| MS X & 2.5 Üst | 5 | 19 | 95 | 4 | 11 / 91 | %12.1 | %6.9 – %20.4 | %9.1 | %8.1 | 0.1057 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 8 | 18 / 152 | %11.8 | %7.6 – %17.9 | %8.7 | %8.1 | 0.1039 |
| MS 2 & 2.5 Üst | 1 | 21 | 21 | 0 | 16 / 21 | %76.2 | %54.9 – %89.4 | %54.0 | %21.6 | 0.2251 |
| MS 2 & 2.5 Üst | 3 | 20 | 60 | 1 | 30 / 59 | %50.8 | %38.4 – %63.2 | %46.9 | %21.5 | 0.1927 |
| MS 2 & 2.5 Üst | 5 | 19 | 95 | 1 | 45 / 94 | %47.9 | %38.1 – %57.9 | %42.3 | %21.4 | 0.1988 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 5 | 65 / 155 | %41.9 | %34.5 – %49.8 | %37.8 | %21.5 | 0.2031 |
| İY 1 | 1 | 21 | 21 | 0 | 16 / 21 | %76.2 | %54.9 – %89.4 | %63.7 | %36.9 | 0.1888 |
| İY 1 | 3 | 21 | 63 | 1 | 42 / 62 | %67.7 | %55.4 – %78.0 | %58.5 | %36.9 | 0.2319 |
| İY 1 | 5 | 21 | 105 | 1 | 62 / 104 | %59.6 | %50.0 – %68.5 | %53.7 | %36.9 | 0.2268 |
| İY 1 | 10 | 17 | 170 | 5 | 94 / 165 | %57.0 | %49.3 – %64.3 | %51.5 | %36.8 | 0.2305 |
| İY X | 1 | 21 | 21 | 2 | 10 / 19 | %52.6 | %31.7 – %72.7 | %48.7 | %36.2 | 0.2312 |
| İY X | 3 | 21 | 63 | 6 | 34 / 57 | %59.6 | %46.7 – %71.4 | %46.9 | %36.2 | 0.2462 |
| İY X | 5 | 21 | 105 | 13 | 46 / 92 | %50.0 | %40.0 – %60.0 | %45.5 | %36.2 | 0.2422 |
| İY X | 10 | 17 | 170 | 16 | 71 / 154 | %46.1 | %38.4 – %54.0 | %44.5 | %36.1 | 0.2380 |
| İY 2 | 1 | 21 | 21 | 1 | 15 / 20 | %75.0 | %53.1 – %88.8 | %59.5 | %27.0 | 0.1621 |
| İY 2 | 3 | 21 | 63 | 2 | 36 / 61 | %59.0 | %46.5 – %70.5 | %52.2 | %27.0 | 0.2050 |
| İY 2 | 5 | 21 | 105 | 6 | 49 / 99 | %49.5 | %39.9 – %59.2 | %47.1 | %27.0 | 0.2048 |
| İY 2 | 10 | 17 | 170 | 8 | 75 / 162 | %46.3 | %38.8 – %54.0 | %44.4 | %27.1 | 0.2176 |
| İY 1.5 Üst | 1 | 21 | 21 | 0 | 11 / 21 | %52.4 | %32.4 – %71.7 | %53.3 | %35.4 | 0.2447 |
| İY 1.5 Üst | 3 | 20 | 60 | 1 | 31 / 59 | %52.5 | %40.0 – %64.7 | %49.5 | %35.5 | 0.2457 |
| İY 1.5 Üst | 5 | 19 | 95 | 2 | 46 / 93 | %49.5 | %39.5 – %59.4 | %47.7 | %35.7 | 0.2552 |
| İY 1.5 Üst | 10 | 16 | 160 | 6 | 64 / 154 | %41.6 | %34.1 – %49.5 | %46.5 | %35.1 | 0.2387 |
| İY KG Var | 1 | 21 | 21 | 2 | 4 / 19 | %21.1 | %8.5 – %43.3 | %28.5 | %17.8 | 0.1651 |
| İY KG Var | 3 | 20 | 60 | 5 | 18 / 55 | %32.7 | %21.8 – %45.9 | %27.0 | %17.9 | 0.2288 |
| İY KG Var | 5 | 19 | 95 | 5 | 22 / 90 | %24.4 | %16.7 – %34.2 | %26.2 | %17.9 | 0.1834 |
| İY KG Var | 10 | 16 | 160 | 7 | 37 / 153 | %24.2 | %18.1 – %31.5 | %25.6 | %17.7 | 0.1816 |
| İki Yarıda KG Var | 1 | 21 | 21 | 2 | 2 / 19 | %10.5 | %2.9 – %31.4 | %11.2 | %5.3 | 0.0898 |
| İki Yarıda KG Var | 3 | 20 | 60 | 5 | 7 / 55 | %12.7 | %6.3 – %24.0 | %10.1 | %5.3 | 0.1122 |
| İki Yarıda KG Var | 5 | 19 | 95 | 5 | 8 / 90 | %8.9 | %4.6 – %16.6 | %9.5 | %5.3 | 0.0809 |
| İki Yarıda KG Var | 10 | 16 | 160 | 7 | 11 / 153 | %7.2 | %4.1 – %12.4 | %9.0 | %5.5 | 0.0674 |
| 5.5 Üst | 1 | 21 | 21 | 0 | 6 / 21 | %28.6 | %13.8 – %50.0 | %21.0 | %9.0 | 0.2073 |
| 5.5 Üst | 3 | 20 | 60 | 2 | 13 / 58 | %22.4 | %13.6 – %34.7 | %17.5 | %9.0 | 0.1699 |
| 5.5 Üst | 5 | 19 | 95 | 2 | 18 / 93 | %19.4 | %12.6 – %28.5 | %15.8 | %9.1 | 0.1505 |
| 5.5 Üst | 10 | 16 | 160 | 5 | 27 / 155 | %17.4 | %12.3 – %24.2 | %14.5 | %9.1 | 0.1419 |
| İY 1 & İY 1.5 Üst | 1 | 13 | 13 | 0 | 6 / 13 | %46.2 | %23.2 – %70.9 | %30.2 | %13.6 | 0.2544 |
| İY 1 & İY 1.5 Üst | 3 | 12 | 36 | 1 | 9 / 35 | %25.7 | %14.2 – %42.1 | %24.8 | %13.8 | 0.1764 |
| İY 1 & İY 1.5 Üst | 5 | 11 | 55 | 2 | 12 / 53 | %22.6 | %13.5 – %35.5 | %22.6 | %13.9 | 0.1632 |
| İY 1 & İY 1.5 Üst | 10 | 8 | 80 | 6 | 17 / 74 | %23.0 | %14.9 – %33.7 | %21.1 | %12.5 | 0.1711 |
| İY X & İY 1.5 Üst | 1 | 13 | 13 | 0 | 0 / 13 | %0.0 | %0.0 – %22.8 | %14.0 | %9.5 | 0.0196 |
| İY X & İY 1.5 Üst | 3 | 12 | 36 | 3 | 3 / 33 | %9.1 | %3.1 – %23.6 | %13.2 | %9.6 | 0.0864 |
| İY X & İY 1.5 Üst | 5 | 11 | 55 | 3 | 3 / 52 | %5.8 | %2.0 – %15.6 | %12.8 | %9.7 | 0.0604 |
| İY X & İY 1.5 Üst | 10 | 8 | 80 | 4 | 9 / 76 | %11.8 | %6.4 – %21.0 | %12.7 | %9.5 | 0.1055 |
| İY 2 & İY 1.5 Üst | 1 | 13 | 13 | 0 | 5 / 13 | %38.5 | %17.7 – %64.5 | %24.9 | %12.7 | 0.2100 |
| İY 2 & İY 1.5 Üst | 3 | 12 | 36 | 1 | 10 / 35 | %28.6 | %16.3 – %45.1 | %20.3 | %12.8 | 0.1872 |
| İY 2 & İY 1.5 Üst | 5 | 11 | 55 | 0 | 15 / 55 | %27.3 | %17.3 – %40.2 | %17.8 | %13.0 | 0.1838 |
| İY 2 & İY 1.5 Üst | 10 | 8 | 80 | 5 | 18 / 75 | %24.0 | %15.8 – %34.8 | %16.2 | %13.0 | 0.1700 |
| İY/MS 1/1 | 1 | 21 | 21 | 0 | 15 / 21 | %71.4 | %50.0 – %86.2 | %60.4 | %27.1 | 0.1920 |
| İY/MS 1/1 | 3 | 21 | 63 | 1 | 40 / 62 | %64.5 | %52.1 – %75.3 | %54.5 | %27.1 | 0.2456 |
| İY/MS 1/1 | 5 | 21 | 105 | 1 | 58 / 104 | %55.8 | %46.2 – %64.9 | %49.0 | %27.1 | 0.2318 |
| İY/MS 1/1 | 10 | 17 | 170 | 5 | 82 / 165 | %49.7 | %42.2 – %57.2 | %46.3 | %26.9 | 0.2288 |
| İY/MS 1/0 | 1 | 21 | 21 | 1 | 2 / 20 | %10.0 | %2.8 – %30.1 | %6.2 | %6.4 | 0.0912 |
| İY/MS 1/0 | 3 | 21 | 63 | 6 | 4 / 57 | %7.0 | %2.8 – %16.7 | %6.1 | %6.4 | 0.0652 |
| İY/MS 1/0 | 5 | 21 | 105 | 7 | 7 / 98 | %7.1 | %3.5 – %14.0 | %6.0 | %6.4 | 0.0664 |
| İY/MS 1/0 | 10 | 17 | 170 | 13 | 11 / 157 | %7.0 | %4.0 – %12.1 | %6.0 | %6.4 | 0.0653 |
| İY/MS 1/2 | 1 | 21 | 21 | 3 | 2 / 18 | %11.1 | %3.1 – %32.8 | %4.5 | %3.4 | 0.1023 |
| İY/MS 1/2 | 3 | 21 | 63 | 6 | 2 / 57 | %3.5 | %1.0 – %11.9 | %4.1 | %3.4 | 0.0334 |
| İY/MS 1/2 | 5 | 21 | 105 | 7 | 3 / 98 | %3.1 | %1.0 – %8.6 | %3.8 | %3.4 | 0.0293 |
| İY/MS 1/2 | 10 | 17 | 170 | 9 | 5 / 161 | %3.1 | %1.3 – %7.1 | %3.8 | %3.5 | 0.0299 |
| İY/MS 0/1 | 1 | 21 | 21 | 1 | 4 / 20 | %20.0 | %8.1 – %41.6 | %20.8 | %12.0 | 0.1587 |
| İY/MS 0/1 | 3 | 21 | 63 | 3 | 13 / 60 | %21.7 | %13.1 – %33.6 | %20.0 | %12.0 | 0.1685 |
| İY/MS 0/1 | 5 | 21 | 105 | 6 | 17 / 99 | %17.2 | %11.0 – %25.8 | %19.0 | %12.0 | 0.1395 |
| İY/MS 0/1 | 10 | 17 | 170 | 9 | 30 / 161 | %18.6 | %13.4 – %25.4 | %18.7 | %12.4 | 0.1503 |
| İY/MS 0/0 | 1 | 21 | 21 | 1 | 6 / 20 | %30.0 | %14.5 – %51.9 | %21.9 | %14.5 | 0.2092 |
| İY/MS 0/0 | 3 | 21 | 63 | 5 | 19 / 58 | %32.8 | %22.1 – %45.6 | %20.2 | %14.5 | 0.2342 |
| İY/MS 0/0 | 5 | 21 | 105 | 11 | 25 / 94 | %26.6 | %18.7 – %36.3 | %18.9 | %14.5 | 0.1983 |
| İY/MS 0/0 | 10 | 17 | 170 | 16 | 29 / 154 | %18.8 | %13.4 – %25.7 | %18.1 | %14.1 | 0.1478 |
| İY/MS 0/2 | 1 | 21 | 21 | 0 | 3 / 21 | %14.3 | %5.0 – %34.6 | %21.2 | %9.6 | 0.1294 |
| İY/MS 0/2 | 3 | 21 | 63 | 2 | 11 / 61 | %18.0 | %10.4 – %29.5 | %19.7 | %9.6 | 0.1483 |
| İY/MS 0/2 | 5 | 21 | 105 | 5 | 17 / 100 | %17.0 | %10.9 – %25.5 | %18.4 | %9.6 | 0.1406 |
| İY/MS 0/2 | 10 | 17 | 170 | 11 | 23 / 159 | %14.5 | %9.8 – %20.8 | %18.1 | %9.6 | 0.1235 |
| İY/MS 2/1 | 1 | 21 | 21 | 0 | 0 / 21 | %0.0 | %0.0 – %15.5 | %4.3 | %2.8 | 0.0019 |
| İY/MS 2/1 | 3 | 21 | 63 | 1 | 2 / 62 | %3.2 | %0.9 – %11.0 | %4.1 | %2.8 | 0.0319 |
| İY/MS 2/1 | 5 | 21 | 105 | 3 | 5 / 102 | %4.9 | %2.1 – %11.0 | %3.9 | %2.8 | 0.0473 |
| İY/MS 2/1 | 10 | 17 | 170 | 8 | 4 / 162 | %2.5 | %1.0 – %6.2 | %3.9 | %2.6 | 0.0243 |
| İY/MS 2/0 | 1 | 21 | 21 | 1 | 1 / 20 | %5.0 | %0.9 – %23.6 | %6.0 | %5.6 | 0.0474 |
| İY/MS 2/0 | 3 | 21 | 63 | 5 | 4 / 58 | %6.9 | %2.7 – %16.4 | %5.9 | %5.6 | 0.0641 |
| İY/MS 2/0 | 5 | 21 | 105 | 7 | 7 / 98 | %7.1 | %3.5 – %14.0 | %5.8 | %5.6 | 0.0661 |
| İY/MS 2/0 | 10 | 17 | 170 | 13 | 11 / 157 | %7.0 | %4.0 – %12.1 | %5.8 | %5.8 | 0.0653 |
| İY/MS 2/2 | 1 | 21 | 21 | 1 | 14 / 20 | %70.0 | %48.1 – %85.5 | %55.6 | %18.5 | 0.1777 |
| İY/MS 2/2 | 3 | 21 | 63 | 2 | 32 / 61 | %52.5 | %40.2 – %64.5 | %47.5 | %18.5 | 0.2066 |
| İY/MS 2/2 | 5 | 21 | 105 | 6 | 40 / 99 | %40.4 | %31.3 – %50.3 | %41.7 | %18.5 | 0.1860 |
| İY/MS 2/2 | 10 | 17 | 170 | 9 | 61 / 161 | %37.9 | %30.8 – %45.6 | %38.4 | %18.6 | 0.2019 |

### 2027-01-01 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %52.5 | Tuttu |
| 2 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %42.6 | Tuttu |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %37.5 | Tuttu |
| 4 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %29.4 | Tuttu |
| 5 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %26.6 | Tutmadı |

</details>

<details><summary>MS X • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %28.4 | Tutmadı |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %28.4 | Tutmadı |
| 3 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %27.2 | Tutmadı |
| 4 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %27.0 | Tutmadı |
| 5 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %23.6 | Tutmadı |

</details>

<details><summary>MS 2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %49.7 | Tuttu |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %42.3 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %35.4 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %29.1 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %20.2 | Tutmadı |

</details>

<details><summary>2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %67.5 | Tutmadı |
| 2 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %50.9 | Tuttu |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %49.5 | Tuttu |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %46.6 | Tuttu |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %44.0 | Tuttu |

</details>

<details><summary>KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %66.7 | Tutmadı |
| 2 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %56.2 | Tutmadı |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %55.3 | Tuttu |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %53.0 | Tuttu |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %48.5 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %57.2 | Tutmadı |
| 2 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %43.3 | Tutmadı |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %41.8 | Tuttu |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %39.3 | Tuttu |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %35.3 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %28.6 | Tuttu |
| 2 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %24.0 | Tuttu |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %22.3 | Tuttu |
| 4 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %19.3 | Tutmadı |
| 5 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %16.8 | Tuttu |

</details>

<details><summary>MS X &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %10.6 | Tutmadı |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %7.5 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %7.4 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %6.7 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %5.4 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %37.5 | Tutmadı |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %25.2 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %21.1 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %15.9 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %10.1 | Tutmadı |

</details>

<details><summary>İY 1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %38.3 | Tuttu |
| 2 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %32.8 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %30.3 | Tuttu |
| 4 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %25.6 | Tutmadı |
| 5 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %25.6 | Tutmadı |

</details>

<details><summary>İY X • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %43.5 | Tutmadı |
| 2 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %43.3 | Tutmadı |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %42.1 | Tutmadı |
| 4 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %41.7 | Tutmadı |
| 5 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %35.4 | Tutmadı |

</details>

<details><summary>İY 2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %38.9 | Tuttu |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %32.3 | Tuttu |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %28.0 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %23.9 | Tuttu |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %18.3 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %45.7 | Tutmadı |
| 2 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %33.7 | Tuttu |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %33.4 | Tuttu |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %31.0 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %29.4 | Tuttu |

</details>

<details><summary>İY KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %28.1 | Tutmadı |
| 2 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %20.5 | Tutmadı |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %20.3 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %18.6 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %16.6 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %10.8 | Tutmadı |
| 2 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %5.9 | Tutmadı |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %5.5 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %4.8 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %3.8 | Tutmadı |

</details>

<details><summary>5.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %13.1 | Tutmadı |
| 2 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %5.4 | Tutmadı |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %5.0 | Tuttu |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %4.2 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %3.6 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %14.2 | Tuttu |
| 2 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %11.8 | Tutmadı |
| 3 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %11.3 | Tutmadı |
| 4 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %11.2 | Tuttu |
| 5 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %8.8 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %14.6 | Tutmadı |
| 2 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %12.2 | Tutmadı |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %12.1 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %11.4 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %10.3 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %19.8 | Tutmadı |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %12.5 | Tuttu |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %10.3 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %7.8 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %5.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %31.6 | Tuttu |
| 2 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %24.9 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %21.7 | Tuttu |
| 4 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %16.6 | Tutmadı |
| 5 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %15.3 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %6.1 | Tutmadı |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %6.0 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %5.8 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %5.8 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %5.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %4.2 | Tutmadı |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %2.9 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %2.7 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %2.1 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %1.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %18.1 | Tutmadı |
| 2 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %15.0 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %13.1 | Tutmadı |
| 4 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %10.6 | Tutmadı |
| 5 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %8.7 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %17.0 | Tutmadı |
| 2 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %17.0 | Tutmadı |
| 3 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %16.5 | Tutmadı |
| 4 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %15.6 | Tutmadı |
| 5 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %11.7 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %15.1 | Tutmadı |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %15.0 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %13.0 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %11.3 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %8.4 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %2.9 | Tutmadı |
| 2 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %2.7 | Tuttu |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %2.7 | Tutmadı |
| 4 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %2.6 | Tutmadı |
| 5 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %2.1 | Tuttu |

</details>

<details><summary>İY/MS 2/0 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %5.9 | Tutmadı |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %5.8 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %5.6 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %5.6 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %5.0 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 5 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %30.5 | Tuttu |
| 2 | 202701011730-burnley-fc-sheffield-united-fc | 01.01 12.43 | 20.30 | %24.3 | Tutmadı |
| 3 | 202701011715-colwyn-bay-caernarfon-town | 01.01 12.43 | 20.15 | %19.7 | Tutmadı |
| 4 | 202701011600-al-kharitiyath-sc-al-waab-sports-club | 01.01 14.43 | 19.00 | %15.6 | Tutmadı |
| 5 | 202701012000-leeds-everton | 01.01 12.43 | 23.00 | %10.4 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 7 | 5/7 · 5/7 | 0.2012 · 0.2045 |
| 12 | 2.5 Üst | 3 | 21 | 15/21 · 15/21 | 0.2004 · 0.2015 |
| 12 | 2.5 Üst | 5 | 25 | 19/25 · 20/25 | 0.1924 · 0.1776 |
| 12 | 2.5 Üst | 10 | 50 | 31/49 · 32/50 | 0.2210 · 0.2188 |
| 12 | 2.5 Üst & KG Var | 1 | 7 | 4/7 · 3/7 | 0.2203 · 0.2256 |
| 12 | 2.5 Üst & KG Var | 3 | 21 | 11/21 · 12/21 | 0.2341 · 0.2334 |
| 12 | 2.5 Üst & KG Var | 5 | 25 | 15/24 · 15/24 | 0.2373 · 0.2353 |
| 12 | 2.5 Üst & KG Var | 10 | 50 | 26/49 · 25/49 | 0.2401 · 0.2355 |
| 12 | KG Var | 1 | 7 | 4/7 · 4/7 | 0.2292 · 0.2308 |
| 12 | KG Var | 3 | 21 | 11/20 · 11/20 | 0.2476 · 0.2426 |
| 12 | KG Var | 5 | 25 | 16/24 · 14/24 | 0.2258 · 0.2403 |
| 12 | KG Var | 10 | 50 | 29/49 · 31/49 | 0.2369 · 0.2282 |
| 18 | 2.5 Üst | 1 | 9 | 5/9 · 5/9 | 0.2527 · 0.2572 |
| 18 | 2.5 Üst | 3 | 21 | 12/21 · 12/21 | 0.2157 · 0.2165 |
| 18 | 2.5 Üst | 5 | 20 | 13/20 · 13/20 | 0.2184 · 0.2194 |
| 18 | 2.5 Üst | 10 | 20 | 13/20 · 13/20 | 0.2023 · 0.2010 |
| 18 | 2.5 Üst & KG Var | 1 | 9 | 3/9 · 3/9 | 0.2289 · 0.2339 |
| 18 | 2.5 Üst & KG Var | 3 | 21 | 7/21 · 7/21 | 0.2338 · 0.2344 |
| 18 | 2.5 Üst & KG Var | 5 | 20 | 9/20 · 9/20 | 0.2395 · 0.2413 |
| 18 | 2.5 Üst & KG Var | 10 | 20 | 11/20 · 10/20 | 0.2391 · 0.2357 |
| 18 | KG Var | 1 | 9 | 5/9 · 4/9 | 0.2250 · 0.2594 |
| 18 | KG Var | 3 | 21 | 11/21 · 12/21 | 0.2603 · 0.2486 |
| 18 | KG Var | 5 | 20 | 11/20 · 11/20 | 0.2426 · 0.2449 |
| 18 | KG Var | 10 | 20 | 14/20 · 14/20 | 0.2148 · 0.2137 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 15 | 1 | 3 | 5 |
| 12 | Gol uzmanı v1 (gölge) | 15 | 1 | 3 | 5 |
| 18 | Kapanış | 9 | 3 | 3 | 5 |
| 18 | Gol uzmanı v1 (gölge) | 9 | 3 | 3 | 5 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 5 | 0 | 19/25 | 20 | 16/20 |
| 12 | 2.5 Üst & KG Var | 48.43% | 5 | 0 | 15/24 | 24 | 15/23 |
| 12 | KG Var | 59.40% | 5 | 0 | 16/24 | 21 | 13/20 |
| 18 | 2.5 Üst | 61.68% | 4 | 1 | 13/20 | 13 | 9/13 |
| 18 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 9/20 | 14 | 7/14 |
| 18 | KG Var | 59.40% | 4 | 0 | 11/20 | 14 | 9/14 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 4/5 | 19 | 0 | 13 / 13 | 0 / 0 |
| 12 | İlk 3 | 7/7 | 21 | 0 | 11 / 11 | 0 / 0 |
| 12 | İlk 5 | 4/5 | 20 | 0 | 13 / 13 | 0 / 0 |
| 18 | Eleme | 4/4 | 14 | 1 | 7 / 7 | 1 / 1 |
| 18 | İlk 3 | 7/7 | 21 | 1 | 7 / 7 | 0 / 0 |
| 18 | İlk 5 | 4/4 | 20 | 2 | 9 / 9 | 1 / 1 |
