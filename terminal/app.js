"use strict";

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
const state = {matches:[], page:0, arena:[]};
const pageSize = 20;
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

function parseBulletin(text) {
  if (/^\s*[\[{]/.test(text)) {
    const data = JSON.parse(text);
    if (!Array.isArray(data?.matches)) throw new Error("JSON’da maç listesi bulunamadı.");
    if (data.matches.some(m => !m || typeof m !== "object" || !m.home || !m.away || m.code == null)) {
      throw new Error("Bülten en az bir eksik maç kaydı içeriyor.");
    }
    const deepRows = new Map();
    const ambiguous = new Set();
    for (const row of safeArray(data.deep_research)) {
      const key = fixtureResearchKey(row);
      if (key === null) continue;
      if (deepRows.has(key)) ambiguous.add(key);
      else deepRows.set(key,row);
    }
    for (const key of ambiguous) deepRows.delete(key);
    return data.matches.filter(m=>m.price_tier !== "ozel_bahis").map(m => {
      const selections = safeArray(m.selections).filter(s => s && s.name);
      const keyOf = row => row.key == null || row.key === "" ? null : String(row.key);
      const indexRows = (rows, signature) => {
        const first = new Map(), conflicts = new Set(), names = new Set();
        for (const row of rows) {
          const key = keyOf(row);
          if (key === null) continue;
          if (!first.has(key)) { first.set(key, row); continue; }
          const prior = first.get(key);
          if (signature(prior) !== signature(row)) {
            conflicts.add(key);
            names.add(prior.name || prior.selection);
            names.add(row.name || row.selection);
          }
        }
        return {first, conflicts, names};
      };
      const signature = row => JSON.stringify([
        String(row.name || row.selection), probability(row.fair_prob), num(row.odds)
      ]);
      const priced = indexRows(selections, signature);
      const offered = (Array.isArray(m.offered_selections) ? m.offered_selections : selections)
        .filter(o => o && (o.name || o.selection));
      const offers = indexRows(offered, signature);
      const ambiguousKeys = new Set([...priced.conflicts, ...offers.conflicts]);
      const ambiguousNames = new Set([...priced.names, ...offers.names]);
      for (const row of [...offered, ...selections]) {
        if (ambiguousKeys.has(keyOf(row))) ambiguousNames.add(row.name || row.selection);
      }
      const selectionsShown = offered.filter(o => {
        const key = keyOf(o);
        return key === null || (!ambiguousKeys.has(key) && offers.first.get(key) === o);
      }).map(o => {
        const s = priced.first.get(keyOf(o)) || o;
        const name = String(s.name || s.selection);
        return {name, family:marketFamily(name), p:probability(s.fair_prob), odds:num(o.odds ?? s.odds)};
      });
      for (const name of safeArray(m.untranslated_selections)) {
        if (typeof name === "string") selectionsShown.push({name, family:"Eşlenemeyen Nesine pazarları", p:null, odds:null});
      }
      const top = Array.isArray(m.en_yuksek_5)
        ? topFamilies(m.en_yuksek_5.filter(s => s && s.name && !ambiguousKeys.has(keyOf(s)) && !ambiguousNames.has(s.name)).map(s => ({name:s.name, family:s.family || marketFamily(s.name), p:probability(s.p)})))
        : [];
      const timestamp = zonedTimestamp(m.kickoff_iso || m.kickoff_utc);
      return {code:String(m.code), name:m.home + " - " + m.away, league:m.league || "Lig belirtilmemiş",
        timestamp:Number.isFinite(timestamp) ? timestamp : null, clock:typeof m.kickoff === "string" ? m.kickoff.slice(-5) : "",
        xg:[num(m.mu_home),num(m.mu_away)], outcome:outcomeTriplet(m.fair_1x2),
        bulletinWarning: [m.fair_1x2 != null && !outcomeTriplet(m.fair_1x2).length ? "Geçersiz 1X2 gizlendi." : "",
          ambiguousKeys.size ? "Çelişen seçimler gizlendi." : ""].filter(Boolean).join(" "), source:m.reference, research:m.research, deep:deepRows.get(fixtureResearchKey(m)),
        steam:safeArray(m.steam_1x2).map(num),
        top:top.length ? top : topFamilies(selectionsShown), adjusted:top.length > 0, other:selectionsShown, complete:true};
    });
  }
  return parseCsv(text, ["tarih","saat","mac","nesine_kodu"]).map(m => ({
    code:m.nesine_kodu, name:m.mac, league:m.lig || "Lig belirtilmemiş", timestamp:kickoffFromCsv(m.tarih,m.saat,m.kickoff_iso),
    clock:m.saat, xg:[num(m.beklenen_gol_ev),num(m.beklenen_gol_dep)], outcome:outcomeTriplet([m.olasilik_1,m.olasilik_X,m.olasilik_2]),
    source:m.fiyat_kaynagi, primary:m.secim_adi || m.ana_secim, primaryP:probability(m.olasilik),
    top:legacyTop(m.en_yuksek_5_olasilik), adjusted:true, other:[], complete:false
  }));
}

function notice(id, message, error = false) {
  const target = get(id + "-notice");
  target.textContent = message;
  target.classList.toggle("error", error);
}

function useMatchSource(text, source, onlyUpcoming = false) {
  const matches = parseBulletin(text);
  state.matches = matches;
  state.page = 0;
  get("bulletin-source").textContent = source;
  get("search").value = "";
  get("status").value = onlyUpcoming ? "upcoming" : "";
  const leagues = [...new Set(matches.map(m => m.league))].sort((a,b) => a.localeCompare(b,"tr"));
  get("league").replaceChildren(new Option("Tüm ligler", ""), ...leagues.map(l => new Option(l, l)));
  notice("bulletin", matches.some(m => m.complete)
    ? "Bülten açıldı. Başlama saati TSİ ile gösterilir. Ayrıntı için maç adına dokun."
    : "Tahmin CSV’si açıldı. Tüm bahis ailelerinin ayrıntıları için nesine_global.json yükle.");
  renderBulletin();
}

function matchStatus(m, now) {
  return m.timestamp === null ? "unknown" : m.timestamp > now ? "upcoming" : "started";
}

function renderBulletin() {
  if (!state.matches.length) {
    get("metrics").hidden = true;
    get("paging").hidden = true;
    get("match-list").innerHTML = '<div class="empty">Yüklediğin maçlar burada görünecek.</div>';
    return;
  }
  const now = Date.now();
  const metrics = [
    ["Bültendeki maç",state.matches.length],
    ["Başlamamış",state.matches.filter(m => matchStatus(m,now) === "upcoming").length],
    ["Araştırma verisi olan",state.matches.filter(m => Boolean(m.deep?.games?.home?.length || m.deep?.games?.away?.length || Object.keys(m.research?.teams || {}).length)).length]
  ];
  get("metrics").hidden = false;
  get("metrics").innerHTML = metrics.map(([label,value]) => '<div class="metric"><strong>' + whole.format(value) + '</strong><span>' + label + '</span></div>').join("");
  const query = get("search").value.trim().toLocaleLowerCase("tr");
  const league = get("league").value, status = get("status").value;
  const filtered = state.matches.map((m,index) => ({...m,index})).filter(m =>
    (!league || m.league === league) && (!status || matchStatus(m,now) === status)
      && (m.name + " " + m.league + " " + m.code).toLocaleLowerCase("tr").includes(query));
  const pages = Math.ceil(filtered.length / pageSize);
  state.page = Math.min(state.page,Math.max(0,pages - 1));
  get("paging").hidden = pages < 2;
  get("prev").disabled = state.page === 0;
  get("next").disabled = state.page + 1 >= pages;
  get("page-count").textContent = (state.page + 1) + " / " + pages;
  if (!filtered.length) {
    get("match-list").innerHTML = '<div class="empty">Bu filtrelere uyan maç bulunamadı.</div>';
    return;
  }
  const rows = filtered.slice(state.page * pageSize, (state.page + 1) * pageSize).map(m => {
    const top = m.top[0];
    const clock = m.timestamp ? timeFormat.format(m.timestamp) : m.clock || "—";
    return '<tr><td class="num">' + escapeHtml(clock) + '<p>' + ({upcoming:"Başlamamış",started:"Başlamış",unknown:"Belirsiz"})[matchStatus(m,now)] + '</p></td>'
      + '<td><button class="match-btn" data-index="' + m.index + '">' + escapeHtml(m.name) + '</button><p>' + escapeHtml(m.league) + '</p></td>'
      + '<td>' + escapeHtml(top?.name || m.primary || "—") + '<p class="listed">' + pct(top?.p ?? m.primaryP) + '</p></td>'
      + '<td class="num">' + m.xg.map(display).join(" / ") + '</td></tr>';
  }).join("");
  get("match-list").innerHTML = '<div class="scroll"><table class="table-bulletin"><thead><tr><th>Saat</th><th>Maç</th><th>Öne çıkan seçim</th><th>Ev / Dep. xG</th></tr></thead><tbody>' + rows + '</tbody></table></div>';
}

function probList(rows) {
  if (!rows.length) return '<p class="muted">Bu dosyada hesaplanmış olasılık bulunmuyor.</p>';
  return '<ol class="prob-list">' + rows.map(row => '<li><div>' + escapeHtml(row.name) + '<br><small>' + escapeHtml(row.family) +
    '</small></div><strong class="num listed">' + pct(row.p) + '</strong><div class="track" aria-hidden="true"><span style="width:' + row.p * 100 + '%"></span></div></li>').join("") + '</ol>';
}

function familyDetails(options, includeOdds = true) {
  const groups = new Map();
  for (const o of options) {
    if (!groups.has(o.family)) groups.set(o.family,[]);
    groups.get(o.family).push(o);
  }
  return [...groups.entries()].map(([family, selections]) =>
    '<details><summary>' + escapeHtml(family) + ' · ' + selections.length + ' seçim</summary><div class="scroll"><table><thead><tr><th>Seçim</th><th>Olasılık</th>' + (includeOdds ? '<th>Nesine oranı</th>' : '') + '</tr></thead><tbody>' +
    selections.sort((a,b) => (b.p ?? -1) - (a.p ?? -1)).map(s => '<tr><td>' + escapeHtml(s.name) + '</td><td class="num">' + pct(s.p) + '</td>' + (includeOdds ? '<td class="num">' + display(s.odds) + '</td>' : '') + '</tr>').join("") +
    '</tbody></table></div></details>').join("");
}

function statValue(value) {
  if (value === null || value === undefined || value === "" || value === "-") return "—";
  return typeof value === "number" ? display(value) : escapeHtml(value);
}

function listStat(value) {
  const entries = safeArray(value).filter(item=>typeof item === "string" && item.trim());
  return entries.length ? "<ul>" + entries.map(item=>"<li>"+escapeHtml(item)+"</li>").join("") + "</ul>" : "—";
}

function teamData(research, deep, side) {
  const team = research.teams?.[side] || {};
  const history = deep.teams?.[side] || {};
  const injuries = [
    ...safeArray(research.absences?.[side]?.players).map(p=>[p?.name,p?.status].filter(Boolean).join(" · ")),
    ...safeArray(research.tm_absences?.[side]?.players).map(p=>[p?.name,p?.reason].filter(Boolean).join(" · ")),
    ...safeArray(team.likely_absent).map(p=>p?.name),
    ...safeArray(team.missing_regulars).map(p=>p?.name),
  ].filter(Boolean);
  const rows = new Map([
    ["Son form",statValue(history.form || team.form)],
    ["Lig sırası",statValue(team.table?.rank)],
    ["Puan",statValue(team.table?.points)],
    ["Dinlenme (gün)",statValue(team.rest_days)],
    ["Geçmiş maç örneklemi",statValue(history.n ?? (safeArray(deep.games?.[side]).length || null))],
    ["Maç başına atılan gol",statValue(history.gf)],
    ["Maç başına yenilen gol",statValue(history.ga)],
    ["İlk yarıda gol atma",pct(probability(history.score1H))],
    ["İkinci yarıda gol atma",pct(probability(history.score2H))],
    ["Karşılıklı gol",pct(probability(history.btts))],
    ["2,5 üst",pct(probability(history.over25))],
    ["Golcü",statValue(team.top_scorer?.name || team.team_stats?.top_scorers?.[0]?.name)],
    ["İlk 11",team.lineup_announced === true ? "Açıklandı" : "—"],
    ["Eksik / şüpheli oyuncular",listStat([...new Set(injuries)])],
    ["Son maçlar",listStat(team.last5)]
  ]);
  return rows;
}

function renderResearch(match) {
  const research = match.research || {}, deep = match.deep || {};
  const home = teamData(research, deep, "home"), away = teamData(research, deep, "away");
  const rows = [...home.entries()].filter(([key,value])=>value !== "—" || away.get(key) !== "—");
  const metrics = rows.length ? '<div class="scroll"><table class="research-table"><thead><tr><th>İstatistik</th><th>Ev sahibi</th><th>Deplasman</th></tr></thead><tbody>' +
    rows.map(([key,value])=>'<tr><th scope="row">'+key+'</th><td>'+value+'</td><td>'+away.get(key)+'</td></tr>').join("") + '</tbody></table></div>'
    : '<p class="muted">Takım istatistiği kaynaklardan doğrulanamadı veya bu dosyada bulunmuyor.</p>';
  const history = safeArray(deep.h2h).length ? deep.h2h : typeof research.h2h === "string" ? [research.h2h] : [];
  const news = [...new Set([...safeArray(research.news), ...safeArray(research.flags), ...safeArray(deep.flags)])];
  const moveLabels = ["MS 1","MS X","MS 2"];
  const movements = safeArray(match.steam).slice(0,3).flatMap((value,index)=>value === null ? [] :
    [moveLabels[index]+" "+(value > 0 ? "+" : "")+format.format(value * 100)+" puan"]);
  const weather = research.weather || deep.weather;
  const weatherParts = weather && typeof weather === "object" ? [
    typeof weather.temp_c === "number" ? display(weather.temp_c)+" °C" : "",
    typeof weather.wind_kmh === "number" ? display(weather.wind_kmh)+" km/sa rüzgâr" : "",
    typeof weather.rain_mm === "number" ? display(weather.rain_mm)+" mm yağış" : "",
    typeof weather.snow_cm === "number" && weather.snow_cm > 0 ? display(weather.snow_cm)+" cm kar" : "",
    typeof weather.flag === "string" ? weather.flag : ""
  ].filter(x=>typeof x === "string" && x) : [];
  const recent = ["home","away"].map(side=>safeArray(deep.games?.[side]).filter(game=>Array.isArray(game?.for) && Array.isArray(game?.against)).slice(-10).reverse().map(game=>{
    const goals = scores=>scores.reduce((total,value)=>total+(num(value) ?? 0),0);
    return [game.date,game.opp || game.opponent,goals(game.for)+"–"+goals(game.against)].filter(Boolean).join(" · ");
  }));
  const evidence = safeArray(deep.legs).filter(item=>item?.name);
  return metrics +
    '<details class="research-block"><summary>Takımların geçmiş skorları</summary><p>Ev sahibi</p>'+listStat(recent[0])+
    '<p>Deplasman</p>'+listStat(recent[1])+'</details>'+
    '<details class="research-block"><summary>İkili geçmiş</summary>'+listStat(history)+'</details>'+
    '<details class="research-block"><summary>Haberler ve risk uyarıları</summary>'+listStat(news)+'</details>'+
    '<details class="research-block"><summary>Oran hareketi</summary>'+listStat(movements)+'</details>'+
    '<details class="research-block"><summary>Hava koşulları</summary>'+listStat(weatherParts)+'</details>'+
    '<details class="research-block"><summary>Geçmişle karşılaştırılan bahisler</summary>'+
    listStat(evidence.map(item=>[item.name,item.verdict].filter(Boolean).join(" · ")))+'</details>'+
    '<p class="research-note">Çizgi, ilgili istatistiğin dosyada bulunmadığını gösterir. İstatistik kapsamı maça ve kaynağa göre değişir.</p>';
}

function openMatch(match) {
  get("dialog-league").textContent = match.league;
  const labels = ["MS 1", "MS X", "MS 2"];
  const outcomes = match.outcome.slice(0,3).map((p,i) => '<span class="tag">' + labels[i] + ' ' + pct(p) + '</span>').join("");
  const topSource = match.adjusted ? "Raporda kayıtlı kalibre olasılıklar." : "Dosyadaki adil piyasa olasılıklarından sıralandı.";
  get("match-detail").innerHTML = '<h2 id="match-title">' + escapeHtml(match.name) + '</h2><p class="muted">' + escapeHtml(match.source || "Kaynak belirtilmemiş") +
    ' · Ev / Dep. xG ' + match.xg.map(display).join(" / ") + '</p>' + (match.bulletinWarning ? '<p class="muted">' + escapeHtml(match.bulletinWarning) + '</p>' : '') +
    '<div class="tags">' + outcomes + '</div>' +
    '<div class="section-tabs" aria-label="Maç ayrıntıları"><button class="btn" id="show-odds" aria-pressed="true">Olasılıklar</button><button class="btn" id="show-stats" aria-pressed="false">İstatistikler</button></div>'+
    '<div class="match-tab" id="match-odds"><h3>En yüksek 5 bahis ailesi</h3>' +
    (match.top.length ? '<p class="subtle">' + topSource + '</p>' : "") + probList(match.top) +
    '<h3 class="section-space">Tüm bahis aileleri</h3>' + (match.other.length ? '<p class="subtle">Ayrıntıda dosyadaki adil piyasa olasılıkları ve kayıtlı oranlar gösterilir.</p>' + familyDetails(match.other) : '<p class="muted">Bu dosyada aile ayrıntıları bulunmuyor.</p>') +
    (match.xg.every(x => x !== null) ? '<button class="btn section-space" id="simulate-match">Bu xG ile simüle et</button>' : "") +
    '</div><div class="match-tab" id="match-stats" hidden><h3>Takım karşılaştırması</h3>' + renderResearch(match) + '</div>';
  for (const side of ["odds","stats"]) {
    get("show-"+side).onclick = () => {
      for (const pane of ["odds","stats"]) {
        get("match-"+pane).hidden = side !== pane;
        get("show-"+pane).setAttribute("aria-pressed",String(side === pane));
      }
    };
  }
  if (get("simulate-match")) get("simulate-match").onclick = () => {
    const [home, ...away] = match.name.split(" - ");
    get("match-dialog").close();
    switchTab("simulation");
    get("home").value = home;
    get("away").value = away.join(" - ") || "Deplasman";
    get("home-xg").value = String(match.xg[0]);
    get("away-xg").value = String(match.xg[1]);
    get("sim-form").requestSubmit();
  };
  get("match-dialog").showModal();
}

function poisson(mean) {
  const values = [Math.exp(-mean)];
  for (let i = 1; i <= 30; i++) values.push(values[i-1] * mean / i);
  return values;
}

function model(homeXg, awayXg) {
  const scores = [];
  const home = poisson(homeXg), away = poisson(awayXg);
  for (const [h,p] of home.entries()) {
    for (const [a,q] of away.entries()) scores.push({h,a,p:p*q});
  }
  const mass = scores.reduce((sum,s) => sum + s.p,0);
  const chance = rule => Math.min(1, scores.reduce((sum,s) => rule(s.h,s.a) ? sum + s.p : sum,0)/mass);
  const selections = [
    ["MS 1","Maç sonucu",chance((h,a) => h>a)], ["MS X","Maç sonucu",chance((h,a) => h===a)], ["MS 2","Maç sonucu",chance((h,a) => h<a)],
    ["KG Var","Karşılıklı gol",chance((h,a) => h>0&&a>0)], ["KG Yok","Karşılıklı gol",chance((h,a) => h===0||a===0)]
  ];
  for (const line of [1.5,2.5,3.5]) {
    const label = format.format(line);
    selections.push([label+" Alt","Alt/Üst",chance((h,a) => h+a<line)], [label+" Üst","Alt/Üst",chance((h,a) => h+a>line)]);
  }
  for (const line of [0.5,1.5,2.5]) {
    const label = format.format(line);
    for (const [team,fn] of [["Ev sahibi", (h,a) => h],["Deplasman",(h,a) => a]]) {
      const family = team + " golleri";
      selections.push([team+" "+label+" Alt",family,chance((h,a)=>fn(h,a)<line)], [team+" "+label+" Üst",family,chance((h,a)=>fn(h,a)>line)]);
    }
  }
  return {selections:selections.map(([name,family,p])=>({name,family,p,odds:null})), scores:scores.sort((a,b)=>b.p-a.p).slice(0,4)};
}

function renderSimulation(event) {
  event.preventDefault();
  const home = get("home").value.trim(), away = get("away").value.trim();
  const a = num(get("home-xg").value), b = num(get("away-xg").value);
  if (!home || !away || [a,b].some(v => v === null || v < 0 || v > 10)) {
    get("sim-message").textContent = "Takım adlarını gir ve her takım için 0 ile 10 arasında bir xG kullan.";
    return;
  }
  get("sim-message").textContent = "";
  const {selections,scores} = model(a,b);
  const scoreTags = scores.filter(s=>s.p>0).map(s => '<span class="tag">' + s.h + "–" + s.a + " · " + pct(s.p) + '</span>').join("");
  get("sim-result").innerHTML = '<h2>' + escapeHtml(home) + ' – ' + escapeHtml(away) + '</h2><p class="muted">Manuel xG · ' +
    display(a) + ' / ' + display(b) + '</p><div class="tags">' + scoreTags + '</div><h3 class="section-space">En yüksek 5 bahis ailesi</h3>' +
    probList(topFamilies(selections)) + '<h3 class="section-space">Hesaplanan tüm seçimler</h3>' + familyDetails(selections, false);
}

function renderCoupons(text, source) {
  const legs = parseCsv(text, ["kupon","kupon_no","mac","secim","nesine_oran"], true);
  const groups = new Map();
  for (const leg of legs) {
    // A coupon can contain matches on different calendar dates.
    const key = JSON.stringify([leg.kupon,leg.kupon_no,zonedTimestamp(leg.decision_utc)]);
    if (!groups.has(key)) groups.set(key,[]);
    groups.get(key).push(leg);
  }
  notice("coupons", source + " · " + groups.size + " kupon · " + legs.length + " bacak");
  get("coupon-list").innerHTML = [...groups.values()].map(lines => {
    const first = lines[0];
    const dates = [...new Set(lines.map(l => l.tarih).filter(Boolean))].sort();
    const dateRange = dates.length > 1 ? dates[0] + " – " + dates.at(-1) : dates[0] || "";
    const rows = lines.map(l => '<tr><td>' + escapeHtml(l.mac) + '<p>' + escapeHtml(l.saat) + '</p></td><td>' + escapeHtml(l.secim_adi || l.secim) +
      '</td><td class="num">' + display(num(l.nesine_oran)) + '</td><td class="num">' + pct(probability(l.olasilik)) + '</td></tr>').join("");
    return '<article class="panel"><div class="panel-head"><h2>' + escapeHtml(first.kupon) + '</h2><span class="source">Kupon ' + escapeHtml(first.kupon_no) + '</span></div>' +
      '<div class="padded"><p class="muted">' + escapeHtml(dateRange) + ' · ' + lines.length + ' bacak</p><div class="tags"><span class="tag">Toplam oran ' +
      display(num(first.kupon_toplam_oran)) + '</span><span class="tag">Tutma olasılığı ' + pct(probability(first.kupon_tutma_olasiligi)) + '</span></div></div>' +
      '<div class="scroll"><table><thead><tr><th>Maç</th><th>Seçim</th><th>Oran</th><th>Olasılık</th></tr></thead><tbody>' + rows + '</tbody></table></div></article>';
  }).join("");
}

function useArena(text, source) {
  const parsed = JSON.parse(text);
  const entries = Array.isArray(parsed) ? parsed : [parsed];
  if (!entries.length || entries.some(d => !d || typeof d.date !== "string" || !d.ais || typeof d.ais !== "object" || Array.isArray(d.ais))) {
    throw new Error("Geçerli bir QuantFoot değerlendirme kaydı bulunamadı.");
  }
  state.arena = entries.sort((a,b) => b.date.localeCompare(a.date));
  get("arena-date").replaceChildren(...state.arena.map((d,i) => new Option(d.date, String(i))));
  get("arena-date").disabled = false;
  notice("arena", source + " · " + state.arena.length + " gün");
  renderArena();
}

function renderArena() {
  const data = state.arena[Number(get("arena-date").value)];
  if (!data) return;
  const rows = Object.entries(aiNames).map(([key, label])=>{
    const stats = data.ais[key] || {};
    const coverage = data.coverage?.[key];
    const total = num(stats.main_picks);
    const hits = num(coverage?.correct ?? stats.hits);
    const wrong = num(coverage?.wrong) ?? (total !== null && hits !== null ? total-hits : null);
    const unresolved = num(coverage?.not_final_or_missing);
    return {label,hits,wrong,unresolved,rate:hits !== null && wrong !== null && hits+wrong > 0 ? hits/(hits+wrong) : null,missing:coverage?.has_prediction_csv === false};
  }).sort((a,b) => (b.rate ?? -1) - (a.rate ?? -1));
  const caption = data.status === "interim" ? "Ara karne · " + String(data.built || "").replace("T"," ").slice(0,16) + " TSİ" : "Günlük değerlendirme";
  get("arena-results").className = "";
  get("arena-results").innerHTML = '<p class="padded muted">' + escapeHtml(caption) + '</p><div class="scroll"><table><thead><tr><th>Yapay zekâ</th><th>Doğru</th><th>Yanlış</th><th>Bekleyen / eksik</th><th>İsabet</th></tr></thead><tbody>' +
    rows.map(r => '<tr><td>' + escapeHtml(r.label) + (r.missing ? '<p>Standart tahmin CSV’si yok</p>' : '') + '</td><td>' +
      display(r.hits) + '</td><td>' + display(r.wrong) + '</td><td>' + display(r.unresolved) + '</td><td class="num listed">' + pct(r.rate) + '</td></tr>').join("") +
    '</tbody></table></div><p class="padded subtle">İsabet yüzdesi, sonucu puanlanan ana tahminler üzerinden hesaplanır.</p>';
}

function switchTab(id) {
  for (const view of document.querySelectorAll(".view")) view.hidden = view.id !== id;
  for (const button of document.querySelectorAll("nav button")) {
    if (button.dataset.tab === id) button.setAttribute("aria-current","page");
    else button.removeAttribute("aria-current");
  }
}

function importFile(id, apply, target) {
  get(id).addEventListener("change", async event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
      if (file.size > 30 * 1024 * 1024) throw new Error("30 MB sınırını aşan dosyaları günlere bölerek yükle.");
      apply(await file.text(),file.name);
    } catch (error) {
      notice(target,error.message,true);
    } finally {
      event.target.value = "";
    }
  });
}

