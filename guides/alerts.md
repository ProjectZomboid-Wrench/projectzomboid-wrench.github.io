# Show a needs alert once

[Needs Alerts](https://github.com/ProjectZomboid-Wrench/Wrench.Samples/tree/842ae4bb0aaa8d6e98df0ec91643c77ad7aa4248/Wrench.Samples.NeedsAlerts) warns a player about thirst, hunger or fatigue. The important part is deciding when to rearm each warning.

[!code-csharp[Check needs on a timer](../.build/samples/Wrench.Samples.NeedsAlerts/NeedsAlerts.cs#L22-L42)]

`HashSet.Add` returns true the first time a key appears. A player who stays thirsty receives one alert. Drinking enough removes the key, so the next threshold crossing can alert them again. Including the player index in the key keeps split-screen players independent.

## Let players choose

[!code-csharp[Mod Options switches](../.build/samples/Wrench.Samples.NeedsAlerts/NeedsAlerts.cs#L47-L52)]

Each field supplies a setting that the check reads through `need.Enabled.Value`. The sample stores translated labels under `mod/common/media/lua/shared/Translate/EN/`. See [ModOptions](xref:Zomboid.Lua.Options.ModOptions) for more controls.
