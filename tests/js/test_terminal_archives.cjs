"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const root = path.resolve(__dirname, "../..");
const src = [
  "terminal/modules/parsers.js",
  "terminal/modules/ensemble_views.js",
  "terminal/modules/pro_simulator.js",
  "terminal/modules/live_intel.js",
  "terminal/app.js",
].map(rel => fs.readFileSync(path.join(root, rel), "utf8")).join("\n");
const manifest = require(path.join(root, "terminal/archive-sources.json"));
const archiveRoot = "/terminal/archive/";
const localCsv = {
  "tahmin-2026-11-21.csv": "tarih,saat,mac,nesine_kodu\n2026-11-21,18:00,A - B,1\n",
  "kupon-2026-11-21.csv": "kupon,kupon_no,mac,secim,nesine_oran\nK,1,A - B,MS 1,1.42\n",
};
const raw = "https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/";

function boot({host = "127.0.0.1", routeMissing = false, unavailable = []} = {}) {
  const requests = [];
  const html = fs.readFileSync(path.join(root, "terminal/index.html"), "utf8");
  const elements = new Map();
  function element(id) {
    if (!elements.has(id)) elements.set(id, {
      classList: {toggle() {}, add() {}, remove() {}}, value: "", textContent: "", innerHTML: "",
      hidden: html.includes('id="' + id + '" hidden'), handlers: {}, addEventListener(name, fn) { this.handlers[name] = fn; },
      replaceChildren(...items) { this.options = items; this.value = items[0]?.value || ""; },
    });
    return elements.get(id);
  }
  const document = {getElementById: element, querySelectorAll() { return []; }};
  const location = {hostname: host};
  const res = (status, body = "") => ({ok: status === 200, status, async text() { return body; }});
  const fetch = async url => {
    requests.push(url);
    if (url === "/api/terminal" && host === "127.0.0.1") {
      return res(200, JSON.stringify({day:"2026-11-21", run:{state:"ready"},
        local_archives:Object.keys(localCsv).filter(name=>!unavailable.includes(name))}));
    }
    if (url === "archive-sources.json") return res(200, JSON.stringify(manifest));
    if (url.startsWith(archiveRoot) && !routeMissing) {
      const file = url.slice(archiveRoot.length);
      if (host === "127.0.0.1" && Object.hasOwn(localCsv, file) && !unavailable.includes(file)) {
        return res(200, localCsv[file]);
      }
      if (Object.hasOwn(manifest, file) && !unavailable.includes(file)) {
        return res(200, fs.readFileSync(path.join(root, manifest[file][0]), "utf8"));
      }
    }
    if (url.startsWith(raw) && Object.values(manifest).some(([file])=> raw + file === url)) {
      return res(200, fs.readFileSync(path.join(root, url.slice(raw.length)), "utf8"));
    }
    return res(404);
  };
  const context = vm.createContext({document, location, fetch, setTimeout,
    Option: function (text, value) { this.text = text; this.value = value; }});
  vm.runInContext(src, context);
  return {element, requests, ready:()=>new Promise(resolve=>setImmediate(resolve)), parseBulletin: context.parseBulletin, renderCoupons: context.renderCoupons,
    async click(name) {
    const control = element(name);
    await control.handlers.click({currentTarget: control});
    assert.equal(control.disabled, false);
  }};
}

test("local archived fixture, saved coupon, and all three shared boards load", async () => {
  const app = boot();
  await app.ready();
  assert.equal(app.element("load-archive").hidden, false);
  assert.equal(app.element("load-coupons").hidden, false);
  await app.click("load-archive");
  assert.match(app.element("bulletin-source").textContent, /21 Kasım/);
  assert.match(app.element("match-list").innerHTML, /table-bulletin/);
  await app.click("load-coupons");
  assert.match(app.element("coupons-notice").textContent, /güncel öneri değil/);
  assert.match(app.element("coupon-list").innerHTML, /Toplam oran/);
  await app.click("load-arena");
  assert.deepEqual(app.element("arena-date").options.map(o=>o.text), ["2026-11-22", "2026-11-21", "2026-11-20"]);
  assert.equal(app.requests.filter(url=>url.startsWith(raw)).length, 0);
});

test("a partially available archive still opens only its confirmed daily entries", async () => {
  const app = boot({unavailable: ["arena-2026-11-21.json"]});
  await app.click("load-arena");
  assert.deepEqual(app.element("arena-date").options.map(o=>o.text), ["2026-11-22","2026-11-20"]);
  assert.match(app.element("arena-notice").textContent, /2 gün/);
});

test("private archives stay hidden when missing locally or on public hosting", async () => {
  const local = boot({unavailable:["tahmin-2026-11-21.csv"]});
  await local.ready();
  assert.equal(local.element("load-archive").hidden, true);
  assert.equal(local.element("load-coupons").hidden, false);
  const hosted = boot({host:"example.test"});
  assert.equal(hosted.element("load-archive").hidden, true);
  assert.equal(hosted.element("load-coupons").hidden, true);
  assert.equal(hosted.element("load-archive").handlers.click, undefined);
  assert.equal(hosted.element("load-coupons").handlers.click, undefined);
  assert.ok(Object.values(manifest).every(([file])=>!file.startsWith("tahminler/")));
});

test("static hosting falls back to tracked, allowlisted published sources", async () => {
  const app = boot({host:"example.test", routeMissing:true});
  await app.click("load-arena");
  assert.equal(app.requests.filter(url=>url === "archive-sources.json").length, 1);
  assert.equal(app.requests.filter(url=>url.startsWith(raw)).length, 3);
  assert.match(app.element("arena-notice").textContent, /3 gün/);
});

