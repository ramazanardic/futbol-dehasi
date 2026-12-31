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
| MS 1 | 10 | 18 | 180 | 13 | 113 / 167 | %67.7 | %60.2 – %74.3 | %71.4 | %42.6 | 0.1879 |
| MS X | 1 | 18 | 18 | 3 | 6 / 15 | %40.0 | %19.8 – %64.3 | %35.0 | %25.0 | 0.2434 |
| MS X | 3 | 18 | 54 | 4 | 19 / 50 | %38.0 | %25.9 – %51.8 | %33.8 | %25.0 | 0.2384 |
| MS X | 5 | 18 | 90 | 7 | 29 / 83 | %34.9 | %25.6 – %45.7 | %33.0 | %25.0 | 0.2273 |
| MS X | 10 | 18 | 180 | 17 | 58 / 163 | %35.6 | %28.6 – %43.2 | %31.3 | %25.0 | 0.2305 |
| MS 2 | 1 | 18 | 18 | 2 | 14 / 16 | %87.5 | %64.0 – %96.5 | %82.7 | %32.4 | 0.0972 |
| MS 2 | 3 | 18 | 54 | 6 | 39 / 48 | %81.2 | %68.1 – %89.8 | %77.0 | %32.4 | 0.1399 |
| MS 2 | 5 | 18 | 90 | 6 | 61 / 84 | %72.6 | %62.3 – %81.0 | %71.4 | %32.4 | 0.1708 |
| MS 2 | 10 | 18 | 180 | 13 | 99 / 167 | %59.3 | %51.7 – %66.4 | %62.3 | %32.4 | 0.2037 |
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
| İY 1 | 10 | 18 | 180 | 14 | 89 / 166 | %53.6 | %46.0 – %61.0 | %53.8 | %33.3 | 0.2270 |
| İY X | 1 | 18 | 18 | 0 | 12 / 18 | %66.7 | %43.7 – %83.7 | %50.6 | %39.2 | 0.2347 |
| İY X | 3 | 18 | 54 | 5 | 33 / 49 | %67.3 | %53.4 – %78.8 | %49.4 | %39.2 | 0.2456 |
| İY X | 5 | 18 | 90 | 10 | 50 / 80 | %62.5 | %51.5 – %72.3 | %48.5 | %39.2 | 0.2447 |
| İY X | 10 | 18 | 180 | 23 | 85 / 157 | %54.1 | %46.3 – %61.7 | %46.7 | %39.2 | 0.2459 |
| İY 2 | 1 | 18 | 18 | 2 | 9 / 16 | %56.2 | %33.2 – %76.9 | %63.4 | %27.6 | 0.2032 |
| İY 2 | 3 | 18 | 54 | 4 | 30 / 50 | %60.0 | %46.2 – %72.4 | %56.8 | %27.6 | 0.2141 |
| İY 2 | 5 | 18 | 90 | 6 | 45 / 84 | %53.6 | %43.0 – %63.8 | %52.6 | %27.6 | 0.2173 |
| İY 2 | 10 | 18 | 180 | 14 | 79 / 166 | %47.6 | %40.1 – %55.2 | %45.9 | %27.6 | 0.2226 |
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
| İY/MS 1/1 | 1 | 18 | 18 | 3 | 10 / 15 | %66.7 | %41.7 – %84.8 | %64.1 | %24.4 | 0.2268 |
| İY/MS 1/1 | 3 | 18 | 54 | 3 | 34 / 51 | %66.7 | %53.0 – %78.0 | %59.0 | %24.4 | 0.2345 |
| İY/MS 1/1 | 5 | 18 | 90 | 4 | 50 / 86 | %58.1 | %47.6 – %68.0 | %55.1 | %24.4 | 0.2335 |
| İY/MS 1/1 | 10 | 18 | 180 | 14 | 77 / 166 | %46.4 | %39.0 – %54.0 | %49.0 | %24.4 | 0.2217 |
| İY/MS 1/0 | 1 | 18 | 18 | 2 | 2 / 16 | %12.5 | %3.5 – %36.0 | %6.3 | %5.8 | 0.1130 |
| İY/MS 1/0 | 3 | 18 | 54 | 5 | 2 / 49 | %4.1 | %1.1 – %13.7 | %6.2 | %5.8 | 0.0395 |
| İY/MS 1/0 | 5 | 18 | 90 | 7 | 2 / 83 | %2.4 | %0.7 – %8.4 | %6.2 | %5.8 | 0.0249 |
| İY/MS 1/0 | 10 | 18 | 180 | 19 | 9 / 161 | %5.6 | %3.0 – %10.3 | %6.1 | %5.8 | 0.0528 |
| İY/MS 1/2 | 1 | 18 | 18 | 2 | 3 / 16 | %18.8 | %6.6 – %43.0 | %4.4 | %3.0 | 0.1730 |
| İY/MS 1/2 | 3 | 18 | 54 | 5 | 3 / 49 | %6.1 | %2.1 – %16.5 | %4.2 | %3.0 | 0.0577 |
| İY/MS 1/2 | 5 | 18 | 90 | 8 | 5 / 82 | %6.1 | %2.6 – %13.5 | %4.1 | %3.0 | 0.0574 |
| İY/MS 1/2 | 10 | 18 | 180 | 14 | 6 / 166 | %3.6 | %1.7 – %7.7 | %3.8 | %3.0 | 0.0346 |
| İY/MS 0/1 | 1 | 18 | 18 | 2 | 0 / 16 | %0.0 | %0.0 – %19.4 | %21.7 | %15.6 | 0.0471 |
| İY/MS 0/1 | 3 | 18 | 54 | 3 | 7 / 51 | %13.7 | %6.8 – %25.7 | %21.0 | %15.6 | 0.1240 |
| İY/MS 0/1 | 5 | 18 | 90 | 7 | 16 / 83 | %19.3 | %12.2 – %29.0 | %20.4 | %15.6 | 0.1569 |
| İY/MS 0/1 | 10 | 18 | 180 | 14 | 30 / 166 | %18.1 | %13.0 – %24.6 | %19.5 | %15.6 | 0.1482 |
| İY/MS 0/0 | 1 | 18 | 18 | 0 | 5 / 18 | %27.8 | %12.5 – %50.9 | %23.7 | %13.7 | 0.1991 |
| İY/MS 0/0 | 3 | 18 | 54 | 6 | 12 / 48 | %25.0 | %14.9 – %38.8 | %22.7 | %13.7 | 0.1869 |
| İY/MS 0/0 | 5 | 18 | 90 | 10 | 20 / 80 | %25.0 | %16.8 – %35.5 | %21.9 | %13.7 | 0.1874 |
| İY/MS 0/0 | 10 | 18 | 180 | 22 | 40 / 158 | %25.3 | %19.2 – %32.6 | %20.1 | %13.7 | 0.1907 |
| İY/MS 0/2 | 1 | 18 | 18 | 1 | 2 / 17 | %11.8 | %3.3 – %34.3 | %22.1 | %9.9 | 0.1177 |
| İY/MS 0/2 | 3 | 18 | 54 | 7 | 10 / 47 | %21.3 | %12.0 – %34.9 | %21.1 | %9.9 | 0.1693 |
| İY/MS 0/2 | 5 | 18 | 90 | 8 | 17 / 82 | %20.7 | %13.4 – %30.7 | %20.4 | %9.9 | 0.1661 |
| İY/MS 0/2 | 10 | 18 | 180 | 16 | 32 / 164 | %19.5 | %14.2 – %26.2 | %19.0 | %9.9 | 0.1573 |
| İY/MS 2/1 | 1 | 18 | 18 | 2 | 0 / 16 | %0.0 | %0.0 – %19.4 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 18 | 54 | 9 | 1 / 45 | %2.2 | %0.4 – %11.6 | %4.3 | %2.6 | 0.0221 |
| İY/MS 2/1 | 5 | 18 | 90 | 11 | 1 / 79 | %1.3 | %0.2 – %6.8 | %4.2 | %2.6 | 0.0133 |
| İY/MS 2/1 | 10 | 18 | 180 | 17 | 6 / 163 | %3.7 | %1.7 – %7.8 | %3.9 | %2.6 | 0.0355 |
| İY/MS 2/0 | 1 | 18 | 18 | 2 | 1 / 16 | %6.2 | %1.1 – %28.3 | %6.1 | %5.6 | 0.0582 |
| İY/MS 2/0 | 3 | 18 | 54 | 5 | 4 / 49 | %8.2 | %3.2 – %19.2 | %6.0 | %5.6 | 0.0751 |
| İY/MS 2/0 | 5 | 18 | 90 | 6 | 4 / 84 | %4.8 | %1.9 – %11.6 | %6.0 | %5.6 | 0.0453 |
| İY/MS 2/0 | 10 | 18 | 180 | 19 | 9 / 161 | %5.6 | %3.0 – %10.3 | %5.9 | %5.6 | 0.0527 |
| İY/MS 2/2 | 1 | 18 | 18 | 2 | 9 / 16 | %56.2 | %33.2 – %76.9 | %60.4 | %19.3 | 0.1943 |
| İY/MS 2/2 | 3 | 18 | 54 | 5 | 27 / 49 | %55.1 | %41.3 – %68.1 | %53.3 | %19.3 | 0.2221 |
| İY/MS 2/2 | 5 | 18 | 90 | 6 | 40 / 84 | %47.6 | %37.3 – %58.2 | %48.0 | %19.3 | 0.2158 |
| İY/MS 2/2 | 10 | 18 | 180 | 15 | 65 / 165 | %39.4 | %32.3 – %47.0 | %40.2 | %19.3 | 0.2101 |

