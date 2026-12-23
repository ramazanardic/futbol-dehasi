# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-23

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 11 | 11 | 4 | 6 / 7 | %85.7 | %48.7 – %97.4 | %90.4 | %43.4 | 0.1239 |
| MS 1 | 3 | 11 | 33 | 5 | 25 / 28 | %89.3 | %72.8 – %96.3 | %85.2 | %43.4 | 0.0955 |
| MS 1 | 5 | 11 | 55 | 7 | 40 / 48 | %83.3 | %70.4 – %91.3 | %81.7 | %43.4 | 0.1296 |
| MS 1 | 10 | 11 | 110 | 16 | 71 / 94 | %75.5 | %66.0 – %83.1 | %75.4 | %43.4 | 0.1602 |
| MS X | 1 | 11 | 11 | 4 | 4 / 7 | %57.1 | %25.0 – %84.2 | %34.6 | %24.0 | 0.2960 |
| MS X | 3 | 11 | 33 | 8 | 12 / 25 | %48.0 | %30.0 – %66.5 | %33.0 | %24.0 | 0.2730 |
| MS X | 5 | 11 | 55 | 11 | 14 / 44 | %31.8 | %20.0 – %46.6 | %32.4 | %24.0 | 0.2140 |
| MS X | 10 | 11 | 110 | 23 | 28 / 87 | %32.2 | %23.3 – %42.6 | %30.9 | %24.0 | 0.2173 |
| MS 2 | 1 | 11 | 11 | 0 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.6 | 0.0151 |
| MS 2 | 3 | 11 | 33 | 1 | 28 / 32 | %87.5 | %71.9 – %95.0 | %82.5 | %32.6 | 0.1046 |
| MS 2 | 5 | 11 | 55 | 2 | 42 / 53 | %79.2 | %66.5 – %88.0 | %77.3 | %32.6 | 0.1432 |
| MS 2 | 10 | 11 | 110 | 13 | 64 / 97 | %66.0 | %56.1 – %74.6 | %68.5 | %32.6 | 0.1828 |
| 2.5 Üst | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %79.1 | %54.4 | 0.2300 |
| 2.5 Üst | 3 | 11 | 33 | 2 | 22 / 31 | %71.0 | %53.4 – %83.9 | %76.1 | %54.4 | 0.2028 |
| 2.5 Üst | 5 | 11 | 55 | 2 | 38 / 53 | %71.7 | %58.4 – %82.0 | %73.8 | %54.4 | 0.2076 |
| 2.5 Üst | 10 | 11 | 110 | 6 | 68 / 104 | %65.4 | %55.8 – %73.8 | %69.9 | %54.4 | 0.2176 |
| KG Var | 1 | 11 | 11 | 0 | 7 / 11 | %63.6 | %35.4 – %84.8 | %67.5 | %56.2 | 0.2455 |
| KG Var | 3 | 11 | 33 | 2 | 19 / 31 | %61.3 | %43.8 – %76.3 | %66.5 | %56.2 | 0.2452 |
| KG Var | 5 | 11 | 55 | 3 | 32 / 52 | %61.5 | %48.0 – %73.5 | %65.6 | %56.2 | 0.2454 |
| KG Var | 10 | 11 | 110 | 13 | 59 / 97 | %60.8 | %50.9 – %69.9 | %63.2 | %56.2 | 0.2390 |
| 2.5 Üst & KG Var | 1 | 11 | 11 | 0 | 8 / 11 | %72.7 | %43.4 – %90.3 | %58.6 | %43.8 | 0.2403 |
| 2.5 Üst & KG Var | 3 | 11 | 33 | 2 | 19 / 31 | %61.3 | %43.8 – %76.3 | %57.7 | %43.8 | 0.2554 |
| 2.5 Üst & KG Var | 5 | 11 | 55 | 4 | 30 / 51 | %58.8 | %45.2 – %71.2 | %56.5 | %43.8 | 0.2451 |
| 2.5 Üst & KG Var | 10 | 11 | 110 | 10 | 53 / 100 | %53.0 | %43.3 – %62.5 | %53.6 | %43.8 | 0.2523 |
| MS 1 & 2.5 Üst | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %69.2 | %26.5 | 0.2314 |
| MS 1 & 2.5 Üst | 3 | 11 | 33 | 2 | 18 / 31 | %58.1 | %40.8 – %73.6 | %61.8 | %26.5 | 0.2381 |
| MS 1 & 2.5 Üst | 5 | 11 | 55 | 3 | 28 / 52 | %53.8 | %40.5 – %66.7 | %58.2 | %26.5 | 0.2380 |
| MS 1 & 2.5 Üst | 10 | 11 | 110 | 9 | 47 / 101 | %46.5 | %37.1 – %56.2 | %51.6 | %26.5 | 0.2318 |
| MS X & 2.5 Üst | 1 | 11 | 11 | 0 | 1 / 11 | %9.1 | %1.6 – %37.7 | %10.3 | %7.7 | 0.0810 |
| MS X & 2.5 Üst | 3 | 11 | 33 | 2 | 1 / 31 | %3.2 | %0.6 – %16.2 | %10.0 | %7.7 | 0.0351 |
| MS X & 2.5 Üst | 5 | 11 | 55 | 3 | 6 / 52 | %11.5 | %5.4 – %23.0 | %9.7 | %7.7 | 0.1008 |
| MS X & 2.5 Üst | 10 | 11 | 110 | 13 | 10 / 97 | %10.3 | %5.7 – %17.9 | %9.1 | %7.7 | 0.0919 |
| MS 2 & 2.5 Üst | 1 | 11 | 11 | 0 | 9 / 11 | %81.8 | %52.3 – %94.9 | %66.5 | %20.3 | 0.1651 |
| MS 2 & 2.5 Üst | 3 | 11 | 33 | 0 | 20 / 33 | %60.6 | %43.7 – %75.3 | %57.4 | %20.3 | 0.2149 |
| MS 2 & 2.5 Üst | 5 | 11 | 55 | 1 | 31 / 54 | %57.4 | %44.2 – %69.7 | %52.4 | %20.3 | 0.2296 |
| MS 2 & 2.5 Üst | 10 | 11 | 110 | 8 | 44 / 102 | %43.1 | %33.9 – %52.8 | %44.1 | %20.3 | 0.2181 |
| İY 1 | 1 | 11 | 11 | 4 | 4 / 7 | %57.1 | %25.0 – %84.2 | %71.9 | %34.8 | 0.2683 |
| İY 1 | 3 | 11 | 33 | 5 | 19 / 28 | %67.9 | %49.3 – %82.1 | %65.4 | %34.8 | 0.2335 |
| İY 1 | 5 | 11 | 55 | 8 | 33 / 47 | %70.2 | %56.0 – %81.3 | %62.4 | %34.8 | 0.2236 |
| İY 1 | 10 | 11 | 110 | 18 | 55 / 92 | %59.8 | %49.6 – %69.2 | %57.4 | %34.8 | 0.2285 |
| İY X | 1 | 11 | 11 | 1 | 7 / 10 | %70.0 | %39.7 – %89.2 | %50.2 | %36.5 | 0.2337 |
| İY X | 3 | 11 | 33 | 9 | 14 / 24 | %58.3 | %38.8 – %75.5 | %48.9 | %36.5 | 0.2417 |
| İY X | 5 | 11 | 55 | 14 | 21 / 41 | %51.2 | %36.5 – %65.7 | %47.9 | %36.5 | 0.2373 |
| İY X | 10 | 11 | 110 | 28 | 40 / 82 | %48.8 | %38.3 – %59.4 | %46.5 | %36.5 | 0.2447 |
| İY 2 | 1 | 11 | 11 | 1 | 8 / 10 | %80.0 | %49.0 – %94.3 | %71.0 | %28.7 | 0.1827 |
| İY 2 | 3 | 11 | 33 | 1 | 22 / 32 | %68.8 | %51.4 – %82.0 | %62.5 | %28.7 | 0.2021 |
| İY 2 | 5 | 11 | 55 | 2 | 32 / 53 | %60.4 | %46.9 – %72.4 | %57.5 | %28.7 | 0.2109 |
| İY 2 | 10 | 11 | 110 | 13 | 52 / 97 | %53.6 | %43.7 – %63.2 | %50.6 | %28.7 | 0.2195 |
| İY 1.5 Üst | 1 | 11 | 11 | 1 | 5 / 10 | %50.0 | %23.7 – %76.3 | %56.5 | %36.8 | 0.2833 |
| İY 1.5 Üst | 3 | 11 | 33 | 3 | 14 / 30 | %46.7 | %30.2 – %63.9 | %53.4 | %36.8 | 0.2499 |
| İY 1.5 Üst | 5 | 11 | 55 | 4 | 21 / 51 | %41.2 | %28.8 – %54.8 | %51.3 | %36.8 | 0.2495 |
| İY 1.5 Üst | 10 | 11 | 110 | 8 | 43 / 102 | %42.2 | %33.0 – %51.9 | %48.0 | %36.8 | 0.2476 |
| İY KG Var | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %29.0 | %20.6 | 0.1365 |
| İY KG Var | 3 | 11 | 33 | 5 | 6 / 28 | %21.4 | %10.2 – %39.5 | %28.4 | %20.6 | 0.1856 |
| İY KG Var | 5 | 11 | 55 | 7 | 11 / 48 | %22.9 | %13.3 – %36.5 | %27.7 | %20.6 | 0.1826 |
| İY KG Var | 10 | 11 | 110 | 15 | 21 / 95 | %22.1 | %14.9 – %31.4 | %26.1 | %20.6 | 0.1772 |
| İki Yarıda KG Var | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %11.5 | %5.7 | 0.0140 |
| İki Yarıda KG Var | 3 | 11 | 33 | 5 | 2 / 28 | %7.1 | %2.0 – %22.6 | %11.1 | %5.7 | 0.0710 |
| İki Yarıda KG Var | 5 | 11 | 55 | 7 | 4 / 48 | %8.3 | %3.3 – %19.6 | %10.6 | %5.7 | 0.0774 |
| İki Yarıda KG Var | 10 | 11 | 110 | 15 | 6 / 95 | %6.3 | %2.9 – %13.1 | %9.4 | %5.7 | 0.0604 |
| 5.5 Üst | 1 | 11 | 11 | 1 | 1 / 10 | %10.0 | %1.8 – %40.4 | %24.5 | %8.3 | 0.1253 |
| 5.5 Üst | 3 | 11 | 33 | 2 | 8 / 31 | %25.8 | %13.7 – %43.2 | %21.2 | %8.3 | 0.1955 |
| 5.5 Üst | 5 | 11 | 55 | 2 | 9 / 53 | %17.0 | %9.2 – %29.2 | %19.1 | %8.3 | 0.1380 |
| 5.5 Üst | 10 | 11 | 110 | 6 | 17 / 104 | %16.3 | %10.5 – %24.6 | %15.9 | %8.3 | 0.1334 |
| İY 1 & İY 1.5 Üst | 1 | 4 | 4 | 1 | 0 / 3 | %0.0 | %0.0 – %56.2 | %35.2 | %11.7 | 0.1315 |
| İY 1 & İY 1.5 Üst | 3 | 4 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %30.7 | %11.7 | 0.1338 |
| İY 1 & İY 1.5 Üst | 5 | 4 | 20 | 2 | 1 / 18 | %5.6 | %1.0 – %25.8 | %28.3 | %11.7 | 0.1047 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 8 | 5 / 32 | %15.6 | %6.9 – %31.8 | %25.0 | %11.7 | 0.1509 |
| İY X & İY 1.5 Üst | 1 | 4 | 4 | 0 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.2 | %9.1 | 0.0203 |
| İY X & İY 1.5 Üst | 3 | 4 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %14.0 | %9.1 | 0.0934 |
| İY X & İY 1.5 Üst | 5 | 4 | 20 | 3 | 1 / 17 | %5.9 | %1.0 – %27.0 | %13.8 | %9.1 | 0.0626 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 8 | 1 / 32 | %3.1 | %0.6 – %15.7 | %13.3 | %9.1 | 0.0409 |
| İY 2 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %38.0 | %11.0 | 0.2883 |
| İY 2 & İY 1.5 Üst | 3 | 4 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %29.9 | %11.0 | 0.2002 |
| İY 2 & İY 1.5 Üst | 5 | 4 | 20 | 0 | 7 / 20 | %35.0 | %18.1 – %56.7 | %26.2 | %11.0 | 0.2155 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 6 | 9 / 34 | %26.5 | %14.6 – %43.1 | %21.7 | %11.0 | 0.1795 |
| İY/MS 1/1 | 1 | 11 | 11 | 4 | 4 / 7 | %57.1 | %25.0 – %84.2 | %70.0 | %25.4 | 0.2624 |
| İY/MS 1/1 | 3 | 11 | 33 | 5 | 19 / 28 | %67.9 | %49.3 – %82.1 | %62.7 | %25.4 | 0.2376 |
| İY/MS 1/1 | 5 | 11 | 55 | 7 | 30 / 48 | %62.5 | %48.4 – %74.8 | %58.8 | %25.4 | 0.2379 |
| İY/MS 1/1 | 10 | 11 | 110 | 17 | 49 / 93 | %52.7 | %42.6 – %62.5 | %53.0 | %25.4 | 0.2342 |
| İY/MS 1/0 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %6.3 | %6.0 | 0.1007 |
| İY/MS 1/0 | 3 | 11 | 33 | 7 | 1 / 26 | %3.8 | %0.7 – %18.9 | %6.3 | %6.0 | 0.0374 |
| İY/MS 1/0 | 5 | 11 | 55 | 10 | 1 / 45 | %2.2 | %0.4 – %11.6 | %6.2 | %6.0 | 0.0232 |
| İY/MS 1/0 | 10 | 11 | 110 | 24 | 5 / 86 | %5.8 | %2.5 – %12.9 | %6.1 | %6.0 | 0.0548 |
| İY/MS 1/2 | 1 | 11 | 11 | 2 | 1 / 9 | %11.1 | %2.0 – %43.5 | %4.7 | %3.5 | 0.1030 |
| İY/MS 1/2 | 3 | 11 | 33 | 5 | 1 / 28 | %3.6 | %0.6 – %17.7 | %4.5 | %3.5 | 0.0344 |
| İY/MS 1/2 | 5 | 11 | 55 | 8 | 3 / 47 | %6.4 | %2.2 – %17.2 | %4.3 | %3.5 | 0.0601 |
| İY/MS 1/2 | 10 | 11 | 110 | 14 | 3 / 96 | %3.1 | %1.1 – %8.8 | %4.0 | %3.5 | 0.0302 |
| İY/MS 0/1 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %22.1 | %15.3 | 0.0490 |
| İY/MS 0/1 | 3 | 11 | 33 | 4 | 6 / 29 | %20.7 | %9.8 – %38.4 | %21.3 | %15.3 | 0.1664 |
| İY/MS 0/1 | 5 | 11 | 55 | 9 | 10 / 46 | %21.7 | %12.3 – %35.6 | %20.8 | %15.3 | 0.1715 |
| İY/MS 0/1 | 10 | 11 | 110 | 16 | 18 / 94 | %19.1 | %12.5 – %28.3 | %19.9 | %15.3 | 0.1555 |
| İY/MS 0/0 | 1 | 11 | 11 | 1 | 4 / 10 | %40.0 | %16.8 – %68.7 | %23.1 | %12.0 | 0.2595 |
| İY/MS 0/0 | 3 | 11 | 33 | 9 | 7 / 24 | %29.2 | %14.9 – %49.2 | %21.8 | %12.0 | 0.2066 |
| İY/MS 0/0 | 5 | 11 | 55 | 15 | 8 / 40 | %20.0 | %10.5 – %34.8 | %21.3 | %12.0 | 0.1560 |
| İY/MS 0/0 | 10 | 11 | 110 | 27 | 16 / 83 | %19.3 | %12.2 – %29.0 | %19.7 | %12.0 | 0.1535 |
| İY/MS 0/2 | 1 | 11 | 11 | 1 | 1 / 10 | %10.0 | %1.8 – %40.4 | %22.6 | %9.2 | 0.1056 |
| İY/MS 0/2 | 3 | 11 | 33 | 5 | 6 / 28 | %21.4 | %10.2 – %39.5 | %21.6 | %9.2 | 0.1691 |
| İY/MS 0/2 | 5 | 11 | 55 | 5 | 11 / 50 | %22.0 | %12.8 – %35.2 | %20.8 | %9.2 | 0.1729 |
| İY/MS 0/2 | 10 | 11 | 110 | 15 | 19 / 95 | %20.0 | %13.2 – %29.1 | %19.7 | %9.2 | 0.1597 |
| İY/MS 2/1 | 1 | 11 | 11 | 3 | 0 / 8 | %0.0 | %0.0 – %32.4 | %4.5 | %2.8 | 0.0021 |
| İY/MS 2/1 | 3 | 11 | 33 | 10 | 0 / 23 | %0.0 | %0.0 – %14.3 | %4.4 | %2.8 | 0.0020 |
| İY/MS 2/1 | 5 | 11 | 55 | 12 | 0 / 43 | %0.0 | %0.0 – %8.2 | %4.3 | %2.8 | 0.0019 |
| İY/MS 2/1 | 10 | 11 | 110 | 22 | 5 / 88 | %5.7 | %2.5 – %12.6 | %4.1 | %2.8 | 0.0541 |
| İY/MS 2/0 | 1 | 11 | 11 | 2 | 0 / 9 | %0.0 | %0.0 – %29.9 | %6.1 | %6.1 | 0.0037 |
| İY/MS 2/0 | 3 | 11 | 33 | 7 | 3 / 26 | %11.5 | %4.0 – %29.0 | %6.1 | %6.1 | 0.1049 |
| İY/MS 2/0 | 5 | 11 | 55 | 9 | 3 / 46 | %6.5 | %2.2 – %17.5 | %6.0 | %6.1 | 0.0608 |
| İY/MS 2/0 | 10 | 11 | 110 | 25 | 6 / 85 | %7.1 | %3.3 – %14.6 | %5.9 | %6.1 | 0.0657 |
| İY/MS 2/2 | 1 | 11 | 11 | 1 | 8 / 10 | %80.0 | %49.0 – %94.3 | %69.1 | %19.8 | 0.1879 |
| İY/MS 2/2 | 3 | 11 | 33 | 1 | 20 / 32 | %62.5 | %45.3 – %77.1 | %59.4 | %19.8 | 0.2135 |
| İY/MS 2/2 | 5 | 11 | 55 | 2 | 29 / 53 | %54.7 | %41.5 – %67.3 | %53.7 | %19.8 | 0.2146 |
| İY/MS 2/2 | 10 | 11 | 110 | 14 | 43 / 96 | %44.8 | %35.2 – %54.7 | %45.8 | %19.8 | 0.2104 |

