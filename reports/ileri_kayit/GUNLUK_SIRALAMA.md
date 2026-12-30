# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-30

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 18 | 18 | 3 | 11 / 15 | %73.3 | %48.0 – %89.1 | %85.4 | %42.6 | 0.2019 |
| MS 1 | 3 | 18 | 54 | 3 | 42 / 51 | %82.4 | %69.7 – %90.4 | %81.7 | %42.6 | 0.1373 |
| MS 1 | 5 | 18 | 90 | 4 | 65 / 86 | %75.6 | %65.5 – %83.4 | %78.0 | %42.6 | 0.1711 |
| MS 1 | 10 | 18 | 180 | 14 | 113 / 166 | %68.1 | %60.6 – %74.7 | %71.5 | %42.6 | 0.1876 |
| MS X | 1 | 18 | 18 | 3 | 6 / 15 | %40.0 | %19.8 – %64.3 | %35.0 | %25.0 | 0.2434 |
| MS X | 3 | 18 | 54 | 4 | 19 / 50 | %38.0 | %25.9 – %51.8 | %33.8 | %25.0 | 0.2384 |
| MS X | 5 | 18 | 90 | 7 | 29 / 83 | %34.9 | %25.6 – %45.7 | %33.0 | %25.0 | 0.2273 |
| MS X | 10 | 18 | 180 | 17 | 58 / 163 | %35.6 | %28.6 – %43.2 | %31.3 | %25.0 | 0.2305 |
| MS 2 | 1 | 18 | 18 | 2 | 14 / 16 | %87.5 | %64.0 – %96.5 | %82.7 | %32.3 | 0.0972 |
| MS 2 | 3 | 18 | 54 | 6 | 39 / 48 | %81.2 | %68.1 – %89.8 | %77.0 | %32.3 | 0.1399 |
| MS 2 | 5 | 18 | 90 | 6 | 61 / 84 | %72.6 | %62.3 – %81.0 | %71.4 | %32.3 | 0.1708 |
| MS 2 | 10 | 18 | 180 | 15 | 98 / 165 | %59.4 | %51.8 – %66.6 | %62.7 | %32.3 | 0.2030 |
| 2.5 Üst | 1 | 18 | 18 | 0 | 12 / 18 | %66.7 | %43.7 – %83.7 | %76.4 | %53.8 | 0.2190 |
| 2.5 Üst | 3 | 18 | 54 | 0 | 38 / 54 | %70.4 | %57.2 – %80.9 | %72.6 | %53.8 | 0.2095 |
| 2.5 Üst | 5 | 18 | 90 | 0 | 61 / 90 | %67.8 | %57.6 – %76.5 | %69.9 | %53.8 | 0.2108 |
| 2.5 Üst | 10 | 16 | 160 | 6 | 101 / 154 | %65.6 | %57.8 – %72.6 | %68.1 | %54.2 | 0.2179 |
| KG Var | 1 | 18 | 18 | 0 | 11 / 18 | %61.1 | %38.6 – %79.7 | %66.1 | %54.8 | 0.2518 |
| KG Var | 3 | 18 | 54 | 2 | 31 / 52 | %59.6 | %46.1 – %71.8 | %64.2 | %54.8 | 0.2456 |
| KG Var | 5 | 18 | 90 | 2 | 56 / 88 | %63.6 | %53.2 – %72.9 | %63.2 | %54.8 | 0.2371 |
| KG Var | 10 | 16 | 160 | 10 | 88 / 150 | %58.7 | %50.7 – %66.2 | %62.4 | %54.9 | 0.2441 |
| 2.5 Üst & KG Var | 1 | 18 | 18 | 0 | 12 / 18 | %66.7 | %43.7 – %83.7 | %56.9 | %42.3 | 0.2480 |
| 2.5 Üst & KG Var | 3 | 18 | 54 | 1 | 31 / 53 | %58.5 | %45.1 – %70.7 | %55.0 | %42.3 | 0.2526 |
| 2.5 Üst & KG Var | 5 | 18 | 90 | 2 | 49 / 88 | %55.7 | %45.3 – %65.6 | %53.6 | %42.3 | 0.2416 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 8 | 81 / 152 | %53.3 | %45.4 – %61.0 | %52.6 | %42.5 | 0.2523 |
| MS 1 & 2.5 Üst | 1 | 18 | 18 | 0 | 12 / 18 | %66.7 | %43.7 – %83.7 | %65.8 | %26.5 | 0.2215 |
| MS 1 & 2.5 Üst | 3 | 18 | 54 | 1 | 29 / 53 | %54.7 | %41.5 – %67.3 | %58.5 | %26.5 | 0.2384 |
| MS 1 & 2.5 Üst | 5 | 18 | 90 | 2 | 41 / 88 | %46.6 | %36.5 – %56.9 | %53.5 | %26.5 | 0.2241 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 6 | 64 / 154 | %41.6 | %34.1 – %49.5 | %49.1 | %26.7 | 0.2204 |
| MS X & 2.5 Üst | 1 | 18 | 18 | 0 | 2 / 18 | %11.1 | %3.1 – %32.8 | %10.1 | %7.6 | 0.0989 |
| MS X & 2.5 Üst | 3 | 18 | 54 | 3 | 3 / 51 | %5.9 | %2.0 – %15.9 | %9.6 | %7.6 | 0.0567 |
| MS X & 2.5 Üst | 5 | 18 | 90 | 3 | 9 / 87 | %10.3 | %5.5 – %18.5 | %9.2 | %7.6 | 0.0915 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 9 | 15 / 151 | %9.9 | %6.1 – %15.7 | %9.0 | %7.6 | 0.0896 |
| MS 2 & 2.5 Üst | 1 | 18 | 18 | 0 | 12 / 18 | %66.7 | %43.7 – %83.7 | %56.4 | %19.7 | 0.1826 |
| MS 2 & 2.5 Üst | 3 | 18 | 54 | 1 | 29 / 53 | %54.7 | %41.5 – %67.3 | %49.7 | %19.7 | 0.2266 |
| MS 2 & 2.5 Üst | 5 | 18 | 90 | 1 | 41 / 89 | %46.1 | %36.1 – %56.4 | %44.9 | %19.7 | 0.2148 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 4 | 60 / 156 | %38.5 | %31.2 – %46.3 | %40.3 | %19.8 | 0.2118 |
| İY 1 | 1 | 18 | 18 | 3 | 10 / 15 | %66.7 | %41.7 – %84.8 | %66.9 | %33.3 | 0.2244 |
| İY 1 | 3 | 18 | 54 | 3 | 35 / 51 | %68.6 | %55.0 – %79.7 | %62.3 | %33.3 | 0.2264 |
| İY 1 | 5 | 18 | 90 | 6 | 54 / 84 | %64.3 | %53.6 – %73.7 | %59.2 | %33.3 | 0.2245 |
| İY 1 | 10 | 18 | 180 | 15 | 89 / 165 | %53.9 | %46.3 – %61.4 | %53.9 | %33.3 | 0.2276 |
| İY X | 1 | 18 | 18 | 0 | 12 / 18 | %66.7 | %43.7 – %83.7 | %50.6 | %39.2 | 0.2347 |
| İY X | 3 | 18 | 54 | 5 | 33 / 49 | %67.3 | %53.4 – %78.8 | %49.4 | %39.2 | 0.2456 |
| İY X | 5 | 18 | 90 | 10 | 50 / 80 | %62.5 | %51.5 – %72.3 | %48.5 | %39.2 | 0.2447 |
| İY X | 10 | 18 | 180 | 24 | 84 / 156 | %53.8 | %46.0 – %61.5 | %46.8 | %39.2 | 0.2455 |
| İY 2 | 1 | 18 | 18 | 2 | 9 / 16 | %56.2 | %33.2 – %76.9 | %63.4 | %27.5 | 0.2032 |
| İY 2 | 3 | 18 | 54 | 4 | 30 / 50 | %60.0 | %46.2 – %72.4 | %56.8 | %27.5 | 0.2141 |
| İY 2 | 5 | 18 | 90 | 7 | 45 / 83 | %54.2 | %43.5 – %64.5 | %52.9 | %27.5 | 0.2188 |
| İY 2 | 10 | 18 | 180 | 16 | 78 / 164 | %47.6 | %40.1 – %55.2 | %46.2 | %27.5 | 0.2217 |
| İY 1.5 Üst | 1 | 18 | 18 | 0 | 9 / 18 | %50.0 | %29.0 – %71.0 | %54.1 | %36.8 | 0.2650 |
| İY 1.5 Üst | 3 | 18 | 54 | 1 | 26 / 53 | %49.1 | %36.1 – %62.1 | %50.5 | %36.8 | 0.2542 |
| İY 1.5 Üst | 5 | 18 | 90 | 2 | 38 / 88 | %43.2 | %33.3 – %53.6 | %48.2 | %36.8 | 0.2470 |
| İY 1.5 Üst | 10 | 16 | 160 | 8 | 63 / 152 | %41.4 | %33.9 – %49.4 | %46.6 | %37.0 | 0.2450 |
| İY KG Var | 1 | 18 | 18 | 2 | 5 / 16 | %31.2 | %14.2 – %55.6 | %28.0 | %21.1 | 0.2283 |
| İY KG Var | 3 | 18 | 54 | 4 | 14 / 50 | %28.0 | %17.5 – %41.7 | %26.8 | %21.1 | 0.2095 |
| İY KG Var | 5 | 18 | 90 | 5 | 21 / 85 | %24.7 | %16.8 – %34.8 | %26.0 | %21.1 | 0.1864 |
| İY KG Var | 10 | 16 | 160 | 13 | 36 / 147 | %24.5 | %18.2 – %32.0 | %25.5 | %21.2 | 0.1877 |
| İki Yarıda KG Var | 1 | 18 | 18 | 2 | 2 / 16 | %12.5 | %3.5 – %36.0 | %10.8 | %6.0 | 0.1119 |
| İki Yarıda KG Var | 3 | 18 | 54 | 4 | 4 / 50 | %8.0 | %3.2 – %18.8 | %9.9 | %6.0 | 0.0750 |
| İki Yarıda KG Var | 5 | 18 | 90 | 5 | 8 / 85 | %9.4 | %4.8 – %17.5 | %9.4 | %6.0 | 0.0856 |
| İki Yarıda KG Var | 10 | 16 | 160 | 13 | 11 / 147 | %7.5 | %4.2 – %12.9 | %9.0 | %6.0 | 0.0701 |
| 5.5 Üst | 1 | 18 | 18 | 0 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.8 | %7.7 | 0.1482 |
| 5.5 Üst | 3 | 18 | 54 | 0 | 12 / 54 | %22.2 | %13.2 – %34.9 | %18.3 | %7.7 | 0.1728 |
| 5.5 Üst | 5 | 18 | 90 | 0 | 14 / 90 | %15.6 | %9.5 – %24.4 | %16.3 | %7.7 | 0.1275 |
| 5.5 Üst | 10 | 16 | 160 | 6 | 22 / 154 | %14.3 | %9.6 – %20.7 | %14.6 | %7.8 | 0.1181 |
| İY 1 & İY 1.5 Üst | 1 | 11 | 11 | 0 | 3 / 11 | %27.3 | %9.7 – %56.6 | %35.8 | %13.3 | 0.1849 |
| İY 1 & İY 1.5 Üst | 3 | 11 | 33 | 1 | 8 / 32 | %25.0 | %13.3 – %42.1 | %30.4 | %13.3 | 0.1777 |
| İY 1 & İY 1.5 Üst | 5 | 11 | 55 | 1 | 8 / 54 | %14.8 | %7.7 – %26.6 | %26.6 | %13.3 | 0.1264 |
| İY 1 & İY 1.5 Üst | 10 | 9 | 90 | 6 | 14 / 84 | %16.7 | %10.2 – %26.1 | %24.6 | %13.2 | 0.1411 |
| İY X & İY 1.5 Üst | 1 | 11 | 11 | 0 | 1 / 11 | %9.1 | %1.6 – %37.7 | %14.0 | %10.9 | 0.0864 |
| İY X & İY 1.5 Üst | 3 | 11 | 33 | 1 | 3 / 32 | %9.4 | %3.2 – %24.2 | %13.5 | %10.9 | 0.0866 |
| İY X & İY 1.5 Üst | 5 | 11 | 55 | 2 | 7 / 53 | %13.2 | %6.5 – %24.8 | %13.2 | %10.9 | 0.1149 |
| İY X & İY 1.5 Üst | 10 | 9 | 90 | 5 | 9 / 85 | %10.6 | %5.7 – %18.9 | %13.2 | %11.0 | 0.0962 |
| İY 2 & İY 1.5 Üst | 1 | 11 | 11 | 0 | 4 / 11 | %36.4 | %15.2 – %64.6 | %27.0 | %10.4 | 0.2364 |
| İY 2 & İY 1.5 Üst | 3 | 11 | 33 | 1 | 8 / 32 | %25.0 | %13.3 – %42.1 | %22.9 | %10.4 | 0.1714 |
| İY 2 & İY 1.5 Üst | 5 | 11 | 55 | 1 | 12 / 54 | %22.2 | %13.2 – %34.9 | %20.2 | %10.4 | 0.1553 |
| İY 2 & İY 1.5 Üst | 10 | 9 | 90 | 3 | 19 / 87 | %21.8 | %14.5 – %31.6 | %18.6 | %10.8 | 0.1616 |
| İY/MS 1/1 | 1 | 18 | 18 | 3 | 10 / 15 | %66.7 | %41.7 – %84.8 | %64.1 | %24.5 | 0.2268 |
| İY/MS 1/1 | 3 | 18 | 54 | 3 | 34 / 51 | %66.7 | %53.0 – %78.0 | %59.0 | %24.5 | 0.2345 |
| İY/MS 1/1 | 5 | 18 | 90 | 4 | 50 / 86 | %58.1 | %47.6 – %68.0 | %55.1 | %24.5 | 0.2335 |
| İY/MS 1/1 | 10 | 18 | 180 | 15 | 77 / 165 | %46.7 | %39.2 – %54.3 | %49.1 | %24.5 | 0.2225 |
| İY/MS 1/0 | 1 | 18 | 18 | 2 | 2 / 16 | %12.5 | %3.5 – %36.0 | %6.3 | %5.8 | 0.1130 |
| İY/MS 1/0 | 3 | 18 | 54 | 6 | 2 / 48 | %4.2 | %1.2 – %14.0 | %6.3 | %5.8 | 0.0402 |
| İY/MS 1/0 | 5 | 18 | 90 | 9 | 2 / 81 | %2.5 | %0.7 – %8.6 | %6.2 | %5.8 | 0.0254 |
| İY/MS 1/0 | 10 | 18 | 180 | 20 | 9 / 160 | %5.6 | %3.0 – %10.3 | %6.1 | %5.8 | 0.0531 |
| İY/MS 1/2 | 1 | 18 | 18 | 2 | 3 / 16 | %18.8 | %6.6 – %43.0 | %4.4 | %3.0 | 0.1730 |
| İY/MS 1/2 | 3 | 18 | 54 | 5 | 3 / 49 | %6.1 | %2.1 – %16.5 | %4.2 | %3.0 | 0.0577 |
| İY/MS 1/2 | 5 | 18 | 90 | 9 | 5 / 81 | %6.2 | %2.7 – %13.6 | %4.1 | %3.0 | 0.0581 |
| İY/MS 1/2 | 10 | 18 | 180 | 16 | 6 / 164 | %3.7 | %1.7 – %7.8 | %3.8 | %3.0 | 0.0350 |
| İY/MS 0/1 | 1 | 18 | 18 | 2 | 0 / 16 | %0.0 | %0.0 – %19.4 | %21.7 | %15.6 | 0.0471 |
| İY/MS 0/1 | 3 | 18 | 54 | 3 | 7 / 51 | %13.7 | %6.8 – %25.7 | %21.0 | %15.6 | 0.1240 |
| İY/MS 0/1 | 5 | 18 | 90 | 7 | 16 / 83 | %19.3 | %12.2 – %29.0 | %20.4 | %15.6 | 0.1569 |
| İY/MS 0/1 | 10 | 18 | 180 | 15 | 30 / 165 | %18.2 | %13.0 – %24.8 | %19.5 | %15.6 | 0.1489 |
| İY/MS 0/0 | 1 | 18 | 18 | 0 | 5 / 18 | %27.8 | %12.5 – %50.9 | %23.7 | %13.7 | 0.1991 |
| İY/MS 0/0 | 3 | 18 | 54 | 6 | 12 / 48 | %25.0 | %14.9 – %38.8 | %22.7 | %13.7 | 0.1869 |
| İY/MS 0/0 | 5 | 18 | 90 | 10 | 20 / 80 | %25.0 | %16.8 – %35.5 | %21.9 | %13.7 | 0.1874 |
| İY/MS 0/0 | 10 | 18 | 180 | 23 | 39 / 157 | %24.8 | %18.7 – %32.1 | %20.1 | %13.7 | 0.1877 |
| İY/MS 0/2 | 1 | 18 | 18 | 1 | 2 / 17 | %11.8 | %3.3 – %34.3 | %22.1 | %9.9 | 0.1177 |
| İY/MS 0/2 | 3 | 18 | 54 | 7 | 10 / 47 | %21.3 | %12.0 – %34.9 | %21.1 | %9.9 | 0.1693 |
| İY/MS 0/2 | 5 | 18 | 90 | 8 | 17 / 82 | %20.7 | %13.4 – %30.7 | %20.4 | %9.9 | 0.1661 |
| İY/MS 0/2 | 10 | 18 | 180 | 18 | 32 / 162 | %19.8 | %14.4 – %26.6 | %19.1 | %9.9 | 0.1590 |
| İY/MS 2/1 | 1 | 18 | 18 | 2 | 0 / 16 | %0.0 | %0.0 – %19.4 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 18 | 54 | 9 | 1 / 45 | %2.2 | %0.4 – %11.6 | %4.3 | %2.6 | 0.0221 |
| İY/MS 2/1 | 5 | 18 | 90 | 11 | 1 / 79 | %1.3 | %0.2 – %6.8 | %4.2 | %2.6 | 0.0133 |
| İY/MS 2/1 | 10 | 18 | 180 | 19 | 6 / 161 | %3.7 | %1.7 – %7.9 | %4.0 | %2.6 | 0.0359 |
| İY/MS 2/0 | 1 | 18 | 18 | 2 | 1 / 16 | %6.2 | %1.1 – %28.3 | %6.1 | %5.6 | 0.0582 |
| İY/MS 2/0 | 3 | 18 | 54 | 6 | 4 / 48 | %8.3 | %3.3 – %19.6 | %6.0 | %5.6 | 0.0766 |
| İY/MS 2/0 | 5 | 18 | 90 | 8 | 4 / 82 | %4.9 | %1.9 – %11.9 | %6.0 | %5.6 | 0.0463 |
| İY/MS 2/0 | 10 | 18 | 180 | 20 | 9 / 160 | %5.6 | %3.0 – %10.3 | %5.9 | %5.6 | 0.0530 |
| İY/MS 2/2 | 1 | 18 | 18 | 2 | 9 / 16 | %56.2 | %33.2 – %76.9 | %60.4 | %19.3 | 0.1943 |
| İY/MS 2/2 | 3 | 18 | 54 | 5 | 27 / 49 | %55.1 | %41.3 – %68.1 | %53.3 | %19.3 | 0.2221 |
| İY/MS 2/2 | 5 | 18 | 90 | 7 | 40 / 83 | %48.2 | %37.8 – %58.8 | %48.3 | %19.3 | 0.2177 |
| İY/MS 2/2 | 10 | 18 | 180 | 17 | 64 / 163 | %39.3 | %32.1 – %46.9 | %40.5 | %19.3 | 0.2084 |

