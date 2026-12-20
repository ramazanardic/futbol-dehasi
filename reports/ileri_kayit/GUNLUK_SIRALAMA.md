# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-20

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 8 | 8 | 4 | 3 / 4 | %75.0 | %30.1 – %95.4 | %91.2 | %43.2 | 0.2080 |
| MS 1 | 3 | 8 | 24 | 7 | 14 / 17 | %82.4 | %59.0 – %93.8 | %86.5 | %43.2 | 0.1372 |
| MS 1 | 5 | 8 | 40 | 12 | 24 / 28 | %85.7 | %68.5 – %94.3 | %83.6 | %43.2 | 0.1139 |
| MS 1 | 10 | 8 | 80 | 24 | 43 / 56 | %76.8 | %64.2 – %85.9 | %77.7 | %43.2 | 0.1595 |
| MS X | 1 | 8 | 8 | 4 | 3 / 4 | %75.0 | %30.1 – %95.4 | %34.5 | %25.0 | 0.3647 |
| MS X | 3 | 8 | 24 | 9 | 8 / 15 | %53.3 | %30.1 – %75.2 | %33.1 | %25.0 | 0.2953 |
| MS X | 5 | 8 | 40 | 16 | 10 / 24 | %41.7 | %24.5 – %61.2 | %33.0 | %25.0 | 0.2525 |
| MS X | 10 | 8 | 80 | 27 | 20 / 53 | %37.7 | %25.9 – %51.2 | %31.2 | %25.0 | 0.2422 |
| MS 2 | 1 | 8 | 8 | 1 | 7 / 7 | %100.0 | %64.6 – %100.0 | %89.8 | %31.9 | 0.0135 |
| MS 2 | 3 | 8 | 24 | 5 | 16 / 19 | %84.2 | %62.4 – %94.5 | %84.1 | %31.9 | 0.1241 |
| MS 2 | 5 | 8 | 40 | 8 | 26 / 32 | %81.2 | %64.7 – %91.1 | %79.2 | %31.9 | 0.1399 |
| MS 2 | 10 | 8 | 80 | 18 | 44 / 62 | %71.0 | %58.7 – %80.8 | %69.9 | %31.9 | 0.1832 |
| 2.5 Üst | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %82.1 | %55.1 | 0.2318 |
| 2.5 Üst | 3 | 8 | 24 | 4 | 16 / 20 | %80.0 | %58.4 – %91.9 | %78.7 | %55.1 | 0.1576 |
| 2.5 Üst | 5 | 8 | 40 | 7 | 25 / 33 | %75.8 | %59.0 – %87.2 | %76.7 | %55.1 | 0.1838 |
| 2.5 Üst | 10 | 8 | 80 | 17 | 45 / 63 | %71.4 | %59.3 – %81.1 | %72.9 | %55.1 | 0.1958 |
| KG Var | 1 | 8 | 8 | 1 | 5 / 7 | %71.4 | %35.9 – %91.8 | %68.6 | %56.8 | 0.2109 |
| KG Var | 3 | 8 | 24 | 4 | 12 / 20 | %60.0 | %38.7 – %78.1 | %67.3 | %56.8 | 0.2460 |
| KG Var | 5 | 8 | 40 | 6 | 21 / 34 | %61.8 | %45.0 – %76.1 | %66.5 | %56.8 | 0.2451 |
| KG Var | 10 | 8 | 80 | 18 | 38 / 62 | %61.3 | %48.8 – %72.4 | %64.1 | %56.8 | 0.2384 |
| 2.5 Üst & KG Var | 1 | 8 | 8 | 1 | 6 / 7 | %85.7 | %48.7 – %97.4 | %60.0 | %43.8 | 0.2110 |
| 2.5 Üst & KG Var | 3 | 8 | 24 | 4 | 12 / 20 | %60.0 | %38.7 – %78.1 | %58.9 | %43.8 | 0.2565 |
| 2.5 Üst & KG Var | 5 | 8 | 40 | 8 | 18 / 32 | %56.2 | %39.3 – %71.8 | %58.1 | %43.8 | 0.2432 |
| 2.5 Üst & KG Var | 10 | 8 | 80 | 17 | 33 / 63 | %52.4 | %40.3 – %64.2 | %55.2 | %43.8 | 0.2534 |
| MS 1 & 2.5 Üst | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %73.7 | %27.2 | 0.2009 |
| MS 1 & 2.5 Üst | 3 | 8 | 24 | 5 | 11 / 19 | %57.9 | %36.3 – %76.9 | %66.1 | %27.2 | 0.2421 |
| MS 1 & 2.5 Üst | 5 | 8 | 40 | 9 | 18 / 31 | %58.1 | %40.8 – %73.6 | %62.6 | %27.2 | 0.2380 |
| MS 1 & 2.5 Üst | 10 | 8 | 80 | 18 | 30 / 62 | %48.4 | %36.4 – %60.6 | %55.0 | %27.2 | 0.2373 |
| MS X & 2.5 Üst | 1 | 8 | 8 | 1 | 1 / 7 | %14.3 | %2.6 – %51.3 | %10.6 | %7.2 | 0.1215 |
| MS X & 2.5 Üst | 3 | 8 | 24 | 3 | 1 / 21 | %4.8 | %0.8 – %22.7 | %10.1 | %7.2 | 0.0472 |
| MS X & 2.5 Üst | 5 | 8 | 40 | 6 | 2 / 34 | %5.9 | %1.6 – %19.1 | %9.8 | %7.2 | 0.0555 |
| MS X & 2.5 Üst | 10 | 8 | 80 | 18 | 4 / 62 | %6.5 | %2.5 – %15.4 | %9.1 | %7.2 | 0.0607 |
| MS 2 & 2.5 Üst | 1 | 8 | 8 | 2 | 6 / 6 | %100.0 | %61.0 – %100.0 | %69.3 | %20.8 | 0.1036 |
| MS 2 & 2.5 Üst | 3 | 8 | 24 | 5 | 13 / 19 | %68.4 | %46.0 – %84.6 | %60.5 | %20.8 | 0.1967 |
| MS 2 & 2.5 Üst | 5 | 8 | 40 | 9 | 20 / 31 | %64.5 | %46.9 – %78.9 | %55.7 | %20.8 | 0.2181 |
| MS 2 & 2.5 Üst | 10 | 8 | 80 | 17 | 29 / 63 | %46.0 | %34.3 – %58.2 | %46.1 | %20.8 | 0.2166 |
| İY 1 | 1 | 8 | 8 | 4 | 1 / 4 | %25.0 | %4.6 – %69.9 | %73.1 | %36.2 | 0.4033 |
| İY 1 | 3 | 8 | 24 | 7 | 10 / 17 | %58.8 | %36.0 – %78.4 | %66.9 | %36.2 | 0.2561 |
| İY 1 | 5 | 8 | 40 | 12 | 19 / 28 | %67.9 | %49.3 – %82.1 | %64.2 | %36.2 | 0.2349 |
| İY 1 | 10 | 8 | 80 | 25 | 34 / 55 | %61.8 | %48.6 – %73.5 | %59.1 | %36.2 | 0.2408 |
| İY X | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %50.4 | %35.1 | 0.2341 |
| İY X | 3 | 8 | 24 | 9 | 8 / 15 | %53.3 | %30.1 – %75.2 | %49.1 | %35.1 | 0.2353 |
| İY X | 5 | 8 | 40 | 17 | 11 / 23 | %47.8 | %29.2 – %67.0 | %48.3 | %35.1 | 0.2335 |
| İY X | 10 | 8 | 80 | 32 | 21 / 48 | %43.8 | %30.7 – %57.7 | %47.0 | %35.1 | 0.2414 |
| İY 2 | 1 | 8 | 8 | 1 | 6 / 7 | %85.7 | %48.7 – %97.4 | %70.7 | %28.8 | 0.1696 |
| İY 2 | 3 | 8 | 24 | 4 | 15 / 20 | %75.0 | %53.1 – %88.8 | %63.5 | %28.8 | 0.2088 |
| İY 2 | 5 | 8 | 40 | 8 | 21 / 32 | %65.6 | %48.3 – %79.6 | %58.9 | %28.8 | 0.2201 |
| İY 2 | 10 | 8 | 80 | 21 | 33 / 59 | %55.9 | %43.3 – %67.8 | %52.1 | %28.8 | 0.2241 |
| İY 1.5 Üst | 1 | 8 | 8 | 2 | 2 / 6 | %33.3 | %9.7 – %70.0 | %59.4 | %39.5 | 0.2841 |
| İY 1.5 Üst | 3 | 8 | 24 | 5 | 10 / 19 | %52.6 | %31.7 – %72.7 | %55.9 | %39.5 | 0.2505 |
| İY 1.5 Üst | 5 | 8 | 40 | 9 | 13 / 31 | %41.9 | %26.4 – %59.2 | %53.9 | %39.5 | 0.2450 |
| İY 1.5 Üst | 10 | 8 | 80 | 19 | 28 / 61 | %45.9 | %34.0 – %58.3 | %50.5 | %39.5 | 0.2515 |
| İY KG Var | 1 | 8 | 8 | 3 | 1 / 5 | %20.0 | %3.6 – %62.4 | %30.2 | %22.3 | 0.1848 |
| İY KG Var | 3 | 8 | 24 | 7 | 2 / 17 | %11.8 | %3.3 – %34.3 | %29.3 | %22.3 | 0.1459 |
| İY KG Var | 5 | 8 | 40 | 11 | 6 / 29 | %20.7 | %9.8 – %38.4 | %28.8 | %22.3 | 0.1729 |
| İY KG Var | 10 | 8 | 80 | 20 | 11 / 60 | %18.3 | %10.6 – %29.9 | %26.9 | %22.3 | 0.1587 |
| İki Yarıda KG Var | 1 | 8 | 8 | 3 | 0 / 5 | %0.0 | %0.0 – %43.4 | %12.4 | %5.7 | 0.0163 |
| İki Yarıda KG Var | 3 | 8 | 24 | 7 | 1 / 17 | %5.9 | %1.0 – %27.0 | %11.6 | %5.7 | 0.0626 |
| İki Yarıda KG Var | 5 | 8 | 40 | 10 | 2 / 30 | %6.7 | %1.8 – %21.3 | %11.3 | %5.7 | 0.0641 |
| İki Yarıda KG Var | 10 | 8 | 80 | 21 | 4 / 59 | %6.8 | %2.7 – %16.2 | %9.9 | %5.7 | 0.0648 |
| 5.5 Üst | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %27.9 | %8.4 | 0.0798 |
| 5.5 Üst | 3 | 8 | 24 | 4 | 6 / 20 | %30.0 | %14.5 – %51.9 | %23.8 | %8.4 | 0.2175 |
| 5.5 Üst | 5 | 8 | 40 | 7 | 7 / 33 | %21.2 | %10.7 – %37.8 | %21.7 | %8.4 | 0.1651 |
| 5.5 Üst | 10 | 8 | 80 | 17 | 13 / 63 | %20.6 | %12.5 – %32.2 | %18.3 | %8.4 | 0.1618 |
| İY 1 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %11.8 | — |
| İY 1 & İY 1.5 Üst | 3 | 1 | 3 | 3 | 0 / 0 | — | — | — | %11.8 | — |
| İY 1 & İY 1.5 Üst | 5 | 1 | 5 | 5 | 0 / 0 | — | — | — | %11.8 | — |
| İY 1 & İY 1.5 Üst | 10 | 1 | 10 | 9 | 0 / 1 | %0.0 | %0.0 – %79.3 | %32.9 | %11.8 | 0.1082 |
| İY X & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %17.6 | — |
| İY X & İY 1.5 Üst | 3 | 1 | 3 | 3 | 0 / 0 | — | — | — | %17.6 | — |
| İY X & İY 1.5 Üst | 5 | 1 | 5 | 4 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.1 | %17.6 | 0.0228 |
| İY X & İY 1.5 Üst | 10 | 1 | 10 | 9 | 0 / 1 | %0.0 | %0.0 – %79.3 | %15.1 | %17.6 | 0.0228 |
| İY 2 & İY 1.5 Üst | 1 | 1 | 1 | 1 | 0 / 0 | — | — | — | %11.8 | — |
| İY 2 & İY 1.5 Üst | 3 | 1 | 3 | 2 | 1 / 1 | %100.0 | %20.7 – %100.0 | %26.1 | %11.8 | 0.5461 |
| İY 2 & İY 1.5 Üst | 5 | 1 | 5 | 4 | 1 / 1 | %100.0 | %20.7 – %100.0 | %26.1 | %11.8 | 0.5461 |
| İY 2 & İY 1.5 Üst | 10 | 1 | 10 | 9 | 1 / 1 | %100.0 | %20.7 – %100.0 | %26.1 | %11.8 | 0.5461 |
| İY/MS 1/1 | 1 | 8 | 8 | 4 | 1 / 4 | %25.0 | %4.6 – %69.9 | %71.2 | %26.2 | 0.3836 |
| İY/MS 1/1 | 3 | 8 | 24 | 7 | 10 / 17 | %58.8 | %36.0 – %78.4 | %64.3 | %26.2 | 0.2540 |
| İY/MS 1/1 | 5 | 8 | 40 | 11 | 17 / 29 | %58.6 | %40.7 – %74.5 | %60.6 | %26.2 | 0.2458 |
| İY/MS 1/1 | 10 | 8 | 80 | 25 | 29 / 55 | %52.7 | %39.8 – %65.3 | %55.3 | %26.2 | 0.2418 |
| İY/MS 1/0 | 1 | 8 | 8 | 4 | 0 / 4 | %0.0 | %0.0 – %49.0 | %6.3 | %6.3 | 0.0040 |
| İY/MS 1/0 | 3 | 8 | 24 | 8 | 0 / 16 | %0.0 | %0.0 – %19.4 | %6.3 | %6.3 | 0.0040 |
| İY/MS 1/0 | 5 | 8 | 40 | 13 | 0 / 27 | %0.0 | %0.0 – %12.5 | %6.2 | %6.3 | 0.0039 |
| İY/MS 1/0 | 10 | 8 | 80 | 25 | 2 / 55 | %3.6 | %1.0 – %12.3 | %6.1 | %6.3 | 0.0359 |
| İY/MS 1/2 | 1 | 8 | 8 | 3 | 1 / 5 | %20.0 | %3.6 – %62.4 | %4.7 | %3.7 | 0.1835 |
| İY/MS 1/2 | 3 | 8 | 24 | 6 | 1 / 18 | %5.6 | %1.0 – %25.8 | %4.5 | %3.7 | 0.0524 |
| İY/MS 1/2 | 5 | 8 | 40 | 10 | 2 / 30 | %6.7 | %1.8 – %21.3 | %4.4 | %3.7 | 0.0627 |
| İY/MS 1/2 | 10 | 8 | 80 | 19 | 3 / 61 | %4.9 | %1.7 – %13.5 | %4.1 | %3.7 | 0.0466 |
| İY/MS 0/1 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %22.4 | %14.3 | 0.0502 |
| İY/MS 0/1 | 3 | 8 | 24 | 5 | 4 / 19 | %21.1 | %8.5 – %43.3 | %21.4 | %14.3 | 0.1686 |
| İY/MS 0/1 | 5 | 8 | 40 | 12 | 6 / 28 | %21.4 | %10.2 – %39.5 | %20.9 | %14.3 | 0.1703 |
| İY/MS 0/1 | 10 | 8 | 80 | 27 | 11 / 53 | %20.8 | %12.0 – %33.5 | %20.1 | %14.3 | 0.1665 |
| İY/MS 0/0 | 1 | 8 | 8 | 1 | 3 / 7 | %42.9 | %15.8 – %75.0 | %23.3 | %12.2 | 0.2804 |
| İY/MS 0/0 | 3 | 8 | 24 | 10 | 4 / 14 | %28.6 | %11.7 – %54.6 | %22.1 | %12.2 | 0.2020 |
| İY/MS 0/0 | 5 | 8 | 40 | 19 | 4 / 21 | %19.0 | %7.7 – %40.0 | %21.8 | %12.2 | 0.1495 |
| İY/MS 0/0 | 10 | 8 | 80 | 32 | 9 / 48 | %18.8 | %10.2 – %31.9 | %20.2 | %12.2 | 0.1510 |
| İY/MS 0/2 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %22.9 | %8.5 | 0.0525 |
| İY/MS 0/2 | 3 | 8 | 24 | 7 | 3 / 17 | %17.6 | %6.2 – %41.0 | %21.9 | %8.5 | 0.1476 |
| İY/MS 0/2 | 5 | 8 | 40 | 9 | 6 / 31 | %19.4 | %9.2 – %36.3 | %21.2 | %8.5 | 0.1566 |
| İY/MS 0/2 | 10 | 8 | 80 | 19 | 12 / 61 | %19.7 | %11.6 – %31.3 | %20.1 | %8.5 | 0.1585 |
| İY/MS 2/1 | 1 | 8 | 8 | 4 | 0 / 4 | %0.0 | %0.0 – %49.0 | %4.6 | %2.8 | 0.0022 |
| İY/MS 2/1 | 3 | 8 | 24 | 9 | 0 / 15 | %0.0 | %0.0 – %20.4 | %4.6 | %2.8 | 0.0021 |
| İY/MS 2/1 | 5 | 8 | 40 | 14 | 0 / 26 | %0.0 | %0.0 – %12.9 | %4.4 | %2.8 | 0.0020 |
| İY/MS 2/1 | 10 | 8 | 80 | 24 | 3 / 56 | %5.4 | %1.8 – %14.6 | %4.2 | %2.8 | 0.0511 |
| İY/MS 2/0 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.2 | %6.5 | 0.0038 |
| İY/MS 2/0 | 3 | 8 | 24 | 8 | 2 / 16 | %12.5 | %3.5 – %36.0 | %6.1 | %6.5 | 0.1135 |
| İY/MS 2/0 | 5 | 8 | 40 | 12 | 2 / 28 | %7.1 | %2.0 – %22.6 | %6.0 | %6.5 | 0.0664 |
| İY/MS 2/0 | 10 | 8 | 80 | 25 | 4 / 55 | %7.3 | %2.9 – %17.3 | %5.9 | %6.5 | 0.0676 |
| İY/MS 2/2 | 1 | 8 | 8 | 1 | 6 / 7 | %85.7 | %48.7 – %97.4 | %68.7 | %19.5 | 0.1784 |
| İY/MS 2/2 | 3 | 8 | 24 | 4 | 13 / 20 | %65.0 | %43.3 – %81.9 | %60.5 | %19.5 | 0.2308 |
| İY/MS 2/2 | 5 | 8 | 40 | 8 | 18 / 32 | %56.2 | %39.3 – %71.8 | %55.4 | %19.5 | 0.2304 |
| İY/MS 2/2 | 10 | 8 | 80 | 20 | 28 / 60 | %46.7 | %34.6 – %59.1 | %47.3 | %19.5 | 0.2255 |

