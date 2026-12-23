# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-22

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 10 | 10 | 3 | 6 / 7 | %85.7 | %48.7 – %97.4 | %90.4 | %43.5 | 0.1239 |
| MS 1 | 3 | 10 | 30 | 3 | 24 / 27 | %88.9 | %71.9 – %96.1 | %85.2 | %43.5 | 0.0983 |
| MS 1 | 5 | 10 | 50 | 5 | 38 / 45 | %84.4 | %71.2 – %92.3 | %81.6 | %43.5 | 0.1239 |
| MS 1 | 10 | 10 | 100 | 12 | 66 / 88 | %75.0 | %65.0 – %82.9 | %75.2 | %43.5 | 0.1618 |
| MS X | 1 | 10 | 10 | 3 | 4 / 7 | %57.1 | %25.0 – %84.2 | %34.6 | %24.1 | 0.2960 |
| MS X | 3 | 10 | 30 | 6 | 12 / 24 | %50.0 | %31.4 – %68.6 | %33.2 | %24.1 | 0.2807 |
| MS X | 5 | 10 | 50 | 8 | 14 / 42 | %33.3 | %21.0 – %48.4 | %32.5 | %24.1 | 0.2201 |
| MS X | 10 | 10 | 100 | 16 | 28 / 84 | %33.3 | %24.2 – %43.9 | %31.0 | %24.1 | 0.2221 |
| MS 2 | 1 | 10 | 10 | 0 | 10 / 10 | %100.0 | %72.2 – %100.0 | %89.0 | %32.4 | 0.0156 |
| MS 2 | 3 | 10 | 30 | 1 | 26 / 29 | %89.7 | %73.6 – %96.4 | %82.9 | %32.4 | 0.0989 |
| MS 2 | 5 | 10 | 50 | 2 | 39 / 48 | %81.2 | %68.1 – %89.8 | %77.8 | %32.4 | 0.1369 |
| MS 2 | 10 | 10 | 100 | 11 | 60 / 89 | %67.4 | %57.1 – %76.3 | %68.7 | %32.4 | 0.1789 |
| 2.5 Üst | 1 | 10 | 10 | 0 | 7 / 10 | %70.0 | %39.7 – %89.2 | %79.1 | %54.8 | 0.2300 |
| 2.5 Üst | 3 | 10 | 30 | 0 | 22 / 30 | %73.3 | %55.6 – %85.8 | %76.0 | %54.8 | 0.1891 |
| 2.5 Üst | 5 | 10 | 50 | 0 | 36 / 50 | %72.0 | %58.3 – %82.5 | %74.0 | %54.8 | 0.2034 |
| 2.5 Üst | 10 | 10 | 100 | 4 | 65 / 96 | %67.7 | %57.8 – %76.2 | %70.2 | %54.8 | 0.2099 |
| KG Var | 1 | 10 | 10 | 0 | 6 / 10 | %60.0 | %31.3 – %83.2 | %67.8 | %56.3 | 0.2575 |
| KG Var | 3 | 10 | 30 | 1 | 17 / 29 | %58.6 | %40.7 – %74.5 | %66.8 | %56.3 | 0.2524 |
| KG Var | 5 | 10 | 50 | 1 | 29 / 49 | %59.2 | %45.2 – %71.8 | %65.9 | %56.3 | 0.2513 |
| KG Var | 10 | 10 | 100 | 10 | 55 / 90 | %61.1 | %50.8 – %70.5 | %63.6 | %56.3 | 0.2401 |
| 2.5 Üst & KG Var | 1 | 10 | 10 | 0 | 7 / 10 | %70.0 | %39.7 – %89.2 | %58.8 | %44.0 | 0.2458 |
| 2.5 Üst & KG Var | 3 | 10 | 30 | 1 | 17 / 29 | %58.6 | %40.7 – %74.5 | %58.0 | %44.0 | 0.2582 |
| 2.5 Üst & KG Var | 5 | 10 | 50 | 2 | 28 / 48 | %58.3 | %44.3 – %71.2 | %56.8 | %44.0 | 0.2464 |
| 2.5 Üst & KG Var | 10 | 10 | 100 | 7 | 50 / 93 | %53.8 | %43.7 – %63.5 | %53.9 | %44.0 | 0.2540 |
| MS 1 & 2.5 Üst | 1 | 10 | 10 | 0 | 7 / 10 | %70.0 | %39.7 – %89.2 | %69.2 | %26.7 | 0.2314 |
| MS 1 & 2.5 Üst | 3 | 10 | 30 | 0 | 18 / 30 | %60.0 | %42.3 – %75.4 | %62.0 | %26.7 | 0.2352 |
| MS 1 & 2.5 Üst | 5 | 10 | 50 | 1 | 27 / 49 | %55.1 | %41.3 – %68.1 | %58.5 | %26.7 | 0.2363 |
| MS 1 & 2.5 Üst | 10 | 10 | 100 | 3 | 46 / 97 | %47.4 | %37.8 – %57.3 | %51.6 | %26.7 | 0.2311 |
| MS X & 2.5 Üst | 1 | 10 | 10 | 0 | 1 / 10 | %10.0 | %1.8 – %40.4 | %10.5 | %7.7 | 0.0883 |
| MS X & 2.5 Üst | 3 | 10 | 30 | 1 | 1 / 29 | %3.4 | %0.6 – %17.2 | %10.1 | %7.7 | 0.0370 |
| MS X & 2.5 Üst | 5 | 10 | 50 | 1 | 5 / 49 | %10.2 | %4.4 – %21.8 | %9.8 | %7.7 | 0.0895 |
| MS X & 2.5 Üst | 10 | 10 | 100 | 9 | 9 / 91 | %9.9 | %5.3 – %17.7 | %9.2 | %7.7 | 0.0884 |
| MS 2 & 2.5 Üst | 1 | 10 | 10 | 0 | 9 / 10 | %90.0 | %59.6 – %98.2 | %65.7 | %20.3 | 0.1268 |
| MS 2 & 2.5 Üst | 3 | 10 | 30 | 0 | 20 / 30 | %66.7 | %48.8 – %80.8 | %57.3 | %20.3 | 0.2003 |
| MS 2 & 2.5 Üst | 5 | 10 | 50 | 1 | 30 / 49 | %61.2 | %47.2 – %73.6 | %52.3 | %20.3 | 0.2208 |
| MS 2 & 2.5 Üst | 10 | 10 | 100 | 5 | 43 / 95 | %45.3 | %35.6 – %55.3 | %43.7 | %20.3 | 0.2141 |
| İY 1 | 1 | 10 | 10 | 3 | 4 / 7 | %57.1 | %25.0 – %84.2 | %71.9 | %35.0 | 0.2683 |
| İY 1 | 3 | 10 | 30 | 3 | 18 / 27 | %66.7 | %47.8 – %81.4 | %65.4 | %35.0 | 0.2381 |
| İY 1 | 5 | 10 | 50 | 6 | 30 / 44 | %68.2 | %53.4 – %80.0 | %62.4 | %35.0 | 0.2294 |
| İY 1 | 10 | 10 | 100 | 14 | 50 / 86 | %58.1 | %47.6 – %68.0 | %57.2 | %35.0 | 0.2313 |
| İY X | 1 | 10 | 10 | 0 | 7 / 10 | %70.0 | %39.7 – %89.2 | %50.2 | %36.3 | 0.2337 |
| İY X | 3 | 10 | 30 | 6 | 14 / 24 | %58.3 | %38.8 – %75.5 | %48.9 | %36.3 | 0.2417 |
| İY X | 5 | 10 | 50 | 10 | 21 / 40 | %52.5 | %37.5 – %67.1 | %48.0 | %36.3 | 0.2383 |
| İY X | 10 | 10 | 100 | 22 | 38 / 78 | %48.7 | %37.9 – %59.6 | %46.6 | %36.3 | 0.2442 |
| İY 2 | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %71.1 | %28.7 | 0.1491 |
| İY 2 | 3 | 10 | 30 | 1 | 22 / 29 | %75.9 | %57.9 – %87.8 | %62.9 | %28.7 | 0.1874 |
| İY 2 | 5 | 10 | 50 | 2 | 31 / 48 | %64.6 | %50.4 – %76.6 | %58.0 | %28.7 | 0.2009 |
| İY 2 | 10 | 10 | 100 | 11 | 50 / 89 | %56.2 | %45.8 – %66.0 | %50.8 | %28.7 | 0.2132 |
| İY 1.5 Üst | 1 | 10 | 10 | 0 | 5 / 10 | %50.0 | %23.7 – %76.3 | %56.5 | %36.8 | 0.2833 |
| İY 1.5 Üst | 3 | 10 | 30 | 1 | 14 / 29 | %48.3 | %31.4 – %65.6 | %53.4 | %36.8 | 0.2482 |
| İY 1.5 Üst | 5 | 10 | 50 | 2 | 21 / 48 | %43.8 | %30.7 – %57.7 | %51.5 | %36.8 | 0.2502 |
| İY 1.5 Üst | 10 | 10 | 100 | 6 | 41 / 94 | %43.6 | %34.0 – %53.7 | %48.3 | %36.8 | 0.2484 |
| İY KG Var | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %29.2 | %20.5 | 0.1440 |
| İY KG Var | 3 | 10 | 30 | 4 | 5 / 26 | %19.2 | %8.5 – %37.9 | %28.6 | %20.5 | 0.1746 |
| İY KG Var | 5 | 10 | 50 | 5 | 9 / 45 | %20.0 | %10.9 – %33.8 | %27.9 | %20.5 | 0.1672 |
| İY KG Var | 10 | 10 | 100 | 12 | 18 / 88 | %20.5 | %13.3 – %30.0 | %26.4 | %20.5 | 0.1686 |
| İki Yarıda KG Var | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %11.7 | %5.9 | 0.0145 |
| İki Yarıda KG Var | 3 | 10 | 30 | 4 | 2 / 26 | %7.7 | %2.1 – %24.1 | %11.2 | %5.9 | 0.0758 |
| İki Yarıda KG Var | 5 | 10 | 50 | 5 | 4 / 45 | %8.9 | %3.5 – %20.7 | %10.7 | %5.9 | 0.0820 |
| İki Yarıda KG Var | 10 | 10 | 100 | 12 | 6 / 88 | %6.8 | %3.2 – %14.1 | %9.6 | %5.9 | 0.0648 |
| 5.5 Üst | 1 | 10 | 10 | 0 | 1 / 10 | %10.0 | %1.8 – %40.4 | %24.5 | %8.2 | 0.1253 |
| 5.5 Üst | 3 | 10 | 30 | 0 | 8 / 30 | %26.7 | %14.2 – %44.4 | %21.2 | %8.2 | 0.2004 |
| 5.5 Üst | 5 | 10 | 50 | 0 | 9 / 50 | %18.0 | %9.8 – %30.8 | %19.3 | %8.2 | 0.1447 |
| 5.5 Üst | 10 | 10 | 100 | 4 | 16 / 96 | %16.7 | %10.5 – %25.4 | %16.3 | %8.2 | 0.1350 |
| İY 1 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 0 / 3 | %0.0 | %0.0 – %56.2 | %35.2 | %11.7 | 0.1315 |
| İY 1 & İY 1.5 Üst | 3 | 3 | 9 | 0 | 0 / 9 | %0.0 | %0.0 – %29.9 | %30.4 | %11.7 | 0.0994 |
| İY 1 & İY 1.5 Üst | 5 | 3 | 15 | 0 | 0 / 15 | %0.0 | %0.0 – %20.4 | %27.8 | %11.7 | 0.0843 |
| İY 1 & İY 1.5 Üst | 10 | 3 | 30 | 2 | 4 / 28 | %14.3 | %5.7 – %31.5 | %24.4 | %11.7 | 0.1483 |
| İY X & İY 1.5 Üst | 1 | 3 | 3 | 0 | 0 / 3 | %0.0 | %0.0 – %56.2 | %14.4 | %8.0 | 0.0208 |
| İY X & İY 1.5 Üst | 3 | 3 | 9 | 1 | 0 / 8 | %0.0 | %0.0 – %32.4 | %14.1 | %8.0 | 0.0201 |
| İY X & İY 1.5 Üst | 5 | 3 | 15 | 1 | 0 / 14 | %0.0 | %0.0 – %21.5 | %14.0 | %8.0 | 0.0196 |
| İY X & İY 1.5 Üst | 10 | 3 | 30 | 4 | 0 / 26 | %0.0 | %0.0 – %12.9 | %13.4 | %8.0 | 0.0182 |
| İY 2 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 2 / 3 | %66.7 | %20.8 – %93.9 | %35.8 | %11.7 | 0.3177 |
| İY 2 & İY 1.5 Üst | 3 | 3 | 9 | 0 | 4 / 9 | %44.4 | %18.9 – %73.3 | %28.8 | %11.7 | 0.2278 |
| İY 2 & İY 1.5 Üst | 5 | 3 | 15 | 0 | 6 / 15 | %40.0 | %19.8 – %64.3 | %25.1 | %11.7 | 0.2215 |
| İY 2 & İY 1.5 Üst | 10 | 3 | 30 | 3 | 8 / 27 | %29.6 | %15.9 – %48.5 | %20.4 | %11.7 | 0.1864 |
| İY/MS 1/1 | 1 | 10 | 10 | 3 | 4 / 7 | %57.1 | %25.0 – %84.2 | %70.0 | %25.5 | 0.2624 |
| İY/MS 1/1 | 3 | 10 | 30 | 3 | 18 / 27 | %66.7 | %47.8 – %81.4 | %62.7 | %25.5 | 0.2416 |
| İY/MS 1/1 | 5 | 10 | 50 | 5 | 27 / 45 | %60.0 | %45.5 – %73.0 | %58.8 | %25.5 | 0.2428 |
| İY/MS 1/1 | 10 | 10 | 100 | 13 | 45 / 87 | %51.7 | %41.4 – %61.9 | %52.7 | %25.5 | 0.2354 |
| İY/MS 1/0 | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %6.4 | %6.0 | 0.1129 |
| İY/MS 1/0 | 3 | 10 | 30 | 6 | 1 / 24 | %4.2 | %0.7 – %20.2 | %6.3 | %6.0 | 0.0402 |
| İY/MS 1/0 | 5 | 10 | 50 | 8 | 1 / 42 | %2.4 | %0.4 – %12.3 | %6.2 | %6.0 | 0.0246 |
| İY/MS 1/0 | 10 | 10 | 100 | 18 | 5 / 82 | %6.1 | %2.6 – %13.5 | %6.1 | %6.0 | 0.0573 |
| İY/MS 1/2 | 1 | 10 | 10 | 2 | 1 / 8 | %12.5 | %2.2 – %47.1 | %4.7 | %3.5 | 0.1155 |
| İY/MS 1/2 | 3 | 10 | 30 | 5 | 1 / 25 | %4.0 | %0.7 – %19.5 | %4.5 | %3.5 | 0.0383 |
| İY/MS 1/2 | 5 | 10 | 50 | 8 | 3 / 42 | %7.1 | %2.5 – %19.0 | %4.4 | %3.5 | 0.0671 |
| İY/MS 1/2 | 10 | 10 | 100 | 12 | 3 / 88 | %3.4 | %1.2 – %9.5 | %4.0 | %3.5 | 0.0328 |
| İY/MS 0/1 | 1 | 10 | 10 | 1 | 0 / 9 | %0.0 | %0.0 – %29.9 | %22.1 | %15.4 | 0.0490 |
| İY/MS 0/1 | 3 | 10 | 30 | 2 | 6 / 28 | %21.4 | %10.2 – %39.5 | %21.2 | %15.4 | 0.1705 |
| İY/MS 0/1 | 5 | 10 | 50 | 6 | 10 / 44 | %22.7 | %12.8 – %37.0 | %20.7 | %15.4 | 0.1771 |
| İY/MS 0/1 | 10 | 10 | 100 | 11 | 18 / 89 | %20.2 | %13.2 – %29.7 | %19.8 | %15.4 | 0.1617 |
| İY/MS 0/0 | 1 | 10 | 10 | 0 | 4 / 10 | %40.0 | %16.8 – %68.7 | %23.1 | %11.9 | 0.2595 |
| İY/MS 0/0 | 3 | 10 | 30 | 7 | 7 / 23 | %30.4 | %15.6 – %50.9 | %22.0 | %11.9 | 0.2142 |
| İY/MS 0/0 | 5 | 10 | 50 | 11 | 8 / 39 | %20.5 | %10.8 – %35.5 | %21.4 | %11.9 | 0.1592 |
| İY/MS 0/0 | 10 | 10 | 100 | 21 | 16 / 79 | %20.3 | %12.9 – %30.4 | %19.9 | %11.9 | 0.1598 |
| İY/MS 0/2 | 1 | 10 | 10 | 0 | 1 / 10 | %10.0 | %1.8 – %40.4 | %22.6 | %9.1 | 0.1056 |
| İY/MS 0/2 | 3 | 10 | 30 | 4 | 5 / 26 | %19.2 | %8.5 – %37.9 | %21.6 | %9.1 | 0.1571 |
| İY/MS 0/2 | 5 | 10 | 50 | 4 | 9 / 46 | %19.6 | %10.7 – %33.2 | %20.9 | %9.1 | 0.1589 |
| İY/MS 0/2 | 10 | 10 | 100 | 12 | 16 / 88 | %18.2 | %11.5 – %27.5 | %19.7 | %9.1 | 0.1489 |
| İY/MS 2/1 | 1 | 10 | 10 | 3 | 0 / 7 | %0.0 | %0.0 – %35.4 | %4.5 | %2.7 | 0.0021 |
| İY/MS 2/1 | 3 | 10 | 30 | 9 | 0 / 21 | %0.0 | %0.0 – %15.5 | %4.5 | %2.7 | 0.0020 |
| İY/MS 2/1 | 5 | 10 | 50 | 11 | 0 / 39 | %0.0 | %0.0 – %9.0 | %4.3 | %2.7 | 0.0019 |
| İY/MS 2/1 | 10 | 10 | 100 | 17 | 4 / 83 | %4.8 | %1.9 – %11.7 | %4.1 | %2.7 | 0.0462 |
| İY/MS 2/0 | 1 | 10 | 10 | 2 | 0 / 8 | %0.0 | %0.0 – %32.4 | %6.1 | %6.3 | 0.0038 |
| İY/MS 2/0 | 3 | 10 | 30 | 6 | 3 / 24 | %12.5 | %4.3 – %31.0 | %6.1 | %6.3 | 0.1134 |
| İY/MS 2/0 | 5 | 10 | 50 | 7 | 3 / 43 | %7.0 | %2.4 – %18.6 | %6.0 | %6.3 | 0.0648 |
| İY/MS 2/0 | 10 | 10 | 100 | 19 | 6 / 81 | %7.4 | %3.4 – %15.2 | %5.9 | %6.3 | 0.0687 |
| İY/MS 2/2 | 1 | 10 | 10 | 1 | 8 / 9 | %88.9 | %56.5 – %98.0 | %69.2 | %19.8 | 0.1579 |
| İY/MS 2/2 | 3 | 10 | 30 | 1 | 20 / 29 | %69.0 | %50.8 – %82.7 | %59.9 | %19.8 | 0.2040 |
| İY/MS 2/2 | 5 | 10 | 50 | 2 | 28 / 48 | %58.3 | %44.3 – %71.2 | %54.2 | %19.8 | 0.2070 |
| İY/MS 2/2 | 10 | 10 | 100 | 12 | 42 / 88 | %47.7 | %37.6 – %58.0 | %46.0 | %19.8 | 0.2093 |

