"""Geçici: toplanan Polymarket maçlarının fiyatlarını Data API /v2/prices-history ile yeniden çeker (salt okunur)."""
import argparse, concurrent.futures as cf, datetime as dt, gzip, json, time
import requests
from requests.adapters import HTTPAdapter

D = "https://data-api.polymarket.com/v2/prices-history"
OFFSETS = (-1440, -360, -180, -60, -30, -15, -5)

def session():
    s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (QuantFoot research)"
    s.mount("https://", HTTPAdapter(pool_connections=32, pool_maxsize=32)); return s

def get(s, params):
    for i in range(5):
        try:
            r = s.get(D, params=params, timeout=30)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(2 * (i + 1)); continue
            return r.json() if r.ok else {"_status": r.status_code, "_text": r.text[:200]}
        except Exception as e:
            time.sleep(2 * (i + 1)); err = repr(e)
    return {"_hata": "tekrar bitti"}

def points(s, tok, ko):
    js = get(s, {"token_id": tok, "start": ko - 26 * 3600, "end": ko + 1})
    rows = js.get("data") if isinstance(js, dict) else None
    if not isinstance(rows, list):
        return {"_hata": str(js)[:200]}
    pts = sorted((float(p["timestamp"]), float(p["price"]), int(p.get("resolution_seconds") or 0)) for p in rows
                 if isinstance(p, dict) and p.get("timestamp") is not None and p.get("price") is not None)
    pts = [p for p in pts if p[0] <= ko and 0.0 < p[1] < 1.0]
    out = {"_cozunurluk": max((p[2] for p in pts), default=None), "_n": len(pts)}
    for off in OFFSETS:
        target = ko + off * 60
        prior = [p for p in pts if p[0] <= target]
        if prior and target - prior[-1][0] <= max(1800, abs(off) * 60 * 0.25, prior[-1][2]):
            out[str(off)] = round(prior[-1][1], 4)
            out[f"{off}_yas_dk"] = round((target - prior[-1][0]) / 60.0, 1)
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--girdi"); ap.add_argument("--cikti")
    ap.add_argument("--parca", type=int, default=0); ap.add_argument("--parca-sayisi", type=int, default=1)
    ap.add_argument("--isci", type=int, default=12); a = ap.parse_args()
    rows = [json.loads(l) for l in gzip.open(a.girdi, "rt")]
    rows = [r for i, r in enumerate(rows) if i % a.parca_sayisi == a.parca]
    s = session()
    def work(r):
        ko = int(dt.datetime.fromisoformat(r["kickoff_utc"]).timestamp())
        r["fiyat"] = {k: points(s, t, ko) for k, t in r["tokens"].items()}
        return r
    with gzip.open(a.cikti, "wt") as fd, cf.ThreadPoolExecutor(a.isci) as ex:
        for i, r in enumerate(ex.map(work, rows), 1):
            fd.write(json.dumps(r, ensure_ascii=False) + "\n")
            if i % 500 == 0:
                print(i, len(rows), flush=True)
    print("bitti", len(rows))

if __name__ == "__main__":
    main()
