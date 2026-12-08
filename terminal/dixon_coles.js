/* Dixon-Coles (1997) bivariate Poisson score simulator for QuantFoot Terminal.
 * Works both in the browser (window.QuantFootDixonColes) and in Node.js (module.exports).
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

    const home = poissonDist(homeXg);
    const away = poissonDist(awayXg);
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
    return {
      rho,
      selections: selections.map(([name, family, p]) => ({ name, family, p, odds: null })),
      scores: topScores,
      allScores: scores,
    };
  }

  return {
    DEFAULT_RHO,
    poissonDist,
    effectiveRho,
    dixonColesTau,
    dixonColesModel,
  };
});
