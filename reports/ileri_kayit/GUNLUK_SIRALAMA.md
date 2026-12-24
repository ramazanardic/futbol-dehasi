# Günlük tahmin sıralaması

Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.

TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.

İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.

İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.

MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.

## 12.00 • 2026-12-13 – 2026-12-24

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 12 | 12 | 4 | 6 / 8 | %75.0 | %40.9 – %92.9 | %90.1 | %42.8 | 0.2042 |
| MS 1 | 3 | 12 | 36 | 5 | 27 / 31 | %87.1 | %71.1 – %94.9 | %85.3 | %42.8 | 0.1123 |
| MS 1 | 5 | 12 | 60 | 7 | 43 / 53 | %81.1 | %68.6 – %89.4 | %81.3 | %42.8 | 0.1426 |
| MS 1 | 10 | 12 | 120 | 14 | 78 / 106 | %73.6 | %64.5 – %81.0 | %74.1 | %42.8 | 0.1648 |
| MS X | 1 | 12 | 12 | 3 | 5 / 9 | %55.6 | %26.7 – %81.1 | %34.3 | %24.3 | 0.2877 |
| MS X | 3 | 12 | 36 | 5 | 13 / 31 | %41.9 | %26.4 – %59.2 | %33.0 | %24.3 | 0.2506 |
| MS X | 5 | 12 | 60 | 9 | 15 / 51 | %29.4 | %18.7 – %43.0 | %32.4 | %24.3 | 0.2053 |
| MS X | 10 | 12 | 120 | 16 | 32 / 104 | %30.8 | %22.7 – %40.2 | %30.9 | %24.3 | 0.2109 |
| MS 2 | 1 | 12 | 12 | 1 | 11 / 11 | %100.0 | %74.1 – %100.0 | %89.1 | %32.9 | 0.0151 |
| MS 2 | 3 | 12 | 36 | 3 | 29 / 33 | %87.9 | %72.7 – %95.2 | %82.3 | %32.9 | 0.1030 |
| MS 2 | 5 | 12 | 60 | 4 | 44 / 56 | %78.6 | %66.2 – %87.3 | %76.6 | %32.9 | 0.1469 |
| MS 2 | 10 | 12 | 120 | 10 | 71 / 110 | %64.5 | %55.3 – %72.9 | %66.8 | %32.9 | 0.1921 |
| 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %79.1 | %54.4 | 0.1992 |
| 2.5 Üst | 3 | 12 | 36 | 0 | 26 / 36 | %72.2 | %56.0 – %84.2 | %75.5 | %54.4 | 0.2013 |
| 2.5 Üst | 5 | 12 | 60 | 1 | 42 / 59 | %71.2 | %58.6 – %81.2 | %73.3 | %54.4 | 0.2082 |
| 2.5 Üst | 10 | 12 | 120 | 7 | 74 / 113 | %65.5 | %56.3 – %73.6 | %69.4 | %54.4 | 0.2168 |
| KG Var | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %66.8 | %55.6 | 0.2384 |
| KG Var | 3 | 12 | 36 | 2 | 21 / 34 | %61.8 | %45.0 – %76.1 | %65.9 | %55.6 | 0.2435 |
| KG Var | 5 | 12 | 60 | 2 | 37 / 58 | %63.8 | %50.9 – %74.9 | %64.9 | %55.6 | 0.2404 |
| KG Var | 10 | 12 | 120 | 11 | 66 / 109 | %60.6 | %51.2 – %69.2 | %62.6 | %55.6 | 0.2388 |
| 2.5 Üst & KG Var | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %58.0 | %43.4 | 0.2402 |
| 2.5 Üst & KG Var | 3 | 12 | 36 | 2 | 21 / 34 | %61.8 | %45.0 – %76.1 | %57.1 | %43.4 | 0.2557 |
| 2.5 Üst & KG Var | 5 | 12 | 60 | 3 | 33 / 57 | %57.9 | %45.0 – %69.8 | %55.7 | %43.4 | 0.2457 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 9 | 58 / 111 | %52.3 | %43.0 – %61.3 | %52.9 | %43.4 | 0.2513 |
| MS 1 & 2.5 Üst | 1 | 12 | 12 | 0 | 9 / 12 | %75.0 | %46.8 – %91.1 | %69.6 | %26.3 | 0.2063 |
| MS 1 & 2.5 Üst | 3 | 12 | 36 | 1 | 21 / 35 | %60.0 | %43.6 – %74.4 | %62.1 | %26.3 | 0.2383 |
| MS 1 & 2.5 Üst | 5 | 12 | 60 | 2 | 31 / 58 | %53.4 | %40.8 – %65.7 | %57.4 | %26.3 | 0.2312 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 7 | 50 / 113 | %44.2 | %35.4 – %53.4 | %50.3 | %26.3 | 0.2220 |
| MS X & 2.5 Üst | 1 | 12 | 12 | 0 | 1 / 12 | %8.3 | %1.5 – %35.4 | %10.2 | %7.8 | 0.0748 |
| MS X & 2.5 Üst | 3 | 12 | 36 | 1 | 1 / 35 | %2.9 | %0.5 – %14.5 | %9.8 | %7.8 | 0.0318 |
| MS X & 2.5 Üst | 5 | 12 | 60 | 2 | 6 / 58 | %10.3 | %4.8 – %20.8 | %9.6 | %7.8 | 0.0910 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 11 | 11 / 109 | %10.1 | %5.7 – %17.2 | %8.9 | %7.8 | 0.0903 |
| MS 2 & 2.5 Üst | 1 | 12 | 12 | 0 | 10 / 12 | %83.3 | %55.2 – %95.3 | %64.0 | %20.3 | 0.1847 |
| MS 2 & 2.5 Üst | 3 | 12 | 36 | 1 | 22 / 35 | %62.9 | %46.3 – %76.8 | %56.2 | %20.3 | 0.2266 |
| MS 2 & 2.5 Üst | 5 | 12 | 60 | 2 | 33 / 58 | %56.9 | %44.1 – %68.8 | %51.4 | %20.3 | 0.2336 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 8 | 47 / 112 | %42.0 | %33.2 – %51.2 | %42.9 | %20.3 | 0.2162 |
| İY 1 | 1 | 12 | 12 | 4 | 5 / 8 | %62.5 | %30.6 – %86.3 | %71.6 | %34.8 | 0.2465 |
| İY 1 | 3 | 12 | 36 | 5 | 21 / 31 | %67.7 | %50.1 – %81.4 | %65.7 | %34.8 | 0.2327 |
| İY 1 | 5 | 12 | 60 | 8 | 36 / 52 | %69.2 | %55.7 – %80.1 | %62.2 | %34.8 | 0.2246 |
| İY 1 | 10 | 12 | 120 | 15 | 60 / 105 | %57.1 | %47.6 – %66.2 | %56.2 | %34.8 | 0.2254 |
| İY X | 1 | 12 | 12 | 0 | 8 / 12 | %66.7 | %39.1 – %86.2 | %50.0 | %36.7 | 0.2329 |
| İY X | 3 | 12 | 36 | 6 | 19 / 30 | %63.3 | %45.5 – %78.1 | %48.8 | %36.7 | 0.2450 |
| İY X | 5 | 12 | 60 | 12 | 26 / 48 | %54.2 | %40.3 – %67.4 | %47.9 | %36.7 | 0.2388 |
| İY X | 10 | 12 | 120 | 23 | 49 / 97 | %50.5 | %40.7 – %60.3 | %46.4 | %36.7 | 0.2439 |
| İY 2 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %69.7 | %28.5 | 0.1955 |
| İY 2 | 3 | 12 | 36 | 3 | 22 / 33 | %66.7 | %49.6 – %80.2 | %62.3 | %28.5 | 0.2058 |
| İY 2 | 5 | 12 | 60 | 4 | 34 / 56 | %60.7 | %47.6 – %72.4 | %57.0 | %28.5 | 0.2170 |
| İY 2 | 10 | 12 | 120 | 11 | 58 / 109 | %53.2 | %43.9 – %62.3 | %49.4 | %28.5 | 0.2267 |
| İY 1.5 Üst | 1 | 12 | 12 | 0 | 7 / 12 | %58.3 | %32.0 – %80.7 | %56.6 | %37.1 | 0.2672 |
| İY 1.5 Üst | 3 | 12 | 36 | 1 | 18 / 35 | %51.4 | %35.6 – %67.0 | %52.9 | %37.1 | 0.2527 |
| İY 1.5 Üst | 5 | 12 | 60 | 3 | 26 / 57 | %45.6 | %33.4 – %58.4 | %50.9 | %37.1 | 0.2537 |
| İY 1.5 Üst | 10 | 12 | 120 | 9 | 49 / 111 | %44.1 | %35.3 – %53.4 | %47.7 | %37.1 | 0.2487 |
| İY KG Var | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %28.5 | %20.9 | 0.1800 |
| İY KG Var | 3 | 12 | 36 | 5 | 8 / 31 | %25.8 | %13.7 – %43.2 | %28.0 | %20.9 | 0.2073 |
| İY KG Var | 5 | 12 | 60 | 6 | 14 / 54 | %25.9 | %16.1 – %38.9 | %27.3 | %20.9 | 0.1981 |
| İY KG Var | 10 | 12 | 120 | 14 | 26 / 106 | %24.5 | %17.3 – %33.5 | %25.7 | %20.9 | 0.1899 |
| İki Yarıda KG Var | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %11.2 | %5.9 | 0.0133 |
| İki Yarıda KG Var | 3 | 12 | 36 | 5 | 2 / 31 | %6.5 | %1.8 – %20.7 | %10.7 | %5.9 | 0.0647 |
| İki Yarıda KG Var | 5 | 12 | 60 | 6 | 5 / 54 | %9.3 | %4.0 – %19.9 | %10.2 | %5.9 | 0.0853 |
| İki Yarıda KG Var | 10 | 12 | 120 | 14 | 8 / 106 | %7.5 | %3.9 – %14.2 | %9.2 | %5.9 | 0.0708 |
| 5.5 Üst | 1 | 12 | 12 | 0 | 2 / 12 | %16.7 | %4.7 – %44.8 | %24.4 | %8.3 | 0.1509 |
| 5.5 Üst | 3 | 12 | 36 | 0 | 10 / 36 | %27.8 | %15.8 – %44.0 | %20.7 | %8.3 | 0.2087 |
| 5.5 Üst | 5 | 12 | 60 | 1 | 11 / 59 | %18.6 | %10.7 – %30.4 | %18.8 | %8.3 | 0.1487 |
| 5.5 Üst | 10 | 12 | 120 | 7 | 19 / 113 | %16.8 | %11.0 – %24.8 | %15.7 | %8.3 | 0.1358 |
| İY 1 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 2 / 5 | %40.0 | %11.8 – %76.9 | %38.8 | %11.4 | 0.2040 |
| İY 1 & İY 1.5 Üst | 3 | 5 | 15 | 1 | 3 / 14 | %21.4 | %7.6 – %47.6 | %33.0 | %11.4 | 0.1573 |
| İY 1 & İY 1.5 Üst | 5 | 5 | 25 | 1 | 3 / 24 | %12.5 | %4.3 – %31.0 | %28.5 | %11.4 | 0.1154 |
| İY 1 & İY 1.5 Üst | 10 | 5 | 50 | 7 | 7 / 43 | %16.3 | %8.1 – %30.0 | %24.4 | %11.4 | 0.1361 |
| İY X & İY 1.5 Üst | 1 | 5 | 5 | 0 | 0 / 5 | %0.0 | %0.0 – %43.4 | %14.0 | %9.7 | 0.0196 |
| İY X & İY 1.5 Üst | 3 | 5 | 15 | 2 | 1 / 13 | %7.7 | %1.4 – %33.3 | %13.7 | %9.7 | 0.0757 |
| İY X & İY 1.5 Üst | 5 | 5 | 25 | 2 | 3 / 23 | %13.0 | %4.5 – %32.1 | %13.6 | %9.7 | 0.1154 |
| İY X & İY 1.5 Üst | 10 | 5 | 50 | 7 | 5 / 43 | %11.6 | %5.1 – %24.5 | %13.0 | %9.7 | 0.1045 |
| İY 2 & İY 1.5 Üst | 1 | 5 | 5 | 0 | 3 / 5 | %60.0 | %23.1 – %88.2 | %34.1 | %11.9 | 0.3637 |
| İY 2 & İY 1.5 Üst | 3 | 5 | 15 | 1 | 5 / 14 | %35.7 | %16.3 – %61.2 | %28.1 | %11.9 | 0.2211 |
| İY 2 & İY 1.5 Üst | 5 | 5 | 25 | 2 | 8 / 23 | %34.8 | %18.8 – %55.1 | %25.0 | %11.9 | 0.2187 |
| İY 2 & İY 1.5 Üst | 10 | 5 | 50 | 7 | 12 / 43 | %27.9 | %16.7 – %42.7 | %20.2 | %11.9 | 0.1955 |
| İY/MS 1/1 | 1 | 12 | 12 | 4 | 5 / 8 | %62.5 | %30.6 – %86.3 | %69.6 | %25.2 | 0.2436 |
| İY/MS 1/1 | 3 | 12 | 36 | 5 | 21 / 31 | %67.7 | %50.1 – %81.4 | %62.9 | %25.2 | 0.2367 |
| İY/MS 1/1 | 5 | 12 | 60 | 7 | 33 / 53 | %62.3 | %48.8 – %74.1 | %58.5 | %25.2 | 0.2378 |
| İY/MS 1/1 | 10 | 12 | 120 | 15 | 54 / 105 | %51.4 | %42.0 – %60.8 | %51.8 | %25.2 | 0.2292 |
| İY/MS 1/0 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %6.3 | %6.2 | 0.1784 |
| İY/MS 1/0 | 3 | 12 | 36 | 6 | 2 / 30 | %6.7 | %1.8 – %21.3 | %6.3 | %6.2 | 0.0621 |
| İY/MS 1/0 | 5 | 12 | 60 | 9 | 2 / 51 | %3.9 | %1.1 – %13.2 | %6.2 | %6.2 | 0.0381 |
| İY/MS 1/0 | 10 | 12 | 120 | 19 | 6 / 101 | %5.9 | %2.8 – %12.4 | %6.1 | %6.2 | 0.0558 |
| İY/MS 1/2 | 1 | 12 | 12 | 2 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.4 | 0.1846 |
| İY/MS 1/2 | 3 | 12 | 36 | 5 | 2 / 31 | %6.5 | %1.8 – %20.7 | %4.4 | %3.4 | 0.0608 |
| İY/MS 1/2 | 5 | 12 | 60 | 7 | 4 / 53 | %7.5 | %3.0 – %17.9 | %4.3 | %3.4 | 0.0708 |
| İY/MS 1/2 | 10 | 12 | 120 | 12 | 4 / 108 | %3.7 | %1.4 – %9.1 | %4.0 | %3.4 | 0.0354 |
| İY/MS 0/1 | 1 | 12 | 12 | 3 | 0 / 9 | %0.0 | %0.0 – %29.9 | %22.1 | %15.0 | 0.0490 |
| İY/MS 0/1 | 3 | 12 | 36 | 4 | 6 / 32 | %18.8 | %8.9 – %35.3 | %21.1 | %15.0 | 0.1545 |
| İY/MS 0/1 | 5 | 12 | 60 | 8 | 11 / 52 | %21.2 | %12.2 – %34.0 | %20.6 | %15.0 | 0.1683 |
| İY/MS 0/1 | 10 | 12 | 120 | 15 | 19 / 105 | %18.1 | %11.9 – %26.5 | %19.7 | %15.0 | 0.1489 |
| İY/MS 0/0 | 1 | 12 | 12 | 0 | 4 / 12 | %33.3 | %13.8 – %60.9 | %23.0 | %12.3 | 0.2247 |
| İY/MS 0/0 | 3 | 12 | 36 | 7 | 8 / 29 | %27.6 | %14.7 – %45.7 | %21.9 | %12.3 | 0.1984 |
| İY/MS 0/0 | 5 | 12 | 60 | 12 | 9 / 48 | %18.8 | %10.2 – %31.9 | %21.3 | %12.3 | 0.1489 |
| İY/MS 0/0 | 10 | 12 | 120 | 22 | 19 / 98 | %19.4 | %12.8 – %28.3 | %19.8 | %12.3 | 0.1543 |
| İY/MS 0/2 | 1 | 12 | 12 | 1 | 1 / 11 | %9.1 | %1.6 – %37.7 | %22.6 | %9.4 | 0.1006 |
| İY/MS 0/2 | 3 | 12 | 36 | 5 | 7 / 31 | %22.6 | %11.4 – %39.8 | %21.5 | %9.4 | 0.1762 |
| İY/MS 0/2 | 5 | 12 | 60 | 5 | 12 / 55 | %21.8 | %12.9 – %34.4 | %20.7 | %9.4 | 0.1725 |
| İY/MS 0/2 | 10 | 12 | 120 | 13 | 23 / 107 | %21.5 | %14.8 – %30.2 | %19.5 | %9.4 | 0.1694 |
| İY/MS 2/1 | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %4.5 | %2.7 | 0.0020 |
| İY/MS 2/1 | 3 | 12 | 36 | 9 | 0 / 27 | %0.0 | %0.0 – %12.5 | %4.4 | %2.7 | 0.0020 |
| İY/MS 2/1 | 5 | 12 | 60 | 12 | 0 / 48 | %0.0 | %0.0 – %7.4 | %4.3 | %2.7 | 0.0018 |
| İY/MS 2/1 | 10 | 12 | 120 | 17 | 5 / 103 | %4.9 | %2.1 – %10.9 | %4.0 | %2.7 | 0.0464 |
| İY/MS 2/0 | 1 | 12 | 12 | 2 | 0 / 10 | %0.0 | %0.0 – %27.8 | %6.1 | %5.9 | 0.0037 |
| İY/MS 2/0 | 3 | 12 | 36 | 6 | 3 / 30 | %10.0 | %3.5 – %25.6 | %6.1 | %5.9 | 0.0914 |
| İY/MS 2/0 | 5 | 12 | 60 | 8 | 3 / 52 | %5.8 | %2.0 – %15.6 | %6.0 | %5.9 | 0.0542 |
| İY/MS 2/0 | 10 | 12 | 120 | 19 | 6 / 101 | %5.9 | %2.8 – %12.4 | %5.9 | %5.9 | 0.0558 |
| İY/MS 2/2 | 1 | 12 | 12 | 1 | 8 / 11 | %72.7 | %43.4 – %90.3 | %67.6 | %19.9 | 0.1963 |
| İY/MS 2/2 | 3 | 12 | 36 | 3 | 20 / 33 | %60.6 | %43.7 – %75.3 | %59.2 | %19.9 | 0.2155 |
| İY/MS 2/2 | 5 | 12 | 60 | 4 | 30 / 56 | %53.6 | %40.7 – %66.0 | %53.1 | %19.9 | 0.2188 |
| İY/MS 2/2 | 10 | 12 | 120 | 12 | 47 / 108 | %43.5 | %34.5 – %52.9 | %44.3 | %19.9 | 0.2159 |

