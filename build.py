"""Generate Wrench documentation from released DLLs, their source comments and tested samples."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

from lua_folders import group_lua

root = Path(__file__).resolve().parent
os.chdir(root)
work = root / ".build"
site = root / "_site"
versions = json.loads(Path("versions.json").read_text())
org = "https://github.com/ProjectZomboid-Wrench"
packages = {"Wrench.Api": "api", "Wrench.Game.Java": "java", "Wrench.Game.Lua": "lua"}


def run(*args, cwd=root):
    subprocess.run(args, cwd=cwd, check=True)


def checkout(repo, commit, target):
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError(f"Expected a full commit for {repo}")
    dest = work / target
    shutil.rmtree(dest, ignore_errors=True)
    local = root.parent / repo
    if (local / ".git").exists() and subprocess.run(
        ["git", "cat-file", "-e", commit], cwd=local, stderr=subprocess.DEVNULL
    ).returncode == 0:
        dest.mkdir()
        run("git", "archive", "--format=tar", "-o", work / "source.tar", commit, cwd=local)
        run("tar", "-xf", work / "source.tar", cwd=dest)
    else:
        run("git", "init", "-q", dest)
        run("git", "fetch", "--depth=1", f"{org}/{repo}.git", commit, cwd=dest)
        run("git", "checkout", "-q", "--detach", commit, cwd=dest)


def compile_examples():
    for sample in ["GatherAll", "RoomLights", "NeedsAlerts"]:
        run("dotnet", "build", work / "samples" / f"Wrench.Samples.{sample}",
            "-c", "Release", "-v:q", "-p:WrenchPackages=" + str(work / "packages"),
            "-p:WrenchApiVersion=" + versions["api"],
            "-p:WrenchGameJavaVersion=" + versions["java"],
            "-p:WrenchGameLuaVersion=" + versions["lua"])

    def snippet(page, lang):
        text = Path(f"guides/{page}.md").read_text()
        return text.split("```" + lang + "\n")[1].split("```")[0]

    demo = work / "manual"
    shutil.rmtree(demo, ignore_errors=True)
    (demo / "mod/42").mkdir(parents=True)
    (demo / "MyFirstMod.csproj").write_text(snippet("manual", "xml"))
    (demo / "mod/42/mod.info").write_text(snippet("manual", "text"))
    (demo / "Mod.cs").write_text(snippet("quickstart", "csharp"))
    run("dotnet", "build", demo, "-c", "Release", "-v:q")
    if not (demo / "bin/Release/net11.0/pzmod/MyFirstMod/42/dotnet/MyFirstMod.dll").exists():
        raise RuntimeError("Manual project did not stage the mod")
    for name, code in [("events", snippet("events", "csharp"))] + [
        (f"interop{i}", part.split("```")[0])
        for i, part in enumerate(Path("guides/interop.md").read_text().split("```csharp\n")[1:])
    ]:
        (demo / f"{name}.cs").write_text("#nullable enable\n" + code)
    run("dotnet", "build", demo, "-c", "Release", "--no-restore", "-v:q")


def prepare():
    work.mkdir(exist_ok=True)
    os.environ["NUGET_PACKAGES"] = str(work / "public-packages")
    (work / "packages").mkdir(exist_ok=True)
    checkout("Wrench.Samples", versions["samples"], "samples")
    compile_examples()
    assemblies = work / "assemblies"
    shutil.rmtree(assemblies, ignore_errors=True)
    assemblies.mkdir()
    restore = json.loads((work / "manual/obj/project.assets.json").read_text())
    sources = {}
    for package, key in packages.items():
        path = restore["libraries"][package + "/" + versions[key]]["path"]
        directory = next(Path(folder) / path for folder in restore["packageFolders"]
                         if (Path(folder) / path).is_dir())
        origin = json.loads((directory / ".nupkg.metadata").read_text())["source"]
        if origin != "https://api.nuget.org/v3/index.json":
            raise RuntimeError(f"{package} restored from unexpected source {origin}")
        for suffix in [".dll", ".xml"]:
            file = directory / "lib/net11.0" / (package + suffix)
            if file.exists():
                shutil.copy(file, assemblies)
        if key != "api" and not (assemblies / (package + ".xml")).exists():
            nuspec = ET.parse(next(directory.glob("*.nuspec")))
            commit = nuspec.find(".//{*}repository").get("commit")
            sources.setdefault(commit, []).append(package)

    # The first stable bindings shipped without XML. Keep the published DLLs authoritative.
    for commit, names in sources.items():
        checkout("Wrench.Game", commit, "game")
        for name in names:
            project = work / "game" / name
            run("dotnet", "build", project, "-c", "Release", "-v:q", "-m:1",
                "-p:GenerateDocumentationFile=true", "-p:NoWarn=1591%3B1573%3B0108%3B0114")
            shutil.copy(project / "bin/Release/net11.0" / (name + ".xml"), assemblies)


def docfx(*args):
    # The .NET 11 RC SDK selects the stable net11 tool even on RC-only hosts.
    version = json.loads(Path("dotnet-tools.json").read_text())["tools"]["docfx"]["version"]
    cache = Path(os.environ.get("NUGET_PACKAGES", Path.home() / ".nuget/packages"))
    binary = Path("docfx") / version / "tools/net10.0/any/docfx.dll"
    tool = cache / binary
    if not tool.exists():
        tool = Path.home() / ".nuget/packages" / binary
    runtimes = subprocess.check_output(["dotnet", "--list-runtimes"], text=True)
    if tool.exists() and "Microsoft.NETCore.App 10." in runtimes:
        run("dotnet", tool, *args)
    else:
        run("dotnet", "docfx", *args)


def finish():
    shutil.copy("index.html", site)
    shutil.copytree("assets", site / "assets", dirs_exist_ok=True)
    (site / ".nojekyll").touch()
    index = json.loads((site / "index.json").read_text())
    names = []
    for path, entry in index.items():
        if not path.startswith("api/") or path.startswith("api/lua/"):
            continue
        name = Path(path).stem
        names.append(name)
        # Avoid indexing the same inherited signatures on thousands of pages.
        page = (site / path).read_text()
        members = re.findall(r'<h3 [^>]*data-uid="([^"]+)"', page)
        words = dict.fromkeys(m.split("(")[0].split(".")[-1] for m in members)
        entry["summary"] = name + " " + " ".join(words)
    (site / "index.json").write_text(json.dumps(index, separators=(",", ":")))
    (site / "assets/types.js").write_text("const types = " + json.dumps(sorted(names)) + ";")
    print(f"Indexed {len(names)} API pages")
    run(sys.executable, "check.py")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-only", action="store_true", help="Reuse the previous API metadata and snippets")
    parser.add_argument("--finish-only", action="store_true", help="Refresh the home page and check existing HTML")
    args = parser.parse_args()
    if not args.finish_only:
        if not args.render_only:
            prepare()
            shutil.rmtree("api", ignore_errors=True)
            docfx("metadata")
            group_lua(root / "api", work / "assemblies/Wrench.Game.Lua.xml")
        shutil.rmtree(site, ignore_errors=True)
        docfx("build", "--maxParallelism", "4", "--warningsAsErrors")
    finish()
