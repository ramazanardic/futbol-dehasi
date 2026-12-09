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
        if (typeof name === "string") selectionsShown.push({name, family:"Diğer pazarlar", p:null, odds:null});
      }
      const top = Array.isArray(m.en_yuksek_5)
        ? topFamilies(m.en_yuksek_5.filter(s => s && s.name && !ambiguousKeys.has(keyOf(s)) && !ambiguousNames.has(s.name)).map(s => ({name:s.name, family:s.family || marketFamily(s.name), p:probability(s.p)})))
        : [];
      const timestamp = zonedTimestamp(m.kickoff_iso || m.kickoff_utc);
      const outcome = outcomeTriplet(m.fair_1x2);
      return {code:String(m.code), name:m.home + " - " + m.away, league:m.league || "Lig belirtilmemiş",
        timestamp:Number.isFinite(timestamp) ? timestamp : null, clock:typeof m.kickoff === "string" ? m.kickoff.slice(-5) : "",
        xg:[num(m.mu_home),num(m.mu_away)], outcome,
        bulletinWarning: [m.fair_1x2 != null && !outcome.length ? "Geçersiz 1X2 gizlendi." : "",
          ambiguousKeys.size ? "Çelişen seçimler gizlendi." : ""].filter(Boolean).join(" "),
        outcomeOrigin: m.fair_1x2_origin === "local_market_research_only" || m.price_tier === "dusuk_guven"
          ? "1X2: yerel piyasa referansı · düşük güven, yalnız araştırma"
          : m.fair_1x2_origin === "external_market_reference" || ["keskin", "global_buro"].includes(m.price_tier)
            ? "1X2: dış piyasa referansı · bağımsız model değil" : "",
        source:m.reference, research:m.research, deep:deepRows.get(fixtureResearchKey(m)),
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
    : "Tahmin CSV’si açıldı. Canlı global fikstür ve Pro tahminler için bugünün canlı maçlarını yükleyebilirsin.");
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
    '<details><summary>' + escapeHtml(family) + ' · ' + selections.length + ' seçim</summary><div class="scroll"><table><thead><tr><th>Seçim</th><th>Olasılık</th>' + (includeOdds ? '<th>Piyasa oranı</th>' : '') + '</tr></thead><tbody>' +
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

function renderEnsemblePanel(match) {
  const ens = match.ensemble;
  if (!ens) return '<p class="muted">Bu karşılaşmada 5-model ayrımı bulunmuyor.</p>';
  const mc = ens.components || {};
  const w = ens.weights || {};
  const agr = ens.agreement || {};
  const sched = ens.schedule || {};
  const metaParts = [];
  if (agr.verdict) {
    metaParts.push("Uzlaşı: <strong>" + escapeHtml(agr.verdict) + "</strong> (max σ=" + pct(agr.max_std) + ")");
  }
  if (ens.temperature != null) metaParts.push("Sıcaklık T=" + display(ens.temperature));
  if (sched.home_rest_days != null || sched.away_rest_days != null) {
    metaParts.push("Dinlenme: Ev " + (sched.home_rest_days != null ? whole.format(Math.round(sched.home_rest_days)) + "g" : "—")
      + " / Dep " + (sched.away_rest_days != null ? whole.format(Math.round(sched.away_rest_days)) + "g" : "—"));
  }
  if (ens.homeElo != null && ens.awayElo != null) {
    const diff = ens.homeElo - ens.awayElo;
    metaParts.push("ClubElo: " + display(ens.homeElo) + " vs " + display(ens.awayElo) + " (" + (diff >= 0 ? "+" : "") + display(diff) + ")");
  }

  const rows = [
    ["Hibrit xG Dixon-Coles", mc.dixon_coles_1x2, w.dixon_coles, false],
    ["Bivariate Poisson", mc.bivariate_poisson_1x2, w.bivariate_poisson, false],
    ["Dinamik GAS-Poisson", mc.gas_poisson_1x2, w.gas_poisson, false],
    ["Pi-Ratings", mc.pi_ratings_1x2, w.pi_ratings, false],
    ["ClubElo (Ligler Arası)", mc.elo_1x2, w.club_elo, false],
    ["Saf Model Konsensüsü", ens.fundamental1x2, null, false],
    ["Piyasa Konsensüsü (De-vig)", ens.market1x2, w.sharp_market, false],
    ["Kalibre 5-Model Final", ens.calibrated1x2, 1.0, true],
  ].filter(([, vec]) => vec && vec.home != null);

  let html = (metaParts.length ? '<div class="meta-line">' + metaParts.join(' <span aria-hidden="true">·</span> ') + '</div>' : '')
    + '<h3>5-Model 1X2 Karşılaştırması</h3>'
    + '<div class="scroll"><table class="model-table"><thead><tr><th>Model</th><th>MS 1</th><th>MS X</th><th>MS 2</th><th>Ağırlık</th></tr></thead><tbody>'
    + rows.map(([label, vec, weight, isFinal]) =>
      '<tr' + (isFinal ? ' class="best-row"' : '') + '><td>' + escapeHtml(label) + '</td>'
      + '<td class="num">' + pct(vec.home) + '</td>'
      + '<td class="num">' + pct(vec.draw) + '</td>'
      + '<td class="num">' + pct(vec.away) + '</td>'
      + '<td class="num">' + (isFinal ? "Final" : (weight != null ? pct(weight) : "—")) + '</td></tr>'
    ).join("")
    + '</tbody></table></div>';

  const edge = ens.marketEdge;
  if (edge && edge.home && typeof edge.home === "object" && Number.isFinite(edge.home.edge_pp)) {
    const sideDefs = [["home", "MS 1"], ["draw", "MS X"], ["away", "MS 2"]];
    html += '<h3 class="section-space">Model – Piyasa Farkı (Edge &amp; ¼ Kelly)</h3>'
      + '<div class="scroll"><table class="model-table"><thead><tr><th>Seçim</th><th>Oran</th><th>Piyasa</th><th>Model</th><th>Fark</th><th>EV</th><th>¼ Kelly</th></tr></thead><tbody>'
      + sideDefs.map(([key, label]) => {
        const r = edge[key] && typeof edge[key] === "object" ? edge[key] : {};
        const hasEdge = Number.isFinite(r.edge_pp);
        const hasEv = Number.isFinite(r.ev);
        const diffPct = hasEdge ? (r.edge_pp >= 0 ? "+" : "") + format.format(r.edge_pp * 100) + " pp" : "—";
        const evPct = hasEv ? (r.ev >= 0 ? "+" : "") + format.format(r.ev * 100) + "%" : "—";
        const cls = hasEdge && r.edge_pp >= 0.015 ? ' class="edge-pos"' : ' class="edge-neg"';
        return '<tr><td>' + label + '</td><td class="num">' + display(r.odds) + '</td>'
          + '<td class="num">' + pct(r.market_prob) + '</td><td class="num">' + pct(r.model_prob) + '</td>'
          + '<td class="num"><span' + cls + '>' + diffPct + '</span></td>'
          + '<td class="num"><span' + (hasEv && r.ev > 0 ? ' class="edge-pos"' : ' class="edge-neg"') + '>' + evPct + '</span></td>'
          + '<td class="num">' + (Number.isFinite(r.quarter_kelly) && r.quarter_kelly > 0 ? pct(r.quarter_kelly) : "—") + '</td></tr>';
      }).join("")
      + '</tbody></table></div>';
  }

  if (Array.isArray(ens.matrix_5x5) && ens.matrix_5x5.length) {
    html += '<h3 class="section-space">5×5 Kesin Skor Olasılık Matrisi</h3>' + renderScoreMatrix(ens.matrix_5x5);
  }
  return html;
}

