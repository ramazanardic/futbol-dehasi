/* Futbol Dehası masaüstü ön yüzü. Python'a window.pywebview.api ile bağlanır; ağ isteği yapmaz. */
"use strict";

const durum = {
  ekran: "liste", gun: null, bugun: null, yarin: null, listeler: {}, filtre: "", sadeceGol: false, sirala: "lig",
  aktifIs: null, sorgu: null, detayGeri: "liste", sonuc: null, baslangic: null, hazirlar: {}, oto: null, karne: null, karneGun: null, dilimPazar: "MS (1X2)",
};
const logoOnbellek = new Map();

/* ------------------------------------------------------------------ yardımcılar */
function h(tag, attrs, ...cocuklar) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v === null || v === undefined || v === false) continue;
    if (k === "class") el.className = v;
    else if (k === "html") el.innerHTML = v;
    else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (k === "style" && typeof v === "object") Object.assign(el.style, v);
    else el.setAttribute(k, v === true ? "" : v);
  }
  for (const c of cocuklar.flat(Infinity)) {
    if (c === null || c === undefined || c === false) continue;
    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
  }
  return el;
}
const $ = (s) => document.querySelector(s);

function yuzde(p, ondalik) {
  if (p === null || p === undefined || Number.isNaN(p)) return "—";
  const v = 100 * p;
  const basamak = ondalik !== undefined ? ondalik : (v < 10 && v > 0 ? 1 : 0);
  return "%" + v.toFixed(basamak).replace(".", ",");
}
function yuzdeEl(p, cls) {
  if (p === null || p === undefined) return h("span", { class: cls || "" }, "—");
  const s = yuzde(p).slice(1);
  return h("span", { class: cls || "" }, h("span", { class: "yuzde" }, "%"), s);
}
function sayi(v, b = 1) { return v === null || v === undefined ? "—" : Number(v).toFixed(b).replace(".", ","); }
const AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"];
function tarihYazi(iso) {
  if (!iso) return "";
  const [y, m, d] = iso.split("-").map(Number);
  return `${d} ${AYLAR[m - 1]} ${y}`;
}
function trUpper(s) { return String(s || "").toLocaleUpperCase("tr-TR"); }
function basHarf(ad) {
  const kelimeler = String(ad || "?").replace(/\b(FC|SC|CF|AFC|FK|SK|AC|CD|SV|JK)\b/gi, "").trim().split(/\s+/);
  return trUpper((kelimeler[0] || "?")[0] + (kelimeler[1] ? kelimeler[1][0] : (kelimeler[0] || "")[1] || ""));
}
function bildir(metin, risk) {
  const el = $("#bildirim");
  el.textContent = metin;
  el.classList.toggle("risk", !!risk);
  el.hidden = false;
  clearTimeout(bildir.t);
  bildir.t = setTimeout(() => { el.hidden = true; }, 5200);
}

/* ------------------------------------------------------------------ köprü */
function api() { return window.pywebview && window.pywebview.api; }
/* pywebview önce boş "api" nesnesini, sonra yöntemleri koyar: yalnız yöntemler gelince hazırız (yoksa ilk
   çağrı "baslangic is not a function" ile düşer ve ekran boş kalır). */
function apiHazir() { const a = api(); return !!(a && typeof a.baslangic === "function"); }
const hazir = new Promise((coz) => {
  if (apiHazir()) return coz();
  window.addEventListener("pywebviewready", () => { if (apiHazir()) coz(); });
  const t = setInterval(() => { if (apiHazir()) { clearInterval(t); coz(); } }, 50);
});

window.uyg = {
  olay(ad, veri) {
    if (ad === "liste" && veri && veri.gun) {
      durum.listeler[veri.gun] = veri;
      if (durum.ekran === "liste" && durum.gun === veri.gun) {
        // Arka planda gelen yeni liste: başlık, arama kutusu ve kaydırma yerinde kalır, yalnız gövde yenilenir.
        const y = window.scrollY;
        if ($("#liste-govde")) listeGovdesiCiz(); else listeCiz();
        window.scrollTo(0, y);
      }
      hazirlariYukle(veri.gun);
    } else if (ad === "karne") {
      if (durum.ekran === "karne") karneYukle(durum.karneGun);
    } else if (ad === "durum" && veri) {
      durumCiz(veri);
    } else if (ad === "hazir" && veri && veri.gun) {
      hazirIsaretle(veri.gun, veri.anahtar);
    } else if (ad === "liste_hata" && veri) {
      if (durum.gun === veri.gun) bildir("Liste yenilenemedi: " + veri.hata, true);
    } else if (ad === "ilerleme" && veri && durum.aktifIs === veri.kimlik) {
      adimlariCiz(veri.adimlar);
    } else if (ad === "is_bitti" && veri && durum.aktifIs === veri.kimlik) {
      isBitti(veri);
    }
  },
};

/* ------------------------------------------------------------------ logolar */
function logoEl(ad, url, cls, tur) {
  const kap = h("span", { class: `logo yer ${cls || ""}`, "aria-hidden": "true" }, basHarf(ad));
  const anahtar = `${tur || "t"}|${ad}`;
  const uygula = (veri) => {
    if (!veri) return;
    kap.classList.remove("yer");
    kap.textContent = "";
    kap.append(h("img", { src: veri, alt: "" }));
  };
  if (logoOnbellek.has(anahtar)) {
    const v = logoOnbellek.get(anahtar);
    if (v && typeof v.then === "function") v.then(uygula); else uygula(v);
    return kap;
  }
  const istek = hazir.then(() => (tur === "lig" ? api().lig_logo(ad, url || null) : api().logo(ad, url || null)))
    .catch(() => null);
  logoOnbellek.set(anahtar, istek);
  istek.then((v) => { logoOnbellek.set(anahtar, v); uygula(v); });
  return kap;
}

/* ------------------------------------------------------------------ gezinme */
function goster(ekran) {
  durum.ekran = ekran;
  for (const el of document.querySelectorAll(".ekran")) el.hidden = el.id !== `ekran-${ekran}`;
  const sekmeAdi = ekran === "detay" ? durum.detayGeri : ekran;
  for (const b of document.querySelectorAll(".sekme")) {
    if (b.dataset.git === sekmeAdi) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current");
  }
  window.scrollTo(0, 0);
  if (ekran === "liste") listeYukle(durum.gun);
  if (ekran === "analiz") analizCiz();
  if (ekran === "gecmis") gecmisCiz();
  if (ekran === "karne") karneYukle(durum.karneGun);
}
document.addEventListener("click", (e) => {
  const git = e.target.closest("[data-git]");
  if (git) { goster(git.dataset.git); }
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && durum.ekran === "detay") { goster(durum.detayGeri); }
  if (e.key === "/" && durum.ekran === "liste" && document.activeElement.tagName !== "INPUT") {
    e.preventDefault();
    const a = $("#liste-ara"); if (a) a.focus();
  }
  if (e.altKey && ["1", "2", "3", "4"].includes(e.key)) { goster(["liste", "analiz", "gecmis", "karne"][Number(e.key) - 1]); }
});

/* ------------------------------------------------------------------ günün tahminleri */
async function listeYukle(gun, zorla) {
  await hazir;
  durum.gun = gun || durum.gun || durum.bugun;
  if (!durum.listeler[durum.gun] || zorla) {
    if (!durum.listeler[durum.gun]) listeCiz();
    try {
      durum.listeler[durum.gun] = await api().gunun_listesi(durum.gun, !!zorla);
      durum.listeZamani = Date.now();
    } catch (err) {
      durum.listeler[durum.gun] = { hata: "Liste hazırlanamadı: uygulama motoruna ulaşılamadı. Yeniden deneyin; sürerse uygulamayı kapatıp açın.", maclar: [] };
    }
  }
  listeCiz();
  hazirlariYukle(durum.gun);
}

/* Gün dönümü ve eskiyen liste. Uygulama gece boyu açık kalabilir: TSİ günü değişince Bugün/Yarın yer değiştirir;
   veri hiç gelmese de liste 15 dakikada bir yeniden istenir ki "eski fiyat" işareti donmasın. */
const LISTE_YENILE_MS = 15 * 60 * 1000;
function tsiGunu(ms) { return new Date(ms + 3 * 3600 * 1000).toISOString().slice(0, 10); }
function gunleriKur(bugun, yarin) {
  if (!bugun || bugun === durum.bugun) return false;
  const eski = durum.bugun;
  durum.bugun = bugun; durum.yarin = yarin;
  if (!durum.gun || durum.gun < bugun) durum.gun = bugun;
  if (eski) delete durum.listeler[eski];
  $("#tarih-etiketi").textContent = trUpper(tarihYazi(bugun));
  return !!eski;
}
function gunKontrol(simdi) {
  if (!durum.bugun) return;
  const degisti = gunleriKur(tsiGunu(simdi), tsiGunu(simdi + 24 * 3600 * 1000));
  if (degisti || simdi - (durum.listeZamani || simdi) >= LISTE_YENILE_MS) {
    durum.listeZamani = simdi;
    delete durum.listeler[durum.gun === durum.bugun ? durum.yarin : durum.bugun];
    if (durum.ekran === "liste") listeTazele(); else delete durum.listeler[durum.gun];
  }
}
async function listeTazele() {
  const gun = durum.gun;
  try { durum.listeler[gun] = await api().gunun_listesi(gun, false); } catch (err) { return; }
  if (durum.gun === gun && durum.ekran === "liste") { listeCiz(); hazirlariYukle(gun); }
}

/* Önceden hazırlanmış analizler: satırda küçük kobalt nokta, tıklanınca anında açılır. */
async function hazirlariYukle(gun) {
  if (!gun) return;
  await hazir;
  try {
    durum.hazirlar[gun] = new Set(await api().hazir_anahtarlar(gun));
  } catch (err) { return; }
  for (const anahtar of durum.hazirlar[gun]) hazirIsaretle(gun, anahtar, true);
}
function hazirIsaretle(gun, anahtar, yalnizCiz) {
  if (!yalnizCiz) (durum.hazirlar[gun] = durum.hazirlar[gun] || new Set()).add(anahtar);
  if (durum.gun !== gun) return;
  for (const b of document.querySelectorAll(".satir[data-anahtar]")) {
    if (b.dataset.anahtar !== anahtar) continue;
    const saat = b.querySelector(".saat");
    if (saat && !saat.querySelector(".hazir-nokta")) saat.append(hazirNokta());
  }
}
function hazirNokta() { return h("span", { class: "hazir-nokta", title: "Analiz hazır: anında açılır" }); }

