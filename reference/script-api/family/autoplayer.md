# S30 script API reference

## Family: autoplayer (114 entries)

<a id="AUTO_PLAYER_LOOT_TYPE_AMMO"></a>
### AUTO_PLAYER_LOOT_TYPE_AMMO

```
const int AUTO_PLAYER_LOOT_TYPE_AMMO = 1
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_ARMOR"></a>
### AUTO_PLAYER_LOOT_TYPE_ARMOR

```
const int AUTO_PLAYER_LOOT_TYPE_ARMOR = 2
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_ATTACHMENT"></a>
### AUTO_PLAYER_LOOT_TYPE_ATTACHMENT

```
const int AUTO_PLAYER_LOOT_TYPE_ATTACHMENT = 5
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_BACKPACK"></a>
### AUTO_PLAYER_LOOT_TYPE_BACKPACK

```
const int AUTO_PLAYER_LOOT_TYPE_BACKPACK = 7
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_GADGET"></a>
### AUTO_PLAYER_LOOT_TYPE_GADGET

```
const int AUTO_PLAYER_LOOT_TYPE_GADGET = 10
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_HEALTH"></a>
### AUTO_PLAYER_LOOT_TYPE_HEALTH

```
const int AUTO_PLAYER_LOOT_TYPE_HEALTH = 6
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_HELMET"></a>
### AUTO_PLAYER_LOOT_TYPE_HELMET

```
const int AUTO_PLAYER_LOOT_TYPE_HELMET = 3
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_INCAPSHIELD"></a>
### AUTO_PLAYER_LOOT_TYPE_INCAPSHIELD

```
const int AUTO_PLAYER_LOOT_TYPE_INCAPSHIELD = 9
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_ORDNANCE"></a>
### AUTO_PLAYER_LOOT_TYPE_ORDNANCE

```
const int AUTO_PLAYER_LOOT_TYPE_ORDNANCE = 8
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_OTHER"></a>
### AUTO_PLAYER_LOOT_TYPE_OTHER

```
const int AUTO_PLAYER_LOOT_TYPE_OTHER = 11
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_VAULTKEYCARD"></a>
### AUTO_PLAYER_LOOT_TYPE_VAULTKEYCARD

```
const int AUTO_PLAYER_LOOT_TYPE_VAULTKEYCARD = 4
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AUTO_PLAYER_LOOT_TYPE_WEAPON"></a>
### AUTO_PLAYER_LOOT_TYPE_WEAPON

```
const int AUTO_PLAYER_LOOT_TYPE_WEAPON = 0
```
- kind script; VM SERVER; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="Autoplayer_AddPathExclusionZone"></a>
### Autoplayer_AddPathExclusionZone

```
void Autoplayer_AddPathExclusionZone( vector center, float radius )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Autoplayer paths route around this circle until it is removed (bombardments).

<a id="AutoPlayer_BrainInit"></a>
### AutoPlayer_BrainInit

```
void AutoPlayer_BrainInit(  )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sv_autoplayer_brain.gnut`

<a id="AutoPlayer_ClearInteractTarget"></a>
### AutoPlayer_ClearInteractTarget

