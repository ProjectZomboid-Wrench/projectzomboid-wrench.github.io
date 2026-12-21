# Events and object lifetime

Put registration in `OnLoad` and game logic in the callback. Wrench creates each concrete [ModInstance](xref:Wrench.ModInstance) once. Loading a save or rebuilding the Lua environment can happen more than once in the same process.

| When you want to… | Where to start |
| --- | --- |
| Log a message after entering a world | `LuaEvents.OnGameStart` |
| Check a slow-changing stat | `LuaEvents.EveryTenMinutes` |
| Reapply a Lua wrapper when scripts reload | `PatchLua` in `OnLoad` |
| Process many loaded squares | `RegisterLuaEventBatch` and [LuaEventBatch](xref:Wrench.LuaEventBatch) |

## Stop listening

`RegisterLuaEvent` returns an `IDisposable`. Keep it when you need to unsubscribe. For example, to log only the first start after your mod loads, use this entry point.

```csharp
using System;
using Wrench;

public sealed class Once : ModInstance
{
    private IDisposable? subscription;

    public override void OnLoad()
    {
        subscription = RegisterLuaEvent(LuaEvents.OnGameStart, FirstStart);
    }

    private void FirstStart()
    {
        Log.Info("First game started");
        subscription?.Dispose();
        subscription = null;
    }
}
```

Disabling a mod pauses its event handlers and patches. Its assembly can remain loaded. Restart the game to test a newly compiled DLL.

## Store data between calls

Suppose you want to warn a player when they get thirsty. Store the player index and whether you have shown the warning. Look up the player and stats again on the next check. See [the alert example](alerts.md).

Game objects returned inside a callback normally expire when the call ends. If you genuinely need a persistent [GameObject](xref:Wrench.GameObject), `Keep()` returns a separate copy. Dispose that copy when finished. It still belongs on the game thread inside a handler or Lua call.

For a busy event such as `LoadGridsquare`, measure how many squares you inspect and how often you cross into Java. A batch handler can process a chunk together. Be prepared for batches of one.