test("midnight CSV uses the Istanbul calendar date without adding one day", () => {
  const app = boot();
  const header = "tarih,saat,mac,nesine_kodu,kickoff_iso\n";
  const rows = app.parseBulletin(header +
    "2026-12-04,02:30,A - B,10,\n" +
    "2026-12-03,02:30,C - D,11,2026-12-03T23:30:00Z\n" +
    "2026-12-04,06:59,E - F,12,2026-12-03T06:59:00\n" +
    "2026-12-04,07:00,G - H,13,\n");
  assert.equal(rows[0].timestamp, Date.parse("2026-12-04T02:30:00+03:00"));
  assert.equal(rows[1].timestamp, rows[0].timestamp);
  assert.equal(rows[2].timestamp, Date.parse("2026-12-04T06:59:00+03:00"));
  assert.equal(rows[3].timestamp, Date.parse("2026-12-04T07:00:00+03:00"));
});

test("midnight coupon remains one coupon while distinct decisions stay separate", () => {
  const app = boot();
  const header = "tarih,kupon,kupon_no,mac,secim,nesine_oran,saat,decision_utc\n";
  const first = "2026-12-03,test,1,A - B,1,1.4,23:00,2026-12-03T19:00:00Z\n";
  const second = "2026-12-04,test,1,C - D,1,1.4,02:30,2026-12-03T19:00:00+00:00\n";
  app.renderCoupons(header + first + second, "Deneme");
  assert.match(app.element("coupons-notice").textContent, /1 kupon · 2 bacak/);
  assert.match(app.element("coupon-list").innerHTML, /2026-12-03 – 2026-12-04 · 2 bacak/);
  const later = "2026-12-05,test,1,E - F,1,1.4,02:30,2026-12-04T19:00:00Z\n";
  app.renderCoupons(header + first + second + later, "Deneme");
  assert.match(app.element("coupons-notice").textContent, /2 kupon · 3 bacak/);
  app.renderCoupons(header + first.replace(/2026-12-03T19:00:00Z/, "") +
    second.replace(/2026-12-03T19:00:00\+00:00/, ""), "Eski rapor");
  assert.match(app.element("coupons-notice").textContent, /1 kupon · 2 bacak/);
});

test("a deep research row must match the full fixture and must not be ambiguous", () => {
  const app = boot(), main = {code:7, home:"A", away:"B", kickoff_iso:"2026-12-04T17:00:00+00:00"};
  const right = {code:7, match:"a - B", kickoff_iso:"2026-12-04T20:00:00+03:00", marker:"ok"};
  const wrongTeam = {...right, match:"C - D", marker:"other teams"};
  const wrongDate = {...right, kickoff_iso:"2026-12-05T20:00:00+03:00", marker:"other date"};
  const model = (deep_research) => app.parseBulletin(JSON.stringify({matches:[main], deep_research}))[0];
  assert.equal(model([wrongDate, wrongTeam]).deep, undefined);
  assert.equal(model([wrongDate, right, wrongTeam]).deep.marker, "ok");
  assert.equal(model([right, {...right, marker:"duplicate"}]).deep, undefined);
});

test("invalid imported calendar dates and duplicate CSV price headers fail closed", () => {
  const app = boot();
  const rows = app.parseBulletin("tarih,saat,mac,nesine_kodu,kickoff_iso\n" +
    "2026-02-30,18:30,A - B,1,\n" +
    "2026-12-04,19:30,C - D,2,2026-02-30T18:30:00+03:00\n" +
    "2028-02-29,18:30,E - F,3,\n");
  assert.equal(rows.find(r=>r.code==="1").timestamp, null);
  assert.equal(rows.find(r=>r.code==="2").timestamp, null);
  assert.equal(rows.find(r=>r.code==="3").timestamp, Date.parse("2028-02-29T15:30:00Z"));
  assert.throws(()=>app.renderCoupons("kupon,kupon_no,mac,secim,nesine_oran,nesine_oran\nK,1,A - B,MS 1,1.24,9.99\n","import"),/tekrar eden sütun/);
});

test("bulletin conceals non-normalized 1X2 and order-dependent selection conflicts", async () => {
  const app = boot();
  await app.ready();
  const m = {code: 10, home:"A", away:"B", fair_1x2:[.8,.8,.8],
    offered_selections:[{key:"a", name:"MS 1"}, {key:"b", name:"MS 2"}],
    en_yuksek_5:[{name:"MS 1", p:.62}]};
  const one = {key:"a", name:"MS 1", fair_prob:.31};
  const two = {...one, fair_prob:.62};
  const clean = {key:"b", name:"MS 2", fair_prob:.22};
  const read = (fixture, selections) => app.parseBulletin(JSON.stringify({matches:[{...fixture,selections}]}))[0];
  for (const selections of [[one,two,clean], [two,one,clean]]) {
    const row = read(m,selections);
    assert.equal(row.outcome.length,0);
    assert.equal(row.other.length,1);
    assert.equal(row.other[0].name,"MS 2");
    assert.equal(row.top[0].name,"MS 2");
    assert.ok(row.bulletinWarning);
  }
  const valid = read({...m, fair_1x2:[.5,.3,.2], offered_selections:[...m.offered_selections,m.offered_selections[0]]},[one,one,clean]);
  assert.deepEqual(Array.from(valid.outcome),[.5,.3,.2]);
  assert.equal(valid.other.length,2);
  assert.equal(valid.bulletinWarning,"");
});

