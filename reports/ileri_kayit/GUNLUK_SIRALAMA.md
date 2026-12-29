# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-29

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 17 | 17 | 3 | 11 / 14 | %78.6 | %52.4 – %92.4 | %86.4 | %42.4 | 0.1793 |
| MS 1 | 3 | 17 | 51 | 3 | 41 / 48 | %85.4 | %72.8 – %92.8 | %82.4 | %42.4 | 0.1231 |
| MS 1 | 5 | 17 | 85 | 5 | 63 / 80 | %78.8 | %68.6 – %86.3 | %78.7 | %42.4 | 0.1578 |
| MS 1 | 10 | 17 | 170 | 15 | 108 / 155 | %69.7 | %62.0 – %76.4 | %72.1 | %42.4 | 0.1782 |
| MS X | 1 | 17 | 17 | 3 | 6 / 14 | %42.9 | %21.4 – %67.4 | %35.0 | %24.9 | 0.2519 |
| MS X | 3 | 17 | 51 | 4 | 19 / 47 | %40.4 | %27.6 – %54.7 | %33.7 | %24.9 | 0.2460 |
| MS X | 5 | 17 | 85 | 7 | 28 / 78 | %35.9 | %26.1 – %47.0 | %33.0 | %24.9 | 0.2299 |
| MS X | 10 | 17 | 170 | 15 | 55 / 155 | %35.5 | %28.4 – %43.3 | %31.2 | %24.9 | 0.2295 |
| MS 2 | 1 | 17 | 17 | 3 | 13 / 14 | %92.9 | %68.5 – %98.7 | %85.6 | %32.7 | 0.0561 |
| MS 2 | 3 | 17 | 51 | 6 | 38 / 45 | %84.4 | %71.2 – %92.3 | %78.3 | %32.7 | 0.1262 |
| MS 2 | 5 | 17 | 85 | 7 | 59 / 78 | %75.6 | %65.1 – %83.8 | %72.7 | %32.7 | 0.1639 |
| MS 2 | 10 | 17 | 170 | 15 | 96 / 155 | %61.9 | %54.1 – %69.2 | %63.5 | %32.7 | 0.2007 |
| 2.5 Üst | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %77.8 | %53.8 | 0.2190 |
| 2.5 Üst | 3 | 17 | 51 | 1 | 36 / 50 | %72.0 | %58.3 – %82.5 | %73.5 | %53.8 | 0.2073 |
| 2.5 Üst | 5 | 17 | 85 | 2 | 58 / 83 | %69.9 | %59.3 – %78.7 | %70.9 | %53.8 | 0.2103 |
| 2.5 Üst | 10 | 16 | 160 | 12 | 96 / 148 | %64.9 | %56.9 – %72.1 | %68.3 | %53.8 | 0.2196 |
| KG Var | 1 | 17 | 17 | 1 | 10 / 16 | %62.5 | %38.6 – %81.5 | %66.6 | %54.6 | 0.2583 |
| KG Var | 3 | 17 | 51 | 4 | 28 / 47 | %59.6 | %45.3 – %72.4 | %64.9 | %54.6 | 0.2496 |
| KG Var | 5 | 17 | 85 | 6 | 49 / 79 | %62.0 | %51.0 – %71.9 | %63.9 | %54.6 | 0.2409 |
| KG Var | 10 | 16 | 160 | 16 | 83 / 144 | %57.6 | %49.5 – %65.4 | %62.4 | %54.7 | 0.2470 |
| 2.5 Üst & KG Var | 1 | 17 | 17 | 1 | 11 / 16 | %68.8 | %44.4 – %85.8 | %57.5 | %42.2 | 0.2576 |
| 2.5 Üst & KG Var | 3 | 17 | 51 | 3 | 29 / 48 | %60.4 | %46.3 – %73.0 | %55.8 | %42.2 | 0.2551 |
| 2.5 Üst & KG Var | 5 | 17 | 85 | 5 | 46 / 80 | %57.5 | %46.6 – %67.7 | %54.4 | %42.2 | 0.2448 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 14 | 76 / 146 | %52.1 | %44.0 – %60.0 | %52.6 | %42.2 | 0.2531 |
| MS 1 & 2.5 Üst | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %66.9 | %26.6 | 0.2214 |
| MS 1 & 2.5 Üst | 3 | 17 | 51 | 1 | 28 / 50 | %56.0 | %42.3 – %68.8 | %59.2 | %26.6 | 0.2379 |
| MS 1 & 2.5 Üst | 5 | 17 | 85 | 4 | 40 / 81 | %49.4 | %38.8 – %60.0 | %54.8 | %26.6 | 0.2285 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 10 | 63 / 150 | %42.0 | %34.4 – %50.0 | %49.2 | %26.8 | 0.2200 |
| MS X & 2.5 Üst | 1 | 17 | 17 | 1 | 2 / 16 | %12.5 | %3.5 – %36.0 | %10.2 | %7.5 | 0.1101 |
| MS X & 2.5 Üst | 3 | 17 | 51 | 5 | 3 / 46 | %6.5 | %2.2 – %17.5 | %9.7 | %7.5 | 0.0620 |
| MS X & 2.5 Üst | 5 | 17 | 85 | 5 | 9 / 80 | %11.2 | %6.0 – %20.0 | %9.4 | %7.5 | 0.0989 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 15 | 14 / 145 | %9.7 | %5.8 – %15.6 | %8.9 | %7.5 | 0.0873 |
| MS 2 & 2.5 Üst | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %58.0 | %19.6 | 0.1884 |
| MS 2 & 2.5 Üst | 3 | 17 | 51 | 2 | 28 / 49 | %57.1 | %43.3 – %70.0 | %50.8 | %19.6 | 0.2318 |
| MS 2 & 2.5 Üst | 5 | 17 | 85 | 3 | 40 / 82 | %48.8 | %38.3 – %59.4 | %46.2 | %19.6 | 0.2230 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 8 | 59 / 152 | %38.8 | %31.4 – %46.7 | %40.3 | %19.6 | 0.2122 |
| İY 1 | 1 | 17 | 17 | 3 | 10 / 14 | %71.4 | %45.4 – %88.3 | %67.9 | %33.5 | 0.2207 |
| İY 1 | 3 | 17 | 51 | 3 | 33 / 48 | %68.8 | %54.7 – %80.1 | %63.0 | %33.5 | 0.2246 |
| İY 1 | 5 | 17 | 85 | 7 | 52 / 78 | %66.7 | %55.6 – %76.1 | %59.9 | %33.5 | 0.2228 |
| İY 1 | 10 | 17 | 170 | 17 | 84 / 153 | %54.9 | %47.0 – %62.6 | %54.5 | %33.5 | 0.2267 |
| İY X | 1 | 17 | 17 | 0 | 11 / 17 | %64.7 | %41.3 – %82.7 | %50.5 | %38.6 | 0.2353 |
| İY X | 3 | 17 | 51 | 5 | 30 / 46 | %65.2 | %50.8 – %77.3 | %49.3 | %38.6 | 0.2458 |
| İY X | 5 | 17 | 85 | 10 | 47 / 75 | %62.7 | %51.4 – %72.7 | %48.4 | %38.6 | 0.2450 |
| İY X | 10 | 17 | 170 | 21 | 80 / 149 | %53.7 | %45.7 – %61.5 | %46.6 | %38.6 | 0.2457 |
| İY 2 | 1 | 17 | 17 | 3 | 9 / 14 | %64.3 | %38.8 – %83.7 | %66.1 | %27.9 | 0.2034 |
| İY 2 | 3 | 17 | 51 | 5 | 30 / 46 | %65.2 | %50.8 – %77.3 | %58.2 | %27.9 | 0.2184 |
| İY 2 | 5 | 17 | 85 | 7 | 44 / 78 | %56.4 | %45.4 – %66.9 | %53.6 | %27.9 | 0.2208 |
| İY 2 | 10 | 17 | 170 | 16 | 76 / 154 | %49.4 | %41.6 – %57.2 | %46.8 | %27.9 | 0.2252 |
| İY 1.5 Üst | 1 | 17 | 17 | 1 | 8 / 16 | %50.0 | %28.0 – %72.0 | %55.3 | %37.2 | 0.2723 |
| İY 1.5 Üst | 3 | 17 | 51 | 2 | 24 / 49 | %49.0 | %35.6 – %62.5 | %51.3 | %37.2 | 0.2558 |
| İY 1.5 Üst | 5 | 17 | 85 | 4 | 36 / 81 | %44.4 | %34.1 – %55.3 | %49.0 | %37.2 | 0.2519 |
| İY 1.5 Üst | 10 | 16 | 160 | 13 | 62 / 147 | %42.2 | %34.5 – %50.3 | %46.7 | %37.2 | 0.2469 |
| İY KG Var | 1 | 17 | 17 | 3 | 4 / 14 | %28.6 | %11.7 – %54.6 | %28.3 | %21.3 | 0.2238 |
| İY KG Var | 3 | 17 | 51 | 6 | 13 / 45 | %28.9 | %17.7 – %43.4 | %27.2 | %21.3 | 0.2182 |
| İY KG Var | 5 | 17 | 85 | 8 | 20 / 77 | %26.0 | %17.5 – %36.7 | %26.5 | %21.3 | 0.1956 |
| İY KG Var | 10 | 16 | 160 | 19 | 35 / 141 | %24.8 | %18.4 – %32.6 | %25.5 | %21.4 | 0.1902 |
| İki Yarıda KG Var | 1 | 17 | 17 | 3 | 1 / 14 | %7.1 | %1.3 – %31.5 | %11.0 | %5.9 | 0.0730 |
| İki Yarıda KG Var | 3 | 17 | 51 | 6 | 3 / 45 | %6.7 | %2.3 – %17.9 | %10.2 | %5.9 | 0.0659 |
| İki Yarıda KG Var | 5 | 17 | 85 | 9 | 7 / 76 | %9.2 | %4.5 – %17.8 | %9.7 | %5.9 | 0.0852 |
| İki Yarıda KG Var | 10 | 16 | 160 | 19 | 10 / 141 | %7.1 | %3.9 – %12.6 | %9.0 | %5.8 | 0.0674 |
| 5.5 Üst | 1 | 17 | 17 | 1 | 2 / 16 | %12.5 | %3.5 – %36.0 | %22.9 | %7.5 | 0.1221 |
| 5.5 Üst | 3 | 17 | 51 | 1 | 11 / 50 | %22.0 | %12.8 – %35.2 | %18.9 | %7.5 | 0.1721 |
| 5.5 Üst | 5 | 17 | 85 | 2 | 13 / 83 | %15.7 | %9.4 – %25.0 | %16.9 | %7.5 | 0.1293 |
| 5.5 Üst | 10 | 16 | 160 | 12 | 21 / 148 | %14.2 | %9.5 – %20.7 | %14.8 | %7.6 | 0.1178 |
| İY 1 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 3 / 10 | %30.0 | %10.8 – %60.3 | %36.9 | %13.8 | 0.1970 |
| İY 1 & İY 1.5 Üst | 3 | 10 | 30 | 1 | 7 / 29 | %24.1 | %12.2 – %42.1 | %31.0 | %13.8 | 0.1719 |
| İY 1 & İY 1.5 Üst | 5 | 10 | 50 | 3 | 7 / 47 | %14.9 | %7.4 – %27.7 | %27.6 | %13.8 | 0.1275 |
| İY 1 & İY 1.5 Üst | 10 | 9 | 90 | 10 | 14 / 80 | %17.5 | %10.7 – %27.3 | %24.7 | %13.7 | 0.1455 |
| İY X & İY 1.5 Üst | 1 | 10 | 10 | 1 | 1 / 9 | %11.1 | %2.0 – %43.5 | %14.2 | %11.2 | 0.1015 |
| İY X & İY 1.5 Üst | 3 | 10 | 30 | 4 | 3 / 26 | %11.5 | %4.0 – %29.0 | %13.7 | %11.2 | 0.1028 |
| İY X & İY 1.5 Üst | 5 | 10 | 50 | 5 | 7 / 45 | %15.6 | %7.7 – %28.8 | %13.4 | %11.2 | 0.1325 |
| İY X & İY 1.5 Üst | 10 | 9 | 90 | 10 | 8 / 80 | %10.0 | %5.2 – %18.5 | %13.2 | %11.1 | 0.0918 |
| İY 2 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 4 / 10 | %40.0 | %16.8 – %68.7 | %28.3 | %10.4 | 0.2580 |
| İY 2 & İY 1.5 Üst | 3 | 10 | 30 | 2 | 7 / 28 | %25.0 | %12.7 – %43.4 | %23.6 | %10.4 | 0.1714 |
| İY 2 & İY 1.5 Üst | 5 | 10 | 50 | 3 | 11 / 47 | %23.4 | %13.6 – %37.2 | %21.0 | %10.4 | 0.1629 |
| İY 2 & İY 1.5 Üst | 10 | 9 | 90 | 7 | 18 / 83 | %21.7 | %14.2 – %31.7 | %18.4 | %10.5 | 0.1607 |
| İY/MS 1/1 | 1 | 17 | 17 | 3 | 10 / 14 | %71.4 | %45.4 – %88.3 | %65.2 | %24.8 | 0.2266 |
| İY/MS 1/1 | 3 | 17 | 51 | 3 | 32 / 48 | %66.7 | %52.5 – %78.3 | %59.8 | %24.8 | 0.2321 |
| İY/MS 1/1 | 5 | 17 | 85 | 5 | 48 / 80 | %60.0 | %49.0 – %70.0 | %55.9 | %24.8 | 0.2334 |
| İY/MS 1/1 | 10 | 17 | 170 | 16 | 74 / 154 | %48.1 | %40.3 – %55.9 | %49.7 | %24.8 | 0.2235 |
| İY/MS 1/0 | 1 | 17 | 17 | 2 | 2 / 15 | %13.3 | %3.7 – %37.9 | %6.3 | %5.7 | 0.1203 |
| İY/MS 1/0 | 3 | 17 | 51 | 7 | 2 / 44 | %4.5 | %1.3 – %15.1 | %6.3 | %5.7 | 0.0436 |
| İY/MS 1/0 | 5 | 17 | 85 | 10 | 2 / 75 | %2.7 | %0.7 – %9.2 | %6.2 | %5.7 | 0.0271 |
| İY/MS 1/0 | 10 | 17 | 170 | 21 | 8 / 149 | %5.4 | %2.7 – %10.2 | %6.1 | %5.7 | 0.0508 |
| İY/MS 1/2 | 1 | 17 | 17 | 3 | 3 / 14 | %21.4 | %7.6 – %47.6 | %4.5 | %3.1 | 0.1976 |
| İY/MS 1/2 | 3 | 17 | 51 | 7 | 3 / 44 | %6.8 | %2.3 – %18.2 | %4.3 | %3.1 | 0.0641 |
| İY/MS 1/2 | 5 | 17 | 85 | 9 | 5 / 76 | %6.6 | %2.8 – %14.5 | %4.2 | %3.1 | 0.0619 |
| İY/MS 1/2 | 10 | 17 | 170 | 16 | 6 / 154 | %3.9 | %1.8 – %8.2 | %3.9 | %3.1 | 0.0372 |
| İY/MS 0/1 | 1 | 17 | 17 | 2 | 0 / 15 | %0.0 | %0.0 – %20.4 | %21.7 | %15.3 | 0.0473 |
| İY/MS 0/1 | 3 | 17 | 51 | 4 | 7 / 47 | %14.9 | %7.4 – %27.7 | %21.0 | %15.3 | 0.1309 |
| İY/MS 0/1 | 5 | 17 | 85 | 8 | 16 / 77 | %20.8 | %13.2 – %31.1 | %20.4 | %15.3 | 0.1658 |
| İY/MS 0/1 | 10 | 17 | 170 | 15 | 29 / 155 | %18.7 | %13.4 – %25.6 | %19.5 | %15.3 | 0.1519 |
| İY/MS 0/0 | 1 | 17 | 17 | 0 | 5 / 17 | %29.4 | %13.3 – %53.1 | %23.6 | %13.6 | 0.2072 |
| İY/MS 0/0 | 3 | 17 | 51 | 6 | 12 / 45 | %26.7 | %16.0 – %41.0 | %22.6 | %13.6 | 0.1955 |
| İY/MS 0/0 | 5 | 17 | 85 | 10 | 20 / 75 | %26.7 | %18.0 – %37.6 | %21.8 | %13.6 | 0.1963 |
| İY/MS 0/0 | 10 | 17 | 170 | 20 | 38 / 150 | %25.3 | %19.0 – %32.8 | %20.1 | %13.6 | 0.1902 |
| İY/MS 0/2 | 1 | 17 | 17 | 2 | 1 / 15 | %6.7 | %1.2 – %29.8 | %22.3 | %9.8 | 0.0863 |
| İY/MS 0/2 | 3 | 17 | 51 | 7 | 9 / 44 | %20.5 | %11.2 – %34.5 | %21.2 | %9.8 | 0.1641 |
| İY/MS 0/2 | 5 | 17 | 85 | 9 | 16 / 76 | %21.1 | %13.4 – %31.5 | %20.5 | %9.8 | 0.1682 |
| İY/MS 0/2 | 10 | 17 | 170 | 17 | 31 / 153 | %20.3 | %14.7 – %27.3 | %19.2 | %9.8 | 0.1625 |
| İY/MS 2/1 | 1 | 17 | 17 | 2 | 0 / 15 | %0.0 | %0.0 – %20.4 | %4.5 | %2.4 | 0.0020 |
| İY/MS 2/1 | 3 | 17 | 51 | 10 | 1 / 41 | %2.4 | %0.4 – %12.6 | %4.4 | %2.4 | 0.0242 |
| İY/MS 2/1 | 5 | 17 | 85 | 13 | 1 / 72 | %1.4 | %0.2 – %7.5 | %4.2 | %2.4 | 0.0145 |
| İY/MS 2/1 | 10 | 17 | 170 | 20 | 6 / 150 | %4.0 | %1.8 – %8.5 | %4.0 | %2.4 | 0.0384 |
| İY/MS 2/0 | 1 | 17 | 17 | 2 | 1 / 15 | %6.7 | %1.2 – %29.8 | %6.1 | %5.8 | 0.0619 |
| İY/MS 2/0 | 3 | 17 | 51 | 7 | 4 / 44 | %9.1 | %3.6 – %21.2 | %6.0 | %5.8 | 0.0833 |
| İY/MS 2/0 | 5 | 17 | 85 | 8 | 4 / 77 | %5.2 | %2.0 – %12.6 | %6.0 | %5.8 | 0.0491 |
| İY/MS 2/0 | 10 | 17 | 170 | 21 | 9 / 149 | %6.0 | %3.2 – %11.1 | %5.9 | %5.8 | 0.0567 |
| İY/MS 2/2 | 1 | 17 | 17 | 3 | 9 / 14 | %64.3 | %38.8 – %83.7 | %63.4 | %19.7 | 0.1996 |
| İY/MS 2/2 | 3 | 17 | 51 | 5 | 27 / 46 | %58.7 | %44.3 – %71.7 | %54.5 | %19.7 | 0.2277 |
| İY/MS 2/2 | 5 | 17 | 85 | 7 | 39 / 78 | %50.0 | %39.2 – %60.8 | %49.2 | %19.7 | 0.2211 |
| İY/MS 2/2 | 10 | 17 | 170 | 17 | 63 / 153 | %41.2 | %33.7 – %49.1 | %41.2 | %19.7 | 0.2144 |

