# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-26

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 14 | 14 | 4 | 8 / 10 | %80.0 | %49.0 – %94.3 | %89.5 | %42.4 | 0.1674 |
| MS 1 | 3 | 14 | 42 | 6 | 32 / 36 | %88.9 | %74.7 – %95.6 | %84.8 | %42.4 | 0.1023 |
| MS 1 | 5 | 14 | 70 | 9 | 51 / 61 | %83.6 | %72.4 – %90.8 | %80.6 | %42.4 | 0.1331 |
| MS 1 | 10 | 14 | 140 | 21 | 86 / 119 | %72.3 | %63.6 – %79.5 | %73.2 | %42.4 | 0.1633 |
| MS X | 1 | 14 | 14 | 3 | 6 / 11 | %54.5 | %28.0 – %78.7 | %34.7 | %24.2 | 0.2849 |
| MS X | 3 | 14 | 42 | 4 | 16 / 38 | %42.1 | %27.9 – %57.8 | %33.3 | %24.2 | 0.2511 |
| MS X | 5 | 14 | 70 | 8 | 21 / 62 | %33.9 | %23.3 – %46.3 | %32.7 | %24.2 | 0.2218 |
| MS X | 10 | 14 | 140 | 20 | 39 / 120 | %32.5 | %24.8 – %41.3 | %31.1 | %24.2 | 0.2168 |
| MS 2 | 1 | 14 | 14 | 3 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %33.4 | 0.0151 |
| MS 2 | 3 | 14 | 42 | 6 | 31 / 36 | %86.1 | %71.3 – %93.9 | %81.0 | %33.4 | 0.1148 |
| MS 2 | 5 | 14 | 70 | 7 | 48 / 63 | %76.2 | %64.4 – %85.0 | %74.9 | %33.4 | 0.1574 |
| MS 2 | 10 | 14 | 140 | 16 | 78 / 124 | %62.9 | %54.1 – %70.9 | %65.5 | %33.4 | 0.1957 |
| 2.5 Üst | 1 | 14 | 14 | 1 | 9 / 13 | %69.2 | %42.4 – %87.3 | %78.2 | %54.5 | 0.2184 |
| 2.5 Üst | 3 | 14 | 42 | 2 | 29 / 40 | %72.5 | %57.2 – %83.9 | %74.2 | %54.5 | 0.2035 |
| 2.5 Üst | 5 | 14 | 70 | 4 | 46 / 66 | %69.7 | %57.8 – %79.4 | %71.6 | %54.5 | 0.2081 |
| 2.5 Üst | 10 | 13 | 130 | 14 | 77 / 116 | %66.4 | %57.4 – %74.3 | %69.1 | %54.6 | 0.2159 |
| KG Var | 1 | 14 | 14 | 1 | 9 / 13 | %69.2 | %42.4 – %87.3 | %66.4 | %55.6 | 0.2315 |
| KG Var | 3 | 14 | 42 | 4 | 24 / 38 | %63.2 | %47.3 – %76.6 | %65.0 | %55.6 | 0.2373 |
| KG Var | 5 | 14 | 70 | 5 | 40 / 65 | %61.5 | %49.4 – %72.4 | %64.0 | %55.6 | 0.2397 |
| KG Var | 10 | 13 | 130 | 18 | 67 / 112 | %59.8 | %50.6 – %68.4 | %62.5 | %55.7 | 0.2398 |
| 2.5 Üst & KG Var | 1 | 14 | 14 | 1 | 10 / 13 | %76.9 | %49.7 – %91.8 | %57.4 | %43.6 | 0.2409 |
| 2.5 Üst & KG Var | 3 | 14 | 42 | 4 | 24 / 38 | %63.2 | %47.3 – %76.6 | %56.0 | %43.6 | 0.2541 |
| 2.5 Üst & KG Var | 5 | 14 | 70 | 7 | 36 / 63 | %57.1 | %44.9 – %68.6 | %54.5 | %43.6 | 0.2417 |
| 2.5 Üst & KG Var | 10 | 13 | 130 | 15 | 60 / 115 | %52.2 | %43.1 – %61.1 | %52.8 | %43.7 | 0.2535 |
| MS 1 & 2.5 Üst | 1 | 14 | 14 | 1 | 9 / 13 | %69.2 | %42.4 – %87.3 | %68.8 | %26.2 | 0.2176 |
| MS 1 & 2.5 Üst | 3 | 14 | 42 | 4 | 21 / 38 | %55.3 | %39.7 – %69.9 | %60.4 | %26.2 | 0.2337 |
| MS 1 & 2.5 Üst | 5 | 14 | 70 | 6 | 31 / 64 | %48.4 | %36.6 – %60.4 | %55.3 | %26.2 | 0.2240 |
| MS 1 & 2.5 Üst | 10 | 13 | 130 | 13 | 50 / 117 | %42.7 | %34.1 – %51.8 | %49.8 | %26.3 | 0.2196 |
| MS X & 2.5 Üst | 1 | 14 | 14 | 1 | 2 / 13 | %15.4 | %4.3 – %42.2 | %10.1 | %8.0 | 0.1328 |
| MS X & 2.5 Üst | 3 | 14 | 42 | 4 | 2 / 38 | %5.3 | %1.5 – %17.3 | %9.6 | %8.0 | 0.0514 |
| MS X & 2.5 Üst | 5 | 14 | 70 | 5 | 7 / 65 | %10.8 | %5.3 – %20.6 | %9.3 | %8.0 | 0.0945 |
| MS X & 2.5 Üst | 10 | 13 | 130 | 16 | 12 / 114 | %10.5 | %6.1 – %17.5 | %8.9 | %7.9 | 0.0944 |
| MS 2 & 2.5 Üst | 1 | 14 | 14 | 1 | 10 / 13 | %76.9 | %49.7 – %91.8 | %61.3 | %20.3 | 0.1768 |
| MS 2 & 2.5 Üst | 3 | 14 | 42 | 2 | 24 / 40 | %60.0 | %44.6 – %73.7 | %52.9 | %20.3 | 0.2344 |
| MS 2 & 2.5 Üst | 5 | 14 | 70 | 4 | 35 / 66 | %53.0 | %41.2 – %64.6 | %48.1 | %20.3 | 0.2289 |
| MS 2 & 2.5 Üst | 10 | 13 | 130 | 11 | 49 / 119 | %41.2 | %32.7 – %50.2 | %42.3 | %20.3 | 0.2149 |
| İY 1 | 1 | 14 | 14 | 4 | 7 / 10 | %70.0 | %39.7 – %89.2 | %71.1 | %34.0 | 0.2178 |
| İY 1 | 3 | 14 | 42 | 6 | 26 / 36 | %72.2 | %56.0 – %84.2 | %65.4 | %34.0 | 0.2201 |
| İY 1 | 5 | 14 | 70 | 10 | 43 / 60 | %71.7 | %59.2 – %81.5 | %61.5 | %34.0 | 0.2177 |
| İY 1 | 10 | 14 | 140 | 22 | 69 / 118 | %58.5 | %49.5 – %67.0 | %55.6 | %34.0 | 0.2215 |
| İY X | 1 | 14 | 14 | 0 | 10 / 14 | %71.4 | %45.4 – %88.3 | %50.3 | %37.5 | 0.2325 |
| İY X | 3 | 14 | 42 | 5 | 24 / 37 | %64.9 | %48.8 – %78.2 | %49.0 | %37.5 | 0.2447 |
| İY X | 5 | 14 | 70 | 10 | 35 / 60 | %58.3 | %45.7 – %69.9 | %48.1 | %37.5 | 0.2416 |
| İY X | 10 | 14 | 140 | 26 | 59 / 114 | %51.8 | %42.7 – %60.7 | %46.6 | %37.5 | 0.2441 |
| İY 2 | 1 | 14 | 14 | 3 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %28.5 | 0.1955 |
| İY 2 | 3 | 14 | 42 | 6 | 24 / 36 | %66.7 | %50.3 – %79.8 | %61.0 | %28.5 | 0.2104 |
| İY 2 | 5 | 14 | 70 | 8 | 37 / 62 | %59.7 | %47.3 – %71.0 | %55.7 | %28.5 | 0.2192 |
| İY 2 | 10 | 14 | 140 | 18 | 64 / 122 | %52.5 | %43.7 – %61.1 | %48.4 | %28.5 | 0.2268 |
| İY 1.5 Üst | 1 | 14 | 14 | 1 | 8 / 13 | %61.5 | %35.5 – %82.3 | %55.7 | %37.4 | 0.2692 |
| İY 1.5 Üst | 3 | 14 | 42 | 3 | 20 / 39 | %51.3 | %36.2 – %66.1 | %51.9 | %37.4 | 0.2535 |
| İY 1.5 Üst | 5 | 14 | 70 | 6 | 29 / 64 | %45.3 | %33.7 – %57.4 | %49.6 | %37.4 | 0.2507 |
| İY 1.5 Üst | 10 | 13 | 130 | 16 | 51 / 114 | %44.7 | %35.9 – %53.9 | %47.4 | %37.4 | 0.2517 |
| İY KG Var | 1 | 14 | 14 | 3 | 3 / 11 | %27.3 | %9.7 – %56.6 | %28.1 | %21.2 | 0.2161 |
| İY KG Var | 3 | 14 | 42 | 7 | 10 / 35 | %28.6 | %16.3 – %45.1 | %27.3 | %21.2 | 0.2197 |
| İY KG Var | 5 | 14 | 70 | 10 | 16 / 60 | %26.7 | %17.1 – %39.0 | %26.6 | %21.2 | 0.2003 |
| İY KG Var | 10 | 13 | 130 | 20 | 27 / 110 | %24.5 | %17.5 – %33.4 | %25.6 | %21.2 | 0.1899 |
| İki Yarıda KG Var | 1 | 14 | 14 | 3 | 1 / 11 | %9.1 | %1.6 – %37.7 | %10.9 | %5.8 | 0.0891 |
| İki Yarıda KG Var | 3 | 14 | 42 | 7 | 3 / 35 | %8.6 | %3.0 – %22.4 | %10.3 | %5.8 | 0.0819 |
| İki Yarıda KG Var | 5 | 14 | 70 | 10 | 6 / 60 | %10.0 | %4.7 – %20.1 | %9.8 | %5.8 | 0.0911 |
| İki Yarıda KG Var | 10 | 13 | 130 | 20 | 8 / 110 | %7.3 | %3.7 – %13.7 | %9.1 | %5.7 | 0.0685 |
| 5.5 Üst | 1 | 14 | 14 | 1 | 2 / 13 | %15.4 | %4.3 – %42.2 | %23.5 | %8.1 | 0.1405 |
| 5.5 Üst | 3 | 14 | 42 | 2 | 10 / 40 | %25.0 | %14.2 – %40.2 | %19.7 | %8.1 | 0.1892 |
| 5.5 Üst | 5 | 14 | 70 | 4 | 11 / 66 | %16.7 | %9.6 – %27.4 | %17.7 | %8.1 | 0.1339 |
| 5.5 Üst | 10 | 13 | 130 | 14 | 19 / 116 | %16.4 | %10.7 – %24.2 | %15.5 | %8.2 | 0.1325 |
| İY 1 & İY 1.5 Üst | 1 | 7 | 7 | 1 | 3 / 6 | %50.0 | %18.8 – %81.2 | %38.0 | %11.7 | 0.2431 |
| İY 1 & İY 1.5 Üst | 3 | 7 | 21 | 4 | 4 / 17 | %23.5 | %9.6 – %47.3 | %31.0 | %11.7 | 0.1582 |
| İY 1 & İY 1.5 Üst | 5 | 7 | 35 | 5 | 4 / 30 | %13.3 | %5.3 – %29.7 | %26.7 | %11.7 | 0.1125 |
| İY 1 & İY 1.5 Üst | 10 | 6 | 60 | 13 | 7 / 47 | %14.9 | %7.4 – %27.7 | %23.9 | %11.4 | 0.1284 |
| İY X & İY 1.5 Üst | 1 | 7 | 7 | 1 | 1 / 6 | %16.7 | %3.0 – %56.4 | %13.9 | %11.2 | 0.1414 |
| İY X & İY 1.5 Üst | 3 | 7 | 21 | 4 | 2 / 17 | %11.8 | %3.3 – %34.3 | %13.4 | %11.2 | 0.1046 |
| İY X & İY 1.5 Üst | 5 | 7 | 35 | 5 | 4 / 30 | %13.3 | %5.3 – %29.7 | %13.2 | %11.2 | 0.1163 |
| İY X & İY 1.5 Üst | 10 | 6 | 60 | 11 | 5 / 49 | %10.2 | %4.4 – %21.8 | %13.0 | %10.9 | 0.0937 |
| İY 2 & İY 1.5 Üst | 1 | 7 | 7 | 1 | 3 / 6 | %50.0 | %18.8 – %81.2 | %30.8 | %11.7 | 0.3066 |
| İY 2 & İY 1.5 Üst | 3 | 7 | 21 | 2 | 6 / 19 | %31.6 | %15.4 – %54.0 | %24.7 | %11.7 | 0.2040 |
| İY 2 & İY 1.5 Üst | 5 | 7 | 35 | 4 | 9 / 31 | %29.0 | %16.1 – %46.6 | %21.7 | %11.7 | 0.1883 |
| İY 2 & İY 1.5 Üst | 10 | 6 | 60 | 10 | 14 / 50 | %28.0 | %17.5 – %41.7 | %19.6 | %11.9 | 0.1979 |
| İY/MS 1/1 | 1 | 14 | 14 | 4 | 7 / 10 | %70.0 | %39.7 – %89.2 | %69.0 | %24.9 | 0.2190 |
| İY/MS 1/1 | 3 | 14 | 42 | 6 | 26 / 36 | %72.2 | %56.0 – %84.2 | %62.5 | %24.9 | 0.2276 |
| İY/MS 1/1 | 5 | 14 | 70 | 9 | 40 / 61 | %65.6 | %53.0 – %76.3 | %57.9 | %24.9 | 0.2324 |
| İY/MS 1/1 | 10 | 14 | 140 | 22 | 61 / 118 | %51.7 | %42.8 – %60.5 | %51.0 | %24.9 | 0.2220 |
| İY/MS 1/0 | 1 | 14 | 14 | 3 | 2 / 11 | %18.2 | %5.1 – %47.7 | %6.3 | %6.0 | 0.1625 |
| İY/MS 1/0 | 3 | 14 | 42 | 8 | 2 / 34 | %5.9 | %1.6 – %19.1 | %6.3 | %6.0 | 0.0552 |
| İY/MS 1/0 | 5 | 14 | 70 | 10 | 2 / 60 | %3.3 | %0.9 – %11.4 | %6.2 | %6.0 | 0.0329 |
| İY/MS 1/0 | 10 | 14 | 140 | 25 | 6 / 115 | %5.2 | %2.4 – %10.9 | %6.1 | %6.0 | 0.0495 |
| İY/MS 1/2 | 1 | 14 | 14 | 3 | 2 / 11 | %18.2 | %5.1 – %47.7 | %4.6 | %3.2 | 0.1679 |
| İY/MS 1/2 | 3 | 14 | 42 | 8 | 2 / 34 | %5.9 | %1.6 – %19.1 | %4.4 | %3.2 | 0.0556 |
| İY/MS 1/2 | 5 | 14 | 70 | 11 | 4 / 59 | %6.8 | %2.7 – %16.2 | %4.2 | %3.2 | 0.0638 |
| İY/MS 1/2 | 10 | 14 | 140 | 19 | 4 / 121 | %3.3 | %1.3 – %8.2 | %3.9 | %3.2 | 0.0318 |
| İY/MS 0/1 | 1 | 14 | 14 | 2 | 0 / 12 | %0.0 | %0.0 – %24.3 | %21.8 | %14.9 | 0.0477 |
| İY/MS 0/1 | 3 | 14 | 42 | 5 | 6 / 37 | %16.2 | %7.7 – %31.1 | %21.1 | %14.9 | 0.1393 |
| İY/MS 0/1 | 5 | 14 | 70 | 11 | 12 / 59 | %20.3 | %12.0 – %32.3 | %20.5 | %14.9 | 0.1637 |
| İY/MS 0/1 | 10 | 14 | 140 | 22 | 20 / 118 | %16.9 | %11.2 – %24.7 | %19.5 | %14.9 | 0.1414 |
| İY/MS 0/0 | 1 | 14 | 14 | 0 | 5 / 14 | %35.7 | %16.3 – %61.2 | %23.3 | %12.5 | 0.2382 |
| İY/MS 0/0 | 3 | 14 | 42 | 6 | 10 / 36 | %27.8 | %15.8 – %44.0 | %22.2 | %12.5 | 0.2001 |
| İY/MS 0/0 | 5 | 14 | 70 | 11 | 13 / 59 | %22.0 | %13.4 – %34.1 | %21.5 | %12.5 | 0.1687 |
| İY/MS 0/0 | 10 | 14 | 140 | 25 | 24 / 115 | %20.9 | %14.4 – %29.2 | %19.9 | %12.5 | 0.1627 |
| İY/MS 0/2 | 1 | 14 | 14 | 1 | 1 / 13 | %7.7 | %1.4 – %33.3 | %22.5 | %10.1 | 0.0929 |
| İY/MS 0/2 | 3 | 14 | 42 | 7 | 8 / 35 | %22.9 | %12.1 – %39.0 | %21.5 | %10.1 | 0.1781 |
| İY/MS 0/2 | 5 | 14 | 70 | 8 | 13 / 62 | %21.0 | %12.7 – %32.6 | %20.7 | %10.1 | 0.1673 |
| İY/MS 0/2 | 10 | 14 | 140 | 18 | 26 / 122 | %21.3 | %15.0 – %29.4 | %19.5 | %10.1 | 0.1686 |
| İY/MS 2/1 | 1 | 14 | 14 | 3 | 0 / 11 | %0.0 | %0.0 – %25.9 | %4.5 | %2.7 | 0.0020 |
| İY/MS 2/1 | 3 | 14 | 42 | 10 | 0 / 32 | %0.0 | %0.0 – %10.7 | %4.4 | %2.7 | 0.0019 |
| İY/MS 2/1 | 5 | 14 | 70 | 13 | 0 / 57 | %0.0 | %0.0 – %6.3 | %4.2 | %2.7 | 0.0018 |
| İY/MS 2/1 | 10 | 14 | 140 | 23 | 5 / 117 | %4.3 | %1.8 – %9.6 | %4.0 | %2.7 | 0.0410 |
| İY/MS 2/0 | 1 | 14 | 14 | 3 | 0 / 11 | %0.0 | %0.0 – %25.9 | %6.1 | %5.9 | 0.0037 |
| İY/MS 2/0 | 3 | 14 | 42 | 8 | 3 / 34 | %8.8 | %3.0 – %23.0 | %6.0 | %5.9 | 0.0810 |
| İY/MS 2/0 | 5 | 14 | 70 | 10 | 3 / 60 | %5.0 | %1.7 – %13.7 | %6.0 | %5.9 | 0.0474 |
| İY/MS 2/0 | 10 | 14 | 140 | 25 | 7 / 115 | %6.1 | %3.0 – %12.0 | %5.9 | %5.9 | 0.0571 |
| İY/MS 2/2 | 1 | 14 | 14 | 3 | 8 / 11 | %72.7 | %43.4 – %90.3 | %67.6 | %19.9 | 0.1963 |
| İY/MS 2/2 | 3 | 14 | 42 | 6 | 21 / 36 | %58.3 | %42.2 – %72.9 | %57.7 | %19.9 | 0.2184 |
| İY/MS 2/2 | 5 | 14 | 70 | 8 | 32 / 62 | %51.6 | %39.4 – %63.6 | %51.6 | %19.9 | 0.2199 |
| İY/MS 2/2 | 10 | 14 | 140 | 18 | 52 / 122 | %42.6 | %34.2 – %51.5 | %43.1 | %19.9 | 0.2164 |

