# R5Flowstate Modding Guide

The long guide: everything a mod can do, and every rule it has to follow. The mods in `examples/` are worked examples:

| Mod | Shows |
|---|---|
| `ServerWelcome` | server-only mod, own convars, autoload cfg, `ModInit` entry point |
| `VampireRounds` | script wraps on server and client (changing game behaviour without replacing files) |
| `FlowstateSample` | the Flowstate script API: join poll, chat command and settings on the MODS tab |
| `HopupSample` | a mod weapon with its own hop-up slot and a new hop-up, added with `DatatableAppends` |
| `plugin-sdk/samples/chatfilter` | an engine plugin: convar, console command, script native, chat hook, storage |

The `r5f` CLI, the plugin SDK and the engine mod SDK all live in this repository. Build a package with `python -I cli/build.py <ModFolder> --team <ThunderstoreTeam>`. That command runs the same checks the game and launcher run, so a package that builds here installs and loads there.

---

## 1. Package layout

```
manifest.json                   Thunderstore metadata (name, version_number, description <= 250, website_url, dependencies)
icon.png                        256x256 PNG
README.md
mod.vdf                         what the game reads (section 2)
scripts/vscripts/scripts.rson   which of your scripts load in which VM
scripts/vscripts/<namespace>/server/   VM SERVER scripts
scripts/vscripts/<namespace>/client/   VM CLIENT scripts
scripts/vscripts/<namespace>/ui/       VM UI scripts
cfg/autoload/<namespace>__*.cfg
resource/<namespace>__english.txt
datatable/<namespace>__*.csv
datatable_append/<stock table>.csv   rows added to a stock table (section 6)
settings/<namespace>/...json
weapon_patches/<namespace>__*.vdf   stock weapon field patches (section 7)
scripts/weapons/<namespace>__*.txt  mod weapon files (section 3)
media/<namespace>__*.bik         Bink videos
paks/Win64/<namespace>__*.rpak  (+ paks/Win64/preload.rson)
playlists_r5_patch.txt
plugins/<namespace>__<name>/     engine plugin: plugin.json + src/ (section 9); community packages may add plugin.wasm
engine/<namespace>__<name>/      engine mod: engine.json + src/ + DLLs (section 9)
```

Installed mods live in `mods/<Team>-<Name>/`, directly under `mods/`. `mods/mods.vdf` lists them and says whether each one is enabled.

`r5f mod new` and `r5f map new` scaffold a Season 30 mod by default. The scaffold's `mod.vdf` declares `"GameBuilds" { "s30" "1" }`, and its `manifest.json` carries `[S30]` in the description. Pass `--builds s21,s30` (or `--builds s21`) to change that. When a mod has no `mod.vdf` yet, `r5f mod dev` writes the same S30 default, and `--builds` overrides it there too.

## 2. mod.vdf

```
"mod"
{
	"author"		"R5Flowstate"
	"name"			"Vampire Rounds"
	"id"			"R5Flowstate.VampireRounds"
	"description"	"Damage you deal heals you."
	"version"		"1.0.0"
	"realm"			"both"

	"GameBuilds"			{ "s30" "1" }
	"ConVars"				{ ... }   section 5
	"ScriptWraps"			{ ... }   section 4
	"HttpHosts"				{ "api.example.com" "1" }   section 8
	"Dependencies"			{ "Team.OtherMod" "1" }
	"LoadAfter"				{ "Team.OtherMod" "1" }
	"LocalizationFiles"		{ "resource/<namespace>__english.txt" "1" }
	"LocalizationOverrides"	{ "WPN_R99" "1" }
	"DatatableOverrides"	{ "survival_loot" "1" }
	"DatatableAppends"		{ "survival_weapon_mods" "1" }
	"Overrides"				{ ... }   section 7
	"Maps"					{ "mp_<namespace>__arena" "1" }
	"PakLoadOnPlaylists"	{ "fs_1v1" "1" }
}
```

| Key | Meaning |
|---|---|
| `author` | Free text. This is the name players see. Anyone can make and publish mods. |
| `id` | Must be `<Thunderstore team>.<package name>`, 4-32 characters. The launcher refuses any other id, so nobody can publish under yours. |
| `version` | Must match `version_number` in `manifest.json`. |
| `realm` | `server`, `client` or `both`. A server-only mod is never asked of players. Settings overrides require `both`. |
| `GameBuilds` | Seasons the mod runs on: `{ "s21" "1" "s30" "1" }`. Leave it out for Season 21 only. The launcher lists a mod only on the seasons it declares. `r5f mod check` warns when it is missing and errors on an unknown build. |
| `Dependencies` | Hard dependencies. The mod does not load without them, and they load first. |
| `LoadAfter` | Soft ordering only. |
| `HttpHosts` | Hostnames the script HTTP natives may call, at most 8. Host rules are the same as for plugins (section 8). |
| `PakLoadOnPlaylists` | Load the mod's paks only on these playlists. Leave it out to load them always. |

**Publishing tags.** The launcher lists a package on S30 only when its manifest description carries `[S30]`. A mod whose `GameBuilds` includes `s30` needs `[S30]` in `manifest.json` `description`. A mod that declares both `s21` and `s30` needs both tags: `[S21][S30]`. `r5f mod new` writes them. `r5f mod check` warns when they are missing, and `r5f mod publish` errors and names the fix. All new mods scaffold as S30 only.