### 2026-12-20 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %91.5 | Eksik |
| 2 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %91.1 | Eksik |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %87.4 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %84.9 | Eksik |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %81.1 | Eksik |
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
| 5 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %31.8 | Eksik |
| 6 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %31.8 | Eksik |
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %31.6 | Eksik |
| 8 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %31.2 | Tutmadı |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %31.1 | Eksik |
| 10 | 202612201130-dolomiti-bellunesi-us-pergolettese-crema | 20.12 03.38 | 14.30 | %30.8 | Eksik |

</details>

<details><summary>MS 2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %93.3 | Eksik |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %91.2 | Eksik |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %91.0 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %87.8 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %87.2 | Eksik |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %81.6 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %75.3 | Eksik |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %66.9 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %61.3 | Eksik |
| 10 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %59.7 | Tuttu |

</details>

<details><summary>2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %82.0 | Eksik |
| 2 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %72.8 | Eksik |
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %71.4 | Eksik |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %71.4 | Eksik |
| 5 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %70.5 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %70.5 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %69.9 | Eksik |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %69.0 | Eksik |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %68.8 | Eksik |
| 10 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %68.5 | Eksik |

</details>

<details><summary>KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %70.0 | Eksik |
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %69.8 | Eksik |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %69.0 | Eksik |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %68.8 | Eksik |
| 5 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %68.6 | Tutmadı |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %68.1 | Eksik |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %67.8 | Eksik |
| 8 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %67.6 | Eksik |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %66.0 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %65.9 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %61.5 | Eksik |
| 2 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %61.1 | Eksik |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %59.9 | Eksik |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %59.3 | Eksik |
| 5 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %58.9 | Eksik |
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
| 3 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %64.6 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %60.6 | Eksik |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %59.5 | Eksik |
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
| 3 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %11.7 | Eksik |
| 4 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %11.7 | Eksik |
| 5 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %11.5 | Eksik |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %11.3 | Eksik |
| 7 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %11.2 | Eksik |
| 8 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %11.2 | Eksik |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %10.6 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %9.9 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %64.2 | Eksik |
| 2 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %50.7 | Eksik |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %49.3 | Tuttu |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %48.3 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %41.4 | Eksik |
| 6 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %39.0 | Eksik |
| 7 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %37.0 | Eksik |
| 8 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %36.7 | Eksik |
| 9 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %36.4 | Eksik |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %34.9 | Eksik |