### 2026-12-30 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %72.0 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %69.3 | Tuttu |
| 3 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %69.2 | Tutmadı |
| 4 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %69.2 | Tuttu |
| 5 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %65.8 | Tutmadı |
| 6 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %62.5 | Tutmadı |
| 7 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %60.6 | Tuttu |
| 8 | 202612301230-team-fc-dayrout | 30.12 07.37 | 15.30 | %56.4 | Eksik |
| 9 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %52.7 | Tuttu |
| 10 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %49.5 | Tuttu |

</details>

<details><summary>MS X • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %35.2 | Tutmadı |
| 2 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %34.7 | Tutmadı |
| 3 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %33.3 | Tutmadı |
| 4 | 202612301230-fc-masar-haras-el-hodood | 30.12 07.37 | 15.30 | %33.3 | Tutmadı |
| 5 | 202612301230-baladeyet-al-mahalla-proxy-work-club | 30.12 07.37 | 15.30 | %31.7 | Tuttu |
| 6 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %30.9 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %30.5 | Eksik |
| 8 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %30.0 | Tuttu |
| 9 | 202612301240-dhamk-al-jabalain | 30.12 08.37 | 15.40 | %29.9 | Eksik |
| 10 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %29.9 | Tuttu |

</details>

<details><summary>MS 2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %51.8 | Tuttu |
| 2 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %51.3 | Tutmadı |
| 3 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %49.5 | Eksik |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %47.5 | Tutmadı |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %42.9 | Tutmadı |
| 6 | 202612301240-dhamk-al-jabalain | 30.12 08.37 | 15.40 | %42.6 | Eksik |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %42.5 | Eksik |
| 8 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %35.7 | Tutmadı |
| 9 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %35.4 | Tutmadı |
| 10 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %33.0 | Eksik |