### 2026-12-22 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %90.5 | Tuttu |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %80.7 | Tuttu |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %78.6 | Tuttu |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %68.4 | Tuttu |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %65.7 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %63.7 | Tutmadı |
| 7 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %59.0 | Eksik |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %56.7 | Tuttu |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %54.1 | Eksik |
| 10 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %53.0 | Tutmadı |

</details>

<details><summary>MS X • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %37.5 | Tuttu |
| 2 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %34.0 | Tuttu |
| 3 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %32.4 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %30.6 | Tutmadı |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %29.4 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %28.4 | Tutmadı |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %28.1 | Tuttu |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %27.0 | Eksik |
| 9 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %26.3 | Tutmadı |
| 10 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %26.1 | Tutmadı |

</details>

<details><summary>MS 2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %77.9 | Tuttu |
| 2 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %77.6 | Eksik |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %51.0 | Tuttu |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %48.4 | Tuttu |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %44.2 | Tutmadı |
| 6 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %41.4 | Tutmadı |
| 7 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %39.6 | Eksik |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %37.0 | Eksik |
| 9 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %35.5 | Tutmadı |
| 10 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %34.5 | Tutmadı |

</details>

<details><summary>2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %66.5 | Tuttu |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %64.7 | Tuttu |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %59.5 | Tutmadı |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %57.1 | Tuttu |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %57.1 | Tuttu |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %55.5 | Tuttu |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %55.0 | Tuttu |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %53.0 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %50.5 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %49.0 | Tutmadı |