### 2026-12-30 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %72.0 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %69.3 | Tuttu |
| 3 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %69.2 | Tutmadı |
| 4 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %69.2 | Tuttu |
| 5 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %65.8 | Tutmadı |
| 6 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %62.5 | Tutmadı |
| 7 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %60.6 | Tuttu |
| 8 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %52.7 | Tuttu |
| 9 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %49.5 | Tuttu |
| 10 | 202612301230-baladeyet-al-mahalla-proxy-work-club | 30.12 07.37 | 15.30 | %47.6 | Tutmadı |

</details>

<details><summary>MS X • 22 aday</summary>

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
| 9 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %29.9 | Tuttu |
| 10 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %29.1 | Eksik |

</details>

<details><summary>MS 2 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %51.8 | Tuttu |
| 2 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %51.3 | Tutmadı |
| 3 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %49.5 | Eksik |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %47.5 | Tutmadı |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %42.9 | Tutmadı |
| 6 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %42.5 | Eksik |
| 7 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %35.7 | Tutmadı |
| 8 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %35.4 | Tutmadı |
| 9 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %33.0 | Tuttu |
| 10 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %26.2 | Tutmadı |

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

<details><summary>İY 1 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %52.6 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %50.9 | Tuttu |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %50.6 | Tuttu |
| 4 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %50.4 | Tutmadı |
| 5 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %46.8 | Tutmadı |
| 6 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %45.8 | Tutmadı |
| 7 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %42.5 | Tuttu |
| 8 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %36.7 | Tutmadı |
| 9 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %34.3 | Tutmadı |
| 10 | 202612301230-baladeyet-al-mahalla-proxy-work-club | 30.12 07.37 | 15.30 | %34.2 | Tutmadı |

</details>

<details><summary>İY X • 22 aday</summary>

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
| 10 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %44.7 | Tuttu |

</details>

<details><summary>İY 2 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %37.2 | Tutmadı |
| 2 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %36.3 | Tutmadı |
| 3 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %35.2 | Tutmadı |
| 4 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %34.8 | Eksik |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %31.0 | Tutmadı |
| 6 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %30.8 | Eksik |
| 7 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %27.5 | Tutmadı |
| 8 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %27.2 | Tuttu |
| 9 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %26.5 | Tutmadı |
| 10 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %22.1 | Tutmadı |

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

<details><summary>İY/MS 1/1 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %48.0 | Tutmadı |
| 2 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %45.7 | Tuttu |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %45.4 | Tuttu |
| 4 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %45.4 | Tutmadı |
| 5 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %41.8 | Tutmadı |
| 6 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %39.8 | Tutmadı |
| 7 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %37.2 | Tuttu |
| 8 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %30.9 | Tutmadı |
| 9 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %28.5 | Tutmadı |
| 10 | 202612301230-baladeyet-al-mahalla-proxy-work-club | 30.12 07.37 | 15.30 | %27.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %6.1 | Tutmadı |
| 2 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %6.0 | Tutmadı |
| 3 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %6.0 | Tutmadı |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %5.9 | Tutmadı |
| 5 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %5.8 | Tutmadı |
| 6 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %5.7 | Eksik |
| 7 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %5.6 | Tuttu |
| 8 | 202612301230-fc-masar-haras-el-hodood | 30.12 07.37 | 15.30 | %5.6 | Tutmadı |
| 9 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %5.4 | Tutmadı |
| 10 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %5.4 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %3.4 | Tutmadı |
| 2 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %3.2 | Tutmadı |
| 3 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %2.9 | Tutmadı |
| 4 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %2.7 | Eksik |
| 5 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %2.7 | Tutmadı |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %2.6 | Tutmadı |
| 7 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %2.5 | Eksik |
| 8 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %2.4 | Tutmadı |
| 9 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %2.0 | Tutmadı |
| 10 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %1.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %21.1 | Tutmadı |
| 2 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %20.7 | Tutmadı |
| 3 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %20.5 | Tutmadı |
| 4 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %20.2 | Tutmadı |
| 5 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %20.1 | Tutmadı |
| 6 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %19.8 | Tutmadı |
| 7 | 202612301230-pharco-fc-la-viena-fc | 30.12 07.37 | 15.30 | %19.5 | Tutmadı |
| 8 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %19.1 | Tutmadı |
| 9 | 202612301230-maleyet-kafr-el-zayiat-ismaily | 30.12 07.37 | 15.30 | %19.0 | Tuttu |
| 10 | 202612301230-baladeyet-al-mahalla-proxy-work-club | 30.12 07.37 | 15.30 | %17.7 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 22 aday</summary>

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
| 10 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %18.2 | Tuttu |

