# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-20

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 8 | 8 | 3 | 4 / 5 | %80.0 | %37.6 – %96.4 | %91.3 | %43.4 | 0.1679 |
| MS 1 | 3 | 8 | 24 | 6 | 15 / 18 | %83.3 | %60.8 – %94.2 | %86.8 | %43.4 | 0.1300 |
| MS 1 | 5 | 8 | 40 | 9 | 26 / 31 | %83.9 | %67.4 – %92.9 | %83.9 | %43.4 | 0.1251 |
| MS 1 | 10 | 8 | 80 | 20 | 46 / 60 | %76.7 | %64.6 – %85.6 | %78.1 | %43.4 | 0.1613 |
| MS X | 1 | 8 | 8 | 3 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.2 | %24.8 | 0.3135 |
| MS X | 3 | 8 | 24 | 7 | 8 / 17 | %47.1 | %26.2 – %69.0 | %33.1 | %24.8 | 0.2732 |
| MS X | 5 | 8 | 40 | 12 | 11 / 28 | %39.3 | %23.6 – %57.6 | %32.9 | %24.8 | 0.2443 |
| MS X | 10 | 8 | 80 | 21 | 22 / 59 | %37.3 | %26.1 – %50.0 | %31.3 | %24.8 | 0.2403 |
| MS 2 | 1 | 8 | 8 | 0 | 8 / 8 | %100.0 | %67.6 – %100.0 | %90.2 | %31.9 | 0.0123 |
| MS 2 | 3 | 8 | 24 | 3 | 18 / 21 | %85.7 | %65.4 – %95.0 | %84.8 | %31.9 | 0.1129 |
| MS 2 | 5 | 8 | 40 | 5 | 29 / 35 | %82.9 | %67.3 – %91.9 | %80.1 | %31.9 | 0.1287 |
| MS 2 | 10 | 8 | 80 | 13 | 48 / 67 | %71.6 | %59.9 – %81.0 | %70.8 | %31.9 | 0.1765 |
| 2.5 Üst | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %82.1 | %55.6 | 0.2318 |
| 2.5 Üst | 3 | 8 | 24 | 3 | 16 / 21 | %76.2 | %54.9 – %89.4 | %78.3 | %55.6 | 0.1744 |
| 2.5 Üst | 5 | 8 | 40 | 5 | 25 / 35 | %71.4 | %54.9 – %83.7 | %76.4 | %55.6 | 0.2024 |
| 2.5 Üst | 10 | 8 | 80 | 11 | 49 / 69 | %71.0 | %59.4 – %80.4 | %72.6 | %55.6 | 0.1991 |
| KG Var | 1 | 8 | 8 | 1 | 5 / 7 | %71.4 | %35.9 – %91.8 | %68.6 | %57.2 | 0.2109 |
| KG Var | 3 | 8 | 24 | 2 | 13 / 22 | %59.1 | %38.7 – %76.7 | %67.5 | %57.2 | 0.2502 |
| KG Var | 5 | 8 | 40 | 3 | 23 / 37 | %62.2 | %46.1 – %75.9 | %66.7 | %57.2 | 0.2436 |
| KG Var | 10 | 8 | 80 | 12 | 43 / 68 | %63.2 | %51.4 – %73.7 | %64.5 | %57.2 | 0.2323 |
| 2.5 Üst & KG Var | 1 | 8 | 8 | 0 | 6 / 8 | %75.0 | %40.9 – %92.9 | %60.2 | %44.6 | 0.2319 |
| 2.5 Üst & KG Var | 3 | 8 | 24 | 2 | 13 / 22 | %59.1 | %38.7 – %76.7 | %59.1 | %44.6 | 0.2576 |
| 2.5 Üst & KG Var | 5 | 8 | 40 | 4 | 21 / 36 | %58.3 | %42.2 – %72.9 | %58.3 | %44.6 | 0.2405 |
| 2.5 Üst & KG Var | 10 | 8 | 80 | 11 | 37 / 69 | %53.6 | %42.0 – %64.9 | %55.6 | %44.6 | 0.2516 |
| MS 1 & 2.5 Üst | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %73.7 | %27.5 | 0.2009 |
| MS 1 & 2.5 Üst | 3 | 8 | 24 | 4 | 12 / 20 | %60.0 | %38.7 – %78.1 | %66.1 | %27.5 | 0.2363 |
| MS 1 & 2.5 Üst | 5 | 8 | 40 | 6 | 20 / 34 | %58.8 | %42.2 – %73.6 | %62.5 | %27.5 | 0.2356 |
| MS 1 & 2.5 Üst | 10 | 8 | 80 | 13 | 34 / 67 | %50.7 | %39.1 – %62.3 | %55.3 | %27.5 | 0.2351 |
| MS X & 2.5 Üst | 1 | 8 | 8 | 1 | 1 / 7 | %14.3 | %2.6 – %51.3 | %10.6 | %7.5 | 0.1215 |
| MS X & 2.5 Üst | 3 | 8 | 24 | 2 | 1 / 22 | %4.5 | %0.8 – %21.8 | %10.2 | %7.5 | 0.0456 |
| MS X & 2.5 Üst | 5 | 8 | 40 | 4 | 3 / 36 | %8.3 | %2.9 – %21.8 | %9.9 | %7.5 | 0.0745 |
| MS X & 2.5 Üst | 10 | 8 | 80 | 12 | 6 / 68 | %8.8 | %4.1 – %17.9 | %9.3 | %7.5 | 0.0793 |
| MS 2 & 2.5 Üst | 1 | 8 | 8 | 2 | 6 / 6 | %100.0 | %61.0 – %100.0 | %69.3 | %20.6 | 0.1036 |
| MS 2 & 2.5 Üst | 3 | 8 | 24 | 4 | 14 / 20 | %70.0 | %48.1 – %85.5 | %60.0 | %20.6 | 0.1990 |
| MS 2 & 2.5 Üst | 5 | 8 | 40 | 6 | 22 / 34 | %64.7 | %47.9 – %78.5 | %54.9 | %20.6 | 0.2230 |
| MS 2 & 2.5 Üst | 10 | 8 | 80 | 11 | 32 / 69 | %46.4 | %35.1 – %58.0 | %45.7 | %20.6 | 0.2189 |
| İY 1 | 1 | 8 | 8 | 4 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %36.3 | 0.4033 |
| İY 1 | 3 | 8 | 24 | 6 | 11 / 18 | %61.1 | %38.6 – %79.7 | %67.1 | %36.3 | 0.2467 |
| İY 1 | 5 | 8 | 40 | 9 | 21 / 31 | %67.7 | %50.1 – %81.4 | %64.3 | %36.3 | 0.2330 |
| İY 1 | 10 | 8 | 80 | 21 | 37 / 59 | %62.7 | %50.0 – %73.9 | %59.4 | %36.3 | 0.2387 |
| İY X | 1 | 8 | 8 | 1 | 5 / 7 | %71.4 | %35.9 – %91.8 | %50.4 | %34.7 | 0.2358 |
| İY X | 3 | 8 | 24 | 7 | 9 / 17 | %52.9 | %31.0 – %73.8 | %49.1 | %34.7 | 0.2359 |
| İY X | 5 | 8 | 40 | 14 | 12 / 26 | %46.2 | %28.8 – %64.5 | %48.4 | %34.7 | 0.2335 |
| İY X | 10 | 8 | 80 | 26 | 25 / 54 | %46.3 | %33.7 – %59.4 | %47.1 | %34.7 | 0.2437 |
| İY 2 | 1 | 8 | 8 | 0 | 7 / 8 | %87.5 | %52.9 – %97.8 | %71.5 | %28.9 | 0.1550 |
| İY 2 | 3 | 8 | 24 | 2 | 17 / 22 | %77.3 | %56.6 – %89.9 | %64.5 | %28.9 | 0.1953 |
| İY 2 | 5 | 8 | 40 | 5 | 24 / 35 | %68.6 | %52.0 – %81.4 | %60.1 | %28.9 | 0.2076 |
| İY 2 | 10 | 8 | 80 | 15 | 38 / 65 | %58.5 | %46.3 – %69.6 | %52.9 | %28.9 | 0.2188 |
| İY 1.5 Üst | 1 | 8 | 8 | 2 | 2 / 6 | %33.3 | %9.7 – %70.0 | %59.4 | %38.3 | 0.2841 |
| İY 1.5 Üst | 3 | 8 | 24 | 4 | 10 / 20 | %50.0 | %29.9 – %70.1 | %55.6 | %38.3 | 0.2499 |
| İY 1.5 Üst | 5 | 8 | 40 | 7 | 13 / 33 | %39.4 | %24.7 – %56.3 | %53.6 | %38.3 | 0.2446 |
| İY 1.5 Üst | 10 | 8 | 80 | 13 | 29 / 67 | %43.3 | %32.1 – %55.2 | %50.3 | %38.3 | 0.2503 |
| İY KG Var | 1 | 8 | 8 | 3 | 1 / 5 | %20.0 | %3.6 – %62.4 | %30.2 | %20.9 | 0.1848 |
| İY KG Var | 3 | 8 | 24 | 5 | 2 / 19 | %10.5 | %2.9 – %31.4 | %29.3 | %20.9 | 0.1400 |
| İY KG Var | 5 | 8 | 40 | 7 | 6 / 33 | %18.2 | %8.6 – %34.4 | %28.9 | %20.9 | 0.1626 |
| İY KG Var | 10 | 8 | 80 | 14 | 11 / 66 | %16.7 | %9.6 – %27.4 | %27.1 | %20.9 | 0.1520 |
| İki Yarıda KG Var | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %12.5 | %5.6 | 0.0163 |
| İki Yarıda KG Var | 3 | 8 | 24 | 5 | 1 / 19 | %5.3 | %0.9 – %24.6 | %11.7 | %5.6 | 0.0576 |
| İki Yarıda KG Var | 5 | 8 | 40 | 7 | 2 / 33 | %6.1 | %1.7 – %19.6 | %11.4 | %5.6 | 0.0596 |
| İki Yarıda KG Var | 10 | 8 | 80 | 15 | 4 / 65 | %6.2 | %2.4 – %14.8 | %10.1 | %5.6 | 0.0601 |
| 5.5 Üst | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %27.9 | %8.1 | 0.0798 |
| 5.5 Üst | 3 | 8 | 24 | 3 | 6 / 21 | %28.6 | %13.8 – %50.0 | %23.4 | %8.1 | 0.2084 |
| 5.5 Üst | 5 | 8 | 40 | 5 | 7 / 35 | %20.0 | %10.0 – %35.9 | %21.4 | %8.1 | 0.1571 |
| 5.5 Üst | 10 | 8 | 80 | 11 | 13 / 69 | %18.8 | %11.4 – %29.6 | %18.0 | %8.1 | 0.1497 |
| İY 1 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %15.8 | — |
| İY 1 & İY 1.5 Üst | 3 | 1 | 3 | 2 | 0 / 1 | %0.0 | %0.0 – %79.3 | %40.1 | %15.8 | 0.1610 |
| İY 1 & İY 1.5 Üst | 5 | 1 | 5 | 2 | 0 / 3 | %0.0 | %0.0 – %56.2 | %36.4 | %15.8 | 0.1334 |
| İY 1 & İY 1.5 Üst | 10 | 1 | 10 | 4 | 1 / 6 | %16.7 | %3.0 – %56.4 | %33.7 | %15.8 | 0.1803 |
| İY X & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %7.9 | — |
| İY X & İY 1.5 Üst | 3 | 1 | 3 | 1 | 0 / 2 | %0.0 | %0.0 – %65.8 | %15.2 | %7.9 | 0.0232 |
| İY X & İY 1.5 Üst | 5 | 1 | 5 | 1 | 0 / 4 | %0.0 | %0.0 – %49.0 | %15.2 | %7.9 | 0.0230 |
| İY X & İY 1.5 Üst | 10 | 1 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %14.9 | %7.9 | 0.0223 |
| İY 2 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %7.9 | — |
| İY 2 & İY 1.5 Üst | 3 | 1 | 3 | 1 | 1 / 2 | %50.0 | %9.5 – %90.5 | %26.4 | %7.9 | 0.3087 |
| İY 2 & İY 1.5 Üst | 5 | 1 | 5 | 1 | 2 / 4 | %50.0 | %15.0 – %85.0 | %25.2 | %7.9 | 0.3235 |
| İY 2 & İY 1.5 Üst | 10 | 1 | 10 | 3 | 2 / 7 | %28.6 | %8.2 – %64.1 | %22.9 | %7.9 | 0.2015 |
| İY/MS 1/1 | 1 | 8 | 8 | 4 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %26.2 | 0.3836 |
| İY/MS 1/1 | 3 | 8 | 24 | 6 | 11 / 18 | %61.1 | %38.6 – %79.7 | %64.6 | %26.2 | 0.2451 |
| İY/MS 1/1 | 5 | 8 | 40 | 8 | 18 / 32 | %56.2 | %39.3 – %71.8 | %60.8 | %26.2 | 0.2476 |
| İY/MS 1/1 | 10 | 8 | 80 | 21 | 30 / 59 | %50.8 | %38.4 – %63.2 | %55.6 | %26.2 | 0.2434 |
| İY/MS 1/0 | 1 | 8 | 8 | 3 | 0 / 5 | %0.0 | %0.0 – %43.4 | %6.4 | %6.6 | 0.0040 |
| İY/MS 1/0 | 3 | 8 | 24 | 7 | 0 / 17 | %0.0 | %0.0 – %18.4 | %6.3 | %6.6 | 0.0040 |
| İY/MS 1/0 | 5 | 8 | 40 | 10 | 0 / 30 | %0.0 | %0.0 – %11.4 | %6.3 | %6.6 | 0.0039 |
| İY/MS 1/0 | 10 | 8 | 80 | 19 | 3 / 61 | %4.9 | %1.7 – %13.5 | %6.2 | %6.6 | 0.0470 |
| İY/MS 1/2 | 1 | 8 | 8 | 2 | 1 / 6 | %16.7 | %3.0 – %56.4 | %4.8 | %3.6 | 0.1533 |
| İY/MS 1/2 | 3 | 8 | 24 | 4 | 1 / 20 | %5.0 | %0.9 – %23.6 | %4.5 | %3.6 | 0.0474 |
| İY/MS 1/2 | 5 | 8 | 40 | 6 | 2 / 34 | %5.9 | %1.6 – %19.1 | %4.4 | %3.6 | 0.0556 |
| İY/MS 1/2 | 10 | 8 | 80 | 12 | 3 / 68 | %4.4 | %1.5 – %12.2 | %4.1 | %3.6 | 0.0420 |
| İY/MS 0/1 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %22.4 | %14.6 | 0.0502 |
| İY/MS 0/1 | 3 | 8 | 24 | 3 | 5 / 21 | %23.8 | %10.6 – %45.1 | %21.4 | %14.6 | 0.1841 |
| İY/MS 0/1 | 5 | 8 | 40 | 9 | 8 / 31 | %25.8 | %13.7 – %43.2 | %20.9 | %14.6 | 0.1956 |
| İY/MS 0/1 | 10 | 8 | 80 | 20 | 13 / 60 | %21.7 | %13.1 – %33.6 | %20.2 | %14.6 | 0.1714 |
| İY/MS 0/0 | 1 | 8 | 8 | 0 | 3 / 8 | %37.5 | %13.7 – %69.4 | %23.2 | %11.5 | 0.2517 |
| İY/MS 0/0 | 3 | 8 | 24 | 8 | 4 / 16 | %25.0 | %10.2 – %49.5 | %22.2 | %11.5 | 0.1829 |
| İY/MS 0/0 | 5 | 8 | 40 | 16 | 4 / 24 | %16.7 | %6.7 – %35.9 | %21.7 | %11.5 | 0.1367 |
| İY/MS 0/0 | 10 | 8 | 80 | 25 | 10 / 55 | %18.2 | %10.2 – %30.3 | %20.2 | %11.5 | 0.1480 |
| İY/MS 0/2 | 1 | 8 | 8 | 1 | 0 / 7 | %0.0 | %0.0 – %35.4 | %22.8 | %8.6 | 0.0519 |
| İY/MS 0/2 | 3 | 8 | 24 | 6 | 3 / 18 | %16.7 | %5.8 – %39.2 | %21.9 | %8.6 | 0.1421 |
| İY/MS 0/2 | 5 | 8 | 40 | 8 | 6 / 32 | %18.8 | %8.9 – %35.3 | %21.2 | %8.6 | 0.1532 |
| İY/MS 0/2 | 10 | 8 | 80 | 16 | 12 / 64 | %18.8 | %11.1 – %30.0 | %20.1 | %8.6 | 0.1529 |
| İY/MS 2/1 | 1 | 8 | 8 | 3 | 0 / 5 | %0.0 | %0.0 – %43.4 | %4.6 | %2.6 | 0.0021 |
| İY/MS 2/1 | 3 | 8 | 24 | 7 | 0 / 17 | %0.0 | %0.0 – %18.4 | %4.5 | %2.6 | 0.0021 |
| İY/MS 2/1 | 5 | 8 | 40 | 11 | 0 / 29 | %0.0 | %0.0 – %11.7 | %4.4 | %2.6 | 0.0020 |
| İY/MS 2/1 | 10 | 8 | 80 | 19 | 3 / 61 | %4.9 | %1.7 – %13.5 | %4.2 | %2.6 | 0.0471 |
| İY/MS 2/0 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.2 | %6.7 | 0.0038 |
| İY/MS 2/0 | 3 | 8 | 24 | 7 | 2 / 17 | %11.8 | %3.3 – %34.3 | %6.1 | %6.7 | 0.1071 |
| İY/MS 2/0 | 5 | 8 | 40 | 9 | 2 / 31 | %6.5 | %1.8 – %20.7 | %6.0 | %6.7 | 0.0603 |
| İY/MS 2/0 | 10 | 8 | 80 | 20 | 4 / 60 | %6.7 | %2.6 – %15.9 | %5.9 | %6.7 | 0.0623 |
| İY/MS 2/2 | 1 | 8 | 8 | 0 | 7 / 8 | %87.5 | %52.9 – %97.8 | %69.6 | %19.6 | 0.1636 |
| İY/MS 2/2 | 3 | 8 | 24 | 2 | 15 / 22 | %68.2 | %47.3 – %83.6 | %61.7 | %19.6 | 0.2161 |
| İY/MS 2/2 | 5 | 8 | 40 | 5 | 21 / 35 | %60.0 | %43.6 – %74.4 | %56.7 | %19.6 | 0.2181 |
| İY/MS 2/2 | 10 | 8 | 80 | 15 | 32 / 65 | %49.2 | %37.5 – %61.1 | %48.3 | %19.6 | 0.2185 |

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
| 9 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %75.9 | Tuttu |
| 10 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %75.9 | Tuttu |

