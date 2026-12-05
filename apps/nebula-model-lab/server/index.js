import "dotenv/config";
import path from "node:path";
import { fileURLToPath } from "node:url";
import express from "express";
import { createApp } from "./app.js";

const app = createApp();
const port = Number(process.env.PORT || 8787);
const here = path.dirname(fileURLToPath(import.meta.url));
const dist = path.resolve(here, "../dist");

app.use(express.static(dist));
app.get("*", (req, res, next) => {
  if (req.path.startsWith("/api/")) return next();
  res.sendFile(path.join(dist, "index.html"), (err) => err && next(err));
});

app.listen(port, () => {
  console.log(`ARAYA MODEL LAB server listening on port ${port} (SIMULATION_ONLY)`);
});
