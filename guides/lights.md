# Toggle room lights

[Room Lights](https://github.com/ProjectZomboid-Wrench/Wrench.Samples/tree/842ae4bb0aaa8d6e98df0ec91643c77ad7aa4248/Wrench.Samples.RoomLights) adds a world menu option for a room with usable switches. The menu passes the selected square to the callback so the action starts in the room the player clicked.

[!code-csharp[Choose available commands](../.build/samples/Wrench.Samples.RoomLights/RoomLights.cs#L23-L34)]

A room with mixed switch states offers both commands. Outside a room, the empty list suppresses both.

## Queue the walk before the action

[!code-csharp[Walk to each light switch](../.build/samples/Wrench.Samples.RoomLights/RoomLights.cs#L37-L50)]

The local variable `at` tracks where the queued actions will leave the player. The player hasn't moved when the loop runs. Re-reading `player.CurrentSquare` on each iteration would measure every distance from the starting position.

Test with two switches in different parts of a room, then try an outside square. See [WorldMenuFiller](xref:Zomboid.Lua.ContextMenus.WorldMenuFiller) for the underlying hook.