### The namespace

Your namespace is the id in lowercase with dots turned into underscores: `R5Flowstate.VampireRounds` -> `r5flowstate_vampirerounds`. Everything you ship, define or name carries it. The separator is `__`, which no game file uses. That is also why an id that would produce `__` is refused.

## 3. Scripts

`scripts/vscripts/scripts.rson` uses the same format as the game's own list, with one block per VM:

```
When: "SERVER"
Scripts:
[
	r5flowstate_vampirerounds/sv_vampirerounds.nut
]

When: "CLIENT"
Scripts:
[
	r5flowstate_vampirerounds/cl_vampirerounds.nut
]
```

The VMs are `SERVER`, `CLIENT` and `UI`. Mod scripts compile after the game's own scripts.

**Entry points.** These are optional. They are named after the id, with dots turned into underscores, and they run once the VM is up:

| VM | Function |
|---|---|
| SERVER | `CodeCallback_<id>_ModInit` |
| CLIENT | `ClientCodeCallback_<id>_ModInit` |
| UI | `UICodeCallback_<id>_ModInit` |

Declare the entry point as `global function`. A mod that has scripts but no entry point logs a harmless "entry point ... was not found" line.

**Adding behaviour** needs no special support. From your entry point, call the game's own callbacks: `AddCallback_OnPlayerRespawned`, `AddCallback_OnClientConnected`, `AddDamageCallback`, and the rest. For JSON, per-mod files and HTTP directly from Squirrel, see section 8.

**Changing the game's own behaviour** is what script wraps are for (section 4). A mod never replaces a game script file.

**Weapons.** A mod weapon is a complete weapon file at `scripts/weapons/<ns>__<name>.txt`. Every attachment it can take, stock or your own, is an entry in its `Mods` block. A weapon may have at most 31 mods. Register it from the entry point of every VM:

```
#if SERVER || CLIENT
PrecacheWeapon( "<ns>__<name>" )
#endif
ModWeapon_Register( "<ns>__<name>", "Display Name", "mp_weapon_r97" )
```

The third argument is the stock gun whose loot entry the weapon copies. That covers attachment slots, loot tags, pickup sounds and tier. The weapon file still decides model, ammo and stats.

A gun whose slots differ from that stock gun (a hop-up slot the stock gun lacks) also appends its own `survival_loot` row (section 6), which then wins.

`ModWeapon_Register` registers the damage source, including kill feed name and icon, death recap, assists, hit indicators and LiveAPI. Do not call `RegisterModWeaponDamageSource` yourself.

Players get the gun with `mod_weapon <ns>__<name>` when the server runs `sv_cheats 1` or the playlist sets `mod_weapons_enabled`.

The obituary shows the weapon's `shortprintname` and `hud_icon`. Mod ids are assigned past the game's own in sorted class order, so client and server agree as long as both load the same mods. `DamageSource_GetIdForWeaponClass( cls )` returns the id for filtering in your own `AddCallback_OnPlayerKilled` / damage callbacks.

Stock weapon files cannot be replaced, but you can change their numeric fields with weapon patches (section 7).

**Melee heirlooms** register with the heirloom registry instead, which also registers their damage sources. Register them in all three VMs:

```
ModHeirloom_Register( "<ns>__<key>", "<ns>__<key>_melee", "Display Name" )
ModHeirloom_SetHost( "<ns>__<key>", "wraith_kunai" )   // the retail heirloom it is a skin of
ModHeirloom_RegisterStyles( ... )                       // optional skin families
ModHeirloom_RegisterStyleColor( ... )                   // optional free color on the last style
```

The server compares every gameplay value of both weapons against the retail heirloom named in `SetHost` and refuses the heirloom on any difference. Playlist var `mod_heirlooms_allow_nonparity 1` allows it.

Every mode gives melee through `ModHeirloom_GiveMelee`, so a picked heirloom works in 1v1, Zone Wars, FFA, arenas, instagib and the aim trainer. The server owns the look: call `ModHeirloom_ApplyLook( weapon )` from the weapon's `OnWeaponActivate` (SERVER), and do not send your own style commands.

**Showing content in Lab > Collection.** Heirlooms (`ModHeirloom_Register`) and mod weapons (`ModWeapon_Register`) appear in the in-match Lab > Collection tab on their own. Anything else a player can wear or spawn is added from your **UI** ModInit with one `CafeContentItem` per entry. The tab builds its categories, source filter, search and pages from them, so there is no menu code to write.

```
#if UI
void function UICodeCallback_<Team>_<Name>_ModInit()
{
	CafeContentItem it
	it.kind = CAFE_CONTENT_VEHICLE          // heirloom, weapon, character, vehicle; anything else lists under Other
	it.id = "<namespace>__warthog"         // the namespace names your mod in the Source list
	it.name = "Warthog"
	it.desc = "Four-wheel scout with a mounted chaingun."
	it.command = "halo_vehicle_spawn warthog"   // run on the action button; "{v}" becomes the picked option
	it.removeCommand = "halo_vehicle_clear"     // optional second button
	it.gate = CAFE_CONTENT_GATE_CHEATS          // greys the action out without sv_cheats 1
	it.model = "mdl/<namespace>/warthog.rmdl"   // live preview; "weapon:<class>" uses a weapon's world model
	it.mins = < -120, -60, 0 >                  // preview fit box; each kind has a default
	it.maxs = < 120, 60, 90 >
	CafeContent_Add( it )
}
#endif
```