</details>

<details><summary>MS X • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %33.0 | Tutmadı |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %32.6 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %32.3 | Eksik |
| 4 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %31.9 | Tuttu |
| 5 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %31.8 | Tutmadı |
| 6 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %31.8 | Eksik |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %31.6 | Tuttu |
| 8 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %31.2 | Tutmadı |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %31.1 | Tutmadı |
| 10 | 202612201130-dolomiti-bellunesi-us-pergolettese-crema | 20.12 03.38 | 14.30 | %30.8 | Eksik |

</details>

<details><summary>MS 2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %93.3 | Tuttu |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %91.2 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %91.0 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %87.8 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %87.2 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %81.6 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %75.3 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %66.9 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %61.3 | Tutmadı |
| 10 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %59.7 | Tuttu |

</details>

<details><summary>2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %82.0 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %72.8 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %71.4 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %71.4 | Tutmadı |
| 5 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %70.5 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %70.5 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %69.9 | Tuttu |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %69.0 | Tuttu |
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
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %66.0 | Tuttu |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %65.9 | Tuttu |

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
| 8 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %57.8 | Tutmadı |
| 9 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %57.7 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %57.0 | Tuttu |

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
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.7 | Tuttu |
| 9 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %54.2 | Tuttu |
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
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.6 | Tuttu |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %9.9 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %64.2 | Eksik |
| 2 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %50.7 | Tuttu |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %49.3 | Tuttu |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.3 | Tutmadı |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.4 | Tuttu |
| 6 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %39.0 | Tuttu |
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
| 10 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.9 | Tuttu |

