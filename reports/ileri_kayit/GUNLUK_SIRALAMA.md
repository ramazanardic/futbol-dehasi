# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2027-01-02

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 21 | 21 | 4 | 12 / 17 | %70.6 | %46.9 – %86.7 | %84.6 | %42.7 | 0.2081 |
| MS 1 | 3 | 21 | 63 | 6 | 46 / 57 | %80.7 | %68.7 – %88.9 | %80.5 | %42.7 | 0.1411 |
| MS 1 | 5 | 21 | 105 | 8 | 73 / 97 | %75.3 | %65.8 – %82.8 | %76.8 | %42.7 | 0.1747 |
| MS 1 | 10 | 21 | 210 | 22 | 127 / 188 | %67.6 | %60.6 – %73.8 | %69.8 | %42.7 | 0.1916 |
| MS X | 1 | 21 | 21 | 3 | 7 / 18 | %38.9 | %20.3 – %61.4 | %34.9 | %24.6 | 0.2400 |
| MS X | 3 | 21 | 63 | 5 | 22 / 58 | %37.9 | %26.6 – %50.8 | %33.7 | %24.6 | 0.2381 |
| MS X | 5 | 21 | 105 | 8 | 33 / 97 | %34.0 | %25.4 – %43.9 | %32.9 | %24.6 | 0.2244 |
| MS X | 10 | 21 | 210 | 20 | 62 / 190 | %32.6 | %26.4 – %39.6 | %31.1 | %24.6 | 0.2187 |
| MS 2 | 1 | 21 | 21 | 3 | 16 / 18 | %88.9 | %67.2 – %96.9 | %79.9 | %32.7 | 0.1071 |
| MS 2 | 3 | 21 | 63 | 8 | 44 / 55 | %80.0 | %67.6 – %88.4 | %74.3 | %32.7 | 0.1536 |
| MS 2 | 5 | 21 | 105 | 10 | 68 / 95 | %71.6 | %61.8 – %79.7 | %69.1 | %32.7 | 0.1817 |
| MS 2 | 10 | 21 | 210 | 21 | 111 / 189 | %58.7 | %51.6 – %65.5 | %60.2 | %32.7 | 0.2104 |
| 2.5 Üst | 1 | 21 | 21 | 1 | 14 / 20 | %70.0 | %48.1 – %85.5 | %75.3 | %54.3 | 0.2092 |
| 2.5 Üst | 3 | 21 | 63 | 3 | 43 / 60 | %71.7 | %59.2 – %81.5 | %71.5 | %54.3 | 0.2091 |
| 2.5 Üst | 5 | 21 | 105 | 5 | 69 / 100 | %69.0 | %59.4 – %77.2 | %68.7 | %54.3 | 0.2096 |
| 2.5 Üst | 10 | 18 | 180 | 15 | 108 / 165 | %65.5 | %57.9 – %72.3 | %67.8 | %54.5 | 0.2181 |
| KG Var | 1 | 21 | 21 | 1 | 13 / 20 | %65.0 | %43.3 – %81.9 | %66.1 | %54.9 | 0.2386 |
| KG Var | 3 | 21 | 63 | 5 | 35 / 58 | %60.3 | %47.5 – %71.9 | %64.1 | %54.9 | 0.2421 |
| KG Var | 5 | 21 | 105 | 7 | 62 / 98 | %63.3 | %53.4 – %72.1 | %62.9 | %54.9 | 0.2363 |
| KG Var | 10 | 18 | 180 | 18 | 96 / 162 | %59.3 | %51.6 – %66.5 | %62.4 | %55.0 | 0.2426 |
| 2.5 Üst & KG Var | 1 | 21 | 21 | 1 | 14 / 20 | %70.0 | %48.1 – %85.5 | %56.8 | %42.8 | 0.2429 |
| 2.5 Üst & KG Var | 3 | 21 | 63 | 4 | 35 / 59 | %59.3 | %46.6 – %70.9 | %54.8 | %42.8 | 0.2503 |
| 2.5 Üst & KG Var | 5 | 21 | 105 | 7 | 55 / 98 | %56.1 | %46.3 – %65.5 | %53.1 | %42.8 | 0.2413 |
| 2.5 Üst & KG Var | 10 | 18 | 180 | 17 | 87 / 163 | %53.4 | %45.7 – %60.9 | %52.5 | %42.9 | 0.2514 |
| MS 1 & 2.5 Üst | 1 | 21 | 21 | 1 | 14 / 20 | %70.0 | %48.1 – %85.5 | %63.6 | %26.9 | 0.2322 |
| MS 1 & 2.5 Üst | 3 | 21 | 63 | 4 | 33 / 59 | %55.9 | %43.3 – %67.8 | %56.3 | %26.9 | 0.2475 |
| MS 1 & 2.5 Üst | 5 | 21 | 105 | 6 | 48 / 99 | %48.5 | %38.9 – %58.2 | %51.5 | %26.9 | 0.2283 |
| MS 1 & 2.5 Üst | 10 | 18 | 180 | 15 | 72 / 165 | %43.6 | %36.3 – %51.3 | %48.6 | %27.1 | 0.2242 |
| MS X & 2.5 Üst | 1 | 21 | 21 | 1 | 2 / 20 | %10.0 | %2.8 – %30.1 | %10.2 | %7.5 | 0.0901 |
| MS X & 2.5 Üst | 3 | 21 | 63 | 6 | 3 / 57 | %5.3 | %1.8 – %14.4 | %9.6 | %7.5 | 0.0517 |
| MS X & 2.5 Üst | 5 | 21 | 105 | 8 | 9 / 97 | %9.3 | %5.0 – %16.7 | %9.2 | %7.5 | 0.0829 |
| MS X & 2.5 Üst | 10 | 18 | 180 | 17 | 15 / 163 | %9.2 | %5.7 – %14.6 | %9.0 | %7.5 | 0.0837 |
| MS 2 & 2.5 Üst | 1 | 21 | 21 | 1 | 13 / 20 | %65.0 | %43.3 – %81.9 | %54.4 | %19.9 | 0.1949 |
| MS 2 & 2.5 Üst | 3 | 21 | 63 | 3 | 31 / 60 | %51.7 | %39.3 – %63.8 | %47.9 | %19.9 | 0.2259 |
| MS 2 & 2.5 Üst | 5 | 21 | 105 | 5 | 44 / 100 | %44.0 | %34.7 – %53.8 | %43.4 | %19.9 | 0.2152 |
| MS 2 & 2.5 Üst | 10 | 18 | 180 | 11 | 64 / 169 | %37.9 | %30.9 – %45.4 | %39.8 | %19.9 | 0.2119 |
| İY 1 | 1 | 21 | 21 | 4 | 11 / 17 | %64.7 | %41.3 – %82.7 | %66.0 | %33.2 | 0.2186 |
| İY 1 | 3 | 21 | 63 | 6 | 40 / 57 | %70.2 | %57.3 – %80.5 | %61.3 | %33.2 | 0.2272 |
| İY 1 | 5 | 21 | 105 | 10 | 62 / 95 | %65.3 | %55.3 – %74.1 | %58.2 | %33.2 | 0.2265 |
| İY 1 | 10 | 21 | 210 | 23 | 99 / 187 | %52.9 | %45.8 – %60.0 | %52.6 | %33.2 | 0.2245 |
| İY X | 1 | 21 | 21 | 0 | 13 / 21 | %61.9 | %40.9 – %79.2 | %50.2 | %39.3 | 0.2384 |
| İY X | 3 | 21 | 63 | 5 | 36 / 58 | %62.1 | %49.2 – %73.4 | %49.0 | %39.3 | 0.2451 |
| İY X | 5 | 21 | 105 | 10 | 56 / 95 | %58.9 | %48.9 – %68.3 | %48.2 | %39.3 | 0.2450 |
| İY X | 10 | 21 | 210 | 25 | 98 / 185 | %53.0 | %45.8 – %60.0 | %46.5 | %39.3 | 0.2461 |
| İY 2 | 1 | 21 | 21 | 3 | 11 / 18 | %61.1 | %38.6 – %79.7 | %60.9 | %27.5 | 0.2195 |
| İY 2 | 3 | 21 | 63 | 6 | 34 / 57 | %59.6 | %46.7 – %71.4 | %54.8 | %27.5 | 0.2218 |
| İY 2 | 5 | 21 | 105 | 10 | 49 / 95 | %51.6 | %41.7 – %61.4 | %50.9 | %27.5 | 0.2171 |
| İY 2 | 10 | 21 | 210 | 22 | 88 / 188 | %46.8 | %39.8 – %53.9 | %44.5 | %27.5 | 0.2249 |
| İY 1.5 Üst | 1 | 21 | 21 | 1 | 9 / 20 | %45.0 | %25.8 – %65.8 | %53.3 | %36.9 | 0.2595 |
| İY 1.5 Üst | 3 | 21 | 63 | 4 | 27 / 59 | %45.8 | %33.7 – %58.3 | %49.7 | %36.9 | 0.2489 |
| İY 1.5 Üst | 5 | 21 | 105 | 7 | 40 / 98 | %40.8 | %31.6 – %50.7 | %47.3 | %36.9 | 0.2411 |
| İY 1.5 Üst | 10 | 18 | 180 | 17 | 69 / 163 | %42.3 | %35.0 – %50.0 | %46.3 | %37.2 | 0.2468 |
| İY KG Var | 1 | 21 | 21 | 3 | 5 / 18 | %27.8 | %12.5 – %50.9 | %28.0 | %21.2 | 0.2119 |
| İY KG Var | 3 | 21 | 63 | 7 | 14 / 56 | %25.0 | %15.5 – %37.7 | %26.6 | %21.2 | 0.1942 |
| İY KG Var | 5 | 21 | 105 | 10 | 22 / 95 | %23.2 | %15.8 – %32.6 | %25.8 | %21.2 | 0.1783 |
| İY KG Var | 10 | 18 | 180 | 22 | 38 / 158 | %24.1 | %18.1 – %31.3 | %25.4 | %21.5 | 0.1858 |
| İki Yarıda KG Var | 1 | 21 | 21 | 3 | 2 / 18 | %11.1 | %3.1 – %32.8 | %10.8 | %6.1 | 0.1009 |
| İki Yarıda KG Var | 3 | 21 | 63 | 7 | 4 / 56 | %7.1 | %2.8 – %17.0 | %9.8 | %6.1 | 0.0679 |
| İki Yarıda KG Var | 5 | 21 | 105 | 10 | 8 / 95 | %8.4 | %4.3 – %15.7 | %9.3 | %6.1 | 0.0773 |
| İki Yarıda KG Var | 10 | 18 | 180 | 22 | 11 / 158 | %7.0 | %3.9 – %12.0 | %9.0 | %6.1 | 0.0658 |
| 5.5 Üst | 1 | 21 | 21 | 1 | 3 / 20 | %15.0 | %5.2 – %36.0 | %20.9 | %7.6 | 0.1353 |
| 5.5 Üst | 3 | 21 | 63 | 3 | 13 / 60 | %21.7 | %13.1 – %33.6 | %17.5 | %7.6 | 0.1698 |
| 5.5 Üst | 5 | 21 | 105 | 5 | 15 / 100 | %15.0 | %9.3 – %23.3 | %15.6 | %7.6 | 0.1236 |
| 5.5 Üst | 10 | 18 | 180 | 15 | 23 / 165 | %13.9 | %9.5 – %20.0 | %14.4 | %7.7 | 0.1158 |
| İY 1 & İY 1.5 Üst | 1 | 14 | 14 | 1 | 4 / 13 | %30.8 | %12.7 – %57.6 | %33.9 | %13.6 | 0.1971 |
| İY 1 & İY 1.5 Üst | 3 | 14 | 42 | 4 | 9 / 38 | %23.7 | %13.0 – %39.2 | %28.7 | %13.6 | 0.1673 |
| İY 1 & İY 1.5 Üst | 5 | 14 | 70 | 5 | 11 / 65 | %16.9 | %9.7 – %27.8 | %25.3 | %13.6 | 0.1326 |
| İY 1 & İY 1.5 Üst | 10 | 11 | 110 | 15 | 17 / 95 | %17.9 | %11.5 – %26.8 | %24.3 | %13.7 | 0.1446 |
| İY X & İY 1.5 Üst | 1 | 14 | 14 | 1 | 1 / 13 | %7.7 | %1.4 – %33.3 | %14.1 | %11.3 | 0.0764 |
| İY X & İY 1.5 Üst | 3 | 14 | 42 | 4 | 3 / 38 | %7.9 | %2.7 – %20.8 | %13.5 | %11.3 | 0.0758 |
| İY X & İY 1.5 Üst | 5 | 14 | 70 | 7 | 8 / 63 | %12.7 | %6.6 – %23.1 | %13.2 | %11.3 | 0.1111 |
| İY X & İY 1.5 Üst | 10 | 11 | 110 | 13 | 10 / 97 | %10.3 | %5.7 – %17.9 | %13.2 | %11.5 | 0.0942 |
| İY 2 & İY 1.5 Üst | 1 | 14 | 14 | 1 | 5 / 13 | %38.5 | %17.7 – %64.5 | %25.7 | %10.2 | 0.2508 |
| İY 2 & İY 1.5 Üst | 3 | 14 | 42 | 3 | 9 / 39 | %23.1 | %12.6 – %38.3 | %21.9 | %10.2 | 0.1619 |
| İY 2 & İY 1.5 Üst | 5 | 14 | 70 | 5 | 13 / 65 | %20.0 | %12.1 – %31.3 | %19.4 | %10.2 | 0.1427 |
| İY 2 & İY 1.5 Üst | 10 | 11 | 110 | 10 | 20 / 100 | %20.0 | %13.3 – %28.9 | %18.4 | %10.6 | 0.1506 |
| İY/MS 1/1 | 1 | 21 | 21 | 4 | 11 / 17 | %64.7 | %41.3 – %82.7 | %63.1 | %24.6 | 0.2191 |
| İY/MS 1/1 | 3 | 21 | 63 | 6 | 38 / 57 | %66.7 | %53.7 – %77.5 | %57.8 | %24.6 | 0.2316 |
| İY/MS 1/1 | 5 | 21 | 105 | 8 | 58 / 97 | %59.8 | %49.8 – %69.0 | %53.9 | %24.6 | 0.2378 |
| İY/MS 1/1 | 10 | 21 | 210 | 23 | 86 / 187 | %46.0 | %39.0 – %53.1 | %47.6 | %24.6 | 0.2186 |
| İY/MS 1/0 | 1 | 21 | 21 | 2 | 2 / 19 | %10.5 | %2.9 – %31.4 | %6.3 | %5.7 | 0.0958 |
| İY/MS 1/0 | 3 | 21 | 63 | 6 | 2 / 57 | %3.5 | %1.0 – %11.9 | %6.2 | %5.7 | 0.0345 |
| İY/MS 1/0 | 5 | 21 | 105 | 9 | 2 / 96 | %2.1 | %0.6 – %7.3 | %6.2 | %5.7 | 0.0220 |
| İY/MS 1/0 | 10 | 21 | 210 | 24 | 10 / 186 | %5.4 | %2.9 – %9.6 | %6.1 | %5.7 | 0.0509 |
| İY/MS 1/2 | 1 | 21 | 21 | 3 | 3 / 18 | %16.7 | %5.8 – %39.2 | %4.4 | %2.9 | 0.1540 |
| İY/MS 1/2 | 3 | 21 | 63 | 7 | 3 / 56 | %5.4 | %1.8 – %14.6 | %4.2 | %2.9 | 0.0506 |
| İY/MS 1/2 | 5 | 21 | 105 | 11 | 5 / 94 | %5.3 | %2.3 – %11.9 | %4.0 | %2.9 | 0.0503 |
| İY/MS 1/2 | 10 | 21 | 210 | 22 | 6 / 188 | %3.2 | %1.5 – %6.8 | %3.7 | %2.9 | 0.0307 |
| İY/MS 0/1 | 1 | 21 | 21 | 3 | 0 / 18 | %0.0 | %0.0 – %17.6 | %21.6 | %15.3 | 0.0468 |
| İY/MS 0/1 | 3 | 21 | 63 | 6 | 7 / 57 | %12.3 | %6.1 – %23.2 | %20.9 | %15.3 | 0.1152 |
| İY/MS 0/1 | 5 | 21 | 105 | 13 | 16 / 92 | %17.4 | %11.0 – %26.4 | %20.3 | %15.3 | 0.1451 |
| İY/MS 0/1 | 10 | 21 | 210 | 24 | 31 / 186 | %16.7 | %12.0 – %22.7 | %19.2 | %15.3 | 0.1397 |
| İY/MS 0/0 | 1 | 21 | 21 | 0 | 5 / 21 | %23.8 | %10.6 – %45.1 | %23.5 | %13.7 | 0.1778 |
| İY/MS 0/0 | 3 | 21 | 63 | 6 | 12 / 57 | %21.1 | %12.5 – %33.3 | %22.4 | %13.7 | 0.1644 |
| İY/MS 0/0 | 5 | 21 | 105 | 11 | 21 / 94 | %22.3 | %15.1 – %31.8 | %21.7 | %13.7 | 0.1715 |
| İY/MS 0/0 | 10 | 21 | 210 | 25 | 42 / 185 | %22.7 | %17.3 – %29.3 | %20.0 | %13.7 | 0.1747 |
| İY/MS 0/2 | 1 | 21 | 21 | 2 | 3 / 19 | %15.8 | %5.5 – %37.6 | %21.8 | %10.4 | 0.1414 |
| İY/MS 0/2 | 3 | 21 | 63 | 9 | 11 / 54 | %20.4 | %11.8 – %32.9 | %20.8 | %10.4 | 0.1630 |
| İY/MS 0/2 | 5 | 21 | 105 | 11 | 20 / 94 | %21.3 | %14.2 – %30.6 | %20.0 | %10.4 | 0.1692 |
| İY/MS 0/2 | 10 | 21 | 210 | 23 | 38 / 187 | %20.3 | %15.2 – %26.7 | %18.6 | %10.4 | 0.1629 |
| İY/MS 2/1 | 1 | 21 | 21 | 3 | 0 / 18 | %0.0 | %0.0 – %17.6 | %4.4 | %2.8 | 0.0019 |
| İY/MS 2/1 | 3 | 21 | 63 | 13 | 2 / 50 | %4.0 | %1.1 – %13.5 | %4.3 | %2.8 | 0.0384 |
| İY/MS 2/1 | 5 | 21 | 105 | 17 | 3 / 88 | %3.4 | %1.2 – %9.5 | %4.1 | %2.8 | 0.0330 |
| İY/MS 2/1 | 10 | 21 | 210 | 28 | 9 / 182 | %4.9 | %2.6 – %9.1 | %3.9 | %2.8 | 0.0473 |
| İY/MS 2/0 | 1 | 21 | 21 | 2 | 1 / 19 | %5.3 | %0.9 – %24.6 | %6.1 | %5.3 | 0.0496 |
| İY/MS 2/0 | 3 | 21 | 63 | 6 | 4 / 57 | %7.0 | %2.8 – %16.7 | %6.0 | %5.3 | 0.0651 |
| İY/MS 2/0 | 5 | 21 | 105 | 8 | 4 / 97 | %4.1 | %1.6 – %10.1 | %6.0 | %5.3 | 0.0397 |
| İY/MS 2/0 | 10 | 21 | 210 | 24 | 9 / 186 | %4.8 | %2.6 – %8.9 | %5.9 | %5.3 | 0.0461 |
| İY/MS 2/2 | 1 | 21 | 21 | 3 | 10 / 18 | %55.6 | %33.7 – %75.4 | %57.5 | %19.3 | 0.2008 |
| İY/MS 2/2 | 3 | 21 | 63 | 7 | 31 / 56 | %55.4 | %42.4 – %67.6 | %50.9 | %19.3 | 0.2329 |
| İY/MS 2/2 | 5 | 21 | 105 | 10 | 44 / 95 | %46.3 | %36.6 – %56.3 | %46.0 | %19.3 | 0.2162 |
| İY/MS 2/2 | 10 | 21 | 210 | 23 | 72 / 187 | %38.5 | %31.8 – %45.6 | %38.5 | %19.3 | 0.2103 |