function listeBasligi(veri) {
  const gunlerde = (g) => h("button", { type: "button", "aria-pressed": String(durum.gun === g),
    onclick: () => { durum.gun = g; listeYukle(g); } }, g === durum.bugun ? "Bugün" : "Yarın");
  const sayi = veri && veri.maclar ? gorunenMaclar(veri).length : null;
  const baslik = sayi === null ? (durum.gun === durum.bugun ? "Bugünün maçları" : "Yarının maçları")
    : `${durum.gun === durum.bugun ? "Bugün" : "Yarın"} ${sayi} maç`;
  const ara = h("input", { class: "ara", id: "liste-ara", type: "search", placeholder: "Takım ya da lig ara",
    "aria-label": "Takım ya da lig ara", value: durum.filtre,
    oninput: (e) => { durum.filtre = e.target.value; listeGovdesiCiz(); } });
  const gol = h("label", { class: "secim" },
    h("input", { type: "checkbox", checked: durum.sadeceGol, onchange: (e) => { durum.sadeceGol = e.target.checked; listeGovdesiCiz(); } }),
    "Yalnız gol fiyatı olanlar");
  const siralama = (s, ad) => h("button", { type: "button", "aria-pressed": String(durum.sirala === s),
    onclick: () => { durum.sirala = s; listeCiz(); } }, ad);
  return [
    h("p", { class: "kategori" }, `GÜNÜN TAHMİNLERİ · ${trUpper(tarihYazi(durum.gun))}`),
    h("div", { class: "ust-satir" },
      h("h1", { class: "baslik", id: "liste-baslik" }, baslik),
      h("div", { class: "sag" }, ara, gol, h("div", { class: "hap-grup", role: "group", "aria-label": "Sıralama" },
        siralama("lig", "Lige göre"), siralama("emin", "En emin")), h("div", { class: "hap-grup", role: "group", "aria-label": "Gün" },
        gunlerde(durum.bugun), gunlerde(durum.yarin)))),
  ];
}

function gorunenMaclar(veri) {
  const simdi = Date.now();
  const q = durum.filtre.trim().toLocaleLowerCase("tr-TR");
  return (veri.maclar || []).filter((m) => {
    if (Date.parse(m.baslama_utc) <= simdi) return false;
    if (durum.sadeceGol && !m.gol_fiyati) return false;
    if (!q) return true;
    return `${m.ev} ${m.dep} ${m.lig}`.toLocaleLowerCase("tr-TR").includes(q);
  });
}

function listeCiz() {
  const kok = $("#ekran-liste");
  const veri = durum.listeler[durum.gun];
  kok.replaceChildren(...listeBasligi(veri), h("div", { id: "liste-govde" }));
  listeGovdesiCiz();
}

function kiyasEl(ms, kucuk) {
  const [p1, px, p2] = ms;
  const k = h("div", { class: "kiyas" },
    h("span", { class: "sol sayi" }, yuzde(p1)),
    h("span", { class: "orta etiket" }, `X ${yuzde(px)}`),
    h("span", { class: "sag sayi" }, yuzde(p2)),
    h("div", { class: `cubuk${kucuk ? "" : " genis"}` },
      h("span", { class: "k", style: { width: `${100 * (p1 || 0)}%` } }),
      h("span", { class: "x", style: { width: `${100 * (px || 0)}%` } }),
      h("span", { class: "f", style: { width: `${100 * (p2 || 0)}%` } })));
  return k;
}

function listeGovdesiCiz() {
  const govde = $("#liste-govde");
  if (!govde) return;
  const veri = durum.listeler[durum.gun];
  const baslikEl = $("#liste-baslik");
  if (!veri) {
    govde.replaceChildren(...Array.from({ length: 9 }, () => h("div", { class: "iskelet" })));
    return;
  }
  if (veri.hata) {
    govde.replaceChildren(h("div", { class: "bos" }, h("h2", {}, "Liste hazırlanamadı"),
      h("p", {}, veri.hata), h("button", { class: "dugme", type: "button", onclick: () => listeYukle(durum.gun, true) }, "Yeniden dene")));
    return;
  }
  const maclar = gorunenMaclar(veri);
  if (baslikEl) baslikEl.textContent = `${durum.gun === durum.bugun ? "Bugün" : "Yarın"} ${maclar.length} maç`;
  if (!maclar.length) {
    govde.replaceChildren(h("div", { class: "bos" },
      h("h2", {}, durum.filtre ? "Aramaya uyan maç yok" : "Bu gün için keskin fiyatlı maç yok"),
      h("p", {}, durum.filtre ? "Aramayı değiştirin ya da temizleyin." :
        "Fiyat listesi bu gün için başlamamış maç içermiyor. Veriyi güncelleyin ya da Maç analizi ekranından iki takım yazın."),
      h("button", { class: "dugme", type: "button", onclick: () => goster("analiz") }, "Maç analizine geç")));
    return;
  }
  if (durum.sirala === "emin") { govde.replaceChildren(...eminParcalari(maclar)); return; }
  const parcalar = [];
  // Kahraman: modelin en net gördüğü sonuç; ayardaki en az orandan düşükler öne çıkarılmaz (yalnız ekran süzgeci).
  const enIyi = enNetSonuc(maclar, durum.enAzOran);
  if (enIyi && !durum.filtre) {
    const m = enIyi.m;
    const kim = enIyi.i === 0 ? `${m.ev} kazanır` : enIyi.i === 2 ? `${m.dep} kazanır` : "berabere biter";
    parcalar.push(h("div", { class: "kahraman", role: "button", tabindex: "0",
      "aria-label": `${m.ev} - ${m.dep} analizini aç`,
      onclick: () => macAc(m), onkeydown: (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); macAc(m); } } },
      h("div", { class: "kahraman-sayi sayi" }, yuzdeEl(enIyi.p)),
      h("div", { class: "kahraman-metin" },
        h("p", { class: "etiket", style: { margin: "0 0 10px", color: "#1F3BFF" } }, "MODELİN EN NET GÖRDÜĞÜ SONUÇ"),
        h("div", { class: "mac" }, logoEl(m.ev, m.logo_ev), h("span", { class: "ad" }, m.ev),
          h("span", { class: "etiket" }, "–"), logoEl(m.dep, m.logo_dep), h("span", { class: "ad" }, m.dep)),
        h("p", { class: "not" }, `Modele göre ${kim}. ${m.saat} · ${m.lig}. ${enIyi.nesine ? `Nesine oranı ${oranYazi(enIyi.nesine)}. ` : "Nesine oranı bulunamadı. "}Olasılık keskin piyasa fiyatından; kesinlik değil.`))));
  }
  const gruplar = new Map();
  for (const m of maclar) {
    if (!gruplar.has(m.lig)) gruplar.set(m.lig, []);
    gruplar.get(m.lig).push(m);
  }
  const sirali = [...gruplar.entries()].sort((a, b) => {
    if ((a[0] === "Diğer ligler") !== (b[0] === "Diğer ligler")) return a[0] === "Diğer ligler" ? 1 : -1;
    return a[1][0].baslama_utc.localeCompare(b[1][0].baslama_utc) || a[0].localeCompare(b[0], "tr");
  });
  for (const [lig, liste] of sirali) {
    const ligLogo = liste.find((m) => m.lig_logo);
    parcalar.push(h("section", { class: "lig", "aria-label": lig },
      h("div", { class: "lig-baslik" },
        lig === "Diğer ligler" ? null : logoEl(lig, ligLogo ? ligLogo.lig_logo : null, "lig-logo", "lig"),
        h("h2", {}, lig), h("span", { class: "etiket" }, `${liste.length} MAÇ`)),
      liste.map((m) => satirEl(m))));
  }
  govde.replaceChildren(...parcalar);
}

function oranYazi(o) { return o ? Number(o).toFixed(2).replace(".", ",") : "—"; }
/* Nesine oranı yoksa adil oran (1/olasılık) sınanır: Nesine payı yüzünden gerçek oran ondan yüksek olmaz sayılır. */
function enNetSonuc(maclar, enAzOran) {
  let enIyi = null;
  for (const m of maclar) {
    const i = m.ms.indexOf(Math.max(...m.ms));
    const nesine = m.nesine_ms ? m.nesine_ms[i] : null;
    if (!m.ms[i] || (nesine || 1 / m.ms[i]) < (enAzOran || 1)) continue;
    if (!enIyi || m.ms[i] > enIyi.p) enIyi = { m, i, p: m.ms[i], nesine };
  }
  return enIyi;
}

/* Maçın en emin tek tahmini: MS, 2,5 Alt/Üst ve KG içinden en yüksek olasılık. Gol fiyatı yoksa ya da eskiyse yalnız MS.
   Geçmiş isabeti scripts/emin_dilimleri.py (en_emin) aynı kuralla ölçer. */
function enEmin(m) {
  const s = [["MS 1", m.ms[0]], ["MS X", m.ms[1]], ["MS 2", m.ms[2]]];
  if (m.gol_fiyati && !m.eski_gol_fiyati) s.push(["2,5 Üst", m.ust25], ["2,5 Alt", 1 - m.ust25], ["KG Var", m.kg], ["KG Yok", 1 - m.kg]);
  const [ad, p] = s.reduce((a, b) => (b[1] > a[1] ? b : a));
  return { ad, p };
}