</details>

<details><summary>KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %60.1 | Tuttu |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %59.3 | Tuttu |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %58.6 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %57.2 | Tuttu |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %55.3 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %54.3 | Tutmadı |
| 7 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %53.3 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %53.1 | Eksik |
| 9 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %50.9 | Tuttu |
| 10 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %50.5 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %48.4 | Tuttu |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %48.1 | Tutmadı |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %47.3 | Tuttu |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %45.4 | Tuttu |
| 5 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %44.3 | Tuttu |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %41.3 | Tutmadı |
| 7 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %41.0 | Tuttu |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %40.9 | Tutmadı |
| 9 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %40.9 | Tutmadı |
| 10 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %40.4 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %57.5 | Tuttu |
| 2 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %45.1 | Tuttu |
| 3 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %39.9 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %38.8 | Tutmadı |
| 5 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %32.1 | Tutmadı |
| 6 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %29.4 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %28.3 | Eksik |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %27.4 | Tutmadı |
| 9 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %26.4 | Tuttu |
| 10 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %21.6 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %8.6 | Tutmadı |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %8.4 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.8 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %7.6 | Tutmadı |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %7.6 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %7.2 | Tutmadı |
| 7 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %6.6 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.6 | Eksik |
| 9 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.8 | Tuttu |
| 10 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %5.5 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %57.2 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %33.0 | Tuttu |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %29.3 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %23.6 | Tuttu |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %20.7 | Tutmadı |
| 6 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %19.9 | Tutmadı |
| 7 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %19.3 | Tutmadı |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %14.4 | Tutmadı |
| 9 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %14.4 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %13.6 | Eksik |

</details>

<details><summary>İY 1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %73.9 | Tuttu |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %59.8 | Tuttu |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %57.9 | Tuttu |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %50.1 | Tutmadı |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %47.8 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %46.5 | Tutmadı |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %43.0 | Tuttu |
| 8 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %42.8 | Eksik |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %42.0 | Eksik |
| 10 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %39.6 | Tutmadı |

</details>

<details><summary>İY X • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %52.5 | Tuttu |
| 2 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %48.6 | Tuttu |
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %47.3 | Tuttu |
| 4 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %45.7 | Tuttu |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %43.3 | Tutmadı |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %42.9 | Tuttu |
| 7 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %42.2 | Tutmadı |
| 8 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %42.2 | Tuttu |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %42.1 | Eksik |
| 10 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %41.0 | Tuttu |

</details>

<details><summary>İY 2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %56.9 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %56.6 | Tuttu |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %37.7 | Tutmadı |
| 4 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %34.1 | Tutmadı |
| 5 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %33.6 | Tutmadı |
| 6 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %32.7 | Eksik |
| 7 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %30.7 | Eksik |
| 8 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %29.9 | Tutmadı |
| 9 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %27.0 | Tutmadı |
| 10 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %27.0 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %44.6 | Tuttu |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %44.0 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %39.9 | Tutmadı |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %38.3 | Tuttu |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %38.0 | Tuttu |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %36.9 | Tuttu |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %36.4 | Tutmadı |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %35.4 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %33.6 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %32.6 | Tutmadı |

