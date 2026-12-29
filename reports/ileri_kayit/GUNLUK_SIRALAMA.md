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
| MS 1 | 5 | 17 | 85 | 4 | 63 / 81 | %77.8 | %67.6 – %85.5 | %78.6 | %42.4 | 0.1617 |
| MS 1 | 10 | 17 | 170 | 13 | 108 / 157 | %68.8 | %61.2 – %75.5 | %72.0 | %42.4 | 0.1815 |
| MS X | 1 | 17 | 17 | 3 | 6 / 14 | %42.9 | %21.4 – %67.4 | %35.0 | %25.0 | 0.2519 |
| MS X | 3 | 17 | 51 | 4 | 19 / 47 | %40.4 | %27.6 – %54.7 | %33.7 | %25.0 | 0.2460 |
| MS X | 5 | 17 | 85 | 7 | 28 / 78 | %35.9 | %26.1 – %47.0 | %33.0 | %25.0 | 0.2299 |
| MS X | 10 | 17 | 170 | 15 | 55 / 155 | %35.5 | %28.4 – %43.3 | %31.2 | %25.0 | 0.2295 |
| MS 2 | 1 | 17 | 17 | 2 | 13 / 15 | %86.7 | %62.1 – %96.3 | %84.8 | %32.6 | 0.0882 |
| MS 2 | 3 | 17 | 51 | 5 | 38 / 46 | %82.6 | %69.3 – %90.9 | %78.1 | %32.6 | 0.1352 |
| MS 2 | 5 | 17 | 85 | 5 | 60 / 80 | %75.0 | %64.5 – %83.2 | %72.6 | %32.6 | 0.1680 |
| MS 2 | 10 | 17 | 170 | 11 | 97 / 159 | %61.0 | %53.3 – %68.2 | %63.4 | %32.6 | 0.2034 |
| 2.5 Üst | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %77.4 | %54.1 | 0.2110 |
| 2.5 Üst | 3 | 17 | 51 | 0 | 37 / 51 | %72.5 | %59.1 – %82.9 | %73.4 | %54.1 | 0.2049 |
| 2.5 Üst | 5 | 17 | 85 | 0 | 60 / 85 | %70.6 | %60.2 – %79.2 | %70.8 | %54.1 | 0.2077 |
| 2.5 Üst | 10 | 16 | 160 | 6 | 101 / 154 | %65.6 | %57.8 – %72.6 | %68.1 | %54.2 | 0.2179 |
| KG Var | 1 | 17 | 17 | 0 | 11 / 17 | %64.7 | %41.3 – %82.7 | %66.7 | %54.9 | 0.2488 |
| KG Var | 3 | 17 | 51 | 2 | 30 / 49 | %61.2 | %47.2 – %73.6 | %64.9 | %54.9 | 0.2443 |
| KG Var | 5 | 17 | 85 | 2 | 53 / 83 | %63.9 | %53.1 – %73.4 | %63.9 | %54.9 | 0.2356 |
| KG Var | 10 | 16 | 160 | 10 | 88 / 150 | %58.7 | %50.7 – %66.2 | %62.4 | %54.9 | 0.2441 |
| 2.5 Üst & KG Var | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %57.7 | %42.5 | 0.2517 |
| 2.5 Üst & KG Var | 3 | 17 | 51 | 1 | 30 / 50 | %60.0 | %46.2 – %72.4 | %55.8 | %42.5 | 0.2535 |
| 2.5 Üst & KG Var | 5 | 17 | 85 | 2 | 48 / 83 | %57.8 | %47.1 – %67.9 | %54.4 | %42.5 | 0.2440 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 8 | 81 / 152 | %53.3 | %45.4 – %61.0 | %52.6 | %42.5 | 0.2523 |
| MS 1 & 2.5 Üst | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %66.9 | %26.6 | 0.2214 |
| MS 1 & 2.5 Üst | 3 | 17 | 51 | 1 | 28 / 50 | %56.0 | %42.3 – %68.8 | %59.2 | %26.6 | 0.2379 |
| MS 1 & 2.5 Üst | 5 | 17 | 85 | 2 | 40 / 83 | %48.2 | %37.8 – %58.8 | %54.6 | %26.6 | 0.2280 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 6 | 64 / 154 | %41.6 | %34.1 – %49.5 | %49.1 | %26.7 | 0.2204 |
| MS X & 2.5 Üst | 1 | 17 | 17 | 0 | 2 / 17 | %11.8 | %3.3 – %34.3 | %10.3 | %7.7 | 0.1044 |
| MS X & 2.5 Üst | 3 | 17 | 51 | 2 | 3 / 49 | %6.1 | %2.1 – %16.5 | %9.7 | %7.7 | 0.0589 |
| MS X & 2.5 Üst | 5 | 17 | 85 | 2 | 9 / 83 | %10.8 | %5.8 – %19.3 | %9.4 | %7.7 | 0.0957 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 9 | 15 / 151 | %9.9 | %6.1 – %15.7 | %9.0 | %7.6 | 0.0896 |
| MS 2 & 2.5 Üst | 1 | 17 | 17 | 0 | 12 / 17 | %70.6 | %46.9 – %86.7 | %58.0 | %19.9 | 0.1884 |
| MS 2 & 2.5 Üst | 3 | 17 | 51 | 0 | 29 / 51 | %56.9 | %43.3 – %69.5 | %50.6 | %19.9 | 0.2329 |
| MS 2 & 2.5 Üst | 5 | 17 | 85 | 0 | 41 / 85 | %48.2 | %37.9 – %58.7 | %46.1 | %19.9 | 0.2229 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 4 | 60 / 156 | %38.5 | %31.2 – %46.3 | %40.3 | %19.8 | 0.2118 |
| İY 1 | 1 | 17 | 17 | 3 | 10 / 14 | %71.4 | %45.4 – %88.3 | %67.9 | %33.4 | 0.2207 |
| İY 1 | 3 | 17 | 51 | 3 | 33 / 48 | %68.8 | %54.7 – %80.1 | %63.0 | %33.4 | 0.2246 |
| İY 1 | 5 | 17 | 85 | 6 | 52 / 79 | %65.8 | %54.8 – %75.3 | %59.8 | %33.4 | 0.2231 |
| İY 1 | 10 | 17 | 170 | 14 | 86 / 156 | %55.1 | %47.3 – %62.7 | %54.4 | %33.4 | 0.2278 |
| İY X | 1 | 17 | 17 | 0 | 11 / 17 | %64.7 | %41.3 – %82.7 | %50.5 | %38.7 | 0.2353 |
| İY X | 3 | 17 | 51 | 5 | 30 / 46 | %65.2 | %50.8 – %77.3 | %49.3 | %38.7 | 0.2458 |
| İY X | 5 | 17 | 85 | 10 | 47 / 75 | %62.7 | %51.4 – %72.7 | %48.4 | %38.7 | 0.2450 |
| İY X | 10 | 17 | 170 | 21 | 80 / 149 | %53.7 | %45.7 – %61.5 | %46.6 | %38.7 | 0.2457 |
| İY 2 | 1 | 17 | 17 | 2 | 9 / 15 | %60.0 | %35.7 – %80.2 | %65.1 | %27.9 | 0.2075 |
| İY 2 | 3 | 17 | 51 | 4 | 30 / 47 | %63.8 | %49.5 – %76.0 | %58.1 | %27.9 | 0.2194 |
| İY 2 | 5 | 17 | 85 | 5 | 45 / 80 | %56.2 | %45.3 – %66.6 | %53.5 | %27.9 | 0.2221 |
| İY 2 | 10 | 17 | 170 | 12 | 78 / 158 | %49.4 | %41.7 – %57.1 | %46.7 | %27.9 | 0.2261 |
| İY 1.5 Üst | 1 | 17 | 17 | 0 | 9 / 17 | %52.9 | %31.0 – %73.8 | %55.0 | %37.0 | 0.2712 |
| İY 1.5 Üst | 3 | 17 | 51 | 1 | 25 / 50 | %50.0 | %36.6 – %63.4 | %51.2 | %37.0 | 0.2557 |
| İY 1.5 Üst | 5 | 17 | 85 | 2 | 37 / 83 | %44.6 | %34.4 – %55.3 | %48.9 | %37.0 | 0.2512 |
| İY 1.5 Üst | 10 | 16 | 160 | 8 | 63 / 152 | %41.4 | %33.9 – %49.4 | %46.6 | %37.0 | 0.2450 |
| İY KG Var | 1 | 17 | 17 | 2 | 5 / 15 | %33.3 | %15.2 – %58.3 | %28.5 | %21.2 | 0.2408 |
| İY KG Var | 3 | 17 | 51 | 4 | 14 / 47 | %29.8 | %18.7 – %44.0 | %27.2 | %21.2 | 0.2205 |
| İY KG Var | 5 | 17 | 85 | 5 | 21 / 80 | %26.2 | %17.9 – %36.8 | %26.5 | %21.2 | 0.1958 |
| İY KG Var | 10 | 16 | 160 | 13 | 36 / 147 | %24.5 | %18.2 – %32.0 | %25.5 | %21.2 | 0.1877 |
| İki Yarıda KG Var | 1 | 17 | 17 | 2 | 2 / 15 | %13.3 | %3.7 – %37.9 | %11.1 | %6.1 | 0.1192 |
| İki Yarıda KG Var | 3 | 17 | 51 | 4 | 4 / 47 | %8.5 | %3.4 – %19.9 | %10.2 | %6.1 | 0.0796 |
| İki Yarıda KG Var | 5 | 17 | 85 | 5 | 8 / 80 | %10.0 | %5.2 – %18.5 | %9.7 | %6.1 | 0.0908 |
| İki Yarıda KG Var | 10 | 16 | 160 | 13 | 11 / 147 | %7.5 | %4.2 – %12.9 | %9.0 | %6.0 | 0.0701 |
| 5.5 Üst | 1 | 17 | 17 | 0 | 3 / 17 | %17.6 | %6.2 – %41.0 | %22.5 | %7.8 | 0.1565 |
| 5.5 Üst | 3 | 17 | 51 | 0 | 12 / 51 | %23.5 | %14.0 – %36.8 | %18.9 | %7.8 | 0.1826 |
| 5.5 Üst | 5 | 17 | 85 | 0 | 14 / 85 | %16.5 | %10.1 – %25.8 | %16.9 | %7.8 | 0.1348 |
| 5.5 Üst | 10 | 16 | 160 | 6 | 22 / 154 | %14.3 | %9.6 – %20.7 | %14.6 | %7.8 | 0.1181 |
| İY 1 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 3 / 10 | %30.0 | %10.8 – %60.3 | %36.9 | %13.3 | 0.1970 |
| İY 1 & İY 1.5 Üst | 3 | 10 | 30 | 1 | 7 / 29 | %24.1 | %12.2 – %42.1 | %31.0 | %13.3 | 0.1719 |
| İY 1 & İY 1.5 Üst | 5 | 10 | 50 | 1 | 7 / 49 | %14.3 | %7.1 – %26.7 | %27.5 | %13.3 | 0.1247 |
| İY 1 & İY 1.5 Üst | 10 | 9 | 90 | 6 | 14 / 84 | %16.7 | %10.2 – %26.1 | %24.6 | %13.2 | 0.1411 |
| İY X & İY 1.5 Üst | 1 | 10 | 10 | 0 | 1 / 10 | %10.0 | %1.8 – %40.4 | %14.3 | %11.1 | 0.0937 |
| İY X & İY 1.5 Üst | 3 | 10 | 30 | 1 | 3 / 29 | %10.3 | %3.6 – %26.4 | %13.7 | %11.1 | 0.0942 |
| İY X & İY 1.5 Üst | 5 | 10 | 50 | 1 | 7 / 49 | %14.3 | %7.1 – %26.7 | %13.4 | %11.1 | 0.1233 |
| İY X & İY 1.5 Üst | 10 | 9 | 90 | 5 | 9 / 85 | %10.6 | %5.7 – %18.9 | %13.2 | %11.0 | 0.0962 |
| İY 2 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 4 / 10 | %40.0 | %16.8 – %68.7 | %28.3 | %10.6 | 0.2580 |
| İY 2 & İY 1.5 Üst | 3 | 10 | 30 | 0 | 8 / 30 | %26.7 | %14.2 – %44.4 | %23.6 | %10.6 | 0.1818 |
| İY 2 & İY 1.5 Üst | 5 | 10 | 50 | 0 | 12 / 50 | %24.0 | %14.3 – %37.4 | %21.0 | %10.6 | 0.1669 |
| İY 2 & İY 1.5 Üst | 10 | 9 | 90 | 3 | 19 / 87 | %21.8 | %14.5 – %31.6 | %18.6 | %10.8 | 0.1616 |
| İY/MS 1/1 | 1 | 17 | 17 | 3 | 10 / 14 | %71.4 | %45.4 – %88.3 | %65.2 | %24.5 | 0.2266 |
| İY/MS 1/1 | 3 | 17 | 51 | 3 | 32 / 48 | %66.7 | %52.5 – %78.3 | %59.8 | %24.5 | 0.2321 |
| İY/MS 1/1 | 5 | 17 | 85 | 4 | 48 / 81 | %59.3 | %48.4 – %69.3 | %55.7 | %24.5 | 0.2330 |
| İY/MS 1/1 | 10 | 17 | 170 | 14 | 74 / 156 | %47.4 | %39.8 – %55.2 | %49.6 | %24.5 | 0.2230 |
| İY/MS 1/0 | 1 | 17 | 17 | 2 | 2 / 15 | %13.3 | %3.7 – %37.9 | %6.3 | %5.8 | 0.1203 |
| İY/MS 1/0 | 3 | 17 | 51 | 5 | 2 / 46 | %4.3 | %1.2 – %14.5 | %6.3 | %5.8 | 0.0418 |
| İY/MS 1/0 | 5 | 17 | 85 | 7 | 2 / 78 | %2.6 | %0.7 – %8.9 | %6.2 | %5.8 | 0.0262 |
| İY/MS 1/0 | 10 | 17 | 170 | 17 | 8 / 153 | %5.2 | %2.7 – %10.0 | %6.1 | %5.8 | 0.0496 |
| İY/MS 1/2 | 1 | 17 | 17 | 2 | 3 / 15 | %20.0 | %7.0 – %45.2 | %4.5 | %3.1 | 0.1845 |
| İY/MS 1/2 | 3 | 17 | 51 | 5 | 3 / 46 | %6.5 | %2.2 – %17.5 | %4.3 | %3.1 | 0.0614 |
| İY/MS 1/2 | 5 | 17 | 85 | 7 | 5 / 78 | %6.4 | %2.8 – %14.1 | %4.2 | %3.1 | 0.0603 |
| İY/MS 1/2 | 10 | 17 | 170 | 12 | 6 / 158 | %3.8 | %1.8 – %8.0 | %3.9 | %3.1 | 0.0363 |
| İY/MS 0/1 | 1 | 17 | 17 | 2 | 0 / 15 | %0.0 | %0.0 – %20.4 | %21.7 | %15.3 | 0.0473 |
| İY/MS 0/1 | 3 | 17 | 51 | 3 | 7 / 48 | %14.6 | %7.2 – %27.2 | %21.0 | %15.3 | 0.1290 |
| İY/MS 0/1 | 5 | 17 | 85 | 7 | 16 / 78 | %20.5 | %13.0 – %30.8 | %20.4 | %15.3 | 0.1642 |
| İY/MS 0/1 | 10 | 17 | 170 | 14 | 29 / 156 | %18.6 | %13.3 – %25.4 | %19.5 | %15.3 | 0.1512 |
| İY/MS 0/0 | 1 | 17 | 17 | 0 | 5 / 17 | %29.4 | %13.3 – %53.1 | %23.6 | %13.6 | 0.2072 |
| İY/MS 0/0 | 3 | 17 | 51 | 6 | 12 / 45 | %26.7 | %16.0 – %41.0 | %22.6 | %13.6 | 0.1955 |
| İY/MS 0/0 | 5 | 17 | 85 | 10 | 20 / 75 | %26.7 | %18.0 – %37.6 | %21.8 | %13.6 | 0.1963 |
| İY/MS 0/0 | 10 | 17 | 170 | 20 | 38 / 150 | %25.3 | %19.0 – %32.8 | %20.1 | %13.6 | 0.1902 |
| İY/MS 0/2 | 1 | 17 | 17 | 1 | 1 / 16 | %6.2 | %1.1 – %28.3 | %22.3 | %9.8 | 0.0840 |
| İY/MS 0/2 | 3 | 17 | 51 | 6 | 9 / 45 | %20.0 | %10.9 – %33.8 | %21.2 | %9.8 | 0.1615 |
| İY/MS 0/2 | 5 | 17 | 85 | 7 | 16 / 78 | %20.5 | %13.0 – %30.8 | %20.5 | %9.8 | 0.1651 |
| İY/MS 0/2 | 10 | 17 | 170 | 14 | 31 / 156 | %19.9 | %14.4 – %26.8 | %19.2 | %9.8 | 0.1601 |
| İY/MS 2/1 | 1 | 17 | 17 | 2 | 0 / 15 | %0.0 | %0.0 – %20.4 | %4.5 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 17 | 51 | 9 | 1 / 42 | %2.4 | %0.4 – %12.3 | %4.4 | %2.6 | 0.0236 |
| İY/MS 2/1 | 5 | 17 | 85 | 11 | 1 / 74 | %1.4 | %0.2 – %7.3 | %4.2 | %2.6 | 0.0141 |
| İY/MS 2/1 | 10 | 17 | 170 | 17 | 6 / 153 | %3.9 | %1.8 – %8.3 | %4.0 | %2.6 | 0.0377 |
| İY/MS 2/0 | 1 | 17 | 17 | 2 | 1 / 15 | %6.7 | %1.2 – %29.8 | %6.1 | %5.7 | 0.0619 |
| İY/MS 2/0 | 3 | 17 | 51 | 5 | 4 / 46 | %8.7 | %3.4 – %20.3 | %6.0 | %5.7 | 0.0798 |
| İY/MS 2/0 | 5 | 17 | 85 | 6 | 4 / 79 | %5.1 | %2.0 – %12.3 | %6.0 | %5.7 | 0.0479 |
| İY/MS 2/0 | 10 | 17 | 170 | 17 | 9 / 153 | %5.9 | %3.1 – %10.8 | %5.9 | %5.7 | 0.0553 |
| İY/MS 2/2 | 1 | 17 | 17 | 2 | 9 / 15 | %60.0 | %35.7 – %80.2 | %62.4 | %19.6 | 0.2012 |
| İY/MS 2/2 | 3 | 17 | 51 | 4 | 27 / 47 | %57.4 | %43.3 – %70.5 | %54.3 | %19.6 | 0.2277 |
| İY/MS 2/2 | 5 | 17 | 85 | 5 | 40 / 80 | %50.0 | %39.3 – %60.7 | %49.0 | %19.6 | 0.2227 |
| İY/MS 2/2 | 10 | 17 | 170 | 13 | 64 / 157 | %40.8 | %33.4 – %48.6 | %41.1 | %19.6 | 0.2139 |

