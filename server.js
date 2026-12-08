const express = require("express");
const path = require("path");
const archiveSources = require("./terminal/archive-sources.json");

const app = express();
const PORT = Number(process.env.PORT) || 3000;
const HOST = "0.0.0.0";

const rootDir = path.resolve(__dirname);
const docsDir = path.join(rootDir, "docs");
const terminalDir = path.join(rootDir, "terminal");

app.disable("x-powered-by");

app.use((_req, res, next) => {
  res.setHeader("X-Content-Type-Options", "nosniff");
  res.setHeader("Referrer-Policy", "no-referrer");
  res.setHeader("Permissions-Policy", "geolocation=(), microphone=(), camera=()");
  res.setHeader("Cross-Origin-Resource-Policy", "same-origin");
  res.setHeader(
    "Content-Security-Policy",
    "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self' https://raw.githubusercontent.com; object-src 'none'; base-uri 'self'"
  );
  next();
});

app.get("/health", (_req, res) => {
  res.json({ ok: true, service: "quantfoot-dashboard" });
});

app.use("/api", (_req, res) => {
  res.status(404).json({ error: "API endpoint not found" });
});

for (const [name, [filename, mime]] of Object.entries(archiveSources)) {
  const resolved = path.resolve(rootDir, filename);
  if (!resolved.startsWith(rootDir + path.sep)) {
    throw new Error(`Invalid archive source path for ${name}`);
  }
  app.get("/terminal/archive/" + name, (_req, res) => {
    res.type(mime).sendFile(resolved);
  });
}

app.use("/terminal", express.static(terminalDir, { extensions: ["html"] }));
app.use(express.static(docsDir, { extensions: ["html"] }));

// Both entry points are served by express.static. A missing script, stylesheet
// or archive is not a successful HTML response.
app.use((_req, res) => {
  res.status(404).type("text").send("Not found");
});

if (require.main === module) {
  app.listen(PORT, HOST, () => {
    console.log(`QuantFoot paneli çalışıyor: http://${HOST}:${PORT}`);
  });
}

module.exports = { app };