</details>

<details><summary>İY/MS 0/2 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %19.0 | Tuttu |
| 2 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %18.5 | Eksik |
| 3 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %17.7 | Tutmadı |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %16.6 | Tutmadı |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %16.5 | Tutmadı |
| 6 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %16.4 | Eksik |
| 7 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %14.4 | Tutmadı |
| 8 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %13.7 | Tutmadı |
| 9 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %11.9 | Tutmadı |
| 10 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %10.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301255-al-wahda-fc-hatta-sc | 30.12 08.37 | 15.55 | %3.8 | Tutmadı |
| 2 | 202612301255-shabab-al-ahli-dubai-fc-al-ittihad-kalba | 30.12 08.37 | 15.55 | %3.7 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %3.6 | Tutmadı |
| 4 | 202612301215-kuching-city-pulau-pinang | 30.12 07.37 | 15.15 | %3.6 | Tutmadı |
| 5 | 202612301100-buriram-united-bg-pathum-united | 30.12 06.36 | 14.00 | %3.5 | Tutmadı |
| 6 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %3.0 | Tutmadı |
| 7 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %3.0 | Tutmadı |
| 8 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %2.7 | Tutmadı |
| 9 | 202612301230-kahraba-ismailia-el-seka-elhadeed | 30.12 07.37 | 15.30 | %2.7 | Tutmadı |
| 10 | 202612301230-baladeyet-al-mahalla-proxy-work-club | 30.12 07.37 | 15.30 | %2.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %5.9 | Tutmadı |
| 2 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %5.8 | Tutmadı |
| 3 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %5.7 | Tutmadı |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %5.6 | Tutmadı |
| 5 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %5.5 | Tutmadı |
| 6 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %5.5 | Eksik |
| 7 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %5.4 | Tutmadı |
| 8 | 202612301230-fc-masar-haras-el-hodood | 30.12 07.37 | 15.30 | %5.4 | Tutmadı |
| 9 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %5.2 | Tutmadı |
| 10 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %5.2 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 22 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301440-al-adalh-al-zulfi | 30.12 08.37 | 17.40 | %30.2 | Tutmadı |
| 2 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %29.9 | Tutmadı |
| 3 | 202612301230-delta-united-al-nasr-egypt | 30.12 07.37 | 15.30 | %28.2 | Eksik |
| 4 | 202612301100-chiangrai-united-port-fc | 30.12 06.36 | 14.00 | %27.7 | Tutmadı |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %23.9 | Tutmadı |
| 6 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %23.6 | Eksik |
| 7 | 202612301300-al-baqa-a-shabab-al-ordon | 30.12 08.37 | 16.00 | %19.5 | Tutmadı |
| 8 | 202612301230-el-dakhleya-sc-el-mansoura | 30.12 07.37 | 15.30 | %19.0 | Tutmadı |
| 9 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %18.4 | Tuttu |
| 10 | 202612301220-al-saqer-fc-hajer-club | 30.12 07.37 | 15.20 | %13.9 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-30

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 19 | 19 | 0 | 17 / 19 | %89.5 | %68.6 – %97.1 | %84.1 | %41.5 | 0.0725 |
| MS 1 | 3 | 19 | 57 | 1 | 48 / 56 | %85.7 | %74.3 – %92.6 | %79.5 | %41.5 | 0.1192 |
| MS 1 | 5 | 19 | 95 | 1 | 70 / 94 | %74.5 | %64.8 – %82.2 | %73.7 | %41.5 | 0.1563 |
| MS 1 | 10 | 17 | 170 | 6 | 116 / 164 | %70.7 | %63.4 – %77.2 | %68.2 | %41.7 | 0.1756 |
| MS X | 1 | 19 | 19 | 2 | 9 / 17 | %52.9 | %31.0 – %73.8 | %33.6 | %26.7 | 0.2921 |
| MS X | 3 | 19 | 57 | 6 | 23 / 51 | %45.1 | %32.3 – %58.6 | %31.8 | %26.7 | 0.2650 |
| MS X | 5 | 19 | 95 | 10 | 37 / 85 | %43.5 | %33.5 – %54.1 | %30.3 | %26.7 | 0.2609 |
| MS X | 10 | 17 | 170 | 11 | 62 / 159 | %39.0 | %31.8 – %46.7 | %29.1 | %26.6 | 0.2450 |
| MS 2 | 1 | 19 | 19 | 1 | 15 / 18 | %83.3 | %60.8 – %94.2 | %80.2 | %31.7 | 0.1144 |
| MS 2 | 3 | 19 | 57 | 2 | 40 / 55 | %72.7 | %59.8 – %82.7 | %72.7 | %31.7 | 0.1542 |
| MS 2 | 5 | 19 | 95 | 5 | 57 / 90 | %63.3 | %53.0 – %72.6 | %66.2 | %31.7 | 0.1738 |
| MS 2 | 10 | 17 | 170 | 6 | 91 / 164 | %55.5 | %47.8 – %62.9 | %59.8 | %31.7 | 0.2097 |
| 2.5 Üst | 1 | 19 | 19 | 0 | 15 / 19 | %78.9 | %56.7 – %91.5 | %76.6 | %54.3 | 0.1755 |
| 2.5 Üst | 3 | 19 | 57 | 2 | 40 / 55 | %72.7 | %59.8 – %82.7 | %72.0 | %54.3 | 0.1959 |
| 2.5 Üst | 5 | 18 | 90 | 2 | 59 / 88 | %67.0 | %56.7 – %76.0 | %70.0 | %54.3 | 0.2114 |
| 2.5 Üst | 10 | 16 | 160 | 5 | 102 / 155 | %65.8 | %58.0 – %72.8 | %67.6 | %54.1 | 0.2195 |
| KG Var | 1 | 19 | 19 | 2 | 9 / 17 | %52.9 | %31.0 – %73.8 | %66.9 | %53.5 | 0.2646 |
| KG Var | 3 | 19 | 57 | 5 | 32 / 52 | %61.5 | %48.0 – %73.5 | %64.4 | %53.5 | 0.2297 |
| KG Var | 5 | 18 | 90 | 4 | 47 / 86 | %54.7 | %44.2 – %64.7 | %63.1 | %53.5 | 0.2512 |
| KG Var | 10 | 16 | 160 | 7 | 96 / 153 | %62.7 | %54.9 – %70.0 | %61.9 | %53.5 | 0.2367 |
| 2.5 Üst & KG Var | 1 | 19 | 19 | 2 | 10 / 17 | %58.8 | %36.0 – %78.4 | %57.9 | %40.2 | 0.2413 |
| 2.5 Üst & KG Var | 3 | 19 | 57 | 4 | 28 / 53 | %52.8 | %39.7 – %65.6 | %55.1 | %40.2 | 0.2509 |
| 2.5 Üst & KG Var | 5 | 18 | 90 | 4 | 41 / 86 | %47.7 | %37.4 – %58.1 | %53.7 | %40.2 | 0.2511 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 6 | 78 / 154 | %50.6 | %42.8 – %58.4 | %52.4 | %40.1 | 0.2529 |
| MS 1 & 2.5 Üst | 1 | 19 | 19 | 0 | 13 / 19 | %68.4 | %46.0 – %84.6 | %61.7 | %24.5 | 0.2130 |
| MS 1 & 2.5 Üst | 3 | 19 | 57 | 1 | 29 / 56 | %51.8 | %39.0 – %64.3 | %53.8 | %24.5 | 0.2174 |
| MS 1 & 2.5 Üst | 5 | 18 | 90 | 1 | 42 / 89 | %47.2 | %37.2 – %57.5 | %50.2 | %24.6 | 0.2171 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 6 | 66 / 154 | %42.9 | %35.3 – %50.8 | %45.6 | %24.5 | 0.2156 |
| MS X & 2.5 Üst | 1 | 19 | 19 | 2 | 4 / 17 | %23.5 | %9.6 – %47.3 | %10.4 | %8.1 | 0.1958 |
| MS X & 2.5 Üst | 3 | 19 | 57 | 5 | 6 / 52 | %11.5 | %5.4 – %23.0 | %9.6 | %8.1 | 0.1011 |
| MS X & 2.5 Üst | 5 | 18 | 90 | 4 | 11 / 86 | %12.8 | %7.3 – %21.5 | %9.1 | %8.1 | 0.1115 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 8 | 18 / 152 | %11.8 | %7.6 – %17.9 | %8.7 | %8.1 | 0.1039 |
| MS 2 & 2.5 Üst | 1 | 19 | 19 | 0 | 15 / 19 | %78.9 | %56.7 – %91.5 | %56.8 | %21.7 | 0.2066 |
| MS 2 & 2.5 Üst | 3 | 19 | 57 | 1 | 30 / 56 | %53.6 | %40.7 – %66.0 | %47.9 | %21.7 | 0.1986 |
| MS 2 & 2.5 Üst | 5 | 18 | 90 | 1 | 45 / 89 | %50.6 | %40.4 – %60.7 | %43.4 | %21.6 | 0.2067 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 5 | 65 / 155 | %41.9 | %34.5 – %49.8 | %37.8 | %21.5 | 0.2031 |
| İY 1 | 1 | 19 | 19 | 0 | 14 / 19 | %73.7 | %51.2 – %88.2 | %65.8 | %36.7 | 0.1749 |
| İY 1 | 3 | 19 | 57 | 1 | 37 / 56 | %66.1 | %53.0 – %77.1 | %60.6 | %36.7 | 0.2217 |
| İY 1 | 5 | 19 | 95 | 1 | 57 / 94 | %60.6 | %50.5 – %69.9 | %55.8 | %36.7 | 0.2267 |
| İY 1 | 10 | 17 | 170 | 5 | 94 / 165 | %57.0 | %49.3 – %64.3 | %51.5 | %36.8 | 0.2305 |
| İY X | 1 | 19 | 19 | 2 | 10 / 17 | %58.8 | %36.0 – %78.4 | %49.4 | %36.4 | 0.2372 |
| İY X | 3 | 19 | 57 | 6 | 32 / 51 | %62.7 | %49.0 – %74.7 | %47.5 | %36.4 | 0.2472 |
| İY X | 5 | 19 | 95 | 13 | 44 / 82 | %53.7 | %42.9 – %64.0 | %46.1 | %36.4 | 0.2471 |
| İY X | 10 | 17 | 170 | 16 | 71 / 154 | %46.1 | %38.4 – %54.0 | %44.5 | %36.1 | 0.2380 |
| İY 2 | 1 | 19 | 19 | 1 | 14 / 18 | %77.8 | %54.8 – %91.0 | %61.6 | %26.8 | 0.1499 |
| İY 2 | 3 | 19 | 57 | 2 | 33 / 55 | %60.0 | %46.8 – %71.9 | %54.2 | %26.8 | 0.1950 |
| İY 2 | 5 | 19 | 95 | 6 | 45 / 89 | %50.6 | %40.4 – %60.7 | %49.2 | %26.8 | 0.1999 |
| İY 2 | 10 | 17 | 170 | 8 | 75 / 162 | %46.3 | %38.8 – %54.0 | %44.4 | %27.1 | 0.2176 |
| İY 1.5 Üst | 1 | 19 | 19 | 0 | 11 / 19 | %57.9 | %36.3 – %76.9 | %54.3 | %35.3 | 0.2504 |
| İY 1.5 Üst | 3 | 19 | 57 | 1 | 29 / 56 | %51.8 | %39.0 – %64.3 | %50.1 | %35.3 | 0.2393 |
| İY 1.5 Üst | 5 | 18 | 90 | 2 | 43 / 88 | %48.9 | %38.7 – %59.1 | %48.4 | %35.5 | 0.2506 |
| İY 1.5 Üst | 10 | 16 | 160 | 6 | 64 / 154 | %41.6 | %34.1 – %49.5 | %46.5 | %35.1 | 0.2387 |
| İY KG Var | 1 | 19 | 19 | 2 | 4 / 17 | %23.5 | %9.6 – %47.3 | %28.8 | %18.0 | 0.1766 |
| İY KG Var | 3 | 19 | 57 | 5 | 18 / 52 | %34.6 | %23.2 – %48.2 | %27.2 | %18.0 | 0.2389 |
| İY KG Var | 5 | 18 | 90 | 5 | 22 / 85 | %25.9 | %17.8 – %36.1 | %26.5 | %18.1 | 0.1915 |
| İY KG Var | 10 | 16 | 160 | 7 | 37 / 153 | %24.2 | %18.1 – %31.5 | %25.6 | %17.7 | 0.1816 |
| İki Yarıda KG Var | 1 | 19 | 19 | 2 | 2 / 17 | %11.8 | %3.3 – %34.3 | %11.5 | %5.3 | 0.0994 |
| İki Yarıda KG Var | 3 | 19 | 57 | 5 | 7 / 52 | %13.5 | %6.7 – %25.3 | %10.3 | %5.3 | 0.1183 |
| İki Yarıda KG Var | 5 | 18 | 90 | 5 | 8 / 85 | %9.4 | %4.8 – %17.5 | %9.7 | %5.4 | 0.0854 |
| İki Yarıda KG Var | 10 | 16 | 160 | 7 | 11 / 153 | %7.2 | %4.1 – %12.4 | %9.0 | %5.5 | 0.0674 |
| 5.5 Üst | 1 | 19 | 19 | 0 | 6 / 19 | %31.6 | %15.4 – %54.0 | %22.0 | %8.9 | 0.2278 |
| 5.5 Üst | 3 | 19 | 57 | 2 | 12 / 55 | %21.8 | %12.9 – %34.4 | %18.1 | %8.9 | 0.1623 |
| 5.5 Üst | 5 | 18 | 90 | 2 | 17 / 88 | %19.3 | %12.4 – %28.8 | %16.4 | %9.0 | 0.1485 |
| 5.5 Üst | 10 | 16 | 160 | 5 | 27 / 155 | %17.4 | %12.3 – %24.2 | %14.5 | %9.1 | 0.1419 |
| İY 1 & İY 1.5 Üst | 1 | 11 | 11 | 0 | 5 / 11 | %45.5 | %21.3 – %72.0 | %32.1 | %13.1 | 0.2283 |
| İY 1 & İY 1.5 Üst | 3 | 11 | 33 | 1 | 8 / 32 | %25.0 | %13.3 – %42.1 | %26.0 | %13.1 | 0.1691 |
| İY 1 & İY 1.5 Üst | 5 | 10 | 50 | 2 | 10 / 48 | %20.8 | %11.7 – %34.3 | %23.7 | %13.3 | 0.1477 |
| İY 1 & İY 1.5 Üst | 10 | 8 | 80 | 6 | 17 / 74 | %23.0 | %14.9 – %33.7 | %21.1 | %12.5 | 0.1711 |
| İY X & İY 1.5 Üst | 1 | 11 | 11 | 0 | 0 / 11 | %0.0 | %0.0 – %25.9 | %14.0 | %9.9 | 0.0197 |
| İY X & İY 1.5 Üst | 3 | 11 | 33 | 3 | 3 / 30 | %10.0 | %3.5 – %25.6 | %13.2 | %9.9 | 0.0934 |
| İY X & İY 1.5 Üst | 5 | 10 | 50 | 3 | 3 / 47 | %6.4 | %2.2 – %17.2 | %12.9 | %10.0 | 0.0652 |
| İY X & İY 1.5 Üst | 10 | 8 | 80 | 4 | 9 / 76 | %11.8 | %6.4 – %21.0 | %12.7 | %9.5 | 0.1055 |
| İY 2 & İY 1.5 Üst | 1 | 11 | 11 | 0 | 5 / 11 | %45.5 | %21.3 – %72.0 | %26.8 | %12.7 | 0.2437 |
| İY 2 & İY 1.5 Üst | 3 | 11 | 33 | 1 | 9 / 32 | %28.1 | %15.6 – %45.4 | %20.8 | %12.7 | 0.1792 |
| İY 2 & İY 1.5 Üst | 5 | 10 | 50 | 0 | 14 / 50 | %28.0 | %17.5 – %41.7 | %18.5 | %12.8 | 0.1857 |
| İY 2 & İY 1.5 Üst | 10 | 8 | 80 | 5 | 18 / 75 | %24.0 | %15.8 – %34.8 | %16.2 | %13.0 | 0.1700 |
| İY/MS 1/1 | 1 | 19 | 19 | 0 | 14 / 19 | %73.7 | %51.2 – %88.2 | %62.8 | %27.0 | 0.1779 |
| İY/MS 1/1 | 3 | 19 | 57 | 1 | 36 / 56 | %64.3 | %51.2 – %75.5 | %57.1 | %27.0 | 0.2321 |
| İY/MS 1/1 | 5 | 19 | 95 | 1 | 54 / 94 | %57.4 | %47.4 – %67.0 | %51.5 | %27.0 | 0.2311 |
| İY/MS 1/1 | 10 | 17 | 170 | 5 | 82 / 165 | %49.7 | %42.2 – %57.2 | %46.3 | %26.9 | 0.2288 |
| İY/MS 1/0 | 1 | 19 | 19 | 1 | 2 / 18 | %11.1 | %3.1 – %32.8 | %6.3 | %6.3 | 0.1010 |
| İY/MS 1/0 | 3 | 19 | 57 | 6 | 4 / 51 | %7.8 | %3.1 – %18.5 | %6.2 | %6.3 | 0.0725 |
| İY/MS 1/0 | 5 | 19 | 95 | 7 | 7 / 88 | %8.0 | %3.9 – %15.5 | %6.0 | %6.3 | 0.0736 |
| İY/MS 1/0 | 10 | 17 | 170 | 13 | 11 / 157 | %7.0 | %4.0 – %12.1 | %6.0 | %6.4 | 0.0653 |
| İY/MS 1/2 | 1 | 19 | 19 | 3 | 2 / 16 | %12.5 | %3.5 – %36.0 | %4.5 | %3.4 | 0.1149 |
| İY/MS 1/2 | 3 | 19 | 57 | 6 | 2 / 51 | %3.9 | %1.1 – %13.2 | %4.2 | %3.4 | 0.0372 |
| İY/MS 1/2 | 5 | 19 | 95 | 7 | 3 / 88 | %3.4 | %1.2 – %9.5 | %3.9 | %3.4 | 0.0325 |
| İY/MS 1/2 | 10 | 17 | 170 | 9 | 5 / 161 | %3.1 | %1.3 – %7.1 | %3.8 | %3.5 | 0.0299 |
| İY/MS 0/1 | 1 | 19 | 19 | 1 | 4 / 18 | %22.2 | %9.0 – %45.2 | %21.1 | %12.2 | 0.1726 |
| İY/MS 0/1 | 3 | 19 | 57 | 3 | 13 / 54 | %24.1 | %14.6 – %36.9 | %20.3 | %12.2 | 0.1841 |
| İY/MS 0/1 | 5 | 19 | 95 | 6 | 17 / 89 | %19.1 | %12.3 – %28.5 | %19.5 | %12.2 | 0.1528 |
| İY/MS 0/1 | 10 | 17 | 170 | 9 | 30 / 161 | %18.6 | %13.4 – %25.4 | %18.7 | %12.4 | 0.1503 |
| İY/MS 0/0 | 1 | 19 | 19 | 1 | 6 / 18 | %33.3 | %16.3 – %56.3 | %22.5 | %14.5 | 0.2296 |
| İY/MS 0/0 | 3 | 19 | 57 | 5 | 17 / 52 | %32.7 | %21.5 – %46.2 | %20.8 | %14.5 | 0.2308 |
| İY/MS 0/0 | 5 | 19 | 95 | 11 | 23 / 84 | %27.4 | %19.0 – %37.7 | %19.4 | %14.5 | 0.2023 |
| İY/MS 0/0 | 10 | 17 | 170 | 16 | 29 / 154 | %18.8 | %13.4 – %25.7 | %18.1 | %14.1 | 0.1478 |
| İY/MS 0/2 | 1 | 19 | 19 | 0 | 3 / 19 | %15.8 | %5.5 – %37.6 | %21.7 | %9.8 | 0.1399 |
| İY/MS 0/2 | 3 | 19 | 57 | 2 | 11 / 55 | %20.0 | %11.6 – %32.4 | %20.2 | %9.8 | 0.1619 |
| İY/MS 0/2 | 5 | 19 | 95 | 5 | 17 / 90 | %18.9 | %12.1 – %28.2 | %19.0 | %9.8 | 0.1543 |
| İY/MS 0/2 | 10 | 17 | 170 | 11 | 23 / 159 | %14.5 | %9.8 – %20.8 | %18.1 | %9.6 | 0.1235 |
| İY/MS 2/1 | 1 | 19 | 19 | 0 | 0 / 19 | %0.0 | %0.0 – %16.8 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 19 | 57 | 1 | 1 / 56 | %1.8 | %0.3 – %9.4 | %4.2 | %2.6 | 0.0183 |
| İY/MS 2/1 | 5 | 19 | 95 | 3 | 3 / 92 | %3.3 | %1.1 – %9.2 | %4.0 | %2.6 | 0.0316 |
| İY/MS 2/1 | 10 | 17 | 170 | 8 | 4 / 162 | %2.5 | %1.0 – %6.2 | %3.9 | %2.6 | 0.0243 |
| İY/MS 2/0 | 1 | 19 | 19 | 1 | 1 / 18 | %5.6 | %1.0 – %25.8 | %6.1 | %5.7 | 0.0523 |
| İY/MS 2/0 | 3 | 19 | 57 | 5 | 4 / 52 | %7.7 | %3.0 – %18.2 | %6.0 | %5.7 | 0.0711 |
| İY/MS 2/0 | 5 | 19 | 95 | 7 | 7 / 88 | %8.0 | %3.9 – %15.5 | %5.8 | %5.7 | 0.0733 |
| İY/MS 2/0 | 10 | 17 | 170 | 13 | 11 / 157 | %7.0 | %4.0 – %12.1 | %5.8 | %5.8 | 0.0653 |
| İY/MS 2/2 | 1 | 19 | 19 | 1 | 13 / 18 | %72.2 | %49.1 – %87.5 | %58.1 | %18.5 | 0.1638 |
| İY/MS 2/2 | 3 | 19 | 57 | 2 | 30 / 55 | %54.5 | %41.5 – %67.0 | %49.9 | %18.5 | 0.2018 |
| İY/MS 2/2 | 5 | 19 | 95 | 6 | 38 / 89 | %42.7 | %32.9 – %53.1 | %44.1 | %18.5 | 0.1893 |
| İY/MS 2/2 | 10 | 17 | 170 | 9 | 61 / 161 | %37.9 | %30.8 – %45.6 | %38.4 | %18.6 | 0.2019 |

