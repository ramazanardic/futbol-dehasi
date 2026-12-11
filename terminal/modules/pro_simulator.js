"use strict";

/* QuantFoot Terminal — Pro Match Forecast Simulator & Calibration Loop Hydration */

function model(homeXg, awayXg) {
  const dc = globalThis.QuantFootDixonColes;
  if (dc && typeof dc.dixonColesModel === "function") {
    return dc.dixonColesModel(homeXg, awayXg, { formatLine: line => format.format(line) });
  }
  throw new Error("Dixon-Coles simülasyon modülü yüklenemedi.");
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
  // Walk-forward evidence (reports/research/model_vs_piyasa.md): the sharp price should dominate.
  const marketWeight = mktWeightPct === null ? 0.97 : Math.max(0, Math.min(97, mktWeightPct)) / 100;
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

async function hydrateCalibrationLoop() {
  const panel = get("clv-loop-panel");
  if (!panel) return;
  try {
    const resp = await fetch("/api/calibration-loop");
    if (!resp.ok) return;
    const data = await resp.json();
    if (data && typeof data.total_records === "number") {
      renderCalibrationLoopCard(data);
      panel.hidden = false;
    }
  } catch {
    // Static hosting fallback: keep calibration card hidden when API is unavailable
  }
}
