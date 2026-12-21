# Wrench documentation

Source for the Project Zomboid Wrench organisation site. The first edition covers Build 42.23. The [documentation request](https://github.com/ProjectZomboid-Wrench/Wrench.Game/issues/4) tracks the original scope.

## Preview

Use Python 3.10+, Git, tar and the .NET 11 SDK. With an 11 RC SDK, also install the stable .NET 10 runtime for DocFX. Run from the repository root.

```sh
python3 -m pip install -r requirements.txt
dotnet tool restore
python3 build.py
python3 -m http.server 8080 --directory _site --bind 127.0.0.1
```

Open [the local site](http://127.0.0.1:8080/). The generated navigation and full-text search need HTTP. The build requires access to NuGet.org and the public Wrench repositories. Allow several minutes and a few GB of scratch space for the reference.

- After editing Markdown, run `python3 build.py --render-only` to reuse the extracted API data. Run the full build for changes to examples, source revisions or dependencies.
- After editing the homepage, CSS under `assets/` or search script, use `python3 build.py --finish-only`.
- Run `python3 check.py` to check internal links and fragments without rebuilding.

## How it works

- `versions.json` records the documentation snapshot. Update the pinned project in `guides/manual.md`, release table, homepage and examples with each new game line.
- The build compiles the manual project and example code blocks, then reads the restored DLLs and any XML documentation supplied by the packages. Missing binding comments are generated from the repository commit in each NuGet manifest. The actual API surface comes from the published DLLs.
- Cookbook listings reference line ranges in the pinned Wrench.Samples source. Check these ranges and their GitHub links when advancing the sample commit. Sample projects are compiled against the selected packages. These checks do not run Project Zomboid.
- Pinned sources are exported from sibling repositories if available. Otherwise, Git fetches the same commits from GitHub. Uncommitted changes in the other projects are ignored.
- After DocFX extracts metadata, `lua_folders.py` groups Lua classes and tables using the source paths in their XML summaries. This affects documentation navigation only. Run a full build after changing the grouping logic.
- DocFX generates guides and reference pages. The homepage uses a small filename index and the full site uses a separate search index of guides, types and declared members. See [source credits](guides/releases.md).

## Publication

The intended repository name is `ProjectZomboid-Wrench/projectzomboid-wrench.github.io`. Choose **GitHub Actions** under **Settings → Pages** before deploying. Pull requests run the checks. Pushes to `main` and manual runs on `main` deploy the site with the [Pages workflow](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). Only `_site/` is published.

Keep unreleased internals and design proposals in the loader repository. Update the player guide when a supported loader installer is available.