### 2026-12-26 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %82.2 | Eksik |
| 2 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %78.9 | Eksik |
| 3 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %77.1 | Eksik |
| 4 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %76.0 | Eksik |
| 5 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %75.6 | Eksik |
| 6 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %75.4 | Eksik |
| 7 | 202612261500-east-kilbride-queen-of-the-south | 26.12 06.27 | 18.00 | %73.9 | Eksik |
| 8 | 202612261500-livingston-stenhousemuir | 26.12 06.27 | 18.00 | %72.9 | Eksik |
| 9 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %72.8 | Tutmadı |
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %72.7 | Eksik |

</details>

<details><summary>MS X • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261200-sheger-ketema-welwalo-adigrat | 26.12 06.27 | 15.00 | %37.2 | Tutmadı |
| 2 | 202612261300-es-hammam-sousse-as-marsa | 26.12 06.27 | 16.00 | %34.2 | Tuttu |
| 3 | 202612261300-hawassa-kima-fc-ethiopian-coffee-sport-club | 26.12 10.58 | 16.00 | %33.0 | Tutmadı |
| 4 | 202612261500-stoke-wrexham | 26.12 06.27 | 18.00 | %31.4 | Eksik |
| 5 | 202612261230-defence-force-sc-hadiah-hosanna-fc | 26.12 07.55 | 15.30 | %31.2 | Tuttu |
| 6 | 202612261500-exeter-city-fc-newport-county-afc | 26.12 06.27 | 18.00 | %30.7 | Eksik |
| 7 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %29.3 | Tuttu |
| 8 | 202612261500-preston-derby | 26.12 06.27 | 18.00 | %28.9 | Eksik |
| 9 | 202612261500-crawley-town-fc-gillingham-fc | 26.12 06.27 | 18.00 | %28.4 | Eksik |
| 10 | 202612261500-malkiya-fc-east-riffa | 26.12 10.58 | 18.00 | %28.2 | Eksik |

