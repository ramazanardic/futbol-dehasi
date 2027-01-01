# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2027-01-01

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 20 | 20 | 4 | 11 / 16 | %68.8 | %44.4 – %85.8 | %84.5 | %42.6 | 0.2201 |
| MS 1 | 3 | 20 | 60 | 6 | 43 / 54 | %79.6 | %67.1 – %88.2 | %80.5 | %42.6 | 0.1466 |
| MS 1 | 5 | 20 | 100 | 9 | 68 / 91 | %74.7 | %64.9 – %82.5 | %76.9 | %42.6 | 0.1772 |
| MS 1 | 10 | 20 | 200 | 23 | 118 / 177 | %66.7 | %59.4 – %73.2 | %69.9 | %42.6 | 0.1934 |
| MS X | 1 | 20 | 20 | 4 | 6 / 16 | %37.5 | %18.5 – %61.4 | %34.8 | %24.9 | 0.2344 |
| MS X | 3 | 20 | 60 | 7 | 19 / 53 | %35.8 | %24.3 – %49.3 | %33.6 | %24.9 | 0.2301 |
| MS X | 5 | 20 | 100 | 12 | 29 / 88 | %33.0 | %24.0 – %43.3 | %32.8 | %24.9 | 0.2193 |
| MS X | 10 | 20 | 200 | 27 | 58 / 173 | %33.5 | %26.9 – %40.9 | %31.0 | %24.9 | 0.2216 |
| MS 2 | 1 | 20 | 20 | 3 | 15 / 17 | %88.2 | %65.7 – %96.7 | %81.1 | %32.6 | 0.1037 |
| MS 2 | 3 | 20 | 60 | 9 | 41 / 51 | %80.4 | %67.5 – %89.0 | %75.4 | %32.6 | 0.1433 |
| MS 2 | 5 | 20 | 100 | 11 | 65 / 89 | %73.0 | %63.0 – %81.2 | %70.0 | %32.6 | 0.1762 |
| MS 2 | 10 | 20 | 200 | 23 | 105 / 177 | %59.3 | %52.0 – %66.3 | %60.9 | %32.6 | 0.2078 |
| 2.5 Üst | 1 | 20 | 20 | 1 | 13 / 19 | %68.4 | %46.0 – %84.6 | %75.5 | %54.0 | 0.2164 |
| 2.5 Üst | 3 | 20 | 60 | 3 | 41 / 57 | %71.9 | %59.2 – %81.9 | %71.7 | %54.0 | 0.2085 |
| 2.5 Üst | 5 | 20 | 100 | 5 | 65 / 95 | %68.4 | %58.5 – %76.9 | %68.9 | %54.0 | 0.2107 |
| 2.5 Üst | 10 | 17 | 170 | 16 | 101 / 154 | %65.6 | %57.8 – %72.6 | %68.1 | %54.2 | 0.2179 |
| KG Var | 1 | 20 | 20 | 1 | 12 / 19 | %63.2 | %41.0 – %80.9 | %65.8 | %54.8 | 0.2467 |
| KG Var | 3 | 20 | 60 | 5 | 33 / 55 | %60.0 | %46.8 – %71.9 | %63.9 | %54.8 | 0.2433 |
| KG Var | 5 | 20 | 100 | 7 | 59 / 93 | %63.4 | %53.3 – %72.5 | %62.8 | %54.8 | 0.2360 |
| KG Var | 10 | 17 | 170 | 20 | 88 / 150 | %58.7 | %50.7 – %66.2 | %62.4 | %54.9 | 0.2441 |
| 2.5 Üst & KG Var | 1 | 20 | 20 | 1 | 13 / 19 | %68.4 | %46.0 – %84.6 | %56.5 | %42.4 | 0.2484 |
| 2.5 Üst & KG Var | 3 | 20 | 60 | 4 | 33 / 56 | %58.9 | %45.9 – %70.8 | %54.6 | %42.4 | 0.2515 |
| 2.5 Üst & KG Var | 5 | 20 | 100 | 7 | 52 / 93 | %55.9 | %45.8 – %65.6 | %53.0 | %42.4 | 0.2414 |
| 2.5 Üst & KG Var | 10 | 17 | 170 | 18 | 81 / 152 | %53.3 | %45.4 – %61.0 | %52.6 | %42.5 | 0.2523 |
| MS 1 & 2.5 Üst | 1 | 20 | 20 | 1 | 13 / 19 | %68.4 | %46.0 – %84.6 | %64.2 | %26.6 | 0.2327 |
| MS 1 & 2.5 Üst | 3 | 20 | 60 | 4 | 31 / 56 | %55.4 | %42.4 – %67.6 | %56.8 | %26.6 | 0.2475 |
| MS 1 & 2.5 Üst | 5 | 20 | 100 | 7 | 43 / 93 | %46.2 | %36.5 – %56.3 | %51.8 | %26.6 | 0.2256 |
| MS 1 & 2.5 Üst | 10 | 17 | 170 | 16 | 64 / 154 | %41.6 | %34.1 – %49.5 | %49.1 | %26.7 | 0.2204 |
| MS X & 2.5 Üst | 1 | 20 | 20 | 1 | 2 / 19 | %10.5 | %2.9 – %31.4 | %10.1 | %7.6 | 0.0941 |
| MS X & 2.5 Üst | 3 | 20 | 60 | 6 | 3 / 54 | %5.6 | %1.9 – %15.1 | %9.5 | %7.6 | 0.0539 |
| MS X & 2.5 Üst | 5 | 20 | 100 | 8 | 9 / 92 | %9.8 | %5.2 – %17.6 | %9.1 | %7.6 | 0.0868 |
| MS X & 2.5 Üst | 10 | 17 | 170 | 19 | 15 / 151 | %9.9 | %6.1 – %15.7 | %9.0 | %7.6 | 0.0896 |
| MS 2 & 2.5 Üst | 1 | 20 | 20 | 1 | 13 / 19 | %68.4 | %46.0 – %84.6 | %55.1 | %19.8 | 0.1965 |
| MS 2 & 2.5 Üst | 3 | 20 | 60 | 4 | 30 / 56 | %53.6 | %40.7 – %66.0 | %48.4 | %19.8 | 0.2241 |
| MS 2 & 2.5 Üst | 5 | 20 | 100 | 6 | 43 / 94 | %45.7 | %36.0 – %55.8 | %43.7 | %19.8 | 0.2164 |
| MS 2 & 2.5 Üst | 10 | 17 | 170 | 14 | 60 / 156 | %38.5 | %31.2 – %46.3 | %40.3 | %19.8 | 0.2118 |
| İY 1 | 1 | 20 | 20 | 4 | 10 / 16 | %62.5 | %38.6 – %81.5 | %65.8 | %33.2 | 0.2262 |
| İY 1 | 3 | 20 | 60 | 6 | 37 / 54 | %68.5 | %55.3 – %79.3 | %61.3 | %33.2 | 0.2314 |
| İY 1 | 5 | 20 | 100 | 11 | 57 / 89 | %64.0 | %53.7 – %73.2 | %58.2 | %33.2 | 0.2285 |
| İY 1 | 10 | 20 | 200 | 24 | 92 / 176 | %52.3 | %44.9 – %59.5 | %52.7 | %33.2 | 0.2248 |
| İY X | 1 | 20 | 20 | 1 | 13 / 19 | %68.4 | %46.0 – %84.6 | %50.3 | %39.3 | 0.2377 |
| İY X | 3 | 20 | 60 | 8 | 35 / 52 | %67.3 | %53.8 – %78.5 | %49.1 | %39.3 | 0.2466 |
| İY X | 5 | 20 | 100 | 15 | 53 / 85 | %62.4 | %51.7 – %71.9 | %48.3 | %39.3 | 0.2456 |
| İY X | 10 | 20 | 200 | 33 | 90 / 167 | %53.9 | %46.3 – %61.3 | %46.5 | %39.3 | 0.2458 |
| İY 2 | 1 | 20 | 20 | 3 | 10 / 17 | %58.8 | %36.0 – %78.4 | %61.9 | %27.5 | 0.2134 |
| İY 2 | 3 | 20 | 60 | 7 | 31 / 53 | %58.5 | %45.1 – %70.7 | %55.6 | %27.5 | 0.2137 |
| İY 2 | 5 | 20 | 100 | 11 | 46 / 89 | %51.7 | %41.5 – %61.8 | %51.6 | %27.5 | 0.2141 |
| İY 2 | 10 | 20 | 200 | 24 | 82 / 176 | %46.6 | %39.4 – %54.0 | %44.9 | %27.5 | 0.2212 |
| İY 1.5 Üst | 1 | 20 | 20 | 1 | 9 / 19 | %47.4 | %27.3 – %68.3 | %53.3 | %36.6 | 0.2592 |
| İY 1.5 Üst | 3 | 20 | 60 | 4 | 26 / 56 | %46.4 | %34.0 – %59.3 | %49.8 | %36.6 | 0.2482 |
| İY 1.5 Üst | 5 | 20 | 100 | 7 | 38 / 93 | %40.9 | %31.4 – %51.0 | %47.4 | %36.6 | 0.2401 |
| İY 1.5 Üst | 10 | 17 | 170 | 18 | 63 / 152 | %41.4 | %33.9 – %49.4 | %46.6 | %37.0 | 0.2450 |
| İY KG Var | 1 | 20 | 20 | 3 | 5 / 17 | %29.4 | %13.3 – %53.1 | %27.7 | %20.9 | 0.2181 |
| İY KG Var | 3 | 20 | 60 | 7 | 14 / 53 | %26.4 | %16.4 – %39.6 | %26.5 | %20.9 | 0.2005 |
| İY KG Var | 5 | 20 | 100 | 10 | 21 / 90 | %23.3 | %15.8 – %33.1 | %25.7 | %20.9 | 0.1783 |
| İY KG Var | 10 | 17 | 170 | 23 | 36 / 147 | %24.5 | %18.2 – %32.0 | %25.5 | %21.2 | 0.1877 |
| İki Yarıda KG Var | 1 | 20 | 20 | 3 | 2 / 17 | %11.8 | %3.3 – %34.3 | %10.6 | %6.0 | 0.1057 |
| İki Yarıda KG Var | 3 | 20 | 60 | 7 | 4 / 53 | %7.5 | %3.0 – %17.9 | %9.7 | %6.0 | 0.0710 |
| İki Yarıda KG Var | 5 | 20 | 100 | 10 | 8 / 90 | %8.9 | %4.6 – %16.6 | %9.2 | %6.0 | 0.0810 |
| İki Yarıda KG Var | 10 | 17 | 170 | 23 | 11 / 147 | %7.5 | %4.2 – %12.9 | %9.0 | %6.0 | 0.0701 |
| 5.5 Üst | 1 | 20 | 20 | 1 | 3 / 19 | %15.8 | %5.5 – %37.6 | %21.1 | %7.7 | 0.1408 |
| 5.5 Üst | 3 | 20 | 60 | 3 | 12 / 57 | %21.1 | %12.5 – %33.3 | %17.7 | %7.7 | 0.1640 |
| 5.5 Üst | 5 | 20 | 100 | 5 | 14 / 95 | %14.7 | %9.0 – %23.2 | %15.7 | %7.7 | 0.1210 |
| 5.5 Üst | 10 | 17 | 170 | 16 | 22 / 154 | %14.3 | %9.6 – %20.7 | %14.6 | %7.8 | 0.1181 |
| İY 1 & İY 1.5 Üst | 1 | 13 | 13 | 1 | 3 / 12 | %25.0 | %8.9 – %53.2 | %34.3 | %13.2 | 0.1721 |
| İY 1 & İY 1.5 Üst | 3 | 13 | 39 | 4 | 8 / 35 | %22.9 | %12.1 – %39.0 | %29.0 | %13.2 | 0.1643 |
| İY 1 & İY 1.5 Üst | 5 | 13 | 65 | 6 | 8 / 59 | %13.6 | %7.0 – %24.5 | %25.3 | %13.2 | 0.1170 |
| İY 1 & İY 1.5 Üst | 10 | 10 | 100 | 16 | 14 / 84 | %16.7 | %10.2 – %26.1 | %24.6 | %13.2 | 0.1411 |
| İY X & İY 1.5 Üst | 1 | 13 | 13 | 1 | 1 / 12 | %8.3 | %1.5 – %35.4 | %14.0 | %10.8 | 0.0807 |
| İY X & İY 1.5 Üst | 3 | 13 | 39 | 4 | 3 / 35 | %8.6 | %3.0 – %22.4 | %13.4 | %10.8 | 0.0805 |
| İY X & İY 1.5 Üst | 5 | 13 | 65 | 7 | 7 / 58 | %12.1 | %6.0 – %22.9 | %13.1 | %10.8 | 0.1062 |
| İY X & İY 1.5 Üst | 10 | 10 | 100 | 15 | 9 / 85 | %10.6 | %5.7 – %18.9 | %13.2 | %11.0 | 0.0962 |
| İY 2 & İY 1.5 Üst | 1 | 13 | 13 | 1 | 4 / 12 | %33.3 | %13.8 – %60.9 | %26.1 | %10.3 | 0.2189 |
| İY 2 & İY 1.5 Üst | 3 | 13 | 39 | 4 | 8 / 35 | %22.9 | %12.1 – %39.0 | %22.0 | %10.3 | 0.1581 |
| İY 2 & İY 1.5 Üst | 5 | 13 | 65 | 6 | 12 / 59 | %20.3 | %12.0 – %32.3 | %19.4 | %10.3 | 0.1433 |
| İY 2 & İY 1.5 Üst | 10 | 10 | 100 | 13 | 19 / 87 | %21.8 | %14.5 – %31.6 | %18.6 | %10.8 | 0.1616 |
| İY/MS 1/1 | 1 | 20 | 20 | 4 | 10 / 16 | %62.5 | %38.6 – %81.5 | %62.9 | %24.4 | 0.2257 |
| İY/MS 1/1 | 3 | 20 | 60 | 6 | 35 / 54 | %64.8 | %51.5 – %76.2 | %57.8 | %24.4 | 0.2344 |
| İY/MS 1/1 | 5 | 20 | 100 | 9 | 53 / 91 | %58.2 | %48.0 – %67.8 | %54.0 | %24.4 | 0.2388 |
| İY/MS 1/1 | 10 | 20 | 200 | 24 | 80 / 176 | %45.5 | %38.3 – %52.8 | %47.8 | %24.4 | 0.2196 |
| İY/MS 1/0 | 1 | 20 | 20 | 3 | 2 / 17 | %11.8 | %3.3 – %34.3 | %6.3 | %5.7 | 0.1066 |
| İY/MS 1/0 | 3 | 20 | 60 | 8 | 2 / 52 | %3.8 | %1.1 – %13.0 | %6.2 | %5.7 | 0.0374 |
| İY/MS 1/0 | 5 | 20 | 100 | 12 | 2 / 88 | %2.3 | %0.6 – %7.9 | %6.2 | %5.7 | 0.0236 |
| İY/MS 1/0 | 10 | 20 | 200 | 29 | 9 / 171 | %5.3 | %2.8 – %9.7 | %6.1 | %5.7 | 0.0499 |
| İY/MS 1/2 | 1 | 20 | 20 | 3 | 3 / 17 | %17.6 | %6.2 – %41.0 | %4.4 | %3.0 | 0.1629 |
| İY/MS 1/2 | 3 | 20 | 60 | 8 | 3 / 52 | %5.8 | %2.0 – %15.6 | %4.2 | %3.0 | 0.0544 |
| İY/MS 1/2 | 5 | 20 | 100 | 13 | 5 / 87 | %5.7 | %2.5 – %12.8 | %4.1 | %3.0 | 0.0542 |
| İY/MS 1/2 | 10 | 20 | 200 | 24 | 6 / 176 | %3.4 | %1.6 – %7.2 | %3.7 | %3.0 | 0.0327 |
| İY/MS 0/1 | 1 | 20 | 20 | 3 | 0 / 17 | %0.0 | %0.0 – %18.4 | %21.7 | %15.5 | 0.0470 |
| İY/MS 0/1 | 3 | 20 | 60 | 6 | 7 / 54 | %13.0 | %6.4 – %24.4 | %20.9 | %15.5 | 0.1194 |
| İY/MS 0/1 | 5 | 20 | 100 | 12 | 16 / 88 | %18.2 | %11.5 – %27.5 | %20.3 | %15.5 | 0.1499 |
| İY/MS 0/1 | 10 | 20 | 200 | 24 | 31 / 176 | %17.6 | %12.7 – %23.9 | %19.2 | %15.5 | 0.1456 |
| İY/MS 0/0 | 1 | 20 | 20 | 1 | 5 / 19 | %26.3 | %11.8 – %48.8 | %23.5 | %13.6 | 0.1907 |
| İY/MS 0/0 | 3 | 20 | 60 | 9 | 12 / 51 | %23.5 | %14.0 – %36.8 | %22.4 | %13.6 | 0.1779 |
| İY/MS 0/0 | 5 | 20 | 100 | 15 | 20 / 85 | %23.5 | %15.8 – %33.6 | %21.7 | %13.6 | 0.1784 |
| İY/MS 0/0 | 10 | 20 | 200 | 32 | 40 / 168 | %23.8 | %18.0 – %30.8 | %19.9 | %13.6 | 0.1810 |
| İY/MS 0/2 | 1 | 20 | 20 | 2 | 3 / 18 | %16.7 | %5.8 – %39.2 | %22.0 | %10.1 | 0.1471 |
| İY/MS 0/2 | 3 | 20 | 60 | 10 | 11 / 50 | %22.0 | %12.8 – %35.2 | %20.9 | %10.1 | 0.1732 |
| İY/MS 0/2 | 5 | 20 | 100 | 13 | 19 / 87 | %21.8 | %14.5 – %31.6 | %20.1 | %10.1 | 0.1733 |
| İY/MS 0/2 | 10 | 20 | 200 | 26 | 36 / 174 | %20.7 | %15.3 – %27.3 | %18.7 | %10.1 | 0.1659 |
| İY/MS 2/1 | 1 | 20 | 20 | 3 | 0 / 17 | %0.0 | %0.0 – %18.4 | %4.4 | %2.7 | 0.0019 |
| İY/MS 2/1 | 3 | 20 | 60 | 12 | 1 / 48 | %2.1 | %0.4 – %10.9 | %4.3 | %2.7 | 0.0208 |
| İY/MS 2/1 | 5 | 20 | 100 | 16 | 1 / 84 | %1.2 | %0.2 – %6.4 | %4.1 | %2.7 | 0.0126 |
| İY/MS 2/1 | 10 | 20 | 200 | 27 | 7 / 173 | %4.0 | %2.0 – %8.1 | %3.9 | %2.7 | 0.0390 |
| İY/MS 2/0 | 1 | 20 | 20 | 3 | 1 / 17 | %5.9 | %1.0 – %27.0 | %6.1 | %5.6 | 0.0550 |
| İY/MS 2/0 | 3 | 20 | 60 | 8 | 4 / 52 | %7.7 | %3.0 – %18.2 | %6.0 | %5.6 | 0.0710 |
| İY/MS 2/0 | 5 | 20 | 100 | 11 | 4 / 89 | %4.5 | %1.8 – %11.0 | %6.0 | %5.6 | 0.0429 |
| İY/MS 2/0 | 10 | 20 | 200 | 29 | 9 / 171 | %5.3 | %2.8 – %9.7 | %5.9 | %5.6 | 0.0498 |
| İY/MS 2/2 | 1 | 20 | 20 | 3 | 9 / 17 | %52.9 | %31.0 – %73.8 | %58.7 | %19.3 | 0.1889 |
| İY/MS 2/2 | 3 | 20 | 60 | 8 | 28 / 52 | %53.8 | %40.5 – %66.7 | %51.9 | %19.3 | 0.2212 |
| İY/MS 2/2 | 5 | 20 | 100 | 11 | 41 / 89 | %46.1 | %36.1 – %56.4 | %46.8 | %19.3 | 0.2117 |
| İY/MS 2/2 | 10 | 20 | 200 | 25 | 67 / 175 | %38.3 | %31.4 – %45.7 | %39.1 | %19.3 | 0.2067 |