</details>

<details><summary>2.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %59.5 | Tutmadı |
| 2 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %57.0 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %57.0 | Tuttu |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %50.5 | Tutmadı |
| 5 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %44.2 | Tutmadı |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %40.8 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %40.5 | Eksik |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %26.5 | Tutmadı |

</details>

<details><summary>KG Var • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %55.0 | Tutmadı |
| 2 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %52.0 | Tuttu |
| 3 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %51.9 | Tutmadı |
| 4 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %49.9 | Tuttu |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %48.7 | Tuttu |
| 6 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %48.7 | Eksik |
| 7 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %47.6 | Tutmadı |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %37.0 | Tutmadı |

</details>

<details><summary>2.5 Üst &amp; KG Var • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %43.1 | Tutmadı |
| 2 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %42.0 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %40.6 | Tuttu |
| 4 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %38.7 | Tutmadı |
| 5 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %37.6 | Tutmadı |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %34.2 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %34.0 | Eksik |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %21.8 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %47.3 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %47.0 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %45.5 | Tuttu |
| 4 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %18.4 | Tutmadı |
| 5 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %16.2 | Tutmadı |
| 6 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %14.3 | Tutmadı |
| 7 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %13.2 | Tutmadı |
| 8 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %13.1 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %7.3 | Tutmadı |
| 2 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %6.5 | Tutmadı |
| 3 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %5.6 | Eksik |
| 4 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %5.6 | Tutmadı |
| 5 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %5.3 | Tutmadı |
| 6 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %5.0 | Tutmadı |
| 7 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %4.5 | Tutmadı |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %3.1 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %28.9 | Tutmadı |
| 2 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %22.1 | Tutmadı |
| 3 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %21.8 | Eksik |
| 4 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %19.3 | Tutmadı |
| 5 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %7.3 | Tutmadı |
| 6 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %7.1 | Tutmadı |
| 7 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %6.5 | Tutmadı |
| 8 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %5.2 | Tutmadı |

</details>

<details><summary>İY 1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %52.6 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %50.9 | Tuttu |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %50.6 | Tuttu |
| 4 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %50.4 | Tutmadı |
| 5 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %46.8 | Tutmadı |
| 6 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %45.8 | Tutmadı |
| 7 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %42.5 | Tuttu |
| 8 | 202612301230-team-fc-dayrout | 30.12 07.37 | 15.30 | %39.8 | Eksik |
| 9 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %36.7 | Tutmadı |
| 10 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %34.3 | Tutmadı |

</details>

<details><summary>İY X • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %52.6 | Tuttu |
| 2 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %50.6 | Tuttu |
| 3 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %49.3 | Tuttu |
| 4 | 202612301230-fc-masar-haras-el-hodood | 30.12 07.37 | 15.30 | %48.8 | Tutmadı |
| 5 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %48.4 | Tutmadı |
| 6 | 202612301230-baladeyet-al-mahalla-proxy-work-club | 30.12 07.37 | 15.30 | %47.9 | Tuttu |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %46.2 | Eksik |
| 8 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %46.0 | Tutmadı |
| 9 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %45.7 | Eksik |
| 10 | 202612301230-team-fc-dayrout | 30.12 07.37 | 15.30 | %45.2 | Eksik |

</details>

<details><summary>İY 2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %37.2 | Tutmadı |
| 2 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %36.3 | Tutmadı |
| 3 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %35.2 | Tutmadı |
| 4 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %34.8 | Eksik |
| 5 | 202612301240-dhamk-al-jabalain | 30.12 08.37 | 15.40 | %31.4 | Eksik |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %31.0 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %30.8 | Eksik |
| 8 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %27.5 | Tutmadı |
| 9 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %27.2 | Eksik |
| 10 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %26.5 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %40.0 | Tutmadı |
| 2 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %38.2 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %38.2 | Tuttu |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %33.4 | Tutmadı |
| 5 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %29.4 | Tutmadı |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %27.2 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %27.0 | Eksik |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %18.6 | Tutmadı |