</details>

<details><summary>İY 1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %70.9 | Eksik |
| 2 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %70.6 | Eksik |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %68.9 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %63.7 | Eksik |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %60.8 | Eksik |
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
| 7 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %46.6 | Eksik |
| 8 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %46.0 | Eksik |
| 9 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %45.7 | Eksik |
| 10 | 202612201130-dolomiti-bellunesi-us-pergolettese-crema | 20.12 03.38 | 14.30 | %45.5 | Eksik |

</details>

<details><summary>İY 2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %77.1 | Eksik |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %73.8 | Eksik |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %73.5 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %68.7 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %68.0 | Eksik |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %60.6 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %53.6 | Eksik |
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
| 5 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %48.7 | Eksik |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %48.3 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %47.5 | Eksik |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %47.2 | Eksik |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %47.1 | Eksik |
| 10 | 202612201530-sc-verl-tsv-havelse | 20.12 10.09 | 18.30 | %46.9 | Eksik |

</details>

<details><summary>İY KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %30.6 | Eksik |
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %30.5 | Eksik |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %29.6 | Eksik |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %29.6 | Eksik |
| 5 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %29.3 | Eksik |
| 6 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %29.2 | Tutmadı |
| 7 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %28.5 | Eksik |
| 8 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %28.5 | Eksik |
| 9 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %28.4 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %28.0 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %12.8 | Eksik |
| 2 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %12.8 | Eksik |
| 3 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %12.1 | Eksik |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %11.9 | Eksik |
| 5 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %11.7 | Tutmadı |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %11.7 | Eksik |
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
| 3 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %16.0 | Eksik |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %15.7 | Eksik |
| 5 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %15.4 | Tutmadı |
| 6 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %15.4 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %14.9 | Eksik |
| 8 | 202612201600-besiktas-caykur-rizespor | 20.12 10.09 | 19.00 | %14.2 | Eksik |
| 9 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %14.2 | Eksik |
| 10 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %13.9 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %46.9 | Eksik |
| 2 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %40.5 | Eksik |
| 3 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %40.1 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %35.3 | Eksik |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %33.9 | Eksik |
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
| 2 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %15.3 | Eksik |
| 3 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %15.2 | Eksik |
| 4 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %15.1 | Tutmadı |
| 5 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %15.1 | Eksik |
| 6 | 202612201330-feyenoord-fc-twente | 20.12 04.38 | 16.30 | %14.9 | Eksik |
| 7 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %14.8 | Eksik |
| 8 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %14.8 | Eksik |
| 9 | 202612201730-union-saint-gilloise-club-brugge | 20.12 10.09 | 20.30 | %14.5 | Eksik |
| 10 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %14.3 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 115 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %35.6 | Eksik |
| 2 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %26.7 | Eksik |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %26.1 | Tuttu |
| 4 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %26.1 | Eksik |
| 5 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %22.0 | Eksik |
| 6 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %19.9 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %19.7 | Eksik |
| 8 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %19.6 | Eksik |
| 9 | 202612201630-guidonia-ravenna | 20.12 10.09 | 19.30 | %18.5 | Eksik |
| 10 | 202612201130-calcio-desenzano-as-cittadella | 20.12 03.38 | 14.30 | %17.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201500-olympiacos-piraeus-panaitolikos-agrinio | 20.12 10.09 | 18.00 | %69.6 | Eksik |
| 2 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %69.4 | Eksik |
| 3 | 202612201900-psv-pec-zwolle | 20.12 10.09 | 22.00 | %66.2 | Eksik |
| 4 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %61.1 | Eksik |
| 5 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %57.4 | Eksik |
| 6 | 202612201815-hapoel-be-er-sheva-fc-hapoel-ramat-gan-givatayim-fc | 20.12 10.09 | 21.15 | %53.3 | Eksik |
| 7 | 202612201200-ratchaburi-fc-pattani-fc | 20.12 03.38 | 15.00 | %52.7 | Tuttu |
| 8 | 202612201600-al-nassr-riyadh-al-kholood-club | 20.12 10.09 | 19.00 | %52.6 | Eksik |
| 9 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %52.1 | Eksik |
| 10 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %51.6 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201400-odisha-fc-kerala-blasters-fc | 20.12 09.55 | 17.00 | %6.6 | Eksik |
| 2 | 202612201230-vfb-stuttgart-ii-1-fc-saarbrucken | 20.12 03.38 | 15.30 | %6.5 | Tutmadı |
| 3 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.5 | Eksik |
| 4 | 202612201400-venezia-fc-ac-monza | 20.12 09.55 | 17.00 | %6.5 | Eksik |
| 5 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %6.5 | Eksik |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.4 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %6.3 | Eksik |
| 8 | 202612201200-budapest-honved-fc-wkw-eto-fc-gyor | 20.12 03.38 | 15.00 | %6.3 | Eksik |
| 9 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.3 | Eksik |
| 10 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %6.3 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %4.8 | Eksik |
| 2 | 202612201630-union-berlin-hoffenheim | 20.12 10.09 | 19.30 | %4.4 | Eksik |
| 3 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %4.4 | Tutmadı |
| 4 | 202612201530-fc-thun-fc-sion | 20.12 10.09 | 18.30 | %4.4 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %4.3 | Eksik |
| 6 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %4.3 | Eksik |
| 7 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %4.3 | Eksik |
| 8 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %4.2 | Eksik |
| 9 | 202612201530-servette-young-boys | 20.12 10.09 | 18.30 | %4.2 | Eksik |
| 10 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %4.1 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201315-neftchi-baku-pfc-gabala-fk | 20.12 04.29 | 16.15 | %21.7 | Eksik |
| 2 | 202612201600-al-ahly-raja-casablanca | 20.12 10.09 | 19.00 | %21.2 | Eksik |
| 3 | 202612201345-olympique-lyonnais-as-nancy | 20.12 08.55 | 16.45 | %20.7 | Eksik |
| 4 | 202612201100-buriram-united-lamphun-warriors-fc | 20.12 03.38 | 14.00 | %20.6 | Eksik |
| 5 | 202612201530-panathinaikos-iraklis-1908 | 20.12 10.09 | 18.30 | %20.5 | Eksik |
| 6 | 202612201615-palermo-virtus-entella | 20.12 10.09 | 19.15 | %20.3 | Eksik |
| 7 | 202612202000-cd-castellon-granada | 20.12 11.25 | 23.00 | %20.3 | Eksik |
| 8 | 202612201300-aek-larnaca-nea-salamis | 20.12 08.39 | 16.00 | %20.2 | Eksik |
| 9 | 202612201500-olympiacos-panetolikos | 20.12 10.09 | 18.00 | %20.0 | Eksik |
| 10 | 202612201345-paris-fc-sochaux-montbeliard | 20.12 08.55 | 16.45 | %20.0 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201600-colombe-sportive-du-dja-et-lobo-orlando-pirates-fc | 20.12 10.09 | 19.00 | %22.6 | Eksik |
| 2 | 202612201600-as-real-bamako-black-bulls-maputo | 20.12 10.09 | 19.00 | %21.8 | Eksik |
| 3 | 202612201800-rca-zemamra-kawkab-ac | 20.12 10.09 | 21.00 | %21.3 | Eksik |
| 4 | 202612201800-club-renaissance-zemamra-kawkab-marrakech | 20.12 10.09 | 21.00 | %20.9 | Eksik |
| 5 | 202612201530-nacional-da-madeira-moreirense | 20.12 10.09 | 18.30 | %20.3 | Eksik |
| 6 | 202612201515-cd-tenerife-real-oviedo | 20.12 10.09 | 18.15 | %20.0 | Eksik |
| 7 | 202612201100-zira-fk-turan-tovuz | 20.12 03.38 | 14.00 | %19.9 | Tutmadı |
| 8 | 202612201700-genoa-udinese | 20.12 10.09 | 20.00 | %19.5 | Eksik |
| 9 | 202612201330-richards-bay-fc-siwelele-fc | 20.12 08.39 | 16.30 | %19.4 | Eksik |
| 10 | 202612201600-wiliete-sc-fc-nouadhibou | 20.12 10.09 | 19.00 | %19.2 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %21.9 | Eksik |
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
| 5 | 202612201500-sint-truidense-kortrijk | 20.12 10.09 | 18.00 | %4.4 | Eksik |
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
| 2 | 202612201400-odisha-fc-kerala-blasters-fc | 20.12 09.55 | 17.00 | %6.3 | Eksik |
| 3 | 202612201945-atalanta-napoli | 20.12 11.25 | 22.45 | %6.3 | Eksik |
| 4 | 202612201330-cambuur-leeuwarden-groningen | 20.12 04.38 | 16.30 | %6.3 | Eksik |
| 5 | 202612201400-venezia-fc-ac-monza | 20.12 09.55 | 17.00 | %6.2 | Eksik |
| 6 | 202612201815-koninklijke-lierse-sportkring-jong-krc-genk | 20.12 10.09 | 21.15 | %6.2 | Eksik |
| 7 | 202612201300-fc-vaduz-lugano | 20.12 04.29 | 16.00 | %6.1 | Eksik |
| 8 | 202612201500-sporting-hasselt-ksc-lokeren-temse | 20.12 10.09 | 18.00 | %6.1 | Eksik |
| 9 | 202612201200-budapest-honved-fc-wkw-eto-fc-gyor | 20.12 03.38 | 15.00 | %6.1 | Eksik |
| 10 | 202612201815-westerlo-gent | 20.12 10.09 | 21.15 | %6.1 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 138 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612201630-riviera-fc-as-monaco-fc | 20.12 10.09 | 19.30 | %75.5 | Eksik |
| 2 | 202612201345-castanet-us-olympique-marseille | 20.12 08.55 | 16.45 | %71.8 | Eksik |
| 3 | 202612201345-us-castanet-olympique-de-marseille | 20.12 08.55 | 16.45 | %71.5 | Eksik |
| 4 | 202612201345-sable-fc-stade-rennais-fc-1901 | 20.12 08.55 | 16.45 | %66.1 | Eksik |
| 5 | 202612201345-sable-sur-sarthe-fc-rennes | 20.12 08.55 | 16.45 | %65.3 | Eksik |
| 6 | 202612202000-deportivo-la-coruna-real-madrid | 20.12 11.25 | 23.00 | %57.2 | Eksik |
| 7 | 202612201345-valenciennes-fc-lille-osc | 20.12 08.55 | 16.45 | %49.6 | Eksik |
| 8 | 202612201200-aberdeen-celtic | 20.12 03.38 | 15.00 | %43.5 | Tuttu |
| 9 | 202612201545-go-ahead-eagles-ajax | 20.12 10.09 | 18.45 | %39.6 | Eksik |
| 10 | 202612201200-fk-velez-mostar-fk-borac-banja-luka | 20.12 07.38 | 15.00 | %35.8 | Tuttu |