</details>

<details><summary>İY X • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %50.4 | Tuttu |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %48.5 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %48.5 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %48.4 | Eksik |
| 5 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %46.9 | Tutmadı |
| 6 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %46.7 | Tutmadı |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %46.6 | Tuttu |
| 8 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %46.0 | Tuttu |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %45.7 | Tuttu |
| 10 | 202612201130-dolomiti-bellunesi-us-pergolettese-crema | 20.12 03.38 | 14.30 | %45.5 | Eksik |

</details>

<details><summary>İY 2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %77.1 | Tuttu |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %73.8 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %73.5 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %68.7 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %68.0 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %60.6 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %53.6 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %49.3 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %46.7 | Tutmadı |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.8 | Tuttu |

</details>

<details><summary>İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %60.1 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %49.1 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.9 | Tutmadı |
| 4 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %48.7 | Tutmadı |
| 5 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %48.7 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %48.3 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %47.5 | Tutmadı |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %47.2 | Tutmadı |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %47.1 | Tutmadı |
| 10 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %46.9 | Tuttu |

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
| 8 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %28.5 | Tutmadı |
| 9 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %28.4 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %28.0 | Tutmadı |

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
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %10.9 | Tutmadı |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %10.6 | Tutmadı |

</details>

<details><summary>5.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %27.7 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %16.5 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %16.0 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %15.7 | Tutmadı |
| 5 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %15.4 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %15.4 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %14.9 | Tutmadı |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %14.2 | Tutmadı |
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
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %30.4 | Tuttu |
| 9 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %29.8 | Tutmadı |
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
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %14.5 | Tutmadı |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %14.3 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %35.6 | Eksik |
| 2 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %26.7 | Tutmadı |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %26.1 | Tuttu |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %26.1 | Tutmadı |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %22.0 | Tuttu |
| 6 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %19.9 | Tutmadı |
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
| 10 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %51.6 | Tutmadı |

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
| 9 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.3 | Tutmadı |
| 10 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %6.3 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %4.8 | Tutmadı |
| 2 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %4.4 | Tutmadı |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %4.4 | Tutmadı |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %4.4 | Tutmadı |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %4.3 | Tutmadı |
| 6 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %4.3 | Tutmadı |
| 7 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %4.3 | Eksik |
| 8 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %4.2 | Tutmadı |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %4.2 | Tutmadı |
| 10 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %4.1 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201315-neftchi-baku-pfc-gabala-fk | 20.12 04.29 | 16.15 | %21.7 | Eksik |
| 2 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %21.2 | Tuttu |
| 3 | 202612201345-olympique-lyonnais-as-nancy | 20.12 08.55 | 16.45 | %20.7 | Tutmadı |
| 4 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %20.6 | Eksik |
| 5 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %20.5 | Tuttu |
| 6 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %20.3 | Tutmadı |
| 7 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %20.3 | Eksik |
| 8 | 202612201300-aek-larnaca-nea-salamis | 20.12 08.39 | 16.00 | %20.2 | Tutmadı |
| 9 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %20.0 | Tutmadı |
| 10 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %20.0 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %22.6 | Tutmadı |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %21.8 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %21.3 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %20.9 | Eksik |
| 5 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %20.3 | Tutmadı |
| 6 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %20.0 | Tuttu |
| 7 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %19.9 | Tutmadı |
| 8 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %19.5 | Tutmadı |
| 9 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %19.4 | Tutmadı |
| 10 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.2 | Tutmadı |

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
| 7 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %18.9 | Tutmadı |
| 8 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %18.8 | Eksik |
| 9 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %18.7 | Tutmadı |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %18.6 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %4.5 | Tutmadı |
| 2 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %4.5 | Tutmadı |
| 3 | 202612201115-nec-ado-den-haag | 20.12 03.38 | 14.15 | %4.4 | Tutmadı |
| 4 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %4.4 | Eksik |
| 5 | 202612201500-sint-truidense-kortrijk | 20.12 10.09 | 18.00 | %4.4 | Tutmadı |
| 6 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %4.4 | Tutmadı |
| 7 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %4.3 | Eksik |
| 8 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %4.3 | Tutmadı |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %4.2 | Tutmadı |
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
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %75.5 | Tuttu |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %71.8 | Tuttu |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %71.5 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %66.1 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %65.3 | Tuttu |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %57.2 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %49.6 | Tuttu |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %43.5 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %39.6 | Tutmadı |
| 10 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %35.8 | Tuttu |