### 2027-01-01 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %81.2 | Eksik |
| 2 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %79.8 | Eksik |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %74.1 | Eksik |
| 4 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %71.2 | Eksik |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %62.1 | Eksik |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %61.8 | Eksik |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %59.2 | Eksik |
| 8 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %55.8 | Eksik |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %55.4 | Eksik |
| 10 | 202701011300-fc-maccabi-kiryat-gat-dudu-ironi-modiin | 01.01 06.19 | 16.00 | %52.1 | Eksik |

</details>

<details><summary>MS X • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %34.1 | Eksik |
| 2 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %29.4 | Eksik |
| 3 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %29.1 | Eksik |
| 4 | 202701011500-west-brom-stoke | 01.01 06.19 | 18.00 | %28.9 | Eksik |
| 5 | 202701011300-hapoel-kfar-saba-maccabi-herzliya | 01.01 06.19 | 16.00 | %28.7 | Eksik |
| 6 | 202701011500-accrington-stanley-fc-shrewsbury-town-fc | 01.01 06.19 | 18.00 | %28.6 | Eksik |
| 7 | 202701011500-crewe-alexandra-fc-oldham-athletic-afc | 01.01 06.19 | 18.00 | %28.5 | Eksik |
| 8 | 202701011430-briton-ferry-haverfordwest-county | 01.01 10.13 | 17.30 | %28.5 | Eksik |
| 9 | 202701011500-bromley-fc-stevenage-fc | 01.01 06.19 | 18.00 | %28.4 | Eksik |
| 10 | 202701011500-port-vale-fc-fleetwood-town-fc | 01.01 06.19 | 18.00 | %28.4 | Eksik |