let archiveManifest;
async function archiveText(name) {
  const path = "/terminal/archive/" + name;
  try {
    return await readText(path,"Bu arşiv kaydı bulunamadı.");
  } catch (error) {
    if (localRuntime) throw error;
    // GitHub Pages can only serve static files. Use the same exact allowlist
    // when the archive route is not available on that deployment.
    archiveManifest ??= readText("archive-sources.json","Arşiv listesi bulunamadı.")
      .then(JSON.parse).catch(err => { archiveManifest = undefined; throw err; });
    const manifest = await archiveManifest;
    const source = Object.hasOwn(manifest, name) ? manifest[name]?.[0] : null;
    if (!source) throw error;
    return readText(rawRoot + source,"Bu arşiv kaydı tarayıcıdan erişilebilir değil. Yerel terminali veya dosya yüklemeyi kullan.");
  }
}

function archive(button, load, handler, label, target) {
  get(button).addEventListener("click", async event => {
    const control = event.currentTarget;
    control.disabled = true;
    try {
      handler(await load(),label);
    } catch (error) {
      notice(target,error.message,true);
    } finally {
      control.disabled = false;
    }
  });
}

document.querySelectorAll("nav button").forEach(button => button.onclick = () => switchTab(button.dataset.tab));
for (const name of ["search","league","status"]) {
  get(name).addEventListener(name === "search" ? "input" : "change",()=>{state.page=0;renderBulletin()});
}
get("next").onclick = ()=>{state.page++;renderBulletin()};
get("prev").onclick = ()=>{state.page--;renderBulletin()};
get("close-dialog").onclick = ()=>get("match-dialog").close();
get("match-list").addEventListener("click", event => {
  const button = event.target.closest("button[data-index]");
  if (button) openMatch(state.matches[Number(button.dataset.index)]);
});
get("sim-form").addEventListener("submit",renderSimulation);
get("arena-date").addEventListener("change",renderArena);
get("local-date").textContent = new Intl.DateTimeFormat("tr-TR",{dateStyle:"full",timeZone:"Europe/Istanbul"}).format(new Date()) + " · TSİ";
importFile("bulletin-file",useMatchSource,"bulletin");
importFile("coupons-file",renderCoupons,"coupons");
importFile("arena-file",useArena,"arena");
archive("load-arena",async ()=>{
  const days = ["2026-11-20","2026-11-21","2026-11-22"];
  const results = await Promise.allSettled(days.map(day=>archiveText("arena-" + day + ".json")
    .then(JSON.parse).then(value=>{
      if (value?.date !== day || !value.ais || typeof value.ais !== "object" || Array.isArray(value.ais)) {
        throw new Error("Karne tarihi veya biçimi geçersiz.");
      }
      return value;
    })));
  const entries = results.filter(result=>result.status === "fulfilled").map(result=>result.value);
  if (!entries.length) throw new Error("20–22 Kasım değerlendirme kayıtları açılamadı.");
  return JSON.stringify(entries);
},useArena,"Ortak değerlendirme arşivi (20–22 Kasım)","arena");
renderBulletin();

