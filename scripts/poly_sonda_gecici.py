"""Geçici: Polymarket Gamma /sports ve seri/etiket uç noktalarının ham yanıtını döker (salt okunur)."""
import gzip, json, sys, requests
G = "https://gamma-api.polymarket.com"
s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (QuantFoot research)"
out = {}
out["sports"] = s.get(f"{G}/sports", timeout=30).json()
out["tags_sample"] = {}
for tid in ["1", "100639", "100350", "82", "306", "1234", "864", "517", "28"]:
    r = s.get(f"{G}/tags/{tid}", timeout=30)
    out["tags_sample"][tid] = r.json() if r.ok else r.status_code
def ev(params):
    r = s.get(f"{G}/events", params=params, timeout=60)
    try:
        js = r.json()
    except ValueError:
        return {"status": r.status_code}
    return [{"title": e.get("title"), "slug": e.get("slug"), "seriesSlug": e.get("seriesSlug"), "gameStartTime": e.get("gameStartTime"),
             "endDate": e.get("endDate"), "tags": [t.get("slug") for t in e.get("tags") or []]} for e in js] if isinstance(js, list) else js
out["by_tag_id_100350"] = ev({"tag_id": "100350", "active": "true", "closed": "false", "limit": 100})
out["by_slug_soccer_window"] = ev({"tag_slug": "soccer", "active": "true", "closed": "false", "limit": 100,
                                   "end_date_min": "2026-12-17T18:00:00Z", "end_date_max": "2026-12-25T00:00:00Z"})
series = [r.get("series") for r in out["sports"] if isinstance(r, dict) and r.get("series")]
out["by_series"] = {str(sid): ev({"series_id": sid, "active": "true", "closed": "false", "limit": 20}) for sid in series[:12]}
with gzip.open(sys.argv[1], "wt") as fd:
    json.dump(out, fd, ensure_ascii=False)
print("ok", len(out["sports"]))