</details>

<details><summary>MS 2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %59.2 | Eksik |
| 2 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %58.3 | Eksik |
| 3 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %49.7 | Eksik |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %47.0 | Eksik |
| 5 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %46.5 | Eksik |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %43.7 | Eksik |
| 7 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %42.3 | Eksik |
| 8 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %42.3 | Eksik |
| 9 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %42.1 | Eksik |
| 10 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %41.7 | Eksik |

</details>

<details><summary>2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %73.3 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %67.5 | Eksik |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %63.8 | Eksik |
| 4 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %62.3 | Eksik |
| 5 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %61.8 | Eksik |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %61.5 | Eksik |
| 7 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %60.0 | Eksik |
| 8 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %59.5 | Eksik |
| 9 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %58.0 | Eksik |
| 10 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %57.3 | Eksik |

</details>

<details><summary>KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %71.1 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %66.7 | Eksik |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %63.6 | Eksik |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %62.9 | Eksik |
| 5 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %60.3 | Eksik |
| 6 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %60.3 | Eksik |
| 7 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %59.7 | Eksik |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %59.7 | Eksik |
| 9 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %59.5 | Eksik |
| 10 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %59.3 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %63.0 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %57.2 | Eksik |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %52.7 | Eksik |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %51.3 | Eksik |
| 5 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %50.3 | Eksik |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %49.0 | Eksik |
| 7 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %48.0 | Eksik |
| 8 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %47.9 | Eksik |
| 9 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %47.6 | Eksik |
| 10 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %47.6 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %52.9 | Eksik |
| 2 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %45.1 | Eksik |
| 3 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %43.7 | Eksik |
| 4 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %41.4 | Eksik |
| 5 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %39.4 | Eksik |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %39.0 | Eksik |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %38.2 | Eksik |
| 8 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %34.6 | Eksik |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %32.3 | Eksik |
| 10 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %30.4 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %12.1 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %10.6 | Eksik |
| 3 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %9.9 | Eksik |
| 4 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %9.8 | Eksik |
| 5 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %9.0 | Eksik |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %8.7 | Eksik |
| 7 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %8.6 | Eksik |
| 8 | 202701011500-leyton-orient-fc-oxford-united-fc | 01.01 06.19 | 18.00 | %8.6 | Eksik |
| 9 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %8.6 | Eksik |
| 10 | 202701011500-crewe-alexandra-fc-oldham-athletic-afc | 01.01 06.19 | 18.00 | %8.5 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %40.7 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %37.5 | Eksik |
| 3 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %35.4 | Eksik |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %30.2 | Eksik |
| 5 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %28.8 | Eksik |
| 6 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %28.6 | Eksik |
| 7 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %28.6 | Eksik |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %27.6 | Eksik |
| 9 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %27.4 | Eksik |
| 10 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %25.1 | Eksik |

</details>

<details><summary>İY 1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %62.2 | Eksik |
| 2 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %60.4 | Eksik |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %55.4 | Eksik |
| 4 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %51.7 | Eksik |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %46.5 | Eksik |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %46.4 | Eksik |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %44.0 | Eksik |
| 8 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %42.5 | Eksik |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %40.9 | Eksik |
| 10 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %40.6 | Eksik |

</details>

