# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-26

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 14 | 14 | 3 | 8 / 11 | %72.7 | %43.4 – %90.3 | %88.8 | %42.5 | 0.2136 |
| MS 1 | 3 | 14 | 42 | 3 | 34 / 39 | %87.2 | %73.3 – %94.4 | %84.4 | %42.5 | 0.1142 |
| MS 1 | 5 | 14 | 70 | 4 | 54 / 66 | %81.8 | %70.9 – %89.3 | %80.4 | %42.5 | 0.1443 |
| MS 1 | 10 | 14 | 140 | 12 | 92 / 128 | %71.9 | %63.5 – %78.9 | %73.4 | %42.5 | 0.1689 |
| MS X | 1 | 14 | 14 | 3 | 6 / 11 | %54.5 | %28.0 – %78.7 | %34.7 | %24.4 | 0.2849 |
| MS X | 3 | 14 | 42 | 4 | 16 / 38 | %42.1 | %27.9 – %57.8 | %33.3 | %24.4 | 0.2511 |
| MS X | 5 | 14 | 70 | 7 | 21 / 63 | %33.3 | %22.9 – %45.6 | %32.7 | %24.4 | 0.2198 |
| MS X | 10 | 14 | 140 | 15 | 41 / 125 | %32.8 | %25.2 – %41.4 | %31.0 | %24.4 | 0.2185 |
| MS 2 | 1 | 14 | 14 | 2 | 12 / 12 | %100.0 | %75.7 – %100.0 | %87.6 | %33.1 | 0.0210 |
| MS 2 | 3 | 14 | 42 | 5 | 32 / 37 | %86.5 | %72.0 – %94.1 | %80.7 | %33.1 | 0.1140 |
| MS 2 | 5 | 14 | 70 | 5 | 50 / 65 | %76.9 | %65.4 – %85.5 | %74.6 | %33.1 | 0.1562 |
| MS 2 | 10 | 14 | 140 | 12 | 80 / 128 | %62.5 | %53.9 – %70.4 | %65.4 | %33.1 | 0.1967 |
| 2.5 Üst | 1 | 14 | 14 | 0 | 10 / 14 | %71.4 | %45.4 – %88.3 | %78.0 | %54.9 | 0.2073 |
| 2.5 Üst | 3 | 14 | 42 | 0 | 30 / 42 | %71.4 | %56.4 – %82.8 | %74.2 | %54.9 | 0.2082 |
| 2.5 Üst | 5 | 14 | 70 | 0 | 48 / 70 | %68.6 | %57.0 – %78.2 | %71.6 | %54.9 | 0.2130 |
| 2.5 Üst | 10 | 13 | 130 | 6 | 83 / 124 | %66.9 | %58.3 – %74.6 | %69.1 | %55.0 | 0.2150 |
| KG Var | 1 | 14 | 14 | 0 | 9 / 14 | %64.3 | %38.8 – %83.7 | %66.5 | %55.8 | 0.2477 |
| KG Var | 3 | 14 | 42 | 2 | 25 / 40 | %62.5 | %47.0 – %75.8 | %65.1 | %55.8 | 0.2399 |
| KG Var | 5 | 14 | 70 | 2 | 42 / 68 | %61.8 | %49.9 – %72.4 | %64.1 | %55.8 | 0.2394 |
| KG Var | 10 | 13 | 130 | 10 | 70 / 120 | %58.3 | %49.4 – %66.8 | %62.7 | %55.9 | 0.2445 |
| 2.5 Üst & KG Var | 1 | 14 | 14 | 0 | 10 / 14 | %71.4 | %45.4 – %88.3 | %57.5 | %43.6 | 0.2480 |
| 2.5 Üst & KG Var | 3 | 14 | 42 | 1 | 26 / 41 | %63.4 | %48.1 – %76.4 | %56.1 | %43.6 | 0.2533 |
| 2.5 Üst & KG Var | 5 | 14 | 70 | 2 | 39 / 68 | %57.4 | %45.5 – %68.4 | %54.6 | %43.6 | 0.2420 |
| 2.5 Üst & KG Var | 10 | 13 | 130 | 8 | 64 / 122 | %52.5 | %43.7 – %61.1 | %52.9 | %43.6 | 0.2530 |
| MS 1 & 2.5 Üst | 1 | 14 | 14 | 0 | 9 / 14 | %64.3 | %38.8 – %83.7 | %68.5 | %26.6 | 0.2322 |
| MS 1 & 2.5 Üst | 3 | 14 | 42 | 1 | 22 / 41 | %53.7 | %38.7 – %67.9 | %60.5 | %26.6 | 0.2402 |
| MS 1 & 2.5 Üst | 5 | 14 | 70 | 2 | 33 / 68 | %48.5 | %37.1 – %60.2 | %55.6 | %26.6 | 0.2278 |
| MS 1 & 2.5 Üst | 10 | 13 | 130 | 6 | 54 / 124 | %43.5 | %35.1 – %52.3 | %50.2 | %26.8 | 0.2226 |
| MS X & 2.5 Üst | 1 | 14 | 14 | 0 | 2 / 14 | %14.3 | %4.0 – %39.9 | %10.2 | %7.9 | 0.1242 |
| MS X & 2.5 Üst | 3 | 14 | 42 | 2 | 2 / 40 | %5.0 | %1.4 – %16.5 | %9.7 | %7.9 | 0.0494 |
| MS X & 2.5 Üst | 5 | 14 | 70 | 2 | 7 / 68 | %10.3 | %5.1 – %19.8 | %9.4 | %7.9 | 0.0908 |
| MS X & 2.5 Üst | 10 | 13 | 130 | 9 | 12 / 121 | %9.9 | %5.8 – %16.5 | %9.0 | %7.9 | 0.0895 |
| MS 2 & 2.5 Üst | 1 | 14 | 14 | 0 | 11 / 14 | %78.6 | %52.4 – %92.4 | %60.6 | %20.3 | 0.1809 |
| MS 2 & 2.5 Üst | 3 | 14 | 42 | 0 | 25 / 42 | %59.5 | %44.5 – %73.0 | %52.6 | %20.3 | 0.2329 |
| MS 2 & 2.5 Üst | 5 | 14 | 70 | 0 | 36 / 70 | %51.4 | %40.0 – %62.8 | %47.8 | %20.3 | 0.2263 |
| MS 2 & 2.5 Üst | 10 | 13 | 130 | 4 | 51 / 126 | %40.5 | %32.3 – %49.2 | %42.2 | %20.3 | 0.2141 |
| İY 1 | 1 | 14 | 14 | 3 | 7 / 11 | %63.6 | %35.4 – %84.8 | %70.3 | %34.1 | 0.2336 |
| İY 1 | 3 | 14 | 42 | 3 | 28 / 39 | %71.8 | %56.2 – %83.5 | %64.9 | %34.1 | 0.2223 |
| İY 1 | 5 | 14 | 70 | 5 | 46 / 65 | %70.8 | %58.8 – %80.4 | %61.3 | %34.1 | 0.2203 |
| İY 1 | 10 | 14 | 140 | 13 | 73 / 127 | %57.5 | %48.8 – %65.7 | %55.7 | %34.1 | 0.2243 |
| İY X | 1 | 14 | 14 | 0 | 10 / 14 | %71.4 | %45.4 – %88.3 | %50.3 | %37.4 | 0.2325 |
| İY X | 3 | 14 | 42 | 5 | 24 / 37 | %64.9 | %48.8 – %78.2 | %49.0 | %37.4 | 0.2447 |
| İY X | 5 | 14 | 70 | 10 | 35 / 60 | %58.3 | %45.7 – %69.9 | %48.1 | %37.4 | 0.2416 |
| İY X | 10 | 14 | 140 | 21 | 60 / 119 | %50.4 | %41.6 – %59.2 | %46.5 | %37.4 | 0.2434 |
| İY 2 | 1 | 14 | 14 | 2 | 8 / 12 | %66.7 | %39.1 – %86.2 | %68.1 | %28.5 | 0.2010 |
| İY 2 | 3 | 14 | 42 | 4 | 25 / 38 | %65.8 | %49.9 – %78.8 | %60.3 | %28.5 | 0.2145 |
| İY 2 | 5 | 14 | 70 | 5 | 38 / 65 | %58.5 | %46.3 – %69.6 | %55.3 | %28.5 | 0.2208 |
| İY 2 | 10 | 14 | 140 | 13 | 65 / 127 | %51.2 | %42.6 – %59.7 | %48.3 | %28.5 | 0.2266 |
| İY 1.5 Üst | 1 | 14 | 14 | 0 | 8 / 14 | %57.1 | %32.6 – %78.6 | %55.5 | %37.9 | 0.2693 |
| İY 1.5 Üst | 3 | 14 | 42 | 1 | 21 / 41 | %51.2 | %36.5 – %65.7 | %51.9 | %37.9 | 0.2534 |
| İY 1.5 Üst | 5 | 14 | 70 | 2 | 31 / 68 | %45.6 | %34.3 – %57.3 | %49.5 | %37.9 | 0.2509 |
| İY 1.5 Üst | 10 | 13 | 130 | 8 | 56 / 122 | %45.9 | %37.3 – %54.7 | %47.4 | %37.9 | 0.2527 |
| İY KG Var | 1 | 14 | 14 | 2 | 3 / 12 | %25.0 | %8.9 – %53.2 | %28.2 | %21.9 | 0.2053 |
| İY KG Var | 3 | 14 | 42 | 4 | 12 / 38 | %31.6 | %19.1 – %47.5 | %27.4 | %21.9 | 0.2324 |
| İY KG Var | 5 | 14 | 70 | 5 | 19 / 65 | %29.2 | %19.6 – %41.2 | %26.6 | %21.9 | 0.2119 |
| İY KG Var | 10 | 13 | 130 | 13 | 31 / 117 | %26.5 | %19.3 – %35.1 | %25.7 | %21.9 | 0.1988 |
| İki Yarıda KG Var | 1 | 14 | 14 | 2 | 1 / 12 | %8.3 | %1.5 – %35.4 | %11.0 | %5.8 | 0.0827 |
| İki Yarıda KG Var | 3 | 14 | 42 | 4 | 3 / 38 | %7.9 | %2.7 – %20.8 | %10.3 | %5.8 | 0.0763 |
| İki Yarıda KG Var | 5 | 14 | 70 | 5 | 6 / 65 | %9.2 | %4.3 – %18.7 | %9.8 | %5.8 | 0.0849 |
| İki Yarıda KG Var | 10 | 13 | 130 | 13 | 8 / 117 | %6.8 | %3.5 – %12.9 | %9.2 | %5.7 | 0.0650 |
| 5.5 Üst | 1 | 14 | 14 | 0 | 2 / 14 | %14.3 | %4.0 – %39.9 | %23.2 | %7.8 | 0.1332 |
| 5.5 Üst | 3 | 14 | 42 | 0 | 10 / 42 | %23.8 | %13.5 – %38.5 | %19.7 | %7.8 | 0.1818 |
| 5.5 Üst | 5 | 14 | 70 | 0 | 11 / 70 | %15.7 | %9.0 – %26.0 | %17.6 | %7.8 | 0.1277 |
| 5.5 Üst | 10 | 13 | 130 | 6 | 19 / 124 | %15.3 | %10.0 – %22.7 | %15.4 | %7.9 | 0.1254 |
| İY 1 & İY 1.5 Üst | 1 | 7 | 7 | 0 | 3 / 7 | %42.9 | %15.8 – %75.0 | %38.0 | %14.5 | 0.2292 |
| İY 1 & İY 1.5 Üst | 3 | 7 | 21 | 1 | 6 / 20 | %30.0 | %14.5 – %51.9 | %31.6 | %14.5 | 0.1859 |
| İY 1 & İY 1.5 Üst | 5 | 7 | 35 | 1 | 6 / 34 | %17.6 | %8.3 – %33.5 | %27.5 | %14.5 | 0.1324 |
| İY 1 & İY 1.5 Üst | 10 | 6 | 60 | 6 | 10 / 54 | %18.5 | %10.4 – %30.8 | %24.9 | %14.4 | 0.1448 |
| İY X & İY 1.5 Üst | 1 | 7 | 7 | 0 | 1 / 7 | %14.3 | %2.6 – %51.3 | %14.0 | %10.9 | 0.1244 |
| İY X & İY 1.5 Üst | 3 | 7 | 21 | 1 | 3 / 20 | %15.0 | %5.2 – %36.0 | %13.6 | %10.9 | 0.1278 |
| İY X & İY 1.5 Üst | 5 | 7 | 35 | 1 | 5 / 34 | %14.7 | %6.4 – %30.1 | %13.3 | %10.9 | 0.1261 |
| İY X & İY 1.5 Üst | 10 | 6 | 60 | 5 | 6 / 55 | %10.9 | %5.1 – %21.8 | %13.1 | %10.7 | 0.0987 |
| İY 2 & İY 1.5 Üst | 1 | 7 | 7 | 0 | 3 / 7 | %42.9 | %15.8 – %75.0 | %30.3 | %11.3 | 0.2729 |
| İY 2 & İY 1.5 Üst | 3 | 7 | 21 | 0 | 6 / 21 | %28.6 | %13.8 – %50.0 | %24.6 | %11.3 | 0.1901 |
| İY 2 & İY 1.5 Üst | 5 | 7 | 35 | 0 | 9 / 35 | %25.7 | %14.2 – %42.1 | %21.8 | %11.3 | 0.1726 |
| İY 2 & İY 1.5 Üst | 10 | 6 | 60 | 3 | 15 / 57 | %26.3 | %16.6 – %39.0 | %19.8 | %11.5 | 0.1897 |
| İY/MS 1/1 | 1 | 14 | 14 | 3 | 7 / 11 | %63.6 | %35.4 – %84.8 | %68.1 | %24.9 | 0.2310 |
| İY/MS 1/1 | 3 | 14 | 42 | 3 | 27 / 39 | %69.2 | %53.6 – %81.4 | %62.0 | %24.9 | 0.2315 |
| İY/MS 1/1 | 5 | 14 | 70 | 4 | 42 / 66 | %63.6 | %51.6 – %74.2 | %57.6 | %24.9 | 0.2350 |
| İY/MS 1/1 | 10 | 14 | 140 | 13 | 64 / 127 | %50.4 | %41.8 – %58.9 | %51.1 | %24.9 | 0.2246 |
| İY/MS 1/0 | 1 | 14 | 14 | 2 | 2 / 12 | %16.7 | %4.7 – %44.8 | %6.3 | %6.1 | 0.1493 |
| İY/MS 1/0 | 3 | 14 | 42 | 5 | 2 / 37 | %5.4 | %1.5 – %17.7 | %6.3 | %6.1 | 0.0510 |
| İY/MS 1/0 | 5 | 14 | 70 | 7 | 2 / 63 | %3.2 | %0.9 – %10.9 | %6.2 | %6.1 | 0.0315 |
| İY/MS 1/0 | 10 | 14 | 140 | 17 | 7 / 123 | %5.7 | %2.8 – %11.3 | %6.1 | %6.1 | 0.0536 |
| İY/MS 1/2 | 1 | 14 | 14 | 2 | 3 / 12 | %25.0 | %8.9 – %53.2 | %4.6 | %3.2 | 0.2302 |
| İY/MS 1/2 | 3 | 14 | 42 | 5 | 3 / 37 | %8.1 | %2.8 – %21.3 | %4.4 | %3.2 | 0.0759 |
| İY/MS 1/2 | 5 | 14 | 70 | 7 | 5 / 63 | %7.9 | %3.4 – %17.3 | %4.2 | %3.2 | 0.0743 |
| İY/MS 1/2 | 10 | 14 | 140 | 13 | 5 / 127 | %3.9 | %1.7 – %8.9 | %3.9 | %3.2 | 0.0375 |
| İY/MS 0/1 | 1 | 14 | 14 | 2 | 0 / 12 | %0.0 | %0.0 – %24.3 | %21.8 | %15.1 | 0.0477 |
| İY/MS 0/1 | 3 | 14 | 42 | 3 | 6 / 39 | %15.4 | %7.2 – %29.7 | %21.0 | %15.1 | 0.1343 |
| İY/MS 0/1 | 5 | 14 | 70 | 7 | 13 / 63 | %20.6 | %12.5 – %32.2 | %20.5 | %15.1 | 0.1654 |
| İY/MS 0/1 | 10 | 14 | 140 | 13 | 23 / 127 | %18.1 | %12.4 – %25.7 | %19.5 | %15.1 | 0.1485 |
| İY/MS 0/0 | 1 | 14 | 14 | 0 | 5 / 14 | %35.7 | %16.3 – %61.2 | %23.3 | %12.5 | 0.2382 |
| İY/MS 0/0 | 3 | 14 | 42 | 6 | 10 / 36 | %27.8 | %15.8 – %44.0 | %22.2 | %12.5 | 0.2001 |
| İY/MS 0/0 | 5 | 14 | 70 | 10 | 13 / 60 | %21.7 | %13.1 – %33.6 | %21.5 | %12.5 | 0.1666 |
| İY/MS 0/0 | 10 | 14 | 140 | 20 | 25 / 120 | %20.8 | %14.5 – %28.9 | %19.9 | %12.5 | 0.1628 |
| İY/MS 0/2 | 1 | 14 | 14 | 1 | 1 / 13 | %7.7 | %1.4 – %33.3 | %22.5 | %9.8 | 0.0929 |
| İY/MS 0/2 | 3 | 14 | 42 | 6 | 8 / 36 | %22.2 | %11.7 – %38.1 | %21.5 | %9.8 | 0.1743 |
| İY/MS 0/2 | 5 | 14 | 70 | 7 | 13 / 63 | %20.6 | %12.5 – %32.2 | %20.7 | %9.8 | 0.1653 |
| İY/MS 0/2 | 10 | 14 | 140 | 15 | 26 / 125 | %20.8 | %14.6 – %28.7 | %19.5 | %9.8 | 0.1655 |
| İY/MS 2/1 | 1 | 14 | 14 | 2 | 0 / 12 | %0.0 | %0.0 – %24.3 | %4.5 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 14 | 42 | 8 | 0 / 34 | %0.0 | %0.0 – %10.2 | %4.4 | %2.6 | 0.0019 |
| İY/MS 2/1 | 5 | 14 | 70 | 10 | 0 / 60 | %0.0 | %0.0 – %6.0 | %4.2 | %2.6 | 0.0018 |
| İY/MS 2/1 | 10 | 14 | 140 | 16 | 5 / 124 | %4.0 | %1.7 – %9.1 | %4.0 | %2.6 | 0.0388 |
| İY/MS 2/0 | 1 | 14 | 14 | 2 | 0 / 12 | %0.0 | %0.0 – %24.3 | %6.1 | %6.0 | 0.0037 |
| İY/MS 2/0 | 3 | 14 | 42 | 5 | 3 / 37 | %8.1 | %2.8 – %21.3 | %6.0 | %6.0 | 0.0748 |
| İY/MS 2/0 | 5 | 14 | 70 | 6 | 3 / 64 | %4.7 | %1.6 – %12.9 | %6.0 | %6.0 | 0.0447 |
| İY/MS 2/0 | 10 | 14 | 140 | 17 | 7 / 123 | %5.7 | %2.8 – %11.3 | %5.9 | %6.0 | 0.0536 |
| İY/MS 2/2 | 1 | 14 | 14 | 2 | 8 / 12 | %66.7 | %39.1 – %86.2 | %65.8 | %19.9 | 0.1977 |
| İY/MS 2/2 | 3 | 14 | 42 | 4 | 22 / 38 | %57.9 | %42.2 – %72.1 | %56.9 | %19.9 | 0.2227 |
| İY/MS 2/2 | 5 | 14 | 70 | 5 | 33 / 65 | %50.8 | %38.9 – %62.5 | %51.1 | %19.9 | 0.2210 |
| İY/MS 2/2 | 10 | 14 | 140 | 14 | 53 / 126 | %42.1 | %33.8 – %50.8 | %43.0 | %19.9 | 0.2163 |