### 2026-12-30 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %87.4 | Tuttu |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %69.2 | Tuttu |
| 3 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %66.7 | Tutmadı |
| 4 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %65.8 | Tutmadı |
| 5 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %61.6 | Tuttu |
| 6 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %53.7 | Tuttu |
| 7 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %51.1 | Tuttu |
| 8 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %50.8 | Tuttu |
| 9 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %50.8 | Eksik |
| 10 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %47.2 | Eksik |

</details>

<details><summary>MS X • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-difaa-el-jadida-maghreb-de-fes | 30.12 12.23 | 23.00 | %33.6 | Tuttu |
| 2 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %32.6 | Tutmadı |
| 3 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %30.5 | Eksik |
| 4 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %30.2 | Eksik |
| 5 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %30.0 | Tuttu |
| 6 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %29.8 | Tutmadı |
| 7 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %28.4 | Tuttu |
| 8 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %28.1 | Tuttu |
| 9 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %27.9 | Tutmadı |
| 10 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %26.9 | Tuttu |

</details>

<details><summary>MS 2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %67.9 | Tutmadı |
| 2 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %66.7 | Tutmadı |
| 3 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %64.7 | Tuttu |
| 4 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %63.9 | Tuttu |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %60.6 | Tutmadı |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %58.5 | Tuttu |
| 7 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %55.8 | Tuttu |
| 8 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %51.8 | Tuttu |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %48.6 | Tuttu |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %47.9 | Tuttu |