### 2026-12-29 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %74.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %73.6 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %70.5 | Tuttu |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %68.3 | Tutmadı |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.1 | Tuttu |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %63.9 | Tutmadı |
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
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %73.3 | Tutmadı |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %70.8 | Tuttu |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %70.7 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %65.7 | Tuttu |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %59.8 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %56.1 | Tutmadı |
| 7 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %52.8 | Tuttu |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %52.8 | Tuttu |
| 9 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %51.9 | Tutmadı |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %50.5 | Tuttu |

</details>

<details><summary>2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %71.0 | Tuttu |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.3 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %66.0 | Tuttu |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %65.5 | Tuttu |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %65.4 | Tuttu |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.6 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %61.9 | Tuttu |
| 8 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %60.1 | Tuttu |
| 9 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %60.0 | Tuttu |
| 10 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %59.9 | Tutmadı |

</details>

<details><summary>KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %69.0 | Tuttu |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %62.8 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.5 | Tuttu |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %62.5 | Tuttu |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %61.8 | Tuttu |
| 6 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %61.6 | Tutmadı |
| 7 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %60.9 | Tutmadı |
| 8 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %60.8 | Tuttu |
| 9 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %60.7 | Tutmadı |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %60.5 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %60.3 | Tuttu |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %54.0 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %52.2 | Tutmadı |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %51.5 | Tuttu |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %51.1 | Tuttu |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %51.0 | Tuttu |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %51.0 | Tuttu |
| 8 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %50.6 | Tuttu |
| 9 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %50.1 | Tutmadı |
| 10 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %50.0 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %51.8 | Tuttu |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.3 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %47.0 | Tutmadı |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %43.6 | Tutmadı |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %42.9 | Tutmadı |
| 7 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %41.4 | Tuttu |
| 8 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %40.3 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %39.4 | Tuttu |
| 10 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %38.6 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %11.5 | Tutmadı |
| 2 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %9.5 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %9.2 | Tutmadı |
| 4 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %9.1 | Tutmadı |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %9.0 | Tutmadı |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %9.0 | Tutmadı |
| 7 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %8.9 | Tutmadı |
| 8 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %8.7 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %8.7 | Tuttu |
| 10 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %8.6 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %48.1 | Tuttu |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.2 | Tutmadı |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %45.2 | Tuttu |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %39.8 | Tutmadı |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %37.0 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %36.8 | Tutmadı |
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
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %50.0 | Tutmadı |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %48.4 | Tuttu |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %47.2 | Tuttu |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %46.0 | Tutmadı |
| 9 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.2 | Tuttu |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %42.6 | Tuttu |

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
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %51.5 | Tutmadı |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %50.6 | Tuttu |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %50.2 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %47.0 | Tuttu |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %43.5 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %40.8 | Tuttu |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %39.3 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %38.5 | Tuttu |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %37.3 | Tuttu |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %37.1 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %49.7 | Tuttu |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %45.9 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %45.6 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %43.9 | Tutmadı |
| 5 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.7 | Tuttu |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %41.4 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %41.1 | Tutmadı |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.5 | Tutmadı |
| 9 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %40.4 | Tutmadı |
| 10 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %40.1 | Tutmadı |