### 2026-12-26 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %82.2 | Tutmadı |
| 2 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %78.9 | Tuttu |
| 3 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %77.1 | Tuttu |
| 4 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %76.0 | Tuttu |
| 5 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %75.6 | Tutmadı |
| 6 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %75.4 | Tutmadı |
| 7 | 202612261500-east-kilbride-queen-of-the-south | 26.12 06.27 | 18.00 | %73.9 | Tuttu |
| 8 | 202612261500-livingston-stenhousemuir | 26.12 06.27 | 18.00 | %72.9 | Tuttu |
| 9 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %72.8 | Tutmadı |
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %72.7 | Tuttu |

</details>

<details><summary>MS X • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261200-sheger-ketema-welwalo-adigrat | 26.12 06.27 | 15.00 | %37.2 | Tutmadı |
| 2 | 202612261300-es-hammam-sousse-as-marsa | 26.12 06.27 | 16.00 | %34.2 | Tuttu |
| 3 | 202612261300-hawassa-kima-fc-ethiopian-coffee-sport-club | 26.12 10.58 | 16.00 | %33.0 | Tutmadı |
| 4 | 202612261500-stoke-wrexham | 26.12 06.27 | 18.00 | %31.4 | Tutmadı |
| 5 | 202612261230-defence-force-sc-hadiah-hosanna-fc | 26.12 07.55 | 15.30 | %31.2 | Tuttu |
| 6 | 202612261500-exeter-city-fc-newport-county-afc | 26.12 06.27 | 18.00 | %30.7 | Tutmadı |
| 7 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %29.3 | Tuttu |
| 8 | 202612261500-preston-derby | 26.12 06.27 | 18.00 | %28.9 | Tuttu |
| 9 | 202612261500-crawley-town-fc-gillingham-fc | 26.12 06.27 | 18.00 | %28.4 | Tuttu |
| 10 | 202612261500-malkiya-fc-east-riffa | 26.12 10.58 | 18.00 | %28.2 | Tutmadı |