### 2026-12-23 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %87.5 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %87.3 | Eksik |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %86.1 | Tuttu |
| 4 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %85.5 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %78.0 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %77.4 | Tuttu |
| 7 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %76.9 | Tuttu |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %74.9 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %74.6 | Eksik |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %72.3 | Eksik |

</details>

<details><summary>MS X • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %31.0 | Eksik |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Eksik |
| 3 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %29.5 | Tutmadı |
| 4 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %29.1 | Tutmadı |
| 5 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %28.7 | Eksik |
| 6 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %28.0 | Eksik |
| 7 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %27.7 | Tutmadı |
| 8 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %27.4 | Eksik |
| 9 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %27.2 | Eksik |
| 10 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %27.1 | Eksik |

</details>

<details><summary>MS 2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %89.7 | Tuttu |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %79.0 | Tuttu |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %65.2 | Tutmadı |
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %63.6 | Tuttu |
| 5 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %63.5 | Tutmadı |
| 6 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %62.3 | Eksik |
| 7 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %61.3 | Tutmadı |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %56.5 | Tuttu |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %50.8 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %48.3 | Tutmadı |

</details>

<details><summary>2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %82.3 | Eksik |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %78.4 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %75.6 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %70.0 | Tuttu |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %64.3 | Tuttu |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %64.2 | Tuttu |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %63.6 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %61.5 | Tutmadı |
| 9 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %61.0 | Tutmadı |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %60.5 | Tutmadı |