const repo = "ramazanardic/futbol-dehasi";
const rawRoot = "https://raw.githubusercontent.com/" + repo + "/main/";
const localRuntime = location.hostname === "127.0.0.1";
if (localRuntime) {
  const localArchiveText = name => readText("/terminal/archive/" + name,
    "Yerel arşiv kaydı bulunamadı. CSV dosyasını elle açabilirsin.");
  archive("load-archive",()=>localArchiveText("tahmin-2026-11-21.csv"),useMatchSource,"21 Kasım 2026 · ChatGPT arşivi","bulletin");
  archive("load-coupons",()=>localArchiveText("kupon-2026-11-21.csv"),renderCoupons,
    "21 Kasım 2026 · Geçmiş kuponlar, güncel öneri değil","coupons");
}
let tracking = false;

function currentDay() {
  const parts = new Intl.DateTimeFormat("en-CA", {
    timeZone:"Europe/Istanbul",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hourCycle:"h23"
  }).formatToParts().reduce((result, {type,value})=>({...result,[type]:value}),{});
  const utc = Date.UTC(+parts.year,+parts.month-1,+parts.day-(+parts.hour<7 ? 1 : 0));
  return new Date(utc).toISOString().slice(0,10);
}

function selectedDay() {
  const day = get("engine-date").value;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(day)) throw new Error("Önce bahis gününü seç.");
  return day;
}