</details>

<details><summary>MS 2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %70.8 | Tuttu |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %69.5 | Tutmadı |
| 3 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %61.7 | Eksik |
| 4 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %60.8 | Tuttu |
| 5 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %59.0 | Tuttu |
| 6 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %58.6 | Tuttu |
| 7 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %58.4 | Tutmadı |
| 8 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %57.8 | Tutmadı |
| 9 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %56.9 | Tuttu |
| 10 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %56.0 | Tutmadı |

</details>

<details><summary>2.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %75.0 | Tuttu |
| 2 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %73.7 | Tutmadı |
| 3 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %69.9 | Tuttu |
| 4 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %68.1 | Tutmadı |
| 5 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %67.5 | Tuttu |
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %67.0 | Tuttu |
| 7 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %67.0 | Tuttu |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %66.5 | Tuttu |
| 9 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %66.0 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %65.5 | Tuttu |

</details>

<details><summary>KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %67.7 | Tutmadı |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %65.6 | Tuttu |
| 3 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %64.8 | Eksik |
| 4 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %64.7 | Tuttu |
| 5 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %64.7 | Tutmadı |
| 6 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %64.6 | Tutmadı |
| 7 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %64.6 | Tutmadı |
| 8 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %64.3 | Tuttu |
| 9 | 202612261500-slough-town-maidenhead-united-fc | 26.12 06.27 | 18.00 | %63.9 | Tutmadı |
| 10 | 202612261500-scunthorpe-united-fc-altrincham-fc | 26.12 06.27 | 18.00 | %63.9 | Tutmadı |

</details>

<details><summary>2.5 Üst &amp; KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %58.4 | Tutmadı |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %56.4 | Tuttu |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %55.7 | Tuttu |
| 4 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %55.1 | Tuttu |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %55.0 | Tutmadı |
| 6 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %54.7 | Tuttu |
| 7 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %54.4 | Eksik |
| 8 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %54.4 | Tutmadı |
| 9 | 202612261300-folkestone-invicta-dover-athletic-fc | 26.12 06.27 | 16.00 | %54.0 | Tutmadı |
| 10 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %53.3 | Tutmadı |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %64.9 | Tutmadı |
| 2 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %61.1 | Tutmadı |
| 3 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %58.5 | Tuttu |
| 4 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %56.9 | Tuttu |
| 5 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %55.9 | Tutmadı |
| 6 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %53.6 | Tutmadı |
| 7 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %52.5 | Tuttu |
| 8 | 202612261500-southend-united-fc-hornchurch-fc | 26.12 06.27 | 18.00 | %50.6 | Tuttu |
| 9 | 202612261200-port-fc-uthai-thani-fc | 26.12 06.27 | 15.00 | %49.7 | Tutmadı |
| 10 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %48.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %11.1 | Tutmadı |
| 2 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %10.6 | Tutmadı |
| 3 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %10.2 | Eksik |
| 4 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %10.0 | Tutmadı |
| 5 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %9.9 | Tutmadı |
| 6 | 202612261500-slough-town-maidenhead-united-fc | 26.12 06.27 | 18.00 | %9.9 | Tutmadı |
| 7 | 202612261500-scunthorpe-united-fc-altrincham-fc | 26.12 06.27 | 18.00 | %9.7 | Tutmadı |
| 8 | 202612261500-peterborough-wycombe | 26.12 06.27 | 18.00 | %9.7 | Tutmadı |
| 9 | 202612261230-bolton-burnley | 26.12 06.27 | 15.30 | %9.7 | Tutmadı |
| 10 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %9.6 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %51.5 | Tuttu |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %49.9 | Tutmadı |
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %41.2 | Tutmadı |
| 4 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %41.0 | Tutmadı |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %40.6 | Tutmadı |
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %38.8 | Tutmadı |
| 7 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %38.0 | Tuttu |
| 8 | 202612261300-al-waab-sports-club-al-duhail-sc | 26.12 08.56 | 16.00 | %36.2 | Tuttu |
| 9 | 202612261500-charlton-southampton | 26.12 06.27 | 18.00 | %35.4 | Tutmadı |
| 10 | 202612261300-bnei-sakhnin-hapoel-be-er-sheva | 26.12 09.56 | 16.00 | %34.5 | Tutmadı |

</details>

<details><summary>İY 1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %62.6 | Tutmadı |
| 2 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %58.8 | Tuttu |
| 3 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %57.4 | Tuttu |
| 4 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %57.4 | Tutmadı |
| 5 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %56.6 | Tuttu |
| 6 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %55.6 | Tutmadı |
| 7 | 202612261500-east-kilbride-queen-of-the-south | 26.12 06.27 | 18.00 | %55.3 | Tuttu |
| 8 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %55.3 | Tuttu |
| 9 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %54.0 | Tutmadı |
| 10 | 202612261500-livingston-stenhousemuir | 26.12 06.27 | 18.00 | %53.8 | Tutmadı |

</details>

<details><summary>İY X • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261200-sheger-ketema-welwalo-adigrat | 26.12 06.27 | 15.00 | %53.1 | Tuttu |
| 2 | 202612261300-hawassa-kima-fc-ethiopian-coffee-sport-club | 26.12 10.58 | 16.00 | %48.8 | Tutmadı |
| 3 | 202612261300-es-hammam-sousse-as-marsa | 26.12 06.27 | 16.00 | %48.6 | Tuttu |
| 4 | 202612261230-defence-force-sc-hadiah-hosanna-fc | 26.12 07.55 | 15.30 | %48.5 | Tutmadı |
| 5 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %47.9 | Tuttu |
| 6 | 202612261500-stoke-wrexham | 26.12 06.27 | 18.00 | %46.9 | Tutmadı |
| 7 | 202612261500-exeter-city-fc-newport-county-afc | 26.12 06.27 | 18.00 | %45.3 | Tutmadı |
| 8 | 202612261500-malkiya-fc-east-riffa | 26.12 10.58 | 18.00 | %44.8 | Tutmadı |
| 9 | 202612261500-lincoln-city-fc-west-bromwich-albion-fc | 26.12 06.27 | 18.00 | %44.1 | Tuttu |
| 10 | 202612261500-notts-county-fc-cambridge-united-fc | 26.12 06.27 | 18.00 | %44.0 | Tutmadı |

