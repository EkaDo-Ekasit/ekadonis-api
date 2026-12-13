const express = require("express");
const app = express();

app.use(express.json());

app.get("/health", (_req, res) => {
  res.status(200).json({
    status: "ok",
    service: "ekadonis-api",
    runtime: "node"
  });
});

app.get("/hello", (_req, res) => {
  res.json({
    message: "🔱 Ekadonis Communicator Online. Welcome to the Universal AI Grid."
  });
});

if (require.main === module) {
  const port = Number(process.env.PORT) || 3000;
  app.listen(port, () => {
    console.log(`Ekadonis API listening on port ${port}`);
  });
}

module.exports = app;