function eminParcalari(maclar) {
  const olcum = (durum.baslangic && durum.baslangic.emin) || { dilimler: [] };
  const sirali = maclar.map((m) => ({ m, e: enEmin(m) })).sort((a, b) => b.e.p - a.e.p);
  const ilk5 = olcum.gunun_ilk5;
  const parcalar = [h("p", { class: "emin-not" },
    "Her maçın tek tahmini: modelin en yüksek olasılık verdiği sonuç. Yüksek olasılık garanti değildir",
    ilk5 ? `: geçmişte günün en emin 5 tahmininden ortalama ${sayi(ilk5.ortalama_dogru)} tanesi tuttu, beşi birden günlerin yalnız ${yuzde(ilk5.besi_birden)} kadarında tuttu.` : ".",
    olcum.lig ? ` Geçmiş isabet ${olcum.donem[0].slice(0, 4)} sonrası ${olcum.lig} Avrupa liginden ölçüldü; kupalar ve diğer ligler bu ölçümde yok.` : "")];
  const bantlar = [...olcum.dilimler].sort((a, b) => b.alt - a.alt);
  const altSinir = bantlar.length ? bantlar[bantlar.length - 1].alt : 0;
  const ekle = (baslik, not, liste) => {
    if (liste.length) parcalar.push(h("section", { class: "lig", "aria-label": baslik },
      h("div", { class: "lig-baslik" }, h("h2", {}, baslik), h("span", { class: "emin-gecmis" }, not),
        h("span", { class: "etiket" }, `${liste.length} MAÇ`)),
      liste.map(({ m, e }) => satirEl(m, e))));
  };
  for (const b of bantlar) {
    ekle(b.ust >= 1 ? `${yuzde(b.alt)} ve üstü` : `${yuzde(b.alt)} – ${yuzde(b.ust)}`,
      `Geçmişte ${yuzde(b.gercek)} tuttu (${b.n.toLocaleString("tr-TR")} maç)`,
      sirali.filter(({ e }) => e.p >= b.alt && (e.p < b.ust || b.ust >= 1)));
  }
  ekle(bantlar.length ? `${yuzde(altSinir)} altı` : "Tüm maçlar", bantlar.length ? "Net bir tahmin yok" : "",
    sirali.filter(({ e }) => !bantlar.length || e.p < altSinir));
  return parcalar;
}

function satirEl(m, emin) {
  const eski = m.eski_fiyat || (m.gol_fiyati && m.eski_gol_fiyati);
  const net = m.ms.indexOf(Math.max(...m.ms));
  const uyari = m.cakisma ? `Aynı takım aynı saatte bir maçta daha görünüyor: ${m.cakisma}. Kayıtlardan en az biri yanlış.` : null;
  const hazirMi = durum.hazirlar[m.gun] && durum.hazirlar[m.gun].has(m.anahtar);
  return h("button", { type: "button", class: "satir", "data-anahtar": m.anahtar, onclick: () => macAc(m),
    "aria-label": `${m.saat} ${m.ev} - ${m.dep}: ev ${yuzde(m.ms[0])}, beraberlik ${yuzde(m.ms[1])}, deplasman ${yuzde(m.ms[2])}${m.nesine_ms ? `; Nesine ${["1", "X", "2"][net]} oranı ${oranYazi(m.nesine_ms[net])}` : ""}${uyari ? `. ${uyari}` : ""}` },
    h("span", { class: "saat", title: uyari }, m.saat, uyari ? h("span", { class: "uyari-isaret" }, " !") : null,
      hazirMi ? hazirNokta() : null),
    h("span", { class: "takim ev" }, h("span", { class: "ad" }, m.ev), logoEl(m.ev, m.logo_ev)),
    kiyasEl(m.ms, true),
    h("span", { class: "takim" }, logoEl(m.dep, m.logo_dep), h("span", { class: "ad" }, m.dep)),
    emin ? h("span", { class: "ek emin" },
      h("span", { class: "deger" }, emin.ad), h("span", { class: "deger sayi" }, yuzde(emin.p)),
      h("span", { class: "etiket lig-adi", title: m.lig || "" }, m.lig || ""),
      eski ? h("span", { class: "etiket" }, "ESKİ FİYAT") : null, eski ? h("span", { class: "deger uyari-isaret" }, "!") : null)
    : h("span", { class: "ek" },
      h("span", { class: "etiket", title: "En olası maç sonucunun güncel Nesine oranı" }, `NESİNE ${["1", "X", "2"][net]}`),
      h("span", { class: "deger sayi" }, oranYazi(m.nesine_ms && m.nesine_ms[net])),
      h("span", { class: "etiket" }, "2,5 ÜST"), h("span", { class: "deger sayi" }, m.gol_fiyati ? yuzde(m.ust25) : "—"),
      h("span", { class: "etiket" }, eski ? "ESKİ FİYAT" : "KG VAR"),
      h("span", { class: `deger sayi${eski ? " uyari-isaret" : ""}` }, eski ? "!" : (m.gol_fiyati ? yuzde(m.kg) : "—"))),
    h("span", { class: "ok", "aria-hidden": "true" }, "›"));
}

function macAc(m) {
  durum.detayGeri = "liste";
  durum.sorgu = { ev: m.ev, dep: m.dep, lig: m.lig, saat: m.saat, gun: m.gun, logo_ev: m.logo_ev, logo_dep: m.logo_dep,
    lig_logo: m.lig_logo };
  isBaslat(() => api().mac_analizi(m.gun, m.anahtar));
}

/* ------------------------------------------------------------------ işler ve ilerleme */
async function isBaslat(baslatici) {
  await hazir;
  goster("detay");
  durum.sonuc = null;
  const q = durum.sorgu || {};
  const kok = $("#ekran-detay");
  kok.replaceChildren(
    geriDugme(),
    h("p", { class: "kategori" }, "ANALİZ HAZIRLANIYOR"),
    h("div", { class: "eslesme" },
      h("div", { class: "taraf ev" }, h("h1", {}, q.ev || ""), logoEl(q.ev, q.logo_ev, "buyuk")),
      h("span", { class: "ayrac" }, "–"),
      h("div", { class: "taraf" }, logoEl(q.dep, q.logo_dep, "buyuk"), h("h1", {}, q.dep || ""))),
    h("p", { class: "ipucu" }, "Motor ve otomatik araştırma çalışıyor. Ağdan okunan kaynaklar birkaç saniye sürebilir."),
    h("ol", { class: "adimlar", id: "adimlar", "aria-live": "polite" }));
  try {
    durum.aktifIs = await baslatici();
  } catch (err) {
    hataCiz("Analiz başlatılamadı: uygulama motoruna ulaşılamadı. Yeniden deneyin; sürerse uygulamayı kapatıp açın.");
    return;
  }
  const kimlik = durum.aktifIs;
  const yokla = async () => {
    if (durum.aktifIs !== kimlik) return;
    const d = await api().is_durumu(kimlik);
    if (!d) return;
    adimlariCiz(d.adimlar);
    if (d.durum === "calisiyor") setTimeout(yokla, 600); else isBitti(d);
  };
  yokla();  // önceden hazırlanmış analiz ilk yoklamada döner
}

function adimlariCiz(adimlar) {
  const ol = $("#adimlar");
  if (!ol) return;
  const yazi = { basladi: "çalışıyor", tamam: "tamam", atlandi: "atlandı", hata: "eksik" };
  ol.replaceChildren(...(adimlar || []).map((a) => h("li", { "data-durum": a.durum },
    h("span", { class: "durum-isaret", "aria-hidden": "true" }), h("span", {}, a.baslik),
    h("span", { class: "etiket" }, trUpper(yazi[a.durum] || a.durum)))));
}

function isBitti(d) {
  if (durum.sonuc && durum.sonuc._kimlik === d.kimlik) return;
  durum.aktifIs = null;
  if (d.durum === "tamam" && d.sonuc) {
    durum.sonuc = { ...d.sonuc, _kimlik: d.kimlik };
    sonucCiz(d.sonuc);
  } else if (d.durum === "reddedildi") {
    hataCiz(d.hata, true);
  } else {
    hataCiz(d.hata || "Analiz tamamlanamadı.");
  }
}

function geriDugme() {
  const ad = { liste: "Listeye dön", analiz: "Maç analizine dön", gecmis: "Geçmişe dön" }[durum.detayGeri];
  return h("button", { type: "button", class: "geri", onclick: () => goster(durum.detayGeri) }, `← ${ad}`);
}

function hataCiz(metin, kapsam) {
  const kok = $("#ekran-detay");
  kok.replaceChildren(geriDugme(),
    h("p", { class: "kategori risk" }, kapsam ? "ANALİZ YAPILMADI" : "ANALİZ TAMAMLANAMADI"),
    h("h1", { class: "baslik" }, kapsam ? "Bu maç incelenmiyor" : "Analiz tamamlanamadı"),
    h("p", { class: "not-satiri risk" }, metin,
      h("span", { class: "ince" }, kapsam ? "Kural ve doğrulama her analizden önce uygulanır."
        : "Veriyi güncelleyip yeniden deneyin; sorun sürerse takım adlarını kontrol edin.")));
}

/* ------------------------------------------------------------------ sonuç */
function blok(baslik, etiket, govde, tam) {
  return h("section", { class: "blok", style: tam ? { gridColumn: "1 / -1" } : null },
    h("div", { class: "blok-baslik" }, h("h2", {}, baslik), etiket ? h("span", { class: "etiket" }, etiket) : null), govde);
}
function oranSatir(ad, p, renk) {
  return h("div", { class: "oran-satir" }, h("span", { class: "ad" }, ad),
    h("div", { class: `tek-cubuk${renk === "f" ? " f" : ""}` }, h("span", { style: { width: `${100 * (p || 0)}%` } })),
    h("span", { class: "deger sayi" }, yuzde(p)));
}
function secenek(s, ad) {
  for (const aile of s.aileler || []) for (const o of aile.secenekler || []) if (o.ad === ad) return o.p;
  return null;
}
function aileBul(s, no) { return (s.aileler || []).find((a) => a.no === no) || { secenekler: [] }; }