</details>

<details><summary>İY KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %23.1 | Tutmadı |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %22.9 | Tutmadı |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %22.5 | Tuttu |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %21.4 | Tutmadı |
| 5 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %20.3 | Tutmadı |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %19.7 | Tutmadı |
| 7 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %19.4 | Tutmadı |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %19.3 | Tutmadı |
| 9 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %19.0 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %18.9 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %7.4 | Tutmadı |
| 2 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.2 | Tutmadı |
| 3 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %7.1 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.3 | Tutmadı |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %5.4 | Tutmadı |
| 6 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %5.4 | Tutmadı |
| 7 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.3 | Tutmadı |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %5.1 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.0 | Eksik |
| 10 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %4.9 | Tutmadı |

</details>

<details><summary>5.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %12.0 | Tutmadı |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %11.5 | Tuttu |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %8.7 | Tutmadı |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %7.7 | Tutmadı |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %7.6 | Tutmadı |
| 6 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %7.0 | Tutmadı |
| 7 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.7 | Tutmadı |
| 8 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %6.1 | Tutmadı |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %5.3 | Tutmadı |
| 10 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %4.9 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %32.3 | Tutmadı |
| 2 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %23.9 | Tutmadı |
| 3 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %20.6 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %20.2 | Tutmadı |
| 5 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %16.1 | Tutmadı |
| 6 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %14.6 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %14.1 | Eksik |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %13.7 | Tutmadı |
| 9 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %13.5 | Tuttu |
| 10 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %10.9 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %13.1 | Tutmadı |
| 2 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %12.9 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.5 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %12.3 | Tutmadı |
| 5 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %11.9 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %11.7 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %11.4 | Eksik |
| 8 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %11.4 | Tutmadı |
| 9 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %10.5 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %10.5 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 16 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %30.9 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %16.3 | Tutmadı |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %14.7 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %11.1 | Tutmadı |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %10.5 | Tutmadı |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %9.5 | Tutmadı |
| 7 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %9.3 | Tutmadı |
| 8 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %7.2 | Tutmadı |
| 9 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.1 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.8 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %71.7 | Tuttu |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %56.4 | Tuttu |
| 3 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %54.5 | Tuttu |
| 4 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %44.9 | Tutmadı |
| 5 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %42.3 | Eksik |
| 6 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %40.7 | Tutmadı |
| 7 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %36.6 | Eksik |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %35.8 | Tuttu |
| 9 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %34.2 | Eksik |
| 10 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %32.4 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %6.3 | Tutmadı |
| 2 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %6.2 | Tutmadı |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %6.0 | Tutmadı |
| 4 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %6.0 | Tutmadı |
| 5 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %6.0 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.9 | Tutmadı |
| 7 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.8 | Tutmadı |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %5.7 | Eksik |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.6 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.6 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %4.1 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %4.1 | Tutmadı |
| 3 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %4.0 | Eksik |
| 4 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %3.6 | Eksik |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %3.6 | Tutmadı |
| 6 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %3.4 | Tutmadı |
| 7 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %2.9 | Eksik |
| 8 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %2.7 | Tutmadı |
| 9 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %2.5 | Tutmadı |
| 10 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %2.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221300-esperance-sportive-de-tunis-esperance-sportive-de-zarzis | 22.12 08.14 | 16.00 | %21.2 | Tutmadı |
| 2 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %20.6 | Tutmadı |
| 3 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %19.9 | Tuttu |
| 4 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %19.8 | Eksik |
| 5 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %19.6 | Tutmadı |
| 6 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %19.1 | Eksik |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.9 | Tutmadı |
| 8 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %17.7 | Tuttu |
| 9 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %17.4 | Tutmadı |
| 10 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %17.1 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %26.1 | Tuttu |
| 2 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %22.4 | Tuttu |
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %20.0 | Tutmadı |
| 4 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %20.0 | Tutmadı |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.4 | Tutmadı |
| 6 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %17.2 | Tutmadı |
| 7 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %16.7 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %16.0 | Eksik |
| 9 | 202612221100-ninh-binh-football-club-viettel | 22.12 06.58 | 14.00 | %15.9 | Tutmadı |
| 10 | 202612221130-bengaluru-fc-punjab-fc | 22.12 02.58 | 14.30 | %15.3 | Tuttu |

</details>