</details>

<details><summary>2.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %72.1 | Tuttu |
| 2 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %70.0 | Tuttu |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %69.8 | Tuttu |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %64.9 | Tuttu |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %64.3 | Tutmadı |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %60.2 | Tuttu |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %57.9 | Tuttu |
| 8 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %57.0 | Tuttu |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %56.4 | Tutmadı |
| 10 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %55.8 | Tutmadı |

</details>

<details><summary>KG Var • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %70.0 | Tuttu |
| 2 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %64.4 | Tuttu |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %63.4 | Tuttu |
| 4 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %60.8 | Tuttu |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %60.6 | Tutmadı |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %59.5 | Tuttu |
| 7 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %59.1 | Tuttu |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %58.9 | Tutmadı |
| 9 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %58.8 | Tuttu |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %58.1 | Tutmadı |

</details>

<details><summary>2.5 Üst &amp; KG Var • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %60.7 | Tuttu |
| 2 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %55.5 | Tuttu |
| 3 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %54.5 | Tuttu |
| 4 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %51.4 | Tutmadı |
| 5 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %49.1 | Tuttu |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %48.9 | Tuttu |
| 7 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %47.1 | Tutmadı |
| 8 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %46.9 | Tutmadı |
| 9 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %46.5 | Tuttu |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %45.9 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %67.3 | Tuttu |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %45.5 | Tuttu |
| 3 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %39.7 | Tutmadı |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %37.3 | Tuttu |
| 5 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %34.9 | Tutmadı |
| 6 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %29.7 | Tutmadı |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %29.7 | Tuttu |
| 8 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %29.7 | Eksik |
| 9 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %28.8 | Tutmadı |
| 10 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %27.8 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %12.3 | Tutmadı |
| 2 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %9.8 | Tutmadı |
| 3 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %9.0 | Tutmadı |
| 4 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %8.5 | Tutmadı |
| 5 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %8.3 | Tutmadı |
| 6 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %8.3 | Tuttu |
| 7 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %8.3 | Tutmadı |
| 8 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %8.2 | Tuttu |
| 9 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %8.2 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %8.1 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %49.3 | Tuttu |
| 2 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %44.0 | Tutmadı |
| 3 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %40.9 | Tutmadı |
| 4 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %38.9 | Tuttu |
| 5 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %38.7 | Tuttu |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %37.4 | Tuttu |
| 7 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %32.1 | Tutmadı |
| 8 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %31.0 | Tutmadı |
| 9 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %28.0 | Tuttu |
| 10 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %24.4 | Tutmadı |

