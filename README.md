# R5Flowstate modding kit

Kit to make mods for Apex Legends S30 modded client (R5Flowstate). Make gameplay changes, weapon changes, or make
your own weapons, maps, custom models and engine changes. Everything you need to make a mod compatible with
[R5Flowstate Thunderstore](https://thunderstore.io/c/r5flowstate/) is here.

## Make your first mod

You need Python 3.10 or newer. Open a terminal in this folder:

```
cli\r5f mod new YourTeam.MyMod
cli\r5f mod dev MyMod --link "D:\Games\R5Flowstate"
```

The first line makes the mod. The second one links it to your game, so use the folder where your game is installed.

Turn the mod on in the launcher's Mods tab, start a local match and type `!yourteam_mymod_hello` in chat. If it says
hello back, it works.

When you are ready to share it:

```
cli\r5f mod check MyMod
cli\r5f mod publish MyMod --team YourTeam
```

Upload the zip to Thunderstore. `YourTeam` has to be your Thunderstore team name.

Step by step, with examples: https://r5flowstate.org/tools/mod-guide/

## What do you want to make?

| I want to | Start here |
|---|---|
| Change gameplay | `examples/VampireRounds` and `MODDING.md` section 4 |
| Change a weapon | `MODDING.md` section 7 |
| Make a weapon | `examples/HopupSample` |
| Change sounds | `cli/SOUND.md` |
| Make a map | `cli\r5f map new YourTeam.MyMap` |
| Use custom models | `MODDING.md` section 7 |
| Add chat commands, polls or settings | `examples/FlowstateSample` |
| Write a plugin in C or C++ | `plugin-sdk/GUIDE.md` |
| Change the engine | `tools/engine_mod/README.md` |

## What is in here

```
MODDING.md      the long guide, with every rule and limit
cli/            the r5f tool
examples/       small mods to copy
templates/      what a new mod starts from
reference/      every function a script can call
plugin-sdk/     for plugins
tools/          build tools for plugins and engine mods
skills/         for coding agents
```

Plugins need wasi-sdk 34. Native plugins and engine mods need Visual Studio with the C++ tools.

Using a coding agent? Give it https://r5flowstate.org/mod-guide.md

## License

MIT, see `LICENSE`. Names, scripts and values that come from Apex Legends belong to Electronic Arts and Respawn
Entertainment and are not covered. This kit is not affiliated with either.