</details>

<details><summary>İY KG Var • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %20.0 | Tutmadı |
| 2 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %19.9 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %18.7 | Tutmadı |
| 4 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %17.9 | Tutmadı |
| 5 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %17.8 | Tutmadı |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %16.3 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %16.2 | Eksik |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %10.9 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %5.5 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %5.4 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %4.7 | Tutmadı |
| 4 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %4.5 | Tutmadı |
| 5 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %4.2 | Tutmadı |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %3.6 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %3.6 | Eksik |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %1.6 | Tutmadı |

</details>

<details><summary>5.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %8.7 | Tutmadı |
| 2 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %7.6 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %7.6 | Tutmadı |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %5.2 | Tutmadı |
| 5 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %3.6 | Tutmadı |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %2.8 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %2.8 | Eksik |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %0.9 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %25.4 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %25.0 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %24.1 | Tuttu |
| 4 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %9.0 | Tutmadı |
| 5 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %7.7 | Tutmadı |
| 6 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %7.5 | Tutmadı |
| 7 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %6.4 | Tutmadı |
| 8 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %6.4 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %11.9 | Tutmadı |
| 2 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %11.2 | Tutmadı |
| 3 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %10.7 | Tutmadı |
| 4 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %10.4 | Tutmadı |
| 5 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %10.4 | Eksik |
| 6 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %10.3 | Tutmadı |
| 7 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %9.7 | Tutmadı |
| 8 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %7.7 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 8 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %14.1 | Tutmadı |
| 2 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %10.4 | Tutmadı |
| 3 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %10.2 | Eksik |
| 4 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %9.2 | Tutmadı |
| 5 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %4.3 | Tutmadı |
| 6 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %3.8 | Tutmadı |
| 7 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %3.2 | Tutmadı |
| 8 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %3.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %48.0 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %45.7 | Tuttu |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %45.4 | Tuttu |
| 4 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %45.4 | Tutmadı |
| 5 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %41.8 | Tutmadı |
| 6 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %39.8 | Tutmadı |
| 7 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %37.2 | Tuttu |
| 8 | 202612301230-team-fc-dayrout | 30.12 07.37 | 15.30 | %34.0 | Eksik |
| 9 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %30.9 | Tutmadı |
| 10 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %28.5 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %6.1 | Tutmadı |
| 2 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %6.0 | Eksik |
| 3 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %6.0 | Tutmadı |
| 4 | 202612301240-dhamk-al-jabalain | 30.12 08.37 | 15.40 | %5.9 | Eksik |
| 5 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %5.9 | Tutmadı |
| 6 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %5.8 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %5.7 | Eksik |
| 8 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %5.6 | Tuttu |
| 9 | 202612301230-fc-masar-haras-el-hodood | 30.12 07.37 | 15.30 | %5.6 | Tutmadı |
| 10 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %5.4 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %3.4 | Tutmadı |
| 2 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %3.2 | Tutmadı |
| 3 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %2.9 | Tutmadı |
| 4 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %2.7 | Eksik |
| 5 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %2.7 | Eksik |
| 6 | 202612301240-dhamk-al-jabalain | 30.12 08.37 | 15.40 | %2.7 | Eksik |
| 7 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %2.6 | Tutmadı |
| 8 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %2.5 | Eksik |
| 9 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %2.4 | Tutmadı |
| 10 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %2.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %21.1 | Tutmadı |
| 2 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %20.7 | Tutmadı |
| 3 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %20.5 | Tutmadı |
| 4 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %20.2 | Tutmadı |
| 5 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %20.1 | Tutmadı |
| 6 | 202612301230-team-fc-dayrout | 30.12 07.37 | 15.30 | %19.8 | Eksik |
| 7 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %19.8 | Tutmadı |
| 8 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %19.5 | Tutmadı |
| 9 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %19.1 | Tutmadı |
| 10 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %19.0 | Tuttu |

</details>

