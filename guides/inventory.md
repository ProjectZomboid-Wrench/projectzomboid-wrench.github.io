# Gather matching items

Right-click a stack of nails to gather every matching item from containers visible in the loot window. [Gather All](https://github.com/ProjectZomboid-Wrench/Wrench.Samples/tree/842ae4bb0aaa8d6e98df0ec91643c77ad7aa4248/Wrench.Samples.GatherAll) supplies a translation and an [InventoryMenuFiller](xref:Zomboid.Lua.ContextMenus.InventoryMenuFiller).

## Count now, collect on click

[!code-csharp[Gather matching items](../.build/samples/Wrench.Samples.GatherAll/GatherAll.cs#L24-L39)]

The menu can open without a matching item. Return early in that case. Use `GetFullType()` for the comparison and `GetDisplayName()` for the label. The displayed count is a snapshot.

When the player clicks, `Take` looks up the current items again. This avoids holding live inventory wrappers across callbacks. Queueing `ISInventoryTransferAction` for each item lets the game handle the transfer.

## Where to look for items

[!code-csharp[Visible containers](../.build/samples/Wrench.Samples.GatherAll/GatherAll.cs#L41-L49)]

Try opening two containers containing the same item. Check the count, then close one container and open the menu again. Only visible containers should contribute.
