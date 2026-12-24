"""League-scoped history for independent daily estimates."""

from collections import defaultdict
import csv
import datetime as dt
from functools import lru_cache
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
import pandas as pd
from quantfoot.data import rfef_fixture_evidence as rfef
from quantfoot.data.fixture_scope import excluded, kadin_disi
from quantfoot.data.fixture_identity import fixture_similarity
from quantfoot.data.oto_arastirma import legacy_archive_day, load_archive_history

LEAGUES = {
    "Türkiye Süper Ligi": "T1",
    "Türkiye Süper Lig": "T1",
    "Türkiye 1. Lig": ("fc/turkey2", "europe/turkey/tr2", "wiki/turkiye2"),
    "İngiltere Premier Lig": "E0",
    "İngiltere Championship": "E1",
    "İngiltere 1. Lig": "E2",
    "İngiltere 2. Lig": "E3",
    "İngiltere Profesyonel Gelişim Ligi": "verified/eng.pdl.u21",
    "İngiltere Ulusal Lig": "EC",
    "İngiltere Ulusal Lig, Kuzey": "fc/north",
    "İngiltere Ulusal Lig, Güney": "fc/south",
    "İtalya Serie A": "I1",
    "İtalya Serie B": "I2",
    "İtalya Serie C": ("italy/3-seriec_a", "italy/3-seriec_b", "italy/3-seriec_c", "fc/italy3a", "fc/italy3b"),
    "İtalya Campionato Primavera 1": "fc/italy19",
    "İspanya La Liga": "SP1",
    "İspanya 2. Lig": "SP2",
    "İspanya Primera RFEF": ("fc/primera1", "fc/primera2", "wiki/ispanya3"),
    "İspanya Segunda RFEF": ("fc/segunda1", "fc/segunda2", "fc/segunda3", "fc/segunda4", "fc/segunda5",
                             "wiki/ispanya4"),
    "Fransa Ligue 1": "F1",
    "Fransa Ligue 2": "F2",
    "Fransa Ulusal Lig": "fc/france3",
    "Almanya Bundesliga": "D1",
    "Almanya Bundesliga 2": "D2",
    "Almanya 2. Bundesliga": "D2",
    "Almanya 3. Lig": ("fc/germany3", "openligadb/bl3"),
    "Hollanda Eredivisie": "N1",
    "Hollanda 1. Lig": ("espn/ned.2", "fc/holland2"),
    "Hollanda 2. Lig": "fc/holland3",
    "Portekiz Premier Lig": "P1",
    "Suudi Arabistan 2.Lig, 2. Grup": "verified/sa.d2.g2",
    "Tunus 2. Lig": "verified/tn.l2.b",
    "İngiltere Güney Ligi, Merkez": "verified/eng.slpc",
    "Portekiz U23 Next Gen Ligi": "verified/pt.u23",
    "Portekiz 2. Lig": ("fc/portugal2", "europe/portugal/pt2", "wiki/portekiz2"),
    "Portekiz 3. Lig A Grubu": "wiki/portekiz3",
    "Portekiz 3. Lig B Grubu": "wiki/portekiz3",
    "Belçika Pro Lig": "B1",
    "Avusturya Bundesliga": "AUT",
    "Avusturya 2. Lig": ("fc/austria2", "austria/2-liga2", "wiki/avusturya2"),
    "İsviçre Süper Lig": "SUI",
    "İsviçre Challenge Ligi": ("fc/swiss2", "europe/switzerland/ch2", "wiki/isvicre2"),
    "İskoçya Premiership": "SC0",
    "İskoçya Championship": "SC1",
    "İskoçya 1. Lig": "SC2",
    "İskoçya 2. Lig": "SC3",
    "İskoçya Lig Kupası": "SC0",
    "Yunanistan Süper Lig": "G1",
    "Yunanistan 2. Lig": "fc/greece2",
    "Polonya Ekstraklasa": "POL",
    "Romanya 1. Lig": "ROM",
    "Slovakya Superliga": ("odc/slovakia", "wiki/slovakya"),
    "Sırbistan Süper Ligi": ("fc/serbia1", "wiki/sirbistan"),
    "Slovenya 1. Lig": "fc/slovenia1",
    "Norveç Eliteserien": "NOR",
    "Norveç Eliteserien, Düş./Yük.": ("NOR", "espn/nor.1.promotion.relegation"),
    "İsveç Allsvenskan": "SWE",
    "İsveç 2. Lig": "fc/sweden2",
    "Danimarka 2. Lig": "fc/denmark2",
    "Çekya 2. Lig": "fc/czech2",
    "Finlandiya Veikkausliiga": "FIN",
    "İrlanda Premier Ligi": "IRL",
    "Endonezya 1. Lig": ("IDN", "odc/indonesia"),
    "Hindistan Süper Ligi": "espn/ind.1",
    "Japonya J Ligi": "JAP",
    "Japonya J2 Ligi": "fc/japan2",
    "Güney Kore K-Lig 1": "fc/korea1",
    "Güney Kore K-Lig 1, Düş./Yük.": "fc/korea1",
    "Güney Kore K-Lig 2": "fc/korea2",
    "Tayland 1. Lig": ("fc/thai1", "odc/thailand"),
    "Tayland 1.Lig": ("fc/thai1", "odc/thailand"),
    "Çin Süper Ligi": "CHN",
    "Rusya Premier Ligi": "RUS",
    "Avustralya A-Ligi": "espn/aus.1",
    "Suudi Arabistan Pro Lig": "espn/ksa.1",
    "Suudi Arabistan 1. Lig": "fc/saudi2",
    "Kuveyt Premier Ligi": ("fc/kuwait", "odc/kuwait"),
    "Güney Afrika Premier Ligi": ("espn/rsa.1", "world/africa/south-africa/za1"),
    "Güney Afrika Premier Lig": ("espn/rsa.1", "world/africa/south-africa/za1"),
    "Brezilya Serie A": "BRA",
    "Brezilya Serie B": "espn/bra.2",
    "Arjantin Primera Lpf, Clausura Playoff": "ARG",
    "Arjantin Primera Division": "ARG",
    "Arjantin Prmr Nacional, Yük. PO": "espn/arg.2",
    "Arjantin Primera B, Yükselme Playofflar": "espn/arg.3",
    "ABD Major Lig Playoff": "USA",
    "ABD MLS": "USA",
    "Meksika P. Ligi, Açılış Playoff": "MEX",
    "Meksika Liga MX": "MEX",
    "Kolombiya Primera A": "espn/col.1",
    "Ekvador Pro Lig": "espn/ecu.1",
    "Ekvador Pro Lig, Düşme Turu": "espn/ecu.1",
    "Peru Prmr Ligi, Finaller": "espn/per.1",
    "Bolivya Profesyonel Ligi": "espn/bol.1",
    "Venezuela Prmr Ligi": "espn/ven.1",
    "Şili Primera Division": "espn/chi.1",
    "Şili Kupası": "espn/chi.1",
    "Guatemala Ulusal Lig, Açılış Playoff": "espn/gua.1",
    "Honduras Ulusal Lig, Açılış Playoff": "espn/hon.1",
    "El Salvador Prmr Division, Açılış": "espn/slv.1",
    "K. Rika Prmr Division, Apertura": "espn/crc.1",
    "Ukrayna Premier Ligi": "wiki/ukrayna",
    "Çekya 1. Lig": "wiki/cekya",
    "Cezayir 1. Lig": ("fc/algir1", "wiki/cezayir"),
    "Nijerya Premier Ligi": "world/africa/nigeria/ng1",
    "Ruanda Ulusal Lig": "world/africa/rwanda/rw1",
    "Uganda Premier Ligi": "world/africa/uganda/ug1",
    "İran Pro Ligi": ("odc/iran", "wiki/iran"),
    "Danimarka Kupası": "DEN",
    "UEFA Şampiyonlar Ligi": "espn/uefa.champions",
    "UEFA Avrupa Ligi": "espn/uefa.europa",
    "UEFA Avrupa Konferans Ligi": "espn/uefa.europa.conf",
    "UEFA Konferans Ligi": "espn/uefa.europa.conf",
    "Afrika (CAF) Konfederasyon Kupası": "espn/caf.confed",
    "Tunus 1. Lig": ("odc/tunisia", "wiki/tunus"),
    "İsrail Premier Ligi": ("odc/israel", "world/middle-east/israel/il1", "wiki/israil"),
    "Hırvatistan 1. HNL": "europe/croatia/hr1",
    "Macaristan 1. Ligi": ("fc/hungary1", "europe/hungary/hu1"),
    "Macaristan 2. Lig": "fc/hungary2",
    "Azerbaycan Premier Lig": ("fc/azer", "europe/azerbaijan/az1"),
    "Polonya 1. Lig": ("fc/poland2", "europe/poland/pl2"),
    "Mısır Premier Lig": ("fc/egypt", "world/africa/egypt/eg1"),
    "Fas Premier Ligi": ("fc/morocco", "world/africa/morocco/ma1"),
    "Bulgaristan 1. Lig": "europe/bulgaria/bg1",
    "Kıbrıs 1. Lig": ("europe/cyprus/cy1", "odc/cyprus"),
    "Almanya Böl. Lig, Batı": "deutschland/4-regionalliga-west",
    "Almanya Böl. Lig, Kuzey": ("fc/germany-north", "deutschland/4-regionalliga-nord"),
    "Almanya Böl. Lig, Kuzey Doğu": "deutschland/4-regionalliga-nordost",
    "Andorra Primera Division": ("europe/andorra/ad1", "odc/andorra"),
    "Arnavutluk Süper Ligi": ("europe/albania/al1", "odc/albania"),
    "Bosna Hersek Premier Lig": ("europe/bosnia-herzegovina/ba1", "odc/bosnia-herzegovina"),
    "Gürcistan Erovnuli Ligi": ("europe/georgia/ge1", "odc/georgia"),
    "Kosova Superliga": ("europe/kosovo/kos1", "odc/kosovo"),
    "Malta Premier Lig Top 6 İlk Etap": ("europe/malta/mt1", "odc/malta"),
    "Malta Premier Lig, Düşme Turu": ("europe/malta/mt1", "odc/malta"),
    "Karadağ 1. CFL": ("europe/montenegro/me1", "odc/montenegro"),
    "Kuzey Makedonya 1. MFL": ("europe/north-macedonia/mk1", "odc/macedonia-fyr"),
    "Kuzey İrlanda Premiership": ("europe/northern-ireland/nir1", "odc/northern-ireland"),
    "Gana Premier Lig": ("world/africa/ghana/gh1", "odc/ghana"),
    "Kenya Premier Lig": ("world/africa/kenya/ke1", "odc/kenya"),
    "Senegal Premier Lig": ("world/africa/senegal/sn1", "odc/senegal"),
    "Tanzanya Premier Lig": ("world/africa/tanzania/tz1", "odc/tanzania"),
    "Zambiya Süper Lig, Grup A": ("world/africa/zambia/zm1", "odc/zambia"),
    "Zambiya Süper Lig, Grup B": ("world/africa/zambia/zm1", "odc/zambia"),
    "İngiltere Lig Kupası": ("england/eflcup", "espn/eng.league_cup"),
    "İspanya Kral Kupası": ("espn/esp.copa_del_rey", "espana/cup"),
    "İtalya Kupası": ("espn/ita.coppa_italia", "italy/cup"),
    "Bulgaristan Kupası": "europe/bulgaria/bgcup",
    "Kolombiya Kupası": "espn/col.copa",
    "FIFA Kıtalararası Kupa": "espn/fifa.intercontinental_cup",
    "Uluslararası Hazırlık Maçları": ("espn/fifa.friendly", "milli/Friendly"),
    "BAE - Arap Körfez Ligi": "odc/united-arab-emirates",
    "Bahreyn Premier Lig": "odc/bahrain",
    "Umman Ligi": "odc/oman",
    "Ürdün Pro Ligi": "odc/jordan",
    "Irak Ligi": "odc/iraq",
    "Lübnan Premier Lig": "odc/lebanon",
    "Hong Kong Premier Lig": "odc/hong-kong",
    "Tayvan Premier Ligi": "odc/chinese-taipei",
    "Malezya Süper Ligi": "odc/malaysia",
    "Vietnam V-Ligi": "odc/vietnam",
    "Myanmar Ulusal Lig": "odc/myanmar",
    "Etiyopya Premier Lig": "odc/ethiopia",
    "Jamaika Premier Lig": "odc/jamaica",
    "Nikaragua Prmr Ligi": "odc/nicaragua",
    "Özbekistan Superliga Düş./Yük.": "odc/uzbekistan",
}
ALIASES = {
    "DEN": {"Nordsjælland": "Nordsjaelland"},
    "E0": {"Hull City": "Hull", "Nottingham Forest": "Nott'm Forest", "Nottingham Forest FC": "Nott'm Forest"},
    "D1": {"Hamburger SV": "Hamburg"},
    "F2": {"Saint-Étienne": "St Etienne", "Saint-Etienne": "St Etienne"},
    "N1": {"Fortuna Sittard": "For Sittard"},
    "B1": {"OH Leuven": "Oud-Heverlee Leuven"},
    "T1": {"Amed Sportif Faaliyetler": "Amedspor", "Amed SF": "Amedspor"},
    # SPFL first-team fixture names; do not relax matching for other leagues.
    "SC1": {"G. Morton": "Morton", "Inverness Caledonian Thistle": "Inverness C"},
    "SC3": {"Spartans Edinburgh": "Spartans"},
    # The PSL / club publish the senior side as Durban City.
    "espn/rsa.1": {"Durban City 2024": "Durban City"},
    "SP1": {"Espanyol": "Espanol", "Celta Vigo": "Celta", "Racing Santander": "Santander",
            "RCD Espanyol de Barcelona": "Espanol"},
    "SP2": {"C. Dep. Eldense": "Eldense"},
    "P1": {"Braga": "Sp Braga"},
    "POL": {"Zaglebie Lubin": "Zaglebie"},
    "ROM": {"Otelul Galati": "Otelul", "Petrolul Ploiesti": "Petrolul"},
    "G1": {"AE Kifisia": "Kifisia", "Ofi Crete": "OFI Crete", "Volos NPS": "Volos NFC",
           "APO Levadiakos FC": "Levadeiakos"},
    "verified/eng.pdl.u21": {
        "Huddersfield T. U21": "Huddersfield Town U21", "Colchester Utd U21": "Colchester United U21",
        "Peterborough Utd U21": "Peterborough United U21", "Queens Park R. U21": "Queens Park Rangers U21",
        "QPR U21": "Queens Park Rangers U21", "Sheffield Wed. U21": "Sheffield Wednesday U21",
        "Wigan Ath U21": "Wigan Athletic U21", "S. Wednesday U21": "Sheffield Wednesday U21",
        "Swansea U21": "Swansea City U21", "Charlton Ath U21": "Charlton Athletic U21",
        "Sheffield Utd U21": "Sheffield United U21", "Fleetwood U21": "Fleetwood Town U21",
        "Fleetwood T. U21": "Fleetwood Town U21",
    },
    "verified/sa.d2.g2": {
        "AL Hada": "Al Hada", "Jerash Club": "Jerash", "AL Jabil": "Al Jubail",
        "AL Washm": "Al Washm", "AL Nojoom": "Al Nojoom", "AL Sharq (Sar)": "Al Sharq",
        "AL Kawkab": "Al Kawkab", "AL Shoulla": "Al Shoulla", "AL Arabi (Sar)": "Al Arabi",
        "AL Lewaa Club": "Al Lewaa", "Jubbah Club": "Jubbah", "AL Rawdhah": "Al Rawdah",
        "Najran SC": "Najran", "Qilwah Club": "Qilwah",
    },
    "verified/tn.l2.b": {
        "AS Ariana": "Ariana", "ES Bouchamma": "Bouchamma", "CO Medenine": "CO Médenine",
        "Stade Gabesien": "Stade Gabèsien", "EGS Gafsa": "Gafsa", "SC Moknine": "Moknine",
        "CS Korba": "Korba", "JS Kairouanaise": "JS. Kairouan", "CR Redeyef": "Redeyef",
    },
    "verified/eng.slpc": {
        "Halesowen": "Halesowen Town", "Peterborough S.": "Peterborough Sports",
        "Kettering": "Kettering Town", "Stourbridge FC": "Stourbridge",
    },
    "verified/pt.u23": {
        "Felgueiras 1932 U23": "Felgueiras U23", "CS Maritimo U23": "Marítimo U23",
        "Estoril Praia U23": "Estoril U23", "Academico V. U23": "Académico Viseu U23",
        "Estrela A. U23": "Estrela U23", "Leixoes U23": "Leixões U23",
        "Famalicao U23": "Famalicão U23",
    },
    "wiki/portekiz2": {"Felgueiras 1932": "Felgueiras"},
    "wiki/cekya": {"Sparta Prag": "Sparta Prague"},
    "wiki/ukrayna": {
        "Obolon Kiev": "Obolon Kyiv",
        "Kryvbas K. R.": "Kryvbas Kryvyi Rih",
        "Epicentr Dunaivtsi": "Epitsentr Kamianets-Podilskyi",
    },
    "espn/ned.2": {"Helmond": "Helmond Sport"},
    "wiki/cezayir": {"Ben Aknoun": "ES Ben Aknoun"},
    "wiki/iran": {"GOL Gohar": "Gol Gohar"},
    "world/africa/nigeria/ng1": {"Rivers Utd": "Rivers United FC"},
    "world/africa/uganda/ug1": {
        "Uganda Police": "Police FC",
        "Bul": "BUL FC",
        "Kampala C.": "KCCA FC",
        "Gaddafi": "Gaddafi Modern FC",
    },
    # 2026-12-16: J.League club registry and the VPF team pages verify these
    # name variants. League scope and the existing history/freshness gates still apply.
    "JAP": {
        "Kashima": "Kashima Antlers", "Kashiwa": "Kashiwa Reysol", "Machida Zelvia": "Machida",
    },
    "odc/vietnam": {"Song Lam": "Song Lam Nghe An", "SHB Da Nang": "Đà Nẵng"},
    "IDN": {
        # ILeague team profiles: Persija Jakarta and Madura United FC are distinct from Persijap.
        "Persija Jakarta": "Persija", "Madura Utd": "Madura United FC",
        "Bhayangkara": "Bhayangkara Presisi",
        "Persita Tangerang": "Persita",
        "Arema": "Arema Indonesia",
        "Persijap Jepara": "Persijap",
    },
}
FIELDS = ["MatchDate", "Division", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]


