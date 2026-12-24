# 18 Aralık 2026 maç araştırması

18 Aralık Nesine bültenindeki 128 maçtan **127 erkek futbolu maçı**, tek tek. Bu sabit bir araştırma kaydıdır; maç sonrası güncellenmez.

| Dosya | İçerik |
|---|---|
| [maclar.md](maclar.md) | 127 maç tek tek: olasılık, Nesine ve global oran, sıra, form, eksikler, önem, kafa kafaya, notlar, bulunamayanlar. |
| [arastirma.json](arastirma.json) | İncelenen 127 maçın bilgileri makinenin okuyacağı biçimde, Nesine koduyla. Kurala uyan seçimler `global_kurala_uyan` altında. |
| [kapsam.json](kapsam.json) | Neyin kaç maçta bulunamadığının sayımı. |
| [ilk_yari_ve_listeler.md](ilk_yari_ve_listeler.md) | 14:05 TSİ'de başlamamış maçlar için ilk yarı en az 2 gol, en çok gol ve beraberlik listeleri; sayıları [ilk_yari.json](ilk_yari.json) içinde. |

Verilerin alındığı saatler (TSİ): Nesine oranları 08:48. Global fiyatlar Avrupa maçlarında 04:47, Asya ve Avustralya maçlarında 08:01–08:31. Web araştırması 09:00–09:50.

## Kurala uyan 13 seçim

Kural: olasılık en az %55, global en iyi oran adil oranın üstünde ve en az 1,30 ([PR #349](https://github.com/ramazanardic/futbol-dehasi/pull/349)). Global fiyattan farkları en çok %2,6; borsa komisyonu bu farkı siliyor. Nesine'de 13'ü de zararda (100 TL'de 78–86 TL geri).

| Saat | Maç | Seçim | Olasılık | Nesine | Global en iyi | Adil |
|---|---|---|---|---|---|---|
| 11:30 | PSS Sleman – Persijap Jepara | MS 1 | %58 | 1.41 | 1.73 | 1.72 |
| 11:40 | Sydney – Perth Glory | MS 1 | %58 | 1.47 | 1.73 | 1.72 |
| 15:00 | Bali Utd – Psim Yogyakarta | MS 1 | %66 | 1.23 | 1.50 | 1.50 |
| 15:15 | Viettel – Hoang Anh | MS 1 | %61 | 1.39 | 1.66 | 1.65 |
| 20:00 | Reims – Rouen | MS 1 | %59 | 1.43 | 1.73 | 1.70 |
| 20:00 | Kasımpaşa – Fenerbahçe | MS 2 | %66 | 1.29 | 1.52 | 1.52 |
| 21:00 | Viktoria Köln – Mannheim | MS 1 | %62 | 1.36 | 1.62 | 1.62 |
| 22:00 | Waalwijk – Jong Ajax | MS 1 | %64 | 1.31 | 1.58 | 1.57 |
| 22:00 | Graafschap – Heracles | MS 2 | %56 | 1.47 | 1.79 | 1.78 |
| 22:30 | Bayern Münih – Werder Bremen | MS 1 | %73 | 1.17 | 1.39 | 1.38 |
| 22:45 | Bayonne – Angers | MS 2 | %58 | 1.36 | 1.78 | 1.74 |
| 22:45 | Lecce – Inter | MS 2 | %75 | 1.13 | 1.33 | 1.33 |
| 23:15 | Académica – AVS | MS 1 | %56 | 1.55 | 1.83 | 1.80 |

## Bulunamayanlar

Ücretsiz kaynaklarda 127 incelenen maçın 119'unda kesin kadro, 103'ünde sakat/cezalı listesi, 115'inde oran hareketi, 62'sinde sayfa oranı, 28'inde kafa kafaya yok. 66 maçta motor olasılığı yok (lig ya da takım arşivde değil, global fiyat yok). Nesine oranı olmayan 6 maç: Johor Darul Takzim – Sabah, Hay Al Amir Hassan – Ramtha, Al Qadsia – Al Sahel, Stade Bordelais – Lorient, Oberlauterbach – Strasbourg, Penybont – Holywell. Hangi maçta neyin eksik olduğu [maclar.md](maclar.md) içinde her maçın altında.

## Çelişkiler

- Al Hilal – Mukura: iki kaynağa göre büyük ihtimalle ertelendi.
- Istra – Osijek: kaynaklar 18 ve 19 Aralık diye ikiye ayrılıyor.
- Kheybar – Malavan: bir sayfa 14:30, Nesine 15:00.
- Antwerp – Leuven: kulüp sitesi 21:45, Nesine 22:45.
- Arsenal U21 – Man City U21: Man City'nin resmi sitesine göre bugün 22:00'de.
- NEC – Gaddafi: erkek maçı olduğu doğrulanamadı; [tek kural](../../../AGENTS.md) gereği incelenmemeliydi. 24 Aralık düzeltmesi: maç Uganda erkek ligi fikstürüyle eşleşti ve araştırma, maç listesi ve sıralama dosyalarında duruyor.

Kaynak notları kısa olgusal özetlerdir; ham bülten ya da üçüncü taraf sayfa dökümü yayımlanmadı. Bu dosyalar arşiv CSV'lerini, motor kurallarını ve eğitim verisini değiştirmez.