</details>

## 18.00 • 2026-12-12 – 2026-12-20

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 9 | 9 | 1 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %42.0 | 0.0169 |
| MS 1 | 3 | 9 | 27 | 5 | 19 / 22 | %86.4 | %66.7 – %95.3 | %83.6 | %42.0 | 0.1136 |
| MS 1 | 5 | 9 | 45 | 8 | 31 / 37 | %83.8 | %68.9 – %92.3 | %80.9 | %42.0 | 0.1208 |
| MS 1 | 10 | 9 | 90 | 18 | 54 / 72 | %75.0 | %63.9 – %83.6 | %74.3 | %42.0 | 0.1550 |
| MS X | 1 | 9 | 9 | 2 | 3 / 7 | %42.9 | %15.8 – %75.0 | %33.1 | %25.1 | 0.2722 |
| MS X | 3 | 9 | 27 | 7 | 10 / 20 | %50.0 | %29.9 – %70.1 | %32.0 | %25.1 | 0.2911 |
| MS X | 5 | 9 | 45 | 11 | 16 / 34 | %47.1 | %31.5 – %63.3 | %31.2 | %25.1 | 0.2776 |
| MS X | 10 | 9 | 90 | 15 | 29 / 75 | %38.7 | %28.5 – %50.0 | %29.7 | %25.1 | 0.2445 |
| MS 2 | 1 | 9 | 9 | 0 | 9 / 9 | %100.0 | %70.1 – %100.0 | %89.1 | %32.9 | 0.0158 |
| MS 2 | 3 | 9 | 27 | 3 | 21 / 24 | %87.5 | %69.0 – %95.7 | %83.1 | %32.9 | 0.1074 |
| MS 2 | 5 | 9 | 45 | 6 | 31 / 39 | %79.5 | %64.5 – %89.2 | %77.7 | %32.9 | 0.1355 |
| MS 2 | 10 | 9 | 90 | 16 | 49 / 74 | %66.2 | %54.9 – %76.0 | %67.6 | %32.9 | 0.1869 |
| 2.5 Üst | 1 | 9 | 9 | 1 | 6 / 8 | %75.0 | %40.9 – %92.9 | %81.5 | %55.3 | 0.1843 |
| 2.5 Üst | 3 | 9 | 27 | 4 | 16 / 23 | %69.6 | %49.1 – %84.4 | %78.7 | %55.3 | 0.2092 |
| 2.5 Üst | 5 | 9 | 45 | 5 | 26 / 40 | %65.0 | %49.5 – %77.9 | %76.2 | %55.3 | 0.2299 |
| 2.5 Üst | 10 | 9 | 90 | 12 | 53 / 78 | %67.9 | %57.0 – %77.3 | %73.0 | %55.3 | 0.2167 |
| KG Var | 1 | 9 | 9 | 2 | 3 / 7 | %42.9 | %15.8 – %75.0 | %71.4 | %53.2 | 0.3199 |
| KG Var | 3 | 9 | 27 | 5 | 14 / 22 | %63.6 | %43.0 – %80.3 | %68.8 | %53.2 | 0.2410 |
| KG Var | 5 | 9 | 45 | 7 | 20 / 38 | %52.6 | %37.3 – %67.5 | %67.4 | %53.2 | 0.2658 |
| KG Var | 10 | 9 | 90 | 12 | 51 / 78 | %65.4 | %54.3 – %75.0 | %65.0 | %53.2 | 0.2328 |
| 2.5 Üst & KG Var | 1 | 9 | 9 | 2 | 4 / 7 | %57.1 | %25.0 – %84.2 | %63.6 | %40.0 | 0.2654 |
| 2.5 Üst & KG Var | 3 | 9 | 27 | 5 | 9 / 22 | %40.9 | %23.3 – %61.3 | %61.0 | %40.0 | 0.2798 |
| 2.5 Üst & KG Var | 5 | 9 | 45 | 7 | 16 / 38 | %42.1 | %27.9 – %57.8 | %59.3 | %40.0 | 0.2723 |
| 2.5 Üst & KG Var | 10 | 9 | 90 | 11 | 39 / 79 | %49.4 | %38.6 – %60.2 | %56.1 | %40.0 | 0.2590 |
| MS 1 & 2.5 Üst | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %70.7 | %26.3 | 0.2211 |
| MS 1 & 2.5 Üst | 3 | 9 | 27 | 3 | 13 / 24 | %54.2 | %35.1 – %72.1 | %64.1 | %26.3 | 0.2387 |
| MS 1 & 2.5 Üst | 5 | 9 | 45 | 6 | 22 / 39 | %56.4 | %41.0 – %70.7 | %60.0 | %26.3 | 0.2324 |
| MS 1 & 2.5 Üst | 10 | 9 | 90 | 14 | 39 / 76 | %51.3 | %40.3 – %62.2 | %53.0 | %26.3 | 0.2264 |
| MS X & 2.5 Üst | 1 | 9 | 9 | 3 | 2 / 6 | %33.3 | %9.7 – %70.0 | %11.6 | %7.1 | 0.2693 |
| MS X & 2.5 Üst | 3 | 9 | 27 | 5 | 3 / 22 | %13.6 | %4.7 – %33.3 | %10.5 | %7.1 | 0.1160 |
| MS X & 2.5 Üst | 5 | 9 | 45 | 7 | 6 / 38 | %15.8 | %7.4 – %30.4 | %10.0 | %7.1 | 0.1336 |
| MS X & 2.5 Üst | 10 | 9 | 90 | 14 | 9 / 76 | %11.8 | %6.4 – %21.0 | %9.2 | %7.1 | 0.1022 |
| MS 2 & 2.5 Üst | 1 | 9 | 9 | 2 | 6 / 7 | %85.7 | %48.7 – %97.4 | %69.9 | %21.8 | 0.1382 |
| MS 2 & 2.5 Üst | 3 | 9 | 27 | 5 | 15 / 22 | %68.2 | %47.3 – %83.6 | %59.9 | %21.8 | 0.1854 |
| MS 2 & 2.5 Üst | 5 | 9 | 45 | 8 | 24 / 37 | %64.9 | %48.8 – %78.2 | %54.2 | %21.8 | 0.2129 |
| MS 2 & 2.5 Üst | 10 | 9 | 90 | 12 | 40 / 78 | %51.3 | %40.4 – %62.1 | %44.1 | %21.8 | 0.2233 |
| İY 1 | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %37.2 | 0.2428 |
| İY 1 | 3 | 9 | 27 | 4 | 16 / 23 | %69.6 | %49.1 – %84.4 | %64.0 | %37.2 | 0.2236 |
| İY 1 | 5 | 9 | 45 | 9 | 23 / 36 | %63.9 | %47.6 – %77.5 | %61.4 | %37.2 | 0.2363 |
| İY 1 | 10 | 9 | 90 | 18 | 42 / 72 | %58.3 | %46.8 – %69.0 | %56.0 | %37.2 | 0.2360 |
| İY X | 1 | 9 | 9 | 0 | 4 / 9 | %44.4 | %18.9 – %73.3 | %49.1 | %34.0 | 0.2341 |
| İY X | 3 | 9 | 27 | 5 | 10 / 22 | %45.5 | %26.9 – %65.3 | %47.8 | %34.0 | 0.2372 |
| İY X | 5 | 9 | 45 | 12 | 13 / 33 | %39.4 | %24.7 – %56.3 | %46.9 | %34.0 | 0.2365 |
| İY X | 10 | 9 | 90 | 20 | 28 / 70 | %40.0 | %29.3 – %51.7 | %45.2 | %34.0 | 0.2342 |
| İY 2 | 1 | 9 | 9 | 0 | 9 / 9 | %100.0 | %70.1 – %100.0 | %70.4 | %28.8 | 0.0952 |
| İY 2 | 3 | 9 | 27 | 2 | 20 / 25 | %80.0 | %60.9 – %91.1 | %62.9 | %28.8 | 0.1963 |
| İY 2 | 5 | 9 | 45 | 7 | 25 / 38 | %65.8 | %49.9 – %78.8 | %58.3 | %28.8 | 0.2135 |
| İY 2 | 10 | 9 | 90 | 17 | 40 / 73 | %54.8 | %43.4 – %65.7 | %50.2 | %28.8 | 0.2258 |
| İY 1.5 Üst | 1 | 9 | 9 | 1 | 3 / 8 | %37.5 | %13.7 – %69.4 | %58.4 | %34.7 | 0.2772 |
| İY 1.5 Üst | 3 | 9 | 27 | 3 | 12 / 24 | %50.0 | %31.4 – %68.6 | %55.3 | %34.7 | 0.2503 |
| İY 1.5 Üst | 5 | 9 | 45 | 5 | 16 / 40 | %40.0 | %26.3 – %55.4 | %53.4 | %34.7 | 0.2514 |
| İY 1.5 Üst | 10 | 9 | 90 | 13 | 33 / 77 | %42.9 | %32.4 – %54.0 | %50.6 | %34.7 | 0.2488 |
| İY KG Var | 1 | 9 | 9 | 2 | 2 / 7 | %28.6 | %8.2 – %64.1 | %32.4 | %15.9 | 0.2176 |
| İY KG Var | 3 | 9 | 27 | 5 | 5 / 22 | %22.7 | %10.1 – %43.4 | %30.9 | %15.9 | 0.1831 |
| İY KG Var | 5 | 9 | 45 | 8 | 8 / 37 | %21.6 | %11.4 – %37.2 | %29.8 | %15.9 | 0.1754 |
| İY KG Var | 10 | 9 | 90 | 11 | 17 / 79 | %21.5 | %13.9 – %31.8 | %27.7 | %15.9 | 0.1704 |
| İki Yarıda KG Var | 1 | 9 | 9 | 2 | 1 / 7 | %14.3 | %2.6 – %51.3 | %14.1 | %4.8 | 0.1202 |
| İki Yarıda KG Var | 3 | 9 | 27 | 6 | 3 / 21 | %14.3 | %5.0 – %34.6 | %12.9 | %4.8 | 0.1244 |
| İki Yarıda KG Var | 5 | 9 | 45 | 8 | 3 / 37 | %8.1 | %2.8 – %21.3 | %12.0 | %4.8 | 0.0759 |
| İki Yarıda KG Var | 10 | 9 | 90 | 11 | 5 / 79 | %6.3 | %2.7 – %14.0 | %10.5 | %4.8 | 0.0615 |
| 5.5 Üst | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %26.8 | %7.9 | 0.1392 |
| 5.5 Üst | 3 | 9 | 27 | 4 | 5 / 23 | %21.7 | %9.7 – %41.9 | %23.5 | %7.9 | 0.1696 |
| 5.5 Üst | 5 | 9 | 45 | 5 | 7 / 40 | %17.5 | %8.7 – %32.0 | %20.9 | %7.9 | 0.1410 |
| 5.5 Üst | 10 | 9 | 90 | 14 | 13 / 76 | %17.1 | %10.3 – %27.1 | %18.1 | %7.9 | 0.1420 |
| İY 1 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %20.0 | — |
| İY 1 & İY 1.5 Üst | 3 | 1 | 3 | 2 | 0 / 1 | %0.0 | %0.0 – %79.3 | %35.3 | %20.0 | 0.1245 |
| İY 1 & İY 1.5 Üst | 5 | 1 | 5 | 2 | 1 / 3 | %33.3 | %6.1 – %79.2 | %31.9 | %20.0 | 0.2325 |
| İY 1 & İY 1.5 Üst | 10 | 1 | 10 | 3 | 3 / 7 | %42.9 | %15.8 – %75.0 | %27.6 | %20.0 | 0.2738 |
| İY X & İY 1.5 Üst | 1 | 1 | 1 | 0 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %3.3 | 0.0233 |
| İY X & İY 1.5 Üst | 3 | 1 | 3 | 2 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.3 | %3.3 | 0.0233 |
| İY X & İY 1.5 Üst | 5 | 1 | 5 | 2 | 0 / 3 | %0.0 | %0.0 – %56.2 | %14.7 | %3.3 | 0.0216 |
| İY X & İY 1.5 Üst | 10 | 1 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %14.0 | %3.3 | 0.1117 |
| İY 2 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %3.3 | — |
| İY 2 & İY 1.5 Üst | 3 | 1 | 3 | 1 | 1 / 2 | %50.0 | %9.5 – %90.5 | %24.0 | %3.3 | 0.3383 |
| İY 2 & İY 1.5 Üst | 5 | 1 | 5 | 1 | 1 / 4 | %25.0 | %4.6 – %69.9 | %21.9 | %3.3 | 0.1886 |
| İY 2 & İY 1.5 Üst | 10 | 1 | 10 | 4 | 1 / 6 | %16.7 | %3.0 – %56.4 | %19.2 | %3.3 | 0.1322 |
| İY/MS 1/1 | 1 | 9 | 9 | 1 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %27.1 | 0.2415 |
| İY/MS 1/1 | 3 | 9 | 27 | 4 | 15 / 23 | %65.2 | %44.9 – %81.2 | %61.1 | %27.1 | 0.2398 |
| İY/MS 1/1 | 5 | 9 | 45 | 10 | 20 / 35 | %57.1 | %40.9 – %72.0 | %58.5 | %27.1 | 0.2440 |
| İY/MS 1/1 | 10 | 9 | 90 | 18 | 34 / 72 | %47.2 | %36.1 – %58.6 | %51.4 | %27.1 | 0.2289 |
| İY/MS 1/0 | 1 | 9 | 9 | 3 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.3 | %6.4 | 0.0040 |
| İY/MS 1/0 | 3 | 9 | 27 | 5 | 1 / 22 | %4.5 | %0.8 – %21.8 | %6.3 | %6.4 | 0.0438 |
| İY/MS 1/0 | 5 | 9 | 45 | 9 | 2 / 36 | %5.6 | %1.5 – %18.1 | %6.2 | %6.4 | 0.0525 |
| İY/MS 1/0 | 10 | 9 | 90 | 22 | 4 / 68 | %5.9 | %2.3 – %14.2 | %6.1 | %6.4 | 0.0555 |
| İY/MS 1/2 | 1 | 9 | 9 | 3 | 2 / 6 | %33.3 | %9.7 – %70.0 | %4.8 | %3.7 | 0.3031 |
| İY/MS 1/2 | 3 | 9 | 27 | 6 | 2 / 21 | %9.5 | %2.7 – %28.9 | %4.6 | %3.7 | 0.0881 |
| İY/MS 1/2 | 5 | 9 | 45 | 8 | 3 / 37 | %8.1 | %2.8 – %21.3 | %4.4 | %3.7 | 0.0755 |
| İY/MS 1/2 | 10 | 9 | 90 | 15 | 4 / 75 | %5.3 | %2.1 – %12.9 | %4.1 | %3.7 | 0.0503 |
| İY/MS 0/1 | 1 | 9 | 9 | 0 | 3 / 9 | %33.3 | %12.1 – %64.6 | %21.7 | %12.3 | 0.2397 |
| İY/MS 0/1 | 3 | 9 | 27 | 4 | 8 / 23 | %34.8 | %18.8 – %55.1 | %21.1 | %12.3 | 0.2478 |
| İY/MS 0/1 | 5 | 9 | 45 | 9 | 10 / 36 | %27.8 | %15.8 – %44.0 | %20.7 | %12.3 | 0.2044 |
| İY/MS 0/1 | 10 | 9 | 90 | 20 | 18 / 70 | %25.7 | %16.9 – %37.0 | %19.8 | %12.3 | 0.1937 |
| İY/MS 0/0 | 1 | 9 | 9 | 0 | 1 / 9 | %11.1 | %2.0 – %43.5 | %22.1 | %11.6 | 0.1089 |
| İY/MS 0/0 | 3 | 9 | 27 | 6 | 3 / 21 | %14.3 | %5.0 – %34.6 | %20.9 | %11.6 | 0.1256 |
| İY/MS 0/0 | 5 | 9 | 45 | 12 | 4 / 33 | %12.1 | %4.8 – %27.3 | %20.1 | %11.6 | 0.1115 |
| İY/MS 0/0 | 10 | 9 | 90 | 18 | 10 / 72 | %13.9 | %7.7 – %23.7 | %18.6 | %11.6 | 0.1197 |
| İY/MS 0/2 | 1 | 9 | 9 | 1 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.5 | %10.1 | 0.1194 |
| İY/MS 0/2 | 3 | 9 | 27 | 7 | 4 / 20 | %20.0 | %8.1 – %41.6 | %21.5 | %10.1 | 0.1629 |
| İY/MS 0/2 | 5 | 9 | 45 | 10 | 7 / 35 | %20.0 | %10.0 – %35.9 | %20.8 | %10.1 | 0.1613 |
| İY/MS 0/2 | 10 | 9 | 90 | 21 | 14 / 69 | %20.3 | %12.5 – %31.2 | %19.4 | %10.1 | 0.1620 |
| İY/MS 2/1 | 1 | 9 | 9 | 1 | 0 / 8 | %0.0 | %0.0 – %32.4 | %4.7 | %2.7 | 0.0022 |
| İY/MS 2/1 | 3 | 9 | 27 | 3 | 1 / 24 | %4.2 | %0.7 – %20.2 | %4.6 | %2.7 | 0.0405 |
| İY/MS 2/1 | 5 | 9 | 45 | 6 | 2 / 39 | %5.1 | %1.4 – %16.9 | %4.4 | %2.7 | 0.0490 |
| İY/MS 2/1 | 10 | 9 | 90 | 16 | 2 / 74 | %2.7 | %0.7 – %9.3 | %4.2 | %2.7 | 0.0265 |
| İY/MS 2/0 | 1 | 9 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.1 | %6.7 | 0.0038 |
| İY/MS 2/0 | 3 | 9 | 27 | 5 | 2 / 22 | %9.1 | %2.5 – %27.8 | %6.1 | %6.7 | 0.0836 |
| İY/MS 2/0 | 5 | 9 | 45 | 10 | 4 / 35 | %11.4 | %4.5 – %26.0 | %6.0 | %6.7 | 0.1039 |
| İY/MS 2/0 | 10 | 9 | 90 | 21 | 6 / 69 | %8.7 | %4.0 – %17.7 | %5.9 | %6.7 | 0.0802 |
| İY/MS 2/2 | 1 | 9 | 9 | 0 | 8 / 9 | %88.9 | %56.5 – %98.0 | %68.2 | %19.5 | 0.1218 |
| İY/MS 2/2 | 3 | 9 | 27 | 2 | 17 / 25 | %68.0 | %48.4 – %82.8 | %59.8 | %19.5 | 0.2166 |
| İY/MS 2/2 | 5 | 9 | 45 | 7 | 21 / 38 | %55.3 | %39.7 – %69.9 | %54.4 | %19.5 | 0.2126 |
| İY/MS 2/2 | 10 | 9 | 90 | 19 | 31 / 71 | %43.7 | %32.7 – %55.2 | %45.3 | %19.5 | 0.2080 |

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
| 8 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %75.9 | Tuttu |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %75.1 | Tuttu |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %71.4 | Tuttu |

