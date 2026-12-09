/* QuantFoot Pro Match Forecasting Engine (Browser + Node.js UMD).
 * Implements:
 * - Dixon-Coles (1997) bivariate Poisson scoreline matrix
 * - Exact Power devigging for sharp global markets
 * - ClubElo rating-to-1X2 prior
 * - Logarithmic Opinion Pool (Fundamental + Elo + Sharp Market fusion)
 * - Shannon entropy & model-vs-market Jensen-Shannon certainty profiling
 */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }
  if (root) {
    root.QuantFootDixonColes = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const DEFAULT_RHO = -0.10;
  const MAX_GOALS = 30;
  const EPS = 1e-12;

  function normalize(probs) {
    const clean = probs.map((p) => Math.max(EPS, Number(p) || 0));
    const total = clean.reduce((a, b) => a + b, 0);
    return clean.map((p) => p / total);
  }

  function devigPower(odds) {
    if (!Array.isArray(odds) || odds.length < 2) {
      throw new RangeError("At least two decimal odds are required");
    }
    const clean = odds.map(Number);
    if (clean.some((o) => !Number.isFinite(o) || o <= 1.0)) {
      throw new RangeError("All decimal odds must exceed 1.0");
    }
    const inv = clean.map((o) => 1 / o);
    const overround = inv.reduce((a, b) => a + b, 0);
    if (overround <= 1.0 + 1e-12) return normalize(inv);

    let lo = 1.0;
    let hi = 2.0;
    while (inv.reduce((acc, p) => acc + Math.pow(p, hi), 0) > 1.0 && hi < 64.0) {
      hi *= 2.0;
    }
    for (let i = 0; i < 80; i += 1) {
      const mid = 0.5 * (lo + hi);
      const sum = inv.reduce((acc, p) => acc + Math.pow(p, mid), 0);
      if (sum > 1.0) lo = mid;
      else hi = mid;
    }
    const k = 0.5 * (lo + hi);
    return normalize(inv.map((p) => Math.pow(p, k)));
  }

  function logOpinionPool(vectors, weights) {
    if (!Array.isArray(vectors) || !vectors.length) {
      throw new RangeError("At least one probability vector is required");
    }
    const k = vectors[0].length;
    const rawW = Array.isArray(weights) && weights.length === vectors.length
      ? weights.map((w) => Math.max(0, Number(w) || 0))
      : vectors.map(() => 1 / vectors.length);
    const sumW = rawW.reduce((a, b) => a + b, 0);
    const w = sumW > 0 ? rawW.map((x) => x / sumW) : vectors.map(() => 1 / vectors.length);

    const acc = new Array(k).fill(0);
    for (let m = 0; m < vectors.length; m += 1) {
      const vec = normalize(vectors[m]);
      for (let i = 0; i < k; i += 1) {
        acc[i] += w[m] * Math.log(vec[i]);
      }
    }
    const maxLog = Math.max(...acc);
    return normalize(acc.map((v) => Math.exp(v - maxLog)));
  }

  function eloTo1x2(homeElo, awayElo, neutral) {
    const diff = (Number(homeElo) - Number(awayElo)) + (neutral ? 0 : 55);
    const eHome = 1 / (1 + Math.pow(10, -diff / 400));
    const pDraw = Math.max(0.08, Math.min(0.32, 0.285 * Math.exp(-Math.pow(diff / 340, 2))));
    const rem = 1 - pDraw;
    const pHome = Math.max(0.01, Math.min(rem - 0.01, eHome - 0.5 * pDraw));
    const pAway = Math.max(0.01, rem - pHome);
    return normalize([pHome, pDraw, pAway]);
  }

  function jensenShannonDivergence(p, q) {
    const pn = normalize(p);
    const qn = normalize(q);
    let klP = 0;
    let klQ = 0;
    for (let i = 0; i < pn.length; i += 1) {
      const m = 0.5 * (pn[i] + qn[i]);
      klP += pn[i] * Math.log(pn[i] / m);
      klQ += qn[i] * Math.log(qn[i] / m);
    }
    return Math.max(0, 0.5 * (klP + klQ));
  }

  function predictabilityProfile(probs1x2, market1x2) {
    const pn = normalize(probs1x2);
    const entropy = -pn.reduce((acc, p) => acc + p * Math.log(p), 0);
    const normEntropy = entropy / Math.log(pn.length);
    const certainty = Math.max(0, Math.min(1, 1 - normEntropy));
    const jsd = market1x2 ? jensenShannonDivergence(pn, market1x2) : 0;
    const agreement = Math.max(0, Math.min(1, 1 - jsd / Math.log(2)));
    const confidence = market1x2 ? certainty * (0.7 + 0.3 * agreement) : certainty;
    let tier = "Yüksek Belirsizlik";
    if (confidence >= 0.22 && agreement >= 0.85) tier = "Yüksek Güven";
    else if (confidence >= 0.08 && agreement >= 0.72) tier = "Orta Güven";
    return { entropy, normEntropy, certainty, jsd, agreement, confidence, tier };
  }

  function poissonDist(mean, maxGoals) {
    const cap = Number.isInteger(maxGoals) && maxGoals > 0 ? maxGoals : MAX_GOALS;
    if (!Number.isFinite(mean) || mean < 0) {
      throw new RangeError("mean must be a finite non-negative number");
    }
    if (mean === 0) {
      const zeros = new Array(cap + 1).fill(0);
      zeros[0] = 1;
      return zeros;
    }
    const values = [Math.exp(-mean)];
    for (let i = 1; i <= cap; i += 1) {
      values.push((values[i - 1] * mean) / i);
    }
    return values;
  }

  function effectiveRho(homeXg, awayXg, rho) {
    if (!Number.isFinite(rho) || rho === 0 || homeXg <= 0 || awayXg <= 0) {
      return 0;
    }
    if (rho < 0) {
      const bound = -0.95 / Math.max(homeXg, awayXg, 1e-9);
      return Math.max(rho, bound);
    }
    const bound = 0.95 / Math.max(homeXg * awayXg, 1, 1e-9);
    return Math.min(rho, bound);
  }

  function dixonColesTau(h, a, homeXg, awayXg, rho) {
    if (h === 0 && a === 0) return Math.max(0, 1 - homeXg * awayXg * rho);
    if (h === 0 && a === 1) return Math.max(0, 1 + homeXg * rho);
    if (h === 1 && a === 0) return Math.max(0, 1 + awayXg * rho);
    if (h === 1 && a === 1) return Math.max(0, 1 - rho);
    return 1;
  }

  function dixonColesModel(homeXg, awayXg, options) {
    const opts = options || {};
    const requestedRho = typeof opts.rho === "number" ? opts.rho : DEFAULT_RHO;
    const rho = effectiveRho(homeXg, awayXg, requestedRho);
    const formatLine = typeof opts.formatLine === "function"
      ? opts.formatLine
      : (line) => String(line).replace(".", ",");

    const cap = Number.isInteger(opts.maxGoals) && opts.maxGoals > 0 ? opts.maxGoals : MAX_GOALS;
    const home = poissonDist(homeXg, cap);
    const away = poissonDist(awayXg, cap);
    const rawScores = [];
    let mass = 0;

    for (let h = 0; h < home.length; h += 1) {
      const ph = home[h];
      if (ph === 0) continue;
      for (let a = 0; a < away.length; a += 1) {
        const pa = away[a];
        if (pa === 0) continue;
        const p = ph * pa * dixonColesTau(h, a, homeXg, awayXg, rho);
        if (p > 0) {
          rawScores.push({ h, a, p });
          mass += p;
        }
      }
    }

    const norm = mass > 0 ? mass : 1;
    const scores = rawScores.map((s) => ({ h: s.h, a: s.a, p: s.p / norm }));
    const chance = (rule) => {
      let total = 0;
      for (const s of scores) {
        if (rule(s.h, s.a)) total += s.p;
      }
      return Math.min(1, Math.max(0, total));
    };

    const selections = [
      ["MS 1", "Maç sonucu", chance((h, a) => h > a)],
      ["MS X", "Maç sonucu", chance((h, a) => h === a)],
      ["MS 2", "Maç sonucu", chance((h, a) => h < a)],
      ["ÇŞ 1X", "Çifte şans", chance((h, a) => h >= a)],
      ["ÇŞ 12", "Çifte şans", chance((h, a) => h !== a)],
      ["ÇŞ X2", "Çifte şans", chance((h, a) => h <= a)],
      ["KG Var", "Karşılıklı gol", chance((h, a) => h > 0 && a > 0)],
      ["KG Yok", "Karşılıklı gol", chance((h, a) => h === 0 || a === 0)],
    ];

    for (const line of [1.5, 2.5, 3.5]) {
      const label = formatLine(line);
      selections.push(
        [label + " Alt", "Alt/Üst", chance((h, a) => h + a < line)],
        [label + " Üst", "Alt/Üst", chance((h, a) => h + a > line)]
      );
    }

    for (const line of [0.5, 1.5, 2.5]) {
      const label = formatLine(line);
      for (const [team, fn] of [["Ev sahibi", (h) => h], ["Deplasman", (_h, a) => a]]) {
        const family = team + " golleri";
        selections.push(
          [team + " " + label + " Alt", family, chance((h, a) => fn(h, a) < line)],
          [team + " " + label + " Üst", family, chance((h, a) => fn(h, a) > line)]
        );
      }
    }

    const topScores = [...scores].sort((x, y) => y.p - x.p).slice(0, 5);
    const matrix5x5 = Array.from({ length: 5 }, () => new Array(5).fill(0));
    for (const s of scores) {
      if (s.h < 5 && s.a < 5) matrix5x5[s.h][s.a] = s.p;
    }
    return {
      rho,
      selections: selections.map(([name, family, p]) => ({ name, family, p, odds: null })),
      scores: topScores,
      allScores: scores,
      matrix5x5,
    };
  }

  function reconcileLambdas(homeXg, awayXg, target1x2, rho) {
    const total = Math.max(0.2, homeXg + awayXg);
    const targetMargin = target1x2[0] - target1x2[2];
    const searchCap = Math.min(MAX_GOALS, Math.max(8, Math.ceil(total + 5)));
    let lo = 0.08;
    let hi = 0.92;
    for (let i = 0; i < 24; i += 1) {
      const mid = 0.5 * (lo + hi);
      const cand = dixonColesModel(total * mid, total * (1 - mid), { rho, maxGoals: searchCap });
      const p1 = cand.selections.find((s) => s.name === "MS 1").p;
      const p2 = cand.selections.find((s) => s.name === "MS 2").p;
      if (p1 - p2 < targetMargin) lo = mid;
      else hi = mid;
    }
    const share = 0.5 * (lo + hi);
    return [total * share, total * (1 - share)];
  }

  function proMatchForecast(params) {
    const opts = params || {};
    const rawHomeXg = Number(opts.homeXg);
    const rawAwayXg = Number(opts.awayXg);
    if (!Number.isFinite(rawHomeXg) || !Number.isFinite(rawAwayXg) || rawHomeXg < 0 || rawAwayXg < 0) {
      throw new RangeError("homeXg and awayXg must be finite non-negative numbers");
    }
    const rhoReq = typeof opts.rho === "number" && Number.isFinite(opts.rho) ? opts.rho : DEFAULT_RHO;
    const hPct = Number(opts.homeLineupPct);
    const aPct = Number(opts.awayLineupPct);
    const hAdj = Math.max(0.72, Math.min(1.28, 1 + (Number.isFinite(hPct) ? hPct : 0) / 100));
    const aAdj = Math.max(0.72, Math.min(1.28, 1 + (Number.isFinite(aPct) ? aPct : 0) / 100));
    const adjH = Math.max(0.05, Math.min(10, rawHomeXg * hAdj));
    const adjA = Math.max(0.05, Math.min(10, rawAwayXg * aAdj));

    const fund = dixonColesModel(adjH, adjA, { rho: rhoReq, formatLine: opts.formatLine });
    const getSel = (m, name) => m.selections.find((s) => s.name === name).p;
    const fund1x2 = [getSel(fund, "MS 1"), getSel(fund, "MS X"), getSel(fund, "MS 2")];

    const components = [fund1x2];
    let market1x2 = null;
    let elo1x2 = null;

    if (Number.isFinite(opts.homeElo) && Number.isFinite(opts.awayElo)) {
      elo1x2 = eloTo1x2(opts.homeElo, opts.awayElo, Boolean(opts.neutral));
    }
    if (Array.isArray(opts.sharpOdds1x2) && opts.sharpOdds1x2.length === 3 &&
        opts.sharpOdds1x2.every((o) => Number.isFinite(o) && o > 1.0)) {
      market1x2 = devigPower(opts.sharpOdds1x2);
    }

    const rawMktW = Number(opts.marketWeight ?? 0.45);
    const wMkt = market1x2 ? Math.max(0, Math.min(0.85, Number.isFinite(rawMktW) ? rawMktW : 0.45)) : 0;
    const wElo = elo1x2 ? 0.15 : 0;
    const wFund = Math.max(0.10, 1 - wMkt - wElo);

    const weights = [wFund];
    if (elo1x2) { components.push(elo1x2); weights.push(wElo); }
    if (market1x2) { components.push(market1x2); weights.push(wMkt); }

    const fused1x2 = components.length > 1 ? logOpinionPool(components, weights) : fund1x2;
    const [finalH, finalA] = components.length > 1
      ? reconcileLambdas(adjH, adjA, fused1x2, fund.rho)
      : [adjH, adjA];

    const finalModel = components.length > 1
      ? dixonColesModel(finalH, finalA, { rho: rhoReq, formatLine: opts.formatLine })
      : fund;
    const final1x2 = [getSel(finalModel, "MS 1"), getSel(finalModel, "MS X"), getSel(finalModel, "MS 2")];
    const uncertainty = predictabilityProfile(final1x2, market1x2);

    return {
      ...finalModel,
      finalHomeXg: finalH,
      finalAwayXg: finalA,
      fundamental1x2: fund1x2,
      elo1x2,
      market1x2,
      fused1x2: final1x2,
      uncertainty,
    };
  }

  return {
    DEFAULT_RHO,
    devigPower,
    logOpinionPool,
    eloTo1x2,
    predictabilityProfile,
    poissonDist,
    effectiveRho,
    dixonColesTau,
    dixonColesModel,
    proMatchForecast,
  };
});