### 2026-12-29 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %74.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %73.6 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %70.5 | Tuttu |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %68.3 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.1 | Tuttu |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %63.9 | Eksik |
| 7 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %63.6 | Tuttu |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %62.9 | Tuttu |
| 9 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %59.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %56.8 | Tuttu |

</details>

<details><summary>MS X • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %36.2 | Tutmadı |
| 2 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %34.0 | Tutmadı |
| 3 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %33.3 | Tuttu |
| 4 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %33.3 | Tuttu |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %32.2 | Tutmadı |
| 6 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %29.7 | Tuttu |
| 7 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %29.7 | Tutmadı |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %29.4 | Tuttu |
| 9 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %29.1 | Tuttu |
| 10 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %28.9 | Tutmadı |

</details>

<details><summary>MS 2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %73.3 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %70.8 | Tuttu |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %70.7 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %65.7 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %59.8 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %56.1 | Eksik |
| 7 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %52.8 | Tuttu |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %52.8 | Tuttu |
| 9 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %51.9 | Eksik |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %50.5 | Tuttu |

</details>

<details><summary>2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %71.0 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.3 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %66.0 | Tuttu |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %65.5 | Tuttu |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %65.4 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.6 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %61.9 | Eksik |
| 8 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %60.1 | Eksik |
| 9 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %60.0 | Eksik |
| 10 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %59.9 | Tutmadı |