Options (colors, variants) are `optionLabels` / `optionValues`, with an optional `optionModels` or `optionSkins` per option for the preview. Set `equippedConVar` to a client ConVar that holds the worn value, and the tab marks it as worn.

The command is still a normal client command: your server handler must check everything it is given, exactly as it would for a console user.

Commands cannot contain `;`, and option values are reduced to letters, digits, `_`, `-`, `.` and spaces.

## 4. Script wraps

A wrap puts your function in front of one of the game's script functions. Every caller, including native code, reaches your function first. The game file on disk is never touched. While the game compiles its scripts, it renames its own definition and routes the name through your function.

```
"ScriptWraps"
{
	"CodeCallback_DamagePlayerOrNPC"
	{
		"Function"	"R5Flowstate_VampireRounds__DamagePlayerOrNPC"
		"VM"		"SERVER"
	}
	"Obituary_Print_PlayerDeath"
	{
		"Function"	"R5Flowstate_VampireRounds__PrintPlayerDeath"
		"VM"		"CLIENT"
	}
}
```

Your function gets the game's function first (`orig`), then the original arguments. Call `orig` to run the game's code. You decide whether that happens before, after, or not at all.

```
global function R5Flowstate_VampireRounds__DamagePlayerOrNPC

void function R5Flowstate_VampireRounds__DamagePlayerOrNPC( void functionref( entity, var ) orig, entity ent, var damageInfo )
{
	int shieldBefore = ent.GetShieldHealth()
	orig( ent, damageInfo )
	// ... your code after the game's
}
```

**Typing `orig`.** Use the target's return type and parameter types as a `functionref`. Write `= 0` for every parameter that has a default value in the game:

```
// game: void function Obituary_Print_PlayerDeath( string a, asset b, string c, asset d, string e,
//           ObitRankBadgeInfo f, vector g = <255,255,255>, vector h = ..., vector i = ..., bool j = false, int k = 0 )
void functionref( string, asset, string, asset, string, ObitRankBadgeInfo, vector = 0, vector = 0, vector = 0, bool = 0, int = 0 ) orig
```

Your own function takes all the parameters, without defaults. The game always passes every argument.

**Replace.** Add `"Replace" "1"` to take over a function entirely. A replacing function has exactly the target's signature, with no `orig`. Only one mod may replace a given function. If two enabled mods replace the same one, neither replace is applied. Other mods' wraps still run in front of a replace.

**Several mods, one function.** Wraps chain in load order. The first-loaded mod sits next to the game's function, and each wrap's `orig` is the next one in.

**Rules.** The mod is refused at load if any of these fail:
- `Function` is named `<namespace>__*`, and one of your own `.nut`/`.gnut` files defines it (`global function`).
- The target is a plain identifier without `__`. You cannot wrap another mod's functions.
- The target is not part of the mod system or SDK script API (`ModSystem*`, `SDK*`, `Bridge*`, `Agent*`, `Launcher*`, `ScriptConVar*`, `Eula*`, `ModJson*`, `ModFile*`, `ModHttp*`).
- `VM` is any of `SERVER`, `CLIENT`, `UI`, space-separated. The default is `SERVER`.
- One wrap per target per VM. At most 64 wraps.

A target with variadic (`...`) or untyped parameters cannot be wrapped. The game logs an error and leaves it alone.

**Logs.** Boot shows `[MOD-WRAP] <VM>: N wrapped function(s) armed`, then one line per wrapped definition: `'<target>' in '<file>' -> <mods> > base`. If no compiled script defines a target, you get a warning that the wraps never run.

**Traps.**
- Learn what the game's function did from the state it changed, not from its inputs. `CodeCallback_DamagePlayerOrNPC` moves the shield share out of the damage before it returns, so measure the victim's shield before and after `orig`.
- A wrap runs on every call. Keep hot paths such as damage, think and per-frame cheap, and log once, not per call.

## 5. ConVars

```
"ConVars"
{
	"r5f_vampire_lifesteal"
	{
		"flags"		"RELEASE"
		"helpText"	"Share of the damage a player deals that heals them."
		"Values"	{ "default" "0.25" "min" "0" "max" "1" }
	}
}
```

- Only `ARCHIVE`, `ARCHIVE_PLAYERPROFILE`, `RELEASE`, `CHEAT`, `HIDDEN`, `DEVELOPMENTONLY` and `CLIENTDLL` survive. The server or the network can never drive a mod convar.
- If the game or another mod already owns a name, the name is skipped.
- Script cannot read or write credential and trust convars at all. These include passwords, RCON and auth tokens.
- `cfg/autoload/<namespace>__*.cfg` runs at load. It may set only your own convars or archived settings.

## 6. Strings, datatables, settings