<details><summary>İY/MS 0/0 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301230-tersana-sc-tanta | 30.12 10.37 | 15.30 | %25.0 | Tutmadı |
| 2 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %23.7 | Tutmadı |
| 3 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %23.2 | Tutmadı |
| 4 | 202612301230-fc-masar-haras-el-hodood | 30.12 07.37 | 15.30 | %22.3 | Tutmadı |
| 5 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %21.4 | Tutmadı |
| 6 | 202612301230-baladeyet-al-mahalla-proxy-work-club | 30.12 07.37 | 15.30 | %21.2 | Tuttu |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %19.3 | Eksik |
| 8 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %18.9 | Tutmadı |
| 9 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %18.6 | Eksik |
| 10 | 202612301230-team-fc-dayrout | 30.12 07.37 | 15.30 | %18.5 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %19.0 | Tuttu |
| 2 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %18.5 | Eksik |
| 3 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %17.7 | Tutmadı |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %16.6 | Tutmadı |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %16.5 | Tutmadı |
| 6 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %16.4 | Eksik |
| 7 | 202612301240-dhamk-al-jabalain | 30.12 08.37 | 15.40 | %16.0 | Eksik |
| 8 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %14.4 | Tutmadı |
| 9 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %13.7 | Tutmadı |
| 10 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %11.9 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %3.8 | Tutmadı |
| 2 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %3.7 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %3.6 | Tutmadı |
| 4 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %3.6 | Tutmadı |
| 5 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %3.5 | Tutmadı |
| 6 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %3.0 | Eksik |
| 7 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %3.0 | Tutmadı |
| 8 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %2.7 | Tutmadı |
| 9 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %2.7 | Tutmadı |
| 10 | 202612301230-team-fc-dayrout | 30.12 07.37 | 15.30 | %2.6 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %5.9 | Tutmadı |
| 2 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %5.8 | Eksik |
| 3 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %5.7 | Tutmadı |
| 4 | 202612301240-dhamk-al-jabalain | 30.12 08.37 | 15.40 | %5.6 | Eksik |
| 5 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %5.6 | Tutmadı |
| 6 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %5.5 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %5.5 | Eksik |
| 8 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %5.4 | Tutmadı |
| 9 | 202612301230-fc-masar-haras-el-hodood | 30.12 07.37 | 15.30 | %5.4 | Tutmadı |
| 10 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %5.2 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 24 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %30.2 | Tutmadı |
| 2 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %29.9 | Tutmadı |
| 3 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %28.2 | Eksik |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %27.7 | Tutmadı |
| 5 | 202612301240-dhamk-al-jabalain | 30.12 08.37 | 15.40 | %23.9 | Eksik |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %23.9 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %23.6 | Eksik |
| 8 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %19.5 | Tutmadı |
| 9 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %19.0 | Tutmadı |
| 10 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %18.4 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-30

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 19 | 19 | 1 | 16 / 18 | %88.9 | %67.2 – %96.9 | %83.9 | %42.0 | 0.0757 |
| MS 1 | 3 | 19 | 57 | 3 | 47 / 54 | %87.0 | %75.6 – %93.6 | %79.5 | %42.0 | 0.1151 |
| MS 1 | 5 | 19 | 95 | 4 | 68 / 91 | %74.7 | %64.9 – %82.5 | %73.7 | %42.0 | 0.1548 |
| MS 1 | 10 | 17 | 170 | 12 | 111 / 158 | %70.3 | %62.7 – %76.8 | %68.5 | %42.2 | 0.1740 |
| MS X | 1 | 19 | 19 | 3 | 8 / 16 | %50.0 | %28.0 – %72.0 | %33.6 | %26.1 | 0.2828 |
| MS X | 3 | 19 | 57 | 8 | 22 / 49 | %44.9 | %31.9 – %58.7 | %31.7 | %26.1 | 0.2646 |
| MS X | 5 | 19 | 95 | 12 | 36 / 83 | %43.4 | %33.2 – %54.1 | %30.2 | %26.1 | 0.2606 |
| MS X | 10 | 17 | 170 | 17 | 58 / 153 | %37.9 | %30.6 – %45.8 | %29.1 | %25.9 | 0.2403 |
| MS 2 | 1 | 19 | 19 | 2 | 15 / 17 | %88.2 | %65.7 – %96.7 | %81.0 | %31.9 | 0.0941 |
| MS 2 | 3 | 19 | 57 | 5 | 39 / 52 | %75.0 | %61.8 – %84.8 | %73.0 | %31.9 | 0.1433 |
| MS 2 | 5 | 19 | 95 | 10 | 55 / 85 | %64.7 | %54.1 – %74.0 | %66.3 | %31.9 | 0.1660 |
| MS 2 | 10 | 17 | 170 | 14 | 86 / 156 | %55.1 | %47.3 – %62.7 | %59.8 | %31.9 | 0.2065 |
| 2.5 Üst | 1 | 19 | 19 | 1 | 14 / 18 | %77.8 | %54.8 – %91.0 | %76.9 | %54.4 | 0.1809 |
| 2.5 Üst | 3 | 19 | 57 | 5 | 37 / 52 | %71.2 | %57.7 – %81.7 | %72.1 | %54.4 | 0.2022 |
| 2.5 Üst | 5 | 18 | 90 | 7 | 55 / 83 | %66.3 | %55.6 – %75.5 | %70.1 | %54.4 | 0.2145 |
| 2.5 Üst | 10 | 16 | 160 | 13 | 96 / 147 | %65.3 | %57.3 – %72.5 | %67.8 | %54.2 | 0.2216 |
| KG Var | 1 | 19 | 19 | 3 | 8 / 16 | %50.0 | %28.0 – %72.0 | %66.7 | %53.5 | 0.2755 |
| KG Var | 3 | 19 | 57 | 8 | 29 / 49 | %59.2 | %45.2 – %71.8 | %64.3 | %53.5 | 0.2366 |
| KG Var | 5 | 18 | 90 | 9 | 43 / 81 | %53.1 | %42.3 – %63.6 | %63.1 | %53.5 | 0.2559 |
| KG Var | 10 | 16 | 160 | 16 | 89 / 144 | %61.8 | %53.7 – %69.3 | %61.9 | %53.5 | 0.2396 |
| 2.5 Üst & KG Var | 1 | 19 | 19 | 3 | 9 / 16 | %56.2 | %33.2 – %76.9 | %57.7 | %40.1 | 0.2467 |
| 2.5 Üst & KG Var | 3 | 19 | 57 | 7 | 25 / 50 | %50.0 | %36.6 – %63.4 | %55.0 | %40.1 | 0.2547 |
| 2.5 Üst & KG Var | 5 | 18 | 90 | 9 | 37 / 81 | %45.7 | %35.3 – %56.5 | %53.7 | %40.1 | 0.2532 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 15 | 72 / 145 | %49.7 | %41.6 – %57.7 | %52.4 | %40.0 | 0.2544 |
| MS 1 & 2.5 Üst | 1 | 19 | 19 | 1 | 12 / 18 | %66.7 | %43.7 – %83.7 | %61.3 | %24.9 | 0.2189 |
| MS 1 & 2.5 Üst | 3 | 19 | 57 | 3 | 28 / 54 | %51.9 | %38.9 – %64.6 | %53.8 | %24.9 | 0.2206 |
| MS 1 & 2.5 Üst | 5 | 18 | 90 | 5 | 40 / 85 | %47.1 | %36.8 – %57.6 | %50.5 | %25.0 | 0.2181 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 14 | 63 / 146 | %43.2 | %35.4 – %51.3 | %46.1 | %24.9 | 0.2170 |
| MS X & 2.5 Üst | 1 | 19 | 19 | 3 | 4 / 16 | %25.0 | %10.2 – %49.5 | %10.3 | %7.9 | 0.2071 |
| MS X & 2.5 Üst | 3 | 19 | 57 | 8 | 6 / 49 | %12.2 | %5.7 – %24.2 | %9.5 | %7.9 | 0.1066 |
| MS X & 2.5 Üst | 5 | 18 | 90 | 9 | 11 / 81 | %13.6 | %7.8 – %22.7 | %9.1 | %7.9 | 0.1178 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 17 | 16 / 143 | %11.2 | %7.0 – %17.4 | %8.6 | %7.9 | 0.0982 |
| MS 2 & 2.5 Üst | 1 | 19 | 19 | 1 | 14 / 18 | %77.8 | %54.8 – %91.0 | %57.2 | %21.6 | 0.2038 |
| MS 2 & 2.5 Üst | 3 | 19 | 57 | 4 | 29 / 53 | %54.7 | %41.5 – %67.3 | %48.1 | %21.6 | 0.1982 |
| MS 2 & 2.5 Üst | 5 | 18 | 90 | 6 | 42 / 84 | %50.0 | %39.5 – %60.5 | %43.5 | %21.5 | 0.2028 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 14 | 60 / 146 | %41.1 | %33.4 – %49.2 | %37.8 | %21.4 | 0.1989 |
| İY 1 | 1 | 19 | 19 | 1 | 13 / 18 | %72.2 | %49.1 – %87.5 | %65.7 | %36.5 | 0.1787 |
| İY 1 | 3 | 19 | 57 | 2 | 36 / 55 | %65.5 | %52.3 – %76.6 | %60.5 | %36.5 | 0.2238 |
| İY 1 | 5 | 19 | 95 | 4 | 55 / 91 | %60.4 | %50.2 – %69.9 | %55.9 | %36.5 | 0.2273 |
| İY 1 | 10 | 17 | 170 | 12 | 88 / 158 | %55.7 | %47.9 – %63.2 | %51.8 | %36.6 | 0.2271 |
| İY X | 1 | 19 | 19 | 3 | 9 / 16 | %56.2 | %33.2 – %76.9 | %49.3 | %36.5 | 0.2365 |
| İY X | 3 | 19 | 57 | 8 | 31 / 49 | %63.3 | %49.3 – %75.3 | %47.5 | %36.5 | 0.2476 |
| İY X | 5 | 19 | 95 | 16 | 43 / 79 | %54.4 | %43.5 – %65.0 | %46.0 | %36.5 | 0.2476 |
| İY X | 10 | 17 | 170 | 22 | 69 / 148 | %46.6 | %38.8 – %54.6 | %44.4 | %36.1 | 0.2384 |
| İY 2 | 1 | 19 | 19 | 2 | 14 / 17 | %82.4 | %59.0 – %93.8 | %62.4 | %27.1 | 0.1449 |
| İY 2 | 3 | 19 | 57 | 5 | 33 / 52 | %63.5 | %49.9 – %75.2 | %54.6 | %27.1 | 0.1931 |
| İY 2 | 5 | 19 | 95 | 11 | 44 / 84 | %52.4 | %41.8 – %62.7 | %49.3 | %27.1 | 0.1977 |
| İY 2 | 10 | 17 | 170 | 16 | 72 / 154 | %46.8 | %39.0 – %54.6 | %44.4 | %27.3 | 0.2160 |
| İY 1.5 Üst | 1 | 19 | 19 | 1 | 10 / 18 | %55.6 | %33.7 – %75.4 | %54.5 | %34.9 | 0.2509 |
| İY 1.5 Üst | 3 | 19 | 57 | 4 | 26 / 53 | %49.1 | %36.1 – %62.1 | %50.2 | %34.9 | 0.2381 |
| İY 1.5 Üst | 5 | 18 | 90 | 7 | 39 / 83 | %47.0 | %36.6 – %57.6 | %48.5 | %35.0 | 0.2502 |
| İY 1.5 Üst | 10 | 16 | 160 | 14 | 58 / 146 | %39.7 | %32.1 – %47.8 | %46.6 | %34.6 | 0.2370 |
| İY KG Var | 1 | 19 | 19 | 3 | 3 / 16 | %18.8 | %6.6 – %43.0 | %28.7 | %17.4 | 0.1575 |
| İY KG Var | 3 | 19 | 57 | 8 | 15 / 49 | %30.6 | %19.5 – %44.5 | %27.2 | %17.4 | 0.2219 |
| İY KG Var | 5 | 18 | 90 | 10 | 19 / 80 | %23.8 | %15.8 – %34.1 | %26.5 | %17.5 | 0.1826 |
| İY KG Var | 10 | 16 | 160 | 16 | 31 / 144 | %21.5 | %15.6 – %28.9 | %25.6 | %17.1 | 0.1686 |
| İki Yarıda KG Var | 1 | 19 | 19 | 3 | 2 / 16 | %12.5 | %3.5 – %36.0 | %11.4 | %5.5 | 0.1046 |
| İki Yarıda KG Var | 3 | 19 | 57 | 8 | 7 / 49 | %14.3 | %7.1 – %26.7 | %10.2 | %5.5 | 0.1248 |
| İki Yarıda KG Var | 5 | 18 | 90 | 10 | 8 / 80 | %10.0 | %5.2 – %18.5 | %9.7 | %5.5 | 0.0901 |
| İki Yarıda KG Var | 10 | 16 | 160 | 16 | 11 / 144 | %7.6 | %4.3 – %13.2 | %9.1 | %5.7 | 0.0712 |
| 5.5 Üst | 1 | 19 | 19 | 1 | 6 / 18 | %33.3 | %16.3 – %56.3 | %22.3 | %8.9 | 0.2389 |
| 5.5 Üst | 3 | 19 | 57 | 5 | 11 / 52 | %21.2 | %12.2 – %34.0 | %18.2 | %8.9 | 0.1569 |
| 5.5 Üst | 5 | 18 | 90 | 7 | 16 / 83 | %19.3 | %12.2 – %29.0 | %16.5 | %9.0 | 0.1479 |
| 5.5 Üst | 10 | 16 | 160 | 13 | 26 / 147 | %17.7 | %12.4 – %24.7 | %14.6 | %9.1 | 0.1441 |
| İY 1 & İY 1.5 Üst | 1 | 11 | 11 | 1 | 4 / 10 | %40.0 | %16.8 – %68.7 | %31.3 | %12.0 | 0.2161 |
| İY 1 & İY 1.5 Üst | 3 | 11 | 33 | 3 | 7 / 30 | %23.3 | %11.8 – %40.9 | %25.6 | %12.0 | 0.1673 |
| İY 1 & İY 1.5 Üst | 5 | 10 | 50 | 6 | 8 / 44 | %18.2 | %9.5 – %32.0 | %23.6 | %12.1 | 0.1369 |
| İY 1 & İY 1.5 Üst | 10 | 8 | 80 | 14 | 12 / 66 | %18.2 | %10.7 – %29.1 | %21.3 | %11.2 | 0.1431 |
| İY X & İY 1.5 Üst | 1 | 11 | 11 | 1 | 0 / 10 | %0.0 | %0.0 – %27.8 | %13.8 | %9.4 | 0.0193 |
| İY X & İY 1.5 Üst | 3 | 11 | 33 | 6 | 2 / 27 | %7.4 | %2.1 – %23.4 | %13.1 | %9.4 | 0.0745 |
| İY X & İY 1.5 Üst | 5 | 10 | 50 | 8 | 2 / 42 | %4.8 | %1.3 – %15.8 | %12.8 | %9.5 | 0.0533 |
| İY X & İY 1.5 Üst | 10 | 8 | 80 | 13 | 6 / 67 | %9.0 | %4.2 – %18.2 | %12.6 | %8.9 | 0.0842 |
| İY 2 & İY 1.5 Üst | 1 | 11 | 11 | 1 | 5 / 10 | %50.0 | %23.7 – %76.3 | %26.8 | %13.0 | 0.2611 |
| İY 2 & İY 1.5 Üst | 3 | 11 | 33 | 4 | 9 / 29 | %31.0 | %17.3 – %49.2 | %20.6 | %13.0 | 0.1921 |
| İY 2 & İY 1.5 Üst | 5 | 10 | 50 | 5 | 12 / 45 | %26.7 | %16.0 – %41.0 | %18.1 | %13.2 | 0.1739 |
| İY 2 & İY 1.5 Üst | 10 | 8 | 80 | 14 | 16 / 66 | %24.2 | %15.5 – %35.8 | %15.9 | %13.4 | 0.1696 |
| İY/MS 1/1 | 1 | 19 | 19 | 1 | 13 / 18 | %72.2 | %49.1 – %87.5 | %62.7 | %26.9 | 0.1810 |
| İY/MS 1/1 | 3 | 19 | 57 | 3 | 35 / 54 | %64.8 | %51.5 – %76.2 | %57.2 | %26.9 | 0.2351 |
| İY/MS 1/1 | 5 | 19 | 95 | 4 | 52 / 91 | %57.1 | %46.9 – %66.8 | %51.6 | %26.9 | 0.2314 |
| İY/MS 1/1 | 10 | 17 | 170 | 11 | 77 / 159 | %48.4 | %40.8 – %56.1 | %46.5 | %26.9 | 0.2245 |
| İY/MS 1/0 | 1 | 19 | 19 | 2 | 2 / 17 | %11.8 | %3.3 – %34.3 | %6.3 | %6.1 | 0.1067 |
| İY/MS 1/0 | 3 | 19 | 57 | 9 | 3 / 48 | %6.2 | %2.1 – %16.8 | %6.2 | %6.1 | 0.0585 |
| İY/MS 1/0 | 5 | 19 | 95 | 12 | 6 / 83 | %7.2 | %3.4 – %14.9 | %6.0 | %6.1 | 0.0672 |
| İY/MS 1/0 | 10 | 17 | 170 | 23 | 10 / 147 | %6.8 | %3.7 – %12.1 | %6.0 | %6.2 | 0.0635 |
| İY/MS 1/2 | 1 | 19 | 19 | 4 | 2 / 15 | %13.3 | %3.7 – %37.9 | %4.5 | %3.4 | 0.1224 |
| İY/MS 1/2 | 3 | 19 | 57 | 9 | 2 / 48 | %4.2 | %1.2 – %14.0 | %4.1 | %3.4 | 0.0394 |
| İY/MS 1/2 | 5 | 19 | 95 | 12 | 3 / 83 | %3.6 | %1.2 – %10.1 | %3.9 | %3.4 | 0.0344 |
| İY/MS 1/2 | 10 | 17 | 170 | 18 | 4 / 152 | %2.6 | %1.0 – %6.6 | %3.8 | %3.5 | 0.0255 |
| İY/MS 0/1 | 1 | 19 | 19 | 2 | 4 / 17 | %23.5 | %9.6 – %47.3 | %21.1 | %12.6 | 0.1799 |
| İY/MS 0/1 | 3 | 19 | 57 | 4 | 13 / 53 | %24.5 | %14.9 – %37.6 | %20.3 | %12.6 | 0.1867 |
| İY/MS 0/1 | 5 | 19 | 95 | 8 | 17 / 87 | %19.5 | %12.6 – %29.1 | %19.5 | %12.6 | 0.1553 |
| İY/MS 0/1 | 10 | 17 | 170 | 15 | 30 / 155 | %19.4 | %13.9 – %26.3 | %18.7 | %12.8 | 0.1548 |
| İY/MS 0/0 | 1 | 19 | 19 | 2 | 5 / 17 | %29.4 | %13.3 – %53.1 | %22.5 | %14.0 | 0.2081 |
| İY/MS 0/0 | 3 | 19 | 57 | 7 | 16 / 50 | %32.0 | %20.8 – %45.8 | %20.7 | %14.0 | 0.2273 |
| İY/MS 0/0 | 5 | 19 | 95 | 14 | 22 / 81 | %27.2 | %18.7 – %37.7 | %19.4 | %14.0 | 0.2014 |
| İY/MS 0/0 | 10 | 17 | 170 | 22 | 27 / 148 | %18.2 | %12.9 – %25.2 | %18.1 | %13.6 | 0.1441 |
| İY/MS 0/2 | 1 | 19 | 19 | 1 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.7 | %9.8 | 0.1451 |
| İY/MS 0/2 | 3 | 19 | 57 | 5 | 11 / 52 | %21.2 | %12.2 – %34.0 | %20.1 | %9.8 | 0.1686 |
| İY/MS 0/2 | 5 | 19 | 95 | 9 | 17 / 86 | %19.8 | %12.7 – %29.4 | %19.0 | %9.8 | 0.1595 |
| İY/MS 0/2 | 10 | 17 | 170 | 19 | 22 / 151 | %14.6 | %9.8 – %21.1 | %18.0 | %9.7 | 0.1238 |
| İY/MS 2/1 | 1 | 19 | 19 | 1 | 0 / 18 | %0.0 | %0.0 – %17.6 | %4.4 | %2.7 | 0.0020 |
| İY/MS 2/1 | 3 | 19 | 57 | 3 | 1 / 54 | %1.9 | %0.3 – %9.8 | %4.2 | %2.7 | 0.0189 |
| İY/MS 2/1 | 5 | 19 | 95 | 7 | 3 / 88 | %3.4 | %1.2 – %9.5 | %4.0 | %2.7 | 0.0330 |
| İY/MS 2/1 | 10 | 17 | 170 | 16 | 4 / 154 | %2.6 | %1.0 – %6.5 | %3.9 | %2.7 | 0.0255 |
| İY/MS 2/0 | 1 | 19 | 19 | 2 | 1 / 17 | %5.9 | %1.0 – %27.0 | %6.0 | %5.8 | 0.0551 |
| İY/MS 2/0 | 3 | 19 | 57 | 8 | 3 / 49 | %6.1 | %2.1 – %16.5 | %5.9 | %5.8 | 0.0573 |
| İY/MS 2/0 | 5 | 19 | 95 | 12 | 6 / 83 | %7.2 | %3.4 – %14.9 | %5.8 | %5.8 | 0.0669 |
| İY/MS 2/0 | 10 | 17 | 170 | 23 | 10 / 147 | %6.8 | %3.7 – %12.1 | %5.8 | %5.9 | 0.0635 |
| İY/MS 2/2 | 1 | 19 | 19 | 2 | 13 / 17 | %76.5 | %52.7 – %90.4 | %59.0 | %18.6 | 0.1624 |
| İY/MS 2/2 | 3 | 19 | 57 | 5 | 30 / 52 | %57.7 | %44.2 – %70.1 | %50.3 | %18.6 | 0.2032 |
| İY/MS 2/2 | 5 | 19 | 95 | 11 | 37 / 84 | %44.0 | %33.9 – %54.7 | %44.3 | %18.6 | 0.1882 |
| İY/MS 2/2 | 10 | 17 | 170 | 17 | 58 / 153 | %37.9 | %30.6 – %45.8 | %38.4 | %18.7 | 0.1996 |

