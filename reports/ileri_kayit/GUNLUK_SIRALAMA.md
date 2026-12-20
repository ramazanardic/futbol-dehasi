# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-20

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 8 | 8 | 3 | 4 / 5 | %80.0 | %37.6 – %96.4 | %91.3 | %42.9 | 0.1679 |
| MS 1 | 3 | 8 | 24 | 6 | 15 / 18 | %83.3 | %60.8 – %94.2 | %86.8 | %42.9 | 0.1300 |
| MS 1 | 5 | 8 | 40 | 9 | 26 / 31 | %83.9 | %67.4 – %92.9 | %83.9 | %42.9 | 0.1251 |
| MS 1 | 10 | 8 | 80 | 21 | 45 / 59 | %76.3 | %64.0 – %85.3 | %78.1 | %42.9 | 0.1630 |
| MS X | 1 | 8 | 8 | 4 | 3 / 4 | %75.0 | %30.1 – %95.4 | %34.5 | %25.2 | 0.3647 |
| MS X | 3 | 8 | 24 | 9 | 8 / 15 | %53.3 | %30.1 – %75.2 | %33.1 | %25.2 | 0.2953 |
| MS X | 5 | 8 | 40 | 15 | 10 / 25 | %40.0 | %23.4 – %59.3 | %32.9 | %25.2 | 0.2465 |
| MS X | 10 | 8 | 80 | 25 | 21 / 55 | %38.2 | %26.5 – %51.4 | %31.3 | %25.2 | 0.2437 |
| MS 2 | 1 | 8 | 8 | 1 | 7 / 7 | %100.0 | %64.6 – %100.0 | %89.8 | %31.9 | 0.0135 |
| MS 2 | 3 | 8 | 24 | 4 | 17 / 20 | %85.0 | %64.0 – %94.8 | %84.4 | %31.9 | 0.1183 |
| MS 2 | 5 | 8 | 40 | 6 | 28 / 34 | %82.4 | %66.5 – %91.7 | %79.8 | %31.9 | 0.1324 |
| MS 2 | 10 | 8 | 80 | 15 | 47 / 65 | %72.3 | %60.4 – %81.7 | %70.6 | %31.9 | 0.1761 |
| 2.5 Üst | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %82.1 | %55.7 | 0.2318 |
| 2.5 Üst | 3 | 8 | 24 | 3 | 16 / 21 | %76.2 | %54.9 – %89.4 | %78.3 | %55.7 | 0.1744 |
| 2.5 Üst | 5 | 8 | 40 | 6 | 25 / 34 | %73.5 | %56.9 – %85.4 | %76.6 | %55.7 | 0.1934 |
| 2.5 Üst | 10 | 8 | 80 | 13 | 48 / 67 | %71.6 | %59.9 – %81.0 | %72.7 | %55.7 | 0.1960 |
| KG Var | 1 | 8 | 8 | 1 | 5 / 7 | %71.4 | %35.9 – %91.8 | %68.6 | %57.6 | 0.2109 |
| KG Var | 3 | 8 | 24 | 2 | 13 / 22 | %59.1 | %38.7 – %76.7 | %67.5 | %57.6 | 0.2502 |
| KG Var | 5 | 8 | 40 | 3 | 23 / 37 | %62.2 | %46.1 – %75.9 | %66.7 | %57.6 | 0.2436 |
| KG Var | 10 | 8 | 80 | 14 | 41 / 66 | %62.1 | %50.1 – %72.9 | %64.4 | %57.6 | 0.2358 |
| 2.5 Üst & KG Var | 1 | 8 | 8 | 0 | 6 / 8 | %75.0 | %40.9 – %92.9 | %60.2 | %44.7 | 0.2319 |
| 2.5 Üst & KG Var | 3 | 8 | 24 | 2 | 13 / 22 | %59.1 | %38.7 – %76.7 | %59.1 | %44.7 | 0.2576 |
| 2.5 Üst & KG Var | 5 | 8 | 40 | 4 | 21 / 36 | %58.3 | %42.2 – %72.9 | %58.3 | %44.7 | 0.2405 |
| 2.5 Üst & KG Var | 10 | 8 | 80 | 13 | 36 / 67 | %53.7 | %41.9 – %65.1 | %55.5 | %44.7 | 0.2513 |
| MS 1 & 2.5 Üst | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %73.7 | %27.2 | 0.2009 |
| MS 1 & 2.5 Üst | 3 | 8 | 24 | 4 | 12 / 20 | %60.0 | %38.7 – %78.1 | %66.1 | %27.2 | 0.2363 |
| MS 1 & 2.5 Üst | 5 | 8 | 40 | 6 | 20 / 34 | %58.8 | %42.2 – %73.6 | %62.5 | %27.2 | 0.2356 |
| MS 1 & 2.5 Üst | 10 | 8 | 80 | 15 | 32 / 65 | %49.2 | %37.5 – %61.1 | %55.3 | %27.2 | 0.2361 |
| MS X & 2.5 Üst | 1 | 8 | 8 | 1 | 1 / 7 | %14.3 | %2.6 – %51.3 | %10.6 | %7.7 | 0.1215 |
| MS X & 2.5 Üst | 3 | 8 | 24 | 2 | 1 / 22 | %4.5 | %0.8 – %21.8 | %10.2 | %7.7 | 0.0456 |
| MS X & 2.5 Üst | 5 | 8 | 40 | 4 | 3 / 36 | %8.3 | %2.9 – %21.8 | %9.9 | %7.7 | 0.0745 |
| MS X & 2.5 Üst | 10 | 8 | 80 | 14 | 5 / 66 | %7.6 | %3.3 – %16.5 | %9.2 | %7.7 | 0.0695 |
| MS 2 & 2.5 Üst | 1 | 8 | 8 | 2 | 6 / 6 | %100.0 | %61.0 – %100.0 | %69.3 | %20.8 | 0.1036 |
| MS 2 & 2.5 Üst | 3 | 8 | 24 | 4 | 14 / 20 | %70.0 | %48.1 – %85.5 | %60.0 | %20.8 | 0.1990 |
| MS 2 & 2.5 Üst | 5 | 8 | 40 | 8 | 21 / 32 | %65.6 | %48.3 – %79.6 | %55.5 | %20.8 | 0.2189 |
| MS 2 & 2.5 Üst | 10 | 8 | 80 | 14 | 30 / 66 | %45.5 | %34.0 – %57.4 | %45.8 | %20.8 | 0.2145 |
| İY 1 | 1 | 8 | 8 | 4 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %36.9 | 0.4033 |
| İY 1 | 3 | 8 | 24 | 6 | 11 / 18 | %61.1 | %38.6 – %79.7 | %67.1 | %36.9 | 0.2467 |
| İY 1 | 5 | 8 | 40 | 9 | 21 / 31 | %67.7 | %50.1 – %81.4 | %64.3 | %36.9 | 0.2330 |
| İY 1 | 10 | 8 | 80 | 22 | 36 / 58 | %62.1 | %49.2 – %73.4 | %59.4 | %36.9 | 0.2395 |
| İY X | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %50.4 | %34.5 | 0.2341 |
| İY X | 3 | 8 | 24 | 9 | 8 / 15 | %53.3 | %30.1 – %75.2 | %49.1 | %34.5 | 0.2353 |
| İY X | 5 | 8 | 40 | 17 | 11 / 23 | %47.8 | %29.2 – %67.0 | %48.3 | %34.5 | 0.2335 |
| İY X | 10 | 8 | 80 | 31 | 22 / 49 | %44.9 | %31.9 – %58.7 | %47.0 | %34.5 | 0.2423 |
| İY 2 | 1 | 8 | 8 | 1 | 6 / 7 | %85.7 | %48.7 – %97.4 | %70.7 | %28.6 | 0.1696 |
| İY 2 | 3 | 8 | 24 | 3 | 16 / 21 | %76.2 | %54.9 – %89.4 | %63.9 | %28.6 | 0.2021 |
| İY 2 | 5 | 8 | 40 | 6 | 23 / 34 | %67.6 | %50.8 – %80.9 | %59.7 | %28.6 | 0.2122 |
| İY 2 | 10 | 8 | 80 | 18 | 36 / 62 | %58.1 | %45.7 – %69.5 | %52.8 | %28.6 | 0.2195 |
| İY 1.5 Üst | 1 | 8 | 8 | 2 | 2 / 6 | %33.3 | %9.7 – %70.0 | %59.4 | %38.7 | 0.2841 |
| İY 1.5 Üst | 3 | 8 | 24 | 5 | 10 / 19 | %52.6 | %31.7 – %72.7 | %55.9 | %38.7 | 0.2505 |
| İY 1.5 Üst | 5 | 8 | 40 | 8 | 13 / 32 | %40.6 | %25.5 – %57.7 | %53.7 | %38.7 | 0.2447 |
| İY 1.5 Üst | 10 | 8 | 80 | 16 | 28 / 64 | %43.8 | %32.3 – %55.9 | %50.4 | %38.7 | 0.2504 |
| İY KG Var | 1 | 8 | 8 | 3 | 1 / 5 | %20.0 | %3.6 – %62.4 | %30.2 | %21.4 | 0.1848 |
| İY KG Var | 3 | 8 | 24 | 5 | 2 / 19 | %10.5 | %2.9 – %31.4 | %29.3 | %21.4 | 0.1400 |
| İY KG Var | 5 | 8 | 40 | 7 | 6 / 33 | %18.2 | %8.6 – %34.4 | %28.9 | %21.4 | 0.1626 |
| İY KG Var | 10 | 8 | 80 | 16 | 11 / 64 | %17.2 | %9.9 – %28.2 | %27.1 | %21.4 | 0.1543 |
| İki Yarıda KG Var | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %12.5 | %5.5 | 0.0163 |
| İki Yarıda KG Var | 3 | 8 | 24 | 5 | 1 / 19 | %5.3 | %0.9 – %24.6 | %11.7 | %5.5 | 0.0576 |
| İki Yarıda KG Var | 5 | 8 | 40 | 7 | 2 / 33 | %6.1 | %1.7 – %19.6 | %11.4 | %5.5 | 0.0596 |
| İki Yarıda KG Var | 10 | 8 | 80 | 17 | 4 / 63 | %6.3 | %2.5 – %15.2 | %10.1 | %5.5 | 0.0617 |
| 5.5 Üst | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %27.9 | %8.1 | 0.0798 |
| 5.5 Üst | 3 | 8 | 24 | 3 | 6 / 21 | %28.6 | %13.8 – %50.0 | %23.4 | %8.1 | 0.2084 |
| 5.5 Üst | 5 | 8 | 40 | 6 | 7 / 34 | %20.6 | %10.3 – %36.8 | %21.5 | %8.1 | 0.1610 |
| 5.5 Üst | 10 | 8 | 80 | 13 | 13 / 67 | %19.4 | %11.7 – %30.4 | %18.0 | %8.1 | 0.1535 |
| İY 1 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %12.0 | — |
| İY 1 & İY 1.5 Üst | 3 | 1 | 3 | 2 | 0 / 1 | %0.0 | %0.0 – %79.3 | %40.1 | %12.0 | 0.1610 |
| İY 1 & İY 1.5 Üst | 5 | 1 | 5 | 2 | 0 / 3 | %0.0 | %0.0 – %56.2 | %36.4 | %12.0 | 0.1334 |
| İY 1 & İY 1.5 Üst | 10 | 1 | 10 | 6 | 0 / 4 | %0.0 | %0.0 – %49.0 | %35.5 | %12.0 | 0.1271 |
| İY X & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %10.0 | — |
| İY X & İY 1.5 Üst | 3 | 1 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %15.2 | %10.0 | 0.0232 |
| İY X & İY 1.5 Üst | 5 | 1 | 5 | 1 | 0 / 4 | %0.0 | %0.0 – %49.0 | %15.2 | %10.0 | 0.0230 |
| İY X & İY 1.5 Üst | 10 | 1 | 10 | 5 | 0 / 5 | %0.0 | %0.0 – %43.4 | %15.1 | %10.0 | 0.0228 |
| İY 2 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %10.0 | — |
| İY 2 & İY 1.5 Üst | 3 | 1 | 3 | 1 | 1 / 2 | %50.0 | %9.5 – %90.5 | %26.4 | %10.0 | 0.3087 |
| İY 2 & İY 1.5 Üst | 5 | 1 | 5 | 3 | 1 / 2 | %50.0 | %9.5 – %90.5 | %26.4 | %10.0 | 0.3087 |
| İY 2 & İY 1.5 Üst | 10 | 1 | 10 | 6 | 1 / 4 | %25.0 | %4.6 – %69.9 | %23.0 | %10.0 | 0.1736 |
| İY/MS 1/1 | 1 | 8 | 8 | 4 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %26.3 | 0.3836 |
| İY/MS 1/1 | 3 | 8 | 24 | 6 | 11 / 18 | %61.1 | %38.6 – %79.7 | %64.6 | %26.3 | 0.2451 |
| İY/MS 1/1 | 5 | 8 | 40 | 8 | 18 / 32 | %56.2 | %39.3 – %71.8 | %60.8 | %26.3 | 0.2476 |
| İY/MS 1/1 | 10 | 8 | 80 | 22 | 30 / 58 | %51.7 | %39.2 – %64.1 | %55.7 | %26.3 | 0.2430 |
| İY/MS 1/0 | 1 | 8 | 8 | 3 | 0 / 5 | %0.0 | %0.0 – %43.4 | %6.4 | %6.8 | 0.0040 |
| İY/MS 1/0 | 3 | 8 | 24 | 7 | 0 / 17 | %0.0 | %0.0 – %18.4 | %6.3 | %6.8 | 0.0040 |
| İY/MS 1/0 | 5 | 8 | 40 | 10 | 0 / 30 | %0.0 | %0.0 – %11.4 | %6.3 | %6.8 | 0.0039 |
| İY/MS 1/0 | 10 | 8 | 80 | 20 | 3 / 60 | %5.0 | %1.7 – %13.7 | %6.2 | %6.8 | 0.0478 |
| İY/MS 1/2 | 1 | 8 | 8 | 3 | 1 / 5 | %20.0 | %3.6 – %62.4 | %4.7 | %3.8 | 0.1835 |
| İY/MS 1/2 | 3 | 8 | 24 | 6 | 1 / 18 | %5.6 | %1.0 – %25.8 | %4.5 | %3.8 | 0.0524 |
| İY/MS 1/2 | 5 | 8 | 40 | 8 | 2 / 32 | %6.2 | %1.7 – %20.1 | %4.4 | %3.8 | 0.0589 |
| İY/MS 1/2 | 10 | 8 | 80 | 15 | 3 / 65 | %4.6 | %1.6 – %12.7 | %4.1 | %3.8 | 0.0438 |
| İY/MS 0/1 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %22.4 | %14.0 | 0.0502 |
| İY/MS 0/1 | 3 | 8 | 24 | 4 | 4 / 20 | %20.0 | %8.1 – %41.6 | %21.4 | %14.0 | 0.1623 |
| İY/MS 0/1 | 5 | 8 | 40 | 10 | 7 / 30 | %23.3 | %11.8 – %40.9 | %20.9 | %14.0 | 0.1814 |
| İY/MS 0/1 | 10 | 8 | 80 | 22 | 12 / 58 | %20.7 | %12.3 – %32.8 | %20.2 | %14.0 | 0.1659 |
| İY/MS 0/0 | 1 | 8 | 8 | 1 | 3 / 7 | %42.9 | %15.8 – %75.0 | %23.3 | %11.8 | 0.2804 |
| İY/MS 0/0 | 3 | 8 | 24 | 10 | 4 / 14 | %28.6 | %11.7 – %54.6 | %22.1 | %11.8 | 0.2020 |
| İY/MS 0/0 | 5 | 8 | 40 | 19 | 4 / 21 | %19.0 | %7.7 – %40.0 | %21.8 | %11.8 | 0.1495 |
| İY/MS 0/0 | 10 | 8 | 80 | 30 | 10 / 50 | %20.0 | %11.2 – %33.0 | %20.2 | %11.8 | 0.1585 |
| İY/MS 0/2 | 1 | 8 | 8 | 1 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.8 | %8.7 | 0.0519 |
| İY/MS 0/2 | 3 | 8 | 24 | 6 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.9 | %8.7 | 0.1421 |
| İY/MS 0/2 | 5 | 8 | 40 | 8 | 6 / 32 | %18.8 | %8.9 – %35.3 | %21.2 | %8.7 | 0.1532 |
| İY/MS 0/2 | 10 | 8 | 80 | 18 | 12 / 62 | %19.4 | %11.4 – %30.9 | %20.1 | %8.7 | 0.1567 |
| İY/MS 2/1 | 1 | 8 | 8 | 4 | 0 / 4 | %0.0 | %0.0 – %49.0 | %4.6 | %2.6 | 0.0022 |
| İY/MS 2/1 | 3 | 8 | 24 | 9 | 0 / 15 | %0.0 | %0.0 – %20.4 | %4.6 | %2.6 | 0.0021 |
| İY/MS 2/1 | 5 | 8 | 40 | 13 | 0 / 27 | %0.0 | %0.0 – %12.5 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 10 | 8 | 80 | 23 | 3 / 57 | %5.3 | %1.8 – %14.4 | %4.2 | %2.6 | 0.0503 |
| İY/MS 2/0 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.2 | %6.8 | 0.0038 |
| İY/MS 2/0 | 3 | 8 | 24 | 7 | 2 / 17 | %11.8 | %3.3 – %34.3 | %6.1 | %6.8 | 0.1071 |
| İY/MS 2/0 | 5 | 8 | 40 | 9 | 2 / 31 | %6.5 | %1.8 – %20.7 | %6.0 | %6.8 | 0.0603 |
| İY/MS 2/0 | 10 | 8 | 80 | 21 | 4 / 59 | %6.8 | %2.7 – %16.2 | %5.9 | %6.8 | 0.0633 |
| İY/MS 2/2 | 1 | 8 | 8 | 1 | 6 / 7 | %85.7 | %48.7 – %97.4 | %68.7 | %19.2 | 0.1784 |
| İY/MS 2/2 | 3 | 8 | 24 | 3 | 14 / 21 | %66.7 | %45.4 – %82.8 | %61.0 | %19.2 | 0.2236 |
| İY/MS 2/2 | 5 | 8 | 40 | 6 | 20 / 34 | %58.8 | %42.2 – %73.6 | %56.1 | %19.2 | 0.2227 |
| İY/MS 2/2 | 10 | 8 | 80 | 17 | 31 / 63 | %49.2 | %37.3 – %61.2 | %48.0 | %19.2 | 0.2220 |