</details>

<details><summary>MS 2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %70.8 | Eksik |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %69.5 | Tutmadı |
| 3 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %61.7 | Eksik |
| 4 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %60.8 | Eksik |
| 5 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %59.0 | Tuttu |
| 6 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %58.6 | Tuttu |
| 7 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %58.4 | Eksik |
| 8 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %57.8 | Eksik |
| 9 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %56.9 | Tuttu |
| 10 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %56.0 | Tutmadı |

</details>

<details><summary>2.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %75.0 | Eksik |
| 2 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %73.7 | Eksik |
| 3 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %69.9 | Tuttu |
| 4 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %68.1 | Eksik |
| 5 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %67.5 | Eksik |
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %67.0 | Eksik |
| 7 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %67.0 | Eksik |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %66.5 | Eksik |
| 9 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %66.0 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %65.5 | Eksik |

</details>

<details><summary>KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %67.7 | Eksik |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %65.6 | Eksik |
| 3 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %64.8 | Eksik |
| 4 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %64.7 | Eksik |
| 5 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %64.7 | Tutmadı |
| 6 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %64.6 | Eksik |
| 7 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %64.6 | Eksik |
| 8 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %64.3 | Eksik |
| 9 | 202612261500-slough-town-maidenhead-united-fc | 26.12 06.27 | 18.00 | %63.9 | Eksik |
| 10 | 202612261500-scunthorpe-united-fc-altrincham-fc | 26.12 06.27 | 18.00 | %63.9 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %58.4 | Eksik |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %56.4 | Eksik |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %55.7 | Eksik |
| 4 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %55.1 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %55.0 | Eksik |
| 6 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %54.7 | Eksik |
| 7 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %54.4 | Eksik |
| 8 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %54.4 | Tutmadı |
| 9 | 202612261300-folkestone-invicta-dover-athletic-fc | 26.12 06.27 | 16.00 | %54.0 | Tutmadı |
| 10 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %53.3 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %64.9 | Eksik |
| 2 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %61.1 | Eksik |
| 3 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %58.5 | Eksik |
| 4 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %56.9 | Eksik |
| 5 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %55.9 | Tutmadı |
| 6 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %53.6 | Eksik |
| 7 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %52.5 | Eksik |
| 8 | 202612261500-southend-united-fc-hornchurch-fc | 26.12 06.27 | 18.00 | %50.6 | Eksik |
| 9 | 202612261200-port-fc-uthai-thani-fc | 26.12 06.27 | 15.00 | %49.7 | Tutmadı |
| 10 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %48.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %11.1 | Eksik |
| 2 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %10.6 | Eksik |
| 3 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %10.2 | Eksik |
| 4 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %10.0 | Tutmadı |
| 5 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %9.9 | Eksik |
| 6 | 202612261500-slough-town-maidenhead-united-fc | 26.12 06.27 | 18.00 | %9.9 | Eksik |
| 7 | 202612261500-scunthorpe-united-fc-altrincham-fc | 26.12 06.27 | 18.00 | %9.7 | Eksik |
| 8 | 202612261500-peterborough-wycombe | 26.12 06.27 | 18.00 | %9.7 | Eksik |
| 9 | 202612261230-bolton-burnley | 26.12 06.27 | 15.30 | %9.7 | Tutmadı |
| 10 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %9.6 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %51.5 | Eksik |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %49.9 | Tutmadı |
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %41.2 | Eksik |
| 4 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %41.0 | Eksik |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %40.6 | Eksik |
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %38.8 | Eksik |
| 7 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %38.0 | Eksik |
| 8 | 202612261300-al-waab-sports-club-al-duhail-sc | 26.12 08.56 | 16.00 | %36.2 | Tuttu |
| 9 | 202612261500-charlton-southampton | 26.12 06.27 | 18.00 | %35.4 | Eksik |
| 10 | 202612261300-bnei-sakhnin-hapoel-be-er-sheva | 26.12 09.56 | 16.00 | %34.5 | Tutmadı |

</details>

<details><summary>İY 1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %62.6 | Eksik |
| 2 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %58.8 | Eksik |
| 3 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %57.4 | Eksik |
| 4 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %57.4 | Eksik |
| 5 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %56.6 | Eksik |
| 6 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %55.6 | Eksik |
| 7 | 202612261500-east-kilbride-queen-of-the-south | 26.12 06.27 | 18.00 | %55.3 | Eksik |
| 8 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %55.3 | Tuttu |
| 9 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %54.0 | Eksik |
| 10 | 202612261500-livingston-stenhousemuir | 26.12 06.27 | 18.00 | %53.8 | Eksik |

</details>