function engineStatus(text, error = false) {
  get("engine-status").textContent = text;
  get("engine-status").classList.toggle("info", !error);
}

async function readText(url, missing) {
  let response;
  try {
    response = await fetch(url,{cache:"no-store"});
  } catch {
    throw new Error("Veri kaynağına bağlanılamadı.");
  }
  if (!response.ok) throw new Error(response.status === 404 ? missing : "Veri kaynağı şu anda yanıt vermiyor.");
  return response.text();
}

function fromGithub(button, path, handler, target) {
  get(button).addEventListener("click", async event => {
    const control = event.currentTarget;
    control.disabled = true;
    try {
      const day = selectedDay();
      handler(await readText(rawRoot + path(day),"GitHub dosyası erişilebilir değil. Yetkili hesabınla indirip buradan açabilir veya yerel terminali kullanabilirsin."),day + " · GitHub main");
    } catch (error) {
      notice(target,error.message,true);
    } finally {
      control.disabled = false;
    }
  });
}

async function loadLocalBulletin(day, freshOutputs = null) {
  const unavailable = [];
  const fresh = key => freshOutputs === null || freshOutputs.includes(key);
  const base = "/api/reports/" + day;
  if (!fresh("bulten")) return;
  const text = await readText(base + "/bulten","Bu güne ait bülten kaydı bulunamadı. Derin araştırmayı başlatabilirsin.");
  const bundle = JSON.parse(text);
  const download = get("download-research");
  download.hidden = true;
  get("family-report").hidden = true;
  try {
    if (!fresh("derin")) throw new Error("Bu çalışmada yeni derin araştırma dosyası oluşmadı.");
    bundle.deep_research = JSON.parse(await readText(base + "/derin","Derin araştırma dosyası yok."));
    if (!Array.isArray(bundle.deep_research)) throw new Error("Derin araştırma dosyasının biçimi geçersiz.");
    if (fresh("aile")) {
      const family = await readText(base + "/aile","Bahis aileleri raporu bulunamadı.").catch(()=>null);
      if (family && family.trim()) {
        get("family-report").href = base + "/aile";
        get("family-report").download = day + "_bahis_aileleri.md";
        get("family-report").hidden = false;
      } else {
        unavailable.push("aile");
      }
    }
    download.onclick = () => {
      const url = URL.createObjectURL(new Blob([JSON.stringify(bundle)],{type:"application/json"}));
      const link = document.createElement("a");
      link.href = url;
      link.download = day + "_quantfoot_arastirma.json";
      link.click();
      setTimeout(()=>URL.revokeObjectURL(url),1000);
    };
    download.hidden = false;
  } catch (error) {
    get("family-report").hidden = true;
    if (fresh("derin")) unavailable.push("derin");
  }
  useMatchSource(JSON.stringify(bundle),day + " · Yerel QuantFoot",day === currentDay());
  return unavailable;
}