### 2026-12-24 • 12.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %92.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %89.0 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %84.4 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %73.1 | Eksik |
| 5 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %63.9 | Tutmadı |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %62.2 | Tuttu |
| 7 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %43.1 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %41.0 | Eksik |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %40.7 | Tutmadı |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %38.3 | Tutmadı |

</details>

<details><summary>MS X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %35.1 | Tuttu |
| 2 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %35.1 | Tutmadı |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %34.3 | Eksik |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %33.2 | Tutmadı |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %33.1 | Eksik |
| 6 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %32.8 | Tuttu |
| 8 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %32.6 | Tuttu |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %31.9 | Tutmadı |

</details>

<details><summary>MS 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %93.4 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %68.5 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %67.3 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %55.2 | Eksik |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %54.2 | Tuttu |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %52.2 | Eksik |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %50.5 | Tuttu |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %48.2 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %46.2 | Tuttu |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %45.6 | Tutmadı |

</details>

<details><summary>2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %75.6 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %64.5 | Tuttu |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %58.6 | Tuttu |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %58.5 | Eksik |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %57.0 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %57.0 | Tuttu |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %56.8 | Tuttu |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %50.0 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %47.1 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %45.9 | Tutmadı |

</details>

<details><summary>KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %60.0 | Tuttu |
| 2 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %59.5 | Tuttu |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %59.2 | Eksik |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %59.1 | Tuttu |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %58.8 | Tuttu |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %58.7 | Tuttu |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %55.7 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %52.9 | Tutmadı |
| 9 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %51.6 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %50.2 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %51.1 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %48.3 | Eksik |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %47.9 | Tuttu |
| 4 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %47.9 | Tuttu |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %47.8 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %47.3 | Tuttu |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %46.9 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %42.4 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %39.0 | Tutmadı |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %37.0 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %68.3 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %45.1 | Tuttu |
| 3 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %24.3 | Eksik |
| 4 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %21.1 | Tutmadı |
| 5 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %18.0 | Tutmadı |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %17.1 | Tutmadı |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %15.3 | Tutmadı |
| 8 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %15.3 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %15.2 | Eksik |
| 10 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %14.0 | Tutmadı |

