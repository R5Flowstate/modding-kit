# S30 script API reference

## Family: freelance (171 entries)

<a id="AddCallback_OnUpdateTeamCanRespawn"></a>
### AddCallback_OnUpdateTeamCanRespawn

```
void AddCallback_OnUpdateTeamCanRespawn( void functionref( int ) func )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="AddWaypointToObjectiveEntityGroup"></a>
### AddWaypointToObjectiveEntityGroup

```
entity AddWaypointToObjectiveEntityGroup( SkitInstance skitInstance, ObjectiveInstance objInstance, entity objectiveEnt, string waypointGroupName, vector offset = <0, 0, 0> )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="AmmoDrop"></a>
### AmmoDrop

```
array<entity> AmmoDrop( vector origin, string refOrGroup, int count )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="AmmoDropChance"></a>
### AmmoDropChance

```
array<entity> AmmoDropChance( vector origin, string refOrGroup, int count, float chance )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="AnyObjectivePlayerInRange"></a>
### AnyObjectivePlayerInRange

```
bool AnyObjectivePlayerInRange( ObjectiveInstance objInstance, vector origin, float dist )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="BuildCatwalk_StyleOverlook_WithButton"></a>
### BuildCatwalk_StyleOverlook_WithButton

```
entity BuildCatwalk_StyleOverlook_WithButton( vector origin, vector angles, int numCatwalks, int numStairs, string usePrompt1 = "", string usePrompt2 = "", array<entity> cleanup = [] )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="CalcHullCenterForOrigin"></a>
### CalcHullCenterForOrigin

```
vector CalcHullCenterForOrigin( vector origin, int hullType )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="ClearFreelanceDevMenu"></a>
### ClearFreelanceDevMenu

```
void ClearFreelanceDevMenu(  )
```
- kind script; VM UI; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="ClientInit_Freelance"></a>
### ClientInit_Freelance

```
void ClientInit_Freelance(  )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/cl_freelance.nut`

<a id="ClientInit_FreelanceNightRun"></a>
### ClientInit_FreelanceNightRun

```
void ClientInit_FreelanceNightRun(  )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/cl_freelance.nut`

<a id="CommonSpawnInfantryBehavior"></a>
### CommonSpawnInfantryBehavior

```
void CommonSpawnInfantryBehavior( entity npc, vector behaviorOrigin )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="CommonSpawnInitNPC"></a>
### CommonSpawnInitNPC

```
void CommonSpawnInitNPC( entity npc )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="CreateLegendDeathbox"></a>
### CreateLegendDeathbox

```
entity CreateLegendDeathbox( SkitInstance si, vector origin, vector angles, array<string> lootRefs, int character, string flagToSpawn = "" )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="CreateMegaTurretRocket"></a>
### CreateMegaTurretRocket

```
entity CreateMegaTurretRocket( vector origin = <0,0,0>, vector angles = <0,0,0>, bool hasShield = false )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="CreatePVEButton"></a>
### CreatePVEButton

```
entity CreatePVEButton( asset model, vector origin, vector angles, string usePrompt1 = "", string usePrompt2 = "" )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="CreateSkitID"></a>
### CreateSkitID

```
int CreateSkitID(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="CreateTurretShield"></a>
### CreateTurretShield

```
entity CreateTurretShield( entity turret )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="CreateVictoryAirdrop"></a>
### CreateVictoryAirdrop

```
void CreateVictoryAirdrop( vector origin, vector angles, int rewardLevel )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="CreateVictoryAirdropsFromResourceKeyword"></a>
### CreateVictoryAirdropsFromResourceKeyword

```
void CreateVictoryAirdropsFromResourceKeyword( string resouceKeyword, int numberOfAirdrops, ObjectiveInstance objInstance )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="CreateWaypoint_UseObject"></a>
### CreateWaypoint_UseObject