### 2027-01-02 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021100-duoc-nam-ha-nam-dinh-xuan-thien-phu-tho-fc | 02.01 09.16 | 14.00 | %87.1 | Tuttu |
| 2 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %85.4 | Eksik |
| 3 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %79.5 | Eksik |
| 4 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %77.9 | Tuttu |
| 5 | 202701021500-stockport-burton-albion | 02.01 07.15 | 18.00 | %76.6 | Eksik |
| 6 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %75.1 | Eksik |
| 7 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %74.1 | Eksik |
| 8 | 202701021500-south-shields-radcliffe-football-club | 02.01 07.15 | 18.00 | %73.2 | Eksik |
| 9 | 202701021500-coleraine-fc-carrick-rangers | 02.01 07.15 | 18.00 | %72.6 | Eksik |
| 10 | 202701021300-esperance-sportive-de-tunis-club-athletic-bizertin | 02.01 07.15 | 16.00 | %70.2 | Eksik |

</details>

<details><summary>MS X • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021300-us-biskra-olympique-akbou | 02.01 07.15 | 16.00 | %37.0 | Tutmadı |
| 2 | 202701021300-wolayita-decha-fc-sidama-bunna | 02.01 08.15 | 16.00 | %36.4 | Tuttu |
| 3 | 202701021300-es-metlaoui-sa-sakiet-eddaier | 02.01 09.16 | 16.00 | %36.3 | Tutmadı |
| 4 | 202701021300-as-marsa-stade-tunisien | 02.01 07.15 | 16.00 | %36.3 | Tutmadı |
| 5 | 202701021230-ethiopia-nigd-bank-sheger-ketema | 02.01 07.15 | 15.30 | %36.3 | Tutmadı |
| 6 | 202701021300-mb-rouissat-mc-oran | 02.01 07.15 | 16.00 | %35.6 | Tutmadı |
| 7 | 202701021300-welwalo-adigrat-ethiopian-coffee-sport-club | 02.01 07.15 | 16.00 | %33.6 | Tutmadı |
| 8 | 202701021130-cagliari-calcio-genoa-cfc | 02.01 07.15 | 14.30 | %32.7 | Tutmadı |
| 9 | 202701021600-bnei-sakhnin-fc-hapoel-haifa-fc | 02.01 07.15 | 19.00 | %32.3 | Eksik |
| 10 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %31.0 | Eksik |

</details>

<details><summary>MS 2 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021500-peterhead-ross-county | 02.01 07.15 | 18.00 | %76.1 | Eksik |
| 2 | 202701021255-united-fc-al-ain-2-2-2-2 | 02.01 11.18 | 15.55 | %75.6 | Eksik |
| 3 | 202701021255-dubai-united-fc-al-ain-fc | 02.01 07.15 | 15.55 | %74.0 | Tutmadı |
| 4 | 202701021500-crusaders-fc-linfield-fc | 02.01 07.15 | 18.00 | %70.9 | Eksik |
| 5 | 202701021500-stenhousemuir-partick | 02.01 07.15 | 18.00 | %65.9 | Eksik |
| 6 | 202701021500-afc-totton-truro-city | 02.01 07.15 | 18.00 | %62.0 | Eksik |
| 7 | 202701021500-braintree-town-fc-ebbsfleet-united-fc | 02.01 07.15 | 18.00 | %60.7 | Eksik |
| 8 | 202701021300-rayo-vallecano-atletico-madrid | 02.01 07.15 | 16.00 | %58.4 | Tuttu |
| 9 | 202701021500-greenock-morton-livingston | 02.01 07.15 | 18.00 | %57.6 | Eksik |
| 10 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %57.2 | Eksik |

</details>