</details>

<details><summary>MS X &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %8.3 | Tutmadı |
| 2 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %8.1 | Tutmadı |
| 3 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %8.0 | Tutmadı |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.0 | Eksik |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.8 | Tutmadı |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %7.7 | Tutmadı |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %7.5 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %6.6 | Tutmadı |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.2 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.7 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %36.7 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %35.3 | Eksik |
| 3 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %33.6 | Tuttu |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %31.9 | Tutmadı |
| 6 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %30.5 | Tuttu |
| 7 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %19.5 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %18.1 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %18.1 | Tutmadı |
| 10 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %18.0 | Eksik |

</details>

<details><summary>İY 1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %77.6 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %71.8 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %65.4 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %54.0 | Eksik |
| 5 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %47.0 | Tutmadı |
| 6 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %46.8 | Tutmadı |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %32.4 | Eksik |
| 8 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %30.9 | Tutmadı |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %30.8 | Tutmadı |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %30.2 | Tutmadı |

</details>

<details><summary>İY X • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %51.1 | Tuttu |
| 2 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %49.7 | Tuttu |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %49.0 | Eksik |
| 4 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %48.6 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %48.4 | Eksik |
| 6 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %48.4 | Tuttu |
| 7 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %48.1 | Tuttu |
| 8 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %47.6 | Tuttu |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %46.2 | Eksik |
| 10 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %45.8 | Tutmadı |

</details>

<details><summary>İY 2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %77.3 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %48.1 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %47.8 | Eksik |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %40.1 | Tuttu |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %39.1 | Eksik |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.9 | Eksik |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %37.8 | Tutmadı |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %36.2 | Tuttu |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %35.2 | Tuttu |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %31.9 | Tutmadı |

</details>

<details><summary>İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %53.5 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %43.7 | Tuttu |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %38.9 | Tuttu |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.8 | Eksik |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %37.8 | Tuttu |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %37.8 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %37.7 | Tuttu |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %33.2 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.1 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %30.5 | Tutmadı |

</details>

<details><summary>İY KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %24.4 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %22.9 | Eksik |
| 3 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %22.8 | Tuttu |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %22.7 | Tuttu |
| 5 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %22.6 | Tutmadı |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %22.4 | Tuttu |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %22.1 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %20.2 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %18.5 | Tutmadı |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %17.3 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %8.1 | Tutmadı |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %7.2 | Eksik |
| 3 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %7.2 | Tutmadı |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %7.1 | Tutmadı |
| 5 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.1 | Tuttu |
| 6 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %7.0 | Tuttu |
| 7 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %6.2 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.7 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %4.8 | Tutmadı |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.1 | Eksik |