<details><summary>İY X • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261200-sheger-ketema-welwalo-adigrat | 26.12 06.27 | 15.00 | %53.1 | Tuttu |
| 2 | 202612261300-hawassa-kima-fc-ethiopian-coffee-sport-club | 26.12 10.58 | 16.00 | %48.8 | Tutmadı |
| 3 | 202612261300-es-hammam-sousse-as-marsa | 26.12 06.27 | 16.00 | %48.6 | Tuttu |
| 4 | 202612261230-defence-force-sc-hadiah-hosanna-fc | 26.12 07.55 | 15.30 | %48.5 | Tutmadı |
| 5 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %47.9 | Tuttu |
| 6 | 202612261500-stoke-wrexham | 26.12 06.27 | 18.00 | %46.9 | Eksik |
| 7 | 202612261500-exeter-city-fc-newport-county-afc | 26.12 06.27 | 18.00 | %45.3 | Eksik |
| 8 | 202612261500-malkiya-fc-east-riffa | 26.12 10.58 | 18.00 | %44.8 | Eksik |
| 9 | 202612261500-lincoln-city-fc-west-bromwich-albion-fc | 26.12 06.27 | 18.00 | %44.1 | Eksik |
| 10 | 202612261500-notts-county-fc-cambridge-united-fc | 26.12 06.27 | 18.00 | %44.0 | Eksik |

</details>

<details><summary>İY 2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %51.2 | Eksik |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %50.6 | Tuttu |
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %44.2 | Eksik |
| 4 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %43.4 | Eksik |
| 5 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %43.2 | Eksik |
| 6 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %42.7 | Eksik |
| 7 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %42.3 | Tuttu |
| 8 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %41.5 | Tuttu |
| 9 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %41.4 | Tutmadı |
| 10 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %39.9 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %52.0 | Eksik |
| 2 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %52.0 | Eksik |
| 3 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %48.4 | Tutmadı |
| 4 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %47.1 | Eksik |
| 5 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %45.7 | Eksik |
| 6 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %45.3 | Eksik |
| 7 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %45.3 | Eksik |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %45.1 | Eksik |
| 9 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %44.9 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %44.1 | Eksik |

</details>

<details><summary>İY KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %29.4 | Eksik |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %27.5 | Eksik |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %27.1 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %26.7 | Eksik |
| 5 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %26.4 | Eksik |
| 6 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %26.3 | Eksik |
| 7 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %26.2 | Eksik |
| 8 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %26.1 | Eksik |
| 9 | 202612261300-folkestone-invicta-dover-athletic-fc | 26.12 06.27 | 16.00 | %26.0 | Tutmadı |
| 10 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %26.0 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %11.5 | Eksik |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %10.3 | Eksik |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %10.1 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %9.8 | Eksik |
| 5 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %9.7 | Eksik |
| 6 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %9.7 | Eksik |
| 7 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %9.6 | Tutmadı |
| 8 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %9.4 | Eksik |
| 9 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %9.4 | Eksik |
| 10 | 202612261300-folkestone-invicta-dover-athletic-fc | 26.12 06.27 | 16.00 | %9.3 | Tutmadı |

</details>