function sonucCiz(s) {
  const m = s.mac || {};
  const a = s.ana || {};
  const ms = [a["MS 1"], a["MS X"], a["MS 2"]];
  const enBuyuk = Math.max(...ms.map((x) => x || 0));
  const kim = ms[0] === enBuyuk ? `${m.ev} ${yuzde(ms[0])} ile kazanır` :
    ms[2] === enBuyuk ? `${m.dep} ${yuzde(ms[2])} ile kazanır` : `en olası sonuç beraberlik (${yuzde(ms[1])})`;
  const fiyatli = s.tur === "fiyatli";
  const kunye = [m.lig, m.gun ? tarihYazi(m.gun) : null, m.saat].filter(Boolean).join(" · ");
  // Hazır analiz saatler sonra açılabilir: yaş, hazırlandığı andan değil fiyatın alındığı andan hesaplanır.
  const yasSa = fiyatYasi(s.fiyat, s.mac);
  const eskiFiyat = yasSa !== null && yasSa > 2;
  const golVar = !(s.aileler || []).some((x) => x.no === "4" && x.durum !== "hesaplandı");
  const kok = $("#ekran-detay");
  const renkli = (i) => (ms[i] === enBuyuk ? (i === 0 ? "ev-renk" : i === 2 ? "dep-renk" : "") : "soluk");

  kok.replaceChildren(
    geriDugme(),
    h("div", { class: "mac-kunye" },
      m.lig ? logoEl(m.lig, m.lig_logo, "lig-logo", "lig") : null,
      h("span", { class: "etiket" }, trUpper(kunye)),
      h("span", { class: `hap ${fiyatli ? "kobalt" : "cerceve"}` }, trUpper(s.motor)),
      eskiFiyat ? h("span", { class: "hap fusya" }, "ESKİ FİYAT") : null,
      !golVar ? h("span", { class: "hap soluk" }, "GOL FİYATI YOK") : null),
    h("div", { class: "eslesme" },
      h("div", { class: "taraf ev" }, h("h1", {}, m.ev), logoEl(m.ev, m.logo_ev, "buyuk")),
      h("span", { class: "ayrac" }, "–"),
      h("div", { class: "taraf" }, logoEl(m.dep, m.logo_dep, "buyuk"), h("h1", {}, m.dep))),
    h("div", { class: "uclu" },
      h("div", {}, h("div", { class: `buyuk-sayi sayi ${renkli(0)}` }, yuzdeEl(ms[0])), h("span", { class: "etiket" }, "EV SAHİBİ KAZANIR")),
      h("div", {}, h("div", { class: `buyuk-sayi sayi ${renkli(1)}` }, yuzdeEl(ms[1])), h("span", { class: "etiket" }, "BERABERLİK")),
      h("div", {}, h("div", { class: `buyuk-sayi sayi ${renkli(2)}` }, yuzdeEl(ms[2])), h("span", { class: "etiket" }, "DEPLASMAN KAZANIR"))),
    h("div", { class: "cubuk genis", "aria-hidden": "true" },
      h("span", { class: "k", style: { width: `${100 * (ms[0] || 0)}%` } }),
      h("span", { class: "x", style: { width: `${100 * (ms[1] || 0)}%` } }),
      h("span", { class: "f", style: { width: `${100 * (ms[2] || 0)}%` } })),
    h("p", { class: "not-satiri" }, `Modele göre ${kim}.`,
      h("span", { class: "ince" }, golVar
        ? `2,5 gol üstü ${yuzde(a["2.5 Üst"])} · karşılıklı gol ${yuzde(a["KG Var"])} · ${s.motor}`
        : `Keskin 2,5 fiyatı yok: gol pazarları gösterilmiyor · ${s.motor}`)),
    h("div", { class: "izgara" },
      golVar ? golBlogu(s) : null,
      golVar ? skorBlogu(s) : null,
      yariBlogu(s),
      golVar ? takimBlogu(s, m) : null,
      golVar ? kornerBlogu(s) : null,
      arastirmaBlogu(s),
      veriBlogu(s),
      ailelerBlogu(s)));
  $("#sahne").focus({ preventScroll: true });
}

function golBlogu(s) {
  const merdiven = (s.alt_ust || []).map((r) => oranSatir(`${r.cizgi.replace(".", ",")} üst`, r.ust));
  const kg = [oranSatir("Karşılıklı gol var", secenek(s, "KG Var")), oranSatir("Karşılıklı gol yok", secenek(s, "KG Yok"), "f")];
  const aralik = aileBul(s, "5").secenekler.map((o) => oranSatir(o.ad, o.p));
  return blok("Goller", "ALT/ÜST 0,5 – 6,5", [...merdiven, h("div", { style: { height: "18px" } }), ...kg,
    aralik.length ? h("p", { class: "etiket", style: { margin: "18px 0 0" } }, "TOPLAM GOL ARALIĞI") : null, ...aralik]);
}

function isiRengi(p, max) {
  const a = max > 0 ? Math.min(1, p / max) : 0;
  return { background: `rgba(31, 59, 255, ${0.06 + 0.94 * a})`, color: a > 0.5 ? "#fff" : "#0B0F1A" };
}

function skorBlogu(s) {
  const t = s.skor_tablosu;
  const parcalar = [];
  if (t) {
    const n = t.boyut;
    const max = Math.max(...t.hucreler.flat());
    const izgara = h("div", { class: "isi", style: { gridTemplateColumns: `24px repeat(${n}, 1fr)` },
      role: "table", "aria-label": "Skor olasılık ısı haritası; satır ev sahibi golü, sütun deplasman golü" });
    izgara.append(h("span", {}));
    for (let j = 0; j < n; j++) izgara.append(h("span", { class: "eksen" }, j));
    for (let i = 0; i < n; i++) {
      izgara.append(h("span", { class: "eksen" }, i));
      for (let j = 0; j < n; j++) {
        const p = t.hucreler[i][j];
        izgara.append(h("span", { class: "hucre", style: isiRengi(p, max), title: `${i}-${j}: ${yuzde(p, 1)}` },
          p >= 0.01 ? yuzde(p, 0).slice(1) : ""));
      }
    }
    parcalar.push(h("div", { class: "isi-baslik" }, h("span", { class: "etiket" }, "SATIR: EV SAHİBİ GOLÜ"),
      h("span", { class: "etiket" }, `SÜTUN: DEPLASMAN · DİĞER ${yuzde(t.diger, 1)}`)), izgara);
  }
  const e = s.en_olasi_skorlar || {};
  const liste = (rows, cls) => h("div", { class: "skor-listesi" }, (rows || []).map((r, i) =>
    h("div", { class: i === 0 && cls ? "ilk" : "" }, h("span", { class: "skor sayi" }, r.skor), h("span", { class: "p" }, yuzde(r.olasilik, 1)))));
  parcalar.push(h("p", { class: "etiket", style: { margin: "20px 0 0" } }, "EN OLASI MAÇ SONU SKORLARI"), liste(e.ms, true));
  if ((e.iy || []).length) parcalar.push(h("p", { class: "etiket", style: { margin: "18px 0 0" } }, "İLK YARI"), liste(e.iy));
  if ((e["2y"] || []).length) parcalar.push(h("p", { class: "etiket", style: { margin: "18px 0 0" } }, "İKİNCİ YARI"), liste(e["2y"]));
  return blok("Skor", "ISI HARİTASI", parcalar);
}

function fiyatYasi(f, mac) {
  if (!f || f.yas_sa === null || f.yas_sa === undefined) return null;
  const basladi = mac && Date.parse(mac.baslama_utc) <= Date.now();  // geçmiş analizde kayıt anındaki yaş gösterilir
  return basladi || !f.alindi_utc ? f.yas_sa : (Date.now() - Date.parse(f.alindi_utc)) / 3600000;
}
function kiyasSatiri(etiket, p1, px, p2) {
  return h("div", { class: "kiyas-satir" }, h("div", { class: "kiyas" },
    h("span", { class: "sol sayi" }, yuzde(p1)), h("span", { class: "orta" }, `${etiket} · X ${yuzde(px)}`),
    h("span", { class: "sag sayi" }, yuzde(p2)),
    h("div", { class: "cubuk" }, h("span", { class: "k", style: { width: `${100 * (p1 || 0)}%` } }),
      h("span", { class: "x", style: { width: `${100 * (px || 0)}%` } }),
      h("span", { class: "f", style: { width: `${100 * (p2 || 0)}%` } }))));
}

function yariBlogu(s) {
  const p = (ad) => secenek(s, ad);
  const parcalar = [kiyasSatiri("İLK YARI", p("İY 1"), p("İY X"), p("İY 2")),
    kiyasSatiri("İKİNCİ YARI", p("2Y 1"), p("2Y X"), p("2Y 2"))];
  const t = s.iyms;
  if (t) {
    const max = Math.max(...t.flat().map((x) => x || 0));
    const ad = ["1", "X", "2"];
    const iz = h("div", { class: "isi", style: { gridTemplateColumns: "60px repeat(3, 1fr)" }, role: "table",
      "aria-label": "İlk yarı / maç sonu olasılıkları" });
    iz.append(h("span", { class: "eksen" }, "İY \\ MS"));
    for (const b of ad) iz.append(h("span", { class: "eksen" }, `MS ${b}`));
    t.forEach((row, i) => {
      iz.append(h("span", { class: "eksen" }, `İY ${ad[i]}`));
      row.forEach((v, j) => iz.append(h("span", { class: "hucre", style: { ...isiRengi(v || 0, max), aspectRatio: "2.4" },
        title: `İY/MS ${ad[i]}/${ad[j]}: ${yuzde(v, 1)}` }, yuzde(v, v !== null && v < 0.1 ? 1 : 0))));
    });
    parcalar.push(h("p", { class: "etiket", style: { margin: "18px 0 0" } }, "İLK YARI / MAÇ SONU"), iz);
  }
  return blok("Yarılar", "YARI MOTORU", parcalar);
}

function takimBlogu(s, m) {
  const p = (ad) => secenek(s, ad);
  const satir = [];
  for (const c of ["0.5", "1.5", "2.5"]) {
    satir.push(h("div", { class: "kiyas-satir" }, h("div", { class: "kiyas" },
      h("span", { class: "sol sayi" }, yuzde(p(`Ev ${c} Üst`))), h("span", { class: "orta" }, `${c.replace(".", ",")} GOL ÜSTÜ`),
      h("span", { class: "sag sayi" }, yuzde(p(`Dep ${c} Üst`))))));
  }
  const hnd = [["-1", "EV −1"], ["+1", "EV +1"]].map(([k, et]) => kiyasSatiri(`HANDİKAP ${et}`,
    p(`Hnd(${k}) 1`), p(`Hnd(${k}) X`), p(`Hnd(${k}) 2`)));
  return blok("Takım golleri ve handikap", `${trUpper(m.ev)} · ${trUpper(m.dep)}`, [...satir, ...hnd]);
}

function kornerBlogu(s) {
  const k = s.korner_kart;
  const p = (ad) => secenek(s, ad);
  const ust = h("div", { class: "buyuk-ikili" },
    h("div", {}, h("span", { class: "etiket" }, "BEKLENEN KORNER"),
      h("div", { class: "sayi" }, k ? sayi(k.beklenen_korner) : "—"),
      k ? h("div", { class: "alt etiket" }, `EV ${sayi(k.ev_korner)}`, `DEP ${sayi(k.dep_korner)}`) : null),
    h("div", {}, h("span", { class: "etiket" }, "BEKLENEN KART"),
      h("div", { class: "sayi" }, k ? sayi(k.beklenen_kart) : "—"),
      k ? h("div", { class: "alt etiket" }, `EV ${sayi(k.ev_kart)}`, `DEP ${sayi(k.dep_kart)}`) : null));
  const cizgi = ["Korner 8.5 Üst", "Korner 9.5 Üst", "Korner 10.5 Üst", "Kart 3.5 Üst", "Kart 4.5 Üst", "Kart 5.5 Üst"]
    .filter((ad) => p(ad) !== null).map((ad) => oranSatir(ad.replace(/(\d)\.5/, "$1,5"), p(ad)));
  const kaynak = k ? `${k.kaynak}${k.hakem ? ` · hakem ${k.hakem}` : ""}` : "Lig tabanı: takıma özel model keskin fiyat ister.";
  return blok("Korner ve kart", k ? "MODEL TAHMİNİ" : "LİG TABANI", [k ? ust : null, ...cizgi,
    h("p", { class: "ipucu", style: { fontSize: "14px" } }, kaynak)]);
}