</details>

<details><summary>KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %69.0 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %62.8 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.5 | Eksik |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %62.5 | Eksik |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %61.8 | Eksik |
| 6 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %61.6 | Tutmadı |
| 7 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %60.9 | Tutmadı |
| 8 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %60.8 | Tuttu |
| 9 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %60.7 | Eksik |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %60.5 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %60.3 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %54.0 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %52.2 | Eksik |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %51.5 | Tuttu |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %51.1 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %51.0 | Eksik |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %51.0 | Eksik |
| 8 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %50.6 | Eksik |
| 9 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %50.1 | Tutmadı |
| 10 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %50.0 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %51.8 | Tuttu |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.3 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %47.0 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %43.6 | Eksik |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %42.9 | Tutmadı |
| 7 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %41.4 | Tuttu |
| 8 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %40.3 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %39.4 | Eksik |
| 10 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %38.6 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %11.5 | Eksik |
| 2 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %9.5 | Eksik |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %9.2 | Eksik |
| 4 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %9.1 | Tutmadı |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %9.0 | Tutmadı |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %9.0 | Eksik |
| 7 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %8.9 | Eksik |
| 8 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %8.7 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %8.7 | Eksik |
| 10 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %8.6 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %48.1 | Tuttu |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.2 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %45.2 | Eksik |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %39.8 | Tutmadı |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %37.0 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %36.8 | Eksik |
| 7 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %34.1 | Tuttu |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %33.7 | Tutmadı |
| 9 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %32.0 | Tuttu |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %30.0 | Tutmadı |

</details>

<details><summary>İY 1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %54.9 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %54.9 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %53.0 | Tutmadı |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.8 | Tuttu |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %50.0 | Eksik |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %48.4 | Eksik |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %47.2 | Tuttu |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %46.0 | Tutmadı |
| 9 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.2 | Tuttu |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %42.6 | Eksik |

</details>

<details><summary>İY X • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %52.4 | Tuttu |
| 2 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %49.6 | Tuttu |
| 3 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %49.6 | Tuttu |
| 4 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %49.2 | Tuttu |
| 5 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %48.9 | Tuttu |
| 6 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %46.5 | Tuttu |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %45.7 | Tutmadı |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %44.8 | Tuttu |
| 9 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %44.6 | Tuttu |
| 10 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %44.3 | Tuttu |

</details>

<details><summary>İY 2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %51.5 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %50.6 | Tuttu |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %50.2 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %47.0 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %43.5 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %40.8 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %39.3 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %38.5 | Tuttu |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %37.3 | Tuttu |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %37.1 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %49.7 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %45.9 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %45.6 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %43.9 | Eksik |
| 5 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.7 | Tuttu |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %41.4 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %41.1 | Eksik |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.5 | Tutmadı |
| 9 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %40.4 | Tutmadı |
| 10 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %40.1 | Eksik |