</details>

<details><summary>İY KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %30.7 | Tuttu |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %25.6 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %24.7 | Tutmadı |
| 4 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %24.7 | Tutmadı |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %24.5 | Tutmadı |
| 6 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %24.3 | Tutmadı |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %24.1 | Tutmadı |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %24.0 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %23.9 | Tutmadı |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %23.6 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %12.4 | Tuttu |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %9.2 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %8.6 | Tutmadı |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.4 | Tutmadı |
| 5 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.3 | Tutmadı |
| 6 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %8.2 | Tutmadı |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %8.1 | Tutmadı |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %8.0 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %8.0 | Tutmadı |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %7.9 | Tutmadı |

</details>

<details><summary>5.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.9 | Tuttu |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %12.3 | Tutmadı |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %11.9 | Tuttu |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %11.9 | Tutmadı |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %10.1 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %9.9 | Tutmadı |
| 8 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.9 | Tutmadı |
| 9 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %8.9 | Tutmadı |
| 10 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.8 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %28.7 | Tutmadı |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %27.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %27.4 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %25.0 | Tutmadı |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %23.4 | Tutmadı |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %22.9 | Tutmadı |
| 7 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %22.8 | Tutmadı |
| 8 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %21.7 | Tuttu |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %20.4 | Tutmadı |
| 10 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %19.8 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.2 | Tutmadı |
| 2 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %13.6 | Tutmadı |
| 3 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %13.4 | Tutmadı |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %13.4 | Tutmadı |
| 5 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %13.4 | Tutmadı |
| 6 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %13.3 | Tutmadı |
| 7 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 9 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 10 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %13.1 | Tuttu |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %25.0 | Tuttu |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %24.5 | Tutmadı |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %22.8 | Tuttu |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %20.3 | Tutmadı |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %18.7 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.1 | Tutmadı |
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
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %44.9 | Tutmadı |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %44.7 | Tuttu |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %41.8 | Tutmadı |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.9 | Tuttu |
| 8 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %40.3 | Tutmadı |
| 9 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %36.0 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %35.8 | Tuttu |