<details><summary>2.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %82.8 | Eksik |
| 2 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %73.5 | Eksik |
| 3 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %72.9 | Eksik |
| 4 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %72.0 | Eksik |
| 5 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %69.5 | Eksik |
| 6 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %68.5 | Tuttu |
| 7 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %68.5 | Eksik |
| 8 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %68.0 | Eksik |
| 9 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %67.4 | Eksik |
| 10 | 202701021500-carlisle-solihull-moors | 02.01 07.15 | 18.00 | %66.9 | Eksik |

</details>

<details><summary>KG Var • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %72.7 | Eksik |
| 2 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %67.8 | Eksik |
| 3 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %67.7 | Eksik |
| 4 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %65.0 | Eksik |
| 5 | 202701021500-fc-halifax-town-southend-united-fc | 02.01 07.15 | 18.00 | %64.4 | Eksik |
| 6 | 202701021455-al-diraiyah-saudi-club-al-shabab-saudi-club | 02.01 07.15 | 17.55 | %63.8 | Eksik |
| 7 | 202701021230-brighton-man-utd | 02.01 07.15 | 15.30 | %62.9 | Tuttu |
| 8 | 202701021500-woking-fc-scunthorpe-united-fc | 02.01 07.15 | 18.00 | %62.6 | Eksik |
| 9 | 202701021500-tamworth-fc-gateshead-fc | 02.01 07.15 | 18.00 | %62.6 | Eksik |
| 10 | 202701021400-fiorentina-lazio | 02.01 07.15 | 17.00 | %61.8 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %67.8 | Eksik |
| 2 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %60.0 | Eksik |
| 3 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %58.5 | Eksik |
| 4 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %56.9 | Eksik |
| 5 | 202701021500-fc-halifax-town-southend-united-fc | 02.01 07.15 | 18.00 | %54.5 | Eksik |
| 6 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %54.1 | Eksik |
| 7 | 202701021455-al-diraiyah-saudi-club-al-shabab-saudi-club | 02.01 07.15 | 17.55 | %53.4 | Eksik |
| 8 | 202701021500-tamworth-fc-gateshead-fc | 02.01 07.15 | 18.00 | %53.3 | Eksik |
| 9 | 202701021230-brighton-man-utd | 02.01 07.15 | 15.30 | %53.0 | Tuttu |
| 10 | 202701021500-woking-fc-scunthorpe-united-fc | 02.01 07.15 | 18.00 | %52.5 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %62.8 | Eksik |
| 2 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %62.4 | Eksik |
| 3 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %59.6 | Eksik |
| 4 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %59.5 | Eksik |
| 5 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %58.3 | Tuttu |
| 6 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %55.9 | Eksik |
| 7 | 202701021500-stockport-burton-albion | 02.01 07.15 | 18.00 | %52.5 | Eksik |
| 8 | 202701021500-coleraine-fc-carrick-rangers | 02.01 07.15 | 18.00 | %52.2 | Eksik |
| 9 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %49.9 | Eksik |
| 10 | 202701021500-torquay-united-farnborough-fc | 02.01 07.15 | 18.00 | %49.7 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %10.7 | Eksik |
| 2 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %10.4 | Eksik |
| 3 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %10.0 | Eksik |
| 4 | 202701021455-al-diraiyah-saudi-club-al-shabab-saudi-club | 02.01 07.15 | 17.55 | %9.7 | Eksik |
| 5 | 202701021500-fc-halifax-town-southend-united-fc | 02.01 07.15 | 18.00 | %9.4 | Eksik |
| 6 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %9.2 | Eksik |
| 7 | 202701021230-brighton-man-utd | 02.01 07.15 | 15.30 | %9.2 | Tutmadı |
| 8 | 202701021500-woking-fc-scunthorpe-united-fc | 02.01 07.15 | 18.00 | %9.1 | Eksik |
| 9 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %9.1 | Eksik |
| 10 | 202701021400-fiorentina-lazio | 02.01 07.15 | 17.00 | %9.0 | Tutmadı |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021255-united-fc-al-ain-2-2-2-2 | 02.01 11.18 | 15.55 | %54.6 | Eksik |
| 2 | 202701021255-dubai-united-fc-al-ain-fc | 02.01 07.15 | 15.55 | %52.8 | Tutmadı |
| 3 | 202701021500-crusaders-fc-linfield-fc | 02.01 07.15 | 18.00 | %48.0 | Eksik |
| 4 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %45.2 | Eksik |
| 5 | 202701021500-afc-totton-truro-city | 02.01 07.15 | 18.00 | %42.2 | Eksik |
| 6 | 202701021500-braintree-town-fc-ebbsfleet-united-fc | 02.01 07.15 | 18.00 | %42.0 | Eksik |
| 7 | 202701021255-al-dhafra-ssc-ajman-club | 02.01 07.15 | 15.55 | %38.9 | Tuttu |
| 8 | 202701021300-rayo-vallecano-atletico-madrid | 02.01 07.15 | 16.00 | %38.2 | Tuttu |
| 9 | 202701021500-greenock-morton-livingston | 02.01 07.15 | 18.00 | %36.0 | Eksik |
| 10 | 202701021500-plymouth-luton | 02.01 07.15 | 18.00 | %34.0 | Eksik |

</details>

<details><summary>İY 1 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021100-duoc-nam-ha-nam-dinh-xuan-thien-phu-tho-fc | 02.01 09.16 | 14.00 | %68.9 | Tuttu |
| 2 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %64.5 | Eksik |
| 3 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %60.8 | Eksik |
| 4 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %58.2 | Tuttu |
| 5 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %56.9 | Eksik |
| 6 | 202701021500-stockport-burton-albion | 02.01 07.15 | 18.00 | %55.9 | Eksik |
| 7 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %55.8 | Eksik |
| 8 | 202701021500-south-shields-radcliffe-football-club | 02.01 07.15 | 18.00 | %54.6 | Eksik |
| 9 | 202701021500-coleraine-fc-carrick-rangers | 02.01 07.15 | 18.00 | %53.9 | Eksik |
| 10 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %53.6 | Eksik |

</details>

<details><summary>İY X • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021300-as-marsa-stade-tunisien | 02.01 07.15 | 16.00 | %50.6 | Tutmadı |
| 2 | 202701021300-us-biskra-olympique-akbou | 02.01 07.15 | 16.00 | %50.5 | Tutmadı |
| 3 | 202701021230-ethiopia-nigd-bank-sheger-ketema | 02.01 07.15 | 15.30 | %50.3 | Tuttu |
| 4 | 202701021300-mb-rouissat-mc-oran | 02.01 07.15 | 16.00 | %50.2 | Tutmadı |
| 5 | 202701021300-wolayita-decha-fc-sidama-bunna | 02.01 08.15 | 16.00 | %50.0 | Tuttu |
| 6 | 202701021300-es-metlaoui-sa-sakiet-eddaier | 02.01 09.16 | 16.00 | %49.8 | Tutmadı |
| 7 | 202701021300-welwalo-adigrat-ethiopian-coffee-sport-club | 02.01 07.15 | 16.00 | %49.8 | Tuttu |
| 8 | 202701021300-olympique-beja-club-africain | 02.01 08.15 | 16.00 | %47.7 | Tuttu |
| 9 | 202701021130-cagliari-calcio-genoa-cfc | 02.01 07.15 | 14.30 | %47.5 | Tuttu |
| 10 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %47.5 | Eksik |

</details>

<details><summary>İY 2 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021500-peterhead-ross-county | 02.01 07.15 | 18.00 | %55.4 | Eksik |
| 2 | 202701021255-united-fc-al-ain-2-2-2-2 | 02.01 11.18 | 15.55 | %54.6 | Eksik |
| 3 | 202701021255-dubai-united-fc-al-ain-fc | 02.01 07.15 | 15.55 | %53.2 | Tutmadı |
| 4 | 202701021500-crusaders-fc-linfield-fc | 02.01 07.15 | 18.00 | %50.4 | Eksik |
| 5 | 202701021500-stenhousemuir-partick | 02.01 07.15 | 18.00 | %46.6 | Eksik |
| 6 | 202701021500-afc-totton-truro-city | 02.01 07.15 | 18.00 | %44.9 | Eksik |
| 7 | 202701021500-braintree-town-fc-ebbsfleet-united-fc | 02.01 07.15 | 18.00 | %44.1 | Eksik |
| 8 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %43.6 | Eksik |
| 9 | 202701021300-rayo-vallecano-atletico-madrid | 02.01 07.15 | 16.00 | %42.0 | Tutmadı |
| 10 | 202701021500-greenock-morton-livingston | 02.01 07.15 | 18.00 | %41.9 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %60.1 | Eksik |
| 2 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %51.3 | Eksik |
| 3 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %51.0 | Eksik |
| 4 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %48.7 | Eksik |
| 5 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %47.7 | Eksik |
| 6 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %47.4 | Eksik |
| 7 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %47.0 | Tuttu |
| 8 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %46.4 | Eksik |
| 9 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %46.1 | Eksik |
| 10 | 202701021500-torquay-united-farnborough-fc | 02.01 07.15 | 18.00 | %45.3 | Eksik |

</details>

<details><summary>İY KG Var • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %35.4 | Eksik |
| 2 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %29.2 | Eksik |
| 3 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %28.8 | Eksik |
| 4 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %27.9 | Eksik |
| 5 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %26.1 | Eksik |
| 6 | 202701021500-fc-halifax-town-southend-united-fc | 02.01 07.15 | 18.00 | %25.9 | Eksik |
| 7 | 202701021455-al-diraiyah-saudi-club-al-shabab-saudi-club | 02.01 07.15 | 17.55 | %25.8 | Eksik |
| 8 | 202701021230-brighton-man-utd | 02.01 07.15 | 15.30 | %25.7 | Tutmadı |
| 9 | 202701021500-tamworth-fc-gateshead-fc | 02.01 07.15 | 18.00 | %25.1 | Eksik |
| 10 | 202701021500-woking-fc-scunthorpe-united-fc | 02.01 07.15 | 18.00 | %24.9 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %16.5 | Eksik |
| 2 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %11.9 | Eksik |
| 3 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %11.4 | Eksik |
| 4 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %10.5 | Eksik |
| 5 | 202701021500-fc-halifax-town-southend-united-fc | 02.01 07.15 | 18.00 | %9.5 | Eksik |
| 6 | 202701021455-al-diraiyah-saudi-club-al-shabab-saudi-club | 02.01 07.15 | 17.55 | %9.2 | Eksik |
| 7 | 202701021230-brighton-man-utd | 02.01 07.15 | 15.30 | %9.0 | Tutmadı |
| 8 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %9.0 | Eksik |
| 9 | 202701021500-tamworth-fc-gateshead-fc | 02.01 07.15 | 18.00 | %9.0 | Eksik |
| 10 | 202701021500-woking-fc-scunthorpe-united-fc | 02.01 07.15 | 18.00 | %8.8 | Eksik |

</details>

