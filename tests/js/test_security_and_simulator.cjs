"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const http = require("node:http");

const rootDir = path.resolve(__dirname, "..", "..");
const { app, hostnameOf, bridgeErrorMessage } = require(path.join(rootDir, "server.js"));
const dc = require(path.join(rootDir, "terminal", "dixon_coles.js"));

function listenEphemeral(expressApp) {
  return new Promise((resolve, reject) => {
    const srv = http.createServer(expressApp);
    srv.on("error", reject);
    srv.listen(0, "127.0.0.1", () => {
      const addr = srv.address();
      resolve({ server: srv, baseUrl: `http://127.0.0.1:${addr.port}` });
    });
  });
}

test("server.js sets security headers and serves /health and /terminal/dixon_coles.js", async () => {
  const { server, baseUrl } = await listenEphemeral(app);
  try {
    const res = await fetch(`${baseUrl}/health`);
    assert.equal(res.status, 200);
    assert.equal(res.headers.get("x-content-type-options"), "nosniff");
    assert.equal(res.headers.get("referrer-policy"), "no-referrer");
    assert.equal(res.headers.get("cross-origin-resource-policy"), "same-origin");
    const csp = res.headers.get("content-security-policy") || "";
    assert.ok(csp.includes("default-src 'self'"));
    assert.ok(csp.includes("connect-src 'self' https://raw.githubusercontent.com"));
    assert.ok(csp.includes("object-src 'none'"));
    const body = await res.json();
    assert.equal(body.ok, true);
    assert.equal(body.service, "quantfoot-dashboard");

    const dcRes = await fetch(`${baseUrl}/terminal/dixon_coles.js`);
    assert.equal(dcRes.status, 200);
    const dcJs = await dcRes.text();
    assert.ok(dcJs.includes("dixonColesModel"));

    const missing = await fetch(`${baseUrl}/terminal/archive/nonexistent.json`);
    assert.equal(missing.status, 404);

    const arena18 = await fetch(`${baseUrl}/terminal/archive/arena-2026-11-18.json`);
    assert.equal(arena18.status, 200);
    const arena18Body = await arena18.json();
    assert.equal(arena18Body.date, "2026-11-18");

    const arena24 = await fetch(`${baseUrl}/terminal/archive/arena-2026-11-24.json`);
    assert.equal(arena24.status, 200);
    const arenaBody = await arena24.json();
    assert.equal(arenaBody.date, "2026-11-24");
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
});

function getWithHost(baseUrl, pathname, host) {
  const url = new URL(pathname, baseUrl);
  return new Promise((resolve, reject) => {
    const req = http.request(
      { hostname: url.hostname, port: url.port, path: url.pathname, method: "GET", headers: { Host: host } },
      (res) => {
        res.resume();
        res.on("end", () => resolve(res.statusCode));
      }
    );
    req.on("error", reject);
    req.end();
  });
}

test("server.js rejects foreign Host headers while bound to loopback (DNS rebinding)", async () => {
  assert.equal(hostnameOf("localhost:3000"), "localhost");
  assert.equal(hostnameOf("[::1]:3000"), "[::1]");
  assert.equal(hostnameOf("Evil.Example"), "evil.example");
  const { server, baseUrl } = await listenEphemeral(app);
  try {
    assert.equal(await getWithHost(baseUrl, "/health", "evil.example:3000"), 403);
    assert.equal(await getWithHost(baseUrl, "/api/open-matchday/leagues", "attacker.test"), 403);
    assert.equal(await getWithHost(baseUrl, "/health", "localhost:3000"), 200);
    assert.equal(await getWithHost(baseUrl, "/health", "127.0.0.1"), 200);
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
});

test("bridge errors return the engine's JSON message but never a raw traceback", () => {
  assert.equal(bridgeErrorMessage(new Error("exit 1"), '{"error":"invalid league code"}'), "invalid league code");
  const crash = bridgeErrorMessage(new Error('Traceback (most recent call last):\n  File "/home/x/src/a.py"'), "");
  assert.equal(crash, "Prediction engine error");
  const killed = Object.assign(new Error("killed"), { killed: true });
  assert.equal(bridgeErrorMessage(killed, "not json"), "Prediction engine timed out");
});

test("docs/index.html single-escapes resTxt and escapes dynamic fields", () => {
  const html = fs.readFileSync(path.join(rootDir, "docs", "index.html"), "utf8");
  const briefFn = html.slice(html.indexOf("function fmtSideBrief"), html.indexOf("function archiveTime"));
  assert.ok(!briefFn.includes("esc("), "fmtSideBrief should return plain text so esc(resTxt) does not double-escape");
  assert.ok(html.includes("esc(resTxt)"));
  assert.ok(html.includes("esc(s.market)"));
  assert.ok(html.includes("esc(s.selection)"));
  assert.ok(html.includes("fmtNum(s.odds, 2)"));
  assert.ok(html.includes("esc(r.home.points)"));
  assert.ok(html.includes("esc(r.away.points)"));
});

test("Dixon-Coles simulator normalizes probabilities to 1 and shifts low-score draws", () => {
  const indep = dc.dixonColesModel(1.4, 1.1, { rho: 0 });
  const corr = dc.dixonColesModel(1.4, 1.1);

  assert.equal(corr.rho, -0.1);

  const sumMass = corr.allScores.reduce((acc, s) => acc + s.p, 0);
  assert.ok(Math.abs(sumMass - 1.0) < 1e-12, `Expected unit mass, got ${sumMass}`);

  const findSel = (res, name) => res.selections.find((s) => s.name === name).p;
  const p1x2 = findSel(corr, "MS 1") + findSel(corr, "MS X") + findSel(corr, "MS 2");
  assert.ok(Math.abs(p1x2 - 1.0) < 1e-12);

  // Negative rho increases 0-0 and 1-1 probabilities relative to independent Poisson
  const scoreP = (res, h, a) => res.allScores.find((s) => s.h === h && s.a === a).p;
  assert.ok(scoreP(corr, 0, 0) > scoreP(indep, 0, 0));
  assert.ok(scoreP(corr, 1, 1) > scoreP(indep, 1, 1));
  assert.ok(scoreP(corr, 1, 0) < scoreP(indep, 1, 0));
  assert.ok(scoreP(corr, 0, 1) < scoreP(indep, 0, 1));

  // Double chance identities hold exactly
  assert.ok(Math.abs(findSel(corr, "ÇŞ 1X") - (findSel(corr, "MS 1") + findSel(corr, "MS X"))) < 1e-12);
  assert.ok(Math.abs(findSel(corr, "ÇŞ 12") - (findSel(corr, "MS 1") + findSel(corr, "MS 2"))) < 1e-12);
  assert.ok(Math.abs(findSel(corr, "ÇŞ X2") - (findSel(corr, "MS X") + findSel(corr, "MS 2"))) < 1e-12);
});

test("Dixon-Coles simulator handles boundary xG values cleanly without negative probabilities", () => {
  for (const [h, a] of [[0, 0], [0, 2.5], [10, 10], [9.5, 0.2]]) {
    const res = dc.dixonColesModel(h, a);
    const total = res.allScores.reduce((acc, s) => acc + s.p, 0);
    assert.ok(Math.abs(total - 1.0) < 1e-9, `Boundary (${h},${a}) mass=${total}`);
    assert.ok(res.allScores.every((s) => s.p >= 0 && Number.isFinite(s.p)));
    assert.ok(res.selections.every((s) => s.p >= 0 && s.p <= 1 && Number.isFinite(s.p)));
  }
});

test("Pro Match Forecaster fuses lineup impact, ClubElo, and Power-devigged sharp odds via Log-Pool", () => {
  const fair = dc.devigPower([1.70, 3.85, 5.10]);
  assert.ok(Math.abs(fair.reduce((a, b) => a + b, 0) - 1.0) < 1e-10);
  assert.ok(fair[0] > fair[1] && fair[1] > fair[2]);

  const res = dc.proMatchForecast({
    homeXg: 1.85,
    awayXg: 1.05,
    homeLineupPct: -8,
    awayLineupPct: 5,
    homeElo: 1960,
    awayElo: 1840,
    sharpOdds1x2: [1.75, 3.80, 4.90],
    marketWeight: 0.45,
  });
  assert.ok(Math.abs(res.fused1x2.reduce((a, b) => a + b, 0) - 1.0) < 1e-9);
  assert.ok(res.fused1x2[0] > res.fused1x2[2]);
  assert.equal(res.matrix5x5.length, 5);
  assert.equal(res.matrix5x5[0].length, 5);
  assert.ok(res.uncertainty.confidence >= 0 && res.uncertainty.confidence <= 1);
  assert.ok(["Yüksek Güven", "Orta Güven", "Yüksek Belirsizlik"].includes(res.uncertainty.tier));
});

test("POST /api/predict returns Pro ensemble forecast and rejects bad inputs cleanly", async () => {
  const { server, baseUrl } = await listenEphemeral(app);
  try {
    const okResp = await fetch(`${baseUrl}/api/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        home: "Arsenal",
        away: "Chelsea",
        home_xg: 1.85,
        away_xg: 1.05,
        home_elo: 1980,
        away_elo: 1860,
        sharp_1x2_odds: [1.72, 3.85, 4.90],
        market_weight: 0.45,
      }),
    });
    assert.equal(okResp.status, 200);
    const data = await okResp.json();
    assert.equal(data.match, "Arsenal - Chelsea");
    assert.ok(data.calibrated_1x2.home > data.calibrated_1x2.away);
    assert.ok(data.model_components.dixon_coles_1x2);
    assert.ok(data.model_components.bivariate_poisson_1x2);
    assert.ok(data.xpts.home > data.xpts.away);
    assert.equal(data.markets.matrix_5x5.length, 5);

    const badResp = await fetch(`${baseUrl}/api/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ home: "", away: "Chelsea", home_xg: -5, away_xg: 1 }),
    });
    assert.equal(badResp.status, 400);

    const badDate = await fetch(`${baseUrl}/api/live-fixtures?date=not-a-date`);
    assert.equal(badDate.status, 400);

    const impossibleDate = await fetch(`${baseUrl}/api/live-fixtures?date=2026-02-31`);
    assert.equal(impossibleDate.status, 400);

    const badLeague = await fetch(`${baseUrl}/api/open-matchday/forecast?league=../../etc/passwd`);
    assert.equal(badLeague.status, 400);

    const badLimit = await fetch(`${baseUrl}/api/open-matchday/forecast?league=TUR_1_super-lig&limit=999`);
    assert.equal(badLimit.status, 400);

    for (const badPayload of [
      { home: "Arsenal", away: "Chelsea", home_xg: "NaN", away_xg: 1.05 },
      { home: "Arsenal", away: "Chelsea", home_xg: 1.85, away_xg: "Infinity" },
      { home: "Arsenal", away: "Chelsea", home_xg: 1.85, away_xg: 1.05, home_elo: "NaN" },
      { home: "Arsenal", away: "Chelsea", home_xg: 1.85, away_xg: 1.05, sharp_1x2_odds: ["NaN", 3.5, 4.2] },
    ]) {
      const r = await fetch(`${baseUrl}/api/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(badPayload),
      });
      assert.equal(r.status, 400);
    }

    const clvResp = await fetch(`${baseUrl}/api/calibration-loop`);
    assert.equal(clvResp.status, 200);
    const clvData = await clvResp.json();
    assert.equal(typeof clvData.total_records, "number");
    assert.equal(typeof clvData.settled_count, "number");
    assert.equal(typeof clvData.active_temperature, "number");
    assert.equal(typeof clvData.active_weights, "object");

    for (const mod of ["parsers.js", "ensemble_views.js", "pro_simulator.js", "web_news.js"]) {
      const mResp = await fetch(`${baseUrl}/terminal/modules/${mod}`);
      assert.equal(mResp.status, 200, `Expected 200 for /terminal/modules/${mod}`);
    }

    const badNews = await fetch(`${baseUrl}/api/web-search`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query: "ab" }),
    });
    assert.equal(badNews.status, 400);
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
});

test("dixon_coles.js rejects non-finite xG inputs cleanly and supports custom maxGoals", () => {
  assert.throws(() => dc.proMatchForecast({ homeXg: NaN, awayXg: 1.2 }), RangeError);
  assert.throws(() => dc.proMatchForecast({ homeXg: 1.5, awayXg: Infinity }), RangeError);
  assert.throws(() => dc.proMatchForecast({ homeXg: -0.5, awayXg: 1.2 }), RangeError);
  const fast = dc.dixonColesModel(1.5, 1.1, { maxGoals: 8 });
  const mass = fast.allScores.reduce((acc, s) => acc + s.p, 0);
  assert.ok(Math.abs(mass - 1.0) < 1e-12);
});



test("server.js binds to localhost by default and rate-limits /api per client", async () => {
  const src = fs.readFileSync(path.join(rootDir, "server.js"), "utf8");
  assert.ok(src.includes('process.env.HOST || "127.0.0.1"'), "default bind must be localhost");

  const { createRateLimiter } = require(path.join(rootDir, "server.js"));
  const express = require("express");
  const limited = express();
  limited.use("/api", createRateLimiter(2, 60 * 1000));
  limited.get("/api/ping", (_req, res) => res.json({ ok: true }));
  const { server, baseUrl } = await listenEphemeral(limited);
  try {
    assert.equal((await fetch(`${baseUrl}/api/ping`)).status, 200);
    assert.equal((await fetch(`${baseUrl}/api/ping`)).status, 200);
    const third = await fetch(`${baseUrl}/api/ping`);
    assert.equal(third.status, 429);
    assert.ok(Number(third.headers.get("retry-after")) > 0);
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
});
