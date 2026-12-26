# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-26

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 14 | 14 | 3 | 8 / 11 | %72.7 | %43.4 – %90.3 | %88.8 | %42.2 | 0.2136 |
| MS 1 | 3 | 14 | 42 | 3 | 34 / 39 | %87.2 | %73.3 – %94.4 | %84.4 | %42.2 | 0.1142 |
| MS 1 | 5 | 14 | 70 | 4 | 54 / 66 | %81.8 | %70.9 – %89.3 | %80.4 | %42.2 | 0.1443 |
| MS 1 | 10 | 14 | 140 | 13 | 91 / 127 | %71.7 | %63.3 – %78.8 | %73.5 | %42.2 | 0.1696 |
| MS X | 1 | 14 | 14 | 3 | 6 / 11 | %54.5 | %28.0 – %78.7 | %34.7 | %24.6 | 0.2849 |
| MS X | 3 | 14 | 42 | 4 | 16 / 38 | %42.1 | %27.9 – %57.8 | %33.3 | %24.6 | 0.2511 |
| MS X | 5 | 14 | 70 | 7 | 21 / 63 | %33.3 | %22.9 – %45.6 | %32.7 | %24.6 | 0.2198 |
| MS X | 10 | 14 | 140 | 15 | 41 / 125 | %32.8 | %25.2 – %41.4 | %31.0 | %24.6 | 0.2185 |
| MS 2 | 1 | 14 | 14 | 2 | 12 / 12 | %100.0 | %75.7 – %100.0 | %87.6 | %33.2 | 0.0210 |
| MS 2 | 3 | 14 | 42 | 5 | 32 / 37 | %86.5 | %72.0 – %94.1 | %80.7 | %33.2 | 0.1140 |
| MS 2 | 5 | 14 | 70 | 6 | 49 / 64 | %76.6 | %64.9 – %85.3 | %74.8 | %33.2 | 0.1563 |
| MS 2 | 10 | 14 | 140 | 13 | 79 / 127 | %62.2 | %53.5 – %70.2 | %65.5 | %33.2 | 0.1970 |
| 2.5 Üst | 1 | 14 | 14 | 0 | 10 / 14 | %71.4 | %45.4 – %88.3 | %78.0 | %54.7 | 0.2073 |
| 2.5 Üst | 3 | 14 | 42 | 0 | 30 / 42 | %71.4 | %56.4 – %82.8 | %74.2 | %54.7 | 0.2082 |
| 2.5 Üst | 5 | 14 | 70 | 0 | 48 / 70 | %68.6 | %57.0 – %78.2 | %71.6 | %54.7 | 0.2130 |
| 2.5 Üst | 10 | 13 | 130 | 9 | 80 / 121 | %66.1 | %57.3 – %73.9 | %69.1 | %54.8 | 0.2176 |
| KG Var | 1 | 14 | 14 | 0 | 9 / 14 | %64.3 | %38.8 – %83.7 | %66.5 | %55.6 | 0.2477 |
| KG Var | 3 | 14 | 42 | 3 | 24 / 39 | %61.5 | %45.9 – %75.1 | %65.1 | %55.6 | 0.2430 |
| KG Var | 5 | 14 | 70 | 4 | 40 / 66 | %60.6 | %48.5 – %71.5 | %64.1 | %55.6 | 0.2430 |
| KG Var | 10 | 13 | 130 | 14 | 68 / 116 | %58.6 | %49.5 – %67.2 | %62.6 | %55.7 | 0.2437 |
| 2.5 Üst & KG Var | 1 | 14 | 14 | 0 | 10 / 14 | %71.4 | %45.4 – %88.3 | %57.5 | %43.4 | 0.2480 |
| 2.5 Üst & KG Var | 3 | 14 | 42 | 3 | 24 / 39 | %61.5 | %45.9 – %75.1 | %56.1 | %43.4 | 0.2563 |
| 2.5 Üst & KG Var | 5 | 14 | 70 | 5 | 37 / 65 | %56.9 | %44.8 – %68.2 | %54.6 | %43.4 | 0.2426 |
| 2.5 Üst & KG Var | 10 | 13 | 130 | 11 | 62 / 119 | %52.1 | %43.2 – %60.9 | %52.8 | %43.4 | 0.2536 |
| MS 1 & 2.5 Üst | 1 | 14 | 14 | 0 | 9 / 14 | %64.3 | %38.8 – %83.7 | %68.5 | %26.4 | 0.2322 |
| MS 1 & 2.5 Üst | 3 | 14 | 42 | 1 | 22 / 41 | %53.7 | %38.7 – %67.9 | %60.5 | %26.4 | 0.2402 |
| MS 1 & 2.5 Üst | 5 | 14 | 70 | 2 | 33 / 68 | %48.5 | %37.1 – %60.2 | %55.6 | %26.4 | 0.2278 |
| MS 1 & 2.5 Üst | 10 | 13 | 130 | 6 | 54 / 124 | %43.5 | %35.1 – %52.3 | %50.2 | %26.6 | 0.2226 |
| MS X & 2.5 Üst | 1 | 14 | 14 | 0 | 2 / 14 | %14.3 | %4.0 – %39.9 | %10.2 | %8.1 | 0.1242 |
| MS X & 2.5 Üst | 3 | 14 | 42 | 2 | 2 / 40 | %5.0 | %1.4 – %16.5 | %9.7 | %8.1 | 0.0494 |
| MS X & 2.5 Üst | 5 | 14 | 70 | 3 | 7 / 67 | %10.4 | %5.2 – %20.0 | %9.4 | %8.1 | 0.0920 |
| MS X & 2.5 Üst | 10 | 13 | 130 | 11 | 12 / 119 | %10.1 | %5.9 – %16.8 | %8.9 | %8.0 | 0.0909 |
| MS 2 & 2.5 Üst | 1 | 14 | 14 | 0 | 11 / 14 | %78.6 | %52.4 – %92.4 | %60.6 | %20.3 | 0.1809 |
| MS 2 & 2.5 Üst | 3 | 14 | 42 | 1 | 25 / 41 | %61.0 | %45.7 – %74.3 | %52.8 | %20.3 | 0.2344 |
| MS 2 & 2.5 Üst | 5 | 14 | 70 | 1 | 36 / 69 | %52.2 | %40.6 – %63.5 | %47.9 | %20.3 | 0.2272 |
| MS 2 & 2.5 Üst | 10 | 13 | 130 | 7 | 50 / 123 | %40.7 | %32.4 – %49.5 | %42.3 | %20.3 | 0.2136 |
| İY 1 | 1 | 14 | 14 | 3 | 7 / 11 | %63.6 | %35.4 – %84.8 | %70.3 | %34.1 | 0.2336 |
| İY 1 | 3 | 14 | 42 | 3 | 28 / 39 | %71.8 | %56.2 – %83.5 | %64.9 | %34.1 | 0.2223 |
| İY 1 | 5 | 14 | 70 | 5 | 46 / 65 | %70.8 | %58.8 – %80.4 | %61.3 | %34.1 | 0.2203 |
| İY 1 | 10 | 14 | 140 | 14 | 73 / 126 | %57.9 | %49.2 – %66.2 | %55.7 | %34.1 | 0.2238 |
| İY X | 1 | 14 | 14 | 0 | 10 / 14 | %71.4 | %45.4 – %88.3 | %50.3 | %37.4 | 0.2325 |
| İY X | 3 | 14 | 42 | 5 | 24 / 37 | %64.9 | %48.8 – %78.2 | %49.0 | %37.4 | 0.2447 |
| İY X | 5 | 14 | 70 | 10 | 35 / 60 | %58.3 | %45.7 – %69.9 | %48.1 | %37.4 | 0.2416 |
| İY X | 10 | 14 | 140 | 21 | 60 / 119 | %50.4 | %41.6 – %59.2 | %46.5 | %37.4 | 0.2434 |
| İY 2 | 1 | 14 | 14 | 2 | 8 / 12 | %66.7 | %39.1 – %86.2 | %68.1 | %28.5 | 0.2010 |
| İY 2 | 3 | 14 | 42 | 5 | 24 / 37 | %64.9 | %48.8 – %78.2 | %60.7 | %28.5 | 0.2118 |
| İY 2 | 5 | 14 | 70 | 6 | 37 / 64 | %57.8 | %45.6 – %69.1 | %55.4 | %28.5 | 0.2193 |
| İY 2 | 10 | 14 | 140 | 15 | 64 / 125 | %51.2 | %42.5 – %59.8 | %48.4 | %28.5 | 0.2264 |
| İY 1.5 Üst | 1 | 14 | 14 | 0 | 8 / 14 | %57.1 | %32.6 – %78.6 | %55.5 | %37.5 | 0.2693 |
| İY 1.5 Üst | 3 | 14 | 42 | 1 | 21 / 41 | %51.2 | %36.5 – %65.7 | %51.9 | %37.5 | 0.2534 |
| İY 1.5 Üst | 5 | 14 | 70 | 2 | 31 / 68 | %45.6 | %34.3 – %57.3 | %49.5 | %37.5 | 0.2509 |
| İY 1.5 Üst | 10 | 13 | 130 | 11 | 53 / 119 | %44.5 | %35.9 – %53.5 | %47.5 | %37.5 | 0.2514 |
| İY KG Var | 1 | 14 | 14 | 2 | 3 / 12 | %25.0 | %8.9 – %53.2 | %28.2 | %21.4 | 0.2053 |
| İY KG Var | 3 | 14 | 42 | 6 | 10 / 36 | %27.8 | %15.8 – %44.0 | %27.4 | %21.4 | 0.2160 |
| İY KG Var | 5 | 14 | 70 | 8 | 17 / 62 | %27.4 | %17.9 – %39.6 | %26.6 | %21.4 | 0.2040 |
| İY KG Var | 10 | 13 | 130 | 16 | 29 / 114 | %25.4 | %18.3 – %34.1 | %25.7 | %21.4 | 0.1941 |
| İki Yarıda KG Var | 1 | 14 | 14 | 2 | 1 / 12 | %8.3 | %1.5 – %35.4 | %11.0 | %5.6 | 0.0827 |
| İki Yarıda KG Var | 3 | 14 | 42 | 6 | 3 / 36 | %8.3 | %2.9 – %21.8 | %10.3 | %5.6 | 0.0800 |
| İki Yarıda KG Var | 5 | 14 | 70 | 8 | 6 / 62 | %9.7 | %4.5 – %19.5 | %9.8 | %5.6 | 0.0885 |
| İki Yarıda KG Var | 10 | 13 | 130 | 16 | 8 / 114 | %7.0 | %3.6 – %13.2 | %9.1 | %5.5 | 0.0664 |
| 5.5 Üst | 1 | 14 | 14 | 0 | 2 / 14 | %14.3 | %4.0 – %39.9 | %23.2 | %7.9 | 0.1332 |
| 5.5 Üst | 3 | 14 | 42 | 0 | 10 / 42 | %23.8 | %13.5 – %38.5 | %19.7 | %7.9 | 0.1818 |
| 5.5 Üst | 5 | 14 | 70 | 0 | 11 / 70 | %15.7 | %9.0 – %26.0 | %17.6 | %7.9 | 0.1277 |
| 5.5 Üst | 10 | 13 | 130 | 8 | 19 / 122 | %15.6 | %10.2 – %23.0 | %15.5 | %8.0 | 0.1272 |
| İY 1 & İY 1.5 Üst | 1 | 7 | 7 | 0 | 3 / 7 | %42.9 | %15.8 – %75.0 | %38.0 | %14.1 | 0.2292 |
| İY 1 & İY 1.5 Üst | 3 | 7 | 21 | 1 | 6 / 20 | %30.0 | %14.5 – %51.9 | %31.6 | %14.1 | 0.1859 |
| İY 1 & İY 1.5 Üst | 5 | 7 | 35 | 1 | 6 / 34 | %17.6 | %8.3 – %33.5 | %27.5 | %14.1 | 0.1324 |
| İY 1 & İY 1.5 Üst | 10 | 6 | 60 | 6 | 10 / 54 | %18.5 | %10.4 – %30.8 | %24.9 | %14.0 | 0.1448 |
| İY X & İY 1.5 Üst | 1 | 7 | 7 | 0 | 1 / 7 | %14.3 | %2.6 – %51.3 | %14.0 | %10.3 | 0.1244 |
| İY X & İY 1.5 Üst | 3 | 7 | 21 | 2 | 2 / 19 | %10.5 | %2.9 – %31.4 | %13.6 | %10.3 | 0.0959 |
| İY X & İY 1.5 Üst | 5 | 7 | 35 | 3 | 4 / 32 | %12.5 | %5.0 – %28.1 | %13.3 | %10.3 | 0.1104 |
| İY X & İY 1.5 Üst | 10 | 6 | 60 | 9 | 5 / 51 | %9.8 | %4.3 – %21.0 | %13.1 | %10.1 | 0.0909 |
| İY 2 & İY 1.5 Üst | 1 | 7 | 7 | 0 | 3 / 7 | %42.9 | %15.8 – %75.0 | %30.3 | %11.0 | 0.2729 |
| İY 2 & İY 1.5 Üst | 3 | 7 | 21 | 0 | 6 / 21 | %28.6 | %13.8 – %50.0 | %24.6 | %11.0 | 0.1901 |
| İY 2 & İY 1.5 Üst | 5 | 7 | 35 | 1 | 9 / 34 | %26.5 | %14.6 – %43.1 | %21.8 | %11.0 | 0.1764 |
| İY 2 & İY 1.5 Üst | 10 | 6 | 60 | 6 | 14 / 54 | %25.9 | %16.1 – %38.9 | %19.7 | %11.2 | 0.1868 |
| İY/MS 1/1 | 1 | 14 | 14 | 3 | 7 / 11 | %63.6 | %35.4 – %84.8 | %68.1 | %24.8 | 0.2310 |
| İY/MS 1/1 | 3 | 14 | 42 | 3 | 27 / 39 | %69.2 | %53.6 – %81.4 | %62.0 | %24.8 | 0.2315 |
| İY/MS 1/1 | 5 | 14 | 70 | 4 | 42 / 66 | %63.6 | %51.6 – %74.2 | %57.6 | %24.8 | 0.2350 |
| İY/MS 1/1 | 10 | 14 | 140 | 14 | 64 / 126 | %50.8 | %42.2 – %59.4 | %51.1 | %24.8 | 0.2245 |
| İY/MS 1/0 | 1 | 14 | 14 | 2 | 2 / 12 | %16.7 | %4.7 – %44.8 | %6.3 | %6.1 | 0.1493 |
| İY/MS 1/0 | 3 | 14 | 42 | 5 | 2 / 37 | %5.4 | %1.5 – %17.7 | %6.3 | %6.1 | 0.0510 |
| İY/MS 1/0 | 5 | 14 | 70 | 7 | 2 / 63 | %3.2 | %0.9 – %10.9 | %6.2 | %6.1 | 0.0315 |
| İY/MS 1/0 | 10 | 14 | 140 | 17 | 7 / 123 | %5.7 | %2.8 – %11.3 | %6.1 | %6.1 | 0.0536 |
| İY/MS 1/2 | 1 | 14 | 14 | 2 | 3 / 12 | %25.0 | %8.9 – %53.2 | %4.6 | %3.2 | 0.2302 |
| İY/MS 1/2 | 3 | 14 | 42 | 7 | 3 / 35 | %8.6 | %3.0 – %22.4 | %4.4 | %3.2 | 0.0801 |
| İY/MS 1/2 | 5 | 14 | 70 | 9 | 5 / 61 | %8.2 | %3.6 – %17.8 | %4.2 | %3.2 | 0.0767 |
| İY/MS 1/2 | 10 | 14 | 140 | 16 | 5 / 124 | %4.0 | %1.7 – %9.1 | %3.9 | %3.2 | 0.0384 |
| İY/MS 0/1 | 1 | 14 | 14 | 2 | 0 / 12 | %0.0 | %0.0 – %24.3 | %21.8 | %14.8 | 0.0477 |
| İY/MS 0/1 | 3 | 14 | 42 | 3 | 6 / 39 | %15.4 | %7.2 – %29.7 | %21.0 | %14.8 | 0.1343 |
| İY/MS 0/1 | 5 | 14 | 70 | 7 | 13 / 63 | %20.6 | %12.5 – %32.2 | %20.5 | %14.8 | 0.1654 |
| İY/MS 0/1 | 10 | 14 | 140 | 14 | 22 / 126 | %17.5 | %11.8 – %25.0 | %19.5 | %14.8 | 0.1445 |
| İY/MS 0/0 | 1 | 14 | 14 | 0 | 5 / 14 | %35.7 | %16.3 – %61.2 | %23.3 | %12.7 | 0.2382 |
| İY/MS 0/0 | 3 | 14 | 42 | 6 | 10 / 36 | %27.8 | %15.8 – %44.0 | %22.2 | %12.7 | 0.2001 |
| İY/MS 0/0 | 5 | 14 | 70 | 10 | 13 / 60 | %21.7 | %13.1 – %33.6 | %21.5 | %12.7 | 0.1666 |
| İY/MS 0/0 | 10 | 14 | 140 | 20 | 25 / 120 | %20.8 | %14.5 – %28.9 | %19.9 | %12.7 | 0.1628 |
| İY/MS 0/2 | 1 | 14 | 14 | 1 | 1 / 13 | %7.7 | %1.4 – %33.3 | %22.5 | %9.8 | 0.0929 |
| İY/MS 0/2 | 3 | 14 | 42 | 6 | 8 / 36 | %22.2 | %11.7 – %38.1 | %21.5 | %9.8 | 0.1743 |
| İY/MS 0/2 | 5 | 14 | 70 | 7 | 13 / 63 | %20.6 | %12.5 – %32.2 | %20.7 | %9.8 | 0.1653 |
| İY/MS 0/2 | 10 | 14 | 140 | 16 | 26 / 124 | %21.0 | %14.7 – %29.0 | %19.5 | %9.8 | 0.1665 |
| İY/MS 2/1 | 1 | 14 | 14 | 2 | 0 / 12 | %0.0 | %0.0 – %24.3 | %4.5 | %2.6 | 0.0020 |
| İY/MS 2/1 | 3 | 14 | 42 | 8 | 0 / 34 | %0.0 | %0.0 – %10.2 | %4.4 | %2.6 | 0.0019 |
| İY/MS 2/1 | 5 | 14 | 70 | 10 | 0 / 60 | %0.0 | %0.0 – %6.0 | %4.2 | %2.6 | 0.0018 |
| İY/MS 2/1 | 10 | 14 | 140 | 17 | 5 / 123 | %4.1 | %1.7 – %9.2 | %4.0 | %2.6 | 0.0391 |
| İY/MS 2/0 | 1 | 14 | 14 | 2 | 0 / 12 | %0.0 | %0.0 – %24.3 | %6.1 | %6.0 | 0.0037 |
| İY/MS 2/0 | 3 | 14 | 42 | 5 | 3 / 37 | %8.1 | %2.8 – %21.3 | %6.0 | %6.0 | 0.0748 |
| İY/MS 2/0 | 5 | 14 | 70 | 6 | 3 / 64 | %4.7 | %1.6 – %12.9 | %6.0 | %6.0 | 0.0447 |
| İY/MS 2/0 | 10 | 14 | 140 | 17 | 7 / 123 | %5.7 | %2.8 – %11.3 | %5.9 | %6.0 | 0.0536 |
| İY/MS 2/2 | 1 | 14 | 14 | 2 | 8 / 12 | %66.7 | %39.1 – %86.2 | %65.8 | %20.0 | 0.1977 |
| İY/MS 2/2 | 3 | 14 | 42 | 5 | 21 / 37 | %56.8 | %40.9 – %71.3 | %57.4 | %20.0 | 0.2182 |
| İY/MS 2/2 | 5 | 14 | 70 | 6 | 32 / 64 | %50.0 | %38.1 – %61.9 | %51.3 | %20.0 | 0.2184 |
| İY/MS 2/2 | 10 | 14 | 140 | 15 | 52 / 125 | %41.6 | %33.3 – %50.4 | %43.0 | %20.0 | 0.2150 |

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
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %72.7 | Eksik |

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
| 4 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %60.8 | Eksik |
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
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %67.0 | Eksik |
| 7 | 202612261500-leicester-city-fc-afc-wimbledon | 26.12 06.27 | 18.00 | %67.0 | Tuttu |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %66.5 | Eksik |
| 9 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %66.0 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %65.5 | Eksik |