<details><summary>İY X • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %48.3 | Eksik |
| 2 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %45.4 | Eksik |
| 3 | 202701011500-bromley-fc-stevenage-fc | 01.01 06.19 | 18.00 | %44.4 | Eksik |
| 4 | 202701011500-west-brom-stoke | 01.01 06.19 | 18.00 | %43.9 | Eksik |
| 5 | 202701011500-port-vale-fc-fleetwood-town-fc | 01.01 06.19 | 18.00 | %43.5 | Eksik |
| 6 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %43.2 | Eksik |
| 7 | 202701011500-accrington-stanley-fc-shrewsbury-town-fc | 01.01 06.19 | 18.00 | %43.1 | Eksik |
| 8 | 202701011430-briton-ferry-haverfordwest-county | 01.01 10.13 | 17.30 | %42.7 | Eksik |
| 9 | 202701011300-hapoel-kfar-saba-maccabi-herzliya | 01.01 06.19 | 16.00 | %42.6 | Eksik |
| 10 | 202701011500-wrexham-afc-bolton-wanderers-fc | 01.01 06.19 | 18.00 | %42.4 | Eksik |

</details>

<details><summary>İY 2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %43.2 | Eksik |
| 2 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %41.6 | Eksik |
| 3 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %38.9 | Eksik |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %35.2 | Eksik |
| 5 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %34.9 | Eksik |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %33.6 | Eksik |
| 7 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %33.2 | Eksik |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %32.7 | Eksik |
| 9 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %32.6 | Eksik |
| 10 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %31.2 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %51.6 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %45.7 | Eksik |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %43.9 | Eksik |
| 4 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %41.6 | Eksik |
| 5 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %41.1 | Eksik |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %40.9 | Eksik |
| 7 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %39.6 | Eksik |
| 8 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %39.1 | Eksik |
| 9 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %39.0 | Eksik |
| 10 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %38.4 | Eksik |

</details>

<details><summary>İY KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %32.5 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %28.1 | Eksik |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %25.3 | Eksik |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %24.4 | Eksik |
| 5 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %23.8 | Eksik |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %23.1 | Eksik |
| 7 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %22.7 | Eksik |
| 8 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %22.6 | Eksik |
| 9 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %22.4 | Eksik |
| 10 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %22.4 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %13.8 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %10.8 | Eksik |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %9.0 | Eksik |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %8.5 | Eksik |
| 5 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %7.9 | Eksik |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %7.4 | Eksik |
| 7 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %7.3 | Eksik |
| 8 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %7.3 | Eksik |
| 9 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %7.2 | Eksik |
| 10 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %7.1 | Eksik |

</details>

<details><summary>5.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %17.8 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %13.1 | Eksik |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %10.9 | Eksik |
| 4 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %10.1 | Eksik |
| 5 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %9.9 | Eksik |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %9.7 | Eksik |
| 7 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %9.0 | Eksik |
| 8 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %8.5 | Eksik |
| 9 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %8.1 | Eksik |
| 10 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %7.7 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %29.5 | Eksik |
| 2 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %24.0 | Eksik |
| 3 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %22.9 | Eksik |
| 4 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %22.6 | Eksik |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %22.0 | Eksik |
| 6 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %20.2 | Eksik |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %20.0 | Eksik |
| 8 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %17.7 | Eksik |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %16.5 | Eksik |
| 10 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %15.9 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %15.7 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %14.6 | Eksik |
| 3 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %13.8 | Eksik |
| 4 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %13.6 | Eksik |
| 5 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %13.0 | Eksik |
| 6 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %12.9 | Eksik |
| 7 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %12.9 | Eksik |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %12.8 | Eksik |
| 9 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %12.8 | Eksik |
| 10 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %12.8 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 35 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %20.4 | Eksik |
| 2 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %19.8 | Eksik |
| 3 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %17.8 | Eksik |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %14.9 | Eksik |
| 5 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %14.6 | Eksik |
| 6 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %14.3 | Eksik |
| 7 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %14.1 | Eksik |
| 8 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %13.6 | Eksik |
| 9 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %13.4 | Eksik |
| 10 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %13.2 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %58.4 | Eksik |
| 2 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %56.6 | Eksik |
| 3 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %50.8 | Eksik |
| 4 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %47.0 | Eksik |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %40.2 | Eksik |
| 6 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %39.7 | Eksik |
| 7 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %37.5 | Eksik |
| 8 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %35.0 | Eksik |
| 9 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %34.2 | Eksik |
| 10 | 202701011300-fc-maccabi-kiryat-gat-dudu-ironi-modiin | 01.01 06.19 | 16.00 | %31.7 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %6.4 | Eksik |
| 2 | 202701011500-crewe-alexandra-fc-oldham-athletic-afc | 01.01 06.19 | 18.00 | %6.3 | Eksik |
| 3 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %6.3 | Eksik |
| 4 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %6.3 | Eksik |
| 5 | 202701011500-leyton-orient-fc-oxford-united-fc | 01.01 06.19 | 18.00 | %6.2 | Eksik |
| 6 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %6.1 | Eksik |
| 7 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %6.1 | Eksik |
| 8 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %6.1 | Eksik |
| 9 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %6.1 | Eksik |
| 10 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %6.1 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %4.2 | Eksik |
| 2 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %4.0 | Eksik |
| 3 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %3.5 | Eksik |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %3.5 | Eksik |
| 5 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %3.4 | Eksik |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %3.4 | Eksik |
| 7 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %3.3 | Eksik |
| 8 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %3.3 | Eksik |
| 9 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %3.2 | Eksik |
| 10 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %3.0 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-al-ahly-petrojet | 01.01 10.13 | 18.00 | %20.8 | Eksik |
| 2 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %19.5 | Eksik |
| 3 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %19.3 | Eksik |
| 4 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %18.5 | Eksik |
| 5 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %18.3 | Eksik |
| 6 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %18.1 | Eksik |
| 7 | 202701011500-birmingham-portsmouth | 01.01 06.19 | 18.00 | %18.0 | Eksik |
| 8 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %18.0 | Eksik |
| 9 | 202701011300-fc-maccabi-kiryat-gat-dudu-ironi-modiin | 01.01 06.19 | 16.00 | %17.2 | Eksik |
| 10 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %16.8 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %22.2 | Eksik |
| 2 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %18.1 | Eksik |
| 3 | 202701011500-west-brom-stoke | 01.01 06.19 | 18.00 | %17.7 | Eksik |
| 4 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %17.3 | Eksik |
| 5 | 202701011500-bromley-fc-stevenage-fc | 01.01 06.19 | 18.00 | %17.2 | Eksik |
| 6 | 202701011500-port-vale-fc-fleetwood-town-fc | 01.01 06.19 | 18.00 | %17.2 | Eksik |
| 7 | 202701011500-accrington-stanley-fc-shrewsbury-town-fc | 01.01 06.19 | 18.00 | %17.1 | Eksik |
| 8 | 202701011300-hapoel-kfar-saba-maccabi-herzliya | 01.01 06.19 | 16.00 | %16.8 | Eksik |
| 9 | 202701011430-briton-ferry-haverfordwest-county | 01.01 10.13 | 17.30 | %16.7 | Eksik |
| 10 | 202701011500-wrexham-afc-bolton-wanderers-fc | 01.01 06.19 | 18.00 | %16.5 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %19.4 | Eksik |
| 2 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %18.6 | Eksik |
| 3 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %16.2 | Eksik |
| 4 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %16.0 | Eksik |
| 5 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %16.0 | Eksik |
| 6 | 202701011500-bromley-fc-stevenage-fc | 01.01 06.19 | 18.00 | %15.6 | Eksik |
| 7 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %15.1 | Eksik |
| 8 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %15.0 | Eksik |
| 9 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %14.7 | Eksik |
| 10 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %14.6 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %4.4 | Eksik |
| 2 | 202701011300-bnei-yehuda-hapoel-acre | 01.01 06.19 | 16.00 | %4.3 | Eksik |
| 3 | 202701011500-walsall-cheltenham | 01.01 06.19 | 18.00 | %4.1 | Eksik |
| 4 | 202701011500-grimsby-town-fc-tranmere-rovers-fc | 01.01 06.19 | 18.00 | %4.0 | Eksik |
| 5 | 202701011430-penybont-fc-cambrian-united-f-c | 01.01 06.19 | 17.30 | %4.0 | Eksik |
| 6 | 202701011500-middlesbrough-preston | 01.01 06.19 | 18.00 | %3.9 | Eksik |
| 7 | 202701011500-swansea-charlton | 01.01 06.19 | 18.00 | %3.7 | Eksik |
| 8 | 202701011500-reading-mk-dons | 01.01 06.19 | 18.00 | %3.6 | Eksik |
| 9 | 202701011500-norwich-city-fc-lincoln-city-fc | 01.01 06.19 | 18.00 | %3.6 | Eksik |
| 10 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %3.5 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %6.2 | Eksik |
| 2 | 202701011500-southampton-cardiff | 01.01 06.19 | 18.00 | %6.1 | Eksik |
| 3 | 202701011500-crewe-alexandra-fc-oldham-athletic-afc | 01.01 06.19 | 18.00 | %6.1 | Eksik |
| 4 | 202701011500-barnsley-notts-county | 01.01 06.19 | 18.00 | %6.0 | Eksik |
| 5 | 202701011500-leyton-orient-fc-oxford-united-fc | 01.01 06.19 | 18.00 | %6.0 | Eksik |
| 6 | 202701011500-york-city-salford-city | 01.01 06.19 | 18.00 | %5.9 | Eksik |
| 7 | 202701011500-colchester-united-fc-rotherham-united-fc | 01.01 06.19 | 18.00 | %5.9 | Eksik |
| 8 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %5.9 | Eksik |
| 9 | 202701011500-watford-qpr | 01.01 06.19 | 18.00 | %5.9 | Eksik |
| 10 | 202701011300-halaba-ketema-hawassa-kima-fc | 01.01 08.27 | 16.00 | %5.9 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 43 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202701011500-rochdale-afc-chesterfield-fc | 01.01 06.19 | 18.00 | %36.6 | Eksik |
| 2 | 202701011500-bristol-city-west-ham | 01.01 06.19 | 18.00 | %35.5 | Eksik |
| 3 | 202701011630-al-nassr-saudi-club-al-hilal-saudi-club | 01.01 11.43 | 19.30 | %30.5 | Eksik |
| 4 | 202701011400-neom-sc-al-ahli-jeddah | 01.01 06.19 | 17.00 | %27.5 | Eksik |
| 5 | 202701011230-millwall-wolverhampton | 01.01 06.19 | 15.30 | %27.3 | Eksik |
| 6 | 202701011500-sheff-wed-huddersfield | 01.01 06.19 | 18.00 | %25.3 | Eksik |
| 7 | 202701011500-afc-wimbledon-peterborough-united-fc | 01.01 06.19 | 18.00 | %24.3 | Eksik |
| 8 | 202701011500-blackpool-fc-doncaster-rovers-fc | 01.01 06.19 | 18.00 | %24.3 | Eksik |
| 9 | 202701011500-wycombe-wanderers-fc-leicester-city-fc | 01.01 06.19 | 18.00 | %24.3 | Eksik |
| 10 | 202701011500-wigan-bradford | 01.01 06.19 | 18.00 | %23.3 | Eksik |

