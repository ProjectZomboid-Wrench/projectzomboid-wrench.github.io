# Your first C# mod

Create a mod that logs **Game started** when you enter a world. You'll need the .NET 11 SDK to build it. You can complete the build before installing the game or loader.

## Create the project

Install the [Wrench template](https://www.nuget.org/packages/Wrench.Templates/1.0.0) once. Then run the remaining commands from the directory where you keep your projects.

```sh
dotnet new install Wrench.Templates
dotnet new wrenchmod -n MyFirstMod
cd MyFirstMod
dotnet build
```

For a custom author and description, add `--mod-author "Player One" --description "My first mod"` to the second command. The template uses the display name in the menu and replaces punctuation and spaces with underscores in the ID.

## Follow the event

Open `Mod.cs`. Wrench creates your [ModInstance](xref:Wrench.ModInstance) and calls `OnLoad`. That is where the template registers a callback.

```csharp
using Wrench;

public sealed class Mod : ModInstance
{
    public override void OnLoad()
    {
        RegisterLuaEvent(LuaEvents.OnGameStart, () => Log.Info("Game started"));
    }
}
```

Change the message to `"MyFirstMod is running"` and build again. This makes it easy to distinguish your new build from the original.

## Run it

1. Follow the [player setup](players.md) for the loader and support mod.
2. Copy `bin/Debug/net11.0/pzmod/MyFirstMod` into `Zomboid/mods/` under your user profile.
3. Enable **MyFirstMod**, then start a test game.
4. Search the Wrench log for `MyFirstMod is running`. The message appears when the event fires.

If it doesn't appear, [check each loading step](troubleshooting.md). Once it works, [show a message over the player](interop.md) or [inspect the project files](manual.md).