- **Strings.** `"LocalizationFiles" { "resource/<namespace>__english.txt" "1" }` may define `<NAMESPACE>__*` keys. To change a stock string, declare `"LocalizationOverrides" { "WPN_R99" "1" }`. `SDK_*`, `BRIDGE_*`, `EULA*`, `YES`, `NO`, `OK` and `CANCEL` can never be changed.
- **New datatables** go in `datatable/<namespace>__*.csv`. Read one with `GetDataTable( $"datatable/<namespace>__rows.rpak" )`. The format matches the game's `platform/datatable` CSVs: a named type row, then the data.
- **Replacing a stock datatable:** declare `"DatatableOverrides" { "survival_loot" "1" }` and ship `datatable/survival_loot.csv`. If two enabled mods replace the same table, neither applies. The launcher shows players what a mod replaces. A table the game also ships in `platform/datatable` cannot be replaced. Append to it instead.
- **Adding rows to a stock datatable:** declare `"DatatableAppends" { "survival_weapon_mods" "1" }` and ship `datatable_append/survival_weapon_mods.csv`. The mod must be realm `both`.
  - The header lists only the columns you fill, matched to the stock table by name. There is no type row. Types come from the stock table, and a column you leave out takes its default (`""`, 0, false).
  - Each row's key must be `<namespace>__<name>` in lowercase and must not exist yet. The key is the table's first text column: `ref`, `mod` or `attachmentName`. Stock rows cannot be changed. Refused rows are logged with the reason.
  - Any number of mods may append to the same table. The game and the dedicated server apply them in mod id order, so both build the same table.
  - A table cannot be both replaced and appended by one mod.
- **New attachments and hop-ups** (see `HopupSample`) take three appended tables:
  - `survival_weapon_mods`: `mod, type, name, shortName, description, hopupPopupDesc, image, emptyImage, attachmentPoint`.
  - `weapon_attachment_matrix`: `attachmentName, attachmentPoint`. Mod guns need no column: an attachment fits a mod gun when the gun's weapon file defines it and the gun has that slot.
  - `survival_loot`: an `attachment` row so the attachment exists as loot, plus a `main_weapon` row for any gun that needs slots its stock gun lacks.

  An attachment only fits guns whose weapon file defines it, so new attachments go on your own guns. Stock weapon files cannot be replaced. You can change their numeric fields with weapon patches (section 7).
- **New settings assets** go in `settings/<namespace>/...json`. To replace a stock settings asset, declare it under `Overrides` settings (section 7). The source is a JSON file, and the mod must be realm `both`.
- A player's own `platform/` files always win over a mod's.

### Weapons and legends as item flavors (S30)

A gun or legend declared as an item flavor is a real entry in the game's item registry. The armory, loadouts, skins, character lists and stats see it like a stock one, and it gets its own persistent loadout slots.

```
"ItemFlavors"
{
	"settings/itemflav/loot/main_weapon/<namespace>__<name>.rpak"	"weapons"
}
```

- The value is the registry root: `weapons` or `characters`. Paths are lowercase, under `settings/itemflav/`, and the file name starts with `<namespace>__`. At most 16 per mod, and the mod must be realm `both`.
- The flavor's `uniqueId` is not yours to pick. It is derived from the path. A flavor whose id does not match is skipped with a `[MOD-FLAVOR]` line.
- There is no authoring tool for flavor assets yet. You build `paks/Win64/<namespace>__flavors.rpak` and `paks/Win64_server/<namespace>__flavors.rpak` with RePak yourself, and list that pak in both `preload.rson` files.
- The server adds each flavor's persistent entries itself, copied from a stock flavor of the same root. Space is shared by every installed mod: roughly 69 guns or 11 legends in total. Past that, a flavor still registers, but its loadout choices are not kept. The server log says so (`[PDEF-MOD]`).
- These entries live on the server you play on. They are never reported to Flowstate stats or leaderboards.

## 7. Overrides and weapon patches

There are two ways for a mod to change stock content without replacing a game file: a declared `Overrides` block in `mod.vdf`, and `weapon_patches/` files. `r5f mod check` validates both, and the game parses both.

**Overrides**

```
"Overrides"
{
	"models"
	{
		"mdl/<stock>.rmdl"	"mdl/<namespace>/<name>.rmdl"
	}
	"sounds"
	{
		"<stock event name>"	"<namespace>__<name>"
	}
	"settings"
	{
		"settings/<stock>.rpak"	"settings/<namespace>/<name>.json"
	}
}
```

- Sections are exactly `models`, `sounds` and `settings`. An unknown section is logged once and ignored, and `r5f mod check` fails it.
- Keys are lowercase `[a-z0-9_./-]`, 1 to 128 characters, with no `..` and no leading `/`.
- Values are at most 256 characters, path-safe, and must be owned by the mod. They contain `<namespace>/` or start `<namespace>__`. At most 64 entries per section and 128 in total. A duplicate entry in one mod is refused.
- **Settings overrides** require mod.vdf `realm "both"`. The source file is `<mod>/settings/<namespace>/<name>.json` in the settings-disk JSON format. The value may name that `.json` file or the matching `settings/<namespace>/<name>.rpak`, and the `.json` source must exist.
- The S30 client and the dedicated server serve the built asset for the stock settings guid, and `platform/settings` still wins over a mod. If the donor asset is not resident yet the lookup retries. A build failure leaves the stock asset with one warning.
- **Sound overrides** run on the S30 client and cover sounds from the server, from scripts and from prediction. The mod event must be in the mod's own audio bank. Until that bank is loaded, the stock sound plays. Stopping the stock sound stops the replacement.
- **Model overrides** run on the S30 client. Both sides are `mdl/<path>.rmdl`, and the mod ships the model in an `.rpak`. The replacement needs the stock model's rigs, pose parameters and bodypart names, and at least as many skins. Otherwise it is refused. Models the game streams in on demand (most legend and weapon skins) keep the stock model for now, and the dump says so.
- Each entry in the dump is `active`, `stock in use: <why>`, `conflict` or `refused: <why>`. On the dedicated server, models and sounds always read `refused: not supported on this build`. Only the client draws and plays them.
- When a player joins a server that does not run the mod, its overrides are off for that session.
- If two enabled mods declare the same section and key, neither applies. The resolver logs once `[MOD-OVERRIDE] conflict <section> <key> <modA> <modB>` and returns false.
- Run `modsystem_dump_overrides` on the S30 client or the dedicated server console to print every parsed override with its state, and every parsed weapon patch. `modsystem_list` lists the loaded mods.

