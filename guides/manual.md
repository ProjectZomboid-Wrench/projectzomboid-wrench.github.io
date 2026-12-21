# Set up a project by hand

Use this path to add Wrench to an existing C# project or see what the [template](quickstart.md) creates. The example pins the [stable release](releases.md) so you can reproduce the build.

## MyFirstMod.csproj

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net11.0</TargetFramework>
    <PZModId>MyFirstMod</PZModId>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Wrench.Api" Version="0.1.1" ExcludeAssets="runtime" />
    <PackageReference Include="Wrench.Game.Java" Version="42.23.0" ExcludeAssets="runtime" />
    <PackageReference Include="Wrench.Game.Lua" Version="42.23.0" ExcludeAssets="runtime" />
  </ItemGroup>
  <Target Name="CreateCommonFolder" AfterTargets="StagePZMod">
    <MakeDir Directories="$(OutDir)pzmod/$(PZModId)/common" />
  </Target>
</Project>
```

`Wrench.Api` supplies the staging target. Setting `PZModId` enables it. The loader provides all three assemblies when the game runs, so exclude their runtime assets.

## mod/42/mod.info

```text
name=My First Mod
id=MyFirstMod
author=Player One
description=Logs a message when the game starts.
require=\Wrench
dotnet=dotnet/MyFirstMod.dll
```

The display name can contain spaces. The ID identifies the mod, while the DLL name follows the project filename unless you set `AssemblyName`.

## Mod.cs

Copy the [entry point](quickstart.md#follow-the-event) into `Mod.cs` beside the project file. Run `dotnet build -c Release`. You should find the following under `bin/Release/net11.0/pzmod/`.

```text
MyFirstMod/
├── 42/
│   ├── mod.info
│   └── dotnet/
│       └── MyFirstMod.dll
└── common/
```

The output can also include symbols and a dependency manifest. Put shared assets under `mod/common/` in the source project. Each build recreates the staged directory, so edits made there will disappear. [Test or distribute the mod](distribution.md).