</details>

<details><summary>KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %64.6 | Tuttu |
| 2 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %60.5 | Tuttu |
| 3 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %59.8 | Eksik |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %59.7 | Eksik |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %59.2 | Tuttu |
| 6 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %58.9 | Tuttu |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %57.0 | Tutmadı |
| 8 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %56.3 | Tutmadı |
| 9 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %55.9 | Tutmadı |
| 10 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %55.8 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %57.0 | Tuttu |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %51.6 | Eksik |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %50.5 | Tuttu |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %49.0 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %48.1 | Eksik |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %48.1 | Eksik |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %47.2 | Tutmadı |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %46.5 | Tutmadı |
| 9 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %46.4 | Tuttu |
| 10 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %46.3 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %75.3 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %70.2 | Eksik |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %57.2 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %55.3 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %51.8 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %46.0 | Eksik |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %44.4 | Eksik |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %44.3 | Tutmadı |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %39.9 | Eksik |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %39.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %8.6 | Tutmadı |
| 2 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %8.5 | Eksik |
| 3 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %8.5 | Tutmadı |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %8.4 | Eksik |
| 5 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %8.3 | Tuttu |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %7.4 | Eksik |
| 7 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %7.4 | Tutmadı |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.3 | Eksik |
| 9 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %7.2 | Tutmadı |
| 10 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %7.1 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %74.0 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %55.7 | Tutmadı |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.2 | Tutmadı |
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %46.0 | Tuttu |
| 5 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %45.5 | Tutmadı |
| 6 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %44.8 | Tutmadı |
| 7 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %34.4 | Tutmadı |
| 8 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %31.0 | Eksik |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %30.6 | Eksik |
| 10 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %30.5 | Eksik |

</details>

<details><summary>İY 1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %69.3 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %68.0 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %66.9 | Tuttu |
| 4 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %63.9 | Tuttu |
| 5 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %58.2 | Tuttu |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %57.5 | Tutmadı |
| 7 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %57.3 | Tuttu |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %55.9 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %53.3 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %50.7 | Eksik |

</details>

<details><summary>İY X • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %46.7 | Eksik |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %45.2 | Eksik |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %44.7 | Eksik |
| 4 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %44.3 | Eksik |
| 5 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %44.1 | Tutmadı |
| 6 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %44.0 | Eksik |
| 7 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %43.6 | Tuttu |
| 8 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %43.5 | Eksik |
| 9 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %43.4 | Tutmadı |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %43.2 | Tuttu |

</details>

<details><summary>İY 2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %69.7 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %56.8 | Tutmadı |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %47.3 | Tutmadı |
| 4 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %46.6 | Tutmadı |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %46.5 | Tuttu |
| 6 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %45.7 | Tutmadı |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %41.8 | Eksik |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %40.3 | Tutmadı |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %36.7 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %35.9 | Tuttu |

</details>

<details><summary>İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %60.3 | Eksik |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %54.8 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %53.1 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.5 | Tutmadı |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %43.6 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %43.0 | Tuttu |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %42.3 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %41.0 | Tutmadı |
| 9 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %41.0 | Tuttu |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %40.6 | Tutmadı |

</details>