<details><summary>İY/MS 0/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %20.9 | Tutmadı |
| 2 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %20.6 | Eksik |
| 3 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %18.6 | Tuttu |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %17.0 | Tuttu |
| 5 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %16.3 | Tutmadı |
| 6 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %15.1 | Tutmadı |
| 7 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %14.9 | Tutmadı |
| 8 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %13.4 | Tutmadı |
| 9 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %12.5 | Tutmadı |
| 10 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %12.1 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221300-bolton-wanderers-fc-u21-wigan-athletic-u21 | 22.12 10.13 | 16.00 | %4.5 | Eksik |
| 2 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %3.9 | Eksik |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %3.8 | Tutmadı |
| 4 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %3.8 | Tutmadı |
| 5 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %3.7 | Eksik |
| 6 | 202612221330-kasimpasa-malatya-yesilyurt-belediyespor | 22.12 11.13 | 16.30 | %3.7 | Tutmadı |
| 7 | 202612221130-konyaspor-umraniyespor | 22.12 06.58 | 14.30 | %3.6 | Tutmadı |
| 8 | 202612221215-al-zulfi-al-akhdoud | 22.12 07.58 | 15.15 | %3.6 | Eksik |
| 9 | 202612221200-bangkok-united-fc-chiangrai-united | 22.12 07.58 | 15.00 | %3.4 | Tutmadı |
| 10 | 202612221215-al-raed-buraidah-al-jandal | 22.12 07.58 | 15.15 | %3.2 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %6.1 | Tutmadı |
| 2 | 202612221500-sumqayit-fk-fk-kapaz | 22.12 08.14 | 18.00 | %5.9 | Tutmadı |
| 3 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %5.8 | Tutmadı |
| 4 | 202612221100-rayong-fc-sisaket-united-fc | 22.12 02.12 | 14.00 | %5.7 | Tutmadı |
| 5 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %5.7 | Tutmadı |
| 6 | 202612221200-persebaya-surabaya-persik-kediri | 22.12 07.58 | 15.00 | %5.7 | Tutmadı |
| 7 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.6 | Tutmadı |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %5.5 | Eksik |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.4 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.4 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221500-bulut-yesil-insaat-adana-01-fk-amed-sportif-faaliyetler | 22.12 08.14 | 18.00 | %52.9 | Eksik |
| 2 | 202612221200-persijap-jepara-persija-jakarta | 22.12 07.58 | 15.00 | %52.8 | Tuttu |
| 3 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %30.4 | Tutmadı |
| 4 | 202612221500-asyut-petroleum-enppi | 22.12 08.14 | 18.00 | %27.2 | Tutmadı |
| 5 | 202612221400-fc-goa-atletico-de-kolkata | 22.12 08.14 | 17.00 | %25.9 | Tutmadı |
| 6 | 202612221300-sheffield-wednesday-u21-peterborough-united-u21 | 22.12 08.14 | 16.00 | %23.4 | Eksik |
| 7 | 202612221500-abu-qair-semad-wadi-degla-sc | 22.12 08.14 | 18.00 | %22.8 | Tutmadı |
| 8 | 202612221300-hull-city-u21-huddersfield-town-u21 | 22.12 08.14 | 16.00 | %21.5 | Eksik |
| 9 | 202612221000-hoang-anh-gia-lai-hong-linh-ha-tinh | 22.12 05.58 | 13.00 | %18.8 | Tutmadı |
| 10 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %18.7 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-22

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 11 | 11 | 1 | 10 / 10 | %100.0 | %72.2 – %100.0 | %88.5 | %42.1 | 0.0148 |
| MS 1 | 3 | 11 | 33 | 2 | 28 / 31 | %90.3 | %75.1 – %96.7 | %84.2 | %42.1 | 0.0875 |
| MS 1 | 5 | 11 | 55 | 3 | 42 / 52 | %80.8 | %68.1 – %89.2 | %79.8 | %42.1 | 0.1362 |
| MS 1 | 10 | 11 | 110 | 6 | 77 / 104 | %74.0 | %64.9 – %81.5 | %72.2 | %42.1 | 0.1620 |
| MS X | 1 | 11 | 11 | 3 | 4 / 8 | %50.0 | %21.5 – %78.5 | %33.6 | %25.0 | 0.2870 |
| MS X | 3 | 11 | 33 | 8 | 12 / 25 | %48.0 | %30.0 – %66.5 | %32.0 | %25.0 | 0.2793 |
| MS X | 5 | 11 | 55 | 11 | 21 / 44 | %47.7 | %33.8 – %62.1 | %30.9 | %25.0 | 0.2768 |
| MS X | 10 | 11 | 110 | 13 | 40 / 97 | %41.2 | %32.0 – %51.2 | %29.4 | %25.0 | 0.2557 |
| MS 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %86.2 | %32.9 | 0.0296 |
| MS 2 | 3 | 11 | 33 | 2 | 28 / 31 | %90.3 | %75.1 – %96.7 | %81.3 | %32.9 | 0.0987 |
| MS 2 | 5 | 11 | 55 | 6 | 40 / 49 | %81.6 | %68.6 – %90.0 | %75.2 | %32.9 | 0.1308 |
| MS 2 | 10 | 11 | 110 | 13 | 60 / 97 | %61.9 | %51.9 – %70.9 | %65.2 | %32.9 | 0.1882 |
| 2.5 Üst | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %80.8 | %55.1 | 0.2046 |
| 2.5 Üst | 3 | 11 | 33 | 1 | 22 / 32 | %68.8 | %51.4 – %82.0 | %77.0 | %55.1 | 0.2135 |
| 2.5 Üst | 5 | 11 | 55 | 2 | 35 / 53 | %66.0 | %52.6 – %77.3 | %74.7 | %55.1 | 0.2248 |
| 2.5 Üst | 10 | 11 | 110 | 5 | 69 / 105 | %65.7 | %56.2 – %74.1 | %70.9 | %55.1 | 0.2248 |
| KG Var | 1 | 11 | 11 | 2 | 4 / 9 | %44.4 | %18.9 – %73.3 | %70.0 | %54.4 | 0.3137 |
| KG Var | 3 | 11 | 33 | 4 | 20 / 29 | %69.0 | %50.8 – %82.7 | %67.9 | %54.4 | 0.2246 |
| KG Var | 5 | 11 | 55 | 4 | 28 / 51 | %54.9 | %41.4 – %67.7 | %66.5 | %54.4 | 0.2601 |
| KG Var | 10 | 11 | 110 | 9 | 67 / 101 | %66.3 | %56.7 – %74.8 | %63.9 | %54.4 | 0.2340 |
| 2.5 Üst & KG Var | 1 | 11 | 11 | 2 | 5 / 9 | %55.6 | %26.7 – %81.1 | %61.9 | %41.0 | 0.2678 |
| 2.5 Üst & KG Var | 3 | 11 | 33 | 3 | 15 / 30 | %50.0 | %33.2 – %66.8 | %59.5 | %41.0 | 0.2643 |
| 2.5 Üst & KG Var | 5 | 11 | 55 | 4 | 24 / 51 | %47.1 | %34.1 – %60.5 | %57.8 | %41.0 | 0.2621 |
| 2.5 Üst & KG Var | 10 | 11 | 110 | 7 | 53 / 103 | %51.5 | %41.9 – %60.9 | %54.9 | %41.0 | 0.2597 |
| MS 1 & 2.5 Üst | 1 | 11 | 11 | 0 | 7 / 11 | %63.6 | %35.4 – %84.8 | %68.9 | %25.3 | 0.2451 |
| MS 1 & 2.5 Üst | 3 | 11 | 33 | 0 | 18 / 33 | %54.5 | %38.0 – %70.2 | %61.8 | %25.3 | 0.2415 |
| MS 1 & 2.5 Üst | 5 | 11 | 55 | 0 | 29 / 55 | %52.7 | %39.8 – %65.3 | %57.1 | %25.3 | 0.2324 |
| MS 1 & 2.5 Üst | 10 | 11 | 110 | 4 | 49 / 106 | %46.2 | %37.0 – %55.7 | %49.9 | %25.3 | 0.2215 |
| MS X & 2.5 Üst | 1 | 11 | 11 | 2 | 3 / 9 | %33.3 | %12.1 – %64.6 | %11.2 | %7.7 | 0.2689 |
| MS X & 2.5 Üst | 3 | 11 | 33 | 4 | 4 / 29 | %13.8 | %5.5 – %30.6 | %10.4 | %7.7 | 0.1170 |
| MS X & 2.5 Üst | 5 | 11 | 55 | 4 | 8 / 51 | %15.7 | %8.2 – %28.0 | %9.9 | %7.7 | 0.1329 |
| MS X & 2.5 Üst | 10 | 11 | 110 | 10 | 13 / 100 | %13.0 | %7.8 – %21.0 | %9.1 | %7.7 | 0.1127 |
| MS 2 & 2.5 Üst | 1 | 11 | 11 | 0 | 9 / 11 | %81.8 | %52.3 – %94.9 | %64.7 | %22.0 | 0.1577 |
| MS 2 & 2.5 Üst | 3 | 11 | 33 | 2 | 21 / 31 | %67.7 | %50.1 – %81.4 | %56.4 | %22.0 | 0.2008 |
| MS 2 & 2.5 Üst | 5 | 11 | 55 | 3 | 33 / 52 | %63.5 | %49.9 – %75.2 | %50.2 | %22.0 | 0.2270 |
| MS 2 & 2.5 Üst | 10 | 11 | 110 | 7 | 50 / 103 | %48.5 | %39.1 – %58.1 | %41.2 | %22.0 | 0.2163 |
| İY 1 | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %69.9 | %37.5 | 0.2047 |
| İY 1 | 3 | 11 | 33 | 2 | 21 / 31 | %67.7 | %50.1 – %81.4 | %64.6 | %37.5 | 0.2265 |
| İY 1 | 5 | 11 | 55 | 3 | 33 / 52 | %63.5 | %49.9 – %75.2 | %60.5 | %37.5 | 0.2357 |
| İY 1 | 10 | 11 | 110 | 6 | 61 / 104 | %58.7 | %49.0 – %67.6 | %54.6 | %37.5 | 0.2354 |
| İY X | 1 | 11 | 11 | 1 | 5 / 10 | %50.0 | %23.7 – %76.3 | %49.5 | %33.3 | 0.2333 |
| İY X | 3 | 11 | 33 | 7 | 13 / 26 | %50.0 | %32.1 – %67.9 | %47.8 | %33.3 | 0.2368 |
| İY X | 5 | 11 | 55 | 13 | 18 / 42 | %42.9 | %29.1 – %57.8 | %46.8 | %33.3 | 0.2351 |
| İY X | 10 | 11 | 110 | 18 | 38 / 92 | %41.3 | %31.8 – %51.5 | %44.7 | %33.3 | 0.2329 |
| İY 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %67.5 | %29.2 | 0.1174 |
| İY 2 | 3 | 11 | 33 | 1 | 25 / 32 | %78.1 | %61.2 – %89.0 | %60.6 | %29.2 | 0.2005 |
| İY 2 | 5 | 11 | 55 | 7 | 32 / 48 | %66.7 | %52.5 – %78.3 | %56.2 | %29.2 | 0.2151 |
| İY 2 | 10 | 11 | 110 | 13 | 52 / 97 | %53.6 | %43.7 – %63.2 | %48.1 | %29.2 | 0.2262 |
| İY 1.5 Üst | 1 | 11 | 11 | 0 | 5 / 11 | %45.5 | %21.3 – %72.0 | %57.8 | %34.7 | 0.2724 |
| İY 1.5 Üst | 3 | 11 | 33 | 0 | 15 / 33 | %45.5 | %29.8 – %62.0 | %54.0 | %34.7 | 0.2457 |
| İY 1.5 Üst | 5 | 11 | 55 | 2 | 22 / 53 | %41.5 | %29.3 – %54.9 | %52.2 | %34.7 | 0.2497 |
| İY 1.5 Üst | 10 | 11 | 110 | 5 | 41 / 105 | %39.0 | %30.3 – %48.6 | %48.9 | %34.7 | 0.2401 |
| İY KG Var | 1 | 11 | 11 | 2 | 2 / 9 | %22.2 | %6.3 – %54.7 | %31.3 | %16.8 | 0.1858 |
| İY KG Var | 3 | 11 | 33 | 4 | 7 / 29 | %24.1 | %12.2 – %42.1 | %29.9 | %16.8 | 0.1847 |
| İY KG Var | 5 | 11 | 55 | 4 | 11 / 51 | %21.6 | %12.5 – %34.6 | %28.8 | %16.8 | 0.1706 |
| İY KG Var | 10 | 11 | 110 | 7 | 23 / 103 | %22.3 | %15.4 – %31.3 | %27.0 | %16.8 | 0.1732 |
| İki Yarıda KG Var | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %13.3 | %5.3 | 0.0958 |
| İki Yarıda KG Var | 3 | 11 | 33 | 4 | 4 / 29 | %13.8 | %5.5 – %30.6 | %12.1 | %5.3 | 0.1206 |
| İki Yarıda KG Var | 5 | 11 | 55 | 4 | 5 / 51 | %9.8 | %4.3 – %21.0 | %11.3 | %5.3 | 0.0893 |
| İki Yarıda KG Var | 10 | 11 | 110 | 7 | 7 / 103 | %6.8 | %3.3 – %13.4 | %10.0 | %5.3 | 0.0646 |
| 5.5 Üst | 1 | 11 | 11 | 0 | 3 / 11 | %27.3 | %9.7 – %56.6 | %25.9 | %8.6 | 0.2208 |
| 5.5 Üst | 3 | 11 | 33 | 1 | 7 / 32 | %21.9 | %11.0 – %38.8 | %21.9 | %8.6 | 0.1673 |
| 5.5 Üst | 5 | 11 | 55 | 2 | 11 / 53 | %20.8 | %12.0 – %33.5 | %19.7 | %8.6 | 0.1628 |
| 5.5 Üst | 10 | 11 | 110 | 5 | 18 / 105 | %17.1 | %11.1 – %25.5 | %16.5 | %8.6 | 0.1421 |
| İY 1 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 1 / 3 | %33.3 | %6.1 – %79.2 | %38.2 | %12.9 | 0.2113 |
| İY 1 & İY 1.5 Üst | 3 | 3 | 9 | 0 | 1 / 9 | %11.1 | %2.0 – %43.5 | %32.2 | %12.9 | 0.1296 |
| İY 1 & İY 1.5 Üst | 5 | 3 | 15 | 1 | 2 / 14 | %14.3 | %4.0 – %39.9 | %29.2 | %12.9 | 0.1324 |
| İY 1 & İY 1.5 Üst | 10 | 3 | 30 | 2 | 5 / 28 | %17.9 | %7.9 – %35.6 | %23.4 | %12.9 | 0.1436 |
| İY X & İY 1.5 Üst | 1 | 3 | 3 | 0 | 0 / 3 | %0.0 | %0.0 – %56.2 | %14.5 | %5.7 | 0.0212 |
| İY X & İY 1.5 Üst | 3 | 3 | 9 | 2 | 0 / 7 | %0.0 | %0.0 – %35.4 | %14.1 | %5.7 | 0.0199 |
| İY X & İY 1.5 Üst | 5 | 3 | 15 | 2 | 0 / 13 | %0.0 | %0.0 – %22.8 | %13.8 | %5.7 | 0.0193 |
| İY X & İY 1.5 Üst | 10 | 3 | 30 | 4 | 1 / 26 | %3.8 | %0.7 – %18.9 | %13.2 | %5.7 | 0.0458 |
| İY 2 & İY 1.5 Üst | 1 | 3 | 3 | 0 | 2 / 3 | %66.7 | %20.8 – %93.9 | %32.6 | %14.3 | 0.3643 |
| İY 2 & İY 1.5 Üst | 3 | 3 | 9 | 1 | 4 / 8 | %50.0 | %21.5 – %78.5 | %25.6 | %14.3 | 0.3054 |
| İY 2 & İY 1.5 Üst | 5 | 3 | 15 | 1 | 5 / 14 | %35.7 | %16.3 – %61.2 | %21.3 | %14.3 | 0.2317 |
| İY 2 & İY 1.5 Üst | 10 | 3 | 30 | 5 | 9 / 25 | %36.0 | %20.2 – %55.5 | %16.7 | %14.3 | 0.2581 |
| İY/MS 1/1 | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %67.6 | %27.4 | 0.2054 |
| İY/MS 1/1 | 3 | 11 | 33 | 2 | 20 / 31 | %64.5 | %46.9 – %78.9 | %61.7 | %27.4 | 0.2385 |
| İY/MS 1/1 | 5 | 11 | 55 | 3 | 31 / 52 | %59.6 | %46.1 – %71.8 | %56.9 | %27.4 | 0.2444 |
| İY/MS 1/1 | 10 | 11 | 110 | 5 | 53 / 105 | %50.5 | %41.1 – %59.9 | %49.6 | %27.4 | 0.2331 |
| İY/MS 1/0 | 1 | 11 | 11 | 1 | 2 / 10 | %20.0 | %5.7 – %51.0 | %6.3 | %6.3 | 0.1786 |
| İY/MS 1/0 | 3 | 11 | 33 | 4 | 3 / 29 | %10.3 | %3.6 – %26.4 | %6.2 | %6.3 | 0.0944 |
| İY/MS 1/0 | 5 | 11 | 55 | 7 | 5 / 48 | %10.4 | %4.5 – %22.2 | %6.2 | %6.3 | 0.0952 |
| İY/MS 1/0 | 10 | 11 | 110 | 14 | 9 / 96 | %9.4 | %5.0 – %16.9 | %6.1 | %6.3 | 0.0862 |
| İY/MS 1/2 | 1 | 11 | 11 | 2 | 2 / 9 | %22.2 | %6.3 – %54.7 | %4.7 | %3.8 | 0.2028 |
| İY/MS 1/2 | 3 | 11 | 33 | 6 | 2 / 27 | %7.4 | %2.1 – %23.4 | %4.5 | %3.8 | 0.0689 |
| İY/MS 1/2 | 5 | 11 | 55 | 8 | 3 / 47 | %6.4 | %2.2 – %17.2 | %4.4 | %3.8 | 0.0598 |
| İY/MS 1/2 | 10 | 11 | 110 | 14 | 4 / 96 | %4.2 | %1.6 – %10.2 | %4.0 | %3.8 | 0.0396 |
| İY/MS 0/1 | 1 | 11 | 11 | 0 | 3 / 11 | %27.3 | %9.7 – %56.6 | %21.6 | %11.9 | 0.2041 |
| İY/MS 0/1 | 3 | 11 | 33 | 2 | 9 / 31 | %29.0 | %16.1 – %46.6 | %20.9 | %11.9 | 0.2129 |
| İY/MS 0/1 | 5 | 11 | 55 | 3 | 11 / 52 | %21.2 | %12.2 – %34.0 | %20.4 | %11.9 | 0.1650 |
| İY/MS 0/1 | 10 | 11 | 110 | 6 | 21 / 104 | %20.2 | %13.6 – %28.9 | %19.4 | %11.9 | 0.1594 |
| İY/MS 0/0 | 1 | 11 | 11 | 1 | 2 / 10 | %20.0 | %5.7 – %51.0 | %22.5 | %11.9 | 0.1526 |
| İY/MS 0/0 | 3 | 11 | 33 | 6 | 6 / 27 | %22.2 | %10.6 – %40.8 | %21.0 | %11.9 | 0.1683 |
| İY/MS 0/0 | 5 | 11 | 55 | 11 | 9 / 44 | %20.5 | %11.2 – %34.5 | %19.9 | %11.9 | 0.1578 |
| İY/MS 0/0 | 10 | 11 | 110 | 17 | 16 / 93 | %17.2 | %10.9 – %26.1 | %18.2 | %11.9 | 0.1380 |
| İY/MS 0/2 | 1 | 11 | 11 | 1 | 2 / 10 | %20.0 | %5.7 – %51.0 | %22.2 | %9.5 | 0.1641 |
| İY/MS 0/2 | 3 | 11 | 33 | 5 | 6 / 28 | %21.4 | %10.2 – %39.5 | %21.1 | %9.5 | 0.1706 |
| İY/MS 0/2 | 5 | 11 | 55 | 7 | 10 / 48 | %20.8 | %11.7 – %34.3 | %20.3 | %9.5 | 0.1669 |
| İY/MS 0/2 | 10 | 11 | 110 | 18 | 16 / 92 | %17.4 | %11.0 – %26.4 | %19.0 | %9.5 | 0.1432 |
| İY/MS 2/1 | 1 | 11 | 11 | 0 | 0 / 11 | %0.0 | %0.0 – %25.9 | %4.6 | %3.0 | 0.0022 |
| İY/MS 2/1 | 3 | 11 | 33 | 2 | 1 / 31 | %3.2 | %0.6 – %16.2 | %4.5 | %3.0 | 0.0318 |
| İY/MS 2/1 | 5 | 11 | 55 | 5 | 2 / 50 | %4.0 | %1.1 – %13.5 | %4.4 | %3.0 | 0.0386 |
| İY/MS 2/1 | 10 | 11 | 110 | 10 | 3 / 100 | %3.0 | %1.0 – %8.5 | %4.1 | %3.0 | 0.0293 |
| İY/MS 2/0 | 1 | 11 | 11 | 1 | 1 / 10 | %10.0 | %1.8 – %40.4 | %6.1 | %6.3 | 0.0912 |
| İY/MS 2/0 | 3 | 11 | 33 | 4 | 3 / 29 | %10.3 | %3.6 – %26.4 | %6.0 | %6.3 | 0.0944 |
| İY/MS 2/0 | 5 | 11 | 55 | 7 | 5 / 48 | %10.4 | %4.5 – %22.2 | %6.0 | %6.3 | 0.0949 |
| İY/MS 2/0 | 10 | 11 | 110 | 15 | 8 / 95 | %8.4 | %4.3 – %15.7 | %5.9 | %6.3 | 0.0777 |
| İY/MS 2/2 | 1 | 11 | 11 | 0 | 10 / 11 | %90.9 | %62.3 – %98.4 | %64.9 | %19.8 | 0.1480 |
| İY/MS 2/2 | 3 | 11 | 33 | 2 | 22 / 31 | %71.0 | %53.4 – %83.9 | %58.0 | %19.8 | 0.2240 |
| İY/MS 2/2 | 5 | 11 | 55 | 7 | 28 / 48 | %58.3 | %44.3 – %71.2 | %52.0 | %19.8 | 0.2192 |
| İY/MS 2/2 | 10 | 11 | 110 | 15 | 42 / 95 | %44.2 | %34.6 – %54.2 | %42.8 | %19.8 | 0.2124 |