function openMatch(match) {
  get("dialog-league").textContent = match.league;
  const labels = ["MS 1", "MS X", "MS 2"];
  const outcomes = match.outcome.slice(0,3).map((p,i) => '<span class="tag">' + labels[i] + ' ' + pct(p) + '</span>').join("");
  const topSource = match.adjusted ? "Raporda kayıtlı kalibre olasılıklar." : "Dosyadaki adil piyasa olasılıklarından sıralandı.";
  const hasEns = Boolean(match.ensemble);
  const tabKeys = hasEns ? ["odds", "models", "stats"] : ["odds", "stats"];
  get("match-detail").innerHTML = '<h2 id="match-title">' + escapeHtml(match.name) + '</h2><p class="muted">' + escapeHtml(match.source || "Kaynak belirtilmemiş") +
    ' · Ev / Dep. xG ' + match.xg.map(display).join(" / ") + '</p>' +
    (match.bulletinWarning ? '<p class="muted">' + escapeHtml(match.bulletinWarning) + '</p>' : '') +
    (outcomes && match.outcomeOrigin ? '<p class="muted">' + escapeHtml(match.outcomeOrigin) + '</p>' : '') +
    '<div class="tags">' + outcomes + '</div>' +
    '<div class="section-tabs" aria-label="Maç ayrıntıları"><button class="btn" id="show-odds" aria-pressed="true">Olasılıklar</button>' +
    (hasEns ? '<button class="btn" id="show-models" aria-pressed="false">5-Model &amp; Matris</button>' : '') +
    '<button class="btn" id="show-stats" aria-pressed="false">İstatistikler</button></div>' +
    '<div class="match-tab" id="match-odds"><h3>En yüksek 5 bahis ailesi</h3>' +
    (match.top.length ? '<p class="subtle">' + topSource + '</p>' : "") + probList(match.top) +
    '<h3 class="section-space">Tüm bahis aileleri</h3>' + (match.other.length ? '<p class="subtle">Ayrıntıda dosyadaki adil piyasa olasılıkları ve kayıtlı oranlar gösterilir.</p>' + familyDetails(match.other) : '<p class="muted">Bu dosyada aile ayrıntıları bulunmuyor.</p>') +
    (match.xg.every(x => x !== null) ? '<button class="btn section-space" id="simulate-match">Bu maçı Pro Simülatörde aç</button>' : "") +
    '</div>' +
    (hasEns ? '<div class="match-tab" id="match-models" hidden>' + renderEnsemblePanel(match) + '</div>' : '') +
    '<div class="match-tab" id="match-stats" hidden><h3>Takım karşılaştırması</h3>' + renderResearch(match) + '</div>';
  for (const side of tabKeys) {
    get("show-"+side).onclick = () => {
      for (const pane of tabKeys) {
        get("match-"+pane).hidden = side !== pane;
        get("show-"+pane).setAttribute("aria-pressed",String(side === pane));
      }
    };
  }
  if (get("simulate-match")) get("simulate-match").onclick = () => {
    const [home, ...away] = match.name.split(/\s[-–]\s/);
    get("match-dialog").close();
    switchTab("simulation");
    get("home").value = home;
    get("away").value = away.join(" - ") || "Deplasman";
    get("home-xg").value = String(match.xg[0]);
    get("away-xg").value = String(match.xg[1]);
    if (get("home-elo")) get("home-elo").value = match.ensemble?.homeElo != null ? String(match.ensemble.homeElo) : "";
    if (get("away-elo")) get("away-elo").value = match.ensemble?.awayElo != null ? String(match.ensemble.awayElo) : "";
    if (get("sharp-odds")) get("sharp-odds").value = Array.isArray(match.ensemble?.sharpOdds) && match.ensemble.sharpOdds.length === 3
      ? match.ensemble.sharpOdds.map(v => Number(v).toFixed(2)).join(" / ") : "";
    get("sim-form").requestSubmit();
  };
  get("match-dialog").showModal();
}

