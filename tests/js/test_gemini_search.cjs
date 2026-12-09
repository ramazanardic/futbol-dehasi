"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const rootDir = path.resolve(__dirname, "..", "..");
const gs = require(path.join(rootDir, "lib", "gemini_search.js"));

test("validateSearchIntelInput validates matchup, query, and rejects invalid/oversized payloads", () => {
  const matchOk = gs.validateSearchIntelInput({
    home: "Arsenal",
    away: "Chelsea",
    league: "Premier League",
    date: "2026-12-09",
  });
  assert.equal(matchOk.ok, true);
  assert.equal(matchOk.subject, "Arsenal – Chelsea");
  assert.match(matchOk.prompt, /Arsenal vs Chelsea/);
  assert.match(matchOk.prompt, /Premier League/);

  const queryOk = gs.validateSearchIntelInput({ query: "Galatasaray Fenerbahçe sakatlıklar" });
  assert.equal(queryOk.ok, true);
  assert.equal(queryOk.subject, "Galatasaray Fenerbahçe sakatlıklar");

  assert.equal(gs.validateSearchIntelInput(null).ok, false);
  assert.equal(gs.validateSearchIntelInput({}).ok, false);
  assert.equal(gs.validateSearchIntelInput({ query: "ab" }).ok, false);
  assert.equal(gs.validateSearchIntelInput({ query: "a".repeat(301) }).ok, false);
  assert.equal(gs.validateSearchIntelInput({ home: "A", away: "Chelsea" }).ok, false);
  assert.equal(gs.validateSearchIntelInput({ home: "Arsenal", away: "Chelsea", date: "2026/12/09" }).ok, false);
});

test("extractGroundingSources deduplicates valid HTTP(S) citations and blocks javascript: URLs", () => {
  const fakeResponse = {
    candidates: [
      {
        groundingMetadata: {
          webSearchQueries: ["Arsenal Chelsea injuries", "Arsenal Chelsea injuries", "Arsenal predicted XI"],
          groundingChunks: [
            { web: { uri: "https://www.bbc.com/sport/football/123", title: "BBC Sport" } },
            { web: { uri: "https://www.bbc.com/sport/football/123", title: "BBC Duplicate" } },
            { web: { uri: "javascript:alert(1)", title: "Evil XSS" } },
            { web: { uri: "data:text/html,<h1>x</h1>", title: "Data URI" } },
            { web: { uri: "https://www.skysports.com/football/news", title: "Sky Sports" } },
          ],
        },
      },
    ],
  };
  const { sources, searchQueries } = gs.extractGroundingSources(fakeResponse);
  assert.equal(sources.length, 2);
  assert.equal(sources[0].url, "https://www.bbc.com/sport/football/123");
  assert.equal(sources[0].title, "BBC Sport");
  assert.equal(sources[1].url, "https://www.skysports.com/football/news");
  assert.deepEqual(searchQueries, ["Arsenal Chelsea injuries", "Arsenal predicted XI"]);
});

test("runSearchGrounding calls gemini-4-hydrogen with googleSearch tool and fails cleanly without key", async () => {
  const validated = gs.validateSearchIntelInput({ home: "Arsenal", away: "Chelsea" });
  assert.equal(validated.ok, true);

  await assert.rejects(
    () => gs.runSearchGrounding(validated, { apiKey: "" }),
    err => err.code === "GEMINI_API_KEY_MISSING"
  );

  const missingClassified = gs.classifyGeminiError({ code: "GEMINI_API_KEY_MISSING" });
  assert.equal(missingClassified.status, 503);
  assert.match(missingClassified.error, /Settings > Secrets/);

  let capturedReq = null;
  const mockClient = {
    models: {
      async generateContent(req) {
        capturedReq = req;
        return {
          text: "### Sakatlık ve Cezalılar\n- **Bukayo Saka** kadroda.",
          candidates: [
            {
              groundingMetadata: {
                webSearchQueries: ["Arsenal Chelsea team news"],
                groundingChunks: [
                  { web: { uri: "https://www.premierleague.com/news/1", title: "Premier League" } },
                ],
              },
            },
          ],
        };
      },
    },
  };

  const out = await gs.runSearchGrounding(validated, { client: mockClient });
  assert.equal(capturedReq.model, "gemini-4-hydrogen");
  assert.deepEqual(capturedReq.config.tools, [{ googleSearch: {} }]);
  assert.equal(out.model, "gemini-4-hydrogen");
  assert.equal(out.subject, "Arsenal – Chelsea");
  assert.equal(out.sources.length, 1);
  assert.equal(out.sources[0].url, "https://www.premierleague.com/news/1");
  assert.deepEqual(out.search_queries, ["Arsenal Chelsea team news"]);
});

test("live_intel.js escapes HTML/XSS in summaries and rejects unsafe citation URLs", () => {
  const src = [
    "terminal/modules/parsers.js",
    "terminal/modules/live_intel.js",
  ]
    .map(rel => fs.readFileSync(path.join(rootDir, rel), "utf8"))
    .join("\n");
  const ctx = vm.createContext({
    document: { getElementById: () => null },
    Intl,
    Date,
  });
  vm.runInContext(src, ctx);

  const html = ctx.renderIntelPayload({
    model: "gemini-4-hydrogen",
    subject: "<script>alert(1)</script> Arsenal – Chelsea",
    summary: "### Sakatlıklar\n- **Oyuncu** <img src=x onerror=alert(1)>",
    sources: [
      { title: "Güvenli", url: "https://example.com/news" },
      { title: "Kötü", url: "javascript:alert(2)" },
    ],
    search_queries: ["Arsenal <svg/onload=alert(3)>"],
    generated_at: "2026-12-09T12:00:00Z",
  });

  assert.ok(!html.includes("<script>"));
  assert.ok(!html.includes("<img"));
  assert.ok(!html.includes("javascript:alert"));
  assert.ok(html.includes('href="https://example.com/news"'));
  assert.ok(html.includes('rel="noopener noreferrer"'));
  assert.ok(html.includes("<strong>Oyuncu</strong>"));
});