</details>

## 18.00 • 2026-12-12 – 2026-12-31

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 20 | 20 | 0 | 17 / 20 | %85.0 | %64.0 – %94.8 | %83.2 | %41.5 | 0.0906 |
| MS 1 | 3 | 20 | 60 | 1 | 50 / 59 | %84.7 | %73.5 – %91.8 | %78.3 | %41.5 | 0.1279 |
| MS 1 | 5 | 20 | 100 | 1 | 72 / 99 | %72.7 | %63.2 – %80.5 | %72.4 | %41.5 | 0.1599 |
| MS 1 | 10 | 17 | 170 | 6 | 116 / 164 | %70.7 | %63.4 – %77.2 | %68.2 | %41.7 | 0.1756 |
| MS X | 1 | 20 | 20 | 2 | 9 / 18 | %50.0 | %29.0 – %71.0 | %33.1 | %26.9 | 0.2796 |
| MS X | 3 | 20 | 60 | 6 | 24 / 54 | %44.4 | %32.0 – %57.6 | %31.4 | %26.9 | 0.2630 |
| MS X | 5 | 20 | 100 | 10 | 39 / 90 | %43.3 | %33.6 – %53.6 | %30.0 | %26.9 | 0.2611 |
| MS X | 10 | 17 | 170 | 11 | 62 / 159 | %39.0 | %31.8 – %46.7 | %29.1 | %26.6 | 0.2450 |
| MS 2 | 1 | 20 | 20 | 1 | 15 / 19 | %78.9 | %56.7 – %91.5 | %79.1 | %31.6 | 0.1261 |
| MS 2 | 3 | 20 | 60 | 2 | 41 / 58 | %70.7 | %58.0 – %80.8 | %71.3 | %31.6 | 0.1654 |
| MS 2 | 5 | 20 | 100 | 5 | 58 / 95 | %61.1 | %51.0 – %70.2 | %64.7 | %31.6 | 0.1774 |
| MS 2 | 10 | 17 | 170 | 6 | 91 / 164 | %55.5 | %47.8 – %62.9 | %59.8 | %31.7 | 0.2097 |
| 2.5 Üst | 1 | 20 | 20 | 0 | 16 / 20 | %80.0 | %58.4 – %91.9 | %75.9 | %54.5 | 0.1741 |
| 2.5 Üst | 3 | 19 | 57 | 2 | 40 / 55 | %72.7 | %59.8 – %82.7 | %72.0 | %54.3 | 0.1959 |
| 2.5 Üst | 5 | 18 | 90 | 2 | 59 / 88 | %67.0 | %56.7 – %76.0 | %70.0 | %54.3 | 0.2114 |
| 2.5 Üst | 10 | 16 | 160 | 5 | 102 / 155 | %65.8 | %58.0 – %72.8 | %67.6 | %54.1 | 0.2195 |
| KG Var | 1 | 20 | 20 | 2 | 10 / 18 | %55.6 | %33.7 – %75.4 | %66.6 | %53.6 | 0.2586 |
| KG Var | 3 | 19 | 57 | 5 | 32 / 52 | %61.5 | %48.0 – %73.5 | %64.4 | %53.5 | 0.2297 |
| KG Var | 5 | 18 | 90 | 4 | 47 / 86 | %54.7 | %44.2 – %64.7 | %63.1 | %53.5 | 0.2512 |
| KG Var | 10 | 16 | 160 | 7 | 96 / 153 | %62.7 | %54.9 – %70.0 | %61.9 | %53.5 | 0.2367 |
| 2.5 Üst & KG Var | 1 | 20 | 20 | 2 | 11 / 18 | %61.1 | %38.6 – %79.7 | %57.4 | %40.4 | 0.2421 |
| 2.5 Üst & KG Var | 3 | 19 | 57 | 4 | 28 / 53 | %52.8 | %39.7 – %65.6 | %55.1 | %40.2 | 0.2509 |
| 2.5 Üst & KG Var | 5 | 18 | 90 | 4 | 41 / 86 | %47.7 | %37.4 – %58.1 | %53.7 | %40.2 | 0.2511 |
| 2.5 Üst & KG Var | 10 | 16 | 160 | 6 | 78 / 154 | %50.6 | %42.8 – %58.4 | %52.4 | %40.1 | 0.2529 |
| MS 1 & 2.5 Üst | 1 | 20 | 20 | 0 | 13 / 20 | %65.0 | %43.3 – %81.9 | %60.9 | %24.4 | 0.2129 |
| MS 1 & 2.5 Üst | 3 | 19 | 57 | 1 | 29 / 56 | %51.8 | %39.0 – %64.3 | %53.8 | %24.5 | 0.2174 |
| MS 1 & 2.5 Üst | 5 | 18 | 90 | 1 | 42 / 89 | %47.2 | %37.2 – %57.5 | %50.2 | %24.6 | 0.2171 |
| MS 1 & 2.5 Üst | 10 | 16 | 160 | 6 | 66 / 154 | %42.9 | %35.3 – %50.8 | %45.6 | %24.5 | 0.2156 |
| MS X & 2.5 Üst | 1 | 20 | 20 | 2 | 4 / 18 | %22.2 | %9.0 – %45.2 | %10.3 | %8.3 | 0.1853 |
| MS X & 2.5 Üst | 3 | 19 | 57 | 5 | 6 / 52 | %11.5 | %5.4 – %23.0 | %9.6 | %8.1 | 0.1011 |
| MS X & 2.5 Üst | 5 | 18 | 90 | 4 | 11 / 86 | %12.8 | %7.3 – %21.5 | %9.1 | %8.1 | 0.1115 |
| MS X & 2.5 Üst | 10 | 16 | 160 | 8 | 18 / 152 | %11.8 | %7.6 – %17.9 | %8.7 | %8.1 | 0.1039 |
| MS 2 & 2.5 Üst | 1 | 20 | 20 | 0 | 16 / 20 | %80.0 | %58.4 – %91.9 | %54.9 | %21.8 | 0.2293 |
| MS 2 & 2.5 Üst | 3 | 19 | 57 | 1 | 30 / 56 | %53.6 | %40.7 – %66.0 | %47.9 | %21.7 | 0.1986 |
| MS 2 & 2.5 Üst | 5 | 18 | 90 | 1 | 45 / 89 | %50.6 | %40.4 – %60.7 | %43.4 | %21.6 | 0.2067 |
| MS 2 & 2.5 Üst | 10 | 16 | 160 | 5 | 65 / 155 | %41.9 | %34.5 – %49.8 | %37.8 | %21.5 | 0.2031 |
| İY 1 | 1 | 20 | 20 | 0 | 15 / 20 | %75.0 | %53.1 – %88.8 | %64.9 | %36.8 | 0.1792 |
| İY 1 | 3 | 20 | 60 | 1 | 40 / 59 | %67.8 | %55.1 – %78.3 | %59.7 | %36.8 | 0.2272 |
| İY 1 | 5 | 20 | 100 | 1 | 60 / 99 | %60.6 | %50.8 – %69.7 | %54.9 | %36.8 | 0.2270 |
| İY 1 | 10 | 17 | 170 | 5 | 94 / 165 | %57.0 | %49.3 – %64.3 | %51.5 | %36.8 | 0.2305 |
| İY X | 1 | 20 | 20 | 2 | 10 / 18 | %55.6 | %33.7 – %75.4 | %48.9 | %36.4 | 0.2336 |
| İY X | 3 | 20 | 60 | 6 | 34 / 54 | %63.0 | %49.6 – %74.6 | %47.2 | %36.4 | 0.2496 |
| İY X | 5 | 20 | 100 | 13 | 46 / 87 | %52.9 | %42.5 – %63.0 | %45.7 | %36.4 | 0.2463 |
| İY X | 10 | 17 | 170 | 16 | 71 / 154 | %46.1 | %38.4 – %54.0 | %44.5 | %36.1 | 0.2380 |
| İY 2 | 1 | 20 | 20 | 1 | 14 / 19 | %73.7 | %51.2 – %88.2 | %60.5 | %26.7 | 0.1510 |
| İY 2 | 3 | 20 | 60 | 2 | 34 / 58 | %58.6 | %45.8 – %70.4 | %53.2 | %26.7 | 0.1999 |
| İY 2 | 5 | 20 | 100 | 6 | 46 / 94 | %48.9 | %39.1 – %58.9 | %48.1 | %26.7 | 0.1995 |
| İY 2 | 10 | 17 | 170 | 8 | 75 / 162 | %46.3 | %38.8 – %54.0 | %44.4 | %27.1 | 0.2176 |
| İY 1.5 Üst | 1 | 20 | 20 | 0 | 11 / 20 | %55.0 | %34.2 – %74.2 | %53.6 | %35.2 | 0.2465 |
| İY 1.5 Üst | 3 | 19 | 57 | 1 | 29 / 56 | %51.8 | %39.0 – %64.3 | %50.1 | %35.3 | 0.2393 |
| İY 1.5 Üst | 5 | 18 | 90 | 2 | 43 / 88 | %48.9 | %38.7 – %59.1 | %48.4 | %35.5 | 0.2506 |
| İY 1.5 Üst | 10 | 16 | 160 | 6 | 64 / 154 | %41.6 | %34.1 – %49.5 | %46.5 | %35.1 | 0.2387 |
| İY KG Var | 1 | 20 | 20 | 2 | 4 / 18 | %22.2 | %9.0 – %45.2 | %28.5 | %17.9 | 0.1699 |
| İY KG Var | 3 | 19 | 57 | 5 | 18 / 52 | %34.6 | %23.2 – %48.2 | %27.2 | %18.0 | 0.2389 |
| İY KG Var | 5 | 18 | 90 | 5 | 22 / 85 | %25.9 | %17.8 – %36.1 | %26.5 | %18.1 | 0.1915 |
| İY KG Var | 10 | 16 | 160 | 7 | 37 / 153 | %24.2 | %18.1 – %31.5 | %25.6 | %17.7 | 0.1816 |
| İki Yarıda KG Var | 1 | 20 | 20 | 2 | 2 / 18 | %11.1 | %3.1 – %32.8 | %11.3 | %5.3 | 0.0942 |
| İki Yarıda KG Var | 3 | 19 | 57 | 5 | 7 / 52 | %13.5 | %6.7 – %25.3 | %10.3 | %5.3 | 0.1183 |
| İki Yarıda KG Var | 5 | 18 | 90 | 5 | 8 / 85 | %9.4 | %4.8 – %17.5 | %9.7 | %5.4 | 0.0854 |
| İki Yarıda KG Var | 10 | 16 | 160 | 7 | 11 / 153 | %7.2 | %4.1 – %12.4 | %9.0 | %5.5 | 0.0674 |
| 5.5 Üst | 1 | 20 | 20 | 0 | 6 / 20 | %30.0 | %14.5 – %51.9 | %21.4 | %8.9 | 0.2168 |
| 5.5 Üst | 3 | 19 | 57 | 2 | 12 / 55 | %21.8 | %12.9 – %34.4 | %18.1 | %8.9 | 0.1623 |
| 5.5 Üst | 5 | 18 | 90 | 2 | 17 / 88 | %19.3 | %12.4 – %28.8 | %16.4 | %9.0 | 0.1485 |
| 5.5 Üst | 10 | 16 | 160 | 5 | 27 / 155 | %17.4 | %12.3 – %24.2 | %14.5 | %9.1 | 0.1419 |
| İY 1 & İY 1.5 Üst | 1 | 12 | 12 | 0 | 5 / 12 | %41.7 | %19.3 – %68.0 | %31.5 | %13.0 | 0.2142 |
| İY 1 & İY 1.5 Üst | 3 | 11 | 33 | 1 | 8 / 32 | %25.0 | %13.3 – %42.1 | %26.0 | %13.1 | 0.1691 |
| İY 1 & İY 1.5 Üst | 5 | 10 | 50 | 2 | 10 / 48 | %20.8 | %11.7 – %34.3 | %23.7 | %13.3 | 0.1477 |
| İY 1 & İY 1.5 Üst | 10 | 8 | 80 | 6 | 17 / 74 | %23.0 | %14.9 – %33.7 | %21.1 | %12.5 | 0.1711 |
| İY X & İY 1.5 Üst | 1 | 12 | 12 | 0 | 0 / 12 | %0.0 | %0.0 – %24.3 | %13.9 | %9.8 | 0.0195 |
| İY X & İY 1.5 Üst | 3 | 11 | 33 | 3 | 3 / 30 | %10.0 | %3.5 – %25.6 | %13.2 | %9.9 | 0.0934 |
| İY X & İY 1.5 Üst | 5 | 10 | 50 | 3 | 3 / 47 | %6.4 | %2.2 – %17.2 | %12.9 | %10.0 | 0.0652 |
| İY X & İY 1.5 Üst | 10 | 8 | 80 | 4 | 9 / 76 | %11.8 | %6.4 – %21.0 | %12.7 | %9.5 | 0.1055 |
| İY 2 & İY 1.5 Üst | 1 | 12 | 12 | 0 | 5 / 12 | %41.7 | %19.3 – %68.0 | %25.4 | %12.6 | 0.2242 |
| İY 2 & İY 1.5 Üst | 3 | 11 | 33 | 1 | 9 / 32 | %28.1 | %15.6 – %45.4 | %20.8 | %12.7 | 0.1792 |
| İY 2 & İY 1.5 Üst | 5 | 10 | 50 | 0 | 14 / 50 | %28.0 | %17.5 – %41.7 | %18.5 | %12.8 | 0.1857 |
| İY 2 & İY 1.5 Üst | 10 | 8 | 80 | 5 | 18 / 75 | %24.0 | %15.8 – %34.8 | %16.2 | %13.0 | 0.1700 |
| İY/MS 1/1 | 1 | 20 | 20 | 0 | 14 / 20 | %70.0 | %48.1 – %85.5 | %61.8 | %27.0 | 0.1783 |
| İY/MS 1/1 | 3 | 20 | 60 | 1 | 38 / 59 | %64.4 | %51.7 – %75.4 | %56.0 | %27.0 | 0.2388 |
| İY/MS 1/1 | 5 | 20 | 100 | 1 | 56 / 99 | %56.6 | %46.7 – %65.9 | %50.4 | %27.0 | 0.2314 |
| İY/MS 1/1 | 10 | 17 | 170 | 5 | 82 / 165 | %49.7 | %42.2 – %57.2 | %46.3 | %26.9 | 0.2288 |
| İY/MS 1/0 | 1 | 20 | 20 | 1 | 2 / 19 | %10.5 | %2.9 – %31.4 | %6.3 | %6.4 | 0.0958 |
| İY/MS 1/0 | 3 | 20 | 60 | 6 | 4 / 54 | %7.4 | %2.9 – %17.6 | %6.1 | %6.4 | 0.0686 |
| İY/MS 1/0 | 5 | 20 | 100 | 7 | 7 / 93 | %7.5 | %3.7 – %14.7 | %6.0 | %6.4 | 0.0698 |
| İY/MS 1/0 | 10 | 17 | 170 | 13 | 11 / 157 | %7.0 | %4.0 – %12.1 | %6.0 | %6.4 | 0.0653 |
| İY/MS 1/2 | 1 | 20 | 20 | 3 | 2 / 17 | %11.8 | %3.3 – %34.3 | %4.5 | %3.4 | 0.1082 |
| İY/MS 1/2 | 3 | 20 | 60 | 6 | 2 / 54 | %3.7 | %1.0 – %12.5 | %4.1 | %3.4 | 0.0352 |
| İY/MS 1/2 | 5 | 20 | 100 | 7 | 3 / 93 | %3.2 | %1.1 – %9.1 | %3.9 | %3.4 | 0.0308 |
| İY/MS 1/2 | 10 | 17 | 170 | 9 | 5 / 161 | %3.1 | %1.3 – %7.1 | %3.8 | %3.5 | 0.0299 |
| İY/MS 0/1 | 1 | 20 | 20 | 1 | 4 / 19 | %21.1 | %8.5 – %43.3 | %21.0 | %12.1 | 0.1653 |
| İY/MS 0/1 | 3 | 20 | 60 | 3 | 13 / 57 | %22.8 | %13.8 – %35.2 | %20.2 | %12.1 | 0.1761 |
| İY/MS 0/1 | 5 | 20 | 100 | 6 | 17 / 94 | %18.1 | %11.6 – %27.1 | %19.3 | %12.1 | 0.1460 |
| İY/MS 0/1 | 10 | 17 | 170 | 9 | 30 / 161 | %18.6 | %13.4 – %25.4 | %18.7 | %12.4 | 0.1503 |
| İY/MS 0/0 | 1 | 20 | 20 | 1 | 6 / 19 | %31.6 | %15.4 – %54.0 | %22.1 | %14.7 | 0.2187 |
| İY/MS 0/0 | 3 | 20 | 60 | 5 | 19 / 55 | %34.5 | %23.4 – %47.7 | %20.4 | %14.7 | 0.2454 |
| İY/MS 0/0 | 5 | 20 | 100 | 11 | 25 / 89 | %28.1 | %19.8 – %38.2 | %19.1 | %14.7 | 0.2081 |
| İY/MS 0/0 | 10 | 17 | 170 | 16 | 29 / 154 | %18.8 | %13.4 – %25.7 | %18.1 | %14.1 | 0.1478 |
| İY/MS 0/2 | 1 | 20 | 20 | 0 | 3 / 20 | %15.0 | %5.2 – %36.0 | %21.6 | %9.7 | 0.1348 |
| İY/MS 0/2 | 3 | 20 | 60 | 2 | 11 / 58 | %19.0 | %10.9 – %30.9 | %19.9 | %9.7 | 0.1549 |
| İY/MS 0/2 | 5 | 20 | 100 | 5 | 17 / 95 | %17.9 | %11.5 – %26.8 | %18.7 | %9.7 | 0.1472 |
| İY/MS 0/2 | 10 | 17 | 170 | 11 | 23 / 159 | %14.5 | %9.8 – %20.8 | %18.1 | %9.6 | 0.1235 |
| İY/MS 2/1 | 1 | 20 | 20 | 0 | 0 / 20 | %0.0 | %0.0 – %16.1 | %4.4 | %2.6 | 0.0019 |
| İY/MS 2/1 | 3 | 20 | 60 | 1 | 1 / 59 | %1.7 | %0.3 – %9.0 | %4.2 | %2.6 | 0.0174 |
| İY/MS 2/1 | 5 | 20 | 100 | 3 | 3 / 97 | %3.1 | %1.1 – %8.7 | %4.0 | %2.6 | 0.0301 |
| İY/MS 2/1 | 10 | 17 | 170 | 8 | 4 / 162 | %2.5 | %1.0 – %6.2 | %3.9 | %2.6 | 0.0243 |
| İY/MS 2/0 | 1 | 20 | 20 | 1 | 1 / 19 | %5.3 | %0.9 – %24.6 | %6.0 | %5.7 | 0.0497 |
| İY/MS 2/0 | 3 | 20 | 60 | 5 | 4 / 55 | %7.3 | %2.9 – %17.3 | %5.9 | %5.7 | 0.0674 |
| İY/MS 2/0 | 5 | 20 | 100 | 7 | 7 / 93 | %7.5 | %3.7 – %14.7 | %5.8 | %5.7 | 0.0695 |
| İY/MS 2/0 | 10 | 17 | 170 | 13 | 11 / 157 | %7.0 | %4.0 – %12.1 | %5.8 | %5.8 | 0.0653 |
| İY/MS 2/2 | 1 | 20 | 20 | 1 | 13 / 19 | %68.4 | %46.0 – %84.6 | %56.9 | %18.5 | 0.1616 |
| İY/MS 2/2 | 3 | 20 | 60 | 2 | 31 / 58 | %53.4 | %40.8 – %65.7 | %48.7 | %18.5 | 0.2073 |
| İY/MS 2/2 | 5 | 20 | 100 | 6 | 39 / 94 | %41.5 | %32.1 – %51.6 | %42.9 | %18.5 | 0.1894 |
| İY/MS 2/2 | 10 | 17 | 170 | 9 | 61 / 161 | %37.9 | %30.8 – %45.6 | %38.4 | %18.6 | 0.2019 |

