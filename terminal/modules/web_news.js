"use strict";

/* QuantFoot Terminal — Live Match Web News via Firecrawl Search
 * Depends on: modules/parsers.js (get, escapeHtml)
 */

function safeNewsHref(url) {
  if (typeof url !== "string") return null;
  const trimmed = url.trim();
  return /^https?:\/\//i.test(trimmed) ? trimmed : null;
}

function renderWebNewsPayload(payload) {
  const items = Array.isArray(payload?.results) ? payload.results : [];
  const subject = escapeHtml(payload?.subject || "Maç Haberleri");
  const stamp = payload?.generated_at
    ? new Intl.DateTimeFormat("tr-TR", {
        hour: "2-digit",
        minute: "2-digit",
        timeZone: "Europe/Istanbul",
      }).format(new Date(payload.generated_at)) + " TSİ"
    : "";
  const cacheTag = payload?.cached ? "Önbellekten" : "Canlı arama";

  const cards = items
    .map(item => {
      const href = safeNewsHref(item?.url);
      if (!href) return "";
      const title = escapeHtml(item?.title || href);
      const host = escapeHtml(item?.host || "");
      const snippet = escapeHtml(item?.snippet || "");
      return (
        '<li class="news-item">' +
        '<a class="news-link" href="' +
        escapeHtml(href) +
        '" target="_blank" rel="noopener noreferrer">' +
        title +
        "</a>" +
        (host ? '<span class="news-host">' + host + "</span>" : "") +
        (snippet ? '<p class="news-snippet">' + snippet + "</p>" : "") +
        "</li>"
      );
    })
    .filter(Boolean)
    .join("");

  return (
    '<div class="news-card">' +
    '<div class="news-head"><strong>' +
    subject +
    '</strong><span class="source">Firecrawl · ' +
    escapeHtml(cacheTag) +
    (stamp ? " · " + escapeHtml(stamp) : "") +
    "</span></div>" +
    (cards
      ? '<ul class="news-list">' + cards + "</ul>"
      : '<p class="muted">Bu karşılaşma için güncel web haberi bulunamadı.</p>') +
    "</div>"
  );
}

async function fetchWebNews(payload, { statusEl, containerEl, panelEl, buttonEl }) {
  if (buttonEl) buttonEl.disabled = true;
  if (panelEl) panelEl.hidden = false;
  if (statusEl) {
    statusEl.textContent = "Güncel sakatlık ve kadro haberleri taranıyor…";
    statusEl.classList.remove("error");
    statusEl.classList.add("info");
  }
  if (containerEl) {
    containerEl.innerHTML = "";
    containerEl.hidden = true;
  }

  try {
    const resp = await fetch("/api/web-search", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await resp.json().catch(() => ({}));
    if (!resp.ok) {
      throw new Error(data?.error || "Canlı web haberleri alınamadı.");
    }
    const count = Array.isArray(data.results) ? data.results.length : 0;
    if (statusEl) {
      statusEl.textContent = (data.subject || "Karşılaşma") + " için " + count + " güncel kaynak bulundu.";
      statusEl.classList.remove("error");
      statusEl.classList.add("info");
    }
    if (containerEl) {
      containerEl.innerHTML = renderWebNewsPayload(data);
      containerEl.hidden = false;
    }
    return data;
  } catch (err) {
    const msg = err?.message || "Canlı web haberleri alınamadı.";
    if (statusEl) {
      statusEl.textContent = msg;
      statusEl.classList.remove("info");
      statusEl.classList.add("error");
      if (containerEl) {
        containerEl.innerHTML = "";
        containerEl.hidden = true;
      }
    } else if (containerEl) {
      containerEl.innerHTML = '<p class="warn">' + escapeHtml(msg) + "</p>";
      containerEl.hidden = false;
    }
    return null;
  } finally {
    if (buttonEl) buttonEl.disabled = false;
  }
}

function initWebNews() {
  const simBtn = get("sim-web-news");
  if (simBtn && typeof simBtn.addEventListener === "function") {
    simBtn.addEventListener("click", async () => {
      const home = String(get("home")?.value || "").trim();
      const away = String(get("away")?.value || "").trim();
      if (home.length < 2 || away.length < 2) {
        if (get("sim-message")) {
          get("sim-message").textContent = "Canlı haber aramak için önce ev sahibi ve deplasman takım adlarını gir.";
        }
        return;
      }
      if (get("sim-message")) get("sim-message").textContent = "";
      await fetchWebNews(
        { home, away },
        {
          statusEl: get("sim-news-status"),
          containerEl: get("sim-news-body"),
          panelEl: get("sim-news-panel"),
          buttonEl: simBtn,
        }
      );
    });
  }

  const closeBtn = get("close-sim-news");
  if (closeBtn) {
    closeBtn.onclick = () => {
      if (get("sim-news-panel")) get("sim-news-panel").hidden = true;
    };
  }
}