</details>

<details><summary>MS X • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %33.0 | Tutmadı |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %32.6 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %32.3 | Eksik |
| 4 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %31.9 | Tuttu |
| 5 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %31.8 | Eksik |
| 6 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %31.6 | Tuttu |
| 7 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %31.1 | Tutmadı |
| 8 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %30.9 | Eksik |
| 9 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %30.6 | Tutmadı |
| 10 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %30.3 | Eksik |

</details>

<details><summary>MS 2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %93.3 | Tuttu |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %81.6 | Eksik |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %76.5 | Eksik |
| 4 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %62.9 | Eksik |
| 5 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %61.3 | Tutmadı |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %60.3 | Eksik |
| 7 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %58.9 | Eksik |
| 8 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %55.5 | Tuttu |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %55.4 | Eksik |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %54.5 | Tuttu |

</details>

<details><summary>2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %82.0 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %72.8 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %71.4 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %71.4 | Tutmadı |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %69.0 | Tuttu |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %68.5 | Tuttu |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %68.3 | Tuttu |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %67.5 | Eksik |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %67.0 | Tuttu |
| 10 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.0 | Eksik |

</details>

<details><summary>KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %69.8 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %67.8 | Eksik |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.6 | Eksik |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %66.0 | Tuttu |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %65.9 | Tuttu |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %65.9 | Tutmadı |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %62.7 | Tuttu |
| 8 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %62.4 | Tuttu |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %61.9 | Tuttu |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %60.7 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %61.5 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %57.9 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %57.8 | Tutmadı |
| 4 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %57.7 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %57.0 | Tuttu |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %55.9 | Tuttu |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %54.3 | Tuttu |
| 8 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %52.3 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %52.0 | Tuttu |
| 10 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %51.4 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %75.0 | Eksik |
| 2 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %60.6 | Tuttu |
| 3 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %57.2 | Eksik |
| 4 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.7 | Tuttu |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %54.2 | Tuttu |
| 6 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %51.4 | Tuttu |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %48.5 | Tuttu |
| 8 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %45.2 | Eksik |
| 9 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %43.5 | Tuttu |
| 10 | 202612201730-andorra-fc-cadiz | 20.12 10.09 | 20.30 | %38.9 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.5 | Eksik |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.3 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %11.2 | Tutmadı |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.6 | Tuttu |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %9.9 | Tutmadı |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %9.7 | Tutmadı |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %9.6 | Tutmadı |
| 8 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %9.2 | Tutmadı |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %8.7 | Tutmadı |
| 10 | 202612201630-puskas-akademia-fc-zalaegerszegi-te | 20.12 10.09 | 19.30 | %8.6 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %64.2 | Eksik |
| 2 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.3 | Tutmadı |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.4 | Tuttu |
| 4 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %39.0 | Tuttu |
| 5 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %37.0 | Eksik |
| 6 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %36.4 | Tutmadı |
| 7 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %31.8 | Eksik |
| 8 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %29.0 | Tutmadı |
| 9 | 202612201830-fortuna-dusseldorf-rot-weiss-essen | 20.12 10.09 | 21.30 | %27.9 | Eksik |
| 10 | 202612201600-muglaspor-keciorengucu | 20.12 10.09 | 19.00 | %27.4 | Tuttu |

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
| 8 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %55.9 | Tuttu |
| 9 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %55.4 | Tutmadı |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %53.7 | Tuttu |

