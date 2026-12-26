# S30 script API reference

## Family: skits (130 entries)

<a id="_RemoveNPCFromSkitDirectly"></a>
### _RemoveNPCFromSkitDirectly

```
void _RemoveNPCFromSkitDirectly( entity npc, SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="AddCallback_SpectreShack_V4_OnSkitEnded"></a>
### AddCallback_SpectreShack_V4_OnSkitEnded

```
void AddCallback_SpectreShack_V4_OnSkitEnded( SkitInstance si, void functionref() fr )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="AddCallback_SpectreShack_V4_OnSkitStarted"></a>
### AddCallback_SpectreShack_V4_OnSkitStarted

```
void AddCallback_SpectreShack_V4_OnSkitStarted( SkitInstance si, void functionref() fr )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="ARMORY_DOOR_DESTRUCTION_FX"></a>
### ARMORY_DOOR_DESTRUCTION_FX

```
const asset ARMORY_DOOR_DESTRUCTION_FX = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ARMORY_ELECTRIC_ROOF_CENTER_FX"></a>
### ARMORY_ELECTRIC_ROOF_CENTER_FX

```
const asset ARMORY_ELECTRIC_ROOF_CENTER_FX = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ARMORY_ELECTRIC_ROOF_FX"></a>
### ARMORY_ELECTRIC_ROOF_FX

```
const asset ARMORY_ELECTRIC_ROOF_FX = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ARMORY_ENCOUNTER_DURATION"></a>
### ARMORY_ENCOUNTER_DURATION

```
const float ARMORY_ENCOUNTER_DURATION = 60.0
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="ARMORY_SCREEN_MAIN_ENT"></a>
### ARMORY_SCREEN_MAIN_ENT

```
const int ARMORY_SCREEN_MAIN_ENT = 0
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ARMORY_SCREEN_SIDE1_ENT"></a>
### ARMORY_SCREEN_SIDE1_ENT

```
const int ARMORY_SCREEN_SIDE1_ENT = 1
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ARMORY_SCREEN_SIDE2_ENT"></a>
### ARMORY_SCREEN_SIDE2_ENT

```
const int ARMORY_SCREEN_SIDE2_ENT = 2
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ARMORY_SMART_SCAN_FX"></a>
### ARMORY_SMART_SCAN_FX

```
const asset ARMORY_SMART_SCAN_FX = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ARMORY_TELEPORTER_3P_FX"></a>
### ARMORY_TELEPORTER_3P_FX

```
const asset ARMORY_TELEPORTER_3P_FX = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ARMORY_TOP_PRIZE_VFX"></a>
### ARMORY_TOP_PRIZE_VFX

```
const asset ARMORY_TOP_PRIZE_VFX = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="BroadcastHudSplashToRadius"></a>
### BroadcastHudSplashToRadius

```
void BroadcastHudSplashToRadius( string messageText, string subText, vector origin, float range, float duration )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="BroadcastTestMsg"></a>
### BroadcastTestMsg