function model(homeXg, awayXg) {
  const dc = globalThis.QuantFootDixonColes;
  if (dc && typeof dc.dixonColesModel === "function") {
    return dc.dixonColesModel(homeXg, awayXg, { formatLine: line => format.format(line) });
  }
  throw new Error("Dixon-Coles simülasyon modülü yüklenemedi.");
}

function parseSharpTriple(text) {
  const raw = String(text || "").trim();
  if (!raw) return null;
  const parts = raw.split(/[/;\s]+/).filter(Boolean).map(num);
  if (parts.length !== 3 || parts.some(v => v === null || v <= 1.0)) return false;
  return parts;
}

function renderScoreMatrix(matrix) {
  if (!Array.isArray(matrix) || !matrix.length) return "";
  let html = '<div class="scroll"><table class="score-matrix"><thead><tr><th>Ev \\ Dep</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr></thead><tbody>';
  for (let h = 0; h < 5; h += 1) {
    html += '<tr><th>' + h + '</th>';
    for (let a = 0; a < 5; a += 1) {
      const p = matrix[h]?.[a] || 0;
      const alpha = Math.min(0.55, p * 3.8).toFixed(2);
      html += '<td style="background:rgba(52,211,153,' + alpha + ')">' + pct(p) + '</td>';
    }
    html += '</tr>';
  }
  return html + '</tbody></table></div>';
}