### 2026-12-22 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %90.5 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %83.2 | Tuttu |
| 3 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %82.8 | Tuttu |
| 4 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %71.5 | Tutmadı |
| 5 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %68.6 | Tuttu |
| 6 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %66.7 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %56.7 | Tuttu |
| 8 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %54.7 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %53.9 | Eksik |
| 10 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %53.2 | Tutmadı |

</details>

<details><summary>MS X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %37.5 | Tuttu |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %30.4 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %28.6 | Eksik |
| 4 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %28.1 | Tuttu |
| 5 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %27.0 | Eksik |
| 6 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %26.9 | Eksik |
| 7 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %26.6 | Tuttu |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %26.0 | Tuttu |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %25.2 | Tutmadı |
| 10 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %23.4 | Tutmadı |

</details>

<details><summary>MS 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %59.1 | Tuttu |
| 2 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %53.8 | Eksik |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %52.7 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %51.0 | Tuttu |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %35.5 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %27.4 | Tutmadı |
| 7 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %26.1 | Eksik |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %25.8 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %24.5 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %24.3 | Eksik |

</details>

<details><summary>2.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %78.6 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %71.0 | Tuttu |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %64.4 | Tuttu |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %62.5 | Tuttu |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %59.5 | Tutmadı |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %58.6 | Tuttu |
| 7 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %57.8 | Tutmadı |
| 8 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %55.0 | Tuttu |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %52.5 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %48.5 | Eksik |