</details>

<details><summary>İY X • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %50.4 | Tuttu |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %48.5 | Tutmadı |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %48.5 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %48.4 | Eksik |
| 5 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %48.4 | Eksik |
| 6 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %46.9 | Tutmadı |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %46.6 | Tuttu |
| 8 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %46.0 | Tuttu |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %45.7 | Tuttu |
| 10 | 202612201515-celta-vigo-atletico-madrid | 20.12 10.09 | 18.15 | %45.3 | Tutmadı |

</details>

<details><summary>İY 2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %77.1 | Tuttu |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %60.6 | Eksik |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %56.1 | Eksik |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %46.7 | Tutmadı |
| 5 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %45.9 | Eksik |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %43.7 | Eksik |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.8 | Tuttu |
| 8 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %41.7 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %40.9 | Tuttu |
| 10 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %40.7 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %60.1 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %49.1 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.9 | Tutmadı |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %48.7 | Tutmadı |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %47.2 | Tutmadı |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %46.9 | Tuttu |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %46.5 | Tuttu |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %46.2 | Eksik |
| 9 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %45.5 | Eksik |
| 10 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %45.2 | Tuttu |

</details>

<details><summary>İY KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %30.5 | Tutmadı |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %28.5 | Eksik |
| 3 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %28.5 | Tutmadı |
| 4 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %28.4 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %28.0 | Tutmadı |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %27.6 | Tuttu |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %26.3 | Tuttu |
| 8 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %25.5 | Eksik |
| 9 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %25.0 | Tutmadı |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %24.7 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %12.8 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.2 | Eksik |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.2 | Eksik |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %10.9 | Tutmadı |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %10.6 | Tutmadı |
| 6 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.3 | Tutmadı |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %9.4 | Tuttu |
| 8 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %8.6 | Tutmadı |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %8.5 | Tutmadı |
| 10 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %8.1 | Eksik |