async function renderSimulation(event) {
  event.preventDefault();
  const home = get("home").value.trim(), away = get("away").value.trim();
  const a = num(get("home-xg").value), b = num(get("away-xg").value);
  if (!home || !away || [a,b].some(v => v === null || v < 0 || v > 10)) {
    get("sim-message").textContent = "Takım adlarını gir ve her takım için 0 ile 10 arasında bir xG kullan.";
    return;
  }
  const homeLineupPct = num(get("home-lineup")?.value) ?? 0;
  const awayLineupPct = num(get("away-lineup")?.value) ?? 0;
  const homeElo = num(get("home-elo")?.value);
  const awayElo = num(get("away-elo")?.value);
  const sharpTriple = parseSharpTriple(get("sharp-odds")?.value);
  if (sharpTriple === false) {
    get("sim-message").textContent = "Keskin piyasa oranları 3 adet 1,00 üstü sayı olmalı (ör. 1,75 / 3,80 / 4,90).";
    return;
  }
  const mktWeightPct = num(get("market-weight")?.value);
  const marketWeight = mktWeightPct === null ? 0.45 : Math.max(0, Math.min(85, mktWeightPct)) / 100;
  get("sim-message").textContent = "Hesaplanıyor…";

  const dc = globalThis.QuantFootDixonColes;
  if (!dc || typeof dc.proMatchForecast !== "function") {
    throw new Error("Pro tahmin motoru yüklenemedi.");
  }

  let serverData = null;
  try {
    const resp = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        home,
        away,
        home_xg: a,
        away_xg: b,
        home_lineup_pct: homeLineupPct,
        away_lineup_pct: awayLineupPct,
        home_elo: homeElo !== null && awayElo !== null ? homeElo : null,
        away_elo: homeElo !== null && awayElo !== null ? awayElo : null,
        sharp_1x2_odds: sharpTriple || null,
        market_weight: marketWeight,
      }),
    });
    if (resp.ok) serverData = await resp.json();
  } catch {
    serverData = null;
  }
  get("sim-message").textContent = "";

  const res = dc.proMatchForecast({
    homeXg: a,
    awayXg: b,
    homeLineupPct,
    awayLineupPct,
    homeElo: homeElo !== null && awayElo !== null ? homeElo : undefined,
    awayElo: homeElo !== null && awayElo !== null ? awayElo : undefined,
    sharpOdds1x2: sharpTriple,
    marketWeight,
    formatLine: line => format.format(line),
  });

  if (serverData && serverData.calibrated_1x2 && serverData.markets) {
    const m = serverData.markets;
    const c1 = serverData.calibrated_1x2;
    const u = serverData.uncertainty;
    const xp = serverData.xpts || m.xpts || {};
    const comp = serverData.model_components || {};
    const modeBits = [
      "Nihai xG: " + display(serverData.final_xg.home) + " – " + display(serverData.final_xg.away),
      "Beklenen Puan (xPTS): " + display(xp.home) + " – " + display(xp.away),
      "Dixon-Coles + Bivariate Poisson",
    ];
    if (comp.elo_1x2) modeBits.push("ClubElo aktif");
    if (serverData.market_1x2) modeBits.push("Piyasa Log-Havuzu (%" + Math.round(marketWeight * 100) + ")");

    const confLine = '<div class="tags"><span class="tag">' + escapeHtml(u.tier) +
      ' · Güven ' + pct(u.confidence_score) + '</span><span class="tag">Entropi ' + display(u.normalized_entropy) + '</span>' +
      (serverData.market_1x2 ? '<span class="tag">Model–Piyasa Uyumu ' + pct(u.model_market_agreement) + '</span>' : '') + '</div>';

    const compRows = [
      comp.dixon_coles_1x2 ? ["Dixon-Coles (xG)", comp.dixon_coles_1x2] : null,
      comp.bivariate_poisson_1x2 ? ["Bivariate Poisson (λ₃)", comp.bivariate_poisson_1x2] : null,
      comp.gas_poisson_1x2 ? ["Dinamik GAS-Poisson", comp.gas_poisson_1x2] : null,
      comp.pi_ratings_1x2 ? ["Pi-Ratings", comp.pi_ratings_1x2] : null,
      comp.elo_1x2 ? ["ClubElo", comp.elo_1x2] : null,
      serverData.market_1x2 ? ["Keskin Piyasa (Power Devig)", serverData.market_1x2] : null,
      ["Nihai Pro Füzyon", c1],
    ].filter(Boolean);
    const compTable = '<div class="scroll"><table class="score-matrix"><thead><tr><th>Model</th><th>MS 1</th><th>MS X</th><th>MS 2</th></tr></thead><tbody>' +
      compRows.map(([lbl, v]) => '<tr><th>' + escapeHtml(lbl) + '</th><td>' + pct(v.home) + '</td><td>' + pct(v.draw) + '</td><td>' + pct(v.away) + '</td></tr>').join("") +
      '</tbody></table></div>';

    const ahKeys = ["-1.50", "-1.00", "-0.50", "+0.00", "+0.50", "+1.00"];
    const ahObj = m.asian_handicap_home || {};
    const ahRows = ahKeys.filter(k => ahObj[k]).map(k => {
      const ahd = ahObj[k];
      return '<tr><th>Ev ' + escapeHtml(k) + '</th><td>' + pct(ahd.fair_prob_ex_push) + '</td><td>' + pct(ahd.push) + '</td><td>' + pct(1 - ahd.fair_prob_ex_push) + '</td></tr>';
    }).join("");
    const ahTable = ahRows
      ? '<h3 class="section-space">Asya Handikapları (Push hariç adil olasılık)</h3><div class="scroll"><table class="score-matrix"><thead><tr><th>Hat</th><th>Ev</th><th>İade (Push)</th><th>Dep</th></tr></thead><tbody>' + ahRows + '</tbody></table></div>'
      : '';

    const scoreTags = (m.top_scores || []).slice(0, 5).map(s => '<span class="tag">' + escapeHtml(s.score) + ' · ' + pct(s.prob) + '</span>').join("");
    const serverSelections = [
      { name: "MS 1", family: "Maç sonucu", p: c1.home, odds: null },
      { name: "MS X", family: "Maç sonucu", p: c1.draw, odds: null },
      { name: "MS 2", family: "Maç sonucu", p: c1.away, odds: null },
      { name: "ÇŞ 1X", family: "Çifte şans", p: m.double_chance["1X"], odds: null },
      { name: "ÇŞ 12", family: "Çifte şans", p: m.double_chance["12"], odds: null },
      { name: "ÇŞ X2", family: "Çifte şans", p: m.double_chance["X2"], odds: null },
      { name: "KG Var", family: "Karşılıklı gol", p: m.btts.yes, odds: null },
      { name: "KG Yok", family: "Karşılıklı gol", p: m.btts.no, odds: null },
      { name: "1,5 Alt", family: "Alt/Üst", p: m.over_under["1.5"].under, odds: null },
      { name: "1,5 Üst", family: "Alt/Üst", p: m.over_under["1.5"].over, odds: null },
      { name: "2,5 Alt", family: "Alt/Üst", p: m.over_under["2.5"].under, odds: null },
      { name: "2,5 Üst", family: "Alt/Üst", p: m.over_under["2.5"].over, odds: null },
      { name: "3,5 Alt", family: "Alt/Üst", p: m.over_under["3.5"].under, odds: null },
      { name: "3,5 Üst", family: "Alt/Üst", p: m.over_under["3.5"].over, odds: null },
      { name: "Ev 0,5 Üst", family: "Ev sahibi golleri", p: m.team_totals.home["0.5"].over, odds: null },
      { name: "Ev 1,5 Üst", family: "Ev sahibi golleri", p: m.team_totals.home["1.5"].over, odds: null },
      { name: "Dep 0,5 Üst", family: "Deplasman golleri", p: m.team_totals.away["0.5"].over, odds: null },
      { name: "Dep 1,5 Üst", family: "Deplasman golleri", p: m.team_totals.away["1.5"].over, odds: null },
      { name: "İY 0,5 Üst", family: "İlk yarı", p: m.first_half.over_0_5, odds: null },
      { name: "İY 1,5 Üst", family: "İlk yarı", p: m.first_half.over_1_5, odds: null },
    ];

    get("sim-result").innerHTML = '<h2>' + escapeHtml(home) + ' – ' + escapeHtml(away) + '</h2><p class="muted">' +
      escapeHtml(modeBits.join(" · ")) + '</p>' + confLine +
      '<h3 class="section-space">Model karşılaştırması (1X2)</h3>' + compTable +
      '<h3 class="section-space">En olası 5 skor</h3><div class="tags">' + scoreTags + '</div>' +
      '<h3 class="section-space">Skor olasılık matrisi (0–4)</h3>' + renderScoreMatrix(m.matrix_5x5 || res.matrix5x5) +
      ahTable +
      '<h3 class="section-space">En yüksek 5 pazar ailesi</h3>' + probList(topFamilies(serverSelections)) +
      '<h3 class="section-space">Hesaplanan tüm pazarlar</h3>' + familyDetails(serverSelections, false);
    return;
  }

  const scoreTags = res.scores.filter(s=>s.p>0).map(s => '<span class="tag">' + s.h + "–" + s.a + " · " + pct(s.p) + '</span>').join("");
  const u = res.uncertainty;
  const modeBits = [
    "Nihai xG: " + display(res.finalHomeXg) + " – " + display(res.finalAwayXg),
    "Dixon-Coles ρ = " + display(res.rho),
  ];
  if (res.elo1x2) modeBits.push("ClubElo aktif");
  if (res.market1x2) modeBits.push("Piyasa Log-Havuzu (%" + Math.round(marketWeight * 100) + ")");
  const confLine = '<div class="tags"><span class="tag">' + escapeHtml(u.tier) +
    ' · Güven ' + pct(u.confidence) + '</span><span class="tag">Entropi ' + display(u.normEntropy) + '</span>' +
    (res.market1x2 ? '<span class="tag">Model–Piyasa Uyumu ' + pct(u.agreement) + '</span>' : '') + '</div>';

  get("sim-result").innerHTML = '<h2>' + escapeHtml(home) + ' – ' + escapeHtml(away) + '</h2><p class="muted">' +
    escapeHtml(modeBits.join(" · ")) + '</p>' + confLine +
    '<h3 class="section-space">En olası 5 skor</h3><div class="tags">' + scoreTags + '</div>' +
    '<h3 class="section-space">Skor olasılık matrisi (0–4)</h3>' + renderScoreMatrix(res.matrix5x5) +
    '<h3 class="section-space">En yüksek 5 pazar ailesi</h3>' + probList(topFamilies(res.selections)) +
    '<h3 class="section-space">Hesaplanan tüm pazarlar</h3>' + familyDetails(res.selections, false);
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
get("github-arena").addEventListener("click", async event => {
  const control = event.currentTarget;
  control.disabled = true;
  try {
    const day = selectedDay();
    let payload;
    let label = day + " · Arşiv";
    try {
      payload = await archiveText("arena-" + day + ".json");
    } catch {
      payload = await readText(rawRoot + "degerlendirme/" + day + ".json",
        "GitHub dosyası erişilebilir değil. Yetkili hesabınla indirip buradan açabilir veya yerel terminali kullanabilirsin.");
      label = day + " · GitHub main";
    }
    useArena(payload, label);
  } catch (error) {
    notice("arena", error.message, true);
  } finally {
    control.disabled = false;
  }
});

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