<details><summary>5.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %19.3 | Eksik |
| 2 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %18.1 | Eksik |
| 3 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %14.9 | Tutmadı |
| 4 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %13.7 | Eksik |
| 5 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %13.2 | Eksik |
| 6 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %12.9 | Eksik |
| 7 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %12.7 | Eksik |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %12.6 | Eksik |
| 9 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %12.2 | Eksik |
| 10 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %12.0 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %38.2 | Eksik |
| 2 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %34.5 | Eksik |
| 3 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %32.6 | Eksik |
| 4 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %31.4 | Tutmadı |
| 5 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %31.4 | Eksik |
| 6 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %29.5 | Eksik |
| 7 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %29.1 | Eksik |
| 8 | 202612261500-southend-united-fc-hornchurch-fc | 26.12 06.27 | 18.00 | %27.0 | Eksik |
| 9 | 202612261200-port-fc-uthai-thani-fc | 26.12 06.27 | 15.00 | %27.0 | Tutmadı |
| 10 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %25.9 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %15.0 | Eksik |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %14.3 | Eksik |
| 3 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %14.3 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %14.0 | Eksik |
| 5 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %14.0 | Tutmadı |
| 6 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %14.0 | Eksik |
| 7 | 202612261500-slough-town-maidenhead-united-fc | 26.12 06.27 | 18.00 | %14.0 | Eksik |
| 8 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %14.0 | Eksik |
| 9 | 202612261300-folkestone-invicta-dover-athletic-fc | 26.12 06.27 | 16.00 | %13.9 | Tutmadı |
| 10 | 202612261230-bolton-burnley | 26.12 06.27 | 15.30 | %13.9 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %26.7 | Eksik |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %26.1 | Tutmadı |
| 3 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %20.9 | Eksik |
| 4 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %20.8 | Eksik |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %20.7 | Eksik |
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %20.3 | Eksik |
| 7 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %19.8 | Eksik |
| 8 | 202612261500-charlton-southampton | 26.12 06.27 | 18.00 | %18.3 | Eksik |
| 9 | 202612261300-al-waab-sports-club-al-duhail-sc | 26.12 08.56 | 16.00 | %18.0 | Tuttu |
| 10 | 202612261300-bnei-sakhnin-hapoel-be-er-sheva | 26.12 09.56 | 16.00 | %17.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %59.2 | Eksik |
| 2 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %54.9 | Eksik |
| 3 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %53.2 | Eksik |
| 4 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %52.5 | Eksik |
| 5 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %52.4 | Eksik |
| 6 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %51.2 | Eksik |
| 7 | 202612261500-east-kilbride-queen-of-the-south | 26.12 06.27 | 18.00 | %50.4 | Eksik |
| 8 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %50.0 | Tutmadı |
| 9 | 202612261500-livingston-stenhousemuir | 26.12 06.27 | 18.00 | %49.3 | Eksik |
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %49.1 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %6.5 | Eksik |
| 2 | 202612261500-st-johnstone-aberdeen | 26.12 06.27 | 18.00 | %6.3 | Eksik |
| 3 | 202612261500-salford-city-grimsby | 26.12 06.27 | 18.00 | %6.3 | Eksik |
| 4 | 202612261230-bolton-burnley | 26.12 06.27 | 15.30 | %6.3 | Tutmadı |
| 5 | 202612261400-hemel-hempstead-town-chesham-united | 26.12 06.27 | 17.00 | %6.3 | Tutmadı |
| 6 | 202612261500-peterborough-wycombe | 26.12 06.27 | 18.00 | %6.2 | Eksik |
| 7 | 202612261500-tottenham-bournemouth | 26.12 06.27 | 18.00 | %6.2 | Eksik |
| 8 | 202612261500-dundee-st-mirren | 26.12 06.27 | 18.00 | %6.2 | Eksik |
| 9 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %6.2 | Eksik |
| 10 | 202612261500-crawley-town-fc-gillingham-fc | 26.12 06.27 | 18.00 | %6.2 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %4.4 | Eksik |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %4.3 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %4.2 | Eksik |
| 4 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %4.2 | Tutmadı |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %4.1 | Eksik |
| 6 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %4.1 | Eksik |
| 7 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %4.0 | Tutmadı |
| 8 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %3.9 | Eksik |
| 9 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %3.9 | Tutmadı |
| 10 | 202612261300-al-waab-sports-club-al-duhail-sc | 26.12 08.56 | 16.00 | %3.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261215-tp-ho-chi-minh-city-police-fc-thanh-pho-dong-nai-fc | 26.12 07.55 | 15.15 | %20.4 | Tutmadı |
| 2 | 202612261500-larne-fc-carrick-rangers | 26.12 06.27 | 18.00 | %20.4 | Eksik |
| 3 | 202612261500-coleraine-fc-ballymena-united | 26.12 06.27 | 18.00 | %20.2 | Eksik |
| 4 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %20.2 | Eksik |
| 5 | 202612261500-livingston-stenhousemuir | 26.12 06.27 | 18.00 | %20.1 | Eksik |
| 6 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %20.0 | Eksik |
| 7 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %20.0 | Eksik |
| 8 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %19.9 | Eksik |
| 9 | 202612261500-southend-united-fc-hornchurch-fc | 26.12 06.27 | 18.00 | %19.6 | Eksik |
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %19.5 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261200-sheger-ketema-welwalo-adigrat | 26.12 06.27 | 15.00 | %26.7 | Tutmadı |
| 2 | 202612261300-es-hammam-sousse-as-marsa | 26.12 06.27 | 16.00 | %22.4 | Tuttu |
| 3 | 202612261300-hawassa-kima-fc-ethiopian-coffee-sport-club | 26.12 10.58 | 16.00 | %21.9 | Tutmadı |
| 4 | 202612261230-defence-force-sc-hadiah-hosanna-fc | 26.12 07.55 | 15.30 | %21.5 | Tutmadı |
| 5 | 202612261500-stoke-wrexham | 26.12 06.27 | 18.00 | %20.4 | Eksik |
| 6 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %20.1 | Tuttu |
| 7 | 202612261500-exeter-city-fc-newport-county-afc | 26.12 06.27 | 18.00 | %18.9 | Eksik |
| 8 | 202612261500-malkiya-fc-east-riffa | 26.12 10.58 | 18.00 | %17.9 | Eksik |
| 9 | 202612261500-everton-sunderland | 26.12 06.27 | 18.00 | %17.4 | Eksik |
| 10 | 202612261500-lincoln-city-fc-west-bromwich-albion-fc | 26.12 06.27 | 18.00 | %17.2 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %21.4 | Tutmadı |
| 2 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %20.5 | Eksik |
| 3 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %20.3 | Eksik |
| 4 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %20.0 | Tutmadı |
| 5 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %20.0 | Tutmadı |
| 6 | 202612261500-malkiya-fc-east-riffa | 26.12 10.58 | 18.00 | %19.2 | Eksik |
| 7 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %19.0 | Eksik |
| 8 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %18.8 | Tutmadı |
| 9 | 202612261200-barry-town-penybont-fc | 26.12 07.55 | 15.00 | %18.7 | Tuttu |
| 10 | 202612261300-bnei-sakhnin-hapoel-be-er-sheva | 26.12 09.56 | 16.00 | %18.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %4.8 | Eksik |
| 2 | 202612261500-east-kilbride-queen-of-the-south | 26.12 06.27 | 18.00 | %4.5 | Eksik |
| 3 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %4.4 | Tutmadı |
| 4 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %4.3 | Eksik |
| 5 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %4.2 | Eksik |
| 6 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %4.2 | Eksik |
| 7 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %4.1 | Eksik |
| 8 | 202612261200-port-fc-uthai-thani-fc | 26.12 06.27 | 15.00 | %4.1 | Tutmadı |
| 9 | 202612261500-southend-united-fc-hornchurch-fc | 26.12 06.27 | 18.00 | %4.1 | Eksik |
| 10 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %4.1 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %6.3 | Eksik |
| 2 | 202612261500-st-johnstone-aberdeen | 26.12 06.27 | 18.00 | %6.1 | Eksik |
| 3 | 202612261500-salford-city-grimsby | 26.12 06.27 | 18.00 | %6.0 | Eksik |
| 4 | 202612261230-bolton-burnley | 26.12 06.27 | 15.30 | %6.0 | Tutmadı |
| 5 | 202612261500-peterborough-wycombe | 26.12 06.27 | 18.00 | %6.0 | Eksik |
| 6 | 202612261400-hemel-hempstead-town-chesham-united | 26.12 06.27 | 17.00 | %6.0 | Tutmadı |
| 7 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %6.0 | Eksik |
| 8 | 202612261500-tottenham-bournemouth | 26.12 06.27 | 18.00 | %6.0 | Eksik |
| 9 | 202612261500-dundee-st-mirren | 26.12 06.27 | 18.00 | %6.0 | Eksik |
| 10 | 202612261500-crawley-town-fc-gillingham-fc | 26.12 06.27 | 18.00 | %5.9 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %46.1 | Eksik |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %45.3 | Tutmadı |
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %37.9 | Eksik |
| 4 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %37.7 | Eksik |
| 5 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %36.3 | Eksik |
| 6 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %35.9 | Tuttu |
| 7 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %35.8 | Eksik |
| 8 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %35.5 | Tuttu |
| 9 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %34.7 | Tutmadı |
| 10 | 202612261200-barry-town-penybont-fc | 26.12 07.55 | 15.00 | %33.3 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-26

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 15 | 15 | 1 | 12 / 14 | %85.7 | %60.1 – %96.0 | %85.3 | %42.4 | 0.0835 |
| MS 1 | 3 | 15 | 45 | 4 | 36 / 41 | %87.8 | %74.5 – %94.7 | %81.9 | %42.4 | 0.1065 |
| MS 1 | 5 | 15 | 75 | 6 | 53 / 69 | %76.8 | %65.6 – %85.2 | %76.4 | %42.4 | 0.1457 |
| MS 1 | 10 | 14 | 140 | 13 | 92 / 127 | %72.4 | %64.1 – %79.5 | %71.2 | %42.5 | 0.1698 |
| MS X | 1 | 15 | 15 | 3 | 5 / 12 | %41.7 | %19.3 – %68.0 | %33.3 | %24.8 | 0.2561 |
| MS X | 3 | 15 | 45 | 8 | 15 / 37 | %40.5 | %26.3 – %56.5 | %31.7 | %24.8 | 0.2513 |
| MS X | 5 | 15 | 75 | 13 | 25 / 62 | %40.3 | %29.0 – %52.7 | %30.5 | %24.8 | 0.2489 |
| MS X | 10 | 14 | 140 | 18 | 45 / 122 | %36.9 | %28.8 – %45.7 | %29.1 | %24.8 | 0.2381 |
| MS 2 | 1 | 15 | 15 | 2 | 12 / 13 | %92.3 | %66.7 – %98.6 | %83.0 | %32.9 | 0.0624 |
| MS 2 | 3 | 15 | 45 | 5 | 32 / 40 | %80.0 | %65.2 – %89.5 | %75.5 | %32.9 | 0.1315 |
| MS 2 | 5 | 15 | 75 | 10 | 46 / 65 | %70.8 | %58.8 – %80.4 | %69.2 | %32.9 | 0.1582 |
| MS 2 | 10 | 14 | 140 | 16 | 71 / 124 | %57.3 | %48.5 – %65.6 | %61.0 | %32.7 | 0.2015 |
| 2.5 Üst | 1 | 15 | 15 | 1 | 11 / 14 | %78.6 | %52.4 – %92.4 | %78.0 | %54.7 | 0.1852 |
| 2.5 Üst | 3 | 15 | 45 | 5 | 28 / 40 | %70.0 | %54.6 – %81.9 | %74.2 | %54.7 | 0.2096 |
| 2.5 Üst | 5 | 14 | 70 | 7 | 43 / 63 | %68.3 | %56.0 – %78.4 | %72.6 | %54.8 | 0.2202 |
| 2.5 Üst | 10 | 13 | 130 | 15 | 76 / 115 | %66.1 | %57.0 – %74.1 | %70.2 | %54.4 | 0.2236 |
| KG Var | 1 | 15 | 15 | 3 | 7 / 12 | %58.3 | %32.0 – %80.7 | %68.3 | %54.1 | 0.2696 |
| KG Var | 3 | 15 | 45 | 8 | 25 / 37 | %67.6 | %51.5 – %80.4 | %65.7 | %54.1 | 0.2189 |
| KG Var | 5 | 14 | 70 | 9 | 34 / 61 | %55.7 | %43.3 – %67.5 | %64.7 | %54.1 | 0.2532 |
| KG Var | 10 | 13 | 130 | 17 | 73 / 113 | %64.6 | %55.4 – %72.8 | %63.0 | %54.0 | 0.2359 |
| 2.5 Üst & KG Var | 1 | 15 | 15 | 3 | 8 / 12 | %66.7 | %39.1 – %86.2 | %59.8 | %40.9 | 0.2555 |
| 2.5 Üst & KG Var | 3 | 15 | 45 | 7 | 20 / 38 | %52.6 | %37.3 – %67.5 | %56.9 | %40.9 | 0.2558 |
| 2.5 Üst & KG Var | 5 | 14 | 70 | 9 | 30 / 61 | %49.2 | %37.1 – %61.4 | %55.7 | %40.9 | 0.2590 |
| 2.5 Üst & KG Var | 10 | 13 | 130 | 16 | 59 / 114 | %51.8 | %42.7 – %60.7 | %53.8 | %40.6 | 0.2589 |
| MS 1 & 2.5 Üst | 1 | 15 | 15 | 1 | 8 / 14 | %57.1 | %32.6 – %78.6 | %64.0 | %24.5 | 0.2111 |
| MS 1 & 2.5 Üst | 3 | 15 | 45 | 4 | 20 / 41 | %48.8 | %34.3 – %63.5 | %57.4 | %24.5 | 0.2194 |
| MS 1 & 2.5 Üst | 5 | 14 | 70 | 6 | 32 / 64 | %50.0 | %38.1 – %61.9 | %54.9 | %24.6 | 0.2330 |
| MS 1 & 2.5 Üst | 10 | 13 | 130 | 14 | 51 / 116 | %44.0 | %35.3 – %53.0 | %49.7 | %24.7 | 0.2185 |
| MS X & 2.5 Üst | 1 | 15 | 15 | 3 | 4 / 12 | %33.3 | %13.8 – %60.9 | %10.7 | %8.0 | 0.2731 |
| MS X & 2.5 Üst | 3 | 15 | 45 | 8 | 6 / 37 | %16.2 | %7.7 – %31.1 | %9.8 | %8.0 | 0.1386 |
| MS X & 2.5 Üst | 5 | 14 | 70 | 9 | 11 / 61 | %18.0 | %10.4 – %29.5 | %9.5 | %8.1 | 0.1542 |
| MS X & 2.5 Üst | 10 | 13 | 130 | 18 | 15 / 112 | %13.4 | %8.3 – %20.9 | %8.8 | %7.9 | 0.1162 |
| MS 2 & 2.5 Üst | 1 | 15 | 15 | 1 | 11 / 14 | %78.6 | %52.4 – %92.4 | %58.4 | %22.2 | 0.2136 |
| MS 2 & 2.5 Üst | 3 | 15 | 45 | 4 | 24 / 41 | %58.5 | %43.4 – %72.2 | %49.9 | %22.2 | 0.2046 |
| MS 2 & 2.5 Üst | 5 | 14 | 70 | 6 | 36 / 64 | %56.2 | %44.1 – %67.7 | %46.0 | %22.1 | 0.2180 |
| MS 2 & 2.5 Üst | 10 | 13 | 130 | 15 | 51 / 115 | %44.3 | %35.6 – %53.5 | %38.9 | %21.8 | 0.2064 |
| İY 1 | 1 | 15 | 15 | 1 | 10 / 14 | %71.4 | %45.4 – %88.3 | %67.5 | %37.7 | 0.1757 |
| İY 1 | 3 | 15 | 45 | 4 | 29 / 41 | %70.7 | %55.5 – %82.4 | %63.1 | %37.7 | 0.2211 |
| İY 1 | 5 | 15 | 75 | 6 | 44 / 69 | %63.8 | %52.0 – %74.1 | %58.3 | %37.7 | 0.2255 |
| İY 1 | 10 | 14 | 140 | 13 | 75 / 127 | %59.1 | %50.4 – %67.2 | %53.9 | %37.7 | 0.2299 |
| İY X | 1 | 15 | 15 | 3 | 5 / 12 | %41.7 | %19.3 – %68.0 | %49.1 | %33.9 | 0.2318 |
| İY X | 3 | 15 | 45 | 8 | 19 / 37 | %51.4 | %35.9 – %66.6 | %47.4 | %33.9 | 0.2388 |
| İY X | 5 | 15 | 75 | 16 | 29 / 59 | %49.2 | %36.8 – %61.6 | %46.2 | %33.9 | 0.2425 |
| İY X | 10 | 14 | 140 | 23 | 51 / 117 | %43.6 | %34.9 – %52.6 | %44.4 | %33.8 | 0.2353 |
| İY 2 | 1 | 15 | 15 | 2 | 12 / 13 | %92.3 | %66.7 – %98.6 | %64.5 | %28.4 | 0.1352 |
| İY 2 | 3 | 15 | 45 | 5 | 27 / 40 | %67.5 | %52.0 – %79.9 | %56.5 | %28.4 | 0.1968 |
| İY 2 | 5 | 15 | 75 | 11 | 36 / 64 | %56.2 | %44.1 – %67.7 | %51.5 | %28.4 | 0.2044 |
| İY 2 | 10 | 14 | 140 | 18 | 59 / 122 | %48.4 | %39.7 – %57.1 | %45.4 | %28.4 | 0.2201 |
| İY 1.5 Üst | 1 | 15 | 15 | 1 | 7 / 14 | %50.0 | %26.8 – %73.2 | %55.5 | %34.6 | 0.2583 |
| İY 1.5 Üst | 3 | 15 | 45 | 4 | 18 / 41 | %43.9 | %29.9 – %59.0 | %51.8 | %34.6 | 0.2392 |
| İY 1.5 Üst | 5 | 14 | 70 | 7 | 27 / 63 | %42.9 | %31.4 – %55.1 | %50.6 | %34.8 | 0.2511 |
| İY 1.5 Üst | 10 | 13 | 130 | 16 | 44 / 114 | %38.6 | %30.2 – %47.8 | %48.4 | %34.4 | 0.2391 |
| İY KG Var | 1 | 15 | 15 | 3 | 2 / 12 | %16.7 | %4.7 – %44.8 | %29.9 | %17.0 | 0.1561 |
| İY KG Var | 3 | 15 | 45 | 8 | 9 / 37 | %24.3 | %13.4 – %40.1 | %28.3 | %17.0 | 0.1867 |
| İY KG Var | 5 | 14 | 70 | 10 | 13 / 60 | %21.7 | %13.1 – %33.6 | %27.7 | %17.1 | 0.1712 |
| İY KG Var | 10 | 13 | 130 | 17 | 25 / 113 | %22.1 | %15.5 – %30.6 | %26.4 | %16.9 | 0.1724 |
| İki Yarıda KG Var | 1 | 15 | 15 | 3 | 1 / 12 | %8.3 | %1.5 – %35.4 | %12.2 | %5.2 | 0.0740 |
| İki Yarıda KG Var | 3 | 15 | 45 | 8 | 5 / 37 | %13.5 | %5.9 – %28.0 | %11.0 | %5.2 | 0.1196 |
| İki Yarıda KG Var | 5 | 14 | 70 | 10 | 6 / 60 | %10.0 | %4.7 – %20.1 | %10.6 | %5.2 | 0.0914 |
| İki Yarıda KG Var | 10 | 13 | 130 | 17 | 9 / 113 | %8.0 | %4.2 – %14.4 | %9.6 | %5.3 | 0.0749 |
| 5.5 Üst | 1 | 15 | 15 | 1 | 4 / 14 | %28.6 | %11.7 – %54.6 | %23.7 | %8.4 | 0.2117 |
| 5.5 Üst | 3 | 15 | 45 | 5 | 8 / 40 | %20.0 | %10.5 – %34.8 | %19.9 | %8.4 | 0.1490 |
| 5.5 Üst | 5 | 14 | 70 | 7 | 12 / 63 | %19.0 | %11.2 – %30.4 | %18.4 | %8.5 | 0.1468 |
| 5.5 Üst | 10 | 13 | 130 | 15 | 20 / 115 | %17.4 | %11.5 – %25.3 | %16.1 | %8.6 | 0.1424 |
| İY 1 & İY 1.5 Üst | 1 | 7 | 7 | 1 | 3 / 6 | %50.0 | %18.8 – %81.2 | %32.5 | %12.6 | 0.2697 |
| İY 1 & İY 1.5 Üst | 3 | 7 | 21 | 4 | 3 / 17 | %17.6 | %6.2 – %41.0 | %27.5 | %12.6 | 0.1438 |
| İY 1 & İY 1.5 Üst | 5 | 6 | 30 | 7 | 4 / 23 | %17.4 | %7.0 – %37.1 | %27.1 | %12.9 | 0.1413 |
| İY 1 & İY 1.5 Üst | 10 | 5 | 50 | 14 | 6 / 36 | %16.7 | %7.9 – %31.9 | %24.7 | %11.5 | 0.1343 |
| İY X & İY 1.5 Üst | 1 | 7 | 7 | 1 | 0 / 6 | %0.0 | %0.0 – %39.0 | %14.1 | %7.4 | 0.0199 |
| İY X & İY 1.5 Üst | 3 | 7 | 21 | 6 | 1 / 15 | %6.7 | %1.2 – %29.8 | %13.1 | %7.4 | 0.0681 |
| İY X & İY 1.5 Üst | 5 | 6 | 30 | 8 | 1 / 22 | %4.5 | %0.8 – %21.8 | %13.1 | %7.5 | 0.0519 |
| İY X & İY 1.5 Üst | 10 | 5 | 50 | 14 | 3 / 36 | %8.3 | %2.9 – %21.8 | %12.7 | %6.9 | 0.0793 |
| İY 2 & İY 1.5 Üst | 1 | 7 | 7 | 1 | 2 / 6 | %33.3 | %9.7 – %70.0 | %25.3 | %12.6 | 0.2004 |
| İY 2 & İY 1.5 Üst | 3 | 7 | 21 | 4 | 5 / 17 | %29.4 | %13.3 – %53.1 | %19.6 | %12.6 | 0.1940 |
| İY 2 & İY 1.5 Üst | 5 | 6 | 30 | 5 | 6 / 25 | %24.0 | %11.5 – %43.4 | %17.7 | %12.9 | 0.1645 |
| İY 2 & İY 1.5 Üst | 10 | 5 | 50 | 15 | 9 / 35 | %25.7 | %14.2 – %42.1 | %14.5 | %12.6 | 0.1877 |
| İY/MS 1/1 | 1 | 15 | 15 | 1 | 10 / 14 | %71.4 | %45.4 – %88.3 | %64.7 | %27.7 | 0.1762 |
| İY/MS 1/1 | 3 | 15 | 45 | 4 | 28 / 41 | %68.3 | %53.0 – %80.4 | %59.9 | %27.7 | 0.2356 |
| İY/MS 1/1 | 5 | 15 | 75 | 6 | 41 / 69 | %59.4 | %47.6 – %70.2 | %54.3 | %27.7 | 0.2295 |
| İY/MS 1/1 | 10 | 14 | 140 | 12 | 65 / 128 | %50.8 | %42.2 – %59.3 | %48.9 | %27.7 | 0.2273 |
| İY/MS 1/0 | 1 | 15 | 15 | 2 | 2 / 13 | %15.4 | %4.3 – %42.2 | %6.3 | %6.2 | 0.1383 |
| İY/MS 1/0 | 3 | 15 | 45 | 9 | 3 / 36 | %8.3 | %2.9 – %21.8 | %6.2 | %6.2 | 0.0767 |
| İY/MS 1/0 | 5 | 15 | 75 | 12 | 6 / 63 | %9.5 | %4.4 – %19.3 | %6.1 | %6.2 | 0.0875 |
| İY/MS 1/0 | 10 | 14 | 140 | 23 | 10 / 117 | %8.5 | %4.7 – %15.0 | %6.0 | %6.3 | 0.0789 |
| İY/MS 1/2 | 1 | 15 | 15 | 4 | 2 / 11 | %18.2 | %5.1 – %47.7 | %4.7 | %3.7 | 0.1663 |
| İY/MS 1/2 | 3 | 15 | 45 | 9 | 2 / 36 | %5.6 | %1.5 – %18.1 | %4.3 | %3.7 | 0.0520 |
| İY/MS 1/2 | 5 | 15 | 75 | 12 | 3 / 63 | %4.8 | %1.6 – %13.1 | %4.1 | %3.7 | 0.0449 |
| İY/MS 1/2 | 10 | 14 | 140 | 19 | 4 / 121 | %3.3 | %1.3 – %8.2 | %3.8 | %3.8 | 0.0317 |
| İY/MS 0/1 | 1 | 15 | 15 | 2 | 3 / 13 | %23.1 | %8.2 – %50.3 | %20.9 | %12.1 | 0.1775 |
| İY/MS 0/1 | 3 | 15 | 45 | 6 | 10 / 39 | %25.6 | %14.6 – %41.1 | %20.3 | %12.1 | 0.1933 |
| İY/MS 0/1 | 5 | 15 | 75 | 9 | 13 / 66 | %19.7 | %11.9 – %30.8 | %19.6 | %12.1 | 0.1568 |
| İY/MS 0/1 | 10 | 14 | 140 | 16 | 24 / 124 | %19.4 | %13.4 – %27.2 | %19.0 | %12.2 | 0.1557 |
| İY/MS 0/0 | 1 | 15 | 15 | 2 | 2 / 13 | %15.4 | %4.3 – %42.2 | %22.2 | %12.3 | 0.1279 |
| İY/MS 0/0 | 3 | 15 | 45 | 7 | 9 / 38 | %23.7 | %13.0 – %39.2 | %20.7 | %12.3 | 0.1792 |
| İY/MS 0/0 | 5 | 15 | 75 | 14 | 13 / 61 | %21.3 | %12.9 – %33.1 | %19.5 | %12.3 | 0.1653 |
| İY/MS 0/0 | 10 | 14 | 140 | 23 | 19 / 117 | %16.2 | %10.6 – %24.0 | %18.0 | %12.2 | 0.1323 |
| İY/MS 0/2 | 1 | 15 | 15 | 1 | 2 / 14 | %14.3 | %4.0 – %39.9 | %21.8 | %9.6 | 0.1293 |
| İY/MS 0/2 | 3 | 15 | 45 | 5 | 9 / 40 | %22.5 | %12.3 – %37.5 | %20.5 | %9.6 | 0.1776 |
| İY/MS 0/2 | 5 | 15 | 75 | 10 | 14 / 65 | %21.5 | %13.3 – %33.0 | %19.5 | %9.6 | 0.1723 |
| İY/MS 0/2 | 10 | 14 | 140 | 21 | 19 / 119 | %16.0 | %10.5 – %23.6 | %18.2 | %9.5 | 0.1323 |
| İY/MS 2/1 | 1 | 15 | 15 | 1 | 0 / 14 | %0.0 | %0.0 – %21.5 | %4.5 | %2.8 | 0.0021 |
| İY/MS 2/1 | 3 | 15 | 45 | 4 | 1 / 41 | %2.4 | %0.4 – %12.6 | %4.3 | %2.8 | 0.0244 |
| İY/MS 2/1 | 5 | 15 | 75 | 8 | 3 / 67 | %4.5 | %1.5 – %12.4 | %4.2 | %2.8 | 0.0429 |
| İY/MS 2/1 | 10 | 14 | 140 | 16 | 4 / 124 | %3.2 | %1.3 – %8.0 | %4.0 | %2.9 | 0.0313 |
| İY/MS 2/0 | 1 | 15 | 15 | 2 | 1 / 13 | %7.7 | %1.4 – %33.3 | %6.1 | %6.0 | 0.0709 |
| İY/MS 2/0 | 3 | 15 | 45 | 8 | 3 / 37 | %8.1 | %2.8 – %21.3 | %6.0 | %6.0 | 0.0747 |
| İY/MS 2/0 | 5 | 15 | 75 | 12 | 6 / 63 | %9.5 | %4.4 – %19.3 | %5.9 | %6.0 | 0.0871 |
| İY/MS 2/0 | 10 | 14 | 140 | 23 | 8 / 117 | %6.8 | %3.5 – %12.9 | %5.8 | %6.1 | 0.0636 |
| İY/MS 2/2 | 1 | 15 | 15 | 2 | 11 / 13 | %84.6 | %57.8 – %95.7 | %61.3 | %19.5 | 0.1609 |
| İY/MS 2/2 | 3 | 15 | 45 | 5 | 24 / 40 | %60.0 | %44.6 – %73.7 | %52.5 | %19.5 | 0.2088 |
| İY/MS 2/2 | 5 | 15 | 75 | 11 | 30 / 64 | %46.9 | %35.2 – %58.9 | %46.7 | %19.5 | 0.1952 |
| İY/MS 2/2 | 10 | 14 | 140 | 19 | 47 / 121 | %38.8 | %30.6 – %47.7 | %39.6 | %19.5 | 0.2029 |