</details>

<details><summary>İY KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %30.7 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %25.6 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %24.7 | Eksik |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %24.7 | Tutmadı |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %24.5 | Eksik |
| 6 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %24.3 | Eksik |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %24.1 | Eksik |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %24.0 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %23.9 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %23.6 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %12.4 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %9.2 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %8.6 | Eksik |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.4 | Eksik |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.3 | Eksik |
| 6 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %8.2 | Tutmadı |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %8.1 | Eksik |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %8.0 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %8.0 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %7.9 | Tutmadı |

</details>

<details><summary>5.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.9 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %12.3 | Tutmadı |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %11.9 | Tuttu |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %11.9 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %10.1 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %9.9 | Eksik |
| 8 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.9 | Eksik |
| 9 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %8.9 | Tutmadı |
| 10 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.8 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %28.7 | Tutmadı |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %27.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %27.4 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %25.0 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %23.4 | Eksik |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %22.9 | Tutmadı |
| 7 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %22.8 | Eksik |
| 8 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %21.7 | Tuttu |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %20.4 | Eksik |
| 10 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.8 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.2 | Eksik |
| 2 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %13.6 | Eksik |
| 3 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 5 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %13.4 | Tutmadı |
| 6 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %13.3 | Tutmadı |
| 7 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 9 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 10 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %13.1 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %25.0 | Tuttu |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %24.5 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %22.8 | Eksik |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %20.3 | Tutmadı |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %18.7 | Eksik |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.1 | Eksik |
| 7 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %16.8 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %16.6 | Tuttu |
| 9 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %15.7 | Tutmadı |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %14.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %50.1 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %47.7 | Tutmadı |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %44.9 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %44.7 | Tuttu |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %41.8 | Eksik |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.9 | Tuttu |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %40.3 | Tutmadı |
| 9 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %36.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %35.8 | Tuttu |

</details>

<details><summary>İY/MS 1/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.3 | Tutmadı |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.2 | Eksik |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.2 | Eksik |
| 4 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %6.2 | Tutmadı |
| 5 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 6 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %6.1 | Tutmadı |
| 7 | 202612291245-al-akhdoud-al-orubah | 29.12 08.00 | 15.45 | %6.1 | Tutmadı |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %6.1 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 10 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %6.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %4.1 | Eksik |
| 2 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %4.1 | Eksik |
| 3 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %3.9 | Tutmadı |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 5 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 7 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %3.7 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %3.7 | Tutmadı |
| 9 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %3.6 | Eksik |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %3.5 | Tuttu |

</details>

