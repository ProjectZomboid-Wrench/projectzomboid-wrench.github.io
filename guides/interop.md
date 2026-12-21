# Calling Java and Lua

Many mods use both bindings in a single action. For example, the [inventory recipe](inventory.md) reads Java inventory objects, then queues a vanilla Lua action to move them.

## Show a message over the player

Replace `Mod.cs` in the [starter project](quickstart.md) with this example. Enter a single-player world to see the greeting.

```csharp
using Wrench;
using Zomboid.Java;
using Zomboid.Java.Characters;

public sealed class Greeting : ModInstance
{
    public override void OnLoad() =>
        RegisterLuaEvent(LuaEvents.OnGameStart, Greet);

    private void Greet()
    {
        var player = Globals.GetPlayer();
        if (player is not null)
            HaloTextHelper.AddGoodText(player, "Welcome back!");
    }
}
```

[Globals](xref:Zomboid.Java.Globals) exposes Java functions available to Lua. [IsoPlayer](xref:Zomboid.Java.Characters.IsoPlayer) represents the player. For split screen, check each local player separately as in [Needs Alerts](alerts.md).

## Choose a Lua entry point

- Use [LuaGlobals](xref:Zomboid.Lua.LuaGlobals) for vanilla Lua functions such as `GetPlayerLoot`.
- Use [ISTimedActionQueue](xref:Zomboid.Lua.ISTimedActionQueue) for game actions that should take time and respect the player's queue.
- Use [LuaApi](xref:Wrench.LuaApi) through the protected `Lua` property for globals and tables you cannot access through a typed wrapper.

## Wrap an existing function

A wrapper can run code around an existing Lua function. Put it inside `PatchLua` so Wrench applies it again after a Lua reload. This example assumes the tutorial table has loaded. Use it only in a context where that table exists.

```csharp
using Wrench;

public sealed class TraceTutorial : ModInstance
{
    public override void OnLoad()
    {
        PatchLua(() => Lua.Wrap("Tutorial1.lockDoor", call =>
        {
            Log.Info("Tutorial is locking the door");
            return call.CallOriginal();
        }));
    }
}
```

Returning the original result preserves what the caller sees. Use `Replace` when you intend to supply the whole implementation. For a larger example, read the [tutorial sample](https://github.com/ProjectZomboid-Wrench/Wrench.Samples/tree/main/Wrench.Samples.Tutorial).
