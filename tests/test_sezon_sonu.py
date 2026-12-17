import numpy as np

from quantfoot.features import sezon_sonu as ss


def _lig(sezon_bas: str, takim: int = 4, lig: str = "X"):
    """Çift devreli küçük lig: her gün tek maç, 2*(takim-1)*takim/2 maç."""
    import pandas as pd

    t = [f"T{i}" for i in range(takim)]
    pairs = [(a, b) for a in t for b in t if a != b]
    days = pd.date_range(sezon_bas, periods=len(pairs), freq="7D").strftime("%Y-%m-%d").to_numpy()
    return (np.array([lig] * len(pairs)), days, np.array([p[0] for p in pairs]), np.array([p[1] for p in pairs]))


def test_kalan_mac_son_haftalari_bulur():
    div, gun, h, a = _lig("2023-08-05")
    k = ss.kalan_mac(div, gun, h, a)
    assert np.nanmax(k) == 6  # 2*(4-1) maç, ilk maçta hepsi kalıyor
    assert k[-1] >= 1 and k[-1] <= 2
    son = ss.sezon_sonu_mu(k)
    assert son[-1] and not son[0]


def test_disarida_ve_takvim_yili():
    div, gun, h, a = _lig("2023-02-04", lig="ARG")
    assert np.isnan(ss.kalan_mac(div, gun, h, a)).all()
    assert (ss.sezon_anahtari(np.array(["NOR", "E0"]), np.array(["2023-03-01", "2023-03-01"])) == [2023, 2022]).all()


def test_kaydir_ve_ogren():
    p = np.full(4000, 0.5)
    y = np.r_[np.ones(2200), np.zeros(1800)]
    a = ss.ogren(p, y, cekme=0)
    assert 0.19 < a < 0.21  # logit(0.55) ~ 0.2
    assert abs(ss.kaydir(np.array([0.5]), a)[0] - 0.55) < 0.002
    assert ss.ogren(p, y) < a  # çekme küçültür
    assert ss.ogren(np.array([]), np.array([])) == 0.0


def test_fikstur_kalan_ve_tek_pazar_kaydirmasi():
    import pandas as pd

    div, gun, h, a = _lig("2023-08-05")
    arsiv = pd.DataFrame({"Division": div[:-1], "MatchDate": gun[:-1], "HomeTeam": h[:-1], "AwayTeam": a[:-1]})
    # son maç oynanmamış: arşivdeki ilk 11 maçtan sonra iki takımın da en çok bir maçı kalmış olur
    monkey = ss.EN_AZ_OYNANAN
    ss.EN_AZ_OYNANAN = 3
    try:
        assert ss.fikstur_kalan(arsiv, "X", gun[-1], h[-1], a[-1]) == 1
        assert np.isnan(ss.fikstur_kalan(arsiv, "X", gun[0], h[0], a[0]))  # sezon başı: bilinmez
    finally:
        ss.EN_AZ_OYNANAN = monkey
    assert np.isnan(ss.fikstur_kalan(arsiv, "ARG", gun[-1], h[-1], a[-1]))
    probs = {"KG Var": 0.5, "KG Yok": 0.5, "2.5 Üst": 0.5, "2.5 Alt": 0.5, "MS 1 + KG Var": 0.2, "MS 1": 0.4}
    out = ss.kaydir_pazarlar(probs, {"KG Var": 0.2, "2.5 Üst": 0.1, "1.5 Üst": 0.3})
    assert abs(out["KG Var"] - 0.5498) < 1e-3 and abs(out["KG Yok"] + out["KG Var"] - 1) < 1e-12
    assert out["2.5 Üst"] > 0.5 and abs(out["2.5 Alt"] - (1 - out["2.5 Üst"])) < 1e-12
    assert out["MS 1 + KG Var"] == 0.2 and out["MS 1"] == 0.4 and "1.5 Üst" not in out  # kombine ve MS değişmez
