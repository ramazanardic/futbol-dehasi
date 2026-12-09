"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const rootDir = path.resolve(__dirname, "..", "..");
const fc = require(path.join(rootDir, "lib", "firecrawl_search.js"));

test("validateWebSearchInput validates matchups and rejects empty or oversized queries", () => {
  const match = fc.validateWebSearchInput({ home: "Arsenal", away: "Chelsea", league: "Premier League" });
  assert.equal(match.ok, true);
  assert.equal(match.subject, "Arsenal – Chelsea");
  assert.match(match.query, /Arsenal vs Chelsea Premier League/);

  const q = fc.validateWebSearchInput({ query: "Galatasaray sakatlık" });
  assert.equal(q.ok, true);
  assert.equal(q.subject, "Galatasaray sakatlık");

  assert.equal(fc.validateWebSearchInput(null).ok, false);
  assert.equal(fc.validateWebSearchInput({}).ok, false);
  assert.equal(fc.validateWebSearchInput({ query: "ab" }).ok, false);
  assert.equal(fc.validateWebSearchInput({ query: "x".repeat(201) }).ok, false);
  assert.equal(fc.validateWebSearchInput({ home: "A", away: "Chelsea" }).ok, false);
});

test("extractFirecrawlResults handles v1/v2 shapes, deduplicates URLs, and blocks unsafe schemes", () => {
  const v2 = fc.extractFirecrawlResults({
    success: true,
    data: {
      web: [
        { url: "https://www.bbc.com/sport/1", title: "BBC Team News", description: "Saka returns" },
        { url: "https://www.bbc.com/sport/1", title: "Duplicate", description: "Dup" },
        { url: "javascript:alert(1)", title: "XSS" },
        { url: "https://skysports.com/football/2", title: "Sky", description: "Predicted XI" },
      ],
    },
  });
  assert.equal(v2.length, 2);
  assert.equal(v2[0].host, "bbc.com");
  assert.equal(v2[1].host, "skysports.com");

  const v1 = fc.extractFirecrawlResults({
    success: true,
    data: [{ url: "https://example.org/news", title: "Match Preview", snippet: "No new injuries" }],
  });
  assert.equal(v1.length, 1);
  assert.equal(v1[0].snippet, "No new injuries");
});

test("runFirecrawlSearch calls v2/search with Bearer token and fails cleanly when key is missing", async () => {
  const validated = fc.validateWebSearchInput({ home: "Arsenal", away: "Chelsea" });
  await assert.rejects(
    () => fc.runFirecrawlSearch(validated, { apiKey: "" }),
    err => err.code === "FIRECRAWL_API_KEY_MISSING"
  );
  assert.equal(fc.classifyFirecrawlError({ code: "FIRECRAWL_API_KEY_MISSING" }).status, 503);

  await assert.rejects(
    () => fc.runFirecrawlSearch(validated, { apiKey: "••••••••••••" }),
    err => err.code === "FIRECRAWL_API_KEY_INVALID_CHARS"
  );
  assert.equal(fc.classifyFirecrawlError({ code: "FIRECRAWL_API_KEY_INVALID_CHARS" }).status, 502);

  let captured = null;
  const out = await fc.runFirecrawlSearch(validated, {
    apiKey: "fc-test-token",
    async fetchImpl(url, init) {
      captured = { url, init };
      return {
        ok: true,
        status: 200,
        async json() {
          return {
            success: true,
            data: {
              web: [{ url: "https://premierleague.com/match", title: "Team news", description: "All fit" }],
            },
          };
        },
      };
    },
  });
  assert.equal(captured.url, fc.FIRECRAWL_SEARCH_URL);
  assert.equal(captured.init.headers.Authorization, "Bearer fc-test-token");
  assert.equal(out.provider, "Firecrawl");
  assert.equal(out.results.length, 1);
});

test("web_news.js escapes HTML/XSS and blocks javascript: links cleanly", () => {
  const src = ["terminal/modules/parsers.js", "terminal/modules/web_news.js"]
    .map(rel => fs.readFileSync(path.join(rootDir, rel), "utf8"))
    .join("\n");
  const ctx = vm.createContext({ document: { getElementById: () => null }, Intl, Date });
  vm.runInContext(src, ctx);

  const html = ctx.renderWebNewsPayload({
    subject: "<script>alert(1)</script> Arsenal – Chelsea",
    results: [
      { title: "<b>Haber</b>", url: "https://bbc.com/sport", host: "bbc.com", snippet: "<img src=x onerror=alert(1)>" },
      { title: "Bad", url: "javascript:alert(2)", host: "evil", snippet: "nope" },
    ],
    generated_at: "2026-12-09T12:00:00Z",
  });
  assert.ok(!html.includes("<script>"));
  assert.ok(!html.includes("<img"));
  assert.ok(!html.includes("javascript:alert"));
  assert.ok(html.includes('href="https://bbc.com/sport"'));
  assert.ok(html.includes('rel="noopener noreferrer"'));
});