</details>

## 18.00 • 2026-12-12 – 2026-12-19

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 8 | 8 | 0 | 8 / 8 | %100.0 | %67.6 – %100.0 | %87.5 | %41.3 | 0.0169 |
| MS 1 | 3 | 8 | 24 | 2 | 19 / 22 | %86.4 | %66.7 – %95.3 | %83.6 | %41.3 | 0.1136 |
| MS 1 | 5 | 8 | 40 | 4 | 30 / 36 | %83.3 | %68.1 – %92.1 | %80.8 | %41.3 | 0.1235 |
| MS 1 | 10 | 8 | 80 | 12 | 50 / 68 | %73.5 | %62.0 – %82.6 | %74.1 | %41.3 | 0.1608 |
| MS X | 1 | 8 | 8 | 2 | 3 / 6 | %50.0 | %18.8 – %81.2 | %33.1 | %25.9 | 0.2995 |
| MS X | 3 | 8 | 24 | 6 | 10 / 18 | %55.6 | %33.7 – %75.4 | %31.9 | %25.9 | 0.3115 |
| MS X | 5 | 8 | 40 | 9 | 15 / 31 | %48.4 | %32.0 – %65.2 | %31.0 | %25.9 | 0.2826 |
| MS X | 10 | 8 | 80 | 11 | 27 / 69 | %39.1 | %28.5 – %50.9 | %29.6 | %25.9 | 0.2464 |
| MS 2 | 1 | 8 | 8 | 0 | 8 / 8 | %100.0 | %67.6 – %100.0 | %88.6 | %32.8 | 0.0172 |
| MS 2 | 3 | 8 | 24 | 1 | 20 / 23 | %87.0 | %67.9 – %95.5 | %82.6 | %32.8 | 0.1119 |
| MS 2 | 5 | 8 | 40 | 3 | 30 / 37 | %81.1 | %65.8 – %90.5 | %77.7 | %32.8 | 0.1325 |
| MS 2 | 10 | 8 | 80 | 10 | 46 / 70 | %65.7 | %54.0 – %75.8 | %67.6 | %32.8 | 0.1864 |
| 2.5 Üst | 1 | 8 | 8 | 0 | 6 / 8 | %75.0 | %40.9 – %92.9 | %81.5 | %55.7 | 0.1843 |
| 2.5 Üst | 3 | 8 | 24 | 2 | 16 / 22 | %72.7 | %51.8 – %86.8 | %79.0 | %55.7 | 0.1955 |
| 2.5 Üst | 5 | 8 | 40 | 3 | 25 / 37 | %67.6 | %51.5 – %80.4 | %76.7 | %55.7 | 0.2184 |
| 2.5 Üst | 10 | 8 | 80 | 8 | 49 / 72 | %68.1 | %56.6 – %77.7 | %73.3 | %55.7 | 0.2150 |
| KG Var | 1 | 8 | 8 | 2 | 3 / 6 | %50.0 | %18.8 – %81.2 | %71.6 | %53.7 | 0.2921 |
| KG Var | 3 | 8 | 24 | 3 | 14 / 21 | %66.7 | %45.4 – %82.8 | %68.8 | %53.7 | 0.2293 |
| KG Var | 5 | 8 | 40 | 5 | 18 / 35 | %51.4 | %35.6 – %67.0 | %67.4 | %53.7 | 0.2680 |
| KG Var | 10 | 8 | 80 | 10 | 45 / 70 | %64.3 | %52.6 – %74.5 | %65.0 | %53.7 | 0.2346 |
| 2.5 Üst & KG Var | 1 | 8 | 8 | 2 | 4 / 6 | %66.7 | %30.0 – %90.3 | %64.0 | %40.0 | 0.2467 |
| 2.5 Üst & KG Var | 3 | 8 | 24 | 4 | 9 / 20 | %45.0 | %25.8 – %65.8 | %61.2 | %40.0 | 0.2722 |
| 2.5 Üst & KG Var | 5 | 8 | 40 | 5 | 15 / 35 | %42.9 | %28.0 – %59.1 | %59.4 | %40.0 | 0.2700 |
| 2.5 Üst & KG Var | 10 | 8 | 80 | 8 | 34 / 72 | %47.2 | %36.1 – %58.6 | %56.1 | %40.0 | 0.2596 |
| MS 1 & 2.5 Üst | 1 | 8 | 8 | 0 | 5 / 8 | %62.5 | %30.6 – %86.3 | %70.7 | %25.7 | 0.2211 |
| MS 1 & 2.5 Üst | 3 | 8 | 24 | 1 | 12 / 23 | %52.2 | %33.0 – %70.8 | %64.2 | %25.7 | 0.2424 |
| MS 1 & 2.5 Üst | 5 | 8 | 40 | 4 | 19 / 36 | %52.8 | %37.0 – %68.0 | %60.3 | %25.7 | 0.2361 |
| MS 1 & 2.5 Üst | 10 | 8 | 80 | 11 | 33 / 69 | %47.8 | %36.5 – %59.4 | %53.2 | %25.7 | 0.2271 |
| MS X & 2.5 Üst | 1 | 8 | 8 | 2 | 2 / 6 | %33.3 | %9.7 – %70.0 | %11.6 | %7.4 | 0.2693 |
| MS X & 2.5 Üst | 3 | 8 | 24 | 3 | 3 / 21 | %14.3 | %5.0 – %34.6 | %10.5 | %7.4 | 0.1209 |
| MS X & 2.5 Üst | 5 | 8 | 40 | 5 | 5 / 35 | %14.3 | %6.3 – %29.4 | %10.0 | %7.4 | 0.1215 |
| MS X & 2.5 Üst | 10 | 8 | 80 | 11 | 8 / 69 | %11.6 | %6.0 – %21.2 | %9.1 | %7.4 | 0.1002 |
| MS 2 & 2.5 Üst | 1 | 8 | 8 | 1 | 6 / 7 | %85.7 | %48.7 – %97.4 | %69.9 | %22.6 | 0.1382 |
| MS 2 & 2.5 Üst | 3 | 8 | 24 | 4 | 14 / 20 | %70.0 | %48.1 – %85.5 | %61.4 | %22.6 | 0.1751 |
| MS 2 & 2.5 Üst | 5 | 8 | 40 | 6 | 22 / 34 | %64.7 | %47.9 – %78.5 | %55.2 | %22.6 | 0.2038 |
| MS 2 & 2.5 Üst | 10 | 8 | 80 | 8 | 37 / 72 | %51.4 | %40.1 – %62.6 | %44.7 | %22.6 | 0.2184 |
| İY 1 | 1 | 8 | 8 | 0 | 5 / 8 | %62.5 | %30.6 – %86.3 | %68.0 | %38.5 | 0.2428 |
| İY 1 | 3 | 8 | 24 | 1 | 16 / 23 | %69.6 | %49.1 – %84.4 | %64.0 | %38.5 | 0.2236 |
| İY 1 | 5 | 8 | 40 | 5 | 23 / 35 | %65.7 | %49.2 – %79.2 | %61.3 | %38.5 | 0.2314 |
| İY 1 | 10 | 8 | 80 | 12 | 40 / 68 | %58.8 | %47.0 – %69.7 | %55.9 | %38.5 | 0.2334 |
| İY X | 1 | 8 | 8 | 0 | 3 / 8 | %37.5 | %13.7 – %69.4 | %49.0 | %33.2 | 0.2326 |
| İY X | 3 | 8 | 24 | 4 | 9 / 20 | %45.0 | %25.8 – %65.8 | %47.7 | %33.2 | 0.2368 |
| İY X | 5 | 8 | 40 | 9 | 12 / 31 | %38.7 | %23.7 – %56.2 | %46.8 | %33.2 | 0.2363 |
| İY X | 10 | 8 | 80 | 17 | 24 / 63 | %38.1 | %27.1 – %50.4 | %45.0 | %33.2 | 0.2320 |
| İY 2 | 1 | 8 | 8 | 0 | 8 / 8 | %100.0 | %67.6 – %100.0 | %69.5 | %28.3 | 0.1006 |
| İY 2 | 3 | 8 | 24 | 0 | 19 / 24 | %79.2 | %59.5 – %90.8 | %62.3 | %28.3 | 0.2023 |
| İY 2 | 5 | 8 | 40 | 4 | 24 / 36 | %66.7 | %50.3 – %79.8 | %58.1 | %28.3 | 0.2178 |
| İY 2 | 10 | 8 | 80 | 11 | 37 / 69 | %53.6 | %42.0 – %64.9 | %50.1 | %28.3 | 0.2250 |
| İY 1.5 Üst | 1 | 8 | 8 | 0 | 3 / 8 | %37.5 | %13.7 – %69.4 | %58.4 | %35.3 | 0.2772 |
| İY 1.5 Üst | 3 | 8 | 24 | 1 | 12 / 23 | %52.2 | %33.0 – %70.8 | %55.5 | %35.3 | 0.2508 |
| İY 1.5 Üst | 5 | 8 | 40 | 3 | 16 / 37 | %43.2 | %28.7 – %59.1 | %53.8 | %35.3 | 0.2529 |
| İY 1.5 Üst | 10 | 8 | 80 | 9 | 30 / 71 | %42.3 | %31.5 – %53.8 | %50.9 | %35.3 | 0.2478 |
| İY KG Var | 1 | 8 | 8 | 2 | 2 / 6 | %33.3 | %9.7 – %70.0 | %32.7 | %16.4 | 0.2384 |
| İY KG Var | 3 | 8 | 24 | 4 | 5 / 20 | %25.0 | %11.2 – %46.9 | %31.0 | %16.4 | 0.1927 |
| İY KG Var | 5 | 8 | 40 | 6 | 8 / 34 | %23.5 | %12.4 – %40.0 | %29.9 | %16.4 | 0.1834 |
| İY KG Var | 10 | 8 | 80 | 8 | 15 / 72 | %20.8 | %13.1 – %31.6 | %27.8 | %16.4 | 0.1669 |
| İki Yarıda KG Var | 1 | 8 | 8 | 2 | 1 / 6 | %16.7 | %3.0 – %56.4 | %14.3 | %4.6 | 0.1375 |
| İki Yarıda KG Var | 3 | 8 | 24 | 4 | 3 / 20 | %15.0 | %5.2 – %36.0 | %12.9 | %4.6 | 0.1298 |
| İki Yarıda KG Var | 5 | 8 | 40 | 6 | 3 / 34 | %8.8 | %3.0 – %23.0 | %12.1 | %4.6 | 0.0814 |
| İki Yarıda KG Var | 10 | 8 | 80 | 8 | 4 / 72 | %5.6 | %2.2 – %13.4 | %10.5 | %4.6 | 0.0551 |
| 5.5 Üst | 1 | 8 | 8 | 0 | 1 / 8 | %12.5 | %2.2 – %47.1 | %26.8 | %8.0 | 0.1392 |
| 5.5 Üst | 3 | 8 | 24 | 2 | 5 / 22 | %22.7 | %10.1 – %43.4 | %23.8 | %8.0 | 0.1762 |
| 5.5 Üst | 5 | 8 | 40 | 3 | 7 / 37 | %18.9 | %9.5 – %34.2 | %21.4 | %8.0 | 0.1505 |
| 5.5 Üst | 10 | 8 | 80 | 9 | 11 / 71 | %15.5 | %8.9 – %25.7 | %18.3 | %8.0 | 0.1300 |
| İY/MS 1/1 | 1 | 8 | 8 | 0 | 5 / 8 | %62.5 | %30.6 – %86.3 | %65.6 | %27.8 | 0.2415 |
| İY/MS 1/1 | 3 | 8 | 24 | 1 | 15 / 23 | %65.2 | %44.9 – %81.2 | %61.1 | %27.8 | 0.2398 |
| İY/MS 1/1 | 5 | 8 | 40 | 6 | 20 / 34 | %58.8 | %42.2 – %73.6 | %58.4 | %27.8 | 0.2402 |
| İY/MS 1/1 | 10 | 8 | 80 | 12 | 32 / 68 | %47.1 | %35.7 – %58.8 | %51.3 | %27.8 | 0.2256 |
| İY/MS 1/0 | 1 | 8 | 8 | 2 | 0 / 6 | %0.0 | %0.0 – %39.0 | %6.3 | %6.7 | 0.0040 |
| İY/MS 1/0 | 3 | 8 | 24 | 3 | 1 / 21 | %4.8 | %0.8 – %22.7 | %6.3 | %6.7 | 0.0457 |
| İY/MS 1/0 | 5 | 8 | 40 | 7 | 1 / 33 | %3.0 | %0.5 – %15.3 | %6.2 | %6.7 | 0.0304 |
| İY/MS 1/0 | 10 | 8 | 80 | 16 | 3 / 64 | %4.7 | %1.6 – %12.9 | %6.1 | %6.7 | 0.0450 |
| İY/MS 1/2 | 1 | 8 | 8 | 3 | 2 / 5 | %40.0 | %11.8 – %76.9 | %4.9 | %4.0 | 0.3633 |
| İY/MS 1/2 | 3 | 8 | 24 | 5 | 2 / 19 | %10.5 | %2.9 – %31.4 | %4.6 | %4.0 | 0.0971 |
| İY/MS 1/2 | 5 | 8 | 40 | 6 | 3 / 34 | %8.8 | %3.0 – %23.0 | %4.4 | %4.0 | 0.0820 |
| İY/MS 1/2 | 10 | 8 | 80 | 10 | 4 / 70 | %5.7 | %2.2 – %13.8 | %4.1 | %4.0 | 0.0538 |
| İY/MS 0/1 | 1 | 8 | 8 | 0 | 2 / 8 | %25.0 | %7.1 – %59.1 | %21.8 | %11.1 | 0.1920 |
| İY/MS 0/1 | 3 | 8 | 24 | 4 | 6 / 20 | %30.0 | %14.5 – %51.9 | %21.2 | %11.1 | 0.2203 |
| İY/MS 0/1 | 5 | 8 | 40 | 7 | 8 / 33 | %24.2 | %12.8 – %41.0 | %20.7 | %11.1 | 0.1837 |
| İY/MS 0/1 | 10 | 8 | 80 | 15 | 15 / 65 | %23.1 | %14.5 – %34.6 | %19.7 | %11.1 | 0.1780 |
| İY/MS 0/0 | 1 | 8 | 8 | 0 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.0 | %11.9 | 0.1161 |
| İY/MS 0/0 | 3 | 8 | 24 | 5 | 3 / 19 | %15.8 | %5.5 – %37.6 | %20.8 | %11.9 | 0.1336 |
| İY/MS 0/0 | 5 | 8 | 40 | 9 | 4 / 31 | %12.9 | %5.1 – %28.9 | %20.0 | %11.9 | 0.1155 |
| İY/MS 0/0 | 10 | 8 | 80 | 15 | 9 / 65 | %13.8 | %7.5 – %24.3 | %18.4 | %11.9 | 0.1189 |
| İY/MS 0/2 | 1 | 8 | 8 | 0 | 1 / 8 | %12.5 | %2.2 – %47.1 | %22.5 | %10.2 | 0.1194 |
| İY/MS 0/2 | 3 | 8 | 24 | 4 | 4 / 20 | %20.0 | %8.1 – %41.6 | %21.5 | %10.2 | 0.1629 |
| İY/MS 0/2 | 5 | 8 | 40 | 6 | 7 / 34 | %20.6 | %10.3 – %36.8 | %20.8 | %10.2 | 0.1650 |
| İY/MS 0/2 | 10 | 8 | 80 | 14 | 14 / 66 | %21.2 | %13.1 – %32.5 | %19.5 | %10.2 | 0.1678 |
| İY/MS 2/1 | 1 | 8 | 8 | 1 | 0 / 7 | %0.0 | %0.0 – %35.4 | %4.8 | %2.7 | 0.0023 |
| İY/MS 2/1 | 3 | 8 | 24 | 2 | 1 / 22 | %4.5 | %0.8 – %21.8 | %4.6 | %2.7 | 0.0440 |
| İY/MS 2/1 | 5 | 8 | 40 | 4 | 2 / 36 | %5.6 | %1.5 – %18.1 | %4.5 | %2.7 | 0.0529 |
| İY/MS 2/1 | 10 | 8 | 80 | 10 | 2 / 70 | %2.9 | %0.8 – %9.8 | %4.2 | %2.7 | 0.0279 |
| İY/MS 2/0 | 1 | 8 | 8 | 1 | 0 / 7 | %0.0 | %0.0 – %35.4 | %6.1 | %6.7 | 0.0038 |
| İY/MS 2/0 | 3 | 8 | 24 | 3 | 2 / 21 | %9.5 | %2.7 – %28.9 | %6.0 | %6.7 | 0.0874 |
| İY/MS 2/0 | 5 | 8 | 40 | 8 | 4 / 32 | %12.5 | %5.0 – %28.1 | %6.0 | %6.7 | 0.1133 |
| İY/MS 2/0 | 10 | 8 | 80 | 16 | 6 / 64 | %9.4 | %4.4 – %19.0 | %5.9 | %6.7 | 0.0862 |
| İY/MS 2/2 | 1 | 8 | 8 | 0 | 7 / 8 | %87.5 | %52.9 – %97.8 | %67.3 | %18.9 | 0.1296 |
| İY/MS 2/2 | 3 | 8 | 24 | 0 | 16 / 24 | %66.7 | %46.7 – %82.0 | %59.1 | %18.9 | 0.2231 |
| İY/MS 2/2 | 5 | 8 | 40 | 4 | 20 / 36 | %55.6 | %39.6 – %70.5 | %54.3 | %18.9 | 0.2184 |
| İY/MS 2/2 | 10 | 8 | 80 | 13 | 28 / 67 | %41.8 | %30.7 – %53.7 | %45.3 | %18.9 | 0.2041 |

