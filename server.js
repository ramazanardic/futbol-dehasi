const express = require("express");
const path = require("path");
const archiveSources = require("./terminal/archive-sources.json");

const app = express();
const PORT = Number(process.env.PORT) || 3000;
const HOST = "0.0.0.0";

const docsDir = path.join(__dirname, "docs");
const terminalDir = path.join(__dirname, "terminal");

app.disable("x-powered-by");

app.get("/health", (_req, res) => {
  res.json({ ok: true, service: "quantfoot-dashboard" });
});

app.use("/api", (_req, res) => {
  res.status(404).json({ error: "API endpoint not found" });
});

for (const [name, [filename, mime]] of Object.entries(archiveSources)) {
  app.get("/terminal/archive/" + name, (_req, res) => {
    res.type(mime).sendFile(path.join(__dirname, filename));
  });
}

app.use("/terminal", express.static(terminalDir, { extensions: ["html"] }));
app.use(express.static(docsDir, { extensions: ["html"] }));

// Both entry points are served by express.static. A missing script, stylesheet
// or archive is not a successful HTML response.
app.use((_req, res) => {
  res.status(404).type("text").send("Not found");
});

app.listen(PORT, HOST, () => {
  console.log(`QuantFoot paneli çalışıyor: http://${HOST}:${PORT}`);
});