<details><summary>5.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %28.8 | Eksik |
| 2 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %17.9 | Eksik |
| 3 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %17.4 | Eksik |
| 4 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %16.3 | Eksik |
| 5 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %14.6 | Eksik |
| 6 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %13.9 | Tutmadı |
| 7 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %13.9 | Eksik |
| 8 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %13.5 | Eksik |
| 9 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %13.2 | Eksik |
| 10 | 202701021500-carlisle-solihull-moors | 02.01 07.15 | 18.00 | %12.8 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %36.6 | Eksik |
| 2 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %36.4 | Eksik |
| 3 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %35.3 | Eksik |
| 4 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %33.8 | Eksik |
| 5 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %32.7 | Tuttu |
| 6 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %31.3 | Eksik |
| 7 | 202701021500-coleraine-fc-carrick-rangers | 02.01 07.15 | 18.00 | %28.4 | Eksik |
| 8 | 202701021500-stockport-burton-albion | 02.01 07.15 | 18.00 | %28.4 | Eksik |
| 9 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %27.1 | Eksik |
| 10 | 202701021500-torquay-united-farnborough-fc | 02.01 07.15 | 18.00 | %27.0 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %15.0 | Eksik |
| 2 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %14.8 | Eksik |
| 3 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %14.5 | Eksik |
| 4 | 202701021500-fc-halifax-town-southend-united-fc | 02.01 07.15 | 18.00 | %13.9 | Eksik |
| 5 | 202701021455-al-diraiyah-saudi-club-al-shabab-saudi-club | 02.01 07.15 | 17.55 | %13.9 | Eksik |
| 6 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %13.9 | Eksik |
| 7 | 202701021230-brighton-man-utd | 02.01 07.15 | 15.30 | %13.6 | Tutmadı |
| 8 | 202701021500-tamworth-fc-gateshead-fc | 02.01 07.15 | 18.00 | %13.4 | Eksik |
| 9 | 202701021500-woking-fc-scunthorpe-united-fc | 02.01 07.15 | 18.00 | %13.4 | Eksik |
| 10 | 202701021400-fiorentina-lazio | 02.01 07.15 | 17.00 | %13.4 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 84 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021255-united-fc-al-ain-2-2-2-2 | 02.01 11.18 | 15.55 | %29.1 | Eksik |
| 2 | 202701021255-dubai-united-fc-al-ain-fc | 02.01 07.15 | 15.55 | %27.8 | Tutmadı |
| 3 | 202701021500-crusaders-fc-linfield-fc | 02.01 07.15 | 18.00 | %24.8 | Eksik |
| 4 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %23.9 | Eksik |
| 5 | 202701021500-afc-totton-truro-city | 02.01 07.15 | 18.00 | %21.4 | Eksik |
| 6 | 202701021500-braintree-town-fc-ebbsfleet-united-fc | 02.01 07.15 | 18.00 | %21.3 | Eksik |
| 7 | 202701021255-al-dhafra-ssc-ajman-club | 02.01 07.15 | 15.55 | %19.9 | Tutmadı |
| 8 | 202701021300-rayo-vallecano-atletico-madrid | 02.01 07.15 | 16.00 | %18.8 | Tutmadı |
| 9 | 202701021500-greenock-morton-livingston | 02.01 07.15 | 18.00 | %18.4 | Eksik |
| 10 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %17.6 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021100-duoc-nam-ha-nam-dinh-xuan-thien-phu-tho-fc | 02.01 09.16 | 14.00 | %66.3 | Tuttu |
| 2 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %61.9 | Eksik |
| 3 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %56.7 | Eksik |
| 4 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %54.2 | Tuttu |
| 5 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %52.0 | Eksik |
| 6 | 202701021500-stockport-burton-albion | 02.01 07.15 | 18.00 | %51.9 | Eksik |
| 7 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %51.0 | Eksik |
| 8 | 202701021500-south-shields-radcliffe-football-club | 02.01 07.15 | 18.00 | %49.7 | Eksik |
| 9 | 202701021500-coleraine-fc-carrick-rangers | 02.01 07.15 | 18.00 | %49.0 | Eksik |
| 10 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %46.7 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021330-us-pianese-campobasso-fc | 02.01 07.15 | 16.30 | %6.3 | Tutmadı |
| 2 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %6.3 | Eksik |
| 3 | 202701021300-es-metlaoui-sa-sakiet-eddaier | 02.01 09.16 | 16.00 | %6.2 | Tutmadı |
| 4 | 202701021300-us-biskra-olympique-akbou | 02.01 07.15 | 16.00 | %6.2 | Tutmadı |
| 5 | 202701021500-bedford-town-brackley-town | 02.01 10.17 | 18.00 | %6.2 | Eksik |
| 6 | 202701021500-forfar-athletic-kelty-hearts | 02.01 07.15 | 18.00 | %6.2 | Eksik |
| 7 | 202701021300-wolayita-decha-fc-sidama-bunna | 02.01 08.15 | 16.00 | %6.2 | Tutmadı |
| 8 | 202701021330-asd-sorrento-1945-us-salernitana | 02.01 07.15 | 16.30 | %6.1 | Tutmadı |
| 9 | 202701021230-dundee-dundee-utd | 02.01 07.15 | 15.30 | %6.1 | Tutmadı |
| 10 | 202701021500-falkirk-hibernian | 02.01 07.15 | 18.00 | %6.1 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %4.9 | Eksik |
| 2 | 202701021500-peterhead-ross-county | 02.01 07.15 | 18.00 | %4.2 | Eksik |
| 3 | 202701021255-dubai-united-fc-al-ain-fc | 02.01 07.15 | 15.55 | %4.2 | Tutmadı |
| 4 | 202701021255-united-fc-al-ain-2-2-2-2 | 02.01 11.18 | 15.55 | %4.2 | Eksik |
| 5 | 202701021255-al-dhafra-ssc-ajman-club | 02.01 07.15 | 15.55 | %4.1 | Tutmadı |
| 6 | 202701021500-braintree-town-fc-ebbsfleet-united-fc | 02.01 07.15 | 18.00 | %4.1 | Eksik |
| 7 | 202701021500-chesham-united-dorking-wanderers | 02.01 07.15 | 18.00 | %4.0 | Eksik |
| 8 | 202701021500-afc-totton-truro-city | 02.01 07.15 | 18.00 | %4.0 | Eksik |
| 9 | 202701021500-crusaders-fc-linfield-fc | 02.01 07.15 | 18.00 | %4.0 | Eksik |
| 10 | 202701021455-al-diraiyah-saudi-club-al-shabab-saudi-club | 02.01 07.15 | 17.55 | %3.9 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021300-esperance-sportive-de-tunis-club-athletic-bizertin | 02.01 07.15 | 16.00 | %22.4 | Eksik |
| 2 | 202701021500-stockport-burton-albion | 02.01 07.15 | 18.00 | %21.0 | Eksik |
| 3 | 202701021500-larne-fc-ballymena-united | 02.01 07.15 | 18.00 | %20.9 | Eksik |
| 4 | 202701021500-apoel-anorthosis-famagusta | 02.01 07.15 | 18.00 | %20.1 | Eksik |
| 5 | 202701021500-arsenal-ipswich | 02.01 07.15 | 18.00 | %20.1 | Eksik |
| 6 | 202701021330-spezia-calcio-us-grosseto | 02.01 07.15 | 16.30 | %19.6 | Tutmadı |
| 7 | 202701021500-coleraine-fc-carrick-rangers | 02.01 07.15 | 18.00 | %19.5 | Eksik |
| 8 | 202701021500-dungannon-swifts-limavady-united-fc | 02.01 07.15 | 18.00 | %19.2 | Eksik |
| 9 | 202701021500-south-shields-radcliffe-football-club | 02.01 07.15 | 18.00 | %19.2 | Eksik |
| 10 | 202701021530-real-madrid-castilla-ce-europa | 02.01 07.15 | 18.30 | %18.9 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021300-us-biskra-olympique-akbou | 02.01 07.15 | 16.00 | %24.8 | Tutmadı |
| 2 | 202701021300-as-marsa-stade-tunisien | 02.01 07.15 | 16.00 | %24.5 | Tutmadı |
| 3 | 202701021230-ethiopia-nigd-bank-sheger-ketema | 02.01 07.15 | 15.30 | %24.4 | Tutmadı |
| 4 | 202701021300-wolayita-decha-fc-sidama-bunna | 02.01 08.15 | 16.00 | %24.3 | Tuttu |
| 5 | 202701021300-es-metlaoui-sa-sakiet-eddaier | 02.01 09.16 | 16.00 | %24.1 | Tutmadı |
| 6 | 202701021300-mb-rouissat-mc-oran | 02.01 07.15 | 16.00 | %24.0 | Tutmadı |
| 7 | 202701021300-welwalo-adigrat-ethiopian-coffee-sport-club | 02.01 07.15 | 16.00 | %22.8 | Tutmadı |
| 8 | 202701021130-cagliari-calcio-genoa-cfc | 02.01 07.15 | 14.30 | %20.9 | Tutmadı |
| 9 | 202701021600-bnei-sakhnin-fc-hapoel-haifa-fc | 02.01 07.15 | 19.00 | %20.7 | Eksik |
| 10 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %20.2 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021500-crusaders-fc-linfield-fc | 02.01 07.15 | 18.00 | %21.2 | Eksik |
| 2 | 202701021500-stenhousemuir-partick | 02.01 07.15 | 18.00 | %21.0 | Eksik |
| 3 | 202701021255-dubai-united-fc-al-ain-fc | 02.01 07.15 | 15.55 | %21.0 | Tutmadı |
| 4 | 202701021255-united-fc-al-ain-2-2-2-2 | 02.01 11.18 | 15.55 | %21.0 | Eksik |
| 5 | 202701021300-olympique-beja-club-africain | 02.01 08.15 | 16.00 | %20.7 | Tuttu |
| 6 | 202701021500-peterhead-ross-county | 02.01 07.15 | 18.00 | %20.6 | Eksik |
| 7 | 202701021500-east-fife-hamilton | 02.01 07.15 | 18.00 | %19.6 | Eksik |
| 8 | 202701021500-afc-totton-truro-city | 02.01 07.15 | 18.00 | %19.2 | Eksik |
| 9 | 202701021300-rayo-vallecano-atletico-madrid | 02.01 07.15 | 16.00 | %19.1 | Tuttu |
| 10 | 202701021500-queens-park-ayr | 02.01 07.15 | 18.00 | %19.0 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %5.5 | Eksik |
| 2 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %4.7 | Eksik |
| 3 | 202701021500-farnham-town-walton-and-hersham-fc | 02.01 07.15 | 18.00 | %4.5 | Eksik |
| 4 | 202701021500-carlisle-solihull-moors | 02.01 07.15 | 18.00 | %4.4 | Eksik |
| 5 | 202701021500-torquay-united-farnborough-fc | 02.01 07.15 | 18.00 | %4.3 | Eksik |
| 6 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %4.3 | Eksik |
| 7 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %4.3 | Eksik |
| 8 | 202701021500-heart-of-midlothian-fc-kilmarnock-fc | 02.01 07.15 | 18.00 | %4.3 | Eksik |
| 9 | 202701021500-south-shields-radcliffe-football-club | 02.01 07.15 | 18.00 | %4.3 | Eksik |
| 10 | 202701021500-liverpool-coventry | 02.01 07.15 | 18.00 | %4.2 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021330-us-pianese-campobasso-fc | 02.01 07.15 | 16.30 | %6.1 | Tutmadı |
| 2 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %6.0 | Eksik |
| 3 | 202701021300-es-metlaoui-sa-sakiet-eddaier | 02.01 09.16 | 16.00 | %6.0 | Tutmadı |
| 4 | 202701021500-bedford-town-brackley-town | 02.01 10.17 | 18.00 | %6.0 | Eksik |
| 5 | 202701021300-us-biskra-olympique-akbou | 02.01 07.15 | 16.00 | %6.0 | Tutmadı |
| 6 | 202701021500-forfar-athletic-kelty-hearts | 02.01 07.15 | 18.00 | %5.9 | Eksik |
| 7 | 202701021300-wolayita-decha-fc-sidama-bunna | 02.01 08.15 | 16.00 | %5.9 | Tutmadı |
| 8 | 202701021230-dundee-dundee-utd | 02.01 07.15 | 15.30 | %5.9 | Tutmadı |
| 9 | 202701021330-asd-sorrento-1945-us-salernitana | 02.01 07.15 | 16.30 | %5.9 | Tutmadı |
| 10 | 202701021500-falkirk-hibernian | 02.01 07.15 | 18.00 | %5.9 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 119 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021500-peterhead-ross-county | 02.01 07.15 | 18.00 | %51.2 | Eksik |
| 2 | 202701021255-united-fc-al-ain-2-2-2-2 | 02.01 11.18 | 15.55 | %50.5 | Eksik |
| 3 | 202701021255-dubai-united-fc-al-ain-fc | 02.01 07.15 | 15.55 | %48.8 | Tutmadı |
| 4 | 202701021500-crusaders-fc-linfield-fc | 02.01 07.15 | 18.00 | %45.7 | Eksik |
| 5 | 202701021500-stenhousemuir-partick | 02.01 07.15 | 18.00 | %41.5 | Eksik |
| 6 | 202701021500-afc-totton-truro-city | 02.01 07.15 | 18.00 | %38.8 | Eksik |
| 7 | 202701021500-braintree-town-fc-ebbsfleet-united-fc | 02.01 07.15 | 18.00 | %37.8 | Eksik |
| 8 | 202701021500-afc-fylde-boreham-wood-fc | 02.01 07.15 | 18.00 | %36.0 | Eksik |
| 9 | 202701021300-rayo-vallecano-atletico-madrid | 02.01 07.15 | 16.00 | %35.6 | Tutmadı |
| 10 | 202701021500-greenock-morton-livingston | 02.01 07.15 | 18.00 | %35.4 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2027-01-02

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 22 | 22 | 1 | 18 / 21 | %85.7 | %65.4 – %95.0 | %81.7 | %41.7 | 0.0970 |
| MS 1 | 3 | 22 | 66 | 4 | 53 / 62 | %85.5 | %74.7 – %92.2 | %76.7 | %41.7 | 0.1369 |
| MS 1 | 5 | 22 | 110 | 6 | 76 / 104 | %73.1 | %63.8 – %80.7 | %70.7 | %41.7 | 0.1668 |
| MS 1 | 10 | 18 | 180 | 16 | 116 / 164 | %70.7 | %63.4 – %77.2 | %68.2 | %41.7 | 0.1756 |
| MS X | 1 | 22 | 22 | 3 | 9 / 19 | %47.4 | %27.3 – %68.3 | %32.9 | %26.8 | 0.2691 |
| MS X | 3 | 22 | 66 | 9 | 24 / 57 | %42.1 | %30.2 – %55.0 | %31.2 | %26.8 | 0.2533 |
| MS X | 5 | 22 | 110 | 15 | 39 / 95 | %41.1 | %31.7 – %51.1 | %29.8 | %26.8 | 0.2512 |
| MS X | 10 | 18 | 180 | 21 | 62 / 159 | %39.0 | %31.8 – %46.7 | %29.1 | %26.6 | 0.2450 |
| MS 2 | 1 | 22 | 22 | 2 | 16 / 20 | %80.0 | %58.4 – %91.9 | %77.6 | %31.5 | 0.1325 |
| MS 2 | 3 | 22 | 66 | 5 | 42 / 61 | %68.9 | %56.4 – %79.1 | %69.9 | %31.5 | 0.1664 |
| MS 2 | 5 | 22 | 110 | 10 | 59 / 100 | %59.0 | %49.2 – %68.1 | %63.2 | %31.5 | 0.1753 |
| MS 2 | 10 | 18 | 180 | 16 | 91 / 164 | %55.5 | %47.8 – %62.9 | %59.8 | %31.7 | 0.2097 |
| 2.5 Üst | 1 | 22 | 22 | 1 | 16 / 21 | %76.2 | %54.9 – %89.4 | %75.5 | %54.7 | 0.1875 |
| 2.5 Üst | 3 | 21 | 63 | 5 | 42 / 58 | %72.4 | %59.8 – %82.2 | %71.2 | %54.5 | 0.2022 |
| 2.5 Üst | 5 | 20 | 100 | 7 | 63 / 93 | %67.7 | %57.7 – %76.4 | %69.0 | %54.5 | 0.2167 |
| 2.5 Üst | 10 | 17 | 170 | 15 | 102 / 155 | %65.8 | %58.0 – %72.8 | %67.6 | %54.1 | 0.2195 |
| KG Var | 1 | 22 | 22 | 3 | 10 / 19 | %52.6 | %31.7 – %72.7 | %66.6 | %53.7 | 0.2684 |
| KG Var | 3 | 21 | 63 | 8 | 33 / 55 | %60.0 | %46.8 – %71.9 | %64.1 | %53.5 | 0.2346 |
| KG Var | 5 | 20 | 100 | 9 | 50 / 91 | %54.9 | %44.7 – %64.8 | %62.7 | %53.5 | 0.2533 |
| KG Var | 10 | 17 | 170 | 17 | 96 / 153 | %62.7 | %54.9 – %70.0 | %61.9 | %53.5 | 0.2367 |
| 2.5 Üst & KG Var | 1 | 22 | 22 | 3 | 11 / 19 | %57.9 | %36.3 – %76.9 | %57.4 | %40.6 | 0.2466 |
| 2.5 Üst & KG Var | 3 | 21 | 63 | 7 | 29 / 56 | %51.8 | %39.0 – %64.3 | %54.7 | %40.4 | 0.2527 |
| 2.5 Üst & KG Var | 5 | 20 | 100 | 9 | 44 / 91 | %48.4 | %38.4 – %58.5 | %53.2 | %40.4 | 0.2553 |
| 2.5 Üst & KG Var | 10 | 17 | 170 | 16 | 78 / 154 | %50.6 | %42.8 – %58.4 | %52.4 | %40.1 | 0.2529 |
| MS 1 & 2.5 Üst | 1 | 22 | 22 | 1 | 14 / 21 | %66.7 | %45.4 – %82.8 | %59.3 | %24.9 | 0.2271 |
| MS 1 & 2.5 Üst | 3 | 21 | 63 | 4 | 32 / 59 | %54.2 | %41.7 – %66.3 | %52.4 | %25.0 | 0.2350 |
| MS 1 & 2.5 Üst | 5 | 20 | 100 | 6 | 46 / 94 | %48.9 | %39.1 – %58.9 | %48.7 | %25.0 | 0.2313 |
| MS 1 & 2.5 Üst | 10 | 17 | 170 | 16 | 66 / 154 | %42.9 | %35.3 – %50.8 | %45.6 | %24.5 | 0.2156 |
| MS X & 2.5 Üst | 1 | 22 | 22 | 3 | 4 / 19 | %21.1 | %8.5 – %43.3 | %10.3 | %8.2 | 0.1762 |
| MS X & 2.5 Üst | 3 | 21 | 63 | 8 | 6 / 55 | %10.9 | %5.1 – %21.8 | %9.5 | %8.0 | 0.0960 |
| MS X & 2.5 Üst | 5 | 20 | 100 | 9 | 11 / 91 | %12.1 | %6.9 – %20.4 | %9.1 | %8.1 | 0.1057 |
| MS X & 2.5 Üst | 10 | 17 | 170 | 18 | 18 / 152 | %11.8 | %7.6 – %17.9 | %8.7 | %8.1 | 0.1039 |
| MS 2 & 2.5 Üst | 1 | 22 | 22 | 1 | 16 / 21 | %76.2 | %54.9 – %89.4 | %54.0 | %21.6 | 0.2251 |
| MS 2 & 2.5 Üst | 3 | 21 | 63 | 4 | 30 / 59 | %50.8 | %38.4 – %63.2 | %46.9 | %21.5 | 0.1927 |
| MS 2 & 2.5 Üst | 5 | 20 | 100 | 6 | 45 / 94 | %47.9 | %38.1 – %57.9 | %42.3 | %21.4 | 0.1988 |
| MS 2 & 2.5 Üst | 10 | 17 | 170 | 15 | 65 / 155 | %41.9 | %34.5 – %49.8 | %37.8 | %21.5 | 0.2031 |
| İY 1 | 1 | 22 | 22 | 1 | 16 / 21 | %76.2 | %54.9 – %89.4 | %63.7 | %36.9 | 0.1888 |
| İY 1 | 3 | 22 | 66 | 4 | 42 / 62 | %67.7 | %55.4 – %78.0 | %58.5 | %36.9 | 0.2319 |
| İY 1 | 5 | 22 | 110 | 6 | 62 / 104 | %59.6 | %50.0 – %68.5 | %53.7 | %36.9 | 0.2268 |
| İY 1 | 10 | 18 | 180 | 15 | 94 / 165 | %57.0 | %49.3 – %64.3 | %51.5 | %36.8 | 0.2305 |
| İY X | 1 | 22 | 22 | 3 | 10 / 19 | %52.6 | %31.7 – %72.7 | %48.7 | %36.2 | 0.2312 |
| İY X | 3 | 22 | 66 | 9 | 34 / 57 | %59.6 | %46.7 – %71.4 | %46.9 | %36.2 | 0.2462 |
| İY X | 5 | 22 | 110 | 18 | 46 / 92 | %50.0 | %40.0 – %60.0 | %45.5 | %36.2 | 0.2422 |
| İY X | 10 | 18 | 180 | 26 | 71 / 154 | %46.1 | %38.4 – %54.0 | %44.5 | %36.1 | 0.2380 |
| İY 2 | 1 | 22 | 22 | 2 | 15 / 20 | %75.0 | %53.1 – %88.8 | %59.5 | %27.0 | 0.1621 |
| İY 2 | 3 | 22 | 66 | 5 | 36 / 61 | %59.0 | %46.5 – %70.5 | %52.2 | %27.0 | 0.2050 |
| İY 2 | 5 | 22 | 110 | 11 | 49 / 99 | %49.5 | %39.9 – %59.2 | %47.1 | %27.0 | 0.2048 |
| İY 2 | 10 | 18 | 180 | 18 | 75 / 162 | %46.3 | %38.8 – %54.0 | %44.4 | %27.1 | 0.2176 |
| İY 1.5 Üst | 1 | 22 | 22 | 1 | 11 / 21 | %52.4 | %32.4 – %71.7 | %53.3 | %35.4 | 0.2447 |
| İY 1.5 Üst | 3 | 21 | 63 | 4 | 31 / 59 | %52.5 | %40.0 – %64.7 | %49.5 | %35.5 | 0.2457 |
| İY 1.5 Üst | 5 | 20 | 100 | 7 | 46 / 93 | %49.5 | %39.5 – %59.4 | %47.7 | %35.7 | 0.2552 |
| İY 1.5 Üst | 10 | 17 | 170 | 16 | 64 / 154 | %41.6 | %34.1 – %49.5 | %46.5 | %35.1 | 0.2387 |
| İY KG Var | 1 | 22 | 22 | 3 | 4 / 19 | %21.1 | %8.5 – %43.3 | %28.5 | %17.8 | 0.1651 |
| İY KG Var | 3 | 21 | 63 | 8 | 18 / 55 | %32.7 | %21.8 – %45.9 | %27.0 | %17.9 | 0.2288 |
| İY KG Var | 5 | 20 | 100 | 10 | 22 / 90 | %24.4 | %16.7 – %34.2 | %26.2 | %17.9 | 0.1834 |
| İY KG Var | 10 | 17 | 170 | 17 | 37 / 153 | %24.2 | %18.1 – %31.5 | %25.6 | %17.7 | 0.1816 |
| İki Yarıda KG Var | 1 | 22 | 22 | 3 | 2 / 19 | %10.5 | %2.9 – %31.4 | %11.2 | %5.3 | 0.0898 |
| İki Yarıda KG Var | 3 | 21 | 63 | 8 | 7 / 55 | %12.7 | %6.3 – %24.0 | %10.1 | %5.3 | 0.1122 |
| İki Yarıda KG Var | 5 | 20 | 100 | 10 | 8 / 90 | %8.9 | %4.6 – %16.6 | %9.5 | %5.3 | 0.0809 |
| İki Yarıda KG Var | 10 | 17 | 170 | 17 | 11 / 153 | %7.2 | %4.1 – %12.4 | %9.0 | %5.5 | 0.0674 |
| 5.5 Üst | 1 | 22 | 22 | 1 | 6 / 21 | %28.6 | %13.8 – %50.0 | %21.0 | %9.0 | 0.2073 |
| 5.5 Üst | 3 | 21 | 63 | 5 | 13 / 58 | %22.4 | %13.6 – %34.7 | %17.5 | %9.0 | 0.1699 |
| 5.5 Üst | 5 | 20 | 100 | 7 | 18 / 93 | %19.4 | %12.6 – %28.5 | %15.8 | %9.1 | 0.1505 |
| 5.5 Üst | 10 | 17 | 170 | 15 | 27 / 155 | %17.4 | %12.3 – %24.2 | %14.5 | %9.1 | 0.1419 |
| İY 1 & İY 1.5 Üst | 1 | 14 | 14 | 1 | 6 / 13 | %46.2 | %23.2 – %70.9 | %30.2 | %13.6 | 0.2544 |
| İY 1 & İY 1.5 Üst | 3 | 13 | 39 | 4 | 9 / 35 | %25.7 | %14.2 – %42.1 | %24.8 | %13.8 | 0.1764 |
| İY 1 & İY 1.5 Üst | 5 | 12 | 60 | 7 | 12 / 53 | %22.6 | %13.5 – %35.5 | %22.6 | %13.9 | 0.1632 |
| İY 1 & İY 1.5 Üst | 10 | 9 | 90 | 16 | 17 / 74 | %23.0 | %14.9 – %33.7 | %21.1 | %12.5 | 0.1711 |
| İY X & İY 1.5 Üst | 1 | 14 | 14 | 1 | 0 / 13 | %0.0 | %0.0 – %22.8 | %14.0 | %9.5 | 0.0196 |
| İY X & İY 1.5 Üst | 3 | 13 | 39 | 6 | 3 / 33 | %9.1 | %3.1 – %23.6 | %13.2 | %9.6 | 0.0864 |
| İY X & İY 1.5 Üst | 5 | 12 | 60 | 8 | 3 / 52 | %5.8 | %2.0 – %15.6 | %12.8 | %9.7 | 0.0604 |
| İY X & İY 1.5 Üst | 10 | 9 | 90 | 14 | 9 / 76 | %11.8 | %6.4 – %21.0 | %12.7 | %9.5 | 0.1055 |
| İY 2 & İY 1.5 Üst | 1 | 14 | 14 | 1 | 5 / 13 | %38.5 | %17.7 – %64.5 | %24.9 | %12.7 | 0.2100 |
| İY 2 & İY 1.5 Üst | 3 | 13 | 39 | 4 | 10 / 35 | %28.6 | %16.3 – %45.1 | %20.3 | %12.8 | 0.1872 |
| İY 2 & İY 1.5 Üst | 5 | 12 | 60 | 5 | 15 / 55 | %27.3 | %17.3 – %40.2 | %17.8 | %13.0 | 0.1838 |
| İY 2 & İY 1.5 Üst | 10 | 9 | 90 | 15 | 18 / 75 | %24.0 | %15.8 – %34.8 | %16.2 | %13.0 | 0.1700 |
| İY/MS 1/1 | 1 | 22 | 22 | 1 | 15 / 21 | %71.4 | %50.0 – %86.2 | %60.4 | %27.1 | 0.1920 |
| İY/MS 1/1 | 3 | 22 | 66 | 4 | 40 / 62 | %64.5 | %52.1 – %75.3 | %54.5 | %27.1 | 0.2456 |
| İY/MS 1/1 | 5 | 22 | 110 | 6 | 58 / 104 | %55.8 | %46.2 – %64.9 | %49.0 | %27.1 | 0.2318 |
| İY/MS 1/1 | 10 | 18 | 180 | 15 | 82 / 165 | %49.7 | %42.2 – %57.2 | %46.3 | %26.9 | 0.2288 |
| İY/MS 1/0 | 1 | 22 | 22 | 2 | 2 / 20 | %10.0 | %2.8 – %30.1 | %6.2 | %6.4 | 0.0912 |
| İY/MS 1/0 | 3 | 22 | 66 | 9 | 4 / 57 | %7.0 | %2.8 – %16.7 | %6.1 | %6.4 | 0.0652 |
| İY/MS 1/0 | 5 | 22 | 110 | 12 | 7 / 98 | %7.1 | %3.5 – %14.0 | %6.0 | %6.4 | 0.0664 |
| İY/MS 1/0 | 10 | 18 | 180 | 23 | 11 / 157 | %7.0 | %4.0 – %12.1 | %6.0 | %6.4 | 0.0653 |
| İY/MS 1/2 | 1 | 22 | 22 | 4 | 2 / 18 | %11.1 | %3.1 – %32.8 | %4.5 | %3.4 | 0.1023 |
| İY/MS 1/2 | 3 | 22 | 66 | 9 | 2 / 57 | %3.5 | %1.0 – %11.9 | %4.1 | %3.4 | 0.0334 |
| İY/MS 1/2 | 5 | 22 | 110 | 12 | 3 / 98 | %3.1 | %1.0 – %8.6 | %3.8 | %3.4 | 0.0293 |
| İY/MS 1/2 | 10 | 18 | 180 | 19 | 5 / 161 | %3.1 | %1.3 – %7.1 | %3.8 | %3.5 | 0.0299 |
| İY/MS 0/1 | 1 | 22 | 22 | 2 | 4 / 20 | %20.0 | %8.1 – %41.6 | %20.8 | %12.0 | 0.1587 |
| İY/MS 0/1 | 3 | 22 | 66 | 6 | 13 / 60 | %21.7 | %13.1 – %33.6 | %20.0 | %12.0 | 0.1685 |
| İY/MS 0/1 | 5 | 22 | 110 | 11 | 17 / 99 | %17.2 | %11.0 – %25.8 | %19.0 | %12.0 | 0.1395 |
| İY/MS 0/1 | 10 | 18 | 180 | 19 | 30 / 161 | %18.6 | %13.4 – %25.4 | %18.7 | %12.4 | 0.1503 |
| İY/MS 0/0 | 1 | 22 | 22 | 2 | 6 / 20 | %30.0 | %14.5 – %51.9 | %21.9 | %14.5 | 0.2092 |
| İY/MS 0/0 | 3 | 22 | 66 | 8 | 19 / 58 | %32.8 | %22.1 – %45.6 | %20.2 | %14.5 | 0.2342 |
| İY/MS 0/0 | 5 | 22 | 110 | 16 | 25 / 94 | %26.6 | %18.7 – %36.3 | %18.9 | %14.5 | 0.1983 |
| İY/MS 0/0 | 10 | 18 | 180 | 26 | 29 / 154 | %18.8 | %13.4 – %25.7 | %18.1 | %14.1 | 0.1478 |
| İY/MS 0/2 | 1 | 22 | 22 | 1 | 3 / 21 | %14.3 | %5.0 – %34.6 | %21.2 | %9.6 | 0.1294 |
| İY/MS 0/2 | 3 | 22 | 66 | 5 | 11 / 61 | %18.0 | %10.4 – %29.5 | %19.7 | %9.6 | 0.1483 |
| İY/MS 0/2 | 5 | 22 | 110 | 10 | 17 / 100 | %17.0 | %10.9 – %25.5 | %18.4 | %9.6 | 0.1406 |
| İY/MS 0/2 | 10 | 18 | 180 | 21 | 23 / 159 | %14.5 | %9.8 – %20.8 | %18.1 | %9.6 | 0.1235 |
| İY/MS 2/1 | 1 | 22 | 22 | 1 | 0 / 21 | %0.0 | %0.0 – %15.5 | %4.3 | %2.8 | 0.0019 |
| İY/MS 2/1 | 3 | 22 | 66 | 4 | 2 / 62 | %3.2 | %0.9 – %11.0 | %4.1 | %2.8 | 0.0319 |
| İY/MS 2/1 | 5 | 22 | 110 | 8 | 5 / 102 | %4.9 | %2.1 – %11.0 | %3.9 | %2.8 | 0.0473 |
| İY/MS 2/1 | 10 | 18 | 180 | 18 | 4 / 162 | %2.5 | %1.0 – %6.2 | %3.9 | %2.6 | 0.0243 |
| İY/MS 2/0 | 1 | 22 | 22 | 2 | 1 / 20 | %5.0 | %0.9 – %23.6 | %6.0 | %5.6 | 0.0474 |
| İY/MS 2/0 | 3 | 22 | 66 | 8 | 4 / 58 | %6.9 | %2.7 – %16.4 | %5.9 | %5.6 | 0.0641 |
| İY/MS 2/0 | 5 | 22 | 110 | 12 | 7 / 98 | %7.1 | %3.5 – %14.0 | %5.8 | %5.6 | 0.0661 |
| İY/MS 2/0 | 10 | 18 | 180 | 23 | 11 / 157 | %7.0 | %4.0 – %12.1 | %5.8 | %5.8 | 0.0653 |
| İY/MS 2/2 | 1 | 22 | 22 | 2 | 14 / 20 | %70.0 | %48.1 – %85.5 | %55.6 | %18.5 | 0.1777 |
| İY/MS 2/2 | 3 | 22 | 66 | 5 | 32 / 61 | %52.5 | %40.2 – %64.5 | %47.5 | %18.5 | 0.2066 |
| İY/MS 2/2 | 5 | 22 | 110 | 11 | 40 / 99 | %40.4 | %31.3 – %50.3 | %41.7 | %18.5 | 0.1860 |
| İY/MS 2/2 | 10 | 18 | 180 | 19 | 61 / 161 | %37.9 | %30.8 – %45.6 | %38.4 | %18.6 | 0.2019 |

