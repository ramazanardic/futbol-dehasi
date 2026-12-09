"use strict";

const MODEL_ID = "gemini-4-hydrogen";

const SYSTEM_INSTRUCTION = [
  "Sen QuantFoot Pro futbol analiz terminali için çalışan, güncel web verilerine dayalı bir maç istihbarat analistisin.",
  "Sadece Google Arama sonuçlarından doğruladığın güncel bilgileri Türkçe ve kısa maddeler halinde özetle.",
  "Kesin olmayan veya doğrulanamayan bilgileri 'Doğrulanamadı' diye açıkça belirt; asla skor, sakatlık veya kadro uydurma.",
  "Yanıtı şu 4 kısa başlık altında topla: 1) Sakatlık ve Cezalılar, 2) Muhtemel Kadro / Taktik, 3) Son Form ve Fikstür Yoğunluğu, 4) Maç Önü Kritik Notlar.",
  "Yanıtı 220 kelimeyi aşmayacak şekilde öz ve net tut.",
].join(" ");

function cleanString(value, maxLen) {
  if (typeof value !== "string") return "";
  return value.replace(/[\u0000-\u001F\u007F]+/g, " ").replace(/\s+/g, " ").trim().slice(0, maxLen);
}

function validateSearchIntelInput(body) {
  if (!body || typeof body !== "object" || Array.isArray(body)) {
    return { ok: false, error: "Geçersiz istek gövdesi." };
  }

  const rawQuery = cleanString(body.query, 320);
  const home = cleanString(body.home, 80);
  const away = cleanString(body.away, 80);
  const league = cleanString(body.league, 80);
  const date = cleanString(body.date, 32);

  if (date && !/^\d{4}-\d{2}-\d{2}$/.test(date)) {
    return { ok: false, error: "Geçersiz tarih biçimi (YYYY-AA-GG beklenir)." };
  }

  if (home && away) {
    if (home.length < 2 || away.length < 2) {
      return { ok: false, error: "Ev sahibi ve deplasman takım adları en az 2 karakter olmalı." };
    }
    const subject = `${home} – ${away}`;
    const prompt = buildMatchIntelPrompt({ home, away, league, date });
    const cacheKey = `match:${home.toLowerCase()}|${away.toLowerCase()}|${league.toLowerCase()}|${date}`;
    return { ok: true, subject, prompt, cacheKey };
  }

  if (rawQuery) {
    if (rawQuery.length < 3) {
      return { ok: false, error: "Arama sorgusu en az 3 karakter olmalı." };
    }
    if (typeof body.query === "string" && body.query.trim().length > 300) {
      return { ok: false, error: "Arama sorgusu en fazla 300 karakter olabilir." };
    }
    const subject = rawQuery;
    const prompt = buildMatchIntelPrompt({ query: rawQuery, league, date });
    const cacheKey = `query:${rawQuery.toLowerCase()}|${league.toLowerCase()}|${date}`;
    return { ok: true, subject, prompt, cacheKey };
  }

  return { ok: false, error: "Takım adları (ev/deplasman) veya bir maç sorgusu girilmelidir." };
}

