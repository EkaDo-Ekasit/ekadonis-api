#!/usr/bin/env python3
"""Static validation for the Hypothalamus interactive graph viewer."""
from __future__ import annotations
import json
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "research/hypothalamus/interactive/index.html"
MODEL = ROOT / "research/hypothalamus/NETWORK_MODEL.json"

class ScriptCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_script = False
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.in_script = True
    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False
    def handle_data(self, data):
        if self.in_script:
            self.parts.append(data)

def main():
    html = HTML.read_text(encoding="utf-8")
    model = json.loads(MODEL.read_text(encoding="utf-8"))
    ids = {node["id"] for node in model["nodes"]}
    assert model["mode"] == "SIMULATION_ONLY"
    assert len(ids) == len(model["nodes"]), "Duplicate node IDs"
    for edge in model["edges"]:
        assert edge["from"] in ids and edge["to"] in ids, f"Unknown endpoint: {edge}"
        assert edge["sign"] in (-1, 1), f"Invalid edge sign: {edge}"
    for pathway in model["pathways"]:
        assert set(pathway["nodes"]) <= ids, f"Unknown node in pathway {pathway['id']}"
    parser = ScriptCollector()
    parser.feed(html)
    script = "\n".join(parser.parts)
    assert script.strip(), "No inline application script found"
    for feature in ("addEventListener", "simulate", "Incoming influence", "fetch"):
        assert feature in html or feature in script, f"Missing interactive feature marker: {feature}"
    assert 'fetch("../NETWORK_MODEL.json"' in script, "Viewer must load the canonical local graph JSON"
    assert "fetch(\"http" not in script and "fetch('http" not in script, "External data fetch is not permitted"
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as temp:
        temp.write(script)
        temp.flush()
        subprocess.run(["node", "--check", temp.name], check=True)
    print(f"PASS: {len(ids)} nodes, {len(model['edges'])} edges, {len(model['pathways'])} pathways.")
    print("PASS: HTML app script syntax, graph references, pathway references and local-only data loading.")
    print("NOTICE: viewer and model are educational / SIMULATION_ONLY.")

if __name__ == "__main__":
    main()
