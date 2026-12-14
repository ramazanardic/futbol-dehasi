# Derin veri kaynakları — 14 Aralık 2026

Durum: kaynak ve şema araştırması; üretim entegrasyonu yok. AGENTS.md kapsam kuralı geçerli:
yalnız doğrulanmış erkek futbolu, ücretsiz/izinli kaynaklar, erişim engelini aşma yok.

| Kaynak | Lisans / sınır | Karar |
| --- | --- | --- |
| [11footy](https://github.com/fm-devlab/11footy-dataset) | CC BY-NC 4.0, kaynak adı 11footy | Yerel ticari olmayan araştırma; ham veri repoya eklenmez |
| [Availability Data](https://github.com/withqwerty/availability-data) | Transfermarkt kökenli; araştırma amaçlı açıklama, yeniden dağıtım hakkı belirsiz | Lisans ve veri zamanı doğrulanana dek entegrasyon yok |
| [Wyscout / Pappalardo](https://figshare.com/collections/Soccer_match_event_dataset/4415000) | CC BY 4.0; atıf gerekli | Tarihsel olay araştırması; kapsam ve veri kalitesi ayrı denetlenecek |
| [Fjelstul English Football](https://github.com/jfjelstul/englishfootball) | CC BY-SA 4.0; atıf ve paylaşım koşulları | Ayrı tarihsel arşiv adayı; mevcut 655 bin+ maçla eşleştirilmeli |
| [Global Sports Archive](https://en.globalsportsarchive.com/) | Otomatik toplama / yeniden kullanım izni doğrulanmadı | Otomatik çekim kapalı |
| [TFF](https://www.tff.org/Default.aspx?pageID=328) | Resmi kaynak; otomatik kullanım hakları ayrıca kontrol edilmeli | Açık sayfalar üzerinden araştırma |

## İlk teknik adım

11footy kaynak deposunun VDF 1 schema.sql dosyası incelendi. Kullanıcı tarafından
izinli olarak yerelde indirilmiş, açılmış SQLite dosyası üzerinde:
```bash
python scripts/deep_data_audit.py /path/to/league.db --verified-men-code <verified-code>
```
Kod, her lig için iki takıma ait gözlenen geçerli xG, devre skoru, bildirilen
11 başlangıç oyuncusu ve şut istatistiği kapsamını sayar. Lig kodları kaynak
dokümanlarından erkek futbolu olarak bağımsız doğrulanmalı; hiçbir varsayılan
kod yoktur. Çıktı ham maç/oyuncu kayıtları içermez. Eksik, sıfır ve doğrulanmış
değerler birbirine karıştırılmaz. Katmanlar toplanmaz. Kapsam tamlığı, doğruluk
ve kaynaklar arası eşleşme henüz ölçülmemiştir.

İndirmeden önce lisansı, yayın sürümünü ve SHA256SUMS imzasını kontrol et.
Split dosyalar ile all dosyasını birlikte sayma. Gerçek dosya üzerinde
denetim ve örnek eşleştirme yapılmadan üretim kullanımına izin verme.
Maçtan sonra toplanan kadro, istatistik, düzeltme ve sakatlık kayıtlarını
maç önü bilgisi gibi kullanma. Yayın zamanı kanıtı olmayan özellikleri dışarıda bırak.

## Sonraki geçitler

1. İzinli örnek dosyaları yerel alanda doğrula; kapsamı lig/sezon bazında raporla.
2. Takım/yarışma kimlikleri, UTC zaman, 90 dakika skoru ve kaynak satırı eşleştirmesi;
   tekil ve çelişkili eşleşmeleri karantinaya al, arşive otomatik yazma.
3. Aynı maç ve aynı tahmin kesiminde mevcut modele karşı kronolojik ablation:
   log-loss, Brier, RPS, kalibrasyon, devre ve uç gol olayları için örneklem.
4. İleriye dönük shadow değerlendirme; mevcut modelleri ve kayıtları değiştirme.
5. Ölçülen katkı ve lisans uygunluğu kanıtlanırsa ayrı PR ile entegrasyon.

Bu PR veri indirme, canlı veri tamamlama, tahmin, oran veya motor değişikliği yapmaz.