</details>

<details><summary>İY 1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %67.4 | Tuttu |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %50.6 | Tuttu |
| 3 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %46.8 | Tutmadı |
| 4 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %46.7 | Tutmadı |
| 5 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %45.3 | Tuttu |
| 6 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %40.8 | Tuttu |
| 7 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %40.4 | Tuttu |
| 8 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %36.5 | Eksik |
| 9 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %36.2 | Tuttu |
| 10 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %36.0 | Tuttu |

</details>

<details><summary>İY X • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-difaa-el-jadida-maghreb-de-fes | 30.12 12.23 | 23.00 | %50.3 | Tuttu |
| 2 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %47.8 | Eksik |
| 3 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %47.7 | Tutmadı |
| 4 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %47.0 | Tutmadı |
| 5 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %46.2 | Eksik |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %46.0 | Tutmadı |
| 7 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %44.7 | Tuttu |
| 8 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %42.3 | Tuttu |
| 9 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %41.9 | Tutmadı |
| 10 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %41.3 | Tutmadı |

</details>

<details><summary>İY 2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %48.5 | Tutmadı |
| 2 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %47.9 | Tutmadı |
| 3 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %46.6 | Tutmadı |
| 4 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %45.3 | Tuttu |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %45.0 | Tutmadı |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %42.1 | Tuttu |
| 7 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %41.5 | Tuttu |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %36.6 | Tutmadı |
| 9 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %36.3 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %36.1 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %50.8 | Tuttu |
| 2 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %48.1 | Tuttu |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %47.8 | Tuttu |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %43.9 | Tuttu |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %43.5 | Tutmadı |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %40.2 | Tuttu |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %39.1 | Tuttu |
| 8 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %38.2 | Tuttu |
| 9 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %37.6 | Tutmadı |
| 10 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %37.4 | Tutmadı |