function buildMatchIntelPrompt({ home, away, league, date, query }) {
  const parts = [];
  if (home && away) {
    parts.push(`Maç: ${home} vs ${away}`);
  } else if (query) {
    parts.push(`Futbol sorgusu: ${query}`);
  }
  if (league) parts.push(`Lig / Turnuva: ${league}`);
  if (date) parts.push(`Tarih: ${date}`);
  parts.push(
    "Güncel Google Arama verilerini kullanarak bu karşılaşma/takımlar için sakatlıklar, cezalılar, muhtemel ilk 11, son form, fikstür yoğunluğu ve maç önü önemli gelişmeleri özetle."
  );
  return parts.join("\n");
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

function extractGroundingSources(response) {
  const metadata = response?.candidates?.[0]?.groundingMetadata;
  const chunks = Array.isArray(metadata?.groundingChunks) ? metadata.groundingChunks : [];
  const seen = new Set();
  const sources = [];

  for (const chunk of chunks) {
    const web = chunk && typeof chunk === "object" ? chunk.web : null;
    const url = sanitizeHttpUrl(web?.uri);
    if (!url || seen.has(url)) continue;
    seen.add(url);
    const rawTitle = cleanString(web?.title || "", 160);
    let fallbackHost = url;
    try {
      fallbackHost = new URL(url).hostname;
    } catch {}
    sources.push({
      title: rawTitle || fallbackHost,
      url,
    });
  }

  const rawQueries = Array.isArray(metadata?.webSearchQueries) ? metadata.webSearchQueries : [];
  const searchQueries = [...new Set(rawQueries.map(q => cleanString(q, 140)).filter(Boolean))].slice(0, 8);

  return { sources, searchQueries };
}

function classifyGeminiError(err) {
  const status = Number(err?.status || err?.statusCode || 0);
  const rawMsg = String(err?.message || "");
  const upper = rawMsg.toUpperCase();

  if (err?.code === "GEMINI_API_KEY_MISSING") {
    return {
      status: 503,
      error: "Canlı Google Arama istihbaratı için sunucuda GEMINI_API_KEY yapılandırılmamış. Settings > Secrets panelinden API anahtarı ekleyebilirsin.",
    };
  }
  if (status === 403 || upper.includes("PERMISSION_DENIED") || upper.includes("API_KEY_INVALID")) {
    return {
      status: 502,
      error: "Gemini API anahtarı doğrulanamadı (403/Geçersiz Anahtar). Settings > Secrets panelinden anahtarını kontrol et.",
    };
  }
  if (status === 429 || upper.includes("RESOURCE_EXHAUSTED") || upper.includes("QUOTA")) {
    return {
      status: 429,
      error: "Gemini API kota sınırına ulaşıldı (429). Kısa bir süre sonra tekrar deneyebilir veya Settings > Secrets panelinden faturalandırmalı bir anahtar seçebilirsin.",
    };
  }
  if (status === 404 || upper.includes("NOT_FOUND")) {
    return {
      status: 502,
      error: "İstenen Gemini modeli şu anda kullanılamıyor (404).",
    };
  }
  if (status === 400 || upper.includes("INVALID_ARGUMENT")) {
    return {
      status: 400,
      error: "Arama isteği model tarafından işlenemedi. Sorguyu sadeleştirip tekrar dene.",
    };
  }
  return {
    status: 502,
    error: "Canlı Google Arama istihbaratı alınırken geçici bir sunucu hatası oluştu. Lütfen tekrar dene.",
  };
}

let genaiModulePromise = null;
async function loadGenAiSdk() {
  if (!genaiModulePromise) {
    genaiModulePromise = import("@google/genai");
  }
  return genaiModulePromise;
}

async function createGeminiClient(apiKey) {
  const { GoogleGenAI } = await loadGenAiSdk();
  return new GoogleGenAI({
    apiKey,
    httpOptions: {
      headers: {
        "User-Agent": "aistudio-build",
      },
    },
  });
}

function isRetryableError(err) {
  const status = Number(err?.status || err?.statusCode || 0);
  if (status >= 500 && status < 600) return true;
  const code = String(err?.code || "").toUpperCase();
  return ["ECONNRESET", "ETIMEDOUT", "EAI_AGAIN", "UND_ERR_CONNECT_TIMEOUT"].includes(code);
}

async function runSearchGrounding(validatedInput, options = {}) {
  const apiKey = options.apiKey !== undefined ? options.apiKey : process.env.GEMINI_API_KEY;
  const client = options.client || null;

  if (!client && (!apiKey || !String(apiKey).trim())) {
    const missingErr = new Error("GEMINI_API_KEY is not configured");
    missingErr.code = "GEMINI_API_KEY_MISSING";
    throw missingErr;
  }

  const ai = client || (await createGeminiClient(String(apiKey).trim()));
  const requestPayload = {
    model: MODEL_ID,
    contents: validatedInput.prompt,
    config: {
      systemInstruction: SYSTEM_INSTRUCTION,
      tools: [{ googleSearch: {} }],
    },
  };

  let response;
  let lastErr;
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      response = await ai.models.generateContent(requestPayload);
      lastErr = null;
      break;
    } catch (err) {
      lastErr = err;
      if (attempt === 0 && isRetryableError(err)) {
        await new Promise(resolve => setTimeout(resolve, 600));
        continue;
      }
      throw err;
    }
  }
  if (lastErr) throw lastErr;

  const summary = typeof response?.text === "string" ? response.text.trim() : "";
  const { sources, searchQueries } = extractGroundingSources(response);

  return {
    model: MODEL_ID,
    subject: validatedInput.subject,
    summary: summary || "Bu karşılaşma için güncel web özeti üretilemedi.",
    sources,
    search_queries: searchQueries,
    generated_at: new Date().toISOString(),
  };
}

module.exports = {
  MODEL_ID,
  SYSTEM_INSTRUCTION,
  validateSearchIntelInput,
  buildMatchIntelPrompt,
  sanitizeHttpUrl,
  extractGroundingSources,
  classifyGeminiError,
  runSearchGrounding,
};
