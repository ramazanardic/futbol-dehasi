"""Geçici: Kalshi büyük lig maç piyasalarından hızlı örnek (salt okunur)."""
import concurrent.futures as cf, datetime as dt, gzip, json, re, sys, time, requests
K = "https://api.elections.kalshi.com/trade-api/v2"
s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (QuantFoot research)"
def get(url, params):
    for i in range(5):
        try:
            r = s.get(url, params=params, timeout=30)
            if r.status_code == 429:
                time.sleep(2 + i * 2); continue
            return r.json()
        except Exception:
            time.sleep(2)
    return None
ser = (get(f"{K}/series", {"category": "Sports"}) or {}).get("series", [])
info = {x["ticker"]: x.get("title") for x in ser}
pick = [t for t in info if t.endswith("GAME") and re.search(r"^KX(EPL|LALIGA|SERIEA|BUNDESLIGA|LIGUE1|UCL|UEL|SUPERLIG|EREDIVISIE|EFLCHAMPIONSHIP|UEFA)GAME$", t)]
print(pick, flush=True)
rows = []
start = int(dt.datetime(2025, 1, 1, tzinfo=dt.timezone.utc).timestamp())
for t in pick:
    cur = None
    for _ in range(40):
        p = {"series_ticker": t, "status": "settled", "limit": 1000, "min_close_ts": start}
        if cur: p["cursor"] = cur
        d = get(f"{K}/markets", p)
        if not d: break
        for m in d.get("markets") or []:
            rows.append({"series": t, "series_title": info.get(t), **{k: m.get(k) for k in ("ticker", "event_ticker", "title", "yes_sub_title", "result", "close_time", "expected_expiration_time", "occurrence_datetime", "volume", "open_time")}})
        cur = d.get("cursor")
        if not cur: break
    print(t, len(rows), flush=True)
def iso(v):
    try: return dt.datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except Exception: return None
def candles(r):
    ref = iso(r.get("occurrence_datetime")) or iso(r.get("expected_expiration_time"))
    if not ref: return r
    e = int(ref.timestamp())
    d = get(f"{K}/series/{r['series']}/markets/{r['ticker']}/candlesticks", {"start_ts": e - 36*3600, "end_ts": e + 4*3600, "period_interval": 60})
    cs = (d or {}).get("candlesticks") or []
    def g(c, k):
        x = c.get(k) or {}
        return x.get("close_dollars") or x.get("close")
    r["mum"] = [{"t": c.get("end_period_ts"), "bid": g(c, "yes_bid"), "ask": g(c, "yes_ask"), "p": g(c, "price"), "v": c.get("volume")} for c in cs]
    return r
with cf.ThreadPoolExecutor(max_workers=8) as ex:
    rows = list(ex.map(candles, rows))
with gzip.open(sys.argv[1], "wt") as fd:
    for r in rows: fd.write(json.dumps(r) + "\n")
print(len(rows))