</details>

<details><summary>5.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %27.7 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %16.5 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %16.0 | Tutmadı |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %15.7 | Tutmadı |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %14.2 | Tutmadı |
| 6 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %13.9 | Tuttu |
| 7 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %13.5 | Tuttu |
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
| 4 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %30.4 | Tuttu |
| 5 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %29.8 | Tutmadı |
| 6 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %28.0 | Tuttu |
| 7 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %26.4 | Tutmadı |
| 8 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %23.7 | Eksik |
| 9 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %23.1 | Tuttu |
| 10 | 202612201730-andorra-fc-cadiz | 20.12 10.09 | 20.30 | %19.9 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %15.3 | Tutmadı |
| 2 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.8 | Eksik |
| 3 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %14.8 | Eksik |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %14.5 | Tutmadı |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %14.3 | Tutmadı |
| 6 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %14.1 | Tutmadı |
| 7 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %13.7 | Tutmadı |
| 8 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %13.3 | Tutmadı |
| 9 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %13.3 | Tutmadı |
| 10 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %13.1 | Tuttu |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 53 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %35.6 | Eksik |
| 2 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %26.1 | Tutmadı |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %22.0 | Tuttu |
| 4 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %19.9 | Tutmadı |
| 5 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %19.6 | Tutmadı |
| 6 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %18.5 | Eksik |
| 7 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %15.5 | Eksik |
| 8 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.6 | Eksik |
| 9 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %14.0 | Tutmadı |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %13.9 | Tutmadı |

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
| 8 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %51.6 | Tutmadı |
| 9 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %51.3 | Tuttu |
| 10 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %48.4 | Tuttu |