async function statusFromEngine() {
  const payload = await readText("/api/terminal","Yerel QuantFoot motoru bulunamadı.");
  return JSON.parse(payload);
}

function engineBusy(busy) {
  for (const id of ["start-analysis","start-coupon","start-check","today-matches"]) get(id).disabled = busy;
}

async function watchRun() {
  if (tracking) return;
  tracking = true;
  engineBusy(true);
  try {
    let snapshot = (await statusFromEngine()).run;
    while (snapshot.state === "running") {
      const progress = get("engine-progress");
      if (snapshot.progress) {
        const [done,total] = snapshot.progress;
        progress.max = total;
        progress.value = done;
        progress.hidden = false;
        engineStatus(snapshot.stage + " · " + done + "/" + total + " maç tarandı");
      } else {
        progress.hidden = true;
        engineStatus(snapshot.date + " · " + snapshot.stage + " sürüyor.");
      }
      await new Promise(resolve=>setTimeout(resolve,1600));
      snapshot = (await statusFromEngine()).run;
    }
    if (snapshot.state === "error") {
      throw new Error("QuantFoot işlemi tamamlanamadı. Yerel terminaldeki hata kaydını kontrol et.");
    }
    if (["finished", "partial"].includes(snapshot.state)) {
      const outputs = safeArray(snapshot.outputs);
      const invalid = [];
      const names = {bulten:"bülten", tahmin:"tahmin", derin:"derin araştırma", aile:"bahis aileleri", kupon:"kupon", gunluk:"günlük analiz", ekstrem:"ekstrem gol analizi"};
      if (snapshot.mode !== "kontrol") {
        get("download-research").hidden = true;
        get("family-report").hidden = true;
        if (outputs.includes("bulten")) {
          invalid.push(...await loadLocalBulletin(snapshot.date, outputs));
        } else if (snapshot.mode !== "kupon") {
          state.matches = [];
          renderBulletin();
          get("bulletin-source").textContent = "";
          notice("bulletin","Bu çalışmada yeni bülten oluşmadı.",true);
        }
      }
      const partial = snapshot.state === "partial" || invalid.length > 0;
      const missing = [...new Set([...safeArray(snapshot.missing_outputs), ...invalid])].map(key=>names[key] || key).join(", ");
      engineStatus(snapshot.date + (partial ? " · Kısmi sonuç: yeni ve okunabilir çıktı yok (" + missing + ")." : " · İşlem tamamlandı."), partial);
    }
  } catch (error) {
    engineStatus(error.message,true);
  } finally {
    tracking = false;
    get("engine-progress").hidden = true;
    engineBusy(false);
  }
}

