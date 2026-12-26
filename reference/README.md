# Script API reference

What a Season 30 mod script can call. This file and `script-api/` are generated from the game scripts and the SDK.

Start with the Flowstate mod API below: it is made for mods and has notes and examples. Everything else in `script-api/family/` is the game itself: useful, but it can change with an update.

`cli/api.json` holds the same data for tools. It is plain JSON, one entry per function.

## Flowstate mod API

| Function | Runs in | What it does |
|---|---|---|
| [`Flowstate_AddCallback_OnChatMessage`](script-api/family/flowstate.md#Flowstate_AddCallback_OnChatMessage) | SERVER | Adds a server chat filter callback. |
| [`Flowstate_AddCallback_OnChatMessageReceived`](script-api/family/flowstate.md#Flowstate_AddCallback_OnChatMessageReceived) | CLIENT | Adds a CLIENT chat receive callback for SayText, ChatBuilder and Hud chat lines. |
| [`Flowstate_AddCallback_OnClientCommand`](script-api/family/flowstate.md#Flowstate_AddCallback_OnClientCommand) | SERVER | Adds a server observer for client console commands. |
| [`Flowstate_AddCallback_OnModSettingChanged`](script-api/family/flowstate.md#Flowstate_AddCallback_OnModSettingChanged) | CLIENT, UI | Watches one mod-owned ConVar on the CLIENT or UI and calls the callback with its new string value when it changes, including from the console. |
| [`Flowstate_AddChatCommand`](script-api/family/flowstate.md#Flowstate_AddChatCommand) | SERVER | Registers a !name chat command on the server. |
| [`Flowstate_AddConCommand`](script-api/family/flowstate.md#Flowstate_AddConCommand) | SERVER, CLIENT, UI | Registers a real console command in the current VM. |
| [`Flowstate_AddCustomScoreEventMessage`](script-api/family/flowstate.md#Flowstate_AddCustomScoreEventMessage) | CLIENT | CLIENT: queues a Lockdown-style score splash message for eventText. |
| [`Flowstate_Afk_Init`](script-api/family/flowstate.md#Flowstate_Afk_Init) | SERVER | SERVER: reads the anti-AFK playlist vars (warn, grace, interval, kick enable, thread enable) into file state and logs once. |
| [`Flowstate_AutoChangeLevelRounds`](script-api/family/flowstate.md#Flowstate_AutoChangeLevelRounds) | SERVER, CLIENT, UI | Returns the flowstateRoundsBeforeChangeLevel playlist value, default 2. |
| [`Flowstate_CancelPoll`](script-api/family/flowstate.md#Flowstate_CancelPoll) | SERVER | Cancels the player's live poll when pollId matches it. |
| [`Flowstate_ChatBroadcast`](script-api/family/flowstate.md#Flowstate_ChatBroadcast) | SERVER | Sends one message to every connected player's chat. |
| [`Flowstate_ChatPrint`](script-api/family/flowstate.md#Flowstate_ChatPrint) | SERVER | Sends one message to a player's chat. |
| [`Flowstate_ChatSendAs`](script-api/family/flowstate.md#Flowstate_ChatSendAs) | SERVER | Sends a chat line as if another entity said it, through the normal recipient rules (team, dead, comms bans). |
| [`Flowstate_ChatWrite`](script-api/family/flowstate.md#Flowstate_ChatWrite) | CLIENT | Writes a local chat line on the CLIENT. |
| [`Flowstate_CheckForLv4MagazinesAndRefillAmmo`](script-api/family/flowstate.md#Flowstate_CheckForLv4MagazinesAndRefillAmmo) | SERVER | Stub in workarounds.gnut on S30: logs a warning and does nothing. |
| [`Flowstate_CheckForMapTriggersRemoval`](script-api/family/flowstate.md#Flowstate_CheckForMapTriggersRemoval) | SERVER | SERVER once at load: removes trigger_hurt and trigger_out_of_bounds entities from custom maps (or all matching triggers when removeAll is true). |
| [`Flowstate_ClearStatusMessage`](script-api/family/flowstate.md#Flowstate_ClearStatusMessage) | SERVER | Removes one named status item from a player's HUD, or all of them when id is empty. |
| [`Flowstate_ClientPrint`](script-api/family/flowstate.md#Flowstate_ClientPrint) | SERVER | Prints one line to a player's client console. |
| [`Flowstate_CreatePoll`](script-api/family/flowstate.md#Flowstate_CreatePoll) | SERVER | Starts a one-at-a-time poll on a player's HUD with 2 to 6 options (64 bytes each), question 128 and duration 0.5 to 60. |
| [`Flowstate_DecodeJSON`](script-api/family/flowstate.md#Flowstate_DecodeJSON) | SERVER, CLIENT, UI | Parses JSON text into a table. |
| [`Flowstate_DecodeJSONValue`](script-api/family/flowstate.md#Flowstate_DecodeJSONValue) | SERVER, CLIENT, UI | Parses any JSON value into a script value, or null on bad text. |
| [`Flowstate_DoorsEnabled`](script-api/family/flowstate.md#Flowstate_DoorsEnabled) | SERVER, CLIENT, UI | Returns the flowstateDoorsEnabled playlist bool, default false. |
| [`Flowstate_EnableAutoChangeLevel`](script-api/family/flowstate.md#Flowstate_EnableAutoChangeLevel) | SERVER, CLIENT, UI | Returns the flowstateAutoChangeLevelEnable playlist bool, default false. |
| [`Flowstate_EncodeJSON`](script-api/family/flowstate.md#Flowstate_EncodeJSON) | SERVER, CLIENT, UI | Encodes null, bool, int, float, string, array, table and vector as JSON text. |
| [`Flowstate_FetchToken`](script-api/family/flowstate.md#Flowstate_FetchToken) | SERVER, CLIENT | Looks up a registered localization ref by token id and returns it, or empty for id 0 or an unknown id. |
| [`Flowstate_FetchTokenID`](script-api/family/flowstate.md#Flowstate_FetchTokenID) | SERVER | SERVER: returns the token id for a registered ref |
| [`Flowstate_FileIsFolder`](script-api/family/flowstate.md#Flowstate_FileIsFolder) | SERVER, CLIENT, UI | True when the path in the mod file area is an existing folder. |
| [`Flowstate_FileSize`](script-api/family/flowstate.md#Flowstate_FileSize) | SERVER, CLIENT, UI | Size in bytes of a file in the mod file area, or -1 when missing or invalid. |
| [`Flowstate_FileSpaceRemaining`](script-api/family/flowstate.md#Flowstate_FileSpaceRemaining) | SERVER, CLIENT, UI | Bytes left of this mod's file quota, or -1 when the mod id is invalid. |
| [`Flowstate_GetDissolveTime`](script-api/family/flowstate.md#Flowstate_GetDissolveTime) | SERVER, CLIENT, UI | Returns the dissolve_drops_time playlist float, default 7. |
| [`Flowstate_GetMod`](script-api/family/flowstate.md#Flowstate_GetMod) | SERVER, CLIENT, UI | Finds one installed mod by id, case-insensitive, or returns null when it is not installed. |
| [`Flowstate_GetMods`](script-api/family/flowstate.md#Flowstate_GetMods) | SERVER, CLIENT, UI | Returns every installed mod as FlowstateModInfo records, cached per VM until the installed-mod epoch changes. |
| [`Flowstate_GetUserInfo`](script-api/family/flowstate.md#Flowstate_GetUserInfo) | SERVER | Reads a replicated client ConVar value as text for a player. |
| [`Flowstate_GetUserInfoBool`](script-api/family/flowstate.md#Flowstate_GetUserInfoBool) | SERVER | Reads a client ConVar as a bool (0/1/true/false) |
| [`Flowstate_GetUserInfoFloat`](script-api/family/flowstate.md#Flowstate_GetUserInfoFloat) | SERVER | Reads a client ConVar as a finite float |
| [`Flowstate_GetUserInfoInt`](script-api/family/flowstate.md#Flowstate_GetUserInfoInt) | SERVER | Reads a client ConVar as an int |
| [`Flowstate_InitAFKThreadForPlayer`](script-api/family/flowstate.md#Flowstate_InitAFKThreadForPlayer) | SERVER | SERVER: attaches the anti-AFK callbacks and movement baseline for a valid non-admin player when AFK kick and the AFK thread are enabled. |
| [`Flowstate_IsDedicated`](script-api/family/flowstate.md#Flowstate_IsDedicated) | SERVER | True when the SERVER VM is running in the dedicated server rather than a listen host. |
| [`Flowstate_IsGame1v1Type`](script-api/family/flowstate.md#Flowstate_IsGame1v1Type) | SERVER, CLIENT, UI | True when the current playlist or active game mode is fs_1v1. |
| [`Flowstate_IsLGDuels`](script-api/family/flowstate.md#Flowstate_IsLGDuels) | SERVER, CLIENT, UI | True when the current playlist name is fs_lgduels_1v1. |
| [`Flowstate_IsModEnabled`](script-api/family/flowstate.md#Flowstate_IsModEnabled) | SERVER, CLIENT, UI | True when the named mod is installed and enabled in this product's current session mask. |
| [`Flowstate_IsMovementGym`](script-api/family/flowstate.md#Flowstate_IsMovementGym) | SERVER, CLIENT | True when the current playlist name is fs_movementgym. |
| [`Flowstate_LgDuels1v1_Init`](script-api/family/flowstate.md#Flowstate_LgDuels1v1_Init) | SERVER | SERVER init for the fs_lgduels_1v1 playlist: sets the spawn playlist and weapon settings. |
| [`Flowstate_LoadJSONFile`](script-api/family/flowstate.md#Flowstate_LoadJSONFile) | SERVER, CLIENT, UI | Reads a JSON file from the mod file area and decodes it as a table. |
| [`Flowstate_ModSettings_AddButton`](script-api/family/flowstate.md#Flowstate_ModSettings_AddButton) | UI | UI ModInit: adds a button row with a callback. |
| [`Flowstate_ModSettings_AddCategory`](script-api/family/flowstate.md#Flowstate_ModSettings_AddCategory) | UI | UI ModInit: adds a category heading row before the settings that follow for that mod. |
| [`Flowstate_ModSettings_AddColor`](script-api/family/flowstate.md#Flowstate_ModSettings_AddColor) | UI | UI ModInit: shows a mod-owned ConVar as three 0-255 sliders and a preview. |
| [`Flowstate_ModSettings_AddEnum`](script-api/family/flowstate.md#Flowstate_ModSettings_AddEnum) | UI | UI ModInit: shows a mod-owned ConVar as an enum row with 1 to 32 options of 48 bytes. |
| [`Flowstate_ModSettings_AddSlider`](script-api/family/flowstate.md#Flowstate_ModSettings_AddSlider) | UI | UI ModInit: shows a mod-owned ConVar as a slider with finite minValue < maxValue and step > 0. |
| [`Flowstate_ModSettings_AddText`](script-api/family/flowstate.md#Flowstate_ModSettings_AddText) | UI | UI ModInit: shows a mod-owned ConVar as a text entry row. |
| [`Flowstate_ModSettings_AddTitle`](script-api/family/flowstate.md#Flowstate_ModSettings_AddTitle) | UI | UI ModInit: sets the display title for a mod's settings page. |
| [`Flowstate_ModSettings_AddToggle`](script-api/family/flowstate.md#Flowstate_ModSettings_AddToggle) | UI | UI ModInit: shows a mod-owned ConVar as a toggle row. |
| [`Flowstate_ModSettings_GetModTitle`](script-api/family/flowstate.md#Flowstate_ModSettings_GetModTitle) | UI | Returns the title registered with Flowstate_ModSettings_AddTitle, else the mod's name, else the id. |
| [`Flowstate_ModSettings_HasAny`](script-api/family/flowstate.md#Flowstate_ModSettings_HasAny) | UI | True when any enabled mod has a declared setting record or the UI script registered a row. |
| [`Flowstate_ModSettings_RowsForMod`](script-api/family/flowstate.md#Flowstate_ModSettings_RowsForMod) | UI | UI: returns the merged declared and script-registered rows for one mod, in display order. |
| [`Flowstate_ModSettings_RunButton`](script-api/family/flowstate.md#Flowstate_ModSettings_RunButton) | UI | Runs the callback registered for a button row key. |
| [`Flowstate_MovementGym_ClassicMovement`](script-api/family/flowstate.md#Flowstate_MovementGym_ClassicMovement) | SERVER, CLIENT | Returns the flowstate_MovementGym_ClassicMovement playlist bool, default false. |
| [`Flowstate_MovementGym_ClassicMovement_AutoBHOP`](script-api/family/flowstate.md#Flowstate_MovementGym_ClassicMovement_AutoBHOP) | SERVER, CLIENT | Returns the flowstate_MovementGym_ClassicMovement_AutoBHOP playlist bool, default false. |
| [`Flowstate_MovementGym_ClassicMovement_Type`](script-api/family/flowstate.md#Flowstate_MovementGym_ClassicMovement_Type) | SERVER, CLIENT | Returns the flowstate_MovementGym_ClassicMovement_Type playlist int, default 0. |
| [`Flowstate_SaveJSONFile`](script-api/family/flowstate.md#Flowstate_SaveJSONFile) | SERVER, CLIENT, UI | Encodes a value and writes it to the mod file area (same path rules and quota as ModFile_Write). |
| [`Flowstate_SendAnnouncement`](script-api/family/flowstate.md#Flowstate_SendAnnouncement) | SERVER | Shows a stock announcement on one player's screen. |
| [`Flowstate_SendInfoMessage`](script-api/family/flowstate.md#Flowstate_SendInfoMessage) | SERVER | Shows a short info line on one player's HUD. |
| [`Flowstate_SendLargeMessage`](script-api/family/flowstate.md#Flowstate_SendLargeMessage) | SERVER | Shows a large title and body message on one player's HUD. |
| [`Flowstate_SetStatusMessage`](script-api/family/flowstate.md#Flowstate_SetStatusMessage) | SERVER | Creates or edits one named status item on a player's HUD. |
| [`Flowstate_ShowRespawnTimeUI`](script-api/family/flowstate.md#Flowstate_ShowRespawnTimeUI) | CLIENT | CLIENT remote callback for the 1v1 respawn timer (registered with a -1 to 1200 int range) |
| [`ModJson_AppendArray`](script-api/family/modjson.md#ModJson_AppendArray) | SERVER, CLIENT, UI | Appends an empty array to the array at a path (creating it as an array when absent) |
| [`ModJson_AppendBool`](script-api/family/modjson.md#ModJson_AppendBool) | SERVER, CLIENT, UI | Appends a bool to the array at a path (creating it as an array when absent) |
| [`ModJson_AppendFloat`](script-api/family/modjson.md#ModJson_AppendFloat) | SERVER, CLIENT, UI | Appends a float to the array at a path (creating it as an array when absent) |
| [`ModJson_AppendInt`](script-api/family/modjson.md#ModJson_AppendInt) | SERVER, CLIENT, UI | Appends an int to the array at a path (creating it as an array when absent) |
| [`ModJson_AppendObject`](script-api/family/modjson.md#ModJson_AppendObject) | SERVER, CLIENT, UI | Appends an empty object to the array at a path (creating it as an array when absent) |
| [`ModJson_AppendString`](script-api/family/modjson.md#ModJson_AppendString) | SERVER, CLIENT, UI | Appends a string to the array at a path (creating it as an array when absent) |
| [`ModJson_Free`](script-api/family/modjson.md#ModJson_Free) | SERVER, CLIENT, UI | Releases one JSON document handle for a mod. |
| [`ModJson_GetBool`](script-api/family/modjson.md#ModJson_GetBool) | SERVER, CLIENT, UI | Reads a bool at a path, or defaultValue when the path is missing or holds another type. |
| [`ModJson_GetFloat`](script-api/family/modjson.md#ModJson_GetFloat) | SERVER, CLIENT, UI | Reads a float at a path, or defaultValue when the path is missing or holds another type. |
| [`ModJson_GetInt`](script-api/family/modjson.md#ModJson_GetInt) | SERVER, CLIENT, UI | Reads an int at a path, or defaultValue when the path is missing or holds another type. |
| [`ModJson_GetString`](script-api/family/modjson.md#ModJson_GetString) | SERVER, CLIENT, UI | Reads a string at a path, or defaultValue when the path is missing or holds another type. |
| [`ModJson_Keys`](script-api/family/modjson.md#ModJson_Keys) | SERVER, CLIENT, UI | Returns the keys of the object at a path as an array of strings, empty for a missing path or non-object. |
| [`ModJson_New`](script-api/family/modjson.md#ModJson_New) | SERVER, CLIENT, UI | Creates an empty JSON object handle for one mod |
| [`ModJson_Parse`](script-api/family/modjson.md#ModJson_Parse) | SERVER, CLIENT, UI | Parses JSON text into a handle for one mod, 0 on failure. |
| [`ModJson_Remove`](script-api/family/modjson.md#ModJson_Remove) | SERVER, CLIENT, UI | Removes the object key or array item at a path |
| [`ModJson_SetArray`](script-api/family/modjson.md#ModJson_SetArray) | SERVER, CLIENT, UI | Makes the value at a path an empty array, creating intermediates |
| [`ModJson_SetBool`](script-api/family/modjson.md#ModJson_SetBool) | SERVER, CLIENT, UI | Writes a bool at a path, creating intermediate objects |
| [`ModJson_SetFloat`](script-api/family/modjson.md#ModJson_SetFloat) | SERVER, CLIENT, UI | Writes a float at a path, creating intermediate objects |
| [`ModJson_SetInt`](script-api/family/modjson.md#ModJson_SetInt) | SERVER, CLIENT, UI | Writes an int at a path, creating intermediate objects |
| [`ModJson_SetObject`](script-api/family/modjson.md#ModJson_SetObject) | SERVER, CLIENT, UI | Makes the value at a path an empty object, creating intermediates |
| [`ModJson_SetString`](script-api/family/modjson.md#ModJson_SetString) | SERVER, CLIENT, UI | Writes a string at a path, creating intermediate objects |
| [`ModJson_Size`](script-api/family/modjson.md#ModJson_Size) | SERVER, CLIENT, UI | Number of entries at a path (object keys or array items), 0 for a missing path or scalar. |
| [`ModJson_Stringify`](script-api/family/modjson.md#ModJson_Stringify) | SERVER, CLIENT, UI | Serialises a handle back to JSON text |
| [`ModJson_Type`](script-api/family/modjson.md#ModJson_Type) | SERVER, CLIENT, UI | Returns the type of the value at a /-separated path: object, array, string, int, float, bool or null |
| [`ModFile_Delete`](script-api/family/modfile.md#ModFile_Delete) | SERVER, CLIENT, UI | Deletes one file under the mod file area |
| [`ModFile_Exists`](script-api/family/modfile.md#ModFile_Exists) | SERVER, CLIENT, UI | True when the file exists under the mod file area. |
| [`ModFile_List`](script-api/family/modfile.md#ModFile_List) | SERVER, CLIENT, UI | Lists file and folder names directly under a folder path in the mod file area |
| [`ModFile_Read`](script-api/family/modfile.md#ModFile_Read) | SERVER, CLIENT, UI | Reads a file under platform/mod_data/<namespace>/ as text |
| [`ModFile_Write`](script-api/family/modfile.md#ModFile_Write) | SERVER, CLIENT, UI | Writes text to a file under platform/mod_data/<namespace>/. |
| [`ModHttp_Body`](script-api/family/modhttp.md#ModHttp_Body) | SERVER, CLIENT, UI | Returns the response body for a finished request |
| [`ModHttp_Free`](script-api/family/modhttp.md#ModHttp_Free) | SERVER, CLIENT, UI | Releases a request result |
| [`ModHttp_Get`](script-api/family/modhttp.md#ModHttp_Get) | SERVER, CLIENT, UI | Threaded GET helper: calls callback( status, body ) with 0 and empty on failure or timeout, and returns the request id or 0 on refused arguments. |
| [`ModHttp_Post`](script-api/family/modhttp.md#ModHttp_Post) | SERVER, CLIENT, UI | Threaded POST helper with the same timeout and failure rules as ModHttp_Get |
| [`ModHttp_Request`](script-api/family/modhttp.md#ModHttp_Request) | SERVER, CLIENT, UI | Starts an outbound HTTPS request to a host listed in mod.vdf HttpHosts. |
| [`ModHttp_Status`](script-api/family/modhttp.md#ModHttp_Status) | SERVER, CLIENT, UI | Returns -1 while the request is pending, 0 on transport failure, else the HTTP status code. |

## All families

| Family | Entries |
|---|---|
| [abilities](script-api/family/abilities.md) | 49 |
| [agent](script-api/family/agent.md) | 31 |
| [agentlink](script-api/family/agentlink.md) | 2 |
| [ai](script-api/family/ai.md) | 313 |
| [aimt](script-api/family/aimt.md) | 11 |
| [alliance_compat](script-api/family/alliance_compat.md) | 2 |
| [autoplayer](script-api/family/autoplayer.md) | 114 |
| [bot](script-api/family/bot.md) | 74 |
| [breachableglass](script-api/family/breachableglass.md) | 4 |
| [breachglass](script-api/family/breachglass.md) | 1 |
| [cafemods](script-api/family/cafemods.md) | 60 |
| [calclocaltoworldangles](script-api/family/calclocaltoworldangles.md) | 1 |
| [calclocaltoworldorigin](script-api/family/calclocaltoworldorigin.md) | 1 |
| [calcworldtolocalangles](script-api/family/calcworldtolocalangles.md) | 1 |
| [calcworldtolocalorigin](script-api/family/calcworldtolocalorigin.md) | 1 |
| [class](script-api/family/class.md) | 19 |
| [class_methods](script-api/family/class_methods.md) | 393 |
| [client](script-api/family/client.md) | 1141 |
| [cmdrec](script-api/family/cmdrec.md) | 6 |
| [conversation](script-api/family/conversation.md) | 192 |
| [core](script-api/family/core.md) | 10481 |
| [cups](script-api/family/cups.md) | 214 |
| [custom_maps](script-api/family/custom_maps.md) | 33 |
| [demo](script-api/family/demo.md) | 64 |
| [dev](script-api/family/dev.md) | 17 |
| [encounters](script-api/family/encounters.md) | 5 |
| [endorsements](script-api/family/endorsements.md) | 205 |
| [eula](script-api/family/eula.md) | 3 |
| [flowstate](script-api/family/flowstate.md) | 213 |
| [freelance](script-api/family/freelance.md) | 171 |
| [gamemodes](script-api/family/gamemodes.md) | 2618 |
| [gamerules](script-api/family/gamerules.md) | 2 |
| [gettriggersbyclassesinrealms](script-api/family/gettriggersbyclassesinrealms.md) | 1 |
| [headglitch](script-api/family/headglitch.md) | 12 |
| [highlightcontext](script-api/family/highlightcontext.md) | 15 |
| [inventory](script-api/family/inventory.md) | 2 |
| [launcherhandoff](script-api/family/launcherhandoff.md) | 3 |
| [lobby](script-api/family/lobby.md) | 75 |
| [lobbymodes](script-api/family/lobbymodes.md) | 5 |
| [localhost](script-api/family/localhost.md) | 7 |
| [locallobby](script-api/family/locallobby.md) | 6 |
| [localplay](script-api/family/localplay.md) | 1 |
| [localstore](script-api/family/localstore.md) | 2 |
| [mantleboost](script-api/family/mantleboost.md) | 7 |
| [map_presentation](script-api/family/map_presentation.md) | 2 |
| [mapedit](script-api/family/mapedit.md) | 7 |
| [mapeditor](script-api/family/mapeditor.md) | 111 |
| [match_modifiers](script-api/family/match_modifiers.md) | 96 |
| [melee](script-api/family/melee.md) | 122 |
| [modevent](script-api/family/modevent.md) | 1 |
| [modfile](script-api/family/modfile.md) | 5 |
| [modhttp](script-api/family/modhttp.md) | 6 |
| [modjson](script-api/family/modjson.md) | 24 |
| [modmanager](script-api/family/modmanager.md) | 24 |
| [modsync](script-api/family/modsync.md) | 1 |
| [modsystem](script-api/family/modsystem.md) | 2 |
| [movement_compat](script-api/family/movement_compat.md) | 4 |
| [mp](script-api/family/mp.md) | 2459 |
| [natives_core](script-api/family/natives_core.md) | 8 |
| [navmesh](script-api/family/navmesh.md) | 9 |
| [news](script-api/family/news.md) | 4 |
| [npc](script-api/family/npc.md) | 24 |
| [objectives](script-api/family/objectives.md) | 56 |
| [objectplacementspecial](script-api/family/objectplacementspecial.md) | 1 |
| [odl](script-api/family/odl.md) | 10 |
| [pakfile](script-api/family/pakfile.md) | 1 |
| [pilot](script-api/family/pilot.md) | 571 |
| [player](script-api/family/player.md) | 1 |
| [playermelee](script-api/family/playermelee.md) | 1 |
| [portal](script-api/family/portal.md) | 1 |
| [portal_class](script-api/family/portal_class.md) | 1 |
| [precache](script-api/family/precache.md) | 5 |
| [recoil_practice](script-api/family/recoil_practice.md) | 21 |
| [registernetworkedvariablechangecallback](script-api/family/registernetworkedvariablechangecallback.md) | 5 |
| [remap](script-api/family/remap.md) | 53 |
| [remote](script-api/family/remote.md) | 5 |
| [resource_system](script-api/family/resource_system.md) | 6 |
| [respawning](script-api/family/respawning.md) | 63 |
| [rtk](script-api/family/rtk.md) | 1505 |
| [rui](script-api/family/rui.md) | 1 |
| [rui_stretch](script-api/family/rui_stretch.md) | 1 |
| [script](script-api/family/script.md) | 1 |
| [scriptnetdata](script-api/family/scriptnetdata.md) | 7 |
| [sdkpaks](script-api/family/sdkpaks.md) | 1 |
| [sdkregisternetvarcallback](script-api/family/sdkregisternetvarcallback.md) | 5 |
| [sentry_turrets](script-api/family/sentry_turrets.md) | 3 |
| [server](script-api/family/server.md) | 65 |
| [server_list](script-api/family/server_list.md) | 22 |
| [skits](script-api/family/skits.md) | 130 |
| [sourcepush](script-api/family/sourcepush.md) | 2 |
| [startflow](script-api/family/startflow.md) | 1 |
| [statuseffect](script-api/family/statuseffect.md) | 1 |
| [stock_natives](script-api/family/stock_natives.md) | 1355 |
| [superbar](script-api/family/superbar.md) | 7 |
| [translocation](script-api/family/translocation.md) | 1 |
| [ui](script-api/family/ui.md) | 2349 |
| [unitframes](script-api/family/unitframes.md) | 29 |
| [update_check](script-api/family/update_check.md) | 3 |
| [vehicle](script-api/family/vehicle.md) | 19 |
| [vehiclesim](script-api/family/vehiclesim.md) | 15 |
| [vscript](script-api/family/vscript.md) | 32 |
| [vscript_server](script-api/family/vscript_server.md) | 11 |
| [vscript_shared](script-api/family/vscript_shared.md) | 12 |
| [weapon](script-api/family/weapon.md) | 2 |
| [weapons](script-api/family/weapons.md) | 3262 |
| [worldsystems](script-api/family/worldsystems.md) | 366 |
| [zipline](script-api/family/zipline.md) | 1 |