```
void CreateWaypoint_UseObject( entity object, string prompText, asset iconImage, vector offset = <0,0,0> )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="CreditNPCKillToPlayer"></a>
### CreditNPCKillToPlayer

```
void CreditNPCKillToPlayer( entity npc, entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="CreditNPCKillToSquad"></a>
### CreditNPCKillToSquad

```
void CreditNPCKillToSquad( entity npc, int squadID )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="DeactivateButton"></a>
### DeactivateButton

```
void DeactivateButton( entity button )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="DisableAllLinkedResources"></a>
### DisableAllLinkedResources

```
void DisableAllLinkedResources( entity ent )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="DisableAllResourcesByScriptName"></a>
### DisableAllResourcesByScriptName

```
void DisableAllResourcesByScriptName( string scriptName, string scriptGroup = "" )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="DisableAllResourcesByScriptNameWithLinkedEnts"></a>
### DisableAllResourcesByScriptNameWithLinkedEnts

```
void DisableAllResourcesByScriptNameWithLinkedEnts( string scriptName )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="DisableResource"></a>
### DisableResource

```
void DisableResource( entity ent )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="DoFreelanceModeSplashToAll"></a>
### DoFreelanceModeSplashToAll

```
void DoFreelanceModeSplashToAll( int index )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="DoFreelanceModeSplashToAllDelayed"></a>
### DoFreelanceModeSplashToAllDelayed

```
void DoFreelanceModeSplashToAllDelayed( int index, float delay )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="DoFreelanceModeSplashToPlayer"></a>
### DoFreelanceModeSplashToPlayer

```
void DoFreelanceModeSplashToPlayer( entity player, int index )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="DoItYYY"></a>
### DoItYYY

```
void DoItYYY( int siteIdx, int shipIdx, int bigCircleIdx )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="DoModeChangeSplash"></a>
### DoModeChangeSplash

```
void DoModeChangeSplash( float goalTime, string headerText, string subText )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="DropCandy"></a>
### DropCandy

```
void DropCandy( array<int> counts, array<int> rareCounts, vector pos, int flags = 0 )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="DropDownModeInit"></a>
### DropDownModeInit

```
void DropDownModeInit(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode_dropdown.gnut`

<a id="eFreelanceModePhase"></a>
### eFreelanceModePhase

```
enum eFreelanceModePhase
```
- kind script; VM SERVER, CLIENT; family freelance; enum; source `scripts/vscripts/freelance/freelance_mode.gnut`

```
Prologue
Insertion
Exploration
WaitForObjective
GetToTheLZ
NeedTheDropship
GetOnTheDropship
GameOver
_count
```

<a id="eLegendType"></a>
### eLegendType

```
enum eLegendType
```
- kind script; VM SERVER; family freelance; enum; source `scripts/vscripts/freelance/freelance_loot.gnut`

```
CHARACTER_BANGALORE
CHARACTER_BLOODHOUND
CHARACTER_CAUSTIC
CHARACTER_GIBRALTER
CHARACTER_LIFELINE
CHARACTER_MIRAGE
CHARACTER_OCTANE
CHARACTER_PATHFINDER
CHARACTER_WATTSON
CHARACTER_CRYPTO
CHARACTER_REVENANT
CHARACTER_LOBA
```

<a id="eModeSplash"></a>
### eModeSplash

```
enum eModeSplash
```
- kind script; VM SERVER, CLIENT; family freelance; enum; source `scripts/vscripts/freelance/freelance_mode.gnut`

```
Initial
Initial_Zombie
Initial_NightRun
ShadowAbilitiesHint
AllObjectivesCleared
KillGoalInProgress
KillGoalReached
Extraction_Reminder
Extraction_Victory
Extraction_Failed
Failed_RanOutOfTime
CheckpointReached
CheckpointRetriesLeft
CombatHint_MeleeProwlers
CombatHint_ShieldBreaks
CombatHint_GruntFinishers
CombatHint_SnipersHurtRobots
CombatHint_ShotgunsHurtWildlife
_count
```

<a id="EnableAllLinkedResources"></a>
### EnableAllLinkedResources

```
void EnableAllLinkedResources( entity ent )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="EnableAllResourcesByScriptName"></a>
### EnableAllResourcesByScriptName

```
void EnableAllResourcesByScriptName( string scriptName, string scriptGroup = "" )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="EnableAllResourcesByScriptNameWithLinkedEnts"></a>
### EnableAllResourcesByScriptNameWithLinkedEnts

```
void EnableAllResourcesByScriptNameWithLinkedEnts( string scriptName )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="EnableResource"></a>
### EnableResource

```
void EnableResource( entity ent )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="eNPCSpawnFlags"></a>
### eNPCSpawnFlags

```
enum eNPCSpawnFlags
```
- kind script; VM SERVER; family freelance; enum; source `scripts/vscripts/freelance/freelance_npcs.gnut`

```
WITH_HOT_DROP = (1 << 0)
```

<a id="eNpcTeam"></a>
### eNpcTeam

```
enum eNpcTeam
```
- kind script; VM SERVER, CLIENT; family freelance; enum; source `scripts/vscripts/freelance/freelance_npcs.gnut`
- Moved out of server VM so these could work with alliances

```
FRIENDLY = TEAM_NPC_FRIENDLY_TO_PLAYERS
ENRAGED = TEAM_NPC_HOSTILE_TO_ALL
LEGION = 103
WILDLIFE = 104
INFECTED = 105
TICKS = TEAM_TICK
```

<a id="eTeamCanRespawn"></a>
### eTeamCanRespawn

```
enum eTeamCanRespawn
```
- kind script; VM SERVER, CLIENT, UI; family freelance; enum; source `scripts/vscripts/freelance/sh_freelance.nut`

```
YES
NO
NO_BECAUSE_IN_COMBAT
NO_BECAUSE_ENEMIES_NEARBY
NO_BECAUSE_BLEEDOUT_OUT
_count
```

<a id="eVictoryAirdropRewardLevel"></a>
### eVictoryAirdropRewardLevel

```
enum eVictoryAirdropRewardLevel
```
- kind script; VM SERVER; family freelance; enum; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

```
LOW
MEDIUM
HIGH
_count
```

<a id="FlagSetTriggerLeavePlayer"></a>
### FlagSetTriggerLeavePlayer

```
void FlagSetTriggerLeavePlayer( entity trigger, string flag )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="FlagSetTriggerTouchingPlayer"></a>
### FlagSetTriggerTouchingPlayer

```
void FlagSetTriggerTouchingPlayer( entity trigger, string flag )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="FLARE_MOVER_SCRIPTNAME"></a>
### FLARE_MOVER_SCRIPTNAME

```
const string FLARE_MOVER_SCRIPTNAME = " "
```
- kind script; VM SERVER; family freelance; const; source `scripts/vscripts/freelance/sv_flskit_tools.nut`
- Other

<a id="Freelance_GetTeamCanRespawn"></a>
### Freelance_GetTeamCanRespawn

```
int Freelance_GetTeamCanRespawn(  )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="Freelance_GetWaitingToRespawnTextForState"></a>
### Freelance_GetWaitingToRespawnTextForState

```
string Freelance_GetWaitingToRespawnTextForState( int teamCanRespawn )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="Freelance_MissionEnd"></a>
### Freelance_MissionEnd

```
void Freelance_MissionEnd( int teamNumber )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="Freelance_RateSpawnpoints"></a>
### Freelance_RateSpawnpoints

```
void Freelance_RateSpawnpoints( int checkclass, array<entity> spawnpoints, int team, entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="Freelance_RegisterNetworking"></a>
### Freelance_RegisterNetworking

```
void Freelance_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="Freelance_SendTeamCanRespawn"></a>
### Freelance_SendTeamCanRespawn

```
void Freelance_SendTeamCanRespawn( int team, int teamCanRespawnState )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="FreelanceMode_FinalizeMatchDataForPlayer"></a>
### FreelanceMode_FinalizeMatchDataForPlayer

```
void FreelanceMode_FinalizeMatchDataForPlayer( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_GetCurrentPhase"></a>
### FreelanceMode_GetCurrentPhase

```
int FreelanceMode_GetCurrentPhase(  )
```
- kind script; VM SERVER, CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_GetCurrentPhaseStartedTime"></a>
### FreelanceMode_GetCurrentPhaseStartedTime

```
float FreelanceMode_GetCurrentPhaseStartedTime(  )
```
- kind script; VM SERVER, CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_GetIsVictoryForAll"></a>
### FreelanceMode_GetIsVictoryForAll

```
bool FreelanceMode_GetIsVictoryForAll(  )
```
- kind script; VM SERVER, CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_GetStartofMatchActiveQuest"></a>
### FreelanceMode_GetStartofMatchActiveQuest

```
ItemFlavor ornull FreelanceMode_GetStartofMatchActiveQuest(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_GetStartOfMatchActiveQuestMissionIndex"></a>
### FreelanceMode_GetStartOfMatchActiveQuestMissionIndex

```
int FreelanceMode_GetStartOfMatchActiveQuestMissionIndex(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_MarkMissionSuccessForGivenPlayers"></a>
### FreelanceMode_MarkMissionSuccessForGivenPlayers

```
void FreelanceMode_MarkMissionSuccessForGivenPlayers( array<entity> players )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_ModeWait"></a>
### FreelanceMode_ModeWait

```
void FreelanceMode_ModeWait( float duration, array<string> extraWorldSignals )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_PostGame_MarkFirstTimeVictoryForPlayer"></a>
### FreelanceMode_PostGame_MarkFirstTimeVictoryForPlayer

```
void FreelanceMode_PostGame_MarkFirstTimeVictoryForPlayer( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_PostGame_MarkPlayerAsExtracted"></a>
### FreelanceMode_PostGame_MarkPlayerAsExtracted

```
void FreelanceMode_PostGame_MarkPlayerAsExtracted( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_PostGame_QuestMissionMarkSuccess"></a>
### FreelanceMode_PostGame_QuestMissionMarkSuccess

```
void FreelanceMode_PostGame_QuestMissionMarkSuccess(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_RegisterNetworking"></a>
### FreelanceMode_RegisterNetworking

```
void FreelanceMode_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SetCommentaryDisables"></a>
### FreelanceMode_SetCommentaryDisables

```
void FreelanceMode_SetCommentaryDisables(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SetCurrentPhase"></a>
### FreelanceMode_SetCurrentPhase

```
void FreelanceMode_SetCurrentPhase( int modePhase, float goalTime )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SetIsVictoryForAll"></a>
### FreelanceMode_SetIsVictoryForAll

```
void FreelanceMode_SetIsVictoryForAll( bool isVictoryForAll )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SharedInit"></a>
### FreelanceMode_SharedInit

```
void FreelanceMode_SharedInit(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_Signal"></a>
### FreelanceMode_Signal

```
void FreelanceMode_Signal( string worldSignal )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SignalEndingDropshipArrival"></a>
### FreelanceMode_SignalEndingDropshipArrival

```
void FreelanceMode_SignalEndingDropshipArrival(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SignalEndingStart"></a>
### FreelanceMode_SignalEndingStart

```
void FreelanceMode_SignalEndingStart(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SignalMainTimerStop"></a>
### FreelanceMode_SignalMainTimerStop

```
void FreelanceMode_SignalMainTimerStop(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SignalWhenObjectiveCompletes"></a>
### FreelanceMode_SignalWhenObjectiveCompletes

```
void FreelanceMode_SignalWhenObjectiveCompletes( ObjectiveInstance oi, string signal )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_SpawnExtractionDropship"></a>
### FreelanceMode_SpawnExtractionDropship

```
entity FreelanceMode_SpawnExtractionDropship( vector origin, vector angles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_StartTeamInsertionThread_Dropoff"></a>
### FreelanceMode_StartTeamInsertionThread_Dropoff

```
void FreelanceMode_StartTeamInsertionThread_Dropoff( int team, vector insertOrigin, vector insertAngles, vector viewAngles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceMode_StartTeamInsertionThread_Skydive"></a>
### FreelanceMode_StartTeamInsertionThread_Skydive

```
void FreelanceMode_StartTeamInsertionThread_Skydive( int team, vector insertOrigin, vector insertAngles, vector viewAngles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceNightrun_SharedInit"></a>
### FreelanceNightrun_SharedInit

```
void FreelanceNightrun_SharedInit(  )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="FreelanceNPCs_Init"></a>
### FreelanceNPCs_Init

```
void FreelanceNPCs_Init(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="GetAdditionalLootRefsForLootSpawn"></a>
### GetAdditionalLootRefsForLootSpawn

```
array<string> GetAdditionalLootRefsForLootSpawn( LootSpawn lootSpawn, int maxAttachments = -1 )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="GetAllResourcesByScriptName"></a>
### GetAllResourcesByScriptName

```
array <entity> GetAllResourcesByScriptName( string scriptName, string scriptGroup = "" )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="GetAttachmentLootRefForWeapon"></a>
### GetAttachmentLootRefForWeapon

```
string GetAttachmentLootRefForWeapon( int attachmentType, string weaponRef, int lootLevel )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="GetExtractionAreaForPreview"></a>
### GetExtractionAreaForPreview

```
Cylinder GetExtractionAreaForPreview(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="GetLootRefFromModelName"></a>
### GetLootRefFromModelName

```
string GetLootRefFromModelName( asset modelAsset, int lootLevel = 0, string targetedLootRef = "" )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="GetNearbyPlayers"></a>
### GetNearbyPlayers

```
array<entity> GetNearbyPlayers( vector pos, float maxDist )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="GetPlayersWithBaitLauncher"></a>
### GetPlayersWithBaitLauncher

```
array<entity> GetPlayersWithBaitLauncher( ObjectiveInstance objInstance, bool mustBeEquipped = false )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="GetPlayersWithoutBaitLauncher"></a>
### GetPlayersWithoutBaitLauncher

```
array<entity> GetPlayersWithoutBaitLauncher( ObjectiveInstance objInstance )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="GetRandomCreatureType"></a>
### GetRandomCreatureType

```
int GetRandomCreatureType(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="GetSquadIDFromTeam"></a>
### GetSquadIDFromTeam

```
int GetSquadIDFromTeam( int team )
```
- kind script; VM SERVER, CLIENT, UI; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="GetTeamFromSquadID"></a>
### GetTeamFromSquadID

```
int GetTeamFromSquadID( int squad )
```
- kind script; VM SERVER, CLIENT, UI; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="GetWeaponAttachmentTypeFromString"></a>
### GetWeaponAttachmentTypeFromString

```
int GetWeaponAttachmentTypeFromString( string ref )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="GiveSimplePVELoadout"></a>
### GiveSimplePVELoadout

```
void GiveSimplePVELoadout( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="GiveSpawnLoadout"></a>
### GiveSpawnLoadout

```
void GiveSpawnLoadout( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="IsProtectedPveEntity"></a>
### IsProtectedPveEntity

```
bool IsProtectedPveEntity( entity ent )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="LaunchFlare"></a>
### LaunchFlare

```
void LaunchFlare( SkitInstance si, vector origin )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="LOOTCACHE_BEACON_FX"></a>
### LOOTCACHE_BEACON_FX

```
const asset LOOTCACHE_BEACON_FX = $" "
```
- kind script; VM SERVER, CLIENT; family freelance; const; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="LootDrop"></a>
### LootDrop

```
array<entity> LootDrop( vector origin, string refOrGroup )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="LootDropChance"></a>
### LootDropChance

```
array<entity> LootDropChance( vector origin, string refOrGroup, float chance )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="MAX_SQUADS"></a>
### MAX_SQUADS

```
const int MAX_SQUADS = 4
```
- kind script; VM SERVER, CLIENT, UI; family freelance; const; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="MissionCheckpoints_AddGlobalRespawnPoint"></a>
### MissionCheckpoints_AddGlobalRespawnPoint

```
void MissionCheckpoints_AddGlobalRespawnPoint( vector origin, vector angles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/mission_checkpoints.gnut`

<a id="MissionCheckpoints_GetRespawnsLeftForPlayer"></a>
### MissionCheckpoints_GetRespawnsLeftForPlayer

```
int MissionCheckpoints_GetRespawnsLeftForPlayer( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/mission_checkpoints.gnut`

<a id="MissionCheckpoints_Init"></a>
### MissionCheckpoints_Init

```
void MissionCheckpoints_Init(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/mission_checkpoints.gnut`

<a id="MissionCheckpoints_RegisterNetworking"></a>
### MissionCheckpoints_RegisterNetworking

```
void MissionCheckpoints_RegisterNetworking(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/mission_checkpoints.gnut`

<a id="MissionCheckpoints_SetGlobalRespawnPoint"></a>
### MissionCheckpoints_SetGlobalRespawnPoint

```
void MissionCheckpoints_SetGlobalRespawnPoint( string debugReason, vector origin, vector angles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/mission_checkpoints.gnut`

<a id="MissionCheckpoints_SetGlobalRespawnPointDeathfieldFailsafe"></a>
### MissionCheckpoints_SetGlobalRespawnPointDeathfieldFailsafe

```
void MissionCheckpoints_SetGlobalRespawnPointDeathfieldFailsafe( vector origin, vector angles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/mission_checkpoints.gnut`

<a id="MissionCheckpoints_SetRespawnsLeftForPlayer"></a>
### MissionCheckpoints_SetRespawnsLeftForPlayer

```
void MissionCheckpoints_SetRespawnsLeftForPlayer( entity player, int count )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/mission_checkpoints.gnut`

<a id="MissionCheckpoints_TrySetGlobalRespawnPointFromPOI"></a>
### MissionCheckpoints_TrySetGlobalRespawnPointFromPOI

```
void MissionCheckpoints_TrySetGlobalRespawnPointFromPOI( string debugString, PointOfInterest poi )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/mission_checkpoints.gnut`

<a id="NPCInvulnerableTillFlagOrPlayerDamage"></a>
### NPCInvulnerableTillFlagOrPlayerDamage

```
void NPCInvulnerableTillFlagOrPlayerDamage( entity npc, SkitInstance skitInstance, string flag )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="NPCs_GetLastTimePlayerSpotted"></a>
### NPCs_GetLastTimePlayerSpotted

```
float NPCs_GetLastTimePlayerSpotted( entity player )
```
- kind script; VM SERVER, CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="NPCs_RegisterNetworking"></a>
### NPCs_RegisterNetworking

```
void NPCs_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="NpcShadowDeath"></a>
### NpcShadowDeath

```
void NpcShadowDeath( entity npc )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="NpcSpawnInfo"></a>
### NpcSpawnInfo

```
struct NpcSpawnInfo
```
- kind script; VM SERVER; family freelance; struct; source `scripts/vscripts/freelance/freelance_npcs.gnut`

```
int npcType = -1
int npcRank = 0
int npcSpawnFlags
int npcTeamOverride = -1
vector spawnOrigin
vector spawnAngles
```

<a id="ObjectivePlayersCanSeePos"></a>
### ObjectivePlayersCanSeePos

```
bool ObjectivePlayersCanSeePos( ObjectiveInstance objInstance, vector pos )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PlayerHasAnyInventory"></a>
### PlayerHasAnyInventory

```
bool PlayerHasAnyInventory( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="PlayerHasBaitLauncherEquipped"></a>
### PlayerHasBaitLauncherEquipped

```
bool PlayerHasBaitLauncherEquipped( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PlayerHasBaitLauncherUnequipped"></a>
### PlayerHasBaitLauncherUnequipped

```
bool PlayerHasBaitLauncherUnequipped( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PlayRespawnedFX"></a>
### PlayRespawnedFX

```
void PlayRespawnedFX( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="PopulateFreelanceDevMenu"></a>
### PopulateFreelanceDevMenu

```
void PopulateFreelanceDevMenu(  )
```
- kind script; VM UI; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="PrintAttackerHistoryForNPC"></a>
### PrintAttackerHistoryForNPC

```
void PrintAttackerHistoryForNPC( entity npc )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="PROTO_SpawnObjectiveReward"></a>
### PROTO_SpawnObjectiveReward

```
void PROTO_SpawnObjectiveReward( ObjectiveInstance objInstance, int amount, vector origin )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PVE_CommonPlayerRespawn"></a>
### PVE_CommonPlayerRespawn

```
void PVE_CommonPlayerRespawn( entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="PVE_CreateLootBin"></a>
### PVE_CreateLootBin

```
entity PVE_CreateLootBin( vector origin, vector angles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PVE_CreateLootBox"></a>
### PVE_CreateLootBox

```
entity PVE_CreateLootBox( vector origin, vector angles, array<string> lootRefs )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PVE_CreateTeamLootBox"></a>
### PVE_CreateTeamLootBox

```
entity PVE_CreateTeamLootBox( vector origin, vector angles, table<entity,array<LootData> > loot )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PVE_DestroyLootBox"></a>
### PVE_DestroyLootBox

```
void PVE_DestroyLootBox( entity base )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PVE_TestDropPod"></a>
### PVE_TestDropPod

```
array<entity> PVE_TestDropPod( vector dropPos, int npcType, int spawnCount, int rank = 0 )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="PVE_ThrowLootBox"></a>
### PVE_ThrowLootBox

```
void PVE_ThrowLootBox( entity box, vector vel = <0,0,200> )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="PveBlockerDisable"></a>
### PveBlockerDisable

```
void PveBlockerDisable( entity blocker )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="PveBlockerDisableByName"></a>
### PveBlockerDisableByName

```
void PveBlockerDisableByName( string scriptNoteworthy )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="PveBlockerEnable"></a>
### PveBlockerEnable

```
void PveBlockerEnable( entity blocker )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="PveBlockerEnableByName"></a>
### PveBlockerEnableByName

```
void PveBlockerEnableByName( string scriptNoteworthy )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="PveBlockersGetByScriptNoteworthy"></a>
### PveBlockersGetByScriptNoteworthy

```
array <entity> PveBlockersGetByScriptNoteworthy( string scriptNoteworthy )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="PVELoot_InitForGameMode"></a>
### PVELoot_InitForGameMode

```
void PVELoot_InitForGameMode(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="QuestS05EndInit"></a>
### QuestS05EndInit

```
void QuestS05EndInit(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode_s05_end.gnut`

<a id="ReactivateButton"></a>
### ReactivateButton

```
void ReactivateButton( entity button )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="RegisterAmbientSkitStartupFunc"></a>
### RegisterAmbientSkitStartupFunc

```
void RegisterAmbientSkitStartupFunc( void functionref() func )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="RollAmmoDropsForPlayer"></a>
### RollAmmoDropsForPlayer

```
void RollAmmoDropsForPlayer( vector org, float chance, entity player )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_loot.gnut`

<a id="RollRandomLootForTieredChest"></a>
### RollRandomLootForTieredChest

```
array<string> RollRandomLootForTieredChest( int maxTier, int resultCount )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="SCB_DoFreelanceModeSplash"></a>
### SCB_DoFreelanceModeSplash

```
void SCB_DoFreelanceModeSplash( int idx )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SCB_UpdateTeamCanRespawn"></a>
### SCB_UpdateTeamCanRespawn

```
void SCB_UpdateTeamCanRespawn( int teamCanRespawnState )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="ServerCallback_Freelance_OnPlayerConnected"></a>
### ServerCallback_Freelance_OnPlayerConnected

```
void ServerCallback_Freelance_OnPlayerConnected(  )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/cl_freelance.nut`

<a id="ServerInit_Freelance"></a>
### ServerInit_Freelance

```
void ServerInit_Freelance(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="SharedInit_Freelance"></a>
### SharedInit_Freelance

```
void SharedInit_Freelance(  )
```
- kind script; VM SERVER, CLIENT; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="SharedInit_FreelanceNightRun"></a>
### SharedInit_FreelanceNightRun

```
void SharedInit_FreelanceNightRun(  )
```
- kind script; VM CLIENT; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="ShipLandThink"></a>
### ShipLandThink

```
void ShipLandThink( array<entity> cleanup, entity ship, array<entity> guys = [], float delay = 0, float y = 0 )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="ShipTakeoffThink"></a>
### ShipTakeoffThink

```
void ShipTakeoffThink( entity ship, array<entity> guys = [], float delay = 0, float y = 0 )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="SIDEQUEST_MAP_ICON"></a>
### SIDEQUEST_MAP_ICON

```
const asset SIDEQUEST_MAP_ICON = $" "
```
- kind script; VM SERVER, CLIENT; family freelance; const; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SIG_MODE_EVERYONE_IS_ON_BOARD_THE_EXTRACTION"></a>
### SIG_MODE_EVERYONE_IS_ON_BOARD_THE_EXTRACTION

```
const string SIG_MODE_EVERYONE_IS_ON_BOARD_THE_EXTRACTION = " "
```
- kind script; VM SERVER; family freelance; const; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SIG_MODE_EXTRACTION_GO_NOW"></a>
### SIG_MODE_EXTRACTION_GO_NOW

```
const string SIG_MODE_EXTRACTION_GO_NOW = " "
```
- kind script; VM SERVER; family freelance; const; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SIG_MODE_JUMP_AHEAD"></a>
### SIG_MODE_JUMP_AHEAD

```
const string SIG_MODE_JUMP_AHEAD = " "
```
- kind script; VM SERVER; family freelance; const; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SIG_MODE_START_ENDING_DROPSHIP"></a>
### SIG_MODE_START_ENDING_DROPSHIP

```
const string SIG_MODE_START_ENDING_DROPSHIP = " "
```
- kind script; VM SERVER; family freelance; const; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SIG_MODE_START_ENDING_TIMER"></a>
### SIG_MODE_START_ENDING_TIMER

```
const string SIG_MODE_START_ENDING_TIMER = " "
```
- kind script; VM SERVER; family freelance; const; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SIG_MODE_STOP_MAIN_TIMER"></a>
### SIG_MODE_STOP_MAIN_TIMER

```
const string SIG_MODE_STOP_MAIN_TIMER = " "
```
- kind script; VM SERVER; family freelance; const; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SpawnNPC"></a>
### SpawnNPC

```
entity SpawnNPC( int npcType, vector spawnOrigin, vector spawnAngles, int rank = 0 )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="SpawnNPCDetailed"></a>
### SpawnNPCDetailed

```
entity SpawnNPCDetailed( NpcSpawnInfo infoRaw )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_npcs.gnut`

<a id="SpawnRadiusTrigger"></a>
### SpawnRadiusTrigger

```
entity SpawnRadiusTrigger( vector origin, float radius, float aboveHight = 256, float belowHeight = 0 )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="SpawnSafeZone"></a>
### SpawnSafeZone

```
entity SpawnSafeZone( vector origin, float radius )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/freelance_mode.gnut`

<a id="SpawnSimpleSidequestRewards"></a>
### SpawnSimpleSidequestRewards

```
void SpawnSimpleSidequestRewards( vector origin, vector angles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="SpawnSkitNPC_DropPod"></a>
### SpawnSkitNPC_DropPod

```
void SpawnSkitNPC_DropPod( SkitInstance si, vector origin, vector angles, array<int> npcTypes, int criticalCount = -1, bool dissolveAfterDisembark = true, array<entity> returnedNpcsArray = [] )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_flskit_tools.nut`

<a id="SquadHUDTracker_Create"></a>
### SquadHUDTracker_Create

```
entity SquadHUDTracker_Create( float revealTime )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="SquadHUDTracker_UpdateSquadProgress"></a>
### SquadHUDTracker_UpdateSquadProgress

```
void SquadHUDTracker_UpdateSquadProgress( entity wp, int squad, float progress )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sh_freelance.nut`

<a id="TeamSpawn_GetKeepInventoryOnRespawn"></a>
### TeamSpawn_GetKeepInventoryOnRespawn

```
bool TeamSpawn_GetKeepInventoryOnRespawn(  )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="TeamSpawn_MarkTeamAsFinishedWithMatchForVictory"></a>
### TeamSpawn_MarkTeamAsFinishedWithMatchForVictory

```
void TeamSpawn_MarkTeamAsFinishedWithMatchForVictory( int teamNumber )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="TeamSpawn_SetFallbackSpawnpointForTeam"></a>
### TeamSpawn_SetFallbackSpawnpointForTeam

```
void TeamSpawn_SetFallbackSpawnpointForTeam( int teamNum, vector spawnOrigin, vector spawnAngles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="TeamSpawn_SetForcedSpawnpointForTeam"></a>
### TeamSpawn_SetForcedSpawnpointForTeam

```
void TeamSpawn_SetForcedSpawnpointForTeam( int teamNum, vector spawnOrigin, vector spawnAngles )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="TeamSpawn_SetKeepInventoryOnRespawn"></a>
### TeamSpawn_SetKeepInventoryOnRespawn

```
void TeamSpawn_SetKeepInventoryOnRespawn( bool isEnabled, string debugReason )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="TeamSpawn_SetSpawnOnTeammates"></a>
### TeamSpawn_SetSpawnOnTeammates

```
void TeamSpawn_SetSpawnOnTeammates( bool isEnabled, string debugReason )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="TeamSpawn_SetStartSpawnCustom"></a>
### TeamSpawn_SetStartSpawnCustom

```
void TeamSpawn_SetStartSpawnCustom( void functionref( int ) func, string debugReason )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="TeamSpawn_SetStartSpawnDisabled"></a>
### TeamSpawn_SetStartSpawnDisabled

```
void TeamSpawn_SetStartSpawnDisabled( string debugReason )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`

<a id="TeamSpawn_SetTeamWipe"></a>
### TeamSpawn_SetTeamWipe

```
void TeamSpawn_SetTeamWipe( bool isEnabled, string debugReason )
```
- kind script; VM SERVER; family freelance; source `scripts/vscripts/freelance/sv_freelance.nut`