</details>

<details><summary>İY 2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %51.2 | Tutmadı |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %50.6 | Tuttu |
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %44.2 | Tuttu |
| 4 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %43.4 | Eksik |
| 5 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %43.2 | Tutmadı |
| 6 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %42.7 | Tutmadı |
| 7 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %42.3 | Tuttu |
| 8 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %41.5 | Tuttu |
| 9 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %41.4 | Tutmadı |
| 10 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %39.9 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %52.0 | Tutmadı |
| 2 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %52.0 | Tuttu |
| 3 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %48.4 | Tutmadı |
| 4 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %47.1 | Tutmadı |
| 5 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %45.7 | Tuttu |
| 6 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %45.3 | Tutmadı |
| 7 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %45.3 | Tuttu |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %45.1 | Tuttu |
| 9 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %44.9 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %44.1 | Tuttu |

</details>

<details><summary>İY KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %29.4 | Tutmadı |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %27.5 | Tuttu |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %27.1 | Tuttu |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %26.7 | Tutmadı |
| 5 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %26.4 | Tuttu |
| 6 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %26.3 | Tutmadı |
| 7 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %26.2 | Tuttu |
| 8 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %26.1 | Eksik |
| 9 | 202612261300-folkestone-invicta-dover-athletic-fc | 26.12 06.27 | 16.00 | %26.0 | Tutmadı |
| 10 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %26.0 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %11.5 | Tutmadı |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %10.3 | Tutmadı |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %10.1 | Tutmadı |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %9.8 | Tutmadı |
| 5 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %9.7 | Tutmadı |
| 6 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %9.7 | Eksik |
| 7 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %9.6 | Tutmadı |
| 8 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %9.4 | Tutmadı |
| 9 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %9.4 | Tutmadı |
| 10 | 202612261300-folkestone-invicta-dover-athletic-fc | 26.12 06.27 | 16.00 | %9.3 | Tutmadı |

</details>

<details><summary>5.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %19.3 | Tutmadı |
| 2 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %18.1 | Tutmadı |
| 3 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %14.9 | Tutmadı |
| 4 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %13.7 | Tutmadı |
| 5 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %13.2 | Tutmadı |
| 6 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %12.9 | Tutmadı |
| 7 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %12.7 | Tutmadı |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %12.6 | Tutmadı |
| 9 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %12.2 | Eksik |
| 10 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %12.0 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %38.2 | Tutmadı |
| 2 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %34.5 | Tuttu |
| 3 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %32.6 | Tuttu |
| 4 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %31.4 | Tutmadı |
| 5 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %31.4 | Tutmadı |
| 6 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %29.5 | Tuttu |
| 7 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %29.1 | Tutmadı |
| 8 | 202612261500-southend-united-fc-hornchurch-fc | 26.12 06.27 | 18.00 | %27.0 | Tutmadı |
| 9 | 202612261200-port-fc-uthai-thani-fc | 26.12 06.27 | 15.00 | %27.0 | Tutmadı |
| 10 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %25.9 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %15.0 | Tutmadı |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %14.3 | Tuttu |
| 3 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %14.3 | Tutmadı |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %14.0 | Tutmadı |
| 5 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %14.0 | Tutmadı |
| 6 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %14.0 | Tutmadı |
| 7 | 202612261500-slough-town-maidenhead-united-fc | 26.12 06.27 | 18.00 | %14.0 | Tutmadı |
| 8 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %14.0 | Eksik |
| 9 | 202612261300-folkestone-invicta-dover-athletic-fc | 26.12 06.27 | 16.00 | %13.9 | Tutmadı |
| 10 | 202612261230-bolton-burnley | 26.12 06.27 | 15.30 | %13.9 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %26.7 | Tutmadı |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %26.1 | Tutmadı |
| 3 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %20.9 | Tutmadı |
| 4 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %20.8 | Tutmadı |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %20.7 | Tutmadı |
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %20.3 | Tutmadı |
| 7 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %19.8 | Tuttu |
| 8 | 202612261500-charlton-southampton | 26.12 06.27 | 18.00 | %18.3 | Tutmadı |
| 9 | 202612261300-al-waab-sports-club-al-duhail-sc | 26.12 08.56 | 16.00 | %18.0 | Tuttu |
| 10 | 202612261300-bnei-sakhnin-hapoel-be-er-sheva | 26.12 09.56 | 16.00 | %17.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %59.2 | Tutmadı |
| 2 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %54.9 | Tuttu |
| 3 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %53.2 | Tutmadı |
| 4 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %52.5 | Tutmadı |
| 5 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %52.4 | Tuttu |
| 6 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %51.2 | Tutmadı |
| 7 | 202612261500-east-kilbride-queen-of-the-south | 26.12 06.27 | 18.00 | %50.4 | Tuttu |
| 8 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %50.0 | Tutmadı |
| 9 | 202612261500-livingston-stenhousemuir | 26.12 06.27 | 18.00 | %49.3 | Tutmadı |
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %49.1 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %6.5 | Tutmadı |
| 2 | 202612261500-st-johnstone-aberdeen | 26.12 06.27 | 18.00 | %6.3 | Tutmadı |
| 3 | 202612261500-salford-city-grimsby | 26.12 06.27 | 18.00 | %6.3 | Tutmadı |
| 4 | 202612261230-bolton-burnley | 26.12 06.27 | 15.30 | %6.3 | Tutmadı |
| 5 | 202612261400-hemel-hempstead-town-chesham-united | 26.12 06.27 | 17.00 | %6.3 | Tutmadı |
| 6 | 202612261500-peterborough-wycombe | 26.12 06.27 | 18.00 | %6.2 | Tutmadı |
| 7 | 202612261500-tottenham-bournemouth | 26.12 06.27 | 18.00 | %6.2 | Tutmadı |
| 8 | 202612261500-dundee-st-mirren | 26.12 06.27 | 18.00 | %6.2 | Tutmadı |
| 9 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %6.2 | Tutmadı |
| 10 | 202612261500-crawley-town-fc-gillingham-fc | 26.12 06.27 | 18.00 | %6.2 | Tuttu |

</details>

<details><summary>İY/MS 1/2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %4.4 | Tuttu |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %4.3 | Tutmadı |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %4.2 | Tutmadı |
| 4 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %4.2 | Tutmadı |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %4.1 | Tutmadı |
| 6 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %4.1 | Tutmadı |
| 7 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %4.0 | Tutmadı |
| 8 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %3.9 | Tutmadı |
| 9 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %3.9 | Tutmadı |
| 10 | 202612261300-al-waab-sports-club-al-duhail-sc | 26.12 08.56 | 16.00 | %3.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261215-tp-ho-chi-minh-city-police-fc-thanh-pho-dong-nai-fc | 26.12 07.55 | 15.15 | %20.4 | Tutmadı |
| 2 | 202612261500-larne-fc-carrick-rangers | 26.12 06.27 | 18.00 | %20.4 | Tutmadı |
| 3 | 202612261500-coleraine-fc-ballymena-united | 26.12 06.27 | 18.00 | %20.2 | Tutmadı |
| 4 | 202612261500-huddersfield-blackpool | 26.12 06.27 | 18.00 | %20.2 | Tutmadı |
| 5 | 202612261500-livingston-stenhousemuir | 26.12 06.27 | 18.00 | %20.1 | Tuttu |
| 6 | 202612261500-partick-thistle-queen-s-park | 26.12 06.27 | 18.00 | %20.0 | Tutmadı |
| 7 | 202612261500-luton-town-fc-bromley-fc | 26.12 06.27 | 18.00 | %20.0 | Tutmadı |
| 8 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %19.9 | Tuttu |
| 9 | 202612261500-southend-united-fc-hornchurch-fc | 26.12 06.27 | 18.00 | %19.6 | Tutmadı |
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %19.5 | Tuttu |

</details>

<details><summary>İY/MS 0/0 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261200-sheger-ketema-welwalo-adigrat | 26.12 06.27 | 15.00 | %26.7 | Tutmadı |
| 2 | 202612261300-es-hammam-sousse-as-marsa | 26.12 06.27 | 16.00 | %22.4 | Tuttu |
| 3 | 202612261300-hawassa-kima-fc-ethiopian-coffee-sport-club | 26.12 10.58 | 16.00 | %21.9 | Tutmadı |
| 4 | 202612261230-defence-force-sc-hadiah-hosanna-fc | 26.12 07.55 | 15.30 | %21.5 | Tutmadı |
| 5 | 202612261500-stoke-wrexham | 26.12 06.27 | 18.00 | %20.4 | Tutmadı |
| 6 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %20.1 | Tuttu |
| 7 | 202612261500-exeter-city-fc-newport-county-afc | 26.12 06.27 | 18.00 | %18.9 | Tutmadı |
| 8 | 202612261500-malkiya-fc-east-riffa | 26.12 10.58 | 18.00 | %17.9 | Tutmadı |
| 9 | 202612261500-everton-sunderland | 26.12 06.27 | 18.00 | %17.4 | Tutmadı |
| 10 | 202612261500-lincoln-city-fc-west-bromwich-albion-fc | 26.12 06.27 | 18.00 | %17.2 | Tuttu |