function applyLiveFixtures(payload) {
  const list = safeArray(payload?.fixtures).map(f => {
    const fc = f.forecast || {};
    const c1 = fc["1x2"] || {};
    const ou = fc.over_under || {};
    const bt = fc.btts || {};
    const other = [
      { name: "MS 1", family: "Maç sonucu", p: probability(c1.home), odds: f.sharp_1x2_odds?.[0] ?? null },
      { name: "MS X", family: "Maç sonucu", p: probability(c1.draw), odds: f.sharp_1x2_odds?.[1] ?? null },
      { name: "MS 2", family: "Maç sonucu", p: probability(c1.away), odds: f.sharp_1x2_odds?.[2] ?? null },
      { name: "ÇŞ 1X", family: "Çifte şans", p: probability((c1.home ?? 0) + (c1.draw ?? 0)), odds: null },
      { name: "ÇŞ X2", family: "Çifte şans", p: probability((c1.draw ?? 0) + (c1.away ?? 0)), odds: null },
      { name: "KG Var", family: "Karşılıklı gol", p: probability(bt.yes), odds: null },
      { name: "KG Yok", family: "Karşılıklı gol", p: probability(bt.no), odds: null },
      { name: "1,5 Üst", family: "Alt/Üst", p: probability(ou["1.5"]?.over), odds: null },
      { name: "2,5 Üst", family: "Alt/Üst", p: probability(ou["2.5"]?.over), odds: null },
      { name: "2,5 Alt", family: "Alt/Üst", p: probability(ou["2.5"]?.under), odds: null },
      { name: "3,5 Alt", family: "Alt/Üst", p: probability(ou["3.5"]?.under), odds: null },
    ].filter(x => x.p !== null);
    const top = topFamilies(other);
    const mc = fc.model_components || {};
    const agr = fc.ensemble_agreement || {};
    const edge = fc.market_edge_1x2 || null;
    const xp = fc.xpts || {};
    return {
      code: String(f.id || ""),
      name: f.home_team + " – " + f.away_team,
      league: f.league || "Global Lig",
      timestamp: zonedTimestamp(f.kickoff_utc),
      clock: f.status_detail || "",
      source: payload.source || "ESPN + QuantFoot Pro",
      xg: [num(fc.lambda_home), num(fc.lambda_away)],
      outcome: [probability(c1.home), probability(c1.draw), probability(c1.away)],
      top,
      other,
      primary: top[0]?.name || "",
      primaryP: top[0]?.p ?? null,
      adjusted: true,
      ensemble: {
        components: mc,
        weights: fc.ensemble_weights_used || {},
        agreement: agr,
        marketEdge: edge,
        fundamental1x2: fc.fundamental_1x2 || null,
        market1x2: fc.market_1x2 || null,
        calibrated1x2: c1,
        temperature: fc.temperature,
        matrix_5x5: fc.matrix_5x5 || null,
        schedule: {},
        homeElo: f.home_elo,
        awayElo: f.away_elo,
        sharpOdds: f.sharp_1x2_odds || null,
      },
      research: {
        teams: {
          home: { record: f.home_record, form: f.home_form },
          away: { record: f.away_record, form: f.away_form },
        },
        flags: [
          fc.uncertainty?.tier ? "Güven profili: " + fc.uncertainty.tier + " (" + pct(fc.uncertainty.confidence_score) + ")" : "",
          agr.verdict ? "Model Uzlaşısı: " + agr.verdict + " (max σ=" + pct(agr.max_std) + ")" : "",
          f.home_elo != null && f.away_elo != null ? "ClubElo: Ev " + display(f.home_elo) + " · Dep " + display(f.away_elo) : "",
          edge && edge.best_side
            ? "Model – Piyasa Farkı: " + ({home:"MS 1",draw:"MS X",away:"MS 2"}[edge.best_side]) + " +" + format.format(edge.best_edge_pp * 100) + " pp"
            : "",
          xp.home != null && xp.away != null ? "Beklenen Puan (xPTS): Ev " + display(xp.home) + " · Dep " + display(xp.away) : "",
          fc.lineup_adjustment && (fc.lineup_adjustment.home_xg_mult !== 1 || fc.lineup_adjustment.away_xg_mult !== 1)
            ? "Sakatlık / Kadro xG çarpanı: Ev ×" + display(fc.lineup_adjustment.home_xg_mult) + " · Dep ×" + display(fc.lineup_adjustment.away_xg_mult)
            : "",
          f.home_record || f.away_record ? "Sezon derecesi: Ev " + (f.home_record || "—") + " · Dep " + (f.away_record || "—") : "",
          f.home_form || f.away_form ? "Son form: Ev " + (f.home_form || "—") + " · Dep " + (f.away_form || "—") : "",
        ].filter(Boolean),
      },
      deep: null,
      steam: [],
    };
  });
  state.matches = list;
  state.page = 0;
  const leagues = [...new Set(list.map(m => m.league).filter(Boolean))].sort((a,b) => a.localeCompare(b,"tr"));
  get("league").replaceChildren(new Option("Tüm ligler",""), ...leagues.map(l => new Option(l,l)));
  get("status").value = "";
  get("bulletin-source").textContent = (payload.date || "") + " · Canlı ESPN + Pro Ensemble";
  notice("bulletin", list.length
    ? payload.date + " için " + list.length + " canlı global karşılaşma ve Pro ensemble tahmini yüklendi."
    : payload.date + " tarihinde izlenen 11 majör ligde maç bulunamadı. Başka bir tarih seçebilir veya Pro Tahmin sekmesini kullanabilirsin.");
  renderBulletin();
}