</details>

<details><summary>İY/MS 1/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.3 | Tutmadı |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.2 | Tutmadı |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.2 | Tutmadı |
| 4 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %6.2 | Tutmadı |
| 5 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %6.1 | Tutmadı |
| 6 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %6.1 | Tutmadı |
| 7 | 202612291245-al-akhdoud-al-orubah | 29.12 08.00 | 15.45 | %6.1 | Tutmadı |
| 8 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %6.1 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %6.1 | Tutmadı |
| 10 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %6.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %4.1 | Tutmadı |
| 2 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %4.1 | Tutmadı |
| 3 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %3.9 | Tutmadı |
| 4 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 5 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 7 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %3.7 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %3.7 | Tutmadı |
| 9 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %3.6 | Tutmadı |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %3.5 | Tuttu |

</details>

<details><summary>İY/MS 0/1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %20.4 | Tutmadı |
| 2 | 202612291500-wadi-degla-sc-asyut-petroleum-sc | 29.12 10.34 | 18.00 | %20.3 | Tutmadı |
| 3 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %20.0 | Tutmadı |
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
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %22.3 | Tutmadı |
| 2 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %21.4 | Tutmadı |
| 3 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %21.0 | Tutmadı |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %20.1 | Tutmadı |
| 5 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %18.9 | Tutmadı |
| 6 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %18.8 | Tutmadı |
| 7 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %18.8 | Tutmadı |
| 8 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.4 | Tutmadı |
| 9 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %17.7 | Tutmadı |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %17.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %4.4 | Tutmadı |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %4.3 | Tutmadı |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %4.3 | Tutmadı |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %4.3 | Tutmadı |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %4.2 | Tutmadı |
| 6 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %4.2 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %4.0 | Tutmadı |
| 8 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 9 | 202612291945-wealdstone-fc-eastleigh-fc | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 10 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %3.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.0 | Tutmadı |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.0 | Tutmadı |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.0 | Tutmadı |
| 4 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %5.9 | Tutmadı |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %5.9 | Tutmadı |
| 6 | 202612291255-dubai-united-fc-khor-fakkan-club | 29.12 04.19 | 15.55 | %5.9 | Tutmadı |
| 7 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %5.9 | Tutmadı |
| 8 | 202612291245-al-akhdoud-al-orubah | 29.12 08.00 | 15.45 | %5.9 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %5.8 | Tutmadı |
| 10 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 67 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.4 | Tutmadı |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %45.8 | Tuttu |
| 3 | 202612291300-al-arabi-irbid-al-hussein-sc | 29.12 08.19 | 16.00 | %45.5 | Tuttu |
| 4 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %41.4 | Tuttu |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %37.2 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %34.0 | Tutmadı |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %31.4 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %31.4 | Tuttu |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %30.9 | Tuttu |
| 10 | 202612291225-al-bukayriyah-al-najma-club | 29.12 08.00 | 15.25 | %29.8 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-29

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 18 | 18 | 0 | 16 / 18 | %88.9 | %67.2 – %96.9 | %83.9 | %42.2 | 0.0757 |
| MS 1 | 3 | 18 | 54 | 1 | 46 / 53 | %86.8 | %75.2 – %93.5 | %79.7 | %42.2 | 0.1154 |
| MS 1 | 5 | 18 | 90 | 1 | 67 / 89 | %75.3 | %65.4 – %83.1 | %73.9 | %42.2 | 0.1523 |
| MS 1 | 10 | 16 | 160 | 4 | 110 / 156 | %70.5 | %62.9 – %77.1 | %68.5 | %42.4 | 0.1729 |
| MS X | 1 | 18 | 18 | 2 | 8 / 16 | %50.0 | %28.0 – %72.0 | %33.6 | %26.0 | 0.2828 |
| MS X | 3 | 18 | 54 | 5 | 22 / 49 | %44.9 | %31.9 – %58.7 | %31.7 | %26.0 | 0.2646 |
| MS X | 5 | 18 | 90 | 8 | 35 / 82 | %42.7 | %32.5 – %53.5 | %30.2 | %26.0 | 0.2578 |
| MS X | 10 | 16 | 160 | 9 | 57 / 151 | %37.7 | %30.4 – %45.7 | %29.1 | %25.8 | 0.2397 |
| MS 2 | 1 | 18 | 18 | 1 | 15 / 17 | %88.2 | %65.7 – %96.7 | %81.0 | %31.8 | 0.0941 |
| MS 2 | 3 | 18 | 54 | 2 | 39 / 52 | %75.0 | %61.8 – %84.8 | %73.0 | %31.8 | 0.1433 |
| MS 2 | 5 | 18 | 90 | 5 | 55 / 85 | %64.7 | %54.1 – %74.0 | %66.3 | %31.8 | 0.1660 |
| MS 2 | 10 | 16 | 160 | 6 | 84 / 154 | %54.5 | %46.7 – %62.2 | %59.9 | %31.8 | 0.2060 |
| 2.5 Üst | 1 | 18 | 18 | 0 | 14 / 18 | %77.8 | %54.8 – %91.0 | %76.9 | %54.5 | 0.1809 |
| 2.5 Üst | 3 | 18 | 54 | 2 | 37 / 52 | %71.2 | %57.7 – %81.7 | %72.1 | %54.5 | 0.2022 |
| 2.5 Üst | 5 | 17 | 85 | 2 | 55 / 83 | %66.3 | %55.6 – %75.5 | %70.1 | %54.5 | 0.2145 |
| 2.5 Üst | 10 | 15 | 150 | 5 | 95 / 145 | %65.5 | %57.5 – %72.8 | %68.0 | %54.3 | 0.2212 |
| KG Var | 1 | 18 | 18 | 2 | 8 / 16 | %50.0 | %28.0 – %72.0 | %66.7 | %53.4 | 0.2755 |
| KG Var | 3 | 18 | 54 | 5 | 29 / 49 | %59.2 | %45.2 – %71.8 | %64.3 | %53.4 | 0.2366 |
| KG Var | 5 | 17 | 85 | 4 | 43 / 81 | %53.1 | %42.3 – %63.6 | %63.1 | %53.5 | 0.2559 |
| KG Var | 10 | 15 | 150 | 7 | 89 / 143 | %62.2 | %54.1 – %69.8 | %61.9 | %53.4 | 0.2389 |
| 2.5 Üst & KG Var | 1 | 18 | 18 | 2 | 9 / 16 | %56.2 | %33.2 – %76.9 | %57.7 | %40.2 | 0.2467 |
| 2.5 Üst & KG Var | 3 | 18 | 54 | 4 | 25 / 50 | %50.0 | %36.6 – %63.4 | %55.0 | %40.2 | 0.2547 |
| 2.5 Üst & KG Var | 5 | 17 | 85 | 4 | 37 / 81 | %45.7 | %35.3 – %56.5 | %53.7 | %40.1 | 0.2532 |
| 2.5 Üst & KG Var | 10 | 15 | 150 | 6 | 72 / 144 | %50.0 | %41.9 – %58.1 | %52.5 | %40.0 | 0.2546 |
| MS 1 & 2.5 Üst | 1 | 18 | 18 | 0 | 12 / 18 | %66.7 | %43.7 – %83.7 | %61.3 | %24.8 | 0.2189 |
| MS 1 & 2.5 Üst | 3 | 18 | 54 | 1 | 27 / 53 | %50.9 | %37.9 – %63.9 | %54.0 | %24.8 | 0.2191 |
| MS 1 & 2.5 Üst | 5 | 17 | 85 | 1 | 39 / 84 | %46.4 | %36.2 – %57.0 | %50.5 | %24.9 | 0.2172 |
| MS 1 & 2.5 Üst | 10 | 15 | 150 | 5 | 62 / 145 | %42.8 | %35.0 – %50.9 | %46.1 | %24.9 | 0.2164 |
| MS X & 2.5 Üst | 1 | 18 | 18 | 2 | 4 / 16 | %25.0 | %10.2 – %49.5 | %10.3 | %7.9 | 0.2071 |
| MS X & 2.5 Üst | 3 | 18 | 54 | 5 | 6 / 49 | %12.2 | %5.7 – %24.2 | %9.5 | %7.9 | 0.1066 |
| MS X & 2.5 Üst | 5 | 17 | 85 | 4 | 11 / 81 | %13.6 | %7.8 – %22.7 | %9.1 | %8.0 | 0.1178 |
| MS X & 2.5 Üst | 10 | 15 | 150 | 8 | 16 / 142 | %11.3 | %7.1 – %17.5 | %8.6 | %7.9 | 0.0989 |
| MS 2 & 2.5 Üst | 1 | 18 | 18 | 0 | 14 / 18 | %77.8 | %54.8 – %91.0 | %57.2 | %21.7 | 0.2038 |
| MS 2 & 2.5 Üst | 3 | 18 | 54 | 1 | 29 / 53 | %54.7 | %41.5 – %67.3 | %48.1 | %21.7 | 0.1982 |
| MS 2 & 2.5 Üst | 5 | 17 | 85 | 1 | 42 / 84 | %50.0 | %39.5 – %60.5 | %43.5 | %21.6 | 0.2028 |
| MS 2 & 2.5 Üst | 10 | 15 | 150 | 5 | 60 / 145 | %41.4 | %33.7 – %49.5 | %37.9 | %21.5 | 0.1996 |
| İY 1 | 1 | 18 | 18 | 0 | 13 / 18 | %72.2 | %49.1 – %87.5 | %65.7 | %36.4 | 0.1787 |
| İY 1 | 3 | 18 | 54 | 1 | 35 / 53 | %66.0 | %52.6 – %77.3 | %60.9 | %36.4 | 0.2235 |
| İY 1 | 5 | 18 | 90 | 1 | 54 / 89 | %60.7 | %50.3 – %70.2 | %56.1 | %36.4 | 0.2272 |
| İY 1 | 10 | 16 | 160 | 4 | 87 / 156 | %55.8 | %47.9 – %63.3 | %51.8 | %36.5 | 0.2270 |
| İY X | 1 | 18 | 18 | 2 | 9 / 16 | %56.2 | %33.2 – %76.9 | %49.3 | %36.3 | 0.2365 |
| İY X | 3 | 18 | 54 | 5 | 31 / 49 | %63.3 | %49.3 – %75.3 | %47.5 | %36.3 | 0.2476 |
| İY X | 5 | 18 | 90 | 11 | 43 / 79 | %54.4 | %43.5 – %65.0 | %46.0 | %36.3 | 0.2476 |
| İY X | 10 | 16 | 160 | 14 | 68 / 146 | %46.6 | %38.7 – %54.7 | %44.4 | %35.9 | 0.2381 |
| İY 2 | 1 | 18 | 18 | 1 | 14 / 17 | %82.4 | %59.0 – %93.8 | %62.4 | %27.3 | 0.1449 |
| İY 2 | 3 | 18 | 54 | 2 | 33 / 52 | %63.5 | %49.9 – %75.2 | %54.6 | %27.3 | 0.1931 |
| İY 2 | 5 | 18 | 90 | 6 | 44 / 84 | %52.4 | %41.8 – %62.7 | %49.3 | %27.3 | 0.1977 |
| İY 2 | 10 | 16 | 160 | 8 | 72 / 152 | %47.4 | %39.6 – %55.3 | %44.5 | %27.5 | 0.2171 |
| İY 1.5 Üst | 1 | 18 | 18 | 0 | 10 / 18 | %55.6 | %33.7 – %75.4 | %54.5 | %34.9 | 0.2509 |
| İY 1.5 Üst | 3 | 18 | 54 | 1 | 26 / 53 | %49.1 | %36.1 – %62.1 | %50.2 | %34.9 | 0.2381 |
| İY 1.5 Üst | 5 | 17 | 85 | 2 | 39 / 83 | %47.0 | %36.6 – %57.6 | %48.5 | %35.0 | 0.2502 |
| İY 1.5 Üst | 10 | 15 | 150 | 6 | 57 / 144 | %39.6 | %32.0 – %47.7 | %46.7 | %34.6 | 0.2366 |
| İY KG Var | 1 | 18 | 18 | 2 | 3 / 16 | %18.8 | %6.6 – %43.0 | %28.7 | %17.5 | 0.1575 |
| İY KG Var | 3 | 18 | 54 | 5 | 15 / 49 | %30.6 | %19.5 – %44.5 | %27.2 | %17.5 | 0.2219 |
| İY KG Var | 5 | 17 | 85 | 5 | 19 / 80 | %23.8 | %15.8 – %34.1 | %26.5 | %17.6 | 0.1826 |
| İY KG Var | 10 | 15 | 150 | 7 | 31 / 143 | %21.7 | %15.7 – %29.1 | %25.6 | %17.2 | 0.1694 |
| İki Yarıda KG Var | 1 | 18 | 18 | 2 | 2 / 16 | %12.5 | %3.5 – %36.0 | %11.4 | %5.6 | 0.1046 |
| İki Yarıda KG Var | 3 | 18 | 54 | 5 | 7 / 49 | %14.3 | %7.1 – %26.7 | %10.2 | %5.6 | 0.1248 |
| İki Yarıda KG Var | 5 | 17 | 85 | 5 | 8 / 80 | %10.0 | %5.2 – %18.5 | %9.7 | %5.6 | 0.0901 |
| İki Yarıda KG Var | 10 | 15 | 150 | 7 | 11 / 143 | %7.7 | %4.3 – %13.2 | %9.1 | %5.7 | 0.0717 |
| 5.5 Üst | 1 | 18 | 18 | 0 | 6 / 18 | %33.3 | %16.3 – %56.3 | %22.3 | %9.0 | 0.2389 |
| 5.5 Üst | 3 | 18 | 54 | 2 | 11 / 52 | %21.2 | %12.2 – %34.0 | %18.2 | %9.0 | 0.1569 |
| 5.5 Üst | 5 | 17 | 85 | 2 | 16 / 83 | %19.3 | %12.2 – %29.0 | %16.5 | %9.0 | 0.1479 |
| 5.5 Üst | 10 | 15 | 150 | 5 | 26 / 145 | %17.9 | %12.5 – %25.0 | %14.7 | %9.2 | 0.1460 |
| İY 1 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 4 / 10 | %40.0 | %16.8 – %68.7 | %31.3 | %11.6 | 0.2161 |
| İY 1 & İY 1.5 Üst | 3 | 10 | 30 | 1 | 6 / 29 | %20.7 | %9.8 – %38.4 | %25.7 | %11.6 | 0.1532 |
| İY 1 & İY 1.5 Üst | 5 | 9 | 45 | 2 | 7 / 43 | %16.3 | %8.1 – %30.0 | %23.6 | %11.8 | 0.1267 |
| İY 1 & İY 1.5 Üst | 10 | 7 | 70 | 5 | 11 / 65 | %16.9 | %9.7 – %27.8 | %21.2 | %10.8 | 0.1364 |
| İY X & İY 1.5 Üst | 1 | 10 | 10 | 0 | 0 / 10 | %0.0 | %0.0 – %27.8 | %13.8 | %9.5 | 0.0193 |
| İY X & İY 1.5 Üst | 3 | 10 | 30 | 3 | 2 / 27 | %7.4 | %2.1 – %23.4 | %13.1 | %9.5 | 0.0745 |
| İY X & İY 1.5 Üst | 5 | 9 | 45 | 3 | 2 / 42 | %4.8 | %1.3 – %15.8 | %12.8 | %9.6 | 0.0533 |
| İY X & İY 1.5 Üst | 10 | 7 | 70 | 4 | 6 / 66 | %9.1 | %4.2 – %18.4 | %12.6 | %9.1 | 0.0852 |
| İY 2 & İY 1.5 Üst | 1 | 10 | 10 | 0 | 5 / 10 | %50.0 | %23.7 – %76.3 | %26.8 | %13.2 | 0.2611 |
| İY 2 & İY 1.5 Üst | 3 | 10 | 30 | 1 | 9 / 29 | %31.0 | %17.3 – %49.2 | %20.6 | %13.2 | 0.1921 |
| İY 2 & İY 1.5 Üst | 5 | 9 | 45 | 0 | 12 / 45 | %26.7 | %16.0 – %41.0 | %18.1 | %13.4 | 0.1739 |
| İY 2 & İY 1.5 Üst | 10 | 7 | 70 | 5 | 16 / 65 | %24.6 | %15.8 – %36.3 | %15.9 | %13.6 | 0.1718 |
| İY/MS 1/1 | 1 | 18 | 18 | 0 | 13 / 18 | %72.2 | %49.1 – %87.5 | %62.7 | %27.0 | 0.1810 |
| İY/MS 1/1 | 3 | 18 | 54 | 1 | 34 / 53 | %64.2 | %50.7 – %75.7 | %57.4 | %27.0 | 0.2339 |
| İY/MS 1/1 | 5 | 18 | 90 | 1 | 51 / 89 | %57.3 | %46.9 – %67.1 | %51.8 | %27.0 | 0.2313 |
| İY/MS 1/1 | 10 | 16 | 160 | 3 | 76 / 157 | %48.4 | %40.7 – %56.2 | %46.5 | %26.9 | 0.2243 |
| İY/MS 1/0 | 1 | 18 | 18 | 1 | 2 / 17 | %11.8 | %3.3 – %34.3 | %6.3 | %6.0 | 0.1067 |
| İY/MS 1/0 | 3 | 18 | 54 | 6 | 3 / 48 | %6.2 | %2.1 – %16.8 | %6.2 | %6.0 | 0.0585 |
| İY/MS 1/0 | 5 | 18 | 90 | 7 | 6 / 83 | %7.2 | %3.4 – %14.9 | %6.0 | %6.0 | 0.0672 |
| İY/MS 1/0 | 10 | 16 | 160 | 13 | 10 / 147 | %6.8 | %3.7 – %12.1 | %6.0 | %6.1 | 0.0635 |
| İY/MS 1/2 | 1 | 18 | 18 | 3 | 2 / 15 | %13.3 | %3.7 – %37.9 | %4.5 | %3.4 | 0.1224 |
| İY/MS 1/2 | 3 | 18 | 54 | 6 | 2 / 48 | %4.2 | %1.2 – %14.0 | %4.1 | %3.4 | 0.0394 |
| İY/MS 1/2 | 5 | 18 | 90 | 7 | 3 / 83 | %3.6 | %1.2 – %10.1 | %3.9 | %3.4 | 0.0344 |
| İY/MS 1/2 | 10 | 16 | 160 | 9 | 4 / 151 | %2.6 | %1.0 – %6.6 | %3.8 | %3.5 | 0.0256 |
| İY/MS 0/1 | 1 | 18 | 18 | 1 | 4 / 17 | %23.5 | %9.6 – %47.3 | %21.1 | %12.7 | 0.1799 |
| İY/MS 0/1 | 3 | 18 | 54 | 3 | 13 / 51 | %25.5 | %15.5 – %38.9 | %20.3 | %12.7 | 0.1923 |
| İY/MS 0/1 | 5 | 18 | 90 | 5 | 17 / 85 | %20.0 | %12.9 – %29.7 | %19.5 | %12.7 | 0.1580 |
| İY/MS 0/1 | 10 | 16 | 160 | 7 | 30 / 153 | %19.6 | %14.1 – %26.6 | %18.7 | %12.9 | 0.1563 |
| İY/MS 0/0 | 1 | 18 | 18 | 1 | 5 / 17 | %29.4 | %13.3 – %53.1 | %22.5 | %13.9 | 0.2081 |
| İY/MS 0/0 | 3 | 18 | 54 | 4 | 16 / 50 | %32.0 | %20.8 – %45.8 | %20.7 | %13.9 | 0.2273 |
| İY/MS 0/0 | 5 | 18 | 90 | 9 | 22 / 81 | %27.2 | %18.7 – %37.7 | %19.4 | %13.9 | 0.2014 |
| İY/MS 0/0 | 10 | 16 | 160 | 14 | 27 / 146 | %18.5 | %13.0 – %25.6 | %18.0 | %13.5 | 0.1456 |
| İY/MS 0/2 | 1 | 18 | 18 | 0 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.7 | %9.6 | 0.1451 |
| İY/MS 0/2 | 3 | 18 | 54 | 2 | 11 / 52 | %21.2 | %12.2 – %34.0 | %20.1 | %9.6 | 0.1686 |
| İY/MS 0/2 | 5 | 18 | 90 | 5 | 16 / 85 | %18.8 | %11.9 – %28.4 | %19.0 | %9.6 | 0.1536 |
| İY/MS 0/2 | 10 | 16 | 160 | 11 | 21 / 149 | %14.1 | %9.4 – %20.6 | %18.0 | %9.4 | 0.1209 |
| İY/MS 2/1 | 1 | 18 | 18 | 0 | 0 / 18 | %0.0 | %0.0 – %17.6 | %4.4 | %2.7 | 0.0020 |
| İY/MS 2/1 | 3 | 18 | 54 | 1 | 1 / 53 | %1.9 | %0.3 – %9.9 | %4.2 | %2.7 | 0.0192 |
| İY/MS 2/1 | 5 | 18 | 90 | 3 | 3 / 87 | %3.4 | %1.2 – %9.7 | %4.0 | %2.7 | 0.0334 |
| İY/MS 2/1 | 10 | 16 | 160 | 7 | 4 / 153 | %2.6 | %1.0 – %6.5 | %3.9 | %2.7 | 0.0256 |
| İY/MS 2/0 | 1 | 18 | 18 | 1 | 1 / 17 | %5.9 | %1.0 – %27.0 | %6.0 | %5.8 | 0.0551 |
| İY/MS 2/0 | 3 | 18 | 54 | 5 | 3 / 49 | %6.1 | %2.1 – %16.5 | %5.9 | %5.8 | 0.0573 |
| İY/MS 2/0 | 5 | 18 | 90 | 7 | 6 / 83 | %7.2 | %3.4 – %14.9 | %5.8 | %5.8 | 0.0669 |
| İY/MS 2/0 | 10 | 16 | 160 | 13 | 10 / 147 | %6.8 | %3.7 – %12.1 | %5.8 | %5.9 | 0.0635 |
| İY/MS 2/2 | 1 | 18 | 18 | 1 | 13 / 17 | %76.5 | %52.7 – %90.4 | %59.0 | %18.7 | 0.1624 |
| İY/MS 2/2 | 3 | 18 | 54 | 2 | 30 / 52 | %57.7 | %44.2 – %70.1 | %50.3 | %18.7 | 0.2032 |
| İY/MS 2/2 | 5 | 18 | 90 | 6 | 37 / 84 | %44.0 | %33.9 – %54.7 | %44.3 | %18.7 | 0.1882 |
| İY/MS 2/2 | 10 | 16 | 160 | 9 | 58 / 151 | %38.4 | %31.0 – %46.4 | %38.6 | %18.9 | 0.2011 |