### 2026-12-20 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %91.5 | Tuttu |
| 2 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %91.1 | Eksik |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %87.4 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %84.9 | Tuttu |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %81.1 | Tutmadı |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %76.9 | Eksik |
| 7 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %76.4 | Eksik |
| 8 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %75.9 | Eksik |
| 9 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %75.9 | Eksik |
| 10 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %75.9 | Tuttu |

</details>

<details><summary>MS X • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %33.0 | Eksik |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %32.6 | Eksik |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %32.3 | Eksik |
| 4 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %31.9 | Eksik |
| 5 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %31.8 | Tutmadı |
| 6 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %31.8 | Eksik |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %31.6 | Tuttu |
| 8 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %31.2 | Tutmadı |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %31.1 | Eksik |
| 10 | 202612201130-dolomiti-bellunesi-us-pergolettese-crema | 20.12 03.38 | 14.30 | %30.8 | Eksik |

</details>

<details><summary>MS 2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %93.3 | Eksik |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %91.2 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %91.0 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %87.8 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %87.2 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %81.6 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %75.3 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %66.9 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %61.3 | Eksik |
| 10 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %59.7 | Tuttu |

</details>

<details><summary>2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %82.0 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %72.8 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %71.4 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %71.4 | Eksik |
| 5 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %70.5 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %70.5 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %69.9 | Tuttu |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %69.0 | Eksik |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %68.8 | Tuttu |
| 10 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %68.5 | Tuttu |