function applyOpenMatchdayForecast(payload) {
  const list = safeArray(payload?.fixtures).map(f => {
    const fc = f.forecast || {};
    const c1 = fc["1x2"] || {};
    const ou = fc.over_under || {};
    const bt = fc.btts || {};
    const cc = fc.corners_cards || {};
    const cor = cc.expected_corners || {};
    const crd = cc.expected_cards || {};
    const other = [
      { name: "MS 1", family: "Maç sonucu", p: probability(c1.home), odds: f.sharp_1x2_odds?.[0] ?? null },
      { name: "MS X", family: "Maç sonucu", p: probability(c1.draw), odds: f.sharp_1x2_odds?.[1] ?? null },
      { name: "MS 2", family: "Maç sonucu", p: probability(c1.away), odds: f.sharp_1x2_odds?.[2] ?? null },
      { name: "ÇŞ 1X", family: "Çifte şans", p: probability((c1.home ?? 0) + (c1.draw ?? 0)), odds: null },
      { name: "ÇŞ X2", family: "Çifte şans", p: probability((c1.draw ?? 0) + (c1.away ?? 0)), odds: null },
      { name: "KG Var", family: "Karşılıklı gol", p: probability(bt.yes), odds: f.btts_yes_odds ?? null },
      { name: "KG Yok", family: "Karşılıklı gol", p: probability(bt.no), odds: null },
      { name: "1,5 Üst", family: "Alt/Üst", p: probability(ou["1.5"]?.over), odds: null },
      { name: "2,5 Üst", family: "Alt/Üst", p: probability(ou["2.5"]?.over), odds: f.over25_odds ?? null },
      { name: "2,5 Alt", family: "Alt/Üst", p: probability(ou["2.5"]?.under), odds: null },
      { name: "3,5 Alt", family: "Alt/Üst", p: probability(ou["3.5"]?.under), odds: null },
      { name: "Korner 8,5 Üst", family: "Korner", p: probability(cor.over_8_5), odds: null },
      { name: "Korner 9,5 Üst", family: "Korner", p: probability(cor.over_9_5), odds: null },
      { name: "Korner 10,5 Üst", family: "Korner", p: probability(cor.over_10_5), odds: null },
      { name: "Kart 3,5 Üst", family: "Kart", p: probability(crd.over_3_5), odds: null },
      { name: "Kart 4,5 Üst", family: "Kart", p: probability(crd.over_4_5), odds: null },
    ].filter(x => x.p !== null);
    const top = topFamilies(other);
    const hs = f.home_stats || {};
    const as_ = f.away_stats || {};
    const xp = fc.xpts || {};
    const la = fc.lineup_adjustment || {};
    const mc = fc.model_components || {};
    const agr = fc.ensemble_agreement || {};
    const sched = f.schedule_context || {};
    const edge = fc.market_edge_1x2 || null;
    const flags = [
      fc.uncertainty?.tier ? "Güven profili: " + fc.uncertainty.tier + " (" + pct(fc.uncertainty.confidence_score) + ")" : "",
      agr.verdict ? "5-Model Uzlaşısı: " + agr.verdict + " (max σ=" + pct(agr.max_std) + ")" : "",
      f.home_elo != null && f.away_elo != null ? "ClubElo: Ev " + display(f.home_elo) + " · Dep " + display(f.away_elo) : "",
      sched.home_rest_days != null || sched.away_rest_days != null
        ? "Dinlenme / Yoğunluk: Ev " + (sched.home_rest_days != null ? whole.format(Math.round(sched.home_rest_days)) + " gün (" + (sched.home_matches_14d || 0) + " maç/14g)" : "—")
          + " · Dep " + (sched.away_rest_days != null ? whole.format(Math.round(sched.away_rest_days)) + " gün (" + (sched.away_matches_14d || 0) + " maç/14g)" : "—")
        : "",
      hs.finishing_delta != null && as_.finishing_delta != null
        ? "Bitiricilik (Gol−xG): Ev " + (hs.finishing_delta >= 0 ? "+" : "") + display(hs.finishing_delta) + " · Dep " + (as_.finishing_delta >= 0 ? "+" : "") + display(as_.finishing_delta)
        : "",
      mc.gas_poisson_1x2 ? "Dinamik GAS-Poisson 1X2: " + pct(mc.gas_poisson_1x2.home) + " / " + pct(mc.gas_poisson_1x2.draw) + " / " + pct(mc.gas_poisson_1x2.away) : "",
      edge && edge.best_side
        ? "Model – Piyasa Farkı: " + ({home:"MS 1",draw:"MS X",away:"MS 2"}[edge.best_side]) + " +" + format.format(edge.best_edge_pp * 100) + " pp"
        : "",
      (la.home_xg_mult && la.home_xg_mult !== 1) || (la.away_xg_mult && la.away_xg_mult !== 1)
        ? "Sakatlık / Kadro xG etkisi: Ev ×" + display(la.home_xg_mult) + " (" + (f.home_absences_count || 0) + " eksik) · Dep ×" + display(la.away_xg_mult) + " (" + (f.away_absences_count || 0) + " eksik)"
        : "",
      la.home_key_absences?.length ? "Ev önemli eksikler: " + la.home_key_absences.slice(0, 3).join(", ") : "",
      la.away_key_absences?.length ? "Dep önemli eksikler: " + la.away_key_absences.slice(0, 3).join(", ") : "",
      xp.home != null && xp.away != null ? "Beklenen Puan (xPTS): Ev " + display(xp.home) + " · Dep " + display(xp.away) : "",
      cor.total != null ? "Beklenen Korner: " + display(cor.total) + " (Ev " + display(cor.home) + " · Dep " + display(cor.away) + ")" : "",
      crd.total != null ? "Beklenen Kart: " + display(crd.total) + " (Ev " + display(crd.home) + " · Dep " + display(crd.away) + ")" : "",
      f.n_books ? "Piyasa konsensüsü: " + f.n_books + " büro" : "Yalnızca lig içi 4-model + ClubElo eğitimi",
      fc.top_scores?.length ? "En olası skorlar: " + fc.top_scores.slice(0, 3).map(s => s.score + " (" + pct(s.prob) + ")").join(", ") : "",
    ].filter(Boolean);
    return {
      code: String(f.id || ""),
      name: f.home_team + " - " + f.away_team,
      league: f.league || payload.league_name || "Open-Matchday",
      timestamp: zonedTimestamp(f.kickoff_utc),
      clock: [f.date, f.time].filter(Boolean).join(" "),
      source: payload.source || "open-matchday + QuantFoot Pro 5-Model",
      xg: [num(fc.lambda_home), num(fc.lambda_away)],
      outcome: [probability(c1.home), probability(c1.draw), probability(c1.away)],
      top,
      other,
      primary: top[0]?.name || "",
      primaryP: top[0]?.p ?? null,
      adjusted: true,
      ensemble: {
        components: mc,
        weights: fc.ensemble_weights_used || {},
        agreement: agr,
        marketEdge: edge,
        fundamental1x2: fc.fundamental_1x2 || null,
        market1x2: fc.market_1x2 || null,
        calibrated1x2: c1,
        temperature: fc.temperature,
        matrix_5x5: fc.matrix_5x5 || null,
        schedule: sched,
        homeElo: f.home_elo,
        awayElo: f.away_elo,
        sharpOdds: f.sharp_1x2_odds || null,
      },
      research: {
        teams: {
          home: { form: f.home_form },
          away: { form: f.away_form },
        },
        flags,
      },
      deep: {
        teams: {
          home: {
            form: f.home_form,
            n: hs.matches,
            gf: hs.gf_pg,
            ga: hs.ga_pg,
            over25: hs.over25_rate,
            btts: hs.btts_rate,
          },
          away: {
            form: f.away_form,
            n: as_.matches,
            gf: as_.gf_pg,
            ga: as_.ga_pg,
            over25: as_.over25_rate,
            btts: as_.btts_rate,
          },
        },
      },
      steam: safeArray(f.steam_1x2).map(num),
      complete: true,
    };
  });
  state.matches = list;
  state.page = 0;
  const leagues = [...new Set(list.map(m => m.league).filter(Boolean))].sort((a,b) => a.localeCompare(b,"tr"));
  get("league").replaceChildren(new Option("Tüm ligler",""), ...leagues.map(l => new Option(l,l)));
  get("status").value = "";
  const cal = payload.calibration || {};
  const calTag = cal.temperature ? " · T=" + display(cal.temperature) : "";
  get("bulletin-source").textContent = (payload.league_name || payload.league_code) + " · " + payload.trained_matches + " maç (DC+BP+GAS+Pi+Elo" + calTag + ")";
  notice("bulletin", list.length
    ? (payload.league_name || payload.league_code) + " (" + payload.trained_matches + " sezon maçı · ρ=" + display(payload.fitted_rho) + calTag + " · Elo:" + (payload.club_elo_matched || 0) + " · Sakatlık:" + (payload.absences_matched || 0) + ") 5-model ile eğitildi ve " + list.length + " fikstür tahmin edildi. 5-model ve skor matrisi için maça dokun."
    : (payload.league_name || payload.league_code) + " için gelecek fikstür bulunamadı.");
  renderBulletin();
}