### 2026-12-19 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %85.5 | Tuttu |
| 2 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %83.8 | Tutmadı |
| 3 | 202612191900-maghreb-as-de-fes-horoya-ac | 19.12 11.25 | 22.00 | %77.5 | Tuttu |
| 4 | 202612191900-far-rabat-azam | 19.12 13.55 | 22.00 | %71.4 | Tuttu |
| 5 | 202612191600-primeiro-de-agosto-asko-kara | 19.12 11.25 | 19.00 | %68.3 | Tuttu |
| 6 | 202612191700-hnk-rijeka-nk-slaven-belupo | 19.12 11.25 | 20.00 | %68.2 | Eksik |
| 7 | 202612191730-worthing-fc-gateshead-fc | 19.12 11.25 | 20.30 | %66.8 | Tuttu |
| 8 | 202612191900-renaissance-de-berkane-simba-sc | 19.12 13.55 | 22.00 | %61.8 | Eksik |
| 9 | 202612191900-rs-berkane-simba-sc | 19.12 13.55 | 22.00 | %60.2 | Tuttu |
| 10 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %59.8 | Tutmadı |

</details>

<details><summary>MS X • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192030-deportivo-madryn-colon-de-santa-fe | 19.12 11.41 | 23.30 | %37.0 | Tutmadı |
| 2 | 202612191600-africain-mc-alger | 19.12 11.25 | 19.00 | %35.3 | Eksik |
| 3 | 202612191600-ir-tanger-union-touarga-sports | 19.12 11.25 | 19.00 | %32.3 | Eksik |
| 4 | 202612191630-vado-fc-asd-pineto-calcio | 19.12 11.25 | 19.30 | %31.5 | Tuttu |
| 5 | 202612191600-maccabi-petah-tikva-fc-bnei-sakhnin-fc | 19.12 11.25 | 19.00 | %31.5 | Eksik |
| 6 | 202612191800-alverca-vicente | 19.12 11.25 | 21.00 | %30.6 | Tutmadı |
| 7 | 202612191730-burgos-cf-girona | 19.12 11.25 | 20.30 | %30.4 | Tutmadı |
| 8 | 202612191630-us-livorno-1915-as-gubbio | 19.12 11.25 | 19.30 | %30.3 | Eksik |
| 9 | 202612191615-empoli-fc-uc-sampdoria | 19.12 11.25 | 19.15 | %30.3 | Tutmadı |
| 10 | 202612191600-zamalek-sc-young-africans-sc | 19.12 11.25 | 19.00 | %29.6 | Tutmadı |