</details>

<details><summary>KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %70.0 | Eksik |
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %69.8 | Tutmadı |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %69.0 | Tuttu |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %68.8 | Tuttu |
| 5 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %68.6 | Tutmadı |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %68.1 | Tuttu |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %67.8 | Eksik |
| 8 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.6 | Eksik |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %66.0 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %65.9 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %61.5 | Tutmadı |
| 2 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %61.1 | Eksik |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %59.9 | Tuttu |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %59.3 | Tuttu |
| 5 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %58.9 | Tuttu |
| 6 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %58.8 | Tutmadı |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %57.9 | Eksik |
| 8 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %57.8 | Eksik |
| 9 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %57.7 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %57.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %75.0 | Eksik |
| 2 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %65.0 | Eksik |
| 3 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %64.6 | Tuttu |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %60.6 | Tuttu |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %59.5 | Tutmadı |
| 6 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %58.4 | Tutmadı |
| 7 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.2 | Eksik |
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.7 | Eksik |
| 9 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %54.2 | Eksik |
| 10 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %52.9 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %11.8 | Eksik |
| 2 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %11.8 | Tutmadı |
| 3 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %11.7 | Tutmadı |
| 4 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %11.7 | Tuttu |
| 5 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.5 | Eksik |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.3 | Eksik |
| 7 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %11.2 | Tutmadı |
| 8 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %11.2 | Tutmadı |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.6 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %9.9 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %64.2 | Eksik |
| 2 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %50.7 | Tuttu |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %49.3 | Tuttu |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.3 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.4 | Eksik |
| 6 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %39.0 | Eksik |
| 7 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %37.0 | Eksik |
| 8 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %36.7 | Tutmadı |
| 9 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %36.4 | Tutmadı |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %34.9 | Eksik |

</details>

<details><summary>İY 1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %70.9 | Eksik |
| 2 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %70.6 | Tuttu |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %68.9 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %63.7 | Tutmadı |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %60.8 | Tuttu |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.6 | Eksik |
| 7 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %57.3 | Tuttu |
| 8 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %57.2 | Eksik |
| 9 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %56.1 | Eksik |
| 10 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.9 | Eksik |