def primary_division(league_name: str | None) -> str | None:
    """Return the primary archive division code (str) for a Nesine league label."""
    if not league_name:
        return None
    val = LEAGUES.get(league_name)
    if isinstance(val, (tuple, list)):
        return val[0] if val else None
    return val


def _wanted_codes():
    codes = set()
    for val in LEAGUES.values():
        if isinstance(val, (tuple, list)):
            codes.update(val)
        else:
            codes.add(val)
    return codes


def _alias_map(div):
    codes = div if isinstance(div, (tuple, list)) else (div,)
    merged = {}
    for code in codes:
        merged.update(ALIASES.get(code, {}))
    return merged


_SA_D2_G2_TEAMS = frozenset({
    "Al Arabi", "Al Entesar", "Al Hada", "Al Jubail", "Al Kawkab", "Al Lewaa", "Al Nojoom",
    "Al Qous", "Al Rawdah", "Al Sharq", "Al Shoulla", "Al Washm", "Jerash", "Jubbah", "Najran", "Qilwah",
})


_TN_L2_B_TEAMS = frozenset({
    "Ariana", "Bouchamma", "CO Médenine", "Gafsa", "JS. Kairouan", "Jendouba Sport",
    "Kalaa Sport", "Kasserine", "Korba", "Ksour Essef", "Moknine", "Olympique du Kef",
    "Redeyef", "Stade Gabèsien",
})


