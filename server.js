const express = require("express");
const path = require("path");
const { execFile } = require("child_process");
const archiveSources = require("./terminal/archive-sources.json");
const {
  validateSearchIntelInput,
  classifyGeminiError,
  runSearchGrounding,
} = require("./lib/gemini_search");

const app = express();
const PORT = Number(process.env.PORT) || 3000;
const HOST = "0.0.0.0";

const rootDir = path.resolve(__dirname);
const docsDir = path.join(rootDir, "docs");
const terminalDir = path.join(rootDir, "terminal");
const bridgeScript = path.join(rootDir, "scripts", "api_bridge.py");

const liveCache = new Map();
const LIVE_CACHE_TTL_MS = 3 * 60 * 1000;
const LIVE_CACHE_MAX_ENTRIES = 64;

function setBoundedCache(cache, key, value, maxEntries, ttlMs) {
  const now = Date.now();
  if (cache.has(key)) cache.delete(key);
  cache.set(key, { at: now, data: value });
  for (const [k, entry] of cache) {
    if (now - entry.at >= ttlMs) cache.delete(k);
  }
  while (cache.size > maxEntries) {
    const oldestKey = cache.keys().next().value;
    cache.delete(oldestKey);
  }
}

function runPythonBridge(args, stdinText, timeoutMs = 15000) {
  return new Promise((resolve, reject) => {
    const child = execFile(
      "python3",
      [bridgeScript, ...args],
      {
        cwd: rootDir,
        timeout: timeoutMs,
        maxBuffer: 4 * 1024 * 1024,
        env: { ...process.env, PYTHONPATH: path.join(rootDir, "src") },
      },
      (err, stdout, stderr) => {
        if (err) {
          let msg = stderr || err.message || "Prediction engine error";
          try {
            const parsed = JSON.parse(stdout || "{}");
            if (parsed.error) msg = parsed.error;
          } catch {}
          reject(new Error(msg));
          return;
        }
        try {
          resolve(JSON.parse(stdout));
        } catch {
          reject(new Error("Invalid JSON returned from prediction engine"));
        }
      }
    );
    if (stdinText !== undefined && stdinText !== null) {
      child.stdin.end(String(stdinText));
    } else {
      child.stdin.end();
    }
  });
}

app.disable("x-powered-by");
app.use(express.json({ limit: "64kb" }));

app.use((_req, res, next) => {
  res.setHeader("X-Content-Type-Options", "nosniff");
  res.setHeader("Referrer-Policy", "no-referrer");
  res.setHeader("Permissions-Policy", "geolocation=(), microphone=(), camera=()");
  res.setHeader("Cross-Origin-Resource-Policy", "same-origin");
  res.setHeader(
    "Content-Security-Policy",
    "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self' https://raw.githubusercontent.com; object-src 'none'; base-uri 'self'"
  );
  next();
});

app.get("/health", (_req, res) => {
  res.json({ ok: true, service: "quantfoot-dashboard" });
});

app.post("/api/predict", async (req, res) => {
  try {
    const body = req.body && typeof req.body === "object" ? req.body : {};
    const result = await runPythonBridge(["predict"], JSON.stringify(body), 10000);
    res.json(result);
  } catch (err) {
    res.status(400).json({ error: err.message || "Prediction failed" });
  }
});

app.get("/api/live-fixtures", async (req, res) => {
  const rawDate = typeof req.query.date === "string" ? req.query.date.trim() : "";
  if (rawDate) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(rawDate)) {
      res.status(400).json({ error: "Invalid date format (expected YYYY-MM-DD)" });
      return;
    }
    const parsedDate = new Date(`${rawDate}T00:00:00Z`);
    if (!Number.isFinite(parsedDate.getTime()) || parsedDate.toISOString().slice(0, 10) !== rawDate) {
      res.status(400).json({ error: "Invalid calendar date" });
      return;
    }
  }
  const cacheKey = rawDate || "today";
  const cached = liveCache.get(cacheKey);
  if (cached && Date.now() - cached.at < LIVE_CACHE_TTL_MS) {
    res.json({ ...cached.data, cached: true });
    return;
  }
  try {
    const args = rawDate ? ["live-fixtures", rawDate] : ["live-fixtures"];
    const data = await runPythonBridge(args, "", 25000);
    setBoundedCache(liveCache, cacheKey, data, LIVE_CACHE_MAX_ENTRIES, LIVE_CACHE_TTL_MS);
    res.json({ ...data, cached: false });
  } catch (err) {
    res.status(502).json({ error: err.message || "Live fixtures fetch failed" });
  }
});

const OPEN_MATCHDAY_TTL_MS = 10 * 60 * 1000;
const OPEN_MATCHDAY_MAX_ENTRIES = 160;
const openMatchdayCache = new Map();

app.get("/api/open-matchday/leagues", async (_req, res) => {
  const cached = openMatchdayCache.get("__leagues__");
  if (cached && Date.now() - cached.at < OPEN_MATCHDAY_TTL_MS) {
    res.json({ ...cached.data, cached: true });
    return;
  }
  try {
    const data = await runPythonBridge(["open-matchday-leagues"], "", 20000);
    setBoundedCache(openMatchdayCache, "__leagues__", data, OPEN_MATCHDAY_MAX_ENTRIES, OPEN_MATCHDAY_TTL_MS);
    res.json({ ...data, cached: false });
  } catch (err) {
    res.status(502).json({ error: err.message || "Open-Matchday league catalog fetch failed" });
  }
});