</details>

<details><summary>KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %67.7 | Tutmadı |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %65.6 | Eksik |
| 3 | 202612261500-barrow-afc-afc-fylde | 26.12 06.27 | 18.00 | %64.8 | Eksik |
| 4 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %64.7 | Eksik |
| 5 | 202612261230-eastleigh-fc-worthing-fc | 26.12 06.27 | 15.30 | %64.7 | Tutmadı |
| 6 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %64.6 | Eksik |
| 7 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %64.6 | Tutmadı |
| 8 | 202612261500-solihull-moors-fc-tamworth-fc | 26.12 06.27 | 18.00 | %64.3 | Tuttu |
| 9 | 202612261500-slough-town-maidenhead-united-fc | 26.12 06.27 | 18.00 | %63.9 | Eksik |
| 10 | 202612261500-scunthorpe-united-fc-altrincham-fc | 26.12 06.27 | 18.00 | %63.9 | Tutmadı |

</details>

<details><summary>2.5 Üst &amp; KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %58.4 | Tutmadı |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %56.4 | Eksik |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %55.7 | Eksik |
| 4 | 202612261500-boreham-wood-fc-wealdstone-fc | 26.12 06.27 | 18.00 | %55.1 | Tuttu |
| 5 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %55.0 | Eksik |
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
| 5 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %9.9 | Eksik |
| 6 | 202612261500-slough-town-maidenhead-united-fc | 26.12 06.27 | 18.00 | %9.9 | Eksik |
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
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %41.2 | Eksik |
| 4 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %41.0 | Tutmadı |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %40.6 | Tutmadı |
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %38.8 | Eksik |
| 7 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %38.0 | Eksik |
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
| 9 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %54.0 | Eksik |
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
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %44.2 | Eksik |
| 4 | 202612261430-connah-s-quay-nomads-f-c-the-new-saints | 26.12 09.56 | 17.30 | %43.4 | Eksik |
| 5 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %43.2 | Tutmadı |
| 6 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %42.7 | Tutmadı |
| 7 | 202612261230-hebburn-town-south-shields | 26.12 07.55 | 15.30 | %42.3 | Tuttu |
| 8 | 202612261430-llandudno-town-colwyn-bay | 26.12 09.56 | 17.30 | %41.5 | Tuttu |
| 9 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %41.4 | Tutmadı |
| 10 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %39.9 | Eksik |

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
| 7 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %45.3 | Eksik |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %45.1 | Eksik |
| 9 | 202612261430-caernarfon-town-airbus-uk | 26.12 09.56 | 17.30 | %44.9 | Eksik |
| 10 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %44.1 | Eksik |