</details>

<details><summary>MS 2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-la-st-pierre-de-milizac-psg | 19.12 13.55 | 23.00 | %97.1 | Tuttu |
| 2 | 202612191700-lannion-le-mans-fc | 19.12 11.25 | 20.00 | %93.3 | Tuttu |
| 3 | 202612191700-chateaubriant-stade-brestois-29 | 19.12 11.25 | 20.00 | %75.4 | Eksik |
| 4 | 202612191700-chateaubriant-brest | 19.12 11.25 | 20.00 | %75.4 | Tuttu |
| 5 | 202612191900-durban-city-fc-al-ahly-tripoli | 19.12 13.55 | 22.00 | %64.0 | Tuttu |
| 6 | 202612191730-ujpest-fc-ferencvarosi-tc | 19.12 11.25 | 20.30 | %61.6 | Eksik |
| 7 | 202612191730-asteras-tripolis-paok | 19.12 11.25 | 20.30 | %61.1 | Tuttu |
| 8 | 202612191730-ujpest-fc-budapest-ferencvarosi-budapest | 19.12 11.25 | 20.30 | %60.2 | Eksik |
| 9 | 202612191600-durban-city-fc-al-ahly-tripoli | 19.12 11.25 | 19.00 | %59.1 | Eksik |
| 10 | 202612191700-fc-botosani-fc-fcsb | 19.12 11.25 | 20.00 | %57.4 | Tutmadı |

</details>

<details><summary>2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %84.1 | Tuttu |
| 2 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %77.0 | Tutmadı |
| 3 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %75.5 | Eksik |
| 4 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %74.5 | Tuttu |
| 5 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %69.5 | Tutmadı |
| 6 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %69.5 | Tutmadı |
| 7 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %69.0 | Tutmadı |
| 8 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %68.5 | Tutmadı |
| 9 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %66.7 | Eksik |
| 10 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %65.5 | Eksik |

</details>

<details><summary>KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %72.8 | Tutmadı |
| 2 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %70.8 | Eksik |
| 3 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %70.0 | Tuttu |
| 4 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %66.9 | Eksik |
| 5 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %66.5 | Eksik |
| 6 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %65.8 | Tutmadı |
| 7 | 202612191730-real-sociedad-b-cordoba-cf | 19.12 11.25 | 20.30 | %65.5 | Tuttu |
| 8 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %65.3 | Tuttu |
| 9 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %65.0 | Tutmadı |
| 10 | 202612191730-liverpool-tottenham | 19.12 11.25 | 20.30 | %64.4 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %65.8 | Tutmadı |
| 2 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %63.7 | Eksik |
| 3 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %62.6 | Tuttu |
| 4 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %57.8 | Tutmadı |
| 5 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %57.5 | Tutmadı |
| 6 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %57.4 | Eksik |
| 7 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %56.8 | Tutmadı |
| 8 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %56.7 | Tutmadı |
| 9 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %56.5 | Eksik |
| 10 | 202612191730-real-sociedad-b-cordoba-cf | 19.12 11.25 | 20.30 | %55.4 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %74.9 | Tuttu |
| 2 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %62.1 | Tutmadı |
| 3 | 202612191730-worthing-fc-gateshead-fc | 19.12 11.25 | 20.30 | %48.9 | Tutmadı |
| 4 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %46.0 | Tutmadı |
| 5 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %45.9 | Tutmadı |
| 6 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %45.1 | Tutmadı |
| 7 | 202612191700-hnk-rijeka-nk-slaven-belupo | 19.12 11.25 | 20.00 | %45.1 | Eksik |
| 8 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %44.3 | Tutmadı |
| 9 | 202612191900-maghreb-as-de-fes-horoya-ac | 19.12 11.25 | 22.00 | %42.7 | Tuttu |
| 10 | 202612191730-liverpool-tottenham | 19.12 11.25 | 20.30 | %37.4 | Tuttu |

</details>