_ENG_SLPC_TEAMS = frozenset({
    "Alvechurch", "Anstey Nomads", "Banbury United", "Bishop's Stortford", "Bromsgrove Sporting",
    "Bury Town", "Halesowen Town", "Hitchin Town", "Kettering Town", "Leamington", "Leighton Town",
    "Leiston", "Needham Market", "Peterborough Sports", "Racing Club Warwick", "Real Bedford",
    "Redditch United", "Rushall Olympic", "Stamford", "Stourbridge", "Stratford Town", "Worcester City",
})


_VERIFIED_ARCHIVES = (
    ("es_dhj_g1_verified_sample.csv", rfef.GROUP1, rfef.GROUP1_TEAMS, {"rfef.es", "nuevo.futbolme.com"}),
    ("eng_slpc_verified_sample.csv", "verified/eng.slpc", _ENG_SLPC_TEAMS,
     {"slc-www.southern-football-league.co.uk", "www.thelinnets.co.uk", "footyferret.com"}),
    ("tn_l2_b_verified_sample.csv", "verified/tn.l2.b", _TN_L2_B_TEAMS,
     {"footballtunisien.com", "kuratqadam.com"}),
    ("sa_d2_g2_verified_sample.csv", "verified/sa.d2.g2", _SA_D2_G2_TEAMS,
     {"saffplus.sa", "footyferret.com"}),
    ("pt_u23_verified_sample.csv", "verified/pt.u23", " U23",
     {"433portugal.com", "bet.kodataltd.org", "www.slbenfica.pt", "www.estorilpraia.pt"}),
    ("pdl_u21_verified_sample.csv", "verified/eng.pdl.u21", " U21",
     {"xgoalspro.com", "stadiro.com", "www.scoretable.live", "www.besoccer.com", "youthhawk.co.uk"}),
)


