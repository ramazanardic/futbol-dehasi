"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const http = require("node:http");

const rootDir = path.resolve(__dirname, "..", "..");
const { app } = require(path.join(rootDir, "server.js"));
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
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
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