<details><summary>İY/MS 0/1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %20.4 | Tutmadı |
| 2 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %20.3 | Tutmadı |
| 3 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %20.0 | Eksik |
| 4 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.9 | Tuttu |
| 5 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %19.7 | Tutmadı |
| 6 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %19.3 | Tutmadı |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.8 | Tutmadı |
| 8 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %18.6 | Tuttu |
| 9 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %18.2 | Tutmadı |
| 10 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %18.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %25.7 | Tutmadı |
| 2 | 202612291230-telecom-egypt-sc-el-entag-el-harby | 29.12 09.35 | 15.30 | %22.8 | Tutmadı |
| 3 | 202612291500-tala-ea-el-gaish-sc-ceramica-cleopatra-club | 29.12 10.34 | 18.00 | %22.4 | Tuttu |
| 4 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %22.1 | Tuttu |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %21.8 | Tutmadı |
| 6 | 202612291300-kampala-city-council-fc-kitara-fc | 29.12 08.19 | 16.00 | %19.6 | Tuttu |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.9 | Tutmadı |
| 8 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %18.2 | Tuttu |
| 9 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %18.1 | Tuttu |
| 10 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %17.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %22.3 | Eksik |
| 2 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %21.4 | Tutmadı |
| 3 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %21.0 | Tutmadı |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %20.1 | Eksik |
| 5 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %18.9 | Tutmadı |
| 6 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %18.8 | Tutmadı |
| 7 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %18.8 | Tutmadı |
| 8 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.4 | Eksik |
| 9 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %17.7 | Tutmadı |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %17.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %4.4 | Tutmadı |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %4.3 | Eksik |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %4.3 | Tutmadı |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %4.3 | Eksik |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %4.2 | Tutmadı |
| 6 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %4.2 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %4.0 | Eksik |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 9 | 202612291945-wealdstone-fc-eastleigh-fc | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 10 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %3.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.0 | Tutmadı |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.0 | Eksik |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.0 | Eksik |
| 4 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %5.9 | Tutmadı |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %5.9 | Tutmadı |
| 6 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %5.9 | Tutmadı |
| 7 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %5.9 | Eksik |
| 8 | 202612291245-al-akhdoud-al-orubah | 29.12 08.00 | 15.45 | %5.9 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %5.8 | Eksik |
| 10 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.4 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %45.8 | Tuttu |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %45.5 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %41.4 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %37.2 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %34.0 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %31.4 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %31.4 | Tuttu |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %30.9 | Tuttu |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %29.8 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-29

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 18 | 18 | 0 | 16 / 18 | %88.9 | %67.2 – %96.9 | %83.9 | %42.3 | 0.0757 |
| MS 1 | 3 | 18 | 54 | 1 | 46 / 53 | %86.8 | %75.2 – %93.5 | %79.7 | %42.3 | 0.1154 |
| MS 1 | 5 | 18 | 90 | 2 | 67 / 88 | %76.1 | %66.3 – %83.8 | %73.9 | %42.3 | 0.1487 |
| MS 1 | 10 | 16 | 160 | 6 | 110 / 154 | %71.4 | %63.8 – %78.0 | %68.5 | %42.5 | 0.1694 |
| MS X | 1 | 18 | 18 | 2 | 8 / 16 | %50.0 | %28.0 – %72.0 | %33.6 | %25.8 | 0.2828 |
| MS X | 3 | 18 | 54 | 5 | 22 / 49 | %44.9 | %31.9 – %58.7 | %31.7 | %25.8 | 0.2646 |
| MS X | 5 | 18 | 90 | 8 | 35 / 82 | %42.7 | %32.5 – %53.5 | %30.2 | %25.8 | 0.2578 |
| MS X | 10 | 16 | 160 | 10 | 57 / 150 | %38.0 | %30.6 – %46.0 | %29.1 | %25.6 | 0.2407 |
| MS 2 | 1 | 18 | 18 | 2 | 15 / 16 | %93.8 | %71.7 – %98.9 | %81.5 | %31.8 | 0.0664 |
| MS 2 | 3 | 18 | 54 | 4 | 38 / 50 | %76.0 | %62.6 – %85.7 | %73.2 | %31.8 | 0.1359 |
| MS 2 | 5 | 18 | 90 | 8 | 54 / 82 | %65.9 | %55.1 – %75.2 | %66.3 | %31.8 | 0.1597 |
| MS 2 | 10 | 16 | 160 | 11 | 83 / 149 | %55.7 | %47.7 – %63.4 | %59.9 | %31.9 | 0.2021 |
| 2.5 Üst | 1 | 18 | 18 | 1 | 13 / 17 | %76.5 | %52.7 – %90.4 | %77.2 | %53.9 | 0.1866 |
| 2.5 Üst | 3 | 18 | 54 | 3 | 36 / 51 | %70.6 | %57.0 – %81.3 | %72.1 | %53.9 | 0.2045 |
| 2.5 Üst | 5 | 17 | 85 | 4 | 53 / 81 | %65.4 | %54.6 – %74.9 | %70.1 | %53.9 | 0.2173 |
| 2.5 Üst | 10 | 15 | 150 | 12 | 90 / 138 | %65.2 | %57.0 – %72.7 | %68.2 | %53.7 | 0.2221 |
| KG Var | 1 | 18 | 18 | 3 | 7 / 15 | %46.7 | %24.8 – %69.9 | %66.6 | %53.1 | 0.2875 |
| KG Var | 3 | 18 | 54 | 7 | 28 / 47 | %59.6 | %45.3 – %72.4 | %64.2 | %53.1 | 0.2360 |
| KG Var | 5 | 17 | 85 | 8 | 40 / 77 | %51.9 | %41.0 – %62.7 | %63.0 | %53.2 | 0.2591 |
| KG Var | 10 | 15 | 150 | 14 | 84 / 136 | %61.8 | %53.4 – %69.5 | %61.9 | %53.1 | 0.2405 |
| 2.5 Üst & KG Var | 1 | 18 | 18 | 3 | 8 / 15 | %53.3 | %30.1 – %75.2 | %57.6 | %39.7 | 0.2527 |
| 2.5 Üst & KG Var | 3 | 18 | 54 | 6 | 24 / 48 | %50.0 | %36.4 – %63.6 | %55.0 | %39.7 | 0.2563 |
| 2.5 Üst & KG Var | 5 | 17 | 85 | 7 | 36 / 78 | %46.2 | %35.5 – %57.1 | %53.6 | %39.6 | 0.2539 |
| 2.5 Üst & KG Var | 10 | 15 | 150 | 13 | 67 / 137 | %48.9 | %40.7 – %57.2 | %52.5 | %39.5 | 0.2554 |
| MS 1 & 2.5 Üst | 1 | 18 | 18 | 0 | 12 / 18 | %66.7 | %43.7 – %83.7 | %61.3 | %24.8 | 0.2189 |
| MS 1 & 2.5 Üst | 3 | 18 | 54 | 1 | 27 / 53 | %50.9 | %37.9 – %63.9 | %54.0 | %24.8 | 0.2191 |
| MS 1 & 2.5 Üst | 5 | 17 | 85 | 3 | 39 / 82 | %47.6 | %37.1 – %58.2 | %50.7 | %24.9 | 0.2175 |
| MS 1 & 2.5 Üst | 10 | 15 | 150 | 10 | 60 / 140 | %42.9 | %35.0 – %51.1 | %46.3 | %24.8 | 0.2148 |
| MS X & 2.5 Üst | 1 | 18 | 18 | 3 | 4 / 15 | %26.7 | %10.9 – %52.0 | %10.2 | %7.7 | 0.2200 |
| MS X & 2.5 Üst | 3 | 18 | 54 | 8 | 6 / 46 | %13.0 | %6.1 – %25.7 | %9.5 | %7.7 | 0.1129 |
| MS X & 2.5 Üst | 5 | 17 | 85 | 8 | 11 / 77 | %14.3 | %8.2 – %23.8 | %9.1 | %7.7 | 0.1234 |
| MS X & 2.5 Üst | 10 | 15 | 150 | 15 | 15 / 135 | %11.1 | %6.8 – %17.5 | %8.6 | %7.7 | 0.0974 |
| MS 2 & 2.5 Üst | 1 | 18 | 18 | 0 | 14 / 18 | %77.8 | %54.8 – %91.0 | %57.2 | %21.4 | 0.2038 |
| MS 2 & 2.5 Üst | 3 | 18 | 54 | 3 | 28 / 51 | %54.9 | %41.4 – %67.7 | %48.1 | %21.4 | 0.1957 |
| MS 2 & 2.5 Üst | 5 | 17 | 85 | 4 | 41 / 81 | %50.6 | %40.0 – %61.2 | %43.4 | %21.3 | 0.2016 |
| MS 2 & 2.5 Üst | 10 | 15 | 150 | 10 | 59 / 140 | %42.1 | %34.3 – %50.4 | %37.7 | %21.1 | 0.1998 |
| İY 1 | 1 | 18 | 18 | 0 | 13 / 18 | %72.2 | %49.1 – %87.5 | %65.7 | %36.6 | 0.1787 |
| İY 1 | 3 | 18 | 54 | 1 | 35 / 53 | %66.0 | %52.6 – %77.3 | %60.9 | %36.6 | 0.2235 |
| İY 1 | 5 | 18 | 90 | 2 | 54 / 88 | %61.4 | %50.9 – %70.9 | %56.1 | %36.6 | 0.2270 |
| İY 1 | 10 | 16 | 160 | 6 | 86 / 154 | %55.8 | %48.0 – %63.5 | %51.9 | %36.8 | 0.2266 |
| İY X | 1 | 18 | 18 | 2 | 9 / 16 | %56.2 | %33.2 – %76.9 | %49.3 | %35.9 | 0.2365 |
| İY X | 3 | 18 | 54 | 5 | 31 / 49 | %63.3 | %49.3 – %75.3 | %47.5 | %35.9 | 0.2476 |
| İY X | 5 | 18 | 90 | 11 | 43 / 79 | %54.4 | %43.5 – %65.0 | %46.0 | %35.9 | 0.2476 |
| İY X | 10 | 16 | 160 | 15 | 67 / 145 | %46.2 | %38.3 – %54.3 | %44.4 | %35.5 | 0.2376 |
| İY 2 | 1 | 18 | 18 | 2 | 14 / 16 | %87.5 | %64.0 – %96.5 | %63.1 | %27.5 | 0.1374 |
| İY 2 | 3 | 18 | 54 | 4 | 32 / 50 | %64.0 | %50.1 – %75.9 | %54.8 | %27.5 | 0.1899 |
| İY 2 | 5 | 18 | 90 | 9 | 43 / 81 | %53.1 | %42.3 – %63.6 | %49.4 | %27.5 | 0.1959 |
| İY 2 | 10 | 16 | 160 | 13 | 70 / 147 | %47.6 | %39.7 – %55.7 | %44.5 | %27.8 | 0.2160 |
| İY 1.5 Üst | 1 | 18 | 18 | 1 | 9 / 17 | %52.9 | %31.0 – %73.8 | %54.7 | %35.1 | 0.2508 |
| İY 1.5 Üst | 3 | 18 | 54 | 2 | 25 / 52 | %48.1 | %35.1 – %61.3 | %50.2 | %35.1 | 0.2378 |
| İY 1.5 Üst | 5 | 17 | 85 | 4 | 38 / 81 | %46.9 | %36.4 – %57.7 | %48.5 | %35.2 | 0.2508 |
| İY 1.5 Üst | 10 | 15 | 150 | 12 | 56 / 138 | %40.6 | %32.7 – %48.9 | %46.9 | %34.8 | 0.2388 |
| İY KG Var | 1 | 18 | 18 | 3 | 2 / 15 | %13.3 | %3.7 – %37.9 | %28.6 | %17.5 | 0.1360 |
| İY KG Var | 3 | 18 | 54 | 7 | 14 / 47 | %29.8 | %18.7 – %44.0 | %27.1 | %17.5 | 0.2197 |
| İY KG Var | 5 | 17 | 85 | 8 | 18 / 77 | %23.4 | %15.3 – %34.0 | %26.4 | %17.6 | 0.1818 |
| İY KG Var | 10 | 15 | 150 | 14 | 30 / 136 | %22.1 | %15.9 – %29.7 | %25.7 | %17.2 | 0.1719 |
| İki Yarıda KG Var | 1 | 18 | 18 | 3 | 1 / 15 | %6.7 | %1.2 – %29.8 | %11.3 | %5.2 | 0.0604 |
| İki Yarıda KG Var | 3 | 18 | 54 | 7 | 6 / 47 | %12.8 | %6.0 – %25.2 | %10.2 | %5.2 | 0.1137 |
| İki Yarıda KG Var | 5 | 17 | 85 | 9 | 7 / 76 | %9.2 | %4.5 – %17.8 | %9.7 | %5.3 | 0.0845 |
| İki Yarıda KG Var | 10 | 15 | 150 | 14 | 10 / 136 | %7.4 | %4.0 – %13.0 | %9.1 | %5.4 | 0.0694 |
| 5.5 Üst | 1 | 18 | 18 | 1 | 5 / 17 | %29.4 | %13.3 – %53.1 | %22.7 | %8.6 | 0.2113 |
| 5.5 Üst | 3 | 18 | 54 | 3 | 10 / 51 | %19.6 | %11.0 – %32.5 | %18.3 | %8.6 | 0.1461 |
| 5.5 Üst | 5 | 17 | 85 | 4 | 15 / 81 | %18.5 | %11.6 – %28.3 | %16.6 | %8.6 | 0.1426 |
| 5.5 Üst | 10 | 15 | 150 | 12 | 25 / 138 | %18.1 | %12.6 – %25.4 | %14.9 | %8.8 | 0.1479 |
| İY 1 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 4 / 10 | %40.0 | %16.8 – %68.7 | %31.3 | %12.0 | 0.2161 |
| İY 1 & İY 1.5 Üst | 3 | 10 | 30 | 1 | 6 / 29 | %20.7 | %9.8 – %38.4 | %25.7 | %12.0 | 0.1532 |
| İY 1 & İY 1.5 Üst | 5 | 9 | 45 | 4 | 7 / 41 | %17.1 | %8.5 – %31.3 | %23.6 | %12.2 | 0.1300 |
| İY 1 & İY 1.5 Üst | 10 | 7 | 70 | 10 | 10 / 60 | %16.7 | %9.3 – %28.0 | %21.1 | %11.1 | 0.1337 |
| İY X & İY 1.5 Üst | 1 | 10 | 10 | 1 | 0 / 9 | %0.0 | %0.0 – %29.9 | %13.7 | %9.6 | 0.0189 |
| İY X & İY 1.5 Üst | 3 | 10 | 30 | 6 | 2 / 24 | %8.3 | %2.3 – %25.8 | %12.9 | %9.6 | 0.0812 |
| İY X & İY 1.5 Üst | 5 | 9 | 45 | 8 | 2 / 37 | %5.4 | %1.5 – %17.7 | %12.6 | %9.8 | 0.0579 |
| İY X & İY 1.5 Üst | 10 | 7 | 70 | 10 | 5 / 60 | %8.3 | %3.6 – %18.1 | %12.5 | %9.2 | 0.0795 |
| İY 2 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 5 / 10 | %50.0 | %23.7 – %76.3 | %26.8 | %13.3 | 0.2611 |
| İY 2 & İY 1.5 Üst | 3 | 10 | 30 | 3 | 8 / 27 | %29.6 | %15.9 – %48.5 | %20.3 | %13.3 | 0.1820 |
| İY 2 & İY 1.5 Üst | 5 | 9 | 45 | 3 | 11 / 42 | %26.2 | %15.3 – %41.1 | %17.8 | %13.4 | 0.1696 |
| İY 2 & İY 1.5 Üst | 10 | 7 | 70 | 10 | 15 / 60 | %25.0 | %15.8 – %37.2 | %15.4 | %13.7 | 0.1733 |
| İY/MS 1/1 | 1 | 18 | 18 | 0 | 13 / 18 | %72.2 | %49.1 – %87.5 | %62.7 | %27.5 | 0.1810 |
| İY/MS 1/1 | 3 | 18 | 54 | 1 | 34 / 53 | %64.2 | %50.7 – %75.7 | %57.4 | %27.5 | 0.2339 |
| İY/MS 1/1 | 5 | 18 | 90 | 2 | 51 / 88 | %58.0 | %47.5 – %67.7 | %51.8 | %27.5 | 0.2316 |
| İY/MS 1/1 | 10 | 16 | 160 | 5 | 76 / 155 | %49.0 | %41.3 – %56.8 | %46.6 | %27.4 | 0.2248 |
| İY/MS 1/0 | 1 | 18 | 18 | 1 | 2 / 17 | %11.8 | %3.3 – %34.3 | %6.3 | %5.7 | 0.1067 |
| İY/MS 1/0 | 3 | 18 | 54 | 8 | 3 / 46 | %6.5 | %2.2 – %17.5 | %6.2 | %5.7 | 0.0609 |
| İY/MS 1/0 | 5 | 18 | 90 | 10 | 6 / 80 | %7.5 | %3.5 – %15.4 | %6.0 | %5.7 | 0.0696 |
| İY/MS 1/0 | 10 | 16 | 160 | 19 | 10 / 141 | %7.1 | %3.9 – %12.6 | %6.0 | %5.8 | 0.0660 |
| İY/MS 1/2 | 1 | 18 | 18 | 4 | 2 / 14 | %14.3 | %4.0 – %39.9 | %4.6 | %3.4 | 0.1310 |
| İY/MS 1/2 | 3 | 18 | 54 | 9 | 2 / 45 | %4.4 | %1.2 – %14.8 | %4.1 | %3.4 | 0.0419 |
| İY/MS 1/2 | 5 | 18 | 90 | 10 | 3 / 80 | %3.8 | %1.3 – %10.5 | %3.9 | %3.4 | 0.0356 |
| İY/MS 1/2 | 10 | 16 | 160 | 14 | 4 / 146 | %2.7 | %1.1 – %6.8 | %3.8 | %3.5 | 0.0264 |
| İY/MS 0/1 | 1 | 18 | 18 | 1 | 4 / 17 | %23.5 | %9.6 – %47.3 | %21.1 | %12.6 | 0.1799 |
| İY/MS 0/1 | 3 | 18 | 54 | 4 | 13 / 50 | %26.0 | %15.9 – %39.6 | %20.3 | %12.6 | 0.1954 |
| İY/MS 0/1 | 5 | 18 | 90 | 6 | 17 / 84 | %20.2 | %13.0 – %30.0 | %19.4 | %12.6 | 0.1594 |
| İY/MS 0/1 | 10 | 16 | 160 | 8 | 30 / 152 | %19.7 | %14.2 – %26.8 | %18.7 | %12.8 | 0.1571 |
| İY/MS 0/0 | 1 | 18 | 18 | 1 | 5 / 17 | %29.4 | %13.3 – %53.1 | %22.5 | %13.8 | 0.2081 |
| İY/MS 0/0 | 3 | 18 | 54 | 4 | 16 / 50 | %32.0 | %20.8 – %45.8 | %20.7 | %13.8 | 0.2273 |
| İY/MS 0/0 | 5 | 18 | 90 | 9 | 22 / 81 | %27.2 | %18.7 – %37.7 | %19.4 | %13.8 | 0.2014 |
| İY/MS 0/0 | 10 | 16 | 160 | 16 | 27 / 144 | %18.8 | %13.2 – %25.9 | %18.1 | %13.4 | 0.1472 |
| İY/MS 0/2 | 1 | 18 | 18 | 1 | 3 / 17 | %17.6 | %6.2 – %41.0 | %21.6 | %9.5 | 0.1507 |
| İY/MS 0/2 | 3 | 18 | 54 | 4 | 11 / 50 | %22.0 | %12.8 – %35.2 | %20.1 | %9.5 | 0.1736 |
| İY/MS 0/2 | 5 | 18 | 90 | 7 | 16 / 83 | %19.3 | %12.2 – %29.0 | %18.9 | %9.5 | 0.1562 |
| İY/MS 0/2 | 10 | 16 | 160 | 15 | 21 / 145 | %14.5 | %9.7 – %21.1 | %18.0 | %9.3 | 0.1231 |
| İY/MS 2/1 | 1 | 18 | 18 | 0 | 0 / 18 | %0.0 | %0.0 – %17.6 | %4.4 | %2.5 | 0.0020 |
| İY/MS 2/1 | 3 | 18 | 54 | 2 | 1 / 52 | %1.9 | %0.3 – %10.1 | %4.2 | %2.5 | 0.0196 |
| İY/MS 2/1 | 5 | 18 | 90 | 5 | 3 / 85 | %3.5 | %1.2 – %9.9 | %4.0 | %2.5 | 0.0341 |
| İY/MS 2/1 | 10 | 16 | 160 | 11 | 4 / 149 | %2.7 | %1.0 – %6.7 | %3.9 | %2.5 | 0.0263 |
| İY/MS 2/0 | 1 | 18 | 18 | 1 | 1 / 17 | %5.9 | %1.0 – %27.0 | %6.0 | %6.1 | 0.0551 |
| İY/MS 2/0 | 3 | 18 | 54 | 7 | 3 / 47 | %6.4 | %2.2 – %17.2 | %5.9 | %6.1 | 0.0595 |
| İY/MS 2/0 | 5 | 18 | 90 | 10 | 6 / 80 | %7.5 | %3.5 – %15.4 | %5.8 | %6.1 | 0.0693 |
| İY/MS 2/0 | 10 | 16 | 160 | 19 | 10 / 141 | %7.1 | %3.9 – %12.6 | %5.8 | %6.2 | 0.0661 |
| İY/MS 2/2 | 1 | 18 | 18 | 2 | 13 / 16 | %81.2 | %57.0 – %93.4 | %59.7 | %18.9 | 0.1585 |
| İY/MS 2/2 | 3 | 18 | 54 | 4 | 29 / 50 | %58.0 | %44.2 – %70.6 | %50.6 | %18.9 | 0.1999 |
| İY/MS 2/2 | 5 | 18 | 90 | 9 | 36 / 81 | %44.4 | %34.1 – %55.3 | %44.4 | %18.9 | 0.1864 |
| İY/MS 2/2 | 10 | 16 | 160 | 14 | 57 / 146 | %39.0 | %31.5 – %47.1 | %38.6 | %19.1 | 0.2017 |