### 2026-12-26 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %72.7 | Eksik |
| 2 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %65.0 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %60.5 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %51.7 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %46.4 | Eksik |
| 6 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %37.3 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %33.9 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %29.5 | Eksik |
| 9 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %27.0 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %25.5 | Eksik |

</details>

<details><summary>MS X • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %34.3 | Eksik |
| 2 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %33.4 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %28.2 | Eksik |
| 4 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %27.8 | Eksik |
| 5 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %26.1 | Eksik |
| 6 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %25.4 | Eksik |
| 7 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %25.1 | Eksik |
| 8 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %23.0 | Eksik |
| 9 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %22.9 | Eksik |
| 10 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %20.9 | Eksik |

</details>

<details><summary>MS 2 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %74.2 | Eksik |
| 2 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %66.7 | Eksik |
| 3 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %65.5 | Eksik |
| 4 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %64.2 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %51.7 | Eksik |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %47.8 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %38.3 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %37.2 | Eksik |
| 9 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %28.4 | Eksik |
| 10 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %28.1 | Eksik |

</details>

<details><summary>2.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %68.1 | Eksik |
| 2 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %66.2 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %65.5 | Eksik |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %62.5 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %62.0 | Eksik |
| 6 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %57.8 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %54.5 | Eksik |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %53.1 | Eksik |
| 9 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %41.8 | Eksik |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %33.8 | Eksik |