</details>

<details><summary>İY X • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %50.4 | Eksik |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %48.5 | Eksik |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %48.5 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %48.4 | Eksik |
| 5 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %46.9 | Eksik |
| 6 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %46.7 | Tutmadı |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %46.6 | Tuttu |
| 8 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %46.0 | Eksik |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %45.7 | Eksik |
| 10 | 202612201130-dolomiti-bellunesi-us-pergolettese-crema | 20.12 03.38 | 14.30 | %45.5 | Eksik |

</details>

<details><summary>İY 2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %77.1 | Eksik |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %73.8 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %73.5 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %68.7 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %68.0 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %60.6 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %53.6 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %49.3 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %46.7 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.8 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %60.1 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %49.1 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.9 | Eksik |
| 4 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %48.7 | Tutmadı |
| 5 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %48.7 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %48.3 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %47.5 | Tutmadı |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %47.2 | Eksik |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %47.1 | Tutmadı |
| 10 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %46.9 | Eksik |

</details>

<details><summary>İY KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %30.6 | Eksik |
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %30.5 | Tutmadı |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %29.6 | Tutmadı |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %29.6 | Tutmadı |
| 5 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %29.3 | Tutmadı |
| 6 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %29.2 | Tutmadı |
| 7 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %28.5 | Eksik |
| 8 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %28.5 | Eksik |
| 9 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %28.4 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %28.0 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %12.8 | Tutmadı |
| 2 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %12.8 | Eksik |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %12.1 | Tutmadı |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %11.9 | Tutmadı |
| 5 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %11.7 | Tutmadı |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %11.7 | Tutmadı |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.2 | Eksik |
| 8 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.2 | Eksik |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %10.9 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %10.6 | Eksik |

</details>

<details><summary>5.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %27.7 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %16.5 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %16.0 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %15.7 | Eksik |
| 5 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %15.4 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %15.4 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %14.9 | Tutmadı |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %14.2 | Eksik |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %14.2 | Tutmadı |
| 10 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %13.9 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %46.9 | Eksik |
| 2 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %40.5 | Eksik |
| 3 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %40.1 | Tutmadı |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %35.3 | Tutmadı |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %33.9 | Tutmadı |
| 6 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %32.9 | Tutmadı |
| 7 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %32.0 | Eksik |
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %30.4 | Eksik |
| 9 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %29.8 | Eksik |
| 10 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %29.0 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %15.4 | Eksik |
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %15.3 | Tutmadı |
| 3 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %15.2 | Tutmadı |
| 4 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %15.1 | Tutmadı |
| 5 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %15.1 | Tutmadı |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %14.9 | Tutmadı |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.8 | Eksik |
| 8 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %14.8 | Eksik |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %14.5 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %14.3 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %35.6 | Eksik |
| 2 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %26.7 | Tutmadı |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %26.1 | Tuttu |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %26.1 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %22.0 | Eksik |
| 6 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %19.9 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %19.7 | Tutmadı |
| 8 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %19.6 | Tutmadı |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %18.5 | Eksik |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %17.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %69.6 | Eksik |
| 2 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %69.4 | Tuttu |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %66.2 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %61.1 | Tutmadı |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %57.4 | Tutmadı |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %53.3 | Eksik |
| 7 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %52.7 | Tuttu |
| 8 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %52.6 | Eksik |
| 9 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %52.1 | Eksik |
| 10 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %51.6 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201400-odisha-fc-kerala-blasters-fc | 20.12 09.55 | 17.00 | %6.6 | Tutmadı |
| 2 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %6.5 | Tutmadı |
| 3 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.5 | Eksik |
| 4 | 202612201400-venezia-fc-ac-monza | 20.12 09.55 | 17.00 | %6.5 | Tutmadı |
| 5 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %6.5 | Tutmadı |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.4 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %6.3 | Tuttu |
| 8 | 202612201200-budapest-honved-fc-wkw-eto-fc-gyor | 20.12 03.38 | 15.00 | %6.3 | Eksik |
| 9 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.3 | Eksik |
| 10 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %6.3 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %4.8 | Eksik |
| 2 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %4.4 | Eksik |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %4.4 | Tutmadı |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %4.4 | Tutmadı |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %4.3 | Tutmadı |
| 6 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %4.3 | Tutmadı |
| 7 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %4.3 | Eksik |
| 8 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %4.2 | Tutmadı |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %4.2 | Eksik |
| 10 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %4.1 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201315-neftchi-baku-pfc-gabala-fk | 20.12 04.29 | 16.15 | %21.7 | Eksik |
| 2 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %21.2 | Eksik |
| 3 | 202612201345-olympique-lyonnais-as-nancy | 20.12 08.55 | 16.45 | %20.7 | Tutmadı |
| 4 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %20.6 | Eksik |
| 5 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %20.5 | Tuttu |
| 6 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %20.3 | Eksik |
| 7 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %20.3 | Eksik |
| 8 | 202612201300-aek-larnaca-nea-salamis | 20.12 08.39 | 16.00 | %20.2 | Tutmadı |
| 9 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %20.0 | Tutmadı |
| 10 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %20.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %22.6 | Eksik |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %21.8 | Eksik |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %21.3 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %20.9 | Eksik |
| 5 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %20.3 | Eksik |
| 6 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %20.0 | Tuttu |
| 7 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %19.9 | Tutmadı |
| 8 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %19.5 | Eksik |
| 9 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %19.4 | Tutmadı |
| 10 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.2 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %21.9 | Tutmadı |
| 2 | 202612201330-stellenbosch-fc-mamelodi-sundowns | 20.12 08.39 | 16.30 | %21.2 | Eksik |
| 3 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %20.7 | Tutmadı |
| 4 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %20.2 | Eksik |
| 5 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %19.7 | Eksik |
| 6 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %19.0 | Tutmadı |
| 7 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %18.9 | Eksik |
| 8 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %18.8 | Eksik |
| 9 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %18.7 | Eksik |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %18.6 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %4.5 | Eksik |
| 2 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %4.5 | Eksik |
| 3 | 202612201115-nec-ado-den-haag | 20.12 03.38 | 14.15 | %4.4 | Tutmadı |
| 4 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %4.4 | Eksik |
| 5 | 202612201500-sint-truidense-kortrijk | 20.12 10.09 | 18.00 | %4.4 | Tutmadı |
| 6 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %4.4 | Tutmadı |
| 7 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %4.3 | Eksik |
| 8 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %4.3 | Eksik |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %4.2 | Eksik |
| 10 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %4.1 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %6.3 | Tutmadı |
| 2 | 202612201400-odisha-fc-kerala-blasters-fc | 20.12 09.55 | 17.00 | %6.3 | Tutmadı |
| 3 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.3 | Eksik |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %6.3 | Tutmadı |
| 5 | 202612201400-venezia-fc-ac-monza | 20.12 09.55 | 17.00 | %6.2 | Tutmadı |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.2 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %6.1 | Tutmadı |
| 8 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %6.1 | Eksik |
| 9 | 202612201200-budapest-honved-fc-wkw-eto-fc-gyor | 20.12 03.38 | 15.00 | %6.1 | Eksik |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.1 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %75.5 | Eksik |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %71.8 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %71.5 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %66.1 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %65.3 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %57.2 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %49.6 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %43.5 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %39.6 | Eksik |
| 10 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %35.8 | Tuttu |