**Weapon patches**

```
weapon_patches/<namespace>__<name>.vdf

"Weapons"
{
	"mp_weapon_r97"
	{
		"damage_near_value"	"set:12"
		"fire_rate"			"mul:1.1"
		"reload_time"		"add:-0.2"
	}
}
```

- Patch files sit directly in `weapon_patches/`, are named `<namespace>__<name>.vdf`, and there are at most 16 of them.
- The top block is `Weapons`. Each weapon class is a stock `mp_weapon_<name>` class (at most 63 characters) or another mod's `<namespace>__<name>` weapon id.
- Fields must be real top-level numeric keys of that stock weapon file. `cli/gen_weapon_fields.py` generates the list from the platform weapon files into `cli/weapon_fields.json` (`--weapons-dir <s30-platform>/scripts/weapons`). An unknown weapon or field fails `r5f mod check` and names the closest key. The stock damage field is `damage_near_value`, not `damage`. This applies to stock weapons only. A field on another mod's weapon produces a warning, not a stock-list check.
- Values are `set:<n>`, `add:<n>` or `mul:<n>`. A bare number means `set`. `<n>` is an integer or decimal, with an optional leading `-`, at most 12 characters.
- At most 32 weapons per mod and 64 fields per weapon. An invalid file refuses the mod.
- Apply order is mod load order, files sorted by path, fields in file order. Only direct `WeaponData` children are patched. The current value must be numeric, and the first numeric match is patched (a weapon file may hold a key twice).
- On the dedicated server the engine's own weapon parse applies the patches before its weapon data is read. The mod weapon file reader applies the same patches, and the S30 client applies them too.
- A missing or non-numeric field is skipped and logs once `[MOD-WEAPON] <id>: <weapon> has no numeric field <field>`. The engine weapon parse logs once per weapon and field: `[MOD-WEAPON] engine <weapon>: <field> = <value> (mod <id>)`.

## 8. JSON, files and HTTP from Squirrel

Season 30 adds script natives for JSON, per-mod files and HTTP, so a mod does not need a C plugin to read a JSON API. All natives take the mod id first, and it must be an enabled mod. Mods in one VM can see each other. These natives scope data and hosts per mod, and they are not an isolation boundary.

**JSON (`ModJson_*`).** This API is handle based, so no VM table layout is needed. `ModJson_Parse( id, text )` returns an int handle (0 on failure). `ModJson_New`, `ModJson_Free`, `ModJson_Type`, `ModJson_Size`, `ModJson_Keys`, `ModJson_GetInt`, `ModJson_GetFloat`, `ModJson_GetBool`, `ModJson_GetString`, the matching `ModJson_Set*`, `ModJson_Append*`, `ModJson_Remove` and `ModJson_Stringify` take the mod id, the handle and a `/`-separated path of keys and array indexes. A wrong type returns the default.

Limits are 1 MiB of text, depth 32, and 64 handles per mod. Handles are freed when the VM ends. Parsing is iterative.

**Files (`ModFile_*`).** `ModFile_Read`, `ModFile_Write`, `ModFile_Delete`, `ModFile_Exists` and `ModFile_List` work under `platform/mod_data/<namespace>/`. Paths are validated and cannot escape it. Strings containing NUL are refused. Limits are 4 MiB per file, 256 files and 32 MiB per mod. There is also a byte budget of a 4 MiB burst that refills at 1 MiB/s (`CAFE_FULL` when empty).

**HTTP (`ModHttp_*`).** Declare the allowed hosts in `mod.vdf`:

```
"HttpHosts"
{
	"api.example.com"	"1"
}
```

At most 8 hosts, and an invalid host rule refuses the mod. Host rules are the same as plugin `hosts`. Each host is lowercase `[a-z0-9.-]{1,64}` with no scheme, port, path or dot boundary. `localhost`, `*.localhost`, `*.local` and IP literals are not allowed.

`ModHttp_Request( id, method, url, body, headers )` takes headers as one `Name: value` per line and returns a request id. `ModHttp_Status( id, req )` is `-1` pending, `0` failed, otherwise the HTTP status. `ModHttp_Body( id, req )` reads the response and `ModHttp_Free( id, req )` frees the request.

Requests share the plugin HTTP worker, refuse private targets after name resolution, and keep the plugin limits: 8 in flight and 30 per minute per mod. Results are dropped when the VM ends.

`sh_mod_api.gnut` loads in all three VMs and adds `ModHttp_Get` and `ModHttp_Post`, which thread, wait and call back `void functionref( int status, string body )` with a timeout. A bad argument returns a failure value and never raises a server script error.

Short example:

