# Server Welcome

This mod greets every player once per match with a message you choose. It runs only on the server, so players who join your server do not need to install anything.

## For server hosts

1. Open the launcher's **Mods > Browse** tab, install it and leave it enabled.
2. Edit `mods/R5Flowstate-ServerWelcome/cfg/autoload/r5flowstate_serverwelcome__welcome.cfg`:

```
r5f_welcome_text "Welcome to the server. Have fun!"
r5f_welcome_seconds 8
```

You can also set both values from the server console while it runs. If `r5f_welcome_text` is empty, the message is off.

## For mod authors

This package is the reference layout for an R5Flowstate mod:

```
manifest.json        Thunderstore metadata
icon.png             256x256
README.md
mod.vdf              id must be <Thunderstore team>.<package name>
scripts/vscripts/scripts.rson
scripts/vscripts/<your folder>/*.nut
cfg/autoload/*.cfg   only your own convars, or archived settings
```

- The mod id in `mod.vdf` must be your Thunderstore team name, a dot, and the package name (here `R5Flowstate.ServerWelcome`). The launcher refuses any other id, so nobody can publish under your id. It is 4 to 32 characters.
- Entry points are named after the id with dots turned into underscores. They are `CodeCallback_<id>_ModInit` (server), `ClientCodeCallback_<id>_ModInit` and `UICodeCallback_<id>_ModInit`.
- `realm` is `server`, `client` or `both`. A server-only mod is never asked of players.
- Every file must carry your namespace, which is the id in lowercase with dots turned into underscores (here `r5flowstate_serverwelcome`). Either put the file in a folder named exactly that (`scripts/vscripts/r5flowstate_serverwelcome/...`), or start its name with the namespace and two underscores (`paks/Win64/r5flowstate_serverwelcome__skins.rpak`, `cfg/autoload/r5flowstate_serverwelcome__welcome.cfg`).
- No game file uses `__`, so these names can never be mistaken for one. Only `mod.vdf`, `manifest.json`, `icon.png`, `README.md`, `CHANGELOG.md`, `LICENSE`, `scripts/vscripts/scripts.rson`, `paks/Win64/preload.rson` and `playlists_r5_patch.txt` are exempt. The game refuses the whole mod otherwise, so a mod can never stand in for one of the game's own files.
- A map mod names its maps `mp_<namespace>__<name>` and declares them in `mod.vdf`, for example `"Maps" { "mp_r5flowstate_serverwelcome__arena" "1" }`. It may then ship that map's files (`maps/<map>.bsp`, `vpk/client_<map>.bsp.pak000_dir.vpk`, `paks/Win64/<map>.rpak`, ...).
- New datatables go in `datatable/<namespace>__*.csv`, and new settings assets go in `settings/<namespace>/...json`. Both use the same formats as the game's `platform/datatable` and `platform/settings` folders. A player's own `platform/` files always win over a mod's.
- To replace a stock datatable, declare it and ship it under its own name. Use `"DatatableOverrides" { "survival_loot" "1" }` with `datatable/survival_loot.csv`. If two enabled mods replace the same table, neither applies. The launcher shows players what a mod replaces.
- Localization files (`"LocalizationFiles" { "resource/<namespace>__english.txt" "1" }`) may define `<NAMESPACE>__*` keys. To change a stock string, declare `"LocalizationOverrides" { "WPN_R99" "1" }`. A mod can never change `SDK_*`, `BRIDGE_*`, `EULA*` or the dialog buttons (`YES`, `NO`, `OK`, `CANCEL`).
- Playlist patches (`playlists_r5_patch.txt`) may add playlists and gamemodes tagged `for_mod` with your mod id. Other sections are dropped.
- A package may contain only game content: scripts, text/config files, images, rpak/starpak, audio banks, maps and fonts. Executables and DLLs are refused at install, even when renamed.
