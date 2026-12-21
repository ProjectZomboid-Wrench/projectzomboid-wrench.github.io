# Troubleshooting

Start with the first step that failed. A successful build confirms that your code compiles. Loading it also depends on the game, loader and enabled mod list.

## The template cannot be found

Run `dotnet --list-sdks` and check for an 11.x SDK. Run `dotnet new list wrenchmod`. If it returns no match, follow the [template installation steps](quickstart.md). Check `dotnet nuget list source` if the package cannot be restored.

## The build fails during staging

Check three names. For a project called `MyFirstMod`, the project property `PZModId` and the `id` line in `mod.info` should both be `MyFirstMod`. The `dotnet` line points to the compiled DLL relative to the version folder, for example `dotnet=dotnet/MyFirstMod.dll`. See the [complete file layout](manual.md).

## The mod is missing from the menu

Check that you copied the folder **inside** `pzmod/`. An extra level such as `mods/MyFirstMod/MyFirstMod/42` prevents discovery. Confirm that the file is named `mod.info` and has no hidden `.txt` extension.

## Wrench is missing or the DLL fails to load

Check that the loader runs in the same game installation you launched. A Workshop subscription supplies the menu check only. Compare the host's binding versions with the [package versions](releases.md). A missing method after an update can mean the mod was built against a different binding revision.

If the log names a rejected method or assembly, look for unintended dependencies in `42/dotnet/` first. Remove copied host DLLs and rebuild with the [manual project settings](manual.md).

## The mod loads but the example prints nothing

The example listens for `OnGameStart`. Enter a world before checking the log. On Linux, the development launcher redirects output to `~/Zomboid/projectzomboid.sh.log`. Search for your mod ID and the first error before the missing message. Restart the game after changing an assembly.

When reporting an issue, include the game build, loader version, mod ID, reproduction steps and the first relevant log excerpt. Remove personal paths and account details.