```
// SERVER
const string MY_MOD = "YourTeam.Lifesteal"
const string MY_HOST = "api.example.com"

int doc = ModJson_Parse( MY_MOD, "{\"score\":7}" )
if ( doc != 0 )
{
	int score = ModJson_GetInt( MY_MOD, doc, "score", 0 )
	ModFile_Write( MY_MOD, "score.json", ModJson_Stringify( MY_MOD, doc ) )
	ModJson_Free( MY_MOD, doc )
}

int req = ModHttp_Request( MY_MOD, "GET", "https://api.example.com/score", "", "" )
```

## 9. Engine plugins (C/C++)

Some changes need code that runs next to the engine. Examples include rewriting player input, filtering chat, refusing a connection, a fast native called from your scripts, and data your client and server copies exchange. A mod ships that code as a **plugin**: C or C++ written against the SDK's `cafe_plugin.h`. The full API is in `plugin-sdk/GUIDE.md`.

| Lane | What ships | How it loads |
|---|---|---|
| Community | `plugin.json` + `src/` + `plugin.wasm`, built by the author | Sandboxed wasm in a community mod. The launcher installs it after the user turns on "Allow community mods (unverified)" and confirms the capability card. The loader checks the id, version, SHA-256 of `plugin.wasm`, caps and hosts against `platform/plugins/community.json`, and prints `src=community`. The tier must be wasm. |
| Verified | `plugin.json` + `src/` only | Curators build it with two builds that match byte for byte, review it and sign it. Players get the signed build from the launcher's Plugins page. A server that runs a realm `both` plugin makes the launcher install it on join. |

Source layout in the mod:

```
plugins/<namespace>__<name>/plugin.json
plugins/<namespace>__<name>/src/*.c *.cpp *.h *.hpp *.inc   (plus .md / .txt)
plugins/<namespace>__<name>/plugin.wasm                    (community packages only)
```

- The folder name is the plugin id: `[a-z0-9_]{3,32}`, **at most 32 characters**, starting `<namespace>__`. The `plugin.json` `id` must match it. Every convar, command and native you register is prefixed with it (`plugin_<id>_<Native>`).
- Dependencies go inside `src/` as source. No prebuilt libraries, no build scripts. Add a license that lets the Flowstate team compile and redistribute the binary.
- `build.py` refuses `plugins/<id>/plugin.wasm` unless you pass `--community`. Verified submissions ship source only. With `--community` the wasm must be at most 8 MiB and start with the wasm magic bytes. Native plugins are never installed from the Community lane.
- Nothing on a player's PC compiles or loads plugin source. Community plugins run as sandboxed wasm with an instruction budget, a frame-time budget and bounds-checked memory. A bad plugin is stopped and switched off for the session.

**plugin.json**

```
{
	"id": "yourteam_lifesteal__core",
	"version": "1.0.0",
	"tier": "wasm",
	"realm": "both",
	"api": 2,
	"caps": ["log", "files", "timers"]
}
```

- Exactly these keys, plus optional `hosts`, and nothing else: `id`, `version`, `tier`, `realm`, `api`, `caps`, `hosts`.
- `caps` is up to 12 unique names from: `log`, `convars`, `script`, `events`, `usercmd`, `entities`, `net`, `storage`, `files`, `timers`, `http`.
- `api` 2 is required when `caps` includes `files`, `timers` or `http`, or when `hosts` is present. `api` 1 plugins keep working unchanged.
- `hosts` is 0 to 8 lowercase hostnames matching `[a-z0-9.-]{1,64}`. A hostname has no scheme, port, path, leading or trailing dot, or `..`. It also cannot be `localhost`, `*.localhost`, `*.local` or an IP literal. It must be non-empty when `http` is in caps, and absent or empty when it is not.
- A signed statement has no hosts field, so Verified plugins cannot ask for `http`. A clear message says so. `files` and `timers` are allowed with `api` 2.

**Caps and limits**