def _verified_sample(root, day, observed_at, spec):
    """Read the reconciled factual sample, not raw provider pages or future evidence."""
    name, division, scope, providers = spec
    path = root / "arsiv" / name
    if not path.is_file():
        return pd.DataFrame(columns=FIELDS)
    cutoff = observed_at or dt.datetime.combine(day, dt.time(), tzinfo=dt.timezone(dt.timedelta(hours=3)))
    if not isinstance(cutoff, dt.datetime) or cutoff.tzinfo is None:
        raise ValueError("Archive observation requires a timezone")
    output = []
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            try:
                played = dt.date.fromisoformat(row["day"])
                observed = dt.datetime.fromisoformat(row["observed_utc"])
                if observed.tzinfo is None or not played < day or observed > cutoff or played > observed.date():
                    continue
                home, away = row["home"], row["away"]
                if home == away or any(blocked(t) for t in (home, away)):
                    continue
                if isinstance(scope, str) and not all(t.endswith(scope) for t in (home, away)):
                    continue
                if not isinstance(scope, str) and not {home, away} <= scope:
                    continue
                sources = [urlsplit(row[k]) for k in ("source_a", "source_b")]
                hosts = {u.hostname for u in sources if u.scheme == "https" and u.path != "/"}
                if len(hosts) != 2 or not hosts <= providers:
                    continue
                if division == rfef.GROUP1 and not rfef.group1_score_sources(row["source_a"], row["source_b"]):
                    continue
                hg, ag = int(row["home_goals"]), int(row["away_goals"])
                if not (0 <= hg <= 99 and 0 <= ag <= 99):
                    continue
                output.append((played.isoformat(), division, home, away, hg, ag))
            except (KeyError, TypeError, ValueError, AttributeError):
                continue
    return pd.DataFrame(output, columns=FIELDS)


