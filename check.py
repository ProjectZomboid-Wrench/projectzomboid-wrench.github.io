"""Check local navigation, links and anchors, including the generated API pages."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
from html import unescape
import json
import re

from lua_folders import source_paths

root = Path("_site").resolve()
pages = list(root.rglob("*.html"))
anchors = {}
links = set()
for path in pages:
    page = path.read_text()
    anchors[path] = set(re.findall(r'\bid="([^"]+)"', page))
    for raw in re.findall(r'(?:href|src)="([^"]+)"', page):
        url = urlsplit(unescape(raw))
        if url.scheme or url.netloc:
            continue
        links.add((path.parent if url.path else path, unquote(url.path), unquote(url.fragment)))

bad = []
for origin, name, anchor in links:
    path = (origin / name).resolve()
    if path.is_dir():
        path /= "index.html"
    if path not in anchors and not path.is_file():
        bad.append(f"Missing {path} from {origin}")
    elif anchor and path in anchors and anchor not in anchors[path]:
        bad.append(f"Missing {path.name}#{anchor}")

versions = json.loads(Path("versions.json").read_text())
release = (root / "guides/releases.html").read_text()
for package, key in [("Wrench.Api", "api"), ("Wrench.Game.Java", "java"),
                     ("Wrench.Game.Lua", "lua"), ("Wrench.Templates", "templates")]:
    expected = f"https://www.nuget.org/packages/{package}/{versions[key]}"
    if expected not in release:
        bad.append(f"Check the release table for {expected}")
if f"BUILD {versions['game']}" not in (root / "index.html").read_text():
    bad.append("Check the homepage game version")
for page in ["inventory", "lights", "alerts"]:
    text = (root / f"guides/{page}.html").read_text()
    if versions["samples"] not in text or text.count('class="lang-csharp"') < 2:
        bad.append(f"Check sample links and snippets on {page}")
for key in ["Wrench.ModInstance", "Zomboid.Java.Characters.IsoPlayer", "Zomboid.Lua.ISPanel"]:
    if root / "api" / (key + ".html") not in anchors:
        bad.append(f"Missing reference page for {key}")

# Folder pages must preserve each binding's original UID and flat URL.
lua = next(n for n in json.loads((root / "api/toc.json").read_text())["items"]
           if n.get("topicUid") == "Zomboid.Lua")
paths = source_paths(".build/assemblies/Wrench.Game.Lua.xml")
locations = {}


def check_folder(node, path=""):
    for item in node["items"]:
        uid = item.get("topicUid")
        if not uid:
            subpath = (path + "/" + item["name"]).lstrip("/")
            if item["href"] != f"lua/{subpath}.html":
                bad.append(f"Wrong folder link for {subpath}")
            check_folder(item, subpath)
            continue
        if uid in locations or path != paths.get(uid, ""):
            bad.append(f"Unexpected placement for {uid} in {path}")
        locations[uid] = path
        expected = uid.replace("`", "-") + ".html"
        if item["href"] != expected or root / "api" / expected not in anchors:
            bad.append(f"Missing Lua page for {uid}")


check_folder(lua)
for missing in paths.keys() - locations.keys():
    bad.append(f"Missing Lua navigation entry for {missing}")
for name in ["ISSpinBox", "ISLabel", "ISUIElement"]:
    if locations.get(f"Zomboid.Lua.{name}") != "client/ISUI":
        bad.append(f"Expected {name} under client/ISUI")
if locations.get("Zomboid.Lua.LuaGlobals") != "":
    bad.append("Expected LuaGlobals at the namespace root")

if bad:
    raise SystemExit(f"{len(bad)} broken links\n" + "\n".join(sorted(bad)[:12]))
print(f"Checked {len(pages)} HTML files and {len(links)} distinct local targets")
