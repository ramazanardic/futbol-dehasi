"use strict";

/* QuantFoot Terminal — Match Detail, 5-Model Ensemble, Backtest & CLV Views */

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

function renderCalibrationLoopCard(summary) {
  const container = get("clv-loop-body");
  if (!container || !summary) return;
  const fmt4 = v => v == null ? "—" : new Intl.NumberFormat("tr-TR", {minimumFractionDigits: 4, maximumFractionDigits: 4}).format(v);
  const clvPp = summary.mean_best_clv_pp != null
    ? (summary.mean_best_clv_pp >= 0 ? "+" : "") + format.format(summary.mean_best_clv_pp * 100) + " pp"
    : "—";
  const weights = summary.active_weights || {};
  const weightLabels = {
    dixon_coles: "Dixon-Coles",
    bivariate_poisson: "Bivariate Poisson",
    gas_poisson: "GAS-Poisson",
    pi_ratings: "Pi-Ratings",
    club_elo: "ClubElo",
  };
  const weightTags = Object.entries(weightLabels)
    .filter(([k]) => weights[k] != null)
    .map(([k, lbl]) => '<span class="tag">' + escapeHtml(lbl) + ' ' + pct(weights[k]) + '</span>')
    .join("");
  const items = [
    ["Kayıtlı Tahmin", whole.format(summary.total_records || 0)],
    ["Kapanan Maç", whole.format(summary.settled_count || 0)],
    ["Ort. Kapanış CLV", clvPp],
    ["Ort. RPS", fmt4(summary.mean_rps)],
    ["Aktif Sıcaklık", "T=" + display(summary.active_temperature ?? 1.0)],
  ];
  container.innerHTML = '<div class="metrics">' + items.map(([k, v]) =>
    '<div class="metric"><span>' + escapeHtml(k) + '</span><strong>' + escapeHtml(v) + '</strong></div>'
  ).join("") + '</div>'
    + (weightTags ? '<div class="tags section-space">' + weightTags + '</div>' : '')
    + '<p class="muted section-space">Otomatik kalibrasyon eşiği: '
    + whole.format(summary.min_settled_for_recalibration || 45)
    + ' kapanan maç · '
    + (summary.last_recalibrated_utc ? 'Son kalibrasyon: ' + escapeHtml(summary.last_recalibrated_utc) : 'Varsayılan öncül ağırlıklar aktif')
    + '.</p>';
}