</details>

<details><summary>5.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %20.0 | Tutmadı |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %11.3 | Tutmadı |
| 3 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %8.1 | Tuttu |
| 4 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.1 | Eksik |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %7.5 | Tutmadı |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %7.5 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %7.5 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.1 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.2 | Eksik |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %4.0 | Tutmadı |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %40.9 | Tuttu |
| 2 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %24.1 | Tutmadı |
| 3 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %12.2 | Eksik |
| 4 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %10.4 | Tutmadı |
| 5 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %9.6 | Tutmadı |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %9.1 | Tutmadı |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %8.4 | Tutmadı |
| 8 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.3 | Eksik |
| 9 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %7.8 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %7.5 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %12.9 | Tutmadı |
| 2 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %12.8 | Tutmadı |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %12.8 | Eksik |
| 4 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %12.7 | Tuttu |
| 5 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %12.7 | Tuttu |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %12.6 | Tutmadı |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %12.0 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %11.4 | Tutmadı |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %10.7 | Eksik |
| 10 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %10.6 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 14 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %18.4 | Tuttu |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %17.7 | Eksik |
| 3 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %16.8 | Tutmadı |
| 4 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %15.9 | Tutmadı |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %15.5 | Eksik |
| 6 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %15.2 | Tuttu |
| 7 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %9.2 | Eksik |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %9.0 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %8.7 | Tutmadı |
| 10 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %8.4 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %75.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %69.3 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %62.3 | Tuttu |
| 4 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %49.3 | Eksik |
| 5 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %40.9 | Tutmadı |
| 6 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %40.4 | Tutmadı |
| 7 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %24.3 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %24.0 | Eksik |
| 9 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %23.3 | Tutmadı |
| 10 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %22.0 | Tutmadı |

</details>

<details><summary>İY/MS 1/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %6.3 | Tuttu |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %6.3 | Tutmadı |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.1 | Eksik |
| 4 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %6.0 | Eksik |
| 5 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %6.0 | Eksik |
| 6 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %5.9 | Tutmadı |
| 7 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.9 | Eksik |
| 8 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %5.8 | Tutmadı |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %5.8 | Tutmadı |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.7 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %4.2 | Eksik |
| 2 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %3.9 | Tutmadı |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %3.8 | Eksik |
| 4 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %3.8 | Eksik |
| 5 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %3.7 | Tutmadı |
| 6 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %3.6 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %3.5 | Tutmadı |
| 8 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %3.5 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %3.2 | Eksik |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %2.4 | Tutmadı |

</details>

<details><summary>İY/MS 0/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %20.0 | Eksik |
| 2 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %19.3 | Tutmadı |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %18.2 | Tutmadı |
| 4 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %17.6 | Tuttu |
| 5 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %16.8 | Tutmadı |
| 6 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %15.6 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %15.3 | Tutmadı |
| 8 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %14.2 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %13.8 | Tutmadı |
| 10 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %13.1 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-haras-el-hodood-maleyet-kafr-el-zayiat | 24.12 07.34 | 15.30 | %24.4 | Tutmadı |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %22.8 | Tuttu |
| 3 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %22.6 | Eksik |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %22.5 | Tutmadı |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %21.7 | Eksik |
| 6 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %21.6 | Eksik |
| 7 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %21.3 | Tuttu |
| 8 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %21.0 | Tutmadı |
| 9 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %20.2 | Tutmadı |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %20.0 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %21.7 | Eksik |
| 2 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %20.9 | Eksik |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %19.3 | Eksik |
| 4 | 202612241230-tanta-kahraba-ismailia | 24.12 06.18 | 15.30 | %18.0 | Tuttu |
| 5 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %17.8 | Tutmadı |
| 6 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %17.4 | Tutmadı |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %16.9 | Eksik |
| 8 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %16.6 | Tuttu |
| 9 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %16.1 | Tutmadı |
| 10 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %15.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/1 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241250-al-nasr-dubai-csc-khor-fakkan-club | 24.12 06.18 | 15.50 | %4.2 | Tutmadı |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %4.2 | Eksik |
| 3 | 202612241000-gazisehir-gaziantep-f-k-balikesirspor | 24.12 05.18 | 13.00 | %4.0 | Tutmadı |
| 4 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %3.9 | Eksik |
| 5 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %3.8 | Eksik |
| 6 | 202612241400-goztepe-corum-belediyespor | 24.12 06.18 | 17.00 | %3.7 | Tutmadı |
| 7 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %2.8 | Eksik |
| 8 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %2.5 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %2.4 | Tutmadı |
| 10 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %2.3 | Tutmadı |

</details>

<details><summary>İY/MS 2/0 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241230-al-nasr-egypt-telecom-egypt-sc | 24.12 11.35 | 15.30 | %6.1 | Tutmadı |
| 2 | 202612241230-la-viena-fc-baladeyet-al-mahalla | 24.12 06.18 | 15.30 | %6.1 | Tutmadı |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %5.8 | Eksik |
| 4 | 202612241000-fk-karvan-yevlakh-sabail-fk | 24.12 07.34 | 13.00 | %5.8 | Eksik |
| 5 | 202612241500-el-ittihad-fc-masr | 24.12 06.18 | 18.00 | %5.7 | Eksik |
| 6 | 202612241230-ismaily-team-fc | 24.12 06.18 | 15.30 | %5.6 | Tutmadı |
| 7 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %5.6 | Tutmadı |
| 8 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.6 | Eksik |
| 9 | 202612241200-al-jazeera-amman-al-arabi-irbid | 24.12 07.18 | 15.00 | %5.6 | Tutmadı |
| 10 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %5.5 | Tutmadı |

</details>

<details><summary>İY/MS 2/2 • 27 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %75.7 | Eksik |
| 2 | 202612241000-baku-sporting-ganjabasar-fk | 24.12 07.18 | 13.00 | %43.3 | Eksik |
| 3 | 202612241000-baku-sporting-cabrayil | 24.12 07.34 | 13.00 | %42.6 | Eksik |
| 4 | 202612241200-keciorengucu-kocaelispor | 24.12 06.18 | 15.00 | %32.9 | Tuttu |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 6 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %31.5 | Eksik |
| 7 | 202612241200-lamphun-warriors-fc-ratchaburi-fc | 24.12 06.18 | 15.00 | %30.2 | Tutmadı |
| 8 | 202612241100-pattani-fc-chonburi-fc | 24.12 06.18 | 14.00 | %28.5 | Tutmadı |
| 9 | 202612241425-khaitan-al-tadamon | 24.12 09.35 | 17.25 | %27.2 | Tuttu |
| 10 | 202612241230-el-entag-el-harby-fc-masar | 24.12 07.34 | 15.30 | %25.3 | Tutmadı |

</details>

## 18.00 • 2026-12-12 – 2026-12-24

| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| MS 1 | 1 | 13 | 13 | 1 | 11 / 12 | %91.7 | %64.6 – %98.5 | %87.9 | %42.4 | 0.0788 |
| MS 1 | 3 | 13 | 39 | 3 | 32 / 36 | %88.9 | %74.7 – %95.6 | %83.9 | %42.4 | 0.1014 |
| MS 1 | 5 | 13 | 65 | 5 | 48 / 60 | %80.0 | %68.2 – %88.2 | %79.9 | %42.4 | 0.1452 |
| MS 1 | 10 | 13 | 130 | 12 | 86 / 118 | %72.9 | %64.2 – %80.1 | %72.5 | %42.4 | 0.1694 |
| MS X | 1 | 13 | 13 | 3 | 5 / 10 | %50.0 | %23.7 – %76.3 | %33.3 | %25.0 | 0.2848 |
| MS X | 3 | 13 | 39 | 6 | 14 / 33 | %42.4 | %27.2 – %59.2 | %31.6 | %25.0 | 0.2578 |
| MS X | 5 | 13 | 65 | 11 | 24 / 54 | %44.4 | %32.0 – %57.6 | %30.6 | %25.0 | 0.2659 |
| MS X | 10 | 13 | 130 | 17 | 44 / 113 | %38.9 | %30.5 – %48.2 | %29.1 | %25.0 | 0.2463 |
| MS 2 | 1 | 13 | 13 | 1 | 11 / 12 | %91.7 | %64.6 – %98.5 | %84.2 | %32.5 | 0.0594 |
| MS 2 | 3 | 13 | 39 | 3 | 30 / 36 | %83.3 | %68.1 – %92.1 | %77.7 | %32.5 | 0.1273 |
| MS 2 | 5 | 13 | 65 | 8 | 42 / 57 | %73.7 | %61.0 – %83.4 | %72.1 | %32.5 | 0.1492 |
| MS 2 | 10 | 13 | 130 | 15 | 66 / 115 | %57.4 | %48.3 – %66.0 | %61.6 | %32.5 | 0.1969 |
| 2.5 Üst | 1 | 13 | 13 | 1 | 9 / 12 | %75.0 | %46.8 – %91.1 | %80.9 | %54.4 | 0.1902 |
| 2.5 Üst | 3 | 13 | 39 | 4 | 24 / 35 | %68.6 | %52.0 – %81.4 | %76.9 | %54.4 | 0.2150 |
| 2.5 Üst | 5 | 13 | 65 | 7 | 39 / 58 | %67.2 | %54.4 – %77.9 | %74.3 | %54.4 | 0.2226 |
| 2.5 Üst | 10 | 12 | 120 | 5 | 76 / 115 | %66.1 | %57.0 – %74.1 | %70.2 | %54.4 | 0.2236 |
| KG Var | 1 | 13 | 13 | 3 | 5 / 10 | %50.0 | %23.7 – %76.3 | %69.5 | %54.0 | 0.2949 |
| KG Var | 3 | 13 | 39 | 7 | 22 / 32 | %68.8 | %51.4 – %82.0 | %67.0 | %54.0 | 0.2231 |
| KG Var | 5 | 13 | 65 | 9 | 31 / 56 | %55.4 | %42.4 – %67.6 | %65.6 | %54.0 | 0.2570 |
| KG Var | 10 | 12 | 120 | 7 | 73 / 113 | %64.6 | %55.4 – %72.8 | %63.0 | %54.0 | 0.2359 |
| 2.5 Üst & KG Var | 1 | 13 | 13 | 3 | 6 / 10 | %60.0 | %31.3 – %83.2 | %61.4 | %40.6 | 0.2595 |
| 2.5 Üst & KG Var | 3 | 13 | 39 | 6 | 17 / 33 | %51.5 | %35.2 – %67.5 | %58.7 | %40.6 | 0.2636 |
| 2.5 Üst & KG Var | 5 | 13 | 65 | 9 | 27 / 56 | %48.2 | %35.7 – %61.0 | %56.9 | %40.6 | 0.2616 |
| 2.5 Üst & KG Var | 10 | 12 | 120 | 6 | 59 / 114 | %51.8 | %42.7 – %60.7 | %53.8 | %40.6 | 0.2589 |
| MS 1 & 2.5 Üst | 1 | 13 | 13 | 1 | 8 / 12 | %66.7 | %39.1 – %86.2 | %69.4 | %24.7 | 0.2297 |
| MS 1 & 2.5 Üst | 3 | 13 | 39 | 3 | 20 / 36 | %55.6 | %39.6 – %70.5 | %62.3 | %24.7 | 0.2423 |
| MS 1 & 2.5 Üst | 5 | 13 | 65 | 5 | 31 / 60 | %51.7 | %39.3 – %63.8 | %57.3 | %24.7 | 0.2336 |
| MS 1 & 2.5 Üst | 10 | 12 | 120 | 4 | 51 / 116 | %44.0 | %35.3 – %53.0 | %49.7 | %24.7 | 0.2185 |
| MS X & 2.5 Üst | 1 | 13 | 13 | 3 | 4 / 10 | %40.0 | %16.8 – %68.7 | %11.0 | %7.9 | 0.3260 |
| MS X & 2.5 Üst | 3 | 13 | 39 | 7 | 6 / 32 | %18.8 | %8.9 – %35.3 | %10.1 | %7.9 | 0.1593 |
| MS X & 2.5 Üst | 5 | 13 | 65 | 9 | 10 / 56 | %17.9 | %10.0 – %29.8 | %9.7 | %7.9 | 0.1516 |
| MS X & 2.5 Üst | 10 | 12 | 120 | 8 | 15 / 112 | %13.4 | %8.3 – %20.9 | %8.8 | %7.9 | 0.1162 |
| MS 2 & 2.5 Üst | 1 | 13 | 13 | 1 | 9 / 12 | %75.0 | %46.8 – %91.1 | %63.3 | %21.8 | 0.1631 |
| MS 2 & 2.5 Üst | 3 | 13 | 39 | 3 | 21 / 36 | %58.3 | %42.2 – %72.9 | %52.9 | %21.8 | 0.1890 |
| MS 2 & 2.5 Üst | 5 | 13 | 65 | 6 | 33 / 59 | %55.9 | %43.3 – %67.8 | %47.3 | %21.8 | 0.2104 |
| MS 2 & 2.5 Üst | 10 | 12 | 120 | 5 | 51 / 115 | %44.3 | %35.6 – %53.5 | %38.9 | %21.8 | 0.2064 |
| İY 1 | 1 | 13 | 13 | 1 | 9 / 12 | %75.0 | %46.8 – %91.1 | %69.3 | %37.7 | 0.1897 |
| İY 1 | 3 | 13 | 39 | 3 | 25 / 36 | %69.4 | %53.1 – %82.0 | %64.4 | %37.7 | 0.2243 |
| İY 1 | 5 | 13 | 65 | 5 | 39 / 60 | %65.0 | %52.4 – %75.8 | %60.7 | %37.7 | 0.2326 |
| İY 1 | 10 | 13 | 130 | 12 | 70 / 118 | %59.3 | %50.3 – %67.8 | %54.8 | %37.7 | 0.2336 |
| İY X | 1 | 13 | 13 | 2 | 5 / 11 | %45.5 | %21.3 – %72.0 | %49.2 | %33.8 | 0.2318 |
| İY X | 3 | 13 | 39 | 6 | 17 / 33 | %51.5 | %35.2 – %67.5 | %47.4 | %33.8 | 0.2376 |
| İY X | 5 | 13 | 65 | 14 | 24 / 51 | %47.1 | %34.1 – %60.5 | %46.5 | %33.8 | 0.2397 |
| İY X | 10 | 13 | 130 | 22 | 47 / 108 | %43.5 | %34.5 – %52.9 | %44.5 | %33.8 | 0.2355 |
| İY 2 | 1 | 13 | 13 | 1 | 11 / 12 | %91.7 | %64.6 – %98.5 | %65.7 | %28.5 | 0.1250 |
| İY 2 | 3 | 13 | 39 | 3 | 25 / 36 | %69.4 | %53.1 – %82.0 | %58.4 | %28.5 | 0.1964 |
| İY 2 | 5 | 13 | 65 | 9 | 33 / 56 | %58.9 | %45.9 – %70.8 | %53.7 | %28.5 | 0.2079 |
| İY 2 | 10 | 13 | 130 | 17 | 55 / 113 | %48.7 | %39.7 – %57.8 | %45.9 | %28.5 | 0.2186 |
| İY 1.5 Üst | 1 | 13 | 13 | 1 | 6 / 12 | %50.0 | %25.4 – %74.6 | %58.0 | %34.4 | 0.2628 |
| İY 1.5 Üst | 3 | 13 | 39 | 3 | 16 / 36 | %44.4 | %29.5 – %60.4 | %53.9 | %34.4 | 0.2437 |
| İY 1.5 Üst | 5 | 13 | 65 | 7 | 24 / 58 | %41.4 | %29.6 – %54.2 | %51.9 | %34.4 | 0.2492 |
| İY 1.5 Üst | 10 | 12 | 120 | 6 | 44 / 114 | %38.6 | %30.2 – %47.8 | %48.4 | %34.4 | 0.2391 |
| İY KG Var | 1 | 13 | 13 | 3 | 2 / 10 | %20.0 | %5.7 – %51.0 | %30.9 | %16.9 | 0.1749 |
| İY KG Var | 3 | 13 | 39 | 7 | 8 / 32 | %25.0 | %13.3 – %42.1 | %29.3 | %16.9 | 0.1915 |
| İY KG Var | 5 | 13 | 65 | 10 | 12 / 55 | %21.8 | %12.9 – %34.4 | %28.4 | %16.9 | 0.1729 |
| İY KG Var | 10 | 12 | 120 | 7 | 25 / 113 | %22.1 | %15.5 – %30.6 | %26.4 | %16.9 | 0.1724 |
| İki Yarıda KG Var | 1 | 13 | 13 | 3 | 1 / 10 | %10.0 | %1.8 – %40.4 | %13.0 | %5.3 | 0.0873 |
| İki Yarıda KG Var | 3 | 13 | 39 | 7 | 5 / 32 | %15.6 | %6.9 – %31.8 | %11.7 | %5.3 | 0.1375 |
| İki Yarıda KG Var | 5 | 13 | 65 | 10 | 6 / 55 | %10.9 | %5.1 – %21.8 | %11.0 | %5.3 | 0.0993 |
| İki Yarıda KG Var | 10 | 12 | 120 | 7 | 9 / 113 | %8.0 | %4.2 – %14.4 | %9.6 | %5.3 | 0.0749 |
| 5.5 Üst | 1 | 13 | 13 | 1 | 4 / 12 | %33.3 | %13.8 – %60.9 | %26.1 | %8.6 | 0.2455 |
| 5.5 Üst | 3 | 13 | 39 | 4 | 8 / 35 | %22.9 | %12.1 – %39.0 | %21.8 | %8.6 | 0.1695 |
| 5.5 Üst | 5 | 13 | 65 | 7 | 12 / 58 | %20.7 | %12.3 – %32.8 | %19.4 | %8.6 | 0.1590 |
| 5.5 Üst | 10 | 12 | 120 | 5 | 20 / 115 | %17.4 | %11.5 – %25.3 | %16.1 | %8.6 | 0.1424 |
| İY 1 & İY 1.5 Üst | 1 | 5 | 5 | 1 | 2 / 4 | %50.0 | %15.0 – %85.0 | %40.5 | %11.5 | 0.2277 |
| İY 1 & İY 1.5 Üst | 3 | 5 | 15 | 3 | 2 / 12 | %16.7 | %4.7 – %44.8 | %34.2 | %11.5 | 0.1432 |
| İY 1 & İY 1.5 Üst | 5 | 5 | 25 | 6 | 3 / 19 | %15.8 | %5.5 – %37.6 | %30.7 | %11.5 | 0.1342 |
| İY 1 & İY 1.5 Üst | 10 | 4 | 40 | 4 | 6 / 36 | %16.7 | %7.9 – %31.9 | %24.7 | %11.5 | 0.1343 |
| İY X & İY 1.5 Üst | 1 | 5 | 5 | 1 | 0 / 4 | %0.0 | %0.0 – %49.0 | %14.4 | %6.9 | 0.0207 |
| İY X & İY 1.5 Üst | 3 | 5 | 15 | 5 | 1 / 10 | %10.0 | %1.8 – %40.4 | %13.6 | %6.9 | 0.0946 |
| İY X & İY 1.5 Üst | 5 | 5 | 25 | 8 | 1 / 17 | %5.9 | %1.0 – %27.0 | %13.4 | %6.9 | 0.0629 |
| İY X & İY 1.5 Üst | 10 | 4 | 40 | 4 | 3 / 36 | %8.3 | %2.9 – %21.8 | %12.7 | %6.9 | 0.0793 |
| İY 2 & İY 1.5 Üst | 1 | 5 | 5 | 1 | 2 / 4 | %50.0 | %15.0 – %85.0 | %30.7 | %12.6 | 0.2887 |
| İY 2 & İY 1.5 Üst | 3 | 5 | 15 | 3 | 4 / 12 | %33.3 | %13.8 – %60.9 | %21.9 | %12.6 | 0.2119 |
| İY 2 & İY 1.5 Üst | 5 | 5 | 25 | 5 | 5 / 20 | %25.0 | %11.2 – %46.9 | %18.4 | %12.6 | 0.1675 |
| İY 2 & İY 1.5 Üst | 10 | 4 | 40 | 5 | 9 / 35 | %25.7 | %14.2 – %42.1 | %14.5 | %12.6 | 0.1877 |
| İY/MS 1/1 | 1 | 13 | 13 | 1 | 9 / 12 | %75.0 | %46.8 – %91.1 | %66.8 | %27.7 | 0.1941 |
| İY/MS 1/1 | 3 | 13 | 39 | 3 | 24 / 36 | %66.7 | %50.3 – %79.8 | %61.5 | %27.7 | 0.2371 |
| İY/MS 1/1 | 5 | 13 | 65 | 5 | 37 / 60 | %61.7 | %49.0 – %72.9 | %57.1 | %27.7 | 0.2420 |
| İY/MS 1/1 | 10 | 13 | 130 | 11 | 61 / 119 | %51.3 | %42.4 – %60.1 | %49.8 | %27.7 | 0.2332 |
| İY/MS 1/0 | 1 | 13 | 13 | 2 | 2 / 11 | %18.2 | %5.1 – %47.7 | %6.3 | %6.3 | 0.1627 |
| İY/MS 1/0 | 3 | 13 | 39 | 8 | 3 / 31 | %9.7 | %3.3 – %24.9 | %6.2 | %6.3 | 0.0885 |
| İY/MS 1/0 | 5 | 13 | 65 | 11 | 6 / 54 | %11.1 | %5.2 – %22.2 | %6.1 | %6.3 | 0.1015 |
| İY/MS 1/0 | 10 | 13 | 130 | 22 | 10 / 108 | %9.3 | %5.1 – %16.2 | %6.0 | %6.3 | 0.0852 |
| İY/MS 1/2 | 1 | 13 | 13 | 3 | 2 / 10 | %20.0 | %5.7 – %51.0 | %4.7 | %3.7 | 0.1827 |
| İY/MS 1/2 | 3 | 13 | 39 | 8 | 2 / 31 | %6.5 | %1.8 – %20.7 | %4.4 | %3.7 | 0.0602 |
| İY/MS 1/2 | 5 | 13 | 65 | 10 | 3 / 55 | %5.5 | %1.9 – %14.9 | %4.2 | %3.7 | 0.0513 |
| İY/MS 1/2 | 10 | 13 | 130 | 18 | 4 / 112 | %3.6 | %1.4 – %8.8 | %3.9 | %3.7 | 0.0341 |
| İY/MS 0/1 | 1 | 13 | 13 | 2 | 3 / 11 | %27.3 | %9.7 – %56.6 | %21.6 | %12.0 | 0.2041 |
| İY/MS 0/1 | 3 | 13 | 39 | 5 | 9 / 34 | %26.5 | %14.6 – %43.1 | %20.9 | %12.0 | 0.1982 |
| İY/MS 0/1 | 5 | 13 | 65 | 8 | 11 / 57 | %19.3 | %11.1 – %31.3 | %20.4 | %12.0 | 0.1543 |
| İY/MS 0/1 | 10 | 13 | 130 | 15 | 21 / 115 | %18.3 | %12.3 – %26.3 | %19.4 | %12.0 | 0.1478 |
| İY/MS 0/0 | 1 | 13 | 13 | 2 | 2 / 11 | %18.2 | %5.1 – %47.7 | %22.3 | %12.4 | 0.1425 |
| İY/MS 0/0 | 3 | 13 | 39 | 5 | 8 / 34 | %23.5 | %12.4 – %40.0 | %20.6 | %12.4 | 0.1776 |
| İY/MS 0/0 | 5 | 13 | 65 | 12 | 12 / 53 | %22.6 | %13.5 – %35.5 | %19.7 | %12.4 | 0.1738 |
| İY/MS 0/0 | 10 | 13 | 130 | 22 | 19 / 108 | %17.6 | %11.6 – %25.8 | %18.1 | %12.4 | 0.1407 |
| İY/MS 0/2 | 1 | 13 | 13 | 1 | 2 / 12 | %16.7 | %4.7 – %44.8 | %22.0 | %9.4 | 0.1440 |
| İY/MS 0/2 | 3 | 13 | 39 | 4 | 9 / 35 | %25.7 | %14.2 – %42.1 | %20.8 | %9.4 | 0.1980 |
| İY/MS 0/2 | 5 | 13 | 65 | 9 | 12 / 56 | %21.4 | %12.7 – %33.8 | %19.9 | %9.4 | 0.1697 |
| İY/MS 0/2 | 10 | 13 | 130 | 20 | 18 / 110 | %16.4 | %10.6 – %24.4 | %18.2 | %9.4 | 0.1347 |
| İY/MS 2/1 | 1 | 13 | 13 | 1 | 0 / 12 | %0.0 | %0.0 – %24.3 | %4.6 | %3.0 | 0.0022 |
| İY/MS 2/1 | 3 | 13 | 39 | 3 | 1 / 36 | %2.8 | %0.5 – %14.2 | %4.5 | %3.0 | 0.0276 |
| İY/MS 2/1 | 5 | 13 | 65 | 7 | 3 / 58 | %5.2 | %1.8 – %14.1 | %4.4 | %3.0 | 0.0494 |
| İY/MS 2/1 | 10 | 13 | 130 | 16 | 4 / 114 | %3.5 | %1.4 – %8.7 | %4.1 | %3.0 | 0.0340 |
| İY/MS 2/0 | 1 | 13 | 13 | 2 | 1 / 11 | %9.1 | %1.6 – %37.7 | %6.1 | %6.1 | 0.0832 |
| İY/MS 2/0 | 3 | 13 | 39 | 7 | 3 / 32 | %9.4 | %3.2 – %24.2 | %6.0 | %6.1 | 0.0858 |
| İY/MS 2/0 | 5 | 13 | 65 | 11 | 6 / 54 | %11.1 | %5.2 – %22.2 | %5.9 | %6.1 | 0.1011 |
| İY/MS 2/0 | 10 | 13 | 130 | 22 | 8 / 108 | %7.4 | %3.8 – %13.9 | %5.8 | %6.1 | 0.0687 |
| İY/MS 2/2 | 1 | 13 | 13 | 1 | 10 / 12 | %83.3 | %55.2 – %95.3 | %62.8 | %19.4 | 0.1483 |
| İY/MS 2/2 | 3 | 13 | 39 | 3 | 22 / 36 | %61.1 | %44.9 – %75.2 | %54.6 | %19.4 | 0.2086 |
| İY/MS 2/2 | 5 | 13 | 65 | 9 | 28 / 56 | %50.0 | %37.3 – %62.7 | %49.1 | %19.4 | 0.2032 |
| İY/MS 2/2 | 10 | 13 | 130 | 18 | 44 / 112 | %39.3 | %30.7 – %48.5 | %40.2 | %19.4 | 0.2020 |