</details>

<details><summary>İY KG Var • 92 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612261500-cardiff-millwall | 26.12 06.27 | 18.00 | %29.4 | Tutmadı |
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %27.5 | Eksik |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %27.1 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %26.7 | Eksik |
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
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %10.3 | Eksik |
| 3 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %10.1 | Eksik |
| 4 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %9.8 | Eksik |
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
| 7 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %12.7 | Eksik |
| 8 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %12.6 | Eksik |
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
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %14.3 | Eksik |
| 3 | 202612261500-falkirk-fc-dundee-united-fc | 26.12 06.27 | 18.00 | %14.3 | Tutmadı |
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
| 1 | 202612261500-gateshead-fc-carlisle-united-fc | 26.12 06.27 | 18.00 | %26.7 | Tutmadı |
| 2 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %26.1 | Tutmadı |
| 3 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %20.9 | Tutmadı |
| 4 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %20.8 | Eksik |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %20.7 | Tutmadı |
| 6 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %20.3 | Eksik |
| 7 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %19.8 | Eksik |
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
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %49.1 | Eksik |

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
| 2 | 202612261500-farnborough-fc-farnham-town | 26.12 06.27 | 18.00 | %4.3 | Eksik |
| 3 | 202612261530-al-shamal-al-wakra | 26.12 10.58 | 18.30 | %4.2 | Eksik |
| 4 | 202612261200-pss-sleman-persija-jakarta | 26.12 06.27 | 15.00 | %4.2 | Tutmadı |
| 5 | 202612261500-crusaders-fc-cliftonville-fc | 26.12 06.27 | 18.00 | %4.1 | Tutmadı |
| 6 | 202612261500-ipswich-brentford | 26.12 06.27 | 18.00 | %4.1 | Tutmadı |
| 7 | 202612261430-holywell-town-flint-town-united | 26.12 09.56 | 17.30 | %4.0 | Tutmadı |
| 8 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %3.9 | Eksik |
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
| 10 | 202612261530-maccabi-haifa-hapoel-ra-anana | 26.12 10.58 | 18.30 | %19.5 | Eksik |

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
| 7 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %19.0 | Eksik |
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
| 6 | 202612261500-dorking-wanderers-horsham-fc | 26.12 06.27 | 18.00 | %4.2 | Eksik |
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
| 3 | 202612261500-al-ahli-club-al-riffa | 26.12 10.58 | 18.00 | %37.9 | Eksik |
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
| 18 | KG Var | 5 | 5 | 0/0 · 0/0 | — · — |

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
| 18 | KG Var | 59.40% | 1 | 0 | 0/0 | 3 | 0/0 |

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