async function startRun(mode, day = selectedDay()) {
  if (tracking) return;
  engineBusy(true);
  try {
    const response = await fetch("/api/terminal", {
      method:"POST", headers:{"Content-Type":"application/json","X-QuantFoot-Terminal":"1"},
      body:JSON.stringify({date:day,mode})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error);
    await watchRun();
  } catch (error) {
    engineStatus(error.message,true);
    engineBusy(false);
  }
}

get("engine-date").value = currentDay();
importFile("research-file",useMatchSource,"bulletin");
fromGithub("github-coupons",day=>"tahminler/chatgbttahmin/"+day+"/kuponlar.csv",renderCoupons,"coupons");
fromGithub("github-arena",day=>"degerlendirme/"+day+".json",useArena,"arena");

let engineAvailable = false;
if (localRuntime) {
  statusFromEngine().then(({day,run,local_archives})=>{
    engineAvailable = true;
    get("engine-date").value = day;
    get("local-actions").hidden = false;
    get("local-coupons").hidden = false;
    get("hosted-research").hidden = true;
    get("hosted-explanation").hidden = true;
    get("github-coupons").hidden = true;
    get("load-archive").hidden = !safeArray(local_archives).includes("tahmin-2026-11-21.csv");
    get("load-coupons").hidden = !safeArray(local_archives).includes("kupon-2026-11-21.csv");
    if (run.state === "running") {
      get("deep-panel").hidden = false;
      watchRun();
    }
  }).catch(()=>{});
}

async function openDay(day, button) {
  button.disabled = true;
  try {
    if (engineAvailable) await loadLocalBulletin(day);
    else {
      const path = "tahminler/chatgbttahmin/"+day+"/mac_tahminleri.csv";
      const text = await readText(rawRoot+path,"GitHub raporu tarayıcıdan erişilebilir değil. Yerel QuantFoot’u kullanabilir veya indirdiğin araştırma dosyasını açabilirsin.");
      useMatchSource(text,day+" · GitHub main",day === currentDay());
    }
  } catch (error) {
    notice("bulletin",error.message,true);
  } finally {
    button.disabled = false;
  }
}

get("start-analysis").onclick = ()=>{
  get("deep-panel").hidden = false;
  if (engineAvailable) {
    const day = currentDay();
    get("engine-date").value = day;
    get("download-research").hidden = true;
    startRun("derin",day);
  } else {
    get("deep-panel").scrollIntoView({block:"nearest"});
  }
};
get("today-matches").onclick = event=>{
  const day = currentDay();
  get("engine-date").value = day;
  openDay(day,event.currentTarget);
};
get("github-report").onclick = event=>{
  try { openDay(selectedDay(),event.currentTarget); }
  catch (error) { notice("bulletin",error.message,true); }
};
for (const [id,mode] of [["start-coupon","kupon"],["start-check","kontrol"]]) {
  get(id).onclick = ()=>{
    get("deep-panel").hidden = false;
    try { startRun(mode); }
    catch (error) { engineStatus(error.message,true); }
  };
}
get("local-coupons").onclick = async ()=>{
  try {
    const day = selectedDay();
    renderCoupons(await readText("/api/reports/"+day+"/kupon","Bu güne ait yerel kupon yok."),day+" · Yerel QuantFoot");
  } catch (error) { notice("coupons",error.message,true); }
};