<details><summary>MS X &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %12.4 | Tutmadı |
| 2 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %11.1 | Eksik |
| 3 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %10.9 | Tutmadı |
| 4 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %10.7 | Eksik |
| 5 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %10.5 | Eksik |
| 6 | 202612191730-real-sociedad-b-cordoba-cf | 19.12 11.25 | 20.30 | %10.3 | Tuttu |
| 7 | 202612191730-liverpool-tottenham | 19.12 11.25 | 20.30 | %10.2 | Tutmadı |
| 8 | 202612191930-basel-fc-zurich | 19.12 11.25 | 22.30 | %10.0 | Eksik |
| 9 | 202612191730-maccabi-netanya-fc-beitar-jerusalem-fc | 19.12 11.25 | 20.30 | %9.9 | Tutmadı |
| 10 | 202612192000-fc-utrecht-heerenveen | 19.12 11.25 | 23.00 | %9.8 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191700-chateaubriant-stade-brestois-29 | 19.12 11.25 | 20.00 | %53.1 | Eksik |
| 2 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %46.3 | Eksik |
| 3 | 202612191730-ujpest-fc-ferencvarosi-tc | 19.12 11.25 | 20.30 | %45.1 | Eksik |
| 4 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %44.0 | Tutmadı |
| 5 | 202612191730-ujpest-fc-budapest-ferencvarosi-budapest | 19.12 11.25 | 20.30 | %43.9 | Eksik |
| 6 | 202612191700-fc-botosani-fc-fcsb | 19.12 11.25 | 20.00 | %39.8 | Tutmadı |
| 7 | 202612191730-asteras-tripolis-paok | 19.12 11.25 | 20.30 | %37.4 | Tuttu |
| 8 | 202612191530-sbv-excelsior-az | 19.12 11.25 | 18.30 | %36.9 | Tuttu |
| 9 | 202612191700-racing-club-de-france-football-le-havre-ac | 19.12 11.25 | 20.00 | %35.2 | Tuttu |
| 10 | 202612191700-lausanne-sport-st-gallen | 19.12 11.25 | 20.00 | %31.7 | Eksik |

</details>

<details><summary>İY 1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %66.9 | Tuttu |
| 2 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %62.7 | Tuttu |
| 3 | 202612191900-maghreb-as-de-fes-horoya-ac | 19.12 11.25 | 22.00 | %54.8 | Tuttu |
| 4 | 202612191900-far-rabat-azam | 19.12 13.55 | 22.00 | %51.3 | Tutmadı |
| 5 | 202612191730-worthing-fc-gateshead-fc | 19.12 11.25 | 20.30 | %49.9 | Tutmadı |
| 6 | 202612191700-hnk-rijeka-nk-slaven-belupo | 19.12 11.25 | 20.00 | %49.8 | Eksik |
| 7 | 202612191600-primeiro-de-agosto-asko-kara | 19.12 11.25 | 19.00 | %48.1 | Tutmadı |
| 8 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %46.3 | Tutmadı |
| 9 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %45.1 | Tuttu |
| 10 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %44.9 | Tutmadı |

</details>

<details><summary>İY X • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192030-deportivo-madryn-colon-de-santa-fe | 19.12 11.41 | 23.30 | %52.3 | Tuttu |
| 2 | 202612191600-africain-mc-alger | 19.12 11.25 | 19.00 | %51.7 | Eksik |
| 3 | 202612191600-ir-tanger-union-touarga-sports | 19.12 11.25 | 19.00 | %48.6 | Eksik |
| 4 | 202612191630-vado-fc-asd-pineto-calcio | 19.12 11.25 | 19.30 | %47.0 | Tutmadı |
| 5 | 202612191600-maccabi-petah-tikva-fc-bnei-sakhnin-fc | 19.12 11.25 | 19.00 | %46.4 | Eksik |
| 6 | 202612191900-rs-berkane-simba-sc | 19.12 13.55 | 22.00 | %46.2 | Tuttu |
| 7 | 202612191900-renaissance-de-berkane-simba-sc | 19.12 13.55 | 22.00 | %46.2 | Eksik |
| 8 | 202612191600-zamalek-sc-young-africans-sc | 19.12 11.25 | 19.00 | %46.1 | Tutmadı |
| 9 | 202612191800-alverca-vicente | 19.12 11.25 | 21.00 | %45.4 | Tuttu |
| 10 | 202612191630-us-livorno-1915-as-gubbio | 19.12 11.25 | 19.30 | %45.1 | Eksik |

</details>

<details><summary>İY 2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-la-st-pierre-de-milizac-psg | 19.12 13.55 | 23.00 | %82.9 | Tuttu |
| 2 | 202612191700-lannion-le-mans-fc | 19.12 11.25 | 20.00 | %77.3 | Tutmadı |
| 3 | 202612191700-chateaubriant-brest | 19.12 11.25 | 20.00 | %55.0 | Tutmadı |
| 4 | 202612191700-chateaubriant-stade-brestois-29 | 19.12 11.25 | 20.00 | %54.0 | Eksik |
| 5 | 202612191730-ujpest-fc-ferencvarosi-tc | 19.12 11.25 | 20.30 | %45.7 | Eksik |
| 6 | 202612191730-ujpest-fc-budapest-ferencvarosi-budapest | 19.12 11.25 | 20.30 | %44.7 | Eksik |
| 7 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %44.0 | Eksik |
| 8 | 202612191900-durban-city-fc-al-ahly-tripoli | 19.12 13.55 | 22.00 | %43.4 | Tuttu |
| 9 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %43.2 | Tutmadı |
| 10 | 202612191730-asteras-tripolis-paok | 19.12 11.25 | 20.30 | %43.2 | Tuttu |

</details>

<details><summary>İY 1.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %61.6 | Tuttu |
| 2 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %54.7 | Tutmadı |
| 3 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %52.2 | Eksik |
| 4 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %52.0 | Tutmadı |
| 5 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %47.7 | Tutmadı |
| 6 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %47.0 | Tutmadı |
| 7 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %46.6 | Tutmadı |
| 8 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %46.6 | Tutmadı |
| 9 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %45.3 | Eksik |
| 10 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %44.3 | Eksik |

</details>

<details><summary>İY KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %34.2 | Tutmadı |
| 2 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %32.0 | Eksik |
| 3 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %31.7 | Tutmadı |
| 4 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %28.6 | Tutmadı |
| 5 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %28.2 | Eksik |
| 6 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %27.8 | Tutmadı |
| 7 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %27.7 | Eksik |
| 8 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %27.6 | Tutmadı |
| 9 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %27.4 | Tutmadı |
| 10 | 202612191730-real-sociedad-b-cordoba-cf | 19.12 11.25 | 20.30 | %26.7 | Tuttu |

</details>

<details><summary>İki Yarıda KG Var • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %15.4 | Tutmadı |
| 2 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %13.9 | Eksik |
| 3 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %13.5 | Tutmadı |
| 4 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %10.9 | Eksik |
| 5 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %10.7 | Tutmadı |
| 6 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %10.6 | Tutmadı |
| 7 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %10.5 | Eksik |
| 8 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %10.5 | Tutmadı |
| 9 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %10.5 | Tutmadı |
| 10 | 202612191730-real-sociedad-b-cordoba-cf | 19.12 11.25 | 20.30 | %10.0 | Tutmadı |

</details>