```
void AutoPlayer_ClearInteractTarget( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Cancels this bot's interact objective.

<a id="AutoPlayer_CloseCraftingMenu"></a>
### AutoPlayer_CloseCraftingMenu

```
void AutoPlayer_CloseCraftingMenu( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_DevFill"></a>
### AutoPlayer_DevFill

```
void AutoPlayer_DevFill( int total, int squadSize = 0 )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sv_autoplayer_brain.gnut`
- squadSize 0 uses the playlist's squad size.

<a id="AutoPlayer_DoorPoint"></a>
### AutoPlayer_DoorPoint

```
vector AutoPlayer_DoorPoint( entity bot, entity hit )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sv_autoplayer_brain.gnut`
- Closed scripted doors: their center, so the bot walks through the middle. Open code doors: a point past the free edge, so the bot walks around it.

<a id="AutoPlayer_DoorState"></a>
### AutoPlayer_DoorState

```
int AutoPlayer_DoorState( entity bot, entity hit )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sv_autoplayer_brain.gnut`
- 0 not a door, 1 closed door in the way, 2 open door swung across the path.

<a id="AutoPlayer_DropBackpackItem"></a>
### AutoPlayer_DropBackpackItem

```
void AutoPlayer_DropBackpackItem( entity player, string item, int dropCount )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_DropEquipment"></a>
### AutoPlayer_DropEquipment

```
void AutoPlayer_DropEquipment( entity player, string slot )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_DropInventory"></a>
### AutoPlayer_DropInventory

```
void AutoPlayer_DropInventory( entity player, string item, int dropCount )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_DropUselessItems"></a>
### AutoPlayer_DropUselessItems

```
bool AutoPlayer_DropUselessItems( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_EntitiesDidLoad"></a>
### AutoPlayer_EntitiesDidLoad

```
void AutoPlayer_EntitiesDidLoad(  )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_EquipMobileRespawnBeacon"></a>
### AutoPlayer_EquipMobileRespawnBeacon

```
void AutoPlayer_EquipMobileRespawnBeacon( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_FillToTarget"></a>
### AutoPlayer_FillToTarget

```
void AutoPlayer_FillToTarget(  )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sv_autoplayer_brain.gnut`
- Target: playlist var ap_fill_players, else the server convar bot_fill_players. Only with a human in the match (an empty server would hand every slot to bots), and once per 15 s while the spawn thread is still adding bots.

<a id="AutoPlayer_ForceLegend"></a>
### AutoPlayer_ForceLegend

```
void AutoPlayer_ForceLegend( entity player, string legendReadableRef )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GameStatePostmatch"></a>
### AutoPlayer_GameStatePostmatch

```
void AutoPlayer_GameStatePostmatch(  )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetActivityId"></a>
### AutoPlayer_GetActivityId

```
int AutoPlayer_GetActivityId( entity bot )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sv_autoplayer_brain.gnut`
- Read-only, for debug displays (BotNames): the bot's current activity as an eAPAct value, -1 when the brain has no state for it. Creates no state.

<a id="AutoPlayer_GetAllBins"></a>
### AutoPlayer_GetAllBins

```
array<entity> AutoPlayer_GetAllBins( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Every loot bin in the cache, nearest first.

<a id="AutoPlayer_GetAllLoot"></a>
### AutoPlayer_GetAllLoot

```
array<entity> AutoPlayer_GetAllLoot( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Every ground item in the cache, nearest first.

<a id="AutoPlayer_GetAllLootData"></a>
### AutoPlayer_GetAllLootData

```
string AutoPlayer_GetAllLootData(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetAllLootDataIterative"></a>
### AutoPlayer_GetAllLootDataIterative

```
string AutoPlayer_GetAllLootDataIterative( int startIndex, int endIndex )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetAmmoPoolTypeByLootTableIndex"></a>
### AutoPlayer_GetAmmoPoolTypeByLootTableIndex

```
int AutoPlayer_GetAmmoPoolTypeByLootTableIndex( int ammoLootTableIndex )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_GetAutoPlayerCount"></a>
### AutoPlayer_GetAutoPlayerCount

```
int AutoPlayer_GetAutoPlayerCount(  )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Number of bots the server bot system drives.

<a id="AutoPlayer_GetBaselineSettings"></a>
### AutoPlayer_GetBaselineSettings

```
var AutoPlayer_GetBaselineSettings(  )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetBestLoot"></a>
### AutoPlayer_GetBestLoot

```
entity AutoPlayer_GetBestLoot( entity player )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`; differs between VMs

<a id="AutoPlayer_GetBestLoot"></a>
### AutoPlayer_GetBestLoot

```
entity AutoPlayer_GetBestLoot( entity player, UtilityLootingOptions lootingOptions )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_helper_function.gnut`; differs between VMs

<a id="AutoPlayer_GetCarePackagePlacementPosition"></a>
### AutoPlayer_GetCarePackagePlacementPosition

```
vector AutoPlayer_GetCarePackagePlacementPosition( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetChargePylonPingValue"></a>
### AutoPlayer_GetChargePylonPingValue

```
int AutoPlayer_GetChargePylonPingValue(  )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetCurrentAttachmentTier"></a>
### AutoPlayer_GetCurrentAttachmentTier

```
int AutoPlayer_GetCurrentAttachmentTier( int lootIndex, entity weapon )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetCurrentTarget"></a>
### AutoPlayer_GetCurrentTarget

```
entity AutoPlayer_GetCurrentTarget( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- The enemy this bot is engaging, or null.

<a id="AutoPlayer_GetEquipmentSlotEquippedTier"></a>
### AutoPlayer_GetEquipmentSlotEquippedTier

```
int AutoPlayer_GetEquipmentSlotEquippedTier( entity player, string slot )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetForbiddenCharacters"></a>
### AutoPlayer_GetForbiddenCharacters

```
array< ItemFlavor > AutoPlayer_GetForbiddenCharacters(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetInteractableCounts"></a>
### AutoPlayer_GetInteractableCounts

```
array<int> AutoPlayer_GetInteractableCounts( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Candidates cached per interact kind, in kind order.

<a id="AutoPlayer_GetInteractHoldTime"></a>
### AutoPlayer_GetInteractHoldTime

```
float AutoPlayer_GetInteractHoldTime( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- How long the running interact objective holds its input, 0 when it has none.

<a id="AutoPlayer_GetInteractKind"></a>
### AutoPlayer_GetInteractKind

```
int AutoPlayer_GetInteractKind( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Which kind the interact status refers to, -1 when none.

<a id="AutoPlayer_GetInteractStartRadius"></a>
### AutoPlayer_GetInteractStartRadius

```
float AutoPlayer_GetInteractStartRadius( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- How close this bot has to stand to press, 0 when it has no interact objective.

<a id="AutoPlayer_GetInteractStatus"></a>
### AutoPlayer_GetInteractStatus

```
int AutoPlayer_GetInteractStatus( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Interact step of this bot: -1 not an autoplayer, 0 idle, 1 going, 2 using, 3 done, 4 gave up.

<a id="AutoPlayer_GetInteractTarget"></a>
### AutoPlayer_GetInteractTarget

```
entity AutoPlayer_GetInteractTarget( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- The entity this bot's interact objective is about, or null.

<a id="AutoPlayer_GetLegend"></a>
### AutoPlayer_GetLegend

```
string AutoPlayer_GetLegend( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_GetLegendSkin"></a>
### AutoPlayer_GetLegendSkin

```
string AutoPlayer_GetLegendSkin( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_GetLootAimAtPosition"></a>
### AutoPlayer_GetLootAimAtPosition

```
vector AutoPlayer_GetLootAimAtPosition( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Where this bot looks to pick up its target loot.

<a id="AutoPlayer_GetLootbinDetails"></a>
### AutoPlayer_GetLootbinDetails

```
string AutoPlayer_GetLootbinDetails( entity ent )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_GetLootHandlerStatus"></a>
### AutoPlayer_GetLootHandlerStatus

```
int AutoPlayer_GetLootHandlerStatus( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Loot step of this bot: -1 not an autoplayer, 0 idle, 1 moving to loot, 2 looting.

<a id="AutoPlayer_GetLootNavigationPosition"></a>
### AutoPlayer_GetLootNavigationPosition

```
vector AutoPlayer_GetLootNavigationPosition( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Where this bot walks to reach its target loot.

<a id="AutoPlayer_GetLootRef"></a>
### AutoPlayer_GetLootRef

```
string AutoPlayer_GetLootRef( int lootTableIndex )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_GetLootTier"></a>
### AutoPlayer_GetLootTier

```
int AutoPlayer_GetLootTier( int lootTableIndex )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_GetMapDropLocations"></a>
### AutoPlayer_GetMapDropLocations

```
array< vector > AutoPlayer_GetMapDropLocations( string mapName )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetPlayerInventory"></a>
### AutoPlayer_GetPlayerInventory

```
string AutoPlayer_GetPlayerInventory( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_GetPlayerNetInt"></a>
### AutoPlayer_GetPlayerNetInt

```
int AutoPlayer_GetPlayerNetInt( entity player, string name )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetPlayingGameState"></a>
### AutoPlayer_GetPlayingGameState

```
int AutoPlayer_GetPlayingGameState(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetPrematchGameState"></a>
### AutoPlayer_GetPrematchGameState

```
int AutoPlayer_GetPrematchGameState(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetSuddenDeathGameState"></a>
### AutoPlayer_GetSuddenDeathGameState

```
int AutoPlayer_GetSuddenDeathGameState(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetUnixTimestampFromString"></a>
### AutoPlayer_GetUnixTimestampFromString

```
int AutoPlayer_GetUnixTimestampFromString( string dateTime )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetUnvisitedBins"></a>
### AutoPlayer_GetUnvisitedBins

```
array<entity> AutoPlayer_GetUnvisitedBins( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Loot bins near this bot it has not opened yet.

<a id="AutoPlayer_GetUnvisitedLoot"></a>
### AutoPlayer_GetUnvisitedLoot

```
array<entity> AutoPlayer_GetUnvisitedLoot( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Loot near this bot it has not checked yet.

<a id="AutoPlayer_GetUnvisitedPOI"></a>
### AutoPlayer_GetUnvisitedPOI

```
array<entity> AutoPlayer_GetUnvisitedPOI( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Points of interest near this bot, nearest first, capped at its queue size.

<a id="AutoPlayer_GetUpgradeStationPingValue"></a>
### AutoPlayer_GetUpgradeStationPingValue

```
int AutoPlayer_GetUpgradeStationPingValue(  )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GetWeaponCount"></a>
### AutoPlayer_GetWeaponCount

```
int AutoPlayer_GetWeaponCount( entity player )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_helper_function.gnut`

<a id="AutoPlayer_GetWinterExpressNextStationPosition"></a>
### AutoPlayer_GetWinterExpressNextStationPosition

```
vector AutoPlayer_GetWinterExpressNextStationPosition(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_GetWinterExpressRandomTrainPosition"></a>
### AutoPlayer_GetWinterExpressRandomTrainPosition

```
vector AutoPlayer_GetWinterExpressRandomTrainPosition(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_GetWinterExpressRoundState"></a>
### AutoPlayer_GetWinterExpressRoundState

```
int AutoPlayer_GetWinterExpressRoundState(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_GiftRespawnBannerToTeammates"></a>
### AutoPlayer_GiftRespawnBannerToTeammates

```
void AutoPlayer_GiftRespawnBannerToTeammates( entity player, entity deathbox )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_GivePrimaryObjective"></a>
### AutoPlayer_GivePrimaryObjective

```
bool AutoPlayer_GivePrimaryObjective( entity player, int action, vector pos )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Gives an autoplayer a scripted primary objective: action 0 walks to the point, any other value also presses that input action there.

<a id="AutoPlayer_HasMobileRespawnBeacon"></a>
### AutoPlayer_HasMobileRespawnBeacon

```
bool AutoPlayer_HasMobileRespawnBeacon( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_HasTargetLineOfSight"></a>
### AutoPlayer_HasTargetLineOfSight

```
bool AutoPlayer_HasTargetLineOfSight( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- True while this bot can see its current target.

<a id="AutoPlayer_HasVaultKey"></a>
### AutoPlayer_HasVaultKey

```
bool AutoPlayer_HasVaultKey( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`
- Duplicate of local func HasVaultKey in sh_loot_vault_panel.nut

<a id="AutoPlayer_Init"></a>
### AutoPlayer_Init

```
void AutoPlayer_Init(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_IsAimGoodEnough"></a>
### AutoPlayer_IsAimGoodEnough

```
bool AutoPlayer_IsAimGoodEnough( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- True while this bot sees its target and its aim is close enough to shoot.

<a id="AutoPlayer_IsAutoPlayer"></a>
### AutoPlayer_IsAutoPlayer

```
bool AutoPlayer_IsAutoPlayer( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- True when the player is a bot driven by the server bot system.

<a id="AutoPlayer_IsDoorClosed"></a>
### AutoPlayer_IsDoorClosed

```
bool AutoPlayer_IsDoorClosed( entity ent )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_IsLootUseful"></a>
### AutoPlayer_IsLootUseful

```
bool AutoPlayer_IsLootUseful( entity player, LootData lootData, array<string> neededAmmoTypes )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_helper_function.gnut`

<a id="AutoPlayer_IsPlayerShadowZombieChanged"></a>
### AutoPlayer_IsPlayerShadowZombieChanged

```
void AutoPlayer_IsPlayerShadowZombieChanged( entity player, bool zombie )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- An autoplayer turned into, or back from, a shadow zombie.

<a id="AutoPlayer_IsPointOutOfBounds"></a>
### AutoPlayer_IsPointOutOfBounds

```
bool AutoPlayer_IsPointOutOfBounds( vector position, entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_JumpmasterPutInPlane"></a>
### AutoPlayer_JumpmasterPutInPlane

```
void AutoPlayer_JumpmasterPutInPlane( entity jumpMaster )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- A squad's jumpmaster boarded the drop ship.

<a id="AutoPlayer_LootItemFromDeathbox"></a>
### AutoPlayer_LootItemFromDeathbox

```
void AutoPlayer_LootItemFromDeathbox( entity player, entity item, entity deathBox )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_PickBestWeapon"></a>
### AutoPlayer_PickBestWeapon

```
entity AutoPlayer_PickBestWeapon( entity player )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_PickedUpLoot"></a>
### AutoPlayer_PickedUpLoot

```
void AutoPlayer_PickedUpLoot( entity autoplayer )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_PingOnDown"></a>
### AutoPlayer_PingOnDown

```
void AutoPlayer_PingOnDown( entity player, int pingType, vector pingPosition, entity pingEntity )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_PINPlayerStuck"></a>
### AutoPlayer_PINPlayerStuck

```
void AutoPlayer_PINPlayerStuck( entity player, string spawnType )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`
- Hack: There is no stuck PIN, so piggyback on player_spawn with type:stuck for now

<a id="Autoplayer_RemovePathExclusionZone"></a>
### Autoplayer_RemovePathExclusionZone

```
void Autoplayer_RemovePathExclusionZone( vector center, float radius )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Removes a circle added with Autoplayer_AddPathExclusionZone.

<a id="AutoPlayer_RespawnDeathboxSpawned"></a>
### AutoPlayer_RespawnDeathboxSpawned

```
void AutoPlayer_RespawnDeathboxSpawned( entity player )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- A player's death box with a respawn banner spawned.

<a id="AutoPlayer_RespawnIfChoosing"></a>
### AutoPlayer_RespawnIfChoosing

```
void AutoPlayer_RespawnIfChoosing( entity player )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_ScriptedPrimaryObjectiveCallback"></a>
### AutoPlayer_ScriptedPrimaryObjectiveCallback

```
void AutoPlayer_ScriptedPrimaryObjectiveCallback( bool success )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_SetInteractTarget"></a>
### AutoPlayer_SetInteractTarget

```
bool AutoPlayer_SetInteractTarget( entity player, int kind, entity ent )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Makes this bot go and use one interactable; false when it is not a candidate of that kind.

<a id="AutoPlayer_SetLegend"></a>
### AutoPlayer_SetLegend

```
bool AutoPlayer_SetLegend( entity player, string legendReadableRef )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`; differs between VMs

<a id="AutoPlayer_SetLegend"></a>
### AutoPlayer_SetLegend

```
void AutoPlayer_SetLegend( entity player, string legendReadableRef )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`; differs between VMs

<a id="AutoPlayer_SetTargetLoot"></a>
### AutoPlayer_SetTargetLoot

```
bool AutoPlayer_SetTargetLoot( entity player, entity loot )
```
- kind native; VM SERVER; family autoplayer; source `src/game/server/bots/bot_natives.cpp`
- Tell this bot which loot to go for; false when it cannot.

<a id="AutoPlayer_ShouldUseTechnicalAbility"></a>
### AutoPlayer_ShouldUseTechnicalAbility

```
bool AutoPlayer_ShouldUseTechnicalAbility( entity player )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_ShouldUseUltimateAbility"></a>
### AutoPlayer_ShouldUseUltimateAbility

```
bool AutoPlayer_ShouldUseUltimateAbility( entity player )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayer_StrategicThink"></a>
### AutoPlayer_StrategicThink

```
void AutoPlayer_StrategicThink( entity bot )
```
- kind script; VM SERVER; family autoplayer; source `scripts/vscripts/autoplayer/sv_autoplayer_brain.gnut`

<a id="AutoPlayer_TranslateItemType"></a>
### AutoPlayer_TranslateItemType

```
int AutoPlayer_TranslateItemType( int lootTableIndex )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_scripting.gnut`

<a id="AutoPlayer_TranslateLootType"></a>
### AutoPlayer_TranslateLootType

```
int AutoPlayer_TranslateLootType( int lootType )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayer_UpgradeCoreXPChanged"></a>
### AutoPlayer_UpgradeCoreXPChanged

```
void AutoPlayer_UpgradeCoreXPChanged( entity player, int newXP )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="AutoPlayerScript_CountItemStacksInInventory"></a>
### AutoPlayerScript_CountItemStacksInInventory

```
int AutoPlayerScript_CountItemStacksInInventory( entity player, LootData item )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_helper_function.gnut`

<a id="AutoPlayerScript_DoIt"></a>
### AutoPlayerScript_DoIt

```
void AutoPlayerScript_DoIt(  )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`
- local testing funciton

<a id="AutoPlayerScript_GetAimIntention"></a>
### AutoPlayerScript_GetAimIntention

```
vector AutoPlayerScript_GetAimIntention( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayerScript_GetMoveIntention"></a>
### AutoPlayerScript_GetMoveIntention

```
vector AutoPlayerScript_GetMoveIntention( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayerScript_GetMoveMode"></a>
### AutoPlayerScript_GetMoveMode

```
bool AutoPlayerScript_GetMoveMode( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`
- true = aggressive, false = passive

<a id="AutoPlayerScript_PickBestHealingItem"></a>
### AutoPlayerScript_PickBestHealingItem

```
int AutoPlayerScript_PickBestHealingItem( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="AutoPlayerScript_UpdateAI"></a>
### AutoPlayerScript_UpdateAI

```
void AutoPlayerScript_UpdateAI( entity player )
```
- kind script; VM SERVER, CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_dev.gnut`

<a id="botDropLocationMapNames"></a>
### botDropLocationMapNames

```
const array< string > botDropLocationMapNames = 
```
- kind script; VM CLIENT; family autoplayer; const; source `scripts/vscripts/autoplayer/sh_autoplayer.gnut`

<a id="SetBotInventoryStackCount"></a>
### SetBotInventoryStackCount

```
void SetBotInventoryStackCount(  )
```
- kind script; VM CLIENT; family autoplayer; source `scripts/vscripts/autoplayer/sh_autoplayer_helper_function.gnut`
