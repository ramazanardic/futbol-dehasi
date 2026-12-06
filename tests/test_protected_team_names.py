from pathlib import Path
import sys

import pytest

from quantfoot.data.match_dossier import name_similarity
from quantfoot.data.protected_team_names import madrid_team_identity
from quantfoot.markets.match_intelligence import _match_team_name

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import wiki_gecmis as wiki


@pytest.mark.parametrize("query", ["Atl Madrid", "Ath Madrid", "Atl. Madrid", "Atlético Madrid",
                                   "Club Atlético de Madrid", "Atlético de Madrid SAD"])
def test_atletico_matches_archive_not_real(query):
    names = {"Real Madrid": "Real Madrid", "Ath Madrid": "Ath Madrid", "Ath Madrid B": "Ath Madrid B"}
    assert _match_team_name(query, names) == wiki.match_team(query, names) == "Ath Madrid"
    assert name_similarity(query, "Ath Madrid") == 1
    assert name_similarity(query, "Real Madrid") == 0


def test_missing_or_ambiguous_atletico_abstains():
    for names in ({"Real": "Real Madrid", "Atlético Madrid B": "Atlético Madrid B"},
                  {"Ath Madrid": "Ath Madrid", "Atlético Madrid": "Atlético Madrid"}):
        assert _match_team_name("Atl Madrid", names) is None
        assert wiki.match_team("Atl Madrid", names) is None


@pytest.mark.parametrize("reserve", ["Atl Madrid B", "Atl Madrid U19", "Atl Madrid (K)", "Atl Madrid C"])
def test_madrid_squads_do_not_cross(reserve):
    assert name_similarity("Atl Madrid", reserve) == 0
    assert name_similarity("Real Madrid", "Real Madrid B") == 0
    assert madrid_team_identity("Real Madrid Castilla") == madrid_team_identity("Real Madrid II")
    assert _match_team_name(reserve, {"Atl Madrid": 1, "Real Madrid": 1}) is None


@pytest.mark.parametrize("query", ["Madrid", "Atletico", "Madrid CFF"])
def test_ambiguous_madrid_cannot_enter_fuzzy_fallback(query):
    names = {"Real Madrid": "Real Madrid", "Ath Madrid": "Ath Madrid"}
    assert _match_team_name(query, names) is None
    assert wiki.match_team(query, names) is None