<details><summary>İY KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %27.6 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %25.1 | Eksik |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %23.8 | Tuttu |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %23.4 | Tuttu |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %22.9 | Eksik |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %22.9 | Eksik |
| 7 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %22.2 | Tutmadı |
| 8 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %22.1 | Tutmadı |
| 9 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %21.9 | Tutmadı |
| 10 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %21.6 | Tuttu |

</details>

<details><summary>İki Yarıda KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %10.3 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %7.9 | Eksik |
| 3 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %7.7 | Tutmadı |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %7.6 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %7.3 | Eksik |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %7.3 | Eksik |
| 7 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %6.8 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %6.7 | Tutmadı |
| 9 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %6.5 | Tutmadı |
| 10 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %6.3 | Tutmadı |

</details>

<details><summary>5.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %28.1 | Eksik |
| 2 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %21.9 | Tutmadı |
| 3 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.9 | Eksik |
| 4 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %14.6 | Tutmadı |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %11.2 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %10.9 | Tuttu |
| 7 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %10.3 | Tutmadı |
| 8 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %9.4 | Tutmadı |
| 9 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %9.2 | Tutmadı |
| 10 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %9.2 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %47.4 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %42.5 | Eksik |
| 3 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %33.4 | Tuttu |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %30.7 | Tutmadı |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %28.7 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %24.7 | Eksik |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %23.9 | Eksik |
| 8 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %23.4 | Tutmadı |
| 9 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %20.8 | Eksik |
| 10 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.6 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %13.8 | Tutmadı |
| 2 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %13.1 | Tuttu |
| 3 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %13.0 | Eksik |
| 4 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %12.9 | Eksik |
| 5 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %12.8 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %12.5 | Tutmadı |
| 7 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %12.2 | Tutmadı |
| 8 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %12.1 | Eksik |
| 9 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %12.1 | Tutmadı |
| 10 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %12.0 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %44.8 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %30.0 | Tutmadı |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %24.9 | Tutmadı |
| 4 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %23.8 | Tuttu |
| 5 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %23.4 | Tutmadı |
| 6 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %23.1 | Tutmadı |
| 7 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %16.8 | Tutmadı |
| 8 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %15.3 | Eksik |
| 9 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %15.3 | Eksik |
| 10 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %15.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %66.5 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %65.5 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %63.9 | Tuttu |
| 4 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %61.7 | Tuttu |
| 5 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %53.7 | Tuttu |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %53.7 | Tutmadı |
| 7 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %53.5 | Tutmadı |
| 8 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %51.3 | Tuttu |
| 9 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %49.5 | Eksik |
| 10 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %46.8 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %6.2 | Tutmadı |
| 2 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %6.1 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.0 | Eksik |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %5.9 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %5.9 | Eksik |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %5.9 | Eksik |
| 7 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %5.9 | Eksik |
| 8 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.9 | Eksik |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %5.9 | Eksik |
| 10 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %5.8 | Tutmadı |

</details>

