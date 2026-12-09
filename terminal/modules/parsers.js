"use strict";

/* QuantFoot Terminal — Shared Formatters, CSV & Timestamp Parsers */

const get = id => document.getElementById(id);
const format = new Intl.NumberFormat("tr-TR", {maximumFractionDigits: 2});
const whole = new Intl.NumberFormat("tr-TR");
const escapeHtml = value => String(value ?? "").replace(/[&<>"']/g, char =>
  ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"})[char]);
const num = value => {
  if (!["string", "number"].includes(typeof value) || String(value).trim() === "") return null;
  const parsed = Number(String(value).replace(",", "."));
  return Number.isFinite(parsed) ? parsed : null;
};
const probability = value => {
  const p = num(value);
  return p !== null && p >= 0 && p <= 1 ? p : null;
};
const outcomeTriplet = values => {
  if (!Array.isArray(values) || values.length !== 3) return [];
  const probs = values.map(probability);
  return probs.every(p => p !== null) && Math.abs(probs.reduce((a,b) => a + b, 0) - 1) <= 0.002 ? probs : [];
};
const pct = value => value == null ? "—" : "%" + format.format(value * 100);
const display = value => value == null ? "—" : format.format(value);
const safeArray = value => Array.isArray(value) ? value : [];
const timeFormat = new Intl.DateTimeFormat("tr-TR", {timeZone:"Europe/Istanbul", hour:"2-digit", minute:"2-digit"});
const aiNames = {chatgbttahmin:"ChatGPT", claudetahmin:"Claude", geminitahmin:"Gemini", antigravitytahmin:"Antigravity", grokbottahmin:"Grok Bot"};
const familyPrefixes = [
  ["İY/MS", "İY/MS"], ["MS ", "Maç sonucu"], ["ÇŞ ", "Çifte şans"], ["KG", "Karşılıklı gol"],
  ["İY KG", "İY karşılıklı gol"], ["2Y KG", "2Y karşılıklı gol"], ["İY ", "İlk yarı"], ["2Y ", "İkinci yarı"],
  ["Ev ", "Ev sahibi golleri"], ["Dep ", "Deplasman golleri"], ["Hnd", "Handikap"], ["Fark ", "Handikap"],
  ["İlk Gol", "İlk gol"], ["Son Gol", "İlk gol"], ["Tek", "Tek/Çift"], ["Çift", "Tek/Çift"]
];

function csvRows(text) {
  const rows = [];
  let row = [], cell = "", quoted = false;
  const source = text.replace(/^\uFEFF/, "");
  for (let index = 0; index < source.length; index++) {
    const char = source[index];
    if (quoted) {
      if (char !== '"') cell += char;
      else if (source[index + 1] === '"') { cell += '"'; index++; }
      else quoted = false;
    } else if (char === '"' && cell === "") quoted = true;
    else if (char === ",") { row.push(cell); cell = ""; }
    else if (char === "\r" || char === "\n") {
      row.push(cell); rows.push(row); row = []; cell = "";
      if (char === "\r" && source[index + 1] === "\n") index++;
    } else cell += char;
  }
  if (quoted) throw new Error("CSV’de kapanmamış bir tırnak var.");
  if (row.length || cell) rows.push([...row, cell]);
  return rows.filter(line => line.some(value => value.trim() !== ""));
}

function parseCsv(text, required, allowEmpty = false) {
  const [headers, ...rows] = csvRows(text);
  if (!headers || !required.every(key => headers.includes(key))) {
    throw new Error("Bu dosyanın sütunları beklenen QuantFoot biçimiyle uyuşmuyor.");
  }
  if (new Set(headers.map(h => h.trim().toLowerCase())).size !== headers.length) {
    throw new Error("CSV’de tekrar eden sütun başlığı var.");
  }
  if (!allowEmpty && rows.length === 0) throw new Error("Dosyada kayıt yok.");
  if (rows.some(row => row.length !== headers.length)) throw new Error("CSV’de sütun sayısı uyuşmayan satır var.");
  return rows.map(row => Object.fromEntries(headers.map((key, index) => [key, row[index]])));
}

function marketFamily(name) {
  const n = String(name ?? "").replace(/^DEĞİL\(/, "").trim();
  if (n.startsWith("İY/MS")) return "İY/MS";
  if (n.includes("&")) return "Kombine (A & B)";
  if (["En Çok Gol","Her İki Yarıyı Kazanır","En Az Bir Yarıyı Kazanır","İki Yarıda Gol"].some(part => n.includes(part))) return "Yarı özel";
  if (n === "İki Yarıda KG Var") return "Yarı karşılıklı gol";
  if (/^(?:İY |2Y )?Skor /.test(n)) return "Doğru skor";
  if (n.includes("Kart")) return "Kart";
  if (n.includes("Korner")) return n.startsWith("İY ") ? "İY korner" : "Korner";
  const known = familyPrefixes.find(([prefix]) => n.startsWith(prefix));
  if (known) return known[1];
  if (/^\d/.test(n) && /Alt|Üst/.test(n)) return "Alt/Üst";
  return n.includes("Gol") ? "Gol aralığı" : "Diğer";
}

function topFamilies(options) {
  const winners = new Map();
  for (const selection of options) {
    if (selection.p === null) continue;
    const current = winners.get(selection.family);
    if (!current || selection.p > current.p) winners.set(selection.family, selection);
  }
  return [...winners.values()].sort((a,b) => b.p - a.p).slice(0,5);
}

function legacyTop(text) {
  return String(text || "").split(" · ").flatMap(part => {
    const result = part.match(/^(.*?)\s*%([\d,.]+)$/);
    const p = result ? probability(num(result[2]) / 100) : null;
    if (!result || p === null || num(result[2]) === null) return [];
    return [{name:result[1], family:marketFamily(result[1]), p}];
  });
}

function zonedTimestamp(value) {
  const text = typeof value === "string" ? value.trim() : "";
  const m = text.match(/^(\d{4}-\d{2}-\d{2})T(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d(?:\.\d+)?)?(?:Z|[+-](?:0\d|1[0-3]):[0-5]\d|[+-]14:00)$/i);
  if (!m) return null;
  const day = new Date(m[1] + "T00:00:00Z");
  if (!Number.isFinite(day.getTime()) || day.toISOString().slice(0,10) !== m[1]) return null;
  const stamp = Date.parse(text);
  return Number.isFinite(stamp) ? stamp : null;
}

function kickoffFromCsv(date, hour, kickoffIso) {
  const explicit = zonedTimestamp(kickoffIso);
  if (explicit !== null) return explicit;
  // Some old exports included a naive display timestamp. Only that legacy form
  // may fall back to the declared Istanbul calendar date and time.
  if (kickoffIso && !/^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}(?::\d{2})?$/.test(kickoffIso)) return null;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !/^(?:[01]\d|2[0-3]):[0-5]\d$/.test(hour)) {
    return null;
  }
  return zonedTimestamp(date + "T" + hour + ":00+03:00");
}

function fixtureResearchKey(row) {
  if (!row || row.code == null) return null;
  const stamp = zonedTimestamp(row.kickoff_iso || row.kickoff_utc);
  if (stamp === null) return null;
  const normalize = v => typeof v === "string" ? v.normalize("NFKC").trim().replace(/\s+/g," ").toLocaleLowerCase("tr-TR") : "";
  const pair = typeof row.match === "string" ? row.match.split(" - ").map(normalize) : [];
  const explicit = [normalize(row.home), normalize(row.away)];
  const teams = explicit.every(Boolean) ? explicit : pair;
  if (teams.length !== 2 || !teams.every(Boolean)
      || (explicit.some(Boolean) && !explicit.every(Boolean))
      || (pair.length && (pair.length !== 2 || pair.some((name,i) => name !== teams[i])))) return null;
  return JSON.stringify([String(row.code), stamp, ...teams]);
}

function parseSharpTriple(text) {
  const raw = String(text || "").trim();
  if (!raw) return null;
  const parts = raw.split(/[/;\s]+/).filter(Boolean).map(num);
  if (parts.length !== 3 || parts.some(v => v === null || v <= 1.0)) return false;
  return parts;
}