</details>

<details><summary>İY/MS 1/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.5 | Eksik |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.4 | Eksik |
| 3 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.3 | Tutmadı |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %6.2 | Tuttu |
| 5 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %6.2 | Tutmadı |
| 6 | 202612201715-merida-ad-cd-extremadura | 20.12 10.09 | 20.15 | %6.2 | Eksik |
| 7 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %6.2 | Tutmadı |
| 8 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %6.1 | Eksik |
| 9 | 202612201630-calcio-lecco-1912-ac-renate | 20.12 10.09 | 19.30 | %6.1 | Eksik |
| 10 | 202612202030-santa-clara-guimaraes | 20.12 12.26 | 23.30 | %6.0 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %4.8 | Tutmadı |
| 2 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %4.5 | Eksik |
| 3 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %4.4 | Tutmadı |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %4.4 | Tutmadı |
| 5 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %4.4 | Eksik |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %4.3 | Eksik |
| 7 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %4.2 | Tutmadı |
| 8 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %4.2 | Eksik |
| 9 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %4.1 | Tutmadı |
| 10 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %3.8 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %21.2 | Tuttu |
| 2 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %20.5 | Tuttu |
| 3 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %20.3 | Tutmadı |
| 4 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %20.3 | Eksik |
| 5 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %19.6 | Eksik |
| 6 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %19.6 | Tutmadı |
| 7 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %19.5 | Eksik |
| 8 | 202612201900-academia-de-balompie-boliviano-mineros-potosi | 20.12 11.25 | 22.00 | %19.3 | Eksik |
| 9 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.1 | Tuttu |
| 10 | 202612201800-sc-uniao-torreense-feirense | 20.12 10.09 | 21.00 | %19.1 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %22.6 | Tutmadı |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %21.8 | Tutmadı |
| 3 | 202612201900-usm-alger-club-sportif-sfaxien | 20.12 13.56 | 22.00 | %21.4 | Eksik |
| 4 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %21.3 | Eksik |
| 5 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %20.9 | Eksik |
| 6 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %20.3 | Tutmadı |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %20.0 | Tuttu |
| 8 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %19.5 | Tutmadı |
| 9 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.2 | Tutmadı |
| 10 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %18.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %20.2 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %20.2 | Eksik |
| 3 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %19.7 | Eksik |
| 4 | 202612201730-aris-thessaloniki-aek-athens | 20.12 10.09 | 20.30 | %18.9 | Tutmadı |
| 5 | 202612201700-ael-limassol-apoel | 20.12 10.09 | 20.00 | %18.8 | Eksik |
| 6 | 202612201630-fc-bressuire-les-genets-d-anglet-football | 20.12 10.09 | 19.30 | %18.7 | Tutmadı |
| 7 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %18.7 | Eksik |
| 8 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %18.7 | Eksik |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %17.9 | Eksik |
| 10 | 202612201515-celta-vigo-atletico-madrid | 20.12 10.09 | 18.15 | %17.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %4.5 | Tutmadı |
| 2 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %4.5 | Tutmadı |
| 3 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %4.4 | Eksik |
| 4 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %4.3 | Eksik |
| 5 | 202612201630-arsenal-man-utd | 20.12 10.09 | 19.30 | %4.3 | Tutmadı |
| 6 | 202612201600-al-riffa-manama-club | 20.12 12.26 | 19.00 | %4.2 | Eksik |
| 7 | 202612201600-carlisle-united-fc-aldershot-town-fc | 20.12 10.09 | 19.00 | %4.2 | Tutmadı |
| 8 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %4.1 | Eksik |
| 9 | 202612201900-academia-de-balompie-boliviano-mineros-potosi | 20.12 11.25 | 22.00 | %4.1 | Eksik |
| 10 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %3.7 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.3 | Eksik |
| 2 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.2 | Eksik |
| 3 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.1 | Tutmadı |
| 4 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %6.0 | Tutmadı |
| 5 | 202612201830-fc-schalke-04-borussia-monchengladbach | 20.12 10.09 | 21.30 | %6.0 | Tutmadı |
| 6 | 202612201715-merida-ad-cd-extremadura | 20.12 10.09 | 20.15 | %5.9 | Eksik |
| 7 | 202612201730-getafe-levante-ud | 20.12 10.09 | 20.30 | %5.9 | Tutmadı |
| 8 | 202612201630-calcio-lecco-1912-ac-renate | 20.12 10.09 | 19.30 | %5.8 | Eksik |
| 9 | 202612201600-hus-agadir-cod-meknes | 20.12 10.09 | 19.00 | %5.8 | Eksik |
| 10 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %75.5 | Tuttu |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %57.2 | Eksik |
| 3 | 202612202000-humble-lion-fc-tivoli-gardens | 20.12 13.56 | 23.00 | %51.9 | Eksik |
| 4 | 202612202000-treasure-beach-fc-molynes-united-fc | 20.12 16.11 | 23.00 | %39.8 | Eksik |
| 5 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %39.6 | Tutmadı |
| 6 | 202612201530-al-rayyan-al-kharitiyath-sc | 20.12 17.40 | 18.30 | %37.4 | Eksik |
| 7 | 202612201630-usm-endoume-catalans-football-bourg-en-bresse-peronnas-01 | 20.12 10.09 | 19.30 | %35.7 | Eksik |
| 8 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %34.0 | Tuttu |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %33.7 | Eksik |
| 10 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %33.4 | Tuttu |

</details>