### 2026-12-30 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %87.4 | Eksik |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %69.2 | Tuttu |
| 3 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %66.7 | Eksik |
| 4 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %65.8 | Tutmadı |
| 5 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %61.6 | Eksik |
| 6 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %53.7 | Eksik |
| 7 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %51.1 | Eksik |
| 8 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %50.8 | Eksik |
| 9 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %50.8 | Eksik |
| 10 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %47.2 | Eksik |

</details>

<details><summary>MS X • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-difaa-el-jadida-maghreb-de-fes | 30.12 12.23 | 23.00 | %33.6 | Eksik |
| 2 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %32.6 | Eksik |
| 3 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %30.5 | Eksik |
| 4 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %30.2 | Eksik |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %30.0 | Tuttu |
| 6 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %29.8 | Eksik |
| 7 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %28.4 | Eksik |
| 8 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %28.1 | Eksik |
| 9 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %27.9 | Tutmadı |
| 10 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %26.9 | Eksik |

</details>

<details><summary>MS 2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %67.9 | Eksik |
| 2 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %66.7 | Eksik |
| 3 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %64.7 | Eksik |
| 4 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %63.9 | Eksik |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %60.6 | Eksik |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %58.5 | Eksik |
| 7 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %55.8 | Eksik |
| 8 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %51.8 | Tuttu |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %48.6 | Tuttu |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %47.9 | Eksik |