FIYAT = ["PiyasaEv", "PiyasaDep"]


def _gecmis_fiyatlar(root):
    """Oynanmış maçların oranlarından piyasanın gol beklentisi (``FIYAT`` sütunları)."""
    from quantfoot.models.gol_modeli import fiyattan_gol

    path = root / "matches.csv"
    oran = ["OddHome", "OddDraw", "OddAway", "Over25", "Under25"]
    if not path.exists() or not set(oran) <= set(pd.read_csv(path, nrows=0).columns):
        return pd.DataFrame(columns=FIELDS[:4] + FIYAT)
    q = pd.read_csv(path, usecols=FIELDS[:4] + oran, low_memory=False)
    q["MatchDate"] = pd.to_datetime(q.MatchDate, errors="coerce").dt.normalize()
    q[oran] = q[oran].apply(pd.to_numeric, errors="coerce")
    q = q[q.MatchDate >= "2020-01-01"].dropna(subset=oran[:3])
    q[FIYAT] = fiyattan_gol(q[oran[:3]].to_numpy(), q[oran[3:]].to_numpy())
    return q[FIELDS[:4] + FIYAT].dropna().drop_duplicates(FIELDS[:4])


# Eleme maçları uzatmaya gidebilir; skoru yalnız maçın 90 dakikada bittiği yazılıysa (``bitis`` = FT) okunur.
_UZATMALI = re.compile(r"cup|copa|coppa|trophy|friendly|champions|europa|confed|playoff|relegation|promotion|taca|pokal")


def _espn_sonuclari(root, wanted, ilk_gun, var_olan):
    """Her gün güncellenen ESPN istatistik arşivinden, ana arşivde (``maclar``) henüz olmayan sonuçlar.

    İki dosya ESPN'in aynı lig kodunu, takım adını ve gününü kullanır; maç bu üçüyle eşlenir (±2 gün) ve ana
    arşivdeki satır her zaman önceliklidir.
    """
    path = Path(root) / "arsiv" / "espn_istatistik.csv.gz"
    if not path.exists():
        return pd.DataFrame(columns=FIELDS)
    sutun = ["tarih", "lig_kodu", "ev", "dep", "ev_gol", "dep_gol", "bitis"]
    q = pd.read_csv(path, usecols=lambda c: c in sutun, low_memory=False)
    q["lig_kodu"] = "espn/" + q.lig_kodu.astype(str)
    bitis = q["bitis"].fillna("") if "bitis" in q else pd.Series("", index=q.index)
    q = q[(bitis == "FT") | ((bitis == "") & ~q.lig_kodu.str.contains(_UZATMALI))]
    q = q[q.lig_kodu.isin(wanted) & (q.tarih >= ilk_gun)][sutun[:6]]
    q.columns = FIELDS
    if var_olan.empty or q.empty:
        return q
    anahtar = ["Division", "HomeTeam", "AwayTeam"]
    e = q.reset_index().merge(var_olan[["MatchDate", *anahtar]], on=anahtar, suffixes=("", "_a"))
    fark = (pd.to_datetime(e.MatchDate) - pd.to_datetime(e.MatchDate_a)).dt.days.abs()
    return q.drop(index=e.loc[fark <= 2, "index"].unique())