### 2026-12-24 • 18.00 listesinin ayrıntıları

Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.

<details><summary>MS 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %92.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %89.0 | Eksik |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %73.1 | Eksik |
| 4 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %46.1 | Eksik |
| 5 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %44.7 | Eksik |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %42.3 | Eksik |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %32.2 | Eksik |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %32.1 | Eksik |
| 9 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %30.8 | Eksik |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %30.5 | Eksik |

</details>

<details><summary>MS X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %33.1 | Eksik |
| 2 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %30.9 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %30.1 | Eksik |
| 6 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %27.3 | Eksik |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %27.2 | Eksik |
| 8 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %26.4 | Eksik |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %25.3 | Eksik |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %24.9 | Eksik |

</details>

<details><summary>MS 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %93.4 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %62.4 | Eksik |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %56.9 | Eksik |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %55.9 | Eksik |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %55.9 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %55.2 | Eksik |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %52.2 | Eksik |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %51.8 | Eksik |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %50.8 | Eksik |
| 10 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %40.6 | Eksik |

</details>

<details><summary>2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %64.5 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %58.5 | Eksik |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %53.7 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %47.1 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %41.1 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %36.2 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %35.5 | Eksik |

</details>

<details><summary>KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %65.3 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %59.2 | Eksik |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %51.4 | Eksik |
| 4 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %50.2 | Eksik |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %49.8 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %46.5 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %45.8 | Eksik |