### 2026-12-29 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %74.5 | Tuttu |
| 2 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %73.6 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %70.5 | Tuttu |
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %68.3 | Tutmadı |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.1 | Tuttu |
| 6 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %65.8 | Tutmadı |
| 7 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %63.9 | Tutmadı |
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
| 8 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %28.8 | Tutmadı |
| 9 | 202612291945-wigan-notts-county | 29.12 11.05 | 22.45 | %28.6 | Tuttu |
| 10 | 202612291945-derby-sheff-utd | 29.12 11.05 | 22.45 | %28.6 | Tuttu |

</details>

<details><summary>MS 2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %73.3 | Tutmadı |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %70.8 | Tuttu |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %65.7 | Tuttu |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %60.3 | Tutmadı |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %59.8 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %56.1 | Tutmadı |
| 7 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %52.8 | Tuttu |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %52.8 | Tuttu |
| 9 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %51.9 | Tutmadı |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %49.2 | Tutmadı |

</details>

<details><summary>2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %71.0 | Tuttu |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %67.3 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %66.0 | Tuttu |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %65.5 | Tuttu |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %65.4 | Tuttu |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.6 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %61.9 | Tuttu |
| 8 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %61.2 | Tuttu |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %60.9 | Tutmadı |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %60.2 | Tuttu |