### 2026-12-31 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %65.8 | Tutmadı |
| 2 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %54.3 | Tuttu |
| 3 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %52.4 | Tuttu |
| 4 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %46.7 | Tutmadı |
| 5 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %23.2 | Tutmadı |
| 6 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %18.4 | Tutmadı |

</details>

<details><summary>MS X • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %25.8 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %25.1 | Tuttu |
| 3 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %24.6 | Tutmadı |
| 4 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %23.6 | Tuttu |
| 5 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %23.0 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %19.6 | Tuttu |

</details>

<details><summary>MS 2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %58.0 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %51.7 | Tutmadı |
| 3 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %28.6 | Tuttu |
| 4 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %22.8 | Tutmadı |
| 5 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %21.9 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %14.6 | Tutmadı |

</details>

<details><summary>2.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %61.5 | Tuttu |
| 2 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %58.5 | Tuttu |

</details>

<details><summary>KG Var • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %60.5 | Tuttu |
| 2 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %55.7 | Tuttu |

</details>

<details><summary>2.5 Üst &amp; KG Var • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %49.4 | Tuttu |
| 2 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %46.7 | Tuttu |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %45.9 | Tutmadı |
| 2 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %31.3 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %8.5 | Tutmadı |
| 2 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %6.4 | Tuttu |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %18.7 | Tuttu |
| 2 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %9.2 | Tutmadı |

