# Find a type

Use the search box for a C# name such as `IsoPlayer` or `InventoryMenuFiller`. If you know the Lua or Java name, begin with the closest matching group below.

| Task | C# starting points |
| --- | --- |
| Load a mod or subscribe to an event | [ModInstance](xref:Wrench.ModInstance), [LuaEvents](xref:Wrench.LuaEvents) |
| Work with globals and tables | [LuaApi](xref:Wrench.LuaApi), [GameObject](xref:Wrench.GameObject) |
| Find a player | [Globals](xref:Zomboid.Java.Globals), [IsoPlayer](xref:Zomboid.Java.Characters.IsoPlayer) |
| Read a square or inventory item | [IsoGridSquare](xref:Zomboid.Java.Iso.IsoGridSquare), [InventoryItem](xref:Zomboid.Java.Inventory.InventoryItem) |
| Add a right-click action | [InventoryMenuFiller](xref:Zomboid.Lua.ContextMenus.InventoryMenuFiller), [WorldMenuFiller](xref:Zomboid.Lua.ContextMenus.WorldMenuFiller) |
| Add settings or UI | [ModOptions](xref:Zomboid.Lua.Options.ModOptions), [ISPanel](xref:Zomboid.Lua.ISPanel) |

## Browse Lua by source folder

Open [Zomboid.Lua](xref:Zomboid.Lua) and follow the folders under `media/lua`. For example, [client → ISUI](../api/lua/client/ISUI.md) contains [ISSpinBox](xref:Zomboid.Lua.ISSpinBox), [ISLabel](xref:Zomboid.Lua.ISLabel) and [ISUIElement](xref:Zomboid.Lua.ISUIElement). In C#, all three still use `using Zomboid.Lua;`.

## Read a binding

For example, [the Java IsoPlayer class](https://projectzomboid.com/modding/zombie/characters/IsoPlayer.html) maps to `Zomboid.Java.Characters.IsoPlayer`. The upstream JavaDocs give context for the original class. Check the C# reference for the exact names, overloads and available members in this release. The game exposes only part of its Java API to Lua, and the upstream docs may describe a different game build.

The reference is generated from released assemblies. Some members have signatures only. See [versions and source credits](releases.md) for the inputs.