```
void BroadcastTestMsg( string messageText, string subText )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="CanSpawnNonCriticalNPC"></a>
### CanSpawnNonCriticalNPC

```
bool CanSpawnNonCriticalNPC(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="Cl_SpectreShack_OnProximityTriggerEnter"></a>
### Cl_SpectreShack_OnProximityTriggerEnter

```
void Cl_SpectreShack_OnProximityTriggerEnter( entity wp )
```
- kind script; VM CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="Cl_SpectreShack_OnProximityTriggerLeave"></a>
### Cl_SpectreShack_OnProximityTriggerLeave

```
void Cl_SpectreShack_OnProximityTriggerLeave( entity wp )
```
- kind script; VM CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="ControlPanel_SpectreShack_OnUse_Server"></a>
### ControlPanel_SpectreShack_OnUse_Server

```
void ControlPanel_SpectreShack_OnUse_Server( SkitInstance si, entity player )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="CONTROLSCREEN_COMBATSTATE_INDEX"></a>
### CONTROLSCREEN_COMBATSTATE_INDEX

```
const int CONTROLSCREEN_COMBATSTATE_INDEX = 6
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="CONTROLSCREEN_EXIT_PROMPT_END"></a>
### CONTROLSCREEN_EXIT_PROMPT_END

```
const int CONTROLSCREEN_EXIT_PROMPT_END = 3
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="CONTROLSCREEN_EXIT_PROMPT_START"></a>
### CONTROLSCREEN_EXIT_PROMPT_START

```
const int CONTROLSCREEN_EXIT_PROMPT_START = 2
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="CONTROLSCREEN_MASTER_STATE_INDEX"></a>
### CONTROLSCREEN_MASTER_STATE_INDEX

```
const int CONTROLSCREEN_MASTER_STATE_INDEX = 4
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="CONTROLSCREEN_SIDESCREEN_INDEX"></a>
### CONTROLSCREEN_SIDESCREEN_INDEX

```
const int CONTROLSCREEN_SIDESCREEN_INDEX = 5
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="CONTROLSCREEN_TEAM_INDEX"></a>
### CONTROLSCREEN_TEAM_INDEX

```
const int CONTROLSCREEN_TEAM_INDEX = 2
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="CONTROLSCREEN_WAVES_CLEARED"></a>
### CONTROLSCREEN_WAVES_CLEARED

```
const int CONTROLSCREEN_WAVES_CLEARED = 3
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="DEV_PrintAllSkits"></a>
### DEV_PrintAllSkits

```
void DEV_PrintAllSkits(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="ePatrolSize"></a>
### ePatrolSize

```
enum ePatrolSize
```
- kind script; VM SERVER; family skits; enum; source `scripts/vscripts/skits/sk_patrol.nut`

```
SOLO = 1
SMALL = 2
MEDIUM = 4
LARGE = 6
HUGE = 8
```

<a id="eSkitAIPriority"></a>
### eSkitAIPriority

```
enum eSkitAIPriority
```
- kind script; VM SERVER; family skits; enum; source `scripts/vscripts/skits/system/_skits.gnut`

```
VERY_LOW
LOW
MEDIUM
HIGH
VERY_HIGH
_count
```

<a id="eSkitLifeState"></a>
### eSkitLifeState

```
enum eSkitLifeState
```
- kind script; VM SERVER; family skits; enum; source `scripts/vscripts/skits/system/_skits.gnut`

```
INVALID = 0
ALLOCATED
RUNNING
SHUTTING_DOWN
SHUT_DOWN
_count
```

<a id="GetFakeNpcType"></a>
### GetFakeNpcType

```
int GetFakeNpcType( entity fakeNpc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="GetRandomDeathAnimForNpcType"></a>
### GetRandomDeathAnimForNpcType

```
string GetRandomDeathAnimForNpcType( int npcType )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="GetRandomIdleAnimForNpcType"></a>
### GetRandomIdleAnimForNpcType

```
string GetRandomIdleAnimForNpcType( int npcType )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="GetSpectreShackSmartLootBinForLoot"></a>
### GetSpectreShackSmartLootBinForLoot

```
entity GetSpectreShackSmartLootBinForLoot( entity lootEnt )
```
- kind script; VM SERVER, CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="HANGING_SPECTRE_STATIC"></a>
### HANGING_SPECTRE_STATIC

```
const asset HANGING_SPECTRE_STATIC = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="HATCH_OPEN_DUST_FX"></a>
### HATCH_OPEN_DUST_FX

```
const asset HATCH_OPEN_DUST_FX = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="HighlightEntsForDuration"></a>
### HighlightEntsForDuration

```
void HighlightEntsForDuration( array<entity> ents, float duration )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="IMC_Armory_EntitiesDidLoad"></a>
### IMC_Armory_EntitiesDidLoad

```
void IMC_Armory_EntitiesDidLoad(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="InitSkit_ShackGarrison"></a>
### InitSkit_ShackGarrison

```
SkitInstance ornull InitSkit_ShackGarrison( ResourceGroup shackGroup )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/sk_squad_shack.nut`

<a id="InitSkit_SpectreShack_V4_Server"></a>
### InitSkit_SpectreShack_V4_Server

```
SkitInstance InitSkit_SpectreShack_V4_Server( entity rootEnt, int skitID )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="IsSpectreShackSmartLootLocked"></a>
### IsSpectreShackSmartLootLocked

```
bool IsSpectreShackSmartLootLocked( entity cargoBin )
```
- kind script; VM SERVER, CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="LaunchSkit_Patrol"></a>
### LaunchSkit_Patrol

```
void LaunchSkit_Patrol( string resource = " " )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/sk_patrol.nut`

<a id="LaunchSkit_SpectreShack_V4"></a>
### LaunchSkit_SpectreShack_V4

```
void LaunchSkit_SpectreShack_V4( SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="MakeFakeNPC"></a>
### MakeFakeNPC

```
entity MakeFakeNPC( int npcType, vector spawnOrigin, vector spawnAngles, int rank = 0 )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="MAX_NPC_COUNT"></a>
### MAX_NPC_COUNT

```
const int MAX_NPC_COUNT = 140
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="MAX_NPC_COUNT_TO_ALLOW_NON_CRITICAL"></a>
### MAX_NPC_COUNT_TO_ALLOW_NON_CRITICAL

```
const int MAX_NPC_COUNT_TO_ALLOW_NON_CRITICAL = 120
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="NPCSquadInfo"></a>
### NPCSquadInfo

```
struct NPCSquadInfo
```
- kind script; VM SERVER; family skits; struct; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

```
array<int> npcTypes
int npcRank
array<InfantrySpawn> spawnPoints
array<ProwlerSpawn> prowlerSpawnPoints
array<entity> spawnTargets
array< table <string, vector> > spawnTableOriginAngles
int spawnCredits
int deathCount
int criticalNPCCredits = -1
array<entity> ents
bool isSpawned
```

<a id="ServerCallback_SpectreShacksUpdateLootBinRarity"></a>
### ServerCallback_SpectreShacksUpdateLootBinRarity

```
void ServerCallback_SpectreShacksUpdateLootBinRarity( entity waypoint, int bin1, int bin2, int bin3, int bin4, int bin5, int bin6, int bin7, int bin8 )
```
- kind script; VM CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="SIG_SKIT_FORCE_SHUTDOWN"></a>
### SIG_SKIT_FORCE_SHUTDOWN

```
const string SIG_SKIT_FORCE_SHUTDOWN = " "
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SIG_SKIT_LAUNCHING"></a>
### SIG_SKIT_LAUNCHING

```
const string SIG_SKIT_LAUNCHING = " "
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SIG_SKIT_SHUTDOWN_COMPLETE"></a>
### SIG_SKIT_SHUTDOWN_COMPLETE

```
const string SIG_SKIT_SHUTDOWN_COMPLETE = " "
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SIG_SKIT_SHUTDOWN_STARTING"></a>
### SIG_SKIT_SHUTDOWN_STARTING

```
const string SIG_SKIT_SHUTDOWN_STARTING = " "
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SIG_ZONEPOPCHANGED"></a>
### SIG_ZONEPOPCHANGED

```
const string SIG_ZONEPOPCHANGED = " "
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SIGNAL_STOP_DEFENDING"></a>
### SIGNAL_STOP_DEFENDING

```
const string SIGNAL_STOP_DEFENDING = " "
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SIGNAL_STOP_HUNTING"></a>
### SIGNAL_STOP_HUNTING

```
const string SIGNAL_STOP_HUNTING = " "
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SIGNAL_STOP_PATHING"></a>
### SIGNAL_STOP_PATHING

```
const string SIGNAL_STOP_PATHING = " "
```
- kind script; VM SERVER; family skits; const; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="Sk_GetSkit"></a>
### Sk_GetSkit

```
SkitInstance ornull Sk_GetSkit( int skitId )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="Sk_KillAllSkits"></a>
### Sk_KillAllSkits

```
void Sk_KillAllSkits(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="Sk_KillSkit"></a>
### Sk_KillSkit

```
void Sk_KillSkit( SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkDebug_AddMessageToDump"></a>
### SkDebug_AddMessageToDump

```
void SkDebug_AddMessageToDump( float time, string funcName, string message )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkDebug_GetDebugLineForSkit"></a>
### SkDebug_GetDebugLineForSkit

```
string SkDebug_GetDebugLineForSkit( SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkDebug_OnGameEndDump"></a>
### SkDebug_OnGameEndDump

```
void SkDebug_OnGameEndDump(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkFlag"></a>
### SkFlag

```
bool SkFlag( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagClear"></a>
### SkFlagClear

```
void SkFlagClear( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagClearDelayed"></a>
### SkFlagClearDelayed

```
void SkFlagClearDelayed( SkitInstance si, string msg, float delay )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagClearEnd"></a>
### SkFlagClearEnd

```
void SkFlagClearEnd( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagClearOnFlag"></a>
### SkFlagClearOnFlag

```
void SkFlagClearOnFlag( SkitInstance si, string flagclear, string flagwait )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagEnd"></a>
### SkFlagEnd

```
void SkFlagEnd( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagExists"></a>
### SkFlagExists

```
bool SkFlagExists( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagInit"></a>
### SkFlagInit

```
void SkFlagInit( SkitInstance si, string msg, bool isSet = false )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagsAll"></a>
### SkFlagsAll

```
bool SkFlagsAll( SkitInstance si, array<string> msgs )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagSet"></a>
### SkFlagSet

```
void SkFlagSet( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagSetDelayed"></a>
### SkFlagSetDelayed

```
void SkFlagSetDelayed( SkitInstance si, string msg, float delay )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagSetOnFlag"></a>
### SkFlagSetOnFlag

```
void SkFlagSetOnFlag( SkitInstance si, string flagset, string flagwait, float delay = 0 )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagToggle"></a>
### SkFlagToggle

```
void SkFlagToggle( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagWait"></a>
### SkFlagWait

```
void SkFlagWait( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagWaitAll"></a>
### SkFlagWaitAll

```
void SkFlagWaitAll( SkitInstance si, ... )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagWaitAny"></a>
### SkFlagWaitAny

```
void SkFlagWaitAny( SkitInstance si, ... )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`
- this function only works in threaded functions

<a id="SkFlagWaitClear"></a>
### SkFlagWaitClear

```
void SkFlagWaitClear( SkitInstance si, string msg )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagWaitClearAll"></a>
### SkFlagWaitClearAll

```
void SkFlagWaitClearAll( SkitInstance si, ... )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagWaitClearAllArray"></a>
### SkFlagWaitClearAllArray

```
void SkFlagWaitClearAllArray( SkitInstance si, array<string> flags )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagWaitClearAny"></a>
### SkFlagWaitClearAny

```
void SkFlagWaitClearAny( SkitInstance si, ... )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagWaitClearWithTimeout"></a>
### SkFlagWaitClearWithTimeout

```
void SkFlagWaitClearWithTimeout( SkitInstance si, string flag, float timeout )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="SkFlagWaitWithTimeout"></a>
### SkFlagWaitWithTimeout

```
void SkFlagWaitWithTimeout( SkitInstance si, string flag, float timeout )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_flags.gnut`

<a id="Skit_AllocInstance"></a>
### Skit_AllocInstance

```
SkitInstance Skit_AllocInstance( void functionref( SkitInstance ) runtimeFunc, void functionref( SkitInstance ) cleanupFunc, int aiPriority = eSkitAIPriority.VERY_HIGH )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="Skit_LaunchInstance"></a>
### Skit_LaunchInstance

```
void Skit_LaunchInstance( SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="Skit_RegisterFunc_OnNPCGarbageCollected"></a>
### Skit_RegisterFunc_OnNPCGarbageCollected

```
void Skit_RegisterFunc_OnNPCGarbageCollected( SkitInstance si, void functionref( SkitInstance, entity ) func )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkitInstance"></a>
### SkitInstance

```
struct SkitInstance
```
- kind script; VM SERVER; family skits; struct; source `scripts/vscripts/skits/system/_skits.gnut`

```
int skitId = -1
int lifeState = 0
string dbg_invokedBy
float dbg_startTime
table localVars
table<string,bool> skitFlags
array<int> zonePopNotifies
void functionref( SkitInstance ) runtimeFunc
void functionref( SkitInstance ) cleanupFunc
void functionref( SkitInstance, entity ) func_onNPCGarbageCollected
vector functionref( SkitInstance ) dbgFunc_GetPos
string functionref( SkitInstance ) dbgFunc_GetHUDDesc
int aiPriority
table<string, var> subThreads
ResourceCollection _gc_resources
array<entity> _gc_npcs
```

<a id="SkitSystem_Init"></a>
### SkitSystem_Init

```
void SkitSystem_Init(  )
```
- kind script; VM SERVER, CLIENT; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkitTestAAA"></a>
### SkitTestAAA

```
void SkitTestAAA( int index )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/sk_squad_shack.nut`

<a id="SkitTestBBB"></a>
### SkitTestBBB

```
void SkitTestBBB(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/sk_squad_shack.nut`

<a id="SkNPC_CanSpawnNonCriticalNPC"></a>
### SkNPC_CanSpawnNonCriticalNPC

```
bool SkNPC_CanSpawnNonCriticalNPC( SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_ChangeNPCPriority"></a>
### SkNPC_ChangeNPCPriority

```
void SkNPC_ChangeNPCPriority( SkitInstance si, entity npc, int newPriority )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_DefendPositionUntilSignal"></a>
### SkNPC_DefendPositionUntilSignal

```
void SkNPC_DefendPositionUntilSignal( entity npc, vector defendPos, float defendRadius, string signalToStopDefending, SkitInstance skitInstance, float arrivalTolerence = 128, float fightRadius = 128 )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_GetSkitNPCs"></a>
### SkNPC_GetSkitNPCs

```
array<entity> SkNPC_GetSkitNPCs( SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_GetSkitSpawningReport"></a>
### SkNPC_GetSkitSpawningReport

```
string SkNPC_GetSkitSpawningReport(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_HuntClosestPlayer"></a>
### SkNPC_HuntClosestPlayer

```
void SkNPC_HuntClosestPlayer( SkitInstance si, entity npc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_HuntClosestPlayerInObjective"></a>
### SkNPC_HuntClosestPlayerInObjective

```
void SkNPC_HuntClosestPlayerInObjective( entity npc, string signalToStopHunting, ObjectiveInstance oi )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_IgnoreAllAndGoToPosToDelete"></a>
### SkNPC_IgnoreAllAndGoToPosToDelete

```
void SkNPC_IgnoreAllAndGoToPosToDelete( entity npc, string signalToStopPathing, ObjectiveInstance oi, vector goalPos )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_InitForGameMode"></a>
### SkNPC_InitForGameMode

```
void SkNPC_InitForGameMode(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_MarkNPCCritical"></a>
### SkNPC_MarkNPCCritical

```
void SkNPC_MarkNPCCritical( SkitInstance si, entity npc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_MarkNPCNonCritical"></a>
### SkNPC_MarkNPCNonCritical

```
void SkNPC_MarkNPCNonCritical( SkitInstance si, entity npc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_RemoveNPCFromSkit"></a>
### SkNPC_RemoveNPCFromSkit

```
void SkNPC_RemoveNPCFromSkit( entity npc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SetToDropCoinsOnDamage"></a>
### SkNPC_SetToDropCoinsOnDamage

```
void SkNPC_SetToDropCoinsOnDamage( entity npc, int coinsWhileAlive, int coinsOnDeath )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SpawnDropPodTroops"></a>
### SkNPC_SpawnDropPodTroops

```
array<entity> SkNPC_SpawnDropPodTroops( SkitInstance si, vector dropPos, array<int> payload )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SpawnNonCriticalNPC"></a>
### SkNPC_SpawnNonCriticalNPC

```
entity ornull SkNPC_SpawnNonCriticalNPC( SkitInstance si, int npcType, vector spawnOrigin, vector spawnAngles )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SpawnNonCriticalNPCWithRank"></a>
### SkNPC_SpawnNonCriticalNPCWithRank

```
entity ornull SkNPC_SpawnNonCriticalNPCWithRank( SkitInstance si, int npcType, vector spawnOrigin, vector spawnAngles, int rank )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SpawnNPC"></a>
### SkNPC_SpawnNPC

```
entity SkNPC_SpawnNPC( SkitInstance si, int npcType, vector spawnOrigin, vector spawnAngles )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SpawnNPCDetailed"></a>
### SkNPC_SpawnNPCDetailed

```
entity SkNPC_SpawnNPCDetailed( SkitInstance si, NpcSpawnInfo infoRaw, bool isCritical )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SpawnNPCWithRank"></a>
### SkNPC_SpawnNPCWithRank

```
entity SkNPC_SpawnNPCWithRank( SkitInstance si, int npcType, vector spawnOrigin, vector spawnAngles, int rank )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SquadAddNPCToSquad"></a>
### SkNPC_SquadAddNPCToSquad

```
void SkNPC_SquadAddNPCToSquad( NPCSquadInfo squad, entity npc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SquadMarkNPCForGC_NoRespawn"></a>
### SkNPC_SquadMarkNPCForGC_NoRespawn

```
void SkNPC_SquadMarkNPCForGC_NoRespawn( entity npc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SquadReleaseAll"></a>
### SkNPC_SquadReleaseAll

```
void SkNPC_SquadReleaseAll( NPCSquadInfo squad )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkNPC_SquadRespawn"></a>
### SkNPC_SquadRespawn

```
array<entity> SkNPC_SquadRespawn( SkitInstance si, NPCSquadInfo squad )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`

<a id="SkRes_FreeResource"></a>
### SkRes_FreeResource

```
void SkRes_FreeResource( ResourceCore core, SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkRes_MarkResourceInUse"></a>
### SkRes_MarkResourceInUse

```
void SkRes_MarkResourceInUse( ResourceCore core, SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkThread_MarkAsNewSubthread"></a>
### SkThread_MarkAsNewSubthread

```
void SkThread_MarkAsNewSubthread( SkitInstance si )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkTools_WatchZonePopulationForThreshold"></a>
### SkTools_WatchZonePopulationForThreshold

```
void SkTools_WatchZonePopulationForThreshold( SkitInstance si, int zoneId, int zonePopThreshold, void functionref( SkitInstance ) arriveFunc, void functionref( SkitInstance ) leaveFunc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SkTools_WatchZonePopulationsForThreshold"></a>
### SkTools_WatchZonePopulationsForThreshold

```
void SkTools_WatchZonePopulationsForThreshold( SkitInstance si, array<int> zoneIds, int zonePopThreshold, void functionref( SkitInstance ) arriveFunc, void functionref( SkitInstance ) leaveFunc )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skits.gnut`

<a id="SPECTRE_SHACK_TELEPORTER_FX"></a>
### SPECTRE_SHACK_TELEPORTER_FX

```
const asset SPECTRE_SHACK_TELEPORTER_FX = $" "
```
- kind script; VM SERVER, CLIENT; family skits; const; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="SpectreShack_ClientToServer_PingSpectreShackFromMap"></a>
### SpectreShack_ClientToServer_PingSpectreShackFromMap

```
void SpectreShack_ClientToServer_PingSpectreShackFromMap( entity player, entity targetEnt )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="SpectreShack_CreateRuiWaypoint"></a>
### SpectreShack_CreateRuiWaypoint

```
entity SpectreShack_CreateRuiWaypoint( vector origin, vector angles )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="SpectreShack_Init"></a>
### SpectreShack_Init

```
void SpectreShack_Init(  )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="SpectreShack_ServerToClient_SetArmoryClientEnt"></a>
### SpectreShack_ServerToClient_SetArmoryClientEnt

```
void SpectreShack_ServerToClient_SetArmoryClientEnt( entity targetEnt )
```
- kind script; VM CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="SpectreShackControl_V4_ClientInit"></a>
### SpectreShackControl_V4_ClientInit

```
void SpectreShackControl_V4_ClientInit( entity cp )
```
- kind script; VM CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`

<a id="SpectreShackLootDefense"></a>
### SpectreShackLootDefense

```
void SpectreShackLootDefense( entity pickup, entity device, entity player )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/spectreshack/_skit_spectreshack_robonightmare.nut`
- this function executes when loba steals something from the shack's smartloot via black market

<a id="SpectreShacks_Bootstrap"></a>
### SpectreShacks_Bootstrap

```
void SpectreShacks_Bootstrap(  )
```
- kind script; VM SERVER, CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="SpectreShacks_MapInit"></a>
### SpectreShacks_MapInit

```
void SpectreShacks_MapInit(  )
```
- kind script; VM SERVER, CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="SpectreShackSpawnPoint_Init"></a>
### SpectreShackSpawnPoint_Init

```
void SpectreShackSpawnPoint_Init( entity spawnPoint, bool isStanding = false )
```
- kind script; VM SERVER, CLIENT; family skits; source `scripts/vscripts/skits/spectreshack/sh_spectreshack_common.gnut`

<a id="TryToReplaceFakeNpcWithReal"></a>
### TryToReplaceFakeNpcWithReal

```
entity ornull TryToReplaceFakeNpcWithReal( entity fakeNpc, SkitInstance skitInstance )
```
- kind script; VM SERVER; family skits; source `scripts/vscripts/skits/system/_skit_npcs.gnut`