</details>

<details><summary>İY/MS 0/2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261300-us-ben-guerdane-esperance-sportive-de-tunis | 26.12 06.27 | 16.00 | %21.4 | Tutmadı |
| 2 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %20.5 | Eksik |
| 3 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %20.3 | Tutmadı |
| 4 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %20.0 | Tutmadı |
| 5 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %20.0 | Tutmadı |
| 6 | 202612261500-malkiya-fc-east-riffa | 26.12 10.58 | 18.00 | %19.2 | Tutmadı |
| 7 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %19.0 | Tutmadı |
| 8 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %18.8 | Tutmadı |
| 9 | 202612261200-barry-town-penybont-fc | 26.12 07.55 | 15.00 | %18.7 | Tuttu |
| 10 | 202612261300-bnei-sakhnin-hapoel-be-er-sheva | 26.12 09.56 | 16.00 | %18.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %4.8 | Tutmadı |
| 2 | 202612261500-east-kilbride-queen-of-the-south | 26.12 06.27 | 18.00 | %4.5 | Tutmadı |
| 3 | 202612261230-club-brugge-charleroi | 26.12 06.27 | 15.30 | %4.4 | Tutmadı |
| 4 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %4.3 | Eksik |
| 5 | 202612261500-celtic-motherwell | 26.12 06.27 | 18.00 | %4.2 | Tutmadı |
| 6 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %4.2 | Tutmadı |
| 7 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %4.1 | Tutmadı |
| 8 | 202612261200-port-fc-uthai-thani-fc | 26.12 06.27 | 15.00 | %4.1 | Tutmadı |
| 9 | 202612261500-southend-united-fc-hornchurch-fc | 26.12 06.27 | 18.00 | %4.1 | Tutmadı |
| 10 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %4.1 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %6.3 | Tutmadı |
| 2 | 202612261500-st-johnstone-aberdeen | 26.12 06.27 | 18.00 | %6.1 | Tutmadı |
| 3 | 202612261500-salford-city-grimsby | 26.12 06.27 | 18.00 | %6.0 | Tutmadı |
| 4 | 202612261230-bolton-burnley | 26.12 06.27 | 15.30 | %6.0 | Tutmadı |
| 5 | 202612261500-peterborough-wycombe | 26.12 06.27 | 18.00 | %6.0 | Tutmadı |
| 6 | 202612261400-hemel-hempstead-town-chesham-united | 26.12 06.27 | 17.00 | %6.0 | Tutmadı |
| 7 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %6.0 | Tutmadı |
| 8 | 202612261500-tottenham-bournemouth | 26.12 06.27 | 18.00 | %6.0 | Tutmadı |
| 9 | 202612261500-dundee-st-mirren | 26.12 06.27 | 18.00 | %6.0 | Tutmadı |
| 10 | 202612261500-crawley-town-fc-gillingham-fc | 26.12 06.27 | 18.00 | %5.9 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 121 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %46.1 | Tutmadı |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %45.3 | Tutmadı |
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %37.9 | Tuttu |
| 4 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %37.7 | Eksik |
| 5 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %36.3 | Tutmadı |
| 6 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %35.9 | Tuttu |
| 7 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %35.8 | Tutmadı |
| 8 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %35.5 | Tuttu |
| 9 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %34.7 | Tutmadı |
| 10 | 202612261200-barry-town-penybont-fc | 26.12 07.55 | 15.00 | %33.3 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-26

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 15 | 15 | 0 | 13 / 15 | %86.7 | %62.1 – %96.3 | %84.5 | %42.4 | 0.0829 |
| MS 1 | 3 | 15 | 45 | 3 | 37 / 42 | %88.1 | %75.0 – %94.8 | %81.7 | %42.4 | 0.1058 |
| MS 1 | 5 | 15 | 75 | 4 | 55 / 71 | %77.5 | %66.5 – %85.6 | %76.0 | %42.4 | 0.1459 |
| MS 1 | 10 | 14 | 140 | 9 | 94 / 131 | %71.8 | %63.5 – %78.8 | %70.4 | %42.5 | 0.1685 |
| MS X | 1 | 15 | 15 | 2 | 6 / 13 | %46.2 | %23.2 – %70.9 | %33.4 | %24.8 | 0.2696 |
| MS X | 3 | 15 | 45 | 7 | 16 / 38 | %42.1 | %27.9 – %57.8 | %31.8 | %24.8 | 0.2560 |
| MS X | 5 | 15 | 75 | 11 | 26 / 64 | %40.6 | %29.5 – %52.9 | %30.5 | %24.8 | 0.2489 |
| MS X | 10 | 14 | 140 | 15 | 46 / 125 | %36.8 | %28.9 – %45.5 | %29.1 | %24.8 | 0.2368 |
| MS 2 | 1 | 15 | 15 | 2 | 12 / 13 | %92.3 | %66.7 – %98.6 | %83.0 | %32.8 | 0.0624 |
| MS 2 | 3 | 15 | 45 | 5 | 32 / 40 | %80.0 | %65.2 – %89.5 | %75.5 | %32.8 | 0.1315 |
| MS 2 | 5 | 15 | 75 | 9 | 47 / 66 | %71.2 | %59.4 – %80.7 | %69.0 | %32.8 | 0.1593 |
| MS 2 | 10 | 14 | 140 | 14 | 72 / 126 | %57.1 | %48.4 – %65.4 | %60.7 | %32.7 | 0.2008 |
| 2.5 Üst | 1 | 15 | 15 | 1 | 11 / 14 | %78.6 | %52.4 – %92.4 | %78.0 | %54.8 | 0.1852 |
| 2.5 Üst | 3 | 15 | 45 | 4 | 29 / 41 | %70.7 | %55.5 – %82.4 | %73.9 | %54.8 | 0.2074 |
| 2.5 Üst | 5 | 14 | 70 | 6 | 44 / 64 | %68.8 | %56.6 – %78.8 | %72.5 | %54.8 | 0.2186 |
| 2.5 Üst | 10 | 13 | 130 | 13 | 78 / 117 | %66.7 | %57.7 – %74.6 | %70.0 | %54.5 | 0.2226 |
| KG Var | 1 | 15 | 15 | 2 | 7 / 13 | %53.8 | %29.1 – %76.8 | %68.0 | %53.8 | 0.2810 |
| KG Var | 3 | 15 | 45 | 7 | 25 / 38 | %65.8 | %49.9 – %78.8 | %65.6 | %53.8 | 0.2241 |
| KG Var | 5 | 14 | 70 | 8 | 34 / 62 | %54.8 | %42.5 – %66.6 | %64.7 | %53.8 | 0.2558 |
| KG Var | 10 | 13 | 130 | 14 | 73 / 116 | %62.9 | %53.9 – %71.2 | %62.7 | %53.6 | 0.2376 |
| 2.5 Üst & KG Var | 1 | 15 | 15 | 2 | 8 / 13 | %61.5 | %35.5 – %82.3 | %59.4 | %40.7 | 0.2591 |
| 2.5 Üst & KG Var | 3 | 15 | 45 | 6 | 20 / 39 | %51.3 | %36.2 – %66.1 | %56.8 | %40.7 | 0.2570 |
| 2.5 Üst & KG Var | 5 | 14 | 70 | 8 | 30 / 62 | %48.4 | %36.4 – %60.6 | %55.7 | %40.7 | 0.2597 |
| 2.5 Üst & KG Var | 10 | 13 | 130 | 14 | 59 / 116 | %50.9 | %41.9 – %59.8 | %53.8 | %40.3 | 0.2588 |
| MS 1 & 2.5 Üst | 1 | 15 | 15 | 0 | 9 / 15 | %60.0 | %35.7 – %80.2 | %62.0 | %24.5 | 0.2267 |
| MS 1 & 2.5 Üst | 3 | 15 | 45 | 3 | 21 / 42 | %50.0 | %35.5 – %64.5 | %56.8 | %24.5 | 0.2248 |
| MS 1 & 2.5 Üst | 5 | 14 | 70 | 4 | 33 / 66 | %50.0 | %38.3 – %61.7 | %54.0 | %24.6 | 0.2331 |
| MS 1 & 2.5 Üst | 10 | 13 | 130 | 11 | 52 / 119 | %43.7 | %35.1 – %52.7 | %49.0 | %24.7 | 0.2172 |
| MS X & 2.5 Üst | 1 | 15 | 15 | 3 | 4 / 12 | %33.3 | %13.8 – %60.9 | %10.7 | %8.0 | 0.2731 |
| MS X & 2.5 Üst | 3 | 15 | 45 | 7 | 6 / 38 | %15.8 | %7.4 – %30.4 | %9.8 | %8.0 | 0.1352 |
| MS X & 2.5 Üst | 5 | 14 | 70 | 8 | 11 / 62 | %17.7 | %10.2 – %29.0 | %9.5 | %8.0 | 0.1519 |
| MS X & 2.5 Üst | 10 | 13 | 130 | 15 | 15 / 115 | %13.0 | %8.1 – %20.4 | %8.8 | %7.9 | 0.1133 |
| MS 2 & 2.5 Üst | 1 | 15 | 15 | 1 | 11 / 14 | %78.6 | %52.4 – %92.4 | %58.4 | %22.3 | 0.2136 |
| MS 2 & 2.5 Üst | 3 | 15 | 45 | 4 | 24 / 41 | %58.5 | %43.4 – %72.2 | %49.9 | %22.3 | 0.2046 |
| MS 2 & 2.5 Üst | 5 | 14 | 70 | 5 | 37 / 65 | %56.9 | %44.8 – %68.2 | %45.8 | %22.2 | 0.2205 |
| MS 2 & 2.5 Üst | 10 | 13 | 130 | 13 | 52 / 117 | %44.4 | %35.8 – %53.5 | %38.7 | %21.8 | 0.2063 |
| İY 1 | 1 | 15 | 15 | 0 | 10 / 15 | %66.7 | %41.7 – %84.8 | %66.6 | %37.6 | 0.1834 |
| İY 1 | 3 | 15 | 45 | 3 | 29 / 42 | %69.0 | %54.0 – %80.9 | %62.9 | %37.6 | 0.2227 |
| İY 1 | 5 | 15 | 75 | 4 | 45 / 71 | %63.4 | %51.8 – %73.6 | %58.0 | %37.6 | 0.2284 |
| İY 1 | 10 | 14 | 140 | 9 | 76 / 131 | %58.0 | %49.5 – %66.1 | %53.4 | %37.7 | 0.2289 |
| İY X | 1 | 15 | 15 | 2 | 6 / 13 | %46.2 | %23.2 – %70.9 | %49.2 | %34.0 | 0.2325 |
| İY X | 3 | 15 | 45 | 7 | 20 / 38 | %52.6 | %37.3 – %67.5 | %47.5 | %34.0 | 0.2389 |
| İY X | 5 | 15 | 75 | 15 | 30 / 60 | %50.0 | %37.7 – %62.3 | %46.3 | %34.0 | 0.2425 |
| İY X | 10 | 14 | 140 | 21 | 52 / 119 | %43.7 | %35.1 – %52.7 | %44.4 | %33.9 | 0.2347 |
| İY 2 | 1 | 15 | 15 | 2 | 12 / 13 | %92.3 | %66.7 – %98.6 | %64.5 | %28.4 | 0.1352 |
| İY 2 | 3 | 15 | 45 | 5 | 27 / 40 | %67.5 | %52.0 – %79.9 | %56.5 | %28.4 | 0.1968 |
| İY 2 | 5 | 15 | 75 | 10 | 37 / 65 | %56.9 | %44.8 – %68.2 | %51.3 | %28.4 | 0.2069 |
| İY 2 | 10 | 14 | 140 | 16 | 60 / 124 | %48.4 | %39.8 – %57.1 | %45.1 | %28.4 | 0.2198 |
| İY 1.5 Üst | 1 | 15 | 15 | 1 | 7 / 14 | %50.0 | %26.8 – %73.2 | %55.5 | %34.8 | 0.2583 |
| İY 1.5 Üst | 3 | 15 | 45 | 3 | 19 / 42 | %45.2 | %31.2 – %60.1 | %51.6 | %34.8 | 0.2409 |
| İY 1.5 Üst | 5 | 14 | 70 | 6 | 28 / 64 | %43.8 | %32.3 – %55.9 | %50.4 | %35.0 | 0.2521 |
| İY 1.5 Üst | 10 | 13 | 130 | 14 | 46 / 116 | %39.7 | %31.2 – %48.8 | %48.3 | %34.6 | 0.2411 |
| İY KG Var | 1 | 15 | 15 | 2 | 2 / 13 | %15.4 | %4.3 – %42.2 | %29.7 | %16.9 | 0.1496 |
| İY KG Var | 3 | 15 | 45 | 7 | 9 / 38 | %23.7 | %13.0 – %39.2 | %28.2 | %16.9 | 0.1837 |
| İY KG Var | 5 | 14 | 70 | 9 | 13 / 61 | %21.3 | %12.9 – %33.1 | %27.7 | %17.0 | 0.1695 |
| İY KG Var | 10 | 13 | 130 | 15 | 25 / 115 | %21.7 | %15.2 – %30.1 | %26.4 | %16.8 | 0.1704 |
| İki Yarıda KG Var | 1 | 15 | 15 | 2 | 1 / 13 | %7.7 | %1.4 – %33.3 | %12.0 | %5.2 | 0.0690 |
| İki Yarıda KG Var | 3 | 15 | 45 | 7 | 5 / 38 | %13.2 | %5.8 – %27.3 | %11.0 | %5.2 | 0.1167 |
| İki Yarıda KG Var | 5 | 14 | 70 | 9 | 6 / 61 | %9.8 | %4.6 – %19.8 | %10.6 | %5.2 | 0.0900 |
| İki Yarıda KG Var | 10 | 13 | 130 | 14 | 9 / 116 | %7.8 | %4.1 – %14.1 | %9.5 | %5.2 | 0.0731 |
| 5.5 Üst | 1 | 15 | 15 | 1 | 4 / 14 | %28.6 | %11.7 – %54.6 | %23.7 | %8.6 | 0.2117 |
| 5.5 Üst | 3 | 15 | 45 | 4 | 8 / 41 | %19.5 | %10.2 – %34.0 | %19.7 | %8.6 | 0.1457 |
| 5.5 Üst | 5 | 14 | 70 | 6 | 12 / 64 | %18.8 | %11.1 – %30.0 | %18.3 | %8.6 | 0.1447 |
| 5.5 Üst | 10 | 13 | 130 | 13 | 21 / 117 | %17.9 | %12.0 – %25.9 | %16.0 | %8.7 | 0.1475 |
| İY 1 & İY 1.5 Üst | 1 | 7 | 7 | 1 | 3 / 6 | %50.0 | %18.8 – %81.2 | %32.5 | %13.3 | 0.2697 |
| İY 1 & İY 1.5 Üst | 3 | 7 | 21 | 3 | 4 / 18 | %22.2 | %9.0 – %45.2 | %26.9 | %13.3 | 0.1740 |
| İY 1 & İY 1.5 Üst | 5 | 6 | 30 | 5 | 5 / 25 | %20.0 | %8.9 – %39.1 | %26.0 | %13.5 | 0.1578 |
| İY 1 & İY 1.5 Üst | 10 | 5 | 50 | 11 | 7 / 39 | %17.9 | %9.0 – %32.7 | %23.7 | %12.2 | 0.1420 |
| İY X & İY 1.5 Üst | 1 | 7 | 7 | 0 | 0 / 7 | %0.0 | %0.0 – %35.4 | %14.1 | %7.1 | 0.0199 |
| İY X & İY 1.5 Üst | 3 | 7 | 21 | 5 | 1 / 16 | %6.2 | %1.1 – %28.3 | %13.2 | %7.1 | 0.0651 |
| İY X & İY 1.5 Üst | 5 | 6 | 30 | 7 | 1 / 23 | %4.3 | %0.8 – %21.0 | %13.1 | %7.3 | 0.0505 |
| İY X & İY 1.5 Üst | 10 | 5 | 50 | 11 | 3 / 39 | %7.7 | %2.7 – %20.3 | %12.6 | %6.7 | 0.0743 |
| İY 2 & İY 1.5 Üst | 1 | 7 | 7 | 1 | 2 / 6 | %33.3 | %9.7 – %70.0 | %25.3 | %13.3 | 0.2004 |
| İY 2 & İY 1.5 Üst | 3 | 7 | 21 | 4 | 5 / 17 | %29.4 | %13.3 – %53.1 | %19.6 | %13.3 | 0.1940 |
| İY 2 & İY 1.5 Üst | 5 | 6 | 30 | 4 | 7 / 26 | %26.9 | %13.7 – %46.1 | %17.8 | %13.5 | 0.1830 |
| İY 2 & İY 1.5 Üst | 10 | 5 | 50 | 13 | 10 / 37 | %27.0 | %15.4 – %43.0 | %14.4 | %13.3 | 0.1951 |
| İY/MS 1/1 | 1 | 15 | 15 | 0 | 10 / 15 | %66.7 | %41.7 – %84.8 | %63.7 | %27.7 | 0.1806 |
| İY/MS 1/1 | 3 | 15 | 45 | 3 | 28 / 42 | %66.7 | %51.6 – %79.0 | %59.6 | %27.7 | 0.2358 |
| İY/MS 1/1 | 5 | 15 | 75 | 4 | 42 / 71 | %59.2 | %47.5 – %69.8 | %54.0 | %27.7 | 0.2330 |
| İY/MS 1/1 | 10 | 14 | 140 | 8 | 66 / 132 | %50.0 | %41.6 – %58.4 | %48.3 | %27.7 | 0.2262 |
| İY/MS 1/0 | 1 | 15 | 15 | 2 | 2 / 13 | %15.4 | %4.3 – %42.2 | %6.3 | %6.2 | 0.1383 |
| İY/MS 1/0 | 3 | 15 | 45 | 9 | 3 / 36 | %8.3 | %2.9 – %21.8 | %6.2 | %6.2 | 0.0767 |
| İY/MS 1/0 | 5 | 15 | 75 | 10 | 6 / 65 | %9.2 | %4.3 – %18.7 | %6.1 | %6.2 | 0.0849 |
| İY/MS 1/0 | 10 | 14 | 140 | 20 | 10 / 120 | %8.3 | %4.6 – %14.7 | %6.0 | %6.2 | 0.0770 |
| İY/MS 1/2 | 1 | 15 | 15 | 4 | 2 / 11 | %18.2 | %5.1 – %47.7 | %4.7 | %3.7 | 0.1663 |
| İY/MS 1/2 | 3 | 15 | 45 | 8 | 2 / 37 | %5.4 | %1.5 – %17.7 | %4.3 | %3.7 | 0.0506 |
| İY/MS 1/2 | 5 | 15 | 75 | 11 | 3 / 64 | %4.7 | %1.6 – %12.9 | %4.1 | %3.7 | 0.0442 |
| İY/MS 1/2 | 10 | 14 | 140 | 17 | 4 / 123 | %3.3 | %1.3 – %8.1 | %3.8 | %3.7 | 0.0312 |
| İY/MS 0/1 | 1 | 15 | 15 | 2 | 3 / 13 | %23.1 | %8.2 – %50.3 | %20.9 | %12.2 | 0.1775 |
| İY/MS 0/1 | 3 | 15 | 45 | 5 | 11 / 40 | %27.5 | %16.1 – %42.8 | %20.3 | %12.2 | 0.2047 |
| İY/MS 0/1 | 5 | 15 | 75 | 6 | 14 / 69 | %20.3 | %12.5 – %31.2 | %19.5 | %12.2 | 0.1601 |
| İY/MS 0/1 | 10 | 14 | 140 | 12 | 25 / 128 | %19.5 | %13.6 – %27.2 | %18.9 | %12.3 | 0.1564 |
| İY/MS 0/0 | 1 | 15 | 15 | 1 | 3 / 14 | %21.4 | %7.6 – %47.6 | %22.3 | %12.3 | 0.1605 |
| İY/MS 0/0 | 3 | 15 | 45 | 6 | 10 / 39 | %25.6 | %14.6 – %41.1 | %20.7 | %12.3 | 0.1895 |
| İY/MS 0/0 | 5 | 15 | 75 | 13 | 14 / 62 | %22.6 | %14.0 – %34.4 | %19.6 | %12.3 | 0.1721 |
| İY/MS 0/0 | 10 | 14 | 140 | 20 | 20 / 120 | %16.7 | %11.1 – %24.3 | %18.0 | %12.3 | 0.1341 |
| İY/MS 0/2 | 1 | 15 | 15 | 1 | 2 / 14 | %14.3 | %4.0 – %39.9 | %21.8 | %9.5 | 0.1293 |
| İY/MS 0/2 | 3 | 15 | 45 | 5 | 9 / 40 | %22.5 | %12.3 – %37.5 | %20.5 | %9.5 | 0.1776 |
| İY/MS 0/2 | 5 | 15 | 75 | 9 | 14 / 66 | %21.2 | %13.1 – %32.5 | %19.5 | %9.5 | 0.1700 |
| İY/MS 0/2 | 10 | 14 | 140 | 19 | 19 / 121 | %15.7 | %10.3 – %23.2 | %18.1 | %9.4 | 0.1305 |
| İY/MS 2/1 | 1 | 15 | 15 | 0 | 0 / 15 | %0.0 | %0.0 – %20.4 | %4.5 | %2.8 | 0.0020 |
| İY/MS 2/1 | 3 | 15 | 45 | 3 | 1 / 42 | %2.4 | %0.4 – %12.3 | %4.3 | %2.8 | 0.0239 |
| İY/MS 2/1 | 5 | 15 | 75 | 6 | 3 / 69 | %4.3 | %1.5 – %12.0 | %4.2 | %2.8 | 0.0417 |
| İY/MS 2/1 | 10 | 14 | 140 | 12 | 4 / 128 | %3.1 | %1.2 – %7.8 | %4.0 | %2.8 | 0.0304 |
| İY/MS 2/0 | 1 | 15 | 15 | 2 | 1 / 13 | %7.7 | %1.4 – %33.3 | %6.1 | %6.0 | 0.0709 |
| İY/MS 2/0 | 3 | 15 | 45 | 8 | 3 / 37 | %8.1 | %2.8 – %21.3 | %6.0 | %6.0 | 0.0747 |
| İY/MS 2/0 | 5 | 15 | 75 | 10 | 6 / 65 | %9.2 | %4.3 – %18.7 | %5.9 | %6.0 | 0.0846 |
| İY/MS 2/0 | 10 | 14 | 140 | 20 | 8 / 120 | %6.7 | %3.4 – %12.6 | %5.8 | %6.0 | 0.0621 |
| İY/MS 2/2 | 1 | 15 | 15 | 2 | 11 / 13 | %84.6 | %57.8 – %95.7 | %61.3 | %19.6 | 0.1609 |
| İY/MS 2/2 | 3 | 15 | 45 | 5 | 24 / 40 | %60.0 | %44.6 – %73.7 | %52.5 | %19.6 | 0.2088 |
| İY/MS 2/2 | 5 | 15 | 75 | 10 | 31 / 65 | %47.7 | %36.0 – %59.6 | %46.4 | %19.6 | 0.1994 |
| İY/MS 2/2 | 10 | 14 | 140 | 17 | 48 / 123 | %39.0 | %30.9 – %47.9 | %39.3 | %19.5 | 0.2036 |