</details>

<details><summary>2.5 Üst &amp; KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %55.1 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %48.3 | Eksik |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %40.7 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %37.0 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %34.9 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %30.8 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %30.2 | Eksik |

</details>

<details><summary>MS 1 &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %32.3 | Eksik |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %15.3 | Eksik |
| 3 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %15.2 | Eksik |
| 4 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %13.8 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %13.7 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %9.4 | Eksik |
| 7 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %8.6 | Eksik |

</details>

<details><summary>MS X &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %10.3 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.0 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.2 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.7 | Eksik |
| 5 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %5.6 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.2 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.0 | Eksik |

</details>

<details><summary>MS 2 &amp; 2.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %39.5 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %35.3 | Eksik |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.9 | Eksik |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %21.9 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %19.5 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %17.2 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %16.7 | Eksik |

</details>

<details><summary>İY 1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %77.6 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %71.8 | Eksik |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %54.0 | Eksik |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %36.4 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %34.1 | Eksik |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %32.1 | Eksik |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %27.5 | Eksik |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %27.4 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %25.4 | Eksik |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %24.7 | Eksik |

</details>

<details><summary>İY X • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %48.6 | Eksik |
| 2 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %48.4 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %46.2 | Eksik |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %45.8 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %45.6 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %42.7 | Eksik |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %41.2 | Eksik |
| 8 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %41.1 | Eksik |
| 9 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %41.1 | Eksik |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %40.8 | Eksik |

</details>

<details><summary>İY 2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %77.3 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %44.2 | Eksik |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %40.5 | Eksik |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %40.4 | Eksik |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %39.8 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %39.1 | Eksik |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.9 | Eksik |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %37.6 | Eksik |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %37.0 | Eksik |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %31.4 | Eksik |

</details>

<details><summary>İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %43.5 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %38.8 | Eksik |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %35.4 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %31.1 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %27.5 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %24.5 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %24.0 | Eksik |

</details>

<details><summary>İY KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %26.9 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %22.9 | Eksik |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %18.8 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %17.3 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %16.8 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %14.9 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %14.6 | Eksik |

</details>

<details><summary>İki Yarıda KG Var • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %10.0 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %7.2 | Eksik |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %4.8 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.1 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %3.9 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %3.1 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %2.9 | Eksik |

</details>

<details><summary>5.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %11.4 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.1 | Eksik |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %6.1 | Eksik |
| 4 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %4.2 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %2.9 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %2.1 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %2.0 | Eksik |

</details>

<details><summary>İY 1 &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %17.3 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %8.3 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %7.5 | Eksik |
| 4 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %6.6 | Eksik |
| 5 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %6.6 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %5.0 | Eksik |
| 7 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %4.8 | Eksik |

</details>

<details><summary>İY X &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %14.3 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %12.8 | Eksik |
| 3 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %10.9 | Eksik |
| 4 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %10.7 | Eksik |
| 5 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %10.6 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %9.9 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %9.7 | Eksik |