def history(root, day, observed_at=None, ilk_yil=2023):
    root = Path(root)
    ilk_gun = f"{ilk_yil}-01-01"
    wanted = _wanted_codes()
    legacy_day = legacy_archive_day(day, observed_at)
    frames = [load_archive_history(root, before_day=legacy_day, min_year=ilk_yil)[FIELDS]]
    for name in ("maclar", "eksik_ligler_son_2_sezon"):
        path = root / "arsiv" / (name + ".csv.gz")
        if not path.exists():
            continue
        for part in pd.read_csv(path, usecols=["tarih", "yarisma", "ev", "dep", "hg", "ag", "durum"], chunksize=100000):
            q = part.loc[
                (part.durum == "FT") & part.yarisma.isin(wanted) & (part.tarih >= ilk_gun),
                ["tarih", "yarisma", "ev", "dep", "hg", "ag"],
            ].copy()
            if len(q):
                q.columns = FIELDS
                frames.append(q)
    arsiv = pd.concat(frames[1:], ignore_index=True) if len(frames) > 1 else pd.DataFrame(columns=FIELDS)
    frames.append(_espn_sonuclari(root, wanted, ilk_gun, arsiv))
    for file, div in (("POL", "POL"), ("ROU", "ROM"), ("DNK", "DEN")):
        path = root / "global_odds" / "latest" / "new_leagues" / (file + ".csv")
        if not path.exists():
            continue
        q = pd.read_csv(path, encoding_errors="replace", usecols=["Date", "Home", "Away", "HG", "AG"])
        q["Date"] = pd.to_datetime(q.Date, dayfirst=True, errors="coerce")
        q = q.assign(div=div)[["Date", "div", "Home", "Away", "HG", "AG"]]
        q.columns = FIELDS
        frames.append(q)
    frames = [f.assign(_timed=False) for f in frames]
    frames += [_verified_sample(root, day, observed_at, spec).assign(_timed=True) for spec in _VERIFIED_ARCHIVES]
    df = kadin_disi(pd.concat([f for f in frames if not f.empty] or frames[:1], ignore_index=True))
    df["MatchDate"] = pd.to_datetime(df.MatchDate, errors="coerce").dt.normalize()
    for k in FIELDS[-2:]:
        df[k] = pd.to_numeric(df[k], errors="coerce")
        df = df[(df[k] >= 0) & (df[k] % 1 == 0)]
    df = df.dropna(subset=FIELDS)
    df = df[(df.MatchDate < pd.Timestamp(day)) & (df.MatchDate >= ilk_gun)]
    df = df[df._timed | (df.MatchDate < pd.Timestamp(legacy_day))].drop(columns=["_timed"])
    if df.empty:
        return {}
    df = df[~df.HomeTeam.map(blocked) & ~df.AwayTeam.map(blocked) & ~df.Division.map(lambda d: excluded({"league": d}))]
    df = df.drop_duplicates(FIELDS).drop_duplicates(FIELDS[:4], keep=False)
    df = df.merge(_gecmis_fiyatlar(root), on=FIELDS[:4], how="left")
    return {k: g.sort_values("MatchDate", kind="stable") for k, g in df.groupby("Division")}


CANON_MIN_VOTES = 2
CANON_SHARE = 0.75
CANON_NAME_SIM = 0.5
CANON_SAME_SIDE = 0.88
CANON_STRONG_VOTES = 5
CANON_STRONG_SHARE = 0.9


def _canonical_parts(parts):
    """Rename teams onto one spelling per club, from fixtures that two sources share.

    Several archives cover the same competition under different spellings ("Munich 1860" / "TSV 1860 München",
    "Homeboyz" / "Kakamega Homeboyz FC"); a source may even switch spelling between seasons. Left alone the same
    match is kept twice and one club's games are split between two names. A spelling is mapped only when the
    sources agree on the date and full-time score of at least ``CANON_MIN_VOTES`` fixtures, at least
    ``CANON_SHARE`` of its votes point to one other name, and the names look alike (or the fixtures alone are
    overwhelming, as for a renamed club). A fixture votes only when its other side already agrees by name. A club spelled the same in both sources votes for itself and stays; coincidental same-day
    same-score pairs scatter their votes and stay unmapped.
    """
    from collections import Counter, defaultdict

    keys = ["MatchDate", "FTHome", "FTAway"]
    parts = list(parts)
    for i in range(1, len(parts)):
        pool = pd.concat(parts[:i], ignore_index=True)
        joined = parts[i][keys + ["HomeTeam", "AwayTeam"]].merge(
            pool[keys + ["HomeTeam", "AwayTeam"]], on=keys, suffixes=("_b", "_a"))
        # Same date and score alone pairs many different 1-0 and 0-0 games; a row counts as the same match
        # only when at least one side already agrees by name.
        alike = {}

        def agrees(b, a):
            if (b, a) not in alike:
                alike[(b, a)] = b == a or fixture_similarity(b, a) >= CANON_SAME_SIDE
            return alike[(b, a)]

        votes = defaultdict(Counter)
        for hb, ha, ab, aa in zip(joined.HomeTeam_b, joined.HomeTeam_a, joined.AwayTeam_b, joined.AwayTeam_a):
            if agrees(hb, ha) or agrees(ab, aa):
                votes[hb][ha] += 1
                votes[ab][aa] += 1
        mapping = {}
        for b, counter in votes.items():
            a, n = counter.most_common(1)[0]
            share = n / sum(counter.values())
            if a == b or n < CANON_MIN_VOTES or share < CANON_SHARE:
                continue
            if fixture_similarity(b, a) >= CANON_NAME_SIM or (n >= CANON_STRONG_VOTES and share >= CANON_STRONG_SHARE):
                mapping[b] = a
        # A chain (x -> b, b -> a) resolves to a; a cycle is dropped rather than guessed.
        for b in list(mapping):
            seen, a = {b}, mapping[b]
            while a in mapping and a not in seen:
                seen.add(a)
                a = mapping[a]
            if a in seen:
                del mapping[b]
            else:
                mapping[b] = a
        if mapping:
            parts = [p.assign(HomeTeam=p.HomeTeam.replace(mapping), AwayTeam=p.AwayTeam.replace(mapping))
                     for p in parts]
    pool = pd.concat(parts, ignore_index=True)
    return [_merge_same_names(part, pool) for part in parts]


def _merge_same_names(part, pool):
    """One spelling per club: names equal after normalisation and aliases ("Cádiz" / "Cádiz CF", "Athletic
    Bilbao" / "Athletic Club") take the pool's most used spelling. Squad tags (U19, reserve) survive the
    normalisation, so different squads never merge."""
    from quantfoot.data.fixture_identity import _fixture_name
    from quantfoot.data.match_dossier import _norm

    def norm_key(name):
        return _norm(_fixture_name(str(name)))

    counts = pd.concat([pool.HomeTeam, pool.AwayTeam]).value_counts()
    best = {}
    for name, n in counts.items():
        key = norm_key(name)
        if key:
            best.setdefault(key, name)  # value_counts is sorted: the first is the most used
    mapping = {}
    for name in set(part.HomeTeam) | set(part.AwayTeam):
        key = norm_key(name)
        if key and best.get(key, name) != name:
            mapping[name] = best[key]
    if not mapping:
        return part
    return part.assign(HomeTeam=part.HomeTeam.replace(mapping), AwayTeam=part.AwayTeam.replace(mapping))