### 2026-12-26 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %72.7 | Tuttu |
| 2 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %65.0 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %60.5 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %51.7 | Tuttu |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %46.4 | Eksik |
| 6 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %37.3 | Tutmadı |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %33.9 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %29.5 | Eksik |
| 9 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %27.0 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %25.5 | Tutmadı |

</details>

<details><summary>MS X • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %34.3 | Tuttu |
| 2 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %33.4 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %28.2 | Eksik |
| 4 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %27.8 | Eksik |
| 5 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %26.1 | Tutmadı |
| 6 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %25.4 | Eksik |
| 7 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %25.1 | Eksik |
| 8 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %23.0 | Eksik |
| 9 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %22.9 | Tutmadı |
| 10 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %20.9 | Eksik |

</details>

<details><summary>MS 2 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %74.2 | Eksik |
| 2 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %66.7 | Eksik |
| 3 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %65.5 | Eksik |
| 4 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %64.2 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %51.7 | Tuttu |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %47.8 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %38.3 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %37.2 | Eksik |
| 9 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %28.4 | Tutmadı |
| 10 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %28.1 | Eksik |

</details>

<details><summary>2.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %68.1 | Eksik |
| 2 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %66.2 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %65.5 | Tuttu |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %62.5 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %62.0 | Eksik |
| 6 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %57.8 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %54.5 | Tuttu |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %53.1 | Eksik |
| 9 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %41.8 | Eksik |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %33.8 | Eksik |

