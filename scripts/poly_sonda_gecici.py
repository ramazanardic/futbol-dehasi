"""Geçici: kapanmış Polymarket marketlerinde fiyat geçmişi uç noktalarını dener (salt okunur)."""
import datetime as dt, json, sys, requests
C = "https://clob.polymarket.com"; G = "https://gamma-api.polymarket.com"; D = "https://data-api.polymarket.com"
s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (QuantFoot research)"
def get(url, params):
    try:
        r = s.get(url, params=params, timeout=40)
        try:
            js = r.json()
        except ValueError:
            js = r.text[:300]
        if isinstance(js, dict) and isinstance(js.get("history"), list):
            h = js["history"]; js = {"n": len(h), "ilk": h[:2], "son": h[-2:]}
        elif isinstance(js, list):
            js = {"n": len(js), "ilk": js[:2]}
        return {"status": r.status_code, "yanit": js}
    except Exception as e:
        return {"hata": repr(e)}
out = []
for p in json.load(open("arastirma_cikti/fiyat_sonda_girdi.json")):
    ko = int(dt.datetime.fromisoformat(p["ko"]).timestamp()); t = p["tok"]
    rec = {"slug": p["slug"], "ko": p["ko"]}
    rec["ts_f5"] = get(f"{C}/prices-history", {"market": t, "startTs": ko - 26*3600, "endTs": ko, "fidelity": 5})
    rec["ts_f60"] = get(f"{C}/prices-history", {"market": t, "startTs": ko - 26*3600, "endTs": ko, "fidelity": 60})
    rec["ts_f1_6h"] = get(f"{C}/prices-history", {"market": t, "startTs": ko - 6*3600, "endTs": ko, "fidelity": 1})
    rec["max_f60"] = get(f"{C}/prices-history", {"market": t, "interval": "max", "fidelity": 60})
    rec["max_f720"] = get(f"{C}/prices-history", {"market": t, "interval": "max", "fidelity": 720})
    rec["all"] = get(f"{C}/prices-history", {"market": t, "interval": "all"})
    rec["1w"] = get(f"{C}/prices-history", {"market": t, "interval": "1w", "fidelity": 5})
    m = get(f"{G}/markets", {"clob_token_ids": t})
    rec["gamma_market"] = m
    try:
        r = s.get(f"{G}/markets", params={"clob_token_ids": t}, timeout=40).json()
        cid = r[0].get("conditionId")
        rec["cid"] = cid
        rec["trades"] = get(f"{D}/trades", {"market": cid, "limit": 500, "takerOnly": "false"})
        rec["trades_ts"] = get(f"{D}/trades", {"market": cid, "limit": 500, "end": ko, "start": ko - 6*3600})
    except Exception as e:
        rec["cid_hata"] = repr(e)
    out.append(rec)
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False, default=str)
print(json.dumps(out, ensure_ascii=False, default=str)[:6000])