<details><summary>İY/MS 1/2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %4.8 | Tutmadı |
| 2 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %4.4 | Tutmadı |
| 3 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %4.1 | Tutmadı |
| 4 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %4.1 | Tutmadı |
| 5 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %3.9 | Tutmadı |
| 6 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %3.5 | Eksik |
| 7 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %3.5 | Eksik |
| 8 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %3.5 | Tutmadı |
| 9 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %3.5 | Tutmadı |
| 10 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %3.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %22.8 | Eksik |
| 2 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %22.1 | Tutmadı |
| 3 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %22.1 | Eksik |
| 4 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %21.9 | Eksik |
| 5 | 202612231300-as-aris-thessalonikis-gs-niki-volou | 23.12 07.16 | 16.00 | %21.6 | Tutmadı |
| 6 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %21.3 | Tutmadı |
| 7 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %21.1 | Tutmadı |
| 8 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %20.1 | Tutmadı |
| 9 | 202612231225-al-jabalain-al-adalah | 23.12 07.16 | 15.25 | %19.8 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.6 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %20.5 | Eksik |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %18.6 | Eksik |
| 3 | 202612231500-ofi-ags-asteras-tripolis | 23.12 07.16 | 18.00 | %17.8 | Tutmadı |
| 4 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %17.6 | Eksik |
| 5 | 202612231300-lugazi-fc-kataka-fc | 23.12 07.16 | 16.00 | %17.5 | Eksik |
| 6 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %17.4 | Tutmadı |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %17.4 | Eksik |
| 8 | 202612231300-al-salt-sc-doqarah-fc | 23.12 07.16 | 16.00 | %17.1 | Tutmadı |
| 9 | 202612231500-el-masry-el-gounah | 23.12 07.16 | 18.00 | %16.8 | Tutmadı |
| 10 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %16.5 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %22.6 | Eksik |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %21.8 | Tuttu |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %19.6 | Tutmadı |
| 4 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %19.2 | Tuttu |
| 5 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %19.0 | Tutmadı |
| 6 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %18.8 | Tutmadı |
| 7 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %18.5 | Tuttu |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %17.8 | Eksik |
| 9 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %17.5 | Tutmadı |
| 10 | 202612231435-hajer-club-dhamk | 23.12 07.16 | 17.35 | %17.1 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231300-erzurum-fk-antalyaspor | 23.12 07.16 | 16.00 | %4.5 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %4.2 | Eksik |
| 3 | 202612231215-johor-darul-ta-zim-selangor-fa | 23.12 07.16 | 15.15 | %4.1 | Tutmadı |
| 4 | 202612231200-persib-bandung-bhayangkara-presisi-lampung-fc | 23.12 07.16 | 15.00 | %4.0 | Tutmadı |
| 5 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %3.9 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %3.8 | Tuttu |
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %3.7 | Eksik |
| 8 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %3.6 | Eksik |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %3.6 | Eksik |
| 10 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %3.6 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612230930-machida-zelvia-kashiwa-reysol | 23.12 01.00 | 12.30 | %5.9 | Tutmadı |
| 2 | 202612231000-yokohama-fc-yokohama-f-marinos | 23.12 05.16 | 13.00 | %5.9 | Tutmadı |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %5.8 | Eksik |
| 4 | 202612231250-ittihad-kalba-fc-baniyas-club | 23.12 07.16 | 15.50 | %5.7 | Tutmadı |
| 5 | 202612231250-hatta-united-fc | 23.12 07.16 | 15.50 | %5.7 | Eksik |
| 6 | 202612231500-ae-kifisias-ps-kalamata | 23.12 07.16 | 18.00 | %5.7 | Eksik |
| 7 | 202612231300-ntugasaze-fc-updf-fc | 23.12 07.16 | 16.00 | %5.7 | Eksik |
| 8 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.6 | Eksik |
| 9 | 202612231250-hatta-sc-dubai-united-fc | 23.12 07.16 | 15.50 | %5.6 | Eksik |
| 10 | 202612231130-sukhothai-fc-bg-pathum-united | 23.12 07.16 | 14.30 | %5.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 49 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231200-sivasspor-samsunspor | 23.12 07.16 | 15.00 | %67.7 | Tutmadı |
| 2 | 202612231000-bandirmaspor-genclerbirligi-sk | 23.12 05.16 | 13.00 | %53.3 | Tutmadı |
| 3 | 202612231200-uthai-thani-fc-buriram-united | 23.12 07.16 | 15.00 | %41.5 | Tutmadı |
| 4 | 202612231100-rasisalai-united-prachuap-fc | 23.12 06.16 | 14.00 | %40.4 | Tutmadı |
| 5 | 202612231400-fatih-karagumruk-istanbul-caykur-rizespor | 23.12 07.16 | 17.00 | %40.4 | Tuttu |
| 6 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %39.0 | Tutmadı |
| 7 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %37.0 | Eksik |
| 8 | 202612231000-shimizu-s-pulse-kashima-antlers | 23.12 05.16 | 13.00 | %33.9 | Tutmadı |
| 9 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %29.9 | Eksik |
| 10 | 202612231300-terengganu-fc-kuching-city | 23.12 07.16 | 16.00 | %28.4 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-23

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 12 | 12 | 2 | 10 / 10 | %100.0 | %72.2 – %100.0 | %88.5 | %42.1 | 0.0148 |
| MS 1 | 3 | 12 | 36 | 4 | 29 / 32 | %90.6 | %75.8 – %96.8 | %84.2 | %42.1 | 0.0855 |
| MS 1 | 5 | 12 | 60 | 6 | 43 / 54 | %79.6 | %67.1 – %88.2 | %79.9 | %42.1 | 0.1428 |
| MS 1 | 10 | 12 | 120 | 12 | 79 / 108 | %73.1 | %64.1 – %80.6 | %72.4 | %42.1 | 0.1663 |
| MS X | 1 | 12 | 12 | 4 | 4 / 8 | %50.0 | %21.5 – %78.5 | %33.6 | %25.1 | 0.2870 |
| MS X | 3 | 12 | 36 | 11 | 12 / 25 | %48.0 | %30.0 – %66.5 | %32.0 | %25.1 | 0.2793 |
| MS X | 5 | 12 | 60 | 16 | 21 / 44 | %47.7 | %33.8 – %62.1 | %30.9 | %25.1 | 0.2768 |
| MS X | 10 | 12 | 120 | 23 | 40 / 97 | %41.2 | %32.0 – %51.2 | %29.4 | %25.1 | 0.2557 |
| MS 2 | 1 | 12 | 12 | 1 | 11 / 11 | %100.0 | %74.1 – %100.0 | %86.2 | %32.7 | 0.0296 |
| MS 2 | 3 | 12 | 36 | 4 | 28 / 32 | %87.5 | %71.9 – %95.0 | %80.7 | %32.7 | 0.1073 |
| MS 2 | 5 | 12 | 60 | 10 | 40 / 50 | %80.0 | %67.0 – %88.8 | %74.9 | %32.7 | 0.1357 |
| MS 2 | 10 | 12 | 120 | 22 | 60 / 98 | %61.2 | %51.3 – %70.3 | %65.2 | %32.7 | 0.1902 |
| 2.5 Üst | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %80.8 | %55.2 | 0.2046 |
| 2.5 Üst | 3 | 12 | 36 | 3 | 23 / 33 | %69.7 | %52.7 – %82.6 | %76.8 | %55.2 | 0.2098 |
| 2.5 Üst | 5 | 12 | 60 | 4 | 38 / 56 | %67.9 | %54.8 – %78.6 | %74.2 | %55.2 | 0.2198 |
| 2.5 Üst | 10 | 12 | 120 | 12 | 72 / 108 | %66.7 | %57.3 – %74.8 | %70.8 | %55.2 | 0.2222 |
| KG Var | 1 | 12 | 12 | 2 | 5 / 10 | %50.0 | %23.7 – %76.3 | %69.5 | %54.8 | 0.2949 |
| KG Var | 3 | 12 | 36 | 6 | 21 / 30 | %70.0 | %52.1 – %83.3 | %67.8 | %54.8 | 0.2213 |
| KG Var | 5 | 12 | 60 | 8 | 29 / 52 | %55.8 | %42.3 – %68.4 | %66.5 | %54.8 | 0.2575 |
| KG Var | 10 | 12 | 120 | 18 | 68 / 102 | %66.7 | %57.1 – %75.1 | %63.9 | %54.8 | 0.2330 |
| 2.5 Üst & KG Var | 1 | 12 | 12 | 2 | 6 / 10 | %60.0 | %31.3 – %83.2 | %61.4 | %41.3 | 0.2595 |
| 2.5 Üst & KG Var | 3 | 12 | 36 | 5 | 16 / 31 | %51.6 | %34.8 – %68.0 | %59.4 | %41.3 | 0.2617 |
| 2.5 Üst & KG Var | 5 | 12 | 60 | 8 | 25 / 52 | %48.1 | %35.1 – %61.3 | %57.8 | %41.3 | 0.2606 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 15 | 55 / 105 | %52.4 | %42.9 – %61.7 | %54.8 | %41.3 | 0.2597 |
| MS 1 & 2.5 Üst | 1 | 12 | 12 | 1 | 7 / 11 | %63.6 | %35.4 – %84.8 | %68.9 | %25.3 | 0.2451 |
| MS 1 & 2.5 Üst | 3 | 12 | 36 | 2 | 19 / 34 | %55.9 | %39.5 – %71.1 | %61.6 | %25.3 | 0.2402 |
| MS 1 & 2.5 Üst | 5 | 12 | 60 | 3 | 30 / 57 | %52.6 | %39.9 – %65.0 | %57.0 | %25.3 | 0.2325 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 12 | 50 / 108 | %46.3 | %37.2 – %55.7 | %50.0 | %25.3 | 0.2217 |
| MS X & 2.5 Üst | 1 | 12 | 12 | 2 | 4 / 10 | %40.0 | %16.8 – %68.7 | %11.0 | %7.9 | 0.3260 |
| MS X & 2.5 Üst | 3 | 12 | 36 | 6 | 5 / 30 | %16.7 | %7.3 – %33.6 | %10.3 | %7.9 | 0.1411 |
| MS X & 2.5 Üst | 5 | 12 | 60 | 8 | 9 / 52 | %17.3 | %9.4 – %29.7 | %9.9 | %7.9 | 0.1465 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 19 | 14 / 101 | %13.9 | %8.4 – %21.9 | %9.1 | %7.9 | 0.1199 |
| MS 2 & 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %63.3 | %22.1 | 0.1631 |
| MS 2 & 2.5 Üst | 3 | 12 | 36 | 4 | 21 / 32 | %65.6 | %48.3 – %79.6 | %56.1 | %22.1 | 0.2015 |
| MS 2 & 2.5 Üst | 5 | 12 | 60 | 7 | 33 / 53 | %62.3 | %48.8 – %74.1 | %50.2 | %22.1 | 0.2269 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 16 | 50 / 104 | %48.1 | %38.7 – %57.6 | %41.3 | %22.1 | 0.2164 |
| İY 1 | 1 | 12 | 12 | 2 | 7 / 10 | %70.0 | %39.7 – %89.2 | %69.9 | %37.7 | 0.2047 |
| İY 1 | 3 | 12 | 36 | 4 | 22 / 32 | %68.8 | %51.4 – %82.0 | %64.6 | %37.7 | 0.2228 |
| İY 1 | 5 | 12 | 60 | 6 | 34 / 54 | %63.0 | %49.6 – %74.6 | %60.6 | %37.7 | 0.2351 |
| İY 1 | 10 | 12 | 120 | 13 | 63 / 107 | %58.9 | %49.4 – %67.7 | %54.7 | %37.7 | 0.2347 |
| İY X | 1 | 12 | 12 | 2 | 5 / 10 | %50.0 | %23.7 – %76.3 | %49.5 | %33.2 | 0.2333 |
| İY X | 3 | 12 | 36 | 10 | 13 / 26 | %50.0 | %32.1 – %67.9 | %47.8 | %33.2 | 0.2368 |
| İY X | 5 | 12 | 60 | 18 | 18 / 42 | %42.9 | %29.1 – %57.8 | %46.8 | %33.2 | 0.2351 |
| İY X | 10 | 12 | 120 | 27 | 39 / 93 | %41.9 | %32.4 – %52.1 | %44.7 | %33.2 | 0.2339 |
| İY 2 | 1 | 12 | 12 | 0 | 11 / 12 | %91.7 | %64.6 – %98.5 | %65.7 | %29.1 | 0.1250 |
| İY 2 | 3 | 12 | 36 | 3 | 25 / 33 | %75.8 | %59.0 – %87.2 | %60.2 | %29.1 | 0.2007 |
| İY 2 | 5 | 12 | 60 | 11 | 32 / 49 | %65.3 | %51.3 – %77.1 | %56.0 | %29.1 | 0.2150 |
| İY 2 | 10 | 12 | 120 | 22 | 52 / 98 | %53.1 | %43.3 – %62.6 | %48.1 | %29.1 | 0.2260 |
| İY 1.5 Üst | 1 | 12 | 12 | 1 | 5 / 11 | %45.5 | %21.3 – %72.0 | %57.8 | %34.6 | 0.2724 |
| İY 1.5 Üst | 3 | 12 | 36 | 2 | 15 / 34 | %44.1 | %28.9 – %60.5 | %53.8 | %34.6 | 0.2451 |
| İY 1.5 Üst | 5 | 12 | 60 | 5 | 22 / 55 | %40.0 | %28.1 – %53.2 | %51.9 | %34.6 | 0.2481 |
| İY 1.5 Üst | 10 | 12 | 120 | 12 | 41 / 108 | %38.0 | %29.4 – %47.4 | %48.8 | %34.6 | 0.2388 |
| İY KG Var | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %30.9 | %16.9 | 0.1749 |
| İY KG Var | 3 | 12 | 36 | 6 | 7 / 30 | %23.3 | %11.8 – %40.9 | %29.8 | %16.9 | 0.1811 |
| İY KG Var | 5 | 12 | 60 | 8 | 11 / 52 | %21.2 | %12.2 – %34.0 | %28.7 | %16.9 | 0.1688 |
| İY KG Var | 10 | 12 | 120 | 15 | 23 / 105 | %21.9 | %15.1 – %30.7 | %26.9 | %16.9 | 0.1710 |
| İki Yarıda KG Var | 1 | 12 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %13.0 | %5.3 | 0.0873 |
| İki Yarıda KG Var | 3 | 12 | 36 | 6 | 4 / 30 | %13.3 | %5.3 – %29.7 | %12.0 | %5.3 | 0.1169 |
| İki Yarıda KG Var | 5 | 12 | 60 | 8 | 5 / 52 | %9.6 | %4.2 – %20.6 | %11.3 | %5.3 | 0.0878 |
| İki Yarıda KG Var | 10 | 12 | 120 | 15 | 7 / 105 | %6.7 | %3.3 – %13.1 | %9.9 | %5.3 | 0.0635 |
| 5.5 Üst | 1 | 12 | 12 | 1 | 3 / 11 | %27.3 | %9.7 – %56.6 | %25.9 | %8.5 | 0.2208 |
| 5.5 Üst | 3 | 12 | 36 | 3 | 7 / 33 | %21.2 | %10.7 – %37.8 | %21.6 | %8.5 | 0.1629 |
| 5.5 Üst | 5 | 12 | 60 | 4 | 11 / 56 | %19.6 | %11.3 – %31.8 | %19.2 | %8.5 | 0.1548 |
| 5.5 Üst | 10 | 12 | 120 | 12 | 18 / 108 | %16.7 | %10.8 – %24.8 | %16.4 | %8.5 | 0.1385 |
| İY 1 & İY 1.5 Üst | 1 | 4 | 4 | 1 | 1 / 3 | %33.3 | %6.1 – %79.2 | %38.2 | %12.2 | 0.2113 |
| İY 1 & İY 1.5 Üst | 3 | 4 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %32.1 | %12.2 | 0.1261 |
| İY 1 & İY 1.5 Üst | 5 | 4 | 20 | 4 | 2 / 16 | %12.5 | %3.5 – %36.0 | %29.2 | %12.2 | 0.1269 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 10 | 5 / 30 | %16.7 | %7.3 – %33.6 | %23.8 | %12.2 | 0.1399 |
| İY X & İY 1.5 Üst | 1 | 4 | 4 | 0 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.4 | %6.8 | 0.0207 |
| İY X & İY 1.5 Üst | 3 | 4 | 12 | 4 | 0 / 8 | %0.0 | %0.0 – %32.4 | %14.0 | %6.8 | 0.0198 |
| İY X & İY 1.5 Üst | 5 | 4 | 20 | 6 | 0 / 14 | %0.0 | %0.0 – %21.5 | %13.8 | %6.8 | 0.0192 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 13 | 1 / 27 | %3.7 | %0.7 – %18.3 | %13.2 | %6.8 | 0.0448 |
| İY 2 & İY 1.5 Üst | 1 | 4 | 4 | 0 | 2 / 4 | %50.0 | %15.0 – %85.0 | %30.7 | %13.5 | 0.2887 |
| İY 2 & İY 1.5 Üst | 3 | 4 | 12 | 3 | 4 / 9 | %44.4 | %18.9 – %73.3 | %25.6 | %13.5 | 0.2783 |
| İY 2 & İY 1.5 Üst | 5 | 4 | 20 | 5 | 5 / 15 | %33.3 | %15.2 – %58.3 | %21.6 | %13.5 | 0.2204 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 14 | 9 / 26 | %34.6 | %19.4 – %53.8 | %17.1 | %13.5 | 0.2506 |
| İY/MS 1/1 | 1 | 12 | 12 | 2 | 7 / 10 | %70.0 | %39.7 – %89.2 | %67.6 | %27.3 | 0.2054 |
| İY/MS 1/1 | 3 | 12 | 36 | 4 | 21 / 32 | %65.6 | %48.3 – %79.6 | %61.8 | %27.3 | 0.2351 |
| İY/MS 1/1 | 5 | 12 | 60 | 6 | 32 / 54 | %59.3 | %46.0 – %71.3 | %57.0 | %27.3 | 0.2431 |
| İY/MS 1/1 | 10 | 12 | 120 | 11 | 54 / 109 | %49.5 | %40.3 – %58.8 | %49.7 | %27.3 | 0.2325 |
| İY/MS 1/0 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %6.3 | %6.5 | 0.1786 |
| İY/MS 1/0 | 3 | 12 | 36 | 7 | 3 / 29 | %10.3 | %3.6 – %26.4 | %6.2 | %6.5 | 0.0944 |
| İY/MS 1/0 | 5 | 12 | 60 | 12 | 5 / 48 | %10.4 | %4.5 – %22.2 | %6.2 | %6.5 | 0.0952 |
| İY/MS 1/0 | 10 | 12 | 120 | 24 | 9 / 96 | %9.4 | %5.0 – %16.9 | %6.1 | %6.5 | 0.0862 |
| İY/MS 1/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.9 | 0.1827 |
| İY/MS 1/2 | 3 | 12 | 36 | 8 | 2 / 28 | %7.1 | %2.0 – %22.6 | %4.5 | %3.9 | 0.0665 |
| İY/MS 1/2 | 5 | 12 | 60 | 12 | 3 / 48 | %6.2 | %2.1 – %16.8 | %4.4 | %3.9 | 0.0586 |
| İY/MS 1/2 | 10 | 12 | 120 | 23 | 4 / 97 | %4.1 | %1.6 – %10.1 | %4.0 | %3.9 | 0.0393 |
| İY/MS 0/1 | 1 | 12 | 12 | 1 | 3 / 11 | %27.3 | %9.7 – %56.6 | %21.6 | %11.8 | 0.2041 |
| İY/MS 0/1 | 3 | 12 | 36 | 4 | 9 / 32 | %28.1 | %15.6 – %45.4 | %20.9 | %11.8 | 0.2078 |
| İY/MS 0/1 | 5 | 12 | 60 | 6 | 11 / 54 | %20.4 | %11.8 – %32.9 | %20.4 | %11.8 | 0.1606 |
| İY/MS 0/1 | 10 | 12 | 120 | 13 | 21 / 107 | %19.6 | %13.2 – %28.1 | %19.4 | %11.8 | 0.1562 |
| İY/MS 0/0 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %22.5 | %12.0 | 0.1526 |
| İY/MS 0/0 | 3 | 12 | 36 | 9 | 6 / 27 | %22.2 | %10.6 – %40.8 | %21.0 | %12.0 | 0.1683 |
| İY/MS 0/0 | 5 | 12 | 60 | 16 | 9 / 44 | %20.5 | %11.2 – %34.5 | %19.9 | %12.0 | 0.1578 |
| İY/MS 0/0 | 10 | 12 | 120 | 26 | 17 / 94 | %18.1 | %11.6 – %27.1 | %18.2 | %12.0 | 0.1440 |
| İY/MS 0/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %22.2 | %9.4 | 0.1641 |
| İY/MS 0/2 | 3 | 12 | 36 | 7 | 6 / 29 | %20.7 | %9.8 – %38.4 | %21.0 | %9.4 | 0.1657 |
| İY/MS 0/2 | 5 | 12 | 60 | 11 | 10 / 49 | %20.4 | %11.5 – %33.6 | %20.3 | %9.4 | 0.1641 |
| İY/MS 0/2 | 10 | 12 | 120 | 27 | 16 / 93 | %17.2 | %10.9 – %26.1 | %19.0 | %9.4 | 0.1420 |
| İY/MS 2/1 | 1 | 12 | 12 | 1 | 0 / 11 | %0.0 | %0.0 – %25.9 | %4.6 | %3.1 | 0.0022 |
| İY/MS 2/1 | 3 | 12 | 36 | 4 | 1 / 32 | %3.1 | %0.6 – %15.7 | %4.5 | %3.1 | 0.0309 |
| İY/MS 2/1 | 5 | 12 | 60 | 8 | 3 / 52 | %5.8 | %2.0 – %15.6 | %4.4 | %3.1 | 0.0549 |
| İY/MS 2/1 | 10 | 12 | 120 | 17 | 4 / 103 | %3.9 | %1.5 – %9.6 | %4.1 | %3.1 | 0.0374 |
| İY/MS 2/0 | 1 | 12 | 12 | 2 | 1 / 10 | %10.0 | %1.8 – %40.4 | %6.1 | %6.3 | 0.0912 |
| İY/MS 2/0 | 3 | 12 | 36 | 7 | 3 / 29 | %10.3 | %3.6 – %26.4 | %6.0 | %6.3 | 0.0944 |
| İY/MS 2/0 | 5 | 12 | 60 | 12 | 5 / 48 | %10.4 | %4.5 – %22.2 | %6.0 | %6.3 | 0.0949 |
| İY/MS 2/0 | 10 | 12 | 120 | 25 | 8 / 95 | %8.4 | %4.3 – %15.7 | %5.9 | %6.3 | 0.0777 |
| İY/MS 2/2 | 1 | 12 | 12 | 0 | 10 / 12 | %83.3 | %55.2 – %95.3 | %62.8 | %19.6 | 0.1483 |
| İY/MS 2/2 | 3 | 12 | 36 | 4 | 22 / 32 | %68.8 | %51.4 – %82.0 | %57.4 | %19.6 | 0.2218 |
| İY/MS 2/2 | 5 | 12 | 60 | 11 | 28 / 49 | %57.1 | %43.3 – %70.0 | %51.8 | %19.6 | 0.2178 |
| İY/MS 2/2 | 10 | 12 | 120 | 24 | 42 / 96 | %43.8 | %34.3 – %53.7 | %42.8 | %19.6 | 0.2117 |