</details>

## 18.00 • 2026-12-12 – 2026-12-20

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 9 | 9 | 1 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %41.2 | 0.0169 |
| MS 1 | 3 | 9 | 27 | 5 | 19 / 22 | %86.4 | %66.7 – %95.3 | %83.6 | %41.2 | 0.1136 |
| MS 1 | 5 | 9 | 45 | 8 | 31 / 37 | %83.8 | %68.9 – %92.3 | %80.9 | %41.2 | 0.1208 |
| MS 1 | 10 | 9 | 90 | 21 | 51 / 69 | %73.9 | %62.5 – %82.8 | %74.3 | %41.2 | 0.1588 |
| MS X | 1 | 9 | 9 | 3 | 3 / 6 | %50.0 | %18.8 – %81.2 | %33.1 | %25.9 | 0.2995 |
| MS X | 3 | 9 | 27 | 9 | 10 / 18 | %55.6 | %33.7 – %75.4 | %31.9 | %25.9 | 0.3115 |
| MS X | 5 | 9 | 45 | 14 | 15 / 31 | %48.4 | %32.0 – %65.2 | %31.0 | %25.9 | 0.2826 |
| MS X | 10 | 9 | 90 | 20 | 28 / 70 | %40.0 | %29.3 – %51.7 | %29.6 | %25.9 | 0.2495 |
| MS 2 | 1 | 9 | 9 | 1 | 8 / 8 | %100.0 | %67.6 – %100.0 | %88.6 | %33.0 | 0.0172 |
| MS 2 | 3 | 9 | 27 | 4 | 20 / 23 | %87.0 | %67.9 – %95.5 | %82.6 | %33.0 | 0.1119 |
| MS 2 | 5 | 9 | 45 | 8 | 30 / 37 | %81.1 | %65.8 – %90.5 | %77.7 | %33.0 | 0.1325 |
| MS 2 | 10 | 9 | 90 | 20 | 46 / 70 | %65.7 | %54.0 – %75.8 | %67.6 | %33.0 | 0.1864 |
| 2.5 Üst | 1 | 9 | 9 | 1 | 6 / 8 | %75.0 | %40.9 – %92.9 | %81.5 | %55.4 | 0.1843 |
| 2.5 Üst | 3 | 9 | 27 | 4 | 16 / 23 | %69.6 | %49.1 – %84.4 | %78.7 | %55.4 | 0.2092 |
| 2.5 Üst | 5 | 9 | 45 | 7 | 25 / 38 | %65.8 | %49.9 – %78.8 | %76.5 | %55.4 | 0.2261 |
| 2.5 Üst | 10 | 9 | 90 | 17 | 49 / 73 | %67.1 | %55.7 – %76.8 | %73.3 | %55.4 | 0.2190 |
| KG Var | 1 | 9 | 9 | 2 | 3 / 7 | %42.9 | %15.8 – %75.0 | %71.4 | %53.4 | 0.3199 |
| KG Var | 3 | 9 | 27 | 5 | 14 / 22 | %63.6 | %43.0 – %80.3 | %68.8 | %53.4 | 0.2410 |
| KG Var | 5 | 9 | 45 | 9 | 18 / 36 | %50.0 | %34.5 – %65.5 | %67.4 | %53.4 | 0.2741 |
| KG Var | 10 | 9 | 90 | 19 | 45 / 71 | %63.4 | %51.8 – %73.6 | %65.1 | %53.4 | 0.2382 |
| 2.5 Üst & KG Var | 1 | 9 | 9 | 2 | 4 / 7 | %57.1 | %25.0 – %84.2 | %63.6 | %39.8 | 0.2654 |
| 2.5 Üst & KG Var | 3 | 9 | 27 | 6 | 9 / 21 | %42.9 | %24.5 – %63.5 | %61.2 | %39.8 | 0.2772 |
| 2.5 Üst & KG Var | 5 | 9 | 45 | 9 | 15 / 36 | %41.7 | %27.1 – %57.8 | %59.5 | %39.8 | 0.2730 |
| 2.5 Üst & KG Var | 10 | 9 | 90 | 17 | 34 / 73 | %46.6 | %35.6 – %57.9 | %56.2 | %39.8 | 0.2613 |
| MS 1 & 2.5 Üst | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %70.7 | %25.7 | 0.2211 |
| MS 1 & 2.5 Üst | 3 | 9 | 27 | 3 | 13 / 24 | %54.2 | %35.1 – %72.1 | %64.1 | %25.7 | 0.2387 |
| MS 1 & 2.5 Üst | 5 | 9 | 45 | 8 | 20 / 37 | %54.1 | %38.4 – %69.0 | %60.3 | %25.7 | 0.2339 |
| MS 1 & 2.5 Üst | 10 | 9 | 90 | 20 | 34 / 70 | %48.6 | %37.2 – %60.0 | %53.3 | %25.7 | 0.2261 |
| MS X & 2.5 Üst | 1 | 9 | 9 | 3 | 2 / 6 | %33.3 | %9.7 – %70.0 | %11.6 | %7.3 | 0.2693 |
| MS X & 2.5 Üst | 3 | 9 | 27 | 5 | 3 / 22 | %13.6 | %4.7 – %33.3 | %10.5 | %7.3 | 0.1160 |
| MS X & 2.5 Üst | 5 | 9 | 45 | 9 | 5 / 36 | %13.9 | %6.1 – %28.7 | %10.0 | %7.3 | 0.1185 |
| MS X & 2.5 Üst | 10 | 9 | 90 | 20 | 8 / 70 | %11.4 | %5.9 – %21.0 | %9.2 | %7.3 | 0.0989 |
| MS 2 & 2.5 Üst | 1 | 9 | 9 | 2 | 6 / 7 | %85.7 | %48.7 – %97.4 | %69.9 | %22.3 | 0.1382 |
| MS 2 & 2.5 Üst | 3 | 9 | 27 | 7 | 14 / 20 | %70.0 | %48.1 – %85.5 | %61.4 | %22.3 | 0.1751 |
| MS 2 & 2.5 Üst | 5 | 9 | 45 | 11 | 22 / 34 | %64.7 | %47.9 – %78.5 | %55.2 | %22.3 | 0.2038 |
| MS 2 & 2.5 Üst | 10 | 9 | 90 | 17 | 37 / 73 | %50.7 | %39.5 – %61.8 | %44.6 | %22.3 | 0.2172 |
| İY 1 | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %38.1 | 0.2428 |
| İY 1 | 3 | 9 | 27 | 4 | 16 / 23 | %69.6 | %49.1 – %84.4 | %64.0 | %38.1 | 0.2236 |
| İY 1 | 5 | 9 | 45 | 9 | 23 / 36 | %63.9 | %47.6 – %77.5 | %61.4 | %38.1 | 0.2363 |
| İY 1 | 10 | 9 | 90 | 21 | 40 / 69 | %58.0 | %46.2 – %68.9 | %56.0 | %38.1 | 0.2359 |
| İY X | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %49.0 | %33.6 | 0.2326 |
| İY X | 3 | 9 | 27 | 7 | 9 / 20 | %45.0 | %25.8 – %65.8 | %47.7 | %33.6 | 0.2368 |
| İY X | 5 | 9 | 45 | 14 | 12 / 31 | %38.7 | %23.7 – %56.2 | %46.8 | %33.6 | 0.2363 |
| İY X | 10 | 9 | 90 | 25 | 25 / 65 | %38.5 | %27.6 – %50.6 | %45.0 | %33.6 | 0.2324 |
| İY 2 | 1 | 9 | 9 | 1 | 8 / 8 | %100.0 | %67.6 – %100.0 | %69.5 | %28.3 | 0.1006 |
| İY 2 | 3 | 9 | 27 | 3 | 19 / 24 | %79.2 | %59.5 – %90.8 | %62.3 | %28.3 | 0.2023 |
| İY 2 | 5 | 9 | 45 | 9 | 24 / 36 | %66.7 | %50.3 – %79.8 | %58.1 | %28.3 | 0.2178 |
| İY 2 | 10 | 9 | 90 | 21 | 37 / 69 | %53.6 | %42.0 – %64.9 | %50.1 | %28.3 | 0.2250 |
| İY 1.5 Üst | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %58.4 | %34.9 | 0.2772 |
| İY 1.5 Üst | 3 | 9 | 27 | 4 | 12 / 23 | %52.2 | %33.0 – %70.8 | %55.5 | %34.9 | 0.2508 |
| İY 1.5 Üst | 5 | 9 | 45 | 7 | 16 / 38 | %42.1 | %27.9 – %57.8 | %53.7 | %34.9 | 0.2525 |
| İY 1.5 Üst | 10 | 9 | 90 | 18 | 30 / 72 | %41.7 | %31.0 – %53.2 | %50.8 | %34.9 | 0.2476 |
| İY KG Var | 1 | 9 | 9 | 2 | 2 / 7 | %28.6 | %8.2 – %64.1 | %32.4 | %16.2 | 0.2176 |
| İY KG Var | 3 | 9 | 27 | 6 | 5 / 21 | %23.8 | %10.6 – %45.1 | %31.0 | %16.2 | 0.1880 |
| İY KG Var | 5 | 9 | 45 | 10 | 8 / 35 | %22.9 | %12.1 – %39.0 | %29.9 | %16.2 | 0.1808 |
| İY KG Var | 10 | 9 | 90 | 17 | 15 / 73 | %20.5 | %12.9 – %31.2 | %27.8 | %16.2 | 0.1659 |
| İki Yarıda KG Var | 1 | 9 | 9 | 2 | 1 / 7 | %14.3 | %2.6 – %51.3 | %14.1 | %4.5 | 0.1202 |
| İki Yarıda KG Var | 3 | 9 | 27 | 6 | 3 / 21 | %14.3 | %5.0 – %34.6 | %12.9 | %4.5 | 0.1244 |
| İki Yarıda KG Var | 5 | 9 | 45 | 10 | 3 / 35 | %8.6 | %3.0 – %22.4 | %12.1 | %4.5 | 0.0795 |
| İki Yarıda KG Var | 10 | 9 | 90 | 17 | 4 / 73 | %5.5 | %2.2 – %13.3 | %10.5 | %4.5 | 0.0546 |
| 5.5 Üst | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %26.8 | %7.9 | 0.1392 |
| 5.5 Üst | 3 | 9 | 27 | 4 | 5 / 23 | %21.7 | %9.7 – %41.9 | %23.5 | %7.9 | 0.1696 |
| 5.5 Üst | 5 | 9 | 45 | 7 | 7 / 38 | %18.4 | %9.2 – %33.4 | %21.2 | %7.9 | 0.1473 |
| 5.5 Üst | 10 | 9 | 90 | 18 | 11 / 72 | %15.3 | %8.8 – %25.3 | %18.3 | %7.9 | 0.1286 |
| İY 1 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %0.0 | — |
| İY 1 & İY 1.5 Üst | 3 | 1 | 3 | 2 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.3 | %0.0 | 0.1245 |
| İY 1 & İY 1.5 Üst | 5 | 1 | 5 | 4 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.3 | %0.0 | 0.1245 |
| İY 1 & İY 1.5 Üst | 10 | 1 | 10 | 9 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.3 | %0.0 | 0.1245 |
| İY X & İY 1.5 Üst | 1 | 1 | 1 | 0 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %0.0 | 0.0233 |
| İY X & İY 1.5 Üst | 3 | 1 | 3 | 2 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %0.0 | 0.0233 |
| İY X & İY 1.5 Üst | 5 | 1 | 5 | 4 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %0.0 | 0.0233 |
| İY X & İY 1.5 Üst | 10 | 1 | 10 | 9 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %0.0 | 0.0233 |
| İY 2 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %0.0 | — |
| İY 2 & İY 1.5 Üst | 3 | 1 | 3 | 3 | 0 / 0 | — | — | — | %0.0 | — |
| İY 2 & İY 1.5 Üst | 5 | 1 | 5 | 4 | 0 / 1 | %0.0 | %0.0 – %79.3 | %19.6 | %0.0 | 0.0384 |
| İY 2 & İY 1.5 Üst | 10 | 1 | 10 | 9 | 0 / 1 | %0.0 | %0.0 – %79.3 | %19.6 | %0.0 | 0.0384 |
| İY/MS 1/1 | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %27.5 | 0.2415 |
| İY/MS 1/1 | 3 | 9 | 27 | 4 | 15 / 23 | %65.2 | %44.9 – %81.2 | %61.1 | %27.5 | 0.2398 |
| İY/MS 1/1 | 5 | 9 | 45 | 10 | 20 / 35 | %57.1 | %40.9 – %72.0 | %58.5 | %27.5 | 0.2440 |
| İY/MS 1/1 | 10 | 9 | 90 | 21 | 32 / 69 | %46.4 | %35.1 – %58.0 | %51.4 | %27.5 | 0.2277 |
| İY/MS 1/0 | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.3 | %6.7 | 0.0040 |
| İY/MS 1/0 | 3 | 9 | 27 | 6 | 1 / 21 | %4.8 | %0.8 – %22.7 | %6.3 | %6.7 | 0.0457 |
| İY/MS 1/0 | 5 | 9 | 45 | 12 | 1 / 33 | %3.0 | %0.5 – %15.3 | %6.2 | %6.7 | 0.0304 |
| İY/MS 1/0 | 10 | 9 | 90 | 26 | 3 / 64 | %4.7 | %1.6 – %12.9 | %6.1 | %6.7 | 0.0450 |
| İY/MS 1/2 | 1 | 9 | 9 | 4 | 2 / 5 | %40.0 | %11.8 – %76.9 | %4.9 | %4.0 | 0.3633 |
| İY/MS 1/2 | 3 | 9 | 27 | 8 | 2 / 19 | %10.5 | %2.9 – %31.4 | %4.6 | %4.0 | 0.0971 |
| İY/MS 1/2 | 5 | 9 | 45 | 10 | 3 / 35 | %8.6 | %3.0 – %22.4 | %4.4 | %4.0 | 0.0797 |
| İY/MS 1/2 | 10 | 9 | 90 | 19 | 4 / 71 | %5.6 | %2.2 – %13.6 | %4.1 | %4.0 | 0.0530 |
| İY/MS 0/1 | 1 | 9 | 9 | 1 | 2 / 8 | %25.0 | %7.1 – %59.1 | %21.8 | %11.2 | 0.1920 |
| İY/MS 0/1 | 3 | 9 | 27 | 6 | 7 / 21 | %33.3 | %17.2 – %54.6 | %21.2 | %11.2 | 0.2399 |
| İY/MS 0/1 | 5 | 9 | 45 | 11 | 9 / 34 | %26.5 | %14.6 – %43.1 | %20.7 | %11.2 | 0.1969 |
| İY/MS 0/1 | 10 | 9 | 90 | 24 | 16 / 66 | %24.2 | %15.5 – %35.8 | %19.8 | %11.2 | 0.1849 |
| İY/MS 0/0 | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.0 | %12.0 | 0.1161 |
| İY/MS 0/0 | 3 | 9 | 27 | 8 | 3 / 19 | %15.8 | %5.5 – %37.6 | %20.8 | %12.0 | 0.1336 |
| İY/MS 0/0 | 5 | 9 | 45 | 14 | 4 / 31 | %12.9 | %5.1 – %28.9 | %20.0 | %12.0 | 0.1155 |
| İY/MS 0/0 | 10 | 9 | 90 | 24 | 10 / 66 | %15.2 | %8.4 – %25.7 | %18.5 | %12.0 | 0.1268 |
| İY/MS 0/2 | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.5 | %10.4 | 0.1194 |
| İY/MS 0/2 | 3 | 9 | 27 | 7 | 4 / 20 | %20.0 | %8.1 – %41.6 | %21.5 | %10.4 | 0.1629 |
| İY/MS 0/2 | 5 | 9 | 45 | 11 | 7 / 34 | %20.6 | %10.3 – %36.8 | %20.8 | %10.4 | 0.1650 |
| İY/MS 0/2 | 10 | 9 | 90 | 23 | 14 / 67 | %20.9 | %12.9 – %32.1 | %19.4 | %10.4 | 0.1658 |
| İY/MS 2/1 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %4.8 | %2.7 | 0.0023 |
| İY/MS 2/1 | 3 | 9 | 27 | 5 | 1 / 22 | %4.5 | %0.8 – %21.8 | %4.6 | %2.7 | 0.0440 |
| İY/MS 2/1 | 5 | 9 | 45 | 9 | 2 / 36 | %5.6 | %1.5 – %18.1 | %4.5 | %2.7 | 0.0529 |
| İY/MS 2/1 | 10 | 9 | 90 | 20 | 2 / 70 | %2.9 | %0.8 – %9.8 | %4.2 | %2.7 | 0.0279 |
| İY/MS 2/0 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.1 | %6.7 | 0.0038 |
| İY/MS 2/0 | 3 | 9 | 27 | 6 | 2 / 21 | %9.5 | %2.7 – %28.9 | %6.0 | %6.7 | 0.0874 |
| İY/MS 2/0 | 5 | 9 | 45 | 13 | 4 / 32 | %12.5 | %5.0 – %28.1 | %6.0 | %6.7 | 0.1133 |
| İY/MS 2/0 | 10 | 9 | 90 | 25 | 6 / 65 | %9.2 | %4.3 – %18.7 | %5.9 | %6.7 | 0.0849 |
| İY/MS 2/2 | 1 | 9 | 9 | 1 | 7 / 8 | %87.5 | %52.9 – %97.8 | %67.3 | %18.9 | 0.1296 |
| İY/MS 2/2 | 3 | 9 | 27 | 3 | 16 / 24 | %66.7 | %46.7 – %82.0 | %59.1 | %18.9 | 0.2231 |
| İY/MS 2/2 | 5 | 9 | 45 | 9 | 20 / 36 | %55.6 | %39.6 – %70.5 | %54.3 | %18.9 | 0.2184 |
| İY/MS 2/2 | 10 | 9 | 90 | 23 | 28 / 67 | %41.8 | %30.7 – %53.7 | %45.3 | %18.9 | 0.2041 |