async function loadOpenMatchday(button) {
  const select = get("open-matchday-league");
  const btBtn = get("run-open-matchday-backtest");
  const league = select ? select.value : "TUR_1_super-lig";
  button.disabled = true;
  if (btBtn) btBtn.disabled = true;
  if (select) select.disabled = true;
  notice("bulletin", league + " sezon verileri çekiliyor; DC + Bivariate Poisson + GAS-Poisson + Pi-Ratings + OOS Kalibrasyon + ClubElo + Sakatlık + Dinlenme günleri hesaplanıyor…");
  try {
    const resp = await fetch("/api/open-matchday/forecast?league=" + encodeURIComponent(league) + "&limit=12");
    const payload = await resp.json();
    if (!resp.ok) throw new Error(payload?.error || "Open-Matchday lig tahmini alınamadı.");
    applyOpenMatchdayForecast(payload);
  } catch (error) {
    notice("bulletin", error.message || "Open-Matchday bağlantısı başarısız.", true);
  } finally {
    button.disabled = false;
    if (btBtn) btBtn.disabled = false;
    if (select) select.disabled = false;
  }
}

function renderBacktestReport(payload) {
  const panel = get("backtest-panel");
  const title = get("backtest-title");
  const meta = get("backtest-meta");
  const body = get("backtest-body");
  if (!panel || !body) return;
  const bm = payload.benchmark || {};
  const models = bm.models || {};
  const labels = {
    dixon_coles: "Hibrit xG Dixon-Coles",
    bivariate_poisson: "Bivariate Poisson",
    gas_poisson: "Dinamik GAS-Poisson",
    pi_ratings: "Pi-Ratings",
    ensemble_log_pool: "Log-Pool Konsensüs (Sabit)",
    ensemble_auto_calibrated: "Otomatik OOS Kalibre Ensemble",
  };
  const entries = Object.entries(labels)
    .filter(([key]) => models[key])
    .map(([key, name]) => ({ key, name, ...models[key] }));
  const bestRps = entries.length ? Math.min(...entries.map(e => Number(e.rps))) : null;

  if (title) title.textContent = (payload.league_name || payload.league_code) + " · Out-of-Sample Walk-Forward Doğrulama";
  if (meta) {
    meta.textContent = (bm.evaluated_matches || 0) + " test maçı · " + (payload.total_results || 0)
      + " sezon maçı · Eğitim penceresi ≥" + (payload.min_train_matches || 45)
      + (bm.learned_temperature_final ? " · Sıcaklık T=" + display(bm.learned_temperature_final) : "")
      + (payload.cached ? " · Önbellek" : "");
  }
  const fmt4 = v => v == null ? "—" : new Intl.NumberFormat("tr-TR", {minimumFractionDigits: 4, maximumFractionDigits: 4}).format(v);
  body.innerHTML = '<div class="scroll"><table class="model-table"><thead><tr>'
    + '<th>Model</th><th>RPS ↓</th><th>Log-Loss ↓</th><th>Brier ↓</th><th>1X2 İsabet</th><th>ECE ↓</th></tr></thead><tbody>'
    + entries.map(e => {
      const isBest = bestRps !== null && Math.abs(Number(e.rps) - bestRps) < 1e-6;
      const acc = e.accuracy ?? e.accuracy_1x2;
      const ece = e.ece ?? e.ece_home;
      return '<tr' + (isBest ? ' class="best-row"' : '') + '><td>' + escapeHtml(e.name) + (isBest ? " · En İyi" : "") + '</td>'
        + '<td class="num">' + fmt4(e.rps) + '</td>'
        + '<td class="num">' + fmt4(e.log_loss) + '</td>'
        + '<td class="num">' + fmt4(e.brier) + '</td>'
        + '<td class="num">' + pct(acc) + '</td>'
        + '<td class="num">' + fmt4(ece) + '</td></tr>';
    }).join("")
    + '</tbody></table></div>';
  panel.hidden = false;
}