### 2026-12-23 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %87.5 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %87.3 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %85.5 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %80.5 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %78.0 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %77.4 | Tuttu |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %74.6 | Eksik |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %72.3 | Eksik |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %68.8 | Eksik |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %65.3 | Tutmadı |

</details>

<details><summary>MS X • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %31.0 | Eksik |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Eksik |
| 3 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %27.7 | Eksik |
| 4 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %27.1 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %26.8 | Eksik |
| 6 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %26.8 | Eksik |
| 7 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %26.7 | Eksik |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %26.3 | Eksik |
| 9 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %26.0 | Eksik |
| 10 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %25.6 | Eksik |

</details>

<details><summary>MS 2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %62.3 | Eksik |
| 2 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %61.3 | Tutmadı |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %50.8 | Eksik |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %45.6 | Eksik |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %42.7 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %30.3 | Eksik |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %25.8 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %23.2 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %22.7 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %21.1 | Eksik |

</details>

<details><summary>2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %82.3 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %75.6 | Eksik |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %70.0 | Tuttu |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %64.2 | Tuttu |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %58.5 | Tuttu |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %58.3 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %55.5 | Eksik |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %52.0 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %51.0 | Eksik |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %50.9 | Eksik |

</details>

<details><summary>KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %64.6 | Tuttu |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %55.7 | Eksik |
| 3 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %55.0 | Eksik |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %53.2 | Eksik |
| 5 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %53.0 | Eksik |
| 6 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %52.9 | Eksik |
| 7 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %52.3 | Eksik |
| 8 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %51.9 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %51.8 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %51.2 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %57.0 | Tuttu |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %51.6 | Eksik |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %43.3 | Eksik |
| 4 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %43.0 | Eksik |
| 5 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %42.8 | Eksik |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %42.1 | Tuttu |
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %42.1 | Eksik |
| 8 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %40.6 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %40.2 | Eksik |
| 10 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %40.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %75.3 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %70.2 | Eksik |
| 3 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %55.3 | Tuttu |
| 4 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %51.8 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %46.0 | Eksik |
| 6 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %44.4 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %39.9 | Eksik |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %39.0 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %34.9 | Eksik |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %33.6 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %8.3 | Tuttu |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.3 | Eksik |
| 3 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %6.6 | Eksik |
| 4 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.6 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %6.6 | Eksik |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %6.4 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %6.1 | Eksik |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %6.0 | Eksik |
| 9 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.6 | Eksik |
| 10 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %5.3 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.2 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %31.0 | Eksik |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %16.2 | Eksik |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %15.2 | Eksik |
| 5 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %12.6 | Eksik |
| 6 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %12.6 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %10.7 | Eksik |
| 8 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.6 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %10.1 | Eksik |
| 10 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %9.5 | Eksik |