### 2026-12-20 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-rc-lens-reipertswiller | 20.12 15.41 | 23.00 | %95.2 | Eksik |
| 2 | 202612202000-racing-club-de-lens-us-reipertswiller | 20.12 15.41 | 23.00 | %94.4 | Eksik |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %87.4 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %84.9 | Tuttu |
| 5 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %78.1 | Eksik |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %76.9 | Eksik |
| 7 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %75.9 | Eksik |
| 8 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %75.9 | Eksik |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %75.1 | Eksik |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %71.4 | Eksik |

</details>

<details><summary>MS X • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %33.0 | Eksik |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %32.6 | Eksik |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %32.3 | Eksik |
| 4 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %31.9 | Eksik |
| 5 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %31.8 | Eksik |
| 6 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %31.6 | Tuttu |
| 7 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %31.1 | Eksik |
| 8 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %30.9 | Eksik |
| 9 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %30.6 | Eksik |
| 10 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %30.3 | Eksik |

</details>

<details><summary>MS 2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %93.3 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %81.6 | Eksik |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %76.5 | Eksik |
| 4 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %62.9 | Eksik |
| 5 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %61.3 | Eksik |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %60.3 | Eksik |
| 7 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %58.9 | Eksik |
| 8 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %55.5 | Eksik |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %55.4 | Eksik |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %54.5 | Eksik |