- `files`: a private file tree under `platform/plugin_data/<id>/files/`. Paths are 1 to 128 characters of `/`-separated `[A-Za-z0-9_.-]+` segments, with no `.` or `..` segment.
- `files` calls: `file_read`, `file_write`, `file_delete`, `file_list` and `file_size`. At most 4 MiB per file, 256 files and 32 MiB per plugin.
- Writes draw from a byte budget of a 4 MiB burst that refills at 1 MiB/s and fail with `CAFE_FULL` when empty. Deleting a file removes parent directories that became empty, up to `files/`.
- `timers`: 16 timers per plugin, with ids 1 to 16. `timer_set(ms, repeat)` takes ms 10 to 3600000 and repeat 0 or 1. `timer_cancel(id)` disarms one.
- `on_timer(id)` fires on the main thread from the frame pump. One-shot timers disarm before the call, and repeating timers re-arm after it. Timers do not fire while the plugin is disabled, and shutdown cancels all of them.
- `http`: outbound HTTPS only, to the hosts named in `plugin.json`. `http_request(method, url, urlLen, body, bodyLen)` takes method 0 (GET) or 1 (POST).
- The URL is `https://host[:port]/path`, 8 to 1024 characters. After the first `/` following the host, `?` and percent escapes (`%XX`) are allowed. `#`, `@`, `\` and control characters are refused. The host must exactly match one `hosts` entry.
- Before connecting, loopback, private, link-local, CGNAT, multicast, unspecified and IPv4-mapped IPv6 targets are refused after name resolution. POST body at most 64 KiB. At most 8 requests in flight and 30 per minute. 10 s timeout, redirects disabled, response at most 1 MiB.
- `on_http(id, status, bodyLen)` fires on the main thread with status 0 for a transport failure. `http_read(buf, cap)` works only inside `on_http`.
- `http_header(name, nameLen, value, valueLen)` stages a header for the plugin's next `http_request`. That call clears the staged headers whether it succeeds or not. At most 8 headers, with name `[A-Za-z0-9-]{1,64}` and value 1 to 1024 printable ASCII characters. `host`, `content-length`, `transfer-encoding`, `connection`, `cookie` and `proxy-*` are refused.
- `script`: lets the plugin call Squirrel functions and push values with `script_push_int/float/bool/string/vector/ent` and `script_call(vm, name, nameLen)`.
- Only functions named `PluginCallback_<id>_*` may be called. Calls take at most 8 arguments, are void, and are fire and forget.
- Calls queue (64 per plugin) and run at a safe point on the main thread, never inside another VM call. A missing function logs one warning. On the server, a script error in the callback is contained. The queue is dropped at level shutdown.
- A vector or entity argument that a VM path cannot support returns an error, not garbage.
- `events` (server): `on_player_spawned(slot)`, `on_player_killed(victimSlot, attackerSlot)` and `on_damage(victimEnt, attackerEnt, damage)`.
- Damage is in milli-units as int32 and counts shield damage: the shield lost plus the damage left for health. Events are observe only. Bots have slots too, and `-1` means no player.
- The other caps work as before: `log`, `convars`, `usercmd`, `entities`, `net` and `storage`.
- Server `ent_set_health(e, hp)` works on living entities, from 1 to the entity's max health. Check the return code.

**Scaffold, build and test locally**

```
r5f plugin new core --mod Lifesteal --realm both --caps log,files,timers
r5f plugin build Lifesteal\plugins\yourteam_lifesteal__core --tier wasm --out build/wasm
```

- `r5f plugin new <name> --mod <mod folder> --realm server|client|both [--caps a,b] [--hosts h1,h2]` derives the mod's namespace from its `mod.vdf`, prefixes the id as `<namespace>__<name>`, and writes `<mod folder>\plugins\<namespace>__<name>\`. An explicit id must already start with `<namespace>__`.
- Without `--mod`, pass `[--dir DIR]` and a full id. Plugin ids are 3 to 32 characters of `a-z`, `0-9` and `_`. The error names the 32 character limit. The default cap is `log`. It sets `api` 2 when caps include files, timers or http, or when hosts is given.
- `r5f plugin build <folder> --tier wasm|native [--out DIR] [--sdk DIR] [--toolchain DIR]` runs `tools/build_plugin.py`. It writes `plugin.json`, `plugin.wasm` or `plugin.dll`, and `build.json` with the source and artifact SHA-256, and runs the matching checker. It uses the copy in this kit. Pass `--toolchain` or set `CAFE_WASI_SDK` to the wasi-sdk folder. A clear message names the unset variable.
- `r5f.cmd` runs the CLI with `R5F_PYTHON` if set, else `py -3`, else `python`.
- To test locally, build with `--out <devdir>\<id>` and start the game or dedicated server with `-plugin_dev <devdir>` on the launcher's Dev profile. Client and native plugins also need `-devsdk`. `plugin_list` prints what loaded, and `[plugin:<id>]` lines are the plugin's own log. Players' launchers drop `-plugin_dev`.
- A community package that ships `plugin.wasm` is built with `python -I cli/build.py <folder> --team <Team> --community`. `r5f mod check` without `--community` still refuses the binary.
- Disabling a community plugin in the launcher writes `enabled.json`. The loader loads a community plugin only when its `id@version` is enabled. A missing or malformed `enabled.json` loads no community plugin and logs one line saying why.

### Engine mods (native DLLs)

When a plugin cannot do the job (hooks, patches, new engine behaviour), a mod can carry a native x64 DLL in
`engine/<namespace>__<name>/`. The folder holds `engine.json`, `src/` and the DLLs `engine.json` lists. There is no sandbox. The DLL runs with the player's permissions, so nothing loads it silently:

- Engine mods are off until the player turns on "Allow engine mods" and approves that exact file by its SHA-256. A changed file has to be approved again.
- One-click installs are only for engine mods we reviewed, built from source and signed. Anything else is a manual install from a file with a second warning.
- Joining a server never installs, approves or enables one. A required engine mod the player has not approved counts as a missing mod.
- A server decides who may join with `sv_engine_mods`: `0` refuses players who run any, `1` (default) allows only the ones the server also runs, `2` allows all. A session with an engine mod reports no stats.
- `r5f engine new <name> --mod <mod folder>`, `r5f engine build <folder>` and `r5f engine check <folder>` make one. The API and samples are in `tools/engine_mod/README.md`. Package it with `build.py --engine`.

Engine mods have been tested on the dedicated server. Test yours in the game before you publish it.

## 10. Dev loop and reload (-moddev)

`-moddev` is a development-only flag. Players' launchers do not set it.

- **`moddev_reload`** (only with `-moddev`, server console or RCON, never a connected client):
  - On the dedicated server it runs outside VM execution on the next host frame. It rescans mod scripts, script lists, wraps, weapon files and patches, then restarts the current map through the changelevel path, which recreates the server VM. It refuses while no map is running.
  - On the S30 client, with `-moddev`, the script splice is rebuilt and cached mod sources are dropped each time a CLIENT VM starts, so a map restart picks up edits. Weapon files and patches are read again when the client loads its weapons. A changed `ScriptWraps` block in `mod.vdf` needs a client restart.
  - Adding or removing a mod, and changed paks, convars, plugins, `HttpHosts` or settings overrides, still need a full restart. The reload detects it and says so.
- **Script errors:** with `-moddev`, server VM compile errors log `[MODDEV] compile error path=<file> line=<n> mod=<id>` and runtime errors log `[MODDEV] runtime error ...`. Without `-moddev` the lines are off.
- **Plugin reload:** plugin code and paks are not hot-reloaded. Restart after changing a plugin.

## 11. Maps, paks, playlists

- **Maps** are named `mp_<namespace>__<name>` (at most 63 characters) and declared in `"Maps"`. A declared map may ship its own files: `maps/<map>.bsp`, `vpk/client_<map>.bsp.pak000_dir.vpk`, `paks/Win64/<map>.rpak`, and so on.
- **Paks:** `paks/Win64/<namespace>__*.rpak`, listed in `paks/Win64/preload.rson`. Use `PakLoadOnPlaylists` to limit them to some modes. A pak of yours cannot replace a base game file, and must be uncompressed for the UI check below.
- **UI images** (`uiia` assets in your paks) share one fixed space with the base game and every other mod. An image packed the plain way holds its full size there for as long as the pak is loaded, on screen or not. When the space runs low, the whole game's UI goes blurry. Build your pak, then run:

  ```
  r5f ui check <mod folder>
  r5f ui stream <mod folder>
  ```

  `stream` moves the full-size images into `<pak>.starpak` beside the pak, without quality loss, and the game loads them while they are drawn. Ship both files. Run it again after each rebuild, and delete the old `.starpak` first. It needs Pillow (`python -m pip install pillow`).

  `build.py` refuses a mod whose preloaded paks hold more than 256 tiles (one tile is 32x32 pixels), and a pak whose own `.starpak` is missing.
- **Custom UI layouts (RUI)** do not load from a mod. A RUI pak needs its own code DLL, and the game accepts only its own. Use `.res` / `.menu` files, UI scripts and the RUIs the game already has, with your images.
- **Playlists:** `playlists_r5_patch.txt` may add playlists and gamemodes tagged `for_mod` with your mod id. Other sections are dropped. A playlist can declare `r5f_setting_<var>` host settings, which the launcher's Server Settings screen then offers.
- **Launcher:** every playlist your mod adds that runs one of your declared maps shows up in the launcher's CUSTOM group, one card each. The card title is `r5f_mode_title` (else `name`), written the way it should read. The blurb is `r5f_mode_blurb`, and `map_name` names the map. A playlist with one map plays that map.

## 12. Servers and players

- `sv_modPolicy`: `0` off, `1` (default) players must have the required mods, `2` required mods plus an allowlist.
- Required mods come from `sv_requiredMods` (comma-separated ids) or `mods/required_mods.vdf`. The allowlist comes from `sv_allowedMods` or `mods/allowed_mods.vdf`. A player who fails the check is disconnected with a message saying why.
- When a player joins a listed server that needs mods they lack, the launcher lists exact `Team-Name-Version` pins and installs them before relaunching into the server.
- A `realm "server"` mod never appears in that list.
- Community plugins honour `enabled.json`. A missing or malformed `enabled.json` loads no community plugin and logs one line saying why, not even a plugin the player previously enabled. Keep the file valid when editing it by hand.

## 13. What a package may contain

- Scripts, text and config, images, rpak/starpak, audio banks, maps and fonts (the extension list is in `build.py`).
- C/C++ source only under `plugins/<namespace>__<name>/src/` (section 9). With `--community` a package may also ship `plugins/<id>/plugin.wasm` (at most 8 MiB, wasm magic). Verified submissions ship source only.
- Executables and DLLs are refused at install, even when renamed. The only exception is an engine mod's `engine/` folder (section 9), through the launcher's engine mod install. Native plugins are never installed from the Community lane.
- No links, at most 8 folders deep, at most 5000 files, at most 2 GB unpacked.
- Every file must be owned. A fixed file from section 1 counts, as does a name starting `<namespace>__` or a folder named exactly `<namespace>` (only where the game has no folder of that name). A declared map's files count too. So do a declared datatable override (`datatable/<table>.csv`) or append (`datatable_append/<table>.csv`), or a weapon patch file.
- Anything else refuses the whole mod, so a mod can never stand in for one of the game's own files.

## 14. Not supported yet

- Model overrides for models the game streams in on demand (most legend and weapon skins).
- Wrapping functions with variadic or untyped parameters.
- Replacing a stock script file. Use a script wrap instead.
- Native-tier plugins on player PCs or in community mods: that tier stays first-party or operator-pinned (`-plugins_unsigned` with `plugins_trust.cfg`). For your own native code, use an engine mod (section 9).
- Custom RUI layouts from a mod pak (section 11).
- The http cap in a Verified plugin, because signed statements have no hosts field. `files` and `timers` work with api 2.
- HUD or drawing calls from plugins. Server `ent_set_health` depends on build support.
- A hosted dedicated server fetching the curated plugin list itself. Use the operator lane for now.

Statements here describe what the code is built to do. Nothing in this document claims that a feature was tested in a live game session.