</details>

<details><summary>KG Var • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %64.6 | Tutmadı |
| 2 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %63.6 | Eksik |
| 3 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %63.6 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %61.2 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %58.2 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %56.8 | Tutmadı |
| 7 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %53.8 | Eksik |
| 8 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %53.7 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %44.5 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %41.7 | Tutmadı |

</details>

<details><summary>2.5 Üst &amp; KG Var • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %55.0 | Tutmadı |
| 2 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %52.9 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %52.8 | Eksik |
| 4 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %52.6 | Eksik |
| 5 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %46.4 | Eksik |
| 6 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %45.3 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %44.7 | Tutmadı |
| 8 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %43.8 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %28.7 | Eksik |
| 10 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %28.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %33.3 | Tuttu |
| 2 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %32.8 | Eksik |
| 3 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %20.8 | Eksik |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %18.5 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %17.9 | Tutmadı |
| 6 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %15.2 | Tutmadı |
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
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %9.6 | Tutmadı |
| 4 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %8.4 | Eksik |
| 5 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %7.9 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %7.8 | Tutmadı |
| 7 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %6.0 | Eksik |
| 8 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %5.3 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %4.7 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %4.0 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %54.6 | Eksik |
| 2 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %49.8 | Eksik |
| 3 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %43.0 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %38.0 | Tuttu |
| 5 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %34.5 | Eksik |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %34.1 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %23.9 | Eksik |
| 8 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %19.3 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %16.5 | Eksik |
| 10 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %13.4 | Tutmadı |

</details>

<details><summary>İY 1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %54.0 | Tutmadı |
| 2 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %47.8 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %41.3 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %39.7 | Tuttu |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %37.4 | Eksik |
| 6 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %28.7 | Eksik |
| 7 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %27.6 | Tutmadı |
| 8 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %25.5 | Eksik |
| 9 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %24.5 | Tutmadı |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %23.7 | Eksik |

</details>

<details><summary>İY X • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %50.9 | Tuttu |
| 2 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %49.5 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %47.1 | Eksik |
| 4 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %43.4 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %41.0 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %39.5 | Tutmadı |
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
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %39.6 | Tuttu |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %37.2 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %30.3 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %26.9 | Eksik |
| 9 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %25.4 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %21.5 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %46.1 | Eksik |
| 2 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %44.8 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %44.1 | Tuttu |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %42.0 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %42.0 | Eksik |
| 6 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %38.5 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %36.7 | Tuttu |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %35.5 | Eksik |
| 9 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %27.6 | Eksik |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %23.0 | Eksik |

</details>

<details><summary>İY KG Var • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %26.7 | Tutmadı |
| 2 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %25.7 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %25.7 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %25.4 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %21.8 | Eksik |
| 6 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %21.8 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %21.5 | Tutmadı |
| 8 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %20.5 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %14.0 | Eksik |
| 10 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %12.8 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %9.8 | Tutmadı |
| 2 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %9.0 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %9.0 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %8.7 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %6.5 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %6.3 | Tutmadı |
| 7 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %6.1 | Eksik |
| 8 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %5.6 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %2.7 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %2.2 | Tutmadı |