app.get("/api/open-matchday/forecast", async (req, res) => {
  const rawLeague = typeof req.query.league === "string" ? req.query.league.trim() : "TUR_1_super-lig";
  if (!/^[A-Za-z0-9_-]{3,64}$/.test(rawLeague) || rawLeague.includes("..")) {
    res.status(400).json({ error: "Invalid league code format" });
    return;
  }
  const rawLimit = typeof req.query.limit === "string" ? req.query.limit.trim() : "12";
  const parsedLimit = Number.parseInt(rawLimit, 10);
  if (!Number.isInteger(parsedLimit) || parsedLimit < 1 || parsedLimit > 30) {
    res.status(400).json({ error: "Invalid limit (expected integer 1..30)" });
    return;
  }
  const bypassCache = req.query.refresh === "1";
  const cacheKey = `${rawLeague}:${parsedLimit}`;
  const cached = openMatchdayCache.get(cacheKey);
  if (!bypassCache && cached && Date.now() - cached.at < OPEN_MATCHDAY_TTL_MS) {
    res.json({ ...cached.data, cached: true });
    return;
  }
  try {
    const data = await runPythonBridge(
      ["open-matchday-forecast", rawLeague, String(parsedLimit)],
      "",
      35000
    );
    setBoundedCache(openMatchdayCache, cacheKey, data, OPEN_MATCHDAY_MAX_ENTRIES, OPEN_MATCHDAY_TTL_MS);
    res.json({ ...data, cached: false });
  } catch (err) {
    res.status(502).json({ error: err.message || "Open-Matchday league forecast failed" });
  }
});

app.get("/api/open-matchday/backtest", async (req, res) => {
  const rawLeague = typeof req.query.league === "string" ? req.query.league.trim() : "TUR_1_super-lig";
  if (!/^[A-Za-z0-9_-]{3,64}$/.test(rawLeague) || rawLeague.includes("..")) {
    res.status(400).json({ error: "Invalid league code format" });
    return;
  }
  const bypassCache = req.query.refresh === "1";
  const cacheKey = `bt:${rawLeague}`;
  const cached = openMatchdayCache.get(cacheKey);
  if (!bypassCache && cached && Date.now() - cached.at < OPEN_MATCHDAY_TTL_MS) {
    res.json({ ...cached.data, cached: true });
    return;
  }
  try {
    const data = await runPythonBridge(["open-matchday-backtest", rawLeague], "", 45000);
    setBoundedCache(openMatchdayCache, cacheKey, data, OPEN_MATCHDAY_MAX_ENTRIES, OPEN_MATCHDAY_TTL_MS);
    res.json({ ...data, cached: false });
  } catch (err) {
    res.status(502).json({ error: err.message || "Open-Matchday league backtest failed" });
  }
});

app.get("/api/calibration-loop", async (_req, res) => {
  try {
    const data = await runPythonBridge(["calibration-loop"], "", 10000);
    res.json(data);
  } catch (err) {
    res.status(502).json({ error: err.message || "Calibration loop status failed" });
  }
});

const SEARCH_INTEL_TTL_MS = 5 * 60 * 1000;
const SEARCH_INTEL_MAX_ENTRIES = 64;
const searchIntelCache = new Map();

app.post("/api/search-intel", async (req, res) => {
  const validated = validateSearchIntelInput(req.body);
  if (!validated.ok) {
    res.status(400).json({ error: validated.error });
    return;
  }
  const bypassCache = Boolean(req.body && req.body.refresh === true);
  const cached = searchIntelCache.get(validated.cacheKey);
  if (!bypassCache && cached && Date.now() - cached.at < SEARCH_INTEL_TTL_MS) {
    res.json({ ...cached.data, cached: true });
    return;
  }
  try {
    const data = await runSearchGrounding(validated);
    setBoundedCache(searchIntelCache, validated.cacheKey, data, SEARCH_INTEL_MAX_ENTRIES, SEARCH_INTEL_TTL_MS);
    res.json({ ...data, cached: false });
  } catch (err) {
    const classified = classifyGeminiError(err);
    res.status(classified.status).json({ error: classified.error });
  }
});

app.use("/api", (_req, res) => {
  res.status(404).json({ error: "API endpoint not found" });
});

for (const [name, [filename, mime]] of Object.entries(archiveSources)) {
  const resolved = path.resolve(rootDir, filename);
  if (!resolved.startsWith(rootDir + path.sep)) {
    throw new Error(`Invalid archive source path for ${name}`);
  }
  app.get("/terminal/archive/" + name, (_req, res) => {
    res.type(mime).sendFile(resolved);
  });
}

app.use("/terminal", express.static(terminalDir, { extensions: ["html"] }));
app.use(express.static(docsDir, { extensions: ["html"] }));

app.use((_req, res) => {
  res.status(404).type("text").send("Not found");
});

if (require.main === module) {
  app.listen(PORT, HOST, () => {
    console.log(`QuantFoot paneli çalışıyor: http://${HOST}:${PORT}`);
  });
}

module.exports = { app };
