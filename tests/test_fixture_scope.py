from quantfoot.data.fixture_scope import excluded
from quantfoot.evaluation.ileri_kayit import Ledger
from quantfoot.markets import nesine_deger as nd


def test_fixture_scope_labels():
    for league in ("KADINLAR", "Kadın Süper Ligi", "Women's Super League", "NWSL", "Frauen-Bundesliga",
                   "Ligue Féminine", "Serie A Femminile", "Liga MX Femenil", "UEFA UWCL", "eng.w.1"):
        assert excluded({"lig": league}), league
    for suffix in ("(K)", "(W)", "Ladies", "W", "Women U19"):
        assert excluded({"away": "Chelsea " + suffix})
    assert excluded({"gender": "female"})
    assert excluded({"isWomen": True})
    for comp in ("espn/esp.copa_de_la_reina", "espn/fifa.shebelieves", "milli/2019 FIFA Women's World Cup",
                 "espn/conmebol.america.femenina", "espn/global.arnold.clark_cup", "espn/global.pinatar_cup"):
        assert excluded({"yarisma": comp}), comp
    for name in ("Wolverhampton", "Sheffield Wednesday", "Chelsea", "FC Frauenfeld"):
        assert not excluded({"league": "K League", "home": name})


def test_nesine_scope_before_market_selection():
    event = {"HN": "A", "AN": "B", "LC": 1, "C": 3,
             "MA": [{"MTID": nd.PRE_MS, "OCA": [{"N": n, "O": n+1} for n in (1, 2, 3)]}]}
    payload = {"sg": {"EA": [event, dict(event, LC=2, C=4), dict(event, HN="A (K)", C=5)],
                      "LA": [{"LID": 1, "N": "Bundesliga"}, {"LID": 2, "N": "Almanya Kadınlar Bundesliga"}]}}
    for closed in (False, True):
        rows = nd.parse_prebulten(payload, include_closed=closed)
        assert [str(r["code"]) for r in rows] == ["3"]


def test_canonical_scope_filters_dependencies_without_deleting_archive(tmp_path):
    ledger = Ledger(tmp_path)
    rows = [{"id": i, "kickoff_utc": "2026-12-13T11:00:00Z"} for i in ("w", "m")]
    ledger.append("tahminler", [dict(rows[0], home="A (K)"), dict(rows[1], home="A")])
    ledger.append("fiyatlar", rows)
    for group in ledger.read_canonical("tahminler", "fiyatlar"):
        assert [r["id"] for r in group] == ["m"]
    assert len(ledger.read("fiyatlar")) == 2


def test_new_provider_aliases_match_cleanly():
    from quantfoot.data.fixture_identity import fixture_similarity

    assert fixture_similarity("Airdrie Utd", "Airdrieonians") >= 0.80
    assert fixture_similarity("Queen of Sth", "Queen of the South") >= 0.80
    assert fixture_similarity("WSG Swarovski Wattens", "WSG Tirol") >= 0.80
    assert fixture_similarity("Cashpoint SCR Altach", "SCR Altach") >= 0.80
    assert fixture_similarity("Paris SG", "Paris Saint-Germain") >= 0.80


def test_reserve_alias_cannot_match_first_team():
    from quantfoot.data.fixture_identity import fixture_similarity

    assert fixture_similarity("Celta B", "Celta Fortuna") == 1.0
    assert fixture_similarity("Celta Vigo B", "Celta Vigo") == 0.0


def test_legacy_id_only_prices_remain_excluded_after_archive_cleanup(tmp_path):
    from quantfoot.data.fixture_scope import _LEGACY_EXCLUDED_IDS

    legacy_id = min(_LEGACY_EXCLUDED_IDS)
    ledger = Ledger(tmp_path)
    rows = [{"id": i, "kickoff_utc": "2026-12-13T11:00:00Z"} for i in (legacy_id, "senior-match")]
    ledger.append("fiyatlar", rows)
    [prices] = ledger.read_canonical("fiyatlar")
    assert [row["id"] for row in prices] == ["senior-match"]
    assert len(ledger.read("fiyatlar")) == 2


def test_espn_result_name_aliases():
    from quantfoot.data.fixture_identity import fixture_similarity

    for ours, espn in (("Atlético Clube de Portugal", "Atlético CP"), ("Academia de Balompie Boliviano", "ABB"),
                       ("Al Feiha", "Al Fayha"), ("Hyderabad FC", "Sporting Club Delhi")):
        assert fixture_similarity(ours, espn) == 1.0
    assert fixture_similarity("Hyderabad FC", "Odisha FC") < 0.8