</details>

<details><summary>KG Var • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %64.6 | Eksik |
| 2 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %63.6 | Eksik |
| 3 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %63.6 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %61.2 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %58.2 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %56.8 | Eksik |
| 7 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %53.8 | Eksik |
| 8 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %53.7 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %44.5 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %41.7 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %55.0 | Eksik |
| 2 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %52.9 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %52.8 | Eksik |
| 4 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %52.6 | Eksik |
| 5 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %46.4 | Eksik |
| 6 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %45.3 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %44.7 | Eksik |
| 8 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %43.8 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %28.7 | Eksik |
| 10 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %28.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %33.3 | Eksik |
| 2 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %32.8 | Eksik |
| 3 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %20.8 | Eksik |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %18.5 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %17.9 | Eksik |
| 6 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %15.2 | Eksik |
| 7 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %12.6 | Eksik |
| 8 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %10.4 | Eksik |
| 9 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %8.8 | Eksik |
| 10 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %6.2 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %10.0 | Eksik |
| 2 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %9.9 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %9.6 | Eksik |
| 4 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %8.4 | Eksik |
| 5 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %7.9 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %7.8 | Eksik |
| 7 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %6.0 | Eksik |
| 8 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %5.3 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %4.7 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %4.0 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %54.6 | Eksik |
| 2 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %49.8 | Eksik |
| 3 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %43.0 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %38.0 | Eksik |
| 5 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %34.5 | Eksik |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %34.1 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %23.9 | Eksik |
| 8 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %19.3 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %16.5 | Eksik |
| 10 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %13.4 | Eksik |

</details>

<details><summary>İY 1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %54.0 | Eksik |
| 2 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %47.8 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %41.3 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %39.7 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %37.4 | Eksik |
| 6 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %28.7 | Eksik |
| 7 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %27.6 | Eksik |
| 8 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %25.5 | Eksik |
| 9 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %24.5 | Eksik |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %23.7 | Eksik |

</details>