</details>

<details><summary>KG Var • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %63.5 | Tuttu |
| 2 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %60.7 | Tuttu |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %59.8 | Tuttu |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %58.6 | Tutmadı |
| 5 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %57.5 | Tuttu |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %57.2 | Tuttu |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %56.0 | Tuttu |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %53.1 | Eksik |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %51.6 | Tuttu |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %49.4 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %53.6 | Tuttu |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %53.2 | Tuttu |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %50.3 | Tuttu |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %48.8 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %48.1 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %45.4 | Tuttu |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %43.8 | Tuttu |
| 8 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %43.7 | Tuttu |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %42.3 | Tuttu |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %40.1 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %69.0 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %63.9 | Tuttu |
| 3 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %46.2 | Tuttu |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %38.8 | Tutmadı |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %38.4 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %30.8 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %29.8 | Tutmadı |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %29.4 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %28.3 | Eksik |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %14.4 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.5 | Tutmadı |
| 2 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %9.2 | Tutmadı |
| 3 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.8 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %7.7 | Tutmadı |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %7.6 | Tutmadı |
| 6 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %7.4 | Tuttu |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.6 | Eksik |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.8 | Tuttu |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %5.5 | Tutmadı |
| 10 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %4.8 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %42.0 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %33.0 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %27.0 | Eksik |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %17.8 | Tutmadı |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %16.5 | Tuttu |
| 6 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %15.3 | Tutmadı |
| 7 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %14.4 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %13.6 | Eksik |
| 9 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.9 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %9.8 | Tutmadı |

</details>

<details><summary>İY 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %73.9 | Tuttu |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %64.0 | Tuttu |
| 3 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %63.2 | Tutmadı |
| 4 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %52.3 | Tutmadı |
| 5 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %50.5 | Tuttu |
| 6 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %49.8 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %43.0 | Tuttu |
| 8 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %41.6 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %41.5 | Eksik |
| 10 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %41.4 | Tutmadı |

</details>

<details><summary>İY X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %52.5 | Tuttu |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %47.8 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %46.2 | Eksik |
| 4 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %43.6 | Eksik |
| 5 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %43.3 | Tutmadı |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %42.1 | Eksik |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %40.6 | Tutmadı |
| 8 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %39.8 | Tuttu |
| 9 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %39.2 | Tutmadı |
| 10 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %37.2 | Tutmadı |

</details>

<details><summary>İY 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %43.5 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %37.7 | Tutmadı |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %37.2 | Eksik |
| 4 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %36.9 | Eksik |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %25.5 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %24.4 | Tutmadı |
| 7 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %23.6 | Eksik |
| 8 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %22.6 | Tuttu |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %22.6 | Tutmadı |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %22.2 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %56.3 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %49.2 | Tutmadı |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %43.5 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %41.7 | Tuttu |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %39.9 | Tutmadı |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %39.4 | Tutmadı |
| 7 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %38.2 | Tutmadı |
| 8 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %36.4 | Tutmadı |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %34.9 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %32.2 | Eksik |

</details>

<details><summary>İY KG Var • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %26.0 | Tutmadı |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %25.8 | Tutmadı |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %23.8 | Tutmadı |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %23.1 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %22.9 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %21.4 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %20.7 | Tutmadı |
| 8 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %20.2 | Tutmadı |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %19.7 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %18.9 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.3 | Tutmadı |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %8.6 | Tutmadı |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %7.8 | Tutmadı |
| 4 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %7.6 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.2 | Tutmadı |
| 6 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.3 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.9 | Tutmadı |
| 8 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %5.2 | Tutmadı |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %5.2 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.0 | Eksik |

</details>

