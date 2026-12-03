# Futbol Dehası: onarım dalı

Bu dal, v1–v22 onarımlarının kod, test ve araştırma dosyalarını kilitli bir inceleme sürümü olarak taşır. GitHub ana dalı değişmemiştir. Temel Git kaydı: `c6bbb31907835a5dc20d8c90f2b10e11987634c7`. Tam onarım zincirinin son kaydı: `ad710bb82bce4b0e6da55f96bd650febb94b256a`.

Doğrudan Git gönderimi için çalışma ortamında yetkili Git oturumu bulunmadığı için bu inceleme dalı GitHub bağlantısı ile oluşturulmuştur. Büyük `data/matches.csv` dosyası bu dalın çalışma ağacında önceki sürümünde bırakılmıştır; düzeltilmiş arşiv ve orijinal 22 commit, aşağıdaki doğrulanmış Git paketinde yer alır.

Tam paket: [Futbol-Dehasi-v22-Tam.gitbundle](../repairs/Futbol-Dehasi-v22-Tam.gitbundle). Depoda temel kayıt bulunduğunda ayrı bir yerel dala almak için:

```sh
git bundle verify repairs/Futbol-Dehasi-v22-Tam.gitbundle
git fetch ./repairs/Futbol-Dehasi-v22-Tam.gitbundle refs/heads/dot/birlesik-denetim-onarim-2026-12-03:refs/heads/dot/futbol-dehasi-tam-v22
```

`git fetch` mevcut çalışma ağacını değiştirmez. Üretime birleştirmeden önce güncel ana dalla ve canlı veriyle ayrıca doğrulayın. 2.635 test, tam yerel arşivli çalışma ağacında geçmiştir.
