from quantfoot.data.oddsmath import _norm_team
from quantfoot.data.match_dossier import _norm
from quantfoot.data.protected_team_names import milan_team_identity
from quantfoot.data.takim_karantina import anahtar


def test_non_decomposing_letters_are_folded_not_deleted():
    # eskiden ø, ł, đ, ß, æ silinip "bod glimt", "wisa krakow" oluyordu (denetim Y22)
    pairs = [("Bodø/Glimt", "Bodo/Glimt"), ("Wisła Kraków", "Wisla Krakow"), ("Preußen Münster", "Preussen Munster"),
             ("FC Nordsjælland", "Nordsjaelland"), ("Inđija", "FK Indija"), ("Breiðablik", "Breidablik")]
    for a, b in pairs:
        assert _norm_team(a) == _norm_team(b), (a, b)
        assert _norm(a) == _norm(b), (a, b)
    assert anahtar("Tromsø IL") == "tromso il"


def test_identity_helpers_keep_working():
    assert milan_team_identity("Internazionale Milano") == ("inter milan", "first")