### 2027-01-02 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %75.1 | Eksik |
| 2 | 202701022030-sporting-santa-clara | 02.01 12.18 | 23.30 | %71.4 | Eksik |
| 3 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %67.9 | Eksik |
| 4 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %67.5 | Eksik |
| 5 | 202701022000-toulouse-angers | 02.01 12.18 | 23.00 | %65.1 | Eksik |
| 6 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %64.8 | Eksik |
| 7 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %64.5 | Eksik |
| 8 | 202701021530-real-madrid-castilla-ce-europa | 02.01 07.15 | 18.30 | %60.3 | Eksik |
| 9 | 202701022000-lorient-aj-auxerre | 02.01 12.18 | 23.00 | %58.9 | Eksik |
| 10 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %58.3 | Eksik |

</details>

<details><summary>MS X • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-ir-tanger-cod-meknes | 02.01 12.18 | 23.00 | %34.5 | Eksik |
| 2 | 202701021800-wydad-sportif-temara-difaa-hassani-el-jadida | 02.01 12.18 | 21.00 | %32.8 | Eksik |
| 3 | 202701021600-bnei-sakhnin-fc-hapoel-haifa-fc | 02.01 07.15 | 19.00 | %32.3 | Eksik |
| 4 | 202701021800-grenoble-foot-38-sochaux-montbeliard | 02.01 12.18 | 21.00 | %31.9 | Eksik |
| 5 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %31.0 | Eksik |
| 6 | 202701022000-granada-almeria | 02.01 12.18 | 23.00 | %30.9 | Eksik |
| 7 | 202701021630-gimnastic-de-tarragona-cf-rayo-majadahonda | 02.01 12.18 | 19.30 | %30.8 | Eksik |
| 8 | 202701021630-ss-monopoli-altamura-societa-sportiva-srl | 02.01 08.15 | 19.30 | %29.6 | Eksik |
| 9 | 202701021515-levante-ud-valencia | 02.01 07.15 | 18.15 | %29.6 | Eksik |
| 10 | 202701021800-dijon-fco-nantes | 02.01 12.18 | 21.00 | %29.1 | Eksik |