def test_nesine_sharp_name_aliases():
    """Nesine'nin Türkçe/kısaltılmış adları keskin fiyat satırıyla eşleşmeli; yoksa değer kontrolü atlanır."""
    from quantfoot.data.fixture_identity import fixture_similarity
    from quantfoot.markets.nesine_deger import match_reference

    for sharp, nesine in (("Red Star Belgrade", "Kızıl Yıldız"), ("FC Copenhagen", "Kopenhag"),
                          ("CS Universitatea Craiova", "Un. Craiova"), ("Paphos FC", "Pafos"),
                          ("KuPS Kuopio", "Kuopion"), ("FC Kairat", "K. Almaty"),
                          ("FC Saburtalo Tbilisi", "Iberia 1999"), ("FK Kauno Žalgiris", "Zalgiris Kaunas"),
                          ("KS Egnatia Rrogozhinë", "KF Egnatia R."), ("PFC CSKA Sofia", "CSKA Sofya"),
                          ("Athletic Club", "Ath Bilbao"), ("Real Sporting de Gijón", "S. Gijon"),
                          ("Atlético de Kolkata", "Mohun Bagan"), ("Svay Rieng F.C.", "Preah Khan R. S."),
                          ("Mardin Buyuksehir Belediyespor", "Mardin 1969"), ("Cong An Ha Noi", "Cong An Nhan Dan")):
        assert fixture_similarity(sharp, nesine) == 1.0, (sharp, nesine)
    assert fixture_similarity("Red Star Belgrade", "Trabzonspor") < 0.8
    ref = {"home": "Red Star Belgrade", "away": "Trabzonspor", "kickoff_utc": "2026-12-17T20:00:00Z",
           "x12": [2.3, 3.4, 3.2], "source": "Pinnacle"}
    nes = {"home": "Kızıl Yıldız", "away": "Trabzonspor", "kickoff_utc": "2026-12-17T20:00:00Z"}
    assert match_reference(nes, [ref]) is ref


def test_bracketless_k_suffix_pair_is_excluded_but_single_k_is_not():
    """Nesine "(K)" parantezini kaybetmiş ad/slug: iki taraf da " K" ile bitiyorsa kadın maçıdır."""
    from quantfoot.data.fixture_scope import excluded, is_women_match

    assert is_women_match("", "Yeni Zelanda K", "Filipinler K")
    assert excluded({"HN": "Atletico Madrid K", "AN": "Granadilla K"})
    assert excluded({"id": "202612311900-cin-k-malavi-k"})
    # Erkek kulüpleri: tek taraflı ya da noktalı/önek K elenmez.
    assert not is_women_match("", "Esteghlal K.", "F. Khuzestan")
    assert not is_women_match("", "Karpat Oulu", "K Espoo")
    assert not excluded({"id": "202612171900-kasimpasa-konyaspor", "HN": "Kasımpaşa", "AN": "Konyaspor"})



def test_bracketless_k_suffix_pair_is_excluded_from_tables_too():
    """Tablo filtresi (arşiv, kayıt) da aynı çifti ve kimliği eler; tek taraflı K kalır."""
    import pandas as pd

    from quantfoot.data.fixture_scope import kadin_disi, kadin_maskesi

    df = pd.DataFrame({
        "id": ["202612311900-cin-k-malavi-k", "202612171900-kasimpasa-konyaspor", "x", "y", "z"],
        "home": ["Çin", "Kasımpaşa", "Yeni Zelanda K", "Esteghlal K", None],
        "away": ["Malavi", "Konyaspor", "Filipinler K", "Sepahan", "Ajax"],
    })
    assert list(kadin_maskesi(df)) == [True, False, True, False, False]
    assert list(kadin_disi(df)["id"]) == ["202612171900-kasimpasa-konyaspor", "y", "z"]


def test_match_reference_prefers_sharper_source_over_slightly_better_name_match():
    """Pinnacle referansı, adı biraz daha iyi eşleşen football-data satırına tercih edilmeli (O34)."""
    from quantfoot.data.fixture_identity import fixture_similarity
    from quantfoot.markets.nesine_deger import match_reference

    nes = {"home": "Galatasaray", "away": "Trabzonspor", "kickoff_utc": "2026-12-17T20:00:00Z"}
    pin = {"home": "Galatasaray Istanbul", "away": "Trabzonspor", "kickoff_utc": "2026-12-17T20:00:00Z",
           "x12": [1.7, 3.9, 4.8], "source": "Pinnacle"}
    fd = {"home": "Galatasaray", "away": "Trabzonspor", "kickoff_utc": "2026-12-17T20:00:00Z",
          "x12": [1.6, 4.0, 5.0], "source": "football-data"}
    assert fixture_similarity(fd["home"], nes["home"]) > fixture_similarity(pin["home"], nes["home"]) >= 0.8
    assert match_reference(nes, [fd, pin]) is pin
    assert match_reference(nes, [pin, fd]) is pin