</details>

<details><summary>2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %82.0 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %72.8 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %71.4 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %71.4 | Eksik |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %69.0 | Eksik |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %68.5 | Eksik |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %68.3 | Eksik |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %67.5 | Eksik |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %67.0 | Eksik |
| 10 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.0 | Eksik |

</details>

<details><summary>KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %69.8 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %67.8 | Eksik |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.6 | Eksik |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %66.0 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %65.9 | Eksik |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %65.9 | Eksik |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %62.7 | Eksik |
| 8 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %62.4 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %61.9 | Eksik |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %60.7 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %61.5 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %57.9 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %57.8 | Eksik |
| 4 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %57.7 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %57.0 | Eksik |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %55.9 | Eksik |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %54.3 | Eksik |
| 8 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %52.3 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %52.0 | Eksik |
| 10 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %51.4 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %75.0 | Eksik |
| 2 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %60.6 | Tuttu |
| 3 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.2 | Eksik |
| 4 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.7 | Eksik |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %54.2 | Eksik |
| 6 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %51.4 | Eksik |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %48.5 | Eksik |
| 8 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %45.2 | Eksik |
| 9 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %43.5 | Eksik |
| 10 | 202612201730-andorra-fc-cadiz | 20.12 10.09 | 20.30 | %38.9 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.5 | Eksik |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.3 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %11.2 | Tutmadı |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.6 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %9.9 | Eksik |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %9.7 | Eksik |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %9.6 | Eksik |
| 8 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %9.2 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %8.7 | Eksik |
| 10 | 202612201630-puskas-akademia-fc-zalaegerszegi-te | 20.12 10.09 | 19.30 | %8.6 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %64.2 | Eksik |
| 2 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.3 | Eksik |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.4 | Eksik |
| 4 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %39.0 | Eksik |
| 5 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %37.0 | Eksik |
| 6 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %36.4 | Tutmadı |
| 7 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %31.8 | Eksik |
| 8 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %29.0 | Eksik |
| 9 | 202612201830-fortuna-dusseldorf-rot-weiss-essen | 20.12 10.09 | 21.30 | %27.9 | Eksik |
| 10 | 202612201600-muglaspor-keciorengucu | 20.12 10.09 | 19.00 | %27.4 | Eksik |

</details>

<details><summary>İY 1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-rc-lens-reipertswiller | 20.12 15.41 | 23.00 | %81.8 | Eksik |
| 2 | 202612202000-racing-club-de-lens-us-reipertswiller | 20.12 15.41 | 23.00 | %80.9 | Eksik |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %68.9 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %63.7 | Tutmadı |
| 5 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %59.0 | Eksik |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.6 | Eksik |
| 7 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %57.2 | Eksik |
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.9 | Eksik |
| 9 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %55.4 | Eksik |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %53.7 | Eksik |

