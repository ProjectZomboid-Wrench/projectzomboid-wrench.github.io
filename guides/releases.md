# Versions and credits

This edition covers Project Zomboid **Build 42.23**. The table lists the versions used for these pages. It makes no compatibility claim for an older loader.

| Component | Published package | Purpose |
| --- | --- | --- |
| Core API | [Wrench.Api 0.1.1](https://www.nuget.org/packages/Wrench.Api/0.1.1) | Mod entry point, events and build targets |
| Java | [Wrench.Game.Java 42.23.0](https://www.nuget.org/packages/Wrench.Game.Java/42.23.0) | Game objects and exposed functions |
| Lua | [Wrench.Game.Lua 42.23.0](https://www.nuget.org/packages/Wrench.Game.Lua/42.23.0) | UI, actions and Lua classes |
| Starter | [Wrench.Templates 1.0.0](https://www.nuget.org/packages/Wrench.Templates/1.0.0) | The `wrenchmod` project template |

## Loader compatibility

For Build 42.23, look for a stable `42.23.x` loader on [GitHub Releases](https://github.com/ProjectZomboid-Wrench/Wrench/releases). The loader, Java bindings and Lua bindings have independent revisions. The core API follows its own version sequence. Check the release notes for the packages a loader actually includes. See the [player guide](players.md) for setup and platform limits.

## Update an existing mod

The first two binding version numbers identify the game line. The last number tracks binding revisions. Java and Lua can ship different revisions. The template selects stable `0.1.*` and `42.23.*` packages. To reproduce this snapshot, use the [pinned project](manual.md). For a preview, select a specific published prerelease and check the loader provides the same assemblies.

Moving from the earlier 42.22 bindings? Read the [Java migration notes](https://github.com/ProjectZomboid-Wrench/Wrench.Game/blob/java-v42.23.0/Wrench.Game.Java/CHANGELOG.md) and [Lua migration notes](https://github.com/ProjectZomboid-Wrench/Wrench.Game/blob/lua-v42.23.0/Wrench.Game.Lua/CHANGELOG.md), then rebuild. Some signatures have been removed.

## Source credits

Wrench's generators adapt parameter names and documentation from PZ-Umbrella's [pz-rosetta-source](https://github.com/PZ-Umbrella/pz-rosetta-source/tree/9c9a177) and Lua type information from [pz-lua-stubdata](https://github.com/PZ-Umbrella/pz-lua-stubdata/tree/ac9c691). Both datasets use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The generated C# bindings and this reference change the representation and naming of those sources.

The examples come from [Wrench.Samples](https://github.com/ProjectZomboid-Wrench/Wrench.Samples). Wrench is an independent project for Project Zomboid modders.