</details>

<details><summary>MS 2 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %82.1 | Eksik |
| 2 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %58.5 | Eksik |
| 3 | 202701021945-monza-ac-milan | 02.01 12.18 | 22.45 | %51.2 | Eksik |
| 4 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %49.6 | Eksik |
| 5 | 202701022000-hercules-de-alicante-cf-ad-alcorcon | 02.01 12.18 | 23.00 | %48.5 | Eksik |
| 6 | 202701021745-unionistas-de-salamanca-cf-ud-logrones | 02.01 12.18 | 20.45 | %48.3 | Eksik |
| 7 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %43.5 | Eksik |
| 8 | 202701021700-nea-salamis-ael-limassol | 02.01 12.18 | 20.00 | %41.4 | Eksik |
| 9 | 202701021800-clermont-foot-63-pau-fc | 02.01 12.18 | 21.00 | %38.3 | Eksik |
| 10 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %38.1 | Eksik |

</details>

<details><summary>2.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %82.8 | Eksik |
| 2 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %78.6 | Eksik |
| 3 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %73.5 | Eksik |
| 4 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %66.2 | Eksik |
| 5 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %66.0 | Eksik |
| 6 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %64.0 | Eksik |
| 7 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %61.8 | Eksik |
| 8 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %60.5 | Eksik |
| 9 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %60.1 | Eksik |
| 10 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %60.0 | Eksik |