</details>

<details><summary>İY 1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %69.3 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %68.0 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %66.9 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %61.7 | Eksik |
| 5 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %57.5 | Tutmadı |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %57.3 | Tuttu |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %53.3 | Eksik |
| 8 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %50.7 | Eksik |
| 9 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %50.6 | Eksik |
| 10 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %45.8 | Eksik |

</details>

<details><summary>İY X • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %46.7 | Eksik |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %45.2 | Eksik |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %44.7 | Eksik |
| 4 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %43.7 | Eksik |
| 5 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %43.5 | Eksik |
| 6 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %43.2 | Tuttu |
| 7 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %42.5 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %42.4 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %41.8 | Eksik |
| 10 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %41.6 | Eksik |

</details>

<details><summary>İY 2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %45.7 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %41.8 | Eksik |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %36.7 | Eksik |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %34.0 | Eksik |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %33.1 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %24.5 | Eksik |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %22.5 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %20.5 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %20.4 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %18.8 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %60.3 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %53.1 | Eksik |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %47.5 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %43.6 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %39.5 | Eksik |
| 6 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %39.4 | Tutmadı |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %37.0 | Eksik |
| 8 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %34.8 | Eksik |
| 9 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %34.6 | Eksik |
| 10 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %33.9 | Eksik |

</details>

<details><summary>İY KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %27.6 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %25.1 | Eksik |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %20.5 | Eksik |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.0 | Eksik |
| 5 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.8 | Eksik |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.7 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %19.7 | Eksik |
| 8 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %19.4 | Tutmadı |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %19.0 | Eksik |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %18.8 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %10.3 | Tutmadı |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %7.9 | Eksik |
| 3 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.8 | Eksik |
| 4 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %5.4 | Eksik |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %5.1 | Eksik |
| 6 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.1 | Eksik |
| 7 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %5.0 | Eksik |
| 8 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %4.9 | Eksik |
| 9 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %4.9 | Tutmadı |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %4.8 | Eksik |

</details>