</details>

<details><summary>İY 2 &amp; İY 1.5 Üst • 7 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %19.7 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %17.7 | Eksik |
| 3 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %15.5 | Eksik |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %11.9 | Eksik |
| 5 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %9.2 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %8.0 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %7.7 | Eksik |

</details>

<details><summary>İY/MS 1/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %75.8 | Eksik |
| 2 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %69.3 | Eksik |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %49.3 | Eksik |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %27.3 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %26.9 | Eksik |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %24.5 | Eksik |
| 7 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %18.4 | Eksik |
| 8 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %18.3 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %16.9 | Eksik |
| 10 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %16.9 | Eksik |

</details>

<details><summary>İY/MS 1/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %6.1 | Eksik |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %6.1 | Eksik |
| 3 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %6.0 | Eksik |
| 4 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %6.0 | Eksik |
| 5 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.9 | Eksik |
| 6 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %5.9 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.7 | Eksik |
| 8 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %5.6 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %5.5 | Eksik |
| 10 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %5.4 | Eksik |

</details>

<details><summary>İY/MS 1/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %4.2 | Eksik |
| 2 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %3.8 | Eksik |
| 3 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %3.7 | Eksik |
| 4 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %3.6 | Eksik |
| 5 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %3.5 | Eksik |
| 6 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %3.5 | Eksik |
| 7 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %3.4 | Eksik |
| 8 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %3.4 | Eksik |
| 9 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %3.2 | Eksik |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %3.0 | Eksik |

</details>

<details><summary>İY/MS 0/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %20.0 | Eksik |
| 2 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %16.6 | Eksik |
| 3 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %15.6 | Eksik |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %15.4 | Eksik |
| 5 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %13.7 | Eksik |
| 6 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %13.1 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %12.2 | Eksik |
| 8 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %11.9 | Eksik |
| 9 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %11.6 | Eksik |
| 10 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %11.3 | Eksik |

</details>

<details><summary>İY/MS 0/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %21.7 | Eksik |
| 2 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %21.6 | Eksik |
| 3 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %20.0 | Eksik |
| 4 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %19.5 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %19.1 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %16.2 | Eksik |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %15.5 | Eksik |
| 8 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %15.4 | Eksik |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %14.7 | Eksik |
| 10 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %14.4 | Eksik |

</details>

<details><summary>İY/MS 0/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %20.2 | Eksik |
| 2 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %19.3 | Eksik |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %19.2 | Eksik |
| 4 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %19.0 | Eksik |
| 5 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %18.4 | Eksik |
| 6 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %17.7 | Eksik |
| 7 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %17.6 | Eksik |
| 8 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %16.9 | Eksik |
| 9 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %14.8 | Eksik |
| 10 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %14.8 | Eksik |

</details>

<details><summary>İY/MS 2/1 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241600-trabzonspor-sebat-genclik-spor | 24.12 11.35 | 19.00 | %4.2 | Eksik |
| 2 | 202612241730-besiktas-eskisehirspor | 24.12 11.35 | 20.30 | %3.9 | Eksik |
| 3 | 202612241645-al-kuwait-al-fahaheel-fc | 24.12 11.35 | 19.45 | %3.8 | Eksik |
| 4 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %3.7 | Eksik |
| 5 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %2.5 | Eksik |
| 6 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %2.5 | Eksik |
| 7 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %2.4 | Eksik |
| 8 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %2.4 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %2.1 | Eksik |
| 10 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %1.9 | Eksik |

</details>

<details><summary>İY/MS 2/0 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612242000-molynes-united-fc-chapelton-maroons-fc | 24.12 15.50 | 23.00 | %5.9 | Eksik |
| 2 | 202612241800-petrojet-modern-sport-fc | 24.12 11.35 | 21.00 | %5.8 | Eksik |
| 3 | 202612241700-hapoel-acre-maccabi-ahi-nazareth | 24.12 14.50 | 20.00 | %5.8 | Eksik |
| 4 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %5.8 | Eksik |
| 5 | 202612241730-ks-teuta-durres-ks-egnatia-rrogozhine | 24.12 16.50 | 20.30 | %5.6 | Eksik |
| 6 | 202612241800-raja-casablanca-wydad-casablanca | 24.12 11.35 | 21.00 | %5.6 | Eksik |
| 7 | 202612241800-raja-club-athletic-wydad-athletic-club | 24.12 11.35 | 21.00 | %5.5 | Eksik |
| 8 | 202612241730-dinamo-tirana-kf-tirana | 24.12 13.50 | 20.30 | %5.4 | Eksik |
| 9 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %5.3 | Eksik |
| 10 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %5.2 | Eksik |

</details>

<details><summary>İY/MS 2/2 • 20 aday</summary>

| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |
|---:|---|---:|---:|---:|---|
| 1 | 202612241630-qalali-budaiya | 24.12 11.35 | 19.30 | %75.7 | Eksik |
| 2 | 202612242000-racing-united-fc-mount-pleasant-fa | 24.12 15.50 | 23.00 | %38.5 | Eksik |
| 3 | 202612241700-hapoel-azur-fc-maccabi-kiryat-gat-dudu | 24.12 14.50 | 20.00 | %34.2 | Eksik |
| 4 | 202612241700-ironi-nesher-maccabi-bnei-raina | 24.12 15.50 | 20.00 | %33.8 | Eksik |
| 5 | 202612241600-buri-bahrain-sc | 24.12 15.50 | 19.00 | %33.4 | Eksik |
| 6 | 202612241800-ceramica-cleopatra-al-ahly | 24.12 11.35 | 21.00 | %32.8 | Eksik |
| 7 | 202612241535-sharjah-fc-al-ain-fc | 24.12 06.44 | 18.35 | %31.5 | Eksik |
| 8 | 202612241700-maccabi-yavne-maccabi-herzliya | 24.12 12.35 | 20.00 | %30.6 | Eksik |
| 9 | 202612242000-dunbeholden-fc-arnett-gardens | 24.12 15.50 | 23.00 | %29.9 | Eksik |
| 10 | 202612242000-tru-juice-fc-montego-bay-united | 24.12 15.50 | 23.00 | %23.2 | Eksik |

</details>

## Gol uzmanı · gölge karşılaştırması

İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.

| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |
|---|---|---:|---:|---|---|
| 12 | 2.5 Üst | 1 | 2 | 1/2 · 1/2 | 0.3142 · 0.3146 |
| 12 | 2.5 Üst | 3 | 6 | 2/6 · 2/6 | 0.2960 · 0.2992 |
| 12 | 2.5 Üst & KG Var | 1 | 2 | 0/2 · 0/2 | 0.2351 · 0.2405 |
| 12 | 2.5 Üst & KG Var | 3 | 6 | 2/6 · 2/6 | 0.2421 · 0.2440 |
| 12 | KG Var | 1 | 2 | 0/2 · 0/2 | 0.3464 · 0.3591 |
| 12 | KG Var | 3 | 6 | 2/6 · 2/6 | 0.2899 · 0.2933 |
| 18 | 2.5 Üst | 1 | 3 | 1/3 · 1/3 | 0.3208 · 0.3238 |
| 18 | 2.5 Üst | 3 | 6 | 2/6 · 2/6 | 0.2960 · 0.2992 |
| 18 | 2.5 Üst & KG Var | 1 | 3 | 0/3 · 0/3 | 0.2361 · 0.2419 |
| 18 | 2.5 Üst & KG Var | 3 | 6 | 2/6 · 2/6 | 0.2421 · 0.2440 |
| 18 | KG Var | 1 | 3 | 1/3 · 1/3 | 0.2823 · 0.2886 |
| 18 | KG Var | 3 | 6 | 2/6 · 2/6 | 0.2899 · 0.2933 |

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
| 12 | İlk 3 | 2/2 | 6 | 0 | 2 / 2 | 0 / 0 |
| 18 | İlk 3 | 2/2 | 6 | 0 | 2 / 2 | 0 / 0 |
