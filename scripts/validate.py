"""Offline package, marketplace, skill metadata, and local-reference checks."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "research-brief", "research-orchestration", "research-momentum",
    "proof-audit", "contribution-review", "research-closeout",
    "lean-formalization", "lean-verification",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(root=ROOT):
    root = Path(root).resolve()
    manifest = json.loads((root / "plugin.json").read_text())
    require(manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "Unexpected manifest schema")
    require(manifest["name"] == "ambitious-math-research", "Unexpected package identity")
    require(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]), "Version must be strict semver")
    require(not {"skills", "mcpServers", "apps", "interface"} & manifest.keys(), "Portable manifest has legacy fields")
    interface = manifest["extensions"]["com.openai"]["interface"]
    require(0 < len(interface["shortDescription"]) <= 30, "Listing subtitle length")
    prompts = interface["defaultPrompt"]
    require(isinstance(prompts, str) or (isinstance(prompts, list) and 1 <= len(prompts) <= 3 and all(isinstance(p, str) and p for p in prompts)), "Invalid default prompts")
    require(not interface.get("capabilities"), "This package has no interactive capabilities")
    require(not (root / "mcp.json").exists(), "Unexpected MCP configuration")

    overlay = json.loads((root / ".codex-plugin/plugin.json").read_text())
    for key in ["name", "version", "description", "author", "keywords"]:
        require(overlay[key] == manifest[key], f"Compatibility manifest differs: {key}")
    require(overlay["skills"] == "./skills", "Compatibility skill path")
    require(overlay["interface"] == dict(interface, capabilities=[]), "Compatibility presentation differs")
    marketplace = json.loads((root / ".agents/plugins/marketplace.json").read_text())
    require(marketplace["name"] == "leonardseo-math", "Marketplace identity")
    entries = marketplace["plugins"]
    require(len(entries) == 1 and entries[0]["name"] == manifest["name"], "Marketplace entry")
    require(entries[0]["source"] == {"source": "local", "path": "./"}, "Marketplace source must resolve to this root")

    paths = sorted((root / "skills").glob("*/SKILL.md"))
    require({p.parent.name for p in paths} == SKILLS, "Expected exactly eight skills")
    for path in paths:
        front = path.read_text().split("---", 2)
        require(len(front) == 3 and not front[0].strip(), f"Frontmatter missing: {path}")
        meta = yaml.safe_load(front[1])
        name = path.parent.name
        require(meta["name"] == name and isinstance(meta.get("description"), str) and meta["description"].strip(), f"Skill identity or description: {name}")
        require("TODO" not in path.read_text(), f"Unfinished scaffold: {name}")
        ui = yaml.safe_load((path.parent / "agents/openai.yaml").read_text())["interface"]
        require(25 <= len(ui["short_description"]) <= 64, f"UI description length: {name}")
        require(f"${name}" in ui["default_prompt"], f"Default prompt does not invoke {name}")

    links = 0
    for path in root.rglob("*.md"):
        if any(p in {".git", "dist", ".venv"} for p in path.relative_to(root).parts):
            continue
        for target in re.findall(r"\]\(([^\s)]+)\)", path.read_text()):
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            dest = (path.parent / unquote(url.path)).resolve() if url.path else path
            require(dest.is_relative_to(root), f"Reference escapes package: {path}: {target}")
            require(dest.exists(), f"Broken reference: {path}: {target}")
            if url.fragment and dest.suffix == ".md":
                headings = re.findall(r"^#{1,6}\s+(.+)$", dest.read_text(), re.M)
                anchors = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}
                require(unquote(url.fragment) in anchors, f"Broken anchor: {path}: {target}")
            links += 1
    require(len((root / "templates/goal.txt").read_text().splitlines()) == 1, "Goal draft must be one physical line")
    svg = ET.parse(root / "assets/banner.svg").getroot()
    require(svg.tag == "{http://www.w3.org/2000/svg}svg" and svg.get("viewBox") == "0 0 1440 480", "Banner SVG")
    print(f"PASS: {len(paths)} skills, manifests, marketplace, {links} local references, goal, banner")


if __name__ == "__main__":
    try:
        validate()
    except (ValueError, KeyError, OSError, yaml.YAMLError, ET.ParseError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