### 2026-12-29 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %74.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %73.6 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %70.5 | Tuttu |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %68.3 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.1 | Tuttu |
| 6 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %65.8 | Tutmadı |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %63.9 | Eksik |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %63.6 | Tuttu |
| 9 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %62.9 | Tuttu |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %56.8 | Tuttu |

</details>

<details><summary>MS X • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %36.2 | Tutmadı |
| 2 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %33.3 | Tuttu |
| 3 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %32.2 | Tutmadı |
| 4 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %29.7 | Tuttu |
| 5 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %29.7 | Tutmadı |
| 6 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %29.4 | Tuttu |
| 7 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %28.9 | Tutmadı |
| 8 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %28.8 | Eksik |
| 9 | 202612291945-wigan-notts-county | 29.12 11.05 | 22.45 | %28.6 | Tuttu |
| 10 | 202612291945-derby-sheff-utd | 29.12 11.05 | 22.45 | %28.6 | Tuttu |

</details>

<details><summary>MS 2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %73.3 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %70.8 | Tuttu |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %65.7 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %60.3 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %59.8 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %56.1 | Eksik |
| 7 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %52.8 | Tuttu |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %52.8 | Tuttu |
| 9 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %51.9 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %49.2 | Tutmadı |

</details>

<details><summary>2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %71.0 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.3 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %66.0 | Tuttu |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %65.5 | Tuttu |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %65.4 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.6 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %61.9 | Eksik |
| 8 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %61.2 | Eksik |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %60.9 | Eksik |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %60.2 | Eksik |