</details>

<details><summary>İY 1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %48.9 | Tuttu |
| 2 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %40.8 | Tuttu |
| 3 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %38.8 | Tuttu |
| 4 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %36.7 | Tutmadı |
| 5 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %21.5 | Tutmadı |
| 6 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %18.4 | Tutmadı |

</details>

<details><summary>İY X • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %41.6 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %41.0 | Tuttu |
| 3 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %40.4 | Tuttu |
| 4 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %38.5 | Tutmadı |
| 5 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %38.4 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %35.2 | Tutmadı |

</details>

<details><summary>İY 2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %41.2 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %37.4 | Tutmadı |
| 3 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %24.9 | Tuttu |
| 4 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %20.8 | Tutmadı |
| 5 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %19.7 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %15.9 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %41.4 | Tutmadı |
| 2 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %39.0 | Tutmadı |

</details>

<details><summary>İY KG Var • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %23.6 | Tutmadı |
| 2 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %22.0 | Tutmadı |

</details>

<details><summary>İki Yarıda KG Var • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %7.7 | Tutmadı |
| 2 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %6.5 | Tutmadı |

</details>

<details><summary>5.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %9.7 | Tutmadı |
| 2 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %8.3 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %24.4 | Tutmadı |
| 2 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %16.2 | Tutmadı |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %13.1 | Tutmadı |
| 2 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %11.6 | Tutmadı |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 2 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %9.7 | Tutmadı |
| 2 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %5.4 | Tutmadı |