</details>

<details><summary>5.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %13.2 | Eksik |
| 2 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %11.9 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %11.8 | Tutmadı |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %10.2 | Eksik |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %10.0 | Eksik |
| 6 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %7.7 | Eksik |
| 7 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %6.7 | Tuttu |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %6.1 | Eksik |
| 9 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %2.9 | Eksik |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %1.7 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %17.5 | Eksik |
| 2 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %17.2 | Tuttu |
| 3 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %10.8 | Eksik |
| 4 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %10.5 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %10.3 | Tutmadı |
| 6 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %7.1 | Tutmadı |
| 7 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %6.8 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %6.0 | Eksik |
| 9 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %5.2 | Eksik |
| 10 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %4.3 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %14.0 | Tutmadı |
| 2 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %13.9 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %13.9 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %12.9 | Eksik |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %12.7 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %12.3 | Tutmadı |
| 7 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %11.4 | Eksik |
| 8 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %11.0 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %9.4 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %8.8 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 11 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %29.5 | Eksik |
| 2 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %26.4 | Eksik |
| 3 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %22.0 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %19.8 | Tuttu |
| 5 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %17.7 | Eksik |
| 6 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %17.3 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %12.0 | Eksik |
| 8 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %10.6 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %7.6 | Eksik |
| 10 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %7.2 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %49.1 | Tutmadı |
| 2 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %42.0 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %36.6 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %32.0 | Tuttu |
| 5 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %28.6 | Eksik |
| 6 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %20.6 | Tutmadı |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %19.6 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %16.0 | Eksik |
| 9 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %15.5 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %14.5 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %6.2 | Eksik |
| 2 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %6.2 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %6.2 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %5.8 | Tutmadı |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %5.7 | Tutmadı |
| 6 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %5.7 | Eksik |
| 7 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %5.5 | Tutmadı |
| 8 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %4.8 | Eksik |
| 9 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %4.6 | Eksik |
| 10 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %4.4 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %4.6 | Eksik |
| 2 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %4.2 | Tutmadı |
| 3 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %4.2 | Eksik |
| 4 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %3.9 | Eksik |
| 5 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %3.9 | Eksik |
| 6 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %2.9 | Eksik |
| 7 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %2.8 | Eksik |
| 8 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %2.6 | Eksik |
| 9 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %2.0 | Eksik |
| 10 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %1.9 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %21.7 | Eksik |
| 2 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %19.5 | Tuttu |
| 3 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %19.2 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %16.4 | Tutmadı |
| 5 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %14.9 | Tutmadı |
| 6 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %14.3 | Eksik |
| 7 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %11.9 | Eksik |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %11.8 | Eksik |
| 9 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %9.1 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %8.5 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %23.6 | Tuttu |
| 2 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %22.3 | Eksik |
| 3 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %20.1 | Eksik |
| 4 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %15.7 | Eksik |
| 5 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %15.5 | Eksik |
| 6 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %14.7 | Tutmadı |
| 7 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %13.2 | Eksik |
| 8 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %13.0 | Eksik |
| 9 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %11.9 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %11.6 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261800-moghreb-athletic-tetouan-far-rabat | 26.12 12.14 | 21.00 | %23.4 | Eksik |
| 2 | 202612261745-kilmarnock-rangers | 26.12 12.14 | 20.45 | %20.2 | Eksik |
| 3 | 202612261945-standard-liege-union-saint-gilloise | 26.12 12.14 | 22.45 | %19.9 | Eksik |
| 4 | 202612261730-hull-liverpool | 26.12 12.14 | 20.30 | %18.4 | Eksik |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %15.8 | Tutmadı |
| 6 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %15.3 | Eksik |
| 7 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %15.1 | Eksik |
| 8 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %13.5 | Eksik |
| 9 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %12.4 | Tutmadı |
| 10 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %9.8 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %4.1 | Tutmadı |
| 2 | 202612261800-beitar-jerusalem-fc-ashdod | 26.12 14.14 | 21.00 | %3.8 | Eksik |
| 3 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %3.6 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %3.4 | Tutmadı |
| 5 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %2.6 | Eksik |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %2.5 | Eksik |
| 7 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %2.4 | Tutmadı |
| 8 | 202612261700-cr-belouizdad-olympique-akbou | 26.12 14.14 | 20.00 | %2.2 | Eksik |
| 9 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %1.8 | Tutmadı |
| 10 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %1.6 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %6.0 | Eksik |
| 2 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %6.0 | Eksik |
| 3 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %6.0 | Eksik |
| 4 | 202612261615-us-avellino-1912-ss-juve-stabia | 26.12 12.14 | 19.15 | %5.6 | Tutmadı |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %5.5 | Tutmadı |
| 6 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %5.4 | Eksik |
| 7 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %5.2 | Tutmadı |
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
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %31.6 | Tuttu |
| 6 | 202612262000-newcastle-man-city | 26.12 12.14 | 23.00 | %28.8 | Eksik |
| 7 | 202612261945-raal-la-louviere-waasland-beveren | 26.12 12.14 | 22.45 | %21.8 | Eksik |
| 8 | 202612262000-codm-de-meknes-maghreb-de-fes | 26.12 12.14 | 23.00 | %19.9 | Eksik |
| 9 | 202612261715-oh-leuven-westerlo | 26.12 12.14 | 20.15 | %15.7 | Eksik |
| 10 | 202612261600-union-touarga-sports-rca-zemamra | 26.12 12.14 | 19.00 | %14.5 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 3 | 2/3 · 2/3 | 0.2303 · 0.2309 |
| 12 | 2.5 Üst | 3 | 9 | 4/9 · 4/9 | 0.2747 · 0.2779 |
| 12 | 2.5 Üst | 5 | 5 | 3/5 · 4/5 | 0.2532 · 0.1798 |
| 12 | 2.5 Üst | 10 | 10 | 6/9 · 7/10 | 0.2246 · 0.2140 |
| 12 | 2.5 Üst & KG Var | 1 | 3 | 0/3 · 0/3 | 0.2703 · 0.2721 |
| 12 | 2.5 Üst & KG Var | 3 | 9 | 4/9 · 4/9 | 0.2444 · 0.2442 |
| 12 | 2.5 Üst & KG Var | 5 | 5 | 2/4 · 2/4 | 0.2609 · 0.2525 |
| 12 | 2.5 Üst & KG Var | 10 | 10 | 5/9 · 5/9 | 0.2567 · 0.2497 |
| 12 | KG Var | 1 | 3 | 0/3 · 0/3 | 0.3838 · 0.3963 |
| 12 | KG Var | 3 | 9 | 2/8 · 3/8 | 0.3272 · 0.2937 |
| 12 | KG Var | 5 | 5 | 1/4 · 1/4 | 0.3555 · 0.3537 |
| 12 | KG Var | 10 | 10 | 5/9 · 5/9 | 0.2661 · 0.2641 |
| 18 | 2.5 Üst | 1 | 4 | 1/3 · 1/3 | 0.3208 · 0.3238 |
| 18 | 2.5 Üst | 3 | 9 | 2/6 · 2/6 | 0.2960 · 0.2992 |
| 18 | 2.5 Üst | 5 | 5 | 0/0 · 0/0 | — · — |
| 18 | 2.5 Üst & KG Var | 1 | 4 | 0/3 · 0/3 | 0.2361 · 0.2419 |
| 18 | 2.5 Üst & KG Var | 3 | 9 | 2/6 · 2/6 | 0.2421 · 0.2440 |
| 18 | 2.5 Üst & KG Var | 5 | 5 | 0/0 · 0/0 | — · — |
| 18 | KG Var | 1 | 4 | 1/3 · 1/3 | 0.2823 · 0.2886 |
| 18 | KG Var | 3 | 9 | 2/6 · 2/6 | 0.2899 · 0.2933 |
| 18 | KG Var | 5 | 5 | 0/1 · 0/1 | 0.3230 · 0.3290 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 2 | 0 | 0 | 2 |
| 12 | Gol uzmanı v1 (gölge) | 2 | 0 | 0 | 2 |
| 18 | Kapanış | 0 | 0 | 0 | 0 |
| 18 | Gol uzmanı v1 (gölge) | 0 | 0 | 0 | 0 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 1 | 0 | 3/5 | 5 | 3/5 |
| 12 | 2.5 Üst & KG Var | 48.43% | 1 | 0 | 2/4 | 5 | 2/4 |
| 12 | KG Var | 59.40% | 1 | 0 | 1/4 | 5 | 1/4 |
| 18 | 2.5 Üst | 61.68% | 1 | 0 | 0/0 | 4 | 0/0 |
| 18 | 2.5 Üst & KG Var | 48.43% | 1 | 0 | 0/0 | 3 | 0/0 |
| 18 | KG Var | 59.40% | 1 | 0 | 0/1 | 3 | 0/0 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
| 12 | İlk 3 | 3/3 | 9 | 0 | 4 / 4 | 0 / 0 |
| 12 | İlk 5 | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
| 18 | Eleme | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
| 18 | İlk 3 | 2/3 | 6 | 0 | 2 / 2 | 0 / 0 |
| 18 | İlk 5 | 0/1 | 0 | 0 | 0 / 0 | 0 / 0 |