function arastirmaBlogu(s) {
  const ar = s.arastirma || {};
  const satirlar = (ar.basliklar || []).map((b) => h("div", { class: "arastirma-satir" },
    h("span", { class: "baslik-ad" }, b.baslik),
    h("span", { class: `metin${b.metin ? "" : " yok"}` }, b.metin || "bulunamadı")));
  const govde = [];
  if (ar.hata) govde.push(h("p", { class: "not-satiri risk" }, "Otomatik araştırma çalışmadı.", h("span", { class: "ince" }, ar.hata)));
  govde.push(...satirlar);
  if ((ar.kaynaklar || []).length) {
    govde.push(h("p", { class: "etiket", style: { margin: "18px 0 0" } }, "KAYNAKLAR"),
      h("ul", { class: "kaynaklar" }, ar.kaynaklar.map((k) => h("li", {}, k))));
  }
  return blok("Araştırma", ar.toplam ? `${ar.bulunan}/${ar.toplam} BAŞLIK BULUNDU` : "", govde, true);
}

function veriBlogu(s) {
  const f = s.fiyat;
  const satir = (k, v) => h("div", { class: "veri-satir" }, h("span", { class: "k" }, k), h("span", {}, v));
  const govde = [satir("Motor", s.motor_notu || s.motor)];
  if (f) {
    const x12 = (f.x12 || []).map((o) => sayi(o, 2)).join(" / ");
    govde.push(satir("Fiyat", `${f.kaynak} · 1X2 ${x12}${f.ou25 ? ` · 2,5 Ü/A ${f.ou25.map((o) => sayi(o, 2)).join(" / ")}` : ""}`));
    govde.push(satir("Fiyat yaşı", fiyatYasi(f, s.mac) === null ? "bilinmiyor" : `${sayi(fiyatYasi(f, s.mac), 1)} saat`));
    if ((f.kaynaklar || []).length > 1) govde.push(satir("Birleşen kaynak", f.kaynaklar.join(", ")));
  }
  if (s.mac && s.mac.arsiv) {
    const ar = s.mac.arsiv;
    govde.push(satir("Arşiv eşleşmesi", `${ar.bolum}: ${ar.ev} – ${ar.dep} · son veri ${ar.son_veri}`));
  }
  const k = s.karne || {};
  const ozet = k._ozet;
  const pazarlar = ["MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var"].filter((p) => k[p]);
  if (ozet && pazarlar.length) {
    govde.push(h("p", { class: "etiket", style: { margin: "20px 0 4px" } },
      `GEÇMİŞ ÖLÇÜM · ${Number(ozet.mac).toLocaleString("tr-TR")} MAÇ · ${ozet.lig} LİG · ${ozet.donem ? ozet.donem.join(" – ") : ""}`));
    for (const p of pazarlar) {
      const r = k[p];
      govde.push(satir(p.replace(".", ","), `ortalama tahmin ${yuzde(r.tahmin, 1)}, gerçekleşen ${yuzde(r.gercek, 1)} · kalibrasyon sapması ${yuzde(r.ece, 1)}`));
    }
    govde.push(h("p", { class: "ipucu", style: { fontSize: "13.5px" } },
      "scripts/pazar_karnesi.py arşiv ölçümü (Kapanış + Yarı Motoru, sızıntısız ileri yürüyen test). Geçmiş isabet gelecek sonucu garanti etmez."));
  }
  if ((s.eksikler || []).length) {
    govde.push(h("p", { class: "etiket", style: { margin: "20px 0 0" } }, "EKSİKLER VE UYARILAR"),
      h("ul", { class: "eksik-listesi" }, s.eksikler.map((e) => h("li", {}, e))));
  }
  return blok("Veri ve güven", s.olusturma_utc ? `HAZIRLANDI ${new Date(s.olusturma_utc).toLocaleString("tr-TR")}` : "", govde, true);
}

function ailelerBlogu(s) {
  const satirlar = (s.aileler || []).map((a) => {
    const hap = a.durum === "hesaplandı" ? h("span", { class: "hap cerceve" }, `${a.secenekler.length} SEÇENEK`)
      : h("span", { class: "hap soluk" }, trUpper(a.durum));
    const d = h("details", { class: "aile" },
      h("summary", {}, h("span", { class: "no" }, a.no.padStart(2, "0")), h("span", { class: "ad" }, a.ad), hap,
        h("span", { class: "ac", "aria-hidden": "true" }, "+")));
    if (a.durum === "hesaplandı") {
      d.append(h("div", { class: "icerik" }, a.secenekler.map((o) => h("div", { class: "oran-satir" },
        h("span", { class: "ad" }, o.ad),
        h("div", { class: "tek-cubuk" }, h("span", { style: { width: `${100 * (o.p || 0)}%` } })),
        h("span", { class: "deger sayi", title: a.asya ? `iade ${yuzde(o.iade, 1)} · yarım kazanç ${yuzde(o.yarim_kazanc, 1)} · yarım kayıp ${yuzde(o.yarim_kayip, 1)}` : null },
          yuzde(o.p, o.p < 0.1 ? 1 : 0))))));
      if (a.asya) d.append(h("p", { class: "neden" }, "Asya çizgilerinde değer tam kazanma olasılığıdır; iade ve yarım sonuçlar üzerine gelince görünür."));
      if (a.neden) d.append(h("p", { class: "neden" }, a.neden));
    } else {
      d.append(h("p", { class: "neden" }, a.neden));
    }
    return d;
  });
  const hesap = (s.aileler || []).filter((a) => a.durum === "hesaplandı").length;
  return blok("Tüm pazarlar", `20 AİLEDEN ${hesap} HESAPLANDI`, satirlar, true);
}

/* ------------------------------------------------------------------ maç analizi */
function analizCiz() {
  const kok = $("#ekran-analiz");
  if (kok.dataset.hazir) return;
  kok.dataset.hazir = "1";
  const alanEv = takimAlani("ev", "Ev sahibi", "Galatasaray");
  const alanDep = takimAlani("dep", "Deplasman", "Fenerbahçe");
  const form = h("form", { class: "form", onsubmit: (e) => { e.preventDefault(); elleBaslat(); } },
    alanEv, h("button", { type: "button", class: "degistir", title: "Takımları yer değiştir", "aria-label": "Takımları yer değiştir",
      onclick: () => { const a = $("#takim-ev"), b = $("#takim-dep"); [a.value, b.value] = [b.value, a.value]; } }, "⇄"),
    alanDep, h("button", { type: "submit", class: "dugme ana" }, "Analiz et"));
  kok.replaceChildren(
    h("p", { class: "kategori" }, "MAÇ ANALİZİ"),
    h("h1", { class: "baslik", id: "analiz-baslik" }, "İki takımı yazın"),
    form,
    h("p", { class: "ipucu" }, "Maç fiyat listesindeyse Kapanış + Yarı Motoru, değilse İlk Motor çalışır; form, iç-dış saha, lig durumu, aralarındaki maçlar, sakat ve cezalılar, hakem ve açıklandıysa ilk 11 otomatik araştırılır. Türkçe ve İngilizce takma adlar tanınır (GS, Barça, Man Utd)."),
    h("div", { id: "analiz-ret" }));
}

function takimAlani(kim, etiket, ornek) {
  const id = `takim-${kim}`;
  const liste = h("ul", { class: "oneriler", id: `${id}-liste`, role: "listbox", hidden: true });
  let secili = -1, oneriler = [], zaman = null;
  const input = h("input", { id, type: "text", autocomplete: "off", spellcheck: "false", placeholder: ornek,
    role: "combobox", "aria-autocomplete": "list", "aria-expanded": "false", "aria-controls": `${id}-liste` });
  const kapat = () => { liste.hidden = true; input.setAttribute("aria-expanded", "false"); secili = -1; };
  const ciz = () => {
    liste.replaceChildren(...oneriler.map((o, i) => h("li", { role: "option", id: `${id}-o${i}`, "aria-selected": String(i === secili),
      onmousedown: (e) => { e.preventDefault(); input.value = o.ad; kapat(); } },
      h("span", {}, o.ad), h("span", { class: "etiket" }, trUpper(o.not)))));
    liste.hidden = !oneriler.length;
    input.setAttribute("aria-expanded", String(!!oneriler.length));
    if (secili >= 0) input.setAttribute("aria-activedescendant", `${id}-o${secili}`); else input.removeAttribute("aria-activedescendant");
  };
  input.addEventListener("input", () => {
    clearTimeout(zaman);
    zaman = setTimeout(async () => {
      await hazir;
      oneriler = input.value.trim().length >= 2 ? await api().takim_ara(input.value) : [];
      secili = -1; ciz();
    }, 140);
  });
  input.addEventListener("keydown", (e) => {
    if (liste.hidden) return;
    if (e.key === "ArrowDown") { e.preventDefault(); secili = Math.min(oneriler.length - 1, secili + 1); ciz(); }
    else if (e.key === "ArrowUp") { e.preventDefault(); secili = Math.max(0, secili - 1); ciz(); }
    else if (e.key === "Enter" && secili >= 0) { e.preventDefault(); input.value = oneriler[secili].ad; kapat(); }
    else if (e.key === "Escape") { kapat(); }
  });
  input.addEventListener("blur", () => setTimeout(kapat, 120));
  return h("div", { class: "alan" }, h("label", { class: "etiket", for: id }, trUpper(etiket)), input, liste);
}

async function elleBaslat() {
  await hazir;
  const ev = $("#takim-ev").value.trim(), dep = $("#takim-dep").value.trim();
  const ret = $("#analiz-ret");
  ret.replaceChildren();
  for (const l of document.querySelectorAll(".oneriler")) l.hidden = true;
  if (!ev || !dep) { bildir("İki takım adını da yazın.", true); return; }
  const k = await api().kapsam_denetle(ev, dep);
  if (!k.uygun) {
    ret.replaceChildren(h("p", { class: "not-satiri risk ret" }, k.neden,
      h("span", { class: "ince" }, "Kural her analizden önce uygulanır.")));
    return;
  }
  durum.detayGeri = "analiz";
  durum.sorgu = { ev, dep };
  isBaslat(() => api().elle_analiz(ev, dep));
}

