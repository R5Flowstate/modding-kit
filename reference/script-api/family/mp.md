# S30 script API reference

## Family: mp (2459 entries)

<a id="ABILITY_TYPE"></a>
### ABILITY_TYPE

```
enum ABILITY_TYPE
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/pintelemetry.gnut`

```
TACTICAL
ULTIMATE
_COUNT
```

<a id="AddBeaconEntToRespawnBeaconsArray"></a>
### AddBeaconEntToRespawnBeaconsArray

```
void AddBeaconEntToRespawnBeaconsArray( entity beacon )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`
- Add valid beacons to an array of all the beacons that have spawned Made global so other script can add the beacons if they are spawned differently but still want to use the functions in this script

<a id="AddCallback_AllianceProximity_OnTeamPutIntoAlliance"></a>
### AddCallback_AllianceProximity_OnTeamPutIntoAlliance

```
void AddCallback_AllianceProximity_OnTeamPutIntoAlliance( void functionref( int, int ) func )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Store callback functions that will trigger if a team gets put into an alliance. Most likely used for when a team is put into a new alliance that is different from the default Will trigger anytime the team is put into an alliance that is not the same as the current alliance for the team ( including the first time the team is put into an alliance )

<a id="AddCallback_CanOpenLootBin"></a>
### AddCallback_CanOpenLootBin

```
void AddCallback_CanOpenLootBin( entity lootBin, bool functionref( entity,entity ) callback )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="AddCallback_CanPlayerUseCustomExitPointForWarpGate"></a>
### AddCallback_CanPlayerUseCustomExitPointForWarpGate

```
void AddCallback_CanPlayerUseCustomExitPointForWarpGate( bool functionref( entity, entity ) cb )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="AddCallback_LootRollerDamaged"></a>
### AddCallback_LootRollerDamaged

```
void AddCallback_LootRollerDamaged( LootRollerData rollerData, void functionref( entity, var ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="AddCallback_LootRollerKilled"></a>
### AddCallback_LootRollerKilled

```
void AddCallback_LootRollerKilled( LootRollerData rollerData, void functionref( entity, var ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="AddCallback_OnCommsMenuStateChanged"></a>
### AddCallback_OnCommsMenuStateChanged

```
void AddCallback_OnCommsMenuStateChanged( void functionref(bool) func )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="AddCallback_OnCraftingMaterialsGranted"></a>
### AddCallback_OnCraftingMaterialsGranted

```
void AddCallback_OnCraftingMaterialsGranted( OnCraftingMaterialsGrantedCallback callback )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="AddCallback_OnDNAPickupDestroyed"></a>
### AddCallback_OnDNAPickupDestroyed

```
void AddCallback_OnDNAPickupDestroyed( void functionref(entity) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="AddCallback_OnEnterWarpGate"></a>
### AddCallback_OnEnterWarpGate

```
void AddCallback_OnEnterWarpGate( void functionref( entity, entity ) cb )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="AddCallback_OnExitWarpGate"></a>
### AddCallback_OnExitWarpGate

```
void AddCallback_OnExitWarpGate( void functionref( entity, entity ) cb )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="AddCallback_OnGetBestObserverTarget"></a>
### AddCallback_OnGetBestObserverTarget

```
void AddCallback_OnGetBestObserverTarget( entity functionref( entity, bool ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="AddCallback_OnLootBinOpening"></a>
### AddCallback_OnLootBinOpening

```
void AddCallback_OnLootBinOpening( OnLootBinOpeningCallbackType callbackFunc )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="AddCallback_OnPlayerScored"></a>
### AddCallback_OnPlayerScored

```
void AddCallback_OnPlayerScored( void functionref( entity, ScoreEvent ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_score.nut`

<a id="AddCallback_OnPostDeathLogicEnd"></a>
### AddCallback_OnPostDeathLogicEnd

```
void AddCallback_OnPostDeathLogicEnd( OnPostDeathLogicEnd func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="AddCallback_OnQuickchatEvent"></a>
### AddCallback_OnQuickchatEvent

```
void AddCallback_OnQuickchatEvent( int index, void functionref(entity, int, entity) func )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="AddCallback_OnRespawnBeaconStartUse"></a>
### AddCallback_OnRespawnBeaconStartUse

```
void AddCallback_OnRespawnBeaconStartUse( void functionref(entity,entity) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="AddCallback_OnRespawnBeaconStopUse"></a>
### AddCallback_OnRespawnBeaconStopUse

```
void AddCallback_OnRespawnBeaconStopUse( void functionref(entity,entity) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="AddCallback_OnTeammatesRespawned"></a>
### AddCallback_OnTeammatesRespawned

```
void AddCallback_OnTeammatesRespawned( void functionref(entity , entity, array<entity> ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="AddCallback_OnThreatEventActivation"></a>
### AddCallback_OnThreatEventActivation

```
void AddCallback_OnThreatEventActivation( entity player, int type, void functionref( entity, ThreatEventCallbackData ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`
- NOTE: Any callbacks added for a player are removed when we stop threat tracking on that player.

<a id="AddCallback_OnThreatEventStateChange"></a>
### AddCallback_OnThreatEventStateChange

```
void AddCallback_OnThreatEventStateChange( entity player, int type, int startTypeState, int endTypeState, void functionref( entity, ThreatEventCallbackData ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="AddCallback_Score_OnPlayerKilled"></a>
### AddCallback_Score_OnPlayerKilled

```
void AddCallback_Score_OnPlayerKilled( string gamemode, void functionref( entity, entity, var ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_score.nut`

<a id="AddCallback_ShouldPlayerSpawnAtStart"></a>
### AddCallback_ShouldPlayerSpawnAtStart

```
void AddCallback_ShouldPlayerSpawnAtStart( bool functionref( entity ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="AddEntityCallback_OnShieldBreak"></a>
### AddEntityCallback_OnShieldBreak

```
void AddEntityCallback_OnShieldBreak( entity ent, void functionref( entity, var ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`
- Ex: void function OnShieldBreak( entity ent, var damageinfo )

<a id="AddFlinch"></a>
### AddFlinch

```
void AddFlinch( entity attackedEnt, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="AddNewOutOfBoundsTrigger"></a>
### AddNewOutOfBoundsTrigger

```
void AddNewOutOfBoundsTrigger( entity outOfBoundsTrigger )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="AddPilotEliminationDialogueCallback"></a>
### AddPilotEliminationDialogueCallback

```
void AddPilotEliminationDialogueCallback( pilotEliminationDialogueCallbackType callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="AddPlayerScore"></a>
### AddPlayerScore

```
void AddPlayerScore( entity player, string scoreEventName, entity associatedEntity = null, string associatedString = "", int pointValueOverride = 0, string dialogueOverride = "", bool isTeam = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_score.nut`

<a id="AddRespawnBeaconLocation"></a>
### AddRespawnBeaconLocation

```
void AddRespawnBeaconLocation( vector location )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="AddSpectreRackCallback"></a>
### AddSpectreRackCallback

```
void AddSpectreRackCallback( void functionref( entity, entity ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_spectre_rack.nut`

<a id="AddStagingCleanupEnt"></a>
### AddStagingCleanupEnt

```
void AddStagingCleanupEnt( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="AddTurret"></a>
### AddTurret

```
entity AddTurret( entity dropship, int team, string turretWeapon, string attachment, int health = 700 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_goblin_dropship.nut`

<a id="AirdropAdditiveModelInfo"></a>
### AirdropAdditiveModelInfo

```
struct AirdropAdditiveModelInfo
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_airdrops.gnut`

```
asset model = $""
string attachPoint = ""
```

<a id="AirdropForRound"></a>
### AirdropForRound

```
void AirdropForRound( vector origin, vector angles, int dropIndex )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="AirdropItems"></a>
### AirdropItems

```
void AirdropItems( vector origin, vector angles, array< array<string> > contents, AirdropItemsOptionalInfo optionInfo, bool saveEntity = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="AirdropItemsOptionalInfo"></a>
### AirdropItemsOptionalInfo

```
struct AirdropItemsOptionalInfo
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_airdrops.gnut`; differs between VMs

```
string animationName = CARE_PACKAGE_ANIMATION
string targetName = CARE_PACKAGE_TARGETNAME
entity owner = null
asset model = $""
string sfxMarker = SOUND_CARE_PACKAGE_MARKER
string sfxSteam = SOUND_CARE_PACKAGE_STEAM
float mapIncomingTime = 0.0
int mapIncomingColorID = COLORID_AIRDROP_DEFAULT_COLOR
int mapIncomingIcon = ePingMapIcons.PULSE_DEFAULT
int team = 0
int skin = 0
string sourceWeaponClassname = ""
int realm = -1
bool animatePod = true
bool forceDefaultColor = false
array< AirdropAdditiveModelInfo > additiveModels = []
array< array<string> > functionref( AirdropItemsOptionalInfo ) delayedContentFunc = null
```

<a id="AirdropItemsOptionalInfo"></a>
### AirdropItemsOptionalInfo

```
struct AirdropItemsOptionalInfo
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_airdrops.gnut`; differs between VMs
- 2.11.20 Cleanup of AirdropItems function

```
string animationName = CARE_PACKAGE_ANIMATION
string targetName = CARE_PACKAGE_TARGETNAME
entity owner = null
int team = 0
int skin = 0
string sourceWeaponClassname = ""
int realm = -1
bool animatePod = true
bool forceDefaultColor = false
array< array<string> > functionref( AirdropItemsOptionalInfo ) delayedContentFunc = null
```

<a id="AirdropLogic"></a>
### AirdropLogic

```
void AirdropLogic(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="AirdropMarkerSettings"></a>
### AirdropMarkerSettings

```
struct AirdropMarkerSettings
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_airdrops.gnut`

```
int colorID = COLORID_AIRDROP_DEFAULT_COLOR
asset markerParticleSystem = FX_AIRDROP_GROUND_MARKER_DEFAULT_CP
int threatIndicatorType = eThreatIndicatorID.GRENADE_INDICATOR_GENERIC
float threatIndicatorRadius = 128.0
```

<a id="AirdropPodRemoveLocationMarker"></a>
### AirdropPodRemoveLocationMarker

```
void AirdropPodRemoveLocationMarker( entity droppod )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="AirdropRoundData"></a>
### AirdropRoundData

```
struct AirdropRoundData
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_airdrops.gnut`
- Definition of airdrop "round": a set of one or more airdrops that drop in association of airdrop round

```
int dropCircle
int dropCount
float preWait
array<int> rarityArray
array<vector> originArray
array< array<vector> > clusterOriginArray
array<vector> anglesArray
array< array<string> > contents
array< array< array<string> > > contentsArray
array< array<string> > functionref(int) optionalGetContentsFunc
int airdropRingArea = eAirdropRingArea.CURRENT_RING
int airdropSpeed = eAirdropSpeed.STANDARD
bool airdropRadiusOverrideEnabled = false
float airdropRadiusOverride = AIRDROP_IGNORE_RING_STD_DROP_RADIUS
float airdropRadiusOverride_LargeCount_Inner = AIRDROP_IGNORE_RING_MIN_DROP_RADIUS
float airdropRadiusOverride_LargeCount_Outer = AIRDROP_IGNORE_RING_MAX_DROP_RADIUS
float minDelayBetweenPods = 3.0
float maxDelayBetweenPods = 5.0
string animation = CARE_PACKAGE_ANIMATION
float animationDuration
bool launched = false
float delayBetweenPods
```

<a id="AirdropWorkbench_Thread"></a>
### AirdropWorkbench_Thread

```
void AirdropWorkbench_Thread( vector origin, vector angles, bool animateDrop = true, bool saveEntity = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ALLIANCE_A"></a>
### ALLIANCE_A

```
const int ALLIANCE_A = 0
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="ALLIANCE_B"></a>
### ALLIANCE_B

```
const int ALLIANCE_B = 1
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="ALLIANCE_NONE"></a>
### ALLIANCE_NONE

```
const int ALLIANCE_NONE = -1
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceLite_AllianceRefFromIndex"></a>
### AllianceLite_AllianceRefFromIndex

```
string AllianceLite_AllianceRefFromIndex( int allianceIndex )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetAllAlliances"></a>
### AllianceLite_GetAllAlliances

```
array< string > AllianceLite_GetAllAlliances(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetAllianceColor"></a>
### AllianceLite_GetAllianceColor

```
vector AllianceLite_GetAllianceColor( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetAllianceDescription"></a>
### AllianceLite_GetAllianceDescription

```
string AllianceLite_GetAllianceDescription( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetAllianceIcon"></a>
### AllianceLite_GetAllianceIcon

```
asset AllianceLite_GetAllianceIcon( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetAllianceIndex"></a>
### AllianceLite_GetAllianceIndex

```
int AllianceLite_GetAllianceIndex( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetAllianceLargeIcon"></a>
### AllianceLite_GetAllianceLargeIcon

```
asset AllianceLite_GetAllianceLargeIcon( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetAlliancePlayerCount"></a>
### AllianceLite_GetAlliancePlayerCount

```
int AllianceLite_GetAlliancePlayerCount( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetAllianceScore"></a>
### AllianceLite_GetAllianceScore

```
int AllianceLite_GetAllianceScore( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetPlayerAlliance"></a>
### AllianceLite_GetPlayerAlliance

```
string AllianceLite_GetPlayerAlliance( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetPlayerScoreContribution"></a>
### AllianceLite_GetPlayerScoreContribution

```
int AllianceLite_GetPlayerScoreContribution( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_GetSelectableAlliances"></a>
### AllianceLite_GetSelectableAlliances

```
array< string > AllianceLite_GetSelectableAlliances(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_Init"></a>
### AllianceLite_Init

```
void AllianceLite_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_IsEnabled"></a>
### AllianceLite_IsEnabled

```
bool AllianceLite_IsEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_IsValidAlliance"></a>
### AllianceLite_IsValidAlliance

```
bool AllianceLite_IsValidAlliance( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_NormalizeAllianceRef"></a>
### AllianceLite_NormalizeAllianceRef

```
string AllianceLite_NormalizeAllianceRef( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_RegisterAlliance"></a>
### AllianceLite_RegisterAlliance

```
void AllianceLite_RegisterAlliance( string allianceRef, asset icon, vector color = COLOR_WHITE, string description = "", asset largeIcon = $"" )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_RegisterAllianceData"></a>
### AllianceLite_RegisterAllianceData

```
void AllianceLite_RegisterAllianceData( asset dataTableAsset )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceLite_RequestSetAlliance"></a>
### AllianceLite_RequestSetAlliance

```
void AllianceLite_RequestSetAlliance( string allianceRef )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_lite.gnut`

<a id="AllianceProximity_GetAllAlliances"></a>
### AllianceProximity_GetAllAlliances

```
array < int > AllianceProximity_GetAllAlliances(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all Alliances

<a id="AllianceProximity_GetAllianceColor"></a>
### AllianceProximity_GetAllianceColor

```
vector AllianceProximity_GetAllianceColor( int alliance )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_GetAllianceColorFromTeam"></a>
### AllianceProximity_GetAllianceColorFromTeam

```
vector AllianceProximity_GetAllianceColorFromTeam( int team )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_GetAllianceFromTeam"></a>
### AllianceProximity_GetAllianceFromTeam

```
int AllianceProximity_GetAllianceFromTeam( int team )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get the alliance number from the team number ( squad )

<a id="AllianceProximity_GetAllianceFromTeamWithObserverCorrection"></a>
### AllianceProximity_GetAllianceFromTeamWithObserverCorrection

```
int AllianceProximity_GetAllianceFromTeamWithObserverCorrection( int team )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_GetAllianceScoreDifference"></a>
### AllianceProximity_GetAllianceScoreDifference

```
int AllianceProximity_GetAllianceScoreDifference(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Return the score difference between the highest scoring alliance and the lowest scoring alliance

<a id="AllianceProximity_GetAllPlayersInAlliance"></a>
### AllianceProximity_GetAllPlayersInAlliance

```
array<entity> AllianceProximity_GetAllPlayersInAlliance( int alliance, bool shouldReturnOnlyLivingPlayers )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all players in the specified Alliance.

<a id="AllianceProximity_GetAllPlayersInOtherAlliances"></a>
### AllianceProximity_GetAllPlayersInOtherAlliances

```
array<entity> AllianceProximity_GetAllPlayersInOtherAlliances( int alliance, bool shouldReturnOnlyLivingPlayers )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all players in other Alliances than the one specified

<a id="AllianceProximity_GetAllTeamsInAlliances"></a>
### AllianceProximity_GetAllTeamsInAlliances

```
array < int > AllianceProximity_GetAllTeamsInAlliances( bool playerTeamsOnly )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all teams that are in any alliance ( just need this because AI can get added to Alliances)

<a id="AllianceProximity_GetAllTeamsOrAlliances"></a>
### AllianceProximity_GetAllTeamsOrAlliances

```
array < int > AllianceProximity_GetAllTeamsOrAlliances(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_GetCurrentTeamMemberIndexesOfOriginalTeam"></a>
### AllianceProximity_GetCurrentTeamMemberIndexesOfOriginalTeam

```
array< int > AllianceProximity_GetCurrentTeamMemberIndexesOfOriginalTeam( int originalTeamID )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Return the current team member indexes of the original members of a team before we reassign teams on match end

<a id="AllianceProximity_GetGroupsOfAllAlliancePlayers"></a>
### AllianceProximity_GetGroupsOfAllAlliancePlayers

```
array< array< entity > > AllianceProximity_GetGroupsOfAllAlliancePlayers( int alliance, int numGroups, bool shouldReturnOnlyLivingPlayers )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all players in other Alliances than the one specified

<a id="AllianceProximity_GetHaveAlliancesBeenReassignedToTeams"></a>
### AllianceProximity_GetHaveAlliancesBeenReassignedToTeams

```
bool AllianceProximity_GetHaveAlliancesBeenReassignedToTeams(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get whether we have finished team reassignments for alliances ( see AllianceProximity_ReassignAlliancePlayersToTeams )

<a id="AllianceProximity_GetLivingAllianceMembersInProximity"></a>
### AllianceProximity_GetLivingAllianceMembersInProximity

```
array<entity> AllianceProximity_GetLivingAllianceMembersInProximity( int team, vector origin )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all Alliance members within proximity to the passed in position. Only returns living members of the same alliance who are not on the same team If we are not using proximity distance checks, just return all living alliance members in the same alliance but not on the same team

<a id="AllianceProximity_GetLivingPlayerTeamsInAlliance"></a>
### AllianceProximity_GetLivingPlayerTeamsInAlliance

```
array<int> AllianceProximity_GetLivingPlayerTeamsInAlliance( int alliance )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all teams (squads) of living players in this Alliance

<a id="AllianceProximity_GetLivingPlayerTeamsInSameAllianceAsTeam"></a>
### AllianceProximity_GetLivingPlayerTeamsInSameAllianceAsTeam

```
array<int> AllianceProximity_GetLivingPlayerTeamsInSameAllianceAsTeam( int playerTeam )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all teams (squads) of living players in the same Alliance as this team

<a id="AllianceProximity_GetMaxDistForProximity"></a>
### AllianceProximity_GetMaxDistForProximity

```
float AllianceProximity_GetMaxDistForProximity(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- When using Alliance Proximity logic with distance checks, this is the max distance at which icons/highlights/pings will appear. This distance is based on the distance from the player that is the source of the icon/highlight/ping or the distance from the icon/highlight/ping itself

<a id="AllianceProximity_GetMaxNumAlliances"></a>
### AllianceProximity_GetMaxNumAlliances

```
int AllianceProximity_GetMaxNumAlliances(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- How many alliances are there in this gamemode

<a id="AllianceProximity_GetMaxNumPlayersPerAlliance"></a>
### AllianceProximity_GetMaxNumPlayersPerAlliance

```
int AllianceProximity_GetMaxNumPlayersPerAlliance(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- How many players can there be in each alliance

<a id="AllianceProximity_GetNumPlayersInAlliance"></a>
### AllianceProximity_GetNumPlayersInAlliance

```
int AllianceProximity_GetNumPlayersInAlliance( int alliance, bool shouldOnlyCountLivingPlayers )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get a count of players in an alliance

<a id="AllianceProximity_GetOriginalPlayerTeam_FromPlayerEHI"></a>
### AllianceProximity_GetOriginalPlayerTeam_FromPlayerEHI

```
int AllianceProximity_GetOriginalPlayerTeam_FromPlayerEHI( EHI playerEHI )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Return the player's team prior to end of match team switch if it is available otherwise return their current team number

<a id="AllianceProximity_GetOtherAlliance"></a>
### AllianceProximity_GetOtherAlliance

```
int AllianceProximity_GetOtherAlliance( int alliance )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get the other Alliance in modes that only have 2 Alliances

<a id="AllianceProximity_GetOtherAlliances"></a>
### AllianceProximity_GetOtherAlliances

```
array< int > AllianceProximity_GetOtherAlliances( int alliance )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get the other Alliances from the passed in Alliance.

<a id="AllianceProximity_GetPlayersInSameAllianceAsTeam"></a>
### AllianceProximity_GetPlayersInSameAllianceAsTeam

```
array<entity> AllianceProximity_GetPlayersInSameAllianceAsTeam( int playerTeam, bool shouldReturnOnlyLivingPlayers )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all Alliance members that are in the same Alliance as this team

<a id="AllianceProximity_GetPopulatedTeamsInAlliance"></a>
### AllianceProximity_GetPopulatedTeamsInAlliance

```
array< int > AllianceProximity_GetPopulatedTeamsInAlliance( int alliance )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all teams (squads) in this Alliance but only if the teams are not empty

<a id="AllianceProximity_GetRepresentativeTeamForAlliance"></a>
### AllianceProximity_GetRepresentativeTeamForAlliance

```
int AllianceProximity_GetRepresentativeTeamForAlliance( int alliance )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get any team that belongs to an alliance. This is used in situations where logic calls for a team to be set on an entity and we just need it to be any team from the correct alliance

<a id="AllianceProximity_GetTeamsInAlliance"></a>
### AllianceProximity_GetTeamsInAlliance

```
array< int > AllianceProximity_GetTeamsInAlliance( int alliance )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all teams (squads) in this Alliance

<a id="AllianceProximity_GetTeamsInSameAllianceAsTeam"></a>
### AllianceProximity_GetTeamsInSameAllianceAsTeam

```
array<int> AllianceProximity_GetTeamsInSameAllianceAsTeam( int playerTeam )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Get all teams (squads) in the same Alliance as this team

<a id="AllianceProximity_GetUIAlliance"></a>
### AllianceProximity_GetUIAlliance

```
int AllianceProximity_GetUIAlliance( int alliance )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_GetUIAllianceFromTeam"></a>
### AllianceProximity_GetUIAllianceFromTeam

```
int AllianceProximity_GetUIAllianceFromTeam( int team )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_Init"></a>
### AllianceProximity_Init

```
void AllianceProximity_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Init Alliance Proximity logic

<a id="AllianceProximity_IsTeamInAnAlliance"></a>
### AllianceProximity_IsTeamInAnAlliance

```
bool AllianceProximity_IsTeamInAnAlliance( int team )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Determine if a team is in an Alliance

<a id="AllianceProximity_IsUsingAllianceProximity"></a>
### AllianceProximity_IsUsingAllianceProximity

```
bool AllianceProximity_IsUsingAllianceProximity(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Is this gamemode using Alliance Proximity Alliance proximity allows ability icons, highlights, and pings to appear for players in an Alliance that are not in the same squad

<a id="AllianceProximity_IsUsingAllianceProximityDistanceChecks"></a>
### AllianceProximity_IsUsingAllianceProximityDistanceChecks

```
bool AllianceProximity_IsUsingAllianceProximityDistanceChecks(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- When using alliance proximity logic do we care how far away a player is from the source of the icon/highlight/ping or the icon/highlight/ping itself If false we just show these at all ranges

<a id="AllianceProximity_IsUsingAlliances"></a>
### AllianceProximity_IsUsingAlliances

```
bool AllianceProximity_IsUsingAlliances(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Is this gamemode using alliances Alliances are a team of players made up of multiple squads ( squads are referred to as teams in our script )

<a id="AllianceProximity_IsValidAlliance"></a>
### AllianceProximity_IsValidAlliance

```
bool AllianceProximity_IsValidAlliance( int alliance )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_ManageIconVisibility_Thread"></a>
### AllianceProximity_ManageIconVisibility_Thread

```
void AllianceProximity_ManageIconVisibility_Thread( entity ent, var rui, bool isFullMapRui, bool ruiHasBuiltInDistTracking )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_MuteAllianceOnMatchEndReassignment"></a>
### AllianceProximity_MuteAllianceOnMatchEndReassignment

```
void AllianceProximity_MuteAllianceOnMatchEndReassignment(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_OnPlayerTeamChanged_Server"></a>
### AllianceProximity_OnPlayerTeamChanged_Server

```
void AllianceProximity_OnPlayerTeamChanged_Server( entity player, int oldIndex, int newIndex, int oldTeam, int newTeam )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Make sure squad data gets updated if the player team changes

<a id="AllianceProximity_ReassignAlliancePlayersToTeams"></a>
### AllianceProximity_ReassignAlliancePlayersToTeams

```
void AllianceProximity_ReassignAlliancePlayersToTeams(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Alliances aren't fully supported in a lot of the game systems. At the end of matches we assign all players in an alliance to a single team so stats, win/losses etc can be handled.

<a id="AllianceProximity_RegisterNonPlayerTeamToAlliances"></a>
### AllianceProximity_RegisterNonPlayerTeamToAlliances

```
void AllianceProximity_RegisterNonPlayerTeamToAlliances( int team )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Put a team in our all teams array so it can be added to an alliance. Normally only player teams are used

<a id="AllianceProximity_ServerCallback_SetTeamToAllianceOnClient"></a>
### AllianceProximity_ServerCallback_SetTeamToAllianceOnClient

```
void AllianceProximity_ServerCallback_SetTeamToAllianceOnClient( int team, int alliance )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`

<a id="AllianceProximity_SetMinimapAlwaysShow_ForAlliance"></a>
### AllianceProximity_SetMinimapAlwaysShow_ForAlliance

```
void AllianceProximity_SetMinimapAlwaysShow_ForAlliance( int team, entity minimapObj, entity owner )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- In instances where we show an icon on the map to a team, run this logic if we also want to show that icon to alliance members

<a id="AllianceProximity_SetOnlyTransmitWaypointToFriendlyTeams"></a>
### AllianceProximity_SetOnlyTransmitWaypointToFriendlyTeams

```
void AllianceProximity_SetOnlyTransmitWaypointToFriendlyTeams( entity wp, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- In instances where we would normally only transmit waypoint data to a single team but want to transmit it to all friendlies when using alliances transmit to friendlies using this function

<a id="AllianceProximity_SetPriorityPingsForAlliance"></a>
### AllianceProximity_SetPriorityPingsForAlliance

```
void AllianceProximity_SetPriorityPingsForAlliance( array < int > priorityPingTypes )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Set which ping types are considered priority pings. When AllianceProximity_ShouldOnlyDisplayPriorityPingsForAlliance is true, only these pings will transmit to alliance members

<a id="AllianceProximity_SetTeamToAlliance"></a>
### AllianceProximity_SetTeamToAlliance

```
void AllianceProximity_SetTeamToAlliance( int team, int alliance )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Put a team into an alliance, can be done mid match to switch a team from one alliance to another

<a id="AllianceProximity_ShouldOnlyDisplayPriorityPingsForAlliance"></a>
### AllianceProximity_ShouldOnlyDisplayPriorityPingsForAlliance

```
bool AllianceProximity_ShouldOnlyDisplayPriorityPingsForAlliance(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- When using alliance proximity logic, do we only want specified pings to appear and ignore all other icons/pings?

<a id="AllianceProximity_ShouldTryToTransmitPingOrIconToAlliance"></a>
### AllianceProximity_ShouldTryToTransmitPingOrIconToAlliance

```
bool AllianceProximity_ShouldTryToTransmitPingOrIconToAlliance( bool isPing, int pingType = -1 )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_alliance_proximity.gnut`
- Determine if we should be transmitting this icon/ping to alliance members or if only squadmates should see it as normal

<a id="AllTeamsConnected"></a>
### AllTeamsConnected

```
bool AllTeamsConnected(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="AnaylsisFuncDropshipFindDropNodes"></a>
### AnaylsisFuncDropshipFindDropNodes

```
bool AnaylsisFuncDropshipFindDropNodes( FlightPath flightPath, vector origin, float yaw )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_goblin_dropship.nut`

<a id="ApplyPlayerCharacterSkin"></a>
### ApplyPlayerCharacterSkin

```
void ApplyPlayerCharacterSkin( entity player, ItemFlavor skin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="ApplyResinToDoor"></a>
### ApplyResinToDoor

```
void ApplyResinToDoor( entity door, int team, float duration = -1 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="AreCausticTTCanistersClosed"></a>
### AreCausticTTCanistersClosed

```
bool AreCausticTTCanistersClosed( entity canisterPanel )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`; differs between VMs

<a id="AreCausticTTCanistersClosed"></a>
### AreCausticTTCanistersClosed

```
bool AreCausticTTCanistersClosed( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`; differs between VMs

<a id="AreEmotesEnabled"></a>
### AreEmotesEnabled

```
bool AreEmotesEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ARENAS_MUSICPACK"></a>
### ARENAS_MUSICPACK

```
const asset ARENAS_MUSICPACK = $" "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_music.gnut`

<a id="ARTIFACT_COMPONENT_SETTINGS_KEYS"></a>
### ARTIFACT_COMPONENT_SETTINGS_KEYS

```
const table<string, int> ARTIFACT_COMPONENT_SETTINGS_KEYS = {
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ARTIFACT_CONFIGURATION_PTR_0_GUID"></a>
### ARTIFACT_CONFIGURATION_PTR_0_GUID

```
const int ARTIFACT_CONFIGURATION_PTR_0_GUID = 1182724979
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ARTIFACT_DAGGER_MELEE_WEAPON"></a>
### ARTIFACT_DAGGER_MELEE_WEAPON

```
const string ARTIFACT_DAGGER_MELEE_WEAPON = " "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ARTIFACT_DAGGER_MP_WEAPON"></a>
### ARTIFACT_DAGGER_MP_WEAPON

```
const string ARTIFACT_DAGGER_MP_WEAPON = " "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ARTIFACT_FX_HANDLE_INVALID"></a>
### ARTIFACT_FX_HANDLE_INVALID

```
const int ARTIFACT_FX_HANDLE_INVALID = -1
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ARTIFACT_POWER_SOURCE_MODIFIER_SUFFIX"></a>
### ARTIFACT_POWER_SOURCE_MODIFIER_SUFFIX

```
const string ARTIFACT_POWER_SOURCE_MODIFIER_SUFFIX = " "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifact_PrecacheDeathboxModelAndFX"></a>
### Artifact_PrecacheDeathboxModelAndFX

```
void Artifact_PrecacheDeathboxModelAndFX( ItemFlavor deathbox )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifact_SetupDecoyFakeWeapon"></a>
### Artifact_SetupDecoyFakeWeapon

```
void Artifact_SetupDecoyFakeWeapon( entity player, entity weapon, entity fakeWeapon )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ArtifactConfig"></a>
### ArtifactConfig

```
struct ArtifactConfig
```
- kind script; VM SERVER, CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_artifacts.nut`

```
ItemFlavor& character
ItemFlavor& powerSource
ItemFlavor& theme
ItemFlavor& blade
ItemFlavor& deathbox
ItemFlavor& activationEmote
```

<a id="ArtifactFX1PAnd3P"></a>
### ArtifactFX1PAnd3P

```
struct ArtifactFX1PAnd3P
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_artifacts.nut`

```
array< ArtifactFXPackage > fx1P
array< ArtifactFXPackage > fx3P
```

<a id="ArtifactFXControlPoint"></a>
### ArtifactFXControlPoint

```
struct ArtifactFXControlPoint
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_artifacts.nut`

```
vector controlPoint
int controlPointNumber
string controlPointName
```

<a id="ArtifactFXPackage"></a>
### ArtifactFXPackage

```
struct ArtifactFXPackage
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_artifacts.nut`

```
int fxPackageType = eArtifactFXPackageType.INVALID
asset fxAsset = $""
string attachName = ""
bool is1P = false
int attachType = FX_PATTACH_POINT_FOLLOW
```

<a id="Artifacts_ActivationEmote_GetVideo"></a>
### Artifacts_ActivationEmote_GetVideo

```
asset Artifacts_ActivationEmote_GetVideo( ItemFlavor emote )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_ClearMenuEffects"></a>
### Artifacts_ClearMenuEffects

```
void Artifacts_ClearMenuEffects(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_DEV_RequestEquipSetByIndex"></a>
### Artifacts_DEV_RequestEquipSetByIndex

```
void Artifacts_DEV_RequestEquipSetByIndex( LoadoutEntry meleeSkinSlot, ItemFlavor configPointer, int setIndex )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_Get1PAnd3PFXArraysForWeapon"></a>
### Artifacts_FX_Get1PAnd3PFXArraysForWeapon

```
ArtifactFX1PAnd3P Artifacts_FX_Get1PAnd3PFXArraysForWeapon( entity weapon, int fxType )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetAttackFX"></a>
### Artifacts_FX_GetAttackFX

```
array<ArtifactFXPackage> Artifacts_FX_GetAttackFX( ItemFlavor powerSource )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetBladeControlPoints"></a>
### Artifacts_FX_GetBladeControlPoints

```
array< ArtifactFXControlPoint > Artifacts_FX_GetBladeControlPoints( ItemFlavor flav, bool forLobby )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetDeathboxFX"></a>
### Artifacts_FX_GetDeathboxFX

```
asset Artifacts_FX_GetDeathboxFX( ItemFlavor flav )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetDeathboxSpawnSFX"></a>
### Artifacts_FX_GetDeathboxSpawnSFX

```
string Artifacts_FX_GetDeathboxSpawnSFX( ItemFlavor flav )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetEmissiveAndSmearColor"></a>
### Artifacts_FX_GetEmissiveAndSmearColor

```
vector Artifacts_FX_GetEmissiveAndSmearColor( ItemFlavor powerSource, bool checkEmptyForEmissive )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetFlourishFX"></a>
### Artifacts_FX_GetFlourishFX

```
array<ArtifactFXPackage> Artifacts_FX_GetFlourishFX( ItemFlavor powerSource )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetIdleFX"></a>
### Artifacts_FX_GetIdleFX

```
array<ArtifactFXPackage> Artifacts_FX_GetIdleFX( ItemFlavor powerSource )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetLobbyFX"></a>
### Artifacts_FX_GetLobbyFX

```
array<ArtifactFXPackage> Artifacts_FX_GetLobbyFX( ItemFlavor powerSource )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetSkinIndex"></a>
### Artifacts_FX_GetSkinIndex

```
int Artifacts_FX_GetSkinIndex( ItemFlavor powerSource )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_GetStartupFX"></a>
### Artifacts_FX_GetStartupFX

```
array<ArtifactFXPackage> Artifacts_FX_GetStartupFX( ItemFlavor powerSource )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_ScriptAnimWindowCallback"></a>
### Artifacts_FX_ScriptAnimWindowCallback

```
void Artifacts_FX_ScriptAnimWindowCallback( entity weapon, string parameter, bool isWindowStart )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_StartWeaponFX"></a>
### Artifacts_FX_StartWeaponFX

```
void Artifacts_FX_StartWeaponFX( entity weapon, int fxPackageType )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_FX_StopWeaponFX"></a>
### Artifacts_FX_StopWeaponFX

```
void Artifacts_FX_StopWeaponFX( entity weapon, int fxPackageType )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetAssociatedWeaponForComponent"></a>
### Artifacts_GetAssociatedWeaponForComponent

```
ItemFlavor Artifacts_GetAssociatedWeaponForComponent( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetComponentChangeGUID"></a>
### Artifacts_GetComponentChangeGUID

```
int Artifacts_GetComponentChangeGUID( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetComponentIcon"></a>
### Artifacts_GetComponentIcon

```
asset Artifacts_GetComponentIcon( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetComponentMainColor"></a>
### Artifacts_GetComponentMainColor

```
vector Artifacts_GetComponentMainColor( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetComponentOfTypeFromTheme"></a>
### Artifacts_GetComponentOfTypeFromTheme

```
ItemFlavor Artifacts_GetComponentOfTypeFromTheme( int theme, int type )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetComponentOrder"></a>
### Artifacts_GetComponentOrder

```
int Artifacts_GetComponentOrder( ItemFlavor component )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetComponentSecondaryColor"></a>
### Artifacts_GetComponentSecondaryColor

```
vector Artifacts_GetComponentSecondaryColor( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetComponentType"></a>
### Artifacts_GetComponentType

```
int Artifacts_GetComponentType( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetConfigurationFramework"></a>
### Artifacts_GetConfigurationFramework

```
int Artifacts_GetConfigurationFramework( ItemFlavor weapon )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetCustomizationSetIndex"></a>
### Artifacts_GetCustomizationSetIndex

```
int Artifacts_GetCustomizationSetIndex( ItemFlavor component )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetDeathboxModel"></a>
### Artifacts_GetDeathboxModel

```
asset Artifacts_GetDeathboxModel( ItemFlavor flav )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetEquippedSet"></a>
### Artifacts_GetEquippedSet

```
array< ItemFlavor > Artifacts_GetEquippedSet( ItemFlavor ornull configPointer )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetIndexOrder"></a>
### Artifacts_GetIndexOrder

```
int Artifacts_GetIndexOrder( int index )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetSetIndex"></a>
### Artifacts_GetSetIndex

```
int Artifacts_GetSetIndex( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetSetIndexOrdered"></a>
### Artifacts_GetSetIndexOrdered

```
int Artifacts_GetSetIndexOrdered( int sortIndex )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetSetItems"></a>
### Artifacts_GetSetItems

```
array< ItemFlavor > Artifacts_GetSetItems( int setIndex )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetSetItemsOrdered"></a>
### Artifacts_GetSetItemsOrdered

```
array< ItemFlavor > Artifacts_GetSetItemsOrdered( int setIndex )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetSetKey"></a>
### Artifacts_GetSetKey

```
string Artifacts_GetSetKey( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetSetNameLocalized"></a>
### Artifacts_GetSetNameLocalized

```
string Artifacts_GetSetNameLocalized( ItemFlavor component )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetSets"></a>
### Artifacts_GetSets

```
table< int, array< ItemFlavor > > Artifacts_GetSets(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetSetUIData"></a>
### Artifacts_GetSetUIData

```
ArtifactThemeUIData Artifacts_GetSetUIData( int setIndex )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_GetStoreImage"></a>
### Artifacts_GetStoreImage

```
asset Artifacts_GetStoreImage( ItemFlavor component )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_HasPreviousItem"></a>
### Artifacts_HasPreviousItem

```
bool Artifacts_HasPreviousItem( ItemFlavor component )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_IsArtifactTheme"></a>
### Artifacts_IsArtifactTheme

```
bool Artifacts_IsArtifactTheme( ItemFlavor component )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_IsBaseArtifact"></a>
### Artifacts_IsBaseArtifact

```
bool Artifacts_IsBaseArtifact( ItemFlavor component )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_IsBaseArtifactOwned"></a>
### Artifacts_IsBaseArtifactOwned

```
bool Artifacts_IsBaseArtifactOwned( entity player = null )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_IsEmptyComponent"></a>
### Artifacts_IsEmptyComponent

```
bool Artifacts_IsEmptyComponent( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_IsItemFlavorArtifact"></a>
### Artifacts_IsItemFlavorArtifact

```
bool Artifacts_IsItemFlavorArtifact( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_ApplyModelForSet"></a>
### Artifacts_Loadouts_ApplyModelForSet

```
void Artifacts_Loadouts_ApplyModelForSet( entity weapon, int setIndex )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_AutoEquipActivationEmoteAndPowerSourcePair"></a>
### Artifacts_Loadouts_AutoEquipActivationEmoteAndPowerSourcePair

```
void Artifacts_Loadouts_AutoEquipActivationEmoteAndPowerSourcePair( EHI playerEHI, LoadoutEntry componentSlot, ItemFlavor component )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_CheckAndFixMisconfigurations"></a>
### Artifacts_Loadouts_CheckAndFixMisconfigurations

```
bool Artifacts_Loadouts_CheckAndFixMisconfigurations( EHI playerEHI, ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_ClearComponentChange"></a>
### Artifacts_Loadouts_ClearComponentChange

```
void Artifacts_Loadouts_ClearComponentChange( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_ComponentChangeSlot"></a>
### Artifacts_Loadouts_ComponentChangeSlot

```
LoadoutEntry Artifacts_Loadouts_ComponentChangeSlot(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_GetConfigIndex"></a>
### Artifacts_Loadouts_GetConfigIndex

```
int Artifacts_Loadouts_GetConfigIndex( ItemFlavor configPtr )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_GetEntryForConfigIndexAndType"></a>
### Artifacts_Loadouts_GetEntryForConfigIndexAndType

```
LoadoutEntry Artifacts_Loadouts_GetEntryForConfigIndexAndType( int configIdx, int componentType )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_GetEquippedTier"></a>
### Artifacts_Loadouts_GetEquippedTier

```
int Artifacts_Loadouts_GetEquippedTier( EHI playerEHI )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_GetMeleeSkinNetVarOverrideType"></a>
### Artifacts_Loadouts_GetMeleeSkinNetVarOverrideType

```
int Artifacts_Loadouts_GetMeleeSkinNetVarOverrideType( bool getComponentType )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`
- BEGIN LOADOUTS

<a id="Artifacts_Loadouts_IsAnyArtifactUnlocked"></a>
### Artifacts_Loadouts_IsAnyArtifactUnlocked

```
bool Artifacts_Loadouts_IsAnyArtifactUnlocked( EHI playerEHI, bool shouldIgnoreGRX )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_IsConfigPointerGUID"></a>
### Artifacts_Loadouts_IsConfigPointerGUID

```
bool Artifacts_Loadouts_IsConfigPointerGUID( int guid )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_IsConfigPointerItemFlavor"></a>
### Artifacts_Loadouts_IsConfigPointerItemFlavor

```
bool Artifacts_Loadouts_IsConfigPointerItemFlavor( ItemFlavor flav )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_PreviewBladeAndPowerSource"></a>
### Artifacts_Loadouts_PreviewBladeAndPowerSource

```
void Artifacts_Loadouts_PreviewBladeAndPowerSource( entity weapon, ItemFlavor blade, ItemFlavor powerSource )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_PreviewTheme"></a>
### Artifacts_Loadouts_PreviewTheme

```
void Artifacts_Loadouts_PreviewTheme( entity weapon, ItemFlavor theme )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_RegisterComponentChange"></a>
### Artifacts_Loadouts_RegisterComponentChange

```
void Artifacts_Loadouts_RegisterComponentChange( EHI playerEHI, ItemFlavor component )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_SetBaseSkinForTheme"></a>
### Artifacts_Loadouts_SetBaseSkinForTheme

```
void Artifacts_Loadouts_SetBaseSkinForTheme( entity weapon, ItemFlavor theme )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_SetBladeMod"></a>
### Artifacts_Loadouts_SetBladeMod

```
void Artifacts_Loadouts_SetBladeMod( entity player, entity weapon, ItemFlavor blade )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_SetPowerSourceMod"></a>
### Artifacts_Loadouts_SetPowerSourceMod

```
void Artifacts_Loadouts_SetPowerSourceMod( entity player, entity weapon, ItemFlavor powerSource )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_SetupWeaponComponents"></a>
### Artifacts_Loadouts_SetupWeaponComponents

```
void Artifacts_Loadouts_SetupWeaponComponents( entity weapon, entity owner )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_Loadouts_StorePreviewDataOnPlayerEntityStruct"></a>
### Artifacts_Loadouts_StorePreviewDataOnPlayerEntityStruct

```
void Artifacts_Loadouts_StorePreviewDataOnPlayerEntityStruct( int componentGUID )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_OnWeaponOwnerChanged"></a>
### Artifacts_OnWeaponOwnerChanged

```
void Artifacts_OnWeaponOwnerChanged( entity weapon, entity owner )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_PlayerHasArtifactActive"></a>
### Artifacts_PlayerHasArtifactActive

```
bool Artifacts_PlayerHasArtifactActive( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_PreviewSet"></a>
### Artifacts_PreviewSet

```
void Artifacts_PreviewSet( ItemFlavor ornull selectedMeleeSkin )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Artifacts_StoreLoadoutDataOnPlayerEntityStruct"></a>
### Artifacts_StoreLoadoutDataOnPlayerEntityStruct

```
void Artifacts_StoreLoadoutDataOnPlayerEntityStruct( entity player, entity weapon, bool forceClear )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ArtifactThemeUIData"></a>
### ArtifactThemeUIData

```
struct ArtifactThemeUIData
```
- kind script; VM UI; family mp; struct; source `scripts/vscripts/mp/sh_artifacts.nut`

```
string name
asset storeImage
```

<a id="ASSAULT_BIN_RESET_SKIN_NAME"></a>
### ASSAULT_BIN_RESET_SKIN_NAME

```
const string ASSAULT_BIN_RESET_SKIN_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="AssignTeamIndexToPlayer"></a>
### AssignTeamIndexToPlayer

```
void AssignTeamIndexToPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="AttackerShouldTriggerReplay"></a>
### AttackerShouldTriggerReplay

```
bool AttackerShouldTriggerReplay( entity attacker )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`
- Don't let things like killbrushes show replays

<a id="AttemptPingNearestValidMarvinForPlayer"></a>
### AttemptPingNearestValidMarvinForPlayer

```
void AttemptPingNearestValidMarvinForPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="AwardEndOfMatchAwards"></a>
### AwardEndOfMatchAwards

```
void AwardEndOfMatchAwards(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="BadgeDisplayData"></a>
### BadgeDisplayData

```
struct BadgeDisplayData
```
- kind script; VM SERVER, CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
ItemFlavor& badge
GladCardBadgeTierData& tierData
```

<a id="BaseGametype_Init"></a>
### BaseGametype_Init

```
void BaseGametype_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="BaseGametype_Init_MP"></a>
### BaseGametype_Init_MP

```
void BaseGametype_Init_MP(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="BaseGametype_Init_MP_SurveySettings"></a>
### BaseGametype_Init_MP_SurveySettings

```
void BaseGametype_Init_MP_SurveySettings( PostMatchSurveySettings surveySettings )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="BaseGametypeEntitiesDidLoad"></a>
### BaseGametypeEntitiesDidLoad

```
void BaseGametypeEntitiesDidLoad(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="BeginPlayerCharacterThread"></a>
### BeginPlayerCharacterThread

```
void BeginPlayerCharacterThread( entity player, ItemFlavor character )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="BIG_NESSIE_SCRIPTNAME"></a>
### BIG_NESSIE_SCRIPTNAME

```
const string BIG_NESSIE_SCRIPTNAME = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_staging_area_ee.gnut`
- these are generically named script names, since they're used by the client

<a id="Bleedout_AddCallback_CleanupUtilitySlot"></a>
### Bleedout_AddCallback_CleanupUtilitySlot

```
void Bleedout_AddCallback_CleanupUtilitySlot( void functionref(entity) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AddCallback_OnPlayerFinishGiveFirstAid"></a>
### Bleedout_AddCallback_OnPlayerFinishGiveFirstAid

```
void Bleedout_AddCallback_OnPlayerFinishGiveFirstAid( void functionref(entity, entity) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AddCallback_OnPlayerFirstAidInterrupted"></a>
### Bleedout_AddCallback_OnPlayerFirstAidInterrupted

```
void Bleedout_AddCallback_OnPlayerFirstAidInterrupted( void functionref( entity, entity ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AddCallback_OnPlayerGotFirstAid"></a>
### Bleedout_AddCallback_OnPlayerGotFirstAid

```
void Bleedout_AddCallback_OnPlayerGotFirstAid( void functionref(entity, entity) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AddCallback_OnPlayerStartBleedout"></a>
### Bleedout_AddCallback_OnPlayerStartBleedout

```
void Bleedout_AddCallback_OnPlayerStartBleedout( void functionref(entity, entity, var) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AddCallback_OnPlayerStartGiveFirstAid"></a>
### Bleedout_AddCallback_OnPlayerStartGiveFirstAid

```
void Bleedout_AddCallback_OnPlayerStartGiveFirstAid( void functionref(entity, entity, vector, bool) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`
- Callbacks are run when player first starts giving first aid to another player.

<a id="Bleedout_AddCallback_OnPlayerStartGiveSelfRevive"></a>
### Bleedout_AddCallback_OnPlayerStartGiveSelfRevive

```
void Bleedout_AddCallback_OnPlayerStartGiveSelfRevive( void functionref(entity, entity, vector, bool) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AddCallback_OnPlayerStartReceiveFirstAid"></a>
### Bleedout_AddCallback_OnPlayerStartReceiveFirstAid

```
void Bleedout_AddCallback_OnPlayerStartReceiveFirstAid( void functionref(entity, entity) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AddCallback_OnPlayerStopBleedout"></a>
### Bleedout_AddCallback_OnPlayerStopBleedout

```
void Bleedout_AddCallback_OnPlayerStopBleedout( void functionref(entity) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AnyOtherSquadmatesAliveAndNotBleedingOut"></a>
### Bleedout_AnyOtherSquadmatesAliveAndNotBleedingOut

```
bool Bleedout_AnyOtherSquadmatesAliveAndNotBleedingOut( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_AreFinishersEnabledDuringDeathPrevention"></a>
### Bleedout_AreFinishersEnabledDuringDeathPrevention

```
bool Bleedout_AreFinishersEnabledDuringDeathPrevention(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- Do we allow finishers even when Bleedout Death Prevention is enabled

<a id="Bleedout_CanSelfResFromUpgrade"></a>
### Bleedout_CanSelfResFromUpgrade

```
bool Bleedout_CanSelfResFromUpgrade( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_CanTeammatesSelfRevive"></a>
### Bleedout_CanTeammatesSelfRevive

```
bool Bleedout_CanTeammatesSelfRevive( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_CheckPlayerUseTargetDist"></a>
### Bleedout_CheckPlayerUseTargetDist

```
bool Bleedout_CheckPlayerUseTargetDist( entity player, entity useTarget )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_ForceStop"></a>
### Bleedout_ForceStop

```
void Bleedout_ForceStop( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_GetAIMissChance"></a>
### Bleedout_GetAIMissChance

```
float Bleedout_GetAIMissChance( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetBleedoutAttacker"></a>
### Bleedout_GetBleedoutAttacker

```
entity Bleedout_GetBleedoutAttacker( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_GetBleedoutAttackerWeaponEnt"></a>
### Bleedout_GetBleedoutAttackerWeaponEnt

```
entity Bleedout_GetBleedoutAttackerWeaponEnt( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_GetBleedoutDamageInfo"></a>
### Bleedout_GetBleedoutDamageInfo

```
ScriptDamageInfoClone Bleedout_GetBleedoutDamageInfo( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_GetBleedoutDamageSourceId"></a>
### Bleedout_GetBleedoutDamageSourceId

```
int Bleedout_GetBleedoutDamageSourceId( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_GetBleedoutStartTime"></a>
### Bleedout_GetBleedoutStartTime

```
float Bleedout_GetBleedoutStartTime( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_GetBleedoutTime"></a>
### Bleedout_GetBleedoutTime

```
float Bleedout_GetBleedoutTime( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetBleedoutWaypoint"></a>
### Bleedout_GetBleedoutWaypoint

```
entity Bleedout_GetBleedoutWaypoint( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_GetCanForceBleedoutTimeout"></a>
### Bleedout_GetCanForceBleedoutTimeout

```
bool Bleedout_GetCanForceBleedoutTimeout(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- Global function used to figure out if the player is allowed to force die during the bleeding out phase

<a id="Bleedout_GetDeathOnTeamBleedout"></a>
### Bleedout_GetDeathOnTeamBleedout

```
bool Bleedout_GetDeathOnTeamBleedout( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetFirstAidHealPercent"></a>
### Bleedout_GetFirstAidHealPercent

```
float Bleedout_GetFirstAidHealPercent( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetFirstAidTime"></a>
### Bleedout_GetFirstAidTime

```
float Bleedout_GetFirstAidTime( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetFirstAidTimeSelf"></a>
### Bleedout_GetFirstAidTimeSelf

```
float Bleedout_GetFirstAidTimeSelf( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetForceWeaponHolster"></a>
### Bleedout_GetForceWeaponHolster

```
bool Bleedout_GetForceWeaponHolster( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetIsBleedoutDamageBlocked"></a>
### Bleedout_GetIsBleedoutDamageBlocked

```
bool Bleedout_GetIsBleedoutDamageBlocked(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- Do we prevent the player from taking damage during a bleedout

<a id="Bleedout_GetIsBleedoutDeathBlocked"></a>
### Bleedout_GetIsBleedoutDeathBlocked

```
bool Bleedout_GetIsBleedoutDeathBlocked(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- Do we prevent the player from dying during a bleedout ( don't have a bleedout timer )

<a id="Bleedout_GetIsInfiniteSelfResEnabled"></a>
### Bleedout_GetIsInfiniteSelfResEnabled

```
bool Bleedout_GetIsInfiniteSelfResEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- Return whether infinite Self Res is enabled through playlist vars

<a id="Bleedout_GetPlayerBleedoutType"></a>
### Bleedout_GetPlayerBleedoutType

```
int Bleedout_GetPlayerBleedoutType( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetPlayerBleedoutTypeCount"></a>
### Bleedout_GetPlayerBleedoutTypeCount

```
int Bleedout_GetPlayerBleedoutTypeCount(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetRevivingPlayer"></a>
### Bleedout_GetRevivingPlayer

```
entity Bleedout_GetRevivingPlayer( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetSelfResEnabled"></a>
### Bleedout_GetSelfResEnabled

```
bool Bleedout_GetSelfResEnabled( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_GetShouldAlliancePlayerBleedout"></a>
### Bleedout_GetShouldAlliancePlayerBleedout

```
bool Bleedout_GetShouldAlliancePlayerBleedout( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- Return whether we allow a bleedout state even if the player doesn't have squadmates as long as there are other players in the same alliance

<a id="Bleedout_Init"></a>
### Bleedout_Init

```
void Bleedout_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_IsBleedingOut"></a>
### Bleedout_IsBleedingOut

```
bool Bleedout_IsBleedingOut( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_IsBleedoutLogicActive"></a>
### Bleedout_IsBleedoutLogicActive

```
bool Bleedout_IsBleedoutLogicActive(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- Returns whether or not the game is currently using bleedout logic.

<a id="Bleedout_IsPlayerGettingFirstAid"></a>
### Bleedout_IsPlayerGettingFirstAid

```
bool Bleedout_IsPlayerGettingFirstAid( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_IsPlayerGivingFirstAid"></a>
### Bleedout_IsPlayerGivingFirstAid

```
bool Bleedout_IsPlayerGivingFirstAid( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_IsPlayerSelfReviving"></a>
### Bleedout_IsPlayerSelfReviving

```
bool Bleedout_IsPlayerSelfReviving( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_IsReceivingFirstAid"></a>
### Bleedout_IsReceivingFirstAid

```
bool Bleedout_IsReceivingFirstAid( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_IsReviveButtonDown"></a>
### Bleedout_IsReviveButtonDown

```
bool Bleedout_IsReviveButtonDown( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_IsReviverFriendlyToVictim"></a>
### Bleedout_IsReviverFriendlyToVictim

```
bool Bleedout_IsReviverFriendlyToVictim( entity reviver, entity victim )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- Get whether the person trying to revive a victim allowed to

<a id="Bleedout_PlayerCanBeRessed"></a>
### Bleedout_PlayerCanBeRessed

```
bool Bleedout_PlayerCanBeRessed( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_PlayerCanRes"></a>
### Bleedout_PlayerCanRes

```
bool Bleedout_PlayerCanRes( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_PlayerCanSelfRes"></a>
### Bleedout_PlayerCanSelfRes

```
bool Bleedout_PlayerCanSelfRes( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_PlayerDiesFromBleedout"></a>
### Bleedout_PlayerDiesFromBleedout

```
void Bleedout_PlayerDiesFromBleedout( entity teamPlayer )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_PlayerInValidForceBleedoutState"></a>
### Bleedout_PlayerInValidForceBleedoutState

```
bool Bleedout_PlayerInValidForceBleedoutState( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_PlayerInValidSeldResState"></a>
### Bleedout_PlayerInValidSeldResState

```
bool Bleedout_PlayerInValidSeldResState( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_PlayerInValidSelfResState"></a>
### Bleedout_PlayerInValidSelfResState

```
bool Bleedout_PlayerInValidSelfResState( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_ReviveForceStop"></a>
### Bleedout_ReviveForceStop

```
void Bleedout_ReviveForceStop( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_ServerCallback_DisplaySelfResDelayHintForPlayer"></a>
### Bleedout_ServerCallback_DisplaySelfResDelayHintForPlayer

```
void Bleedout_ServerCallback_DisplaySelfResDelayHintForPlayer( float delay )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_SetPlayerBleedoutType"></a>
### Bleedout_SetPlayerBleedoutType

```
void Bleedout_SetPlayerBleedoutType( entity player, int type )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_SetRevivedPlayerHealth"></a>
### Bleedout_SetRevivedPlayerHealth

```
float Bleedout_SetRevivedPlayerHealth( entity reviver, entity target )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_ShouldAIMissBleedingPlayer"></a>
### Bleedout_ShouldAIMissBleedingPlayer

```
bool Bleedout_ShouldAIMissBleedingPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_ShouldAIMissPlayer"></a>
### Bleedout_ShouldAIMissPlayer

```
bool Bleedout_ShouldAIMissPlayer( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bleedout_StartPlayerBleedout"></a>
### Bleedout_StartPlayerBleedout

```
void Bleedout_StartPlayerBleedout( entity player, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="Bleedout_TryToRemoveInfiniteSelfResOnDownedSquad"></a>
### Bleedout_TryToRemoveInfiniteSelfResOnDownedSquad

```
void Bleedout_TryToRemoveInfiniteSelfResOnDownedSquad( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`
- When we are determining if a squad should be eliminated, try to remove self res on the squadmates if we want them to be eliminated even with self res when the whole squad is downed.

<a id="Bleedout_WaitTimeToBleedoutActions"></a>
### Bleedout_WaitTimeToBleedoutActions

```
void Bleedout_WaitTimeToBleedoutActions( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="BleedoutShared_Init"></a>
### BleedoutShared_Init

```
void BleedoutShared_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="BleedoutState_AddCallback_OnPlayerBleedoutStateChanged"></a>
### BleedoutState_AddCallback_OnPlayerBleedoutStateChanged

```
void BleedoutState_AddCallback_OnPlayerBleedoutStateChanged( void functionref( entity, int ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="BleedoutState_GetPlayerBleedoutState"></a>
### BleedoutState_GetPlayerBleedoutState

```
int BleedoutState_GetPlayerBleedoutState( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="BleedoutState_SetPlayerBleedoutState"></a>
### BleedoutState_SetPlayerBleedoutState

```
void BleedoutState_SetPlayerBleedoutState( entity player, int newState )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="Bloodhound_TT_Init"></a>
### Bloodhound_TT_Init

```
void Bloodhound_TT_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="Bloodhound_TT_RegisterNetworking"></a>
### Bloodhound_TT_RegisterNetworking

```
void Bloodhound_TT_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="BOMBARDMENT_EXPLOSION_DEBOUNCE_TIME"></a>
### BOMBARDMENT_EXPLOSION_DEBOUNCE_TIME

```
const float BOMBARDMENT_EXPLOSION_DEBOUNCE_TIME = 12.0
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_bombardment_utility.gnut`

<a id="Bombardment_GetRandomGroundPosInCircle"></a>
### Bombardment_GetRandomGroundPosInCircle

```
vector Bombardment_GetRandomGroundPosInCircle( vector centerOrigin, float radius, float verticalOffset )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`
- Function gets a random point within the given radius of the given point that can be hit from the sky.

<a id="Bombardment_GetRandomGroundPosInRing"></a>
### Bombardment_GetRandomGroundPosInRing

```
vector Bombardment_GetRandomGroundPosInRing( vector centerOrigin, float innerRadius, float outerRadius, float verticalOffset )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`
- Function gets a random point within a ring around a central point that can be hit from the sky given a min and max radius.

<a id="Bombardment_GetWeightedGroundPosInRadius"></a>
### Bombardment_GetWeightedGroundPosInRadius

```
vector Bombardment_GetWeightedGroundPosInRadius( vector idealPos, float xyWeight, float zUpWeight, float zDownWeight, int hull, float radius, float stepDist, int stepCount, int searchDensity )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`
- Given an ideal location, and xy axis weight, a z axis weight, and a hull. This function should return a ground point that can accomidate the hull and be struck from the sky.

<a id="BOMBARDMENT_IMPACT_DEBOUNCE_TIME"></a>
### BOMBARDMENT_IMPACT_DEBOUNCE_TIME

```
const float BOMBARDMENT_IMPACT_DEBOUNCE_TIME = 12.0
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_bombardment_utility.gnut`

<a id="Bombardment_Init"></a>
### Bombardment_Init

```
void Bombardment_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`
- INIT FUNCTION

<a id="Bombardment_MortarAirBurstFocused"></a>
### Bombardment_MortarAirBurstFocused

```
void Bombardment_MortarAirBurstFocused( entity weapon, asset marker, vector gunOrigin, vector targetOrigin, float radius, int density, float delay = 0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`
- This type of bombardment drops a cluster of mortars on a target from a single origin point in a single burst. It is meant to dislodge enemies from elevated positions.

<a id="Bombardment_MortarBarrageCreeping"></a>
### Bombardment_MortarBarrageCreeping

```
void Bombardment_MortarBarrageCreeping( entity weapon, asset markerFx, vector dir, vector gunOrigin, vector targetOrigin, float width, float stepLength, int stepCount, float stepInterval, float delay = 0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`
- This type of bombardment begins at a starting point and progresses in a specified direction bombarding along the given width of a line perpendicular to its direction of advance. It is intended to be used offensively.

<a id="Bombardment_MortarBarrageDetCord"></a>
### Bombardment_MortarBarrageDetCord

```
void Bombardment_MortarBarrageDetCord( entity weapon, asset markerFx, vector dir, vector gunOrigin, vector targetOrigin, float width, float stepLength, int stepCount, float stepInterval, float delay = 0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`

<a id="Bombardment_MortarBarrageFocused"></a>
### Bombardment_MortarBarrageFocused

```
void Bombardment_MortarBarrageFocused( entity weapon, asset marker, vector gunOrigin, vector targetOrigin, float radius, int density, float duration, float delay = 0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`
- This type of bombardment drops concentrated shell fire within the specifed radius of a focal point. It is intended to soften a single position with focused fire.

<a id="BOXING_RING_SCRIPTNAME"></a>
### BOXING_RING_SCRIPTNAME

```
const string BOXING_RING_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="BroadcastCommsActionToTeam"></a>
### BroadcastCommsActionToTeam

```
void BroadcastCommsActionToTeam( entity playerSpeaking, int commsAction, entity subjectEnt, vector subjectPos, int commsFlags, string itemRef )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="BroadcastQuip"></a>
### BroadcastQuip

```
void BroadcastQuip( entity player, ItemFlavor quip )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CalculateLengthOfKillReplay"></a>
### CalculateLengthOfKillReplay

```
float CalculateLengthOfKillReplay( float attackerTimeSinceSpawning )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CalculateReplayDelay"></a>
### CalculateReplayDelay

```
float CalculateReplayDelay( float currentTime, float timeOfDeath, float attackerTimeSinceSpawning )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CanAccessSecretCompartments"></a>
### CanAccessSecretCompartments

```
bool CanAccessSecretCompartments( entity lootBin, entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="CancelCustomUIMusic"></a>
### CancelCustomUIMusic

```
void CancelCustomUIMusic(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="CanyonLandsCausticLore_Init"></a>
### CanyonLandsCausticLore_Init

```
void CanyonLandsCausticLore_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_canyonlands_caustic_lore.nut`

<a id="CanyonlandsStoryEvents_Init"></a>
### CanyonlandsStoryEvents_Init

```
void CanyonlandsStoryEvents_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_canyonlands_story_events.nut`

<a id="CARE_PACKAGE_ANIMATION"></a>
### CARE_PACKAGE_ANIMATION

```
const string CARE_PACKAGE_ANIMATION = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="CASH_STATION_CASH_AWARD"></a>
### CASH_STATION_CASH_AWARD

```
const int CASH_STATION_CASH_AWARD = 30
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CASH_STATION_DEFEND_ICON"></a>
### CASH_STATION_DEFEND_ICON

```
const asset CASH_STATION_DEFEND_ICON = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CASH_STATION_EMITTER_FX"></a>
### CASH_STATION_EMITTER_FX

```
const asset CASH_STATION_EMITTER_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CASH_STATION_MODEL"></a>
### CASH_STATION_MODEL

```
const asset CASH_STATION_MODEL = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CASH_STATION_MODEL_SMALL"></a>
### CASH_STATION_MODEL_SMALL

```
const asset CASH_STATION_MODEL_SMALL = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CASH_STATION_OVERHEAD_ICON"></a>
### CASH_STATION_OVERHEAD_ICON

```
const asset CASH_STATION_OVERHEAD_ICON = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CASH_STATION_SCRIPTNAME"></a>
### CASH_STATION_SCRIPTNAME

```
const string CASH_STATION_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CASH_STATION_SMALL_SCRIPTNAME"></a>
### CASH_STATION_SMALL_SCRIPTNAME

```
const string CASH_STATION_SMALL_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CASH_STATION_TARGETNAME"></a>
### CASH_STATION_TARGETNAME

```
const string CASH_STATION_TARGETNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="CAUSTIC_SPECIAL_CASE_EMOTE_ASSET_PATH"></a>
### CAUSTIC_SPECIAL_CASE_EMOTE_ASSET_PATH

```
const string CAUSTIC_SPECIAL_CASE_EMOTE_ASSET_PATH = " "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_quips.nut`

<a id="Caustic_TT_Init"></a>
### Caustic_TT_Init

```
void Caustic_TT_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="Caustic_TT_RegisterNetworking"></a>
### Caustic_TT_RegisterNetworking

```
void Caustic_TT_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="Caustic_TT_ServerCallback_SetCanistersClosed"></a>
### Caustic_TT_ServerCallback_SetCanistersClosed

```
void Caustic_TT_ServerCallback_SetCanistersClosed(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="Caustic_TT_ServerCallback_SetCanistersOpen"></a>
### Caustic_TT_ServerCallback_SetCanistersOpen

```
void Caustic_TT_ServerCallback_SetCanistersOpen(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="Caustic_TT_ServerCallback_SetSwitchesDisabled"></a>
### Caustic_TT_ServerCallback_SetSwitchesDisabled

```
void Caustic_TT_ServerCallback_SetSwitchesDisabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="Caustic_TT_ServerCallback_SetSwitchesEnabled"></a>
### Caustic_TT_ServerCallback_SetSwitchesEnabled

```
void Caustic_TT_ServerCallback_SetSwitchesEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="Caustic_TT_ServerCallback_ToxicWaterEmitterOff"></a>
### Caustic_TT_ServerCallback_ToxicWaterEmitterOff

```
void Caustic_TT_ServerCallback_ToxicWaterEmitterOff(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="Caustic_TT_ServerCallback_ToxicWaterEmitterOn"></a>
### Caustic_TT_ServerCallback_ToxicWaterEmitterOn

```
void Caustic_TT_ServerCallback_ToxicWaterEmitterOn(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="CausticTT_SetGasFunctionInvertedValue"></a>
### CausticTT_SetGasFunctionInvertedValue

```
void CausticTT_SetGasFunctionInvertedValue( bool val )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="ChangeNestedGladiatorCardOwner"></a>
### ChangeNestedGladiatorCardOwner

```
void ChangeNestedGladiatorCardOwner( NestedGladiatorCardHandle handle, EHI newOwnerEHI, float ornull startTimeOrNull = null, int lifestateOverride = eGladCardLifestateOverride.NONE )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="ChangeNestedGladiatorCardPresentation"></a>
### ChangeNestedGladiatorCardPresentation

```
void ChangeNestedGladiatorCardPresentation( NestedGladiatorCardHandle handle, int presentation )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="CharacterCaptureState"></a>
### CharacterCaptureState

```
struct CharacterCaptureState
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
string key
EHI playerEHI = EHI_null
bool isMoving = false
ItemFlavor& character
ItemFlavor& skin
ItemFlavor ornull frameOrNull
ItemFlavor& stance
ItemFlavor ornull meleeSkin
bool isReady = false
PIPSlotState ornull stancePIPSlotStateOrNull
CaptureRoom ornull captureRoomOrNull = null
int refCount = 0
float startTime = 0.0
void functionref() cleanupSceneFunc
table<OnStancePIPSlotReadyFuncType, bool> onPIPSlotReadyFuncSet
entity model
entity lightingRig
entity camera
array<entity> lights
array<bool> lightDoesShadowsMap
int colorCorrectionLayer = -1
```

<a id="CharacterQuip_GetAliasSubName"></a>
### CharacterQuip_GetAliasSubName

```
string CharacterQuip_GetAliasSubName( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_GetAnim3p"></a>
### CharacterQuip_GetAnim3p

```
string CharacterQuip_GetAnim3p( ItemFlavor quip, ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_GetAnimLoop3p"></a>
### CharacterQuip_GetAnimLoop3p

```
string CharacterQuip_GetAnimLoop3p( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_GetCameraHeightOffset"></a>
### CharacterQuip_GetCameraHeightOffset

```
float CharacterQuip_GetCameraHeightOffset( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_GetCharacterFlavor"></a>
### CharacterQuip_GetCharacterFlavor

```
ItemFlavor ornull CharacterQuip_GetCharacterFlavor( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_GetEffectColor1"></a>
### CharacterQuip_GetEffectColor1

```
vector CharacterQuip_GetEffectColor1( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_GetEffectColor2"></a>
### CharacterQuip_GetEffectColor2

```
vector CharacterQuip_GetEffectColor2( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_GetModelAsset"></a>
### CharacterQuip_GetModelAsset

```
asset CharacterQuip_GetModelAsset( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_GetUseEffectColor2"></a>
### CharacterQuip_GetUseEffectColor2

```
bool CharacterQuip_GetUseEffectColor2( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_IsTheEmpty"></a>
### CharacterQuip_IsTheEmpty

```
bool CharacterQuip_IsTheEmpty( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_SelectWeightedAnimFlourish3p"></a>
### CharacterQuip_SelectWeightedAnimFlourish3p

```
var CharacterQuip_SelectWeightedAnimFlourish3p( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_ShortenTextForCommsMenu"></a>
### CharacterQuip_ShortenTextForCommsMenu

```
string CharacterQuip_ShortenTextForCommsMenu( ItemFlavor flav )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CharacterQuip_UseHoloProjector"></a>
### CharacterQuip_UseHoloProjector

```
bool CharacterQuip_UseHoloProjector( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CHARGE_PYLON_PING_MODEL"></a>
### CHARGE_PYLON_PING_MODEL

```
const asset CHARGE_PYLON_PING_MODEL = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="CHARGE_PYLON_RAISE_TIME"></a>
### CHARGE_PYLON_RAISE_TIME

```
const float CHARGE_PYLON_RAISE_TIME = 210.0
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="ChargePylonData"></a>
### ChargePylonData

```
struct ChargePylonData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

```
entity trigger
entity mover
entity button
entity batteryProp
entity pingProp
vector fullPosition
vector emptyPosition
array< entity > playersInTrigger
int newState = eChargePylonStates.CHARGED
int curState = eChargePylonStates.INVALID
int prevState = eChargePylonStates.INVALID
float stateChangeTime
bool stateChanged
int realm = -1
int interRealmId
array< Point > giveChargeFXTargets
array< vector > rechargeFXTargets
array< entity > fxEntsForCleanup
array< entity > fxEntsForCleanup_Charging
table< string, array<vector> > audioForCleanup
table<string, array<entity> > ambientGenerics
```

<a id="ChargePylons_Init"></a>
### ChargePylons_Init

```
void ChargePylons_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="CheckForAndTrySetEliminationModeWinner"></a>
### CheckForAndTrySetEliminationModeWinner

```
bool CheckForAndTrySetEliminationModeWinner(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="CheckForEmptyTeamVictory"></a>
### CheckForEmptyTeamVictory

```
bool CheckForEmptyTeamVictory(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CheckMap"></a>
### CheckMap

```
void CheckMap(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="CheckPlayerCanEmote"></a>
### CheckPlayerCanEmote

```
int CheckPlayerCanEmote( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="CheckRampartTTMuralLegends"></a>
### CheckRampartTTMuralLegends

```
bool CheckRampartTTMuralLegends( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="CHEVREX_AIRDROP_SKIN_INDEX"></a>
### CHEVREX_AIRDROP_SKIN_INDEX

```
const int CHEVREX_AIRDROP_SKIN_INDEX = 2
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrops.gnut`
- Special Chevrex skin for Care Packages, will also display a custom holo effect on top of the package when used

<a id="CL_EnemyPOI_Set_Wp_Size"></a>
### CL_EnemyPOI_Set_Wp_Size

```
void CL_EnemyPOI_Set_Wp_Size( entity wp )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_poiplayerspawning.nut`

<a id="CL_LootBinOpening"></a>
### CL_LootBinOpening

```
void CL_LootBinOpening( entity lootBin, int sequenceType )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="CL_POISpawn_LandingMarkers_Destroy"></a>
### CL_POISpawn_LandingMarkers_Destroy

```
void CL_POISpawn_LandingMarkers_Destroy(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_poiplayerspawning.nut`

<a id="CL_Requeue_Init"></a>
### CL_Requeue_Init

```
void CL_Requeue_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="CL_Requeue_IsAnyPartyMemberAboveSoloRequiredTier"></a>
### CL_Requeue_IsAnyPartyMemberAboveSoloRequiredTier

```
bool CL_Requeue_IsAnyPartyMemberAboveSoloRequiredTier(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="CL_Staging_Area_EE_Init"></a>
### CL_Staging_Area_EE_Init

```
void CL_Staging_Area_EE_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/cl_staging_area_ee.gnut`

<a id="ClBloodhound_TT_Init"></a>
### ClBloodhound_TT_Init

```
void ClBloodhound_TT_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="ClCanyonLandsCausticLore_Init"></a>
### ClCanyonLandsCausticLore_Init

```
void ClCanyonLandsCausticLore_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_canyonlands_caustic_lore.nut`

<a id="ClCanyonlandsStoryEvents_Init"></a>
### ClCanyonlandsStoryEvents_Init

```
void ClCanyonlandsStoryEvents_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_canyonlands_story_events.nut`

<a id="ClCommonStoryEvents_Init"></a>
### ClCommonStoryEvents_Init

```
void ClCommonStoryEvents_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_common_story_events.nut`

<a id="ClCryptoTVsInit"></a>
### ClCryptoTVsInit

```
void ClCryptoTVsInit(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="ClCryptoUndergroundScreens_Init"></a>
### ClCryptoUndergroundScreens_Init

```
void ClCryptoUndergroundScreens_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crypto_underground_screens.nut`

<a id="CleanupFriendlyEnemySkydiveTrailFXForPlayer"></a>
### CleanupFriendlyEnemySkydiveTrailFXForPlayer

```
void CleanupFriendlyEnemySkydiveTrailFXForPlayer( entity skyDivingPlayer, string parameter )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="CleanUpMarkedEntsOnRoundStart"></a>
### CleanUpMarkedEntsOnRoundStart

```
void CleanUpMarkedEntsOnRoundStart(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="CleanupNestedGladiatorCard"></a>
### CleanupNestedGladiatorCard

```
void CleanupNestedGladiatorCard( NestedGladiatorCardHandle handle )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="ClearBurnRewardsOnPlayingEnter"></a>
### ClearBurnRewardsOnPlayingEnter

```
bool ClearBurnRewardsOnPlayingEnter(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ClearEntInUseOnDestroy"></a>
### ClearEntInUseOnDestroy

```
void ClearEntInUseOnDestroy( entity dropPoint, entity dropPod )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ClearLastAttacker"></a>
### ClearLastAttacker

```
void ClearLastAttacker( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ClearMatchPINData"></a>
### ClearMatchPINData

```
void ClearMatchPINData(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="ClearPlayer"></a>
### ClearPlayer

```
void ClearPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ClearPlayerEliminated"></a>
### ClearPlayerEliminated

```
void ClearPlayerEliminated( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ClearPlayers"></a>
### ClearPlayers

```
void ClearPlayers(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ClearRespawnAvailable"></a>
### ClearRespawnAvailable

```
void ClearRespawnAvailable( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ClearRoundWinningKillReplayEntities"></a>
### ClearRoundWinningKillReplayEntities

```
void ClearRoundWinningKillReplayEntities(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ClearTeamEliminationProtection"></a>
### ClearTeamEliminationProtection

```
void ClearTeamEliminationProtection(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ClearTitanTimersOnPlayingEnter"></a>
### ClearTitanTimersOnPlayingEnter

```
bool ClearTitanTimersOnPlayingEnter(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ClearWeapons"></a>
### ClearWeapons

```
void ClearWeapons(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ClientCallback_ActivationEmote"></a>
### ClientCallback_ActivationEmote

```
void ClientCallback_ActivationEmote( entity player, bool isStart )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ClientCallback_BloodTT_StoryPropDialogueAborted"></a>
### ClientCallback_BloodTT_StoryPropDialogueAborted

```
void ClientCallback_BloodTT_StoryPropDialogueAborted( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="ClientCallback_BroadcastFavoredQuip"></a>
### ClientCallback_BroadcastFavoredQuip

```
void ClientCallback_BroadcastFavoredQuip( entity player, int quip )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="ClientCallback_BroadcastQuip"></a>
### ClientCallback_BroadcastQuip

```
void ClientCallback_BroadcastQuip( entity player, int quipGUID )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="ClientCallback_ClearMatchPreferenceFlag"></a>
### ClientCallback_ClearMatchPreferenceFlag

```
void ClientCallback_ClearMatchPreferenceFlag( entity player, int flag )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_preferences.gnut`

<a id="ClientCallback_ClientStatus"></a>
### ClientCallback_ClientStatus

```
void ClientCallback_ClientStatus( entity player, bool partyMember )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="ClientCallback_ClosedCraftingMenu"></a>
### ClientCallback_ClosedCraftingMenu

```
void ClientCallback_ClosedCraftingMenu( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ClientCallback_CloseVendingMachine"></a>
### ClientCallback_CloseVendingMachine

```
void ClientCallback_CloseVendingMachine( entity player, entity grabber )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="ClientCallback_Crafting_Notify_Teammates_On_Obit"></a>
### ClientCallback_Crafting_Notify_Teammates_On_Obit

```
void ClientCallback_Crafting_Notify_Teammates_On_Obit( entity player, int notifyType, int mats, int itemIndex, int evoTierParm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ClientCallback_GetModelBounds"></a>
### ClientCallback_GetModelBounds

```
void ClientCallback_GetModelBounds( entity player, int assetType, int itemFlavorGuid )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_art_outsource_tool.nut`

<a id="ClientCallback_InitializeCraftingAtWorkbench"></a>
### ClientCallback_InitializeCraftingAtWorkbench

```
void ClientCallback_InitializeCraftingAtWorkbench( entity player, int craftingIndex )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ClientCallback_OpenVendingMachine"></a>
### ClientCallback_OpenVendingMachine

```
void ClientCallback_OpenVendingMachine( entity player, entity grabber )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="ClientCallback_PingNearestRespawn"></a>
### ClientCallback_PingNearestRespawn

```
void ClientCallback_PingNearestRespawn( entity player, vector org )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ClientCallback_PlayerPerformPodiumScreenEmote"></a>
### ClientCallback_PlayerPerformPodiumScreenEmote

```
void ClientCallback_PlayerPerformPodiumScreenEmote( entity player, int emoteGUID )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ClientCallback_PlayerPerformPodiumScreenFlourish"></a>
### ClientCallback_PlayerPerformPodiumScreenFlourish

```
void ClientCallback_PlayerPerformPodiumScreenFlourish( entity callingPlayer, int performingPlayerEHI )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ClientCallback_PromptPingLootMarvin"></a>
### ClientCallback_PromptPingLootMarvin

```
void ClientCallback_PromptPingLootMarvin( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="ClientCallback_Quickchat"></a>
### ClientCallback_Quickchat

```
void ClientCallback_Quickchat( entity player, int index, int commFlags )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ClientCallback_Quickchat_UI"></a>
### ClientCallback_Quickchat_UI

```
void ClientCallback_Quickchat_UI( entity player, int index, int commFlags, int equipSlotType )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ClientCallback_QuickchatSubject_Player"></a>
### ClientCallback_QuickchatSubject_Player

```
void ClientCallback_QuickchatSubject_Player( entity player, int index, int commFlags, entity subject )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ClientCallback_RequestEmote"></a>
### ClientCallback_RequestEmote

```
void ClientCallback_RequestEmote( entity player, int flavorGUID )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ClientCallback_RequestStopEmote"></a>
### ClientCallback_RequestStopEmote

```
void ClientCallback_RequestStopEmote( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ClientCallback_SetMatchPreferenceFlag"></a>
### ClientCallback_SetMatchPreferenceFlag

```
void ClientCallback_SetMatchPreferenceFlag( entity player, int flag )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_preferences.gnut`

<a id="ClientCallback_SetProceedToFiringRange"></a>
### ClientCallback_SetProceedToFiringRange

```
void ClientCallback_SetProceedToFiringRange( entity player, bool proceed )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="ClientCallback_SetSelectedHealthPickupType"></a>
### ClientCallback_SetSelectedHealthPickupType

```
void ClientCallback_SetSelectedHealthPickupType( entity player, int healthPickupType )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="ClientCallback_SkipDeathCam"></a>
### ClientCallback_SkipDeathCam

```
void ClientCallback_SkipDeathCam( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="ClientCallback_SquadRequeueOptIn"></a>
### ClientCallback_SquadRequeueOptIn

```
void ClientCallback_SquadRequeueOptIn( entity optInPlayer, entity partyLeader )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="ClientCallback_SquadRequeueOptOut"></a>
### ClientCallback_SquadRequeueOptOut

```
void ClientCallback_SquadRequeueOptOut( entity optOutPlayer )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="ClientCallback_ThrowProjector"></a>
### ClientCallback_ThrowProjector

```
void ClientCallback_ThrowProjector( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_emote_projector.nut`

<a id="ClientCallback_TrainingUsedCommsMenu"></a>
### ClientCallback_TrainingUsedCommsMenu

```
void ClientCallback_TrainingUsedCommsMenu( entity player, int type )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="ClientCodeCallback_GetArtifactViewmodelDataForWeapon"></a>
### ClientCodeCallback_GetArtifactViewmodelDataForWeapon

```
ArtifactViewmodelData ornull ClientCodeCallback_GetArtifactViewmodelDataForWeapon( entity weapon )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ClientCodeCallback_GetPlayerThreatLevel"></a>
### ClientCodeCallback_GetPlayerThreatLevel

```
float ClientCodeCallback_GetPlayerThreatLevel( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ClientCodeCallback_OnLootRollerTierChanged"></a>
### ClientCodeCallback_OnLootRollerTierChanged

```
void ClientCodeCallback_OnLootRollerTierChanged( entity roller, int tier, bool hasVaultKey )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="ClientCodeCallback_OnSkydiveStateChanged"></a>
### ClientCodeCallback_OnSkydiveStateChanged

```
void ClientCodeCallback_OnSkydiveStateChanged( entity skyDivingPlayer )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="ClientCodeCallback_OpenChatWheel"></a>
### ClientCodeCallback_OpenChatWheel

```
void ClientCodeCallback_OpenChatWheel(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="ClientToServer_CancelBannerPickupAnim"></a>
### ClientToServer_CancelBannerPickupAnim

```
void ClientToServer_CancelBannerPickupAnim( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ClientToServer_FiringRange_MenuIsOff"></a>
### ClientToServer_FiringRange_MenuIsOff

```
void ClientToServer_FiringRange_MenuIsOff( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="ClientToServer_FiringRange_MenuIsOn"></a>
### ClientToServer_FiringRange_MenuIsOn

```
void ClientToServer_FiringRange_MenuIsOn( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="ClientToServer_FiringRange_ResetHealthOnSameCharacterSelect"></a>
### ClientToServer_FiringRange_ResetHealthOnSameCharacterSelect

```
void ClientToServer_FiringRange_ResetHealthOnSameCharacterSelect( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="ClientToServer_FiringRange_StopValkPassive"></a>
### ClientToServer_FiringRange_StopValkPassive

```
void ClientToServer_FiringRange_StopValkPassive( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="ClientToServer_GladCardPlayerReset"></a>
### ClientToServer_GladCardPlayerReset

```
void ClientToServer_GladCardPlayerReset( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ClientToUi_SetUpgradeSelectionOpen"></a>
### ClientToUi_SetUpgradeSelectionOpen

```
void ClientToUi_SetUpgradeSelectionOpen( bool open )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="ClInitPathTTRingTVEntities"></a>
### ClInitPathTTRingTVEntities

```
void ClInitPathTTRingTVEntities(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="ClMirageVoyage_Init"></a>
### ClMirageVoyage_Init

```
void ClMirageVoyage_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_mirage_voyage.nut`

<a id="ClockupGadgetPicker_ApplyEndorsementNagSkin"></a>
### ClockupGadgetPicker_ApplyEndorsementNagSkin

```
void ClockupGadgetPicker_ApplyEndorsementNagSkin( var rui )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="ClockUpGadgetPicker_Open"></a>
### ClockUpGadgetPicker_Open

```
void ClockUpGadgetPicker_Open(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="ClOlympusStoryEvents_Init"></a>
### ClOlympusStoryEvents_Init

```
void ClOlympusStoryEvents_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_olympus_story_events.nut`

<a id="CLoot2_Get_SpawnedWeaponData"></a>
### CLoot2_Get_SpawnedWeaponData

```
array< LootData > CLoot2_Get_SpawnedWeaponData(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CLootV2_Create_AllWeapons_ForRealm"></a>
### CLootV2_Create_AllWeapons_ForRealm

```
void CLootV2_Create_AllWeapons_ForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CLootV2_InitLootInfo"></a>
### CLootV2_InitLootInfo

```
void CLootV2_InitLootInfo(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="ClRequeue_OptIn"></a>
### ClRequeue_OptIn

```
bool ClRequeue_OptIn( int optInChoice )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="ClRisingWalls_Init"></a>
### ClRisingWalls_Init

```
void ClRisingWalls_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_rising_walls.nut`

<a id="ClSquadRequeue_RegisterNetworkFunctions"></a>
### ClSquadRequeue_RegisterNetworkFunctions

```
void ClSquadRequeue_RegisterNetworkFunctions(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="CodeCallback_BotPlaybackStart"></a>
### CodeCallback_BotPlaybackStart

```
void CodeCallback_BotPlaybackStart( entity bot )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="CodeCallback_BotRecordStart"></a>
### CodeCallback_BotRecordStart

```
void CodeCallback_BotRecordStart( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="CodeCallback_DamagePlayerOrNPC"></a>
### CodeCallback_DamagePlayerOrNPC

```
void CodeCallback_DamagePlayerOrNPC( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sv_mod_events.gnut`
- The game takes the shield share out of the damage inside the callback and lands the rest on health after it, so the total is the shield lost plus what is left.

<a id="CodeCallback_FinalizePersistentData"></a>
### CodeCallback_FinalizePersistentData

```
void CodeCallback_FinalizePersistentData( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="CodeCallback_ForceAIMissPlayer"></a>
### CodeCallback_ForceAIMissPlayer

```
bool CodeCallback_ForceAIMissPlayer( entity npc, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_GamerulesThink"></a>
### CodeCallback_GamerulesThink

```
void CodeCallback_GamerulesThink(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="CodeCallback_GetBestObserverTarget"></a>
### CodeCallback_GetBestObserverTarget

```
entity CodeCallback_GetBestObserverTarget( entity observer, bool reverse )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CodeCallback_GetBleedoutAttacker"></a>
### CodeCallback_GetBleedoutAttacker

```
entity CodeCallback_GetBleedoutAttacker( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="CodeCallback_GetBleedoutAttackerWeapon"></a>
### CodeCallback_GetBleedoutAttackerWeapon

```
entity CodeCallback_GetBleedoutAttackerWeapon( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="CodeCallback_GetNPCChanceToHit"></a>
### CodeCallback_GetNPCChanceToHit

```
float CodeCallback_GetNPCChanceToHit( entity npc, entity target )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_GetWarpEntrances"></a>
### CodeCallback_GetWarpEntrances

```
array< int > CodeCallback_GetWarpEntrances(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="CodeCallback_GetWeaponDamageSourceId"></a>
### CodeCallback_GetWeaponDamageSourceId

```
int CodeCallback_GetWeaponDamageSourceId( entity weapon )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CodeCallback_GravityCannonLaunch"></a>
### CodeCallback_GravityCannonLaunch

```
void CodeCallback_GravityCannonLaunch( entity trigger, int numLaunched )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="CodeCallback_Init"></a>
### CodeCallback_Init

```
void CodeCallback_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_IsSaveGameSafeToCommit"></a>
### CodeCallback_IsSaveGameSafeToCommit

```
bool CodeCallback_IsSaveGameSafeToCommit(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_MatchIsOver"></a>
### CodeCallback_MatchIsOver

```
void CodeCallback_MatchIsOver(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_changemap.nut`

<a id="CodeCallback_OnClientConnectionCompleted"></a>
### CodeCallback_OnClientConnectionCompleted

```
void CodeCallback_OnClientConnectionCompleted( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`
- playerconnected

<a id="CodeCallback_OnClientConnectionLost"></a>
### CodeCallback_OnClientConnectionLost

```
void CodeCallback_OnClientConnectionLost( entity player, string reason )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnClientConnectionRestored"></a>
### CodeCallback_OnClientConnectionRestored

```
void CodeCallback_OnClientConnectionRestored( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnClientConnectionStarted"></a>
### CodeCallback_OnClientConnectionStarted

```
void CodeCallback_OnClientConnectionStarted( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnClientDisconnected"></a>
### CodeCallback_OnClientDisconnected

```
void CodeCallback_OnClientDisconnected( entity player, string reason )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnClientReloadConnectionCompleted"></a>
### CodeCallback_OnClientReloadConnectionCompleted

```
void CodeCallback_OnClientReloadConnectionCompleted( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`
- playerconnected Reload NOTE: When client player connects to a save game, these get called, NOT the OnClientConnectionCompleted callbacks

<a id="CodeCallback_OnEntityDestroyed"></a>
### CodeCallback_OnEntityDestroyed

```
void CodeCallback_OnEntityDestroyed( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CodeCallback_OnGravityLiftEject"></a>
### CodeCallback_OnGravityLiftEject

```
void CodeCallback_OnGravityLiftEject( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="CodeCallback_OnLoadSaveGame"></a>
### CodeCallback_OnLoadSaveGame

```
void CodeCallback_OnLoadSaveGame(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnNPCKilled"></a>
### CodeCallback_OnNPCKilled

```
void CodeCallback_OnNPCKilled( entity npc, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CodeCallback_OnPhysicsAutoDisable"></a>
### CodeCallback_OnPhysicsAutoDisable

```
void CodeCallback_OnPhysicsAutoDisable( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_OnPlayerForfeit"></a>
### CodeCallback_OnPlayerForfeit

```
void CodeCallback_OnPlayerForfeit( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnPlayerGrappled"></a>
### CodeCallback_OnPlayerGrappled

```
void CodeCallback_OnPlayerGrappled( entity player, entity victim )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_OnPlayerKilled"></a>
### CodeCallback_OnPlayerKilled

```
void CodeCallback_OnPlayerKilled( entity player, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnPlayerRespawned"></a>
### CodeCallback_OnPlayerRespawned

```
void CodeCallback_OnPlayerRespawned( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnPrecache"></a>
### CodeCallback_OnPrecache

```
void CodeCallback_OnPrecache(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CodeCallback_OnProjectileGrappled"></a>
### CodeCallback_OnProjectileGrappled

```
void CodeCallback_OnProjectileGrappled( entity player, entity projectile )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_OnReactToDangerousArea"></a>
### CodeCallback_OnReactToDangerousArea

```
void CodeCallback_OnReactToDangerousArea( entity npc, int attackerTeam )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_OnSavedSaveGame"></a>
### CodeCallback_OnSavedSaveGame

```
void CodeCallback_OnSavedSaveGame( bool saved )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_OnTooManyNPCs"></a>
### CodeCallback_OnTooManyNPCs

```
void CodeCallback_OnTooManyNPCs(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_OnTouchHealthKit"></a>
### CodeCallback_OnTouchHealthKit

```
bool CodeCallback_OnTouchHealthKit( entity player, entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_PlayerHasBeenConnectedForDuration"></a>
### CodeCallback_PlayerHasBeenConnectedForDuration

```
void CodeCallback_PlayerHasBeenConnectedForDuration( entity player, float durationInSeconds )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="CodeCallback_PlayerRankedPeriodScoreChanged"></a>
### CodeCallback_PlayerRankedPeriodScoreChanged

```
void CodeCallback_PlayerRankedPeriodScoreChanged( entity player, int rankedMode, string rankedPeriodName, int rankScore, int rankPos, bool isPeriodEnd )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_PlayerRankedPosFound"></a>
### CodeCallback_PlayerRankedPosFound

```
void CodeCallback_PlayerRankedPosFound( entity player, string rankedPeriodName, int rankPos )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallback_PlayerRankedResultReported"></a>
### CodeCallback_PlayerRankedResultReported

```
void CodeCallback_PlayerRankedResultReported( entity player, int rankScoreFinal, float mmrDelta )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="CodeCallBack_ShouldTriggerSniperCam"></a>
### CodeCallBack_ShouldTriggerSniperCam

```
bool CodeCallBack_ShouldTriggerSniperCam( var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`
- This only handles damage events. Whizbys can still cause snipercam to trigger without passing through this check.

<a id="CodeCallback_SpawnpointDebugText"></a>
### CodeCallback_SpawnpointDebugText

```
array<array> CodeCallback_SpawnpointDebugText( entity spawnPoint, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="CodeCallback_ThreatDetection_OnNewSource"></a>
### CodeCallback_ThreatDetection_OnNewSource

```
void CodeCallback_ThreatDetection_OnNewSource( entity player, int threatType, int threatFlags, int newThreatState, int oldThreatState )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="CodeCallback_ThreatDetection_OnSourcesCeased"></a>
### CodeCallback_ThreatDetection_OnSourcesCeased

```
void CodeCallback_ThreatDetection_OnSourcesCeased( entity player, int threatType, int threatFlags, int newThreatState, int oldThreatState )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="CodeCallback_ThreatDetection_OnStateChange"></a>
### CodeCallback_ThreatDetection_OnStateChange

```
void CodeCallback_ThreatDetection_OnStateChange( entity player, int threatType, int threatFlags, int newThreatState, int oldThreatState )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="CodeCallback_WeaponFireInCloak"></a>
### CodeCallback_WeaponFireInCloak

```
void CodeCallback_WeaponFireInCloak( entity player, entity firedWeapon )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CombatRange_Init"></a>
### CombatRange_Init

```
void CombatRange_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="CommonStoryEvents_Init"></a>
### CommonStoryEvents_Init

```
void CommonStoryEvents_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_common_story_events.nut`

<a id="CommsAction"></a>
### CommsAction

```
struct CommsAction
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_quickchat.gnut`

```
int index
string menuText
string shortText
string chatText
array<string> attachmentPoints
string aliasSubname
bool hasCalm
bool hasCalmFar
bool hasUrgent
bool hasUrgentFar
string subEvent
string flavorEvent
asset defaultIcon
asset pingAsset
bool hasForcedTempVoice
```

<a id="CommsMenu_CanUseMenu"></a>
### CommsMenu_CanUseMenu

```
bool CommsMenu_CanUseMenu( entity player, int menuType = eChatPage.DEFAULT )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_ExecuteSelection"></a>
### CommsMenu_ExecuteSelection

```
bool CommsMenu_ExecuteSelection( int wheelInputType )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_ExecuteSelectionIfValid"></a>
### CommsMenu_ExecuteSelectionIfValid

```
void CommsMenu_ExecuteSelectionIfValid( entity player, int requiredCommsMenuStyle )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_GetCurrentCommsMenu"></a>
### CommsMenu_GetCurrentCommsMenu

```
int CommsMenu_GetCurrentCommsMenu(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_GetMenuForNewPing"></a>
### CommsMenu_GetMenuForNewPing

```
int CommsMenu_GetMenuForNewPing( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_GetMenuRui"></a>
### CommsMenu_GetMenuRui

```
var CommsMenu_GetMenuRui(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_HandleKeyInput"></a>
### CommsMenu_HandleKeyInput

```
bool CommsMenu_HandleKeyInput( int key )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_HasValidSelection"></a>
### CommsMenu_HasValidSelection

```
bool CommsMenu_HasValidSelection(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_OpenMenuForNewPing"></a>
### CommsMenu_OpenMenuForNewPing

```
void CommsMenu_OpenMenuForNewPing( entity player, vector targetPos )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_OpenMenuForPingReply"></a>
### CommsMenu_OpenMenuForPingReply

```
void CommsMenu_OpenMenuForPingReply( entity player, entity wp )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_OpenMenuTo"></a>
### CommsMenu_OpenMenuTo

```
void CommsMenu_OpenMenuTo( entity player, int chatPage, int commsMenuStyle, bool debounce = true )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_RefreshData"></a>
### CommsMenu_RefreshData

```
void CommsMenu_RefreshData(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_SetCurrentChoiceForCrafting"></a>
### CommsMenu_SetCurrentChoiceForCrafting

```
void CommsMenu_SetCurrentChoiceForCrafting( int choice )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsMenu_Shutdown"></a>
### CommsMenu_Shutdown

```
void CommsMenu_Shutdown( bool makeSound )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="CommsOptions"></a>
### CommsOptions

```
struct CommsOptions
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_quickchat.gnut`

```
bool isFirstPerson
bool isFar
bool isUrgent
bool pauseQueue
```

<a id="ConnectionRestored_ShowDeathScreen"></a>
### ConnectionRestored_ShowDeathScreen

```
void ConnectionRestored_ShowDeathScreen( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="ConsolidatedLoot_Create_FiringRange_WeaponsAndLoot_ForRealm"></a>
### ConsolidatedLoot_Create_FiringRange_WeaponsAndLoot_ForRealm

```
void ConsolidatedLoot_Create_FiringRange_WeaponsAndLoot_ForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CONTROL_GUN_RACK_CLASS_NAME"></a>
### CONTROL_GUN_RACK_CLASS_NAME

```
const string CONTROL_GUN_RACK_CLASS_NAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_control_gun_racks.nut`

<a id="CONTROLGUNRACKPANEL_CLASS_NAME"></a>
### CONTROLGUNRACKPANEL_CLASS_NAME

```
const string CONTROLGUNRACKPANEL_CLASS_NAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_control_gun_rack_panels.nut`

<a id="CONTROLGUNRACKPANEL_MODEL"></a>
### CONTROLGUNRACKPANEL_MODEL

```
const asset CONTROLGUNRACKPANEL_MODEL = $" "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_control_gun_rack_panels.nut`

<a id="ControlGunRackPanels_Init"></a>
### ControlGunRackPanels_Init

```
void ControlGunRackPanels_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_control_gun_rack_panels.nut`

<a id="ControlGunRacks_GetAllUniqueGunRackGroups"></a>
### ControlGunRacks_GetAllUniqueGunRackGroups

```
array<int> ControlGunRacks_GetAllUniqueGunRackGroups(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_control_gun_racks.nut`
- Return an array of all the unique gun rack groups

<a id="ControlGunRacks_GetCoolDownDuration"></a>
### ControlGunRacks_GetCoolDownDuration

```
float ControlGunRacks_GetCoolDownDuration(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_control_gun_racks.nut`

<a id="ControlGunRacks_GetPickupGracePeriodDuration"></a>
### ControlGunRacks_GetPickupGracePeriodDuration

```
float ControlGunRacks_GetPickupGracePeriodDuration(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_control_gun_racks.nut`

<a id="ControlGunRacks_Init"></a>
### ControlGunRacks_Init

```
void ControlGunRacks_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_control_gun_racks.nut`

<a id="ControlGunRacks_ResetGunRackLootOnAllGunRacksInGroup"></a>
### ControlGunRacks_ResetGunRackLootOnAllGunRacksInGroup

```
void ControlGunRacks_ResetGunRackLootOnAllGunRacksInGroup( int gunRackGroup, entity triggeringPlayer, array<string> customWeaponRefs = [] )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_control_gun_racks.nut`
- Turn off all the gun racks in the group and then respawn loot on them

<a id="ControlGunRacks_SetLootTierForGunRackGroup"></a>
### ControlGunRacks_SetLootTierForGunRackGroup

```
void ControlGunRacks_SetLootTierForGunRackGroup( int gunRackGroup, int tier )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_control_gun_racks.nut`
- Set the current Loot Tier of this gun rack group

<a id="CosmeticSet"></a>
### CosmeticSet

```
struct CosmeticSet
```
- kind script; VM CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

```
array<CosmeticSetItem> items
bool isBaseItem
bool isRequired
bool isRecolor
ItemFlavor ornull addon
```

<a id="CosmeticSet_AreBaseItemsOwned"></a>
### CosmeticSet_AreBaseItemsOwned

```
bool CosmeticSet_AreBaseItemsOwned( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_DoesItemHaveDropdownCategory"></a>
### CosmeticSet_DoesItemHaveDropdownCategory

```
bool CosmeticSet_DoesItemHaveDropdownCategory( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_DoesItemTypeSupportCosmeticSets"></a>
### CosmeticSet_DoesItemTypeSupportCosmeticSets

```
bool CosmeticSet_DoesItemTypeSupportCosmeticSets( int itemType )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetActiveCollectionEventFromReward"></a>
### CosmeticSet_GetActiveCollectionEventFromReward

```
ItemFlavor ornull CosmeticSet_GetActiveCollectionEventFromReward( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetActiveMilestoneEventFromReward"></a>
### CosmeticSet_GetActiveMilestoneEventFromReward

```
ItemFlavor ornull CosmeticSet_GetActiveMilestoneEventFromReward( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetActiveStoreOnlyMilestoneEventFromReward"></a>
### CosmeticSet_GetActiveStoreOnlyMilestoneEventFromReward

```
ItemFlavor ornull CosmeticSet_GetActiveStoreOnlyMilestoneEventFromReward( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetBaseItems"></a>
### CosmeticSet_GetBaseItems

```
array< ItemFlavor > CosmeticSet_GetBaseItems( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetCosmeticSetBundleItems"></a>
### CosmeticSet_GetCosmeticSetBundleItems

```
array< ItemFlavor > CosmeticSet_GetCosmeticSetBundleItems( CosmeticSet set )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetCosmeticSetBundles"></a>
### CosmeticSet_GetCosmeticSetBundles

```
array< CosmeticSet > CosmeticSet_GetCosmeticSetBundles( ItemFlavor item, bool includeRecolors = false )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetCosmeticSetItems"></a>
### CosmeticSet_GetCosmeticSetItems

```
array< ItemFlavor > CosmeticSet_GetCosmeticSetItems( ItemFlavor item, bool includeRecolors = false )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetFirstUnownedSetItem"></a>
### CosmeticSet_GetFirstUnownedSetItem

```
ItemFlavor ornull CosmeticSet_GetFirstUnownedSetItem( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetItemsOfType"></a>
### CosmeticSet_GetItemsOfType

```
array< ItemFlavor > CosmeticSet_GetItemsOfType( ItemFlavor item, int itemType )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetLastSetItems"></a>
### CosmeticSet_GetLastSetItems

```
array< ItemFlavor > CosmeticSet_GetLastSetItems( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetLinkedItems"></a>
### CosmeticSet_GetLinkedItems

```
array< ItemFlavor > CosmeticSet_GetLinkedItems( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetOfferLocation"></a>
### CosmeticSet_GetOfferLocation

```
string CosmeticSet_GetOfferLocation( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetPreviousSetItems"></a>
### CosmeticSet_GetPreviousSetItems

```
array< ItemFlavor > CosmeticSet_GetPreviousSetItems( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetRecolorBundles"></a>
### CosmeticSet_GetRecolorBundles

```
array< CosmeticSet > CosmeticSet_GetRecolorBundles( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetRecolorIndex"></a>
### CosmeticSet_GetRecolorIndex

```
int CosmeticSet_GetRecolorIndex( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetRecolors"></a>
### CosmeticSet_GetRecolors

```
array< ItemFlavor > CosmeticSet_GetRecolors( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetSetItemIndex"></a>
### CosmeticSet_GetSetItemIndex

```
int CosmeticSet_GetSetItemIndex( ItemFlavor item, bool includeRecolors = false )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetStoreImage"></a>
### CosmeticSet_GetStoreImage

```
asset CosmeticSet_GetStoreImage( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_GetStoreTileVideo"></a>
### CosmeticSet_GetStoreTileVideo

```
asset CosmeticSet_GetStoreTileVideo( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_HasAllPreviousItems"></a>
### CosmeticSet_HasAllPreviousItems

```
bool CosmeticSet_HasAllPreviousItems( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsBaseItem"></a>
### CosmeticSet_IsBaseItem

```
bool CosmeticSet_IsBaseItem( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsLinkedItem"></a>
### CosmeticSet_IsLinkedItem

```
bool CosmeticSet_IsLinkedItem( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsOneOfManyOwnershipOfASetItem"></a>
### CosmeticSet_IsOneOfManyOwnershipOfASetItem

```
bool CosmeticSet_IsOneOfManyOwnershipOfASetItem( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsRecolor"></a>
### CosmeticSet_IsRecolor

```
bool CosmeticSet_IsRecolor( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsRewardForActiveCollectionEvent"></a>
### CosmeticSet_IsRewardForActiveCollectionEvent

```
bool CosmeticSet_IsRewardForActiveCollectionEvent( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsRewardForActiveMilestoneEvent"></a>
### CosmeticSet_IsRewardForActiveMilestoneEvent

```
bool CosmeticSet_IsRewardForActiveMilestoneEvent( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsRewardForActiveStoreOnlyMilestoneEvent"></a>
### CosmeticSet_IsRewardForActiveStoreOnlyMilestoneEvent

```
bool CosmeticSet_IsRewardForActiveStoreOnlyMilestoneEvent( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsRewardForAnyActiveEvent"></a>
### CosmeticSet_IsRewardForAnyActiveEvent

```
bool CosmeticSet_IsRewardForAnyActiveEvent( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSet_IsRewardForMilestoneEventWithWishlistEnabled"></a>
### CosmeticSet_IsRewardForMilestoneEventWithWishlistEnabled

```
bool CosmeticSet_IsRewardForMilestoneEventWithWishlistEnabled( ItemFlavor item )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="CosmeticSetData"></a>
### CosmeticSetData

```
struct CosmeticSetData
```
- kind script; VM CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

```
array< CosmeticSet > sets
```

<a id="CosmeticSetItem"></a>
### CosmeticSetItem

```
struct CosmeticSetItem
```
- kind script; VM CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

```
ItemFlavor& flavor
bool isLinked
```

<a id="CountTeammatesWaitingToBeRespawned"></a>
### CountTeammatesWaitingToBeRespawned

```
int CountTeammatesWaitingToBeRespawned( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`; differs between VMs

<a id="CountTeammatesWaitingToBeRespawned"></a>
### CountTeammatesWaitingToBeRespawned

```
int CountTeammatesWaitingToBeRespawned( int team, bool checkDelivery = true, bool checkBeacon = true )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`; differs between VMs

<a id="CRAFTING_2_ZONE_ASSET"></a>
### CRAFTING_2_ZONE_ASSET

```
const asset CRAFTING_2_ZONE_ASSET = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_Access_Inventory_Enabled"></a>
### Crafting_Access_Inventory_Enabled

```
bool Crafting_Access_Inventory_Enabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_AddExclusiveLoot"></a>
### Crafting_AddExclusiveLoot

```
void Crafting_AddExclusiveLoot( string item )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_AddMaterialsToPlayer"></a>
### Crafting_AddMaterialsToPlayer

```
void Crafting_AddMaterialsToPlayer( entity player, entity giver, int amount, int campIndex = eWildLifeCampType.UNKNOWN, bool selfOnly = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_AirdropWorkbenchAtPlayer"></a>
### Crafting_AirdropWorkbenchAtPlayer

```
void Crafting_AirdropWorkbenchAtPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="CRAFTING_AMMO_MULTIPLIER"></a>
### CRAFTING_AMMO_MULTIPLIER

```
const int CRAFTING_AMMO_MULTIPLIER = 3
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`
- Ammo Amount Multipler

<a id="CRAFTING_AMMO_MULTIPLIER_SMALL"></a>
### CRAFTING_AMMO_MULTIPLIER_SMALL

```
const int CRAFTING_AMMO_MULTIPLIER_SMALL = 2
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_ClearUseLinksForAllHarvesters"></a>
### Crafting_ClearUseLinksForAllHarvesters

```
void Crafting_ClearUseLinksForAllHarvesters(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_ClientToServer_PingCrafterFromMap"></a>
### Crafting_ClientToServer_PingCrafterFromMap

```
void Crafting_ClientToServer_PingCrafterFromMap( entity player, entity crafter )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_CloseCraftingMenu"></a>
### Crafting_CloseCraftingMenu

```
void Crafting_CloseCraftingMenu( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_CreateHolderEnt"></a>
### Crafting_CreateHolderEnt

```
void Crafting_CreateHolderEnt( entity player, entity item, float holdDuration )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_DispenserAmmoMulitplier"></a>
### Crafting_DispenserAmmoMulitplier

```
int Crafting_DispenserAmmoMulitplier(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_DispenserAmmoMulitplierSmall"></a>
### Crafting_DispenserAmmoMulitplierSmall

```
int Crafting_DispenserAmmoMulitplierSmall(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_DispenserFreeSupportBanner"></a>
### Crafting_DispenserFreeSupportBanner

```
bool Crafting_DispenserFreeSupportBanner(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_DispenserSupportMRB"></a>
### Crafting_DispenserSupportMRB

```
bool Crafting_DispenserSupportMRB(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_DoesPlayerOwnItem"></a>
### Crafting_DoesPlayerOwnItem

```
bool Crafting_DoesPlayerOwnItem( entity player, entity itemEnt )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_DoorCloseCheck"></a>
### Crafting_DoorCloseCheck

```
void Crafting_DoorCloseCheck( entity pickup, bool willDestroy )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="CRAFTING_EVO_GRANT"></a>
### CRAFTING_EVO_GRANT

```
const int CRAFTING_EVO_GRANT = 200
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`
- Evo Amount

<a id="Crafting_GetAllHarvesters"></a>
### Crafting_GetAllHarvesters

```
array<entity> Crafting_GetAllHarvesters(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetAllWorkbenchClusters"></a>
### Crafting_GetAllWorkbenchClusters

```
array<entity> Crafting_GetAllWorkbenchClusters(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetCraftingDataArray"></a>
### Crafting_GetCraftingDataArray

```
array<CraftingCategory> Crafting_GetCraftingDataArray(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetCraftingIcon"></a>
### Crafting_GetCraftingIcon

```
asset Crafting_GetCraftingIcon( bool isAirdrop )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetCraftingItemsByCategoryName"></a>
### Crafting_GetCraftingItemsByCategoryName

```
array<string> Crafting_GetCraftingItemsByCategoryName( string categoryToCheck )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetCraftingZoneIcon"></a>
### Crafting_GetCraftingZoneIcon

```
asset Crafting_GetCraftingZoneIcon(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetDisabledGroundLoot"></a>
### Crafting_GetDisabledGroundLoot

```
array<string> Crafting_GetDisabledGroundLoot(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetDisabledPoolLoot"></a>
### Crafting_GetDisabledPoolLoot

```
array<string> Crafting_GetDisabledPoolLoot(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetLootDataFromIndex"></a>
### Crafting_GetLootDataFromIndex

```
array<string> Crafting_GetLootDataFromIndex( int index, entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetPlayerCraftingMaterials"></a>
### Crafting_GetPlayerCraftingMaterials

```
int Crafting_GetPlayerCraftingMaterials( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetPreviousAirdropLocations"></a>
### Crafting_GetPreviousAirdropLocations

```
array<vector> Crafting_GetPreviousAirdropLocations(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetSmallCraftingIcon"></a>
### Crafting_GetSmallCraftingIcon

```
asset Crafting_GetSmallCraftingIcon(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetUseStatusForWorkbench"></a>
### Crafting_GetUseStatusForWorkbench

```
bool Crafting_GetUseStatusForWorkbench(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetWorkbenchDescString"></a>
### Crafting_GetWorkbenchDescString

```
string Crafting_GetWorkbenchDescString(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_GetWorkbenchTitleString"></a>
### Crafting_GetWorkbenchTitleString

```
string Crafting_GetWorkbenchTitleString(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_Init"></a>
### Crafting_Init

```
void Crafting_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsBannerCraftingEnabled"></a>
### Crafting_IsBannerCraftingEnabled

```
bool Crafting_IsBannerCraftingEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsDispenserCraftingEnabled"></a>
### Crafting_IsDispenserCraftingEnabled

```
bool Crafting_IsDispenserCraftingEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsEnabled"></a>
### Crafting_IsEnabled

```
bool Crafting_IsEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsItemCurrentlyOwnedByAnyPlayer"></a>
### Crafting_IsItemCurrentlyOwnedByAnyPlayer

```
bool Crafting_IsItemCurrentlyOwnedByAnyPlayer( entity itemEnt )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsLootRemovedFromGround"></a>
### Crafting_IsLootRemovedFromGround

```
bool Crafting_IsLootRemovedFromGround( string ref )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsLootRemovedFromPool"></a>
### Crafting_IsLootRemovedFromPool

```
bool Crafting_IsLootRemovedFromPool( string ref )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsPingMapIconEnabled"></a>
### Crafting_IsPingMapIconEnabled

```
bool Crafting_IsPingMapIconEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsPlayerAtWorkbench"></a>
### Crafting_IsPlayerAtWorkbench

```
bool Crafting_IsPlayerAtWorkbench( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_IsPlayerCrafting"></a>
### Crafting_IsPlayerCrafting

```
bool Crafting_IsPlayerCrafting(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="CRAFTING_OBIT_DEBOUNCE_PERIOD"></a>
### CRAFTING_OBIT_DEBOUNCE_PERIOD

```
const float CRAFTING_OBIT_DEBOUNCE_PERIOD = 1.0
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`
- Crafting Obituary

<a id="Crafting_OnMenuItemSelected"></a>
### Crafting_OnMenuItemSelected

```
bool Crafting_OnMenuItemSelected( int index, var menuRui )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_OnNPCKill"></a>
### Crafting_OnNPCKill

```
void Crafting_OnNPCKill( entity npc, var damageInfo, int npcType )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_OnPlayerConnectionChanged"></a>
### Crafting_OnPlayerConnectionChanged

```
void Crafting_OnPlayerConnectionChanged( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_OnWorkbenchMenuClosed"></a>
### Crafting_OnWorkbenchMenuClosed

```
void Crafting_OnWorkbenchMenuClosed( bool instant )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_PingNearestWorkbench"></a>
### Crafting_PingNearestWorkbench

```
void Crafting_PingNearestWorkbench( entity player, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_PopulateItemRuiAtIndex"></a>
### Crafting_PopulateItemRuiAtIndex

```
void Crafting_PopulateItemRuiAtIndex( var rui, int index )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_PossibleWorkbenchLocations_Get"></a>
### Crafting_PossibleWorkbenchLocations_Get

```
array< Point > Crafting_PossibleWorkbenchLocations_Get(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_RegisterNetworking"></a>
### Crafting_RegisterNetworking

```
void Crafting_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_RemoveMaterialsFromPlayer"></a>
### Crafting_RemoveMaterialsFromPlayer

```
void Crafting_RemoveMaterialsFromPlayer( entity player, int amount )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`
- if too many are removed, reset to 0 so player never has negative materials

<a id="Crafting_RewardOnWildlifeCampComplete"></a>
### Crafting_RewardOnWildlifeCampComplete

```
void Crafting_RewardOnWildlifeCampComplete( array<entity> playersToReward, int campType, int rewardAmount, float rewardDelay )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_SetCrafterGoalCount"></a>
### Crafting_SetCrafterGoalCount

```
void Crafting_SetCrafterGoalCount( int goal )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_ShowCraftingMapFeature"></a>
### Crafting_ShowCraftingMapFeature

```
void Crafting_ShowCraftingMapFeature(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_Workbench_IsNotBusy"></a>
### Crafting_Workbench_IsNotBusy

```
bool Crafting_Workbench_IsNotBusy( entity player, entity ent, int useFlags )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_Workbench_OpenCraftingMenu"></a>
### Crafting_Workbench_OpenCraftingMenu

```
void Crafting_Workbench_OpenCraftingMenu( entity workbench )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Crafting_WorkbenchAirdropLogicForRound_Thread"></a>
### Crafting_WorkbenchAirdropLogicForRound_Thread

```
void Crafting_WorkbenchAirdropLogicForRound_Thread( int dropCount, bool debugCrafters = false, int aidropStage = -1 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="CRAFTING_ZONE_ASSET"></a>
### CRAFTING_ZONE_ASSET

```
const asset CRAFTING_ZONE_ASSET = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="CraftingBundle"></a>
### CraftingBundle

```
struct CraftingBundle
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_crafting.nut`; differs between VMs

```
array< string > itemsInBundle
table<int, var> attachedRui
```

<a id="CraftingBundle"></a>
### CraftingBundle

```
struct CraftingBundle
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_crafting.nut`; differs between VMs

```
array< string > itemsInBundle
```

<a id="CraftingCategory"></a>
### CraftingCategory

```
struct CraftingCategory
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_crafting.nut`

```
int index
string category
int rotationStyle
int exclusivityStyle
int numSlots
table< string, CraftingBundle > bundlesInCategory
array< string > bundleStrings
table< string, int > itemToCostTable
```

<a id="CRDummies_Get"></a>
### CRDummies_Get

```
array< entity > CRDummies_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="CRDummies_RespawnInPlace"></a>
### CRDummies_RespawnInPlace

```
void CRDummies_RespawnInPlace( int realm, float delayBetweenSpawns = 0.2 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`
- This function removes the n spawned Dummies in the Combat Range and respawns them in the last used spawnpoints.

<a id="CRDummies_SpawnNew"></a>
### CRDummies_SpawnNew

```
void CRDummies_SpawnNew( int realm, bool doWait = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="Create_FiringRange_WeaponsAndLoot_ForRealm"></a>
### Create_FiringRange_WeaponsAndLoot_ForRealm

```
void Create_FiringRange_WeaponsAndLoot_ForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CreateAttachmentsForRealm"></a>
### CreateAttachmentsForRealm

```
void CreateAttachmentsForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CreateBlipAtIndex"></a>
### CreateBlipAtIndex

```
void CreateBlipAtIndex( int i )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_common_story_events.nut`

<a id="CreateCustomLootBin"></a>
### CreateCustomLootBin

```
entity CreateCustomLootBin( vector origin, vector angles, array<string> lootRefs = [], bool doMovingGeoDownTrace = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="CreateDropPodViewController"></a>
### CreateDropPodViewController

```
entity CreateDropPodViewController( entity pod )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CreateGasCloudLarge"></a>
### CreateGasCloudLarge

```
void CreateGasCloudLarge( entity projectile, float duration, vector offset = <0,0,0> )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="CreateGasCloudMediumAtOrigin"></a>
### CreateGasCloudMediumAtOrigin

```
void CreateGasCloudMediumAtOrigin( entity source, entity player, vector origin, float duration )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="CreateGearForRealm"></a>
### CreateGearForRealm

```
void CreateGearForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CreateGunRangeTarget"></a>
### CreateGunRangeTarget

```
entity CreateGunRangeTarget( entity ent, int type, int realm, bool autoReset, bool doBling )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CreateGunRangeTargetsForRealm"></a>
### CreateGunRangeTargetsForRealm

```
void CreateGunRangeTargetsForRealm( int realm, bool autoReset = true, bool doBling = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CreateHealthItemsForRealm"></a>
### CreateHealthItemsForRealm

```
void CreateHealthItemsForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CreateJumpJetEffects"></a>
### CreateJumpJetEffects

```
void CreateJumpJetEffects( entity player, array<entity> jumpJetFXs, array<string> attachments )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="CreateLootBin"></a>
### CreateLootBin

```
entity CreateLootBin( vector origin, vector angles, bool doMovingGeoDownTrace = false, bool DEV_preventPlaytestSpecial = false, bool supportMinimapIcons = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="CreateNestedGladiatorCard"></a>
### CreateNestedGladiatorCard

```
NestedGladiatorCardHandle CreateNestedGladiatorCard( var parentRui, string argName, int situation, int presentation )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="CreateNestedGladiatorCardBadge"></a>
### CreateNestedGladiatorCardBadge

```
var CreateNestedGladiatorCardBadge( var parentRui, string argName, EHI playerEHI, ItemFlavor badge, int badgeIndex, ItemFlavor ornull character = null, int ornull overrideDataIntegerOrNull = null, bool showOneTierHigherThanIsUnlocked = false )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="CreateNestedGladiatorCardWithRankedBadgeTextScale"></a>
### CreateNestedGladiatorCardWithRankedBadgeTextScale

```
NestedGladiatorCardHandle CreateNestedGladiatorCardWithRankedBadgeTextScale( var parentRui, string argName, int situation, int presentation, float rankedBadgeTextScale )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="CreateNestedRuiForQuip"></a>
### CreateNestedRuiForQuip

```
var CreateNestedRuiForQuip( var baseRui, string argName, ItemFlavor quip )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="CreateNestedRuiForSkydiveEmote"></a>
### CreateNestedRuiForSkydiveEmote

```
var CreateNestedRuiForSkydiveEmote( var baseRui, string argName, ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="CreateNestedRuiForSticker"></a>
### CreateNestedRuiForSticker

```
var CreateNestedRuiForSticker( var baseRui, string argName, ItemFlavor stickerItem )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="CreateNewSpawnPoint"></a>
### CreateNewSpawnPoint

```
void CreateNewSpawnPoint( string className, vector origin, vector angles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="CreateNodeDebris"></a>
### CreateNodeDebris

```
void CreateNodeDebris(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_divided_moon_story_events.nut`

<a id="CreateNoSpawnArea"></a>
### CreateNoSpawnArea

```
string CreateNoSpawnArea( int blockSpecificTeam, int blockEnemiesOfTeam, vector origin, float timeout, float length, float width = -1, angles = null )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="CreateResinShard"></a>
### CreateResinShard

```
entity CreateResinShard( asset model, vector position, vector angles, int team, float health = RESIN_HEALTH_MAX, int contents = CONTENTS_SOLID, bool createUI = true, float destroyDelay = -1, entity owner = null, bool highlight = RESIN_HIGHLIGHT_ENABLED )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="CreateSkydiveLauncher"></a>
### CreateSkydiveLauncher

```
entity CreateSkydiveLauncher( vector origin, vector angles, int skydiveLauncherType = eSkydiveLauncherType.DEFAULT, float scaleValue = 2500, float radius = SKYDIVE_TRIGGER_RADIUS, bool skydiveEnabled = true, vector endPoint = < 0, 0, 0>, DefaultLauncherData ornull defaultLauncherData = null )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`

<a id="CreateTitanDropCamera"></a>
### CreateTitanDropCamera

```
entity CreateTitanDropCamera( vector origin, vector angles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="CreateWeaponRacksForRealm"></a>
### CreateWeaponRacksForRealm

```
void CreateWeaponRacksForRealm( int realm, entity ornull consolidatedLootOriginNode = null )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="CRParticipant_Add"></a>
### CRParticipant_Add

```
void CRParticipant_Add( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="CRParticipant_Remove"></a>
### CRParticipant_Remove

```
void CRParticipant_Remove( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="CryptoTT_Init"></a>
### CryptoTT_Init

```
void CryptoTT_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="CryptoTT_OnNetworkRegistration"></a>
### CryptoTT_OnNetworkRegistration

```
void CryptoTT_OnNetworkRegistration(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="CryptoUndergroundScreens_Init"></a>
### CryptoUndergroundScreens_Init

```
void CryptoUndergroundScreens_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crypto_underground_screens.nut`

<a id="CryptoUndergroundScreens_PreMapInit"></a>
### CryptoUndergroundScreens_PreMapInit

```
void CryptoUndergroundScreens_PreMapInit(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crypto_underground_screens.nut`

<a id="CustomizeRangeMenu_IsOpen"></a>
### CustomizeRangeMenu_IsOpen

```
bool CustomizeRangeMenu_IsOpen( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="CustomTutorialPopup"></a>
### CustomTutorialPopup

```
void CustomTutorialPopup( string ref, bool isUrgent = false )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="DamageIgnoresFriendlyFire"></a>
### DamageIgnoresFriendlyFire

```
bool DamageIgnoresFriendlyFire( var damageInfo )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="DamageInfo_ScaleDamage"></a>
### DamageInfo_ScaleDamage

```
void DamageInfo_ScaleDamage( var damageInfo, float scalar )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="DeadPeriodData"></a>
### DeadPeriodData

```
struct DeadPeriodData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/pintelemetry.gnut`

```
float startTime
vector startPosition
int itemsGrabbed
```

<a id="DEATH_BOX_SCRIPTNAME_TRAINING"></a>
### DEATH_BOX_SCRIPTNAME_TRAINING

```
const string DEATH_BOX_SCRIPTNAME_TRAINING = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="DEATH_BOX_TARGETNAME_TRAINING"></a>
### DEATH_BOX_TARGETNAME_TRAINING

```
const string DEATH_BOX_TARGETNAME_TRAINING = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="DeathBoxOnUse"></a>
### DeathBoxOnUse

```
void DeathBoxOnUse( entity box, entity playerUser, int useFlags )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="DEBUG_ARTIFACTS"></a>
### DEBUG_ARTIFACTS

```
const bool DEBUG_ARTIFACTS = false
```
- kind script; VM CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="Debug_SpawnStaticLootTicksAroundMe"></a>
### Debug_SpawnStaticLootTicksAroundMe

```
void Debug_SpawnStaticLootTicksAroundMe( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_ticks.nut`

<a id="DEBUG_SUPPORT_BINS"></a>
### DEBUG_SUPPORT_BINS

```
const bool DEBUG_SUPPORT_BINS = false
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="Debug_TestAllStaticLootTickSpawns"></a>
### Debug_TestAllStaticLootTickSpawns

```
void Debug_TestAllStaticLootTickSpawns(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_ticks.nut`
- HEADS UP: TO USE, MUST COMMENT OUT DELETING ALL SPAWNS ABOVE.

<a id="DecideRespawnPlayer"></a>
### DecideRespawnPlayer

```
bool DecideRespawnPlayer( entity player, bool allowSpawnAsObserver )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="DEFAULT_BOMBARDMENT_HEIGHT"></a>
### DEFAULT_BOMBARDMENT_HEIGHT

```
const float DEFAULT_BOMBARDMENT_HEIGHT = 10000.0
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_bombardment_utility.gnut`

<a id="DEFAULT_FIRSTAID_TIME"></a>
### DEFAULT_FIRSTAID_TIME

```
const float DEFAULT_FIRSTAID_TIME = 6.0
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="DefaultEliminationCheck"></a>
### DefaultEliminationCheck

```
bool DefaultEliminationCheck( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="DefaultLauncherData"></a>
### DefaultLauncherData

```
struct DefaultLauncherData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`

```
asset worldModel
int airControl
float airMoveSpeed
float airMoveAccel
bool doubleJump
vector launchDirection
vector targetPosition
bool allow_quickZipAttach
asset launchFx
asset idleFx
string sfxLaunchPlayer3p
string sfxAirborneMvmt3p
string scriptName
```

<a id="DefaultStayPut"></a>
### DefaultStayPut

```
void DefaultStayPut( entity guys )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="DeleteNoSpawnArea"></a>
### DeleteNoSpawnArea

```
void DeleteNoSpawnArea( string id )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="DesertlandsStoryEvents_Init"></a>
### DesertlandsStoryEvents_Init

```
void DesertlandsStoryEvents_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_desertlands_story_events.nut`

<a id="DesertlandsTrain_AddCallback_TrainAboutToArriveAtStation"></a>
### DesertlandsTrain_AddCallback_TrainAboutToArriveAtStation

```
void DesertlandsTrain_AddCallback_TrainAboutToArriveAtStation( void functionref() callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_AddCallback_TrainAboutToLeaveStation"></a>
### DesertlandsTrain_AddCallback_TrainAboutToLeaveStation

```
void DesertlandsTrain_AddCallback_TrainAboutToLeaveStation( void functionref() callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_AddCallback_TrainArrivedAtStation"></a>
### DesertlandsTrain_AddCallback_TrainArrivedAtStation

```
void DesertlandsTrain_AddCallback_TrainArrivedAtStation( void functionref() callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_AddCallback_TrainLeavingFromStation"></a>
### DesertlandsTrain_AddCallback_TrainLeavingFromStation

```
void DesertlandsTrain_AddCallback_TrainLeavingFromStation( void functionref() callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_ClearAllowLeaveStation"></a>
### DesertlandsTrain_ClearAllowLeaveStation

```
void DesertlandsTrain_ClearAllowLeaveStation(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_ForceTrainLeaveStation"></a>
### DesertlandsTrain_ForceTrainLeaveStation

```
void DesertlandsTrain_ForceTrainLeaveStation(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetAboutToLeaveBuffer"></a>
### DesertlandsTrain_GetAboutToLeaveBuffer

```
float DesertlandsTrain_GetAboutToLeaveBuffer(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetAdditionalLeaveBuffer"></a>
### DesertlandsTrain_GetAdditionalLeaveBuffer

```
float DesertlandsTrain_GetAdditionalLeaveBuffer(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetCurrentPathNodes"></a>
### DesertlandsTrain_GetCurrentPathNodes

```
array<entity> DesertlandsTrain_GetCurrentPathNodes(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetNextStationNode"></a>
### DesertlandsTrain_GetNextStationNode

```
entity DesertlandsTrain_GetNextStationNode(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetStationNodes"></a>
### DesertlandsTrain_GetStationNodes

```
array<entity> DesertlandsTrain_GetStationNodes(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetTrain"></a>
### DesertlandsTrain_GetTrain

```
entity DesertlandsTrain_GetTrain(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetTrainCarData"></a>
### DesertlandsTrain_GetTrainCarData

```
array<TrainCarData> DesertlandsTrain_GetTrainCarData(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetTrainOrigin"></a>
### DesertlandsTrain_GetTrainOrigin

```
vector DesertlandsTrain_GetTrainOrigin(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_GetTrainState"></a>
### DesertlandsTrain_GetTrainState

```
int DesertlandsTrain_GetTrainState(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_Init"></a>
### DesertlandsTrain_Init

```
void DesertlandsTrain_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_InitMovement"></a>
### DesertlandsTrain_InitMovement

```
void DesertlandsTrain_InitMovement(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_IsPlayerOnTrain"></a>
### DesertlandsTrain_IsPlayerOnTrain

```
bool DesertlandsTrain_IsPlayerOnTrain( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_IsTeamOnTrain"></a>
### DesertlandsTrain_IsTeamOnTrain

```
bool DesertlandsTrain_IsTeamOnTrain( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_OnNetworkRegistration"></a>
### DesertlandsTrain_OnNetworkRegistration

```
void DesertlandsTrain_OnNetworkRegistration(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_Precaches"></a>
### DesertlandsTrain_Precaches

```
void DesertlandsTrain_Precaches(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_PreMapInit"></a>
### DesertlandsTrain_PreMapInit

```
void DesertlandsTrain_PreMapInit(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_SetAboutToLeaveBuffer"></a>
### DesertlandsTrain_SetAboutToLeaveBuffer

```
void DesertlandsTrain_SetAboutToLeaveBuffer( float newBuffer )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_SetAcceleration"></a>
### DesertlandsTrain_SetAcceleration

```
void DesertlandsTrain_SetAcceleration( float newAcceleration )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_SetAdditionalLeaveBuffer"></a>
### DesertlandsTrain_SetAdditionalLeaveBuffer

```
void DesertlandsTrain_SetAdditionalLeaveBuffer( float newBuffer )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_SetAllowLeaveStation"></a>
### DesertlandsTrain_SetAllowLeaveStation

```
void DesertlandsTrain_SetAllowLeaveStation(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_SetDriverState"></a>
### DesertlandsTrain_SetDriverState

```
void DesertlandsTrain_SetDriverState( int state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_SetMaxSpeed"></a>
### DesertlandsTrain_SetMaxSpeed

```
void DesertlandsTrain_SetMaxSpeed( float newMaxSpeed )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_SetTrainDialogueAliasEnabled"></a>
### DesertlandsTrain_SetTrainDialogueAliasEnabled

```
void DesertlandsTrain_SetTrainDialogueAliasEnabled( string dialogueAlias, bool enabled )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrain_SetWaitDuration"></a>
### DesertlandsTrain_SetWaitDuration

```
void DesertlandsTrain_SetWaitDuration( float newWaitDuration )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DesertlandsTrainAnnouncer_Init"></a>
### DesertlandsTrainAnnouncer_Init

```
void DesertlandsTrainAnnouncer_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="DestroyAllLootBins"></a>
### DestroyAllLootBins

```
void DestroyAllLootBins(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="DestroyChargePylon"></a>
### DestroyChargePylon

```
void DestroyChargePylon( ChargePylonData pylonData )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="DestroyJumpJetEffects"></a>
### DestroyJumpJetEffects

```
void DestroyJumpJetEffects( array<entity> jumpJetFXs )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="DestroyLootRoller"></a>
### DestroyLootRoller

```
void DestroyLootRoller( LootRollerData data, bool isDetonating = true )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="DestroyWorkbenchMarkers"></a>
### DestroyWorkbenchMarkers

```
void DestroyWorkbenchMarkers(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="DetermineAirdropContents"></a>
### DetermineAirdropContents

```
array< array<string> > DetermineAirdropContents( array< array<string> > contents )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`
- DetermineAirdropContents is the final determination of airdrop loot. Loot groups are narrowed down to actual loot refs.

<a id="DetermineAirdropTier"></a>
### DetermineAirdropTier

```
int DetermineAirdropTier( array< array<string> > podContents )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="DEV_AirdropPrint"></a>
### DEV_AirdropPrint

```
void DEV_AirdropPrint( string content )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="DEV_CheckIsPlayerInRing"></a>
### DEV_CheckIsPlayerInRing

```
bool DEV_CheckIsPlayerInRing(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="DEV_SetGravityCannonLaunchSequence"></a>
### DEV_SetGravityCannonLaunchSequence

```
void DEV_SetGravityCannonLaunchSequence( asset sequence )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="DEV_SimulateThermiteTrace"></a>
### DEV_SimulateThermiteTrace

```
void DEV_SimulateThermiteTrace(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="DEV_StickerTestSetupForPlayer"></a>
### DEV_StickerTestSetupForPlayer

```
void DEV_StickerTestSetupForPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="DEV_TestRapidRingEntryAndDeath"></a>
### DEV_TestRapidRingEntryAndDeath

```
void DEV_TestRapidRingEntryAndDeath(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="DEV_VendingMachine_Create"></a>
### DEV_VendingMachine_Create

```
void DEV_VendingMachine_Create( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="DisableCloak"></a>
### DisableCloak

```
void DisableCloak( entity player, float fadeOut = CLOAK_FADE_OUT )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/player_cloak.nut`

<a id="DisableCloakForever"></a>
### DisableCloakForever

```
void DisableCloakForever( entity player, string id, float fadeOut = CLOAK_FADE_OUT )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/player_cloak.nut`

<a id="DisableEntityOutOfBounds"></a>
### DisableEntityOutOfBounds

```
void DisableEntityOutOfBounds( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="DisableSpawnpoint"></a>
### DisableSpawnpoint

```
void DisableSpawnpoint( entity spawnpoint )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="DISPENSERS_CRAFTING_AMMO_MULTIPLIER"></a>
### DISPENSERS_CRAFTING_AMMO_MULTIPLIER

```
const int DISPENSERS_CRAFTING_AMMO_MULTIPLIER = 6
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="DISPENSERS_CRAFTING_AMMO_MULTIPLIER_SMALL"></a>
### DISPENSERS_CRAFTING_AMMO_MULTIPLIER_SMALL

```
const int DISPENSERS_CRAFTING_AMMO_MULTIPLIER_SMALL = 4
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Dispensers_GetReplicatorStateForPlayer"></a>
### Dispensers_GetReplicatorStateForPlayer

```
int Dispensers_GetReplicatorStateForPlayer( entity player, entity pingEnt )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Dispensers_PingNearestDispenser"></a>
### Dispensers_PingNearestDispenser

```
void Dispensers_PingNearestDispenser( entity player, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="DisplayGladiatorCardSidePane"></a>
### DisplayGladiatorCardSidePane

```
void DisplayGladiatorCardSidePane( int situation, int playerEHI, asset icon, string titleText, string subtitleText )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="DividedMoonStoryEvents_Init"></a>
### DividedMoonStoryEvents_Init

```
void DividedMoonStoryEvents_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_divided_moon_story_events.nut`

<a id="DoCommonRespawnForPlayer"></a>
### DoCommonRespawnForPlayer

```
void DoCommonRespawnForPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="DoesCurrentModeHaveDeathfield"></a>
### DoesCurrentModeHaveDeathfield

```
bool DoesCurrentModeHaveDeathfield(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="DoesCurrentModeHaveMapSetup"></a>
### DoesCurrentModeHaveMapSetup

```
bool DoesCurrentModeHaveMapSetup(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="DoesEpilogueExist"></a>
### DoesEpilogueExist

```
bool DoesEpilogueExist(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_epilogue.nut`

<a id="DoPlayerScoreEventsForKill"></a>
### DoPlayerScoreEventsForKill

```
void DoPlayerScoreEventsForKill( entity player, entity victim, var damageInfo, bool gamePlayingOrSuddenDeath )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="DoRespawnPlayer"></a>
### DoRespawnPlayer

```
void DoRespawnPlayer( entity player, entity spawnPoint )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="DoVendingMachinePostPickupLogic"></a>
### DoVendingMachinePostPickupLogic

```
void DoVendingMachinePostPickupLogic( entity player, entity vendingMachine, entity lootEnt, LootData lootFlav, int unitsPickedUp, int pickupFlags )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="DroppodDoorThink"></a>
### DroppodDoorThink

```
array<entity> DroppodDoorThink( entity dropPod, string doorPosition, array<string> items, bool isCrafting = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="DropPodLocationBeam"></a>
### DropPodLocationBeam

```
void DropPodLocationBeam( entity dropPod, entity owner, int colorID = COLORID_AIRDROP_DEFAULT_COLOR, bool IsLifelineCarePackage = false, asset beamParticleSystem = FX_AIRDROP_BEAM_CP )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="DropPodLocationMarker"></a>
### DropPodLocationMarker

```
void DropPodLocationMarker( entity dropPod, entity owner, int colorID = COLORID_AIRDROP_DEFAULT_COLOR, asset markerParticleSystem = FX_AIRDROP_GROUND_MARKER_DEFAULT_CP )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="DROPSHIP_ANIM_HEIGHT_OFFSET"></a>
### DROPSHIP_ANIM_HEIGHT_OFFSET

```
const int DROPSHIP_ANIM_HEIGHT_OFFSET = 2897
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="DropshipAltFlyinData"></a>
### DropshipAltFlyinData

```
struct DropshipAltFlyinData
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

```
vector startPos
vector endPos
float timeToTake
entity dropship
string dropshipAISettings
```

<a id="dropshipAnimData"></a>
### dropshipAnimData

```
struct dropshipAnimData
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

```
string idleAnim
string idlePOVAnim
string jumpAnim
string jumpPOVAnim
string attachment = " "
bool hideProxy = true
void functionref( entity ) viewConeFunc
float yawAngle
string firstPersonJumpOutSound
```

<a id="DropshipBringDummyBack"></a>
### DropshipBringDummyBack

```
void DropshipBringDummyBack( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="DropshipFindDropNodes"></a>
### DropshipFindDropNodes

```
table<string,table<string,NodeFP> > DropshipFindDropNodes( FlightPath flightPath, vector origin, float yaw, string side = " ", ignoreCollision = false, bool functionref( FlightPath, vector, vector, vector, bool = 0 ) legalFlightFunc = null, bool amortize = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_goblin_dropship.nut`
- run from TryAnalysisAtOrigin

<a id="Dummies_Reset"></a>
### Dummies_Reset

```
void Dummies_Reset( int realm, bool CRDummies_InPlace = true )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="DuplicateChargePylonToExclusiveRealm"></a>
### DuplicateChargePylonToExclusiveRealm

```
ChargePylonData DuplicateChargePylonToExclusiveRealm( ChargePylonData pylonDataToDupe, int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="DynDummie_Spawns_IsEnabled"></a>
### DynDummie_Spawns_IsEnabled

```
bool DynDummie_Spawns_IsEnabled( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="DynDummie_Spawns_Stop"></a>
### DynDummie_Spawns_Stop

```
void DynDummie_Spawns_Stop( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="DynSpawns_AutoStart"></a>
### DynSpawns_AutoStart

```
void DynSpawns_AutoStart( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="eAirdropRingArea"></a>
### eAirdropRingArea

```
enum eAirdropRingArea
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_airdrops.gnut`

```
IGNORE_RING
PREVIOUS_RING
CURRENT_RING
_count
```

<a id="eAirdropSpeed"></a>
### eAirdropSpeed

```
enum eAirdropSpeed
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_airdrops.gnut`

```
INSTANT
FAST
STANDARD
```

<a id="eAirdropType"></a>
### eAirdropType

```
enum eAirdropType
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_airdrops.gnut`

```
STANDARD
CHARACTER_CAREPACKAGE
CRAFTING_REPLICATOR
FREESPAWN
MYTHICBIN
RAMPART_COLLAB
_count
```

<a id="eArtifactComponentType"></a>
### eArtifactComponentType

```
enum eArtifactComponentType
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_artifacts.nut`

```
BLADE
THEME
POWER_SOURCE
DEATHBOX
ACTIVATION_EMOTE
COUNT
```

<a id="eArtifactConfigurationType"></a>
### eArtifactConfigurationType

```
enum eArtifactConfigurationType
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_artifacts.nut`

```
SKIN_ONLY
COMPONENT
COUNT
```

<a id="eArtifactFXPackageType"></a>
### eArtifactFXPackageType

```
enum eArtifactFXPackageType
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_artifacts.nut`

```
INVALID = -1
ATTACK
IDLE
STARTUP
FLOURISH
INSPECT
LOBBY
COUNT
BLADE_EMISSIVE
```

<a id="eArtifactSetIndex"></a>
### eArtifactSetIndex

```
enum eArtifactSetIndex
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_artifacts.nut`

```
ENERGY_BALL_COLLAB = -37
TONFAS_RECOLOR_3 = -35
TONFAS_RECOLOR_2 = -34
TONFAS_RECOLOR_1 = -33
TONFAS_BASE = -32
BEAMSABER_RECOLOR_3 = -31
BEAMSABER_RECOLOR_2 = -30
BEAMSABER_RECOLOR_1 = -29
BEAMSABER_BASE = -28
BREACH_WHIP_BASE = -27
WHIP_BASE = -26
KATANAS_RECOLOR_3 = -25
KATANAS_RECOLOR_2 = -24
KATANAS_RECOLOR_1 = -23
KATANAS_BASE = -22
BAT_RECOLOR_3 = -21
BAT_RECOLOR_2 = -20
BAT_RECOLOR_1 = -19
BAT_BASE = -18
SCEPTER_RECOLOR_3 = -17
SCEPTER_RECOLOR_2 = -16
SCEPTER_RECOLOR_1 = -15
SCEPTER_BASE = -14
POWER_SWORD_RECOLOR_3 = -13
POWER_SWORD_RECOLOR_2 = -12
POWER_SWORD_RECOLOR_1 = -11
POWER_SWORD_BASE = -10
KARAMBIT_RECOLOR_5 = -9
KARAMBIT_RECOLOR_4 = -8
KARAMBIT_RECOLOR_3 = -7
KARAMBIT_RECOLOR_2 = -6
KARAMBIT_RECOLOR_1 = -5
KARAMBIT_BASE = -4
HOOK_SWORD = -3
RAGOLD = -2
_EMPTY = -1
CELES = 0
DEATH = 1
HISOC = 2
MOB = 3
STEAM = 4
STECH = 5
COUNT = 6
```

<a id="eBinResetingState"></a>
### eBinResetingState

```
enum eBinResetingState
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

```
INVALID
OPEN
CLOSED
CLOSING
EJECTING
EJECTED
```

<a id="eBombardmentType"></a>
### eBombardmentType

```
enum eBombardmentType
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/_bombardment_utility.gnut`

```
DEFENSIVE
CREEPING
```

<a id="eCanEmoteCheckReults"></a>
### eCanEmoteCheckReults

```
enum eCanEmoteCheckReults
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_emotes.nut`

```
SUCCESS
FAIL_TOO_CLOSE_TO_WALL
FAIL_GENERIC
```

<a id="eChatPage"></a>
### eChatPage

```
enum eChatPage
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_comms_menu.nut`

```
INVALID = -1
DEFAULT
PREMATCH
BLEEDING_OUT
PING_MAIN_1
PING_MAIN_2
PING_SKYDIVE
PINGREPLY_DEFAULT
INVENTORY_HEALTH
ORDNANCE_LIST
SKYDIVE_EMOTES
CRAFTING
_count
```

<a id="eCommsFlags"></a>
### eCommsFlags

```
enum eCommsFlags
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_quickchat.gnut`

```
NONE = 0
FORCE_URGENT = (1 << 0)
FORCE_FAR = (1 << 1)
SILENCE = (1 << 2)
INCLUDE_DEAD = (1 << 3)
BROADCAST_TO_WAYPOINT_OWNER = (1 << 4)
NO_TEXT = (1 << 5)
_flagCount = 6
```

<a id="eCommsMenuStyle"></a>
### eCommsMenuStyle

```
enum eCommsMenuStyle
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_comms_menu.nut`

```
PING_MENU
PINGREPLY_MENU
CHAT_MENU
INVENTORY_HEALTH_MENU
ORDNANCE_MENU
SKYDIVE_EMOTE_MENU
CRAFTING
_assertion_marker
_count
```

<a id="eCrafting_Dispenser_StateType"></a>
### eCrafting_Dispenser_StateType

```
enum eCrafting_Dispenser_StateType
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_crafting.nut`

```
DEFAULT
NO_ONE_HAS_USED
ALL_USED
PLAYER_HAS_USED
TEAMMATE_HAS_USED
COUNT_
```

<a id="eCraftingExclusivityStyle"></a>
### eCraftingExclusivityStyle

```
enum eCraftingExclusivityStyle
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_crafting.nut`

```
RARITY
FLOOR
NONE
COUNT_
```

<a id="eCraftingRandomization"></a>
### eCraftingRandomization

```
enum eCraftingRandomization
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_crafting.nut`

```
NO_DISTRIBUTION
RANDOM_HARVESTER_DISTRIBUTION
RANDOM_CLUSTER_DISTRIBUTION
RANDOM_CLUSTER_LINKED_DISTRIBUTION
RANDOM_COMBINATION_DISTRIBUTION
COUNT_
```

<a id="eCraftingRotationStyle"></a>
### eCraftingRotationStyle

```
enum eCraftingRotationStyle
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_crafting.nut`

```
DAILY
WEEKLY
HOURLY
PERMANENT
LOADOUT_BASED
SEASONAL
PERK
COUNT_
```

<a id="eFiringRangeChallengeType"></a>
### eFiringRangeChallengeType

```
enum eFiringRangeChallengeType
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

```
FR_CHALLENGE_TYPE_TARGETS_HIT
FR_CHALLENGE_TYPE_BEST_DAMAGE
FR_CHALLENGE_TYPE_BEST_TIME
```

<a id="eGladCardDisplaySituation"></a>
### eGladCardDisplaySituation

```
enum eGladCardDisplaySituation
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_gladiator_cards.nut`
- This enum is also present in rtk_behavior_gladiator.h/cpp - RTKGladiatorCard_DisplaySituation_e, make sure to keep it updated

```
_INVALID
DEATH_BOX_STILL
APEX_SCREEN_STILL
SPECTATE_ANIMATED
GAME_INTRO_CHAMPION_SQUAD_ANIMATED
GAME_INTRO_CHAMPION_SQUAD_STILL
GAME_INTRO_MY_SQUAD_ANIMATED
GAME_INTRO_MY_SQUAD_STILL
WEAPON_INSPECT_OVERLAY_ANIMATED
DEATH_OVERLAY_ANIMATED
SQUAD_MANAGEMENT_PAGE_ANIMATED
EOG_SCREEN_LOCAL_SQUAD_ANIMATED
EOG_SCREEN_WINNING_SQUAD_ANIMATED
MENU_CUSTOMIZE_ANIMATED
MENU_LOOT_CEREMONY_ANIMATED
DEV_ANIMATED
_COUNT
```

<a id="eGladCardLifestateOverride"></a>
### eGladCardLifestateOverride

```
enum eGladCardLifestateOverride
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
NONE = 0
ALIVE = 1
DEAD = 2
```

<a id="eGladCardPresentation"></a>
### eGladCardPresentation

```
enum eGladCardPresentation
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_gladiator_cards.nut`
- This enum is also present in rtk_behavior_gladiator.h/cpp - RTKGladiatorCard_Presentation_e, make sure to keep it updated

```
OFF
_MARK_FRONT_START
FRONT_DETAILS
PROTO_FRONT_DETAILS_NO_BADGES
FRONT_CLEAN
FRONT_STANCE_ONLY
FRONT_FRAME_ONLY
_MARK_BACK_START
FULL_BOX
_MARK_FRONT_END
BACK
_MARK_BACK_END
```

<a id="eGladCardPreviewCommandType"></a>
### eGladCardPreviewCommandType

```
enum eGladCardPreviewCommandType
```
- kind script; VM CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_gladiator_cards.nut`; differs between VMs

```
CHARACTER
SKIN
FRAME
STANCE
BADGE
TRACKER_STAT
TRACKER_ART
RANKED_SHOULD_SHOW
RANKED_DATA
ARENAS_RANKED_SHOULD_SHOW
ARENAS_RANKED_DATA
NAME
RANKED_DATA_PREV
MELEE_SKIN
USER_INFO_UPDATED
```

<a id="eGladCardPreviewCommandType"></a>
### eGladCardPreviewCommandType

```
enum eGladCardPreviewCommandType
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/sh_gladiator_cards.nut`; differs between VMs

```
CHARACTER
SKIN
FRAME
STANCE
BADGE
TRACKER_STAT
TRACKER_ART
RANKED_SHOULD_SHOW
RANKED_DATA
ARENAS_RANKED_SHOULD_SHOW
ARENAS_RANKED_DATA
NAME
RANKED_DATA_PREV
MELEE_SKIN
USER_INFO_UPDATED
TRACKER
```

<a id="eGunRangeTargetTypes"></a>
### eGunRangeTargetTypes

```
enum eGunRangeTargetTypes
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/_staging_area.gnut`

```
SPINNING
FOLDING
```

<a id="eHarvesterState"></a>
### eHarvesterState

```
enum eHarvesterState
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_crafting.nut`

```
EMPTY
FULL
CLOSED
COUNT_
```

<a id="eHatchState"></a>
### eHatchState

```
enum eHatchState
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

```
LOCKED
UNLOCKED
COUNTDOWN
OPEN
```

<a id="eKickPartyMemberSource"></a>
### eKickPartyMemberSource

```
enum eKickPartyMemberSource
```
- kind script; VM CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_squad_requeue.nut`

```
SQUAD_OPT_IN
START_MATCHMAKE
```

<a id="eLootBinCompartment"></a>
### eLootBinCompartment

```
enum eLootBinCompartment
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_lootbin.gnut`

```
REGULAR
SECRET
BOTH
_COUNT
```

<a id="eLootBinResetSystemType"></a>
### eLootBinResetSystemType

```
enum eLootBinResetSystemType
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

```
NONE
SINGLE_ROUND
MULTI_ROUND
```

<a id="eLootBinSequenceKind"></a>
### eLootBinSequenceKind

```
enum eLootBinSequenceKind
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_lootbin.gnut`

```
OPEN_REGULAR
OPEN_SECRET
OPEN_BOTH
CLOSE_REGULAR
CLOSE_BOTH
```

<a id="eMarvinState"></a>
### eMarvinState

```
enum eMarvinState
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_loot_marvin.nut`

```
DISABLED
READY_FOR_POWERUP
POWERING_UP
ACTIVE
DISPENSING
POWERING_DOWN
PERMANENTLY_DISABLED
```

<a id="eMatchBehaviorFlags"></a>
### eMatchBehaviorFlags

```
enum eMatchBehaviorFlags
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/_match_behavior.gnut`

```
FIRST_PICK = (1 << 0)
LAST_PICK = (1 << 1)
FAVORITE_TAKEN = (1 << 2)
JUMPMASTER = (1 << 3)
SOLO_LAUNCH = (1 << 4)
SQUADREVEAL_DISCONNECT = (1 << 5)
SKYDIVE_DISCONNECT = (1 << 6)
RESPAWNABLE_DISCONNECT = (1 << 7)
UNEXPECTED_DISCONNECT = (1 << 8)
DEATH_SUICIDE = (1 << 9)
ABANDONED_MATCH = (1 << 10)
```

<a id="eMatchPreferenceFlags"></a>
### eMatchPreferenceFlags

```
enum eMatchPreferenceFlags
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/_match_preferences.gnut`

```
LAST_SQUAD_INVITE_OPT_OUT = (1 << 0)
CROSSPLAY_INVITE_AUTO_DENY = (1 << 1)
JUMPMASTER_OPT_IN = (1 << 2)
```

<a id="eMenuMusicContext"></a>
### eMenuMusicContext

```
enum eMenuMusicContext
```
- kind script; VM UI; family mp; enum; source `scripts/vscripts/mp/sh_music.gnut`

```
NONE
MAIN_MENU
LOBBY
CUSTOM
```

<a id="Emote_AnimEvent_SpawnModelInWorld"></a>
### Emote_AnimEvent_SpawnModelInWorld

```
void Emote_AnimEvent_SpawnModelInWorld( entity player, string attachPoint, string modelKey )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="Emote_AnimEvent_SpawnSprayInWorld"></a>
### Emote_AnimEvent_SpawnSprayInWorld

```
void Emote_AnimEvent_SpawnSprayInWorld( entity weapon, string modelKey, string airOffset, string surfaceDist )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="Emote_GetCharacterForPlayer"></a>
### Emote_GetCharacterForPlayer

```
ItemFlavor Emote_GetCharacterForPlayer( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`
- A body override (custom model) borrows a legend's animation rig; emotes follow the rig, not the loadout legend.

<a id="Emote_StopEmoteNow"></a>
### Emote_StopEmoteNow

```
void Emote_StopEmoteNow( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="EmoteCameraData"></a>
### EmoteCameraData

```
struct EmoteCameraData
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_emotes.nut`

```
entity camera
entity mover
int emoteFlavorIndex = -1
bool animationControlled = false
string activeCameraAttachment = ""
float maxPitch = CAMPOS_MAX_PITCH_TO_PLAYER
float minPitch = CAMPOS_MIN_PITCH_TO_PLAYER
float pitchSpeed = CAM_PITCH_SPEED
float pitchSpeedMax = CAM_PITCH_SPEED_MAX
float yawSpeed = CAM_YAW_SPEED
float yawSpeedMax = CAM_YAW_SPEED_MAX
float camSpeedDrag = CAM_SPEED_DRAG
float camDistScalar = CAM_DIST_SCALAR
vector posAnchorOffset = EYE_HEIGHT_OFFSET_APPROX
bool useLookTarget = true
float __currentPitchSpeed = 0
float __currentYawSpeed = 0
string posAnchorAttach = " "
string lookTargetAttach = " "
float dofFarDistance = DOF_FAR_DISTANCE
float dofVariableBlur = DOF_VARIABLE_BLUR
```

<a id="EmoteIcon_PopulateNestedRui"></a>
### EmoteIcon_PopulateNestedRui

```
void EmoteIcon_PopulateNestedRui( var rui, ItemFlavor item, int ornull overrideDataInt )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="eMoverStates"></a>
### eMoverStates

```
enum eMoverStates
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/sh_gondola_mover.nut`

```
MOVE_FORWARD_CURRENT_PATH
MOVE_FORWARD
_COUNT
```

<a id="EnableCloak"></a>
### EnableCloak

```
void EnableCloak( entity player, float duration, float fadeIn = CLOAK_FADE_IN )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/player_cloak.nut`

<a id="EnableCloakForever"></a>
### EnableCloakForever

```
string EnableCloakForever( entity player, float fadeIn = CLOAK_FADE_IN )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/player_cloak.nut`

<a id="EnableEntityOutOfBounds"></a>
### EnableEntityOutOfBounds

```
void EnableEntityOutOfBounds( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="EnableSpawnpoint"></a>
### EnableSpawnpoint

```
void EnableSpawnpoint( entity spawnpoint )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="Enlarge_StartRUICountdown"></a>
### Enlarge_StartRUICountdown

```
void Enlarge_StartRUICountdown( entity ent, float duration )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="ENLARGED_MOD_NAME"></a>
### ENLARGED_MOD_NAME

```
const string ENLARGED_MOD_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="EntityFire"></a>
### EntityFire

```
void EntityFire( entity ent, string fire )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="EntityFireDelayed"></a>
### EntityFireDelayed

```
void EntityFireDelayed( entity ent, string fire, string parm, float delay )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ePingMapIcons"></a>
### ePingMapIcons

```
enum ePingMapIcons
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_airdrops.gnut`

```
PULSE_DEFAULT
PULSE_HEX
PULSE_DIAMOND
_count
```

<a id="ePINKillreplayExitReason"></a>
### ePINKillreplayExitReason

```
enum ePINKillreplayExitReason
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/pintelemetry.gnut`

```
EXPIRED
ERROR
SKIPPED
```

<a id="ePINPromoMessageStatus"></a>
### ePINPromoMessageStatus

```
enum ePINPromoMessageStatus
```
- kind script; VM CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

```
CLICK
IMPRESSION
CONVERSION
```

<a id="ePINVehicleInteractLeaveReason"></a>
### ePINVehicleInteractLeaveReason

```
enum ePINVehicleInteractLeaveReason
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/pintelemetry.gnut`

```
NONE
VOLUNTARY
EJECTED
BLEEDOUT
KILLED
ABILITY
TURRET_DESTROYED
TURRET_DISABLED
TURRET_OTHER
OTHER
_count
```

<a id="ePropPlacementType"></a>
### ePropPlacementType

```
const table<string, string> ePropPlacementType = 
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sv_prop_placement_utilities.nut`

<a id="eRequeueOptInChoice"></a>
### eRequeueOptInChoice

```
enum eRequeueOptInChoice
```
- kind script; VM CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_squad_requeue.nut`

```
NONE
SQUAD
PARTY
```

<a id="eReusableRespawnBeaconState"></a>
### eReusableRespawnBeaconState

```
enum eReusableRespawnBeaconState
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

```
AVAILABLE
COOLDOWN
USED
INVALID
_count
```

<a id="eReviveTypes"></a>
### eReviveTypes

```
enum eReviveTypes
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_bleedout.gnut`

```
FRIENDLY
RECRUIT
COUNT
SELF
```

<a id="eSkydiveLauncherAirControlType"></a>
### eSkydiveLauncherAirControlType

```
enum eSkydiveLauncherAirControlType
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`

```
DEFAULT
LIMITED
FULL
```

<a id="eSkydiveLauncherSFX"></a>
### eSkydiveLauncherSFX

```
enum eSkydiveLauncherSFX
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`

```
IDLE
CHARGE
LAUNCH_1P
LAUNCH_3P
AIRBORNE_1P
AIRBORNE_3P
```

<a id="eSkydiveLauncherType"></a>
### eSkydiveLauncherType

```
enum eSkydiveLauncherType
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`
- SHARED

```
DEFAULT
SHORT_HEIGHT
GRAVITY_CANNON
GRAVITY_MINI
IMC_ARMORY
ZIPRAIL
```

<a id="eStatCardGameMode"></a>
### eStatCardGameMode

```
enum eStatCardGameMode
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

```
BATTLE_ROYALE
ARENAS
_count
UNKNOWN
```

<a id="eStatCardType"></a>
### eStatCardType

```
enum eStatCardType
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

```
CAREER
SEASON
RANKEDPERIOD
RANKEDCAREER
UNKNOWN
_count
```

<a id="eStickerObjectType"></a>
### eStickerObjectType

```
enum eStickerObjectType
```
- kind script; VM SERVER, CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_stickers.nut`

```
injector
shield_cell
shield_battery
phoenix_kit
```

<a id="eTeleportPhase"></a>
### eTeleportPhase

```
enum eTeleportPhase
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_common_story_events.nut`

```
DISABLED
PHASE_1
PHASE_2
PHASE_3
_count
```

<a id="eThreatDetectionZoneType"></a>
### eThreatDetectionZoneType

```
enum eThreatDetectionZoneType
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/_threat_detection.gnut`

```
TRAP = TDT_FIRST_ZONE
AMBUSH
BOMBARDMENT
PING
KILLZONE
GRENADE
SONAR
VIEW
```

<a id="eTrackerType"></a>
### eTrackerType

```
enum eTrackerType
```
- kind script; VM CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
STAT
ART
BOTH
```

<a id="eTrainDriverGoals"></a>
### eTrainDriverGoals

```
enum eTrainDriverGoals
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/sh_desertlands_train.nut`

```
RANDOM_STATION
CHASE_CIRCLE
_COUNT
```

<a id="eTrainStates"></a>
### eTrainStates

```
enum eTrainStates
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/sh_desertlands_train.nut`

```
START_FORWARD
START_FORWARD_CURRENT_PATH
ABLE_TO_MANUALLY_DECELERATE
DECELERATE
STOPPED_AT_UNKNOWN_SPOT
STOPPED_AT_STATION
ABOUT_TO_LEAVE_STATION
_COUNT
```

<a id="eTurboBRTeamType"></a>
### eTurboBRTeamType

```
enum eTurboBRTeamType
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_poiplayerspawning.nut`

```
INVALID = -1
LOWERMMR
HUMAN
MIXED
BOTS
COUNT_
```

<a id="eTutorialContext"></a>
### eTutorialContext

```
enum eTutorialContext
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/_sh_tutorial.gnut`; differs between VMs

```
NONE = -1
MOVEMENT = 0
MOVEMENT_SLIDE
LOOT_BIN
LOOT_BIN_ITEMS
HEALTH
HEALTH_PICKUP_DONE
HEALTH_PICKUP_USED
HEALTH_DONE
WEAPON_LOOT_BIN
WEAPON_PICKUP
WEAPON_PICKUP_DONE
WEAPON
WEAPON_AMMO
WEAPN_RELOAD
WEAPON_SWAP
WEAPON_SWAP_DONE
PING
PING_COMPLETED
PATHFINDER
PATHFINDER_INTRO
REVIVE
REVIVE_DONE
HEALING_DRONE
HEALING_DRONE_DONE
PICK_UP_DNA
RESPAWN_CHAMBER
RESPAWN_CHAMBER_DONE
ULTIMATE
ULTIMATE_DONE
PRELAUNCH
FREEFALL
_count
```

<a id="eTutorialContext"></a>
### eTutorialContext

```
enum eTutorialContext
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/_sh_tutorial.gnut`; differs between VMs

```
NONE = -1
MOVEMENT = 0
MOVEMENT_SLIDE
LOOT_BIN
LOOT_BIN_ITEMS
HEALTH
HEALTH_PICKUP_DONE
HEALTH_PICKUP_USED
HEALTH_DONE
WEAPON_LOOT_BIN
WEAPON_PICKUP
WEAPON_PICKUP_DONE
WEAPON
WEAPON_AMMO
WEAPN_RELOAD
WEAPON_SWAP
WEAPON_SWAP_DONE
PING
PING_COMPLETED
PATHFINDER
PATHFINDER_INTRO
REVIVE
REVIVE_DONE
HEALING_DRONE
HEALING_DRONE_DONE
PICK_UP_DNA
RESPAWN_CHAMBER
RESPAWN_CHAMBER_DONE
ULTIMATE
ULTIMATE_DONE
PRELAUNCH
FREEFALL
ORDNANCE
ORDNANCE_DONE
_count
```

<a id="eUniversalSetIndex"></a>
### eUniversalSetIndex

```
enum eUniversalSetIndex
```
- kind script; VM CLIENT, UI; family mp; enum; source `scripts/vscripts/mp/sh_universal_melees.nut`

```
_EMPTY = -1
HOOK_SWORD = 0
KARAMBIT_BASE = 1
KARAMBIT_RECOLOR_1 = 2
KARAMBIT_RECOLOR_2 = 3
KARAMBIT_RECOLOR_3 = 4
KARAMBIT_RECOLOR_4 = 5
KARAMBIT_RECOLOR_5 = 6
POWER_SWORD_BASE = 7
POWER_SWORD_RECOLOR_1 = 8
POWER_SWORD_RECOLOR_2 = 9
POWER_SWORD_RECOLOR_3 = 10
SCEPTER_BASE = 11
SCEPTER_RECOLOR_1 = 12
SCEPTER_RECOLOR_2 = 13
SCEPTER_RECOLOR_3 = 14
BAT_BASE = 15
BAT_RECOLOR_1 = 16
BAT_RECOLOR_2 = 17
BAT_RECOLOR_3 = 18
KATANAS_BASE = 19
KATANAS_RECOLOR_1 = 20
KATANAS_RECOLOR_2 = 21
KATANAS_RECOLOR_3 = 22
WHIP_BASE = 23
BREACH_WHIP_BASE = 24
BEAMSABER_BASE = 25
BEAMSABER_RECOLOR_1 = 26
BEAMSABER_RECOLOR_2 = 27
BEAMSABER_RECOLOR_3 = 28
TONFAS_BASE = 29
TONFAS_RECOLOR_1 = 30
TONFAS_RECOLOR_2 = 31
TONFAS_RECOLOR_3 = 32
ENERGY_BALL_COLLAB = 34
```

<a id="eWheelInputType"></a>
### eWheelInputType

```
enum eWheelInputType
```
- kind script; VM CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_comms_menu.nut`

```
NONE
USE
EQUIP
REQUEST
CRAFT
_count
```

<a id="EXTENDED_BOMBARDMENT_HEIGHT"></a>
### EXTENDED_BOMBARDMENT_HEIGHT

```
const float EXTENDED_BOMBARDMENT_HEIGHT = 25000.0
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_bombardment_utility.gnut`

<a id="FadePlayerView"></a>
### FadePlayerView

```
void FadePlayerView( entity player, float duration, table<string, bool> e )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="FightersGearPicker_ApplyNagSkin"></a>
### FightersGearPicker_ApplyNagSkin

```
void FightersGearPicker_ApplyNagSkin( var rui )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="FightersGearPicker_Open"></a>
### FightersGearPicker_Open

```
void FightersGearPicker_Open(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="FightersGearPicker_ResetSelection"></a>
### FightersGearPicker_ResetSelection

```
void FightersGearPicker_ResetSelection(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="FilterSpawnpointsByTeam"></a>
### FilterSpawnpointsByTeam

```
void FilterSpawnpointsByTeam( array<entity> spawnpoints, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="FindDropshipDeployNodes"></a>
### FindDropshipDeployNodes

```
table<int,NodeFP> FindDropshipDeployNodes( vector deployOrigin, vector deployAngles, bool amortize = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_goblin_dropship.nut`

<a id="FindSpawnPoint"></a>
### FindSpawnPoint

```
entity FindSpawnPoint( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="FindStartSpawnPoint"></a>
### FindStartSpawnPoint

```
entity FindStartSpawnPoint( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="FindViewPoint"></a>
### FindViewPoint

```
entity FindViewPoint( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="FinishClientScriptInitialization"></a>
### FinishClientScriptInitialization

```
void FinishClientScriptInitialization( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`
- This server will receive this command from the client once they have loaded/run all of their scripts Any client hud initialization should be done here

<a id="FIRING_RANGE_EE_1_SCRIPTNAME"></a>
### FIRING_RANGE_EE_1_SCRIPTNAME

```
const string FIRING_RANGE_EE_1_SCRIPTNAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/cl_staging_area_ee.gnut`

<a id="FIRING_RANGE_EE_2_SCRIPTNAME"></a>
### FIRING_RANGE_EE_2_SCRIPTNAME

```
const string FIRING_RANGE_EE_2_SCRIPTNAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/cl_staging_area_ee.gnut`

<a id="FiringRange_AddToPermanentDeployableQuota"></a>
### FiringRange_AddToPermanentDeployableQuota

```
void FiringRange_AddToPermanentDeployableQuota( entity ent, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FiringRange_AddToRemoveOnCharacterChange"></a>
### FiringRange_AddToRemoveOnCharacterChange

```
void FiringRange_AddToRemoveOnCharacterChange( entity ent, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FiringRange_Banners_Init"></a>
### FiringRange_Banners_Init

```
void FiringRange_Banners_Init( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FiringRange_CleanUpPlayerPermanents"></a>
### FiringRange_CleanUpPlayerPermanents

```
void FiringRange_CleanUpPlayerPermanents( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FiringRange_IsCharacterSwitchingEnabled"></a>
### FiringRange_IsCharacterSwitchingEnabled

```
bool FiringRange_IsCharacterSwitchingEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FiringRange_PlayerCanSelfRevive"></a>
### FiringRange_PlayerCanSelfRevive

```
bool FiringRange_PlayerCanSelfRevive( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FiringRange_PrePlayerChangedCharacterSetup"></a>
### FiringRange_PrePlayerChangedCharacterSetup

```
void FiringRange_PrePlayerChangedCharacterSetup( entity player, ItemFlavor character )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FiringRangeChallengeRegistrationData"></a>
### FiringRangeChallengeRegistrationData

```
struct FiringRangeChallengeRegistrationData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

```
string challengeName
string challengeInteractStr
string challengeStartHint
string challengeKey
vector gunRackOrigin
vector gunRackAngles
string gunRackScriptName
string weaponRef
array < string > weaponMods
asset weaponMdl
asset rewardTracker
int challengeType
float challengeTime = 0.0
string borderName = ""
int borderType = 0
string outOfBoundsTriggerScriptName = ""
StatTemplate& statTemplate
vector playerTeleportPosition
array <vector> squadSafePosition
array < string > postGameStats
void functionref( entity ) challengeSetupFunc
void functionref( entity ) challengeStartFunc
void functionref( int ) challengeCleanUpFunc
void functionref( entity, bool ) challengePostFunc
```

<a id="FiringRangeGameMode_Init"></a>
### FiringRangeGameMode_Init

```
void FiringRangeGameMode_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FLIGHT_PATH_DEBUG"></a>
### FLIGHT_PATH_DEBUG

```
const bool FLIGHT_PATH_DEBUG = false
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_goblin_dropship.nut`

<a id="ForceEliminationModeWinner"></a>
### ForceEliminationModeWinner

```
void ForceEliminationModeWinner(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ForceMatchEnd"></a>
### ForceMatchEnd

```
void ForceMatchEnd(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="ForceResolutionEnd"></a>
### ForceResolutionEnd

```
void ForceResolutionEnd(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ForceTeamWin"></a>
### ForceTeamWin

```
void ForceTeamWin( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="FR_CleanupNessieForRealm"></a>
### FR_CleanupNessieForRealm

```
void FR_CleanupNessieForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_DynamicStats_OnDummieKilled"></a>
### FR_DynamicStats_OnDummieKilled

```
void FR_DynamicStats_OnDummieKilled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_DynStats_Hide_RUI"></a>
### FR_DynStats_Hide_RUI

```
bool FR_DynStats_Hide_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_DynStats_SetSuppressed"></a>
### FR_DynStats_SetSuppressed

```
void FR_DynStats_SetSuppressed( bool suppressed )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_DynStats_Show_RUI"></a>
### FR_DynStats_Show_RUI

```
void FR_DynStats_Show_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_DynTimer_Hide_RUI"></a>
### FR_DynTimer_Hide_RUI

```
bool FR_DynTimer_Hide_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_DynTimer_Show_RUI"></a>
### FR_DynTimer_Show_RUI

```
void FR_DynTimer_Show_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_GetPartyLeader"></a>
### FR_GetPartyLeader

```
entity FR_GetPartyLeader( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_ManageNessiesForRealm"></a>
### FR_ManageNessiesForRealm

```
void FR_ManageNessiesForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_CheckCurrentWeapons"></a>
### FR_Nessie_CheckCurrentWeapons

```
void FR_Nessie_CheckCurrentWeapons( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_DidKnifeLobShot"></a>
### FR_Nessie_DidKnifeLobShot

```
void FR_Nessie_DidKnifeLobShot( entity dummie )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_EnterZone"></a>
### FR_Nessie_EnterZone

```
void FR_Nessie_EnterZone( entity player, int zoneID )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_GetRedNessieWeapons"></a>
### FR_Nessie_GetRedNessieWeapons

```
array< string > FR_Nessie_GetRedNessieWeapons(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_OnDamagedEntity"></a>
### FR_Nessie_OnDamagedEntity

```
void FR_Nessie_OnDamagedEntity( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_OnDummyKilled"></a>
### FR_Nessie_OnDummyKilled

```
void FR_Nessie_OnDummyKilled( entity player, entity dummie )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_OnQuipUsed"></a>
### FR_Nessie_OnQuipUsed

```
void FR_Nessie_OnQuipUsed( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_OnUseChargeTower"></a>
### FR_Nessie_OnUseChargeTower

```
void FR_Nessie_OnUseChargeTower( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_OnUseVendingMachine"></a>
### FR_Nessie_OnUseVendingMachine

```
void FR_Nessie_OnUseVendingMachine( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_Nessie_OnVoidNexusUsed"></a>
### FR_Nessie_OnVoidNexusUsed

```
void FR_Nessie_OnVoidNexusUsed( entity player, vector portalOrigin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="FR_ResidentDummies_CreateInRealm"></a>
### FR_ResidentDummies_CreateInRealm

```
void FR_ResidentDummies_CreateInRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Create the Resident Dummies for the realm.

<a id="FR_ResidentDummies_DestroyInRealm"></a>
### FR_ResidentDummies_DestroyInRealm

```
void FR_ResidentDummies_DestroyInRealm( int realm, bool endRespawnThreads = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FR_Settings_Hide_RUI"></a>
### FR_Settings_Hide_RUI

```
void FR_Settings_Hide_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_Settings_Hide_RUI_If_Shown"></a>
### FR_Settings_Hide_RUI_If_Shown

```
bool FR_Settings_Hide_RUI_If_Shown(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_Settings_HUD_SetFCDummies_Off"></a>
### FR_Settings_HUD_SetFCDummies_Off

```
void FR_Settings_HUD_SetFCDummies_Off(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_Settings_HUD_SetFCDummies_On"></a>
### FR_Settings_HUD_SetFCDummies_On

```
void FR_Settings_HUD_SetFCDummies_On(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_Settings_Show_RUI"></a>
### FR_Settings_Show_RUI

```
void FR_Settings_Show_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FR_Settings_Toggle_RUI"></a>
### FR_Settings_Toggle_RUI

```
void FR_Settings_Toggle_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FRBoolSetting_Get"></a>
### FRBoolSetting_Get

```
bool FRBoolSetting_Get( int realm, int settingType )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Get a bool setting from the game.

<a id="FRBoolSetting_Set"></a>
### FRBoolSetting_Set

```
void FRBoolSetting_Set( int realm, int settingType, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Set a bool setting to the game.

<a id="FRC_AddCleanupEnt"></a>
### FRC_AddCleanupEnt

```
void FRC_AddCleanupEnt( entity ent, int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="FRC_ClientToServer_TryLeaveChallenge"></a>
### FRC_ClientToServer_TryLeaveChallenge

```
void FRC_ClientToServer_TryLeaveChallenge( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="FRC_IsChallengeActive"></a>
### FRC_IsChallengeActive

```
bool FRC_IsChallengeActive( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="FRC_IsEnabled"></a>
### FRC_IsEnabled

```
bool FRC_IsEnabled(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="FRC_IsPlayerActiveForChallenge"></a>
### FRC_IsPlayerActiveForChallenge

```
bool FRC_IsPlayerActiveForChallenge( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="FRC_RegisterChallenge"></a>
### FRC_RegisterChallenge

```
void FRC_RegisterChallenge( string challengeKey, FiringRangeChallengeRegistrationData data )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="FRC_UpdateScore"></a>
### FRC_UpdateScore

```
void FRC_UpdateScore( entity player, int damage, int hitGroup )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="FRC_UpdateState"></a>
### FRC_UpdateState

```
void FRC_UpdateState( entity player, int state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="FRDummie_BehaviorData_Get"></a>
### FRDummie_BehaviorData_Get

```
table< int, bool > FRDummie_BehaviorData_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FRDummie_StrafeDurationIndexToLabel"></a>
### FRDummie_StrafeDurationIndexToLabel

```
string FRDummie_StrafeDurationIndexToLabel( int index )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FRDummie_StrafeDurationIndexToSeconds"></a>
### FRDummie_StrafeDurationIndexToSeconds

```
float FRDummie_StrafeDurationIndexToSeconds( int index )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`
- ----- Dummie strafe-duration step list (bodies -- forward-declared near the top of this file, alongside the eFRSettingType-adjacent shared helpers). Shared by both realms: SERVER (ai/_ai_dummie.gnut reads the seconds value to drive the strafe thread) and CLIENT (settings menu / obituary notify need the display label). Kept as a small index (not raw centiseconds) because UCB_SV_FRSetting_Change_Int's networked value arg is wire-capped at FRINTSETTINGS_MAXSELECTIONS.

<a id="FRDummies_Get"></a>
### FRDummies_Get

```
array< entity > FRDummies_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRIENDLY_SPAWNPOINT_RATING_CAP"></a>
### FRIENDLY_SPAWNPOINT_RATING_CAP

```
const float FRIENDLY_SPAWNPOINT_RATING_CAP = 1.25
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/spawn.nut`

<a id="FRIntSetting_Get"></a>
### FRIntSetting_Get

```
int FRIntSetting_Get( int realm, int settingType )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Get a int setting from the game.

<a id="FRIntSetting_Set"></a>
### FRIntSetting_Set

```
void FRIntSetting_Set( int realm, int settingType, int value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Set a int setting to the game.

<a id="FRONTLINE_DISTANCE_MULTIPLIER"></a>
### FRONTLINE_DISTANCE_MULTIPLIER

```
const float FRONTLINE_DISTANCE_MULTIPLIER = -2.0
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/spawn.nut`

<a id="FRReplenishAmmoBrick"></a>
### FRReplenishAmmoBrick

```
void FRReplenishAmmoBrick( entity ent, int initialCount, entity deathbox )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRReplenishLootFromBlackMarketMerge"></a>
### FRReplenishLootFromBlackMarketMerge

```
void FRReplenishLootFromBlackMarketMerge( entity ent, bool isVendingMachine )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRS_NetVar_Get_Bool"></a>
### FRS_NetVar_Get_Bool

```
bool FRS_NetVar_Get_Bool( entity player, int settingType )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FRS_NetVar_Get_Int"></a>
### FRS_NetVar_Get_Int

```
int FRS_NetVar_Get_Int( entity player, int settingType )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FRS_PVar_Get_Bool"></a>
### FRS_PVar_Get_Bool

```
bool FRS_PVar_Get_Bool( entity player, int settingType )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FRSetting_3rdPerson_IsOn"></a>
### FRSetting_3rdPerson_IsOn

```
bool FRSetting_3rdPerson_IsOn( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FRSetting_DummieHelmetMatchShields_Get"></a>
### FRSetting_DummieHelmetMatchShields_Get

```
bool FRSetting_DummieHelmetMatchShields_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieHelmetMatchShields_Set"></a>
### FRSetting_DummieHelmetMatchShields_Set

```
void FRSetting_DummieHelmetMatchShields_Set( int realm, bool setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieHighlightsOn_Get"></a>
### FRSetting_DummieHighlightsOn_Get

```
bool FRSetting_DummieHighlightsOn_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Get and Set functions for eFRSettingType.DUMMIEHIGHLIGHTSON

<a id="FRSetting_DummieHighlightsOn_Set"></a>
### FRSetting_DummieHighlightsOn_Set

```
void FRSetting_DummieHighlightsOn_Set( int realm, bool setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieInvincible_Get"></a>
### FRSetting_DummieInvincible_Get

```
bool FRSetting_DummieInvincible_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieInvincible_Set"></a>
### FRSetting_DummieInvincible_Set

```
void FRSetting_DummieInvincible_Set( int realm, bool setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieMovement_Get"></a>
### FRSetting_DummieMovement_Get

```
int FRSetting_DummieMovement_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieMovement_Set"></a>
### FRSetting_DummieMovement_Set

```
void FRSetting_DummieMovement_Set( int realm, int setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieShieldLvl_Set"></a>
### FRSetting_DummieShieldLvl_Set

```
void FRSetting_DummieShieldLvl_Set( int realm, int shieldLvl )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieShooting_Get"></a>
### FRSetting_DummieShooting_Get

```
int FRSetting_DummieShooting_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieShooting_Set"></a>
### FRSetting_DummieShooting_Set

```
void FRSetting_DummieShooting_Set( int realm, int setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieSpawnDists_Get"></a>
### FRSetting_DummieSpawnDists_Get

```
int FRSetting_DummieSpawnDists_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieSpawnDists_Set"></a>
### FRSetting_DummieSpawnDists_Set

```
void FRSetting_DummieSpawnDists_Set( int realm, int setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieSpeed_Get"></a>
### FRSetting_DummieSpeed_Get

```
int FRSetting_DummieSpeed_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieSpeed_Set"></a>
### FRSetting_DummieSpeed_Set

```
void FRSetting_DummieSpeed_Set( int realm, int speed )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieStance_Get"></a>
### FRSetting_DummieStance_Get

```
int FRSetting_DummieStance_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieStance_Set"></a>
### FRSetting_DummieStance_Set

```
void FRSetting_DummieStance_Set( int realm, int setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieStrafeDurationMax_Get"></a>
### FRSetting_DummieStrafeDurationMax_Get

```
int FRSetting_DummieStrafeDurationMax_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieStrafeDurationMax_Set"></a>
### FRSetting_DummieStrafeDurationMax_Set

```
void FRSetting_DummieStrafeDurationMax_Set( int realm, int setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieStrafeDurationMin_Get"></a>
### FRSetting_DummieStrafeDurationMin_Get

```
int FRSetting_DummieStrafeDurationMin_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DummieStrafeDurationMin_Set"></a>
### FRSetting_DummieStrafeDurationMin_Set

```
void FRSetting_DummieStrafeDurationMin_Set( int realm, int setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_DynamicDummiesOn_Get"></a>
### FRSetting_DynamicDummiesOn_Get

```
bool FRSetting_DynamicDummiesOn_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Get and Set functions for eFRSettingType.DYNAMICDUMMIESON

<a id="FRSetting_DynamicDummiesOn_Set"></a>
### FRSetting_DynamicDummiesOn_Set

```
void FRSetting_DynamicDummiesOn_Set( int realm, bool setting )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_InfiniteReloads_Restore_From_NetVar"></a>
### FRSetting_InfiniteReloads_Restore_From_NetVar

```
void FRSetting_InfiniteReloads_Restore_From_NetVar( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FRSetting_ShieldLevel_Get"></a>
### FRSetting_ShieldLevel_Get

```
int FRSetting_ShieldLevel_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_TargetSpeed_Get"></a>
### FRSetting_TargetSpeed_Get

```
int FRSetting_TargetSpeed_Get( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSetting_TargetSpeed_Set"></a>
### FRSetting_TargetSpeed_Set

```
void FRSetting_TargetSpeed_Set( int realm, int targetSpeed )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FRSettings_Client_Update"></a>
### FRSettings_Client_Update

```
void FRSettings_Client_Update(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="FullCombatDummies_IsEnabled"></a>
### FullCombatDummies_IsEnabled

```
bool FullCombatDummies_IsEnabled( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FullCombatDummies_Start_ByPlayer"></a>
### FullCombatDummies_Start_ByPlayer

```
void FullCombatDummies_Start_ByPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FullCombatDummies_Stop_ByPlayer"></a>
### FullCombatDummies_Stop_ByPlayer

```
void FullCombatDummies_Stop_ByPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="FX_ATTACH_ROOT_NAME"></a>
### FX_ATTACH_ROOT_NAME

```
const string FX_ATTACH_ROOT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="FX_LOOT_ROLLER_EXPLOSION"></a>
### FX_LOOT_ROLLER_EXPLOSION

```
const asset FX_LOOT_ROLLER_EXPLOSION = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="GameModeRemove"></a>
### GameModeRemove

```
bool GameModeRemove( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GameState_EntitiesDidLoad"></a>
### GameState_EntitiesDidLoad

```
void GameState_EntitiesDidLoad(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GameState_GetTimeLimitOverride"></a>
### GameState_GetTimeLimitOverride

```
float GameState_GetTimeLimitOverride(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GameState_HasRoundRestarted"></a>
### GameState_HasRoundRestarted

```
bool GameState_HasRoundRestarted(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GameState_Init"></a>
### GameState_Init

```
void GameState_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate.nut`

<a id="GameState_Init_MP"></a>
### GameState_Init_MP

```
void GameState_Init_MP(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GameState_OnPlayerChangedTeam"></a>
### GameState_OnPlayerChangedTeam

```
void GameState_OnPlayerChangedTeam( entity player, int oldTeam, int newTeam )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GameState_SetTimeLimitOverride"></a>
### GameState_SetTimeLimitOverride

```
void GameState_SetTimeLimitOverride( float timeLimitOverride )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GameStateDialog_Init"></a>
### GameStateDialog_Init

```
void GameStateDialog_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_game_state_dialog.nut`

<a id="GasCloud_HandleGasExposure_Copy"></a>
### GasCloud_HandleGasExposure_Copy

```
void GasCloud_HandleGasExposure_Copy( entity target, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="GasCloud_RampDamageBasedOnExposureTime_Copy"></a>
### GasCloud_RampDamageBasedOnExposureTime_Copy

```
void GasCloud_RampDamageBasedOnExposureTime_Copy( entity target, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="Get_CombatRange_Participants"></a>
### Get_CombatRange_Participants

```
array< entity > Get_CombatRange_Participants( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="Get_PlayerFacingDummiesByRealm"></a>
### Get_PlayerFacingDummiesByRealm

```
array< entity > Get_PlayerFacingDummiesByRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="Get_RespawnStatus_String_ForPlayer"></a>
### Get_RespawnStatus_String_ForPlayer

```
string Get_RespawnStatus_String_ForPlayer( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetActiveDropshipOrigin"></a>
### GetActiveDropshipOrigin

```
vector GetActiveDropshipOrigin( entity dropship )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetActiveMusicContext"></a>
### GetActiveMusicContext

```
int GetActiveMusicContext(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="GetActiveMusicPack"></a>
### GetActiveMusicPack

```
ItemFlavor ornull GetActiveMusicPack(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="GetActiveMusicTrack"></a>
### GetActiveMusicTrack

```
string GetActiveMusicTrack(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="GetAirdropForHitEnt"></a>
### GetAirdropForHitEnt

```
entity GetAirdropForHitEnt( entity hitEnt )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="GetAirdropPingColorIDFromRarityTier"></a>
### GetAirdropPingColorIDFromRarityTier

```
int GetAirdropPingColorIDFromRarityTier( int rarityTier )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="GetAllActiveDropshipOrigins"></a>
### GetAllActiveDropshipOrigins

```
array< vector > GetAllActiveDropshipOrigins(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetAllCharacterEmotesForCharacter"></a>
### GetAllCharacterEmotesForCharacter

```
array<ItemFlavor> GetAllCharacterEmotesForCharacter( ItemFlavor characterClass )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="GetAllChargePylons"></a>
### GetAllChargePylons

```
array< ChargePylonData > GetAllChargePylons(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="GetAllHatchDataGroups"></a>
### GetAllHatchDataGroups

```
table <string, array<HatchData> > GetAllHatchDataGroups(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="GetAllHolospraysForCharacter"></a>
### GetAllHolospraysForCharacter

```
array<ItemFlavor> GetAllHolospraysForCharacter( ItemFlavor characterClass )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="GetAllLootBins"></a>
### GetAllLootBins

```
array<entity> GetAllLootBins(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="GetAllLootBinsSMEA"></a>
### GetAllLootBinsSMEA

```
int GetAllLootBinsSMEA(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="GetAllLootRollerData"></a>
### GetAllLootRollerData

```
array<LootRollerData> GetAllLootRollerData(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="GetAllLootRollers"></a>
### GetAllLootRollers

```
array<entity> GetAllLootRollers(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="GetAllPlayersSortedByTeam"></a>
### GetAllPlayersSortedByTeam

```
table< int, array<entity> > GetAllPlayersSortedByTeam(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`
- Return a table which organizes all players into their teams

<a id="GetAllResinShards"></a>
### GetAllResinShards

```
array<entity> GetAllResinShards(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="GetAllRespawnBeacons"></a>
### GetAllRespawnBeacons

```
array<entity> GetAllRespawnBeacons(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetAllStickerObjectTypes"></a>
### GetAllStickerObjectTypes

```
array<int> GetAllStickerObjectTypes(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="GetAllSupplyShips"></a>
### GetAllSupplyShips

```
array<SupplyShip> GetAllSupplyShips(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_supply_ship.gnut`

<a id="GetAltSpawn"></a>
### GetAltSpawn

```
entity GetAltSpawn(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="GetAndSetRespawnAvailableBits"></a>
### GetAndSetRespawnAvailableBits

```
void GetAndSetRespawnAvailableBits( int index, int mask )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetAttackerForKillreplayFromDamageInfo"></a>
### GetAttackerForKillreplayFromDamageInfo

```
entity GetAttackerForKillreplayFromDamageInfo( entity damageInfoAttacker )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`
- If the attacker in damageinfo is an NPC that is owned by a player, for replay we consider the attacker to be that player and the inflictor to be their owned NPC

<a id="GetAttackerOrLastAttacker"></a>
### GetAttackerOrLastAttacker

```
entity GetAttackerOrLastAttacker( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetAttackerPlayerOrBossPlayer"></a>
### GetAttackerPlayerOrBossPlayer

```
entity GetAttackerPlayerOrBossPlayer( entity attacker )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetBadgeData"></a>
### GetBadgeData

```
GladCardBadgeDisplayData GetBadgeData( EHI playerEHI, ItemFlavor ornull character, int badgeIndex, ItemFlavor badge, int ornull overrideDataIntegerOrNull, bool showOneTierHigherThanIsUnlocked = false )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GetBestObserverTarget_MP"></a>
### GetBestObserverTarget_MP

```
entity GetBestObserverTarget_MP( entity observer, bool reverse )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="GetBloodhoundTTAssetsToPrecache"></a>
### GetBloodhoundTTAssetsToPrecache

```
bool GetBloodhoundTTAssetsToPrecache( array< string > models, array< string > particles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="GetBloodTTRewardPanelForLoot"></a>
### GetBloodTTRewardPanelForLoot

```
entity GetBloodTTRewardPanelForLoot( entity lootEnt )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="GetCausticTTAssetsToPrecache"></a>
### GetCausticTTAssetsToPrecache

```
bool GetCausticTTAssetsToPrecache( array< string > models, array< string > particles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="GetCausticTTCanisterFrameForLoot"></a>
### GetCausticTTCanisterFrameForLoot

```
entity GetCausticTTCanisterFrameForLoot( entity lootEnt )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="GetChatTitleColorForPlayer"></a>
### GetChatTitleColorForPlayer

```
vector GetChatTitleColorForPlayer( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="GetCombatRangeRealm"></a>
### GetCombatRangeRealm

```
int GetCombatRangeRealm( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="GetConnectedPlayers"></a>
### GetConnectedPlayers

```
array<entity> GetConnectedPlayers(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetContentsForRound"></a>
### GetContentsForRound

```
array< array<string> > GetContentsForRound( int dropIndex )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="GetCryptoTTAssetsToPrecache"></a>
### GetCryptoTTAssetsToPrecache

```
bool GetCryptoTTAssetsToPrecache( array< string > models, array< string > particles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="GetCurrentTargetSpeedForPlayerRealm"></a>
### GetCurrentTargetSpeedForPlayerRealm

```
int GetCurrentTargetSpeedForPlayerRealm( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="GetCustomIntroLength"></a>
### GetCustomIntroLength

```
float GetCustomIntroLength(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetCustomResolutionDuration"></a>
### GetCustomResolutionDuration

```
float GetCustomResolutionDuration(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetDamageOrigin"></a>
### GetDamageOrigin

```
vector GetDamageOrigin( var damageInfo, entity victim = null )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="GetDaysInactive"></a>
### GetDaysInactive

```
float GetDaysInactive( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="GetDaysSinceLastLogin"></a>
### GetDaysSinceLastLogin

```
float GetDaysSinceLastLogin( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="GetDefaultIconForCommsAction"></a>
### GetDefaultIconForCommsAction

```
asset GetDefaultIconForCommsAction( int commsAction )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="GetDesiredCustomMusic"></a>
### GetDesiredCustomMusic

```
string ornull GetDesiredCustomMusic(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="GetDifficultyLevel"></a>
### GetDifficultyLevel

```
int GetDifficultyLevel(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate.nut`

<a id="GetDisembarkPlayer"></a>
### GetDisembarkPlayer

```
entity GetDisembarkPlayer( entity titan )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetDistanceToNearestTeammate"></a>
### GetDistanceToNearestTeammate

```
float GetDistanceToNearestTeammate( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="GetEliminationStyle"></a>
### GetEliminationStyle

```
int GetEliminationStyle( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetEmbarkDisembarkPlayer"></a>
### GetEmbarkDisembarkPlayer

```
entity GetEmbarkDisembarkPlayer( entity titan )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetEmbarkPlayer"></a>
### GetEmbarkPlayer

```
entity GetEmbarkPlayer( entity titan )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetFiringRangeRealm"></a>
### GetFiringRangeRealm

```
int GetFiringRangeRealm( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Because I hate the function name GetPLayerStagingSquadRealm().

<a id="GetGameLostAnnouncement"></a>
### GetGameLostAnnouncement

```
string GetGameLostAnnouncement(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetGameModeUsedForEntityRemoval"></a>
### GetGameModeUsedForEntityRemoval

```
string GetGameModeUsedForEntityRemoval(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetGameWonAnnouncement"></a>
### GetGameWonAnnouncement

```
string GetGameWonAnnouncement(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetGasEmitters"></a>
### GetGasEmitters

```
array<entity> GetGasEmitters(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="GetHasGameTimedOut"></a>
### GetHasGameTimedOut

```
bool GetHasGameTimedOut(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetHatchDataGroupByDoorModel"></a>
### GetHatchDataGroupByDoorModel

```
HatchData GetHatchDataGroupByDoorModel( entity model )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="GetHatchDataGroupsById"></a>
### GetHatchDataGroupsById

```
array<HatchData> GetHatchDataGroupsById( string zoneId )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="GetHeadshotDamageMultiplierFromDamageInfo"></a>
### GetHeadshotDamageMultiplierFromDamageInfo

```
float GetHeadshotDamageMultiplierFromDamageInfo( var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetInflictorForKillreplayFromDamageInfo"></a>
### GetInflictorForKillreplayFromDamageInfo

```
entity GetInflictorForKillreplayFromDamageInfo( entity damageInfoAttacker, entity damageInfoInflictor )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`
- if the inflictor is a projectile shot by an NPC owned by a player, use the NPC as the inflictor

<a id="GetIsUnifiedRandomizerEnabled"></a>
### GetIsUnifiedRandomizerEnabled

```
bool GetIsUnifiedRandomizerEnabled(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sv_prop_placement_utilities.nut`

<a id="GetKillReplayAfterTime"></a>
### GetKillReplayAfterTime

```
float GetKillReplayAfterTime(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetKillReplayBeforeTime"></a>
### GetKillReplayBeforeTime

```
float GetKillReplayBeforeTime( float attackerTimeSinceSpawning )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetLastAttacker"></a>
### GetLastAttacker

```
entity GetLastAttacker( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetLastCloakTime"></a>
### GetLastCloakTime

```
float GetLastCloakTime( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/player_cloak.nut`

<a id="GetLastMenuIDForPIN"></a>
### GetLastMenuIDForPIN

```
string GetLastMenuIDForPIN(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="GetLastServerGameMode"></a>
### GetLastServerGameMode

```
string GetLastServerGameMode(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_playlist.gnut`

<a id="GetLastServerMap"></a>
### GetLastServerMap

```
string GetLastServerMap(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_playlist.gnut`

<a id="GetLegDamageMultiplierFromDamageInfo"></a>
### GetLegDamageMultiplierFromDamageInfo

```
float GetLegDamageMultiplierFromDamageInfo( var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetLifelineTTAssetsToPrecache"></a>
### GetLifelineTTAssetsToPrecache

```
bool GetLifelineTTAssetsToPrecache( array< string > models, array< string > particles )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_lifeline_tt_common.nut`

<a id="GetLootBinForHitEnt"></a>
### GetLootBinForHitEnt

```
entity GetLootBinForHitEnt( entity hitEnt )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="GetLootRollerDataFromRollerModel"></a>
### GetLootRollerDataFromRollerModel

```
LootRollerData GetLootRollerDataFromRollerModel( entity model )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="GetLowestUnusedMemberIndexForTeam"></a>
### GetLowestUnusedMemberIndexForTeam

```
int GetLowestUnusedMemberIndexForTeam( int teamIndex )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="GetMapNameForScoreboardData"></a>
### GetMapNameForScoreboardData

```
string GetMapNameForScoreboardData(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="GetMatchPINData"></a>
### GetMatchPINData

```
table GetMatchPINData(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="GetMatchWinnerFromScore"></a>
### GetMatchWinnerFromScore

```
int GetMatchWinnerFromScore(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetMaxStickersForObjectType"></a>
### GetMaxStickersForObjectType

```
int GetMaxStickersForObjectType( int stickerObjectType )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="GetMenuOptionTextForCommsAction"></a>
### GetMenuOptionTextForCommsAction

```
string GetMenuOptionTextForCommsAction( int commsAction )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="GetMusicPackDefaultIsSelectedLoadout"></a>
### GetMusicPackDefaultIsSelectedLoadout

```
bool GetMusicPackDefaultIsSelectedLoadout( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="GetMusicPackForPlayer"></a>
### GetMusicPackForPlayer

```
ItemFlavor GetMusicPackForPlayer( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="GetOptionTextForEmote"></a>
### GetOptionTextForEmote

```
string GetOptionTextForEmote( ItemFlavor flavor )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="GetPathfinderTTAssetsToPrecache"></a>
### GetPathfinderTTAssetsToPrecache

```
bool GetPathfinderTTAssetsToPrecache( array< string > models, array< string > particles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="GetPingAssetForCommsAction"></a>
### GetPingAssetForCommsAction

```
asset GetPingAssetForCommsAction( int commsAction )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="GetPlayerBadgeDataInteger"></a>
### GetPlayerBadgeDataInteger

```
int GetPlayerBadgeDataInteger( EHI playerEHI, ItemFlavor badge, int badgeIndex, ItemFlavor ornull character, bool showOneTierHigherThanIsUnlocked = false )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`
- USAGE: - MTX badges: returns the item attribute "tier"; the complexity of "processing" tier is done *within RUI script currently - MTX badges don't currently support a multi-tier "unlock" flow; only multi-tier *display*: e.g. Ranked badges (as opposed to 2K/2.5K/3K/4K badge) - Badges with dynamic stats: returns the dynamic stat values - Badges with multiple tiers: returns the tier value UNSUPPORTED CURRENTLY: - badges with both dynamic text & multiple tiers

<a id="GetPlayerGroundEmoteEnabled"></a>
### GetPlayerGroundEmoteEnabled

```
bool GetPlayerGroundEmoteEnabled( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="GetPlayerIs3pEmoting"></a>
### GetPlayerIs3pEmoting

```
bool GetPlayerIs3pEmoting( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="GetPlayerIsEmoting"></a>
### GetPlayerIsEmoting

```
bool GetPlayerIsEmoting( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="GetPlayerLastRespawnTime"></a>
### GetPlayerLastRespawnTime

```
float GetPlayerLastRespawnTime( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetPlayerSkydiveEmote"></a>
### GetPlayerSkydiveEmote

```
ItemFlavor GetPlayerSkydiveEmote( entity player, int index )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="GetPlayersSortedByTeam"></a>
### GetPlayersSortedByTeam

```
table< int, array<entity> > GetPlayersSortedByTeam( array<entity> players )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`
- Return a table which organizes players ( from the passed in array of players ) into their teams

<a id="GetPlayerTitansOnTeam"></a>
### GetPlayerTitansOnTeam

```
array<entity> GetPlayerTitansOnTeam( int team )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_teams.gnut`
- Counts all alive player piloted titans and pet titans

<a id="GetPlayerTitansReadyOnTeam"></a>
### GetPlayerTitansReadyOnTeam

```
array<entity> GetPlayerTitansReadyOnTeam( int team )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_teams.gnut`

<a id="GetPlaylistVar_AirdropMythicS24Enabled"></a>
### GetPlaylistVar_AirdropMythicS24Enabled

```
bool GetPlaylistVar_AirdropMythicS24Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_mythic_s24.gnut`

<a id="GetPlaylistVar_AirdropUnhingedEnabled"></a>
### GetPlaylistVar_AirdropUnhingedEnabled

```
bool GetPlaylistVar_AirdropUnhingedEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_unhinged.gnut`

<a id="GetPylonDataFromTrigger"></a>
### GetPylonDataFromTrigger

```
ChargePylonData GetPylonDataFromTrigger( entity trigger )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="GetRampartTTAssetsToPrecache"></a>
### GetRampartTTAssetsToPrecache

```
bool GetRampartTTAssetsToPrecache( array< string > models, array< string > particles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="GetRampartTTPanelForLoot"></a>
### GetRampartTTPanelForLoot

```
entity GetRampartTTPanelForLoot( entity lootEnt )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`
- GET THE PANEL ATTACHED TO THE LOOT

<a id="GetRandomEmoteWheelItems"></a>
### GetRandomEmoteWheelItems

```
array<ItemFlavor> GetRandomEmoteWheelItems( ItemFlavor characterClass )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="GetRemainingRespawnsForPlayer"></a>
### GetRemainingRespawnsForPlayer

```
int GetRemainingRespawnsForPlayer( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetResinShardsByTeam"></a>
### GetResinShardsByTeam

```
array< entity > GetResinShardsByTeam( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="GetResinStructureFromRoot"></a>
### GetResinStructureFromRoot

```
void GetResinStructureFromRoot( entity root, array< entity > shards )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="GetResinStructureLeaf"></a>
### GetResinStructureLeaf

```
entity GetResinStructureLeaf( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="GetResinStructureRoot"></a>
### GetResinStructureRoot

```
entity GetResinStructureRoot( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="GetResolutionDuration"></a>
### GetResolutionDuration

```
float GetResolutionDuration(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetRespawnBeaconLocations"></a>
### GetRespawnBeaconLocations

```
array<vector> GetRespawnBeaconLocations(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetRespawnStatus"></a>
### GetRespawnStatus

```
int GetRespawnStatus( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetRespawnStyle"></a>
### GetRespawnStyle

```
int GetRespawnStyle(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetServerMapHistory"></a>
### GetServerMapHistory

```
array<string> GetServerMapHistory( int mapCount = MAX_GAME_HISTORY )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_playlist.gnut`
- Returns a list of played maps, limited to the map count of the current playlist, or available maps in the case of private match

<a id="GetServerModeHistory"></a>
### GetServerModeHistory

```
array<string> GetServerModeHistory( int modeCount = MAX_GAME_HISTORY )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_playlist.gnut`
- Returns a list of played modes, limited to the mode count of the current playlist, or available modes in the case of private match

<a id="GetShortTextForCommsAction"></a>
### GetShortTextForCommsAction

```
string GetShortTextForCommsAction( int commsAction )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="GetShouldEndGameOnEmptyEnemyTeam"></a>
### GetShouldEndGameOnEmptyEnemyTeam

```
bool GetShouldEndGameOnEmptyEnemyTeam(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="GetSituationPlayer"></a>
### GetSituationPlayer

```
entity GetSituationPlayer(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GetSizeShiftPassiveRui"></a>
### GetSizeShiftPassiveRui

```
var GetSizeShiftPassiveRui(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="GetSpectreRackFromEnt"></a>
### GetSpectreRackFromEnt

```
SpectreRack GetSpectreRackFromEnt( entity rack )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_spectre_rack.nut`

<a id="GetStartingRespawnCount"></a>
### GetStartingRespawnCount

```
int GetStartingRespawnCount(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="GetStatsData"></a>
### GetStatsData

```
RTKStatsPanelModel GetStatsData( int gameMode, string seasonOrRankedPeriodGUID )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="GetStickerObjectModel"></a>
### GetStickerObjectModel

```
asset GetStickerObjectModel( int stickerObjectType )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="GetStickerObjectName"></a>
### GetStickerObjectName

```
string GetStickerObjectName( int stickerObjectType )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="GetStickerObjectType"></a>
### GetStickerObjectType

```
int GetStickerObjectType( string modName )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="GetStickerPresentationType"></a>
### GetStickerPresentationType

```
int GetStickerPresentationType( int stickerObjectType )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="GetTelTeasePhase"></a>
### GetTelTeasePhase

```
int GetTelTeasePhase(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_common_story_events.nut`

<a id="GetTimeLimit_ForGameMode"></a>
### GetTimeLimit_ForGameMode

```
float GetTimeLimit_ForGameMode(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="GetTimeTillGameStarts"></a>
### GetTimeTillGameStarts

```
float GetTimeTillGameStarts(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="GetTotalNumberOfDeaths"></a>
### GetTotalNumberOfDeaths

```
int GetTotalNumberOfDeaths( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="GetValidPlayerSkydiveEmotes"></a>
### GetValidPlayerSkydiveEmotes

```
table<int, ItemFlavor> GetValidPlayerSkydiveEmotes( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="GetVendingMachineInUseByPlayer"></a>
### GetVendingMachineInUseByPlayer

```
entity GetVendingMachineInUseByPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="GetWinnerDeterminedWait"></a>
### GetWinnerDeterminedWait

```
float GetWinnerDeterminedWait(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="GetZiplineDropshipSpawns"></a>
### GetZiplineDropshipSpawns

```
array<entity> GetZiplineDropshipSpawns(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_goblin_dropship.nut`
- Function returns an array of level droppod spawns that have been pretested to ensure they have the space for zipline deployments.

<a id="GladCardBadgeDisplayData"></a>
### GladCardBadgeDisplayData

```
struct GladCardBadgeDisplayData
```
- kind script; VM SERVER, CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
asset ruiAsset = $""
asset imageAsset = $""
int dataInteger = -1
```

<a id="GladCardBadgeTierData"></a>
### GladCardBadgeTierData

```
struct GladCardBadgeTierData
```
- kind script; VM SERVER, CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
float unlocksAt
asset ruiAsset = $""
asset imageAsset = $""
bool isUnlocked = true
```

<a id="GLADIATOR_CARDS_NUM_BADGES"></a>
### GLADIATOR_CARDS_NUM_BADGES

```
const int GLADIATOR_CARDS_NUM_BADGES = 3
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GLADIATOR_CARDS_NUM_FRAME_KEY_COLORS"></a>
### GLADIATOR_CARDS_NUM_FRAME_KEY_COLORS

```
const int GLADIATOR_CARDS_NUM_FRAME_KEY_COLORS = 3
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GLADIATOR_CARDS_NUM_TRACKERS"></a>
### GLADIATOR_CARDS_NUM_TRACKERS

```
const int GLADIATOR_CARDS_NUM_TRACKERS = 3
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_CheckAndAwardBadges"></a>
### GladiatorCardBadge_CheckAndAwardBadges

```
void GladiatorCardBadge_CheckAndAwardBadges( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_DoesStatSatisfyValue"></a>
### GladiatorCardBadge_DoesStatSatisfyValue

```
bool GladiatorCardBadge_DoesStatSatisfyValue( ItemFlavor badge, float val )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetCharacterFlavor"></a>
### GladiatorCardBadge_GetCharacterFlavor

```
ItemFlavor ornull GladiatorCardBadge_GetCharacterFlavor( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetPostGameStatUnlockBadgesDisplayData"></a>
### GladiatorCardBadge_GetPostGameStatUnlockBadgesDisplayData

```
array< BadgeDisplayData > GladiatorCardBadge_GetPostGameStatUnlockBadgesDisplayData(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetRewardParentChallengeTier"></a>
### GladiatorCardBadge_GetRewardParentChallengeTier

```
int GladiatorCardBadge_GetRewardParentChallengeTier( ItemFlavor parentChallengeFlav, ItemFlavor badge )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetSortOrdinal"></a>
### GladiatorCardBadge_GetSortOrdinal

```
int GladiatorCardBadge_GetSortOrdinal( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetStatInt"></a>
### GladiatorCardBadge_GetStatInt

```
int GladiatorCardBadge_GetStatInt( entity player, string statRef, int when = eStatGetWhen.CURRENT )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetTierCount"></a>
### GladiatorCardBadge_GetTierCount

```
int GladiatorCardBadge_GetTierCount( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetTierData"></a>
### GladiatorCardBadge_GetTierData

```
GladCardBadgeTierData GladiatorCardBadge_GetTierData( ItemFlavor flavor, int tierIdx )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetTierDataList"></a>
### GladiatorCardBadge_GetTierDataList

```
array<GladCardBadgeTierData> GladiatorCardBadge_GetTierDataList( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_GetUnlockStatRef"></a>
### GladiatorCardBadge_GetUnlockStatRef

```
string GladiatorCardBadge_GetUnlockStatRef( ItemFlavor flavor, ItemFlavor ornull character )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_HasOwnRUI"></a>
### GladiatorCardBadge_HasOwnRUI

```
bool GladiatorCardBadge_HasOwnRUI( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_IsCharacterBadge"></a>
### GladiatorCardBadge_IsCharacterBadge

```
bool GladiatorCardBadge_IsCharacterBadge( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_IsGeneralStat"></a>
### GladiatorCardBadge_IsGeneralStat

```
bool GladiatorCardBadge_IsGeneralStat( string statRef )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_IsOversizedImage"></a>
### GladiatorCardBadge_IsOversizedImage

```
bool GladiatorCardBadge_IsOversizedImage( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_IsTheEmpty"></a>
### GladiatorCardBadge_IsTheEmpty

```
bool GladiatorCardBadge_IsTheEmpty( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_IsValidStatRef"></a>
### GladiatorCardBadge_IsValidStatRef

```
bool GladiatorCardBadge_IsValidStatRef( string statRef )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardBadge_ShouldHideIfLocked"></a>
### GladiatorCardBadge_ShouldHideIfLocked

```
bool GladiatorCardBadge_ShouldHideIfLocked( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardFrame_GetCharacterFlavor"></a>
### GladiatorCardFrame_GetCharacterFlavor

```
ItemFlavor ornull GladiatorCardFrame_GetCharacterFlavor( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardFrame_GetSortOrdinal"></a>
### GladiatorCardFrame_GetSortOrdinal

```
int GladiatorCardFrame_GetSortOrdinal( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardFrame_GetStoryBlurbBodyText"></a>
### GladiatorCardFrame_GetStoryBlurbBodyText

```
string GladiatorCardFrame_GetStoryBlurbBodyText( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardFrame_HasStoryBlurb"></a>
### GladiatorCardFrame_HasStoryBlurb

```
bool GladiatorCardFrame_HasStoryBlurb( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardFrame_IsSharedBetweenCharacters"></a>
### GladiatorCardFrame_IsSharedBetweenCharacters

```
bool GladiatorCardFrame_IsSharedBetweenCharacters( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardFrame_ShouldHideIfLocked"></a>
### GladiatorCardFrame_ShouldHideIfLocked

```
bool GladiatorCardFrame_ShouldHideIfLocked( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStance_GetCharacterFlavor"></a>
### GladiatorCardStance_GetCharacterFlavor

```
ItemFlavor GladiatorCardStance_GetCharacterFlavor( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStance_GetLightingRigMovingAnimSeq"></a>
### GladiatorCardStance_GetLightingRigMovingAnimSeq

```
asset GladiatorCardStance_GetLightingRigMovingAnimSeq( ItemFlavor flavor )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStance_GetLightingRigStillAnimSeq"></a>
### GladiatorCardStance_GetLightingRigStillAnimSeq

```
asset GladiatorCardStance_GetLightingRigStillAnimSeq( ItemFlavor flavor )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStance_GetMovingAnimSeq"></a>
### GladiatorCardStance_GetMovingAnimSeq

```
asset GladiatorCardStance_GetMovingAnimSeq( ItemFlavor flavor )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStance_GetSortOrdinal"></a>
### GladiatorCardStance_GetSortOrdinal

```
int GladiatorCardStance_GetSortOrdinal( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStance_GetStillAnimSeq"></a>
### GladiatorCardStance_GetStillAnimSeq

```
asset GladiatorCardStance_GetStillAnimSeq( ItemFlavor flavor )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStance_HasMovingAnimSeq"></a>
### GladiatorCardStance_HasMovingAnimSeq

```
bool GladiatorCardStance_HasMovingAnimSeq( ItemFlavor flavor )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_GetBackgroundImage"></a>
### GladiatorCardStatTracker_GetBackgroundImage

```
asset GladiatorCardStatTracker_GetBackgroundImage( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_GetCharacterFlavor"></a>
### GladiatorCardStatTracker_GetCharacterFlavor

```
ItemFlavor ornull GladiatorCardStatTracker_GetCharacterFlavor( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_GetColor0"></a>
### GladiatorCardStatTracker_GetColor0

```
vector GladiatorCardStatTracker_GetColor0( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_GetFormattedValueText"></a>
### GladiatorCardStatTracker_GetFormattedValueText

```
string GladiatorCardStatTracker_GetFormattedValueText( entity player, ItemFlavor character, ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_GetSortOrdinal"></a>
### GladiatorCardStatTracker_GetSortOrdinal

```
int GladiatorCardStatTracker_GetSortOrdinal( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_GetStatRef"></a>
### GladiatorCardStatTracker_GetStatRef

```
string GladiatorCardStatTracker_GetStatRef( ItemFlavor flavor, ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_GetTrackerSetFlav"></a>
### GladiatorCardStatTracker_GetTrackerSetFlav

```
ItemFlavor ornull GladiatorCardStatTracker_GetTrackerSetFlav( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_GetTrackerType"></a>
### GladiatorCardStatTracker_GetTrackerType

```
int GladiatorCardStatTracker_GetTrackerType( ItemFlavor tracker )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTracker_IsSharedBetweenCharacters"></a>
### GladiatorCardStatTracker_IsSharedBetweenCharacters

```
bool GladiatorCardStatTracker_IsSharedBetweenCharacters( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardStatTrackerArt_GetSortOrdinal"></a>
### GladiatorCardStatTrackerArt_GetSortOrdinal

```
int GladiatorCardStatTrackerArt_GetSortOrdinal( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GladiatorCardTracker_IsTheEmpty"></a>
### GladiatorCardTracker_IsTheEmpty

```
bool GladiatorCardTracker_IsTheEmpty( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="GoblinDropship_Init"></a>
### GoblinDropship_Init

```
void GoblinDropship_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_goblin_dropship.nut`

<a id="GOLD_BIN_SKIN_NAME"></a>
### GOLD_BIN_SKIN_NAME

```
const string GOLD_BIN_SKIN_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="GONDOLA_SCRIPTNAME"></a>
### GONDOLA_SCRIPTNAME

```
const string GONDOLA_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_gondola_mover.nut`
- Scriptnames

<a id="GondolaMover_Init"></a>
### GondolaMover_Init

```
void GondolaMover_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_gondola_mover.nut`

<a id="GondolasAreActive"></a>
### GondolasAreActive

```
bool GondolasAreActive(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_gondola_mover.nut`

<a id="GRAVITY_CANNON_LAUNCHER_SCRIPTNAME"></a>
### GRAVITY_CANNON_LAUNCHER_SCRIPTNAME

```
const string GRAVITY_CANNON_LAUNCHER_SCRIPTNAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="GRAVITY_CANNON_TRIGGER_SCRIPTNAME"></a>
### GRAVITY_CANNON_TRIGGER_SCRIPTNAME

```
const string GRAVITY_CANNON_TRIGGER_SCRIPTNAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="GravityCannon_Create"></a>
### GravityCannon_Create

```
entity GravityCannon_Create( vector origin, vector angles, vector targetLocation )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="GravityCannon_OnTouchTrigger_Server"></a>
### GravityCannon_OnTouchTrigger_Server

```
void GravityCannon_OnTouchTrigger_Server( entity trigger, entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="GUN_RACK_CLASS_NAME"></a>
### GUN_RACK_CLASS_NAME

```
const string GUN_RACK_CLASS_NAME = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="GUNRACK_MODEL"></a>
### GUNRACK_MODEL

```
const asset GUNRACK_MODEL = $" "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="GUNRACK_MODEL_OFF"></a>
### GUNRACK_MODEL_OFF

```
const asset GUNRACK_MODEL_OFF = $" "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="GunRacks_AddGunLootItem"></a>
### GunRacks_AddGunLootItem

```
void GunRacks_AddGunLootItem( entity gunRack, string lootRef )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="GunRacks_AddLootItemToRack"></a>
### GunRacks_AddLootItemToRack

```
void GunRacks_AddLootItemToRack( entity gunRack, entity lootEnt )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="GunRacks_CreateAndSetupUpWeapon"></a>
### GunRacks_CreateAndSetupUpWeapon

```
entity GunRacks_CreateAndSetupUpWeapon( entity gunRack, string lootRef )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="GunRacks_Init"></a>
### GunRacks_Init

```
void GunRacks_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="GunRacks_SetRackOff"></a>
### GunRacks_SetRackOff

```
void GunRacks_SetRackOff( entity gunRack )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="HACK_AwakenLootRoller"></a>
### HACK_AwakenLootRoller

```
void HACK_AwakenLootRoller( LootRollerData rollerData )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="HandleBroadcastCommsAction"></a>
### HandleBroadcastCommsAction

```
void HandleBroadcastCommsAction( entity player, int commsAction, entity subjectEnt, vector subjectPos, int commsFlags, int itemIndex, int subjectCount, int secondaryCommsAction, float creationTime = 0.0, int selector = INVALID_SOUND_SELECTOR )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="HandleLocationBasedDamage"></a>
### HandleLocationBasedDamage

```
void HandleLocationBasedDamage( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="HandlePainSounds"></a>
### HandlePainSounds

```
void HandlePainSounds( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="HandleRespawnBannerPickup_Thread"></a>
### HandleRespawnBannerPickup_Thread

```
void HandleRespawnBannerPickup_Thread( entity playerUser )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="HARVESTER_SCRIPTNAME"></a>
### HARVESTER_SCRIPTNAME

```
const string HARVESTER_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`
- initialization scriptnames

<a id="HarvesterAnimThread"></a>
### HarvesterAnimThread

```
void HarvesterAnimThread( entity harvesterProxy, bool doEmptyingAnim = true )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Has_BR_Respawn_WithArmor"></a>
### Has_BR_Respawn_WithArmor

```
bool Has_BR_Respawn_WithArmor(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="Has_BR_Respawn_WithWeapons"></a>
### Has_BR_Respawn_WithWeapons

```
bool Has_BR_Respawn_WithWeapons(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="HasDoubleJumpFromJumpPad"></a>
### HasDoubleJumpFromJumpPad

```
bool HasDoubleJumpFromJumpPad( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="HasGameStateProtection"></a>
### HasGameStateProtection

```
bool HasGameStateProtection( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="HasInterruptableBannerPickup"></a>
### HasInterruptableBannerPickup

```
bool HasInterruptableBannerPickup(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="HasPlayerDiedAtLeastOnce"></a>
### HasPlayerDiedAtLeastOnce

```
bool HasPlayerDiedAtLeastOnce( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="HasPlaylistVarVariableSpeedTargets"></a>
### HasPlaylistVarVariableSpeedTargets

```
bool HasPlaylistVarVariableSpeedTargets(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="HasTeammatesRespawningFromBeacon"></a>
### HasTeammatesRespawningFromBeacon

```
bool HasTeammatesRespawningFromBeacon( int team )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="HasTeammatesToRespawn"></a>
### HasTeammatesToRespawn

```
bool HasTeammatesToRespawn( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`; differs between VMs

<a id="HasTeammatesToRespawn"></a>
### HasTeammatesToRespawn

```
bool HasTeammatesToRespawn( int team, bool checkDelivery = true, bool checkBeacon = true )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`; differs between VMs

<a id="HATCH_DOOR_ENTRANCE_SCRIPTNAME"></a>
### HATCH_DOOR_ENTRANCE_SCRIPTNAME

```
const string HATCH_DOOR_ENTRANCE_SCRIPTNAME = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="HATCH_DOOR_LEAVE_SCRIPTNAME"></a>
### HATCH_DOOR_LEAVE_SCRIPTNAME

```
const string HATCH_DOOR_LEAVE_SCRIPTNAME = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="HATCH_MDL_SCRIPTNAME"></a>
### HATCH_MDL_SCRIPTNAME

```
const string HATCH_MDL_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="HATCH_ZONE_IDS"></a>
### HATCH_ZONE_IDS

```
const array<string> HATCH_ZONE_IDS = [" ", " ", " ", " ", " "]
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="HatchData"></a>
### HatchData

```
struct HatchData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

```
string zoneId
bool isEntranceHatch = false
int hatchState
entity doorModel
entity panelModel
array<vector> specialZiplineStartOrigins
```

<a id="HaveSquadBasedUI"></a>
### HaveSquadBasedUI

```
bool HaveSquadBasedUI(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="HideGladiatorCardSidePane"></a>
### HideGladiatorCardSidePane

```
void HideGladiatorCardSidePane( bool instant = false )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="HideGladiatorCardSidePaneThreaded"></a>
### HideGladiatorCardSidePaneThreaded

```
void HideGladiatorCardSidePaneThreaded( float totalWaitTime = 1.1 )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="HOLDER_ENT_NAME"></a>
### HOLDER_ENT_NAME

```
const string HOLDER_ENT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="HoloSpray_FilterRankedSeasonCopies"></a>
### HoloSpray_FilterRankedSeasonCopies

```
array<ItemFlavor> HoloSpray_FilterRankedSeasonCopies( array<ItemFlavor> holos )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="InitCryptoMap"></a>
### InitCryptoMap

```
void InitCryptoMap(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="InitCryptoSquadTVs"></a>
### InitCryptoSquadTVs

```
void InitCryptoSquadTVs(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="InitGameState"></a>
### InitGameState

```
void InitGameState(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate.nut`
- This function is meant to init stuff that _gamestate uses, as opposed to stuff that any particular gamestate like Playing uses

<a id="InitHatchBunkers"></a>
### InitHatchBunkers

```
void InitHatchBunkers(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="InitialPlayerSpawnOccurred"></a>
### InitialPlayerSpawnOccurred

```
bool InitialPlayerSpawnOccurred(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="InitLootBin"></a>
### InitLootBin

```
void InitLootBin( entity lootBin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="InitOutOfBoundsTriggerCallBacks"></a>
### InitOutOfBoundsTriggerCallBacks

```
void InitOutOfBoundsTriggerCallBacks( entity outOfBoundsTrigger )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="InputHint"></a>
### InputHint

```
struct InputHint
```
- kind script; VM SERVER, CLIENT; family mp; struct; source `scripts/vscripts/mp/_sh_tutorial.gnut`

```
string buttonText
string gamepadButtonText
string hintText
string altHintText
int triggerButtonEnum
bool functionref( entity player, InputHint inputHint ) triggerCallback
void functionref( entity player, InputHint inputHint ) altHintCallback
int requiredActionCount = 3
bool hideWithMenus = true
int context = -1
int index = -1
var rui = null
bool _completed = false
```

<a id="IntroCameraSettings"></a>
### IntroCameraSettings

```
struct IntroCameraSettings
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

```
vector origin = ZERO_VECTOR
vector angles = ZERO_VECTOR
float fov = 70.0
```

<a id="IsBloodhoundTTEnabled"></a>
### IsBloodhoundTTEnabled

```
bool IsBloodhoundTTEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="IsBloodTTRewardPanelLocked"></a>
### IsBloodTTRewardPanelLocked

```
bool IsBloodTTRewardPanelLocked( entity panel )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="IsBunkerLoreScreen"></a>
### IsBunkerLoreScreen

```
bool IsBunkerLoreScreen( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crypto_underground_screens.nut`

<a id="IsBunkerLoreScreenHacked"></a>
### IsBunkerLoreScreenHacked

```
bool IsBunkerLoreScreenHacked( entity ent, entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crypto_underground_screens.nut`

<a id="IsCanyonlandsBunkersEnabled"></a>
### IsCanyonlandsBunkersEnabled

```
bool IsCanyonlandsBunkersEnabled(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="IsCashStationEnt"></a>
### IsCashStationEnt

```
bool IsCashStationEnt( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="IsCausticTTEnabled"></a>
### IsCausticTTEnabled

```
bool IsCausticTTEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="IsCommsMenuActive"></a>
### IsCommsMenuActive

```
bool IsCommsMenuActive(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="IsCryptoTTEnabled"></a>
### IsCryptoTTEnabled

```
bool IsCryptoTTEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`
- CHECK IF THE TT EXISTS IN THE MAP

<a id="IsDesertlandsTrainAtStation"></a>
### IsDesertlandsTrainAtStation

```
bool IsDesertlandsTrainAtStation(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="IsEmoteEnabledForPodiumScreen"></a>
### IsEmoteEnabledForPodiumScreen

```
bool IsEmoteEnabledForPodiumScreen(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="IsEntInGas"></a>
### IsEntInGas

```
bool IsEntInGas( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="IsEntOutOfBounds"></a>
### IsEntOutOfBounds

```
bool IsEntOutOfBounds( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="IsGasCausingDamage"></a>
### IsGasCausingDamage

```
bool IsGasCausingDamage( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="IsGondolaAtStation"></a>
### IsGondolaAtStation

```
bool IsGondolaAtStation( entity gondola )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_gondola_mover.nut`

<a id="IsHatchBunkerUnlocked"></a>
### IsHatchBunkerUnlocked

```
bool IsHatchBunkerUnlocked( string hatchId )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="IsInfiniteReloadsEnabled"></a>
### IsInfiniteReloadsEnabled

```
bool IsInfiniteReloadsEnabled( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="IsLifelineTTEnabled"></a>
### IsLifelineTTEnabled

```
bool IsLifelineTTEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_lifeline_tt_common.nut`

<a id="IsLootRoller"></a>
### IsLootRoller

```
bool IsLootRoller( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="IsMedBayEnabled"></a>
### IsMedBayEnabled

```
bool IsMedBayEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="IsMirageVoyageEnabled"></a>
### IsMirageVoyageEnabled

```
bool IsMirageVoyageEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_mirage_voyage.nut`

<a id="IsMusicPlayingToPlayer"></a>
### IsMusicPlayingToPlayer

```
bool IsMusicPlayingToPlayer( entity player, string musicTrack )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="IsNessieDisabled"></a>
### IsNessieDisabled

```
bool IsNessieDisabled( int nessie )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="IsOriginInNoSpawnArea"></a>
### IsOriginInNoSpawnArea

```
bool IsOriginInNoSpawnArea( vector origin, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="IsOutOfBoundsTriggerAllowed"></a>
### IsOutOfBoundsTriggerAllowed

```
bool IsOutOfBoundsTriggerAllowed( entity outOfBoundsTrigger )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="IsPathTTEnabled"></a>
### IsPathTTEnabled

```
bool IsPathTTEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`
- CHECK IF THE TT EXISTS IN THE MAP

<a id="IsPlayerInsideGondola"></a>
### IsPlayerInsideGondola

```
bool IsPlayerInsideGondola( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_gondola_mover.nut`

<a id="IsPointOutOfBounds"></a>
### IsPointOutOfBounds

```
bool IsPointOutOfBounds( vector point )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="IsProtectedFromNPCFire"></a>
### IsProtectedFromNPCFire

```
bool IsProtectedFromNPCFire( entity attacker, entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="IsRampartTTEnabled"></a>
### IsRampartTTEnabled

```
bool IsRampartTTEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`
- CHECK IF THE TT EXISTS IN THE MAP

<a id="IsRampartTTPanelLocked"></a>
### IsRampartTTPanelLocked

```
bool IsRampartTTPanelLocked( entity vendPanel )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`
- CHECK IF THE PANEL IS IN A LOCKED STATE (UNOPENED)

<a id="IsResinShard"></a>
### IsResinShard

```
bool IsResinShard( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="IsRespawnBeacon"></a>
### IsRespawnBeacon

```
bool IsRespawnBeacon( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="IsRoundBasedGameOver"></a>
### IsRoundBasedGameOver

```
bool IsRoundBasedGameOver(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="IsSpawnpointEnabled"></a>
### IsSpawnpointEnabled

```
bool IsSpawnpointEnabled( entity spawnpoint )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="IsSpawnpointNearGrenade"></a>
### IsSpawnpointNearGrenade

```
bool IsSpawnpointNearGrenade( entity spawnpoint, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="IsSpawnpointValid"></a>
### IsSpawnpointValid

```
bool IsSpawnpointValid( entity spawnpoint, int team, bool testLOS = true )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="IsSpawnpointValidDrop"></a>
### IsSpawnpointValidDrop

```
bool IsSpawnpointValidDrop( entity spawnpoint, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="IsSpawnPointValidZiplineDropshipSpawn"></a>
### IsSpawnPointValidZiplineDropshipSpawn

```
bool IsSpawnPointValidZiplineDropshipSpawn( entity spawnPoint )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_goblin_dropship.nut`

<a id="IsSpawnpointVisibleToTurret"></a>
### IsSpawnpointVisibleToTurret

```
bool IsSpawnpointVisibleToTurret( entity spawnpoint, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="IsStalkerRack"></a>
### IsStalkerRack

```
bool IsStalkerRack( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_spectre_rack.nut`

<a id="IssueAirdropPing"></a>
### IssueAirdropPing

```
void IssueAirdropPing( vector origin, float duration, int rarity = eLootTier.NONE, int airdropType = eAirdropType.STANDARD )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="IsTeamAlive"></a>
### IsTeamAlive

```
bool IsTeamAlive( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="IsTeamEliminated"></a>
### IsTeamEliminated

```
bool IsTeamEliminated( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="IsTooCloseToSkydiveLauncher"></a>
### IsTooCloseToSkydiveLauncher

```
bool IsTooCloseToSkydiveLauncher( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`

<a id="IsTutorialContextCompleted"></a>
### IsTutorialContextCompleted

```
bool IsTutorialContextCompleted( entity player, int tutorialContext )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_sh_tutorial.gnut`

<a id="IsTutorialPlaylistEnabled"></a>
### IsTutorialPlaylistEnabled

```
bool IsTutorialPlaylistEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="IsUsingConsolidatedLoot"></a>
### IsUsingConsolidatedLoot

```
bool IsUsingConsolidatedLoot(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="IsValidOutOfBoundsEntity"></a>
### IsValidOutOfBoundsEntity

```
bool IsValidOutOfBoundsEntity( entity ent, entity trigger )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="IsVendingMachine"></a>
### IsVendingMachine

```
bool IsVendingMachine( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="IsVendingMachineUnsafe"></a>
### IsVendingMachineUnsafe

```
bool IsVendingMachineUnsafe( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`
- faster if you already know that the ent is valid and is a prop_loot_grabber

<a id="IsWinnerDeterminedPlayable"></a>
### IsWinnerDeterminedPlayable

```
bool IsWinnerDeterminedPlayable(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ITEM_DESTRUCTION_TYPES"></a>
### ITEM_DESTRUCTION_TYPES

```
enum ITEM_DESTRUCTION_TYPES
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/pintelemetry.gnut`

```
FLYER
LOOT_DRONE
LOOT_ROLLER
LOOT_MARVIN
PROWLER
SPIDER
SPIDER_JUNGLE
PROWLER_NEST
SPIDER_NEST
DOOR
REV_TOTEM
TRANSPORTATION_PORTAL
_COUNT
```

<a id="ITEM_MARVIN_ARM_REF"></a>
### ITEM_MARVIN_ARM_REF

```
const string ITEM_MARVIN_ARM_REF = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="ItemFlavor_CanEquipToWheel"></a>
### ItemFlavor_CanEquipToWheel

```
bool ItemFlavor_CanEquipToWheel( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="ItemFlavor_GetCosmeticSetFlavor"></a>
### ItemFlavor_GetCosmeticSetFlavor

```
ItemFlavor ornull ItemFlavor_GetCosmeticSetFlavor( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="ItemFlavor_GetFavoredQuipArrayForCharacter"></a>
### ItemFlavor_GetFavoredQuipArrayForCharacter

```
array<ItemFlavor> ItemFlavor_GetFavoredQuipArrayForCharacter( ItemFlavor characterClass, bool characterEmotesOnly = false )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="ItemFlavor_GetQuipArrayForCharacter"></a>
### ItemFlavor_GetQuipArrayForCharacter

```
array<ItemFlavor> ItemFlavor_GetQuipArrayForCharacter( entity player, ItemFlavor characterClass, bool characterEmotesOnly = false )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`
- S21: removed #if CLIENT \|\| UI guard - function now uses ToEHI(player) instead of LocalClientEHI

<a id="ItemFlavor_IsFavorableQuip"></a>
### ItemFlavor_IsFavorableQuip

```
bool ItemFlavor_IsFavorableQuip( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="JUMP_PAD_SCRIPTNAME"></a>
### JUMP_PAD_SCRIPTNAME

```
const string JUMP_PAD_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="JUMP_PAD_UPGRADE_TARGETNAME"></a>
### JUMP_PAD_UPGRADE_TARGETNAME

```
const string JUMP_PAD_UPGRADE_TARGETNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="JumpPad_CreateAndDeployFromProjectile"></a>
### JumpPad_CreateAndDeployFromProjectile

```
void JumpPad_CreateAndDeployFromProjectile( entity projectile )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="JumpPad_CreateAtLocation"></a>
### JumpPad_CreateAtLocation

```
entity JumpPad_CreateAtLocation( vector origin, vector angles, entity owner, bool activateImmediately = true )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="JumpPad_GiveDoubleJump"></a>
### JumpPad_GiveDoubleJump

```
void JumpPad_GiveDoubleJump( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="KillEntityOutOfBounds"></a>
### KillEntityOutOfBounds

```
void KillEntityOutOfBounds( entity ent, entity trigger )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="KillEntOutOfBounds"></a>
### KillEntOutOfBounds

```
void KillEntOutOfBounds( entity player, float killTime )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="KNOCKDOWN_SHIELD_SLOT"></a>
### KNOCKDOWN_SHIELD_SLOT

```
const int KNOCKDOWN_SHIELD_SLOT = WEAPON_INVENTORY_SLOT_PRIMARY_3
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="LastDeathSuicideStatus_Analyze"></a>
### LastDeathSuicideStatus_Analyze

```
bool LastDeathSuicideStatus_Analyze( entity victim, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="LastDeathSuicideStatus_Get"></a>
### LastDeathSuicideStatus_Get

```
bool LastDeathSuicideStatus_Get( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="LaunchLootRoller"></a>
### LaunchLootRoller

```
void LaunchLootRoller( LootRollerData rollerData, vector launchDirection = <0, 0, 1>, float speed = 2500.0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="LaunchLootRoller_SpinControl"></a>
### LaunchLootRoller_SpinControl

```
void LaunchLootRoller_SpinControl( LootRollerData rollerData, vector velocityDirection = <0, 0, 1>, float velocitySpeed = 2500.0, vector angularDirection = <0, 0, 1>, float angularSpeed = 2500.0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="LifelineTT_Init"></a>
### LifelineTT_Init

```
void LifelineTT_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_lifeline_tt_common.nut`

<a id="Loadout_CharacterQuip"></a>
### Loadout_CharacterQuip

```
LoadoutEntry Loadout_CharacterQuip( ItemFlavor characterClass, int badgeIndex )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="Loadout_FavoredQuip"></a>
### Loadout_FavoredQuip

```
LoadoutEntry Loadout_FavoredQuip( ItemFlavor characterClass, int badgeIndex )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="Loadout_FavoredQuipArrayForCharacter"></a>
### Loadout_FavoredQuipArrayForCharacter

```
array<LoadoutEntry> Loadout_FavoredQuipArrayForCharacter( ItemFlavor characterClass )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="Loadout_GladiatorCardBadge"></a>
### Loadout_GladiatorCardBadge

```
LoadoutEntry Loadout_GladiatorCardBadge( ItemFlavor characterClass, int badgeIndex )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="Loadout_GladiatorCardBadgeTier"></a>
### Loadout_GladiatorCardBadgeTier

```
LoadoutEntry Loadout_GladiatorCardBadgeTier( ItemFlavor characterClass, int badgeIndex )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="Loadout_GladiatorCardFrame"></a>
### Loadout_GladiatorCardFrame

```
LoadoutEntry Loadout_GladiatorCardFrame( ItemFlavor characterClass )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="Loadout_GladiatorCardStance"></a>
### Loadout_GladiatorCardStance

```
LoadoutEntry Loadout_GladiatorCardStance( ItemFlavor characterClass )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="Loadout_GladiatorCardStatTracker"></a>
### Loadout_GladiatorCardStatTracker

```
LoadoutEntry Loadout_GladiatorCardStatTracker( ItemFlavor characterClass, int trackerIndex )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="Loadout_GladiatorCardStatTrackerArt"></a>
### Loadout_GladiatorCardStatTrackerArt

```
LoadoutEntry Loadout_GladiatorCardStatTrackerArt( ItemFlavor characterClass, int trackerIndex )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="Loadout_GladiatorCardStatTrackerValue"></a>
### Loadout_GladiatorCardStatTrackerValue

```
LoadoutEntry Loadout_GladiatorCardStatTrackerValue( ItemFlavor characterClass, int trackerIndex )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="Loadout_IsCharacterQuipLoadoutEntry"></a>
### Loadout_IsCharacterQuipLoadoutEntry

```
bool Loadout_IsCharacterQuipLoadoutEntry( LoadoutEntry entry )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="Loadout_MusicPack"></a>
### Loadout_MusicPack

```
LoadoutEntry Loadout_MusicPack(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="Loadout_SkydiveEmote"></a>
### Loadout_SkydiveEmote

```
LoadoutEntry Loadout_SkydiveEmote( ItemFlavor characterClass, int index )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="Loadout_SkydiveTrail"></a>
### Loadout_SkydiveTrail

```
LoadoutEntry Loadout_SkydiveTrail(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="Loadout_Sticker"></a>
### Loadout_Sticker

```
LoadoutEntry Loadout_Sticker( int stickerObjectType, int index )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="LOOT_BIN_DELAY_LOOT_SPAWNING_PLAYLIST_VAR"></a>
### LOOT_BIN_DELAY_LOOT_SPAWNING_PLAYLIST_VAR

```
const string LOOT_BIN_DELAY_LOOT_SPAWNING_PLAYLIST_VAR = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_MARKER_SCRIPTNAME"></a>
### LOOT_BIN_MARKER_SCRIPTNAME

```
const string LOOT_BIN_MARKER_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_MODEL"></a>
### LOOT_BIN_MODEL

```
const asset LOOT_BIN_MODEL = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_MODEL_AVT"></a>
### LOOT_BIN_MODEL_AVT

```
const asset LOOT_BIN_MODEL_AVT = $" "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_OPEN_JACKPOT_FX"></a>
### LOOT_BIN_OPEN_JACKPOT_FX

```
const asset LOOT_BIN_OPEN_JACKPOT_FX = $" "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_OPEN_REGULAR_FX"></a>
### LOOT_BIN_OPEN_REGULAR_FX

```
const asset LOOT_BIN_OPEN_REGULAR_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_OPEN_SECRET_FX"></a>
### LOOT_BIN_OPEN_SECRET_FX

```
const asset LOOT_BIN_OPEN_SECRET_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_SCRIPTNAME"></a>
### LOOT_BIN_SCRIPTNAME

```
const string LOOT_BIN_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_TIME_BEFORE_OPEN_REGULAR"></a>
### LOOT_BIN_TIME_BEFORE_OPEN_REGULAR

```
const float LOOT_BIN_TIME_BEFORE_OPEN_REGULAR = 0.44
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_BIN_TIME_BEFORE_OPEN_SECRET"></a>
### LOOT_BIN_TIME_BEFORE_OPEN_SECRET

```
const float LOOT_BIN_TIME_BEFORE_OPEN_SECRET = 0.74
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LOOT_CEREMONY_MUSIC_P1"></a>
### LOOT_CEREMONY_MUSIC_P1

```
const string LOOT_CEREMONY_MUSIC_P1 = " "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_music.gnut`

<a id="LOOT_CEREMONY_MUSIC_P2"></a>
### LOOT_CEREMONY_MUSIC_P2

```
const string LOOT_CEREMONY_MUSIC_P2 = " "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_music.gnut`

<a id="LOOT_MARVIN_SCRIPTNAME"></a>
### LOOT_MARVIN_SCRIPTNAME

```
const string LOOT_MARVIN_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="LOOT_ROLLER_EYE_FX"></a>
### LOOT_ROLLER_EYE_FX

```
const asset LOOT_ROLLER_EYE_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="LOOT_ROLLER_MODEL"></a>
### LOOT_ROLLER_MODEL

```
const asset LOOT_ROLLER_MODEL = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="LOOT_ROLLER_SCRIPTNAME"></a>
### LOOT_ROLLER_SCRIPTNAME

```
const string LOOT_ROLLER_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="LOOT_TICK_EYE_FX"></a>
### LOOT_TICK_EYE_FX

```
const asset LOOT_TICK_EYE_FX = $" "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_loot_ticks.nut`

<a id="LootBin_ArePerkBinsEnabled"></a>
### LootBin_ArePerkBinsEnabled

```
bool LootBin_ArePerkBinsEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_DeleteLootBin"></a>
### LootBin_DeleteLootBin

```
void LootBin_DeleteLootBin( entity bin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_EmptyBinOfLoot"></a>
### LootBin_EmptyBinOfLoot

```
void LootBin_EmptyBinOfLoot( entity lootBin, bool doRegular, bool doSecret )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_ForceClose_Thread"></a>
### LootBin_ForceClose_Thread

```
void LootBin_ForceClose_Thread( entity lootBin, bool doRegular, bool doSecret, bool deleteLoot )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_ForceOpen_Thread"></a>
### LootBin_ForceOpen_Thread

```
void LootBin_ForceOpen_Thread( entity lootBin, bool doRegular, bool doSecret )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_GetLootRefs"></a>
### LootBin_GetLootRefs

```
array<LootRef> LootBin_GetLootRefs( entity lootBin, bool includeRegular, bool includeSecret )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_GetSpawnedLoot"></a>
### LootBin_GetSpawnedLoot

```
array<entity> LootBin_GetSpawnedLoot( entity lootBin, bool includeRegular, bool includeSecret )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_HasSecretCompartment"></a>
### LootBin_HasSecretCompartment

```
bool LootBin_HasSecretCompartment( entity lootBin )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_HasUnopenedSecretCompartment"></a>
### LootBin_HasUnopenedSecretCompartment

```
bool LootBin_HasUnopenedSecretCompartment( entity lootBin )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_IsBusy"></a>
### LootBin_IsBusy

```
bool LootBin_IsBusy( entity lootBin )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_IsEmpty"></a>
### LootBin_IsEmpty

```
bool LootBin_IsEmpty( entity lootBin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_IsFullyOpenedForPlayer"></a>
### LootBin_IsFullyOpenedForPlayer

```
bool LootBin_IsFullyOpenedForPlayer( entity lootBin, entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_IsOpenAtAll"></a>
### LootBin_IsOpenAtAll

```
bool LootBin_IsOpenAtAll( entity lootBin )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_OnUse"></a>
### LootBin_OnUse

```
bool LootBin_OnUse( entity lootBin, entity player, int useInputFlags )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_PutLootItemInside"></a>
### LootBin_PutLootItemInside

```
void LootBin_PutLootItemInside( entity lootBin, int compartment, string ref, int ornull count )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_PutMultipleLootItemsInside"></a>
### LootBin_PutMultipleLootItemsInside

```
void LootBin_PutMultipleLootItemsInside( entity lootBin, int compartment, array<string> refs )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_RandomizePerkBinsFromExistingBins"></a>
### LootBin_RandomizePerkBinsFromExistingBins

```
bool LootBin_RandomizePerkBinsFromExistingBins(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_RegisterRadiusSpawnFilter"></a>
### LootBin_RegisterRadiusSpawnFilter

```
void LootBin_RegisterRadiusSpawnFilter( int index, bool functionref( LootData ) filter )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_RemoveLootFromInside"></a>
### LootBin_RemoveLootFromInside

```
void LootBin_RemoveLootFromInside( entity lootBin, int compartmentToRemoveFrom, int numberOfItemsToRemove )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="Lootbin_RemoveSpecificLootFromInside"></a>
### Lootbin_RemoveSpecificLootFromInside

```
void Lootbin_RemoveSpecificLootFromInside( entity lootBin, int compartmentToRemoveFrom, string lootRefToRemove )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_RotatingLoot_RefilledInPerkBins_Enabled"></a>
### LootBin_RotatingLoot_RefilledInPerkBins_Enabled

```
bool LootBin_RotatingLoot_RefilledInPerkBins_Enabled(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_SetAddItemsToBinOnOpenCallback"></a>
### LootBin_SetAddItemsToBinOnOpenCallback

```
void LootBin_SetAddItemsToBinOnOpenCallback( entity lootBin, void functionref( entity, entity ) callback )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_SpawnAndSetupCompartmentLootInsideAsNecessary"></a>
### LootBin_SpawnAndSetupCompartmentLootInsideAsNecessary

```
int LootBin_SpawnAndSetupCompartmentLootInsideAsNecessary( entity lootBin, int compartment, bool isCompartmentOpen, int onlySpawnLootOfTierOrHigher = eLootTier.NONE, int spawnFilter = -1 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBin_TransferLootBinServerData"></a>
### LootBin_TransferLootBinServerData

```
void LootBin_TransferLootBinServerData( entity oldBin, entity newBin, int compartment )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="LootBinReset_AllowPerkBinReuse_Enabled"></a>
### LootBinReset_AllowPerkBinReuse_Enabled

```
bool LootBinReset_AllowPerkBinReuse_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_Announce_OnResetTrigger_Enabled"></a>
### LootBinReset_Announce_OnResetTrigger_Enabled

```
bool LootBinReset_Announce_OnResetTrigger_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_Announce_Warning_HUD_OnTriggerRoundStart_Enabled"></a>
### LootBinReset_Announce_Warning_HUD_OnTriggerRoundStart_Enabled

```
bool LootBinReset_Announce_Warning_HUD_OnTriggerRoundStart_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_Announce_Warning_NearTrigger_Enabled"></a>
### LootBinReset_Announce_Warning_NearTrigger_Enabled

```
bool LootBinReset_Announce_Warning_NearTrigger_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_Enabled"></a>
### LootBinReset_Enabled

```
bool LootBinReset_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_GetMinLootTierPerRound"></a>
### LootBinReset_GetMinLootTierPerRound

```
int LootBinReset_GetMinLootTierPerRound( int deathStage )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset_multiround.nut`

<a id="LootBinReset_IsLootBin_GoldBin"></a>
### LootBinReset_IsLootBin_GoldBin

```
bool LootBinReset_IsLootBin_GoldBin( entity lootBin )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_IsLootBin_Mythic"></a>
### LootBinReset_IsLootBin_Mythic

```
bool LootBinReset_IsLootBin_Mythic( entity lootBin )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_IsLootBinSpecial"></a>
### LootBinReset_IsLootBinSpecial

```
bool LootBinReset_IsLootBinSpecial( entity lootBin )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_LootBinsHaveReset"></a>
### LootBinReset_LootBinsHaveReset

```
bool LootBinReset_LootBinsHaveReset(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LOOTBINRESET_MULTI_ROUNDTOBINSKIN"></a>
### LOOTBINRESET_MULTI_ROUNDTOBINSKIN

```
const table< int, string > LOOTBINRESET_MULTI_ROUNDTOBINSKIN = {
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset_multiround.nut`

<a id="LootBinReset_MultiRound_Enabled"></a>
### LootBinReset_MultiRound_Enabled

```
bool LootBinReset_MultiRound_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset_multiround.nut`

<a id="LootBinReset_MythicBins_BinPinged"></a>
### LootBinReset_MythicBins_BinPinged

```
void LootBinReset_MythicBins_BinPinged( entity prop, entity wp )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_MythicBins_Enabled"></a>
### LootBinReset_MythicBins_Enabled

```
bool LootBinReset_MythicBins_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_MythicBins_GetHighlightedBin"></a>
### LootBinReset_MythicBins_GetHighlightedBin

```
entity LootBinReset_MythicBins_GetHighlightedBin(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_MythicBins_HaveUniqueInteractPrompt"></a>
### LootBinReset_MythicBins_HaveUniqueInteractPrompt

```
bool LootBinReset_MythicBins_HaveUniqueInteractPrompt(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_MythicBins_MaxMythicBins"></a>
### LootBinReset_MythicBins_MaxMythicBins

```
int LootBinReset_MythicBins_MaxMythicBins(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_MythicBins_UpdateHighlightedBinIcon"></a>
### LootBinReset_MythicBins_UpdateHighlightedBinIcon

```
bool LootBinReset_MythicBins_UpdateHighlightedBinIcon(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_PVAR_LootBinResetType"></a>
### LootBinReset_PVAR_LootBinResetType

```
int LootBinReset_PVAR_LootBinResetType(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_RecentlyOpened_BinsEjectLoot_Enabled"></a>
### LootBinReset_RecentlyOpened_BinsEjectLoot_Enabled

```
bool LootBinReset_RecentlyOpened_BinsEjectLoot_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_RecentlyOpened_TimeThreshold"></a>
### LootBinReset_RecentlyOpened_TimeThreshold

```
float LootBinReset_RecentlyOpened_TimeThreshold(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_RegisterSystem"></a>
### LootBinReset_RegisterSystem

```
void LootBinReset_RegisterSystem( LootbinResetSystem system )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_ServerToClient_SetMythicBinEnt"></a>
### LootBinReset_ServerToClient_SetMythicBinEnt

```
void LootBinReset_ServerToClient_SetMythicBinEnt( entity lootBin )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootBinReset_UseUniqueSpawnSources_Enabled"></a>
### LootBinReset_UseUniqueSpawnSources_Enabled

```
bool LootBinReset_UseUniqueSpawnSources_Enabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="LootbinResetSystem"></a>
### LootbinResetSystem

```
struct LootbinResetSystem
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

```
int systemType = eLootBinResetSystemType.NONE
int functionref(int) GetMinResetLootTier
```

<a id="lootBinType"></a>
### lootBinType

```
enum lootBinType
```
- kind script; VM SERVER, CLIENT; family mp; enum; source `scripts/vscripts/mp/sh_lootbin.gnut`

```
REGULAR
MUNITIONS
SUPPORT
```

<a id="LootDatas_To_LootRefs"></a>
### LootDatas_To_LootRefs

```
array< string > LootDatas_To_LootRefs( array< LootData > lootData )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="LootMarvin_OnDispenseLootAnimEvent"></a>
### LootMarvin_OnDispenseLootAnimEvent

```
void LootMarvin_OnDispenseLootAnimEvent( entity marvin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="LootMarvin_RegisterDialogue"></a>
### LootMarvin_RegisterDialogue

```
void LootMarvin_RegisterDialogue(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_loot_marvin.nut`
- Dialogue ids follow registration order and the client registers this table after the commentary ones.

<a id="LootMarvinArm_OnPickup"></a>
### LootMarvinArm_OnPickup

```
bool LootMarvinArm_OnPickup( entity marvinArm, entity playerUser, int pickupFlags, entity deathBox, int ornull desiredCount )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="LootRollerData"></a>
### LootRollerData

```
struct LootRollerData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_loot_rollers.nut`

```
entity lootRollerModel
entity lootDrone
int lootTier
array<string> lootRefs
table< int, array<string> > lootTables
int minLootTableIdx
int maxLootTableIdx
int lastLootTableIdx
bool hasVaultKey
float damageReceived
array<entity> eyeFXEnts
bool hasReceivedGroundBoost
int rollerAudioState
float lastDamagedTime
float timeOfRelease
bool isPartyRoller
```

<a id="LootRollerDestructionSequenceInternal"></a>
### LootRollerDestructionSequenceInternal

```
void LootRollerDestructionSequenceInternal( entity lootRollerModel, int lootTier )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="LootRollers_CreateLootRoller"></a>
### LootRollers_CreateLootRoller

```
LootRollerData LootRollers_CreateLootRoller( vector origin, vector angles, int forcedLootTier = -1 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="LootRollers_CreateLootRoller_Armory"></a>
### LootRollers_CreateLootRoller_Armory

```
LootRollerData LootRollers_CreateLootRoller_Armory( vector origin, vector angles, int forcedLootTier = -1 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="LootRollers_CreatePathTTLootRoller"></a>
### LootRollers_CreatePathTTLootRoller

```
LootRollerData LootRollers_CreatePathTTLootRoller( vector origin, vector angles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`
- Guaranteed weapon and blue armor per roller

<a id="LootRollers_CreatePhaseDriverLootRoller"></a>
### LootRollers_CreatePhaseDriverLootRoller

```
LootRollerData LootRollers_CreatePhaseDriverLootRoller( vector origin, vector angles, int forcedLootTier = -1 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="LootRollers_ForceAddLootRefToRandomLootRollers"></a>
### LootRollers_ForceAddLootRefToRandomLootRollers

```
void LootRollers_ForceAddLootRefToRandomLootRollers( string lootRef, int numRollers )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="LootRollers_Init"></a>
### LootRollers_Init

```
void LootRollers_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="LootTicks_GetAllLootTicks"></a>
### LootTicks_GetAllLootTicks

```
array<entity> LootTicks_GetAllLootTicks(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_ticks.nut`

<a id="LootTicks_GetStaticLootTicksCount"></a>
### LootTicks_GetStaticLootTicksCount

```
int LootTicks_GetStaticLootTicksCount(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_ticks.nut`

<a id="LootTicks_Init"></a>
### LootTicks_Init

```
void LootTicks_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_ticks.nut`

<a id="LootTicks_SpawnLootTickAtOrigin"></a>
### LootTicks_SpawnLootTickAtOrigin

```
entity LootTicks_SpawnLootTickAtOrigin( vector origin, vector angles, array<string>lootRefs, int lootTier = 4 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_ticks.nut`

<a id="LootTicks_SpawnLootTickLoot"></a>
### LootTicks_SpawnLootTickLoot

```
void LootTicks_SpawnLootTickLoot( entity tick, vector origin, vector launchDir, array<string> lootRefs )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_ticks.nut`

<a id="LootTicks_SpawnLootTickLoot_NoEnt"></a>
### LootTicks_SpawnLootTickLoot_NoEnt

```
void LootTicks_SpawnLootTickLoot_NoEnt( vector origin, vector upDir, vector launchDir, array<string> lootRefs )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_ticks.nut`

<a id="Make_TitleString"></a>
### Make_TitleString

```
string Make_TitleString( string theTitle )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="MakeEntityAsGasEmitter"></a>
### MakeEntityAsGasEmitter

```
void MakeEntityAsGasEmitter( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="ManageAddEntToOutOfBoundsTable"></a>
### ManageAddEntToOutOfBoundsTable

```
void ManageAddEntToOutOfBoundsTable( entity ent, OutOfBoundsDataStruct dataStruct )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="MapPropPlacementUtilities_Init"></a>
### MapPropPlacementUtilities_Init

```
void MapPropPlacementUtilities_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sv_prop_placement_utilities.nut`

<a id="MarkAllWorkbenches"></a>
### MarkAllWorkbenches

```
void MarkAllWorkbenches(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="MarkEntForCleanupOnRoundEnd"></a>
### MarkEntForCleanupOnRoundEnd

```
void MarkEntForCleanupOnRoundEnd( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="MarkEntForCleanupOnWinnerDetermined"></a>
### MarkEntForCleanupOnWinnerDetermined

```
void MarkEntForCleanupOnWinnerDetermined( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="MarkNextStepForPlayer"></a>
### MarkNextStepForPlayer

```
void MarkNextStepForPlayer( entity markedEnt )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="MASS_LOOT_CEREMONY_MUSIC_P1"></a>
### MASS_LOOT_CEREMONY_MUSIC_P1

```
const string MASS_LOOT_CEREMONY_MUSIC_P1 = " "
```
- kind script; VM CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MASS_LOOT_CEREMONY_MUSIC_P2"></a>
### MASS_LOOT_CEREMONY_MUSIC_P2

```
const string MASS_LOOT_CEREMONY_MUSIC_P2 = " "
```
- kind script; VM CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MatchBehavior"></a>
### MatchBehavior

```
struct MatchBehavior
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_match_behavior.gnut`

```
bool isValid
ItemFlavor& character
int behaviorFlags
```

<a id="MatchBehavior_Enabled"></a>
### MatchBehavior_Enabled

```
bool MatchBehavior_Enabled(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehavior_Init"></a>
### MatchBehavior_Init

```
void MatchBehavior_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_AddEndedCallback"></a>
### MatchBehaviorPlayer_AddEndedCallback

```
void MatchBehaviorPlayer_AddEndedCallback( void functionref( entity, bool ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_CanBeFirst"></a>
### MatchBehaviorPlayer_CanBeFirst

```
bool MatchBehaviorPlayer_CanBeFirst( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_CanBeJumpMaster"></a>
### MatchBehaviorPlayer_CanBeJumpMaster

```
bool MatchBehaviorPlayer_CanBeJumpMaster( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_DidAbandonLastMatch"></a>
### MatchBehaviorPlayer_DidAbandonLastMatch

```
bool MatchBehaviorPlayer_DidAbandonLastMatch( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_DidAbandonThisMatch"></a>
### MatchBehaviorPlayer_DidAbandonThisMatch

```
bool MatchBehaviorPlayer_DidAbandonThisMatch( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_DumpHistory"></a>
### MatchBehaviorPlayer_DumpHistory

```
void MatchBehaviorPlayer_DumpHistory( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_Ended"></a>
### MatchBehaviorPlayer_Ended

```
void MatchBehaviorPlayer_Ended( entity player, bool wasUnexpectedDisconnect )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_GetHistory"></a>
### MatchBehaviorPlayer_GetHistory

```
array<MatchBehavior> MatchBehaviorPlayer_GetHistory( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_GetPlayedCharacterCounts"></a>
### MatchBehaviorPlayer_GetPlayedCharacterCounts

```
table<ItemFlavor, int> MatchBehaviorPlayer_GetPlayedCharacterCounts( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_HasEnded"></a>
### MatchBehaviorPlayer_HasEnded

```
bool MatchBehaviorPlayer_HasEnded( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_HasStarted"></a>
### MatchBehaviorPlayer_HasStarted

```
bool MatchBehaviorPlayer_HasStarted( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_OnClientConnected"></a>
### MatchBehaviorPlayer_OnClientConnected

```
void MatchBehaviorPlayer_OnClientConnected( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_OnPlayerDisconnected"></a>
### MatchBehaviorPlayer_OnPlayerDisconnected

```
void MatchBehaviorPlayer_OnPlayerDisconnected( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_RecordDropInfo"></a>
### MatchBehaviorPlayer_RecordDropInfo

```
void MatchBehaviorPlayer_RecordDropInfo( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_RecordPickInfo"></a>
### MatchBehaviorPlayer_RecordPickInfo

```
void MatchBehaviorPlayer_RecordPickInfo( entity player, ItemFlavor character )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchBehaviorPlayer_Started"></a>
### MatchBehaviorPlayer_Started

```
void MatchBehaviorPlayer_Started( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_match_behavior.gnut`

<a id="MatchPreferences_Init"></a>
### MatchPreferences_Init

```
void MatchPreferences_Init(  )
```
- kind script; VM SERVER, UI; family mp; source `scripts/vscripts/mp/_match_preferences.gnut`

<a id="MAX_FAVORED_QUIPS"></a>
### MAX_FAVORED_QUIPS

```
const int MAX_FAVORED_QUIPS = 4
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_quips.nut`

<a id="MAX_FR_REALMS"></a>
### MAX_FR_REALMS

```
const int MAX_FR_REALMS = 60
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/firing_range.gnut`

<a id="MAX_QUIPS_EQUIPPED"></a>
### MAX_QUIPS_EQUIPPED

```
const int MAX_QUIPS_EQUIPPED = 8
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_quips.nut`

<a id="MaybeActivateBloodTTDefense_Thread"></a>
### MaybeActivateBloodTTDefense_Thread

```
void MaybeActivateBloodTTDefense_Thread( entity pickup, entity device, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="MaybeActivateCausticTTDefense_Thread"></a>
### MaybeActivateCausticTTDefense_Thread

```
void MaybeActivateCausticTTDefense_Thread( entity pickup, entity device, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_caustic_tt.nut`

<a id="MaybeActivateRampartTTDefense_Thread"></a>
### MaybeActivateRampartTTDefense_Thread

```
void MaybeActivateRampartTTDefense_Thread( entity pickup, entity device, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="MDL_MEDBAY_EYE_JOINT"></a>
### MDL_MEDBAY_EYE_JOINT

```
const string MDL_MEDBAY_EYE_JOINT = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="MDL_MEDBAY_EYE_STALK"></a>
### MDL_MEDBAY_EYE_STALK

```
const string MDL_MEDBAY_EYE_STALK = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="MDL_MEDBAY_RING"></a>
### MDL_MEDBAY_RING

```
const string MDL_MEDBAY_RING = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`
- Props

<a id="MedBay_GetHealsPercentRemaining"></a>
### MedBay_GetHealsPercentRemaining

```
int MedBay_GetHealsPercentRemaining( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="MedBay_Init"></a>
### MedBay_Init

```
void MedBay_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="MedBay_IsDisabled"></a>
### MedBay_IsDisabled

```
bool MedBay_IsDisabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="MedBay_IsOnCooldown"></a>
### MedBay_IsOnCooldown

```
bool MedBay_IsOnCooldown(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="MedBay_NetworkRegistration"></a>
### MedBay_NetworkRegistration

```
void MedBay_NetworkRegistration(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`
- INITIALIZE

<a id="MEDBAY_PING_SCRIPT_NAME"></a>
### MEDBAY_PING_SCRIPT_NAME

```
const string MEDBAY_PING_SCRIPT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="MedBayData"></a>
### MedBayData

```
struct MedBayData
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_medical_bay.gnut`; differs between VMs

<a id="MedBayData"></a>
### MedBayData

```
struct MedBayData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_medical_bay.gnut`; differs between VMs

```
entity trigger
entity pingProp
entity audioController
array<entity> glowingEntities
array<entity> crossVFX
array<entity> crossPulseVFX
entity platformVFX
int currState = eMedBayState.IDLE
int prevState = eMedBayState.IDLE
int healAmount = MEDBAY_REGEN_HEAL_POOL
int maxHealAmount = MEDBAY_REGEN_HEAL_POOL
array< entity > playersInTrigger
table<entity, int> playerHandles
bool isOutOfRing = false
```

<a id="MIN_AIRDROP_DISPLACEMENT"></a>
### MIN_AIRDROP_DISPLACEMENT

```
const float MIN_AIRDROP_DISPLACEMENT = 5000.0
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="MirageVoyage_Init"></a>
### MirageVoyage_Init

```
void MirageVoyage_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_mirage_voyage.nut`

<a id="MOBILE_RESPAWN_BEACON_SCRIPTNAME"></a>
### MOBILE_RESPAWN_BEACON_SCRIPTNAME

```
const string MOBILE_RESPAWN_BEACON_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="MOBILE_RESPAWN_BEACON_TARGETNAME"></a>
### MOBILE_RESPAWN_BEACON_TARGETNAME

```
const string MOBILE_RESPAWN_BEACON_TARGETNAME = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ModelPerformEmote"></a>
### ModelPerformEmote

```
void ModelPerformEmote( entity model, ItemFlavor item, entity mover, bool oneShot = true, bool autoFlourish = false, EHI modelPlayerEHI = EHI_null )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ModelViewer_Init"></a>
### ModelViewer_Init

```
void ModelViewer_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_model_viewer.nut`

<a id="ModEvent_DamagePlayerOrNPC_Original"></a>
### ModEvent_DamagePlayerOrNPC_Original

```
void ModEvent_DamagePlayerOrNPC_Original( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`
- TODO: Get an equivalent callback happening on the client, so we can stop using ServerCallback_PlayerTookDamage which is always out of date to some degree.

<a id="ModEvent_OnPlayerKilled"></a>
### ModEvent_OnPlayerKilled

```
void ModEvent_OnPlayerKilled( entity victim, entity attacker )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sv_mod_events.gnut`

<a id="ModEvent_OnPlayerSpawned"></a>
### ModEvent_OnPlayerSpawned

```
void ModEvent_OnPlayerSpawned( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sv_mod_events.gnut`

<a id="MP_OnClientConnected"></a>
### MP_OnClientConnected

```
void MP_OnClientConnected( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="MpSpaceElevator_Init"></a>
### MpSpaceElevator_Init

```
void MpSpaceElevator_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="MusicPack_GetCharacter"></a>
### MusicPack_GetCharacter

```
ItemFlavor MusicPack_GetCharacter( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetCharacterSelectMusic_Async"></a>
### MusicPack_GetCharacterSelectMusic_Async

```
string MusicPack_GetCharacterSelectMusic_Async( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetCharacterSelectMusic_Duo"></a>
### MusicPack_GetCharacterSelectMusic_Duo

```
string MusicPack_GetCharacterSelectMusic_Duo( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetCharacterSelectMusic_Quad"></a>
### MusicPack_GetCharacterSelectMusic_Quad

```
string MusicPack_GetCharacterSelectMusic_Quad( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetCharacterSelectMusic_Solo"></a>
### MusicPack_GetCharacterSelectMusic_Solo

```
string MusicPack_GetCharacterSelectMusic_Solo( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetCharacterSelectMusic_Squad"></a>
### MusicPack_GetCharacterSelectMusic_Squad

```
string MusicPack_GetCharacterSelectMusic_Squad( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetFiringRangeMusic"></a>
### MusicPack_GetFiringRangeMusic

```
string MusicPack_GetFiringRangeMusic( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetLobbyIntoCharacterSelectMusic"></a>
### MusicPack_GetLobbyIntoCharacterSelectMusic

```
string MusicPack_GetLobbyIntoCharacterSelectMusic( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetLobbyMusic"></a>
### MusicPack_GetLobbyMusic

```
string MusicPack_GetLobbyMusic( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetLossMusic"></a>
### MusicPack_GetLossMusic

```
string MusicPack_GetLossMusic( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetMainMenuToLobbyMusic"></a>
### MusicPack_GetMainMenuToLobbyMusic

```
string MusicPack_GetMainMenuToLobbyMusic( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetPortraitBlend"></a>
### MusicPack_GetPortraitBlend

```
float MusicPack_GetPortraitBlend( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetPortraitImage"></a>
### MusicPack_GetPortraitImage

```
asset MusicPack_GetPortraitImage( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetPregamePreviewMusic"></a>
### MusicPack_GetPregamePreviewMusic

```
string MusicPack_GetPregamePreviewMusic( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetPreviewMusic"></a>
### MusicPack_GetPreviewMusic

```
string MusicPack_GetPreviewMusic( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetSkydiveAsyncMusic"></a>
### MusicPack_GetSkydiveAsyncMusic

```
string MusicPack_GetSkydiveAsyncMusic( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetSkydiveMusic"></a>
### MusicPack_GetSkydiveMusic

```
string MusicPack_GetSkydiveMusic( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetSortOrdinal"></a>
### MusicPack_GetSortOrdinal

```
int MusicPack_GetSortOrdinal( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_GetWinMusic"></a>
### MusicPack_GetWinMusic

```
string MusicPack_GetWinMusic( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MusicPack_IsCharacterBased"></a>
### MusicPack_IsCharacterBased

```
bool MusicPack_IsCharacterBased( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="MYTHIC_BIN_ICON"></a>
### MYTHIC_BIN_ICON

```
const asset MYTHIC_BIN_ICON = $" "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="MYTHIC_BIN_ICON_UP_OFFSET"></a>
### MYTHIC_BIN_ICON_UP_OFFSET

```
const float MYTHIC_BIN_ICON_UP_OFFSET = 35
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="MYTHIC_BIN_SKIN_NAME"></a>
### MYTHIC_BIN_SKIN_NAME

```
const string MYTHIC_BIN_SKIN_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="Mythic_ChallengeProgress"></a>
### Mythic_ChallengeProgress

```
struct Mythic_ChallengeProgress
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_mythics.nut`

```
ItemFlavor& challenge
int challengeProgress
int statMarker
```

<a id="MythicBin_ExtendedUseSuccess"></a>
### MythicBin_ExtendedUseSuccess

```
void MythicBin_ExtendedUseSuccess( entity lootbin, entity player, ExtendedUseSettings settings )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="MythicBin_OnUse"></a>
### MythicBin_OnUse

```
void MythicBin_OnUse( entity lootbin, entity player, int useInputFlags )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="Mythics_CharacterHasMythic"></a>
### Mythics_CharacterHasMythic

```
bool Mythics_CharacterHasMythic( ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetAllSkinsFromBase"></a>
### Mythics_GetAllSkinsFromBase

```
array<ItemFlavor> Mythics_GetAllSkinsFromBase( ItemFlavor baseSkin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetBoostEnabledChallengeProgressMade"></a>
### Mythics_GetBoostEnabledChallengeProgressMade

```
array<Mythic_ChallengeProgress> Mythics_GetBoostEnabledChallengeProgressMade( entity player, array<ItemFlavor> boostEnabledChallenges )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetChallengeForCharacter"></a>
### Mythics_GetChallengeForCharacter

```
ItemFlavor Mythics_GetChallengeForCharacter( ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetChallengeForSkin"></a>
### Mythics_GetChallengeForSkin

```
ItemFlavor Mythics_GetChallengeForSkin( ItemFlavor skin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetChallengeGUIDForSkinGUID"></a>
### Mythics_GetChallengeGUIDForSkinGUID

```
SettingsAssetGUID Mythics_GetChallengeGUIDForSkinGUID( SettingsAssetGUID skinGUID )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetCharacterForSkin"></a>
### Mythics_GetCharacterForSkin

```
ItemFlavor Mythics_GetCharacterForSkin( ItemFlavor skin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetCharacterSkinForCustomExecution"></a>
### Mythics_GetCharacterSkinForCustomExecution

```
ItemFlavor Mythics_GetCharacterSkinForCustomExecution( ItemFlavor execution )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetCustomExecutionForCharacterOrSkin"></a>
### Mythics_GetCustomExecutionForCharacterOrSkin

```
ItemFlavor Mythics_GetCustomExecutionForCharacterOrSkin( ItemFlavor characterOrSkin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetCustomSkydivetrailForCharacterOrSkin"></a>
### Mythics_GetCustomSkydivetrailForCharacterOrSkin

```
ItemFlavor Mythics_GetCustomSkydivetrailForCharacterOrSkin( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetItemTierForSkin"></a>
### Mythics_GetItemTierForSkin

```
ItemFlavor ornull Mythics_GetItemTierForSkin( ItemFlavor skin, int tier )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetMythicSkinGUIDsForCharacter"></a>
### Mythics_GetMythicSkinGUIDsForCharacter

```
array<int> Mythics_GetMythicSkinGUIDsForCharacter( ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetNumTiersUnlockedForSkin"></a>
### Mythics_GetNumTiersUnlockedForSkin

```
int Mythics_GetNumTiersUnlockedForSkin( entity player, ItemFlavor skin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetPlayerBoostedMythicChallenges"></a>
### Mythics_GetPlayerBoostedMythicChallenges

```
array< ItemFlavor > Mythics_GetPlayerBoostedMythicChallenges( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetSkinBaseNameForCharacter"></a>
### Mythics_GetSkinBaseNameForCharacter

```
string Mythics_GetSkinBaseNameForCharacter( ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetSkinTierForCharacter"></a>
### Mythics_GetSkinTierForCharacter

```
ItemFlavor ornull Mythics_GetSkinTierForCharacter( ItemFlavor character, int tier )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetSkinTierIntForSkin"></a>
### Mythics_GetSkinTierIntForSkin

```
int Mythics_GetSkinTierIntForSkin( ItemFlavor skin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_GetStoreImageForCharacter"></a>
### Mythics_GetStoreImageForCharacter

```
asset Mythics_GetStoreImageForCharacter( ItemFlavor character, int tier )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_IsCustomExecutionInMythicBundle"></a>
### Mythics_IsCustomExecutionInMythicBundle

```
bool Mythics_IsCustomExecutionInMythicBundle( ItemFlavor execution )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_IsCustomExecutionUnlocked"></a>
### Mythics_IsCustomExecutionUnlocked

```
bool Mythics_IsCustomExecutionUnlocked( entity player, ItemFlavor skin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_IsExecutionUsableOnTier1AndTier2"></a>
### Mythics_IsExecutionUsableOnTier1AndTier2

```
bool Mythics_IsExecutionUsableOnTier1AndTier2( ItemFlavor skinOrCharacter )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_IsItemFlavorMythic"></a>
### Mythics_IsItemFlavorMythic

```
bool Mythics_IsItemFlavorMythic( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_IsItemFlavorMythicSkin"></a>
### Mythics_IsItemFlavorMythicSkin

```
bool Mythics_IsItemFlavorMythicSkin( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_IsMythicSetWithFinisher"></a>
### Mythics_IsMythicSetWithFinisher

```
bool Mythics_IsMythicSetWithFinisher( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_RegisterBoostedMythicChallengeForPlayer"></a>
### Mythics_RegisterBoostedMythicChallengeForPlayer

```
void Mythics_RegisterBoostedMythicChallengeForPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_ShouldForceCustomExecution"></a>
### Mythics_ShouldForceCustomExecution

```
bool Mythics_ShouldForceCustomExecution( entity player, ItemFlavor skin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_SkinHasCustomExecution"></a>
### Mythics_SkinHasCustomExecution

```
bool Mythics_SkinHasCustomExecution( ItemFlavor skin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`
- Use this to check for 1:1 skin-executions (v1 prestige finishers)

<a id="Mythics_SkinHasCustomSkydivetrail"></a>
### Mythics_SkinHasCustomSkydivetrail

```
bool Mythics_SkinHasCustomSkydivetrail( ItemFlavor skin )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_ToggleTrackChallenge"></a>
### Mythics_ToggleTrackChallenge

```
void Mythics_ToggleTrackChallenge( ItemFlavor challenge )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_UnregisterBoostedMythicChallengesForPlayer"></a>
### Mythics_UnregisterBoostedMythicChallengesForPlayer

```
void Mythics_UnregisterBoostedMythicChallengesForPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="Mythics_UpdateLootCeremonyTrackingButton"></a>
### Mythics_UpdateLootCeremonyTrackingButton

```
void Mythics_UpdateLootCeremonyTrackingButton(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="NESSIE_BALLOON_SCRIPTNAME"></a>
### NESSIE_BALLOON_SCRIPTNAME

```
const string NESSIE_BALLOON_SCRIPTNAME = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="NessieSkinIndexes"></a>
### NessieSkinIndexes

```
enum NessieSkinIndexes
```
- kind script; VM SERVER; family mp; enum; source `scripts/vscripts/mp/_staging_area_ee.gnut`

```
GREEN_NESSIE = 0
YELLOW_NESSIE
PINK_NESSIE
TURQUOISE_NESSIE
BLUE_NESSIE
RED_NESSIE
MOY_NESSIE
LARGE_NESSIE
PURPLE_NESSIE
count
```

<a id="NestedGladiatorCardHandle"></a>
### NestedGladiatorCardHandle

```
struct NestedGladiatorCardHandle
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
var parentRui
string argName
var cardRui
int presentation = eGladCardPresentation.OFF
bool isFrontFace
bool isBackFace
int situation = eGladCardDisplaySituation._INVALID
bool shouldShowDetails = false
bool isMoving = false
PakHandle ornull framePakHandleOrNull = null
NestedWidgetState fgFrameNWS
NestedWidgetState bgFrameNWS
NestedWidgetState[GLADIATOR_CARDS_NUM_BADGES] badgeNWSList
CharacterCaptureState ornull characterCaptureStateOrNull = null
EHI currentOwnerEHI
int lifestateOverride = eGladCardLifestateOverride.NONE
float startTime = 0.0
string ornull overrideName = null
ItemFlavor ornull overrideCharacter = null
ItemFlavor ornull overrideSkin = null
ItemFlavor ornull overrideFrame = null
ItemFlavor ornull overrideStance = null
ItemFlavor ornull overrideMeleeSkin = null
ItemFlavor ornull[GLADIATOR_CARDS_NUM_BADGES] overrideBadgeList
int[GLADIATOR_CARDS_NUM_BADGES] overrideBadgeDataIntegerList
ItemFlavor ornull[GLADIATOR_CARDS_NUM_TRACKERS] overrideTrackerArtList
ItemFlavor ornull[GLADIATOR_CARDS_NUM_TRACKERS] overrideTrackerList
int[GLADIATOR_CARDS_NUM_TRACKERS] overrideTrackerDataIntegerList
int ornull rankedScoreOrNull = null
int ornull rankedLadderPosOrNull = null
bool ornull rankedForceShowOrNull = null
int ornull rankedScoreOrNullPrevSeason = null
int ornull rankedLadderPosOrNullPrevSeason = null
int ornull arenasRankedScoreOrNull = null
int ornull arenasRankedLadderPosOrNull = null
bool ornull arenasRankedForceShowOrNull = null
bool disableBlur = false
bool isKiller = false
bool canShowUpgrades = false
bool showUpgrades = false
bool updateQueued = false
OnStancePIPSlotReadyFuncType onStancePIPSlotReadyFunc = null
bool waitUserInfoUpdate = false
string[GLADIATOR_CARDS_NUM_TRACKERS] overrideTrackerLabelList
string[GLADIATOR_CARDS_NUM_TRACKERS] overrideTrackerSuffixList
bool rawTrackersAuthored = false
```

<a id="NestedWidgetState"></a>
### NestedWidgetState

```
struct NestedWidgetState
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
var rui
asset ruiAsset = $""
```

<a id="NETVAR_FR_RANGEMASTER_EHI"></a>
### NETVAR_FR_RANGEMASTER_EHI

```
const string NETVAR_FR_RANGEMASTER_EHI = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/firing_range.gnut`

<a id="NUM_LOOT_ROLLER_FX_ATTACH_POINTS"></a>
### NUM_LOOT_ROLLER_FX_ATTACH_POINTS

```
const int NUM_LOOT_ROLLER_FX_ATTACH_POINTS = 12
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="NUM_SKYDIVE_EMOTE_SLOTS"></a>
### NUM_SKYDIVE_EMOTE_SLOTS

```
const int NUM_SKYDIVE_EMOTE_SLOTS = 8
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="ObserverThread"></a>
### ObserverThread

```
void ObserverThread( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="OFFSET_DROPPOD_RAMPART_ICON_UP"></a>
### OFFSET_DROPPOD_RAMPART_ICON_UP

```
const float OFFSET_DROPPOD_RAMPART_ICON_UP = 75
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrop_mythic_s24.gnut`

<a id="OlympusStoryEvents_Init"></a>
### OlympusStoryEvents_Init

```
void OlympusStoryEvents_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_olympus_story_events.nut`

<a id="OnAirdropUse"></a>
### OnAirdropUse

```
void OnAirdropUse( entity dropPod, entity player, int useInputFlags )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="OnDroneAttemptHackBunkerScreen"></a>
### OnDroneAttemptHackBunkerScreen

```
void OnDroneAttemptHackBunkerScreen( entity screenModel, entity player, entity drone )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_crypto_underground_screens.nut`

<a id="OnEntEnterOutOfBounds"></a>
### OnEntEnterOutOfBounds

```
void OnEntEnterOutOfBounds( entity trigger, entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OnEntLeaveOutOfBounds"></a>
### OnEntLeaveOutOfBounds

```
void OnEntLeaveOutOfBounds( entity trigger, entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OnInfoIntermissionSpawn"></a>
### OnInfoIntermissionSpawn

```
void OnInfoIntermissionSpawn( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="OnNetworkedTriggerOOBCreated"></a>
### OnNetworkedTriggerOOBCreated

```
void OnNetworkedTriggerOOBCreated( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OnOutOfBoundsTriggerDestroyed"></a>
### OnOutOfBoundsTriggerDestroyed

```
void OnOutOfBoundsTriggerDestroyed( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OnPlayerKilled_DeathNotify"></a>
### OnPlayerKilled_DeathNotify

```
void OnPlayerKilled_DeathNotify( entity player, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="OnTitanBecomesPilot_OutOfBoundsCheck"></a>
### OnTitanBecomesPilot_OutOfBoundsCheck

```
void OnTitanBecomesPilot_OutOfBoundsCheck( entity pilot, entity npc_titan )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OnUseTutorialPopupThread"></a>
### OnUseTutorialPopupThread

```
void OnUseTutorialPopupThread( entity ent )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="OnWinnerDetermined"></a>
### OnWinnerDetermined

```
void OnWinnerDetermined(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="OOB_GetAllowedTimeInAir"></a>
### OOB_GetAllowedTimeInAir

```
float OOB_GetAllowedTimeInAir(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OOB_GetAllowedTimeInAirResetThreshold"></a>
### OOB_GetAllowedTimeInAirResetThreshold

```
float OOB_GetAllowedTimeInAirResetThreshold(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OpenCanyonlandsBunkerHatch"></a>
### OpenCanyonlandsBunkerHatch

```
void OpenCanyonlandsBunkerHatch( HatchData data, bool createZiplines )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_hatch_bunkers.gnut`

<a id="OutOfBounds_OnGameStatePlaying"></a>
### OutOfBounds_OnGameStatePlaying

```
void OutOfBounds_OnGameStatePlaying(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OutOfBoundsDataStruct"></a>
### OutOfBoundsDataStruct

```
struct OutOfBoundsDataStruct
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_base_gametype.gnut`

```
int outOfBoundsTriggersTouched = 0
float timeBackInBound = 0
float timeLeftBeforeDyingFromOutOfBounds = OUT_OF_BOUNDS_TIME_LIMIT
int disabledCount = 0
array<entity> touchedTriggers = []
bool wasOutOfBounds = false
float enterTime
float leaveTime = FLT_MAX
float timeSpentOutOfBounds
float timeSpentOutOfBoundsInAir
bool isOutOfBoundsAndNotOnGround = false
```

<a id="OutOfBoundsDisable"></a>
### OutOfBoundsDisable

```
void OutOfBoundsDisable(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OutOfBoundsEnable"></a>
### OutOfBoundsEnable

```
void OutOfBoundsEnable(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OutOfBoundsHolster"></a>
### OutOfBoundsHolster

```
void OutOfBoundsHolster( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OutOfBoundsSetup"></a>
### OutOfBoundsSetup

```
void OutOfBoundsSetup(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="OutOfBoundsTriggerData"></a>
### OutOfBoundsTriggerData

```
struct OutOfBoundsTriggerData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_base_gametype.gnut`

```
int disabledCount = 0
```

<a id="OutsourceViewer_Toggle"></a>
### OutsourceViewer_Toggle

```
void OutsourceViewer_Toggle( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_art_outsource_tool.nut`

<a id="OverrideGameModeUsedForEntityRemoval"></a>
### OverrideGameModeUsedForEntityRemoval

```
void OverrideGameModeUsedForEntityRemoval( string override )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="PARTY_BALL_SCRIPTNAME"></a>
### PARTY_BALL_SCRIPTNAME

```
const string PARTY_BALL_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="PathTT_AddCallbackOnHologramChanged"></a>
### PathTT_AddCallbackOnHologramChanged

```
void PathTT_AddCallbackOnHologramChanged( void functionref( int index ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="PathTT_Init"></a>
### PathTT_Init

```
void PathTT_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="PathTT_OnNetworkRegistration"></a>
### PathTT_OnNetworkRegistration

```
void PathTT_OnNetworkRegistration(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="PathTT_PlayAnnouncerLineForPlayersInRing"></a>
### PathTT_PlayAnnouncerLineForPlayersInRing

```
void PathTT_PlayAnnouncerLineForPlayersInRing( int lineId )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="PerformFavoredQuipAtSlot"></a>
### PerformFavoredQuipAtSlot

```
void PerformFavoredQuipAtSlot( int index )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="PerformQuip"></a>
### PerformQuip

```
void PerformQuip( entity player, int index )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="PerformQuipAtSlot"></a>
### PerformQuipAtSlot

```
void PerformQuipAtSlot( int index )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="PHASE_EXIT_VELOCITY"></a>
### PHASE_EXIT_VELOCITY

```
const float PHASE_EXIT_VELOCITY = 140
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="PHASE_GATE_EXIT_3P"></a>
### PHASE_GATE_EXIT_3P

```
const string PHASE_GATE_EXIT_3P = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="PHASE_REPOSITION_TIME"></a>
### PHASE_REPOSITION_TIME

```
const float PHASE_REPOSITION_TIME = 2.0
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="PhaseDriver_Init"></a>
### PhaseDriver_Init

```
void PhaseDriver_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PhaseDriver_IsPhaseDriverEnabled"></a>
### PhaseDriver_IsPhaseDriverEnabled

```
bool PhaseDriver_IsPhaseDriverEnabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PHASEDRIVER_VFX_ACTIVE"></a>
### PHASEDRIVER_VFX_ACTIVE

```
const asset PHASEDRIVER_VFX_ACTIVE = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PHASEDRIVER_VFX_AMBIENT"></a>
### PHASEDRIVER_VFX_AMBIENT

```
const asset PHASEDRIVER_VFX_AMBIENT = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PHASEDRIVER_VFX_LOOTSPAWN"></a>
### PHASEDRIVER_VFX_LOOTSPAWN

```
const asset PHASEDRIVER_VFX_LOOTSPAWN = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PHASEDRIVER_VFX_SPARKS_BATTERY_1"></a>
### PHASEDRIVER_VFX_SPARKS_BATTERY_1

```
const asset PHASEDRIVER_VFX_SPARKS_BATTERY_1 = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PHASEDRIVER_VFX_SPARKS_BATTERY_2"></a>
### PHASEDRIVER_VFX_SPARKS_BATTERY_2

```
const asset PHASEDRIVER_VFX_SPARKS_BATTERY_2 = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PHASEDRIVER_VFX_SPARKS_PORTAL_1"></a>
### PHASEDRIVER_VFX_SPARKS_PORTAL_1

```
const asset PHASEDRIVER_VFX_SPARKS_PORTAL_1 = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PHASEDRIVER_VFX_SPARKS_PORTAL_2"></a>
### PHASEDRIVER_VFX_SPARKS_PORTAL_2

```
const asset PHASEDRIVER_VFX_SPARKS_PORTAL_2 = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_teleporter_maptoy.nut`

<a id="PickBestObserverTarget"></a>
### PickBestObserverTarget

```
entity PickBestObserverTarget( entity player, int cycleDirection = 0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PickBestPlayerOnteamToObserve"></a>
### PickBestPlayerOnteamToObserve

```
entity PickBestPlayerOnteamToObserve( array< entity > playerAliveOnTeam, entity observingPlayer, int cycleDirection = 0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PICKING_UP_RESPAWN_BANNER_AND_MRB_ANIM"></a>
### PICKING_UP_RESPAWN_BANNER_AND_MRB_ANIM

```
const string PICKING_UP_RESPAWN_BANNER_AND_MRB_ANIM = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="PICKING_UP_RESPAWN_BANNER_ANIM"></a>
### PICKING_UP_RESPAWN_BANNER_ANIM

```
const string PICKING_UP_RESPAWN_BANNER_ANIM = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="PIN_AddPlayer"></a>
### PIN_AddPlayer

```
void PIN_AddPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_AddToPlayerCountStat"></a>
### PIN_AddToPlayerCountStat

```
void PIN_AddToPlayerCountStat( entity player, string ability )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_AirdropAction"></a>
### PIN_AirdropAction

```
void PIN_AirdropAction( string actionType, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_BattlepassMilestonePageView"></a>
### PIN_BattlepassMilestonePageView

```
void PIN_BattlepassMilestonePageView( string currentID, float openDuration, int currentMilestone, bool hasPurchased, array<string> rewardClicked, int tabIndex )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_BattlepassPurchase"></a>
### PIN_BattlepassPurchase

```
void PIN_BattlepassPurchase( string currentID, bool isBundle )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_BonusMeterPlayerProgressedMeter"></a>
### PIN_BonusMeterPlayerProgressedMeter

```
void PIN_BonusMeterPlayerProgressedMeter( entity player, int previousLevel, int packsToOpen, int meterGoal, string bonusMeterID, string reward = "" )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_CCB_Record_DynamicStats_TimeBetweenResets"></a>
### PIN_CCB_Record_DynamicStats_TimeBetweenResets

```
void PIN_CCB_Record_DynamicStats_TimeBetweenResets( entity player, int timeDelta )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="PIN_CircleLocation"></a>
### PIN_CircleLocation

```
void PIN_CircleLocation( string type, vector origin, float radius, string action )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_ClientControllerInfo"></a>
### PIN_ClientControllerInfo

```
void PIN_ClientControllerInfo(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_ComicPageView"></a>
### PIN_ComicPageView

```
void PIN_ComicPageView( string currentID, string previousID, float viewDuration )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Currency_LegendLocker_OnUnlock"></a>
### PIN_Currency_LegendLocker_OnUnlock

```
void PIN_Currency_LegendLocker_OnUnlock( string pageName, string categoryName, string itemName, string qualityName, int price, string currency, bool offersWidgetActive )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Customization"></a>
### PIN_Customization

```
void PIN_Customization( ItemFlavor ornull context, ItemFlavor itemFlavor, string customizeAction, int index, int ornull tier )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_DamageDone"></a>
### PIN_DamageDone

```
void PIN_DamageDone( entity attacker, entity victim, float damageAmount )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_DamageDoneToPlayerForWeapon"></a>
### PIN_DamageDoneToPlayerForWeapon

```
void PIN_DamageDoneToPlayerForWeapon( entity attacker, string weaponclassname, float damageAmount, bool isHeadshot )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_DeadPeriodEnded"></a>
### PIN_DeadPeriodEnded

```
void PIN_DeadPeriodEnded( entity player, string reason, DeadPeriodData data )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_DynamicDialogue"></a>
### PIN_DynamicDialogue

```
void PIN_DynamicDialogue( string alias )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`; differs between VMs

<a id="PIN_EscrowPreventedGifting"></a>
### PIN_EscrowPreventedGifting

```
void PIN_EscrowPreventedGifting(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_EscrowTrustedUserSegmentStatus"></a>
### PIN_EscrowTrustedUserSegmentStatus

```
void PIN_EscrowTrustedUserSegmentStatus( bool isTrusted )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_FadeOutScreen"></a>
### PIN_FadeOutScreen

```
void PIN_FadeOutScreen(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_GameEnd"></a>
### PIN_GameEnd

```
void PIN_GameEnd(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_GameStart"></a>
### PIN_GameStart

```
void PIN_GameStart(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_GameStartedForPlayer"></a>
### PIN_GameStartedForPlayer

```
void PIN_GameStartedForPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_GameStateChanged"></a>
### PIN_GameStateChanged

```
void PIN_GameStateChanged( int gameState )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_GetRarityFromTier"></a>
### PIN_GetRarityFromTier

```
string PIN_GetRarityFromTier( int tier )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_GiftTiming"></a>
### PIN_GiftTiming

```
void PIN_GiftTiming( bool wasSuccessful, float totalTime, bool timedOut )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_GRXInventoryNotReadyTimeout"></a>
### PIN_GRXInventoryNotReadyTimeout

```
void PIN_GRXInventoryNotReadyTimeout( entity player, table scriptStateInfo )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_GRXOperationNotInScriptState"></a>
### PIN_GRXOperationNotInScriptState

```
void PIN_GRXOperationNotInScriptState( int initTime, int currentTime, int queryGoal )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Init"></a>
### PIN_Init

```
void PIN_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Interact"></a>
### PIN_Interact

```
void PIN_Interact( entity player, string sound, ... )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_ItemPickup"></a>
### PIN_ItemPickup

```
void PIN_ItemPickup( entity player, entity pickup, string ref, int unitsPickedUp )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_LobbyPopUp_Event"></a>
### PIN_LobbyPopUp_Event

```
void PIN_LobbyPopUp_Event( string popupType, int status )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_MantleBoostFtuePageView"></a>
### PIN_MantleBoostFtuePageView

```
void PIN_MantleBoostFtuePageView( string answerText )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_MarkOnMap"></a>
### PIN_MarkOnMap

```
void PIN_MarkOnMap( string tagType, string uniqueId, string itemRef, vector pingPos )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Message"></a>
### PIN_Message

```
void PIN_Message( string titleText, string messageText, string msgType, bool isClick )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_NET_TraceRouteResult"></a>
### PIN_NET_TraceRouteResult

```
void PIN_NET_TraceRouteResult( entity player, table result )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_OnPlayerHealed"></a>
### PIN_OnPlayerHealed

```
void PIN_OnPlayerHealed( entity player, ... )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_OnWeaponAttack"></a>
### PIN_OnWeaponAttack

```
void PIN_OnWeaponAttack( entity player, entity meleeAttackWeapon, string classname, int num, vector origin, vector lookDirection )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PageView"></a>
### PIN_PageView

```
void PIN_PageView( string menuName, float openDuration, string fromId, bool isDialog, table metaData )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_ChallegeMainMenu"></a>
### PIN_PageView_ChallegeMainMenu

```
void PIN_PageView_ChallegeMainMenu( string menuName, int openDuration, string fromId, string clickType )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_ChallegeMainMenuTile"></a>
### PIN_PageView_ChallegeMainMenuTile

```
void PIN_PageView_ChallegeMainMenuTile( string menuName, int openDuration, string fromId, string clickType, string challenge_tile )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_ChallegeMenuBlock"></a>
### PIN_PageView_ChallegeMenuBlock

```
void PIN_PageView_ChallegeMenuBlock( string menuName, int openDuration, string fromId, string clickType, string challenge_tile, string challenge_block )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_ChallegeMenuInspectChallenge"></a>
### PIN_PageView_ChallegeMenuInspectChallenge

```
void PIN_PageView_ChallegeMenuInspectChallenge( string menuName, int openDuration, string fromId, string clickType, string challenge_tile, string challenge_block, string challenge_id, bool is_narrative_challenge )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_EventsTab"></a>
### PIN_PageView_EventsTab

```
void PIN_PageView_EventsTab( string menuName, int openDuration, string fromId, int sectionNum, int pageNum, string linkName, string clickType, string eventName )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_EventsTabMilestoneInfoPage"></a>
### PIN_PageView_EventsTabMilestoneInfoPage

```
void PIN_PageView_EventsTabMilestoneInfoPage( string menuName, int openDuration, string fromId, int pageNum, string infoPageName, string clickType, string milestoneName )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_EventsTabMilestoneViewPurchasePanel"></a>
### PIN_PageView_EventsTabMilestoneViewPurchasePanel

```
void PIN_PageView_EventsTabMilestoneViewPurchasePanel( string menuName, int openDuration, string fromId, int pageNum, string clickType, string milestoneName, bool asGift = false )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_EventsTabOffer"></a>
### PIN_PageView_EventsTabOffer

```
void PIN_PageView_EventsTabOffer( string menuName, int openDuration, string fromId, int buttonIndex, string linkName, string clickType, string eventName, string offerAlias, bool isReward )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_ImageButtonModal"></a>
### PIN_PageView_ImageButtonModal

```
void PIN_PageView_ImageButtonModal( string menuName, float openDuration )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_LegendLocker"></a>
### PIN_PageView_LegendLocker

```
void PIN_PageView_LegendLocker( string pageName, int viewCount )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_LegendLocker_OnItemView"></a>
### PIN_PageView_LegendLocker_OnItemView

```
void PIN_PageView_LegendLocker_OnItemView( string pageName, int itemClickCount )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_Offer"></a>
### PIN_PageView_Offer

```
void PIN_PageView_Offer( string pageName, string prevPage, int openDuration, int sectionNum, int pageNum, string linkName, string clickType, string offerName, int offerPriority, string slotType, int totalOffers, int expirationTime )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_OffersWidget_OnDisplay"></a>
### PIN_PageView_OffersWidget_OnDisplay

```
void PIN_PageView_OffersWidget_OnDisplay( string pageName, string itemName, int offerCount )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_Store"></a>
### PIN_PageView_Store

```
void PIN_PageView_Store( string pageName, string prevPage, int openDuration, int sectionNum, int pageNum, string linkName, string clickType, int totalOffers, int expirationTime )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_StoreMilestone"></a>
### PIN_PageView_StoreMilestone

```
void PIN_PageView_StoreMilestone( string menuName, int openDuration, string fromId, int pageNum, string linkName, string clickType, string milestoneName )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_StoreMilestoneInfoPage"></a>
### PIN_PageView_StoreMilestoneInfoPage

```
void PIN_PageView_StoreMilestoneInfoPage( string menuName, int openDuration, string fromId, int pageNum, string infoPageName, string clickType, string milestoneName )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_StoreMilestoneOffer"></a>
### PIN_PageView_StoreMilestoneOffer

```
void PIN_PageView_StoreMilestoneOffer( string menuName, int openDuration, string fromId, int buttonIndex, string linkName, string clickType, string eventName, string offerAlias, bool isReward )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_StoreMilestoneViewPurchasePanel"></a>
### PIN_PageView_StoreMilestoneViewPurchasePanel

```
void PIN_PageView_StoreMilestoneViewPurchasePanel( string menuName, int openDuration, string fromId, int pageNum, string clickType, string milestoneName, bool asGift = false )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_TutorialModal"></a>
### PIN_PageView_TutorialModal

```
void PIN_PageView_TutorialModal( string type, string uniqueId )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PageView_WishlistDialog"></a>
### PIN_PageView_WishlistDialog

```
void PIN_PageView_WishlistDialog( string state )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Perks_ExtendedSupplyBinCreated"></a>
### PIN_Perks_ExtendedSupplyBinCreated

```
void PIN_Perks_ExtendedSupplyBinCreated( entity bin, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Perks_RingConsoleCreated"></a>
### PIN_Perks_RingConsoleCreated

```
void PIN_Perks_RingConsoleCreated( entity beacon, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Perks_RingConsoleScanned"></a>
### PIN_Perks_RingConsoleScanned

```
void PIN_Perks_RingConsoleScanned( entity player, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Perks_SurveyBeaconCreated"></a>
### PIN_Perks_SurveyBeaconCreated

```
void PIN_Perks_SurveyBeaconCreated( entity beacon, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Perks_SurveyBeaconScanned"></a>
### PIN_Perks_SurveyBeaconScanned

```
void PIN_Perks_SurveyBeaconScanned( entity player, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Perks_WeaponSupplyBinCreated"></a>
### PIN_Perks_WeaponSupplyBinCreated

```
void PIN_Perks_WeaponSupplyBinCreated( entity bin, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Perks_WeaponSupplyBinLooted"></a>
### PIN_Perks_WeaponSupplyBinLooted

```
void PIN_Perks_WeaponSupplyBinLooted( entity player, var loot, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Ping"></a>
### PIN_Ping

```
void PIN_Ping( entity player, string pingType, entity pingEnt, vector position, int pingWheelIndex = -1 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlanePath"></a>
### PIN_PlanePath

```
void PIN_PlanePath( vector startPos, vector endPos, float duration )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerAbility"></a>
### PIN_PlayerAbility

```
void PIN_PlayerAbility( entity player, string name, int ability, entity tracked, table additionalData )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerAbilityReady"></a>
### PIN_PlayerAbilityReady

```
void PIN_PlayerAbilityReady( entity player, int ability )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerBannerPickup"></a>
### PIN_PlayerBannerPickup

```
void PIN_PlayerBannerPickup( entity player, entity itemEnt )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerClass"></a>
### PIN_PlayerClass

```
void PIN_PlayerClass( entity player, array<string> classesOffered )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerDowned"></a>
### PIN_PlayerDowned

```
void PIN_PlayerDowned( entity victim, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerEnterPOI"></a>
### PIN_PlayerEnterPOI

```
void PIN_PlayerEnterPOI( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerEquip"></a>
### PIN_PlayerEquip

```
void PIN_PlayerEquip( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerJumpedFromPlane"></a>
### PIN_PlayerJumpedFromPlane

```
void PIN_PlayerJumpedFromPlane( entity player, int len )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerKilled"></a>
### PIN_PlayerKilled

```
void PIN_PlayerKilled( entity victim, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerLandedOnGround"></a>
### PIN_PlayerLandedOnGround

```
void PIN_PlayerLandedOnGround( entity player, string landType = "" )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerLeft"></a>
### PIN_PlayerLeft

```
void PIN_PlayerLeft( entity player, string reason )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerOutResource"></a>
### PIN_PlayerOutResource

```
void PIN_PlayerOutResource( entity player, string ref )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerRepeatedTapstrafe"></a>
### PIN_PlayerRepeatedTapstrafe

```
void PIN_PlayerRepeatedTapstrafe( entity player, bool wasSuccess )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PlayerRevived"></a>
### PIN_PlayerRevived

```
void PIN_PlayerRevived( entity injured, entity healer )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerSetAbandonStatus"></a>
### PIN_PlayerSetAbandonStatus

```
void PIN_PlayerSetAbandonStatus( entity player, int status )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerSpawned"></a>
### PIN_PlayerSpawned

```
void PIN_PlayerSpawned( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_PlayerTagChange"></a>
### PIN_PlayerTagChange

```
void PIN_PlayerTagChange( string playerTag )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_PlayerUse"></a>
### PIN_PlayerUse

```
void PIN_PlayerUse( entity player, string ref, ... )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Purchase_OffersWidget_OnPurchase"></a>
### PIN_Purchase_OffersWidget_OnPurchase

```
void PIN_Purchase_OffersWidget_OnPurchase( string pageName, string offerAlias )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_QuestTextView"></a>
### PIN_QuestTextView

```
void PIN_QuestTextView( string currentID, string previousID, float viewDuration )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_RecommendedShopSectionOrdering"></a>
### PIN_RecommendedShopSectionOrdering

```
void PIN_RecommendedShopSectionOrdering( array<int> activeSectionIds, array<int> recommendedOrdering, array< string > activeSectionLocIds )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Record_CustomizeRangeSettings"></a>
### PIN_Record_CustomizeRangeSettings

```
void PIN_Record_CustomizeRangeSettings( entity player, int contextID, string attackerName = "", string weaponRef = "", vector location = < 0, 0, 0 > )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="PIN_Record_CustomizeRangeSettings_ForMenuClose"></a>
### PIN_Record_CustomizeRangeSettings_ForMenuClose

```
void PIN_Record_CustomizeRangeSettings_ForMenuClose( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="PIN_ReportPlayer"></a>
### PIN_ReportPlayer

```
void PIN_ReportPlayer( string codePath, string targetUid, string targetHardware )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_RingTick"></a>
### PIN_RingTick

```
void PIN_RingTick( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_RoundEnd"></a>
### PIN_RoundEnd

```
void PIN_RoundEnd( int roundnum )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_SetGameStartTime"></a>
### PIN_SetGameStartTime

```
void PIN_SetGameStartTime(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Settings"></a>
### PIN_Settings

```
void PIN_Settings( table settingsTable )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Settings_SetMainProfile"></a>
### PIN_Settings_SetMainProfile

```
void PIN_Settings_SetMainProfile( string lastHardware, string currentHardware, string lastPersonaId, string currentPersonaId )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Shutdown"></a>
### PIN_Shutdown

```
void PIN_Shutdown(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_SquadScatteringDetected"></a>
### PIN_SquadScatteringDetected

```
void PIN_SquadScatteringDetected( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Store_EventButton"></a>
### PIN_Store_EventButton

```
void PIN_Store_EventButton( string fromId )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Store_Message"></a>
### PIN_Store_Message

```
void PIN_Store_Message( string msgType, int status )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_StoryTrackerPageView"></a>
### PIN_StoryTrackerPageView

```
void PIN_StoryTrackerPageView( string currentID, string previousID, float viewDuration )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Survey"></a>
### PIN_Survey

```
void PIN_Survey( int surveyType, string questionText, string aOptionText, string bOptionText, string answerText, string matchId, float sampleRate, bool ignored )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_ThirdPartyDiag"></a>
### PIN_ThirdPartyDiag

```
void PIN_ThirdPartyDiag( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Training"></a>
### PIN_Training

```
void PIN_Training( entity player, string status, string trainingStatus )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_UIInteraction_LegendLocker_OnExit"></a>
### PIN_UIInteraction_LegendLocker_OnExit

```
void PIN_UIInteraction_LegendLocker_OnExit( string pageName, string lastSortType )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_LegendLocker_OnSort"></a>
### PIN_UIInteraction_LegendLocker_OnSort

```
void PIN_UIInteraction_LegendLocker_OnSort( string pageName, string sortType )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_OffersWidget_OnClick"></a>
### PIN_UIInteraction_OffersWidget_OnClick

```
void PIN_UIInteraction_OffersWidget_OnClick( string pageName, string itemName, string offerAlias )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_OnBattlepassItemSelected"></a>
### PIN_UIInteraction_OnBattlepassItemSelected

```
void PIN_UIInteraction_OnBattlepassItemSelected( string fromName, string toName, string offerName, int openDuration )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_OnBattlepassPageChange"></a>
### PIN_UIInteraction_OnBattlepassPageChange

```
void PIN_UIInteraction_OnBattlepassPageChange( bool isClick, string fromName, string toName, int openDuration )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_OnBattlepassV2ItemSelected"></a>
### PIN_UIInteraction_OnBattlepassV2ItemSelected

```
void PIN_UIInteraction_OnBattlepassV2ItemSelected( string pgid, string modelNameString, int openDuration, string offerName, int prizeTrack = -1, int prizeLevel = -1, int prizeIndex = -1 )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_OnBattlepassV2PaginationScroll"></a>
### PIN_UIInteraction_OnBattlepassV2PaginationScroll

```
void PIN_UIInteraction_OnBattlepassV2PaginationScroll( string pgid, string passModelName, int newPage, int openDuration )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_OnBattlepassV2TrackSelected"></a>
### PIN_UIInteraction_OnBattlepassV2TrackSelected

```
void PIN_UIInteraction_OnBattlepassV2TrackSelected( string pgid, string trackName, string passModelName, int secondsOnPage, int trackIndex, string trackLevel )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_OnChallengeTracked"></a>
### PIN_UIInteraction_OnChallengeTracked

```
void PIN_UIInteraction_OnChallengeTracked( string challengeId, bool isTracking )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`; differs between VMs

<a id="PIN_UIInteraction_OnClick"></a>
### PIN_UIInteraction_OnClick

```
void PIN_UIInteraction_OnClick( string menuName, string objectName )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_OnScroll"></a>
### PIN_UIInteraction_OnScroll

```
void PIN_UIInteraction_OnScroll( string menuName, string objectName )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_PersonalisedStoreInteraction"></a>
### PIN_UIInteraction_PersonalisedStoreInteraction

```
void PIN_UIInteraction_PersonalisedStoreInteraction( string menuName, string objectName, int slotNumber, string offerSelectorName, string offerName )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UIInteraction_Select"></a>
### PIN_UIInteraction_Select

```
void PIN_UIInteraction_Select( string menuName, string objectName, var jsonTable )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UltimateReadyPing"></a>
### PIN_UltimateReadyPing

```
void PIN_UltimateReadyPing( entity player, string pingType, bool isUltinInventory )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_UM_Message"></a>
### PIN_UM_Message

```
void PIN_UM_Message( string titleText, string trackingId, string msgType, int msgStatus, int position )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_WeaponSummary"></a>
### PIN_WeaponSummary

```
void PIN_WeaponSummary( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/pintelemetry.gnut`

<a id="PIN_Wishlist_Reset"></a>
### PIN_Wishlist_Reset

```
void PIN_Wishlist_Reset(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PIN_Wishlist_Save"></a>
### PIN_Wishlist_Save

```
void PIN_Wishlist_Save( Wishlist wishlist, Wishlist previousWishlist, int editsRemaining )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="PingNearestRespawnBeacon"></a>
### PingNearestRespawnBeacon

```
void PingNearestRespawnBeacon( entity player, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="PingSecondPageIsEnabled"></a>
### PingSecondPageIsEnabled

```
bool PingSecondPageIsEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="PlayBombardmentExposionSoundIfNeeded"></a>
### PlayBombardmentExposionSoundIfNeeded

```
bool PlayBombardmentExposionSoundIfNeeded( entity bombardmentOwner )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`

<a id="PlayBombardmentImpactSoundIfNeeded"></a>
### PlayBombardmentImpactSoundIfNeeded

```
bool PlayBombardmentImpactSoundIfNeeded( entity bombardmentOwner )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`

<a id="PlayCustomUIMusic"></a>
### PlayCustomUIMusic

```
void PlayCustomUIMusic( string music )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="Player_Banners_Enabled"></a>
### Player_Banners_Enabled

```
bool Player_Banners_Enabled(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="Player_DidAbandonLastMatch"></a>
### Player_DidAbandonLastMatch

```
bool Player_DidAbandonLastMatch( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="Player_SizeShift_Init"></a>
### Player_SizeShift_Init

```
void Player_SizeShift_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="Player_WouldAbandonMatch"></a>
### Player_WouldAbandonMatch

```
bool Player_WouldAbandonMatch( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PlayerCanAcceptShieldHealing"></a>
### PlayerCanAcceptShieldHealing

```
bool PlayerCanAcceptShieldHealing( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="PlayerCanSpawn"></a>
### PlayerCanSpawn

```
bool PlayerCanSpawn( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="PlayerCharacterThread"></a>
### PlayerCharacterThread

```
void PlayerCharacterThread( entity player, ItemFlavor character )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PlayerCloak_Init"></a>
### PlayerCloak_Init

```
void PlayerCloak_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/player_cloak.nut`

<a id="PlayerDamageFeedback"></a>
### PlayerDamageFeedback

```
void PlayerDamageFeedback( entity ent, var damageInfo, int shieldDamage )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="PlayerDealtTitanDamage"></a>
### PlayerDealtTitanDamage

```
void PlayerDealtTitanDamage( entity attacker, entity victim, float savedDamage, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="PlayerDeliveryShouldBeUrgent"></a>
### PlayerDeliveryShouldBeUrgent

```
bool PlayerDeliveryShouldBeUrgent( entity player, vector subjectPos, int commsFlags = eCommsFlags.NONE )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="PlayerEnterEndRoundState"></a>
### PlayerEnterEndRoundState

```
void PlayerEnterEndRoundState( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="PlayerFullyConnected"></a>
### PlayerFullyConnected

```
bool PlayerFullyConnected( player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="PlayerHasGasProtection"></a>
### PlayerHasGasProtection

```
bool PlayerHasGasProtection( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="PlayerHasUsedHarvester"></a>
### PlayerHasUsedHarvester

```
bool PlayerHasUsedHarvester( entity player, entity harvester )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="PlayerIsInCombat"></a>
### PlayerIsInCombat

```
bool PlayerIsInCombat( entity player )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="PlayerLifeThread"></a>
### PlayerLifeThread

```
void PlayerLifeThread( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PlayerOrNPCKilled"></a>
### PlayerOrNPCKilled

```
void PlayerOrNPCKilled( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="PlayerShouldObserve"></a>
### PlayerShouldObserve

```
bool PlayerShouldObserve( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PlayerSizeShiftEnlarge"></a>
### PlayerSizeShiftEnlarge

```
struct PlayerSizeShiftEnlarge
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

```
bool isTimed = false
float duration = 0.0
bool cancelOnKnock = false
bool weaponsDisabled = false
var safePosCheck = null
```

<a id="PlayerSizeShiftShrink"></a>
### PlayerSizeShiftShrink

```
struct PlayerSizeShiftShrink
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

```
bool isTimed = false
float duration = 0.0
bool cancelOnKnock = false
bool weaponsDisabled = false
var safePosCheck = null
```

<a id="PLAYLIST_TIME_TRIAL_ENABLED"></a>
### PLAYLIST_TIME_TRIAL_ENABLED

```
const string PLAYLIST_TIME_TRIAL_ENABLED = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_tropics_story_events.nut`

<a id="PlaylistVar_CRng_Spawning"></a>
### PlaylistVar_CRng_Spawning

```
bool PlaylistVar_CRng_Spawning(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="PlaylistVar_HasFRSettingsHUD"></a>
### PlaylistVar_HasFRSettingsHUD

```
bool PlaylistVar_HasFRSettingsHUD(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="PlayMusicToPlayer"></a>
### PlayMusicToPlayer

```
void PlayMusicToPlayer( entity player, string musicTrack, float seekTime = 0.0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="PlaySoundForCommsAction"></a>
### PlaySoundForCommsAction

```
void PlaySoundForCommsAction( entity player, entity subjectEnt, CommsAction act, CommsOptions opt, string flavorEventOverride = "", int selector = INVALID_SOUND_SELECTOR )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="PLV_EnemyLandinCircle_DrawTime"></a>
### PLV_EnemyLandinCircle_DrawTime

```
float PLV_EnemyLandinCircle_DrawTime(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_poiplayerspawning.nut`

<a id="PLV_FiringRange_DummieObits_On"></a>
### PLV_FiringRange_DummieObits_On

```
bool PLV_FiringRange_DummieObits_On(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="POILootTier_Set"></a>
### POILootTier_Set

```
void POILootTier_Set( string poi, int tier = 1 )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_poiloottier_defaults.nut`

<a id="POILootTierDefault_Get"></a>
### POILootTierDefault_Get

```
int POILootTierDefault_Get( string poi )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_poiloottier_defaults.nut`

<a id="POILootTierDefaults_Init"></a>
### POILootTierDefaults_Init

```
void POILootTierDefaults_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_poiloottier_defaults.nut`

<a id="POIPlayerSpawning_Exists"></a>
### POIPlayerSpawning_Exists

```
bool POIPlayerSpawning_Exists(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_poiplayerspawning.nut`
- --- POI Spawning

<a id="POIPlayerSpawning_Init"></a>
### POIPlayerSpawning_Init

```
void POIPlayerSpawning_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_poiplayerspawning.nut`

<a id="POIPlayerSpawning_SpawnPlayers"></a>
### POIPlayerSpawning_SpawnPlayers

```
void POIPlayerSpawning_SpawnPlayers( bool debug = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_poiplayerspawning.nut`

<a id="POISON_SMOKESCREEN_SCRIPTNAME"></a>
### POISON_SMOKESCREEN_SCRIPTNAME

```
const string POISON_SMOKESCREEN_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="POST_GAME_BADGES_PVAR_FORMAT_STRING"></a>
### POST_GAME_BADGES_PVAR_FORMAT_STRING

```
const string POST_GAME_BADGES_PVAR_FORMAT_STRING = " "
```
- kind script; VM CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="PostDeathThread"></a>
### PostDeathThread

```
void PostDeathThread( entity player, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PostMatchSurveySettings"></a>
### PostMatchSurveySettings

```
struct PostMatchSurveySettings
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_base_gametype.gnut`

```
string matchId = ""
float sampleRateLowerBound = 1.0
```

<a id="PostScoreEventUpdateStats"></a>
### PostScoreEventUpdateStats

```
void PostScoreEventUpdateStats( entity attacker, entity victim )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_score.nut`

<a id="PrePopulateGladiatorCardCache"></a>
### PrePopulateGladiatorCardCache

```
void PrePopulateGladiatorCardCache(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="PrePopulateGladiatorCardCache_Abort"></a>
### PrePopulateGladiatorCardCache_Abort

```
void PrePopulateGladiatorCardCache_Abort(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="PrePopulateGladiatorCardCache_ReducePriority"></a>
### PrePopulateGladiatorCardCache_ReducePriority

```
void PrePopulateGladiatorCardCache_ReducePriority(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="PreScoreEventUpdateStats"></a>
### PreScoreEventUpdateStats

```
void PreScoreEventUpdateStats( entity attacker, entity victim )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_score.nut`

<a id="PropOverride_Init"></a>
### PropOverride_Init

```
void PropOverride_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_prop_override.nut`

<a id="propString2Int"></a>
### propString2Int

```
const table< string, int > propString2Int = 
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sv_prop_placement_utilities.nut`

<a id="PropTool_RandomizeNodeLocations"></a>
### PropTool_RandomizeNodeLocations

```
void PropTool_RandomizeNodeLocations( array< entity > nodes, array< entity > distributedNodes, array< vector > randomPropCombination, int goal )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sv_prop_placement_utilities.nut`

<a id="ProtectTeamFromElimination"></a>
### ProtectTeamFromElimination

```
void ProtectTeamFromElimination( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="PutPlayerInDropship"></a>
### PutPlayerInDropship

```
void PutPlayerInDropship( entity player, entity ship, int positionIndex, float idleTimeOverride, bool isFirstSpawn, bool isDropshipRedeploy, bool useCameraDown1PAnims = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="PutPlayerInObserverMode"></a>
### PutPlayerInObserverMode

```
void PutPlayerInObserverMode( entity player, int observerMode )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PutPlayerInObserverMode_"></a>
### PutPlayerInObserverMode_

```
void PutPlayerInObserverMode_( entity player, int observerMode, bool doSpecifyOriginAngles, vector specificOrigin, vector specificAngles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PutPlayerInObserverModeWithOriginAngles"></a>
### PutPlayerInObserverModeWithOriginAngles

```
void PutPlayerInObserverModeWithOriginAngles( entity player, int observerMode, vector origin, vector angles )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="PvEAirdrops_GetRestrictedLootPanelForAirdropLoot"></a>
### PvEAirdrops_GetRestrictedLootPanelForAirdropLoot

```
entity PvEAirdrops_GetRestrictedLootPanelForAirdropLoot( entity loot )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_pve.nut`

<a id="PvEAirdrops_Init"></a>
### PvEAirdrops_Init

```
void PvEAirdrops_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_pve.nut`

<a id="Quickchat"></a>
### Quickchat

```
void Quickchat( int index, entity subject )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="QuickChat_RegisterDisabledCommsActions"></a>
### QuickChat_RegisterDisabledCommsActions

```
void QuickChat_RegisterDisabledCommsActions( array<int> disabledComms )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="Rampart_TT_Init"></a>
### Rampart_TT_Init

```
void Rampart_TT_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`
- .................................... .IIIII.NNNN...NNNN.IIIII.TTTTTTTTT.. .IIIII.NNNNN..NNNN.IIIII.TTTTTTTTT.. .IIIII.NNNNN..NNNN.IIIII.TTTTTTTTT.. .IIIII.NNNNNN.NNNN.IIIII....TTTT.... .IIIII.NNNNNN.NNNN.IIIII....TTTT.... .IIIII.NNNNNNNNNNN.IIIII....TTTT.... .IIIII.NNNNNNNNNNN.IIIII....TTTT.... .IIIII.NNNNNNNNNNN.IIIII....TTTT.... .IIIII.NNNNNNNNNNN.IIIII....TTTT.... .IIIII.NNNN.NNNNNN.IIIII....TTTT.... .IIIII.NNNN..NNNNN.IIIII....TTTT.... .IIIII.NNNN..NNNNN.IIIII....TTTT.... .IIIII.NNNN...NNNN.IIIII....TTTT.... ....................................

<a id="Rampart_TT_RegisterNetworking"></a>
### Rampart_TT_RegisterNetworking

```
void Rampart_TT_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="RandomizeLootBins"></a>
### RandomizeLootBins

```
RandomizeResult RandomizeLootBins( array<entity> allLootBins, int goal )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="RandomizeNodeLocations"></a>
### RandomizeNodeLocations

```
array< entity > RandomizeNodeLocations( array< entity > nodes, float exclusionDistance, int goal, bool destroyUnusedEntities, string propType, vector optionalDebugColor = <0,0,0> )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sv_prop_placement_utilities.nut`

<a id="RandomizeResult"></a>
### RandomizeResult

```
struct RandomizeResult
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_lootbin.gnut`

```
array<entity> chosenBins
array<entity> unchosenBins
```

<a id="RangeMaster_AmI"></a>
### RangeMaster_AmI

```
bool RangeMaster_AmI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="RangeMaster_Check"></a>
### RangeMaster_Check

```
bool RangeMaster_Check( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`
- Adds player to readied players array and returns TRUE if player is earliest connector according to the array.

<a id="RangeMaster_CL_Get"></a>
### RangeMaster_CL_Get

```
entity RangeMaster_CL_Get(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="RangeMaster_Get_ByPlayer"></a>
### RangeMaster_Get_ByPlayer

```
entity RangeMaster_Get_ByPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`
- A RANGEMASTER ( RangeLeader ) is either the Team Leader or the team player whose PersistentVars were ready earliest.

<a id="RateSpawnPointList"></a>
### RateSpawnPointList

```
void RateSpawnPointList( entity player, array<entity> spawnpoints )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`
- Control wants to manage spawn points on their own, so this function doesn't use SpawnPoints_GetPilot and SpawnPoints_SortPilot

<a id="RateSpawnpoints_Directional"></a>
### RateSpawnpoints_Directional

```
void RateSpawnpoints_Directional( int checkClass, array<entity> spawnPoints, int teamId, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="RateSpawnpoints_FFA"></a>
### RateSpawnpoints_FFA

```
void RateSpawnpoints_FFA( int checkClass, array<entity> spawnPoints, int teamId, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="RateSpawnpoints_Frontline"></a>
### RateSpawnpoints_Frontline

```
void RateSpawnpoints_Frontline( int checkclass, array<entity> spawnpoints, int team, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="RateSpawnpoints_Generic"></a>
### RateSpawnpoints_Generic

```
void RateSpawnpoints_Generic( int checkclass, array<entity> spawnpoints, int team, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="RateSpawnpoints_SecondClosest"></a>
### RateSpawnpoints_SecondClosest

```
void RateSpawnpoints_SecondClosest( int checkClass, array<entity> spawnPoints, int team, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="RateSpawnpoints_SpawnZones"></a>
### RateSpawnpoints_SpawnZones

```
void RateSpawnpoints_SpawnZones( int checkClass, array<entity> spawnPoints, int team, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="RegisterArtifactComponentsForWeapon"></a>
### RegisterArtifactComponentsForWeapon

```
void RegisterArtifactComponentsForWeapon( ItemFlavor artifactWeapon )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="RegisterCLCryptoCallbacks"></a>
### RegisterCLCryptoCallbacks

```
void RegisterCLCryptoCallbacks(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="RegisterEquippableQuipsForCharacter"></a>
### RegisterEquippableQuipsForCharacter

```
void RegisterEquippableQuipsForCharacter( ItemFlavor characterClass, array<ItemFlavor> quipList, array<ItemFlavor> characterEmotesList )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="RegisterMythicBundlesForCharacter"></a>
### RegisterMythicBundlesForCharacter

```
void RegisterMythicBundlesForCharacter( ItemFlavor characterClass )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="RegisterSkydiveEmotesForCharacter"></a>
### RegisterSkydiveEmotesForCharacter

```
void RegisterSkydiveEmotesForCharacter( ItemFlavor characterClass )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="REGULAR_BIN_RESET_SKIN_NAME"></a>
### REGULAR_BIN_RESET_SKIN_NAME

```
const string REGULAR_BIN_RESET_SKIN_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="RemoteOpenAirdrop"></a>
### RemoteOpenAirdrop

```
void RemoteOpenAirdrop( entity dropPod, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="RemoveAllOtherSpawnpoints"></a>
### RemoveAllOtherSpawnpoints

```
void RemoveAllOtherSpawnpoints( array<entity> allowedSpawnpoints )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="RemoveCallback_CanPlayerUseCustomExitPointForWarpGate"></a>
### RemoveCallback_CanPlayerUseCustomExitPointForWarpGate

```
void RemoveCallback_CanPlayerUseCustomExitPointForWarpGate( bool functionref( entity, entity ) cb )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="RemoveCallback_LootRollerDamaged"></a>
### RemoveCallback_LootRollerDamaged

```
void RemoveCallback_LootRollerDamaged( entity ent, void functionref( entity, var ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="RemoveCallback_LootRollerKilled"></a>
### RemoveCallback_LootRollerKilled

```
void RemoveCallback_LootRollerKilled( entity model, void functionref( entity, var ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="RemoveCallback_OnEnterWarpGate"></a>
### RemoveCallback_OnEnterWarpGate

```
void RemoveCallback_OnEnterWarpGate( void functionref( entity, entity ) cb )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="RemoveCallback_OnExitWarpGate"></a>
### RemoveCallback_OnExitWarpGate

```
void RemoveCallback_OnExitWarpGate( void functionref( entity, entity ) cb )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="RemoveDoubleJump"></a>
### RemoveDoubleJump

```
void RemoveDoubleJump( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="RemoveStagingAreaEntsForRealm"></a>
### RemoveStagingAreaEntsForRealm

```
void RemoveStagingAreaEntsForRealm( int realm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="RequestCharacterEmote"></a>
### RequestCharacterEmote

```
void RequestCharacterEmote( entity player, int flavorGUID )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="RequestPlayerPerformEmote"></a>
### RequestPlayerPerformEmote

```
void RequestPlayerPerformEmote( entity player, ItemFlavor flavor )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="Requeue_AddFullPartyCheckCallback"></a>
### Requeue_AddFullPartyCheckCallback

```
void Requeue_AddFullPartyCheckCallback(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_AllPlayersOptedIn"></a>
### Requeue_AllPlayersOptedIn

```
bool Requeue_AllPlayersOptedIn(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_AmIOptedInParty"></a>
### Requeue_AmIOptedInParty

```
bool Requeue_AmIOptedInParty(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_AmIOptedInSquad"></a>
### Requeue_AmIOptedInSquad

```
bool Requeue_AmIOptedInSquad(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_CanOptInSquad"></a>
### Requeue_CanOptInSquad

```
bool Requeue_CanOptInSquad( bool checkLeader )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_ClearData"></a>
### Requeue_ClearData

```
void Requeue_ClearData(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_ConfirmLeaveMatch"></a>
### Requeue_ConfirmLeaveMatch

```
void Requeue_ConfirmLeaveMatch(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_GetData"></a>
### Requeue_GetData

```
RequeueData Requeue_GetData(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_GetMatchmakingStatus"></a>
### Requeue_GetMatchmakingStatus

```
string Requeue_GetMatchmakingStatus(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_GetPlayerTeam"></a>
### Requeue_GetPlayerTeam

```
array<entity> Requeue_GetPlayerTeam( entity player, int overrideTeam = -1 )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_GetRemainingSeconds"></a>
### Requeue_GetRemainingSeconds

```
int Requeue_GetRemainingSeconds(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_GetSquadRequeueFinalized"></a>
### Requeue_GetSquadRequeueFinalized

```
bool Requeue_GetSquadRequeueFinalized(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_GetUpcomingMapName"></a>
### Requeue_GetUpcomingMapName

```
string Requeue_GetUpcomingMapName(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_GetUpcomingMode"></a>
### Requeue_GetUpcomingMode

```
string Requeue_GetUpcomingMode(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_IsAnyoneOptedInSquad"></a>
### Requeue_IsAnyoneOptedInSquad

```
bool Requeue_IsAnyoneOptedInSquad(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_IsFullPartyConnected"></a>
### Requeue_IsFullPartyConnected

```
bool Requeue_IsFullPartyConnected(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_IsPlayerAboveSoloRequiredTier"></a>
### Requeue_IsPlayerAboveSoloRequiredTier

```
bool Requeue_IsPlayerAboveSoloRequiredTier( entity player )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_IsSquadOptInTimeOut"></a>
### Requeue_IsSquadOptInTimeOut

```
bool Requeue_IsSquadOptInTimeOut(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_IsUnavailable"></a>
### Requeue_IsUnavailable

```
bool Requeue_IsUnavailable(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_KickNotInMatchPlayers"></a>
### Requeue_KickNotInMatchPlayers

```
void Requeue_KickNotInMatchPlayers(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_LeaveMatch"></a>
### Requeue_LeaveMatch

```
void Requeue_LeaveMatch(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_LeavePartyAndStayInMatch"></a>
### Requeue_LeavePartyAndStayInMatch

```
void Requeue_LeavePartyAndStayInMatch(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_RankedPeriodWithinValidTime"></a>
### Requeue_RankedPeriodWithinValidTime

```
bool Requeue_RankedPeriodWithinValidTime(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_SetIsUnavailable"></a>
### Requeue_SetIsUnavailable

```
void Requeue_SetIsUnavailable( bool status )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_SetNoMorePlayersCanRequeueWithSquadState"></a>
### Requeue_SetNoMorePlayersCanRequeueWithSquadState

```
void Requeue_SetNoMorePlayersCanRequeueWithSquadState( bool noMorePlayersCanRequeueWithSquad )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_SetSinglePartySquadState"></a>
### Requeue_SetSinglePartySquadState

```
void Requeue_SetSinglePartySquadState( bool on )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_SetSquadRequeueFinalized"></a>
### Requeue_SetSquadRequeueFinalized

```
void Requeue_SetSquadRequeueFinalized( bool on )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_SetUIData"></a>
### Requeue_SetUIData

```
void Requeue_SetUIData( int optInChoice, int squadSize, int squadState, float optInStartTime )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_SetUIFullPartyStatus"></a>
### Requeue_SetUIFullPartyStatus

```
void Requeue_SetUIFullPartyStatus( bool on )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="Requeue_SquadOptInEnabled"></a>
### Requeue_SquadOptInEnabled

```
bool Requeue_SquadOptInEnabled(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="RequeueData"></a>
### RequeueData

```
struct RequeueData
```
- kind script; VM CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_squad_requeue.nut`

```
int optInChoice = eRequeueOptInChoice.NONE
float optInStartTime = -1.0
array<int> squadState
```

<a id="ResetOutOfBoundsTimeOnPlayerRespawned"></a>
### ResetOutOfBoundsTimeOnPlayerRespawned

```
void ResetOutOfBoundsTimeOnPlayerRespawned( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="RESIN_CRUMBLE_3P_SOUND"></a>
### RESIN_CRUMBLE_3P_SOUND

```
const string RESIN_CRUMBLE_3P_SOUND = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESIN_DOOR_HALF_WIDTH"></a>
### RESIN_DOOR_HALF_WIDTH

```
const float RESIN_DOOR_HALF_WIDTH = 30
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESIN_DOOR_Z_OFFSET"></a>
### RESIN_DOOR_Z_OFFSET

```
const float RESIN_DOOR_Z_OFFSET = -8
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESIN_HARDEN_1P_SOUND"></a>
### RESIN_HARDEN_1P_SOUND

```
const string RESIN_HARDEN_1P_SOUND = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESIN_HARDEN_3P_SOUND"></a>
### RESIN_HARDEN_3P_SOUND

```
const string RESIN_HARDEN_3P_SOUND = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESIN_IMPACT_3P_SOUND"></a>
### RESIN_IMPACT_3P_SOUND

```
const string RESIN_IMPACT_3P_SOUND = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESIN_REINFORCE_DOOR_FX"></a>
### RESIN_REINFORCE_DOOR_FX

```
const asset RESIN_REINFORCE_DOOR_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESIN_REINFORCE_PROP_FX"></a>
### RESIN_REINFORCE_PROP_FX

```
const asset RESIN_REINFORCE_PROP_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESIN_SHARD_SCRIPT_NAME"></a>
### RESIN_SHARD_SCRIPT_NAME

```
const string RESIN_SHARD_SCRIPT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="RESPAWN_BEACON_BEAM_FX"></a>
### RESPAWN_BEACON_BEAM_FX

```
const asset RESPAWN_BEACON_BEAM_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_DISABLED_ICON"></a>
### RESPAWN_BEACON_DISABLED_ICON

```
const asset RESPAWN_BEACON_DISABLED_ICON = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_EMITTER_FX"></a>
### RESPAWN_BEACON_EMITTER_FX

```
const asset RESPAWN_BEACON_EMITTER_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_ICON"></a>
### RESPAWN_BEACON_ICON

```
const asset RESPAWN_BEACON_ICON = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_ICON_NO_FRAME"></a>
### RESPAWN_BEACON_ICON_NO_FRAME

```
const asset RESPAWN_BEACON_ICON_NO_FRAME = $" "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_ICON_SMALL"></a>
### RESPAWN_BEACON_ICON_SMALL

```
const asset RESPAWN_BEACON_ICON_SMALL = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_INUSE_ICON"></a>
### RESPAWN_BEACON_INUSE_ICON

```
const asset RESPAWN_BEACON_INUSE_ICON = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_LOOP_SOUND"></a>
### RESPAWN_BEACON_LOOP_SOUND

```
const string RESPAWN_BEACON_LOOP_SOUND = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_MAX_NUM_POSITIONS_ON_DROPSHIP"></a>
### RESPAWN_BEACON_MAX_NUM_POSITIONS_ON_DROPSHIP

```
const int RESPAWN_BEACON_MAX_NUM_POSITIONS_ON_DROPSHIP = 4
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_RESPAWN_TIME"></a>
### RESPAWN_BEACON_RESPAWN_TIME

```
const float RESPAWN_BEACON_RESPAWN_TIME = 5.0
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_SCAN_FX"></a>
### RESPAWN_BEACON_SCAN_FX

```
const asset RESPAWN_BEACON_SCAN_FX = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_BEACON_SUCCESS_SOUND"></a>
### RESPAWN_BEACON_SUCCESS_SOUND

```
const string RESPAWN_BEACON_SUCCESS_SOUND = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_CHAMBER_SCRIPTNAME"></a>
### RESPAWN_CHAMBER_SCRIPTNAME

```
const string RESPAWN_CHAMBER_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_CHAMBER_TARGETNAME"></a>
### RESPAWN_CHAMBER_TARGETNAME

```
const string RESPAWN_CHAMBER_TARGETNAME = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_DNA_LIFETIME"></a>
### RESPAWN_DNA_LIFETIME

```
const float RESPAWN_DNA_LIFETIME = 90.0
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_DNA_TARGETNAME"></a>
### RESPAWN_DNA_TARGETNAME

```
const string RESPAWN_DNA_TARGETNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_DROPSHIP_MODEL"></a>
### RESPAWN_DROPSHIP_MODEL

```
const asset RESPAWN_DROPSHIP_MODEL = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RESPAWN_DROPSHIP_TARGETNAME"></a>
### RESPAWN_DROPSHIP_TARGETNAME

```
const string RESPAWN_DROPSHIP_TARGETNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacon_ClientToServer_PingBeaconFromMap"></a>
### RespawnBeacon_ClientToServer_PingBeaconFromMap

```
void RespawnBeacon_ClientToServer_PingBeaconFromMap( entity player, entity beacon )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacon_GetBestObserverTarget"></a>
### RespawnBeacon_GetBestObserverTarget

```
entity RespawnBeacon_GetBestObserverTarget( entity observer, bool reverse )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacon_GetClosestValidBeacon"></a>
### RespawnBeacon_GetClosestValidBeacon

```
entity RespawnBeacon_GetClosestValidBeacon( entity player, vector origin )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacon_GetNumRemainingPositionsOnDropship"></a>
### RespawnBeacon_GetNumRemainingPositionsOnDropship

```
int RespawnBeacon_GetNumRemainingPositionsOnDropship( entity dropship )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacon_GetSuccessFunc"></a>
### RespawnBeacon_GetSuccessFunc

```
void functionref( entity, entity, ExtendedUseSettings ) RespawnBeacon_GetSuccessFunc( entity, entity, ExtendedUseSettings )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacon_PLV_NoBanners"></a>
### RespawnBeacon_PLV_NoBanners

```
bool RespawnBeacon_PLV_NoBanners(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`
- Check for whether Banners are disabled.

<a id="RespawnBeacon_StartUse_Pulsate"></a>
### RespawnBeacon_StartUse_Pulsate

```
void RespawnBeacon_StartUse_Pulsate( entity ent, entity player, ExtendedUseSettings settings )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacon_StopUse_Pulsate"></a>
### RespawnBeacon_StopUse_Pulsate

```
void RespawnBeacon_StopUse_Pulsate( entity ent, entity player, ExtendedUseSettings settings )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacons_DNALifetime"></a>
### RespawnBeacons_DNALifetime

```
float RespawnBeacons_DNALifetime(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacons_HasAutoBanners"></a>
### RespawnBeacons_HasAutoBanners

```
bool RespawnBeacons_HasAutoBanners(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacons_OnSquadEliminated"></a>
### RespawnBeacons_OnSquadEliminated

```
void RespawnBeacons_OnSquadEliminated( int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacons_PLV_NoBanners"></a>
### RespawnBeacons_PLV_NoBanners

```
bool RespawnBeacons_PLV_NoBanners(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeacons_RegisterNetworking"></a>
### RespawnBeacons_RegisterNetworking

```
void RespawnBeacons_RegisterNetworking(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeaconStartUse_Common"></a>
### RespawnBeaconStartUse_Common

```
void RespawnBeaconStartUse_Common( entity ent, entity player, ExtendedUseSettings settings )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnBeaconStopUse_Common"></a>
### RespawnBeaconStopUse_Common

```
void RespawnBeaconStopUse_Common( entity ent, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnChamberOnUse"></a>
### RespawnChamberOnUse

```
void RespawnChamberOnUse( entity pickup, entity player, int pickupFlags )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnEquipped_DontResetInventory"></a>
### RespawnEquipped_DontResetInventory

```
bool RespawnEquipped_DontResetInventory(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnEquipped_Restore"></a>
### RespawnEquipped_Restore

```
void RespawnEquipped_Restore( entity player, bool skipWeapons = false, bool skipArmor = false, bool forceArmorFX = true )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`
- RespawnEquipped_Restore- Restores weapons, armor as allowed by playlist vars: - has_br_respawn_withweapons - has_br_respawn_witharmor

<a id="RespawnEquipped_Save"></a>
### RespawnEquipped_Save

```
void RespawnEquipped_Save( entity player, bool wasDeath_Suicide = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="respawnLoadout"></a>
### respawnLoadout

```
struct respawnLoadout
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

```
array< sRestoreWeaponInfo > restoreWeaponInfos
ArmorData armorData
string helmetRef
bool wasDeath_Suicide
```

<a id="RespawnPlayersInDropship"></a>
### RespawnPlayersInDropship

```
void RespawnPlayersInDropship( array<entity> players, entity beacon )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnPlayersInDropshipAtPoint"></a>
### RespawnPlayersInDropshipAtPoint

```
void RespawnPlayersInDropshipAtPoint( array<entity> players, vector origin, vector angles, bool isFirstSpawn, bool isDropshipRedeploy = false, string dropshipAISettings = " ", DropshipAltFlyinData ornull altDataRaw = null )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnTeamPlayers"></a>
### RespawnTeamPlayers

```
void RespawnTeamPlayers( entity ent, int team, entity respawnCaller, void functionref( array<entity> players, entity beacon ) RespawnPlayerFromBeaconFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="RespawnTitanPilot"></a>
### RespawnTitanPilot

```
bool RespawnTitanPilot( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="RespawnUserTeam_Common"></a>
### RespawnUserTeam_Common

```
bool RespawnUserTeam_Common( entity ent, entity playerUser )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ReusableBeacon_AreInfiniteRespawnBeaconUsesEnabled"></a>
### ReusableBeacon_AreInfiniteRespawnBeaconUsesEnabled

```
bool ReusableBeacon_AreInfiniteRespawnBeaconUsesEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ReusableBeacon_IsBeaconUsable"></a>
### ReusableBeacon_IsBeaconUsable

```
bool ReusableBeacon_IsBeaconUsable( entity beacon, int team = -1 )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ReusableBeacon_IsValidReusableMapBeacon"></a>
### ReusableBeacon_IsValidReusableMapBeacon

```
bool ReusableBeacon_IsValidReusableMapBeacon( entity beacon )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ReusableBeacon_ServerCallback_OnBeaconShouldBlink"></a>
### ReusableBeacon_ServerCallback_OnBeaconShouldBlink

```
void ReusableBeacon_ServerCallback_OnBeaconShouldBlink( entity beacon )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ReusableBeacon_ServerCallback_OnBeaconStateChanged"></a>
### ReusableBeacon_ServerCallback_OnBeaconStateChanged

```
void ReusableBeacon_ServerCallback_OnBeaconStateChanged( entity beacon, int newValue )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="REVIVE_PASSIVE_SELF_REVIVE_TIME"></a>
### REVIVE_PASSIVE_SELF_REVIVE_TIME

```
const float REVIVE_PASSIVE_SELF_REVIVE_TIME = 12.0
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="ReviveThread_Reviver"></a>
### ReviveThread_Reviver

```
void ReviveThread_Reviver( entity reviver, entity target, string reviveAnim, bool endReviveInCrouch )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="ReviveThread_Target"></a>
### ReviveThread_Target

```
void ReviveThread_Target( table resultTable, entity reviver, entity target, vector targetStartAngles, string reviveAnim, bool endReviveInCrouch, bool autoRevive = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bleedout.gnut`

<a id="RISABLE_WALL_BRUSH_SCRIPTNAME"></a>
### RISABLE_WALL_BRUSH_SCRIPTNAME

```
const string RISABLE_WALL_BRUSH_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_rising_walls.nut`

<a id="RisingWalls_Init"></a>
### RisingWalls_Init

```
void RisingWalls_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_rising_walls.nut`

<a id="RoundBasedTimeOver"></a>
### RoundBasedTimeOver

```
bool RoundBasedTimeOver(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="RoundScoreLimit_Complete"></a>
### RoundScoreLimit_Complete

```
bool RoundScoreLimit_Complete(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="RoundWinningKillReplay"></a>
### RoundWinningKillReplay

```
void RoundWinningKillReplay(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SaveDateLoggedIn"></a>
### SaveDateLoggedIn

```
void SaveDateLoggedIn( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="SaveDatePlayed"></a>
### SaveDatePlayed

```
void SaveDatePlayed( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="SCB_AttemptWeaponInspect"></a>
### SCB_AttemptWeaponInspect

```
void SCB_AttemptWeaponInspect(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_weapon_inspect.gnut`

<a id="SCB_BloodTT_SetCustomSpeakerIdx"></a>
### SCB_BloodTT_SetCustomSpeakerIdx

```
void SCB_BloodTT_SetCustomSpeakerIdx( int speakerIdx )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_bloodhound_tt.nut`

<a id="SCB_Broadcast_FRBehavior_Change"></a>
### SCB_Broadcast_FRBehavior_Change

```
void SCB_Broadcast_FRBehavior_Change( entity playerThatChanged, int behaviorType, bool value )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_FRDummie_ShieldLevel_Change"></a>
### SCB_Broadcast_FRDummie_ShieldLevel_Change

```
void SCB_Broadcast_FRDummie_ShieldLevel_Change( entity playerThatChanged, int shieldParm )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_FRDummie_Speed_Change"></a>
### SCB_Broadcast_FRDummie_Speed_Change

```
void SCB_Broadcast_FRDummie_Speed_Change( entity playerThatChanged, int speedParm )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_FRSetting_Changed_Bool"></a>
### SCB_Broadcast_FRSetting_Changed_Bool

```
void SCB_Broadcast_FRSetting_Changed_Bool( entity playerThatChanged, int settingType, bool value )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_FRSetting_Changed_Int"></a>
### SCB_Broadcast_FRSetting_Changed_Int

```
void SCB_Broadcast_FRSetting_Changed_Int( entity playerThatChanged, int settingType, int value )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_FRSetting_DynamicDummiesEnabled_Change"></a>
### SCB_Broadcast_FRSetting_DynamicDummiesEnabled_Change

```
void SCB_Broadcast_FRSetting_DynamicDummiesEnabled_Change( entity playerThatChanged )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_FRSetting_FriendlyFire_Change"></a>
### SCB_Broadcast_FRSetting_FriendlyFire_Change

```
void SCB_Broadcast_FRSetting_FriendlyFire_Change( entity playerThatChanged )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_FRSettings_TargetSpeed_Change"></a>
### SCB_Broadcast_FRSettings_TargetSpeed_Change

```
void SCB_Broadcast_FRSettings_TargetSpeed_Change( entity playerThatChanged, int speedParm )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_RangeMaster_Change"></a>
### SCB_Broadcast_RangeMaster_Change

```
void SCB_Broadcast_RangeMaster_Change(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_Broadcast_UpgradeCore_Level_Set"></a>
### SCB_Broadcast_UpgradeCore_Level_Set

```
void SCB_Broadcast_UpgradeCore_Level_Set( entity playerThatChanged, int upgradeCoreParm )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_CloseCharacterSelectMenu"></a>
### SCB_CloseCharacterSelectMenu

```
void SCB_CloseCharacterSelectMenu(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_DisplayEnemiesOnMinimap_CryptoTT"></a>
### SCB_DisplayEnemiesOnMinimap_CryptoTT

```
void SCB_DisplayEnemiesOnMinimap_CryptoTT( float endTime )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="SCB_DLandsTrain_SetCustomSpeakerIdx"></a>
### SCB_DLandsTrain_SetCustomSpeakerIdx

```
void SCB_DLandsTrain_SetCustomSpeakerIdx( int speakerIdx )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="SCB_DynDummie_Spawns_Changed"></a>
### SCB_DynDummie_Spawns_Changed

```
void SCB_DynDummie_Spawns_Changed(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="SCB_DynStats_ResetStats"></a>
### SCB_DynStats_ResetStats

```
void SCB_DynStats_ResetStats(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_DynTimer_ResetTimer"></a>
### SCB_DynTimer_ResetTimer

```
void SCB_DynTimer_ResetTimer(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_FiringRange_EnableCharacterChange"></a>
### SCB_FiringRange_EnableCharacterChange

```
void SCB_FiringRange_EnableCharacterChange( bool enable )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_FiringRange_SetPlayerInFinale"></a>
### SCB_FiringRange_SetPlayerInFinale

```
void SCB_FiringRange_SetPlayerInFinale( bool inFinale )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_PathTT_PlayRingAnnouncerDialogue"></a>
### SCB_PathTT_PlayRingAnnouncerDialogue

```
void SCB_PathTT_PlayRingAnnouncerDialogue( int lineId )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="SCB_PathTT_SetMessageIdxToCustomSpeakerIdx"></a>
### SCB_PathTT_SetMessageIdxToCustomSpeakerIdx

```
void SCB_PathTT_SetMessageIdxToCustomSpeakerIdx( int customQueueIdx )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_pathfinder_tt_common.nut`

<a id="SCB_PlayFullAndMinimapSequence_CryptoTT"></a>
### SCB_PlayFullAndMinimapSequence_CryptoTT

```
void SCB_PlayFullAndMinimapSequence_CryptoTT( bool shouldTintMap, float tintDuration )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="SCB_Restore_UpgradeCore_Rui"></a>
### SCB_Restore_UpgradeCore_Rui

```
void SCB_Restore_UpgradeCore_Rui(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_SetCryptoLoreScreenDialogueIdx"></a>
### SCB_SetCryptoLoreScreenDialogueIdx

```
void SCB_SetCryptoLoreScreenDialogueIdx( int queueIdx )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crypto_underground_screens.nut`

<a id="SCB_SettingChangedNotification_InfiniteHeals"></a>
### SCB_SettingChangedNotification_InfiniteHeals

```
void SCB_SettingChangedNotification_InfiniteHeals(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_SettingChangedNotification_InfiniteMags"></a>
### SCB_SettingChangedNotification_InfiniteMags

```
void SCB_SettingChangedNotification_InfiniteMags(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_SettingChangedNotification_LegendUpgradesEnabled"></a>
### SCB_SettingChangedNotification_LegendUpgradesEnabled

```
void SCB_SettingChangedNotification_LegendUpgradesEnabled(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_SettingChangedNotification_SelfRevives"></a>
### SCB_SettingChangedNotification_SelfRevives

```
void SCB_SettingChangedNotification_SelfRevives(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_SettingChangedNotification_Show3rdPerson"></a>
### SCB_SettingChangedNotification_Show3rdPerson

```
void SCB_SettingChangedNotification_Show3rdPerson(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_SettingChangedNotification_ShowHitMarks"></a>
### SCB_SettingChangedNotification_ShowHitMarks

```
void SCB_SettingChangedNotification_ShowHitMarks(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_ShowDynStats_ByPVar"></a>
### SCB_ShowDynStats_ByPVar

```
void SCB_ShowDynStats_ByPVar(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_ShowDynTimer_ByPVar"></a>
### SCB_ShowDynTimer_ByPVar

```
void SCB_ShowDynTimer_ByPVar(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="SCB_ShowSatelliteChargeRUI"></a>
### SCB_ShowSatelliteChargeRUI

```
void SCB_ShowSatelliteChargeRUI( float useSuccessTime )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/levels/sh_crypto_tt_common.nut`

<a id="SCB_WeaponInspectHint"></a>
### SCB_WeaponInspectHint

```
void SCB_WeaponInspectHint(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_weapon_inspect.gnut`

<a id="Score_Init"></a>
### Score_Init

```
void Score_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_score.nut`

<a id="ScoreEvent_PlayerKilled"></a>
### ScoreEvent_PlayerKilled

```
void ScoreEvent_PlayerKilled( entity player, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_score.nut`

<a id="ScriptCallback_ShouldEntTakeDamage"></a>
### ScriptCallback_ShouldEntTakeDamage

```
bool ScriptCallback_ShouldEntTakeDamage( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="SelectPlayerForFTUEOrientationTestCohort"></a>
### SelectPlayerForFTUEOrientationTestCohort

```
void SelectPlayerForFTUEOrientationTestCohort( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="SelectPlayerForFTUETrainingTestCohort"></a>
### SelectPlayerForFTUETrainingTestCohort

```
void SelectPlayerForFTUETrainingTestCohort( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="SendMenuGladCardPreviewCommand"></a>
### SendMenuGladCardPreviewCommand

```
void SendMenuGladCardPreviewCommand( int previewType, int index, ItemFlavor ornull flavOrNull, int dataInteger = -1 )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SendMenuGladCardPreviewString"></a>
### SendMenuGladCardPreviewString

```
void SendMenuGladCardPreviewString( int previewType, int index, string previewName )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="ServerCallback_ActionCountUpdated"></a>
### ServerCallback_ActionCountUpdated

```
void ServerCallback_ActionCountUpdated( int actionIndex, int actionCount )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/_sh_tutorial.gnut`

<a id="ServerCallback_ActivationEmoteComplete"></a>
### ServerCallback_ActivationEmoteComplete

```
void ServerCallback_ActivationEmoteComplete( entity weapon, int meleeSkinGUID )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ServerCallback_BroadcastPlayerKicked"></a>
### ServerCallback_BroadcastPlayerKicked

```
void ServerCallback_BroadcastPlayerKicked( int entIdx, bool isAnonymous )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ServerCallback_CL_ArmorDeposited"></a>
### ServerCallback_CL_ArmorDeposited

```
void ServerCallback_CL_ArmorDeposited(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerCallback_CL_HarvesterUsed"></a>
### ServerCallback_CL_HarvesterUsed

```
void ServerCallback_CL_HarvesterUsed( entity harvester, entity minimapObj )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerCallback_CL_MaterialsChanged"></a>
### ServerCallback_CL_MaterialsChanged

```
void ServerCallback_CL_MaterialsChanged( int amount, int difference, int campIndex, entity giver, bool selfOnly )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerCallback_Crafting_Notify_Player_On_Obit"></a>
### ServerCallback_Crafting_Notify_Player_On_Obit

```
void ServerCallback_Crafting_Notify_Player_On_Obit( entity notifyingPlayer, int notifyType, int cost, int itemIndex, int evoTier )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerCallback_CustomModal"></a>
### ServerCallback_CustomModal

```
void ServerCallback_CustomModal( int modalId )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="ServerCallback_DisplayJumpPadHint"></a>
### ServerCallback_DisplayJumpPadHint

```
void ServerCallback_DisplayJumpPadHint(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="ServerCallback_DisplayWaitingForRespawn"></a>
### ServerCallback_DisplayWaitingForRespawn

```
void ServerCallback_DisplayWaitingForRespawn( entity ent )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ServerCallback_EndEnlarge"></a>
### ServerCallback_EndEnlarge

```
void ServerCallback_EndEnlarge( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="ServerCallback_FlashScreenForPlayer"></a>
### ServerCallback_FlashScreenForPlayer

```
void ServerCallback_FlashScreenForPlayer(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="ServerCallback_FRSettings_Restore_RUI"></a>
### ServerCallback_FRSettings_Restore_RUI

```
void ServerCallback_FRSettings_Restore_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="ServerCallback_FRSettings_Update_RUI"></a>
### ServerCallback_FRSettings_Update_RUI

```
void ServerCallback_FRSettings_Update_RUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="ServerCallback_HideJumpPadHint"></a>
### ServerCallback_HideJumpPadHint

```
void ServerCallback_HideJumpPadHint(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="ServerCallback_MonitorCommsMenuUsage"></a>
### ServerCallback_MonitorCommsMenuUsage

```
void ServerCallback_MonitorCommsMenuUsage( int type )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="ServerCallback_MythicBin_Client_MythicBinSpawned"></a>
### ServerCallback_MythicBin_Client_MythicBinSpawned

```
void ServerCallback_MythicBin_Client_MythicBinSpawned( entity binFromServer )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="ServerCallback_OnBunkerLoreScreenAttemptHack"></a>
### ServerCallback_OnBunkerLoreScreenAttemptHack

```
void ServerCallback_OnBunkerLoreScreenAttemptHack( entity screenModel, entity drone )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crypto_underground_screens.nut`

<a id="ServerCallback_PlayerPerformPodiumScreenEmote"></a>
### ServerCallback_PlayerPerformPodiumScreenEmote

```
void ServerCallback_PlayerPerformPodiumScreenEmote( int performingPlayerEHI, int emoteGUID )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ServerCallback_PlayerPerformPodiumScreenFlourish"></a>
### ServerCallback_PlayerPerformPodiumScreenFlourish

```
void ServerCallback_PlayerPerformPodiumScreenFlourish( int performingPlayerEHI )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ServerCallback_PlayMatchEndMusic"></a>
### ServerCallback_PlayMatchEndMusic

```
void ServerCallback_PlayMatchEndMusic(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="ServerCallback_PlayMatchEndMusic_Lost"></a>
### ServerCallback_PlayMatchEndMusic_Lost

```
void ServerCallback_PlayMatchEndMusic_Lost(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="ServerCallback_PlayPhaseGateSoundSuite"></a>
### ServerCallback_PlayPhaseGateSoundSuite

```
void ServerCallback_PlayPhaseGateSoundSuite(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="ServerCallback_PromptAllWorkbenches"></a>
### ServerCallback_PromptAllWorkbenches

```
void ServerCallback_PromptAllWorkbenches( entity playerBeingAddressed )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerCallback_PromptNextHarvester"></a>
### ServerCallback_PromptNextHarvester

```
void ServerCallback_PromptNextHarvester( entity playerBeingAddressed, entity harvester )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerCallback_PromptPingLootMarvin"></a>
### ServerCallback_PromptPingLootMarvin

```
void ServerCallback_PromptPingLootMarvin( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="ServerCallback_PromptWorkbench"></a>
### ServerCallback_PromptWorkbench

```
void ServerCallback_PromptWorkbench( entity playerBeingAddressed, entity workbench )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerCallback_RequeueOptIn"></a>
### ServerCallback_RequeueOptIn

```
void ServerCallback_RequeueOptIn( entity optInPlayer, entity partyLeader, int optInChoice, float optInStartTime )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="ServerCallback_RequeuePlayerLeft"></a>
### ServerCallback_RequeuePlayerLeft

```
void ServerCallback_RequeuePlayerLeft( EHI optOutPlayerEHI, int optInChoice )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="ServerCallback_RespawnBeaconStart"></a>
### ServerCallback_RespawnBeaconStart

```
void ServerCallback_RespawnBeaconStart( float startTime, float endTime )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ServerCallback_RespawnBeaconStop"></a>
### ServerCallback_RespawnBeaconStop

```
void ServerCallback_RespawnBeaconStop(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ServerCallback_RespawnDNAHint"></a>
### ServerCallback_RespawnDNAHint

```
void ServerCallback_RespawnDNAHint(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ServerCallback_RespawnPodStarted"></a>
### ServerCallback_RespawnPodStarted

```
void ServerCallback_RespawnPodStarted( float endTime )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ServerCallback_SetCommsDialogueEnabled"></a>
### ServerCallback_SetCommsDialogueEnabled

```
void ServerCallback_SetCommsDialogueEnabled( int enabled )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="ServerCallback_SetCraftingIndexForSpectator"></a>
### ServerCallback_SetCraftingIndexForSpectator

```
void ServerCallback_SetCraftingIndexForSpectator( int index )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerCallback_SetDesertlandsTrainAtStation"></a>
### ServerCallback_SetDesertlandsTrainAtStation

```
void ServerCallback_SetDesertlandsTrainAtStation( bool isAtStation )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="ServerCallback_SquadRequeueOptOut"></a>
### ServerCallback_SquadRequeueOptOut

```
void ServerCallback_SquadRequeueOptOut( EHI optOutPlayerEHI )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="ServerCallback_SquadRequeuePartyMerge"></a>
### ServerCallback_SquadRequeuePartyMerge

```
void ServerCallback_SquadRequeuePartyMerge( EHI leaderPlayerEHI, bool success, bool isSingleParty )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="ServerCallback_StartWarpGateExitSequence"></a>
### ServerCallback_StartWarpGateExitSequence

```
void ServerCallback_StartWarpGateExitSequence( float duration )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="ServerCallback_StopLootRollerFX"></a>
### ServerCallback_StopLootRollerFX

```
void ServerCallback_StopLootRollerFX( int rollerHandle )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="ServerCallback_UpdateBinPulse"></a>
### ServerCallback_UpdateBinPulse

```
void ServerCallback_UpdateBinPulse( entity binFromServer )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="ServerCallback_UpdateSizeShiftRui"></a>
### ServerCallback_UpdateSizeShiftRui

```
void ServerCallback_UpdateSizeShiftRui( bool isSmall, bool isBig, bool reset, float bigTimeRemaining )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="ServerCallback_UpdateWorkbenchVars"></a>
### ServerCallback_UpdateWorkbenchVars

```
void ServerCallback_UpdateWorkbenchVars(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServerToClient_AirdropMythicS24_Announcement"></a>
### ServerToClient_AirdropMythicS24_Announcement

```
void ServerToClient_AirdropMythicS24_Announcement(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_mythic_s24.gnut`

<a id="ServerToClient_AirdropUnhinged_Announcement"></a>
### ServerToClient_AirdropUnhinged_Announcement

```
void ServerToClient_AirdropUnhinged_Announcement(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_unhinged.gnut`

<a id="ServerToClient_BroadcastCommsActionToTeam"></a>
### ServerToClient_BroadcastCommsActionToTeam

```
void ServerToClient_BroadcastCommsActionToTeam( entity player, int commsAction, int commsFlags, int subjectCount, int secondaryCommsAction, entity subjectEnt, vector subjectPos, int itemIndex, int selector )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ServerToClient_BroadcastSubjectlessCommsActionToTeam"></a>
### ServerToClient_BroadcastSubjectlessCommsActionToTeam

```
void ServerToClient_BroadcastSubjectlessCommsActionToTeam( entity player, int commsAction, int commsFlags, int subjectCount, int secondaryCommsAction, vector subjectPos, int itemIndex, int selector )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ServerToClient_CashStationStartUse"></a>
### ServerToClient_CashStationStartUse

```
void ServerToClient_CashStationStartUse( entity ent, int capturingTeam )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="ServerToClient_CashStationStopUse"></a>
### ServerToClient_CashStationStopUse

```
void ServerToClient_CashStationStopUse( entity ent )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="ServerToClient_CustomDropship_CameraZoom"></a>
### ServerToClient_CustomDropship_CameraZoom

```
void ServerToClient_CustomDropship_CameraZoom( entity player, float duration, float fovStart, float fovEnd )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_poiplayerspawning.nut`

<a id="ServerToClient_DisplayJumpPadHint"></a>
### ServerToClient_DisplayJumpPadHint

```
void ServerToClient_DisplayJumpPadHint( bool isTripleJump )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="ServerToClient_DoPresentation"></a>
### ServerToClient_DoPresentation

```
void ServerToClient_DoPresentation(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/cl_staging_area_ee.gnut`

<a id="ServerToClient_HideJumpPadHint"></a>
### ServerToClient_HideJumpPadHint

```
void ServerToClient_HideJumpPadHint(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="ServertoClient_LootBinAnnouncement"></a>
### ServertoClient_LootBinAnnouncement

```
void ServertoClient_LootBinAnnouncement(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="ServertoClient_LootBinReset_Warning_Announcement"></a>
### ServertoClient_LootBinReset_Warning_Announcement

```
void ServertoClient_LootBinReset_Warning_Announcement( float duration )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="ServertoClient_LootBinReset_Warning_HUD_Indicator_Set"></a>
### ServertoClient_LootBinReset_Warning_HUD_Indicator_Set

```
void ServertoClient_LootBinReset_Warning_HUD_Indicator_Set( bool reveal )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="ServerToClient_MedBayEyeTriggerEnter"></a>
### ServerToClient_MedBayEyeTriggerEnter

```
void ServerToClient_MedBayEyeTriggerEnter(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="ServerToClient_MedBayEyeTriggerLeave"></a>
### ServerToClient_MedBayEyeTriggerLeave

```
void ServerToClient_MedBayEyeTriggerLeave(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="ServerToClient_MedBayHealVisualsDisabled"></a>
### ServerToClient_MedBayHealVisualsDisabled

```
void ServerToClient_MedBayHealVisualsDisabled( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="ServerToClient_MedBayHealVisualsEnabled"></a>
### ServerToClient_MedBayHealVisualsEnabled

```
void ServerToClient_MedBayHealVisualsEnabled( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="ServerToClient_MedBayRuiTriggerEnter"></a>
### ServerToClient_MedBayRuiTriggerEnter

```
void ServerToClient_MedBayRuiTriggerEnter(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="ServerToClient_MedBayRuiTriggerLeave"></a>
### ServerToClient_MedBayRuiTriggerLeave

```
void ServerToClient_MedBayRuiTriggerLeave(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="ServerToClient_MessageToPlayer_MythicBin_LocationsRevealed"></a>
### ServerToClient_MessageToPlayer_MythicBin_LocationsRevealed

```
void ServerToClient_MessageToPlayer_MythicBin_LocationsRevealed(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="ServerToClient_MythicBinOpened"></a>
### ServerToClient_MythicBinOpened

```
void ServerToClient_MythicBinOpened( entity lootbin )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="ServerToClient_OnFreefallEnded_Modals"></a>
### ServerToClient_OnFreefallEnded_Modals

```
void ServerToClient_OnFreefallEnded_Modals( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="ServerToClient_OnLootBinOpen_ShowModal"></a>
### ServerToClient_OnLootBinOpen_ShowModal

```
void ServerToClient_OnLootBinOpen_ShowModal( entity openingPlayer, entity lootBin )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="ServerToClient_OnUseCashStationSmall"></a>
### ServerToClient_OnUseCashStationSmall

```
void ServerToClient_OnUseCashStationSmall( entity station, int amount )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="ServerToClient_PvEAirdrops_AnnounceAirdropsIncoming"></a>
### ServerToClient_PvEAirdrops_AnnounceAirdropsIncoming

```
void ServerToClient_PvEAirdrops_AnnounceAirdropsIncoming(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_pve.nut`

<a id="ServerToClient_PvEAirdrops_OnEncounterComplete"></a>
### ServerToClient_PvEAirdrops_OnEncounterComplete

```
void ServerToClient_PvEAirdrops_OnEncounterComplete(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_pve.nut`

<a id="ServerToClient_PvEAirdrops_OnPlayerEntersEncounter"></a>
### ServerToClient_PvEAirdrops_OnPlayerEntersEncounter

```
void ServerToClient_PvEAirdrops_OnPlayerEntersEncounter( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_pve.nut`

<a id="ServerToClient_PvEAirdrops_OnPlayerLeavesEncounter"></a>
### ServerToClient_PvEAirdrops_OnPlayerLeavesEncounter

```
void ServerToClient_PvEAirdrops_OnPlayerLeavesEncounter( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_pve.nut`

<a id="ServerToClient_RespawnChamberOnUse"></a>
### ServerToClient_RespawnChamberOnUse

```
void ServerToClient_RespawnChamberOnUse( entity pickup, entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ServerToClient_Set_GoldBinEnts"></a>
### ServerToClient_Set_GoldBinEnts

```
void ServerToClient_Set_GoldBinEnts( entity lootBin )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="ServerToClient_SetRisingWallAmbientGenericState"></a>
### ServerToClient_SetRisingWallAmbientGenericState

```
void ServerToClient_SetRisingWallAmbientGenericState( entity helper, bool shouldEnable )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_rising_walls.nut`

<a id="ServerToClient_SpaceElevatorTacProgressRuiStart"></a>
### ServerToClient_SpaceElevatorTacProgressRuiStart

```
void ServerToClient_SpaceElevatorTacProgressRuiStart( entity base )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="ServerToClient_ThunderdomeSkullInteractionPlayGroundSmokeSound"></a>
### ServerToClient_ThunderdomeSkullInteractionPlayGroundSmokeSound

```
void ServerToClient_ThunderdomeSkullInteractionPlayGroundSmokeSound(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_thunderdome_skull.nut`

<a id="ServertoClientCallback_PlayerUsedVendingMachine"></a>
### ServertoClientCallback_PlayerUsedVendingMachine

```
void ServertoClientCallback_PlayerUsedVendingMachine( entity player, entity panel )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="ServertoClientCallback_RampartTT_BroadcastSystemPlay"></a>
### ServertoClientCallback_RampartTT_BroadcastSystemPlay

```
void ServertoClientCallback_RampartTT_BroadcastSystemPlay( int idxToPlay, bool overlapAudio )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="ServertoClientCallback_RampartTT_SetCustomSpeakerIdx"></a>
### ServertoClientCallback_RampartTT_SetCustomSpeakerIdx

```
void ServertoClientCallback_RampartTT_SetCustomSpeakerIdx( int customQueueIdx )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="ServertoClientCallback_SetDispenserData"></a>
### ServertoClientCallback_SetDispenserData

```
void ServertoClientCallback_SetDispenserData( entity player, entity bench, entity cluster, entity minimapObj, bool isBanner, bool hasUsed )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="ServertoClientCallback_VendingMachineInUse"></a>
### ServertoClientCallback_VendingMachineInUse

```
void ServertoClientCallback_VendingMachineInUse( entity panel )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="ServertoClientCallback_VendingMachineTimerDone"></a>
### ServertoClientCallback_VendingMachineTimerDone

```
void ServertoClientCallback_VendingMachineTimerDone( entity vend )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="SetAbandonCheckFunc"></a>
### SetAbandonCheckFunc

```
void SetAbandonCheckFunc( bool functionref( entity ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetActiveMusicContext"></a>
### SetActiveMusicContext

```
void SetActiveMusicContext( int musicContext )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="SetActiveMusicPack"></a>
### SetActiveMusicPack

```
void SetActiveMusicPack( ItemFlavor ornull musicPack )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="SetActiveMusicTrack"></a>
### SetActiveMusicTrack

```
void SetActiveMusicTrack( string musicTrack )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="SetAnnounceRoundWinnerRules"></a>
### SetAnnounceRoundWinnerRules

```
void SetAnnounceRoundWinnerRules( void functionref( int ) rules )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetButtonNoBusyDelayed"></a>
### SetButtonNoBusyDelayed

```
void SetButtonNoBusyDelayed( entity button, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="SetCachedOfferAlias"></a>
### SetCachedOfferAlias

```
void SetCachedOfferAlias( string val )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="SetCallback_ObserverThreadOverride"></a>
### SetCallback_ObserverThreadOverride

```
void SetCallback_ObserverThreadOverride( void functionref( entity player ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SetChargePylonToExclusiveRealm"></a>
### SetChargePylonToExclusiveRealm

```
void SetChargePylonToExclusiveRealm( ChargePylonData pylonData, int newRealm )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_charge_pylons.gnut`

<a id="SetClearBurnRewardsOnPlayingEnter"></a>
### SetClearBurnRewardsOnPlayingEnter

```
void SetClearBurnRewardsOnPlayingEnter( bool state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetClearTitanTimersOnPlayingEnter"></a>
### SetClearTitanTimersOnPlayingEnter

```
void SetClearTitanTimersOnPlayingEnter( bool state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetCommsDialogueEnabled"></a>
### SetCommsDialogueEnabled

```
void SetCommsDialogueEnabled( bool value )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="SetCurrentHubForPIN"></a>
### SetCurrentHubForPIN

```
void SetCurrentHubForPIN( string val )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="SetCurrentTabForPIN"></a>
### SetCurrentTabForPIN

```
void SetCurrentTabForPIN( string val )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="SetCustomIntroCameraSettingsFunction"></a>
### SetCustomIntroCameraSettingsFunction

```
void SetCustomIntroCameraSettingsFunction( CustomIntroCameraSettingsFunc func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SetCustomIntroLength"></a>
### SetCustomIntroLength

```
void SetCustomIntroLength( float len )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetCustomResolutionDuration"></a>
### SetCustomResolutionDuration

```
void SetCustomResolutionDuration( float time )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetCustomWinnerDeterminedLength"></a>
### SetCustomWinnerDeterminedLength

```
void SetCustomWinnerDeterminedLength( float len )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetDefaultObserverBehavior"></a>
### SetDefaultObserverBehavior

```
void SetDefaultObserverBehavior( entity functionref( entity, bool ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="SetDefaultRoundWinningKillReplayEntities"></a>
### SetDefaultRoundWinningKillReplayEntities

```
void SetDefaultRoundWinningKillReplayEntities( entity victim, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetDesiredCustomMusic"></a>
### SetDesiredCustomMusic

```
void SetDesiredCustomMusic( string ornull music )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="SetDropTableSpawnFuncs"></a>
### SetDropTableSpawnFuncs

```
void SetDropTableSpawnFuncs( CallinData drop, entity functionref( int, vector, vector ) spawnFunc, int count )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_goblin_dropship.nut`

<a id="SetEndRoundPlayerState"></a>
### SetEndRoundPlayerState

```
void SetEndRoundPlayerState( int endRoundType )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetExtendedPostDeathLogic"></a>
### SetExtendedPostDeathLogic

```
void SetExtendedPostDeathLogic( ExtendedPostDeathLogic func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SetForceNoFinalRoundDraws"></a>
### SetForceNoFinalRoundDraws

```
void SetForceNoFinalRoundDraws( bool state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetForceNoMoreRounds"></a>
### SetForceNoMoreRounds

```
void SetForceNoMoreRounds( bool state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetFrontlineDistanceFalloffEnd"></a>
### SetFrontlineDistanceFalloffEnd

```
void SetFrontlineDistanceFalloffEnd( float maxDistance )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="SetFrontlineDistanceFalloffStart"></a>
### SetFrontlineDistanceFalloffStart

```
void SetFrontlineDistanceFalloffStart( float minDistance )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="SetGameLostAnnouncement"></a>
### SetGameLostAnnouncement

```
void SetGameLostAnnouncement( string announcement )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetGameState"></a>
### SetGameState

```
void SetGameState( int newState )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetGameWonAnnouncement"></a>
### SetGameWonAnnouncement

```
void SetGameWonAnnouncement( string announcement )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetGetDifficultyFunc"></a>
### SetGetDifficultyFunc

```
void SetGetDifficultyFunc( int functionref() difficultyFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate.nut`

<a id="SetHintTextOnHudElem"></a>
### SetHintTextOnHudElem

```
void SetHintTextOnHudElem( var hudElem, string text, string subtext )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="SetIntroCameraSettings"></a>
### SetIntroCameraSettings

```
void SetIntroCameraSettings( IntroCameraSettings viewSettings )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SetLastMenuIDForPIN"></a>
### SetLastMenuIDForPIN

```
void SetLastMenuIDForPIN( string val )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="SetNestedGladiatorCardCanShowUpgrades"></a>
### SetNestedGladiatorCardCanShowUpgrades

```
void SetNestedGladiatorCardCanShowUpgrades( NestedGladiatorCardHandle handle, bool canShowUpgrades )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardDisableBlur"></a>
### SetNestedGladiatorCardDisableBlur

```
void SetNestedGladiatorCardDisableBlur( NestedGladiatorCardHandle handle, bool disableBlur )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardIsKiller"></a>
### SetNestedGladiatorCardIsKiller

```
void SetNestedGladiatorCardIsKiller( NestedGladiatorCardHandle handle, bool isKiller )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideArenasRankedDetails"></a>
### SetNestedGladiatorCardOverrideArenasRankedDetails

```
void SetNestedGladiatorCardOverrideArenasRankedDetails( NestedGladiatorCardHandle handle, int rankScore, int ladderPos )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideBadge"></a>
### SetNestedGladiatorCardOverrideBadge

```
void SetNestedGladiatorCardOverrideBadge( NestedGladiatorCardHandle handle, int badgeIndex, ItemFlavor ornull badgeOrNull, int dataInteger )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideCharacter"></a>
### SetNestedGladiatorCardOverrideCharacter

```
void SetNestedGladiatorCardOverrideCharacter( NestedGladiatorCardHandle handle, ItemFlavor ornull characterOrNull )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideFrame"></a>
### SetNestedGladiatorCardOverrideFrame

```
void SetNestedGladiatorCardOverrideFrame( NestedGladiatorCardHandle handle, ItemFlavor ornull frameOrNull )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideMeleeSkin"></a>
### SetNestedGladiatorCardOverrideMeleeSkin

```
void SetNestedGladiatorCardOverrideMeleeSkin( NestedGladiatorCardHandle handle, ItemFlavor ornull meleeSkinOrNull )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideName"></a>
### SetNestedGladiatorCardOverrideName

```
void SetNestedGladiatorCardOverrideName( NestedGladiatorCardHandle handle, string ornull nameOrNull )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideRankedDetails"></a>
### SetNestedGladiatorCardOverrideRankedDetails

```
void SetNestedGladiatorCardOverrideRankedDetails( NestedGladiatorCardHandle handle, int rankScore, int ladderPos )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideSkin"></a>
### SetNestedGladiatorCardOverrideSkin

```
void SetNestedGladiatorCardOverrideSkin( NestedGladiatorCardHandle handle, ItemFlavor ornull skinOrNull )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideStance"></a>
### SetNestedGladiatorCardOverrideStance

```
void SetNestedGladiatorCardOverrideStance( NestedGladiatorCardHandle handle, ItemFlavor ornull stanceOrNull )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideTracker"></a>
### SetNestedGladiatorCardOverrideTracker

```
void SetNestedGladiatorCardOverrideTracker( NestedGladiatorCardHandle handle, int trackerIndex, ItemFlavor ornull trackerOrNull, int dataInteger )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardOverrideUserInfoUpdateState"></a>
### SetNestedGladiatorCardOverrideUserInfoUpdateState

```
void SetNestedGladiatorCardOverrideUserInfoUpdateState( NestedGladiatorCardHandle handle )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardRawTracker"></a>
### SetNestedGladiatorCardRawTracker

```
void SetNestedGladiatorCardRawTracker( NestedGladiatorCardHandle handle, int trackerIndex, string label, int value, string valueSuffix = "" )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetNestedGladiatorCardShowUpgrades"></a>
### SetNestedGladiatorCardShowUpgrades

```
void SetNestedGladiatorCardShowUpgrades( NestedGladiatorCardHandle handle, bool showUpgrades )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetOutOfBoundsTimeLimit"></a>
### SetOutOfBoundsTimeLimit

```
void SetOutOfBoundsTimeLimit( float time = OUT_OF_BOUNDS_TIME_LIMIT )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="SetPlayerCanGroundEmote"></a>
### SetPlayerCanGroundEmote

```
void SetPlayerCanGroundEmote( entity player, bool canEmote )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="SetPlayerEliminated"></a>
### SetPlayerEliminated

```
void SetPlayerEliminated( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="SetPlayerEliminationCheck"></a>
### SetPlayerEliminationCheck

```
void SetPlayerEliminationCheck( bool functionref( entity player ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SetPlayerStopEmoting"></a>
### SetPlayerStopEmoting

```
void SetPlayerStopEmoting( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="SetPlayerToDefaultViewPoint"></a>
### SetPlayerToDefaultViewPoint

```
void SetPlayerToDefaultViewPoint( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SetPlayThreeMinuteMusic"></a>
### SetPlayThreeMinuteMusic

```
void SetPlayThreeMinuteMusic( bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetProcess_Epilogue"></a>
### SetProcess_Epilogue

```
void SetProcess_Epilogue( void functionref() func )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_epilogue.nut`

<a id="SetRespawnAvailable"></a>
### SetRespawnAvailable

```
void SetRespawnAvailable( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="SetRoundBased"></a>
### SetRoundBased

```
void SetRoundBased( bool state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate.nut`

<a id="SetRoundBasedUsingTeamScore"></a>
### SetRoundBasedUsingTeamScore

```
void SetRoundBasedUsingTeamScore( bool state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetRoundBasedUsingTeamScore_RoundReset"></a>
### SetRoundBasedUsingTeamScore_RoundReset

```
void SetRoundBasedUsingTeamScore_RoundReset( bool state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetRoundWinningKillEnabled"></a>
### SetRoundWinningKillEnabled

```
void SetRoundWinningKillEnabled( bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`
- Get is defined in utility_shared since we need it on the client too

<a id="SetRoundWinningKillReplayEntities"></a>
### SetRoundWinningKillReplayEntities

```
void SetRoundWinningKillReplayEntities( entity viewEnt, entity victim, int inflictorEHandle )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetSetup_Epilogue"></a>
### SetSetup_Epilogue

```
void SetSetup_Epilogue( void functionref() func )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_epilogue.nut`

<a id="SetSetupNetwork_Epilogue"></a>
### SetSetupNetwork_Epilogue

```
void SetSetupNetwork_Epilogue( void functionref() func )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_epilogue.nut`

<a id="SetShouldSpawnPlayerOnConnect"></a>
### SetShouldSpawnPlayerOnConnect

```
void SetShouldSpawnPlayerOnConnect( ShouldSpawnPlayerOnConnect func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SetSilentDeath"></a>
### SetSilentDeath

```
void SetSilentDeath( entity npc, bool silent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`
- No death screams from npcs

<a id="SetSpawnZonesVisibleOnMinimap"></a>
### SetSpawnZonesVisibleOnMinimap

```
void SetSpawnZonesVisibleOnMinimap( bool visible )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="SetSwitchSidesBased"></a>
### SetSwitchSidesBased

```
void SetSwitchSidesBased( bool state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SetTimelimitCompleteFunc"></a>
### SetTimelimitCompleteFunc

```
void SetTimelimitCompleteFunc( bool functionref() timeLimitCompleteFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="SETTINGS_MEGASTRING_PREFIX"></a>
### SETTINGS_MEGASTRING_PREFIX

```
const string SETTINGS_MEGASTRING_PREFIX = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/firing_range.gnut`
- ----- FR Behavior Defaults

<a id="SetTitanMeterGainScale"></a>
### SetTitanMeterGainScale

```
void SetTitanMeterGainScale( float scalar )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="SetTutorialContext"></a>
### SetTutorialContext

```
void SetTutorialContext( entity player, int context )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_sh_tutorial.gnut`

<a id="SetupAssaultPoint"></a>
### SetupAssaultPoint

```
void SetupAssaultPoint( entity point )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="SetupAssaultPointKeyValues"></a>
### SetupAssaultPointKeyValues

```
void SetupAssaultPointKeyValues(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="SetupMenuGladCard"></a>
### SetupMenuGladCard

```
void SetupMenuGladCard( var panel, string argName, bool isForLocalPlayer, string playerUID = "" )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetupMenuGladCardRTK"></a>
### SetupMenuGladCardRTK

```
void SetupMenuGladCardRTK( rtk_behavior behavior, string argName, bool isForLocalPlayer, string playerUID, int situation, int presentation )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="SetupPilotSpawnOnSpawnPoint"></a>
### SetupPilotSpawnOnSpawnPoint

```
entity SetupPilotSpawnOnSpawnPoint( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SetupSpectreRack"></a>
### SetupSpectreRack

```
void SetupSpectreRack( entity rack )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_spectre_rack.nut`

<a id="SetValidationCheck_Epilogue"></a>
### SetValidationCheck_Epilogue

```
void SetValidationCheck_Epilogue( bool functionref() func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_epilogue.nut`

<a id="SetVictoryKillMode"></a>
### SetVictoryKillMode

```
void SetVictoryKillMode( bool enabled )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_score.nut`

<a id="SetWarpDataCustomExitPoint"></a>
### SetWarpDataCustomExitPoint

```
void SetWarpDataCustomExitPoint( entity trigger, Point customExitPoint )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="SetWeaponSkinsByPlayer"></a>
### SetWeaponSkinsByPlayer

```
void SetWeaponSkinsByPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="SetWinner"></a>
### SetWinner

```
void SetWinner( int winningTeam, int winReason, string winReasonText, string lossReasonText, bool overrideWinLossReasonForLastRound = true )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="Sh_AirdropMythicS24_Init"></a>
### Sh_AirdropMythicS24_Init

```
void Sh_AirdropMythicS24_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_mythic_s24.gnut`

<a id="Sh_AirdropMythicS24_IsRampartAirdrop"></a>
### Sh_AirdropMythicS24_IsRampartAirdrop

```
bool Sh_AirdropMythicS24_IsRampartAirdrop( entity airdrop )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_mythic_s24.gnut`

<a id="Sh_Airdrops_Init"></a>
### Sh_Airdrops_Init

```
void Sh_Airdrops_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Sh_AirdropUnhinged_GetCommsAction"></a>
### Sh_AirdropUnhinged_GetCommsAction

```
int Sh_AirdropUnhinged_GetCommsAction(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_unhinged.gnut`

<a id="Sh_AirdropUnhinged_Init"></a>
### Sh_AirdropUnhinged_Init

```
void Sh_AirdropUnhinged_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_airdrop_unhinged.gnut`

<a id="Sh_JumpPad_Init"></a>
### Sh_JumpPad_Init

```
void Sh_JumpPad_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_jump_pads.gnut`

<a id="Sh_Lootbin_Reset_Init"></a>
### Sh_Lootbin_Reset_Init

```
void Sh_Lootbin_Reset_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="Sh_Lootbin_Reset_MultiRound_Init"></a>
### Sh_Lootbin_Reset_MultiRound_Init

```
bool Sh_Lootbin_Reset_MultiRound_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset_multiround.nut`

<a id="Sh_RespawnBeacon_Init"></a>
### Sh_RespawnBeacon_Init

```
void Sh_RespawnBeacon_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="Sh_SkydiveLaunchers_Init"></a>
### Sh_SkydiveLaunchers_Init

```
void Sh_SkydiveLaunchers_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`

<a id="ShArtifacts_LevelInit"></a>
### ShArtifacts_LevelInit

```
void ShArtifacts_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="ShCashStation_Init"></a>
### ShCashStation_Init

```
void ShCashStation_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="ShCashStation_RegisterNetworking"></a>
### ShCashStation_RegisterNetworking

```
void ShCashStation_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_cash_station.gnut`

<a id="ShCommsMenu_Init"></a>
### ShCommsMenu_Init

```
void ShCommsMenu_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="ShCosmeticSet_Init"></a>
### ShCosmeticSet_Init

```
void ShCosmeticSet_Init(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_cosmetic_set.nut`

<a id="ShellShock_ApplyForDuration"></a>
### ShellShock_ApplyForDuration

```
void ShellShock_ApplyForDuration( entity player, float duration )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_shellshock.gnut`

<a id="ShEmotes_Init"></a>
### ShEmotes_Init

```
void ShEmotes_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`
- Init

<a id="ShEmotes_Lobby_Init"></a>
### ShEmotes_Lobby_Init

```
void ShEmotes_Lobby_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="ShEpilogue_Init"></a>
### ShEpilogue_Init

```
void ShEpilogue_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_epilogue.nut`

<a id="ShEpilogue_RegisterNetworking"></a>
### ShEpilogue_RegisterNetworking

```
void ShEpilogue_RegisterNetworking(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_epilogue.nut`

<a id="ShFiringRangeChallenges_Init"></a>
### ShFiringRangeChallenges_Init

```
void ShFiringRangeChallenges_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_challenges.nut`

<a id="ShFiringRangeStoryEvents_Init"></a>
### ShFiringRangeStoryEvents_Init

```
void ShFiringRangeStoryEvents_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_firing_range_story_events.nut`

<a id="ShFRC_Bow_Init"></a>
### ShFRC_Bow_Init

```
void ShFRC_Bow_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_bow_challenge.nut`

<a id="ShFRC_G7Scout_Init"></a>
### ShFRC_G7Scout_Init

```
void ShFRC_G7Scout_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_g7scout_challenge.nut`

<a id="ShFRC_p2020_Init"></a>
### ShFRC_p2020_Init

```
void ShFRC_p2020_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_p2020_challenge.nut`

<a id="ShGas_Init"></a>
### ShGas_Init

```
void ShGas_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="ShGladiatorCards_Init"></a>
### ShGladiatorCards_Init

```
void ShGladiatorCards_Init(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="ShGladiatorCards_LevelInit"></a>
### ShGladiatorCards_LevelInit

```
void ShGladiatorCards_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="ShGladiatorCards_LevelShutdown"></a>
### ShGladiatorCards_LevelShutdown

```
void ShGladiatorCards_LevelShutdown(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="ShGladiatorCards_OnDevnetBugScreenshot"></a>
### ShGladiatorCards_OnDevnetBugScreenshot

```
void ShGladiatorCards_OnDevnetBugScreenshot(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="ShLootBin_Init"></a>
### ShLootBin_Init

```
void ShLootBin_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="ShLootMarvin_Init"></a>
### ShLootMarvin_Init

```
void ShLootMarvin_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="ShLootRoller_Spawned"></a>
### ShLootRoller_Spawned

```
void ShLootRoller_Spawned( entity ent )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="ShLootRollers_Init"></a>
### ShLootRollers_Init

```
void ShLootRollers_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_loot_rollers.nut`

<a id="ShMusic_LevelInit"></a>
### ShMusic_LevelInit

```
void ShMusic_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="ShMythics_LevelInit"></a>
### ShMythics_LevelInit

```
void ShMythics_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_mythics.nut`

<a id="ShortenDamageCallbackName"></a>
### ShortenDamageCallbackName

```
string ShortenDamageCallbackName( string funcName )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="ShouldClearPlayersInWinnerDetermined"></a>
### ShouldClearPlayersInWinnerDetermined

```
bool ShouldClearPlayersInWinnerDetermined(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="ShouldDoKillFeedback"></a>
### ShouldDoKillFeedback

```
bool ShouldDoKillFeedback( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldDoReplay"></a>
### ShouldDoReplay

```
bool ShouldDoReplay( entity player, entity attacker, float replayTime, int methodOfDeath )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldDoReplayForGameState"></a>
### ShouldDoReplayForGameState

```
bool ShouldDoReplayForGameState(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldEntTakeDamage_SPMP"></a>
### ShouldEntTakeDamage_SPMP

```
bool ShouldEntTakeDamage_SPMP( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="ShouldFastBannerPickup"></a>
### ShouldFastBannerPickup

```
bool ShouldFastBannerPickup(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ShouldGetLastAttacker"></a>
### ShouldGetLastAttacker

```
bool ShouldGetLastAttacker( entity ent, entity attacker )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldMuteCommsActionForCooldown"></a>
### ShouldMuteCommsActionForCooldown

```
bool ShouldMuteCommsActionForCooldown( entity player, int commsAction, entity subjectEnt )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ShouldPlayerBeEliminated"></a>
### ShouldPlayerBeEliminated

```
bool ShouldPlayerBeEliminated( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="ShouldPlayerHaveLossProtection"></a>
### ShouldPlayerHaveLossProtection

```
bool ShouldPlayerHaveLossProtection( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldPlayerTakeDamage"></a>
### ShouldPlayerTakeDamage

```
bool ShouldPlayerTakeDamage( entity player, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldPreventDamageDueToFriendlyFire"></a>
### ShouldPreventDamageDueToFriendlyFire

```
bool ShouldPreventDamageDueToFriendlyFire( entity attacker, entity ent, var damageInfo )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldRestoreKittedWeapons"></a>
### ShouldRestoreKittedWeapons

```
bool ShouldRestoreKittedWeapons(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="ShouldSetObserverTarget"></a>
### ShouldSetObserverTarget

```
bool ShouldSetObserverTarget( entity attacker )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldShowLossProtectionOnEOG"></a>
### ShouldShowLossProtectionOnEOG

```
bool ShouldShowLossProtectionOnEOG( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldStartSpawn"></a>
### ShouldStartSpawn

```
bool ShouldStartSpawn( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldTakeLegDamage"></a>
### ShouldTakeLegDamage

```
bool ShouldTakeLegDamage( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ShouldTriggerLootbinReset_MultiRound"></a>
### ShouldTriggerLootbinReset_MultiRound

```
bool ShouldTriggerLootbinReset_MultiRound(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_lootbin_reset_multiround.nut`

<a id="ShouldUseReplacementSpawn"></a>
### ShouldUseReplacementSpawn

```
bool ShouldUseReplacementSpawn( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="ShPlayerStatCards_Init"></a>
### ShPlayerStatCards_Init

```
void ShPlayerStatCards_Init(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="ShPrecacheSkydiveLauncherAssets"></a>
### ShPrecacheSkydiveLauncherAssets

```
void ShPrecacheSkydiveLauncherAssets( asset defaultLoopFX = $" ", asset launchFX = $" " )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_launchers_precache.nut`

<a id="ShQuickchat_Init"></a>
### ShQuickchat_Init

```
void ShQuickchat_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quickchat.gnut`

<a id="ShQuips_Init"></a>
### ShQuips_Init

```
void ShQuips_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="ShQuips_LevelInit"></a>
### ShQuips_LevelInit

```
void ShQuips_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_quips.nut`

<a id="ShResin_Init"></a>
### ShResin_Init

```
void ShResin_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_resin.gnut`

<a id="ShRespawnBeacon_RegisterAinAnalysisFuncs"></a>
### ShRespawnBeacon_RegisterAinAnalysisFuncs

```
void ShRespawnBeacon_RegisterAinAnalysisFuncs(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="SHRUNKEN_MOD_NAME"></a>
### SHRUNKEN_MOD_NAME

```
const string SHRUNKEN_MOD_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="ShShellShock_Init"></a>
### ShShellShock_Init

```
void ShShellShock_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_shellshock.gnut`

<a id="ShSkydiveEmoteProjector_LevelInit"></a>
### ShSkydiveEmoteProjector_LevelInit

```
void ShSkydiveEmoteProjector_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emote_projector.nut`

<a id="ShSkydiveEmotes_LevelInit"></a>
### ShSkydiveEmotes_LevelInit

```
void ShSkydiveEmotes_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="ShSkydiveTrails_LevelInit"></a>
### ShSkydiveTrails_LevelInit

```
void ShSkydiveTrails_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`
- Initialization ////

<a id="ShSniperTowers_Init"></a>
### ShSniperTowers_Init

```
void ShSniperTowers_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_sniper_tower.nut`

<a id="ShStickers_LevelInit"></a>
### ShStickers_LevelInit

```
void ShStickers_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="ShSurvivalTraining_Init"></a>
### ShSurvivalTraining_Init

```
void ShSurvivalTraining_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="ShSurvivalTraining_Lobby_Init"></a>
### ShSurvivalTraining_Lobby_Init

```
void ShSurvivalTraining_Lobby_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="ShTutorial_Init"></a>
### ShTutorial_Init

```
void ShTutorial_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/_sh_tutorial.gnut`

<a id="ShUniversalMelees_LevelInit"></a>
### ShUniversalMelees_LevelInit

```
void ShUniversalMelees_LevelInit(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="ShWarpGates_Init"></a>
### ShWarpGates_Init

```
void ShWarpGates_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_warp_gates.gnut`

<a id="ShWeaponInspect_Init"></a>
### ShWeaponInspect_Init

```
void ShWeaponInspect_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_weapon_inspect.gnut`

<a id="SIGNAL_END_EMOTE_ENDED"></a>
### SIGNAL_END_EMOTE_ENDED

```
const string SIGNAL_END_EMOTE_ENDED = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="SIGNAL_STARTING_EMOTE"></a>
### SIGNAL_STARTING_EMOTE

```
const string SIGNAL_STARTING_EMOTE = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_emotes.nut`

<a id="SIZE_SHIFT_FAILURE_SOUND"></a>
### SIZE_SHIFT_FAILURE_SOUND

```
const string SIZE_SHIFT_FAILURE_SOUND = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="SizeShift_Client_IsLocalPlayerEnlarged"></a>
### SizeShift_Client_IsLocalPlayerEnlarged

```
bool SizeShift_Client_IsLocalPlayerEnlarged(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="SizeShift_Client_IsLocalPlayerShrunk"></a>
### SizeShift_Client_IsLocalPlayerShrunk

```
bool SizeShift_Client_IsLocalPlayerShrunk(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="SizeShift_DestroyRUI"></a>
### SizeShift_DestroyRUI

```
void SizeShift_DestroyRUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="SizeShift_InitializeRUI"></a>
### SizeShift_InitializeRUI

```
void SizeShift_InitializeRUI(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_player_sizeshift.nut`

<a id="SKYDIVE_TRAIL_DEFAULT"></a>
### SKYDIVE_TRAIL_DEFAULT

```
const asset SKYDIVE_TRAIL_DEFAULT = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S02_APEX_PREDATOR"></a>
### SKYDIVE_TRAIL_S02_APEX_PREDATOR

```
const asset SKYDIVE_TRAIL_S02_APEX_PREDATOR = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S02_DIAMOND"></a>
### SKYDIVE_TRAIL_S02_DIAMOND

```
const asset SKYDIVE_TRAIL_S02_DIAMOND = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S03_APEX_PREDATOR"></a>
### SKYDIVE_TRAIL_S03_APEX_PREDATOR

```
const asset SKYDIVE_TRAIL_S03_APEX_PREDATOR = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S03_DIAMOND"></a>
### SKYDIVE_TRAIL_S03_DIAMOND

```
const asset SKYDIVE_TRAIL_S03_DIAMOND = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S04_APEX_PREDATOR"></a>
### SKYDIVE_TRAIL_S04_APEX_PREDATOR

```
const asset SKYDIVE_TRAIL_S04_APEX_PREDATOR = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S04_DIAMOND"></a>
### SKYDIVE_TRAIL_S04_DIAMOND

```
const asset SKYDIVE_TRAIL_S04_DIAMOND = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S04_MASTER"></a>
### SKYDIVE_TRAIL_S04_MASTER

```
const asset SKYDIVE_TRAIL_S04_MASTER = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S05_APEX_PREDATOR"></a>
### SKYDIVE_TRAIL_S05_APEX_PREDATOR

```
const asset SKYDIVE_TRAIL_S05_APEX_PREDATOR = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`
- %if HAS_RANKED_SERIES_05

<a id="SKYDIVE_TRAIL_S05_DIAMOND"></a>
### SKYDIVE_TRAIL_S05_DIAMOND

```
const asset SKYDIVE_TRAIL_S05_DIAMOND = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S05_MASTER"></a>
### SKYDIVE_TRAIL_S05_MASTER

```
const asset SKYDIVE_TRAIL_S05_MASTER = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S06_APEX_PREDATOR"></a>
### SKYDIVE_TRAIL_S06_APEX_PREDATOR

```
const asset SKYDIVE_TRAIL_S06_APEX_PREDATOR = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`
- %if HAS_RANKED_SERIES_06

<a id="SKYDIVE_TRAIL_S06_DIAMOND"></a>
### SKYDIVE_TRAIL_S06_DIAMOND

```
const asset SKYDIVE_TRAIL_S06_DIAMOND = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S06_MASTER"></a>
### SKYDIVE_TRAIL_S06_MASTER

```
const asset SKYDIVE_TRAIL_S06_MASTER = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S07_APEX_PREDATOR"></a>
### SKYDIVE_TRAIL_S07_APEX_PREDATOR

```
const asset SKYDIVE_TRAIL_S07_APEX_PREDATOR = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`
- %if HAS_RANKED_SERIES_07

<a id="SKYDIVE_TRAIL_S07_DIAMOND"></a>
### SKYDIVE_TRAIL_S07_DIAMOND

```
const asset SKYDIVE_TRAIL_S07_DIAMOND = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_S07_MASTER"></a>
### SKYDIVE_TRAIL_S07_MASTER

```
const asset SKYDIVE_TRAIL_S07_MASTER = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_SHADOW"></a>
### SKYDIVE_TRAIL_SHADOW

```
const asset SKYDIVE_TRAIL_SHADOW = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_SHADOWARMY_FULLREV"></a>
### SKYDIVE_TRAIL_SHADOWARMY_FULLREV

```
const asset SKYDIVE_TRAIL_SHADOWARMY_FULLREV = $" "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SKYDIVE_TRAIL_SHADOWARMY_REV"></a>
### SKYDIVE_TRAIL_SHADOWARMY_REV

```
const asset SKYDIVE_TRAIL_SHADOWARMY_REV = $" "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveEmote_FreeFall_DisableSkydiveEmotes"></a>
### SkydiveEmote_FreeFall_DisableSkydiveEmotes

```
void SkydiveEmote_FreeFall_DisableSkydiveEmotes( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="SkydiveEmote_GetAnimSeq"></a>
### SkydiveEmote_GetAnimSeq

```
asset SkydiveEmote_GetAnimSeq( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="SkydiveEmote_GetBcEvent"></a>
### SkydiveEmote_GetBcEvent

```
string SkydiveEmote_GetBcEvent( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="SkydiveEmote_GetCharacterFlavor"></a>
### SkydiveEmote_GetCharacterFlavor

```
ItemFlavor SkydiveEmote_GetCharacterFlavor( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`; differs between VMs

<a id="SkydiveEmote_GetCharacterFlavor"></a>
### SkydiveEmote_GetCharacterFlavor

```
ItemFlavor ornull SkydiveEmote_GetCharacterFlavor( ItemFlavor item )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`; differs between VMs

<a id="SkydiveEmote_GetSortOrdinal"></a>
### SkydiveEmote_GetSortOrdinal

```
int SkydiveEmote_GetSortOrdinal( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="SkydiveEmote_GetVideo"></a>
### SkydiveEmote_GetVideo

```
asset SkydiveEmote_GetVideo( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="SkydiveEmote_IsTheEmpty"></a>
### SkydiveEmote_IsTheEmpty

```
bool SkydiveEmote_IsTheEmpty( ItemFlavor item )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_emotes.nut`

<a id="SkydiveEmoteProjector_ActivateEmoteProjector"></a>
### SkydiveEmoteProjector_ActivateEmoteProjector

```
void SkydiveEmoteProjector_ActivateEmoteProjector( entity player, ItemFlavor quip )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_emote_projector.nut`

<a id="SkydiveEmoteProjector_CancelProjector"></a>
### SkydiveEmoteProjector_CancelProjector

```
void SkydiveEmoteProjector_CancelProjector( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_emote_projector.nut`

<a id="SkydiveLauncher_AddSFXOverride"></a>
### SkydiveLauncher_AddSFXOverride

```
void SkydiveLauncher_AddSFXOverride( string scriptName, bool juiced, int sfxType, string sfxName )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`

<a id="SkydiveLauncher_SetDefaultMapInitializationFunction"></a>
### SkydiveLauncher_SetDefaultMapInitializationFunction

```
void SkydiveLauncher_SetDefaultMapInitializationFunction( void functionref() func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`

<a id="SkydiveTrail_AddOnSkydiveStateChangedClientCallback"></a>
### SkydiveTrail_AddOnSkydiveStateChangedClientCallback

```
void SkydiveTrail_AddOnSkydiveStateChangedClientCallback( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_GetIndexForPackage"></a>
### SkydiveTrail_GetIndexForPackage

```
int SkydiveTrail_GetIndexForPackage( SkyDiveTrailPackage package )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_GetPackageForIndex"></a>
### SkydiveTrail_GetPackageForIndex

```
SkyDiveTrailPackage SkydiveTrail_GetPackageForIndex( int skydiveTrailIndex )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_GetSkyDiveTrailPackageForPlayer"></a>
### SkydiveTrail_GetSkyDiveTrailPackageForPlayer

```
SkyDiveTrailPackage SkydiveTrail_GetSkyDiveTrailPackageForPlayer( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_GetSkyDiveTrailPackageFromItemFlavor"></a>
### SkydiveTrail_GetSkyDiveTrailPackageFromItemFlavor

```
SkyDiveTrailPackage SkydiveTrail_GetSkyDiveTrailPackageFromItemFlavor( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_GetSortOrdinal"></a>
### SkydiveTrail_GetSortOrdinal

```
int SkydiveTrail_GetSortOrdinal( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_GetVideo"></a>
### SkydiveTrail_GetVideo

```
asset SkydiveTrail_GetVideo( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_IsChampionTrail"></a>
### SkydiveTrail_IsChampionTrail

```
bool SkydiveTrail_IsChampionTrail( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_RevokeExpiredSeasonTrails"></a>
### SkydiveTrail_RevokeExpiredSeasonTrails

```
void SkydiveTrail_RevokeExpiredSeasonTrails( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkydiveTrail_ShouldHide"></a>
### SkydiveTrail_ShouldHide

```
bool SkydiveTrail_ShouldHide( ItemFlavor flavor )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="SkyDiveTrailFXStruct"></a>
### SkyDiveTrailFXStruct

```
struct SkyDiveTrailFXStruct
```
- kind script; VM SERVER, CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

```
asset fx = $""
string attachName = ""
bool useSkyDiveSmokeColorForTeam = false
vector controlPoint
int attachType = 7
```

<a id="SkyDiveTrailPackage"></a>
### SkyDiveTrailPackage

```
struct SkyDiveTrailPackage
```
- kind script; VM SERVER, CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

```
array<SkyDiveTrailFXStruct> smokeColorFX
array<SkyDiveTrailFXStruct> friendlyJumpJet
array<SkyDiveTrailFXStruct> enemyJumpJet
array<SkyDiveTrailFXStruct> jumpJetLandFX
array<SkyDiveTrailPropStruct> props
string DropSequenceLaunch1P
string DropSequenceLaunch3P
string DropSequenceTravel1P
string DropSequenceTravel3P
string DropSequenceLandStart1P
string DropSequenceLandStart3P
string DropSequenceLandStop1P
string DropSequenceLandStop3P
string InGameFlightLaunch1P
string InGameFlightLaunch3P
string InGameFlightTravel1P
string InGameFlightTravel3P
string InGameFlightLandStart1P
string InGameFlightLandStart3P
string InGameFlightLandStop1P
string InGameFlightLandStop3P
string DropSequenceCameraTransition1P
```

<a id="SkyDiveTrailPropStruct"></a>
### SkyDiveTrailPropStruct

```
struct SkyDiveTrailPropStruct
```
- kind script; VM SERVER, CLIENT, UI; family mp; struct; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

```
float createTime = 0
float destroyTime = -1
asset model = $""
string attachName = ""
vector offset = <0, 0, 0>
vector angle = <0, 0, 0>
asset animSeq = $""
```

<a id="SmokeFxSegment"></a>
### SmokeFxSegment

```
struct SmokeFxSegment
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_gas.gnut`

```
array<entity> fx = []
entity traceBlocker = null
bool enabled = true
float startTime = 0.0
entity maxDamageFx = null
```

<a id="SPACE_ELEVATOR_SCRIPTNAME"></a>
### SPACE_ELEVATOR_SCRIPTNAME

```
const string SPACE_ELEVATOR_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="SpaceElevator_AddCallback_OnTriggerEnter"></a>
### SpaceElevator_AddCallback_OnTriggerEnter

```
void SpaceElevator_AddCallback_OnTriggerEnter( void functionref(entity, entity) func )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="SpaceElevator_AddCallback_OnTriggerLeave"></a>
### SpaceElevator_AddCallback_OnTriggerLeave

```
void SpaceElevator_AddCallback_OnTriggerLeave( void functionref(entity, entity) func )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="SpaceElevator_PropDeploy"></a>
### SpaceElevator_PropDeploy

```
void SpaceElevator_PropDeploy( entity owner, vector origin, vector angles, entity parentTo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="SpaceElevator_PropDeployAtPosition"></a>
### SpaceElevator_PropDeployAtPosition

```
void SpaceElevator_PropDeployAtPosition( vector origin, vector angles, entity parentTo = null )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="SpaceElevator_RemoveCallback_OnTriggerEnter"></a>
### SpaceElevator_RemoveCallback_OnTriggerEnter

```
void SpaceElevator_RemoveCallback_OnTriggerEnter( void functionref(entity, entity) func )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="SpaceElevator_RemoveCallback_OnTriggerLeave"></a>
### SpaceElevator_RemoveCallback_OnTriggerLeave

```
void SpaceElevator_RemoveCallback_OnTriggerLeave( void functionref(entity, entity) func )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_space_elevator.gnut`

<a id="Spawn_Init"></a>
### Spawn_Init

```
void Spawn_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="Spawn_SetFriendlyRatingCap"></a>
### Spawn_SetFriendlyRatingCap

```
void Spawn_SetFriendlyRatingCap( float cap )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="Spawn_SetSpawnPointOverride"></a>
### Spawn_SetSpawnPointOverride

```
void Spawn_SetSpawnPointOverride( entity functionref( entity ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="Spawn_SetSpawnpointRatingFunc"></a>
### Spawn_SetSpawnpointRatingFunc

```
void Spawn_SetSpawnpointRatingFunc( void functionref( int, array<entity>, int, entity ) func )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="SpawnFromStalkerRack"></a>
### SpawnFromStalkerRack

```
void SpawnFromStalkerRack( entity rack, entity activator = null )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_spectre_rack.nut`

<a id="SpawnHull_Blocker"></a>
### SpawnHull_Blocker

```
string SpawnHull_Blocker( entity player, vector org )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="SPAWNING_DEBUG"></a>
### SPAWNING_DEBUG

```
const bool SPAWNING_DEBUG = false
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/spawn.nut`

<a id="SpawnLootInDropPod"></a>
### SpawnLootInDropPod

```
array<entity> SpawnLootInDropPod( entity dropPod, string item, string doorPosition, int spotIndex = 1, vector originOffset = <0, 0, 0>, bool isCrafting = false, bool craftingAmmo = true )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="SpawnPlayerInSkydive_Thread"></a>
### SpawnPlayerInSkydive_Thread

```
void SpawnPlayerInSkydive_Thread( entity player, vector spawnLocation, vector spawnAngles, int playermMatchState, array< entity > teamPlayers = [], entity jumpMaster = null, vector initialVelocity = < 0, 0, 0 >, bool fromRespawnShip = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="SpawnPlayersInRespawnShipWithSkydive"></a>
### SpawnPlayersInRespawnShipWithSkydive

```
void SpawnPlayersInRespawnShipWithSkydive( array< entity > players, entity leaderPlayer, vector spawnLocation, vector spawnAngles, vector dropshipAngles, int matchState, vector initialVelocity = < 0, 0, 0 > )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="SpawnPlayersInSkydive"></a>
### SpawnPlayersInSkydive

```
void SpawnPlayersInSkydive( array< entity > players, entity leaderPlayer, vector spawnLocation, vector spawnAngles, int matchState, vector initialVelocity = < 0, 0, 0 > )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="SpawnZoneTeamLosesZone"></a>
### SpawnZoneTeamLosesZone

```
void SpawnZoneTeamLosesZone( int losingTeam )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="SpectreRack"></a>
### SpectreRack

```
struct SpectreRack
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_spectre_rack.nut`

```
entity rackEnt
array<SpectreRackSpectre> spectreRackSpectres
```

<a id="SpectreRack_Init"></a>
### SpectreRack_Init

```
void SpectreRack_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_spectre_rack.nut`

<a id="SpectreRackActivationEffects"></a>
### SpectreRackActivationEffects

```
void SpectreRackActivationEffects( SpectreRack spectreRack )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_spectre_rack.nut`

<a id="SpectreRackSpectre"></a>
### SpectreRackSpectre

```
struct SpectreRackSpectre
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_spectre_rack.nut`

```
string attachName
entity dummyModel
entity glowFX
entity spawner
```

<a id="sRestoreWeaponInfo"></a>
### sRestoreWeaponInfo

```
struct sRestoreWeaponInfo
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

```
entity ent
string weaponRef = ""
array< string > modRefs = []
int slot = -1
int weaponXp = -1
int hopupPoints = -1
bool hasAkimbo = false
int skinItemFlavorGUID = ASSET_SETTINGS_UNIQUE_ID_INVALID
```

<a id="Staging_Area_EE_Init"></a>
### Staging_Area_EE_Init

```
void Staging_Area_EE_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area_ee.gnut`

<a id="Staging_Area_Init"></a>
### Staging_Area_Init

```
void Staging_Area_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="Staging_SpawnChargePylons_Thread"></a>
### Staging_SpawnChargePylons_Thread

```
void Staging_SpawnChargePylons_Thread(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="Staging_SpawnJumpPads_Thread"></a>
### Staging_SpawnJumpPads_Thread

```
void Staging_SpawnJumpPads_Thread(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="StagingArea_AddLootDataRefToNotSpawn"></a>
### StagingArea_AddLootDataRefToNotSpawn

```
void StagingArea_AddLootDataRefToNotSpawn( string lootDataRef )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="StagingArea_PrePlayerChangedCharacterSetup"></a>
### StagingArea_PrePlayerChangedCharacterSetup

```
int StagingArea_PrePlayerChangedCharacterSetup( entity player, ItemFlavor character )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="StagingAreaPlayerTookDamageCallback"></a>
### StagingAreaPlayerTookDamageCallback

```
void StagingAreaPlayerTookDamageCallback( entity ent, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="StartFriendlyEnemySkydiveTrailFXForPlayer"></a>
### StartFriendlyEnemySkydiveTrailFXForPlayer

```
void StartFriendlyEnemySkydiveTrailFXForPlayer( entity skyDivingPlayer, string parameter )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="StartLootRollerNotificationSounds"></a>
### StartLootRollerNotificationSounds

```
void StartLootRollerNotificationSounds( LootRollerData rollerData )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_loot_rollers.nut`

<a id="StatCard_AddStatToolTipString"></a>
### StatCard_AddStatToolTipString

```
void StatCard_AddStatToolTipString( string category, string label, float value, int calcMethod, int forcePos = -1 )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ChangeCardDisplayType"></a>
### StatCard_ChangeCardDisplayType

```
void StatCard_ChangeCardDisplayType( var panel, int displayType )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ClearAvailableRankedPeriodsCache"></a>
### StatCard_ClearAvailableRankedPeriodsCache

```
void StatCard_ClearAvailableRankedPeriodsCache( int gameMode )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ClearAvailableSeasonsAndRankedPeriodsCache"></a>
### StatCard_ClearAvailableSeasonsAndRankedPeriodsCache

```
void StatCard_ClearAvailableSeasonsAndRankedPeriodsCache( int gameMode )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ClearAvailableSeasonsCache"></a>
### StatCard_ClearAvailableSeasonsCache

```
void StatCard_ClearAvailableSeasonsCache( int gameMode )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ClearToolTipStringTables"></a>
### StatCard_ClearToolTipStringTables

```
void StatCard_ClearToolTipStringTables(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ConstructAccountProgressBar"></a>
### StatCard_ConstructAccountProgressBar

```
void StatCard_ConstructAccountProgressBar( var panel, int start_accountLevel, float start_accountLevelFrac )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ConstructBattlePassLevelBadge"></a>
### StatCard_ConstructBattlePassLevelBadge

```
void StatCard_ConstructBattlePassLevelBadge( var panel, entity player, int battlePassLevel, string seasonRef )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ConstructRankedBadges"></a>
### StatCard_ConstructRankedBadges

```
void StatCard_ConstructRankedBadges( var panel, entity player, string rankedPeriodRef )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_ConstructStatCardProgressBar"></a>
### StatCard_ConstructStatCardProgressBar

```
void StatCard_ConstructStatCardProgressBar( var panel, int totalXP, int start_accountLevel, float start_accountLevelFrac, int cardType, entity player = null )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_GetAvailableRankedPeriods"></a>
### StatCard_GetAvailableRankedPeriods

```
array<ItemFlavor> StatCard_GetAvailableRankedPeriods( int gameMode )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`; differs between VMs

<a id="StatCard_GetAvailableRankedPeriods"></a>
### StatCard_GetAvailableRankedPeriods

```
array<ItemFlavor> StatCard_GetAvailableRankedPeriods( int gameMode = eStatCardGameMode.BATTLE_ROYALE )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`; differs between VMs

<a id="StatCard_GetAvailableSeasons"></a>
### StatCard_GetAvailableSeasons

```
array<ItemFlavor> StatCard_GetAvailableSeasons( int gameMode )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`; differs between VMs

<a id="StatCard_GetAvailableSeasons"></a>
### StatCard_GetAvailableSeasons

```
array<ItemFlavor> StatCard_GetAvailableSeasons( int gameMode = eStatCardGameMode.BATTLE_ROYALE )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`; differs between VMs

<a id="StatCard_GetAvailableSeasonsAndRankedPeriods"></a>
### StatCard_GetAvailableSeasonsAndRankedPeriods

```
array< ItemFlavor > StatCard_GetAvailableSeasonsAndRankedPeriods( int gameMode )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`; differs between VMs

<a id="StatCard_GetAvailableSeasonsAndRankedPeriods"></a>
### StatCard_GetAvailableSeasonsAndRankedPeriods

```
array< ItemFlavor > StatCard_GetAvailableSeasonsAndRankedPeriods( int gameMode = eStatCardGameMode.BATTLE_ROYALE )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`; differs between VMs

<a id="StatCard_InitToolTipStringTables"></a>
### StatCard_InitToolTipStringTables

```
void StatCard_InitToolTipStringTables(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_SetStatToolTip"></a>
### StatCard_SetStatToolTip

```
void StatCard_SetStatToolTip( string category )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_SetStatValueDisplay"></a>
### StatCard_SetStatValueDisplay

```
void StatCard_SetStatValueDisplay( string argName, float value, int maxIntegers = 3, int maxDecimals = 0 )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatCard_UpdateAndDisplayStats"></a>
### StatCard_UpdateAndDisplayStats

```
void StatCard_UpdateAndDisplayStats( var panel, entity player, int gameMode = eStatCardGameMode.BATTLE_ROYALE, string seasonRef = "" )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatsCard_GetApprovedModesCount"></a>
### StatsCard_GetApprovedModesCount

```
int StatsCard_GetApprovedModesCount(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatsCard_GetNameOfGameMode"></a>
### StatsCard_GetNameOfGameMode

```
string StatsCard_GetNameOfGameMode( int gameMode )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatsCard_IsSeasonOrRankedRefValidForMode"></a>
### StatsCard_IsSeasonOrRankedRefValidForMode

```
bool StatsCard_IsSeasonOrRankedRefValidForMode( int gameMode, string rankedRef )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatsCard_OnArenasRankedPeriodRegistered"></a>
### StatsCard_OnArenasRankedPeriodRegistered

```
void StatsCard_OnArenasRankedPeriodRegistered( ItemFlavor calEventArenasRanked )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatsCard_OnRankedPeriodRegistered"></a>
### StatsCard_OnRankedPeriodRegistered

```
void StatsCard_OnRankedPeriodRegistered( ItemFlavor rp )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatsCard_OnSeasonRegistered"></a>
### StatsCard_OnSeasonRegistered

```
void StatsCard_OnSeasonRegistered( ItemFlavor rp )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="StatsScreen_SetPanelRui"></a>
### StatsScreen_SetPanelRui

```
void StatsScreen_SetPanelRui(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_player_stats_cards.nut`

<a id="Sticker_CreateFlashData"></a>
### Sticker_CreateFlashData

```
void Sticker_CreateFlashData( int stickerInstance, entity flashEnt, int flashType, vector flashColor )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_FlashOnLoadComplete"></a>
### Sticker_FlashOnLoadComplete

```
void Sticker_FlashOnLoadComplete( int stickerInstance )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_GetDecalMaterialAsset"></a>
### Sticker_GetDecalMaterialAsset

```
asset Sticker_GetDecalMaterialAsset( ItemFlavor stickerItem )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`
- Gets the material asset to use for a given sticker item flavor.

<a id="Sticker_GetDecalScale"></a>
### Sticker_GetDecalScale

```
float Sticker_GetDecalScale( ItemFlavor stickerItem, int stickerObjectType, int targetSlot )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_GetReplacementMaterialAsset"></a>
### Sticker_GetReplacementMaterialAsset

```
asset Sticker_GetReplacementMaterialAsset( ItemFlavor stickerItem )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`
- Gets the material asset to use for a given sticker item flavor.

<a id="Sticker_GetSortOrdinal"></a>
### Sticker_GetSortOrdinal

```
int Sticker_GetSortOrdinal( ItemFlavor stickerItem )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_GetStoryBlurbBodyText"></a>
### Sticker_GetStoryBlurbBodyText

```
string Sticker_GetStoryBlurbBodyText( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_HasStoryBlurb"></a>
### Sticker_HasStoryBlurb

```
bool Sticker_HasStoryBlurb( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_IsTheEmpty"></a>
### Sticker_IsTheEmpty

```
bool Sticker_IsTheEmpty( ItemFlavor stickerItem )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_OnPlaced"></a>
### Sticker_OnPlaced

```
void Sticker_OnPlaced( int stickerInstance, void functionref( int ) callbackFunc )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_PlaceDecalForLocalPlayer"></a>
### Sticker_PlaceDecalForLocalPlayer

```
int Sticker_PlaceDecalForLocalPlayer( entity ent, asset stickerMat, string attachment, float scale )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="Sticker_SetMaterialModForLocalPlayer"></a>
### Sticker_SetMaterialModForLocalPlayer

```
int Sticker_SetMaterialModForLocalPlayer( entity ent, asset stickerMat )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="StopAllMusicOnPlayer"></a>
### StopAllMusicOnPlayer

```
void StopAllMusicOnPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="StopAllSkydiveSounds"></a>
### StopAllSkydiveSounds

```
void StopAllSkydiveSounds( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="StopMusicOnPlayer"></a>
### StopMusicOnPlayer

```
void StopMusicOnPlayer( entity player, string musicTrack )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="STORY_MARVIN_SCRIPTNAME"></a>
### STORY_MARVIN_SCRIPTNAME

```
const string STORY_MARVIN_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_loot_marvin.nut`

<a id="Stryder_UpdatePlayerInMatchState"></a>
### Stryder_UpdatePlayerInMatchState

```
void Stryder_UpdatePlayerInMatchState( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="summonplayers"></a>
### summonplayers

```
void summonplayers(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`
- dev function

<a id="SupplyShip"></a>
### SupplyShip

```
struct SupplyShip
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_supply_ship.gnut`

```
entity interior
entity mover
entity frontDoor
entity backDoor
array<entity> lootDoors
bool frontDoorOpened = false
bool backDoorOpened = false
bool frontDoorOpening = false
bool backDoorOpening = false
bool lootDoorsOpen = false
array<entity> ziplineNodes
array<entity> panels
array<entity> bins
```

<a id="SupplyShip_Init"></a>
### SupplyShip_Init

```
void SupplyShip_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_supply_ship.gnut`

<a id="SupplyShip_OpenDoors"></a>
### SupplyShip_OpenDoors

```
void SupplyShip_OpenDoors( SupplyShip ship )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_supply_ship.gnut`

<a id="SUPPORT_BIN_RESET_SKIN_NAME"></a>
### SUPPORT_BIN_RESET_SKIN_NAME

```
const string SUPPORT_BIN_RESET_SKIN_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset.nut`

<a id="SUPPORT_LOOT_BIN_SKIN_NAME"></a>
### SUPPORT_LOOT_BIN_SKIN_NAME

```
const string SUPPORT_LOOT_BIN_SKIN_NAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="Survival_AddCallback_OnAirdropLanded"></a>
### Survival_AddCallback_OnAirdropLanded

```
void Survival_AddCallback_OnAirdropLanded( void functionref(entity, vector) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_AddCallback_OnAirdropLaunched"></a>
### Survival_AddCallback_OnAirdropLaunched

```
void Survival_AddCallback_OnAirdropLaunched( void functionref(entity, vector) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_AddCallback_OnAirdropOpened"></a>
### Survival_AddCallback_OnAirdropOpened

```
void Survival_AddCallback_OnAirdropOpened( void functionref(entity, entity) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_AddCallback_OnAirdropPositionsDetermined"></a>
### Survival_AddCallback_OnAirdropPositionsDetermined

```
void Survival_AddCallback_OnAirdropPositionsDetermined( void functionref() callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_AddCallback_OnAirdropRoundLaunchRequest"></a>
### Survival_AddCallback_OnAirdropRoundLaunchRequest

```
void Survival_AddCallback_OnAirdropRoundLaunchRequest( void functionref( AirdropRoundData, int ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_AddCallback_OnAirdropRoundMessaging"></a>
### Survival_AddCallback_OnAirdropRoundMessaging

```
void Survival_AddCallback_OnAirdropRoundMessaging( void functionref( AirdropRoundData, int ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_AddCallback_OnPlayerPutInDropship"></a>
### Survival_AddCallback_OnPlayerPutInDropship

```
void Survival_AddCallback_OnPlayerPutInDropship( void functionref( entity, entity ) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="Survival_AddCallback_OnRespawnDropshipCreated"></a>
### Survival_AddCallback_OnRespawnDropshipCreated

```
void Survival_AddCallback_OnRespawnDropshipCreated( void functionref(entity) callbackFunc )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="SURVIVAL_CalculateAirdropPositions"></a>
### SURVIVAL_CalculateAirdropPositions

```
void SURVIVAL_CalculateAirdropPositions(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_ClearAirDropData"></a>
### Survival_ClearAirDropData

```
void Survival_ClearAirDropData(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_ClearStagingAreaSettings"></a>
### Survival_ClearStagingAreaSettings

```
void Survival_ClearStagingAreaSettings( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="Survival_CreateAirDropData"></a>
### Survival_CreateAirDropData

```
AirdropRoundData Survival_CreateAirDropData( int circle, int dropCount, float preWait, array< array<string> > contents, int airdropRingArea )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_CreatePregameAirDropData"></a>
### Survival_CreatePregameAirDropData

```
AirdropRoundData Survival_CreatePregameAirDropData( int circle, int dropCount, float preWait, array< array<string> > contents, int airdropRingArea )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_GetAirdropDatas"></a>
### Survival_GetAirdropDatas

```
array<AirdropRoundData> Survival_GetAirdropDatas(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_GetPregameAirdropDatas"></a>
### Survival_GetPregameAirdropDatas

```
array<AirdropRoundData> Survival_GetPregameAirdropDatas(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_GetPreviousAirdrops"></a>
### Survival_GetPreviousAirdrops

```
array<vector> Survival_GetPreviousAirdrops(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_LaunchAirdropsFromAirdropData"></a>
### Survival_LaunchAirdropsFromAirdropData

```
void Survival_LaunchAirdropsFromAirdropData( AirdropRoundData aData, bool runningTests = false )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="Survival_SetLossMusicTrackOverride"></a>
### Survival_SetLossMusicTrackOverride

```
void Survival_SetLossMusicTrackOverride( string ornull functionref() func )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="Survival_SetStagingAreaSettings"></a>
### Survival_SetStagingAreaSettings

```
void Survival_SetStagingAreaSettings( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`

<a id="SvSpawnGlobals"></a>
### SvSpawnGlobals

```
struct SvSpawnGlobals
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/spawn.nut`

```
array<entity> allNormalAndStartSpawnpoints
array<entity> allNormalSpawnpoints
array<entity> infoIntermissions
float frontlineDistanceFalloffStart = 3072.0
float frontlineDistanceFalloffEnd = 4096.0
```

<a id="SvSquadRequeue_MergeCompleted"></a>
### SvSquadRequeue_MergeCompleted

```
void SvSquadRequeue_MergeCompleted( int teamNum, entity leaderPlayer, bool mergeSuccess )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="SvSquadRequeue_RegisterNetworkFunctions"></a>
### SvSquadRequeue_RegisterNetworkFunctions

```
void SvSquadRequeue_RegisterNetworkFunctions(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="SwapSpawnpointTeams"></a>
### SwapSpawnpointTeams

```
void SwapSpawnpointTeams(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="TARGETNAME_DROPPOD_RAMPART"></a>
### TARGETNAME_DROPPOD_RAMPART

```
const string TARGETNAME_DROPPOD_RAMPART = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrop_mythic_s24.gnut`

<a id="TARGETNAME_DROPPOD_UNHINGED"></a>
### TARGETNAME_DROPPOD_UNHINGED

```
const string TARGETNAME_DROPPOD_UNHINGED = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrop_unhinged.gnut`

<a id="TARGETNAME_PVE_AIRDROP"></a>
### TARGETNAME_PVE_AIRDROP

```
const string TARGETNAME_PVE_AIRDROP = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrop_pve.nut`

<a id="TARGETNAME_PVE_AIRDROP_SHIELD"></a>
### TARGETNAME_PVE_AIRDROP_SHIELD

```
const string TARGETNAME_PVE_AIRDROP_SHIELD = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrop_pve.nut`

<a id="TellClientPlayerTookDamage"></a>
### TellClientPlayerTookDamage

```
void TellClientPlayerTookDamage( entity player, var damageInfo, entity attacker, int damageType, int damageSourceId )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_codecallbacks.gnut`

<a id="TestNextScriptSpawnPoint"></a>
### TestNextScriptSpawnPoint

```
void TestNextScriptSpawnPoint(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="TestPreviousScriptSpawnPoint"></a>
### TestPreviousScriptSpawnPoint

```
void TestPreviousScriptSpawnPoint(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/spawn.nut`

<a id="TF2_GUN_RACK"></a>
### TF2_GUN_RACK

```
const string TF2_GUN_RACK = " "
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/_loot_gun_racks.nut`

<a id="Thread_CheckForTimeInAirThreshold"></a>
### Thread_CheckForTimeInAirThreshold

```
void Thread_CheckForTimeInAirThreshold( entity player, OutOfBoundsDataStruct outOfBoundsData )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="Thread_UpdateEntOutOfBoundsStatusOnTouchedGround"></a>
### Thread_UpdateEntOutOfBoundsStatusOnTouchedGround

```
void Thread_UpdateEntOutOfBoundsStatusOnTouchedGround( entity player, OutOfBoundsDataStruct outOfBoundsData )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="ThreatDetection_CreateThreatZoneForBombardment"></a>
### ThreatDetection_CreateThreatZoneForBombardment

```
void ThreatDetection_CreateThreatZoneForBombardment( entity realmsEntity, entity owner, vector origin, int team, float radius, float duration )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatDetection_CreateThreatZoneForGrenade"></a>
### ThreatDetection_CreateThreatZoneForGrenade

```
int ThreatDetection_CreateThreatZoneForGrenade( entity realmsEntity, vector origin, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatDetection_CreateThreatZoneForKillzone"></a>
### ThreatDetection_CreateThreatZoneForKillzone

```
void ThreatDetection_CreateThreatZoneForKillzone( entity realmsEntity, vector origin, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatDetection_CreateThreatZoneForPing"></a>
### ThreatDetection_CreateThreatZoneForPing

```
void ThreatDetection_CreateThreatZoneForPing( entity realmsEntity, entity owner, vector origin, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatDetection_CreateThreatZoneForTrap"></a>
### ThreatDetection_CreateThreatZoneForTrap

```
int ThreatDetection_CreateThreatZoneForTrap( entity realmsEntity, entity owner, vector origin, int team )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatDetection_DestroyThreatZone"></a>
### ThreatDetection_DestroyThreatZone

```
void ThreatDetection_DestroyThreatZone( int zoneID )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatDetection_Init"></a>
### ThreatDetection_Init

```
void ThreatDetection_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatDetection_StartForPlayer"></a>
### ThreatDetection_StartForPlayer

```
void ThreatDetection_StartForPlayer( entity player, array<int> threatTypesToMonitor = [] )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatDetection_StopForPlayer"></a>
### ThreatDetection_StopForPlayer

```
void ThreatDetection_StopForPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_threat_detection.gnut`

<a id="ThreatEventCallbackData"></a>
### ThreatEventCallbackData

```
struct ThreatEventCallbackData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/_threat_detection.gnut`

```
int type
int typeState = -1
int threatFlags
```

<a id="ThunderdomeSkull_Init"></a>
### ThunderdomeSkull_Init

```
void ThunderdomeSkull_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_thunderdome_skull.nut`

<a id="TIER00_BIN_RESET_SKIN_NAME"></a>
### TIER00_BIN_RESET_SKIN_NAME

```
const string TIER00_BIN_RESET_SKIN_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset_multiround.nut`

<a id="TIER03_BIN_RESET_SKIN_NAME"></a>
### TIER03_BIN_RESET_SKIN_NAME

```
const string TIER03_BIN_RESET_SKIN_NAME = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_lootbin_reset_multiround.nut`

<a id="TIME_BEFORE_DROPPING_AIRDROPS"></a>
### TIME_BEFORE_DROPPING_AIRDROPS

```
const float TIME_BEFORE_DROPPING_AIRDROPS = 3.0
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_airdrops.gnut`

<a id="TimeTrial_Init"></a>
### TimeTrial_Init

```
void TimeTrial_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_tropics_story_events.nut`
- The client's time trial reads this var; unregistered here it arrives as 0, which means "trial restarted".

<a id="ToggleModelViewer"></a>
### ToggleModelViewer

```
void ToggleModelViewer(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_model_viewer.nut`

<a id="TrackFriendlySpectre"></a>
### TrackFriendlySpectre

```
void TrackFriendlySpectre( entity npc, entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_spectre_rack.nut`

<a id="TrainAnnouncer_PlaySingle"></a>
### TrainAnnouncer_PlaySingle

```
void TrainAnnouncer_PlaySingle( string dialogueAlias, float delay = 0.0 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_desertlands_train.nut`

<a id="TrainCarData"></a>
### TrainCarData

```
struct TrainCarData
```
- kind script; VM SERVER; family mp; struct; source `scripts/vscripts/mp/sh_desertlands_train.nut`

```
entity brush
entity mover
entity spotlightFX
vector offsetSpotlight
entity stopPanel
```

<a id="TRAININGDUMMY_PLAYLISTVAR_MATCH_ARMORHELMS"></a>
### TRAININGDUMMY_PLAYLISTVAR_MATCH_ARMORHELMS

```
const string TRAININGDUMMY_PLAYLISTVAR_MATCH_ARMORHELMS = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/firing_range.gnut`

<a id="TRAININGDUMMY_SHIELD_LV1_MAXHEALTH"></a>
### TRAININGDUMMY_SHIELD_LV1_MAXHEALTH

```
const int TRAININGDUMMY_SHIELD_LV1_MAXHEALTH = 50
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/firing_range.gnut`

<a id="TRAININGDUMMY_SHIELD_LV2_MAXHEALTH"></a>
### TRAININGDUMMY_SHIELD_LV2_MAXHEALTH

```
const int TRAININGDUMMY_SHIELD_LV2_MAXHEALTH = 75
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/firing_range.gnut`

<a id="TRAININGDUMMY_SHIELD_LV3_MAXHEALTH"></a>
### TRAININGDUMMY_SHIELD_LV3_MAXHEALTH

```
const int TRAININGDUMMY_SHIELD_LV3_MAXHEALTH = 100
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/firing_range.gnut`

<a id="TRAININGDUMMY_SHIELD_LV4_MAXHEALTH"></a>
### TRAININGDUMMY_SHIELD_LV4_MAXHEALTH

```
const int TRAININGDUMMY_SHIELD_LV4_MAXHEALTH = 125
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/firing_range.gnut`

<a id="TrainingEndTimeChanged"></a>
### TrainingEndTimeChanged

```
void TrainingEndTimeChanged( entity player, float new )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="TrainingModalClosed"></a>
### TrainingModalClosed

```
void TrainingModalClosed(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="TriggerLootSpawnForLootBinsInRadius"></a>
### TriggerLootSpawnForLootBinsInRadius

```
void TriggerLootSpawnForLootBinsInRadius( vector pos, float radius, int lootTier, int spawnLimitPerFrame = -1, int spawnFilter = -1, entity realmEnt = null )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_lootbin.gnut`

<a id="TriggerUpdateOfNestedGladiatorCardsForPlayer"></a>
### TriggerUpdateOfNestedGladiatorCardsForPlayer

```
void TriggerUpdateOfNestedGladiatorCardsForPlayer( entity owner )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="TropicsStoryEvents_Init"></a>
### TropicsStoryEvents_Init

```
void TropicsStoryEvents_Init(  )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_tropics_story_events.nut`

<a id="Try_DynDummie_Spawns_Start"></a>
### Try_DynDummie_Spawns_Start

```
void Try_DynDummie_Spawns_Start( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="Try_DynDummie_Spawns_Stop"></a>
### Try_DynDummie_Spawns_Stop

```
void Try_DynDummie_Spawns_Stop( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="TryCloseCraftingMenu"></a>
### TryCloseCraftingMenu

```
void TryCloseCraftingMenu(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="TryPingRespawnItem"></a>
### TryPingRespawnItem

```
void TryPingRespawnItem( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="Tutorial_TryAction_EmptyAmmo"></a>
### Tutorial_TryAction_EmptyAmmo

```
bool Tutorial_TryAction_EmptyAmmo( entity player, InputHint inputHint )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_EquippedUltimate"></a>
### Tutorial_TryAction_EquippedUltimate

```
bool Tutorial_TryAction_EquippedUltimate( entity player, InputHint inputHint )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_HealDummy"></a>
### Tutorial_TryAction_HealDummy

```
bool Tutorial_TryAction_HealDummy( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_OpenLootBin1"></a>
### Tutorial_TryAction_OpenLootBin1

```
bool Tutorial_TryAction_OpenLootBin1( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_OpenLootBin2"></a>
### Tutorial_TryAction_OpenLootBin2

```
bool Tutorial_TryAction_OpenLootBin2( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_OrdnanceMenu"></a>
### Tutorial_TryAction_OrdnanceMenu

```
bool Tutorial_TryAction_OrdnanceMenu( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_Pathfinder"></a>
### Tutorial_TryAction_Pathfinder

```
bool Tutorial_TryAction_Pathfinder( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_PickedUpAmmo"></a>
### Tutorial_TryAction_PickedUpAmmo

```
bool Tutorial_TryAction_PickedUpAmmo( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_PickedUpWeapon"></a>
### Tutorial_TryAction_PickedUpWeapon

```
bool Tutorial_TryAction_PickedUpWeapon( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_PickUpDNA"></a>
### Tutorial_TryAction_PickUpDNA

```
bool Tutorial_TryAction_PickUpDNA( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_PingAmmo"></a>
### Tutorial_TryAction_PingAmmo

```
bool Tutorial_TryAction_PingAmmo( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_PingEnemyLocation"></a>
### Tutorial_TryAction_PingEnemyLocation

```
bool Tutorial_TryAction_PingEnemyLocation( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_PingMenu"></a>
### Tutorial_TryAction_PingMenu

```
bool Tutorial_TryAction_PingMenu( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_PingWeapon"></a>
### Tutorial_TryAction_PingWeapon

```
bool Tutorial_TryAction_PingWeapon( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_ReviveDummy"></a>
### Tutorial_TryAction_ReviveDummy

```
bool Tutorial_TryAction_ReviveDummy( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_SecondWeapon"></a>
### Tutorial_TryAction_SecondWeapon

```
bool Tutorial_TryAction_SecondWeapon( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_ShotTrainingTargets"></a>
### Tutorial_TryAction_ShotTrainingTargets

```
bool Tutorial_TryAction_ShotTrainingTargets( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_SwapGrenade"></a>
### Tutorial_TryAction_SwapGrenade

```
bool Tutorial_TryAction_SwapGrenade( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_TakeFrag"></a>
### Tutorial_TryAction_TakeFrag

```
bool Tutorial_TryAction_TakeFrag( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_TakeHealth"></a>
### Tutorial_TryAction_TakeHealth

```
bool Tutorial_TryAction_TakeHealth( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_TakeShieldCell"></a>
### Tutorial_TryAction_TakeShieldCell

```
bool Tutorial_TryAction_TakeShieldCell( entity player, InputHint inputHint )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_TakeThermite"></a>
### Tutorial_TryAction_TakeThermite

```
bool Tutorial_TryAction_TakeThermite( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_ThirdWeapon"></a>
### Tutorial_TryAction_ThirdWeapon

```
bool Tutorial_TryAction_ThirdWeapon( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_ThrewGrenade"></a>
### Tutorial_TryAction_ThrewGrenade

```
bool Tutorial_TryAction_ThrewGrenade( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_UsedRespawnChamber"></a>
### Tutorial_TryAction_UsedRespawnChamber

```
bool Tutorial_TryAction_UsedRespawnChamber( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_UsedUltimate"></a>
### Tutorial_TryAction_UsedUltimate

```
bool Tutorial_TryAction_UsedUltimate( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_UseHealth"></a>
### Tutorial_TryAction_UseHealth

```
bool Tutorial_TryAction_UseHealth( entity player, InputHint inputHint )
```
- kind script; VM SERVER, CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="Tutorial_TryAction_UseShieldCell"></a>
### Tutorial_TryAction_UseShieldCell

```
bool Tutorial_TryAction_UseShieldCell( entity player, InputHint inputHint )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_survival_training.gnut`

<a id="TutorialModal_Init"></a>
### TutorialModal_Init

```
void TutorialModal_Init(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="TutorialModal_SetVerticalOffset"></a>
### TutorialModal_SetVerticalOffset

```
void TutorialModal_SetVerticalOffset( float offsetPercent )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="TutorialModalData"></a>
### TutorialModalData

```
struct TutorialModalData
```
- kind script; VM CLIENT; family mp; struct; source `scripts/vscripts/mp/sh_training_modals.gnut`

```
string modalString
int priority
float displayTime
int state
int stateMask
int id
int maxPerMatchCount
int maxPerAccount
float cooldownTime
string inventoryCheckStr
int inventoryCheckType
string uniqueId
string itemRef
int hudElementHighlight
bool isCritical
string titleString
string numberString
asset iconImage = $" "
asset characterImage
```

<a id="TutorialModalSettingUpdated"></a>
### TutorialModalSettingUpdated

```
void TutorialModalSettingUpdated( int index )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_training_modals.gnut`

<a id="UCB_CustomizeRangeMenu_TrackState"></a>
### UCB_CustomizeRangeMenu_TrackState

```
void UCB_CustomizeRangeMenu_TrackState( entity player, bool isOn )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_DynSpawns_SetActive"></a>
### UCB_DynSpawns_SetActive

```
void UCB_DynSpawns_SetActive( entity player, bool isOn )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="UCB_LegendUpgradesReset"></a>
### UCB_LegendUpgradesReset

```
void UCB_LegendUpgradesReset( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_ResetDoors"></a>
### UCB_ResetDoors

```
void UCB_ResetDoors( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_Change_Int"></a>
### UCB_SV_FRSetting_Change_Int

```
void UCB_SV_FRSetting_Change_Int( entity player, int settingType, int value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`
- ----- Unified function for all UCB_SV_<INT SETTING>_Change functions.

<a id="UCB_SV_FRSetting_DummieHelmetMatchShields"></a>
### UCB_SV_FRSetting_DummieHelmetMatchShields

```
void UCB_SV_FRSetting_DummieHelmetMatchShields( entity player, bool value, bool indicateChange )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRsetting_DummieHighlightsOn_Changed"></a>
### UCB_SV_FRsetting_DummieHighlightsOn_Changed

```
void UCB_SV_FRsetting_DummieHighlightsOn_Changed( entity player, bool value, bool indicateChange )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_DummieInvincible"></a>
### UCB_SV_FRSetting_DummieInvincible

```
void UCB_SV_FRSetting_DummieInvincible( entity player, bool value, bool indicateChange )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRsetting_DynamicDummiesOn_Changed"></a>
### UCB_SV_FRsetting_DynamicDummiesOn_Changed

```
void UCB_SV_FRsetting_DynamicDummiesOn_Changed( entity player, bool value, bool indicateChange )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_DynStats"></a>
### UCB_SV_FRSetting_DynStats

```
void UCB_SV_FRSetting_DynStats( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_DynTimer"></a>
### UCB_SV_FRSetting_DynTimer

```
void UCB_SV_FRSetting_DynTimer( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_FriendlyFire"></a>
### UCB_SV_FRSetting_FriendlyFire

```
void UCB_SV_FRSetting_FriendlyFire( entity player, bool value, bool indicateChange )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_FriendlyFire_Toggle"></a>
### UCB_SV_FRSetting_FriendlyFire_Toggle

```
void UCB_SV_FRSetting_FriendlyFire_Toggle( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_HitMarks"></a>
### UCB_SV_FRSetting_HitMarks

```
void UCB_SV_FRSetting_HitMarks( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_HitMarks_Toggle"></a>
### UCB_SV_FRSetting_HitMarks_Toggle

```
void UCB_SV_FRSetting_HitMarks_Toggle( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_InfiniteHeals"></a>
### UCB_SV_FRSetting_InfiniteHeals

```
void UCB_SV_FRSetting_InfiniteHeals( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`
- Stored so the S30 settings menu shows the state; the gameplay effect is not ported yet.

<a id="UCB_SV_FRSetting_InfiniteMags"></a>
### UCB_SV_FRSetting_InfiniteMags

```
void UCB_SV_FRSetting_InfiniteMags( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`
- The S30 settings menu names infinite reloads InfiniteMags.

<a id="UCB_SV_FRSetting_InfiniteReloads"></a>
### UCB_SV_FRSetting_InfiniteReloads

```
void UCB_SV_FRSetting_InfiniteReloads( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_LegendUpgradesEnabled"></a>
### UCB_SV_FRSetting_LegendUpgradesEnabled

```
void UCB_SV_FRSetting_LegendUpgradesEnabled( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_SelfRevives"></a>
### UCB_SV_FRSetting_SelfRevives

```
void UCB_SV_FRSetting_SelfRevives( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UCB_SV_FRSetting_Show3rdPerson"></a>
### UCB_SV_FRSetting_Show3rdPerson

```
void UCB_SV_FRSetting_Show3rdPerson( entity player, bool value )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/firing_range.gnut`

<a id="UI_Requeue_Init"></a>
### UI_Requeue_Init

```
void UI_Requeue_Init(  )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_squad_requeue.nut`

<a id="UICallback_ClearAndSpawnNewDummies"></a>
### UICallback_ClearAndSpawnNewDummies

```
void UICallback_ClearAndSpawnNewDummies( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="UICallback_FRDummies_Reset"></a>
### UICallback_FRDummies_Reset

```
void UICallback_FRDummies_Reset( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_staging_area.gnut`
- Destroy all FR dummies so they will auto-respawn.

<a id="UICallback_PopulateCraftingPanel"></a>
### UICallback_PopulateCraftingPanel

```
void UICallback_PopulateCraftingPanel( var button )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="UICallback_RespawnDummiesInPlace"></a>
### UICallback_RespawnDummiesInPlace

```
void UICallback_RespawnDummiesInPlace( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_combatrange_spawning.nut`

<a id="UICodeCallback_PINEvent"></a>
### UICodeCallback_PINEvent

```
void UICodeCallback_PINEvent( string eventName, table params )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="UIGladiatorCardData"></a>
### UIGladiatorCardData

```
struct UIGladiatorCardData
```
- kind script; VM UI; family mp; struct; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

```
string argName
var panel
rtk_behavior behavior
```

<a id="UIMusicUpdate"></a>
### UIMusicUpdate

```
void UIMusicUpdate( bool wasManualMusicPackChange = false )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="UIToClient_HandleMenuGladCardPreviewCommand"></a>
### UIToClient_HandleMenuGladCardPreviewCommand

```
void UIToClient_HandleMenuGladCardPreviewCommand( int previewType, int index, int guid, int dataInteger )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="UIToClient_HandleMenuGladCardPreviewString"></a>
### UIToClient_HandleMenuGladCardPreviewString

```
void UIToClient_HandleMenuGladCardPreviewString( int previewType, int index, string previewName )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="UIToClient_SetupMenuGladCard"></a>
### UIToClient_SetupMenuGladCard

```
void UIToClient_SetupMenuGladCard( var panel, string argName, bool isForLocalPlayer, string playerUID )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="UIToClient_SetupMenuGladCardRTK"></a>
### UIToClient_SetupMenuGladCardRTK

```
void UIToClient_SetupMenuGladCardRTK( rtk_behavior behavior, string argName, bool isForLocalPlayer, string playerUID, int situation, int presentation )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="ULTIMATE_SET_INDEX"></a>
### ULTIMATE_SET_INDEX

```
const int ULTIMATE_SET_INDEX = eArtifactSetIndex.CELES
```
- kind script; VM SERVER, CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_artifacts.nut`

<a id="UNAPPLIED_STICKER_MODEL"></a>
### UNAPPLIED_STICKER_MODEL

```
const asset UNAPPLIED_STICKER_MODEL = $" "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_stickers.nut`

<a id="UNIVERSAL_MELEE_TO_ARTIFACT_SET_INDEX"></a>
### UNIVERSAL_MELEE_TO_ARTIFACT_SET_INDEX

```
const table< int, int > UNIVERSAL_MELEE_TO_ARTIFACT_SET_INDEX = {
```
- kind script; VM CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UNIVERSAL_STORE_SET_BUNDLE_ORDER"></a>
### UNIVERSAL_STORE_SET_BUNDLE_ORDER

```
const table< int, array< int > > UNIVERSAL_STORE_SET_BUNDLE_ORDER = {
```
- kind script; VM CLIENT, UI; family mp; const; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_AddOnHasMultipleOwnership"></a>
### UniversalMelee_AddOnHasMultipleOwnership

```
bool UniversalMelee_AddOnHasMultipleOwnership( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_AreBaseItemsOwned"></a>
### UniversalMelee_AreBaseItemsOwned

```
bool UniversalMelee_AreBaseItemsOwned( ItemFlavor meleeItem, entity player = null )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetAddonFromSameTheme"></a>
### UniversalMelee_GetAddonFromSameTheme

```
ItemFlavor UniversalMelee_GetAddonFromSameTheme( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetAddons"></a>
### UniversalMelee_GetAddons

```
array<ItemFlavor> UniversalMelee_GetAddons( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetArtifactTheme"></a>
### UniversalMelee_GetArtifactTheme

```
int UniversalMelee_GetArtifactTheme( int theme )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetBaseDeathbox"></a>
### UniversalMelee_GetBaseDeathbox

```
ItemFlavor UniversalMelee_GetBaseDeathbox( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetBaseItems"></a>
### UniversalMelee_GetBaseItems

```
array<ItemFlavor> UniversalMelee_GetBaseItems( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetBaseSkin"></a>
### UniversalMelee_GetBaseSkin

```
ItemFlavor UniversalMelee_GetBaseSkin( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetDeathboxes"></a>
### UniversalMelee_GetDeathboxes

```
array<ItemFlavor> UniversalMelee_GetDeathboxes( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetNumberOfBaseItems"></a>
### UniversalMelee_GetNumberOfBaseItems

```
int UniversalMelee_GetNumberOfBaseItems( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetNumberOfSetItems"></a>
### UniversalMelee_GetNumberOfSetItems

```
int UniversalMelee_GetNumberOfSetItems( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetNumberOfVariants"></a>
### UniversalMelee_GetNumberOfVariants

```
int UniversalMelee_GetNumberOfVariants( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetPreviousSetItem"></a>
### UniversalMelee_GetPreviousSetItem

```
ItemFlavor ornull UniversalMelee_GetPreviousSetItem( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetSetItemIndex"></a>
### UniversalMelee_GetSetItemIndex

```
int UniversalMelee_GetSetItemIndex( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetSetItems"></a>
### UniversalMelee_GetSetItems

```
array< ItemFlavor > UniversalMelee_GetSetItems( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetSkins"></a>
### UniversalMelee_GetSkins

```
array<ItemFlavor> UniversalMelee_GetSkins( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetStoreSetIndex"></a>
### UniversalMelee_GetStoreSetIndex

```
array<int> UniversalMelee_GetStoreSetIndex( int bundleButtonIndex )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetTheme"></a>
### UniversalMelee_GetTheme

```
int UniversalMelee_GetTheme( ItemFlavor meleeSetItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetVariantSetIndex"></a>
### UniversalMelee_GetVariantSetIndex

```
int UniversalMelee_GetVariantSetIndex( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_GetVideo"></a>
### UniversalMelee_GetVideo

```
asset UniversalMelee_GetVideo( ItemFlavor meleeAddon )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_HasAddons"></a>
### UniversalMelee_HasAddons

```
bool UniversalMelee_HasAddons( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_HasPreviousItem"></a>
### UniversalMelee_HasPreviousItem

```
bool UniversalMelee_HasPreviousItem( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_IsAddonActivationEmote"></a>
### UniversalMelee_IsAddonActivationEmote

```
bool UniversalMelee_IsAddonActivationEmote( ItemFlavor item )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_IsBaseItem"></a>
### UniversalMelee_IsBaseItem

```
bool UniversalMelee_IsBaseItem( ItemFlavor meleeSetItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_IsBatTheme"></a>
### UniversalMelee_IsBatTheme

```
bool UniversalMelee_IsBatTheme( int theme )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_IsHookswordTheme"></a>
### UniversalMelee_IsHookswordTheme

```
bool UniversalMelee_IsHookswordTheme( int theme )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_IsKarambitTheme"></a>
### UniversalMelee_IsKarambitTheme

```
bool UniversalMelee_IsKarambitTheme( int theme )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_IsPowerSwordTheme"></a>
### UniversalMelee_IsPowerSwordTheme

```
bool UniversalMelee_IsPowerSwordTheme( int theme )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_IsScepterTheme"></a>
### UniversalMelee_IsScepterTheme

```
bool UniversalMelee_IsScepterTheme( int theme )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UniversalMelee_IsVariantItem"></a>
### UniversalMelee_IsVariantItem

```
bool UniversalMelee_IsVariantItem( ItemFlavor meleeItem )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_universal_melees.nut`

<a id="UpdateActionCount"></a>
### UpdateActionCount

```
void UpdateActionCount( entity player, InputHint inputHint )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_sh_tutorial.gnut`

<a id="UpdateAttackerInfo"></a>
### UpdateAttackerInfo

```
void UpdateAttackerInfo( entity ent, entity attacker, float damage )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="UpdateEntOutOfBoundsStatus"></a>
### UpdateEntOutOfBoundsStatus

```
void UpdateEntOutOfBoundsStatus( entity ent )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="UpdateLastDamageTime"></a>
### UpdateLastDamageTime

```
void UpdateLastDamageTime( entity ent, entity attacker )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="UpdateMatchPINData"></a>
### UpdateMatchPINData

```
void UpdateMatchPINData( string pinKey, string pinValue )
```
- kind script; VM UI; family mp; source `scripts/vscripts/mp/cl_pintelemetry.gnut`

<a id="UpdateNextRespawnTime"></a>
### UpdateNextRespawnTime

```
void UpdateNextRespawnTime( entity player, float time )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="UpdatePersistenceOnDisconnect"></a>
### UpdatePersistenceOnDisconnect

```
void UpdatePersistenceOnDisconnect( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="UpdatePlayerScreenColorCorrection"></a>
### UpdatePlayerScreenColorCorrection

```
void UpdatePlayerScreenColorCorrection( entity player, int statusEffect, int ccID )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gas.gnut`

<a id="UpdatePlayerSkydiveTrailFriendlyEnemyFX"></a>
### UpdatePlayerSkydiveTrailFriendlyEnemyFX

```
void UpdatePlayerSkydiveTrailFriendlyEnemyFX( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_skydive_trails.gnut`

<a id="UpdateRespawnChamberRuis"></a>
### UpdateRespawnChamberRuis

```
void UpdateRespawnChamberRuis( var rui, bool waitingToBeRespawned )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_respawn_beacon.gnut`

<a id="UpdateRuiWithStatTrackerData"></a>
### UpdateRuiWithStatTrackerData

```
void UpdateRuiWithStatTrackerData( var rui, string prefix, EHI playerEHI, ItemFlavor ornull characterOrNull, int trackerIndex, ItemFlavor ornull trackerFlavorOrNull, int ornull overrideDataIntegerOrNull = null, bool isLootCeremony = false )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_gladiator_cards.nut`

<a id="UpgradeSelectionMenu_HandleKeyInput"></a>
### UpgradeSelectionMenu_HandleKeyInput

```
bool UpgradeSelectionMenu_HandleKeyInput( int key )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="UpgradeSelectionMenu_HandleViewInput"></a>
### UpgradeSelectionMenu_HandleViewInput

```
bool UpgradeSelectionMenu_HandleViewInput( float x, float y )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="UpgradeSelectionMenu_Init"></a>
### UpgradeSelectionMenu_Init

```
void UpgradeSelectionMenu_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="UpgradeSelectionMenu_IsActive"></a>
### UpgradeSelectionMenu_IsActive

```
bool UpgradeSelectionMenu_IsActive(  )
```
- kind script; VM CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="UpgradeSelectionMenu_ListenForDamageThread"></a>
### UpgradeSelectionMenu_ListenForDamageThread

```
void UpgradeSelectionMenu_ListenForDamageThread( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="UpgradeSelectionMenu_MockSelection"></a>
### UpgradeSelectionMenu_MockSelection

```
void UpgradeSelectionMenu_MockSelection( int upgradeIndex )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="UpgradeSelectionMenu_Open"></a>
### UpgradeSelectionMenu_Open

```
void UpgradeSelectionMenu_Open(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="UpgradeSelectionMenu_TryClose"></a>
### UpgradeSelectionMenu_TryClose

```
void UpgradeSelectionMenu_TryClose(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="UpgradeSelectionMenu_UpdateChoices"></a>
### UpgradeSelectionMenu_UpdateChoices

```
void UpgradeSelectionMenu_UpdateChoices( entity player )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="Utility_MP_Init"></a>
### Utility_MP_Init

```
void Utility_MP_Init(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_utility_mp.gnut`

<a id="VEND_PANEL"></a>
### VEND_PANEL

```
const string VEND_PANEL = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_rampart_tt.nut`
- VENDING MACHINES-----//

<a id="VEND_SPAWNED_WEAPON"></a>
### VEND_SPAWNED_WEAPON

```
const string VEND_SPAWNED_WEAPON = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_rampart_tt.nut`

<a id="VENDING_MACHINE_CLOSE_CMD"></a>
### VENDING_MACHINE_CLOSE_CMD

```
const string VENDING_MACHINE_CLOSE_CMD = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="VENDING_MACHINE_MOVER_SCRIPTNAME"></a>
### VENDING_MACHINE_MOVER_SCRIPTNAME

```
const string VENDING_MACHINE_MOVER_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="VENDING_MACHINE_SCRIPTNAME"></a>
### VENDING_MACHINE_SCRIPTNAME

```
const string VENDING_MACHINE_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="VendingMachine_CreateSimple"></a>
### VendingMachine_CreateSimple

```
void VendingMachine_CreateSimple( vector location, vector angles = < 0,0,0>, int realm = -1 )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="VendingMachine_LevelInit"></a>
### VendingMachine_LevelInit

```
void VendingMachine_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mp; source `scripts/vscripts/mp/sh_firing_range_vending_machine.nut`

<a id="VERBOSE_SPAWN_DEBUG_PRINTS"></a>
### VERBOSE_SPAWN_DEBUG_PRINTS

```
const bool VERBOSE_SPAWN_DEBUG_PRINTS = false
```
- kind script; VM SERVER; family mp; const; source `scripts/vscripts/mp/spawn.nut`

<a id="VerifyBombardmentWeapon"></a>
### VerifyBombardmentWeapon

```
entity VerifyBombardmentWeapon( entity player, string weaponName )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_bombardment_utility.gnut`

<a id="VFX_MEDBAY_CROSS"></a>
### VFX_MEDBAY_CROSS

```
const string VFX_MEDBAY_CROSS = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="VFX_MEDBAY_CROSS_PULSE"></a>
### VFX_MEDBAY_CROSS_PULSE

```
const string VFX_MEDBAY_CROSS_PULSE = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="VFX_MEDBAY_HEAL_COCKPIT_1P"></a>
### VFX_MEDBAY_HEAL_COCKPIT_1P

```
const string VFX_MEDBAY_HEAL_COCKPIT_1P = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`
- VFX

<a id="VFX_MEDBAY_PLATFORM"></a>
### VFX_MEDBAY_PLATFORM

```
const string VFX_MEDBAY_PLATFORM = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="VFX_MEDBAY_SPARKS"></a>
### VFX_MEDBAY_SPARKS

```
const string VFX_MEDBAY_SPARKS = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_medical_bay.gnut`

<a id="VOID_RING_CAN_FAST_REVIVE"></a>
### VOID_RING_CAN_FAST_REVIVE

```
const bool VOID_RING_CAN_FAST_REVIVE = true
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="VOID_RING_REVIVE_TIME"></a>
### VOID_RING_REVIVE_TIME

```
const float VOID_RING_REVIVE_TIME = 4.5
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="VOID_RING_SELF_REVIVE_TIME"></a>
### VOID_RING_SELF_REVIVE_TIME

```
const float VOID_RING_SELF_REVIVE_TIME = 9
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_bleedout.gnut`

<a id="VR_GroundTroopsDeathCallback"></a>
### VR_GroundTroopsDeathCallback

```
void VR_GroundTroopsDeathCallback( entity guy, var damageInfo )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_vr.nut`

<a id="WaitForDeathCamFadeOrAbort"></a>
### WaitForDeathCamFadeOrAbort

```
void WaitForDeathCamFadeOrAbort( entity player, float deathCamBeforeFadeDuration )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="WaitForDisconnectCompleted"></a>
### WaitForDisconnectCompleted

```
void WaitForDisconnectCompleted( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype_mp.gnut`

<a id="WaitForMusicPackForPlayer"></a>
### WaitForMusicPackForPlayer

```
ItemFlavor WaitForMusicPackForPlayer( entity player )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_music.gnut`

<a id="WaittillGameStateOrHigher"></a>
### WaittillGameStateOrHigher

```
void WaittillGameStateOrHigher( int state )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="WeaponInterruptsCloak"></a>
### WeaponInterruptsCloak

```
bool WeaponInterruptsCloak( entity weapon )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_base_gametype.gnut`

<a id="WHEEL_HEAL_AUTO"></a>
### WHEEL_HEAL_AUTO

```
const int WHEEL_HEAL_AUTO = -1
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="WHEEL_SOUND_ON_DENIED_CRAFTING"></a>
### WHEEL_SOUND_ON_DENIED_CRAFTING

```
const string WHEEL_SOUND_ON_DENIED_CRAFTING = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="WHEEL_SOUND_ON_FOCUS_CRAFTING"></a>
### WHEEL_SOUND_ON_FOCUS_CRAFTING

```
const string WHEEL_SOUND_ON_FOCUS_CRAFTING = " "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_comms_menu.nut`

<a id="WildcardEndorsementPicker_Open"></a>
### WildcardEndorsementPicker_Open

```
void WildcardEndorsementPicker_Open(  )
```
- kind script; VM CLIENT; family mp; source `scripts/vscripts/mp/sh_upgrade_selection_menu.nut`

<a id="WillShowRoundWinningKillReplay"></a>
### WillShowRoundWinningKillReplay

```
bool WillShowRoundWinningKillReplay(  )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/_gamestate_mp.nut`

<a id="WORKBENCH_CLUSTER_AIRDROPPED_SCRIPTNAME"></a>
### WORKBENCH_CLUSTER_AIRDROPPED_SCRIPTNAME

```
const string WORKBENCH_CLUSTER_AIRDROPPED_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="WORKBENCH_CLUSTER_SCRIPTNAME"></a>
### WORKBENCH_CLUSTER_SCRIPTNAME

```
const string WORKBENCH_CLUSTER_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="WORKBENCH_DISPENSER_BEAM_FX"></a>
### WORKBENCH_DISPENSER_BEAM_FX

```
const asset WORKBENCH_DISPENSER_BEAM_FX = $" "
```
- kind script; VM CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="WORKBENCH_SCRIPTNAME"></a>
### WORKBENCH_SCRIPTNAME

```
const string WORKBENCH_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family mp; const; source `scripts/vscripts/mp/sh_crafting.nut`

<a id="Ziprail_GetSkyDiveLauncherForHitEnt"></a>
### Ziprail_GetSkyDiveLauncherForHitEnt

```
entity Ziprail_GetSkyDiveLauncherForHitEnt( entity hitEnt )
```
- kind script; VM SERVER; family mp; source `scripts/vscripts/mp/sh_skydive_launchers.gnut`