</details>

<details><summary>İY KG Var • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %30.5 | Tuttu |
| 2 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %27.1 | Tuttu |
| 3 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %26.6 | Tuttu |
| 4 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %24.8 | Tutmadı |
| 5 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %23.9 | Tutmadı |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %23.3 | Tuttu |
| 7 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %22.7 | Tuttu |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %22.4 | Tutmadı |
| 9 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %22.1 | Tuttu |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %21.9 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %12.7 | Tutmadı |
| 2 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %9.8 | Tutmadı |
| 3 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %9.7 | Tutmadı |
| 4 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %8.2 | Tutmadı |
| 5 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %7.7 | Tutmadı |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %7.4 | Tutmadı |
| 7 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %7.0 | Tutmadı |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %6.9 | Tutmadı |
| 9 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %6.8 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %6.6 | Tutmadı |

</details>

<details><summary>5.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %16.8 | Tutmadı |
| 2 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %15.1 | Tuttu |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %14.4 | Tutmadı |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %11.6 | Tutmadı |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %10.9 | Tutmadı |
| 6 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %8.9 | Tutmadı |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %8.0 | Tutmadı |
| 8 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %7.6 | Tutmadı |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %7.3 | Tutmadı |
| 10 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %7.1 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %40.8 | Tuttu |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %24.1 | Tuttu |
| 3 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %20.5 | Tutmadı |
| 4 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %19.9 | Tuttu |
| 5 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %18.1 | Tutmadı |
| 6 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %16.9 | Tuttu |
| 7 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %15.6 | Tuttu |
| 8 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %15.0 | Eksik |
| 9 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %14.5 | Tuttu |
| 10 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %14.4 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %15.5 | Tutmadı |
| 2 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %14.0 | Tutmadı |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %13.5 | Tuttu |
| 4 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %13.3 | Tutmadı |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %13.0 | Tutmadı |
| 6 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %12.9 | Tuttu |
| 7 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %12.8 | Tutmadı |
| 8 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %12.8 | Tuttu |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %12.7 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %12.6 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %26.5 | Tutmadı |
| 2 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %23.0 | Tutmadı |
| 3 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %20.6 | Tutmadı |
| 4 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %19.7 | Tuttu |
| 5 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %19.5 | Tuttu |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %18.6 | Tutmadı |
| 7 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %16.0 | Tutmadı |
| 8 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %15.7 | Tutmadı |
| 9 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %15.4 | Tutmadı |
| 10 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %12.1 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %65.1 | Tuttu |
| 2 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %45.4 | Tuttu |
| 3 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %42.1 | Tutmadı |
| 4 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %41.8 | Tutmadı |
| 5 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %39.2 | Tuttu |
| 6 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %33.4 | Tuttu |
| 7 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %32.0 | Tuttu |
| 8 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %29.7 | Tuttu |
| 9 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %29.6 | Eksik |
| 10 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %28.5 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %6.6 | Tutmadı |
| 2 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %6.2 | Tutmadı |
| 3 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %6.2 | Tuttu |
| 4 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %6.1 | Tutmadı |
| 5 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %6.1 | Tutmadı |
| 6 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %6.0 | Tutmadı |
| 7 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %6.0 | Tutmadı |
| 8 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %5.9 | Tutmadı |
| 9 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %5.9 | Tutmadı |
| 10 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %5.9 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %4.7 | Tutmadı |
| 2 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %4.3 | Tutmadı |
| 3 | 202612302000-humble-lion-fc-treasure-beach-fc | 30.12 15.24 | 23.00 | %4.2 | Tutmadı |
| 4 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %4.0 | Tutmadı |
| 5 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %4.0 | Tutmadı |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %3.7 | Tutmadı |
| 7 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %3.6 | Tuttu |
| 8 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %3.6 | Tutmadı |
| 9 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %3.5 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %3.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %21.9 | Tutmadı |
| 2 | 202612301600-al-faisaly-sc-al-salt-sc | 30.12 08.37 | 19.00 | %21.1 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %20.1 | Tutmadı |
| 4 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %18.9 | Tutmadı |
| 5 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %18.9 | Eksik |
| 6 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %18.8 | Tutmadı |
| 7 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %18.6 | Tutmadı |
| 8 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %16.8 | Tutmadı |
| 9 | 202612301930-newcastle-nottm-forest | 30.12 12.23 | 22.30 | %15.6 | Tutmadı |
| 10 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %15.5 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-difaa-el-jadida-maghreb-de-fes | 30.12 12.23 | 23.00 | %22.9 | Tuttu |
| 2 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %21.1 | Tutmadı |
| 3 | 202612302000-rs-berkane-fath-union-sport | 30.12 17.09 | 23.00 | %20.5 | Eksik |
| 4 | 202612302000-renaissance-de-berkane-fus-de-rabat | 30.12 12.23 | 23.00 | %19.9 | Tutmadı |
| 5 | 202612301600-wydad-sportif-temara-raja-club-athletic | 30.12 08.37 | 19.00 | %19.3 | Eksik |
| 6 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %18.9 | Tutmadı |
| 7 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %17.6 | Tutmadı |
| 8 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %16.3 | Tutmadı |
| 9 | 202612301900-cr-belouizdad-cs-constantine | 30.12 15.24 | 22.00 | %16.0 | Tuttu |
| 10 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %15.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %21.6 | Tutmadı |
| 2 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %21.3 | Tutmadı |
| 3 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %20.5 | Tutmadı |
| 4 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %19.1 | Tutmadı |
| 5 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %19.0 | Tuttu |
| 6 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %17.9 | Tutmadı |
| 7 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %17.8 | Tuttu |
| 8 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %17.5 | Tutmadı |
| 9 | 202612302000-difaa-el-jadida-maghreb-de-fes | 30.12 12.23 | 23.00 | %16.9 | Tutmadı |
| 10 | 202612301600-widad-temara-raja-casablanca | 30.12 08.37 | 19.00 | %16.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %4.0 | Tutmadı |
| 2 | 202612302000-humble-lion-fc-treasure-beach-fc | 30.12 15.24 | 23.00 | %3.9 | Tutmadı |
| 3 | 202612301545-al-jazira-baniyas-club | 30.12 08.37 | 18.45 | %3.6 | Tutmadı |
| 4 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %3.6 | Tutmadı |
| 5 | 202612301930-man-utd-sunderland | 30.12 12.23 | 22.30 | %3.6 | Tutmadı |
| 6 | 202612301945-hibernian-st-mirren | 30.12 12.23 | 22.45 | %3.5 | Tutmadı |
| 7 | 202612301945-rangers-dundee | 30.12 12.23 | 22.45 | %3.4 | Tutmadı |
| 8 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %3.3 | Tutmadı |
| 9 | 202612301800-club-tijuana-fc-juarez | 30.12 12.23 | 21.00 | %3.2 | Eksik |
| 10 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %3.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302015-aston-villa-liverpool | 30.12 12.23 | 23.15 | %6.4 | Tutmadı |
| 2 | 202612302015-lusitania-de-lourosa-uniao-de-leiria | 30.12 12.23 | 23.15 | %6.0 | Tuttu |
| 3 | 202612302015-estoril-alverca | 30.12 12.23 | 23.15 | %5.9 | Tutmadı |
| 4 | 202612301945-kilmarnock-falkirk | 30.12 12.23 | 22.45 | %5.8 | Tutmadı |
| 5 | 202612301945-aberdeen-motherwell | 30.12 12.23 | 22.45 | %5.8 | Tutmadı |
| 6 | 202612301800-benfica-b-sporting-cp-b | 30.12 09.37 | 21.00 | %5.8 | Tutmadı |
| 7 | 202612301945-carrick-rangers-glentoran-fc | 30.12 12.23 | 22.45 | %5.8 | Tutmadı |
| 8 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %5.7 | Tutmadı |
| 9 | 202612301830-maccabi-tel-aviv-hapoel-be-er-sheva | 30.12 12.23 | 21.30 | %5.7 | Tutmadı |
| 10 | 202612301800-wydad-casablanca-far-rabat | 30.12 12.23 | 21.00 | %5.7 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 33 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612302000-dunbeholden-fc-montego-bay-united | 30.12 15.24 | 23.00 | %43.3 | Tutmadı |
| 2 | 202612301800-hapoel-ramat-gan-hapoel-tel-aviv | 30.12 12.23 | 21.00 | %41.6 | Tutmadı |
| 3 | 202612301945-dundee-utd-celtic | 30.12 12.23 | 22.45 | %41.4 | Tutmadı |
| 4 | 202612301930-fulham-arsenal | 30.12 12.23 | 22.30 | %40.1 | Tuttu |
| 5 | 202612301945-st-johnstone-hearts | 30.12 12.23 | 22.45 | %38.3 | Tutmadı |
| 6 | 202612302015-ipswich-chelsea | 30.12 12.23 | 23.15 | %35.7 | Tuttu |
| 7 | 202612301930-coventry-brentford | 30.12 12.23 | 22.30 | %34.3 | Tuttu |
| 8 | 202612301800-feirense-tondela | 30.12 09.37 | 21.00 | %29.9 | Tutmadı |
| 9 | 202612301745-hapoel-haifa-maccabi-netanya | 30.12 12.23 | 20.45 | %28.8 | Tutmadı |
| 10 | 202612301930-crystal-palace-bournemouth | 30.12 12.23 | 22.30 | %28.3 | Tutmadı |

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
| 18 | 2.5 Üst | 1 | 8 | 4/8 · 4/8 | 0.2524 · 0.2557 |
| 18 | 2.5 Üst | 3 | 21 | 12/21 · 12/21 | 0.2157 · 0.2165 |
| 18 | 2.5 Üst | 5 | 20 | 13/20 · 13/20 | 0.2184 · 0.2194 |
| 18 | 2.5 Üst | 10 | 20 | 13/20 · 13/20 | 0.2023 · 0.2010 |
| 18 | 2.5 Üst & KG Var | 1 | 8 | 2/8 · 2/8 | 0.2152 · 0.2188 |
| 18 | 2.5 Üst & KG Var | 3 | 21 | 7/21 · 7/21 | 0.2338 · 0.2344 |
| 18 | 2.5 Üst & KG Var | 5 | 20 | 9/20 · 9/20 | 0.2395 · 0.2413 |
| 18 | 2.5 Üst & KG Var | 10 | 20 | 11/20 · 10/20 | 0.2391 · 0.2357 |
| 18 | KG Var | 1 | 8 | 4/8 · 3/8 | 0.2282 · 0.2663 |
| 18 | KG Var | 3 | 21 | 11/21 · 12/21 | 0.2603 · 0.2486 |
| 18 | KG Var | 5 | 20 | 11/20 · 11/20 | 0.2426 · 0.2449 |
| 18 | KG Var | 10 | 20 | 14/20 · 14/20 | 0.2148 · 0.2137 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 11 | 1 | 3 | 4 |
| 12 | Gol uzmanı v1 (gölge) | 11 | 1 | 3 | 4 |
| 18 | Kapanış | 9 | 3 | 3 | 5 |
| 18 | Gol uzmanı v1 (gölge) | 9 | 3 | 3 | 5 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 4 | 0 | 14/20 | 16 | 12/16 |
| 12 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 11/19 | 19 | 11/18 |
| 12 | KG Var | 59.40% | 4 | 0 | 12/19 | 16 | 9/15 |
| 18 | 2.5 Üst | 61.68% | 4 | 1 | 13/20 | 13 | 9/13 |
| 18 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 9/20 | 14 | 7/14 |
| 18 | KG Var | 59.40% | 4 | 0 | 11/20 | 14 | 9/14 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 3/4 | 14 | 0 | 9 / 9 | 0 / 0 |
| 12 | İlk 3 | 6/6 | 18 | 0 | 9 / 9 | 0 / 0 |
| 12 | İlk 5 | 3/4 | 15 | 0 | 9 / 9 | 0 / 0 |
| 18 | Eleme | 4/4 | 14 | 1 | 7 / 7 | 1 / 1 |
| 18 | İlk 3 | 7/7 | 21 | 1 | 7 / 7 | 0 / 0 |
| 18 | İlk 5 | 4/4 | 20 | 2 | 9 / 9 | 1 / 1 |
