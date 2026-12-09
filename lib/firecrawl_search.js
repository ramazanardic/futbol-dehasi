"use strict";

const FIRECRAWL_SEARCH_URL = "https://api.firecrawl.dev/v2/search";

function cleanText(value, maxLen) {
  if (typeof value !== "string") return "";
  return value.replace(/[\u0000-\u001F\u007F]+/g, " ").replace(/\s+/g, " ").trim().slice(0, maxLen);
}

function sanitizeHttpUrl(rawUrl) {
  if (typeof rawUrl !== "string") return null;
  const trimmed = rawUrl.trim();
  if (!trimmed) return null;
  try {
    const parsed = new URL(trimmed);
    if (parsed.protocol !== "https:" && parsed.protocol !== "http:") return null;
    return parsed.toString();
  } catch {
    return null;
  }
}

function validateWebSearchInput(body) {
  if (!body || typeof body !== "object" || Array.isArray(body)) {
    return { ok: false, error: "Geçersiz arama isteği." };
  }
  const home = cleanText(body.home, 80);
  const away = cleanText(body.away, 80);
  const league = cleanText(body.league, 80);
  const rawQuery = cleanText(body.query, 200);

  if (home && away) {
    if (home.length < 2 || away.length < 2) {
      return { ok: false, error: "Ev sahibi ve deplasman takım adları en az 2 karakter olmalı." };
    }
    const subject = `${home} – ${away}`;
    const query = [home, "vs", away, league, "injuries team news predicted lineup"]
      .filter(Boolean)
      .join(" ")
      .slice(0, 220);
    const cacheKey = `match:${home.toLowerCase()}|${away.toLowerCase()}|${league.toLowerCase()}`;
    return { ok: true, subject, query, cacheKey };
  }

  if (rawQuery) {
    if (rawQuery.length < 3) {
      return { ok: false, error: "Arama sorgusu en az 3 karakter olmalı." };
    }
    if (typeof body.query === "string" && body.query.trim().length > 200) {
      return { ok: false, error: "Arama sorgusu en fazla 200 karakter olabilir." };
    }
    const query = league ? `${rawQuery} ${league}`.slice(0, 220) : rawQuery;
    const cacheKey = `query:${query.toLowerCase()}`;
    return { ok: true, subject: rawQuery, query, cacheKey };
  }

  return { ok: false, error: "Takım adları veya bir arama sorgusu girilmelidir." };
}

function extractFirecrawlResults(payload) {
  const data = payload?.data;
  const rawList = Array.isArray(data)
    ? data
    : Array.isArray(data?.web)
      ? data.web
      : Array.isArray(data?.news)
        ? data.news
        : [];

  const seen = new Set();
  const items = [];
  for (const row of rawList) {
    if (!row || typeof row !== "object") continue;
    const url = sanitizeHttpUrl(row.url || row.link);
    if (!url || seen.has(url)) continue;
    seen.add(url);
    let host = url;
    try {
      host = new URL(url).hostname.replace(/^www\./, "");
    } catch {}
    const title = cleanText(row.title || "", 160) || host;
    const snippet = cleanText(row.description || row.snippet || row.markdown || "", 260);
    items.push({ title, url, host, snippet });
    if (items.length >= 6) break;
  }
  return items;
}

function classifyFirecrawlError(err) {
  const status = Number(err?.status || err?.statusCode || 0);
  if (err?.code === "FIRECRAWL_API_KEY_MISSING") {
    return {
      status: 503,
      error: "Canlı web haberleri için sunucuda FIRECRAWL_API_KEY yapılandırılmamış.",
    };
  }
  if (status === 401 || status === 403) {
    return {
      status: 502,
      error: "Firecrawl API anahtarı doğrulanamadı (401/403). Settings > Secrets panelinden anahtarı kontrol et.",
    };
  }
  if (status === 402 || status === 429) {
    return {
      status: 429,
      error: "Firecrawl API kredi veya hız sınırına ulaşıldı. Bir süre sonra tekrar dene.",
    };
  }
  if (err?.name === "TimeoutError" || err?.name === "AbortError") {
    return {
      status: 504,
      error: "Canlı web araması zaman aşımına uğradı. Lütfen tekrar dene.",
    };
  }
  if (err?.code === "FIRECRAWL_API_KEY_INVALID_CHARS") {
    return {
      status: 502,
      error: "FIRECRAWL_API_KEY geçersiz karakter içeriyor. Settings > Secrets panelinde anahtarın (fc-...) eksiksiz ve temiz kopyalandığını kontrol et.",
    };
  }
  const causeCode = err?.cause?.code ? ` ${err.cause.code}` : "";
  const detail = status ? ` (HTTP ${status})` : err?.name ? ` (${err.name}${causeCode})` : "";
  return {
    status: 502,
    error: `Canlı web haberleri şu anda alınamadı${detail}. Lütfen tekrar dene.`,
  };
}

function normalizeApiKey(raw) {
  let key = String(raw || "").trim();
  if ((key.startsWith('"') && key.endsWith('"')) || (key.startsWith("'") && key.endsWith("'"))) {
    key = key.slice(1, -1).trim();
  }
  key = key.replace(/^Bearer\s+/i, "").replace(/[\r\n\t]+/g, "").trim();
  return key;
}

async function runFirecrawlSearch(validated, options = {}) {
  const apiKey = normalizeApiKey(
    options.apiKey !== undefined ? options.apiKey : process.env.FIRECRAWL_API_KEY
  );

  if (!apiKey) {
    const missing = new Error("FIRECRAWL_API_KEY is not configured");
    missing.code = "FIRECRAWL_API_KEY_MISSING";
    throw missing;
  }
  if (!/^[\x21-\x7E]+$/.test(apiKey)) {
    const badChars = new Error("FIRECRAWL_API_KEY contains non-ASCII characters");
    badChars.code = "FIRECRAWL_API_KEY_INVALID_CHARS";
    throw badChars;
  }

  const fetchFn = options.fetchImpl || globalThis.fetch;
  const resp = await fetchFn(FIRECRAWL_SEARCH_URL, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      query: validated.query,
      limit: 5,
    }),
    signal: AbortSignal.timeout(15000),
  });

  const body = await resp.json().catch(() => ({}));
  if (!resp.ok || body?.success === false) {
    const err = new Error(body?.error || `Firecrawl HTTP ${resp.status}`);
    err.status = resp.status;
    throw err;
  }

  const results = extractFirecrawlResults(body);
  return {
    provider: "Firecrawl",
    subject: validated.subject,
    query: validated.query,
    results,
    generated_at: new Date().toISOString(),
  };
}

module.exports = {
  FIRECRAWL_SEARCH_URL,
  validateWebSearchInput,
  sanitizeHttpUrl,
  extractFirecrawlResults,
  classifyFirecrawlError,
  runFirecrawlSearch,
};