</details>

<details><summary>KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %69.0 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %63.6 | Eksik |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %62.8 | Tutmadı |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.5 | Eksik |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %62.5 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %61.8 | Eksik |
| 7 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %60.9 | Tutmadı |
| 8 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %60.8 | Tuttu |
| 9 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %60.7 | Eksik |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %60.5 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %60.3 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %54.0 | Tutmadı |
| 3 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %52.5 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %52.2 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %51.5 | Tuttu |
| 6 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %51.1 | Eksik |
| 7 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %51.0 | Eksik |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %51.0 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %50.6 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %50.1 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %51.8 | Tuttu |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.3 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %47.0 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %43.6 | Eksik |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %42.9 | Tutmadı |
| 7 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %41.4 | Tuttu |
| 8 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %40.3 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %39.4 | Eksik |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %39.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %11.5 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.9 | Eksik |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %9.5 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %9.2 | Eksik |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %9.0 | Tutmadı |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %9.0 | Eksik |
| 7 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %8.9 | Eksik |
| 8 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %8.7 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %8.7 | Eksik |
| 10 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %8.6 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %48.1 | Tuttu |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.2 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %45.2 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %42.2 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %39.8 | Tutmadı |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %37.0 | Eksik |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %36.8 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %34.1 | Tuttu |
| 9 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %33.7 | Tutmadı |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %30.0 | Tutmadı |

</details>

<details><summary>İY 1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %54.9 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %54.9 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %53.0 | Tutmadı |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.8 | Tuttu |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %50.0 | Eksik |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %48.4 | Eksik |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %47.2 | Tuttu |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %46.0 | Tutmadı |
| 9 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %45.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.2 | Tuttu |

</details>

<details><summary>İY X • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %52.4 | Tuttu |
| 2 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %49.2 | Tuttu |
| 3 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %48.9 | Tuttu |
| 4 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %45.7 | Tutmadı |
| 5 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %44.8 | Tutmadı |
| 6 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %44.8 | Tuttu |
| 7 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %44.6 | Tuttu |
| 8 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %44.3 | Tuttu |
| 9 | 202612291945-wigan-notts-county | 29.12 11.05 | 22.45 | %44.1 | Tutmadı |
| 10 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %43.5 | Eksik |

</details>

<details><summary>İY 2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %51.5 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %50.6 | Tuttu |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %47.0 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %44.4 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %43.5 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %40.8 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %39.3 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %38.5 | Tuttu |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %37.3 | Tuttu |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %37.1 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %49.7 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %45.9 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %45.6 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %43.9 | Eksik |
| 5 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.7 | Tuttu |
| 6 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %41.6 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %41.4 | Eksik |
| 8 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %41.1 | Eksik |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %40.6 | Eksik |
| 10 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.5 | Tutmadı |

</details>

<details><summary>İY KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %30.7 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %25.9 | Eksik |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %25.6 | Tutmadı |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %24.7 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %24.7 | Tutmadı |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %24.5 | Eksik |
| 7 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %24.3 | Eksik |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %24.1 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %23.9 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %23.6 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %12.4 | Eksik |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %9.2 | Tutmadı |
| 3 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.0 | Eksik |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %8.6 | Eksik |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.4 | Eksik |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.3 | Eksik |
| 7 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %8.2 | Tutmadı |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %8.1 | Eksik |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %8.0 | Eksik |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %7.9 | Tutmadı |

</details>

<details><summary>5.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.9 | Eksik |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %12.3 | Tutmadı |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %11.9 | Tuttu |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %11.9 | Eksik |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %10.1 | Eksik |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %9.9 | Eksik |
| 8 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.6 | Eksik |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %9.1 | Eksik |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %9.1 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %28.7 | Tutmadı |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %27.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %27.4 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %25.0 | Eksik |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %23.4 | Eksik |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %22.9 | Tutmadı |
| 7 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %22.8 | Eksik |
| 8 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %21.7 | Tuttu |
| 9 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %20.4 | Eksik |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %20.4 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.2 | Eksik |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %14.1 | Eksik |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %13.6 | Eksik |
| 4 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %13.4 | Eksik |
| 6 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %13.3 | Tutmadı |
| 7 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 9 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 10 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %13.1 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %25.0 | Tuttu |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %24.5 | Eksik |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %22.8 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %21.6 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %20.3 | Tutmadı |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %18.7 | Eksik |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.1 | Eksik |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %16.8 | Tutmadı |
| 9 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %16.6 | Tuttu |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %14.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %50.1 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %47.7 | Tutmadı |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %44.9 | Eksik |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %44.7 | Tuttu |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %41.8 | Eksik |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.9 | Tuttu |
| 8 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %40.8 | Tutmadı |
| 9 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %40.3 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %35.8 | Tuttu |