/* ------------------------------------------------------------------ geçmiş */
async function gecmisCiz() {
  await hazir;
  const kok = $("#ekran-gecmis");
  const liste = await api().gecmis();
  const baslik = [h("p", { class: "kategori" }, "GEÇMİŞ ANALİZLER"),
    h("h1", { class: "baslik", id: "gecmis-baslik" }, liste.length ? `${liste.length} analiz` : "Henüz analiz yok")];
  if (!liste.length) {
    kok.replaceChildren(...baslik, h("div", { class: "bos" },
      h("p", {}, "Açtığınız her maç analizi bu bilgisayarda saklanır ve burada listelenir."),
      h("button", { class: "dugme", type: "button", onclick: () => goster("liste") }, "Günün tahminlerine git")));
    return;
  }
  kok.replaceChildren(...baslik, h("div", { style: { marginTop: "26px" } }, liste.map((g) => {
    const a = g.ana || {};
    return h("div", { class: "gecmis-satir" },
      h("span", { class: "etiket" }, trUpper(`${g.gun ? tarihYazi(g.gun) : ""}${g.saat ? " · " + g.saat : ""}`)),
      h("button", { type: "button", class: "ac-dugme", onclick: () => gecmisAc(g) },
        logoEl(g.ev, g.logo_ev), `${g.ev} – ${g.dep}`, logoEl(g.dep, g.logo_dep)),
      kiyasEl([a["MS 1"], a["MS X"], a["MS 2"]], true),
      h("span", { class: "etiket" }, trUpper(`${g.motor || ""}`)),
      h("button", { type: "button", class: "sil", onclick: async () => { await api().gecmis_sil(g.kimlik); gecmisCiz(); } }, "Sil"));
  })));
}

async function gecmisAc(g) {
  const s = await api().gecmis_ac(g.kimlik);
  if (!s) { bildir("Analiz dosyası bulunamadı.", true); return; }
  durum.detayGeri = "gecmis";
  goster("detay");
  durum.sonuc = s;
  sonucCiz(s);
}

/* ------------------------------------------------------------------ karne */
const KARNE_AD = { "MS (1X2)": "Maç sonucu", "KG": "Karşılıklı gol", "İY (1X2)": "İlk yarı", "2Y (1X2)": "İkinci yarı" };
function pazarAdi(ad) { return KARNE_AD[ad] || ad.replace(/(\d)\.5/, "$1,5"); }
function secimAdi(s) { return s.replace(/(\d)\.5/, "$1,5"); }
function kisaTarih(iso) { const [, m, d] = iso.split("-").map(Number); return `${d} ${AYLAR[m - 1].slice(0, 3)}`; }
function gunEkle(iso, n) {
  const t = new Date(`${iso}T00:00:00Z`);
  t.setUTCDate(t.getUTCDate() + n);
  return t.toISOString().slice(0, 10);
}
function farkYazi(v) { return `${v < -0.05 ? "−" : v > 0.05 ? "+" : ""}${sayi(Math.abs(v))}`; }

async function karneYukle(gun) {
  await hazir;
  durum.karneGun = gun;
  const kok = $("#ekran-karne");
  if (!kok.childElementCount) {
    kok.replaceChildren(h("p", { class: "kategori" }, "KARNE"),
      h("h1", { class: "baslik", id: "karne-baslik" }, "Karne hazırlanıyor"),
      ...Array.from({ length: 8 }, () => h("div", { class: "iskelet" })));
  }
  let k;
  try { k = await api().karne(gun); } catch (err) {
    k = { hata: "Karne hazırlanamadı: uygulama motoruna ulaşılamadı. Yeniden deneyin; sürerse uygulamayı kapatıp açın." };
  }
  if (durum.karneGun !== gun) return;  // bu arada başka gün seçildi
  const y = window.scrollY;
  karneCiz(k);
  window.scrollTo(0, y);
}

function karneBasligi(k) {
  const son = k.gunler[k.gunler.length - 1], ilk = k.gunler[0];
  const git = (g) => karneYukle(g === k.dun ? null : g);
  const gunler = [...new Set([...k.gunler, k.gun, k.dun])].sort().reverse();
  const ad = (g) => `${tarihYazi(g)}${g === k.dun ? " · dün" : g === k.bugun ? " · bugün" : ""}`;
  return [
    h("p", { class: "kategori" }, "KARNE · MAÇ ÖNCESİ TAHMİN, MAÇ SONU SONUÇ"),
    h("div", { class: "ust-satir" },
      h("h1", { class: "baslik", id: "karne-baslik" }, ad(k.gun)),
      h("div", { class: "sag" },
        h("button", { type: "button", class: "gun-ok", "aria-label": "Önceki gün", disabled: !ilk || k.gun <= ilk,
          onclick: () => git(gunEkle(k.gun, -1)) }, "←"),
        h("select", { class: "gun-sec", id: "karne-gun", "aria-label": "Gün", onchange: (e) => git(e.target.value) },
          gunler.map((g) => h("option", { value: g, selected: g === k.gun }, ad(g)))),
        h("button", { type: "button", class: "gun-ok", "aria-label": "Sonraki gün", disabled: !son || k.gun >= son,
          onclick: () => git(gunEkle(k.gun, 1)) }, "→"))),
  ];
}

function beklemeYazi(b) {
  return [[b.baslamadi, "başlamadı"], [b.erken, "sürüyor ya da yeni bitti"], [b.dogrulanmadi, "sonuç aranıyor, henüz doğrulanamadı"],
    [b.pencere_disi, "arama süresi doldu, doğrulanamadı"]].filter(([n]) => n).map(([n, m]) => `${n} maç: ${m}`).join(" · ");
}

function karneCiz(k) {
  const kok = $("#ekran-karne");
  if (k.hata) {
    kok.replaceChildren(h("p", { class: "kategori risk" }, "KARNE"),
      h("h1", { class: "baslik", id: "karne-baslik" }, "Karne hazırlanamadı"),
      h("div", { class: "bos" }, h("p", {}, k.hata),
        h("button", { class: "dugme", type: "button", onclick: () => karneYukle(durum.karneGun) }, "Yeniden dene")));
    return;
  }
  durum.karne = k;
  const ms = k.pazarlar[0];
  const ozet = h("div", { class: "karne-ozet" },
    h("div", { class: "kahraman-sayi sayi" }, ms.n ? [ms.dogru, h("span", { class: "bolu" }, `/${ms.n}`)] : h("span", { class: "yer-tutucu" }, "?")),
    h("div", { class: "kahraman-metin" },
      h("p", { class: "etiket kobalt-yazi" }, "MAÇ SONUCU TAHMİNİ TUTTU"),
      h("p", { class: "ozet-cumle" }, ms.n ? `${ms.dogru} doğru, ${ms.n - ms.dogru} yanlış. Modelin beklediği ${sayi(ms.beklenen)} doğruydu.`
        : k.kayitli ? "Bu günün henüz doğrulanmış sonucu yok." : "Bu gün için maç öncesi kayıt yok."),
      h("p", { class: "ozet-maclar" }, h("b", {}, k.kayitli), " maç kayıtlı · ", h("b", {}, k.dogrulanan), " sonucu doğrulandı · ",
        h("b", { class: k.bekleyen ? "uyari-isaret" : "" }, k.bekleyen), " sonuç bekliyor"),
      k.bekleyen ? h("p", { class: "not" }, `${beklemeYazi(k.bekleme)}. Bekleyen maçlar sayılara girmez.`) : null,
      k.yenileniyor ? h("p", { class: "not" }, "Yeni kayıtlar geldi, karne yenileniyor.") : null));
  kok.replaceChildren(...karneBasligi(k), ozet,
    h("div", { class: "izgara karne-izgara" },
      k.dogrulanan ? karnePazarlar(k) : null, k.dogrulanan ? karneYanilan(k) : null,
      h("div", {}, karneSeri(k), karneDilimler(k)), karneDonem(k)),
    k.maclar.length ? karneMaclar(k) : null);
}

/* Doğru sayısı çubuk (kobalt), modelin beklediği dikey çizgi: ikisi aynı ölçekte. */
function beklenenCubugu(o) {
  return h("div", { class: "bek-cubuk", "aria-hidden": "true" },
    h("span", { class: "gercek", style: { width: `${100 * o.dogru / o.n}%` } }),
    h("span", { class: "bek", style: { left: `${100 * o.beklenen / o.n}%` } }));
}
function lejant() {
  return h("p", { class: "lejant" }, h("span", { class: "l-gercek" }), "Doğru", h("span", { class: "l-bek" }), "Modelin beklediği");
}

function karnePazarlar(k) {
  const satir = (o) => !o.n ? h("tr", {}, h("th", { scope: "row" }, pazarAdi(o.ad)), h("td", { colspan: 5, class: "yer-tutucu" }, "ölçülen maç yok"))
    : h("tr", {}, h("th", { scope: "row" }, pazarAdi(o.ad)), h("td", { class: "cubuk-h" }, beklenenCubugu(o)),
      h("td", { class: "kobalt-yazi" }, o.dogru), h("td", { class: "uyari-isaret" }, o.n - o.dogru),
      h("td", { class: "bek-sayi" }, sayi(o.beklenen)), h("td", { class: "soluk-yazi" }, o.n));
  return blok("Pazar pazar", "EN OLASI SEÇENEK TUTTU MU", [
    h("table", { class: "karne-tablo" }, h("thead", {}, h("tr", {}, h("th", {}, "Pazar"), h("th", { class: "cubuk-h" }, ""),
      ["Doğru", "Yanlış", "Beklenen", "Maç"].map((b) => h("th", { scope: "col" }, b)))),
      h("tbody", {}, k.pazarlar.map(satir))),
    lejant(),
    h("p", { class: "ipucu" }, "Beklenen: modelin en olası seçeneklere verdiği olasılıkların toplamı. Doğru sayısı buna yakınsa yüzdeler gerçeği yansıtıyor. "
      + `Tek günün ${k.dogrulanan} maçı kalıp göstermez.`)]);
}