</details>

<details><summary>2.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %72.1 | Eksik |
| 2 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %70.0 | Eksik |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %69.8 | Eksik |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %64.9 | Eksik |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %64.3 | Eksik |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %60.2 | Eksik |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %57.9 | Eksik |
| 8 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %57.0 | Tuttu |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %56.4 | Tutmadı |
| 10 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %55.8 | Eksik |

</details>

<details><summary>KG Var • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %70.0 | Eksik |
| 2 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %64.4 | Eksik |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %63.4 | Eksik |
| 4 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %60.8 | Eksik |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %60.6 | Eksik |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %59.5 | Eksik |
| 7 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %59.1 | Eksik |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %58.9 | Tutmadı |
| 9 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %58.8 | Eksik |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %58.1 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %60.7 | Eksik |
| 2 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %55.5 | Eksik |
| 3 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %54.5 | Eksik |
| 4 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %51.4 | Eksik |
| 5 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %49.1 | Eksik |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %48.9 | Eksik |
| 7 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %47.1 | Tutmadı |
| 8 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %46.9 | Eksik |
| 9 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %46.5 | Eksik |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %45.9 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %67.3 | Eksik |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %45.5 | Tuttu |
| 3 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %39.7 | Eksik |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %37.3 | Eksik |
| 5 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %34.9 | Eksik |
| 6 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %29.7 | Eksik |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %29.7 | Eksik |
| 8 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %29.7 | Eksik |
| 9 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %28.8 | Eksik |
| 10 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %27.8 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %12.3 | Eksik |
| 2 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %9.8 | Eksik |
| 3 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %9.0 | Eksik |
| 4 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %8.5 | Eksik |
| 5 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %8.3 | Eksik |
| 6 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %8.3 | Eksik |
| 7 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %8.3 | Tutmadı |
| 8 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %8.2 | Eksik |
| 9 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %8.2 | Eksik |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %8.1 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %49.3 | Eksik |
| 2 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %44.0 | Eksik |
| 3 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %40.9 | Eksik |
| 4 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %38.9 | Eksik |
| 5 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %38.7 | Eksik |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %37.4 | Eksik |
| 7 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %32.1 | Tutmadı |
| 8 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %31.0 | Eksik |
| 9 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %28.0 | Eksik |
| 10 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %24.4 | Eksik |

</details>

<details><summary>İY 1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %67.4 | Eksik |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %50.6 | Tuttu |
| 3 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %46.8 | Tutmadı |
| 4 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %46.7 | Eksik |
| 5 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %45.3 | Eksik |
| 6 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %40.8 | Eksik |
| 7 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %40.4 | Eksik |
| 8 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %36.5 | Eksik |
| 9 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %36.2 | Eksik |
| 10 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %36.0 | Eksik |

</details>

<details><summary>İY X • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-difaa-el-jadida-maghreb-de-fes | 30.12 12.23 | 23.00 | %50.3 | Eksik |
| 2 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %47.8 | Eksik |
| 3 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %47.7 | Eksik |
| 4 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %47.0 | Eksik |
| 5 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %46.2 | Eksik |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %46.0 | Tutmadı |
| 7 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %44.7 | Tuttu |
| 8 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %42.3 | Eksik |
| 9 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %41.9 | Eksik |
| 10 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %41.3 | Eksik |

</details>

<details><summary>İY 2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %48.5 | Eksik |
| 2 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %47.9 | Eksik |
| 3 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %46.6 | Eksik |
| 4 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %45.3 | Eksik |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %45.0 | Eksik |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %42.1 | Eksik |
| 7 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %41.5 | Eksik |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %36.6 | Tutmadı |
| 9 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %36.3 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %36.1 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %50.8 | Eksik |
| 2 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %48.1 | Eksik |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %47.8 | Eksik |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %43.9 | Eksik |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %43.5 | Eksik |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %40.2 | Eksik |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %39.1 | Eksik |
| 8 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %38.2 | Tuttu |
| 9 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %37.6 | Eksik |
| 10 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %37.4 | Tutmadı |

</details>

<details><summary>İY KG Var • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %30.5 | Eksik |
| 2 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %27.1 | Eksik |
| 3 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %26.6 | Eksik |
| 4 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %24.8 | Eksik |
| 5 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %23.9 | Eksik |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %23.3 | Eksik |
| 7 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %22.7 | Eksik |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %22.4 | Tutmadı |
| 9 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %22.1 | Eksik |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %21.9 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %12.7 | Eksik |
| 2 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %9.8 | Eksik |
| 3 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %9.7 | Eksik |
| 4 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %8.2 | Eksik |
| 5 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %7.7 | Eksik |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %7.4 | Eksik |
| 7 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %7.0 | Eksik |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %6.9 | Tutmadı |
| 9 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %6.8 | Eksik |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %6.6 | Eksik |

</details>