</details>

<details><summary>İY/MS 1/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.3 | Tutmadı |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %6.2 | Eksik |
| 3 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.2 | Eksik |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.2 | Eksik |
| 5 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %6.2 | Tutmadı |
| 6 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 7 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %6.1 | Tutmadı |
| 8 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %6.1 | Eksik |
| 9 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %6.0 | Tutmadı |
| 10 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %6.0 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %4.1 | Eksik |
| 2 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %4.1 | Eksik |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %4.1 | Eksik |
| 4 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %3.9 | Tutmadı |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 6 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %3.8 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %3.7 | Tutmadı |
| 9 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %3.6 | Eksik |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %3.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %22.7 | Tutmadı |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %20.4 | Tutmadı |
| 3 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %20.0 | Eksik |
| 4 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.9 | Tuttu |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %19.3 | Tutmadı |
| 6 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.8 | Tutmadı |
| 7 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %18.6 | Tuttu |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %18.2 | Tutmadı |
| 9 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %18.0 | Tutmadı |
| 10 | 202612291800-wrexham-blackburn | 29.12 10.34 | 21.00 | %17.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291800-fc-masr-smouha-sc | 29.12 10.34 | 21.00 | %25.7 | Tutmadı |
| 2 | 202612291800-modern-sport-fc-el-masry | 29.12 10.34 | 21.00 | %22.1 | Tuttu |
| 3 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %21.8 | Tutmadı |
| 4 | 202612291600-al-wehdat-al-jazeera-amman | 29.12 10.34 | 19.00 | %18.9 | Tutmadı |
| 5 | 202612291945-linfield-fc-coleraine-fc | 29.12 11.05 | 22.45 | %18.2 | Tuttu |
| 6 | 202612291845-casa-pia-famalicao | 29.12 10.34 | 21.45 | %18.1 | Tuttu |
| 7 | 202612291945-swindon-exeter | 29.12 11.05 | 22.45 | %17.9 | Tutmadı |
| 8 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %17.7 | Tutmadı |
| 9 | 202612291945-millwall-portsmouth | 29.12 11.05 | 22.45 | %17.5 | Eksik |
| 10 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %17.3 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %22.3 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %21.0 | Tutmadı |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %20.1 | Eksik |
| 4 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %18.9 | Tutmadı |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %18.8 | Tutmadı |
| 6 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %18.8 | Tutmadı |
| 7 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %18.4 | Eksik |
| 8 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.4 | Eksik |
| 9 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %17.7 | Tutmadı |
| 10 | 202612291945-blackpool-bradford | 29.12 11.05 | 22.45 | %17.0 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %4.4 | Tutmadı |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %4.3 | Eksik |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %4.3 | Tutmadı |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %4.3 | Eksik |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %4.2 | Tutmadı |
| 6 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %4.2 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %4.0 | Eksik |
| 8 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %3.8 | Eksik |
| 9 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 10 | 202612291945-wealdstone-fc-eastleigh-fc | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.0 | Tutmadı |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %6.0 | Eksik |
| 3 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.0 | Eksik |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.0 | Eksik |
| 5 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %5.9 | Tutmadı |
| 6 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %5.9 | Tutmadı |
| 7 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %5.9 | Eksik |
| 8 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %5.8 | Eksik |
| 9 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %5.8 | Tutmadı |
| 10 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %5.8 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.4 | Eksik |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %45.8 | Tuttu |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %41.4 | Eksik |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %37.8 | Eksik |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %37.2 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %34.0 | Eksik |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %31.4 | Eksik |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %31.4 | Tuttu |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %30.9 | Tuttu |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %29.3 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 6 | 3/5 · 3/5 | 0.2506 · 0.2546 |
| 12 | 2.5 Üst | 3 | 18 | 11/17 · 10/16 | 0.2223 · 0.2313 |
| 12 | 2.5 Üst | 5 | 20 | 12/17 · 13/17 | 0.2103 · 0.1896 |
| 12 | 2.5 Üst | 10 | 40 | 19/33 · 20/34 | 0.2333 · 0.2306 |
| 12 | 2.5 Üst & KG Var | 1 | 6 | 2/5 · 1/5 | 0.2496 · 0.2576 |
| 12 | 2.5 Üst & KG Var | 3 | 18 | 8/16 · 8/16 | 0.2414 · 0.2422 |
| 12 | 2.5 Üst & KG Var | 5 | 20 | 8/15 · 8/15 | 0.2437 · 0.2425 |
| 12 | 2.5 Üst & KG Var | 10 | 40 | 16/34 · 14/33 | 0.2427 · 0.2357 |
| 12 | KG Var | 1 | 6 | 2/5 · 2/5 | 0.2850 · 0.2898 |
| 12 | KG Var | 3 | 18 | 7/15 · 7/15 | 0.2736 · 0.2678 |
| 12 | KG Var | 5 | 20 | 9/16 · 8/16 | 0.2572 · 0.2680 |
| 12 | KG Var | 10 | 40 | 18/33 · 19/33 | 0.2501 · 0.2438 |
| 18 | 2.5 Üst | 1 | 7 | 2/6 · 2/6 | 0.3096 · 0.3141 |
| 18 | 2.5 Üst | 3 | 18 | 8/17 · 7/16 | 0.2462 · 0.2554 |
| 18 | 2.5 Üst | 5 | 15 | 7/12 · 7/12 | 0.2451 · 0.2481 |
| 18 | 2.5 Üst | 10 | 10 | 2/2 · 2/2 | 0.1172 · 0.1146 |
| 18 | 2.5 Üst & KG Var | 1 | 7 | 0/6 · 0/6 | 0.2351 · 0.2400 |
| 18 | 2.5 Üst & KG Var | 3 | 18 | 4/16 · 4/16 | 0.2412 · 0.2427 |
| 18 | 2.5 Üst & KG Var | 5 | 15 | 3/11 · 3/11 | 0.2463 · 0.2500 |
| 18 | 2.5 Üst & KG Var | 10 | 10 | 2/4 · 1/4 | 0.2665 · 0.2549 |
| 18 | KG Var | 1 | 7 | 2/6 · 1/6 | 0.2732 · 0.3256 |
| 18 | KG Var | 3 | 18 | 7/16 · 7/15 | 0.2867 · 0.2807 |
| 18 | KG Var | 5 | 15 | 4/11 · 4/11 | 0.2875 · 0.2932 |
| 18 | KG Var | 10 | 10 | 1/3 · 1/3 | 0.3061 · 0.3104 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 8 | 1 | 2 | 4 |
| 12 | Gol uzmanı v1 (gölge) | 8 | 1 | 2 | 4 |
| 18 | Kapanış | 3 | 2 | 2 | 4 |
| 18 | Gol uzmanı v1 (gölge) | 3 | 2 | 2 | 4 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 4 | 0 | 12/17 | 16 | 10/13 |
| 12 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 8/15 | 19 | 8/14 |
| 12 | KG Var | 59.40% | 4 | 0 | 9/16 | 16 | 6/12 |
| 18 | 2.5 Üst | 61.68% | 3 | 1 | 7/12 | 9 | 4/6 |
| 18 | 2.5 Üst & KG Var | 48.43% | 3 | 0 | 3/11 | 9 | 1/5 |
| 18 | KG Var | 59.40% | 3 | 0 | 4/11 | 9 | 2/5 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 2/4 | 9 | 0 | 6 / 6 | 0 / 0 |
| 12 | İlk 3 | 5/6 | 15 | 0 | 8 / 8 | 0 / 0 |
| 12 | İlk 5 | 2/4 | 10 | 0 | 6 / 6 | 0 / 0 |
| 18 | Eleme | 2/3 | 4 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 5/6 | 15 | 0 | 4 / 4 | 0 / 0 |
| 18 | İlk 5 | 2/3 | 10 | 1 | 3 / 3 | 0 / 0 |
