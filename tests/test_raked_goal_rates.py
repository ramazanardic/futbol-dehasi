"""xG and first-half markets come from the final (raked) score grid."""

from quantfoot import predictor as P
from quantfoot.models.xg_dixon_coles import score_matrix


def _spy(monkeypatch):
    seen = {}
    orig = P.derive_markets_from_matrix

    def spy(mat, lam_h, lam_a, **kw):
        seen["mat"], seen["lam"] = mat, (lam_h, lam_a)
        return orig(mat, lam_h, lam_a, **kw)

    monkeypatch.setattr(P, "derive_markets_from_matrix", spy)
    return seen


def test_expected_goals_match_final_grid(monkeypatch):
    seen = _spy(monkeypatch)
    res = P.predict_match(P.MatchForecastInput(home="A", away="B", league="E0", home_xg=2.4, away_xg=0.6,
                                               sharp_1x2_odds=(2.6, 2.9, 3.2), sharp_ou25_odds=(2.6, 1.5)))
    gh, ga = P._grid_means(seen["mat"])
    assert abs(res["final_xg"]["home"] - gh) < 1e-3
    assert abs(res["final_xg"]["away"] - ga) < 1e-3
    # İY satırları Yarı Motoru'ndan, aynı son skor tablosuyla ve lig İY payıyla.
    from quantfoot.models import yari_motoru as ym

    half = ym.site_half_markets(seen["mat"], division="E0")["first_half"]["1x2"]
    for k, v in half.items():
        assert abs(res["markets"]["first_half"]["1x2"][k] - v) < 1e-9


def test_grid_means_of_poisson_grid():
    gh, ga = P._grid_means(score_matrix(1.7, 0.9, rho=0.0))
    assert abs(gh - 1.7) < 1e-3 and abs(ga - 0.9) < 1e-3
