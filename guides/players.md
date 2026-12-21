# Install a Wrench mod

Wrench lets Project Zomboid run mods written in C# and other .NET languages. You need **a loader installed alongside the game** and **a support mod enabled in the game**. The support mod displays a warning if the loader is missing.

## 1. Install the loader for Build 42.23

Check the version on the game’s main menu. Open [Wrench releases](https://github.com/ProjectZomboid-Wrench/Wrench/releases) and look for a stable **42.23.x** release with an installer for your platform. The last number is the loader revision. If there’s no matching release, wait for one before continuing. Workshop subscriptions alone cannot install the loader.

Close the game. In Steam, use **Manage → Browse local files** to find its folder. Exit Steam if you want the installer to edit launch options. The installer includes the loader and may need internet access to install a private .NET 11 runtime.

### Windows x64

Run `WrenchSetup.exe`, choose **Game client**, and select the folder containing `ProjectZomboid64.exe` and `jre64`. Use **Normal Launch** in Steam.

### Native Linux x64

Extract all of `WrenchSetup-linux-x64.tar.gz`. Open a terminal in the extracted directory and run the following command, replacing the example path if your library is elsewhere.

```sh
./install.sh "$HOME/.local/share/Steam/steamapps/common/ProjectZomboid"
```

### Steam launch options

You can let the installer back up and edit your Steam profile. If you prefer to do it yourself, open **Properties → General → Launch Options**. For an empty field use the entry for your platform.

| Platform | Launch options |
| --- | --- |
| Windows | `-agentpath:wrench/wrench-agent.dll --` |
| Native Linux | `-javaagent:wrench/wrench-bootstrap.jar --` |

Keep existing JVM agents before a single `--` and game flags after it. For example, Windows with ZombieBuddy and debug mode uses `-agentlib:zbNative -agentpath:wrench/wrench-agent.dll -- -debug`. If you already load Wrench through `ProjectZomboid64.json`, use only one launch method. Avoid overwriting custom launch scripts.

## 2. Enable the Workshop dependency

Subscribe to [Wrench – .NET Mod Support](https://steamcommunity.com/sharedfiles/filedetails/?id=3860339462) and the mod you want to play. Enable **Wrench** and the dependent mod in the Mods menu. For an existing save, check its own enabled mods too.

For a local mod, put the folder containing `42/` and `common/` in your user profile's `Zomboid/mods/` directory. For example, the game should find `Zomboid/mods/MyFirstMod/42/mod.info`.

## 3. Check the first launch

Look for **Wrench 42.23.x** on the main menu. Start with a new test save. If the main menu says **Wrench is not installed**, the support mod loaded but could not find the running loader. [Check the installation](troubleshooting.md#wrench-is-missing-or-the-dll-fails-to-load) before changing your save.

### What does a full access prompt mean?

Wrench checks ordinary mods before loading them. A mod that requests `dotnetPermissions=full` can run unrestricted code on your computer. Only approve a mod whose source and author you trust. You can decline and leave it disabled. A code update can trigger another prompt.

See [how the loader checks mods](https://github.com/ProjectZomboid-Wrench/Wrench#mod-safety).

## Updates, repair and removal

- **Update.** The main menu can offer a newer revision for the installed loader’s game line. Download and restart are separate choices. If Steam updates the game to another build line, check releases for a matching installer. The loader does not detect that change for you.
- **Repair.** Close the game and rerun the installer matching your installed version. It checks the cached files and saves damaged payloads under `wrench/versions/.damaged-…`. If signature verification fails, stop and check the installer source. Preview builds have separate signing keys.
- **Remove.** Disable dependent mods and the Wrench support mod before closing the game. Remove only the Wrench launch option or JSON entry. Keep `--` if other JVM options remain. Move the game’s `wrench` folder to a backup location to preserve local mods and settings. Start the game again and check that the Wrench version has disappeared. Keep your saves and Steam profile.

## Compatibility limits

This guide covers native x64 clients. Steam Deck, Proton, macOS and Windows Alternate Launch are outside this setup. Combined launch options preserve recognised ZombieBuddy flags, but joint gameplay still needs testing. Check the release notes for tested configurations and known issues.