function karneYanilan(k) {
  const g = k.guven;
  const satirlar = k.yanilan.map((y) => h("div", { class: "yanilan-satir" },
    h("span", { class: "sayi p" }, yuzdeEl(y.p)),
    h("span", { class: "secim-ad" }, y.pazar === "MS (1X2)" ? msAdi(y.secim, y) : secimAdi(y.secim)),
    h("span", { class: "mac-ad" }, logoEl(y.ev, y.logo_ev), h("span", { class: "ad" }, `${y.ev} – ${y.dep}`), logoEl(y.dep, y.logo_dep)),
    h("span", { class: "skor sayi" }, `${y.ft[0]}-${y.ft[1]}`)));
  return blok("Nerede yanıldı", "EN GÜVENLİ SÖYLEYİP TUTMAYANLAR", [
    g.n ? h("p", { class: "not-satiri risk" }, `%${Math.round(100 * g.esik)} ve üstü güvenle söylenen ${g.n} tahminin ${g.tutmayan} tanesi tutmadı.`,
      h("span", { class: "ince" }, `Bu yüzdelerle ${sayi(g.beklenen_tutmayan)} tanesinin tutmaması zaten bekleniyordu. Aynı maçın pazarları birbirine bağlıdır.`)) : null,
    satirlar.length ? satirlar : h("p", { class: "ipucu" }, "Bu gün ölçülen tahminlerin hepsi tuttu.")]);
}
function msAdi(secim, m) { return secim === "MS X" ? "Beraberlik" : `${secim === "MS 1" ? m.ev : m.dep} kazanır`; }

function karneSeri(k) {
  const sutun = (g) => {
    const metin = g.n ? `${tarihYazi(g.gun)}: ${g.n} maçta ${g.dogru} doğru (${yuzde(g.dogru / g.n)}), beklenen ${sayi(g.beklenen)} (${yuzde(g.beklenen / g.n)})`
      : `${tarihYazi(g.gun)}: doğrulanmış sonuç yok`;
    return h("button", { type: "button", class: "gun-sutun", title: metin, "aria-label": metin, "aria-pressed": String(g.gun === k.gun),
      onclick: () => karneYukle(g.gun === k.dun ? null : g.gun) },
      h("span", { class: "oran" }, g.n ? yuzde(g.dogru / g.n) : "?"),
      h("span", { class: "alan-c" }, g.n ? [h("span", { class: "gercek", style: { height: `${100 * g.dogru / g.n}%` } }),
        h("span", { class: "bek", style: { bottom: `${100 * g.beklenen / g.n}%` } })] : null),
      h("span", { class: "gun-ad" }, kisaTarih(g.gun)), h("span", { class: "gun-n" }, g.n ? `${g.dogru}/${g.n}` : "—"));
  };
  return blok("Son 14 gün", "MAÇ SONUCU · DOĞRU ORANI", k.seri.length ? [h("div", { class: "seri" }, k.seri.map(sutun)), lejant(),
    h("p", { class: "ipucu" }, k.seri.length < 14 ? `Bu aralıkta ${k.seri.length} günün kaydı var. Az maçlı günlerde oran şansla çok oynar.`
      : "Az maçlı günlerde oran şansla çok oynar.")] : h("p", { class: "ipucu" }, "Son 14 günde kayıt yok."));
}

function karneDilimler(k) {
  const pazarlar = Object.keys(k.donem.dilimler || {});
  if (!pazarlar.length) return null;
  const secili = pazarlar.includes(durum.dilimPazar) ? durum.dilimPazar : pazarlar[0];
  const satirlar = k.donem.dilimler[secili];
  const disi = satirlar.filter((o) => o.aralik_disi && o.ad !== "Toplam");
  const bolum = blok("Ne kadar eminse o kadar tutuyor mu?", "TÜM DÖNEM", [
    h("div", { class: "hap-grup dilim-sec", role: "group", "aria-label": "Pazar" }, pazarlar.map((p) =>
      h("button", { type: "button", "aria-pressed": String(p === secili), onclick: () => {
        durum.dilimPazar = p;
        const yeni = karneDilimler(k);
        bolum.replaceWith(yeni);
        yeni.querySelector('[aria-pressed="true"]').focus({ preventScroll: true });
      } }, pazarAdi(p)))),
    h("table", { class: "karne-tablo dilim" },
      h("thead", {}, h("tr", {}, h("th", { scope: "col" }, "Olasılık"), h("th", { class: "cubuk-h" }, ""),
        ["Maç", "Tutan", "Tuttu", "Beklenen", "%95 aralık"].map((b) => h("th", { scope: "col" }, b)))),
      h("tbody", {}, satirlar.map((o) => h("tr", { class: o.ad === "Toplam" ? "toplam" : "" }, h("th", { scope: "row" }, o.ad),
        h("td", { class: "cubuk-h" }, beklenenCubugu(o)), h("td", { class: "soluk-yazi" }, o.n), h("td", {}, o.dogru),
        h("td", { class: "kobalt-yazi" }, yuzde(o.dogru / o.n, 1)), h("td", { class: "bek-sayi" }, yuzde(o.beklenen / o.n, 1)),
        h("td", { class: "soluk-yazi" }, `${sayi(100 * o.alt, 0)}–${sayi(100 * o.ust, 0)}`))))),
    lejant(),
    h("p", { class: "donem-not" }, disi.length ? `Beklenen oran şu dilimlerde %95 aralığın dışında: ${disi.map((o) => o.ad).join(", ")}.`
      : "Her dilimde beklenen oran %95 aralığın içinde: söylenen yüzdelerle görülen fark şanstan ayırt edilemez."),
    h("p", { class: "donem-not" }, "Yüksek ihtimalli sonucun oranı da düşüktür; çok tutması kârlı olduğu anlamına gelmez.")]);
  bolum.classList.add("dilimler");
  return bolum;
}

function karneDonem(k) {
  const d = k.donem;
  if (!d.mac) return blok("Tüm dönem", "", h("p", { class: "ipucu" }, "Henüz sonuçlanmış maç yok."));
  const yargi = { orneklem_kucuk: `Örneklem küçük (${k.kucuk_orneklem} maçtan az)`, sans: "Şanstan ayırt edilemez",
    eksik: "Beklenenden az doğru", fazla: "Beklenenden çok doğru" };
  const pazarlar = Object.entries(d.pazarlar);
  const belirgin = pazarlar.filter(([, o]) => o.yargi === "eksik");
  const disi = d.bantlar.filter((b) => b.aralik_disi);
  const x = d.beraberlik;
  return blok("Tüm dönem", `${d.mac.toLocaleString("tr-TR")} MAÇ · ${trUpper(kisaTarih(d.ilk))} – ${trUpper(kisaTarih(d.son))}`, [
    h("p", { class: `not-satiri${belirgin.length ? " risk" : ""}` }, belirgin.length
      ? `Beklenenden belirgin az tutan pazar: ${belirgin.map(([ad]) => pazarAdi(ad)).join(", ")}.`
      : "Hiçbir pazarda beklenenden belirgin az doğru yok.",
      h("span", { class: "ince" }, "Birden çok pazara birlikte bakılınca birinin sınırı şansla aşması da olağandır.")),
    h("table", { class: "karne-tablo donem" }, h("thead", {}, h("tr", {}, ["Pazar", "Maç", "Doğru", "Beklenen", "Fark", "Yorum"].map((b) => h("th", { scope: "col" }, b)))),
      h("tbody", {}, pazarlar.map(([ad, o]) => h("tr", {}, h("th", { scope: "row" }, pazarAdi(ad)), h("td", { class: "soluk-yazi" }, o.n),
        h("td", { class: "kobalt-yazi" }, o.dogru), h("td", { class: "bek-sayi" }, sayi(o.beklenen)), h("td", {}, farkYazi(o.fark)),
        h("td", { class: `yorum${o.yargi === "eksik" ? " uyari-isaret" : ""}` }, yargi[o.yargi]))))),
    x ? h("p", { class: "donem-not" }, h("b", {}, "Beraberlik. "), `${x.mac.toLocaleString("tr-TR")} maçın ${x.gercek_x} tanesi berabere bitti, modelin beklediği ${sayi(x.beklenen_x)}. `
      + `Bunların ${x.kacan_x} tanesinde model başka sonucu daha olası gördü: beraberlik nadiren tek başına en olası sonuçtur.`) : null,
    h("p", { class: "donem-not" }, h("b", {}, "Maç sonucu yüzdeleri. "), disi.length
      ? `Şu bantlarda gerçekleşen oran beklenen aralığın dışında: ${disi.map((b) => `${b.bant.replace("-", "–")} (söylenen ${yuzde(b.tahmin, 1)}, gerçekleşen ${yuzde(b.gercek, 1)}, ${b.n} seçenek)`).join("; ")}. Öbür bantlar uyumlu.`
      : "Bütün olasılık bantlarında gerçekleşen oran söylenenle uyumlu.")]);
}

function karneMaclar(k) {
  const satir = (m) => {
    const t = m.ms;
    const bitti = m.ft !== null;
    const sonuc = !bitti ? h("span", { class: "sonuc bekler" }, "Sonuç bekliyor")
      : !t || t.tuttu === null ? h("span", { class: "sonuc bekler" }, "Ölçülmedi")
        : h("span", { class: `sonuc ${t.tuttu ? "tuttu" : "kacti"}` }, h("span", { "aria-hidden": "true" }, t.tuttu ? "✓" : "×"), t.tuttu ? "Tuttu" : "Tutmadı");
    return h("div", { class: "karne-mac" },
      h("span", { class: "saat" }, m.saat),
      h("span", { class: "takim ev" }, h("span", { class: "ad", title: m.ev }, m.ev), logoEl(m.ev, m.logo_ev)),
      h("span", { class: "skor sayi" }, bitti ? `${m.ft[0]}-${m.ft[1]}` : h("span", { class: "yer-tutucu" }, "?-?"),
        m.ht ? h("span", { class: "iy" }, `İY ${m.ht[0]}-${m.ht[1]}`) : null),
      h("span", { class: "takim" }, logoEl(m.dep, m.logo_dep), h("span", { class: "ad", title: m.dep }, m.dep)),
      h("span", { class: "mac-lig etiket", title: m.lig || "" }, m.lig || ""),
      h("span", { class: "tahmin" }, t ? [h("span", { class: "ad" }, msAdi(t.secim, m)), h("b", { class: "sayi" }, yuzde(t.p))] : "—"),
      sonuc);
  };
  return h("section", { class: "blok karne-maclar" },
    h("div", { class: "blok-baslik" }, h("h2", {}, "Maç maç"), h("span", { class: "etiket" }, "EN OLASI MAÇ SONUCU VE OLASILIĞI")),
    k.maclar.map(satir));
}