<details><summary>5.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %28.1 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %19.9 | Eksik |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %14.6 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %11.2 | Tutmadı |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %8.3 | Tutmadı |
| 6 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %8.1 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %7.0 | Eksik |
| 8 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.8 | Eksik |
| 9 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.4 | Eksik |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %5.4 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %47.4 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %42.5 | Eksik |
| 3 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %30.7 | Tutmadı |
| 4 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %28.7 | Tutmadı |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %24.7 | Eksik |
| 6 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %23.9 | Eksik |
| 7 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %20.8 | Eksik |
| 8 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %20.6 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %17.7 | Eksik |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %17.5 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %13.8 | Tutmadı |
| 2 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %12.0 | Eksik |
| 3 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %11.5 | Eksik |
| 4 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %11.3 | Eksik |
| 5 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %11.2 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %11.1 | Eksik |
| 7 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %11.1 | Eksik |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %11.0 | Eksik |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %10.6 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.4 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %24.9 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %15.3 | Eksik |
| 3 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %7.8 | Eksik |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %7.7 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %6.4 | Eksik |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %6.3 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.8 | Eksik |
| 8 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %5.3 | Eksik |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %5.2 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %66.5 | Eksik |
| 2 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %65.5 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %63.9 | Tuttu |
| 4 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %57.8 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %53.7 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %53.5 | Tutmadı |
| 7 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %49.5 | Eksik |
| 8 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %46.8 | Eksik |
| 9 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %45.4 | Eksik |
| 10 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %40.6 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %6.0 | Eksik |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.9 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %5.7 | Eksik |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.7 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %5.5 | Eksik |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %5.5 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.5 | Eksik |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %5.4 | Eksik |
| 9 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %5.4 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.3 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %4.8 | Tutmadı |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %3.4 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %3.2 | Eksik |
| 4 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %3.1 | Eksik |
| 5 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %2.7 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %2.1 | Eksik |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %2.1 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %1.8 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %1.8 | Eksik |
| 10 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %1.5 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-maghreb-de-fes-moghreb-athletic-tetouan | 23.12 11.32 | 21.00 | %22.8 | Eksik |
| 2 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %22.1 | Tutmadı |
| 3 | 202612232000-far-rabat-us-amal-tiznit | 23.12 11.32 | 23.00 | %22.1 | Eksik |
| 4 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %21.9 | Eksik |
| 5 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %21.1 | Tutmadı |
| 6 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %20.1 | Tutmadı |
| 7 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %19.6 | Eksik |
| 8 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %19.0 | Eksik |
| 9 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %18.9 | Eksik |
| 10 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %18.5 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %20.5 | Eksik |
| 2 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %18.6 | Eksik |
| 3 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %17.4 | Eksik |
| 4 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %17.3 | Eksik |
| 5 | 202612231600-renaissance-de-berkane-widad-temara | 23.12 11.32 | 19.00 | %16.5 | Eksik |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %16.2 | Eksik |
| 7 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %16.2 | Eksik |
| 8 | 202612231600-rs-berkane-wydad-sportif-temara | 23.12 07.16 | 19.00 | %16.1 | Tuttu |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %15.9 | Eksik |
| 10 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %15.4 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %22.6 | Eksik |
| 2 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %17.8 | Eksik |
| 3 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %17.5 | Tutmadı |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %16.1 | Eksik |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %14.5 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %11.9 | Eksik |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %9.8 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %9.3 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %9.0 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %8.7 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612232000-tivoli-gardens-treasure-beach-fc | 23.12 15.32 | 23.00 | %4.6 | Eksik |
| 2 | 202612231730-galatasaray-mus-spor | 23.12 11.32 | 20.30 | %4.2 | Eksik |
| 3 | 202612231700-paok-athlitiki-enosi-larissa | 23.12 08.16 | 20.00 | %3.9 | Tutmadı |
| 4 | 202612231600-alanyaspor-1461-trabzon | 23.12 11.32 | 19.00 | %3.8 | Tuttu |
| 5 | 202612231945-stranraer-annan-athletic | 23.12 11.32 | 22.45 | %3.7 | Eksik |
| 6 | 202612231945-ross-county-montrose | 23.12 11.32 | 22.45 | %3.6 | Eksik |
| 7 | 202612231830-botafogo-pb-quinho-fc | 23.12 11.32 | 21.30 | %3.6 | Eksik |
| 8 | 202612231945-elgin-forfar | 23.12 11.32 | 22.45 | %3.6 | Eksik |
| 9 | 202612232000-portmore-united-fc-cavalier | 23.12 15.32 | 23.00 | %3.3 | Eksik |
| 10 | 202612231600-al-hussein-sc-shabab-al-ordon | 23.12 11.32 | 19.00 | %3.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %5.8 | Eksik |
| 2 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %5.6 | Eksik |
| 3 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %5.5 | Eksik |
| 4 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %5.5 | Eksik |
| 5 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %5.3 | Eksik |
| 6 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %5.3 | Eksik |
| 7 | 202612231945-ayr-morton | 23.12 11.32 | 22.45 | %5.2 | Eksik |
| 8 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %5.2 | Eksik |
| 9 | 202612231800-zamalek-el-geish | 23.12 11.32 | 21.00 | %5.1 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %5.1 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 26 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612231535-ajman-club-al-wasl-fc | 23.12 07.16 | 18.35 | %39.0 | Tutmadı |
| 2 | 202612231800-smouha-sc-pyramids-fc | 23.12 11.32 | 21.00 | %37.0 | Eksik |
| 3 | 202612231930-arbroath-inverness | 23.12 11.32 | 22.30 | %29.9 | Eksik |
| 4 | 202612231630-busaiteen-um-al-hassam | 23.12 16.47 | 19.30 | %26.4 | Eksik |
| 5 | 202612231600-al-ahli-jeddah-al-nassr-riyadh | 23.12 07.16 | 19.00 | %24.8 | Eksik |
| 6 | 202612231800-portimonense-sad-lusitania-fc-lourosa | 23.12 11.32 | 21.00 | %16.3 | Eksik |
| 7 | 202612232015-cd-tondela-sl-benfica-b | 23.12 11.32 | 23.15 | %13.8 | Eksik |
| 8 | 202612231945-alloa-east-fife | 23.12 11.32 | 22.45 | %12.1 | Eksik |
| 9 | 202612231800-olympiacos-aek-athens | 23.12 11.32 | 21.00 | %12.0 | Eksik |
| 10 | 202612231730-vllaznia-shkoder-fk-vora | 23.12 17.47 | 20.30 | %10.9 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 2 | 1/1 · 1/1 | 0.0577 · 0.0538 |
| 12 | 2.5 Üst | 3 | 6 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 12 | 2.5 Üst & KG Var | 1 | 2 | 0/1 · 0/1 | 0.2853 · 0.2806 |
| 12 | 2.5 Üst & KG Var | 3 | 6 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 12 | KG Var | 1 | 2 | 0/1 · 0/1 | 0.4120 · 0.4226 |
| 12 | KG Var | 3 | 6 | 1/3 · 1/3 | 0.3156 · 0.3167 |
| 18 | 2.5 Üst | 1 | 3 | 1/2 · 1/2 | 0.1959 · 0.1980 |
| 18 | 2.5 Üst | 3 | 6 | 1/3 · 1/3 | 0.2571 · 0.2583 |
| 18 | 2.5 Üst & KG Var | 1 | 3 | 0/2 · 0/2 | 0.2617 · 0.2626 |
| 18 | 2.5 Üst & KG Var | 3 | 6 | 1/3 · 1/3 | 0.2556 · 0.2518 |
| 18 | KG Var | 1 | 3 | 1/2 · 1/2 | 0.2831 · 0.2852 |
| 18 | KG Var | 3 | 6 | 1/3 · 1/3 | 0.3156 · 0.3167 |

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
| 12 | İlk 3 | 1/2 | 3 | 0 | 1 / 1 | 0 / 0 |
| 18 | İlk 3 | 1/2 | 3 | 0 | 1 / 1 | 0 / 0 |