</details>

<details><summary>KG Var • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %72.7 | Eksik |
| 2 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %64.3 | Eksik |
| 3 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %63.5 | Eksik |
| 4 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %62.8 | Eksik |
| 5 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %60.9 | Eksik |
| 6 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %60.1 | Eksik |
| 7 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %59.9 | Eksik |
| 8 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %58.5 | Eksik |
| 9 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %58.5 | Eksik |
| 10 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %58.2 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %67.8 | Eksik |
| 2 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %54.1 | Eksik |
| 3 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %53.9 | Eksik |
| 4 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %53.4 | Eksik |
| 5 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %52.5 | Eksik |
| 6 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %51.6 | Eksik |
| 7 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %50.5 | Eksik |
| 8 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %50.4 | Eksik |
| 9 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %48.8 | Eksik |
| 10 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %48.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %59.6 | Eksik |
| 2 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %59.5 | Eksik |
| 3 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %49.9 | Eksik |
| 4 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %47.6 | Eksik |
| 5 | 202701022030-sporting-santa-clara | 02.01 12.18 | 23.30 | %47.4 | Eksik |
| 6 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %44.8 | Eksik |
| 7 | 202701022000-toulouse-angers | 02.01 12.18 | 23.00 | %43.6 | Eksik |
| 8 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %40.4 | Eksik |
| 9 | 202701021530-real-madrid-castilla-ce-europa | 02.01 07.15 | 18.30 | %37.5 | Eksik |
| 10 | 202701021800-glentoran-fc-cliftonville-fc | 02.01 12.18 | 21.00 | %34.0 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %10.4 | Eksik |
| 2 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %10.2 | Eksik |
| 3 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %10.0 | Eksik |
| 4 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %9.9 | Eksik |
| 5 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %9.2 | Eksik |
| 6 | 202701022000-as-monaco-nice | 02.01 12.18 | 23.00 | %8.2 | Eksik |
| 7 | 202701021630-cosenza-calcio-audace-cerignola | 02.01 08.15 | 19.30 | %8.0 | Eksik |
| 8 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %7.9 | Eksik |
| 9 | 202701021800-usl-dunkerque-us-boulogne | 02.01 12.18 | 21.00 | %7.9 | Eksik |
| 10 | 202701022000-granada-almeria | 02.01 12.18 | 23.00 | %7.9 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %68.7 | Eksik |
| 2 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %40.4 | Eksik |
| 3 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %36.1 | Eksik |
| 4 | 202701021945-monza-ac-milan | 02.01 12.18 | 22.45 | %31.4 | Eksik |
| 5 | 202701021745-unionistas-de-salamanca-cf-ud-logrones | 02.01 12.18 | 20.45 | %28.7 | Eksik |
| 6 | 202701022000-hercules-de-alicante-cf-ad-alcorcon | 02.01 12.18 | 23.00 | %28.5 | Eksik |
| 7 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %25.1 | Eksik |
| 8 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %24.4 | Eksik |
| 9 | 202701021700-nea-salamis-ael-limassol | 02.01 12.18 | 20.00 | %24.3 | Eksik |
| 10 | 202701021800-clermont-foot-63-pau-fc | 02.01 12.18 | 21.00 | %21.5 | Eksik |

</details>

<details><summary>İY 1 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %56.9 | Eksik |
| 2 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %53.6 | Eksik |
| 3 | 202701022030-sporting-santa-clara | 02.01 12.18 | 23.30 | %52.0 | Eksik |
| 4 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %50.8 | Eksik |
| 5 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %48.8 | Eksik |
| 6 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %48.3 | Eksik |
| 7 | 202701022000-toulouse-angers | 02.01 12.18 | 23.00 | %47.9 | Eksik |
| 8 | 202701021530-real-madrid-castilla-ce-europa | 02.01 07.15 | 18.30 | %44.3 | Eksik |
| 9 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %44.1 | Eksik |
| 10 | 202701022000-lorient-aj-auxerre | 02.01 12.18 | 23.00 | %42.0 | Eksik |

</details>

<details><summary>İY X • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-ir-tanger-cod-meknes | 02.01 12.18 | 23.00 | %51.3 | Eksik |
| 2 | 202701021800-wydad-sportif-temara-difaa-hassani-el-jadida | 02.01 12.18 | 21.00 | %48.7 | Eksik |
| 3 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %47.5 | Eksik |
| 4 | 202701021600-bnei-sakhnin-fc-hapoel-haifa-fc | 02.01 07.15 | 19.00 | %47.2 | Eksik |
| 5 | 202701021800-grenoble-foot-38-sochaux-montbeliard | 02.01 12.18 | 21.00 | %47.0 | Eksik |
| 6 | 202701021800-rca-zemamra-moghreb-athletic-tetouan | 02.01 12.18 | 21.00 | %46.9 | Eksik |
| 7 | 202701021630-gimnastic-de-tarragona-cf-rayo-majadahonda | 02.01 12.18 | 19.30 | %46.7 | Eksik |
| 8 | 202701021630-ss-monopoli-altamura-societa-sportiva-srl | 02.01 08.15 | 19.30 | %45.6 | Eksik |
| 9 | 202701021600-hus-agadir-us-amal-tiznit | 02.01 07.15 | 19.00 | %44.4 | Eksik |
| 10 | 202701021745-rc-deportivo-fabril-pontevedra-cf | 02.01 12.18 | 20.45 | %44.3 | Eksik |

</details>

<details><summary>İY 2 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %62.1 | Eksik |
| 2 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %43.0 | Eksik |
| 3 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %38.4 | Eksik |
| 4 | 202701021945-monza-ac-milan | 02.01 12.18 | 22.45 | %37.2 | Eksik |
| 5 | 202701022000-hercules-de-alicante-cf-ad-alcorcon | 02.01 12.18 | 23.00 | %35.4 | Eksik |
| 6 | 202701021745-unionistas-de-salamanca-cf-ud-logrones | 02.01 12.18 | 20.45 | %35.3 | Eksik |
| 7 | 202701021700-nea-salamis-ael-limassol | 02.01 12.18 | 20.00 | %31.3 | Eksik |
| 8 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %30.8 | Eksik |
| 9 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %30.6 | Eksik |
| 10 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %30.0 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %60.1 | Eksik |
| 2 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %54.4 | Eksik |
| 3 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %51.3 | Eksik |
| 4 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %45.1 | Eksik |
| 5 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %44.9 | Eksik |
| 6 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %42.6 | Eksik |
| 7 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %41.7 | Eksik |
| 8 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %40.7 | Eksik |
| 9 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %39.9 | Eksik |
| 10 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %39.8 | Eksik |

</details>

<details><summary>İY KG Var • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %35.4 | Eksik |
| 2 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %26.1 | Eksik |
| 3 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %25.9 | Eksik |
| 4 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %25.6 | Eksik |
| 5 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %25.2 | Eksik |
| 6 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %24.7 | Eksik |
| 7 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %24.6 | Eksik |
| 8 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %24.0 | Eksik |
| 9 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %23.2 | Eksik |
| 10 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %22.6 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %16.5 | Eksik |
| 2 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %9.4 | Eksik |
| 3 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %9.0 | Eksik |
| 4 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %9.0 | Eksik |
| 5 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %8.4 | Eksik |
| 6 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %8.4 | Eksik |
| 7 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %8.3 | Eksik |
| 8 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %7.8 | Eksik |
| 9 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %7.6 | Eksik |
| 10 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %7.2 | Eksik |

</details>