</details>

<details><summary>İY/MS 1/1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %43.0 | Tutmadı |
| 2 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %33.6 | Tuttu |
| 3 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %31.8 | Tuttu |
| 4 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %28.4 | Tutmadı |
| 5 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %12.7 | Tutmadı |
| 6 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %9.9 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %5.8 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %5.4 | Tutmadı |
| 3 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %5.3 | Tutmadı |
| 4 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %5.2 | Tutmadı |
| 5 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %4.9 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %4.5 | Tuttu |

</details>

<details><summary>İY/MS 1/2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %3.5 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %3.4 | Tutmadı |
| 3 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %2.5 | Tutmadı |
| 4 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %2.0 | Tutmadı |
| 5 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %1.7 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %1.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %18.8 | Tutmadı |
| 2 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %17.5 | Tutmadı |
| 3 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %17.1 | Tutmadı |
| 4 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %14.9 | Tutmadı |
| 5 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %8.7 | Tutmadı |
| 6 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %7.1 | Tutmadı |

</details>

<details><summary>İY/MS 0/0 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %15.4 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %14.6 | Tuttu |
| 3 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %13.9 | Tuttu |
| 4 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %13.3 | Tutmadı |
| 5 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %12.8 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %10.8 | Tutmadı |

</details>

<details><summary>İY/MS 0/2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %19.5 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %17.8 | Tutmadı |
| 3 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %10.3 | Tutmadı |
| 4 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %8.7 | Tutmadı |
| 5 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %8.6 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %5.6 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %4.0 | Tutmadı |
| 2 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %3.6 | Tutmadı |
| 3 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %3.5 | Tutmadı |
| 4 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %3.1 | Tutmadı |
| 5 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %1.8 | Tutmadı |
| 6 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %1.4 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %5.6 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %5.2 | Tutmadı |
| 3 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %5.1 | Tutmadı |
| 4 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %5.0 | Tutmadı |
| 5 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %4.7 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %4.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 6 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612312000-cavalier-mount-pleasant-fa | 31.12 12.25 | 23.00 | %35.0 | Tutmadı |
| 2 | 202612312000-tivoli-gardens-tru-juice-fc | 31.12 12.25 | 23.00 | %30.5 | Tutmadı |
| 3 | 202612311510-al-kholood-saudi-club-al-hazem-sc | 31.12 07.39 | 18.10 | %15.8 | Tuttu |
| 4 | 202612312000-racing-united-fc-molynes-united-fc | 31.12 12.25 | 23.00 | %12.2 | Tutmadı |
| 5 | 202612312000-portmore-united-fc-arnett-gardens | 31.12 12.25 | 23.00 | %11.4 | Tutmadı |
| 6 | 202612311700-al-ittihad-saudi-club-al-taawoun-saudi-club | 31.12 12.25 | 20.00 | %7.6 | Tutmadı |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 7 | 4/6 · 4/6 | 0.2228 · 0.2264 |
| 12 | 2.5 Üst | 3 | 21 | 12/18 · 12/18 | 0.2146 · 0.2168 |
| 12 | 2.5 Üst | 5 | 25 | 14/20 · 15/20 | 0.2086 · 0.1912 |
| 12 | 2.5 Üst | 10 | 50 | 24/39 · 25/40 | 0.2247 · 0.2226 |
| 12 | 2.5 Üst & KG Var | 1 | 7 | 3/6 · 2/6 | 0.2342 · 0.2409 |
| 12 | 2.5 Üst & KG Var | 3 | 21 | 9/18 · 9/18 | 0.2385 · 0.2394 |
| 12 | 2.5 Üst & KG Var | 5 | 25 | 11/19 · 11/19 | 0.2403 · 0.2390 |
| 12 | 2.5 Üst & KG Var | 10 | 50 | 20/39 · 19/39 | 0.2411 · 0.2357 |
| 12 | KG Var | 1 | 7 | 3/6 · 3/6 | 0.2535 · 0.2566 |
| 12 | KG Var | 3 | 21 | 9/17 · 9/17 | 0.2553 · 0.2495 |
| 12 | KG Var | 5 | 25 | 12/19 · 11/19 | 0.2365 · 0.2446 |
| 12 | KG Var | 10 | 50 | 24/39 · 25/39 | 0.2336 · 0.2273 |
| 18 | 2.5 Üst | 1 | 8 | 4/8 · 4/8 | 0.2524 · 0.2557 |
| 18 | 2.5 Üst | 3 | 21 | 12/21 · 12/21 | 0.2157 · 0.2165 |
| 18 | 2.5 Üst | 5 | 20 | 13/20 · 13/20 | 0.2184 · 0.2194 |
| 18 | 2.5 Üst | 10 | 20 | 13/20 · 13/20 | 0.2023 · 0.2010 |
| 18 | 2.5 Üst & KG Var | 1 | 8 | 2/8 · 2/8 | 0.2152 · 0.2188 |
| 18 | 2.5 Üst & KG Var | 3 | 21 | 7/21 · 7/21 | 0.2338 · 0.2344 |
| 18 | 2.5 Üst & KG Var | 5 | 20 | 9/20 · 9/20 | 0.2395 · 0.2413 |
| 18 | 2.5 Üst & KG Var | 10 | 20 | 11/20 · 10/20 | 0.2391 · 0.2357 |
| 18 | KG Var | 1 | 8 | 4/8 · 3/8 | 0.2282 · 0.2663 |
| 18 | KG Var | 3 | 21 | 11/21 · 12/21 | 0.2603 · 0.2486 |
| 18 | KG Var | 5 | 20 | 11/20 · 11/20 | 0.2426 · 0.2449 |
| 18 | KG Var | 10 | 20 | 14/20 · 14/20 | 0.2148 · 0.2137 |

Birleşik pazarda günlük ilk beşin doğrulanan sonuçları

| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |
|---|---|---:|---:|---:|---:|
| 12 | Kapanış | 11 | 1 | 3 | 4 |
| 12 | Gol uzmanı v1 (gölge) | 11 | 1 | 3 | 4 |
| 18 | Kapanış | 9 | 3 | 3 | 5 |
| 18 | Gol uzmanı v1 (gölge) | 9 | 3 | 3 | 5 |

### İlk beşten eleme deneyi

21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.

| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 2.5 Üst | 61.68% | 5 | 0 | 14/20 | 20 | 12/16 |
| 12 | 2.5 Üst & KG Var | 48.43% | 5 | 0 | 11/19 | 24 | 11/18 |
| 12 | KG Var | 59.40% | 5 | 0 | 12/19 | 21 | 9/15 |
| 18 | 2.5 Üst | 61.68% | 4 | 1 | 13/20 | 13 | 9/13 |
| 18 | 2.5 Üst & KG Var | 48.43% | 4 | 0 | 9/20 | 14 | 7/14 |
| 18 | KG Var | 59.40% | 4 | 0 | 11/20 | 14 | 9/14 |

### Üst ve KG Var için eşit sayıda seçim

Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. İki listede de tüm sonuçların doğrulandığı günler puanlanır. İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.

| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |
|---|---|---:|---:|---:|---:|---:|
| 12 | Eleme | 3/5 | 14 | 0 | 9 / 9 | 0 / 0 |
| 12 | İlk 3 | 6/7 | 18 | 0 | 9 / 9 | 0 / 0 |
| 12 | İlk 5 | 3/5 | 15 | 0 | 9 / 9 | 0 / 0 |
| 18 | Eleme | 4/4 | 14 | 1 | 7 / 7 | 1 / 1 |
| 18 | İlk 3 | 7/7 | 21 | 1 | 7 / 7 | 0 / 0 |
| 18 | İlk 5 | 4/4 | 20 | 2 | 9 / 9 | 1 / 1 |
