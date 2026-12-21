# Package a mod

Run `dotnet build -c Release` and open `bin/Release/net11.0/pzmod/`. Its child directory is the mod you distribute. Try that exact folder in your local mods directory before uploading it.

## Workshop layout

Create a Workshop project with Project Zomboid's uploader. For the [starter project](quickstart.md), place the staged mod here.

```text
MyFirstMod/
├── workshop.txt
├── preview.png
└── Contents/mods/MyFirstMod/
    ├── 42/
    │   ├── mod.info
    │   └── dotnet/MyFirstMod.dll
    └── common/
```

Keep the Workshop project and its item ID for future updates. Put translation files and other shared assets in your source project's `mod/common/` so the next build includes them.

## Before publishing

- Confirm `require=\Wrench` is present in `mod.info`. Add [Wrench – .NET Mod Support](https://steamcommunity.com/sharedfiles/filedetails/?id=3860339462) as a required Workshop item. Its ID is `3860339462`.
- Tell players that they also need the [separate loader](players.md). Include the game and binding versions you tested.
- Check the staged DLLs. Keep your own assembly and any required mod dependencies. Remove private copies of the Wrench API and game bindings.
- Test with the local development copy disabled so you know which files loaded. If your mod requests full access, explain why before asking players to install it.