</details>

<details><summary>İY X • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %50.4 | Eksik |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %48.5 | Eksik |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %48.5 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %48.4 | Eksik |
| 5 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %48.4 | Eksik |
| 6 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %46.9 | Eksik |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %46.6 | Tuttu |
| 8 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %46.0 | Eksik |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %45.7 | Eksik |
| 10 | 202612201515-celta-vigo-atletico-madrid | 20.12 10.09 | 18.15 | %45.3 | Tutmadı |

</details>

<details><summary>İY 2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %77.1 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %60.6 | Eksik |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %56.1 | Eksik |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %46.7 | Eksik |
| 5 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %45.9 | Eksik |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %43.7 | Eksik |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.8 | Eksik |
| 8 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %41.7 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %40.9 | Eksik |
| 10 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %40.7 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %60.1 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %49.1 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.9 | Eksik |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %48.7 | Tutmadı |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %47.2 | Eksik |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %46.9 | Eksik |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %46.5 | Eksik |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %46.2 | Eksik |
| 9 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %45.5 | Eksik |
| 10 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %45.2 | Eksik |

</details>

<details><summary>İY KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %30.5 | Tutmadı |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %28.5 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %28.5 | Eksik |
| 4 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %28.4 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %28.0 | Eksik |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %27.6 | Eksik |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %26.3 | Eksik |
| 8 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %25.5 | Eksik |
| 9 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %25.0 | Eksik |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %24.7 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %12.8 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.2 | Eksik |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.2 | Eksik |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %10.9 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %10.6 | Eksik |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.3 | Eksik |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %9.4 | Eksik |
| 8 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %8.6 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %8.5 | Eksik |
| 10 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %8.1 | Eksik |

</details>

<details><summary>5.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %27.7 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %16.5 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %16.0 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %15.7 | Eksik |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %14.2 | Eksik |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %13.9 | Eksik |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %13.5 | Eksik |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %13.2 | Eksik |
| 9 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %13.0 | Eksik |
| 10 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %12.9 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %46.9 | Eksik |
| 2 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %35.3 | Tutmadı |
| 3 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %32.0 | Eksik |
| 4 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %30.4 | Eksik |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %29.8 | Eksik |
| 6 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %28.0 | Eksik |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %26.4 | Eksik |
| 8 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %23.7 | Eksik |
| 9 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %23.1 | Eksik |
| 10 | 202612201730-andorra-fc-cadiz | 20.12 10.09 | 20.30 | %19.9 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %15.3 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.8 | Eksik |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %14.8 | Eksik |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %14.5 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %14.3 | Eksik |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %14.1 | Eksik |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %13.7 | Eksik |
| 8 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %13.3 | Eksik |
| 9 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %13.3 | Eksik |
| 10 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %13.1 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %35.6 | Eksik |
| 2 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %26.1 | Eksik |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %22.0 | Eksik |
| 4 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %19.9 | Eksik |
| 5 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %19.6 | Tutmadı |
| 6 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %18.5 | Eksik |
| 7 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %15.5 | Eksik |
| 8 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.6 | Eksik |
| 9 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %14.0 | Eksik |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %13.9 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-rc-lens-reipertswiller | 20.12 15.41 | 23.00 | %80.6 | Eksik |
| 2 | 202612202000-racing-club-de-lens-us-reipertswiller | 20.12 15.41 | 23.00 | %79.6 | Eksik |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %66.2 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %61.1 | Tutmadı |
| 5 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %54.8 | Eksik |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %53.3 | Eksik |
| 7 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %52.6 | Eksik |
| 8 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %51.6 | Eksik |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %51.3 | Eksik |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %48.4 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.5 | Eksik |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.4 | Eksik |
| 3 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.3 | Eksik |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %6.2 | Eksik |
| 5 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %6.2 | Eksik |
| 6 | 202612201715-merida-ad-cd-extremadura | 20.12 10.09 | 20.15 | %6.2 | Eksik |
| 7 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %6.2 | Eksik |
| 8 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %6.1 | Eksik |
| 9 | 202612201630-calcio-lecco-1912-ac-renate | 20.12 10.09 | 19.30 | %6.1 | Eksik |
| 10 | 202612202030-santa-clara-guimaraes | 20.12 12.26 | 23.30 | %6.0 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %4.8 | Eksik |
| 2 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %4.5 | Eksik |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %4.4 | Eksik |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %4.4 | Tutmadı |
| 5 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %4.4 | Eksik |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %4.3 | Eksik |
| 7 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %4.2 | Eksik |
| 8 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %4.2 | Eksik |
| 9 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %4.1 | Eksik |
| 10 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %3.8 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %21.2 | Eksik |
| 2 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %20.5 | Tuttu |
| 3 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %20.3 | Eksik |
| 4 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %20.3 | Eksik |
| 5 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %19.6 | Eksik |
| 6 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %19.6 | Eksik |
| 7 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %19.5 | Eksik |
| 8 | 202612201900-academia-de-balompie-boliviano-mineros-potosi | 20.12 11.25 | 22.00 | %19.3 | Eksik |
| 9 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.1 | Eksik |
| 10 | 202612201800-sc-uniao-torreense-feirense | 20.12 10.09 | 21.00 | %19.1 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %22.6 | Eksik |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %21.8 | Eksik |
| 3 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %21.4 | Eksik |
| 4 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %21.3 | Eksik |
| 5 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %20.9 | Eksik |
| 6 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %20.3 | Eksik |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %20.0 | Tuttu |
| 8 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %19.5 | Eksik |
| 9 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.2 | Eksik |
| 10 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %18.6 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %20.2 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %20.2 | Eksik |
| 3 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %19.7 | Eksik |
| 4 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %18.9 | Eksik |
| 5 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %18.8 | Eksik |
| 6 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %18.7 | Eksik |
| 7 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %18.7 | Eksik |
| 8 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %18.7 | Eksik |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %17.9 | Eksik |
| 10 | 202612201515-celta-vigo-atletico-madrid | 20.12 10.09 | 18.15 | %17.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %4.5 | Eksik |
| 2 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %4.5 | Eksik |
| 3 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %4.4 | Eksik |
| 4 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %4.3 | Eksik |
| 5 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %4.3 | Eksik |
| 6 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %4.2 | Eksik |
| 7 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %4.2 | Eksik |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %4.1 | Eksik |
| 9 | 202612201900-academia-de-balompie-boliviano-mineros-potosi | 20.12 11.25 | 22.00 | %4.1 | Eksik |
| 10 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %3.7 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.3 | Eksik |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.2 | Eksik |
| 3 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.1 | Eksik |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %6.0 | Eksik |
| 5 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %6.0 | Eksik |
| 6 | 202612201715-merida-ad-cd-extremadura | 20.12 10.09 | 20.15 | %5.9 | Eksik |
| 7 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %5.9 | Eksik |
| 8 | 202612201630-calcio-lecco-1912-ac-renate | 20.12 10.09 | 19.30 | %5.8 | Eksik |
| 9 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %5.8 | Eksik |
| 10 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %75.5 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %57.2 | Eksik |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %51.9 | Eksik |
| 4 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %39.8 | Eksik |
| 5 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %39.6 | Eksik |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %37.4 | Eksik |
| 7 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %35.7 | Eksik |
| 8 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %34.0 | Eksik |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %33.7 | Eksik |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %33.4 | Eksik |

</details>