<details><summary>5.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %16.8 | Eksik |
| 2 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %15.1 | Eksik |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %14.4 | Eksik |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %11.6 | Eksik |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %10.9 | Eksik |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %8.9 | Eksik |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %8.0 | Eksik |
| 8 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %7.6 | Tutmadı |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %7.3 | Tutmadı |
| 10 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %7.1 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %40.8 | Eksik |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %24.1 | Tuttu |
| 3 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %20.5 | Eksik |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %19.9 | Eksik |
| 5 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %18.1 | Eksik |
| 6 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %16.9 | Eksik |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %15.6 | Eksik |
| 8 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %15.0 | Eksik |
| 9 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %14.5 | Eksik |
| 10 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %14.4 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %15.5 | Eksik |
| 2 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %14.0 | Eksik |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %13.5 | Eksik |
| 4 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %13.3 | Eksik |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %13.0 | Eksik |
| 6 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %12.9 | Eksik |
| 7 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %12.8 | Eksik |
| 8 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %12.8 | Eksik |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %12.7 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %12.6 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %26.5 | Eksik |
| 2 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %23.0 | Eksik |
| 3 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %20.6 | Eksik |
| 4 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %19.7 | Eksik |
| 5 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %19.5 | Eksik |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %18.6 | Eksik |
| 7 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %16.0 | Tutmadı |
| 8 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %15.7 | Eksik |
| 9 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %15.4 | Eksik |
| 10 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %12.1 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %65.1 | Eksik |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %45.4 | Tuttu |
| 3 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %42.1 | Eksik |
| 4 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %41.8 | Tutmadı |
| 5 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %39.2 | Eksik |
| 6 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %33.4 | Eksik |
| 7 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %32.0 | Eksik |
| 8 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %29.7 | Eksik |
| 9 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %29.6 | Eksik |
| 10 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %28.5 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %6.6 | Eksik |
| 2 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %6.2 | Eksik |
| 3 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %6.2 | Eksik |
| 4 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %6.1 | Eksik |
| 5 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %6.1 | Eksik |
| 6 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %6.0 | Eksik |
| 7 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %6.0 | Eksik |
| 8 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %5.9 | Eksik |
| 9 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %5.9 | Eksik |
| 10 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %5.9 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %4.7 | Eksik |
| 2 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %4.3 | Eksik |
| 3 | 202612302000-humble-lion-fc-treasure-beach-fc | 30.12 15.24 | 23.00 | %4.2 | Eksik |
| 4 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %4.0 | Eksik |
| 5 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %4.0 | Eksik |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %3.7 | Eksik |
| 7 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %3.6 | Eksik |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %3.6 | Tutmadı |
| 9 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %3.5 | Eksik |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %3.5 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %21.9 | Eksik |
| 2 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %21.1 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %20.1 | Tutmadı |
| 4 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %18.9 | Eksik |
| 5 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %18.9 | Eksik |
| 6 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %18.8 | Eksik |
| 7 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %18.6 | Eksik |
| 8 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %16.8 | Eksik |
| 9 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %15.6 | Eksik |
| 10 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %15.5 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-difaa-el-jadida-maghreb-de-fes | 30.12 12.23 | 23.00 | %22.9 | Eksik |
| 2 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %21.1 | Eksik |
| 3 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %20.5 | Eksik |
| 4 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %19.9 | Eksik |
| 5 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %19.3 | Eksik |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %18.9 | Tutmadı |
| 7 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %17.6 | Tutmadı |
| 8 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %16.3 | Eksik |
| 9 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %16.0 | Eksik |
| 10 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %15.9 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %21.6 | Eksik |
| 2 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %21.3 | Eksik |
| 3 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %20.5 | Eksik |
| 4 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %19.1 | Eksik |
| 5 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %19.0 | Tuttu |
| 6 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %17.9 | Eksik |
| 7 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %17.8 | Eksik |
| 8 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %17.5 | Eksik |
| 9 | 202612302000-difaa-el-jadida-maghreb-de-fes | 30.12 12.23 | 23.00 | %16.9 | Eksik |
| 10 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %16.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %4.0 | Eksik |
| 2 | 202612302000-humble-lion-fc-treasure-beach-fc | 30.12 15.24 | 23.00 | %3.9 | Eksik |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %3.6 | Tutmadı |
| 4 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %3.6 | Eksik |
| 5 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %3.6 | Eksik |
| 6 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %3.5 | Eksik |
| 7 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %3.4 | Eksik |
| 8 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %3.3 | Eksik |
| 9 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %3.2 | Eksik |
| 10 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %3.1 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %6.4 | Eksik |
| 2 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %6.0 | Eksik |
| 3 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %5.9 | Eksik |
| 4 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %5.8 | Eksik |
| 5 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %5.8 | Eksik |
| 6 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %5.8 | Eksik |
| 7 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %5.8 | Eksik |
| 8 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %5.7 | Eksik |
| 9 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %5.7 | Eksik |
| 10 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %43.3 | Eksik |
| 2 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %41.6 | Eksik |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %41.4 | Eksik |
| 4 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %40.1 | Eksik |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %38.3 | Eksik |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %35.7 | Eksik |
| 7 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %34.3 | Eksik |
| 8 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %29.9 | Tutmadı |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %28.8 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %28.3 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 6 | 4/6 · 4/6 | 0.2228 · 0.2264 |
| 12 | 2.5 Üst | 3 | 18 | 12/18 · 12/18 | 0.2146 · 0.2168 |
| 12 | 2.5 Üst | 5 | 20 | 14/20 · 15/20 | 0.2086 · 0.1912 |
| 12 | 2.5 Üst | 10 | 40 | 24/39 · 25/40 | 0.2247 · 0.2226 |
| 12 | 2.5 Üst & KG Var | 1 | 6 | 3/6 · 2/6 | 0.2342 · 0.2409 |
| 12 | 2.5 Üst & KG Var | 3 | 18 | 9/18 · 9/18 | 0.2385 · 0.2394 |
| 12 | 2.5 Üst & KG Var | 5 | 20 | 11/19 · 11/19 | 0.2403 · 0.2390 |
| 12 | 2.5 Üst & KG Var | 10 | 40 | 20/39 · 19/39 | 0.2411 · 0.2357 |
| 12 | KG Var | 1 | 6 | 3/6 · 3/6 | 0.2535 · 0.2566 |
| 12 | KG Var | 3 | 18 | 9/17 · 9/17 | 0.2553 · 0.2495 |
| 12 | KG Var | 5 | 20 | 12/19 · 11/19 | 0.2365 · 0.2446 |
| 12 | KG Var | 10 | 40 | 24/39 · 25/39 | 0.2336 · 0.2273 |
| 18 | 2.5 Üst | 1 | 8 | 3/7 · 3/7 | 0.2774 · 0.2815 |
| 18 | 2.5 Üst | 3 | 21 | 9/18 · 9/18 | 0.2372 · 0.2383 |
| 18 | 2.5 Üst | 5 | 20 | 9/15 · 9/15 | 0.2358 · 0.2385 |
| 18 | 2.5 Üst | 10 | 20 | 8/10 · 8/10 | 0.1814 · 0.1811 |
| 18 | 2.5 Üst & KG Var | 1 | 8 | 1/7 · 1/7 | 0.2240 · 0.2282 |
| 18 | 2.5 Üst & KG Var | 3 | 21 | 5/18 · 5/18 | 0.2385 · 0.2400 |
| 18 | 2.5 Üst & KG Var | 5 | 20 | 5/15 · 5/15 | 0.2436 · 0.2465 |
| 18 | 2.5 Üst & KG Var | 10 | 20 | 6/10 · 5/10 | 0.2495 · 0.2444 |
| 18 | KG Var | 1 | 8 | 3/7 · 2/7 | 0.2479 · 0.2920 |
| 18 | KG Var | 3 | 21 | 8/18 · 9/18 | 0.2827 · 0.2696 |
| 18 | KG Var | 5 | 20 | 7/15 · 7/15 | 0.2629 · 0.2669 |
| 18 | KG Var | 10 | 20 | 7/10 · 7/10 | 0.2179 · 0.2170 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 11 | 1 | 3 | 4 |
| 12 | Gol uzmanı v1 (gölge) | 11 | 1 | 3 | 4 |
| 18 | Kapanış | 5 | 3 | 3 | 4 |
| 18 | Gol uzmanı v1 (gölge) | 5 | 3 | 3 | 4 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 4 | 0 | 14/20 | 16 | 12/16 |
| 12 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 11/19 | 19 | 11/18 |
| 12 | KG Var | 59.40% | 4 | 0 | 12/19 | 16 | 9/15 |
| 18 | 2.5 Üst | 61.68% | 4 | 1 | 9/15 | 13 | 6/9 |
| 18 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 5/15 | 14 | 3/9 |
| 18 | KG Var | 59.40% | 4 | 0 | 7/15 | 14 | 5/9 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 3/4 | 14 | 0 | 9 / 9 | 0 / 0 |
| 12 | İlk 3 | 6/6 | 18 | 0 | 9 / 9 | 0 / 0 |
| 12 | İlk 5 | 3/4 | 15 | 0 | 9 / 9 | 0 / 0 |
| 18 | Eleme | 3/4 | 9 | 1 | 3 / 3 | 1 / 1 |
| 18 | İlk 3 | 6/7 | 18 | 1 | 5 / 5 | 0 / 0 |
| 18 | İlk 5 | 3/4 | 15 | 2 | 5 / 5 | 1 / 1 |