</details>

<details><summary>KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %69.0 | Tuttu |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %63.6 | Tutmadı |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %62.8 | Tutmadı |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %62.5 | Tuttu |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %62.5 | Tuttu |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %61.8 | Tuttu |
| 7 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %60.9 | Tutmadı |
| 8 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %60.8 | Tuttu |
| 9 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %60.7 | Tutmadı |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %60.5 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %60.3 | Tuttu |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %54.0 | Tutmadı |
| 3 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %52.5 | Tutmadı |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %52.2 | Tutmadı |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %51.5 | Tuttu |
| 6 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %51.1 | Tuttu |
| 7 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %51.0 | Tuttu |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %51.0 | Tuttu |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %50.6 | Tuttu |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %50.1 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %51.8 | Tuttu |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %50.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %50.3 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %47.0 | Tutmadı |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %43.6 | Tutmadı |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %42.9 | Tutmadı |
| 7 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %41.4 | Tuttu |
| 8 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %40.3 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %39.4 | Tuttu |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %39.0 | Tuttu |

</details>

<details><summary>MS X &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %11.5 | Tutmadı |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.9 | Tutmadı |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %9.5 | Tutmadı |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %9.2 | Tutmadı |
| 5 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %9.0 | Tutmadı |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %9.0 | Tutmadı |
| 7 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %8.9 | Tutmadı |
| 8 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %8.7 | Tutmadı |
| 9 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %8.7 | Tuttu |
| 10 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %8.6 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %48.1 | Tuttu |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.2 | Tutmadı |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %45.2 | Tuttu |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %42.2 | Tutmadı |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %39.8 | Tutmadı |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %37.0 | Tutmadı |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %36.8 | Tutmadı |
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
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %50.0 | Tutmadı |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %48.4 | Tuttu |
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
| 10 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %43.5 | Tuttu |

