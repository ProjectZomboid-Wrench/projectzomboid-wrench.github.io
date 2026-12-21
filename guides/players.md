# Install a Wrench mod

Wrench lets Project Zomboid run mods written in C# and other .NET languages. You need **a loader installed alongside the game** and **a support mod enabled in the game**. The support mod displays a warning if the loader is missing.

## 1. Check your loader

Check the [loader releases](https://github.com/ProjectZomboid-Wrench/Wrench/releases) for a build compatible with your game and the mod. This guide covers **Build 42.23**. Follow the installation instructions for that loader build. The NuGet packages are for compiling mods.

> [!IMPORTANT]
> If there is no compatible loader for your platform, subscribing on Steam alone won't let you run the mod. The [Linux developer setup](https://github.com/ProjectZomboid-Wrench/Wrench#installing-into-project-zomboid-linux) assumes you can build the loader from source. Check which bindings your build includes before using it with a mod compiled for 42.23. If you use the test build, leave out the bundled test mods in the `dist/mods/` folder.

## 2. Enable the Workshop dependency

Subscribe to [Wrench – .NET Mod Support](https://steamcommunity.com/sharedfiles/filedetails/?id=3860339462) and the mod you want to play. Enable **Wrench** and the dependent mod in the Mods menu. For an existing save, check its own enabled mods too.

For a local mod, put the folder containing `42/` and `common/` in your user profile's `Zomboid/mods/` directory. For example, the game should find `Zomboid/mods/MyFirstMod/42/mod.info`.

## 3. Check the first launch

Start with a new test save. If the main menu says **Wrench is not installed**, the support mod loaded but could not find the running loader. [Check the installation](troubleshooting.md#wrench-is-missing-or-the-dll-fails-to-load) before changing your save.

### What does a full access prompt mean?

Wrench checks ordinary mods before loading them. A mod that requests `dotnetPermissions=full` can run unrestricted code on your computer. Only approve a mod whose source and author you trust. You can decline and leave it disabled. A code update can trigger another prompt.

See [how the loader checks mods](https://github.com/ProjectZomboid-Wrench/Wrench#mod-safety).