<details><summary>5.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %23.2 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %15.8 | Tutmadı |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %11.3 | Tutmadı |
| 4 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %10.0 | Tuttu |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %8.7 | Tutmadı |
| 6 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %8.3 | Tutmadı |
| 7 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %8.0 | Tutmadı |
| 8 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %6.7 | Tutmadı |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.9 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %4.7 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %41.3 | Tuttu |
| 2 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %37.2 | Tutmadı |
| 3 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %24.6 | Tutmadı |
| 4 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %20.5 | Tutmadı |
| 5 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %20.2 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %15.8 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %15.0 | Tutmadı |
| 8 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %14.6 | Tutmadı |
| 9 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %14.1 | Eksik |
| 10 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %7.8 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %13.7 | Tutmadı |
| 2 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %13.1 | Tutmadı |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %12.8 | Tutmadı |
| 4 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.5 | Tutmadı |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %12.3 | Tutmadı |
| 6 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %12.1 | Tutmadı |
| 7 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %11.4 | Eksik |
| 8 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %10.8 | Tutmadı |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %10.6 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %10.5 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 13 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %21.4 | Tuttu |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %16.3 | Tutmadı |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %12.9 | Eksik |
| 4 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %9.3 | Tutmadı |
| 5 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %9.3 | Tutmadı |
| 6 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %7.8 | Tutmadı |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %7.1 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %6.8 | Eksik |
| 9 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %6.5 | Tutmadı |
| 10 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %4.9 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %71.7 | Tuttu |
| 2 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %60.5 | Tuttu |
| 3 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %60.1 | Tutmadı |
| 4 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %47.5 | Tutmadı |
| 5 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %45.2 | Tuttu |
| 6 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %43.9 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %35.8 | Tuttu |
| 8 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %34.2 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %33.8 | Eksik |
| 10 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %33.3 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %6.2 | Tuttu |
| 2 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.8 | Tutmadı |
| 3 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %5.8 | Tutmadı |
| 4 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.7 | Tuttu |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.6 | Tutmadı |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.6 | Eksik |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.4 | Tuttu |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %5.4 | Tutmadı |
| 9 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %5.2 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %5.1 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %4.2 | Tutmadı |
| 2 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %3.6 | Tutmadı |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %3.0 | Eksik |
| 4 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %2.7 | Eksik |
| 5 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %2.6 | Eksik |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %2.4 | Tutmadı |
| 7 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %2.4 | Tutmadı |
| 8 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %2.3 | Eksik |
| 9 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %2.1 | Tutmadı |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %1.9 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %20.3 | Tutmadı |
| 2 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %19.7 | Tutmadı |
| 3 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %19.5 | Tutmadı |
| 4 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %19.3 | Tutmadı |
| 5 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %18.4 | Tutmadı |
| 6 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.9 | Tutmadı |
| 7 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %17.8 | Tutmadı |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %17.1 | Tutmadı |
| 9 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %16.5 | Eksik |
| 10 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %16.4 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %26.1 | Tuttu |
| 2 | 202612221900-cr-belouizdad-js-kabylie | 22.12 12.13 | 22.00 | %20.8 | Tuttu |
| 3 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %18.8 | Eksik |
| 4 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %17.4 | Tutmadı |
| 5 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %16.6 | Eksik |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %16.0 | Eksik |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %14.9 | Tutmadı |
| 8 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %14.4 | Tutmadı |
| 9 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %14.2 | Tutmadı |
| 10 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %12.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %20.1 | Eksik |
| 2 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %19.0 | Eksik |
| 3 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %18.1 | Tutmadı |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %17.0 | Tuttu |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %15.1 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %10.0 | Tutmadı |
| 7 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %9.8 | Tutmadı |
| 8 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %9.6 | Eksik |
| 9 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %9.0 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %8.7 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-luton-town-crystal-palace-u21 | 22.12 12.13 | 22.00 | %4.5 | Tutmadı |
| 2 | 202612221900-wycombe-arsenal-u21 | 22.12 12.13 | 22.00 | %4.4 | Tutmadı |
| 3 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %4.2 | Eksik |
| 4 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %4.0 | Eksik |
| 5 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %4.0 | Tutmadı |
| 6 | 202612222045-sporting-cp-estoril-praia | 22.12 12.13 | 23.45 | %3.9 | Tuttu |
| 7 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %3.8 | Tutmadı |
| 8 | 202612221730-fenerbahce-erzincanspor | 22.12 09.14 | 20.30 | %3.8 | Tutmadı |
| 9 | 202612221845-braga-academico-de-viseu | 22.12 12.13 | 21.45 | %3.7 | Tutmadı |
| 10 | 202612221945-caernarfon-town-haverfordwest-county | 22.12 12.13 | 22.45 | %3.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %6.0 | Tutmadı |
| 2 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %5.6 | Tutmadı |
| 3 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %5.6 | Tutmadı |
| 4 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %5.5 | Tutmadı |
| 5 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %5.4 | Tutmadı |
| 6 | 202612221800-ud-leiria-fc-felgueiras-1932 | 22.12 09.14 | 21.00 | %5.4 | Eksik |
| 7 | 202612221800-national-bank-of-egypt-club-el-qanah-sc | 22.12 09.14 | 21.00 | %5.2 | Tutmadı |
| 8 | 202612221530-istanbul-basaksehir-bursaspor | 22.12 08.14 | 18.30 | %5.2 | Tutmadı |
| 9 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %5.0 | Eksik |
| 10 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %4.9 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612221900-barnet-leicester | 22.12 12.13 | 22.00 | %36.8 | Tuttu |
| 2 | 202612221700-asyut-petroleum-enppi | 22.12 12.13 | 20.00 | %31.0 | Eksik |
| 3 | 202612221525-jeddah-club-al-anwar-club | 22.12 12.13 | 18.25 | %30.7 | Eksik |
| 4 | 202612221800-fc-porto-b-sporting-cp-b | 22.12 09.14 | 21.00 | %30.4 | Tutmadı |
| 5 | 202612221800-ghazl-el-mahalla-sc-el-mokawloon-el-arab-sc | 22.12 09.14 | 21.00 | %18.7 | Tutmadı |
| 6 | 202612221945-mansfield-leyton-orient | 22.12 12.13 | 22.45 | %15.0 | Tutmadı |
| 7 | 202612221900-charlton-athletic-u21-stoke-city-u21 | 22.12 15.29 | 22.00 | %14.5 | Eksik |
| 8 | 202612221900-notts-county-blackpool | 22.12 12.13 | 22.00 | %13.9 | Tutmadı |
| 9 | 202612221900-west-ham-u21-millwall-u21 | 22.12 15.29 | 22.00 | %13.2 | Eksik |
| 10 | 202612222000-inter-milan-lazio | 22.12 12.13 | 23.00 | %13.0 | Tuttu |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 1 | 1/1 · 1/1 | 0.0577 · 0.0538 |
| 12 | 2.5 Üst | 3 | 3 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 12 | 2.5 Üst & KG Var | 1 | 1 | 0/1 · 0/1 | 0.2853 · 0.2806 |
| 12 | 2.5 Üst & KG Var | 3 | 3 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 12 | KG Var | 1 | 1 | 0/1 · 0/1 | 0.4120 · 0.4226 |
| 12 | KG Var | 3 | 3 | 1/3 · 1/3 | 0.3156 · 0.3167 |
| 18 | 2.5 Üst | 1 | 2 | 1/2 · 1/2 | 0.1959 · 0.1980 |
| 18 | 2.5 Üst | 3 | 3 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 18 | 2.5 Üst & KG Var | 1 | 2 | 0/2 · 0/2 | 0.2617 · 0.2626 |
| 18 | 2.5 Üst & KG Var | 3 | 3 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 18 | KG Var | 1 | 2 | 1/2 · 1/2 | 0.2831 · 0.2852 |
| 18 | KG Var | 3 | 3 | 1/3 · 1/3 | 0.3156 · 0.3167 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 0 | 0 | 0 | 0 |
| 12 | Gol uzmanı v1 (gölge) | 0 | 0 | 0 | 0 |
| 18 | Kapanış | 0 | 0 | 0 | 0 |
| 18 | Gol uzmanı v1 (gölge) | 0 | 0 | 0 | 0 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | İlk 3 | 1/1 | 3 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 1/1 | 3 | 0 | 1 / 1 | 0 / 0 |