<details><summary>5.5 Üst • 63 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %30.9 | Tutmadı |
| 2 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %21.5 | Tutmadı |
| 3 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %19.5 | Eksik |
| 4 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %18.9 | Tutmadı |
| 5 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %14.7 | Tutmadı |
| 6 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %14.3 | Tutmadı |
| 7 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %14.3 | Tutmadı |
| 8 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %13.9 | Tutmadı |
| 9 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %12.7 | Eksik |
| 10 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %11.9 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %63.7 | Tuttu |
| 2 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %59.8 | Tutmadı |
| 3 | 202612191900-maghreb-as-de-fes-horoya-ac | 19.12 11.25 | 22.00 | %51.9 | Tuttu |
| 4 | 202612191900-far-rabat-azam | 19.12 13.55 | 22.00 | %46.9 | Tutmadı |
| 5 | 202612191700-hnk-rijeka-nk-slaven-belupo | 19.12 11.25 | 20.00 | %44.6 | Eksik |
| 6 | 202612191730-worthing-fc-gateshead-fc | 19.12 11.25 | 20.30 | %43.9 | Tutmadı |
| 7 | 202612191600-primeiro-de-agosto-asko-kara | 19.12 11.25 | 19.00 | %43.7 | Tutmadı |
| 8 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %38.9 | Tutmadı |
| 9 | 202612191900-renaissance-de-berkane-simba-sc | 19.12 13.55 | 22.00 | %37.3 | Eksik |
| 10 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %37.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191830-ascoli-modena-fc-2018 | 19.12 11.25 | 21.30 | %6.3 | Tutmadı |
| 2 | 202612191600-ironi-tiberias-hapoel-ironi-kiryat-shmona-fc | 19.12 11.25 | 19.00 | %6.3 | Tutmadı |
| 3 | 202612191745-fortuna-sittard-sparta-rotterdam | 19.12 11.25 | 20.45 | %6.3 | Tutmadı |
| 4 | 202612191730-maccabi-netanya-fc-beitar-jerusalem-fc | 19.12 11.25 | 20.30 | %6.3 | Tutmadı |
| 5 | 202612191630-audace-cerignola-ssc-bari | 19.12 11.25 | 19.30 | %6.3 | Eksik |
| 6 | 202612191715-cercle-brugge-zulte-waregem | 19.12 11.25 | 20.15 | %6.3 | Tutmadı |
| 7 | 202612191930-basel-fc-zurich | 19.12 11.25 | 22.30 | %6.2 | Eksik |
| 8 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %6.2 | Eksik |
| 9 | 202612191630-campobasso-fc-reggiana-1919 | 19.12 11.25 | 19.30 | %6.2 | Eksik |
| 10 | 202612191945-roma-juventus | 19.12 11.25 | 22.45 | %6.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %5.0 | Eksik |
| 2 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %4.7 | Tutmadı |
| 3 | 202612191730-ujpest-fc-ferencvarosi-tc | 19.12 11.25 | 20.30 | %4.4 | Eksik |
| 4 | 202612191730-ujpest-fc-budapest-ferencvarosi-budapest | 19.12 11.25 | 20.30 | %4.3 | Eksik |
| 5 | 202612191700-chateaubriant-brest | 19.12 11.25 | 20.00 | %4.3 | Tutmadı |
| 6 | 202612191700-chateaubriant-stade-brestois-29 | 19.12 11.25 | 20.00 | %4.0 | Eksik |
| 7 | 202612191700-fc-botosani-fc-fcsb | 19.12 11.25 | 20.00 | %4.0 | Tutmadı |
| 8 | 202612191530-sbv-excelsior-az | 19.12 11.25 | 18.30 | %3.8 | Tutmadı |
| 9 | 202612191700-lausanne-sport-st-gallen | 19.12 11.25 | 20.00 | %3.8 | Eksik |
| 10 | 202612191730-real-sociedad-b-cordoba-cf | 19.12 11.25 | 20.30 | %3.8 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191900-maghreb-as-de-fes-horoya-ac | 19.12 11.25 | 22.00 | %23.2 | Tutmadı |
| 2 | 202612191900-renaissance-de-berkane-simba-sc | 19.12 13.55 | 22.00 | %22.2 | Eksik |
| 3 | 202612191600-primeiro-de-agosto-asko-kara | 19.12 11.25 | 19.00 | %21.9 | Tuttu |
| 4 | 202612191900-rs-berkane-simba-sc | 19.12 13.55 | 22.00 | %21.4 | Tuttu |
| 5 | 202612191900-far-rabat-azam | 19.12 13.55 | 22.00 | %21.4 | Tuttu |
| 6 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %20.2 | Tutmadı |
| 7 | 202612191700-hnk-rijeka-nk-slaven-belupo | 19.12 11.25 | 20.00 | %19.9 | Eksik |
| 8 | 202612191600-zamalek-sc-young-africans-sc | 19.12 11.25 | 19.00 | %19.1 | Tutmadı |
| 9 | 202612191730-worthing-fc-gateshead-fc | 19.12 11.25 | 20.30 | %18.6 | Tuttu |
| 10 | 202612191600-amazulu-kruger-united-fc | 19.12 11.25 | 19.00 | %18.2 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192030-deportivo-madryn-colon-de-santa-fe | 19.12 11.41 | 23.30 | %25.7 | Tutmadı |
| 2 | 202612191600-africain-mc-alger | 19.12 11.25 | 19.00 | %24.7 | Eksik |
| 3 | 202612191600-ir-tanger-union-touarga-sports | 19.12 11.25 | 19.00 | %21.4 | Eksik |
| 4 | 202612191630-vado-fc-asd-pineto-calcio | 19.12 11.25 | 19.30 | %20.1 | Tutmadı |
| 5 | 202612191600-maccabi-petah-tikva-fc-bnei-sakhnin-fc | 19.12 11.25 | 19.00 | %19.9 | Eksik |
| 6 | 202612191600-zamalek-sc-young-africans-sc | 19.12 11.25 | 19.00 | %19.7 | Tutmadı |
| 7 | 202612191900-rs-berkane-simba-sc | 19.12 13.55 | 22.00 | %19.1 | Tutmadı |
| 8 | 202612191800-alverca-vicente | 19.12 11.25 | 21.00 | %19.0 | Tutmadı |
| 9 | 202612191630-us-livorno-1915-as-gubbio | 19.12 11.25 | 19.30 | %18.9 | Eksik |
| 10 | 202612191730-burgos-cf-girona | 19.12 11.25 | 20.30 | %18.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191900-durban-city-fc-al-ahly-tripoli | 19.12 13.55 | 22.00 | %22.5 | Tutmadı |
| 2 | 202612191700-chateaubriant-stade-brestois-29 | 19.12 11.25 | 20.00 | %21.4 | Eksik |
| 3 | 202612191600-durban-city-fc-al-ahly-tripoli | 19.12 11.25 | 19.00 | %21.3 | Eksik |
| 4 | 202612191700-chateaubriant-brest | 19.12 11.25 | 20.00 | %20.4 | Tuttu |
| 5 | 202612191730-asteras-tripolis-paok | 19.12 11.25 | 20.30 | %20.2 | Tutmadı |
| 6 | 202612191700-racing-club-de-france-football-le-havre-ac | 19.12 11.25 | 20.00 | %18.3 | Tuttu |
| 7 | 202612191730-ujpest-fc-ferencvarosi-tc | 19.12 11.25 | 20.30 | %18.2 | Eksik |
| 8 | 202612191730-ujpest-fc-budapest-ferencvarosi-budapest | 19.12 11.25 | 20.30 | %17.9 | Eksik |
| 9 | 202612191700-fc-botosani-fc-fcsb | 19.12 11.25 | 20.00 | %17.8 | Tutmadı |
| 10 | 202612191530-sbv-excelsior-az | 19.12 11.25 | 18.30 | %17.8 | Tuttu |

</details>

<details><summary>İY/MS 2/1 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-barcelona-real-sociedad | 19.12 11.25 | 23.00 | %4.9 | Tutmadı |
| 2 | 202612191730-rb-leipzig-borussia-dortmund | 19.12 11.25 | 20.30 | %4.8 | Tutmadı |
| 3 | 202612191530-vvv-venlo-jong-fc-utrecht | 19.12 11.25 | 18.30 | %4.8 | Tutmadı |
| 4 | 202612191900-almere-city-fc-vitesse-arnhem | 19.12 11.25 | 22.00 | %4.5 | Tutmadı |
| 5 | 202612191730-forest-green-rovers-fc-scunthorpe-united-fc | 19.12 11.25 | 20.30 | %4.5 | Tutmadı |
| 6 | 202612191730-worthing-fc-gateshead-fc | 19.12 11.25 | 20.30 | %4.3 | Tutmadı |
| 7 | 202612191730-liverpool-tottenham | 19.12 11.25 | 20.30 | %3.9 | Tutmadı |
| 8 | 202612191600-al-qadisiyah-al-ahli-jeddah | 19.12 11.25 | 19.00 | %3.8 | Eksik |
| 9 | 202612191600-galatasaray-sk-alanyaspor | 19.12 11.25 | 19.00 | %3.7 | Tutmadı |
| 10 | 202612191700-hnk-rijeka-nk-slaven-belupo | 19.12 11.25 | 20.00 | %3.7 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612191830-ascoli-modena-fc-2018 | 19.12 11.25 | 21.30 | %6.1 | Tutmadı |
| 2 | 202612191600-ironi-tiberias-hapoel-ironi-kiryat-shmona-fc | 19.12 11.25 | 19.00 | %6.1 | Tutmadı |
| 3 | 202612191745-fortuna-sittard-sparta-rotterdam | 19.12 11.25 | 20.45 | %6.1 | Tutmadı |
| 4 | 202612191730-maccabi-netanya-fc-beitar-jerusalem-fc | 19.12 11.25 | 20.30 | %6.1 | Tutmadı |
| 5 | 202612191630-audace-cerignola-ssc-bari | 19.12 11.25 | 19.30 | %6.0 | Eksik |
| 6 | 202612191715-cercle-brugge-zulte-waregem | 19.12 11.25 | 20.15 | %6.0 | Tutmadı |
| 7 | 202612191530-sv-meppen-1912-fc-ingolstadt-04 | 19.12 11.25 | 18.30 | %6.0 | Eksik |
| 8 | 202612191930-basel-fc-zurich | 19.12 11.25 | 22.30 | %6.0 | Eksik |
| 9 | 202612191900-club-nxt-royal-francs-borains | 19.12 11.25 | 22.00 | %6.0 | Eksik |
| 10 | 202612191945-roma-juventus | 19.12 11.25 | 22.45 | %6.0 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 71 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612192000-la-st-pierre-de-milizac-psg | 19.12 13.55 | 23.00 | %82.2 | Tuttu |
| 2 | 202612191700-lannion-le-mans-fc | 19.12 11.25 | 20.00 | %75.7 | Tutmadı |
| 3 | 202612191700-chateaubriant-brest | 19.12 11.25 | 20.00 | %50.7 | Tutmadı |
| 4 | 202612191700-chateaubriant-stade-brestois-29 | 19.12 11.25 | 20.00 | %50.0 | Eksik |
| 5 | 202612191730-ujpest-fc-ferencvarosi-tc | 19.12 11.25 | 20.30 | %39.1 | Eksik |
| 6 | 202612191900-durban-city-fc-al-ahly-tripoli | 19.12 13.55 | 22.00 | %38.7 | Tuttu |
| 7 | 202612191730-ujpest-fc-budapest-ferencvarosi-budapest | 19.12 11.25 | 20.30 | %37.9 | Eksik |
| 8 | 202612191730-asteras-tripolis-paok | 19.12 11.25 | 20.30 | %37.4 | Tuttu |
| 9 | 202612191700-grasshopper-club-zurich-fc-luzern | 19.12 11.25 | 20.00 | %35.9 | Eksik |
| 10 | 202612191730-altrincham-fc-boreham-wood-fc | 19.12 11.25 | 20.30 | %35.8 | Tutmadı |

</details>