</details>

<details><summary>İY 2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %51.5 | Tutmadı |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %50.6 | Tuttu |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %47.0 | Tuttu |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %44.4 | Tutmadı |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %43.5 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %40.8 | Tuttu |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %39.3 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %38.5 | Tuttu |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %37.3 | Tuttu |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %37.1 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %49.7 | Tuttu |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %45.9 | Tuttu |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %45.6 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %43.9 | Tutmadı |
| 5 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %43.7 | Tuttu |
| 6 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %41.6 | Tutmadı |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %41.4 | Tutmadı |
| 8 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %41.1 | Tutmadı |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %40.6 | Tutmadı |
| 10 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.5 | Tutmadı |

</details>

<details><summary>İY KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %30.7 | Tuttu |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %25.9 | Tutmadı |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %25.6 | Tutmadı |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %24.7 | Tutmadı |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %24.7 | Tutmadı |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %24.5 | Tutmadı |
| 7 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %24.3 | Tutmadı |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %24.1 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %23.9 | Tutmadı |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %23.6 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %12.4 | Tuttu |
| 2 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %9.2 | Tutmadı |
| 3 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.0 | Tutmadı |
| 4 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %8.6 | Tutmadı |
| 5 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %8.4 | Tutmadı |
| 6 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %8.3 | Tutmadı |
| 7 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %8.2 | Tutmadı |
| 8 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %8.1 | Tutmadı |
| 9 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %8.0 | Tutmadı |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %7.9 | Tutmadı |

</details>

<details><summary>5.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.9 | Tuttu |
| 2 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 3 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %12.3 | Tutmadı |
| 4 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %11.9 | Tuttu |
| 5 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %11.9 | Tutmadı |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %10.1 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %9.9 | Tutmadı |
| 8 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %9.6 | Tutmadı |
| 9 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %9.1 | Tutmadı |
| 10 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %9.1 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %28.7 | Tutmadı |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %27.7 | Tutmadı |
| 3 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %27.4 | Tuttu |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %25.0 | Tutmadı |
| 5 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %23.4 | Tutmadı |
| 6 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %22.9 | Tutmadı |
| 7 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %22.8 | Tutmadı |
| 8 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %21.7 | Tuttu |
| 9 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %20.4 | Tuttu |
| 10 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %20.4 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %15.2 | Tutmadı |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %14.1 | Tutmadı |
| 3 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %13.6 | Tutmadı |
| 4 | 202612291945-cliftonville-fc-dungannon-swifts | 29.12 11.05 | 22.45 | %13.4 | Tutmadı |
| 5 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %13.4 | Tutmadı |
| 6 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %13.3 | Tutmadı |
| 7 | 202612291945-limavady-united-fc-crusaders-fc | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 8 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 9 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %13.1 | Tutmadı |
| 10 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %13.1 | Tuttu |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 60 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %25.0 | Tuttu |
| 2 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %24.5 | Tutmadı |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %22.8 | Tuttu |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %21.6 | Tutmadı |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %20.3 | Tutmadı |
| 6 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %18.7 | Tutmadı |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.1 | Tutmadı |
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
| 4 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %44.9 | Tutmadı |
| 5 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %44.7 | Tuttu |
| 6 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %41.8 | Tutmadı |
| 7 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %40.9 | Tuttu |
| 8 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %40.8 | Tutmadı |
| 9 | 202612291800-beitar-jerusalem-bnei-sakhnin | 29.12 10.34 | 21.00 | %40.3 | Tutmadı |
| 10 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %35.8 | Tuttu |

</details>

