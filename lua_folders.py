"""Add Lua source folders to DocFX navigation without changing C# type identities."""
from collections import defaultdict
from pathlib import Path
import re
import xml.etree.ElementTree as ET

import yaml


def source_paths(xml):
    paths = {}
    for member in ET.parse(xml).findall("members/member"):
        name = member.get("name", "")
        summary = member.find("summary")
        if not name.startswith("T:Zomboid.Lua.") or summary is None:
            continue
        # Both vanilla classes and static tables carry their folder in the XML summary.
        match = re.fullmatch(r"Lua (?:class|table) .+? \(((?:client|shared|server)(?:/[\w-]+)*)\)\.",
                             "".join(summary.itertext()).strip())
        if match:
            paths[name[2:]] = match[1]
    return paths


def group_lua(api, xml):
    paths = source_paths(xml)
    toc_file = api / "toc.yml"
    namespace_file = api / "Zomboid.Lua.yml"
    toc = yaml.safe_load(toc_file.read_text())
    namespace = yaml.safe_load(namespace_file.read_text())
    lua = next(row for row in toc["items"] if row["uid"] == "Zomboid.Lua")
    folders = defaultdict(set)
    types = defaultdict(list)
    for item in lua["items"]:
        folder = paths.get(item["uid"], "")
        types[folder].append(item)
        while folder:
            parent, _, name = folder.rpartition("/")
            folders[parent].add(name)
            folder = parent

    def children(parent):
        nodes = []
        for name in sorted(folders[parent], key=str.casefold):
            path = f"{parent}/{name}" if parent else name
            link = f"lua/{path}.md"
            subfolders = children(path)
            page = api / link
            page.parent.mkdir(parents=True, exist_ok=True)
            lines = [f"# {path}", "", "C# namespace · [Zomboid.Lua](xref:Zomboid.Lua)", ""]
            if subfolders:
                lines.extend(["## Folders", ""])
                for sub in subfolders:
                    child = sub["name"]
                    lines.append(f"- [{child}]({name}/{child}.md)")
            if types[path]:
                lines.extend(["", "## Types", ""])
                for item in types[path]:
                    lines.append(f"- [{item['name']}](xref:{item['uid']})")
            page.write_text("\n".join(lines) + "\n")
            nodes.append({"name": name, "href": link, "items": subfolders + types[path]})
        return nodes

    roots = children("")
    if not roots:
        raise ValueError("No Lua paths found in the binding summaries")
    lua["items"] = roots + types[""]
    entry = namespace["items"][0]
    entry["children"] = [item["uid"] for item in types[""]]
    links = " · ".join(f"[{node['name']}]({node['href']})" for node in roots)
    entry["summary"] = (
        "Browse the game's Lua classes and tables by folder under `media/lua`. "
        "Import them all with `using Zomboid.Lua;`.\n\n"
        f"{links}\n\nThe remaining types below are Wrench helpers."
    )
    for path, kind, data in [(toc_file, "TableOfContent", toc),
                             (namespace_file, "ManagedReference", namespace)]:
        path.write_text(f"### YamlMime:{kind}\n" + yaml.safe_dump(data, sort_keys=False, allow_unicode=True))
