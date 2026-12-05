# QuantFoot — futbol tahmin ve kupon sistemi (futbol-dehası)

Nesine bülteninin her seçimini **keskin global referans fiyata** (canlı anlıkta Smarkets, Matchbook ve Betfair borsası;
ayrıntı ve Pinnacle'ın 2026/27'de neden olmadığı: [docs/nesine.md](docs/nesine.md)) göre fiyatlar, olasılığı arşivle
kalibre eder ve Ramazan'ın kurallarına uyan **banko kuponu** kurar. Kurallara uyan kupon yoksa sonuç dürüstçe
"kupon yok"tur; kural gevşetilmez. Kullanıcı onayı olmadan bahis oynanmaz.

Bağlayıcı kurallar tek yerdedir: **[KURALLAR.md](KURALLAR.md)** (P ≥ 0,70 · oran ≥ 1,20 · maç başına tek bacak ·
2–5 bacak · bütün bahis aileleri değerlendirilir). Yapay zekâ çalışma sözleşmesi: [AGENTS.md](AGENTS.md) ve [docs/ORTAK_SISTEM.md](docs/ORTAK_SISTEM.md).
Beş yapay zekâ (`claudetahmin`, `geminitahmin`, `antigravitytahmin`, `chatgbttahmin`, `grokbottahmin`) aynı koddan
çalışır ve yalnız kendi `tahminler/<klasör>/` dizinine yazar (`QUANTFOOT_AI` zorunlu).