<details><summary>İY/MS 1/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.3 | Tutmadı |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %6.2 | Tutmadı |
| 3 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.2 | Tutmadı |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.2 | Tutmadı |
| 5 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %6.2 | Tutmadı |
| 6 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %6.1 | Tutmadı |
| 7 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %6.1 | Tutmadı |
| 8 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %6.1 | Tutmadı |
| 9 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %6.0 | Tutmadı |
| 10 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %6.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %4.1 | Tutmadı |
| 2 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %4.1 | Tutmadı |
| 3 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %4.1 | Tutmadı |
| 4 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %3.9 | Tutmadı |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 6 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 7 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %3.7 | Tutmadı |
| 9 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %3.6 | Tutmadı |
| 10 | 202612291945-gillingham-barnet | 29.12 11.05 | 22.45 | %3.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291900-mc-alger-js-saoura | 29.12 13.05 | 22.00 | %22.7 | Tutmadı |
| 2 | 202612291525-al-wehda-mecca-jeddah-club | 29.12 10.34 | 18.25 | %20.4 | Tutmadı |
| 3 | 202612291945-west-brom-preston | 29.12 11.05 | 22.45 | %20.0 | Tutmadı |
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
| 9 | 202612291945-millwall-portsmouth | 29.12 11.05 | 22.45 | %17.5 | Tutmadı |
| 10 | 202612291945-bristol-city-stoke | 29.12 11.05 | 22.45 | %17.3 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %22.3 | Tutmadı |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %21.0 | Tutmadı |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %20.1 | Tutmadı |
| 4 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %18.9 | Tutmadı |
| 5 | 202612291645-cr-temouchent-usm-alger | 29.12 10.34 | 19.45 | %18.8 | Tutmadı |
| 6 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %18.8 | Tutmadı |
| 7 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %18.4 | Tutmadı |
| 8 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %18.4 | Tutmadı |
| 9 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %17.7 | Tutmadı |
| 10 | 202612291945-blackpool-bradford | 29.12 11.05 | 22.45 | %17.0 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-south-shields-darlington | 29.12 11.05 | 22.45 | %4.4 | Tutmadı |
| 2 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %4.3 | Tutmadı |
| 3 | 202612291900-forest-green-rovers-fc-solihull-moors-fc | 29.12 10.34 | 22.00 | %4.3 | Tutmadı |
| 4 | 202612292000-reading-peterborough | 29.12 11.05 | 23.00 | %4.3 | Tutmadı |
| 5 | 202612291545-al-ain-ajman | 29.12 10.34 | 18.45 | %4.2 | Tutmadı |
| 6 | 202612291945-middlesbrough-bolton | 29.12 11.05 | 22.45 | %4.2 | Tutmadı |
| 7 | 202612291945-barnsley-burton-albion | 29.12 11.05 | 22.45 | %4.0 | Tutmadı |
| 8 | 202612292045-benfica-sporting | 29.12 13.05 | 23.45 | %3.8 | Tutmadı |
| 9 | 202612291945-norwich-charlton | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |
| 10 | 202612291945-wealdstone-fc-eastleigh-fc | 29.12 11.05 | 22.45 | %3.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291930-tottenham-brighton | 29.12 10.34 | 22.30 | %6.0 | Tutmadı |
| 2 | 202612292015-southampton-west-ham | 29.12 13.05 | 23.15 | %6.0 | Tutmadı |
| 3 | 202612292000-birmingham-cardiff | 29.12 11.05 | 23.00 | %6.0 | Tutmadı |
| 4 | 202612291945-walsall-chesterfield | 29.12 11.05 | 22.45 | %6.0 | Tutmadı |
| 5 | 202612291730-ironi-tiberias-maccabi-petah-tikva | 29.12 10.34 | 20.30 | %5.9 | Tutmadı |
| 6 | 202612291945-plymouth-mk-dons | 29.12 11.05 | 22.45 | %5.9 | Tutmadı |
| 7 | 202612291945-burnley-lincoln-city | 29.12 11.05 | 22.45 | %5.9 | Tutmadı |
| 8 | 202612291945-swansea-qpr | 29.12 11.05 | 22.45 | %5.8 | Tutmadı |
| 9 | 202612291945-crewe-tranmere | 29.12 11.05 | 22.45 | %5.8 | Tutmadı |
| 10 | 202612291945-sheff-wed-mansfield | 29.12 11.05 | 22.45 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 62 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612291945-portadown-fc-larne-fc | 29.12 11.05 | 22.45 | %47.4 | Tutmadı |
| 2 | 202612291745-hapoel-petah-tikva-maccabi-haifa | 29.12 10.34 | 20.45 | %45.8 | Tuttu |
| 3 | 202612291945-afc-wimbledon-luton | 29.12 11.05 | 22.45 | %41.4 | Tuttu |
| 4 | 202612292015-everton-man-city | 29.12 13.05 | 23.15 | %37.8 | Tutmadı |
| 5 | 202612291945-watford-wolverhampton | 29.12 11.05 | 22.45 | %37.2 | Tutmadı |
| 6 | 202612291945-bromley-oxford-utd | 29.12 11.05 | 22.45 | %34.0 | Tutmadı |
| 7 | 202612291945-leyton-orient-leicester | 29.12 11.05 | 22.45 | %31.4 | Tutmadı |
| 8 | 202612291945-boston-united-fc-harrogate-town-afc | 29.12 11.05 | 22.45 | %31.4 | Tuttu |
| 9 | 202612291930-hull-leeds | 29.12 10.34 | 22.30 | %30.9 | Tuttu |
| 10 | 202612291945-rochdale-salford-city | 29.12 11.05 | 22.45 | %29.3 | Tutmadı |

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
| 18 | 2.5 Üst | 1 | 7 | 3/7 · 3/7 | 0.2774 · 0.2815 |
| 18 | 2.5 Üst | 3 | 18 | 9/18 · 9/18 | 0.2372 · 0.2383 |
| 18 | 2.5 Üst | 5 | 15 | 9/15 · 9/15 | 0.2358 · 0.2385 |
| 18 | 2.5 Üst | 10 | 10 | 8/10 · 8/10 | 0.1814 · 0.1811 |
| 18 | 2.5 Üst & KG Var | 1 | 7 | 1/7 · 1/7 | 0.2240 · 0.2282 |
| 18 | 2.5 Üst & KG Var | 3 | 18 | 5/18 · 5/18 | 0.2385 · 0.2400 |
| 18 | 2.5 Üst & KG Var | 5 | 15 | 5/15 · 5/15 | 0.2436 · 0.2465 |
| 18 | 2.5 Üst & KG Var | 10 | 10 | 6/10 · 5/10 | 0.2495 · 0.2444 |
| 18 | KG Var | 1 | 7 | 3/7 · 2/7 | 0.2479 · 0.2920 |
| 18 | KG Var | 3 | 18 | 8/18 · 9/18 | 0.2827 · 0.2696 |
| 18 | KG Var | 5 | 15 | 7/15 · 7/15 | 0.2629 · 0.2669 |
| 18 | KG Var | 10 | 10 | 7/10 · 7/10 | 0.2179 · 0.2170 |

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
| 18 | 2.5 Üst | 61.68% | 3 | 1 | 9/15 | 9 | 6/9 |
| 18 | 2.5 Üst & KG Var | 48.43% | 3 | 0 | 5/15 | 9 | 3/9 |
| 18 | KG Var | 59.40% | 3 | 0 | 7/15 | 9 | 5/9 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 3/4 | 14 | 0 | 9 / 9 | 0 / 0 |
| 12 | İlk 3 | 6/6 | 18 | 0 | 9 / 9 | 0 / 0 |
| 12 | İlk 5 | 3/4 | 15 | 0 | 9 / 9 | 0 / 0 |
| 18 | Eleme | 3/3 | 9 | 1 | 3 / 3 | 1 / 1 |
| 18 | İlk 3 | 6/6 | 18 | 1 | 5 / 5 | 0 / 0 |
| 18 | İlk 5 | 3/3 | 15 | 2 | 5 / 5 | 1 / 1 |