async function runOpenMatchdayBacktest(button) {
  const select = get("open-matchday-league");
  const loadBtn = get("load-open-matchday");
  const league = select ? select.value : "TUR_1_super-lig";
  button.disabled = true;
  if (loadBtn) loadBtn.disabled = true;
  if (select) select.disabled = true;
  notice("bulletin", league + " için kronolojik Out-of-Sample (sıfır gelecek sızıntısı) walk-forward backtest çalıştırılıyor…");
  try {
    const resp = await fetch("/api/open-matchday/backtest?league=" + encodeURIComponent(league));
    const payload = await resp.json();
    if (!resp.ok) throw new Error(payload?.error || "Lig backtest çalıştırılamadı.");
    renderBacktestReport(payload);
    notice("bulletin", (payload.league_name || league) + " için " + (payload.benchmark?.evaluated_matches || 0) + " maçlık kronolojik Out-of-Sample doğrulama tamamlandı.");
  } catch (error) {
    notice("bulletin", error.message || "Backtest çalıştırılırken hata oluştu.", true);
  } finally {
    button.disabled = false;
    if (loadBtn) loadBtn.disabled = false;
    if (select) select.disabled = false;
  }
}

async function hydrateOpenMatchdayLeagues() {
  const select = get("open-matchday-league");
  if (!select || typeof document.createElement !== "function") return;
  try {
    const resp = await fetch("/api/open-matchday/leagues");
    if (!resp.ok) return;
    const payload = await resp.json();
    const list = safeArray(payload?.leagues);
    if (list.length <= 16) return;
    const current = select.value;
    const popularCodes = new Set([...select.options].map(o => o.value));
    const popGroup = document.createElement("optgroup");
    popGroup.label = "Popüler Ligler";
    for (const opt of [...select.options]) {
      popGroup.appendChild(new Option(opt.textContent, opt.value));
    }
    const rest = list
      .filter(l => l.code && !popularCodes.has(l.code) && (l.results || 0) >= 10)
      .sort((a, b) => String(a.name || a.code).localeCompare(String(b.name || b.code), "tr"));
    if (!rest.length) return;
    const allGroup = document.createElement("optgroup");
    allGroup.label = "Tüm Open-Matchday Ligleri (" + (popularCodes.size + rest.length) + ")";
    for (const l of rest) {
      allGroup.appendChild(new Option(l.name || l.code, l.code));
    }
    select.replaceChildren(popGroup, allGroup);
    if (current) select.value = current;
  } catch {
    // Keep built-in 16 popular leagues when offline/static
  }
}

async function openDay(day, button) {
  button.disabled = true;
  notice("bulletin", day + " canlı fikstürleri ve Pro tahminleri yükleniyor…");
  try {
    if (engineAvailable) {
      await loadLocalBulletin(day);
      return;
    }
    try {
      const resp = await fetch("/api/live-fixtures?date=" + encodeURIComponent(day));
      if (resp.ok) {
        const payload = await resp.json();
        if (payload && Array.isArray(payload.fixtures)) {
          applyLiveFixtures(payload);
          return;
        }
      }
    } catch {
      // Fall through to archive / GitHub fallback on static hosting
    }
    try {
      const archived = await archiveText("bulletin-" + day + ".json");
      useMatchSource(archived, day + " · Arşiv bülteni", day === currentDay());
    } catch {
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
if (get("load-open-matchday")) {
  get("load-open-matchday").onclick = event => loadOpenMatchday(event.currentTarget);
}
if (get("run-open-matchday-backtest")) {
  get("run-open-matchday-backtest").onclick = event => runOpenMatchdayBacktest(event.currentTarget);
}
if (get("close-backtest")) {
  get("close-backtest").onclick = () => { get("backtest-panel").hidden = true; };
}
if (typeof window !== "undefined") {
  hydrateOpenMatchdayLeagues();
}