## Kurulum

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .\.venv\Scripts\Activate.ps1
pip install -e . pytest
pytest -q                                              # tamamı yeşil olmalı
```

API anahtarları (API-Football, Telegram) yalnızca git'e girmeyen `.env` dosyasındadır. API-Football günde en çok 60 istek.

**5 Aralık 2026:** FotMob tüm çalışma yollarında kapalıdır; canlı istek, önbellek ve yeni kanıtlarda kullanılmaz.

## Günlük akış (yalnız kullanıcı isteyince)

Adım adım, araçtan bağımsız rehber: [KUPON_REHBERI.md](KUPON_REHBERI.md). Tek komut (hattı çalıştırır, kural ihlalinde çıkış 1):

```bash
export QUANTFOOT_AI=<klasörün>
python scripts/gunluk_kupon.py --tarih YYYY-AA-GG     # bülten → … → dogrula + sert kilit (--kuru: yalnız komutları göster)
python scripts/gunluk_tahmin.py --tarih YYYY-AA-GG     # aynı hat, sarmalayıcısız
python scripts/mac_web_arastirma.py --tarih YYYY-AA-GG --not-oku --bos   # boş kabuklar; --not-yaz ile doldur (boş not araştırılmış sayılmaz)
python scripts/ai_cikti_dogrula.py --ai $QUANTFOOT_AI --tarih YYYY-AA-GG   # hattın son adımı da bunu çalıştırır; çıkış 1 ise önerme
python scripts/gun_degerlendirme.py --tarih YYYY-AA-GG # ertesi gün ortak nesnel karne → degerlendirme/
python scripts/kasa_koruma.py --tarih YYYY-AA-GG --kasa <TL>   # 3 maçlık düşük marjlı plan
python scripts/oz_gelistirme.py                        # kendi klasörünün çok-günlük öz-denetimi
```

Tek tek adımlar: `scripts/nesine_global.py --date D` (fiyatlama), `scripts/gunluk_analiz.py --tarih D`,
`scripts/kupon_kur.py --hedef 2.5 --tarih D --mod banko`. Ayrıntı: [docs/nesine.md](docs/nesine.md).

## Katmanlar

| Katman | Ne yapar | Durum |
|---|---|---|
| Banko kupon | `nesine_kupon.py` + `coupon_rules` + `market_diagnosis` kalkanları + 20.000'lik bağımsız simülasyon | günlük hatta, zorunlu |
| Toplam korner Alt/Üst | **banko ailesi** (P ≥ 0,70, oran ≥ 1,20; KURALLAR.md 6b): ileri-yürüyen kalibrasyon `python scripts/korner_olcum.py`; `QF_KORNER_BANKO=0` kapatır | günlük akışta (Nesine korner oranı varsa) |
| Yüksek oranlı pazarlar | kesin skor, İY skoru, İY/MS, 2Y KG için **yalnız analiz**: `python scripts/yuksek_oran_pazarlar.py backtest` / `tahmin --lig E0 --ev A --dep B --oran 1 X 2`. Banko kupona **girmez** | isteğe bağlı |
| Web araştırma | günlük hatta başlamamış her maç için form, ev/deplasman geçmişi, kadro ve eksik verisi aranır. Kaynaksız alanlar bilinmiyor olarak gösterilir. [Yöntem](docs/WEB_ARASTIRMA.md) | açık (`QF_WEB_RESEARCH=0` kapatır) |
| GFI, form | GFI öncülleri, son-120-gün formu; ölçümde anlamlı olasılık iyileşmesi yok | **varsayılan kapalı** (`settings.py`) |
| Sakat/kadro kontrolü | API-Football sakatlık (günde 1 istek) + yakındaki adaylarda ilk 11; kota ≤60/gün. `kadro_karar` veto/uyarı notu yazar, P değişmez | **varsayılan açık** (`QF_FREE_ABSENCES=0` / `QF_WEB_AF=0` kapatır) |
| Arşiv genişletme | `data/arsiv/` ~646 bin ek maç (1888–2026), yarışma/takım katalogları, oyuncu özetleri; lisans ve kapsam: [data/arsiv/BENIOKU.md](data/arsiv/BENIOKU.md) | veri |

## Veri

`data/matches.csv` (kulüp maçları, Elo/form özellikli, 2000–bugün), `data/international_results.csv` (milli maçlar),
`data/global_odds/latest/` (keskin fiyatlar; GitHub iş akışı `global-odds.yml` her gün 05:00, 08:00, 13:00, 17:00 TSİ'de ve istek üzerine yenilenir),
`data/calibration/` (kalibrasyon dosyaları), `data/arsiv/` (ek arşiv), `data/gfi/`, `data/form/`.
Arşiv `python scripts/arsiv_guncelle.py` ile güncellenir (yalnız yeni maçlar eklenir; `--espn-gun 14` son günlerin ESPN skorunu tazeler, `--dry-run` yazmaz). HK/IDN/KOR/TPE/J2 modele eklenmedi; toplanırsa yalnız son 2 sezon (`scripts/arsiv_eksik_ligler.py`, gerekçe: [data/arsiv/BENIOKU.md](data/arsiv/BENIOKU.md)). Model adayları: [docs/MODEL_ADAYLARI.md](docs/MODEL_ADAYLARI.md). **Veri ve tahmin arşivleri silinmez.**

## Depo düzeni

`src/quantfoot/` çekirdek (veri, pazarlar, modeller, kupon, değerlendirme) · `scripts/` komut satırı araçları ·
`tests/` · `docs/` belgeler (`ORTAK_SISTEM.md`, `nesine.md`, `markets.md`, `WEB_ARASTIRMA.md`, `REHBER.md` eski ayrıntılı rehber,
`research/` araştırma notları) · `tahminler/` her yapay zekânın kayıtları · `degerlendirme/` ortak karne ·
`reports/` rapor ve kayıtlar · `terminal/` + `server.js` yerel web paneli (`python scripts/terminal.py`) ·
`arsiv_kod/` emekli tek seferlik betikler.

## Test ve CI

Yeni model/katman yalnız `python scripts/kabul_kapisi.py` kapısından geçerse üretime alınır (holdout log-loss %95 GA < 0). Ölçülmeyen aday açılmaz.

`pytest -q` yerelde ve GitHub'da (`ci-tests`: tam test paketi + salt-okunur yapay zekâ geçmişi denetimi) çalışır.
Kural testleri (`tests/test_ramazan_kurallari.py`, `tests/test_ai_cikti_dogrula.py`) KURALLAR.md'ye kilitlidir;
bunları gevşeten değişiklik birleştirilmez. Değişiklik için dal + PR açın, CI yeşilken birleştirin; force-push yok.

Eski ayrıntılı komut kataloğu ve çalışma notları: [docs/REHBER.md](docs/REHBER.md).

Kupon araması ve dokuz yönlü özel pazar taraması:
[Seçim ve doğrulama rehberi](docs/SECIM_DOGRULAMA.md).