<details><summary>İY X • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %50.9 | Eksik |
| 2 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %49.5 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %47.1 | Eksik |
| 4 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %43.4 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %41.0 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %39.5 | Eksik |
| 7 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %37.3 | Eksik |
| 8 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %37.3 | Eksik |
| 9 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %37.2 | Eksik |
| 10 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %36.3 | Eksik |

</details>

<details><summary>İY 2 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %54.3 | Eksik |
| 2 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %48.8 | Eksik |
| 3 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %46.2 | Eksik |
| 4 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %44.8 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %39.6 | Eksik |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %37.2 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %30.3 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %26.9 | Eksik |
| 9 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %25.4 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %21.5 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %46.1 | Eksik |
| 2 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %44.8 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %44.1 | Eksik |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %42.0 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %42.0 | Eksik |
| 6 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %38.5 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %36.7 | Eksik |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %35.5 | Eksik |
| 9 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %27.6 | Eksik |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %23.0 | Eksik |

</details>

<details><summary>İY KG Var • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %26.7 | Eksik |
| 2 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %25.7 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %25.7 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %25.4 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %21.8 | Eksik |
| 6 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %21.8 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %21.5 | Eksik |
| 8 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %20.5 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %14.0 | Eksik |
| 10 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %12.8 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %9.8 | Eksik |
| 2 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %9.0 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %9.0 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %8.7 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %6.5 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %6.3 | Eksik |
| 7 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %6.1 | Eksik |
| 8 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %5.6 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %2.7 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %2.2 | Eksik |

</details>

<details><summary>5.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %13.2 | Eksik |
| 2 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %11.9 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %11.8 | Eksik |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %10.2 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %10.0 | Eksik |
| 6 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %7.7 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %6.7 | Eksik |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %6.1 | Eksik |
| 9 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %2.9 | Eksik |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %1.7 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %17.5 | Eksik |
| 2 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %17.2 | Eksik |
| 3 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %10.8 | Eksik |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %10.5 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %10.3 | Eksik |
| 6 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %7.1 | Eksik |
| 7 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %6.8 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %6.0 | Eksik |
| 9 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %5.2 | Eksik |
| 10 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %4.3 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %14.0 | Eksik |
| 2 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %13.9 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %13.9 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %12.9 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %12.7 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %12.3 | Eksik |
| 7 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %11.4 | Eksik |
| 8 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %11.0 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %9.4 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %8.8 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %29.5 | Eksik |
| 2 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %26.4 | Eksik |
| 3 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %22.0 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %19.8 | Eksik |
| 5 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %17.7 | Eksik |
| 6 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %17.3 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %12.0 | Eksik |
| 8 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %10.6 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %7.6 | Eksik |
| 10 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %7.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %49.1 | Eksik |
| 2 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %42.0 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %36.6 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %32.0 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %28.6 | Eksik |
| 6 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %20.6 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %19.6 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %16.0 | Eksik |
| 9 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %15.5 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %14.5 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %6.2 | Eksik |
| 2 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %6.2 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %6.2 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %5.8 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %5.7 | Eksik |
| 6 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %5.7 | Eksik |
| 7 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %5.5 | Eksik |
| 8 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %4.8 | Eksik |
| 9 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %4.6 | Eksik |
| 10 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %4.4 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %4.6 | Eksik |
| 2 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %4.2 | Eksik |
| 3 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %4.2 | Eksik |
| 4 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %3.9 | Eksik |
| 5 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %3.9 | Eksik |
| 6 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %2.9 | Eksik |
| 7 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %2.8 | Eksik |
| 8 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %2.6 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %2.0 | Eksik |
| 10 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %1.9 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %21.7 | Eksik |
| 2 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %19.5 | Eksik |
| 3 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %19.2 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %16.4 | Eksik |
| 5 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %14.9 | Eksik |
| 6 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %14.3 | Eksik |
| 7 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %11.9 | Eksik |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %11.8 | Eksik |
| 9 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %9.1 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %8.5 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %23.6 | Eksik |
| 2 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %22.3 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %20.1 | Eksik |
| 4 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %15.7 | Eksik |
| 5 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %15.5 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %14.7 | Eksik |
| 7 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %13.2 | Eksik |
| 8 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %13.0 | Eksik |
| 9 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %11.9 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %11.6 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %23.4 | Eksik |
| 2 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %20.2 | Eksik |
| 3 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %19.9 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %18.4 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %15.8 | Eksik |
| 6 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %15.3 | Eksik |
| 7 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %15.1 | Eksik |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %13.5 | Eksik |
| 9 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %12.4 | Eksik |
| 10 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %9.8 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %4.1 | Eksik |
| 2 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %3.8 | Eksik |
| 3 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %3.6 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %3.4 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %2.6 | Eksik |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %2.5 | Eksik |
| 7 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %2.4 | Eksik |
| 8 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %2.2 | Eksik |
| 9 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %1.8 | Eksik |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %1.6 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %6.0 | Eksik |
| 2 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %6.0 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %6.0 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %5.6 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %5.5 | Eksik |
| 6 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %5.4 | Eksik |
| 7 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %5.2 | Eksik |
| 8 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %4.6 | Eksik |
| 9 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %4.4 | Eksik |
| 10 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %4.3 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %49.8 | Eksik |
| 2 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %42.6 | Eksik |
| 3 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %40.5 | Eksik |
| 4 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %40.5 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %31.6 | Eksik |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %28.8 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %21.8 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %19.9 | Eksik |
| 9 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %15.7 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %14.5 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 3 | 1/2 · 1/2 | 0.3142 · 0.3146 |
| 12 | 2.5 Üst | 3 | 9 | 3/7 · 3/7 | 0.2667 · 0.2689 |
| 12 | 2.5 Üst | 5 | 5 | 1/1 · 1/1 | 0.0907 · 0.0874 |
| 12 | 2.5 Üst | 10 | 10 | 1/1 · 1/1 | 0.0907 · 0.0874 |
| 12 | 2.5 Üst & KG Var | 1 | 3 | 0/2 · 0/2 | 0.2351 · 0.2405 |
| 12 | 2.5 Üst & KG Var | 3 | 9 | 2/6 · 2/6 | 0.2421 · 0.2440 |
| 12 | 2.5 Üst & KG Var | 5 | 5 | 0/1 · 0/1 | 0.2962 · 0.2760 |
| 12 | 2.5 Üst & KG Var | 10 | 10 | 1/2 · 1/2 | 0.2665 · 0.2515 |
| 12 | KG Var | 1 | 3 | 0/2 · 0/2 | 0.3464 · 0.3591 |
| 12 | KG Var | 3 | 9 | 2/7 · 2/6 | 0.3084 · 0.2933 |
| 12 | KG Var | 5 | 5 | 0/1 · 0/1 | 0.4191 · 0.4101 |
| 12 | KG Var | 10 | 10 | 1/2 · 1/2 | 0.2789 · 0.2728 |
| 18 | 2.5 Üst | 1 | 4 | 1/3 · 1/3 | 0.3208 · 0.3238 |
| 18 | 2.5 Üst | 3 | 9 | 2/6 · 2/6 | 0.2960 · 0.2992 |
| 18 | 2.5 Üst | 5 | 5 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst & KG Var | 1 | 4 | 0/3 · 0/3 | 0.2361 · 0.2419 |
| 18 | 2.5 Üst & KG Var | 3 | 9 | 2/6 · 2/6 | 0.2421 · 0.2440 |
| 18 | 2.5 Üst & KG Var | 5 | 5 | 0/0 · 0/0 | — · — |
| 18 | KG Var | 1 | 4 | 1/3 · 1/3 | 0.2823 · 0.2886 |
| 18 | KG Var | 3 | 9 | 2/6 · 2/6 | 0.2899 · 0.2933 |
| 18 | KG Var | 5 | 5 | 0/0 · 0/0 | — · — |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 0 | 0 | 0 | 1 |
| 12 | Gol uzmanı v1 (gölge) | 0 | 0 | 0 | 1 |
| 18 | Kapanış | 0 | 0 | 0 | 0 |
| 18 | Gol uzmanı v1 (gölge) | 0 | 0 | 0 | 0 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 1 | 0 | 1/1 | 5 | 1/1 |
| 12 | 2.5 Üst & KG Var | 48.43% | 1 | 0 | 0/1 | 5 | 0/1 |
| 12 | KG Var | 59.40% | 1 | 0 | 0/1 | 5 | 0/1 |
| 18 | 2.5 Üst | 61.68% | 1 | 0 | 0/0 | 4 | 0/0 |
| 18 | 2.5 Üst & KG Var | 48.43% | 1 | 0 | 0/0 | 3 | 0/0 |
| 18 | KG Var | 59.40% | 1 | 0 | 0/0 | 3 | 0/0 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
| 12 | İlk 3 | 2/3 | 6 | 0 | 2 / 2 | 0 / 0 |
| 12 | İlk 5 | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
| 18 | Eleme | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
| 18 | İlk 3 | 2/3 | 6 | 0 | 2 / 2 | 0 / 0 |
| 18 | İlk 5 | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