def blocked(team):
    return excluded({"home": team})


IDENTIFY_MIN = 0.88
# Kısa arşiv adı sorgunun içinde geçse de fazladan bu kelime başka kulüp demektir ("Hong Kong Rangers" / "Hong Kong").
_AYIRT_EDEN = frozenset({"rangers", "land"})
# Kelimesi yetmeyen adaşlar: arşivdeki ad bilinen başka bir kulüptür.
BASKA_KULUP = {("Tochigi City", "Tochigi SC"), ("Clyde Bank", "Clyde"), ("Clydebank", "Clyde")}


def _kisaltma_adaylari(name, pool):
    """Noktalı kısaltması ("Yokohama M.", "A. Aachen") kelime kelime açılan arşiv adları.

    Noktalı parça arşiv kelimesinin başı, öbür kelimeler birebir aynı olmalıdır; arşivde fazladan yalnız kulüp türü
    kısaltması (en çok üç harf) ya da sayı kalabilir. Altyapı/rezerv etiketi değişemez.
    """
    from quantfoot.data.match_dossier import _SQUAD, _norm

    ham = [t for t in re.split(r"[\s\-]+", str(name).strip()) if t]
    kisa = [_norm(t.rstrip(".")) for t in ham if t.endswith(".")]
    tam = set(_norm(" ".join(t for t in ham if not t.endswith("."))).split())
    if not kisa or not tam or not all(kisa):
        return []
    out = []
    for aday in pool:
        n = _norm(aday)
        kalan = [k for k in n.split() if k not in tam]
        if not tam <= set(n.split()) or set(_SQUAD.findall(_norm(name))) != set(_SQUAD.findall(n)):
            continue
        for k in kisa:
            uyan = [w for w in kalan if w.startswith(k) and len(w) > len(k)]
            if not uyan:
                break
            kalan.remove(uyan[0])
        else:
            if all((len(w) <= 3 and w not in ("b", "c", "ii", "iii")) or w.isdigit() for w in kalan):
                out.append(aday)
    return out


def identify(name, pool, div):
    from quantfoot.data.match_dossier import _norm

    if name in pool:
        return name
    query = _alias_map(div).get(name, name)
    if query in pool:
        return query
    acik = _kisaltma_adaylari(query, pool)
    if len({_norm(t) for t in acik}) == 1:
        return min(acik)
    scores = sorted(((fixture_similarity(query, t), t) for t in pool), reverse=True)
    # 0.88 is name_similarity's whole-token short name ("Crewe" in "Crewe Alexandra"): accepted only as the
    # clear leader of this competition's pool, so "Manchester" never picks between City and United.
    if scores and scores[0][0] >= IDENTIFY_MIN and (len(scores) == 1 or scores[0][0] - scores[1][0] >= 0.05):
        aday = scores[0][1]
        fark = set(_norm(query).split()) ^ set(_norm(aday).split())
        if (query, aday) in BASKA_KULUP or (scores[0][0] <= IDENTIFY_MIN and _AYIRT_EDEN & fark):
            return None
        return aday
    return None


def resolve(b, groups, *, rfef_index=None):
    lg = b.get("league")
    if isinstance(lg, str) and ("Haftalık Bahisler" in lg or "Özel Bahisler" in lg):
        return None, "ozel_bahis"
    if lg == rfef.LEAGUE:
        scoped = rfef.group1_pair(b, rfef_index or {})
        if not scoped or rfef.GROUP1 not in groups:
            return None, "lig_yok"
        group = groups[rfef.GROUP1]
        if any(((group.HomeTeam == team) | (group.AwayTeam == team)).sum() < 4 for team in scoped):
            return None, "dort_mac_yok"
        return (rfef.GROUP1, *scoped), None
    div_spec = LEAGUES.get(lg, lg)
    if isinstance(div_spec, (tuple, list)):
        parts = [groups[c] for c in div_spec if c in groups]
        if not parts:
            return None, "lig_yok"
        div = div_spec[0] if len(parts) == 1 else "|".join(div_spec)
        if len(parts) == 1:
            g = parts[0]
        else:
            # The configured competition is already fixed; Division is the
            # source's archive code here, not part of a fixture identity.
            identity = ["MatchDate", "HomeTeam", "AwayTeam"]
            combined = pd.concat(_canonical_parts(parts), ignore_index=True)
            g = (combined.drop_duplicates(identity + ["FTHome", "FTAway"])
                 .drop_duplicates(identity, keep=False)
                 .sort_values("MatchDate", kind="stable"))
        groups[div] = g
        alias_key = div_spec
    else:
        div = div_spec
        if div not in groups:
            return None, "lig_yok"
        g = groups[div]
        alias_key = div
    pool = set(g.HomeTeam) | set(g.AwayTeam)
    h, a = [identify(b[k], pool, alias_key) for k in ("home", "away")]
    if not h or not a or h == a:
        return None, "takim_belirsiz"
    for team in (h, a):
        if ((g.HomeTeam == team) | (g.AwayTeam == team)).sum() < 4:
            return None, "dort_mac_yok"
    return (div, h, a), None


GOL_KATSAYI = Path(__file__).resolve().parents[3] / "data" / "calibration" / "ilk_motor_gol.json"
# Logaritmaları; "kendi/rakip" beklentisi hesaplanan takıma göredir. İlk üçünün çarpımı katsayısız beklentidir.
GOL_GIRDI = ("lig_gol", "kendi_hucum", "rakip_savunma", "elo_fark_400", "kendi_savunma", "rakip_hucum")
GOL_ALT, GOL_UST = 0.2, 4.2


