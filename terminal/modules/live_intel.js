"use strict";

/* QuantFoot Terminal — Live Match Web Intelligence (Google Search Grounding)
 * Depends on: modules/parsers.js (get, escapeHtml)
 */

function renderIntelMarkdown(rawText) {
  const safe = escapeHtml(String(rawText || "").trim());
  if (!safe) return '<p class="muted">Güncel özet bulunamadı.</p>';
  const lines = safe.split(/\r?\n/);
  const blocks = [];
  let inList = false;

  const formatInline = line => line.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");

  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line) {
      if (inList) {
        blocks.push("</ul>");
        inList = false;
      }
      continue;
    }
    const headingMatch = line.match(/^#{1,4}\s+(.+)$/);
    if (headingMatch) {
      if (inList) {
        blocks.push("</ul>");
        inList = false;
      }
      blocks.push('<h4 class="intel-heading">' + formatInline(headingMatch[1]) + "</h4>");
      continue;
    }
    const bulletMatch = line.match(/^[-*•]\s+(.+)$/);
    if (bulletMatch) {
      if (!inList) {
        blocks.push('<ul class="intel-list">');
        inList = true;
      }
      blocks.push("<li>" + formatInline(bulletMatch[1]) + "</li>");
      continue;
    }
    if (inList) {
      blocks.push("</ul>");
      inList = false;
    }
    blocks.push("<p>" + formatInline(line) + "</p>");
  }
  if (inList) blocks.push("</ul>");
  return blocks.join("");
}

function safeExternalHref(url) {
  if (typeof url !== "string") return null;
  const trimmed = url.trim();
  if (/^https?:\/\//i.test(trimmed)) return trimmed;
  return null;
}

function renderIntelPayload(payload) {
  const subject = escapeHtml(payload?.subject || "Maç İstihbaratı");
  const modelTag = escapeHtml(payload?.model || "gemini-4-hydrogen");
  const stamp = payload?.generated_at
    ? new Intl.DateTimeFormat("tr-TR", {
        hour: "2-digit",
        minute: "2-digit",
        timeZone: "Europe/Istanbul",
      }).format(new Date(payload.generated_at)) + " TSİ"
    : "";
  const cacheLabel = payload?.cached ? "Önbellekten" : "Canlı arama";

  const sources = Array.isArray(payload?.sources) ? payload.sources : [];
  const sourceItems = sources
    .map(src => {
      const href = safeExternalHref(src?.url);
      if (!href) return "";
      const label = escapeHtml(src?.title || href);
      return (
        '<li><a class="intel-source-link" href="' +
        escapeHtml(href) +
        '" target="_blank" rel="noopener noreferrer">' +
        label +
        "</a></li>"
      );
    })
    .filter(Boolean)
    .join("");

  const queries = Array.isArray(payload?.search_queries) ? payload.search_queries : [];
  const queryTags = queries
    .map(q => '<span class="tag">' + escapeHtml(q) + "</span>")
    .join("");

  return (
    '<div class="intel-card">' +
    '<div class="intel-head"><strong>' +
    subject +
    '</strong><span class="source">' +
    modelTag +
    " · Google Arama · " +
    escapeHtml(cacheLabel) +
    (stamp ? " · " + escapeHtml(stamp) : "") +
    "</span></div>" +
    '<div class="intel-body">' +
    renderIntelMarkdown(payload?.summary || "") +
    "</div>" +
    (sourceItems
      ? '<div class="intel-sources"><h4>Doğrulanan Web Kaynakları</h4><ul>' +
        sourceItems +
        "</ul></div>"
      : '<p class="subtle">Bu yanıt için harici web kaynak bağlantısı dönmedi.</p>') +
    (queryTags
      ? '<div class="intel-queries"><span class="subtle">Kullanılan arama sorguları:</span><div class="tags">' +
        queryTags +
        "</div></div>"
      : "") +
    "</div>"
  );
}

async function requestLiveIntel(payload, { statusEl, containerEl, panelEl, buttonEl }) {
  if (buttonEl) buttonEl.disabled = true;
  if (statusEl) {
    statusEl.textContent = "Google Arama verileri taranıyor…";
    statusEl.classList.remove("error");
    statusEl.classList.add("info");
  }
  if (panelEl) panelEl.hidden = false;
  if (containerEl) {
    containerEl.hidden = false;
    containerEl.innerHTML = '<p class="muted">Güncel sakatlık, kadro ve form haberleri aranıyor…</p>';
  }

  try {
    const resp = await fetch("/api/search-intel", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await resp.json().catch(() => ({}));
    if (!resp.ok) {
      throw new Error(data?.error || "Canlı web istihbaratı alınamadı.");
    }
    if (statusEl) {
      statusEl.textContent =
        (data.subject || "Sorgu") +
        " için Google Arama istihbaratı hazır (" +
        (Array.isArray(data.sources) ? data.sources.length : 0) +
        " kaynak).";
      statusEl.classList.remove("error");
      statusEl.classList.add("info");
    }
    if (containerEl) {
      containerEl.innerHTML = renderIntelPayload(data);
    }
    return data;
  } catch (error) {
    const msg = error?.message || "Canlı web istihbaratı şu anda alınamadı.";
    if (statusEl) {
      statusEl.textContent = msg;
      statusEl.classList.remove("info");
      statusEl.classList.add("error");
      if (containerEl) {
        containerEl.innerHTML = "";
        containerEl.hidden = true;
      }
    } else if (containerEl) {
      containerEl.hidden = false;
      containerEl.innerHTML = '<p class="warn">' + escapeHtml(msg) + "</p>";
    }
    return null;
  } finally {
    if (buttonEl) buttonEl.disabled = false;
  }
}

function initLiveIntel() {
  const bulletinForm = get("bulletin-intel-form");
  if (bulletinForm && typeof bulletinForm.addEventListener === "function") {
    bulletinForm.addEventListener("submit", async event => {
      event.preventDefault();
      const input = get("bulletin-intel-query");
      const query = String(input?.value || "").trim();
      const statusEl = get("bulletin-intel-status");
      if (query.length < 3) {
        if (statusEl) {
          statusEl.textContent = "En az 3 karakterlik bir maç veya takım sorgusu gir.";
          statusEl.classList.remove("info");
          statusEl.classList.add("error");
        }
        return;
      }
      await requestLiveIntel(
        { query },
        {
          statusEl,
          containerEl: get("bulletin-intel-result"),
          buttonEl: get("bulletin-intel-submit"),
        }
      );
    });
  }

  const simIntelBtn = get("sim-live-intel");
  if (simIntelBtn && typeof simIntelBtn.addEventListener === "function") {
    simIntelBtn.addEventListener("click", async () => {
      const home = String(get("home")?.value || "").trim();
      const away = String(get("away")?.value || "").trim();
      if (home.length < 2 || away.length < 2) {
        if (get("sim-message")) {
          get("sim-message").textContent = "Canlı web istihbaratı için önce ev sahibi ve deplasman takım adlarını gir.";
        }
        return;
      }
      if (get("sim-message")) get("sim-message").textContent = "";
      await requestLiveIntel(
        { home, away },
        {
          statusEl: get("sim-intel-status"),
          containerEl: get("sim-intel-body"),
          panelEl: get("sim-intel-panel"),
          buttonEl: simIntelBtn,
        }
      );
    });
  }

  const closeSimIntel = get("close-sim-intel");
  if (closeSimIntel) {
    closeSimIntel.onclick = () => {
      if (get("sim-intel-panel")) get("sim-intel-panel").hidden = true;
    };
  }
}
