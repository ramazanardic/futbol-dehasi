"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const root = path.resolve(__dirname, "../..");
const src = fs.readFileSync(path.join(root, "terminal/app.js"), "utf8");
const manifest = require(path.join(root, "terminal/archive-sources.json"));
const archiveRoot = "/terminal/archive/";
const raw = "https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/";

function boot({host = "127.0.0.1", routeMissing = false, unavailable = []} = {}) {
  const requests = [];
  const elements = new Map();
  function element(id) {
    if (!elements.has(id)) elements.set(id, {
      classList: {toggle() {}, add() {}, remove() {}}, value: "", textContent: "", innerHTML: "",
      handlers: {}, addEventListener(name, fn) { this.handlers[name] = fn; },
      replaceChildren(...items) { this.options = items; this.value = items[0]?.value || ""; },
    });
    return elements.get(id);
  }
  const document = {getElementById: element, querySelectorAll() { return []; }};
  const location = {hostname: host};
  const res = (status, body = "") => ({ok: status === 200, status, async text() { return body; }});
  const fetch = async url => {
    requests.push(url);
    if (url === "archive-sources.json") return res(200, JSON.stringify(manifest));
    if (url.startsWith(archiveRoot) && !routeMissing) {
      const file = url.slice(archiveRoot.length);
      if (Object.hasOwn(manifest, file) && !unavailable.includes(file)) {
        return res(200, fs.readFileSync(path.join(root, manifest[file][0]), "utf8"));
      }
    }
    if (url.startsWith(raw) && Object.values(manifest).some(([file])=> raw + file === url)) {
      return res(200, fs.readFileSync(path.join(root, url.slice(raw.length)), "utf8"));
    }
    return res(404);
  };
  vm.runInNewContext(src, {document, location, fetch, setTimeout,
    Option: function (text, value) { this.text = text; this.value = value; }});
  return {element, requests, async click(name) {
    const control = element(name);
    await control.handlers.click({currentTarget: control});
    assert.equal(control.disabled, false);
  }};
}

test("local archived fixture, saved coupon, and all three shared boards load", async () => {
  const app = boot();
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

test("static hosting falls back to tracked, allowlisted published sources", async () => {
  const app = boot({host:"example.test", routeMissing:true});
  await app.click("load-arena");
  assert.equal(app.requests.filter(url=>url === "archive-sources.json").length, 1);
  assert.equal(app.requests.filter(url=>url.startsWith(raw)).length, 3);
  assert.match(app.element("arena-notice").textContent, /3 gün/);
});
