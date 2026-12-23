"""Fiyat kaynağının kendi lig kimliği -> okunur lig adı.

Polymarket fiyat satırında seri kısa adı ("uae1-games"), Smarkets yarışma numarası ("37704623") verir. Tablo tahmin
değildir: her satır, aynı kimlikle gelen maçın aynı saat ve takımlarla Nesine bülteninde ya da football-data'da
yazan lig adından ölçüldü (Aralık 2026, 27 fiyat dosyası sürümü; çelişen satır yok). Yalnız Polymarket'te görülen ve
kısa adı yarışmayı açıkça söyleyen seriler ("copa-del-rey") de eklendi. Bilinmeyen kimlik için ad üretilmez.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

KAYNAK_LIGI = {
    # Polymarket seri kısa adları
    "a-league-soccer": "Avustralya A-Ligi", "aze1-games": "Azerbaycan Premier Lig", "bel1-games": "Belçika Pro Lig",
    "bel2-games": "Belçika 2. Lig", "bl3-games": "Almanya 3. Lig", "bundesliga-2": "Almanya Bundesliga 2",
    "bundesliga-2025": "Almanya Bundesliga", "cafcl-games": "Afrika (CAF) Şampiyonlar Ligi",
    "copa-del-rey": "İspanya Kral Kupası", "coupe-de-france": "Fransa Kupası",
    "efl-championship": "İngiltere Championship", "efl-cup": "İngiltere Lig Kupası", "egypt-1": "Mısır Premier Lig",
    "ere-2025": "Hollanda Eredivisie", "es3-games": "İspanya Primera RFEF",
    "europa-conference-league": "UEFA Konferans Ligi", "gre1-games": "Yunanistan Süper Lig",
    "hungary-nb1-2026": "Macaristan 1. Ligi", "idn1-games": "Endonezya 1. Lig",
    "indian-super-league": "Hindistan Süper Ligi", "isc-games": "İtalya Süper Kupası",
    "israel-premier-league-2026": "İsrail Premier Ligi",
    "japan-j-league": "Japonya J Ligi", "la-liga-2": "İspanya 2. Lig", "la-liga-2025": "İspanya La Liga",
    "mls-2025": "ABD MLS", "morocco-1": "Fas Premier Ligi", "ned2-games": "Hollanda 1. Lig",
    "nirl1-games": "Kuzey İrlanda Premiership", "nls-games": "İngiltere Ulusal Lig, Güney",
    "premier-league-2025": "İngiltere Premier Lig", "primeira-liga": "Portekiz Premier Lig",
    "pt2-games": "Portekiz 2. Lig", "romania-1": "Romanya 1. Lig",
    "saudi-professional-league": "Suudi Arabistan Pro Lig", "scottish-premiership": "İskoçya Premiership",
    "serc-games": "İtalya Serie C", "serie-a-2025": "İtalya Serie A", "serie-b": "İtalya Serie B",
    "soccer-el1": "İngiltere 1. Lig", "soccer-el2": "İngiltere 2. Lig", "soccer-enl": "İngiltere Ulusal Lig",
    "soccer-grc": "Yunanistan Kupası", "soccer-gtm": "Guatemala Ulusal Lig", "soccer-hr1": "Hırvatistan 1. HNL",
    "soccer-ptc": "Portekiz Kupası",
    "switzerland-super-league": "İsviçre Süper Lig", "tha1-games": "Tayland 1. Lig", "tur-2025": "Türkiye Süper Ligi",
    "tur2-games": "Türkiye 1. Lig", "uae1-games": "BAE - Arap Körfez Ligi",
    # Smarkets yarışma numaraları
    "25153245": "Romanya 2. Lig", "25349331": "Suudi Arabistan Pro Lig", "25506383": "Çekya 1. Lig",
    "25506385": "Polonya Ekstraklasa", "25508311": "İngiltere Premier Lig", "25509325": "Yunanistan Süper Lig",
    "26109924": "Almanya Bundesliga 2", "26301470": "İngiltere Trophy Kupası", "26628159": "İspanya Kral Kupası",
    "26628673": "İngiltere U21 Premier Lig Kupası", "27153991": "İngiltere 1. Lig", "27154002": "İngiltere 2. Lig",
    "27154230": "İngiltere Ulusal Lig", "28284370": "İskoçya Premiership", "28921235": "Belçika Pro Lig",
    "28932244": "Avusturya Bundesliga", "28936072": "İngiltere Championship", "28949994": "Fransa Kupası",
    "28950058": "Japonya J Ligi", "28956076": "İsviçre Süper Lig", "28959052": "Slovakya Superliga",
    "28959175": "Meksika Liga MX", "28959446": "İskoçya Championship", "28959543": "Hollanda Eredivisie",
    "28959553": "İskoçya 1. Lig", "28960531": "Norveç Eliteserien", "28961607": "Portekiz Kupası",
    "29112680": "Japonya J2 Ligi", "29231962": "İngiltere Profesyonel Gelişim Ligi", "29293589": "Fas Premier Ligi",
    "29326976": "İngiltere Ulusal Lig, Güney", "29326979": "İngiltere Ulusal Lig, Kuzey",
    "29398187": "Portekiz Premier Lig", "29558541": "Türkiye Süper Ligi", "29558817": "Türkiye 1. Lig",
    "29626177": "Avustralya A-Ligi", "29710568": "İskoçya 2. Lig", "30088267": "Fransa Ligue 1",
    "30088286": "Fransa Ligue 2", "30088540": "Almanya Bundesliga", "30088638": "Almanya 3. Lig",
    "30089013": "İtalya Serie B", "30089422": "Hollanda 1. Lig", "30091534": "Romanya 1. Lig",
    "30092788": "İsviçre Challenge Ligi", "30092863": "Ukrayna Premier Ligi", "30134088": "Danimarka Kupası",
    "30371165": "İtalya Serie A", "30470165": "Avusturya 2. Lig", "31134073": "Türkiye Kupası",
    "31174521": "İtalya Kupası", "31187088": "Yunanistan Kupası", "31623021": "İskoçya Lig Kupası",
    "31945953": "Norveç Eliteserien, Düş./Yük.",
    "33055504": "İngiltere Lig Kupası", "34020754": "Hollanda Kupası", "34360161": "İtalya Süper Kupası",
    "35233207": "Hindistan Süper Ligi", "35233288": "Güney Afrika Premier Lig", "37704623": "Mısır Premier Lig",
    "39372133": "Belçika 2. Lig", "41593759": "İtalya Serie C", "41593859": "Kolombiya Kupası",
    "41602473": "ABD MLS", "41614015": "İtalya Serie C", "41615151": "Cezayir 1. Lig", "41615187": "Vietnam V-Ligi",
    "41615497": "Bahreyn Premier Lig", "41803384": "İspanya 2. Lig", "41803996": "Macaristan 1. Ligi",
    "41835852": "Polonya 1. Lig", "41842975": "İspanya La Liga", "41859430": "Hong Kong Premier Lig",
    "41881078": "İtalya Serie C", "41995437": "Tayland 1. Lig", "42002336": "Japonya İmparatorluk Kupası",
    "42109619": "Malezya Süper Ligi", "42240770": "Japonya J3 Ligi", "42371743": "UEFA Konferans Ligi",
    "42576615": "Portekiz 2. Lig", "42587667": "BAE - Arap Körfez Ligi", "42638193": "Jamaika Premier Lig",
    "42843887": "Hırvatistan 1. HNL", "43234999": "Azerbaycan Premier Lig",
    "43401198": "İngiltere Premier Lig 2", "43788044": "Suudi Arabistan Süper Kupa",
    "44184239": "Afrika (CAF) Konfederasyon Kupası", "44201565": "FIFA Kıtalararası Kupa",
    "44550616": "Endonezya 1. Lig", "45469198": "Ürdün Pro Ligi", "45507775": "Bahreyn Kral Kupası",
}

# Nesine'nin lig adının sonuna eklediği aşama; aynı yarışma iki başlığa bölünmesin.
_ASAMA = ("po", "elm. turu", "ilk etap", "düşme turu", "açılış", "açılış playoff", "apertura", "finaller")


def asamasiz(ad: str) -> str:
    """ "Yunanistan Kupası, PO" -> "Yunanistan Kupası"; bölge ve grup adları ("Ulusal Lig, Güney") kalır."""
    ad = " ".join(str(ad or "").split()).replace("1.Lig", "1. Lig")
    bas, virgul, son = ad.rpartition(", ")
    return bas if virgul and son.casefold() in _ASAMA else ad


_ONBELLEK: dict[str, tuple[Any, dict[str, str]]] = {}


def nesine_ligleri(kok: Path) -> dict[str, str]:
    """İleri kayıt maç kimliği -> Nesine bültenindeki lig adı (``secimler.jsonl``; dosya değişince yeniden okunur)."""
    dosyalar = sorted(kok.glob("*/secimler.jsonl"))
    imza = tuple((str(p), p.stat().st_size, p.stat().st_mtime_ns) for p in dosyalar)
    hit = _ONBELLEK.get(str(kok))
    if hit and hit[0] == imza:
        return hit[1]
    out: dict[str, str] = {}
    for p in dosyalar:
        for satir in p.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(satir)
                if r.get("lig_adi"):
                    out.setdefault(str(r["id"]), asamasiz(r["lig_adi"]))
            except (ValueError, KeyError, AttributeError):  # yarım satır
                continue
    _ONBELLEK[str(kok)] = (imza, out)
    return out