/* ------------------------------------------------------------------ veri güncelleme ve açılış */
$("#yenile-dugmesi").addEventListener("click", async (e) => {
  const b = e.currentTarget;
  b.disabled = true;
  b.textContent = "Güncelleniyor";
  try {
    await hazir;
    const r = await api().yenile();
    bildir(r.mesaj, !r.tamam);
    if (r.durum) durumCiz(r.durum);
    if (r.tamam) {
      if (r.fiyat_dosyasi_utc) veriZamani(r.fiyat_dosyasi_utc);
      if (r.degisti) { durum.listeler = {}; if (durum.ekran === "liste") listeYukle(durum.gun, true); }
      if (r.degisti && durum.ekran === "karne") karneYukle(durum.karneGun);
    }
  } finally {
    b.disabled = false;
    b.textContent = "Veriyi güncelle";
  }
});

function veriZamani(utc) {
  if (!utc) return;
  const d = new Date(utc);
  $("#veri-zamani").textContent = `FİYAT DOSYASI ${d.toLocaleString("tr-TR", { day: "numeric", month: "long", hour: "2-digit", minute: "2-digit" }).toLocaleUpperCase("tr-TR")}`;
}

/* ------------------------------------------------------------------ otomatik güncelleme durumu */
function saatYazi(iso) {
  if (!iso) return "";
  return new Date(iso).toLocaleTimeString("tr-TR", { hour: "2-digit", minute: "2-digit" });
}
function saatEki(hhmm) {  // "12:40" -> "12:40'ta" (Türkçe ses uyumu, okunan son sayıya göre)
  const [s, d] = hhmm.split(":").map(Number);
  const n = d === 0 ? s : d;
  const birler = { 1: "de", 2: "de", 3: "te", 4: "te", 5: "te", 6: "da", 7: "de", 8: "de", 9: "da" };
  const onlar = { 0: "da", 10: "da", 20: "de", 30: "da", 40: "ta", 50: "de" };
  return `${hhmm}'${n % 10 ? birler[n % 10] : onlar[n - (n % 10)]}`;
}
function durumCiz(d) {
  durum.oto = d;
  if (d && gunleriKur(d.bugun, d.yarin) && durum.ekran === "liste") listeYukle(durum.gun);
  const el = $("#durum-satiri");
  if (!el || !d) return;
  const son = d.veri_utc ? ` · son veri ${saatYazi(d.veri_utc)}` : "";
  let metin = "";
  if (d.durum === "guncel" && d.kontrol_utc) metin = `Veri ${saatEki(saatYazi(d.kontrol_utc))} güncellendi`;
  else if (d.durum === "cevrimdisi") metin = `Çevrimdışı${son}`;
  else if (d.fiyat_ayri) metin = `Fiyatlar ${saatEki(saatYazi(d.kontrol_utc))} okundu · ${d.durum === "ayrisma" ? "gönderilmemiş commit var" : "yerel değişiklik var"}, kod güncellenmedi`;
  else if (d.durum === "ayrisma") metin = `Gönderilmemiş commit var · veri çekilmedi${son}`;
  else if (d.durum === "yerel") metin = `Yerel değişiklik var · veri çekilmedi${son}`;
  else if (d.durum === "hata") metin = `Güncellenemedi${son}`;
  else if (d.calisiyor) metin = "Veri denetleniyor";
  if (d.hazirlanan) metin += `${metin ? " · " : ""}maçlar hazırlanıyor`;
  el.textContent = metin;
  el.title = [d.mesaj, d.hazirlanan ? `Hazırlanan: ${d.hazirlanan}` : ""].filter(Boolean).join("\n");
  el.classList.toggle("calisiyor", !!(d.calisiyor || d.hazirlanan));
  el.classList.toggle("uyari", !d.fiyat_ayri && ["ayrisma", "yerel", "hata"].includes(d.durum));
}

/* ------------------------------------------------------------------ ayarlar */
function anahtarEl(id, acik, degisti) {
  return h("label", { class: "anahtar" },
    h("input", { type: "checkbox", id, role: "switch", checked: !!acik, onchange: (e) => degisti(e.target.checked) }),
    h("span", { "aria-hidden": "true" }));
}
async function ayarDegistir(ad, deger) {
  const r = await api().ayar_degistir(ad, deger);
  if (!r.tamam) bildir(r.mesaj || "Ayar kaydedilemedi.", true);
  ayarlarCiz(r);
  if (ad === "en_az_oran") { durum.enAzOran = r.en_az_oran; if (durum.ekran === "liste") listeGovdesiCiz(); }
  if (ad === "marka_klasoru") { logoOnbellek.clear(); if (durum.ekran === "liste") listeGovdesiCiz(); }
}
function ayarlarCiz(a) {
  const govde = $("#ayarlar-govde");
  const secim = h("select", { id: "ayar-aralik", onchange: (e) => ayarDegistir("guncelleme_dk", Number(e.target.value)) },
    (a.aralik_secenekleri || []).map((dk) => h("option", { value: dk, selected: dk === a.guncelleme_dk }, `${dk} DK`)));
  const oranSecimi = h("select", { id: "ayar-oran", onchange: (e) => ayarDegistir("en_az_oran", Number(e.target.value)) },
    (a.oran_secenekleri || []).map((o) => h("option", { value: o, selected: o === a.en_az_oran }, o <= 1 ? "Süzme" : oranYazi(o))));
  govde.replaceChildren(
    h("div", { class: "ayar" }, h("label", { class: "ad", for: "ayar-oran" }, "Öne çıkan sonuç için en az oran"), oranSecimi,
      h("p", { class: "aciklama" }, "Listenin başındaki en net sonuç bu orandan düşükse sıradaki maça geçilir. Yalnız ekran süzgecidir; ölçülen hiçbir oran bandı Nesine'de kârlı değil.")),
    h("div", { class: "ayar" }, h("label", { class: "ad", for: "ayar-aralik" }, "Otomatik güncelleme aralığı"), secim,
      h("p", { class: "aciklama" }, "GitHub otomasyonunun ittiği yeni fiyat ve ilk 11 verisini çeker (yalnız okuma). Açılışta ve bilgisayar uykudan uyanınca da bakılır.")),
    h("div", { class: "ayar" }, h("label", { class: "ad", for: "ayar-arastirma" }, "Otomatik araştırma"),
      anahtarEl("ayar-arastirma", a.oto_arastirma, (v) => ayarDegistir("oto_arastirma", v)),
      h("p", { class: "aciklama" }, "Önümüzdeki 24 saatte başlayan maçları, yakın olandan başlayarak arka planda analiz eder; tıklayınca anında açılır. İlk 11 açıklanınca yeniden yapılır. Geçmişe yalnız sizin açtıklarınız yazılır.")),
    h("div", { class: "ayar" }, h("label", { class: "ad", for: "ayar-yapay-zeka" }, "Yapay zekâ ile haber araştırma"),
      anahtarEl("ayar-yapay-zeka", a.yapay_zeka, (v) => ayarDegistir("yapay_zeka", v)),
      h("p", { class: "aciklama" }, a.yapay_zeka_anahtar
        ? "Günün bütün maçlarının haberlerini okuyup bulduğunu kaynağıyla başlıklara ekler. Olasılıkları değiştirmez."
        : "NVIDIA_API_KEY bulunamadı: anahtar kaydedilene kadar çalışmaz.")),
    h("div", { class: "ayar" }, h("label", { class: "ad", for: "ayar-windows" }, "Bilgisayar açılınca başlat"),
      anahtarEl("ayar-windows", a.windows_baslat, (v) => ayarDegistir("windows_baslat", v)),
      h("p", { class: "aciklama" }, "Başlangıç klasörüne kısayol koyar. Pencereyi kapatınca uygulama tamamen kapanır.")),
    h("div", { class: "ayar" }, h("span", { class: "ad" }, "Marka kiti klasörü"),
      h("button", { type: "button", class: "dugme ikincil", onclick: async () => {
        const yol = await api().klasor_sec(); if (yol) ayarDegistir("marka_klasoru", yol);
      } }, "Değiştir"),
      h("p", { class: "aciklama yol" }, `${a.marka_klasoru || ""}${a.marka_var ? "" : " · logolar klasörü bulunamadı"}`)),
    h("div", { class: "ayar", id: "otomasyon-kutu", hidden: true }, h("span", { class: "ad" }, "GitHub otomasyonu"),
      h("span", { class: "etiket" }, "SON ÇALIŞMA"), h("ul", { class: "otomasyon", id: "otomasyon-liste" })),
    h("p", { class: "aciklama yol", style: { marginTop: "14px" } }, `Ayarlar ve önbellek: ${a.durum_klasoru || ""}`));
}
async function otomasyonCiz() {
  let liste = [];
  try { liste = await api().otomasyon_durumu(); } catch (err) { liste = []; }
  const kutu = $("#otomasyon-kutu");
  if (!kutu || !liste.length) return;
  const yazi = { success: "başarılı", failure: "başarısız", cancelled: "iptal", skipped: "atlandı" };
  $("#otomasyon-liste").replaceChildren(...liste.map((r) => h("li", { "data-sonuc": r.sonuc || r.durum },
    h("span", { class: "isaret-n" }), h("span", { class: "ad-n" }, r.ad),
    h("span", {}, `${r.sonuc ? (yazi[r.sonuc] || r.sonuc) : "sürüyor"} · ${saatYazi(r.zaman_utc)}`))));
  kutu.hidden = false;
}
$("#ayarlar-dugmesi").addEventListener("click", async () => {
  await hazir;
  ayarlarCiz(await api().ayarlar_al());
  $("#ayarlar").showModal();
  otomasyonCiz();
});

(async function ac() {
  listeCiz();
  await hazir;
  let b = null;
  for (let deneme = 0; !b; deneme++) {
    try { b = await api().baslangic(); } catch (err) {
      if (deneme === 2) bildir("Uygulama motoru yanıt vermiyor; yeniden deneniyor.", true);
      await new Promise((r) => setTimeout(r, 1000));
    }
  }
  durum.baslangic = b;
  durum.enAzOran = b.en_az_oran;
  gunleriKur(b.bugun, b.yarin);
  setInterval(() => gunKontrol(Date.now()), 60 * 1000);
  veriZamani(b.fiyat_dosyasi_utc);
  durumCiz(b.durum);
  listeYukle(b.bugun);
})();
