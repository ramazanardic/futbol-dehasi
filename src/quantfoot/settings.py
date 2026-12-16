"""Shared operational settings for QuantFoot daily / Nesine flows."""

from __future__ import annotations

import datetime as dt

# Europe/Istanbul has been permanently UTC+3 since 2016 (no DST).
TSI = dt.timezone(dt.timedelta(hours=3))

# Global reference age. Analysis may still *price* older snapshots (clearly marked).
# Anything betting-related (value picks, stake sizing) must not use prices older than this.
MAX_PRICE_AGE_H = 3.0

# GLOBAL FOOTBALL INTELLIGENCE türetilmiş öncülleri (data/gfi/, scripts/gfi_turet.py). 18–28 Kas denetim seçimlerinde
# zaman sızıntısız ölçüm (reports/research/gfi_etki_2026-11-28.md) iyileşme göstermedikçe KAPALI. Ortam değişkeni
# QF_GFI_PRIORS=1 ile açılır.
GFI_PRIORS_ENABLED = False

# Maç başına web-araştırma adımı (data/web_research.py): ESPN/Open Matchday/FPL/Wikipedia'dan form, puan durumu, xG,
# sakat/cezalı, ilk 11, hoca değişikliği. Olasılığa dokunmaz. QF_WEB_RESEARCH=0 ile kapanır.
WEB_RESEARCH_ENABLED = True
# API-Football /injuries?date= günde 1 istek + aday maç /fixtures/lineups (kota: api_budget, ≤60/gün).
# Varsayılan AÇIK; QF_WEB_AF=0 ile kapanır. Testler ağı ve günlük kotayı kullanmaz.
WEB_RESEARCH_AF = True

# Ücretsiz kaynaklardan (FPL / API-Football / ESPN ilk 11) sakat-kadro verisinin rapora notu. P/oran/eşik değişmez.
# QF_FREE_ABSENCES=0 ile kapanır. 18–28 Kas ölçümü olasılığa katınca kazanç göstermedi; bu yüzden yalnız not.
FREE_ABSENCES_ENABLED = True

# Veri başlangıcı (sistem şartnamesi Faz 2): bu tarihten önceki maç satırları ve başlangıç yılı bundan önce olan sezon
# satırları depoda tutulmaz ve yükleyiciler tarafından da kullanılmaz (bkz. quantfoot.data.veri_kesimi).
VERI_BASLANGIC = "2020-01-01"