@lru_cache(maxsize=1)
def _gol_katsayilari():
    d = json.loads(GOL_KATSAYI.read_text(encoding="utf-8"))
    return d["ev"], d["dep"]


def elo_ekle(elo, home, away, hg, ag):
    """Lig içi Elo'yu bir sonuçla ilerletir (yeni takım 0'dan başlar)."""
    p = 1 / (1 + 10 ** (-(elo[home] - elo[away] + 60) / 400))
    k = 20 * max(1, abs(hg - ag)) ** 0.5 * ((hg > ag) + 0.5 * (hg == ag) - p)
    elo[home] += k
    elo[away] -= k


def gol_girdileri(home_games, away_games, league_games, day, elo_diff=0.0):
    """(ev, deplasman) gol beklentisi girdileri, ``GOL_GIRDI`` sırasıyla; geçmiş yetersizse ``None``.

    Oyunlar kronolojik (gün, atılan, yenilen); yalnız ``day`` öncesi kullanılır.
    """
    import numpy as np

    games = [g for g in league_games if g[0] < day][-400:]
    if not games:
        return None
    home, away = np.mean([g[1:] for g in games], axis=0)
    avg = max(0.7, (home + away) / 2)

    def form(history):
        recent = [g for g in history if g[0] < day][-25:]
        if len(recent) < 4:
            return None
        weights = np.exp([-((day - g[0]).days) / 180 for g in recent])
        gf, ga = np.average([g[1:] for g in recent], axis=0, weights=weights)
        n = len(recent)
        return (gf * n + 6 * avg) / (n + 6) / avg, (ga * n + 6 * avg) / (n + 6) / avg

    h, a = form(home_games), form(away_games)
    if h is None or a is None:
        return None
    lh, la, hf, hs, af, as_ = np.log(np.clip([home, away, *h, *a], 0.05, None))
    e = elo_diff / 400
    return (lh, hf, as_, e, hs, af), (la, af, hs, -e, as_, hf)


def gol_beklentisi(katsayi, girdi):
    import numpy as np

    return np.clip(np.exp(katsayi[0] + np.asarray(girdi) @ np.asarray(katsayi[1:])), GOL_ALT, GOL_UST)


def rates(home_games, away_games, league_games, day, elo_diff=0.0):
    """(ev, deplasman) beklenen gol; katsayılar geçmiş maçlardan öğrenilir (``scripts/ilk_motor_gol.py``)."""
    x = gol_girdileri(home_games, away_games, league_games, day, elo_diff)
    if x is None:
        return None
    return tuple(float(gol_beklentisi(k, g)) for k, g in zip(_gol_katsayilari(), x, strict=True))


def _estimate_grid(group, home, away, day):
    import numpy as np
    from quantfoot.models import gol_modeli
    from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO

    durum = gol_modeli.LigDurumu()
    for t, _, h, a, x, y, *fiyat in group.reindex(columns=FIELDS + FIYAT).itertuples(index=False, name=None):
        if t.date() < day:
            durum.ekle(t.date(), h, a, x, y, *fiyat)
    girdi = durum.girdi(home, away, day)
    if girdi is None:
        return None
    c = gol_modeli.seviye_carpani(day)
    ev, dep = (min(m * c, GOL_UST) for m in gol_modeli.beklenti(girdi))
    return gol_modeli.kg_duzelt(_grid(np.array([ev]), np.array([dep]), DEFAULT_RHO))[0]


def estimate(group, home, away, day):
    from quantfoot.models.kapanis_motoru import market_probabilities

    grid = _estimate_grid(group, home, away, day)
    if grid is None:
        return {}
    p = market_probabilities(grid[None])
    return {k: float(v[0]) for k, v in p.items()}


def estimate_with_halves(group, home, away, day, division=None):
    """İlk Motor skor tablosundan hem tam maç hem bağımsız istatistiksel yarı olasılıkları üretir."""
    from quantfoot.models.kapanis_motoru import market_probabilities
    from quantfoot.models import yari_motoru as ym

    grid = _estimate_grid(group, home, away, day)
    if grid is None:
        return {}, {}
    p = market_probabilities(grid[None])
    full = {k: float(v[0]) for k, v in p.items()}
    half = ym.predict_from_grid(grid, division=division, apply_factors=False)
    return full, half


def _compare_groups(first, closing, odds, groups_keys):
    out = {}
    for keys in groups_keys:
        if not all(k in first and k in closing and k in odds for k in keys):
            continue
        picks = [max(keys, key=p.get) for p in (first, closing)]
        out[keys[0].split()[0]] = {
            "ilk": picks[0],
            "kapanis": picks[1],
            "durum": "aynı" if picks[0] == picks[1] else "farklı",
            "pazarlar": {
                k: {
                    "ilk": round(first[k], 5),
                    "kapanis": round(closing[k], 5),
                    "oran": odds[k],
                    "oran_uygun": odds[k] > 1.0,
                }
                for k in keys
            },
        }
    return out


def compare(first, closing, odds):
    """Compare identical contracts. Agreement is never an approval."""
    return _compare_groups(first, closing, odds, (("MS 1", "MS X", "MS 2"), ("2.5 Alt", "2.5 Üst"), ("KG Var", "KG Yok")))


def compare_halves(first_yari, market_yari, odds):
    """İstatistiksel İlk Motor yarı olasılıklarıyla piyasa tabanlı Yarı Motoru kıyası."""
    return _compare_groups(first_yari, market_yari, odds, (("İY 1", "İY X", "İY 2"), ("2Y 1", "2Y X", "2Y 2")))
