"""Geçici: futbol listeleyen diğer ücretsiz tahmin piyasası API'lerini salt okunur yoklar."""
import json, sys, requests
s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (QuantFoot research)"
def get(url, params=None):
    try:
        r = s.get(url, params=params or {}, timeout=40)
        try:
            js = r.json()
        except ValueError:
            js = r.text[:300]
        return r.status_code, js
    except Exception as e:
        return None, repr(e)
out = {}
# Manifold (oyun parası)
M = "https://api.manifold.markets/v0"
man = {}
for term in ["premier league", "champions league", "la liga", "serie a", "bundesliga", "super lig", "vs"]:
    st, js = get(f"{M}/search-markets", {"term": term, "limit": 100, "sort": "most-popular"})
    if isinstance(js, list):
        rows = [{"q": m.get("question"), "vol": m.get("volume"), "bettors": m.get("uniqueBettorCount"),
                 "closed": m.get("isResolved"), "type": m.get("outcomeType"), "close": m.get("closeTime")} for m in js]
        man[term] = {"status": st, "n": len(js), "ornek": rows[:15]}
    else:
        man[term] = {"status": st, "yanit": str(js)[:300]}
for slug in ["soccer", "football-soccer", "premier-league", "english-premier-league"]:
    man["grup_" + slug] = {"status": get(f"{M}/group/{slug}")[0]}
out["manifold"] = man
# SX Bet (borsa; okunur API)
X = "https://api.sx.bet"
sx = {}
for path, p in [("/sports", None), ("/leagues/active", {"sportId": 5}), ("/markets/active", {"sportIds": 5}),
                ("/trades", {"sportXeventId": "", "pageSize": 5}), ("/summary/sport", None)]:
    st, js = get(X + path, p)
    txt = json.dumps(js)[:1500] if not isinstance(js, str) else js[:300]
    sx[path] = {"status": st, "yanit": txt}
st, js = get(X + "/markets/active", {"sportIds": 5})
try:
    mk = js["data"]["markets"]; sx["futbol_market_sayisi"] = len(mk)
    sx["ligler"] = sorted({m.get("leagueLabel") for m in mk})[:80]
    hashes = ",".join(m["marketHash"] for m in mk[:20])
    st2, js2 = get(X + "/orders", {"marketHashes": hashes})
    sx["emir_ornek"] = json.dumps(js2)[:1500]
except Exception as e:
    sx["hata"] = repr(e)
out["sxbet"] = sx
# Kalshi futbol serileri
K = "https://api.elections.kalshi.com/trade-api/v2"
st, js = get(f"{K}/series", {"category": "Sports"})
try:
    ser = js.get("series") or []
    socc = [x for x in ser if any(w in (str(x.get("title", "")) + str(x.get("tags", ""))).lower() for w in ["soccer", "football", "premier", "liga", "champions", "serie", "bundesliga", "mls", "uefa"])]
    out["kalshi"] = {"status": st, "spor_seri": len(ser), "futbol": [[x.get("ticker"), x.get("title")] for x in socc][:150]}
except Exception as e:
    out["kalshi"] = {"status": st, "hata": repr(e)}
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
