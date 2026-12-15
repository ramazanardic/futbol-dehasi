from datetime import date
import pytest

pytest.importorskip("bs4")
from scripts.pt_u23_sources import parse_433, parse_kodata  # noqa: E402
from scripts.archive_youth_staging_audit import audit  # noqa: E402

A = '''<a class="fixture" data-status="FINISHED" href="/jogo/11/">
<time datetime="2026-12-09T19:00:00+00:00">19:00</time>
<span class="team-name">Felgueiras sub-23</span><span class="team-name">Penafiel sub-23</span>
<span class="goal-home">4</span><span class="goal-away">0</span></a>'''
B = '''<section><h2>Wednesday, 09 December 2026</h2>
<a class="result-row" href="/results/22">
<div class="result-team"><strong>FC Felgueiras U23</strong></div>
<div class="result-score">4 - 0<div class="result-meta">FT</div></div>
<div class="result-team"><strong>Penafiel U23</strong></div>
</a></section>'''


def test_verified_final_matches_between_providers():
    a, b = parse_433(A), parse_kodata(B)
    assert len(a) == len(b) == 1
    assert a[0]["home"] == b[0]["home"] == "Felgueiras U23"
    assert a[0]["source_url"] != b[0]["source_url"]
    result = audit(a + b, [], date(2026, 12, 15))
    assert result["accepted_fixture_counts"] == {"PT_U23": 1}
    assert not audit(a + b, [], date(2026, 12, 9))["accepted_fixture_counts"]
    assert not audit(a + parse_kodata(B.replace("4 - 0", "2 - 0")), [], date(2026, 12, 15))["accepted_fixture_counts"]


def test_skips_non_final_wrong_age_unknown_team_and_untrusted_url():
    assert not parse_433(A.replace("FINISHED", "SCHEDULED"))
    assert not parse_433(A.replace("Penafiel sub-23", "Penafiel Feminino sub-23"))
    assert not parse_kodata(B.replace(">FT<", ">AET<"))
    assert not parse_kodata(B.replace("Penafiel U23", "Penafiel U19"))
    assert not parse_kodata(B.replace("/results/22", "https://www.example.org/results/22"))