<details><summary>5.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %28.8 | Eksik |
| 2 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %22.3 | Eksik |
| 3 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %17.9 | Eksik |
| 4 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %12.4 | Eksik |
| 5 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %12.2 | Eksik |
| 6 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %10.9 | Eksik |
| 7 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %9.9 | Eksik |
| 8 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %9.2 | Eksik |
| 9 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %9.1 | Eksik |
| 10 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %8.7 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %35.3 | Eksik |
| 2 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %33.8 | Eksik |
| 3 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %27.1 | Eksik |
| 4 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %25.6 | Eksik |
| 5 | 202701022030-sporting-santa-clara | 02.01 12.18 | 23.30 | %25.2 | Eksik |
| 6 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %23.7 | Eksik |
| 7 | 202701022000-toulouse-angers | 02.01 12.18 | 23.00 | %22.7 | Eksik |
| 8 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %20.8 | Eksik |
| 9 | 202701021530-real-madrid-castilla-ce-europa | 02.01 07.15 | 18.30 | %19.2 | Eksik |
| 10 | 202701021800-glentoran-fc-cliftonville-fc | 02.01 12.18 | 21.00 | %17.3 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %15.0 | Eksik |
| 2 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %13.9 | Eksik |
| 3 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %13.9 | Eksik |
| 4 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %13.7 | Eksik |
| 5 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %13.2 | Eksik |
| 6 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %12.6 | Eksik |
| 7 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %12.4 | Eksik |
| 8 | 202701021630-cosenza-calcio-audace-cerignola | 02.01 08.15 | 19.30 | %12.4 | Eksik |
| 9 | 202701022000-as-monaco-nice | 02.01 12.18 | 23.00 | %12.3 | Eksik |
| 10 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %12.3 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 44 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %39.1 | Eksik |
| 2 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %20.5 | Eksik |
| 3 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %18.5 | Eksik |
| 4 | 202701021945-monza-ac-milan | 02.01 12.18 | 22.45 | %15.2 | Eksik |
| 5 | 202701021745-unionistas-de-salamanca-cf-ud-logrones | 02.01 12.18 | 20.45 | %13.9 | Eksik |
| 6 | 202701022000-hercules-de-alicante-cf-ad-alcorcon | 02.01 12.18 | 23.00 | %13.8 | Eksik |
| 7 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %12.7 | Eksik |
| 8 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %12.6 | Eksik |
| 9 | 202701021700-nea-salamis-ael-limassol | 02.01 12.18 | 20.00 | %11.7 | Eksik |
| 10 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %10.7 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %52.0 | Eksik |
| 2 | 202701022030-sporting-santa-clara | 02.01 12.18 | 23.30 | %47.2 | Eksik |
| 3 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %46.7 | Eksik |
| 4 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %44.9 | Eksik |
| 5 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %42.4 | Eksik |
| 6 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %42.2 | Eksik |
| 7 | 202701022000-toulouse-angers | 02.01 12.18 | 23.00 | %42.1 | Eksik |
| 8 | 202701021530-real-madrid-castilla-ce-europa | 02.01 07.15 | 18.30 | %38.0 | Eksik |
| 9 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %36.9 | Eksik |
| 10 | 202701022000-lorient-aj-auxerre | 02.01 12.18 | 23.00 | %36.1 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %6.6 | Eksik |
| 2 | 202701022000-granada-almeria | 02.01 12.18 | 23.00 | %6.4 | Eksik |
| 3 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %6.3 | Eksik |
| 4 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %6.2 | Eksik |
| 5 | 202701021800-usl-dunkerque-us-boulogne | 02.01 12.18 | 21.00 | %6.2 | Eksik |
| 6 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %6.1 | Eksik |
| 7 | 202701021515-levante-ud-valencia | 02.01 07.15 | 18.15 | %6.1 | Eksik |
| 8 | 202701021630-cosenza-calcio-audace-cerignola | 02.01 08.15 | 19.30 | %6.1 | Eksik |
| 9 | 202701021800-dijon-fco-nantes | 02.01 12.18 | 21.00 | %6.1 | Eksik |
| 10 | 202701022000-as-monaco-nice | 02.01 12.18 | 23.00 | %6.0 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %4.7 | Eksik |
| 2 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %4.1 | Eksik |
| 3 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %4.0 | Eksik |
| 4 | 202701021945-monza-ac-milan | 02.01 12.18 | 22.45 | %3.4 | Eksik |
| 5 | 202701021745-unionistas-de-salamanca-cf-ud-logrones | 02.01 12.18 | 20.45 | %3.2 | Eksik |
| 6 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %3.1 | Eksik |
| 7 | 202701022000-hercules-de-alicante-cf-ad-alcorcon | 02.01 12.18 | 23.00 | %3.1 | Eksik |
| 8 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %3.1 | Eksik |
| 9 | 202701021700-nea-salamis-ael-limassol | 02.01 12.18 | 20.00 | %2.9 | Eksik |
| 10 | 202701021630-cosenza-calcio-audace-cerignola | 02.01 08.15 | 19.30 | %2.7 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022030-sporting-santa-clara | 02.01 12.18 | 23.30 | %20.5 | Eksik |
| 2 | 202701021800-rca-zemamra-moghreb-athletic-tetouan | 02.01 12.18 | 21.00 | %20.0 | Eksik |
| 3 | 202701022000-lorient-aj-auxerre | 02.01 12.18 | 23.00 | %19.8 | Eksik |
| 4 | 202701022000-toulouse-angers | 02.01 12.18 | 23.00 | %19.3 | Eksik |
| 5 | 202701021530-real-madrid-castilla-ce-europa | 02.01 07.15 | 18.30 | %18.9 | Eksik |
| 6 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %18.7 | Eksik |
| 7 | 202701021600-hus-agadir-us-amal-tiznit | 02.01 07.15 | 19.00 | %18.5 | Eksik |
| 8 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %18.4 | Eksik |
| 9 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %18.3 | Eksik |
| 10 | 202701021515-girona-fc-ce-sabadell-fc | 02.01 07.15 | 18.15 | %17.9 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-ir-tanger-cod-meknes | 02.01 12.18 | 23.00 | %23.8 | Eksik |
| 2 | 202701021800-wydad-sportif-temara-difaa-hassani-el-jadida | 02.01 12.18 | 21.00 | %21.7 | Eksik |
| 3 | 202701021600-bnei-sakhnin-fc-hapoel-haifa-fc | 02.01 07.15 | 19.00 | %20.7 | Eksik |
| 4 | 202701021800-grenoble-foot-38-sochaux-montbeliard | 02.01 12.18 | 21.00 | %20.4 | Eksik |
| 5 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %20.2 | Eksik |
| 6 | 202701021630-gimnastic-de-tarragona-cf-rayo-majadahonda | 02.01 12.18 | 19.30 | %19.9 | Eksik |
| 7 | 202701021800-rca-zemamra-moghreb-athletic-tetouan | 02.01 12.18 | 21.00 | %19.5 | Eksik |
| 8 | 202701021630-ss-monopoli-altamura-societa-sportiva-srl | 02.01 08.15 | 19.30 | %19.1 | Eksik |
| 9 | 202701022000-granada-almeria | 02.01 12.18 | 23.00 | %18.3 | Eksik |
| 10 | 202701021600-hus-agadir-us-amal-tiznit | 02.01 07.15 | 19.00 | %18.0 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %18.9 | Eksik |
| 2 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %18.2 | Eksik |
| 3 | 202701021945-monza-ac-milan | 02.01 12.18 | 22.45 | %17.7 | Eksik |
| 4 | 202701022000-hercules-de-alicante-cf-ad-alcorcon | 02.01 12.18 | 23.00 | %17.2 | Eksik |
| 5 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %17.1 | Eksik |
| 6 | 202701021745-unionistas-de-salamanca-cf-ud-logrones | 02.01 12.18 | 20.45 | %17.1 | Eksik |
| 7 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %15.5 | Eksik |
| 8 | 202701021700-nea-salamis-ael-limassol | 02.01 12.18 | 20.00 | %15.1 | Eksik |
| 9 | 202701021800-clermont-foot-63-pau-fc | 02.01 12.18 | 21.00 | %14.4 | Eksik |
| 10 | 202701022000-ir-tanger-cod-meknes | 02.01 12.18 | 23.00 | %13.4 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021700-roma-frosinone | 02.01 08.15 | 20.00 | %5.5 | Eksik |
| 2 | 202701021630-al-qadisiyah-saudi-club-al-khaleej-saudi-club | 02.01 08.15 | 19.30 | %4.7 | Eksik |
| 3 | 202701021545-al-wasl-fc-al-nasr-dubai-csc | 02.01 07.15 | 18.45 | %4.3 | Eksik |
| 4 | 202701021600-al-wasl-al-nasr-uae | 02.01 11.18 | 19.00 | %4.3 | Eksik |
| 5 | 202701021530-maccabi-netanya-fc-hapoel-ramat-gan-givatayim-fc | 02.01 07.15 | 18.30 | %3.9 | Eksik |
| 6 | 202701021730-real-sociedad-osasuna | 02.01 12.18 | 20.30 | %3.9 | Eksik |
| 7 | 202701022000-toulouse-angers | 02.01 12.18 | 23.00 | %3.8 | Eksik |
| 8 | 202701022030-sporting-santa-clara | 02.01 12.18 | 23.30 | %3.7 | Eksik |
| 9 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %3.6 | Eksik |
| 10 | 202701021800-glentoran-fc-cliftonville-fc | 02.01 12.18 | 21.00 | %3.5 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701021800-rodez-red-star-fc-93 | 02.01 12.18 | 21.00 | %6.4 | Eksik |
| 2 | 202701022000-granada-almeria | 02.01 12.18 | 23.00 | %6.2 | Eksik |
| 3 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %6.0 | Eksik |
| 4 | 202701021730-bournemouth-aston-villa | 02.01 12.18 | 20.30 | %6.0 | Eksik |
| 5 | 202701021800-usl-dunkerque-us-boulogne | 02.01 12.18 | 21.00 | %5.9 | Eksik |
| 6 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %5.9 | Eksik |
| 7 | 202701021515-levante-ud-valencia | 02.01 07.15 | 18.15 | %5.8 | Eksik |
| 8 | 202701021630-cosenza-calcio-audace-cerignola | 02.01 08.15 | 19.30 | %5.8 | Eksik |
| 9 | 202701021800-dijon-fco-nantes | 02.01 12.18 | 21.00 | %5.8 | Eksik |
| 10 | 202701022000-as-monaco-nice | 02.01 12.18 | 23.00 | %5.8 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 45 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701022000-espanyol-barcelona | 02.01 12.18 | 23.00 | %58.5 | Eksik |
| 2 | 202701021730-maccabi-petah-tikva-fc-beitar-jerusalem-fc | 02.01 12.18 | 20.30 | %36.2 | Eksik |
| 3 | 202701021945-monza-ac-milan | 02.01 12.18 | 22.45 | %30.1 | Eksik |
| 4 | 202701022000-troyes-ac-rennes | 02.01 12.18 | 23.00 | %30.0 | Eksik |
| 5 | 202701022000-hercules-de-alicante-cf-ad-alcorcon | 02.01 12.18 | 23.00 | %28.2 | Eksik |
| 6 | 202701021745-unionistas-de-salamanca-cf-ud-logrones | 02.01 12.18 | 20.45 | %28.0 | Eksik |
| 7 | 202701021630-asd-pineto-calcio-latina-calcio | 02.01 08.15 | 19.30 | %24.0 | Eksik |
| 8 | 202701021700-nea-salamis-ael-limassol | 02.01 12.18 | 20.00 | %23.5 | Eksik |
| 9 | 202701021600-brest-marseille | 02.01 07.15 | 19.00 | %21.7 | Eksik |
| 10 | 202701021800-clermont-foot-63-pau-fc | 02.01 12.18 | 21.00 | %21.3 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 8 | 5/7 · 5/7 | 0.2012 · 0.2045 |
| 12 | 2.5 Üst | 3 | 24 | 15/21 · 15/21 | 0.2004 · 0.2015 |
| 12 | 2.5 Üst | 5 | 30 | 19/25 · 20/25 | 0.1924 · 0.1776 |
| 12 | 2.5 Üst | 10 | 60 | 32/50 · 33/51 | 0.2192 · 0.2171 |
| 12 | 2.5 Üst & KG Var | 1 | 8 | 4/7 · 3/7 | 0.2203 · 0.2256 |
| 12 | 2.5 Üst & KG Var | 3 | 24 | 11/21 · 12/21 | 0.2341 · 0.2334 |
| 12 | 2.5 Üst & KG Var | 5 | 30 | 16/25 · 16/25 | 0.2366 · 0.2349 |
| 12 | 2.5 Üst & KG Var | 10 | 60 | 28/51 · 26/50 | 0.2398 · 0.2353 |
| 12 | KG Var | 1 | 8 | 4/7 · 4/7 | 0.2292 · 0.2308 |
| 12 | KG Var | 3 | 24 | 11/20 · 11/20 | 0.2476 · 0.2426 |
| 12 | KG Var | 5 | 30 | 17/25 · 15/25 | 0.2223 · 0.2362 |
| 12 | KG Var | 10 | 60 | 31/51 · 33/51 | 0.2332 · 0.2248 |
| 18 | 2.5 Üst | 1 | 10 | 5/9 · 5/9 | 0.2527 · 0.2572 |
| 18 | 2.5 Üst | 3 | 24 | 12/21 · 12/21 | 0.2157 · 0.2165 |
| 18 | 2.5 Üst | 5 | 25 | 13/20 · 13/20 | 0.2184 · 0.2194 |
| 18 | 2.5 Üst | 10 | 30 | 13/20 · 13/20 | 0.2023 · 0.2010 |
| 18 | 2.5 Üst & KG Var | 1 | 10 | 3/9 · 3/9 | 0.2289 · 0.2339 |
| 18 | 2.5 Üst & KG Var | 3 | 24 | 7/21 · 7/21 | 0.2338 · 0.2344 |
| 18 | 2.5 Üst & KG Var | 5 | 25 | 9/20 · 9/20 | 0.2395 · 0.2413 |
| 18 | 2.5 Üst & KG Var | 10 | 30 | 11/20 · 10/20 | 0.2391 · 0.2357 |
| 18 | KG Var | 1 | 10 | 5/9 · 4/9 | 0.2250 · 0.2594 |
| 18 | KG Var | 3 | 24 | 11/21 · 12/21 | 0.2603 · 0.2486 |
| 18 | KG Var | 5 | 25 | 11/20 · 11/20 | 0.2426 · 0.2449 |
| 18 | KG Var | 10 | 30 | 14/20 · 14/20 | 0.2148 · 0.2137 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 16 | 1 | 3 | 5 |
| 12 | Gol uzmanı v1 (gölge) | 16 | 1 | 3 | 5 |
| 18 | Kapanış | 9 | 3 | 3 | 5 |
| 18 | Gol uzmanı v1 (gölge) | 9 | 3 | 3 | 5 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 6 | 0 | 19/25 | 25 | 16/20 |
| 12 | 2.5 Üst & KG Var | 48.43% | 6 | 0 | 16/25 | 29 | 16/24 |
| 12 | KG Var | 59.40% | 6 | 0 | 17/25 | 26 | 14/21 |
| 18 | 2.5 Üst | 61.68% | 5 | 1 | 13/20 | 17 | 9/13 |
| 18 | 2.5 Üst & KG Var | 48.43% | 5 | 0 | 9/20 | 19 | 7/14 |
| 18 | KG Var | 59.40% | 5 | 0 | 11/20 | 19 | 9/14 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 4/6 | 19 | 0 | 13 / 13 | 0 / 0 |
| 12 | İlk 3 | 7/8 | 21 | 0 | 11 / 11 | 0 / 0 |
| 12 | İlk 5 | 4/6 | 20 | 0 | 13 / 13 | 0 / 0 |
| 18 | Eleme | 4/5 | 14 | 1 | 7 / 7 | 1 / 1 |
| 18 | İlk 3 | 7/8 | 21 | 1 | 7 / 7 | 0 / 0 |
| 18 | İlk 5 | 4/5 | 20 | 2 | 9 / 9 | 1 / 1 |
