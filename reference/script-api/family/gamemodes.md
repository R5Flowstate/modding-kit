# S30 script API reference

## Family: gamemodes (2618 entries)

<a id="_1v1FileStruct"></a>
### _1v1FileStruct

```
struct _1v1FileStruct
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

```
int state = 0
float waitingRoomRadius = 600
float season_kd_weight
float current_kd_weight
float SBMM_kd_difference
table <int, QueuedPlayer > waitingQueue = {}
table< int, MatchGroup > playerMatchMap = {}
table< int, MatchGroup > activeMatches = {}
table< int, bool > restingPlayers = {}
bool APlayerHasMessage = false
array< ChallengesStruct > allChallenges
table< int, entity > acceptedChallenges
table< string, float > chalLastSent
bool bRestEnabled = false
bool restingNotifyPending = false
array< bool > realmSlots
float realmLowNextLog = 0.0
bool realmExhaustedLogged = false
table< int, int > spectatorRealm = {}
table< int, int > playerLastSpawnGroup = {}
array< string > Weapons
array< string > WeaponsSecondary
array< string > LongRangeWeapons
array< string > LongRangeWeaponsSecondary
LocPair WaitingRoom
entity waitingRoomStartSpawn
bool waitingRoomSpawnsInstalled = false
int hazardBlockLogCount = 0
float restGrace
vector notificationPanel_Coordinates
vector notificationPanel_Angles
bool matchmakingPending = false
bool matchmakingReady = false
float lastMatchmakingTime = 0
float MATCHMAKING_COOLDOWN = 0.15
table< int, bool > scoreboardOpenClients = {}
table< int, int > scoreboardNameFp = {}
table< int, int > scoreboardCardFp = {}
table< int, int > scoreboardSyncSeq = {}
table< int, float > scoreboardResyncTime = {}
table< int, array<int> > scoreboardCardGuids = {}
table< int, float > scoreboardCardGuidsAt = {}
array<int> sbHashes
array<int> sbN1s
array<int> sbN2s
array<int> sbN3s
array<int> sbN4s
array<int> sbKdPing
array<int> sbDmgFlags
array<int> sbSlots
array<int> sbCards
array<int> sbHandles
table< entity, bool > triggerExemptPlayers
array<string> duelLog
int currentRound = 1
string lastChampionUID = ""
array<string> blacklistedWeapons
array<string> blacklistedAbilities
table< string, int > e1v1StateNameToIntMap = {}
table< int, string > e1v1StateIDToNameMap = {}
```

<a id="_1v1SettingsStruct"></a>
### _1v1SettingsStruct

```
struct _1v1SettingsStruct
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

```
array<string> hostSetAttachments
array<string> Weapons = []
int ibmm_wait_limit = 30
float default_ibmm_wait = 0
bool enableChallenges = false
int groupID = INITIAL_GROUP_ID
bool bGiveSameRandomLegendToBothPlayers = false
bool bAllowLegend = false
bool bAllowAbilities = false
bool bChallengeLegends = false
float challengeLegendPickTime = 10.0
bool bChalServerMsg = false
bool bEnableStreaks = true
bool customWeaponsChallengeOnly = false
bool isScenariosMode
float roundTime
bool bAllowWeaponsMenu
int playerMaxFightDistance = DEFAULT_MAX_FIGHT_DISTANCE
int give_weapon_stack_count_amount
bool player_collision_enabled
bool player_rest_collision_enabled
bool allow_legend_select
bool enableHelmets
bool giveSkinsWeapons
bool enableCosmetics
bool bNoPrimary
bool bNoSecondary
bool bNoPrimaryLongrange
bool bNoSecondaryLongrange
float matchFoundDelay = 0.2
```

<a id="__HighPingCheck"></a>
### __HighPingCheck

```
void __HighPingCheck( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- scripts_old / FSDM high-ping gate (shared by 1v1 spawn path).

<a id="__InitAdmins"></a>
### __InitAdmins

```
void __InitAdmins(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Read from the playlist directly: every mode checks IsAdmin, not only the ones that load the Flowstate settings block.

<a id="_Classic_Movement"></a>
### _Classic_Movement

```
void _Classic_Movement( entity ent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`

<a id="_Classic_Movement_ABH"></a>
### _Classic_Movement_ABH

```
void _Classic_Movement_ABH( entity clientPlayer )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`

<a id="_CleanupPlayerEntities"></a>
### _CleanupPlayerEntities

```
void _CleanupPlayerEntities( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="_CreateMatchFromPair"></a>
### _CreateMatchFromPair

```
bool _CreateMatchFromPair( MatchGroup newGroup )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- Returns true only after realm claimed + RegisterSoloGroup succeeds. Caller must not Signal MatchFound / Respawn / GiveWeapons on false.

<a id="_decideLegend"></a>
### _decideLegend

```
void _decideLegend( MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="_Gamemode1v1Standalone_Init"></a>
### _Gamemode1v1Standalone_Init

```
void _Gamemode1v1Standalone_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- Standalone entry point - provides DM infrastructure for 1v1 mode

<a id="_GamemodeInstagib_Init"></a>
### _GamemodeInstagib_Init

```
void _GamemodeInstagib_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/_gamemode_instagib.nut`

<a id="_GetSquadRank"></a>
### _GetSquadRank

```
int _GetSquadRank( EncodedEHandle playerEncodedEHandle )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="_MG_Convert_Sec_to_Time"></a>
### _MG_Convert_Sec_to_Time

```
string _MG_Convert_Sec_to_Time( int totalSeconds, bool showH = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`

<a id="_MG_OnPlayerConnected"></a>
### _MG_OnPlayerConnected

```
void _MG_OnPlayerConnected( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`

<a id="_MG_Spectate"></a>
### _MG_Spectate

```
void _MG_Spectate( entity player, array < string > name )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`

<a id="_SendMatchRecaps"></a>
### _SendMatchRecaps

```
void _SendMatchRecaps( MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="AddCalculateFrontlineCallback"></a>
### AddCalculateFrontlineCallback

```
void AddCalculateFrontlineCallback( void functionref( int ) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_frontline.gnut`

<a id="AddCallback_LoadoutSelection_OnLoadoutMenuClosed"></a>
### AddCallback_LoadoutSelection_OnLoadoutMenuClosed

```
void AddCallback_LoadoutSelection_OnLoadoutMenuClosed( void functionref( entity ) func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Trigger a callback function when the loadout menu is closed so the menus know to update the text

<a id="AddCallback_LoadoutSelection_OnLoadoutSelected"></a>
### AddCallback_LoadoutSelection_OnLoadoutSelected

```
void AddCallback_LoadoutSelection_OnLoadoutSelected( void functionref( entity ) func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Trigger a callback function when a loadout has been selected from the loadout menu

<a id="AddCallback_LoadoutSelection_OnLoadoutUpdated"></a>
### AddCallback_LoadoutSelection_OnLoadoutUpdated

```
void AddCallback_LoadoutSelection_OnLoadoutUpdated( void functionref( entity ) func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Trigger a callback function when loadouts get populated or updated so the menus know to update the text

<a id="AddCallback_OnIntroPodiumCharacterModelSpawned"></a>
### AddCallback_OnIntroPodiumCharacterModelSpawned

```
void AddCallback_OnIntroPodiumCharacterModelSpawned( void functionref( entity, ItemFlavor, int ) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="AddCallback_OnSquadEliminated"></a>
### AddCallback_OnSquadEliminated

```
void AddCallback_OnSquadEliminated( void functionref( int ) callbackFunc )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="AddCallback_OnSquadMuteChanged"></a>
### AddCallback_OnSquadMuteChanged

```
void AddCallback_OnSquadMuteChanged( void functionref() cb )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="AddCallback_OnTdmStateEnter_InProgress"></a>
### AddCallback_OnTdmStateEnter_InProgress

```
void AddCallback_OnTdmStateEnter_InProgress( void functionref() callbackFunc )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="AddCallback_OnUpdateShowButtonHints"></a>
### AddCallback_OnUpdateShowButtonHints

```
void AddCallback_OnUpdateShowButtonHints( void functionref( bool ) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="AddCallback_OnVictoryCharacterModelSpawned"></a>
### AddCallback_OnVictoryCharacterModelSpawned

```
void AddCallback_OnVictoryCharacterModelSpawned( void functionref( entity, ItemFlavor, int ) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="AddCallback_PlayerPressedInventory"></a>
### AddCallback_PlayerPressedInventory

```
void AddCallback_PlayerPressedInventory( bool functionref(entity) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="AddCallback_ShouldRunCharacterSelection"></a>
### AddCallback_ShouldRunCharacterSelection

```
void AddCallback_ShouldRunCharacterSelection( bool functionref() func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="AddCallback_SpawnsPostInit"></a>
### AddCallback_SpawnsPostInit

```
void AddCallback_SpawnsPostInit( LocPairData functionref() callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="AddCallback_SpawnsSettings"></a>
### AddCallback_SpawnsSettings

```
void AddCallback_SpawnsSettings( void functionref() callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="AddEntityCallback_OnPlayerGamestateChange_1v1"></a>
### AddEntityCallback_OnPlayerGamestateChange_1v1

```
void AddEntityCallback_OnPlayerGamestateChange_1v1( entity player, void functionref( entity player, int state ) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="AfkThread_PlayerMoved"></a>
### AfkThread_PlayerMoved

```
void AfkThread_PlayerMoved( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_antiafk.nut`

<a id="AIMT_ABILITIES_INFINITE"></a>
### AIMT_ABILITIES_INFINITE

```
const int AIMT_ABILITIES_INFINITE = 2
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AIMT_ABILITIES_OFF"></a>
### AIMT_ABILITIES_OFF

```
const int AIMT_ABILITIES_OFF = 0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`
- AimTPlayerDef.abilities

<a id="AIMT_ABILITIES_ON"></a>
### AIMT_ABILITIES_ON

```
const int AIMT_ABILITIES_ON = 1
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AIMT_ADAPT_GOAL_ACCURACY"></a>
### AIMT_ADAPT_GOAL_ACCURACY

```
const int AIMT_ADAPT_GOAL_ACCURACY = 0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`
- AimTAdaptiveDef.goal

<a id="AIMT_ADAPT_GOAL_DAMAGE_EFF"></a>
### AIMT_ADAPT_GOAL_DAMAGE_EFF

```
const int AIMT_ADAPT_GOAL_DAMAGE_EFF = 1
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AIMT_ADAPT_GOAL_KPS"></a>
### AIMT_ADAPT_GOAL_KPS

```
const int AIMT_ADAPT_GOAL_KPS = 2
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimT_B64Decode"></a>
### AimT_B64Decode

```
string AimT_B64Decode( string text )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`
- Returns "" on any malformed input; callers treat that as a rejected code.

<a id="AimT_B64Encode"></a>
### AimT_B64Encode

```
string AimT_B64Encode( string text )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_Bench_Command"></a>
### AimT_Bench_Command

```
void AimT_Bench_Command( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

<a id="AimT_Bench_Init"></a>
### AimT_Bench_Init

```
void AimT_Bench_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

<a id="AimT_Bench_Parse"></a>
### AimT_Bench_Parse

```
AimTBenchResult AimT_Bench_Parse( string text )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`
- r5bm 1 [Benchmark] name, author, description, model=energy\|threshold [Tier.<name>] ranks=a,b,c energies=100,200,300 (energy model) row=<category>\|<subcategory>\|<scenario id>[@hash]\|t1,t2,t3

<a id="AimT_Bench_RankIndex"></a>
### AimT_Bench_RankIndex

```
int AimT_Bench_RankIndex( array<float> t, float score )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`
- Highest rank whose threshold the score reaches; -1 below the first.

<a id="AimT_Bench_ScenarioEnergy"></a>
### AimT_Bench_ScenarioEnergy

```
float AimT_Bench_ScenarioEnergy( array<float> t, float score, array<AimTBenchTier> tiers, int tierIdx )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

<a id="AimT_BuiltinJoin"></a>
### AimT_BuiltinJoin

```
string AimT_BuiltinJoin( array<string> lines )
```
- kind script; VM SERVER, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_builtin.gnut`

<a id="AimT_BuiltinPlaylistIds"></a>
### AimT_BuiltinPlaylistIds

```
array<string> AimT_BuiltinPlaylistIds(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`
- Flowstate playlists ship with the game and read like a .r5pl file.

<a id="AIMT_CH_FPSTATE"></a>
### AIMT_CH_FPSTATE

```
const int AIMT_CH_FPSTATE = 15
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_runtime.nut`

<a id="AIMT_CH_INFO"></a>
### AIMT_CH_INFO

```
const int AIMT_CH_INFO = 5
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AIMT_CH_PICKLIST"></a>
### AIMT_CH_PICKLIST

```
const int AIMT_CH_PICKLIST = 0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_runtime.nut`

<a id="AIMT_CH_PLDETAIL"></a>
### AIMT_CH_PLDETAIL

```
const int AIMT_CH_PLDETAIL = 9
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AIMT_CH_PLLIST"></a>
### AIMT_CH_PLLIST

```
const int AIMT_CH_PLLIST = 8
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AIMT_CH_REPLY"></a>
### AIMT_CH_REPLY

```
const int AIMT_CH_REPLY = 12
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AIMT_CH_RUNINFO"></a>
### AIMT_CH_RUNINFO

```
const int AIMT_CH_RUNINFO = 14
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_runtime.nut`

<a id="AIMT_CH_SCNSTATS"></a>
### AIMT_CH_SCNSTATS

```
const int AIMT_CH_SCNSTATS = 7
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AIMT_CH_SETTINGS"></a>
### AIMT_CH_SETTINGS

```
const int AIMT_CH_SETTINGS = 10
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AIMT_CH_SHARE"></a>
### AIMT_CH_SHARE

```
const int AIMT_CH_SHARE = 11
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AIMT_CH_SOURCE"></a>
### AIMT_CH_SOURCE

```
const int AIMT_CH_SOURCE = 13
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AIMT_CH_STATS"></a>
### AIMT_CH_STATS

```
const int AIMT_CH_STATS = 6
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AimT_CL_ArmoryCatalog"></a>
### AimT_CL_ArmoryCatalog

```
void AimT_CL_ArmoryCatalog(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_armory.gnut`

<a id="AimT_CL_ArmoryWeapon"></a>
### AimT_CL_ArmoryWeapon

```
void AimT_CL_ArmoryWeapon( string weapon )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_armory.gnut`

<a id="AimT_CL_Countdown"></a>
### AimT_CL_Countdown

```
void AimT_CL_Countdown( float endsIn )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_Init"></a>
### AimT_CL_Init

```
void AimT_CL_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_LoadBackdrop"></a>
### AimT_CL_LoadBackdrop

```
void AimT_CL_LoadBackdrop( string pak )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`
- Menu backdrop: one loading-screen pak, named by the UI from its own list.

<a id="AimT_CL_LoadMenuArt"></a>
### AimT_CL_LoadMenuArt

```
void AimT_CL_LoadMenuArt(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_MenuCover"></a>
### AimT_CL_MenuCover

```
void AimT_CL_MenuCover( int on )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`
- The UI says when a menu covers the run; the run HUD draws above VGUI, so it steps aside.

<a id="AimT_CL_OpenLegendPick"></a>
### AimT_CL_OpenLegendPick

```
void AimT_CL_OpenLegendPick( string ctx )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_armory.gnut`

<a id="AimT_CL_RecoilCoach"></a>
### AimT_CL_RecoilCoach

```
void AimT_CL_RecoilCoach( int on )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_ReleaseBackdrop"></a>
### AimT_CL_ReleaseBackdrop

```
void AimT_CL_ReleaseBackdrop(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_ReleaseMenuArt"></a>
### AimT_CL_ReleaseMenuArt

```
void AimT_CL_ReleaseMenuArt(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_RunEnd"></a>
### AimT_CL_RunEnd

```
void AimT_CL_RunEnd( int newPb )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_RunStart"></a>
### AimT_CL_RunStart

```
void AimT_CL_RunStart( float timeLimit, int challenge, float pb )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`
- Run lifecycle (remotes from the server)

<a id="AimT_CL_RunStats"></a>
### AimT_CL_RunStats

```
void AimT_CL_RunStats( int hits, int shots, int damage, int possible, int headshots )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_RunTick"></a>
### AimT_CL_RunTick

```
void AimT_CL_RunTick( float timeLeft, float score, float acc, int kills, float mbsMult )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`

<a id="AimT_CL_StrafeTick"></a>
### AimT_CL_StrafeTick

```
void AimT_CL_StrafeTick( int state, float sync, int want )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/cl_aimt_hud.gnut`
- state: 0 none, 1 idle, 2 radial, 3 target not strafing, 4 mirroring, 5 anti-mirroring. want: 0 stats, 1 mirror, 2 anti.

<a id="AIMT_CROUCH_AUTO"></a>
### AIMT_CROUCH_AUTO

```
const int AIMT_CROUCH_AUTO = 0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`
- AimTDodgeDef.crouch

<a id="AIMT_CROUCH_OFF"></a>
### AIMT_CROUCH_OFF

```
const int AIMT_CROUCH_OFF = 1
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AIMT_CROUCH_ON"></a>
### AIMT_CROUCH_ON

```
const int AIMT_CROUCH_ON = 2
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimT_DisciplineIndex"></a>
### AimT_DisciplineIndex

```
int AimT_DisciplineIndex( string disc )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_DisciplineOf"></a>
### AimT_DisciplineOf

```
string AimT_DisciplineOf( array<string> tags )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_Disciplines"></a>
### AimT_Disciplines

```
array<string> AimT_Disciplines(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AIMT_EMPTY_FIELD"></a>
### AIMT_EMPTY_FIELD

```
const string AIMT_EMPTY_FIELD = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_FmtScore"></a>
### AimT_FmtScore

```
string AimT_FmtScore( float v )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_FmtThousands"></a>
### AimT_FmtThousands

```
string AimT_FmtThousands( int v )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_GetBuiltinIds"></a>
### AimT_GetBuiltinIds

```
array<string> AimT_GetBuiltinIds(  )
```
- kind script; VM SERVER, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_builtin.gnut`

<a id="AimT_GetBuiltinScenarios"></a>
### AimT_GetBuiltinScenarios

```
array<string> AimT_GetBuiltinScenarios(  )
```
- kind script; VM SERVER, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_builtin.gnut`

<a id="AimT_GetTemplate"></a>
### AimT_GetTemplate

```
string AimT_GetTemplate( int index )
```
- kind script; VM SERVER, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_builtin.gnut`

<a id="AimT_GetTemplateDescriptions"></a>
### AimT_GetTemplateDescriptions

```
array<string> AimT_GetTemplateDescriptions(  )
```
- kind script; VM SERVER, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_builtin.gnut`

<a id="AimT_GetTemplateNames"></a>
### AimT_GetTemplateNames

```
array<string> AimT_GetTemplateNames(  )
```
- kind script; VM SERVER, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_builtin.gnut`
- Starting points for New scenario in the editor, in the order the picker lists them.

<a id="AIMT_HITSCAN_MOD"></a>
### AIMT_HITSCAN_MOD

```
const string AIMT_HITSCAN_MOD = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AIMT_HITSCAN_WEAPON"></a>
### AIMT_HITSCAN_WEAPON

```
const string AIMT_HITSCAN_WEAPON = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`
- The click weapon: P2020 with instant, drop-free, spread-free and recoil-free shots.

<a id="AimT_IsIntText"></a>
### AimT_IsIntText

```
bool AimT_IsIntText( string s )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_IsNumText"></a>
### AimT_IsNumText

```
bool AimT_IsNumText( string s )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_JoinLines"></a>
### AimT_JoinLines

```
string AimT_JoinLines( array<string> lines, string sep )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AIMT_MAX_BOT_SECTIONS"></a>
### AIMT_MAX_BOT_SECTIONS

```
const int AIMT_MAX_BOT_SECTIONS = 16
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AIMT_MAX_LINES"></a>
### AIMT_MAX_LINES

```
const int AIMT_MAX_LINES = 2000
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AIMT_MAX_ROUTE_POINTS"></a>
### AIMT_MAX_ROUTE_POINTS

```
const int AIMT_MAX_ROUTE_POINTS = 48
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`

<a id="AIMT_MAX_SECTIONS"></a>
### AIMT_MAX_SECTIONS

```
const int AIMT_MAX_SECTIONS = 64
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AIMT_MAX_SPAWN_POINTS"></a>
### AIMT_MAX_SPAWN_POINTS

```
const int AIMT_MAX_SPAWN_POINTS = 8
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`

<a id="AIMT_MAX_TARGETS"></a>
### AIMT_MAX_TARGETS

```
const int AIMT_MAX_TARGETS = 32
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimT_ParseFloat"></a>
### AimT_ParseFloat

```
float AimT_ParseFloat( string s, float fallback )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_ParseInt"></a>
### AimT_ParseInt

```
int AimT_ParseInt( string s, int fallback )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_Runtime_Init"></a>
### AimT_Runtime_Init

```
void AimT_Runtime_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_runtime.nut`

<a id="AimT_Runtime_OnSettingChanged"></a>
### AimT_Runtime_OnSettingChanged

```
void AimT_Runtime_OnSettingChanged( entity player, string key )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_runtime.nut`

<a id="AimT_Runtime_PlaylistChanged"></a>
### AimT_Runtime_PlaylistChanged

```
void AimT_Runtime_PlaylistChanged( entity player, string id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_runtime.nut`
- A playlist file changed under a running playlist: reload it, keep the cursor in range.

<a id="AimT_Runtime_PlaylistRunning"></a>
### AimT_Runtime_PlaylistRunning

```
bool AimT_Runtime_PlaylistRunning( entity player, string id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_runtime.nut`

<a id="AimT_Score_Begin"></a>
### AimT_Score_Begin

```
void AimT_Score_Begin( entity player, AimTScenario sc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_Discard"></a>
### AimT_Score_Discard

```
void AimT_Score_Discard( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_End"></a>
### AimT_Score_End

```
AimTRunResult AimT_Score_End( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_Init"></a>
### AimT_Score_Init

```
void AimT_Score_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_Live"></a>
### AimT_Score_Live

```
AimTLiveStats AimT_Score_Live( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_NoteAdaptive"></a>
### AimT_Score_NoteAdaptive

```
void AimT_Score_NoteAdaptive( entity player, float size, float speed )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`
- Adaptive runs record the size and speed they were played at; the final score is normalized by both.

<a id="AimT_Score_OnExpire"></a>
### AimT_Score_OnExpire

```
void AimT_Score_OnExpire( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_OnHit"></a>
### AimT_Score_OnHit

```
void AimT_Score_OnHit( entity player, entity target, float damage, bool headshot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_OnKill"></a>
### AimT_Score_OnKill

```
void AimT_Score_OnKill( entity player, entity target, entity weapon = null )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_OnPlayerDamaged"></a>
### AimT_Score_OnPlayerDamaged

```
void AimT_Score_OnPlayerDamaged( entity player, float damage )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_OnPlayerDeath"></a>
### AimT_Score_OnPlayerDeath

```
void AimT_Score_OnPlayerDeath( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_OnReload"></a>
### AimT_Score_OnReload

```
void AimT_Score_OnReload( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_OnShot"></a>
### AimT_Score_OnShot

```
void AimT_Score_OnShot( entity player, entity weapon )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Score_Tick"></a>
### AimT_Score_Tick

```
void AimT_Score_Tick( entity player, float dt )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

<a id="AimT_Settings_Clamp"></a>
### AimT_Settings_Clamp

```
float AimT_Settings_Clamp( int idx, float v )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_Settings_DefaultText"></a>
### AimT_Settings_DefaultText

```
string AimT_Settings_DefaultText( int idx )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_Settings_Defs"></a>
### AimT_Settings_Defs

```
array<AimTSettingDef> AimT_Settings_Defs(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_Settings_Find"></a>
### AimT_Settings_Find

```
int AimT_Settings_Find( string key )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`

<a id="AimT_SplitKeep"></a>
### AimT_SplitKeep

```
array<string> AimT_SplitKeep( string text, string sep )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`
- split() drops empty pieces; this keeps them so positional fields stay aligned.

<a id="AimT_Store_CommitRun"></a>
### AimT_Store_CommitRun

```
bool AimT_Store_CommitRun( AimTStoreRun run )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_CopyPlaylist"></a>
### AimT_Store_CopyPlaylist

```
void AimT_Store_CopyPlaylist( AimTStorePlaylist src, AimTStorePlaylist dst )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_Find"></a>
### AimT_Store_Find

```
AimTStoreEntry AimT_Store_Find( string id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_GetPb"></a>
### AimT_Store_GetPb

```
AimTStorePb AimT_Store_GetPb( string id, string hash )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_History"></a>
### AimT_Store_History

```
array<AimTStoreHistRow> AimT_Store_History( string id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_Ids"></a>
### AimT_Store_Ids

```
array<string> AimT_Store_Ids(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_Init"></a>
### AimT_Store_Init

```
void AimT_Store_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_IsReadonlyPlaylist"></a>
### AimT_Store_IsReadonlyPlaylist

```
bool AimT_Store_IsReadonlyPlaylist( string id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`
- Built-in and mod pack playlists never write to disk.

<a id="AimT_Store_IsSafeId"></a>
### AimT_Store_IsSafeId

```
bool AimT_Store_IsSafeId( string id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_IsScenarioRef"></a>
### AimT_Store_IsScenarioRef

```
bool AimT_Store_IsScenarioRef( string sref )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_LoadPlaylist"></a>
### AimT_Store_LoadPlaylist

```
AimTStorePlaylist AimT_Store_LoadPlaylist( string id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_PlayCount"></a>
### AimT_Store_PlayCount

```
int AimT_Store_PlayCount( string id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_RecentScores"></a>
### AimT_Store_RecentScores

```
array<float> AimT_Store_RecentScores( string id, string hash, int maxCount )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_Reload"></a>
### AimT_Store_Reload

```
int AimT_Store_Reload( bool yieldFrames = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_SavePlaylist"></a>
### AimT_Store_SavePlaylist

```
bool AimT_Store_SavePlaylist( string id, string name, array<string> ids, array<int> plays )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_Store_SavePlaylistFull"></a>
### AimT_Store_SavePlaylistFull

```
bool AimT_Store_SavePlaylistFull( AimTStorePlaylist pl )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

<a id="AimT_StrafeWantOf"></a>
### AimT_StrafeWantOf

```
int AimT_StrafeWantOf( AimTScenario sc )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`
- -1 no strafe tracking, 0 stats only, 1 mirror, 2 anti-mirror.

<a id="AimT_Svc_Command"></a>
### AimT_Svc_Command

```
bool AimT_Svc_Command( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`
- Returns true when the subcommand belongs to the service (handled or rejected).

<a id="AimT_Svc_Forget"></a>
### AimT_Svc_Forget

```
void AimT_Svc_Forget( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AimT_Svc_GetSetting"></a>
### AimT_Svc_GetSetting

```
float AimT_Svc_GetSetting( entity player, string key )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AimT_Svc_GetSettingInt"></a>
### AimT_Svc_GetSettingInt

```
int AimT_Svc_GetSettingInt( entity player, string key )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AimT_Svc_Init"></a>
### AimT_Svc_Init

```
void AimT_Svc_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AimT_Svc_NoteSessionScore"></a>
### AimT_Svc_NoteSessionScore

```
void AimT_Svc_NoteSessionScore( entity player, string id, string hash, float score )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AimT_Svc_SaveScenario"></a>
### AimT_Svc_SaveScenario

```
string AimT_Svc_SaveScenario( entity player, AimTScenario sc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`
- Freeplay "Save as scenario": the live scenario becomes a new local scenario file.

<a id="AimT_Svc_SendCatalog"></a>
### AimT_Svc_SendCatalog

```
void AimT_Svc_SendCatalog( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`
- Catalog: id\|name\|author\|difficulty\|tags\|room\|best\|plays\|source\|discipline\|fav

<a id="AimT_Svc_SessionBest"></a>
### AimT_Svc_SessionBest

```
float AimT_Svc_SessionBest( entity player, string id, string hash )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`

<a id="AimT_Svc_TakeTestScenario"></a>
### AimT_Svc_TakeTestScenario

```
bool AimT_Svc_TakeTestScenario( entity player, AimTScenario out )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_service.nut`
- Play test: the put buffer becomes a transient scenario the runtime starts.

<a id="AimT_Targets_AliveCount"></a>
### AimT_Targets_AliveCount

```
int AimT_Targets_AliveCount( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_BotAlive"></a>
### AimT_Targets_BotAlive

```
int AimT_Targets_BotAlive( entity player, int bi )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_Clear"></a>
### AimT_Targets_Clear

```
void AimT_Targets_Clear( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_ClearKey"></a>
### AimT_Targets_ClearKey

```
void AimT_Targets_ClearKey( int key )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_Get"></a>
### AimT_Targets_Get

```
array<entity> AimT_Targets_Get( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_HasLives"></a>
### AimT_Targets_HasLives

```
bool AimT_Targets_HasLives( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_Init"></a>
### AimT_Targets_Init

```
void AimT_Targets_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_IsScored"></a>
### AimT_Targets_IsScored

```
bool AimT_Targets_IsScored( entity target )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_Key"></a>
### AimT_Targets_Key

```
int AimT_Targets_Key( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AimT_Targets_RegisterStrafe"></a>
### AimT_Targets_RegisterStrafe

```
void AimT_Targets_RegisterStrafe( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`
- Hands every live target to the strafe tracker, for trackers started after the targets spawned.

<a id="AimT_Targets_RemoveBot"></a>
### AimT_Targets_RemoveBot

```
void AimT_Targets_RemoveBot( entity player, int bi )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`
- Drops one bot row and shifts the rows after it down, leaving every other target alive.

<a id="AimT_Targets_RespawnBot"></a>
### AimT_Targets_RespawnBot

```
void AimT_Targets_RespawnBot( entity player, AimTScenario sc, AimTRoom room, int bi )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`
- Rebuilds the slots of one bot row and leaves every other row running.

<a id="AimT_Targets_ScaleBalls"></a>
### AimT_Targets_ScaleBalls

```
void AimT_Targets_ScaleBalls( entity player, float mult )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`
- Freeplay size knob: rescales every live ball in place.

<a id="AimT_Targets_ScaleSpeed"></a>
### AimT_Targets_ScaleSpeed

```
void AimT_Targets_ScaleSpeed( entity player, float mult )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`
- Live speed multiplier from adaptive difficulty or the Freeplay manager.

<a id="AimT_Targets_SetLook"></a>
### AimT_Targets_SetLook

```
void AimT_Targets_SetLook( entity player, int colorIdx, vector custom )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`
- colorIdx 0 to 3 are the presets; 4 is the custom colour picked in settings.

<a id="AimT_Targets_Spawn"></a>
### AimT_Targets_Spawn

```
void AimT_Targets_Spawn( entity player, AimTScenario sc, AimTRoom room )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_targets.nut`

<a id="AIMT_TEXT_MAX_BYTES"></a>
### AIMT_TEXT_MAX_BYTES

```
const int AIMT_TEXT_MAX_BYTES = 65536
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTAdaptiveDef"></a>
### AimTAdaptiveDef

```
struct AimTAdaptiveDef
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
bool size = false
bool speed = false
int goal = 0
float goalValue = 0.6
float interval = 2.0
float growth = 0.08
float errorMargin = 0.05
float minSize = 0.5
float maxSize = 4.0
float minSpeed = 0.5
float maxSpeed = 2.0
```

<a id="AIMTB_MAX_BENCHES"></a>
### AIMTB_MAX_BENCHES

```
const int AIMTB_MAX_BENCHES = 6
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

<a id="AIMTB_MAX_RANKS"></a>
### AIMTB_MAX_RANKS

```
const int AIMTB_MAX_RANKS = 8
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

<a id="AIMTB_MAX_ROWS"></a>
### AIMTB_MAX_ROWS

```
const int AIMTB_MAX_ROWS = 18
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

<a id="AIMTB_MAX_TIERS"></a>
### AIMTB_MAX_TIERS

```
const int AIMTB_MAX_TIERS = 4
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

<a id="AIMTB_TEXT_MAX"></a>
### AIMTB_TEXT_MAX

```
const int AIMTB_TEXT_MAX = 16384
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

<a id="AimTBenchDef"></a>
### AimTBenchDef

```
struct AimTBenchDef
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

```
string name
string author
string description
bool energy = true
array<AimTBenchTier> tiers
```

<a id="AimTBenchResult"></a>
### AimTBenchResult

```
struct AimTBenchResult
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

```
bool ok = false
string error = ""
AimTBenchDef def
```

<a id="AimTBenchRow"></a>
### AimTBenchRow

```
struct AimTBenchRow
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

```
string cat
string sub
string id
string hash
array<float> t
```

<a id="AimTBenchTier"></a>
### AimTBenchTier

```
struct AimTBenchTier
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_bench.nut`

```
string name
array<string> ranks
array<float> energies
array<AimTBenchRow> rows
```

<a id="AimTBotDef"></a>
### AimTBotDef

```
struct AimTBotDef
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
string name = ""
string kind = " "
string shape = " "
float size = 1.0
float width = 1.0
float height = 1.0
vector color
int health = 100
int shield = 0
int count = 1
string spawnVolume = " "
string respawn = " "
float respawnDelay = 1.0
string motion = " "
float speed = 300.0
float speedRandom = 0.0
float reverseTime = 0.0
float lifetime = 0.0
float diveHeight = 3000.0
bool hasDodge = false
AimTDodgeDef dodge
bool god = false
int spawnGroup = 0
bool scoreDisabled = false
bool fire = false
float fireAccuracy = 0.35
int fireDamage = 8
string route = ""
string legend = ""
```

<a id="AimTDodgeDef"></a>
### AimTDodgeDef

```
struct AimTDodgeDef
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
float timeMin = 0.2
float timeMax = 0.5
float speed = 1.0
bool hard = false
int crouch = 0
bool strafe = true
```

<a id="AimTKeyDef"></a>
### AimTKeyDef

```
struct AimTKeyDef
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
string sec
string key
string kind
string label
float lo = 0.0
float hi = 0.0
float step = 1.0
string def = ""
array<string> opts
array<string> optLabels
string help
```

<a id="AIMTL_A_HUD"></a>
### AIMTL_A_HUD

```
const float AIMTL_A_HUD = 0.62
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_A_PLATE"></a>
### AIMTL_A_PLATE

```
const float AIMTL_A_PLATE = 0.7
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_A_PLATE2"></a>
### AIMTL_A_PLATE2

```
const float AIMTL_A_PLATE2 = 0.86
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_A_STROKE"></a>
### AIMTL_A_STROKE

```
const float AIMTL_A_STROKE = 0.16
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_A_STROKE2"></a>
### AIMTL_A_STROKE2

```
const float AIMTL_A_STROKE2 = 0.36
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AimTL_Alpha"></a>
### AimTL_Alpha

```
float AimTL_Alpha( vector srgb, float a )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`
- Palette alphas are sRGB blends; RUI blends in linear light. Returns the alpha that looks the same over the surface the colour sits on (a plate for light colours, the backdrop art for dark ones).

<a id="AIMTL_AT_FAKE_STEP"></a>
### AIMTL_AT_FAKE_STEP

```
const float AIMTL_AT_FAKE_STEP = 328.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_FAKE_X0"></a>
### AIMTL_AT_FAKE_X0

```
const float AIMTL_AT_FAKE_X0 = 313.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_FAKE_Y"></a>
### AIMTL_AT_FAKE_Y

```
const float AIMTL_AT_FAKE_Y = 242.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SETUP_IDS"></a>
### AIMTL_AT_SETUP_IDS

```
const string AIMTL_AT_SETUP_IDS = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SETUPS"></a>
### AIMTL_AT_SETUPS

```
const int AIMTL_AT_SETUPS = 9
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SHAPE_H"></a>
### AIMTL_AT_SHAPE_H

```
const float AIMTL_AT_SHAPE_H = 88.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SHAPE_IDS"></a>
### AIMTL_AT_SHAPE_IDS

```
const string AIMTL_AT_SHAPE_IDS = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SHAPE_STEP_X"></a>
### AIMTL_AT_SHAPE_STEP_X

```
const float AIMTL_AT_SHAPE_STEP_X = 196.4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SHAPE_STEP_Y"></a>
### AIMTL_AT_SHAPE_STEP_Y

```
const float AIMTL_AT_SHAPE_STEP_Y = 96.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SHAPE_W"></a>
### AIMTL_AT_SHAPE_W

```
const float AIMTL_AT_SHAPE_W = 188.4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SHAPE_X0"></a>
### AIMTL_AT_SHAPE_X0

```
const float AIMTL_AT_SHAPE_X0 = 313.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_AT_SHAPE_Y0"></a>
### AIMTL_AT_SHAPE_Y0

```
const float AIMTL_AT_SHAPE_Y0 = 402.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BLEND_ART_BG"></a>
### AIMTL_BLEND_ART_BG

```
const float AIMTL_BLEND_ART_BG = 0.4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BLEND_PLATE_BG"></a>
### AIMTL_BLEND_PLATE_BG

```
const float AIMTL_BLEND_PLATE_BG = 0.12
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_BAR_W"></a>
### AIMTL_BM_BAR_W

```
const float AIMTL_BM_BAR_W = 200.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_BAR_X"></a>
### AIMTL_BM_BAR_X

```
const float AIMTL_BM_BAR_X = 1176.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_BOARD_H"></a>
### AIMTL_BM_BOARD_H

```
const float AIMTL_BM_BOARD_H = 40.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_BOARD_Y"></a>
### AIMTL_BM_BOARD_Y

```
const float AIMTL_BM_BOARD_Y = 712.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_MARK_X"></a>
### AIMTL_BM_MARK_X

```
const float AIMTL_BM_MARK_X = 54.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_RAIL_ROWS"></a>
### AIMTL_BM_RAIL_ROWS

```
const int AIMTL_BM_RAIL_ROWS = 6
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_RAIL_STEP"></a>
### AIMTL_BM_RAIL_STEP

```
const float AIMTL_BM_RAIL_STEP = 56.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_RAIL_Y0"></a>
### AIMTL_BM_RAIL_Y0

```
const float AIMTL_BM_RAIL_Y0 = 160.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_RANKBAR_W"></a>
### AIMTL_BM_RANKBAR_W

```
const float AIMTL_BM_RANKBAR_W = 324.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_RANKBAR_X"></a>
### AIMTL_BM_RANKBAR_X

```
const float AIMTL_BM_RANKBAR_X = 1200.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_RANKBAR_Y"></a>
### AIMTL_BM_RANKBAR_Y

```
const float AIMTL_BM_RANKBAR_Y = 210.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_ROW_H"></a>
### AIMTL_BM_ROW_H

```
const float AIMTL_BM_ROW_H = 32.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_ROW_W"></a>
### AIMTL_BM_ROW_W

```
const float AIMTL_BM_ROW_W = 1260.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_ROW_X"></a>
### AIMTL_BM_ROW_X

```
const float AIMTL_BM_ROW_X = 292.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_ROW_Y0"></a>
### AIMTL_BM_ROW_Y0

```
const float AIMTL_BM_ROW_Y0 = 276.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_ROWS"></a>
### AIMTL_BM_ROWS

```
const int AIMTL_BM_ROWS = 18
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_TIER_STEP"></a>
### AIMTL_BM_TIER_STEP

```
const float AIMTL_BM_TIER_STEP = 40.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_TIER_Y0"></a>
### AIMTL_BM_TIER_Y0

```
const float AIMTL_BM_TIER_Y0 = 540.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_TIERS"></a>
### AIMTL_BM_TIERS

```
const int AIMTL_BM_TIERS = 4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_BM_X"></a>
### AIMTL_BM_X

```
const float AIMTL_BM_X = 300.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_APEX"></a>
### AIMTL_C_APEX

```
const vector AIMTL_C_APEX = < 0.898, 0.3255, 0.2275 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_BRONZE"></a>
### AIMTL_C_BRONZE

```
const vector AIMTL_C_BRONZE = < 0.6902, 0.4706, 0.2863 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_CLICKING"></a>
### AIMTL_C_CLICKING

```
const vector AIMTL_C_CLICKING = < 0.8784, 0.5412, 0.2353 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_COMMON"></a>
### AIMTL_C_COMMON

```
const vector AIMTL_C_COMMON = < 0.6627, 0.6863, 0.7098 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_DANGERTEXT"></a>
### AIMTL_C_DANGERTEXT

```
const vector AIMTL_C_DANGERTEXT = < 1.0, 0.5647, 0.5647 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_DARK"></a>
### AIMTL_C_DARK

```
const vector AIMTL_C_DARK = < 0.0196, 0.0235, 0.0314 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_DESC"></a>
### AIMTL_C_DESC

```
const vector AIMTL_C_DESC = < 0.7647, 0.7843, 0.8039 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_DIAMOND"></a>
### AIMTL_C_DIAMOND

```
const vector AIMTL_C_DIAMOND = < 0.302, 0.5569, 0.9686 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_EMERALD"></a>
### AIMTL_C_EMERALD

```
const vector AIMTL_C_EMERALD = < 0.1843, 0.749, 0.4784 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_EPIC"></a>
### AIMTL_C_EPIC

```
const vector AIMTL_C_EPIC = < 0.7059, 0.3608, 1.0 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_FLOW"></a>
### AIMTL_C_FLOW

```
const vector AIMTL_C_FLOW = < 0.2196, 0.851, 0.9098 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_GOLD"></a>
### AIMTL_C_GOLD

```
const vector AIMTL_C_GOLD = < 0.9569, 0.7412, 0.1647 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_GOLDRANK"></a>
### AIMTL_C_GOLDRANK

```
const vector AIMTL_C_GOLDRANK = < 0.902, 0.7216, 0.2902 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_GREEN"></a>
### AIMTL_C_GREEN

```
const vector AIMTL_C_GREEN = < 0.2706, 0.7608, 0.4784 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_HUDPLATE"></a>
### AIMTL_C_HUDPLATE

```
const vector AIMTL_C_HUDPLATE = < 0.0392, 0.0471, 0.0549 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_INK"></a>
### AIMTL_C_INK

```
const vector AIMTL_C_INK = < 0.0549, 0.0627, 0.0706 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_IRON"></a>
### AIMTL_C_IRON

```
const vector AIMTL_C_IRON = < 0.4667, 0.451, 0.4353 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_LABEL"></a>
### AIMTL_C_LABEL

```
const vector AIMTL_C_LABEL = < 0.7216, 0.7451, 0.7686 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_LEGEND"></a>
### AIMTL_C_LEGEND

```
const vector AIMTL_C_LEGEND = < 0.9569, 0.7412, 0.1647 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_LIGHT"></a>
### AIMTL_C_LIGHT

```
const vector AIMTL_C_LIGHT = < 0.9137, 0.9255, 0.9373 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_LO"></a>
### AIMTL_C_LO

```
const vector AIMTL_C_LO = < 0.502, 0.5294, 0.5569 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_MASTER"></a>
### AIMTL_C_MASTER

```
const vector AIMTL_C_MASTER = < 0.651, 0.3608, 0.949 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_MID"></a>
### AIMTL_C_MID

```
const vector AIMTL_C_MID = < 0.6627, 0.6863, 0.7098 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_MYTHIC"></a>
### AIMTL_C_MYTHIC

```
const vector AIMTL_C_MYTHIC = < 0.898, 0.2196, 0.2314 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_ORANGE"></a>
### AIMTL_C_ORANGE

```
const vector AIMTL_C_ORANGE = < 0.9608, 0.5176, 0.1216 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_PLATE"></a>
### AIMTL_C_PLATE

```
const vector AIMTL_C_PLATE = < 0.051, 0.0588, 0.0667 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_PLATE2"></a>
### AIMTL_C_PLATE2

```
const vector AIMTL_C_PLATE2 = < 0.0941, 0.1059, 0.1176 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_PLATINUM"></a>
### AIMTL_C_PLATINUM

```
const vector AIMTL_C_PLATINUM = < 0.2706, 0.749, 0.8157 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_PREDATOR"></a>
### AIMTL_C_PREDATOR

```
const vector AIMTL_C_PREDATOR = < 0.898, 0.2196, 0.2314 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_RARE"></a>
### AIMTL_C_RARE

```
const vector AIMTL_C_RARE = < 0.2392, 0.6078, 1.0 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_REACTIVE"></a>
### AIMTL_C_REACTIVE

```
const vector AIMTL_C_REACTIVE = < 0.5412, 0.4863, 0.9608 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_RED"></a>
### AIMTL_C_RED

```
const vector AIMTL_C_RED = < 0.8549, 0.1608, 0.1647 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_REDDOWN"></a>
### AIMTL_C_REDDOWN

```
const vector AIMTL_C_REDDOWN = < 0.7098, 0.1216, 0.1255 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_REDHI"></a>
### AIMTL_C_REDHI

```
const vector AIMTL_C_REDHI = < 0.9412, 0.2235, 0.2275 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_SHIELDBLUE"></a>
### AIMTL_C_SHIELDBLUE

```
const vector AIMTL_C_SHIELDBLUE = < 0.2392, 0.6078, 1.0 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_SHIELDGOLD"></a>
### AIMTL_C_SHIELDGOLD

```
const vector AIMTL_C_SHIELDGOLD = < 0.9569, 0.7412, 0.1647 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_SHIELDPURPLE"></a>
### AIMTL_C_SHIELDPURPLE

```
const vector AIMTL_C_SHIELDPURPLE = < 0.7059, 0.3608, 1.0 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_SHIELDWHITE"></a>
### AIMTL_C_SHIELDWHITE

```
const vector AIMTL_C_SHIELDWHITE = < 0.902, 0.9137, 0.9333 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_SILVER"></a>
### AIMTL_C_SILVER

```
const vector AIMTL_C_SILVER = < 0.7059, 0.7451, 0.7843 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_SWITCHING"></a>
### AIMTL_C_SWITCHING

```
const vector AIMTL_C_SWITCHING = < 0.6627, 0.7882, 0.2275 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_TEXT"></a>
### AIMTL_C_TEXT

```
const vector AIMTL_C_TEXT = < 0.8941, 0.9059, 0.9176 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_TRACK"></a>
### AIMTL_C_TRACK

```
const vector AIMTL_C_TRACK = < 0.2275, 0.2471, 0.2706 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_TRACKING"></a>
### AIMTL_C_TRACKING

```
const vector AIMTL_C_TRACKING = < 0.3098, 0.7647, 0.6275 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_WHITE"></a>
### AIMTL_C_WHITE

```
const vector AIMTL_C_WHITE = < 1.0, 1.0, 1.0 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_C_ZERO"></a>
### AIMTL_C_ZERO

```
const vector AIMTL_C_ZERO = < 0.2941, 0.3176, 0.3412 >
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DESIGN_H"></a>
### AIMTL_DESIGN_H

```
const float AIMTL_DESIGN_H = 900.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DESIGN_W"></a>
### AIMTL_DESIGN_W

```
const float AIMTL_DESIGN_W = 1600.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DET_IW"></a>
### AIMTL_DET_IW

```
const float AIMTL_DET_IW = 444.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DET_IX"></a>
### AIMTL_DET_IX

```
const float AIMTL_DET_IX = 1100.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DET_TAG_Y"></a>
### AIMTL_DET_TAG_Y

```
const float AIMTL_DET_TAG_Y = 120.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DET_W"></a>
### AIMTL_DET_W

```
const float AIMTL_DET_W = 444.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DET_X"></a>
### AIMTL_DET_X

```
const float AIMTL_DET_X = 1100.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DG_ROW_H"></a>
### AIMTL_DG_ROW_H

```
const float AIMTL_DG_ROW_H = 44.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DG_ROW_Y0"></a>
### AIMTL_DG_ROW_Y0

```
const float AIMTL_DG_ROW_Y0 = 310.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DG_ROWS"></a>
### AIMTL_DG_ROWS

```
const int AIMTL_DG_ROWS = 8
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DG_SCROLL_X"></a>
### AIMTL_DG_SCROLL_X

```
const float AIMTL_DG_SCROLL_X = 1114.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DISC_STEP"></a>
### AIMTL_DISC_STEP

```
const float AIMTL_DISC_STEP = 38.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_DISC_Y0"></a>
### AIMTL_DISC_Y0

```
const float AIMTL_DISC_Y0 = 202.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_BAR_CY"></a>
### AIMTL_ED_BAR_CY

```
const float AIMTL_ED_BAR_CY = 44.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_CHECKS"></a>
### AIMTL_ED_CHECKS

```
const int AIMTL_ED_CHECKS = 4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_FIELD_STEP"></a>
### AIMTL_ED_FIELD_STEP

```
const float AIMTL_ED_FIELD_STEP = 82.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_FIELD_STEP_W"></a>
### AIMTL_ED_FIELD_STEP_W

```
const float AIMTL_ED_FIELD_STEP_W = 40.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_FIELD_Y0"></a>
### AIMTL_ED_FIELD_Y0

```
const float AIMTL_ED_FIELD_Y0 = 164.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_FIELDS"></a>
### AIMTL_ED_FIELDS

```
const int AIMTL_ED_FIELDS = 16
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_MID_W"></a>
### AIMTL_ED_MID_W

```
const float AIMTL_ED_MID_W = 800.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_MID_X"></a>
### AIMTL_ED_MID_X

```
const float AIMTL_ED_MID_X = 300.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_NAME_X"></a>
### AIMTL_ED_NAME_X

```
const float AIMTL_ED_NAME_X = 264.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_PREV_H"></a>
### AIMTL_ED_PREV_H

```
const float AIMTL_ED_PREV_H = 170.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_PREV_W"></a>
### AIMTL_ED_PREV_W

```
const float AIMTL_ED_PREV_W = 384.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_PREV_X"></a>
### AIMTL_ED_PREV_X

```
const float AIMTL_ED_PREV_X = 1160.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_PREV_Y"></a>
### AIMTL_ED_PREV_Y

```
const float AIMTL_ED_PREV_Y = 352.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_SEC_ROWS"></a>
### AIMTL_ED_SEC_ROWS

```
const int AIMTL_ED_SEC_ROWS = 10
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_SEC_STEP"></a>
### AIMTL_ED_SEC_STEP

```
const float AIMTL_ED_SEC_STEP = 40.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ED_SEC_Y0"></a>
### AIMTL_ED_SEC_Y0

```
const float AIMTL_ED_SEC_Y0 = 120.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_GL_BENCH"></a>
### AIMTL_GL_BENCH

```
const string AIMTL_GL_BENCH = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_GL_PL"></a>
### AIMTL_GL_PL

```
const string AIMTL_GL_PL = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_GL_PLAY"></a>
### AIMTL_GL_PLAY

```
const string AIMTL_GL_PLAY = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_GL_SET"></a>
### AIMTL_GL_SET

```
const string AIMTL_GL_SET = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_GL_STATS"></a>
### AIMTL_GL_STATS

```
const string AIMTL_GL_STATS = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_GLASS_BOXES"></a>
### AIMTL_GLASS_BOXES

```
const int AIMTL_GLASS_BOXES = 4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_GLASS_TINT"></a>
### AIMTL_GLASS_TINT

```
const float AIMTL_GLASS_TINT = 0.7
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HEAT_COLS"></a>
### AIMTL_HEAT_COLS

```
const int AIMTL_HEAT_COLS = 26
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HEAT_ROWS"></a>
### AIMTL_HEAT_ROWS

```
const int AIMTL_HEAT_ROWS = 7
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HIST_BAR_GAP"></a>
### AIMTL_HIST_BAR_GAP

```
const float AIMTL_HIST_BAR_GAP = 3.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HIST_BAR_W"></a>
### AIMTL_HIST_BAR_W

```
const float AIMTL_HIST_BAR_W = 19.35
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HIST_BAR_X0"></a>
### AIMTL_HIST_BAR_X0

```
const float AIMTL_HIST_BAR_X0 = 1100.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HIST_BARS"></a>
### AIMTL_HIST_BARS

```
const int AIMTL_HIST_BARS = 20
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HIST_H"></a>
### AIMTL_HIST_H

```
const float AIMTL_HIST_H = 112.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HIST_Y"></a>
### AIMTL_HIST_Y

```
const float AIMTL_HIST_Y = 420.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_BAR_H"></a>
### AIMTL_HUD_BAR_H

```
const float AIMTL_HUD_BAR_H = 6.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_BAR_W"></a>
### AIMTL_HUD_BAR_W

```
const float AIMTL_HUD_BAR_W = 440.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_BAR_X"></a>
### AIMTL_HUD_BAR_X

```
const float AIMTL_HUD_BAR_X = 580.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_BAR_Y"></a>
### AIMTL_HUD_BAR_Y

```
const float AIMTL_HUD_BAR_Y = 80.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_HINT_H"></a>
### AIMTL_HUD_HINT_H

```
const float AIMTL_HUD_HINT_H = 32.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_HINT_W"></a>
### AIMTL_HUD_HINT_W

```
const float AIMTL_HUD_HINT_W = 112.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_NAME_H"></a>
### AIMTL_HUD_NAME_H

```
const float AIMTL_HUD_NAME_H = 74.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_NAME_W"></a>
### AIMTL_HUD_NAME_W

```
const float AIMTL_HUD_NAME_W = 350.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_PLACE_KEYS"></a>
### AIMTL_HUD_PLACE_KEYS

```
const int AIMTL_HUD_PLACE_KEYS = 6
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_PLACE_PTS"></a>
### AIMTL_HUD_PLACE_PTS

```
const int AIMTL_HUD_PLACE_PTS = 8
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_PLATE_H"></a>
### AIMTL_HUD_PLATE_H

```
const float AIMTL_HUD_PLATE_H = 48.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_PLATE_W"></a>
### AIMTL_HUD_PLATE_W

```
const float AIMTL_HUD_PLATE_W = 534.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_TIMER_H"></a>
### AIMTL_HUD_TIMER_H

```
const float AIMTL_HUD_TIMER_H = 47.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_TIMER_W"></a>
### AIMTL_HUD_TIMER_W

```
const float AIMTL_HUD_TIMER_W = 150.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_TS_H"></a>
### AIMTL_HUD_TS_H

```
const float AIMTL_HUD_TS_H = 200.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_HUD_TS_W"></a>
### AIMTL_HUD_TS_W

```
const float AIMTL_HUD_TS_W = 317.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ITEM_INSET"></a>
### AIMTL_ITEM_INSET

```
const float AIMTL_ITEM_INSET = 4.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_LEFT_W"></a>
### AIMTL_LEFT_W

```
const float AIMTL_LEFT_W = 200.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_LEFT_X"></a>
### AIMTL_LEFT_X

```
const float AIMTL_LEFT_X = 56.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_LINE_SEGS"></a>
### AIMTL_LINE_SEGS

```
const int AIMTL_LINE_SEGS = 60
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_MODE_H"></a>
### AIMTL_MODE_H

```
const float AIMTL_MODE_H = 52.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_MODE_Y"></a>
### AIMTL_MODE_Y

```
const float AIMTL_MODE_Y = 650.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_BOTS"></a>
### AIMTL_PA_BOTS

```
const int AIMTL_PA_BOTS = 6
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_CHIPS"></a>
### AIMTL_PA_CHIPS

```
const int AIMTL_PA_CHIPS = 4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_ICO_X"></a>
### AIMTL_PA_ICO_X

```
const float AIMTL_PA_ICO_X = 640.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_ICO_Y"></a>
### AIMTL_PA_ICO_Y

```
const float AIMTL_PA_ICO_Y = 112.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_IW"></a>
### AIMTL_PA_IW

```
const float AIMTL_PA_IW = 568.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_IX"></a>
### AIMTL_PA_IX

```
const float AIMTL_PA_IX = 640.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_MENU_H"></a>
### AIMTL_PA_MENU_H

```
const float AIMTL_PA_MENU_H = 40.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_MENU_N"></a>
### AIMTL_PA_MENU_N

```
const int AIMTL_PA_MENU_N = 6
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_MENU_Y0"></a>
### AIMTL_PA_MENU_Y0

```
const float AIMTL_PA_MENU_Y0 = 196.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_QUICK"></a>
### AIMTL_PA_QUICK

```
const int AIMTL_PA_QUICK = 5
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_RH"></a>
### AIMTL_PA_RH

```
const float AIMTL_PA_RH = 60.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_ROW_H"></a>
### AIMTL_PA_ROW_H

```
const float AIMTL_PA_ROW_H = 44.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_ROW_Y0"></a>
### AIMTL_PA_ROW_Y0

```
const float AIMTL_PA_ROW_Y0 = 254.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_ROWS"></a>
### AIMTL_PA_ROWS

```
const int AIMTL_PA_ROWS = 7
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_RSTEP"></a>
### AIMTL_PA_RSTEP

```
const float AIMTL_PA_RSTEP = 66.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_RW"></a>
### AIMTL_PA_RW

```
const float AIMTL_PA_RW = 289.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_RX"></a>
### AIMTL_PA_RX

```
const float AIMTL_PA_RX = 313.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_RY0"></a>
### AIMTL_PA_RY0

```
const float AIMTL_PA_RY0 = 132.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_SL_W"></a>
### AIMTL_PA_SL_W

```
const float AIMTL_PA_SL_W = 300.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_SL_X"></a>
### AIMTL_PA_SL_X

```
const float AIMTL_PA_SL_X = 796.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_SUMS"></a>
### AIMTL_PA_SUMS

```
const int AIMTL_PA_SUMS = 5
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_SW_STEP"></a>
### AIMTL_PA_SW_STEP

```
const float AIMTL_PA_SW_STEP = 38.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_SW_X0"></a>
### AIMTL_PA_SW_X0

```
const float AIMTL_PA_SW_X0 = 790.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_SW_Y"></a>
### AIMTL_PA_SW_Y

```
const float AIMTL_PA_SW_Y = 394.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_SWATCHES"></a>
### AIMTL_PA_SWATCHES

```
const int AIMTL_PA_SWATCHES = 9
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_TILE_H"></a>
### AIMTL_PA_TILE_H

```
const float AIMTL_PA_TILE_H = 72.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_TILE_STEP"></a>
### AIMTL_PA_TILE_STEP

```
const float AIMTL_PA_TILE_STEP = 42.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_TILE_W"></a>
### AIMTL_PA_TILE_W

```
const float AIMTL_PA_TILE_W = 40.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_TILE_X0"></a>
### AIMTL_PA_TILE_X0

```
const float AIMTL_PA_TILE_X0 = 790.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_TILE_Y"></a>
### AIMTL_PA_TILE_Y

```
const float AIMTL_PA_TILE_Y = 306.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_TILES"></a>
### AIMTL_PA_TILES

```
const int AIMTL_PA_TILES = 10
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_W"></a>
### AIMTL_PA_W

```
const float AIMTL_PA_W = 206.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PA_X"></a>
### AIMTL_PA_X

```
const float AIMTL_PA_X = 58.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_BAR_H"></a>
### AIMTL_PK_BAR_H

```
const float AIMTL_PK_BAR_H = 20.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_BAR_W"></a>
### AIMTL_PK_BAR_W

```
const float AIMTL_PK_BAR_W = 384.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_BAR_X"></a>
### AIMTL_PK_BAR_X

```
const float AIMTL_PK_BAR_X = 1160.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_HUE_SEGS"></a>
### AIMTL_PK_HUE_SEGS

```
const int AIMTL_PK_HUE_SEGS = 12
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_HUE_Y"></a>
### AIMTL_PK_HUE_Y

```
const float AIMTL_PK_HUE_Y = 672.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_SHADE_SEGS"></a>
### AIMTL_PK_SHADE_SEGS

```
const int AIMTL_PK_SHADE_SEGS = 8
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_SHADE_Y"></a>
### AIMTL_PK_SHADE_Y

```
const float AIMTL_PK_SHADE_Y = 712.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_SW"></a>
### AIMTL_PK_SW

```
const float AIMTL_PK_SW = 44.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_SW_GAP"></a>
### AIMTL_PK_SW_GAP

```
const float AIMTL_PK_SW_GAP = 12.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_SW_Y"></a>
### AIMTL_PK_SW_Y

```
const float AIMTL_PK_SW_Y = 752.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_SWATCH_RGB"></a>
### AIMTL_PK_SWATCH_RGB

```
const string AIMTL_PK_SWATCH_RGB = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_SWATCHES"></a>
### AIMTL_PK_SWATCHES

```
const int AIMTL_PK_SWATCHES = 8
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_X"></a>
### AIMTL_PK_X

```
const float AIMTL_PK_X = 1080.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PK_Y"></a>
### AIMTL_PK_Y

```
const float AIMTL_PK_Y = 560.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_CARD_H"></a>
### AIMTL_PL_CARD_H

```
const float AIMTL_PL_CARD_H = 84.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_CARD_STEP"></a>
### AIMTL_PL_CARD_STEP

```
const float AIMTL_PL_CARD_STEP = 94.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_CARD_X"></a>
### AIMTL_PL_CARD_X

```
const float AIMTL_PL_CARD_X = 56.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_CARD_Y0"></a>
### AIMTL_PL_CARD_Y0

```
const float AIMTL_PL_CARD_Y0 = 190.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_CARDS"></a>
### AIMTL_PL_CARDS

```
const int AIMTL_PL_CARDS = 7
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_MID_W"></a>
### AIMTL_PL_MID_W

```
const float AIMTL_PL_MID_W = 687.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_MID_X"></a>
### AIMTL_PL_MID_X

```
const float AIMTL_PL_MID_X = 388.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_PROG_Y"></a>
### AIMTL_PL_PROG_Y

```
const float AIMTL_PL_PROG_Y = 128.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_RAIL_W"></a>
### AIMTL_PL_RAIL_W

```
const float AIMTL_PL_RAIL_W = 284.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_RAIL_X"></a>
### AIMTL_PL_RAIL_X

```
const float AIMTL_PL_RAIL_X = 56.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_ROW_H"></a>
### AIMTL_PL_ROW_H

```
const float AIMTL_PL_ROW_H = 54.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_ROW_Y0"></a>
### AIMTL_PL_ROW_Y0

```
const float AIMTL_PL_ROW_Y0 = 196.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_ROWS"></a>
### AIMTL_PL_ROWS

```
const int AIMTL_PL_ROWS = 9
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_SCROLL_X"></a>
### AIMTL_PL_SCROLL_X

```
const float AIMTL_PL_SCROLL_X = 1079.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_SIDE_W"></a>
### AIMTL_PL_SIDE_W

```
const float AIMTL_PL_SIDE_W = 421.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_SIDE_X"></a>
### AIMTL_PL_SIDE_X

```
const float AIMTL_PL_SIDE_X = 1123.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_SKIP_KNOB_X"></a>
### AIMTL_PL_SKIP_KNOB_X

```
const float AIMTL_PL_SKIP_KNOB_X = 1503.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_SKIP_KNOB_Y"></a>
### AIMTL_PL_SKIP_KNOB_Y

```
const float AIMTL_PL_SKIP_KNOB_Y = 321.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_SKIP_TRAVEL"></a>
### AIMTL_PL_SKIP_TRAVEL

```
const float AIMTL_PL_SKIP_TRAVEL = 20.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_STRIP_H"></a>
### AIMTL_PL_STRIP_H

```
const float AIMTL_PL_STRIP_H = 5.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_PL_STRIP_SEGS"></a>
### AIMTL_PL_STRIP_SEGS

```
const int AIMTL_PL_STRIP_SEGS = 4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_CALC_ROWS"></a>
### AIMTL_RS_CALC_ROWS

```
const int AIMTL_RS_CALC_ROWS = 9
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_CHART_H"></a>
### AIMTL_RS_CHART_H

```
const float AIMTL_RS_CHART_H = 320.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_CHART_SK_H"></a>
### AIMTL_RS_CHART_SK_H

```
const float AIMTL_RS_CHART_SK_H = 226.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_CHART_W"></a>
### AIMTL_RS_CHART_W

```
const float AIMTL_RS_CHART_W = 928.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_CHART_X"></a>
### AIMTL_RS_CHART_X

```
const float AIMTL_RS_CHART_X = 68.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_CHART_Y"></a>
### AIMTL_RS_CHART_Y

```
const float AIMTL_RS_CHART_Y = 412.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_GRID"></a>
### AIMTL_RS_GRID

```
const int AIMTL_RS_GRID = 5
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_HIST_H"></a>
### AIMTL_RS_HIST_H

```
const float AIMTL_RS_HIST_H = 346.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_HIST_W"></a>
### AIMTL_RS_HIST_W

```
const float AIMTL_RS_HIST_W = 928.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_HIST_X"></a>
### AIMTL_RS_HIST_X

```
const float AIMTL_RS_HIST_X = 68.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_HIST_Y"></a>
### AIMTL_RS_HIST_Y

```
const float AIMTL_RS_HIST_Y = 386.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_PILL_W"></a>
### AIMTL_RS_PILL_W

```
const string AIMTL_RS_PILL_W = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_PILL_Y"></a>
### AIMTL_RS_PILL_Y

```
const float AIMTL_RS_PILL_Y = 358.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_PILLS"></a>
### AIMTL_RS_PILLS

```
const int AIMTL_RS_PILLS = 6
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_R"></a>
### AIMTL_RS_R

```
const float AIMTL_RS_R = 1532.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_SK_H"></a>
### AIMTL_RS_SK_H

```
const float AIMTL_RS_SK_H = 92.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_SK_STEP"></a>
### AIMTL_RS_SK_STEP

```
const float AIMTL_RS_SK_STEP = 312.6667
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_SK_W"></a>
### AIMTL_RS_SK_W

```
const float AIMTL_RS_SK_W = 302.6667
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_SK_X0"></a>
### AIMTL_RS_SK_X0

```
const float AIMTL_RS_SK_X0 = 68.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_SK_Y"></a>
### AIMTL_RS_SK_Y

```
const float AIMTL_RS_SK_Y = 676.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_SKILLS"></a>
### AIMTL_RS_SKILLS

```
const int AIMTL_RS_SKILLS = 3
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_SPARK_H"></a>
### AIMTL_RS_SPARK_H

```
const float AIMTL_RS_SPARK_H = 34.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_SPARK_W"></a>
### AIMTL_RS_SPARK_W

```
const float AIMTL_RS_SPARK_W = 120.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_STAT_ROWS"></a>
### AIMTL_RS_STAT_ROWS

```
const int AIMTL_RS_STAT_ROWS = 8
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_STATS_STEP"></a>
### AIMTL_RS_STATS_STEP

```
const float AIMTL_RS_STATS_STEP = 46.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_STATS_X"></a>
### AIMTL_RS_STATS_X

```
const float AIMTL_RS_STATS_X = 1068.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_STATS_Y0"></a>
### AIMTL_RS_STATS_Y0

```
const float AIMTL_RS_STATS_Y0 = 92.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_TAG_Y"></a>
### AIMTL_RS_TAG_Y

```
const float AIMTL_RS_TAG_Y = 92.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_RS_X"></a>
### AIMTL_RS_X

```
const float AIMTL_RS_X = 68.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_PREV_H"></a>
### AIMTL_SET_PREV_H

```
const float AIMTL_SET_PREV_H = 208.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_PREV_W"></a>
### AIMTL_SET_PREV_W

```
const float AIMTL_SET_PREV_W = 464.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_PREV_X"></a>
### AIMTL_SET_PREV_X

```
const float AIMTL_SET_PREV_X = 1080.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_PREV_Y"></a>
### AIMTL_SET_PREV_Y

```
const float AIMTL_SET_PREV_Y = 128.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_ROW_H"></a>
### AIMTL_SET_ROW_H

```
const float AIMTL_SET_ROW_H = 60.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_ROW_W"></a>
### AIMTL_SET_ROW_W

```
const float AIMTL_SET_ROW_W = 720.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_ROW_X"></a>
### AIMTL_SET_ROW_X

```
const float AIMTL_SET_ROW_X = 300.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_ROW_Y0"></a>
### AIMTL_SET_ROW_Y0

```
const float AIMTL_SET_ROW_Y0 = 184.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_ROWS"></a>
### AIMTL_SET_ROWS

```
const int AIMTL_SET_ROWS = 6
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_SEC_STEP"></a>
### AIMTL_SET_SEC_STEP

```
const float AIMTL_SET_SEC_STEP = 44.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_SEC_Y0"></a>
### AIMTL_SET_SEC_Y0

```
const float AIMTL_SET_SEC_Y0 = 128.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_SLIDER_W"></a>
### AIMTL_SET_SLIDER_W

```
const float AIMTL_SET_SLIDER_W = 140.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_SLIDER_X"></a>
### AIMTL_SET_SLIDER_X

```
const float AIMTL_SET_SLIDER_X = 772.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_SWITCH_X"></a>
### AIMTL_SET_SWITCH_X

```
const float AIMTL_SET_SWITCH_X = 960.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SET_TOGGLE_X"></a>
### AIMTL_SET_TOGGLE_X

```
const float AIMTL_SET_TOGGLE_X = 909.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SP_KEY_Y"></a>
### AIMTL_SP_KEY_Y

```
const float AIMTL_SP_KEY_Y = 806.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SP_KV"></a>
### AIMTL_SP_KV

```
const int AIMTL_SP_KV = 3
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SP_NODES"></a>
### AIMTL_SP_NODES

```
const int AIMTL_SP_NODES = 4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_SRC_ROWS"></a>
### AIMTL_SRC_ROWS

```
const int AIMTL_SRC_ROWS = 3
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_CHART_H"></a>
### AIMTL_ST_CHART_H

```
const float AIMTL_ST_CHART_H = 214.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_CHART_W"></a>
### AIMTL_ST_CHART_W

```
const float AIMTL_ST_CHART_W = 764.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_CHART_X"></a>
### AIMTL_ST_CHART_X

```
const float AIMTL_ST_CHART_X = 780.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_CHART_Y"></a>
### AIMTL_ST_CHART_Y

```
const float AIMTL_ST_CHART_Y = 316.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_DISC_STEP"></a>
### AIMTL_ST_DISC_STEP

```
const float AIMTL_ST_DISC_STEP = 46.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_DISC_W"></a>
### AIMTL_ST_DISC_W

```
const float AIMTL_ST_DISC_W = 306.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_DISC_X"></a>
### AIMTL_ST_DISC_X

```
const float AIMTL_ST_DISC_X = 56.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_DISC_Y"></a>
### AIMTL_ST_DISC_Y

```
const float AIMTL_ST_DISC_Y = 452.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_MOST_ROWS"></a>
### AIMTL_ST_MOST_ROWS

```
const int AIMTL_ST_MOST_ROWS = 6
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_NAME_X"></a>
### AIMTL_ST_NAME_X

```
const float AIMTL_ST_NAME_X = 780.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_NAME_Y"></a>
### AIMTL_ST_NAME_Y

```
const float AIMTL_ST_NAME_Y = 148.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_ST_RUNS"></a>
### AIMTL_ST_RUNS

```
const int AIMTL_ST_RUNS = 6
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_TBL_ROW_H"></a>
### AIMTL_TBL_ROW_H

```
const float AIMTL_TBL_ROW_H = 44.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_TBL_ROW_Y0"></a>
### AIMTL_TBL_ROW_Y0

```
const float AIMTL_TBL_ROW_Y0 = 164.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_TBL_ROWS"></a>
### AIMTL_TBL_ROWS

```
const int AIMTL_TBL_ROWS = 15
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_TBL_SCROLL_X"></a>
### AIMTL_TBL_SCROLL_X

```
const float AIMTL_TBL_SCROLL_X = 1037.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_TBL_W"></a>
### AIMTL_TBL_W

```
const float AIMTL_TBL_W = 740.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_TBL_X"></a>
### AIMTL_TBL_X

```
const float AIMTL_TBL_X = 300.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_TOAST_H"></a>
### AIMTL_TOAST_H

```
const float AIMTL_TOAST_H = 34.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AIMTL_TOAST_Y"></a>
### AIMTL_TOAST_Y

```
const float AIMTL_TOAST_Y = 90.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="AimTLiveStats"></a>
### AimTLiveStats

```
struct AimTLiveStats
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

```
bool active = false
float score = 0.0
float acc = 0.0
float damage = 0.0
float damagePossible = 0.0
float elapsed = 0.0
float mbsMult = 0.0
int kills = 0
int hits = 0
int shots = 0
int overshots = 0
int deaths = 0
int headshots = 0
int strafeWant = -1
int strafeState = 0
float sync = 0.0
```

<a id="AimTLoadout"></a>
### AimTLoadout

```
struct AimTLoadout
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
string weapon = " "
array<string> mods
bool infiniteAmmo = true
bool infiniteMag = true
float damageScale = 1.0
float headshotMult = 1.0
```

<a id="AimTParse_Fnv1a32Hex"></a>
### AimTParse_Fnv1a32Hex

```
string AimTParse_Fnv1a32Hex( string text )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`
- FNV-1a 32 with the state held as two 16-bit halves: multiplying by 0x01000193 only needs 16x9-bit products, so no intermediate exceeds a signed 32-bit int.

<a id="AimTParse_FormatPoints"></a>
### AimTParse_FormatPoints

```
string AimTParse_FormatPoints( array<vector> pts )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`

<a id="AimTParse_IsLegendRef"></a>
### AimTParse_IsLegendRef

```
bool AimTParse_IsLegendRef( string text )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`

<a id="AimTParse_Parse"></a>
### AimTParse_Parse

```
AimTScenarioResult AimTParse_Parse( string text )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`

<a id="AimTParse_PointList"></a>
### AimTParse_PointList

```
array<vector> AimTParse_PointList( string text, int maxPoints )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`
- "x,y,z;x,y,z;..." with 1..maxPoints whole-number points; empty on any bad token.

<a id="AimTParse_SpawnFront"></a>
### AimTParse_SpawnFront

```
array<float> AimTParse_SpawnFront( string spec )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`
- Returns [dist, width, height] for a front:... spec and an empty array for room or anything else.

<a id="AimTParse_Write"></a>
### AimTParse_Write

```
string AimTParse_Write( AimTScenario sc )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_parse.gnut`
- Writes a scenario as r5sce text that parses back to the same scenario.

<a id="AimTPlayerDef"></a>
### AimTPlayerDef

```
struct AimTPlayerDef
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
string legend = " "
int health = 100
int shield = 0
AimTLoadout loadout
int abilities = 1
string spawn = " "
```

<a id="AimTrainer_ApplyPreset"></a>
### AimTrainer_ApplyPreset

```
void AimTrainer_ApplyPreset( entity player, int preset, bool live )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_targets.nut`
- Strafe time values are indices into FRDummie_StrafeDurationIndexToSeconds. live=false only sets the fields: nothing is spawned yet and nothing else is touched.

<a id="AimTrainer_ApplyTargetHighlight"></a>
### AimTrainer_ApplyTargetHighlight

```
void AimTrainer_ApplyTargetHighlight( entity owner, entity target )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- The owner's preference drives every target it spawns: dummies and legend bots.

<a id="AimTrainer_BeginTimedChallenge"></a>
### AimTrainer_BeginTimedChallenge

```
void AimTrainer_BeginTimedChallenge( entity player, bool announceStart = true, bool skipIntro = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Per-player timed session. Returns immediately -- intro and clock run on their own threads. skipIntro=true for hold-R restart (no freeze/desc).

<a id="AIMTRAINER_CHALLENGE_DURATION"></a>
### AIMTRAINER_CHALLENGE_DURATION

```
const float AIMTRAINER_CHALLENGE_DURATION = 60.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Exact challenge length (client countdown + server end match this).

<a id="AIMTRAINER_CHALLENGE_DURATION_UNLIMITED"></a>
### AIMTRAINER_CHALLENGE_DURATION_UNLIMITED

```
const int AIMTRAINER_CHALLENGE_DURATION_UNLIMITED = 999
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Unlimited: timer stays at 999, server watcher never times out.

<a id="AimTrainer_CL_ChallengeEnd"></a>
### AimTrainer_CL_ChallengeEnd

```
void AimTrainer_CL_ChallengeEnd(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_ChallengeStart"></a>
### AimTrainer_CL_ChallengeStart

```
void AimTrainer_CL_ChallengeStart( int durationSec, int freeroamMode, int skipIntro )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`
- durationSec, freeroamMode (desc), skipIntro (1 = hold-R / no freeze wait on client UI) Remote type is exact void functionref( int, int, int ) -- no default args.

<a id="AimTrainer_CL_DevPreviewFRCRecap"></a>
### AimTrainer_CL_DevPreviewFRCRecap

```
void AimTrainer_CL_DevPreviewFRCRecap(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_DevPreviewResults"></a>
### AimTrainer_CL_DevPreviewResults

```
void AimTrainer_CL_DevPreviewResults(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_HudActive"></a>
### AimTrainer_CL_HudActive

```
bool AimTrainer_CL_HudActive(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_Init"></a>
### AimTrainer_CL_Init

```
void AimTrainer_CL_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_OfferRestartChallenge"></a>
### AimTrainer_CL_OfferRestartChallenge

```
void AimTrainer_CL_OfferRestartChallenge(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`
- The run is over and the mode kit is gone -- offer the same drill back for one keypress.

<a id="AimTrainer_CL_OnDummieKilled"></a>
### AimTrainer_CL_OnDummieKilled

```
void AimTrainer_CL_OnDummieKilled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_OnModeEnter"></a>
### AimTrainer_CL_OnModeEnter

```
void AimTrainer_CL_OnModeEnter(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_OnModeExit"></a>
### AimTrainer_CL_OnModeExit

```
void AimTrainer_CL_OnModeExit(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_PushChallengeFlagToUI"></a>
### AimTrainer_CL_PushChallengeFlagToUI

```
void AimTrainer_CL_PushChallengeFlagToUI(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`
- UI may lag client script reloads -- never let a missing UI symbol kill challenge start.

<a id="AimTrainer_CL_ResetStats"></a>
### AimTrainer_CL_ResetStats

```
void AimTrainer_CL_ResetStats(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_RestartChallengeTimer"></a>
### AimTrainer_CL_RestartChallengeTimer

```
void AimTrainer_CL_RestartChallengeTimer(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_ShowDynStats"></a>
### AimTrainer_CL_ShowDynStats

```
void AimTrainer_CL_ShowDynStats( bool show )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_CL_SyncDevMenuState"></a>
### AimTrainer_CL_SyncDevMenuState

```
void AimTrainer_CL_SyncDevMenuState( int flags, int durationSec, int strafeSpeedTenth, int dummyShield, int straferBody, int straferLegendIdx, int straferAim, int strafeTime, int preset, int straferSlots )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/cl_gamemode_aimtrainer_freeroam.gnut`
- Server truth for DevMenu ON/OFF labels -- flags bitfield + duration + strafer sliders + dummy armor + strafer body/legend.

<a id="AimTrainer_ClearStraferSlots"></a>
### AimTrainer_ClearStraferSlots

```
void AimTrainer_ClearStraferSlots( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_targets.nut`
- Ends every slot; callers destroy the targets through their own despawn path.

<a id="AIMTRAINER_CROUCH_AUTO"></a>
### AIMTRAINER_CROUCH_AUTO

```
const int AIMTRAINER_CROUCH_AUTO = 0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Lab strafer crouch: Auto keeps each strafe pattern's own crouches.

<a id="AIMTRAINER_CROUCH_OFF"></a>
### AIMTRAINER_CROUCH_OFF

```
const int AIMTRAINER_CROUCH_OFF = 1
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_CROUCH_ON"></a>
### AIMTRAINER_CROUCH_ON

```
const int AIMTRAINER_CROUCH_ON = 2
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_DEFAULT_WEAPON"></a>
### AIMTRAINER_DEFAULT_WEAPON

```
const string AIMTRAINER_DEFAULT_WEAPON = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Default freeplay primary if the player has no gun (loadout skin applied on give).

<a id="AimTrainer_DespawnTarget"></a>
### AimTrainer_DespawnTarget

```
void AimTrainer_DespawnTarget( entity player, entity target )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- One target out, NPC or legend bot, with the same pulse as a full clear.

<a id="AimTrainer_DestroyPlayerDummies"></a>
### AimTrainer_DestroyPlayerDummies

```
void AimTrainer_DestroyPlayerDummies( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_DevMenuCmd"></a>
### AimTrainer_DevMenuCmd

```
void AimTrainer_DevMenuCmd( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- ClientCommand "dev_aimtrainer <action> [args...]" -- player is the sender. UI must use this instead of "script DEV_...(gp[0])" which always hits player 0.

<a id="AIMTRAINER_DUMMY_BUDGET"></a>
### AIMTRAINER_DUMMY_BUDGET

```
const int AIMTRAINER_DUMMY_BUDGET = 128
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Global cap across all players on the map (edict / performance guard).

<a id="AimTrainer_EnableDynStatsHUD"></a>
### AimTrainer_EnableDynStatsHUD

```
void AimTrainer_EnableDynStatsHUD( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_EnsureStraferSlots"></a>
### AimTrainer_EnsureStraferSlots

```
void AimTrainer_EnsureStraferSlots( entity player, int count )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_targets.nut`

<a id="AimTrainer_EnterMode"></a>
### AimTrainer_EnterMode

```
void AimTrainer_EnterMode( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Enter "aim trainer mode" -- freeplay kit (infinite ammo / autoreload hit+kill / minimap). Dyn stats HUD is challenge-only (show on BeginTimedChallenge, hide on end).

<a id="AIMTRAINER_FREEROAM_AUTOSPAWN"></a>
### AIMTRAINER_FREEROAM_AUTOSPAWN

```
const int AIMTRAINER_FREEROAM_AUTOSPAWN = 6
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Strafer challenge: the owner's strafer slots, at least one.

<a id="AIMTRAINER_FREEROAM_FLOATING_TARGET"></a>
### AIMTRAINER_FREEROAM_FLOATING_TARGET

```
const int AIMTRAINER_FREEROAM_FLOATING_TARGET = 3
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_FREEROAM_MANUAL"></a>
### AIMTRAINER_FREEROAM_MANUAL

```
const int AIMTRAINER_FREEROAM_MANUAL = 8
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Manual challenge: clock and stats only; targets come from Add Strafer.

<a id="AIMTRAINER_FREEROAM_NONE"></a>
### AIMTRAINER_FREEROAM_NONE

```
const int AIMTRAINER_FREEROAM_NONE = 0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- player.p.aimTrainerFreeroamMode -- hold-R restarts this drill with fresh dummies.

<a id="AIMTRAINER_FREEROAM_POPCORN"></a>
### AIMTRAINER_FREEROAM_POPCORN

```
const int AIMTRAINER_FREEROAM_POPCORN = 2
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_FREEROAM_SKYDIVING"></a>
### AIMTRAINER_FREEROAM_SKYDIVING

```
const int AIMTRAINER_FREEROAM_SKYDIVING = 4
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_FREEROAM_SMOOTHBOT"></a>
### AIMTRAINER_FREEROAM_SMOOTHBOT

```
const int AIMTRAINER_FREEROAM_SMOOTHBOT = 5
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_FREEROAM_TARGET_SWITCH"></a>
### AIMTRAINER_FREEROAM_TARGET_SWITCH

```
const int AIMTRAINER_FREEROAM_TARGET_SWITCH = 1
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_GetBudgetRemaining"></a>
### AimTrainer_GetBudgetRemaining

```
int AimTrainer_GetBudgetRemaining(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_GetChallengeDurationSec"></a>
### AimTrainer_GetChallengeDurationSec

```
int AimTrainer_GetChallengeDurationSec( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_GetDummyCount"></a>
### AimTrainer_GetDummyCount

```
int AimTrainer_GetDummyCount(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_GetDummyOwner"></a>
### AimTrainer_GetDummyOwner

```
entity AimTrainer_GetDummyOwner( entity npc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_GetDummyShieldSetting"></a>
### AimTrainer_GetDummyShieldSetting

```
int AimTrainer_GetDummyShieldSetting( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Dummy armor selection: the player's Lab pick wins once made; before that, inside FR the realm FRDUMMIESHIELDLVL setting is the default. Returns the SELECTION (0=default, 1-4 tier, 10=random) -- spawns roll it through AimTrainer_ResolveDummyShieldLevel.

<a id="AimTrainer_GetPlayerDummies"></a>
### AimTrainer_GetPlayerDummies

```
array<entity> AimTrainer_GetPlayerDummies( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Live strafers owned by this player (autospawn + crosshair spawns).

<a id="AimTrainer_GetStraferSlotCount"></a>
### AimTrainer_GetStraferSlotCount

```
int AimTrainer_GetStraferSlotCount( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_targets.nut`

<a id="AimTrainer_HighlightAfterSpawn"></a>
### AimTrainer_HighlightAfterSpawn

```
void AimTrainer_HighlightAfterSpawn( entity owner, entity target )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_IsDummyOwnedBy"></a>
### AimTrainer_IsDummyOwnedBy

```
bool AimTrainer_IsDummyOwnedBy( entity npc, entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_LegendBots_Init"></a>
### AimTrainer_LegendBots_Init

```
void AimTrainer_LegendBots_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="AIMTRAINER_MAX_STRAFER_SLOTS"></a>
### AIMTRAINER_MAX_STRAFER_SLOTS

```
const int AIMTRAINER_MAX_STRAFER_SLOTS = 6
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Concurrent strafers per player; legend bots also take a server seat each.

<a id="AimTrainer_OnTrainingDummyKilled"></a>
### AimTrainer_OnTrainingDummyKilled

```
void AimTrainer_OnTrainingDummyKilled( entity attacker )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_ParseSwitch"></a>
### AimTrainer_ParseSwitch

```
bool AimTrainer_ParseSwitch( array<string> args, bool current )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- "<verb> 0\|1" sets, a bare verb toggles; the Lab switch sends the value it shows so the two can never drift apart.

<a id="AIMTRAINER_PRE_START_TIME"></a>
### AIMTRAINER_PRE_START_TIME

```
const float AIMTRAINER_PRE_START_TIME = 3.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Description + control freeze before the clock/drill starts (legacy AimTrainer intro).

<a id="AimTrainer_Prefs_MarkDirty"></a>
### AimTrainer_Prefs_MarkDirty

```
void AimTrainer_Prefs_MarkDirty( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_targets.nut`
- Disk writes run on the server frame thread, so setters only mark; one debounced flush covers a burst of menu changes.

<a id="AIMTRAINER_PRESET_CLOSE"></a>
### AIMTRAINER_PRESET_CLOSE

```
const int AIMTRAINER_PRESET_CLOSE = 6
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_PRESET_COUNT"></a>
### AIMTRAINER_PRESET_COUNT

```
const int AIMTRAINER_PRESET_COUNT = 9
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_PRESET_CUSTOM"></a>
### AIMTRAINER_PRESET_CUSTOM

```
const int AIMTRAINER_PRESET_CUSTOM = 3
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_PRESET_DUEL"></a>
### AIMTRAINER_PRESET_DUEL

```
const int AIMTRAINER_PRESET_DUEL = 8
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_PRESET_EASY"></a>
### AIMTRAINER_PRESET_EASY

```
const int AIMTRAINER_PRESET_EASY = 0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Lab target presets; Custom restores the player's own values. Ids are saved in player prefs, so new presets only ever append.

<a id="AIMTRAINER_PRESET_FLICK"></a>
### AIMTRAINER_PRESET_FLICK

```
const int AIMTRAINER_PRESET_FLICK = 7
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_PRESET_HARD"></a>
### AIMTRAINER_PRESET_HARD

```
const int AIMTRAINER_PRESET_HARD = 2
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_PRESET_MEDIUM"></a>
### AIMTRAINER_PRESET_MEDIUM

```
const int AIMTRAINER_PRESET_MEDIUM = 1
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_PRESET_REACTIVE"></a>
### AIMTRAINER_PRESET_REACTIVE

```
const int AIMTRAINER_PRESET_REACTIVE = 5
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_PRESET_TRACKING"></a>
### AIMTRAINER_PRESET_TRACKING

```
const int AIMTRAINER_PRESET_TRACKING = 4
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_QuitMode"></a>
### AimTrainer_QuitMode

```
void AimTrainer_QuitMode( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Full exit: stop session/dummies, drop mode kit, restore minimap + hide dyn stats on client.

<a id="AimTrainer_RegisterDummy"></a>
### AimTrainer_RegisterDummy

```
bool AimTrainer_RegisterDummy( entity owner, entity npc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Register a freshly spawned dummy under owner. Returns false if budget full (caller should Destroy).

<a id="AimTrainer_ResolveDummyShieldLevel"></a>
### AimTrainer_ResolveDummyShieldLevel

```
int AimTrainer_ResolveDummyShieldLevel( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_RespawnStraferSlots"></a>
### AimTrainer_RespawnStraferSlots

```
void AimTrainer_RespawnStraferSlots( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_targets.nut`
- Each slot thread spawns a replacement with the owner's current settings.

<a id="AIMTRAINER_RESTART_OFFER_WINDOW"></a>
### AIMTRAINER_RESTART_OFFER_WINDOW

```
const float AIMTRAINER_RESTART_OFFER_WINDOW = 6.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_RESTART_PROMPT_DURATION"></a>
### AIMTRAINER_RESTART_PROMPT_DURATION

```
const float AIMTRAINER_RESTART_PROMPT_DURATION = 5.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Post-challenge "restart challenge" offer: client prompt lifetime, and the server window that accepts the answer (slack covers the round trip).

<a id="AimTrainer_ServerInit"></a>
### AimTrainer_ServerInit

```
void AimTrainer_ServerInit(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_SIGNAL_CHALLENGE_STOP"></a>
### AIMTRAINER_SIGNAL_CHALLENGE_STOP

```
const string AIMTRAINER_SIGNAL_CHALLENGE_STOP = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_SpawnConduitBeamToTarget"></a>
### AimTrainer_SpawnConduitBeamToTarget

```
void AimTrainer_SpawnConduitBeamToTarget( entity player, entity target )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Chest-to-chest Conduit rope: end on dummy CHESTFOCUS, start CP on player CHESTFOCUS. Lifetime ends with the dummy (OnDestroy/OnDeath) so nothing floats after despawn.

<a id="AimTrainer_StopPlayerSession"></a>
### AimTrainer_StopPlayerSession

```
void AimTrainer_StopPlayerSession( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- End only THIS player's challenge + freeroam threads + owned dummies.

<a id="AIMTRAINER_STRAFE_SPEED_DEFAULT"></a>
### AIMTRAINER_STRAFE_SPEED_DEFAULT

```
const float AIMTRAINER_STRAFE_SPEED_DEFAULT = 1.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_STRAFE_SPEED_MAX"></a>
### AIMTRAINER_STRAFE_SPEED_MAX

```
const float AIMTRAINER_STRAFE_SPEED_MAX = 2.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_STRAFE_SPEED_MIN"></a>
### AIMTRAINER_STRAFE_SPEED_MIN

```
const float AIMTRAINER_STRAFE_SPEED_MIN = 0.5
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Lab strafer sliders. Speed multiplies Flowstate strafe playback rates; infinite health keeps strafing bots at 1+ HP with idle refill.

<a id="AIMTRAINER_STRAFE_TIME_STEPS"></a>
### AIMTRAINER_STRAFE_TIME_STEPS

```
const int AIMTRAINER_STRAFE_TIME_STEPS = 16
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`
- Lab strafe time list length: indices into FRDummie_StrafeDurationIndexToSeconds.

<a id="AIMTRAINER_STRAFER_GOD_REGEN_DURATION"></a>
### AIMTRAINER_STRAFER_GOD_REGEN_DURATION

```
const float AIMTRAINER_STRAFER_GOD_REGEN_DURATION = 1.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AIMTRAINER_STRAFER_GOD_REGEN_IDLE"></a>
### AIMTRAINER_STRAFER_GOD_REGEN_IDLE

```
const float AIMTRAINER_STRAFER_GOD_REGEN_IDLE = 3.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/sh_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_SV_FinishChallenge"></a>
### AimTrainer_SV_FinishChallenge

```
void AimTrainer_SV_FinishChallenge( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- ESC "FINISH CHALLENGE" / DevMenu Stop -- end timed run (recap) + freeroam/dummies. Does not QuitMode (infinite ammo / mode flags stay).

<a id="AimTrainer_SV_OnStatsReset"></a>
### AimTrainer_SV_OnStatsReset

```
void AimTrainer_SV_OnStatsReset( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Hold-R mid-challenge (client remote): full lifecycle restart of the active challenge.

<a id="AimTrainer_SV_RestartLastChallenge"></a>
### AimTrainer_SV_RestartLastChallenge

```
void AimTrainer_SV_RestartLastChallenge( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Client answer to the post-challenge prompt. Client-callable, so the offer window is the authority: outside it, or with a run already live, this is a no-op.

<a id="AimTrainer_SyncDevMenuState"></a>
### AimTrainer_SyncDevMenuState

```
void AimTrainer_SyncDevMenuState( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Push server toggle truth to UI DevMenu labels (hit/shot/kill/dyn/bars/duration). Bitfield avoids multi-bool remote packing issues: hit=1, shot=2, kill=4, dyn=8, bars=16, strafer infinite health=32. Strafe speed rides as tenths (5-20) in its own int; dummy armor rides as the shield selection (0=default, 1-4 tier, 10=random). Appended: strafer body (0=dummy, 1=legend) + strafer legend index (-1=same). Bits past 32: highlight=64, strafer fire=128, fixed spawn=256, strafing=512, crouch mode (AIMTRAINER_CROUCH_*) * 1024. The strafer brain rides as bit 1024 of the strafe time arg; the preset arg car

<a id="AimTrainer_Targets_Init"></a>
### AimTrainer_Targets_Init

```
void AimTrainer_Targets_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_targets.nut`

<a id="AimTrainer_TargetsCmd"></a>
### AimTrainer_TargetsCmd

```
bool AimTrainer_TargetsCmd( entity player, string action, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_targets.nut`
- Returns true when the action belongs here. Difficulty actions only take effect under the Custom preset; anything else re-syncs so the UI shows the preset's values again.

<a id="AimTrainer_UnregisterDummy"></a>
### AimTrainer_UnregisterDummy

```
void AimTrainer_UnregisterDummy( entity npc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="AimTrainer_WaitForIntro"></a>
### AimTrainer_WaitForIntro

```
void AimTrainer_WaitForIntro( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Drill loops call this first so dummies appear only after the description. Caller must already be a thread.

<a id="AimTRoom"></a>
### AimTRoom

```
struct AimTRoom
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
string name = ""
vector player
vector face
vector center
vector mins
vector maxs
```

<a id="AimTRunResult"></a>
### AimTRunResult

```
struct AimTRunResult
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_score.nut`

```
bool ok = false
string error
float score = 0.0
float raw = 0.0
float acc = 0.0
float dmgEff = 0.0
float killEff = 0.0
float mbs = 0.0
float damage = 0.0
float damagePossible = 0.0
float dmgTaken = 0.0
float distance = 0.0
float elapsed = 0.0
int kills = 0
int deaths = 0
int shots = 0
int hits = 0
int overshots = 0
int headshots = 0
int reloads = 0
int expired = 0
float avgSize = 1.0
float avgSpeed = 1.0
float norm = 1.0
float termKill = 0.0
float termHit = 0.0
float termDamage = 0.0
float termTime = 0.0
float termDistance = 0.0
float termMbs = 0.0
float termDeath = 0.0
float termDmgTaken = 0.0
float termReload = 0.0
float termMirror = 0.0
float mirrorDist = 0.0
float antimirrorDist = 0.0
float termSync = 1.0
float termRecoil = 1.0
float sync = 0.0
float strafeTime = 0.0
int strafeWant = -1
int shotsSync = 0
int hitsSync = 0
int shotsOff = 0
int hitsOff = 0
array<float> strafe
array<float> recoil
array<string> sprays
array<float> serSync
array<string> calc
array<float> serScore
array<float> serShots
array<float> serHits
array<float> serDamage
array<float> serKills
array<float> serPossible
```

<a id="AimTScenario"></a>
### AimTScenario

```
struct AimTScenario
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
string id = ""
string name = ""
string author = ""
string description = ""
array<string> tags
int difficulty = 2
string room = " "
bool challenge = true
float timeLimit = 60.0
float scoreToWin = 0.0
int endAfterKills = 0
float timeRefilledByKill = 0.0
bool recoilCoach = false
string strafe = " "
float timescale = 1.0
AimTPlayerDef player
array<AimTBotDef> bots
AimTScoring scoring
AimTAdaptiveDef adaptive
string hash = ""
string canonical = ""
```

<a id="AimTScenarioResult"></a>
### AimTScenarioResult

```
struct AimTScenarioResult
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
bool ok = false
string error = ""
array<string> warnings
AimTScenario sc
```

<a id="AimTSchema_CopyAdaptive"></a>
### AimTSchema_CopyAdaptive

```
void AimTSchema_CopyAdaptive( AimTAdaptiveDef src, AimTAdaptiveDef dst )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_CopyBot"></a>
### AimTSchema_CopyBot

```
void AimTSchema_CopyBot( AimTBotDef src, AimTBotDef dst )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_CopyResult"></a>
### AimTSchema_CopyResult

```
void AimTSchema_CopyResult( AimTScenarioResult src, AimTScenarioResult dst )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_CopyRoom"></a>
### AimTSchema_CopyRoom

```
void AimTSchema_CopyRoom( AimTRoom src, AimTRoom dst )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_CopyScenario"></a>
### AimTSchema_CopyScenario

```
void AimTSchema_CopyScenario( AimTScenario src, AimTScenario dst )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_CopyScoring"></a>
### AimTSchema_CopyScoring

```
void AimTSchema_CopyScoring( AimTScoring src, AimTScoring dst )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_FindKey"></a>
### AimTSchema_FindKey

```
int AimTSchema_FindKey( string sec, string key )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_FormatFloat"></a>
### AimTSchema_FormatFloat

```
string AimTSchema_FormatFloat( float v )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`
- Fixed four-decimal text with trailing zeros removed. Used for canonical scenario text.

<a id="AimTSchema_Keys"></a>
### AimTSchema_Keys

```
array<AimTKeyDef> AimTSchema_Keys(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_KeysFor"></a>
### AimTSchema_KeysFor

```
array<AimTKeyDef> AimTSchema_KeysFor( string sec )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

<a id="AimTSchema_Motions"></a>
### AimTSchema_Motions

```
array<string> AimTSchema_Motions(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`
- Every motion the parser accepts. All but "strafe" move ball targets.

<a id="AimTScoring"></a>
### AimTScoring

```
struct AimTScoring
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_schema.gnut`

```
float perKill = 0.0
float perHit = 0.0
float perDamage = 0.0
float perTime = 0.0
float perDistance = 0.0
float lossPerDeath = 0.0
float lossPerDamageTaken = 0.0
float lossPerReload = 0.0
bool multAccuracy = false
bool multDamageEff = false
bool multDamageEffSqrt = false
bool multKillEff = false
float overshotWindow = 0.25
bool mbs = false
float mbsSpeed1 = 150.0
float mbsSpeed2 = 250.0
float mbsSpeed3 = 350.0
float mbsMult1 = 1.0
float mbsMult2 = 2.0
float mbsMult3 = 3.0
float mbsPoints = 0.0
bool countOffhandShots = false
float mirrorPoints = 0.0
float antimirrorPoints = 0.0
float mirrorCap = 0.0
bool multSync = false
bool multRecoil = false
```

<a id="AimTSettingDef"></a>
### AimTSettingDef

```
struct AimTSettingDef
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_util.gnut`
- kind: 0 bool, 1 enum (value is the option index), 2 float, 3 int

```
string key
int section
int kind
string label
string help
array<string> options
float def
float lo
float hi
float step
bool freeplayOnly
string needs
```

<a id="AimTStoreEntry"></a>
### AimTStoreEntry

```
struct AimTStoreEntry
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

```
bool found = false
string id = ""
string source = ""
AimTScenarioResult res
```

<a id="AimTStoreHistRow"></a>
### AimTStoreHistRow

```
struct AimTStoreHistRow
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

```
int utc = 0
string hash = ""
float score = 0.0
float acc = 0.0
float dmgEff = 0.0
int kills = 0
int deaths = 0
int shots = 0
int hits = 0
float damage = 0.0
float time = 0.0
float sync = -1.0
float reactMs = -1.0
float recoilControl = -1.0
int fullSprays = -1
float recoilPitch = -1.0
float recoilYaw = -1.0
```

<a id="AimTStorePb"></a>
### AimTStorePb

```
struct AimTStorePb
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

```
bool has = false
float score = 0.0
float acc = 0.0
```

<a id="AimTStorePlaylist"></a>
### AimTStorePlaylist

```
struct AimTStorePlaylist
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

```
bool ok = false
string error = ""
string id = ""
string name = ""
array<string> ids = []
array<int> plays = []
array<int> done = []
int order = 0
bool skip = false
int cursor = 0
```

<a id="AimTStoreRun"></a>
### AimTStoreRun

```
struct AimTStoreRun
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/_aimt_store.nut`

```
string id = ""
string hash = ""
string scenarioName = ""
string weapon = ""
float score = 0.0
float acc = 0.0
float dmgEff = 0.0
float killEff = 0.0
int kills = 0
int deaths = 0
int shots = 0
int hits = 0
int overshots = 0
float damage = 0.0
float damagePossible = 0.0
float mbsPoints = 0.0
float damageTaken = 0.0
float timeSec = 0.0
float timeRemaining = 0.0
float sync = -1.0
float reactMs = -1.0
float recoilControl = -1.0
int fullSprays = -1
float recoilPitch = -1.0
float recoilYaw = -1.0
```

<a id="AIR_DROP_BAD_PLACE_RADIUS"></a>
### AIR_DROP_BAD_PLACE_RADIUS

```
const int AIR_DROP_BAD_PLACE_RADIUS = 196
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="AIRDROPEXTRA_ANIMATION"></a>
### AIRDROPEXTRA_ANIMATION

```
const string AIRDROPEXTRA_ANIMATION = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtra_Init"></a>
### AirdropExtra_Init

```
void AirdropExtra_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganazaAddAirdropPodToTrackedArray"></a>
### AirdropExtravaganazaAddAirdropPodToTrackedArray

```
void AirdropExtravaganazaAddAirdropPodToTrackedArray( entity airdropPod, vector origin )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganazaCleanupPod"></a>
### AirdropExtravaganazaCleanupPod

```
void AirdropExtravaganazaCleanupPod( entity pod, float delay )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganza_CreateNewClusterEntity"></a>
### AirdropExtravaganza_CreateNewClusterEntity

```
void AirdropExtravaganza_CreateNewClusterEntity( vector origin, int rarity, float clusterRadius = 2000.0 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganza_GetClusterEntities"></a>
### AirdropExtravaganza_GetClusterEntities

```
array<entity> AirdropExtravaganza_GetClusterEntities(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganza_GetTrackedAirdropPods"></a>
### AirdropExtravaganza_GetTrackedAirdropPods

```
array<entity> AirdropExtravaganza_GetTrackedAirdropPods(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganza_RegisterNetworking"></a>
### AirdropExtravaganza_RegisterNetworking

```
void AirdropExtravaganza_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganza_ThrowExtraLootForPod"></a>
### AirdropExtravaganza_ThrowExtraLootForPod

```
void AirdropExtravaganza_ThrowExtraLootForPod( entity dropPod, int lootCountPerDoor )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganza_ThrowThrowExtraLootForPodDoor"></a>
### AirdropExtravaganza_ThrowThrowExtraLootForPodDoor

```
void AirdropExtravaganza_ThrowThrowExtraLootForPodDoor( vector origin, vector forwardVector, string lootgroup, int count )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganzaAirdropCluster"></a>
### AirdropExtravaganzaAirdropCluster

```
void AirdropExtravaganzaAirdropCluster( string animation, vector origin, vector angles, int rarityTier, int count, int airdropSpeed = eAirdropSpeed.STANDARD )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganzaDropRespawnCluster"></a>
### AirdropExtravaganzaDropRespawnCluster

```
void AirdropExtravaganzaDropRespawnCluster( entity beacon, entity respawnBeacon, array<entity> players )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="AirdropExtravaganzaRunInitialDropList"></a>
### AirdropExtravaganzaRunInitialDropList

```
void AirdropExtravaganzaRunInitialDropList( array <AirdropRoundData> pregameAirdropData )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_airdropextra.nut`

<a id="ARENAS_AIRDROP_ANIMATION"></a>
### ARENAS_AIRDROP_ANIMATION

```
const string ARENAS_AIRDROP_ANIMATION = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_AIRDROP_DELAY"></a>
### ARENAS_AIRDROP_DELAY

```
const float ARENAS_AIRDROP_DELAY = 20.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_BACKGROUND_SKIN_INDEX"></a>
### ARENAS_BACKGROUND_SKIN_INDEX

```
const int ARENAS_BACKGROUND_SKIN_INDEX = 20
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_BACKGROUND_SKIN_INDEX_DEFAULT"></a>
### ARENAS_BACKGROUND_SKIN_INDEX_DEFAULT

```
const int ARENAS_BACKGROUND_SKIN_INDEX_DEFAULT = 20
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ARENAS_CANISTER_REWARD"></a>
### ARENAS_CANISTER_REWARD

```
const int ARENAS_CANISTER_REWARD = 200
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="ARENAS_DEFAULT_MINIMAP_ZOOM"></a>
### ARENAS_DEFAULT_MINIMAP_ZOOM

```
const float ARENAS_DEFAULT_MINIMAP_ZOOM = 2.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_FindStoreRef"></a>
### Arenas_FindStoreRef

```
string Arenas_FindStoreRef( entity player, string itemRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`
- Store ref for a ref the buy menu sends (store ref, loot/perk ref, or passive name); "" if it is not sold.

<a id="Arenas_GetCashAmountForRound"></a>
### Arenas_GetCashAmountForRound

```
int Arenas_GetCashAmountForRound( int round )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`; differs between VMs

<a id="Arenas_GetCashAmountForRound"></a>
### Arenas_GetCashAmountForRound

```
int Arenas_GetCashAmountForRound( int round, entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`; differs between VMs

<a id="Arenas_GetCashPerCanister"></a>
### Arenas_GetCashPerCanister

```
int Arenas_GetCashPerCanister(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_GetCashPerLostRoundForLossStreak"></a>
### Arenas_GetCashPerLostRoundForLossStreak

```
int Arenas_GetCashPerLostRoundForLossStreak(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_GetCashRewardPerKill"></a>
### Arenas_GetCashRewardPerKill

```
int Arenas_GetCashRewardPerKill(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_GetIsBanWeaponPermanent"></a>
### Arenas_GetIsBanWeaponPermanent

```
bool Arenas_GetIsBanWeaponPermanent(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_GetItemCostByRef"></a>
### Arenas_GetItemCostByRef

```
int Arenas_GetItemCostByRef( entity player, string itemRef )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="Arenas_GetItemCountToGive"></a>
### Arenas_GetItemCountToGive

```
int Arenas_GetItemCountToGive( entity player, string itemRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`
- Heal packs give more than one item per purchase.

<a id="Arenas_GetItemMaxCount"></a>
### Arenas_GetItemMaxCount

```
int Arenas_GetItemMaxCount( entity player, string itemRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`
- For an ultimate this is its cooldown in rounds.

<a id="Arenas_GetMaxTies"></a>
### Arenas_GetMaxTies

```
int Arenas_GetMaxTies(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_GetNumPurchasedItemRuis"></a>
### Arenas_GetNumPurchasedItemRuis

```
int Arenas_GetNumPurchasedItemRuis(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_GetNumRoundsBeforeLossStreak"></a>
### Arenas_GetNumRoundsBeforeLossStreak

```
int Arenas_GetNumRoundsBeforeLossStreak(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_GetOpposingTeam"></a>
### Arenas_GetOpposingTeam

```
int Arenas_GetOpposingTeam( int myTeam )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_GetPlayerAbilityAmmoCount"></a>
### Arenas_GetPlayerAbilityAmmoCount

```
int Arenas_GetPlayerAbilityAmmoCount( entity player, int offHandSlot, bool isForDisplay )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_GetPlayerAbilityMaxAmmoCount"></a>
### Arenas_GetPlayerAbilityMaxAmmoCount

```
int Arenas_GetPlayerAbilityMaxAmmoCount( entity player, int offHandSlot, bool isForDisplay )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_GetPurchasedItemRui"></a>
### Arenas_GetPurchasedItemRui

```
var Arenas_GetPurchasedItemRui( int index )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_GetTeammatePurchasedItemRuiIndex"></a>
### Arenas_GetTeammatePurchasedItemRuiIndex

```
int Arenas_GetTeammatePurchasedItemRuiIndex( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_GetTeammatePurchasedItemRuis"></a>
### Arenas_GetTeammatePurchasedItemRuis

```
var Arenas_GetTeammatePurchasedItemRuis( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_GetTeamWins"></a>
### Arenas_GetTeamWins

```
int Arenas_GetTeamWins( int team )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_GetWeaponAmmoAmountPerFiring"></a>
### Arenas_GetWeaponAmmoAmountPerFiring

```
int Arenas_GetWeaponAmmoAmountPerFiring( entity weapon )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_common.nut`

<a id="Arenas_GetWeaponDataDataTable"></a>
### Arenas_GetWeaponDataDataTable

```
var Arenas_GetWeaponDataDataTable(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_GetWeaponStartingAmmo"></a>
### Arenas_GetWeaponStartingAmmo

```
int Arenas_GetWeaponStartingAmmo( string weaponRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`
- Reserve ammo a newly bought weapon comes with (arenas_weapon_data startingAmmo).

<a id="Arenas_GetWinBy2MaxTies"></a>
### Arenas_GetWinBy2MaxTies

```
int Arenas_GetWinBy2MaxTies( string gameMode )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_GetWinBy2MinScore"></a>
### Arenas_GetWinBy2MinScore

```
int Arenas_GetWinBy2MinScore( string gameMode )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_HasUpgradePrereq"></a>
### Arenas_HasUpgradePrereq

```
bool Arenas_HasUpgradePrereq( entity player, string storeRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="ARENAS_IGNORE_DEFAULT_COUNT_IDENTIFIER"></a>
### ARENAS_IGNORE_DEFAULT_COUNT_IDENTIFIER

```
const int ARENAS_IGNORE_DEFAULT_COUNT_IDENTIFIER = -2
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_IsAkimboLine"></a>
### Arenas_IsAkimboLine

```
bool Arenas_IsAkimboLine( string weaponRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="Arenas_IsFinalRound"></a>
### Arenas_IsFinalRound

```
bool Arenas_IsFinalRound(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_IsMatchComplete"></a>
### Arenas_IsMatchComplete

```
bool Arenas_IsMatchComplete(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_IsPlayerAbandoning"></a>
### Arenas_IsPlayerAbandoning

```
bool Arenas_IsPlayerAbandoning( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ARENAS_KILL_REWARD"></a>
### ARENAS_KILL_REWARD

```
const int ARENAS_KILL_REWARD = 75
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="ARENAS_MATCHEND_COMMENTARY_DEALY"></a>
### ARENAS_MATCHEND_COMMENTARY_DEALY

```
const float ARENAS_MATCHEND_COMMENTARY_DEALY = 2.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_MAX_CASH"></a>
### ARENAS_MAX_CASH

```
const int ARENAS_MAX_CASH = 3500
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="ARENAS_MAX_STORE_INDEX"></a>
### ARENAS_MAX_STORE_INDEX

```
const int ARENAS_MAX_STORE_INDEX = 1023
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="Arenas_OnBuyMenuClose"></a>
### Arenas_OnBuyMenuClose

```
void Arenas_OnBuyMenuClose(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_OnBuyMenuOpen"></a>
### Arenas_OnBuyMenuOpen

```
void Arenas_OnBuyMenuOpen(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_OnCurrentCashChanged"></a>
### Arenas_OnCurrentCashChanged

```
void Arenas_OnCurrentCashChanged( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="ARENAS_ONKILL_BC_DELAY"></a>
### ARENAS_ONKILL_BC_DELAY

```
const float ARENAS_ONKILL_BC_DELAY = 3.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_OpenBuyMenu"></a>
### Arenas_OpenBuyMenu

```
void Arenas_OpenBuyMenu( float endTime, bool playIntroTransition = false )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_OpenPostRoundSummary"></a>
### Arenas_OpenPostRoundSummary

```
void Arenas_OpenPostRoundSummary( int leftTeam, int rightTeam, float endTime )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_post_round_summary.nut`

<a id="Arenas_PopulatePlayerLoadouts"></a>
### Arenas_PopulatePlayerLoadouts

```
void Arenas_PopulatePlayerLoadouts( var playerRui, array<var> squadmateRuis )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_PopulatePrematchInfoRui"></a>
### Arenas_PopulatePrematchInfoRui

```
void Arenas_PopulatePrematchInfoRui( var rui, int leftTeam, int rightTeam )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_PopulateSummaryDataStrings"></a>
### Arenas_PopulateSummaryDataStrings

```
void Arenas_PopulateSummaryDataStrings( SquadSummaryPlayerData data )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Arenas_PopulateTeamRuis"></a>
### Arenas_PopulateTeamRuis

```
void Arenas_PopulateTeamRuis( var rui, int team, array<entity> teamPlayers, string side )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_common.nut`

<a id="ARENAS_PREMATCH_MINIMAP_ZOOM"></a>
### ARENAS_PREMATCH_MINIMAP_ZOOM

```
const float ARENAS_PREMATCH_MINIMAP_ZOOM = 3.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_RING_ACTIVATION_DELAY"></a>
### ARENAS_RING_ACTIVATION_DELAY

```
const float ARENAS_RING_ACTIVATION_DELAY = 30.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_ROUND_PER_LOSE_CASH"></a>
### ARENAS_ROUND_PER_LOSE_CASH

```
const int ARENAS_ROUND_PER_LOSE_CASH = 200
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="ARENAS_ROUNDEND_BC_DELAY"></a>
### ARENAS_ROUNDEND_BC_DELAY

```
const float ARENAS_ROUNDEND_BC_DELAY = 2.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_ROUNDEND_DELAY"></a>
### ARENAS_ROUNDEND_DELAY

```
const float ARENAS_ROUNDEND_DELAY = 2.75
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_ROUNDSTART_BC_DELAY"></a>
### ARENAS_ROUNDSTART_BC_DELAY

```
const float ARENAS_ROUNDSTART_BC_DELAY = 4.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_ServerGamemode_Init"></a>
### Arenas_ServerGamemode_Init

```
void Arenas_ServerGamemode_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/_gamemode_arenas.nut`
- INITIALIZATION

<a id="Arenas_ServerInit"></a>
### Arenas_ServerInit

```
void Arenas_ServerInit(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="Arenas_SharedInit"></a>
### Arenas_SharedInit

```
void Arenas_SharedInit(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`
- R5V init entry points

<a id="ARENAS_SPAWNROOMWALL_DISSOLVE_SOUND"></a>
### ARENAS_SPAWNROOMWALL_DISSOLVE_SOUND

```
const string ARENAS_SPAWNROOMWALL_DISSOLVE_SOUND = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_SPAWNROOMWALL_SOUND_EVENT_NAME"></a>
### ARENAS_SPAWNROOMWALL_SOUND_EVENT_NAME

```
const string ARENAS_SPAWNROOMWALL_SOUND_EVENT_NAME = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ARENAS_TACTICAL_CHARGE"></a>
### ARENAS_TACTICAL_CHARGE

```
const string ARENAS_TACTICAL_CHARGE = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_TrackOffhandWeaponRui"></a>
### Arenas_TrackOffhandWeaponRui

```
void Arenas_TrackOffhandWeaponRui( var rui, entity offhandWeapon )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_TryOpenBuyMenu"></a>
### Arenas_TryOpenBuyMenu

```
void Arenas_TryOpenBuyMenu(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ARENAS_ULTIMATE_CHARGE"></a>
### ARENAS_ULTIMATE_CHARGE

```
const string ARENAS_ULTIMATE_CHARGE = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="ARENAS_WEAPON_DEFAULT_COUNT_IDENTIFIER"></a>
### ARENAS_WEAPON_DEFAULT_COUNT_IDENTIFIER

```
const int ARENAS_WEAPON_DEFAULT_COUNT_IDENTIFIER = -1
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="Arenas_WeaponLineRef"></a>
### Arenas_WeaponLineRef

```
string Arenas_WeaponLineRef( string weaponRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`
- The weapon an upgrade line is built on. Akimbo pairs are their own line (mp_weapon_semipistol_akimbo_whiteset -> _akimbo_blueset -> _akimbo_purpleset).

<a id="ARMOR_SLOT"></a>
### ARMOR_SLOT

```
const string ARMOR_SLOT = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="AssignLegendToGroup"></a>
### AssignLegendToGroup

```
void AssignLegendToGroup( int index, array<entity> players )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="AutoCards_ServerCallback_RetrievalNotice"></a>
### AutoCards_ServerCallback_RetrievalNotice

```
void AutoCards_ServerCallback_RetrievalNotice(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="BACKPACK_SLOT"></a>
### BACKPACK_SLOT

```
const string BACKPACK_SLOT = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="bAfkToRest"></a>
### bAfkToRest

```
bool bAfkToRest(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="BannerAssets_BannerVisibilityMover"></a>
### BannerAssets_BannerVisibilityMover

```
vector BannerAssets_BannerVisibilityMover( vector eyePos, vector eyeAngles, vector initialPosition, vector initialAngles, float bannerWidth, float bannerHeight, float adjustmentDistance = 5.0, float maxIterations = 1000 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`
- Trace-based nudge so waiting-room banner sits in free LOS from rest area.

<a id="BannerAssets_GroupAppendAsset"></a>
### BannerAssets_GroupAppendAsset

```
void BannerAssets_GroupAppendAsset( string groupName, int assetIdRef, bool bLoopVideo = false, string assetName = "", string assetResourceRef = "" )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="BannerAssets_Init"></a>
### BannerAssets_Init

```
void BannerAssets_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="BannerAssets_IsEnabled"></a>
### BannerAssets_IsEnabled

```
bool BannerAssets_IsEnabled(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="BannerAssets_RegisterGroup"></a>
### BannerAssets_RegisterGroup

```
void BannerAssets_RegisterGroup( string name, LocPair groupLoc, float width, float height, float alpha = -1.0, float startDelay = 0, bool isVisible = true, int cycleTime = 10, bool useRandom = false, float intermediateTime = 2.00, int fadeSpeed = SLOWEST )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="BannerAssets_SetAllAssetsFunc"></a>
### BannerAssets_SetAllAssetsFunc

```
void BannerAssets_SetAllAssetsFunc( void functionref() callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="BannerAssets_SetAllGroupsFunc"></a>
### BannerAssets_SetAllGroupsFunc

```
void BannerAssets_SetAllGroupsFunc( void functionref() callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="BannerAssets_SetEnabled"></a>
### BannerAssets_SetEnabled

```
void BannerAssets_SetEnabled( bool state )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="BannerImages_1v1Init"></a>
### BannerImages_1v1Init

```
void BannerImages_1v1Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="BattleRush_ClientCallback_PlayJumpMusic"></a>
### BattleRush_ClientCallback_PlayJumpMusic

```
void BattleRush_ClientCallback_PlayJumpMusic( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="BattleRush_ClientCallback_StopMusic"></a>
### BattleRush_ClientCallback_StopMusic

```
void BattleRush_ClientCallback_StopMusic( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="BattleRush_PlayEndMusic"></a>
### BattleRush_PlayEndMusic

```
void BattleRush_PlayEndMusic( int winningSquad )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="BattleRush_ServerCallback_PlayGameplayMusic"></a>
### BattleRush_ServerCallback_PlayGameplayMusic

```
void BattleRush_ServerCallback_PlayGameplayMusic(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="BattleRush_ServerCallback_PlayJumpMusic"></a>
### BattleRush_ServerCallback_PlayJumpMusic

```
void BattleRush_ServerCallback_PlayJumpMusic(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="BattleRush_ServerCallback_PlayMatchEndMusic"></a>
### BattleRush_ServerCallback_PlayMatchEndMusic

```
void BattleRush_ServerCallback_PlayMatchEndMusic( bool didSquadWin )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="BattleRush_ServerCallback_UpdateMusicRampLevel"></a>
### BattleRush_ServerCallback_UpdateMusicRampLevel

```
void BattleRush_ServerCallback_UpdateMusicRampLevel( int rampLevel )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="BattleRush_StopCharSelectMusic"></a>
### BattleRush_StopCharSelectMusic

```
void BattleRush_StopCharSelectMusic(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="bBotEnabled"></a>
### bBotEnabled

```
bool bBotEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="Beamstick_SetupEndorsementCrafterUISkin"></a>
### Beamstick_SetupEndorsementCrafterUISkin

```
void Beamstick_SetupEndorsementCrafterUISkin(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_beamstick.gnut`

<a id="BEAST_COLOR_SEC"></a>
### BEAST_COLOR_SEC

```
const vector BEAST_COLOR_SEC = <0.188, 0.831, 0.329>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="BeginAOEHeal"></a>
### BeginAOEHeal

```
void BeginAOEHeal( entity ent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_campfire.nut`

<a id="bGlobalStats"></a>
### bGlobalStats

```
bool bGlobalStats(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="bIsCoachingMode"></a>
### bIsCoachingMode

```
bool bIsCoachingMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="bLog"></a>
### bLog

```
bool bLog(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="CalcSecondsAliveForPlayer"></a>
### CalcSecondsAliveForPlayer

```
int CalcSecondsAliveForPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="CalculateWeightedPlayerGroupCenter"></a>
### CalculateWeightedPlayerGroupCenter

```
vector CalculateWeightedPlayerGroupCenter( array<entity> players )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_frontline.gnut`

<a id="CameraLerpTrainThread"></a>
### CameraLerpTrainThread

```
void CameraLerpTrainThread( entity player, vector estimatedCameraStart, entity trainMover, bool isGameStartLerp )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="Campfire_Init"></a>
### Campfire_Init

```
void Campfire_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_campfire.nut`
- Initialization /////

<a id="Campfire_IsEnabled"></a>
### Campfire_IsEnabled

```
bool Campfire_IsEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_campfire.nut`

<a id="Campfire_IsPlayerInCampfire"></a>
### Campfire_IsPlayerInCampfire

```
bool Campfire_IsPlayerInCampfire( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_campfire.nut`

<a id="Campfire_PlaceCampfire"></a>
### Campfire_PlaceCampfire

```
void Campfire_PlaceCampfire( vector coordinates, float radius = CAMPFIRE_RADIUS, vector angles = <0,0,0>, string overrideName = "" )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_campfire.nut`

<a id="CAMPFIRE_SCRIPT_NAME"></a>
### CAMPFIRE_SCRIPT_NAME

```
const string CAMPFIRE_SCRIPT_NAME = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_campfire.nut`

<a id="CAMPFIRE_TARGET_NAME"></a>
### CAMPFIRE_TARGET_NAME

```
const string CAMPFIRE_TARGET_NAME = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_campfire.nut`

<a id="Campfire_ToggleAOE"></a>
### Campfire_ToggleAOE

```
void Campfire_ToggleAOE( entity ent, bool isActive )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_campfire.nut`

<a id="CanFindPathToGoal"></a>
### CanFindPathToGoal

```
bool CanFindPathToGoal( vector origin, vector stationOrigin, int tryCount )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="CanRecruitOrRevivePlayer"></a>
### CanRecruitOrRevivePlayer

```
bool CanRecruitOrRevivePlayer( entity reviver, entity target )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_recruit.nut`

<a id="CanReportPlayer"></a>
### CanReportPlayer

```
bool CanReportPlayer( entity target )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="CC_1v1_AcceptChallenges"></a>
### CC_1v1_AcceptChallenges

```
void CC_1v1_AcceptChallenges( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_1v1_CamoColor"></a>
### CC_1v1_CamoColor

```
void CC_1v1_CamoColor( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_1v1_IBMM"></a>
### CC_1v1_IBMM

```
void CC_1v1_IBMM( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_1v1_MaxEnemyLatency"></a>
### CC_1v1_MaxEnemyLatency

```
void CC_1v1_MaxEnemyLatency( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_1v1_MaxIBMMTime"></a>
### CC_1v1_MaxIBMMTime

```
void CC_1v1_MaxIBMMTime( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_1v1_SetIBMMWaitTime"></a>
### CC_1v1_SetIBMMWaitTime

```
void CC_1v1_SetIBMMWaitTime( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_1v1_ShowInputBanner"></a>
### CC_1v1_ShowInputBanner

```
void CC_1v1_ShowInputBanner( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_1v1_ShowVsUI"></a>
### CC_1v1_ShowVsUI

```
void CC_1v1_ShowVsUI( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_1v1_StartInRest"></a>
### CC_1v1_StartInRest

```
void CC_1v1_StartInRest( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`
- 1v1 Settings Client Commands

<a id="CC_1v1_ToggleRest"></a>
### CC_1v1_ToggleRest

```
void CC_1v1_ToggleRest( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="CC_AimTrainer_CloseWeaponSelector"></a>
### CC_AimTrainer_CloseWeaponSelector

```
void CC_AimTrainer_CloseWeaponSelector( entity player, array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="CC_AimTrainer_SelectWeaponSlot"></a>
### CC_AimTrainer_SelectWeaponSlot

```
void CC_AimTrainer_SelectWeaponSlot( entity player, array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="CC_MenuGiveAimTrainerWeapon"></a>
### CC_MenuGiveAimTrainerWeapon

```
void CC_MenuGiveAimTrainerWeapon( entity player, array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="CHALLENGE_OFFER_TTL"></a>
### CHALLENGE_OFFER_TTL

```
const float CHALLENGE_OFFER_TTL = 20.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="CHALLENGE_SEND_COOLDOWN"></a>
### CHALLENGE_SEND_COOLDOWN

```
const float CHALLENGE_SEND_COOLDOWN = 10.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="ChallengesStruct"></a>
### ChallengesStruct

```
struct ChallengesStruct
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

```
entity player
table<int,float> challengers = {}
bool isValid
```

<a id="ChangeHUDVisibilityWhenInCryptoDrone"></a>
### ChangeHUDVisibilityWhenInCryptoDrone

```
void ChangeHUDVisibilityWhenInCryptoDrone( bool isInCryptoDrone = false )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="CHARACTER_SELECT_3D_SQUAD_TIME"></a>
### CHARACTER_SELECT_3D_SQUAD_TIME

```
const float CHARACTER_SELECT_3D_SQUAD_TIME = 8.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CHARACTER_SELECT_CHARACTER_LOCK_DURATION"></a>
### CHARACTER_SELECT_CHARACTER_LOCK_DURATION

```
const float CHARACTER_SELECT_CHARACTER_LOCK_DURATION = 0.5
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CHARACTER_SELECT_CLOSE_TRANSITION_DURATION"></a>
### CHARACTER_SELECT_CLOSE_TRANSITION_DURATION

```
const float CHARACTER_SELECT_CLOSE_TRANSITION_DURATION = 3.0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CHARACTER_SELECT_FINISHED_HOLD_DURATION"></a>
### CHARACTER_SELECT_FINISHED_HOLD_DURATION

```
const float CHARACTER_SELECT_FINISHED_HOLD_DURATION = 2.5
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CHARACTER_SELECT_OPEN_TRANSITION_DURATION"></a>
### CHARACTER_SELECT_OPEN_TRANSITION_DURATION

```
const float CHARACTER_SELECT_OPEN_TRANSITION_DURATION = 3.0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CHARACTER_SELECT_PRE_PICK_COUNTDOWN_DURATION"></a>
### CHARACTER_SELECT_PRE_PICK_COUNTDOWN_DURATION

```
const float CHARACTER_SELECT_PRE_PICK_COUNTDOWN_DURATION = 4.0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CHARACTER_SELECT_SCENE_ROTATE_DURATION"></a>
### CHARACTER_SELECT_SCENE_ROTATE_DURATION

```
const float CHARACTER_SELECT_SCENE_ROTATE_DURATION = 4.0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharacterGuidRefToIndex"></a>
### CharacterGuidRefToIndex

```
int CharacterGuidRefToIndex( string numRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="CharacterSelectIsLockStep"></a>
### CharacterSelectIsLockStep

```
bool CharacterSelectIsLockStep(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetAllSquadIntroEnabled"></a>
### CharSelect_GetAllSquadIntroEnabled

```
bool CharSelect_GetAllSquadIntroEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetGladiatorCardsEnabled"></a>
### CharSelect_GetGladiatorCardsEnabled

```
bool CharSelect_GetGladiatorCardsEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetIntroCountdownDuration"></a>
### CharSelect_GetIntroCountdownDuration

```
float CharSelect_GetIntroCountdownDuration(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetIntroMusicStartTime"></a>
### CharSelect_GetIntroMusicStartTime

```
float CharSelect_GetIntroMusicStartTime(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetIntroTransitionDuration"></a>
### CharSelect_GetIntroTransitionDuration

```
float CharSelect_GetIntroTransitionDuration(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetMVPGladCardEnabled"></a>
### CharSelect_GetMVPGladCardEnabled

```
bool CharSelect_GetMVPGladCardEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetOutroAllSquadsPresentDuration"></a>
### CharSelect_GetOutroAllSquadsPresentDuration

```
float CharSelect_GetOutroAllSquadsPresentDuration(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetOutroChampionPresentDuration"></a>
### CharSelect_GetOutroChampionPresentDuration

```
float CharSelect_GetOutroChampionPresentDuration(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetOutroMVPPresentDuration"></a>
### CharSelect_GetOutroMVPPresentDuration

```
float CharSelect_GetOutroMVPPresentDuration(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetOutroSceneChangeDuration"></a>
### CharSelect_GetOutroSceneChangeDuration

```
float CharSelect_GetOutroSceneChangeDuration(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetOutroSquadPresentDuration"></a>
### CharSelect_GetOutroSquadPresentDuration

```
float CharSelect_GetOutroSquadPresentDuration(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetOutroTransitionDuration"></a>
### CharSelect_GetOutroTransitionDuration

```
float CharSelect_GetOutroTransitionDuration(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetPickingDelayAfterAll"></a>
### CharSelect_GetPickingDelayAfterAll

```
float CharSelect_GetPickingDelayAfterAll(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetPickingDelayAfterEachLock"></a>
### CharSelect_GetPickingDelayAfterEachLock

```
float CharSelect_GetPickingDelayAfterEachLock(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetPickingDelayBeforeAll"></a>
### CharSelect_GetPickingDelayBeforeAll

```
float CharSelect_GetPickingDelayBeforeAll(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetPickingDelayOnFirst"></a>
### CharSelect_GetPickingDelayOnFirst

```
float CharSelect_GetPickingDelayOnFirst(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetPickingSingleDurationMax"></a>
### CharSelect_GetPickingSingleDurationMax

```
float CharSelect_GetPickingSingleDurationMax(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetPickingSingleDurationMin"></a>
### CharSelect_GetPickingSingleDurationMin

```
float CharSelect_GetPickingSingleDurationMin(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetSquad3dPresentationDuration"></a>
### CharSelect_GetSquad3dPresentationDuration

```
float CharSelect_GetSquad3dPresentationDuration(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetSquad3dPresentationEnabled"></a>
### CharSelect_GetSquad3dPresentationEnabled

```
bool CharSelect_GetSquad3dPresentationEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CharSelect_GetSquadIntroEnabled"></a>
### CharSelect_GetSquadIntroEnabled

```
bool CharSelect_GetSquadIntroEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="CheckRate"></a>
### CheckRate

```
bool CheckRate( entity player, string key = DEFAULT_RATE_KEY, float rate = COMMAND_RATE_LIMIT, bool notify = NOTIFY_RATELIMIT_FAILED )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Returns false when rate-limited. rateLimitTable is ServerPlayerStruct-only.

<a id="CircleAnnouncementsEnable"></a>
### CircleAnnouncementsEnable

```
void CircleAnnouncementsEnable( bool state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="CircleAnnouncementsEnabled"></a>
### CircleAnnouncementsEnabled

```
bool CircleAnnouncementsEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="CircleBannerAnnouncementsEnable"></a>
### CircleBannerAnnouncementsEnable

```
void CircleBannerAnnouncementsEnable( bool state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="CL_1v1_RegisterNetworkFunctions"></a>
### CL_1v1_RegisterNetworkFunctions

```
void CL_1v1_RegisterNetworkFunctions(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="Cl_Classic_Movement"></a>
### Cl_Classic_Movement

```
void Cl_Classic_Movement(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- +-+- +-++-++-+-+-+ +-++-+- -+-++-++-+++++-+ ? ? +-?+-++-+?? ???? ?+++++? ???+? ??? ? +-+--+- -+-++-+-+-+ - -+-+ ++ +-+- -+-++++ -

<a id="Cl_Classic_Movement_AutoBHOP"></a>
### Cl_Classic_Movement_AutoBHOP

```
void Cl_Classic_Movement_AutoBHOP(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="Cl_FS_Scenarios_Init"></a>
### Cl_FS_Scenarios_Init

```
void Cl_FS_Scenarios_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`

<a id="Cl_FS_Scenarios_ScoreBarRules"></a>
### Cl_FS_Scenarios_ScoreBarRules

```
void Cl_FS_Scenarios_ScoreBarRules( var gamestateRui, entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`

<a id="Cl_Gamemode1v1_Init"></a>
### Cl_Gamemode1v1_Init

```
void Cl_Gamemode1v1_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="Cl_GamemodeInstagib_Init"></a>
### Cl_GamemodeInstagib_Init

```
void Cl_GamemodeInstagib_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/cl_gamemode_instagib.nut`

<a id="Cl_GetPlaylistUIRules"></a>
### Cl_GetPlaylistUIRules

```
string Cl_GetPlaylistUIRules(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Cl_MovementGym_Init"></a>
### Cl_MovementGym_Init

```
void Cl_MovementGym_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- -+++-+-+-+-++-++-+ ????? ? ?+-? ? +? -+++- - -- - - +-+

<a id="CL_RecruitModeUnitFrames_Init"></a>
### CL_RecruitModeUnitFrames_Init

```
void CL_RecruitModeUnitFrames_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_recruit.nut`

<a id="CL_ScoreUpdate"></a>
### CL_ScoreUpdate

```
void CL_ScoreUpdate( int team, int score )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ClearAllNotifications"></a>
### ClearAllNotifications

```
void ClearAllNotifications(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="ClearCustomPlayerInfoColor"></a>
### ClearCustomPlayerInfoColor

```
void ClearCustomPlayerInfoColor( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ClearNotifications"></a>
### ClearNotifications

```
void ClearNotifications( entity player, int panelID = -1 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`

<a id="ClearPlayerIntroDropSettings"></a>
### ClearPlayerIntroDropSettings

```
void ClearPlayerIntroDropSettings( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClGamemodeSurvival_Init"></a>
### ClGamemodeSurvival_Init

```
void ClGamemodeSurvival_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ClientCallback_Control_PlayerRespawningFromMenu"></a>
### ClientCallback_Control_PlayerRespawningFromMenu

```
void ClientCallback_Control_PlayerRespawningFromMenu( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ClientCallback_Control_ProcessRespawnChoice"></a>
### ClientCallback_Control_ProcessRespawnChoice

```
void ClientCallback_Control_ProcessRespawnChoice( entity player, int respawnChoice )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Callback from the Client with the players respawn choice

<a id="ClientCallback_FS_1v1_PodiumEmote"></a>
### ClientCallback_FS_1v1_PodiumEmote

```
void ClientCallback_FS_1v1_PodiumEmote( entity player, int emoteGUID )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ClientCallback_FS_1v1_PodiumTbag"></a>
### ClientCallback_FS_1v1_PodiumTbag

```
void ClientCallback_FS_1v1_PodiumTbag( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ClientCallback_LoadoutSelection_OnLoadoutSelectMenuClose"></a>
### ClientCallback_LoadoutSelection_OnLoadoutSelectMenuClose

```
void ClientCallback_LoadoutSelection_OnLoadoutSelectMenuClose( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Trigger callbacks letting scripts know that the loadout select menu has been closed

<a id="ClientCallback_LoadoutSelection_OnLoadoutSelectMenuLoadoutSelected"></a>
### ClientCallback_LoadoutSelection_OnLoadoutSelectMenuLoadoutSelected

```
void ClientCallback_LoadoutSelection_OnLoadoutSelectMenuLoadoutSelected( entity player, int buttonIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Trigger callbacks letting scripts know that a loadout has been selected from the loadout select menu

<a id="ClientCallback_LoadoutSelection_SetOpticPreference"></a>
### ClientCallback_LoadoutSelection_SetOpticPreference

```
void ClientCallback_LoadoutSelection_SetOpticPreference( entity player, int selectedLoadoutForOptic, int selectedWeapon1ForOptic, int opticLootIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- The optics menu tells the server which optic has been set for a specific weapon in a specific loadout

<a id="ClientCallback_Sur_CancelHeal"></a>
### ClientCallback_Sur_CancelHeal

```
void ClientCallback_Sur_CancelHeal( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_DropBackpackItem"></a>
### ClientCallback_Sur_DropBackpackItem

```
void ClientCallback_Sur_DropBackpackItem( entity player, int itemIndex, int numToThrow )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_DropBackpackItem_Box"></a>
### ClientCallback_Sur_DropBackpackItem_Box

```
void ClientCallback_Sur_DropBackpackItem_Box( entity player, int itemIndex, int numToThrow, int boxEEH )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_DropEquipment"></a>
### ClientCallback_Sur_DropEquipment

```
void ClientCallback_Sur_DropEquipment( entity player, int equipmentSlotType )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_EquipAttachment"></a>
### ClientCallback_Sur_EquipAttachment

```
void ClientCallback_Sur_EquipAttachment( entity player, int attachmentLootIndex, int weaponSlot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_EquipGadget"></a>
### ClientCallback_Sur_EquipGadget

```
void ClientCallback_Sur_EquipGadget( entity player, int index )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_EquipOrdnance"></a>
### ClientCallback_Sur_EquipOrdnance

```
void ClientCallback_Sur_EquipOrdnance( entity player, int index )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_RequestSquadDataPersistence"></a>
### ClientCallback_Sur_RequestSquadDataPersistence

```
void ClientCallback_Sur_RequestSquadDataPersistence( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_TransferAttachment"></a>
### ClientCallback_Sur_TransferAttachment

```
void ClientCallback_Sur_TransferAttachment( entity player, int itemIndex, int slotFrom )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_UnequipAttachment"></a>
### ClientCallback_Sur_UnequipAttachment

```
void ClientCallback_Sur_UnequipAttachment( entity player, int itemIndex, int slotFrom, bool toGround )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_UpdateCharacterLock"></a>
### ClientCallback_Sur_UpdateCharacterLock

```
void ClientCallback_Sur_UpdateCharacterLock( entity player, bool lock )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_Sur_UseHealthPack"></a>
### ClientCallback_Sur_UseHealthPack

```
void ClientCallback_Sur_UseHealthPack( entity player, int itemIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`
- TODO: I think this health pack logic is legacy and no longer needed - it got moved to mp_weapon_consumable - should look at to remove

<a id="ClientCallback_TPPromptGoToMapPoint"></a>
### ClientCallback_TPPromptGoToMapPoint

```
void ClientCallback_TPPromptGoToMapPoint( entity player, float argX, float argY )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ClientCallback_UpdateWeaponPreviewHUD"></a>
### ClientCallback_UpdateWeaponPreviewHUD

```
void ClientCallback_UpdateWeaponPreviewHUD( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="ClientCallback_WinterExpress_TryRespawnPlayer"></a>
### ClientCallback_WinterExpress_TryRespawnPlayer

```
void ClientCallback_WinterExpress_TryRespawnPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ClientCodeCallback_OnTryCycleOrdnance"></a>
### ClientCodeCallback_OnTryCycleOrdnance

```
void ClientCodeCallback_OnTryCycleOrdnance( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ClientCommand_1v1_AcceptShortcut"></a>
### ClientCommand_1v1_AcceptShortcut

```
void ClientCommand_1v1_AcceptShortcut( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="ClientCommand_1v1_ChalShortcut"></a>
### ClientCommand_1v1_ChalShortcut

```
void ClientCommand_1v1_ChalShortcut( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="ClientCommand_1v1_DenyShortcut"></a>
### ClientCommand_1v1_DenyShortcut

```
void ClientCommand_1v1_DenyShortcut( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="ClientCommand_adminlogin"></a>
### ClientCommand_adminlogin

```
void ClientCommand_adminlogin( entity player, array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="ClientCommand_GiveWeapon_1v1"></a>
### ClientCommand_GiveWeapon_1v1

```
void ClientCommand_GiveWeapon_1v1( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`
- Main tgive command handler for 1v1 mode

<a id="ClientCommand_God"></a>
### ClientCommand_God

```
void ClientCommand_God( entity player, array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="ClientCommand_Hub"></a>
### ClientCommand_Hub

```
void ClientCommand_Hub( entity user, array < string > args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`
- hub command

<a id="ClientCommand_invis"></a>
### ClientCommand_invis

```
void ClientCommand_invis( entity user, array < string > args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`
- invis toggle command

<a id="ClientCommand_Maki_ResetSkills"></a>
### ClientCommand_Maki_ResetSkills

```
void ClientCommand_Maki_ResetSkills( entity player, array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="ClientCommand_Maki_SaveCurSkill"></a>
### ClientCommand_Maki_SaveCurSkill

```
void ClientCommand_Maki_SaveCurSkill( entity player, array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="ClientCommand_mkos_challenge"></a>
### ClientCommand_mkos_challenge

```
void ClientCommand_mkos_challenge( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="ClientCommand_ResetSavedWeapons_1v1"></a>
### ClientCommand_ResetSavedWeapons_1v1

```
void ClientCommand_ResetSavedWeapons_1v1( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`
- Reset saved weapons for 1v1 mode

<a id="ClientCommand_SaveCurrentWeapons_1v1"></a>
### ClientCommand_SaveCurrentWeapons_1v1

```
void ClientCommand_SaveCurrentWeapons_1v1( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`
- Save current weapons for 1v1 mode

<a id="ClientCommand_SpectateNew"></a>
### ClientCommand_SpectateNew

```
void ClientCommand_SpectateNew( entity user, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="ClientCommand_UnGod"></a>
### ClientCommand_UnGod

```
void ClientCommand_UnGod( entity player, array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="ClientToServer_ClientToServer_PingLootTickFromMap"></a>
### ClientToServer_ClientToServer_PingLootTickFromMap

```
void ClientToServer_ClientToServer_PingLootTickFromMap( entity player, entity tick )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="ClientToServer_PingDestructibleVehicleFromMap"></a>
### ClientToServer_PingDestructibleVehicleFromMap

```
void ClientToServer_PingDestructibleVehicleFromMap( entity player, entity destructibleVehicle )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_destructible_vehicle.gnut`

<a id="ClientToServer_SnapbackFighterPrematchSelect_OnHover"></a>
### ClientToServer_SnapbackFighterPrematchSelect_OnHover

```
void ClientToServer_SnapbackFighterPrematchSelect_OnHover( entity player, int fighterIndex )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`; differs between VMs

<a id="ClientToServer_SnapbackFighterPrematchSelect_OnPicked"></a>
### ClientToServer_SnapbackFighterPrematchSelect_OnPicked

```
void ClientToServer_SnapbackFighterPrematchSelect_OnPicked( entity player, int fighterIndex )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`; differs between VMs

<a id="ClientToUI_SnapBack_Showdown_SetPerfectFinish"></a>
### ClientToUI_SnapBack_Showdown_SetPerfectFinish

```
void ClientToUI_SnapBack_Showdown_SetPerfectFinish(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="CLOCKUP_COLOR_RED_UI"></a>
### CLOCKUP_COLOR_RED_UI

```
const vector CLOCKUP_COLOR_RED_UI = <243, 51, 56 > / 255
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_GetCyberformMeleeDamageMultiplierOnBreachGlass"></a>
### ClockUp_Cyberform_GetCyberformMeleeDamageMultiplierOnBreachGlass

```
int ClockUp_Cyberform_GetCyberformMeleeDamageMultiplierOnBreachGlass(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_GetCyberloadForPlayer"></a>
### ClockUp_Cyberform_GetCyberloadForPlayer

```
int ClockUp_Cyberform_GetCyberloadForPlayer( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_Init"></a>
### ClockUp_Cyberform_Init

```
void ClockUp_Cyberform_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_IsEnabled"></a>
### ClockUp_Cyberform_IsEnabled

```
bool ClockUp_Cyberform_IsEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_IsPlayerInCyberform"></a>
### ClockUp_Cyberform_IsPlayerInCyberform

```
bool ClockUp_Cyberform_IsPlayerInCyberform( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_IsValidCyberwareRef"></a>
### ClockUp_Cyberform_IsValidCyberwareRef

```
bool ClockUp_Cyberform_IsValidCyberwareRef( string ref )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_OnUpdateDpadHud"></a>
### ClockUp_Cyberform_OnUpdateDpadHud

```
void ClockUp_Cyberform_OnUpdateDpadHud( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_PlayerHasCyberwareEquipped"></a>
### ClockUp_Cyberform_PlayerHasCyberwareEquipped

```
bool ClockUp_Cyberform_PlayerHasCyberwareEquipped( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_RegisterThemeStates"></a>
### ClockUp_Cyberform_RegisterThemeStates

```
void ClockUp_Cyberform_RegisterThemeStates(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_ShouldDisplayCyberloadWarningForPlayer"></a>
### ClockUp_Cyberform_ShouldDisplayCyberloadWarningForPlayer

```
bool ClockUp_Cyberform_ShouldDisplayCyberloadWarningForPlayer( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_TriggerClockupPulse"></a>
### ClockUp_Cyberform_TriggerClockupPulse

```
void ClockUp_Cyberform_TriggerClockupPulse(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_TriggerGadgetPulse"></a>
### ClockUp_Cyberform_TriggerGadgetPulse

```
void ClockUp_Cyberform_TriggerGadgetPulse(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_UpdateFullmapThemeForTeammate"></a>
### ClockUp_Cyberform_UpdateFullmapThemeForTeammate

```
void ClockUp_Cyberform_UpdateFullmapThemeForTeammate( entity teammate )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_UpdateFullmapUnitframeTheme"></a>
### ClockUp_Cyberform_UpdateFullmapUnitframeTheme

```
void ClockUp_Cyberform_UpdateFullmapUnitframeTheme( entity teammate, var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_Cyberform_UpdateInventoryUnitframeTheme"></a>
### ClockUp_Cyberform_UpdateInventoryUnitframeTheme

```
void ClockUp_Cyberform_UpdateInventoryUnitframeTheme( entity teammate, var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ClockUp_MedCache_Init"></a>
### ClockUp_MedCache_Init

```
void ClockUp_MedCache_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_med_cache.gnut`

<a id="ClockUp_MedCache_IsEnabled"></a>
### ClockUp_MedCache_IsEnabled

```
bool ClockUp_MedCache_IsEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_med_cache.gnut`

<a id="CLSurvival_SetCallback_GetSquadSummaryPlayerDataForPodiumTeams"></a>
### CLSurvival_SetCallback_GetSquadSummaryPlayerDataForPodiumTeams

```
void CLSurvival_SetCallback_GetSquadSummaryPlayerDataForPodiumTeams( array < SquadSummaryPlayerData > functionref() func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="CLSurvival_SetCallback_GetUniquePodiumTeams"></a>
### CLSurvival_SetCallback_GetUniquePodiumTeams

```
void CLSurvival_SetCallback_GetUniquePodiumTeams( array < int > functionref() func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ClValentines_Init"></a>
### ClValentines_Init

```
void ClValentines_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="CodeCallback_KillDamagePlayerOrNPC"></a>
### CodeCallback_KillDamagePlayerOrNPC

```
int CodeCallback_KillDamagePlayerOrNPC( entity ent, var damageInfo, int actualTotalDamage )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="CodeCallback_ReportPlayerCustomerService"></a>
### CodeCallback_ReportPlayerCustomerService

```
void CodeCallback_ReportPlayerCustomerService( entity player, int hardwareID, string uid, string eaid, string reason )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Common_DissolveDropable"></a>
### Common_DissolveDropable

```
void Common_DissolveDropable( entity prop )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="Concatenate"></a>
### Concatenate

```
string Concatenate( string str1, string str2 )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Playlist weapon-list join: str2 is a continuation field (prepended with comma).

<a id="Control_AddExpLeaderChangedCallback"></a>
### Control_AddExpLeaderChangedCallback

```
void Control_AddExpLeaderChangedCallback( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_CloseCharacterSelectOnlyIfOpen"></a>
### Control_CloseCharacterSelectOnlyIfOpen

```
void Control_CloseCharacterSelectOnlyIfOpen(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_DeathScreenUpdate"></a>
### Control_DeathScreenUpdate

```
void Control_DeathScreenUpdate( var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_DISABLED_BATTLE_CHATTER_EVENTS"></a>
### CONTROL_DISABLED_BATTLE_CHATTER_EVENTS

```
const array<string> CONTROL_DISABLED_BATTLE_CHATTER_EVENTS = [
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_DISABLED_COMMS_ACTIONS"></a>
### CONTROL_DISABLED_COMMS_ACTIONS

```
const array<int> CONTROL_DISABLED_COMMS_ACTIONS = [
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_EXPEVENT_EXPRESET"></a>
### CONTROL_EXPEVENT_EXPRESET

```
const string CONTROL_EXPEVENT_EXPRESET = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_EXPEVENT_GUNRACK_PURCHASE"></a>
### CONTROL_EXPEVENT_GUNRACK_PURCHASE

```
const string CONTROL_EXPEVENT_GUNRACK_PURCHASE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_FUNC_BRUSH_GEO_NAME"></a>
### CONTROL_FUNC_BRUSH_GEO_NAME

```
const string CONTROL_FUNC_BRUSH_GEO_NAME = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_GetBestSpawnLocationForAlliance"></a>
### Control_GetBestSpawnLocationForAlliance

```
entity Control_GetBestSpawnLocationForAlliance( int alliance )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Get the best spawn location based on expected player behaviours Note if you are passing the result of this function directly into a function that will spawn the entity; you need to get the entity to spawn on using Control_GetEntityToSpawnOnFromRespawnChoice passing in the entity you get from this function.

<a id="Control_GetCurrentRank"></a>
### Control_GetCurrentRank

```
int Control_GetCurrentRank( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_GetDefaultWeaponTier"></a>
### Control_GetDefaultWeaponTier

```
int Control_GetDefaultWeaponTier(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_GetMusicEntity"></a>
### Control_GetMusicEntity

```
entity Control_GetMusicEntity(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_GetPlayerExpTier"></a>
### Control_GetPlayerExpTier

```
int Control_GetPlayerExpTier( entity player, bool useClampedValue = true )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Get the players current Exp Tier

<a id="Control_GetPlayerExpTotal"></a>
### Control_GetPlayerExpTotal

```
int Control_GetPlayerExpTotal( entity player, bool shouldRemoveInitialTierBoostEXP = false, int boostTier = -1 )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Get the Current total of Exp points the player has

<a id="Control_GetRespawnChoiceFromSpawnWaypoint"></a>
### Control_GetRespawnChoiceFromSpawnWaypoint

```
int Control_GetRespawnChoiceFromSpawnWaypoint( entity spawnWaypoint )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Get the respawn choice int ( waypoint type index ) from the spawn entity, if it is a valid spawn waypoint otherwise return -1

<a id="Control_GetStarterPingFromTraceBlockerPing"></a>
### Control_GetStarterPingFromTraceBlockerPing

```
entity Control_GetStarterPingFromTraceBlockerPing( entity pingedEnt, int playerTeam )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Players are allowed to ping the traceblocker volume around the in world representation of the objective. But, we want these pings to be treated the same as an objective ping. This function takes the pinged traceblocker volume and returns the ping that belongs to the objective so we can ping that instead or it returns a null if something else got pinged.

<a id="Control_GetValidSpawnWaypointCount"></a>
### Control_GetValidSpawnWaypointCount

```
int Control_GetValidSpawnWaypointCount(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Because the length of the spawn waypoints array is a const, if logic needs to know the current number of spawn waypoints, we need to go through and only count the valid ones

<a id="Control_Init"></a>
### Control_Init

```
void Control_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_InstanceObjectivePing_Thread"></a>
### Control_InstanceObjectivePing_Thread

```
void Control_InstanceObjectivePing_Thread( entity wp )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_IsLocalClientInMapCameraView"></a>
### Control_IsLocalClientInMapCameraView

```
bool Control_IsLocalClientInMapCameraView(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_IsPointAnFOB"></a>
### Control_IsPointAnFOB

```
bool Control_IsPointAnFOB( int pointIndex )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Determine if a point is a forward operating base ( objectives closest to alliance homebases)

<a id="Control_IsSpawningOnObjectiveBAllowed"></a>
### Control_IsSpawningOnObjectiveBAllowed

```
bool Control_IsSpawningOnObjectiveBAllowed(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_IsSpawnWaypointFOBForAlliance"></a>
### Control_IsSpawnWaypointFOBForAlliance

```
bool Control_IsSpawnWaypointFOBForAlliance( int waypointIndex, int alliance )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Return whether the waypoint index represents a spawn point that is the Forward Operating Base ( Objective closest to the Homebase ) of the passed in alliance

<a id="Control_IsSpawnWaypointHomebaseForAlliance"></a>
### Control_IsSpawnWaypointHomebaseForAlliance

```
bool Control_IsSpawnWaypointHomebaseForAlliance( int waypointIndex, int alliance )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Return whether the waypoint index represents the homebase spawn of the passed in alliance

<a id="Control_IsSpawnWaypointIndexAnObjective"></a>
### Control_IsSpawnWaypointIndexAnObjective

```
bool Control_IsSpawnWaypointIndexAnObjective( int waypointIndex )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Determine if a waypoint type index is for an objective waypoint

<a id="CONTROL_MAX_EXP_TIER"></a>
### CONTROL_MAX_EXP_TIER

```
const int CONTROL_MAX_EXP_TIER = 4
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_MAX_LOOT_TIER"></a>
### CONTROL_MAX_LOOT_TIER

```
const int CONTROL_MAX_LOOT_TIER = 3
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_MESSAGE_DURATION"></a>
### CONTROL_MESSAGE_DURATION

```
const float CONTROL_MESSAGE_DURATION = 5.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_MRB_INWORLD_ICON"></a>
### CONTROL_MRB_INWORLD_ICON

```
const asset CONTROL_MRB_INWORLD_ICON = $" "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_ObjectiveScoreTracker_PushAnnouncement"></a>
### Control_ObjectiveScoreTracker_PushAnnouncement

```
void Control_ObjectiveScoreTracker_PushAnnouncement( entity wp, bool shouldTerminateIfWPDies, string mainText, string subText, float eventLength, float displayLength, bool shouldForcePushAnnouncement, bool shouldUseTimer, vector overrideColor )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_OnItemDropped"></a>
### Control_OnItemDropped

```
void Control_OnItemDropped( entity dropEnt )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Add dropped items to an array so they can be cleaned up

<a id="Control_OpenCharacterSelect"></a>
### Control_OpenCharacterSelect

```
void Control_OpenCharacterSelect(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_PingObjectiveFromObjID"></a>
### Control_PingObjectiveFromObjID

```
void Control_PingObjectiveFromObjID( int objID )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_PlayCommentaryLineToAlliance"></a>
### Control_PlayCommentaryLineToAlliance

```
void Control_PlayCommentaryLineToAlliance( string dialogueRef, int alliance, string dialogueResponseRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_PlayerChangedCharacter"></a>
### Control_PlayerChangedCharacter

```
void Control_PlayerChangedCharacter( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_PLAYERLOC_WAYPOINT_PLAYERENTITY_INDEX"></a>
### CONTROL_PLAYERLOC_WAYPOINT_PLAYERENTITY_INDEX

```
const int CONTROL_PLAYERLOC_WAYPOINT_PLAYERENTITY_INDEX = 0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_PlayEXPGainSFX"></a>
### Control_PlayEXPGainSFX

```
void Control_PlayEXPGainSFX(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_PopulateAboutText"></a>
### Control_PopulateAboutText

```
array< featureTutorialTab > Control_PopulateAboutText(  )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_PopulateSummaryDataStrings"></a>
### Control_PopulateSummaryDataStrings

```
void Control_PopulateSummaryDataStrings( SquadSummaryPlayerData data )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_PrintSkydiveDebug"></a>
### Control_PrintSkydiveDebug

```
void Control_PrintSkydiveDebug( entity player, string message )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Debug print to try and find the cause of R5DEV-429111 Will remove once the bug is fixed

<a id="Control_ScoreboardSetup"></a>
### Control_ScoreboardSetup

```
void Control_ScoreboardSetup(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_ScoreboardUpdateHeader"></a>
### Control_ScoreboardUpdateHeader

```
void Control_ScoreboardUpdateHeader( var headerRui, var frameRui, int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_SCORINGEVENT_CAPTURED"></a>
### CONTROL_SCORINGEVENT_CAPTURED

```
const string CONTROL_SCORINGEVENT_CAPTURED = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_SendRespawnChoiceToServer"></a>
### Control_SendRespawnChoiceToServer

```
void Control_SendRespawnChoiceToServer( int respawnChoice )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_SetHomeBaseBadPlacesForMRBForAlliance"></a>
### Control_SetHomeBaseBadPlacesForMRBForAlliance

```
void Control_SetHomeBaseBadPlacesForMRBForAlliance( int alliance, array < vector > locations )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Set the positions that block MRB placement around Home Base spawns for an alliance

<a id="Control_SetWinner"></a>
### Control_SetWinner

```
void Control_SetWinner( int winningAlliance, int victoryCondition )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_SFX_WEAPON_EVO_LVL_1"></a>
### CONTROL_SFX_WEAPON_EVO_LVL_1

```
const string CONTROL_SFX_WEAPON_EVO_LVL_1 = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_SFX_WEAPON_EVO_LVL_2"></a>
### CONTROL_SFX_WEAPON_EVO_LVL_2

```
const string CONTROL_SFX_WEAPON_EVO_LVL_2 = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_SFX_WEAPON_EVO_LVL_3"></a>
### CONTROL_SFX_WEAPON_EVO_LVL_3

```
const string CONTROL_SFX_WEAPON_EVO_LVL_3 = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_SFX_WEAPON_EVO_LVL_4"></a>
### CONTROL_SFX_WEAPON_EVO_LVL_4

```
const string CONTROL_SFX_WEAPON_EVO_LVL_4 = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_SKYDIVELAUNCHER_SCRIPT_NAME"></a>
### CONTROL_SKYDIVELAUNCHER_SCRIPT_NAME

```
const string CONTROL_SKYDIVELAUNCHER_SCRIPT_NAME = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_SonarSpawnKiller"></a>
### Control_SonarSpawnKiller

```
void Control_SonarSpawnKiller( entity victim, entity attacker )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_SubtractExp"></a>
### Control_SubtractExp

```
void Control_SubtractExp( entity player, int expLoss, string scoreEvent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Deduct Exp points from the players total and display a popup message

<a id="CONTROL_TEAMSCORE_LOCKOUTBROKEN"></a>
### CONTROL_TEAMSCORE_LOCKOUTBROKEN

```
const int CONTROL_TEAMSCORE_LOCKOUTBROKEN = 50
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_ToggleMapRui"></a>
### Control_ToggleMapRui

```
void Control_ToggleMapRui( bool isVisible )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="Control_UpdatePlayerExpHUD"></a>
### Control_UpdatePlayerExpHUD

```
void Control_UpdatePlayerExpHUD( entity player, int newExpTotal )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_WAYPOINT_BASE_ICON"></a>
### CONTROL_WAYPOINT_BASE_ICON

```
const asset CONTROL_WAYPOINT_BASE_ICON = $" "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_WAYPOINT_FLARE_ASSET"></a>
### CONTROL_WAYPOINT_FLARE_ASSET

```
const asset CONTROL_WAYPOINT_FLARE_ASSET = $" "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CONTROL_WAYPOINT_PLAYER_ICON"></a>
### CONTROL_WAYPOINT_PLAYER_ICON

```
const asset CONTROL_WAYPOINT_PLAYER_ICON = $" "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="CreateCustomGadgetRui"></a>
### CreateCustomGadgetRui

```
var CreateCustomGadgetRui( asset gadgetRui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="CreateFRButton"></a>
### CreateFRButton

```
entity CreateFRButton( vector pos, vector ang, string prompt )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Rest-room / challenge world buttons (firing-range access panel model).

<a id="CreateQuickchatFunction"></a>
### CreateQuickchatFunction

```
void functionref(entity) CreateQuickchatFunction( entity )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="DamageEvent"></a>
### DamageEvent

```
struct DamageEvent
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`
- Tracker damage event (minimal fields used by 1v1 rest grace).

```
int attackerHandle
int victimHandle
float lastHitTimestamp = 0.0
bool isValid = false
```

<a id="DeadPeriodChecker_PlayerDeadPeriodEnd"></a>
### DeadPeriodChecker_PlayerDeadPeriodEnd

```
void DeadPeriodChecker_PlayerDeadPeriodEnd( entity player, int reason )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="DeadPeriodChecker_PlayerGrabbedItem"></a>
### DeadPeriodChecker_PlayerGrabbedItem

```
void DeadPeriodChecker_PlayerGrabbedItem( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="DEBUG_STATE"></a>
### DEBUG_STATE

```
const bool DEBUG_STATE = false
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DecideToggleCollision_Rest"></a>
### DecideToggleCollision_Rest

```
void DecideToggleCollision_Rest( entity player, bool enable )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEFAULT_MAX_FIGHT_DISTANCE"></a>
### DEFAULT_MAX_FIGHT_DISTANCE

```
const int DEFAULT_MAX_FIGHT_DISTANCE = 2000
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEFAULT_PLANE_HEIGHT_MULTIPLIER"></a>
### DEFAULT_PLANE_HEIGHT_MULTIPLIER

```
const float DEFAULT_PLANE_HEIGHT_MULTIPLIER = 1.0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="DEFAULT_PLANE_JUMP_DELAY"></a>
### DEFAULT_PLANE_JUMP_DELAY

```
const float DEFAULT_PLANE_JUMP_DELAY = 9.0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="DEFAULT_PLANE_MOVE_SPEED"></a>
### DEFAULT_PLANE_MOVE_SPEED

```
const float DEFAULT_PLANE_MOVE_SPEED = 2000.0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="DEFAULT_WAITING_ROOM_RADIUS"></a>
### DEFAULT_WAITING_ROOM_RADIUS

```
const int DEFAULT_WAITING_ROOM_RADIUS = 2500
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEMON_COLOR_SEC"></a>
### DEMON_COLOR_SEC

```
const vector DEMON_COLOR_SEC = <1.0, 0.2, 0.141>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="DESTRUCTIBLE_VEHICLE_DESTROYED_SCRIPT_NAME"></a>
### DESTRUCTIBLE_VEHICLE_DESTROYED_SCRIPT_NAME

```
const string DESTRUCTIBLE_VEHICLE_DESTROYED_SCRIPT_NAME = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_snapback_destructible_vehicle.gnut`

<a id="DESTRUCTIBLE_VEHICLE_SCRIPT_NAME"></a>
### DESTRUCTIBLE_VEHICLE_SCRIPT_NAME

```
const string DESTRUCTIBLE_VEHICLE_SCRIPT_NAME = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_snapback_destructible_vehicle.gnut`

<a id="DestructibleVehicle_IsEntityDestructibleVehicle"></a>
### DestructibleVehicle_IsEntityDestructibleVehicle

```
bool DestructibleVehicle_IsEntityDestructibleVehicle( entity ent )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_destructible_vehicle.gnut`

<a id="DEV_1v1_StressTest_KickBots"></a>
### DEV_1v1_StressTest_KickBots

```
void DEV_1v1_StressTest_KickBots(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_dev_stresstest.nut`

<a id="DEV_1v1_StressTest_SpawnBots"></a>
### DEV_1v1_StressTest_SpawnBots

```
void DEV_1v1_StressTest_SpawnBots( int count = 10 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_dev_stresstest.nut`

<a id="DEV_1v1_StressTest_Start"></a>
### DEV_1v1_StressTest_Start

```
void DEV_1v1_StressTest_Start( float killInterval = 3.0, float disconnectChance = 0.05, float restChance = 0.1, float reconnectChance = 0.15 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_dev_stresstest.nut`

<a id="DEV_1v1_StressTest_Status"></a>
### DEV_1v1_StressTest_Status

```
void DEV_1v1_StressTest_Status(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_dev_stresstest.nut`

<a id="DEV_1v1_StressTest_Stop"></a>
### DEV_1v1_StressTest_Stop

```
void DEV_1v1_StressTest_Stop(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_dev_stresstest.nut`

<a id="DEV_acceptchal"></a>
### DEV_acceptchal

```
void DEV_acceptchal( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEV_acceptedchallenges"></a>
### DEV_acceptedchallenges

```
void DEV_acceptedchallenges(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEV_AimTrainer_PreviewFRCRecap"></a>
### DEV_AimTrainer_PreviewFRCRecap

```
void DEV_AimTrainer_PreviewFRCRecap( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- S21 FR Bang/smoke end panel: ui/fr_challenge_timer + nested post stats (~10s).

<a id="DEV_AimTrainer_PreviewResults"></a>
### DEV_AimTrainer_PreviewResults

```
void DEV_AimTrainer_PreviewResults( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Flash ui/announcement_results with live or demo stats (no challenge required).

<a id="DEV_AimTrainer_Quit"></a>
### DEV_AimTrainer_Quit

```
void DEV_AimTrainer_Quit( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_ResetStats"></a>
### DEV_AimTrainer_ResetStats

```
void DEV_AimTrainer_ResetStats( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_SetChallengeDuration"></a>
### DEV_AimTrainer_SetChallengeDuration

```
void DEV_AimTrainer_SetChallengeDuration( entity player, int durationSec )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_SetDummyShield"></a>
### DEV_AimTrainer_SetDummyShield

```
void DEV_AimTrainer_SetDummyShield( entity player, int setting, bool sync = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Lab armor list: stores the pref and re-tiers live dummies through SetNPCShieldLevel (skin + pool + grade in one place, so they stay consistent).

<a id="DEV_AimTrainer_SetFixedSpawn"></a>
### DEV_AimTrainer_SetFixedSpawn

```
void DEV_AimTrainer_SetFixedSpawn( entity player, bool on )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Fixed spawn: every strafer the owner spawns from now on lands on the saved point, so the engagement distance is the owner's choice.

<a id="DEV_AimTrainer_SetSpawnPointHere"></a>
### DEV_AimTrainer_SetSpawnPointHere

```
void DEV_AimTrainer_SetSpawnPointHere( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_SetStraferAim"></a>
### DEV_AimTrainer_SetStraferAim

```
void DEV_AimTrainer_SetStraferAim( entity player, int aim, bool sync = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_SetStraferCrouch"></a>
### DEV_AimTrainer_SetStraferCrouch

```
void DEV_AimTrainer_SetStraferCrouch( entity player, int mode, bool sync = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Live strafers pick it up on their next leg.

<a id="DEV_AimTrainer_SetStraferFire"></a>
### DEV_AimTrainer_SetStraferFire

```
void DEV_AimTrainer_SetStraferFire( entity player, bool on, bool sync = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Legend strafers fire back at their owner; live ones flip at once.

<a id="DEV_AimTrainer_SetStraferInfiniteHealth"></a>
### DEV_AimTrainer_SetStraferInfiniteHealth

```
void DEV_AimTrainer_SetStraferInfiniteHealth( entity player, bool on, bool sync = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Lab infinite-health slider: future strafers spawn immortal; live ones flip immediately (damage handlers gate on the per-bot flag, regen exits on clear).

<a id="DEV_AimTrainer_SetStrafeSpeed"></a>
### DEV_AimTrainer_SetStrafeSpeed

```
void DEV_AimTrainer_SetStrafeSpeed( entity player, float mult, bool sync = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Lab strafe-speed slider: clamps to the shared range, stores the pref, and pushes it to live strafers (their threads re-read bot.ai every iteration).

<a id="DEV_AimTrainer_SetStrafeTime"></a>
### DEV_AimTrainer_SetStrafeTime

```
void DEV_AimTrainer_SetStrafeTime( entity player, int minIdx, int maxIdx, bool sync = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Strafe time = how long a strafer holds one direction, as indices into the firing range dummy duration steps (0.10 s .. 3.00 s).

<a id="DEV_AimTrainer_SetStrafing"></a>
### DEV_AimTrainer_SetStrafing

```
void DEV_AimTrainer_SetStrafing( entity player, bool on, bool sync = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`
- Lab Strafing switch: off freezes every target the owner has in place, live ones included; strafe brains poll the owner each beat.

<a id="DEV_AimTrainer_StartChallenge"></a>
### DEV_AimTrainer_StartChallenge

```
void DEV_AimTrainer_StartChallenge( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_StopChallenge"></a>
### DEV_AimTrainer_StopChallenge

```
void DEV_AimTrainer_StopChallenge( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_SyncDevMenuState"></a>
### DEV_AimTrainer_SyncDevMenuState

```
void DEV_AimTrainer_SyncDevMenuState( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_ToggleAutoReloadOnHit"></a>
### DEV_AimTrainer_ToggleAutoReloadOnHit

```
void DEV_AimTrainer_ToggleAutoReloadOnHit( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_ToggleAutoReloadOnKill"></a>
### DEV_AimTrainer_ToggleAutoReloadOnKill

```
void DEV_AimTrainer_ToggleAutoReloadOnKill( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_ToggleAutoReloadOnShot"></a>
### DEV_AimTrainer_ToggleAutoReloadOnShot

```
void DEV_AimTrainer_ToggleAutoReloadOnShot( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_ToggleDynStats"></a>
### DEV_AimTrainer_ToggleDynStats

```
void DEV_AimTrainer_ToggleDynStats( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_ToggleReconHealthBars"></a>
### DEV_AimTrainer_ToggleReconHealthBars

```
void DEV_AimTrainer_ToggleReconHealthBars( entity player, bool on )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_AimTrainer_ToggleTargetHighlight"></a>
### DEV_AimTrainer_ToggleTargetHighlight

```
void DEV_AimTrainer_ToggleTargetHighlight( entity player, bool on )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_gamemode_aimtrainer_freeroam.gnut`

<a id="DEV_allchals"></a>
### DEV_allchals

```
void DEV_allchals(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Dev_AssignRandomCharacterToFakePlayer"></a>
### Dev_AssignRandomCharacterToFakePlayer

```
void Dev_AssignRandomCharacterToFakePlayer( entity bot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="DEV_GetGamestateRef"></a>
### DEV_GetGamestateRef

```
string DEV_GetGamestateRef( int e1v1StateEnum )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEV_legend"></a>
### DEV_legend

```
void DEV_legend( entity player, int id )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEV_PrintGameStates"></a>
### DEV_PrintGameStates

```
void DEV_PrintGameStates(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEV_printlegends"></a>
### DEV_printlegends

```
void DEV_printlegends(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEV_rest"></a>
### DEV_rest

```
void DEV_rest( entity player = null )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="DEV_Snapback_TestWinScreenRui"></a>
### DEV_Snapback_TestWinScreenRui

```
void DEV_Snapback_TestWinScreenRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_snapback.gnut`

<a id="DirectClearAllPanels"></a>
### DirectClearAllPanels

```
void DirectClearAllPanels( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`
- Removes all notification panels directly from the client. Use before Gamemode1v1_NotifyPlayer to avoid sending two signals in the same frame (the signal system can only process one signal per frame -- the second would be lost).

<a id="DirectClearPanel"></a>
### DirectClearPanel

```
void DirectClearPanel( entity player, int panelID )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`
- Removes a specific notification panel directly from the client.

<a id="DirectShowPanel"></a>
### DirectShowPanel

```
void DirectShowPanel( entity player, int panelID, string subToken, string text = "", string titleToken = "" )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`
- Creates a notification panel directly on the client (no signal, no 0.2s delay). Use for rapid updates like countdowns where flicker-free text changes are needed.

<a id="DisableSelfReviveState"></a>
### DisableSelfReviveState

```
void DisableSelfReviveState( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="DM_HintCatalog"></a>
### DM_HintCatalog

```
void DM_HintCatalog( int a, entity b )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="DoCleanupPlayerPermanents"></a>
### DoCleanupPlayerPermanents

```
void DoCleanupPlayerPermanents( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="DoesPlayerOwnMaxItems"></a>
### DoesPlayerOwnMaxItems

```
bool DoesPlayerOwnMaxItems( entity player, string ref )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="eArenaPhase"></a>
### eArenaPhase

```
enum eArenaPhase
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/arenas/_gamemode_arenas.nut`
- Game phase enum

```
PREMATCH
BUY_PHASE
COMBAT
ROUND_END
MATCH_END
```

<a id="eArenasRoundStartAnnounce"></a>
### eArenasRoundStartAnnounce

```
enum eArenasRoundStartAnnounce
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

```
ROUND_NUM
MATCHPOINT_ENEMY
MATCHPOINT_YOU
TIEBREAKER
SUDDEN_DEATH
```

<a id="eArenasRoundWonDescriptor"></a>
### eArenasRoundWonDescriptor

```
enum eArenasRoundWonDescriptor
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

```
DEFAULT
PERFECT
FLAWLESS
CLUTCH
MAX_COUNT
```

<a id="eControlPointObjectiveState"></a>
### eControlPointObjectiveState

```
enum eControlPointObjectiveState
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

```
CONTESTED
CONTROLLED
```

<a id="eControlSpawnWaypointUsage"></a>
### eControlSpawnWaypointUsage

```
enum eControlSpawnWaypointUsage
```
- kind script; VM CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

```
ENEMY_TEAM
NOT_USABLE
FRIENDLY_TEAM
```

<a id="eControlStat"></a>
### eControlStat

```
enum eControlStat
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Mode-specific table info for Game Summary Squad Data these should be specific to the final display location - e.g., 4 displays in "slot 4" -> 1 / 1a / 1b \| 2 \| 3 \| 4 \| 5 -- maps to --> [ 0, ... , 0 ] so 4 would be the 4th index - or 5th slot - *in the array* or position 3 on the UI.

```
RATING = 4
OBJECTIVES_CAPTURED = 5
```

<a id="eControlWaypointTypeIndex"></a>
### eControlWaypointTypeIndex

```
enum eControlWaypointTypeIndex
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`
- Spawn point indexes used to differentiate objectives and spawn points through waypoint int INT_CONTROL_WAYPOINT_TYPE_INDEX

```
OBJECTIVE_A
OBJECTIVE_B
OBJECTIVE_C
HOMEBASE_ALLIANCE_A
HOMEBASE_ALLIANCE_B
MRB_SPAWN
SQUAD_SPAWN
_count
```

<a id="eDeadPeriodEndReason"></a>
### eDeadPeriodEndReason

```
enum eDeadPeriodEndReason
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

```
UNKNOWN_REASON = -1
DEALT_DAMAGE_TO_PLAYER = 0
DEALT_DAMAGE_TO_NPC = 1
TOOK_DAMAGE_FROM_PLAYER = 2
TOOK_DAMAGE_FROM_NPC = 3
RESPAWNED_TEAMMATES = 4
PINGED_ENEMY = 5
```

<a id="eFreeDMAudioEvents"></a>
### eFreeDMAudioEvents

```
enum eFreeDMAudioEvents
```
- kind script; VM SERVER, CLIENT; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

```
Gameplay_Music
Victory_Music
Loss_Music
Podium_Music
Podium_Fireball_SFX
Podium_Sparks_SFX
Victory_Sound
Defeat_Sound
Count
```

<a id="eFreeDMTimedEventType"></a>
### eFreeDMTimedEventType

```
enum eFreeDMTimedEventType
```
- kind script; VM SERVER, CLIENT; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

```
AIRDROP
OBJECTIVE_POINT
_count
```

<a id="eFSDMScreen"></a>
### eFSDMScreen

```
enum eFSDMScreen
```
- kind script; VM SERVER, CLIENT; family gamemodes; enum; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

```
WinnerScreen = 0
VoteScreen = 1
TiedScreen = 2
SelectedScreen = 3
NextRoundScreen = 4
ScoreboardUI = 5
NotUsed = 230
```

<a id="eGameModes"></a>
### eGameModes

```
enum eGameModes
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`
- Don't remove items from this list once the game is in production Durango online analytics needs the numbers for each mode to stay the same DO NOT CHANGE THESE VALUES AFTER THEY HAVE GONE LIVE

```
invalid = -1
SURVIVAL = 0
FREELANCE = 3
ARENAS = 4
CONTROL = 5
FREEDM = 6
GUNGAME = 7
TDM = 8
TREASUREHUNT = 9
UNHINGED = 10
_count
```

<a id="eGamemodeUtilityCaptureObjectiveColorState"></a>
### eGamemodeUtilityCaptureObjectiveColorState

```
enum eGamemodeUtilityCaptureObjectiveColorState
```
- kind script; VM CLIENT; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

```
NEUTRAL
CONTESTED
FRIENDLY_OWNED
ENEMY_OWNED
```

<a id="eGameModeVariants"></a>
### eGameModeVariants

```
enum eGameModeVariants
```
- kind script; VM CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`; differs between VMs

```
invalid = -1
SURVIVAL_FIRING_RANGE
SURVIVAL_TRAINING
SURVIVAL_RANKED
SURVIVAL_AIRDROPEXTRA
SURVIVAL_CAMPFIRE
SURVIVAL_EXPLORE
SURVIVAL_FRAGNCLEAR
SURVIVAL_GOLDEN_HORSE
SURVIVAL_RECRUIT
SURVIVAL_SHADOW_ROYALE
SURVIVAL_HARDCORE
SURVIVAL_HEATWAVE
SURVIVAL_BATTLE_RUSH
SURVIVAL_VALENTINES_S15
SURVIVAL_WINTEREXPRESS
SURVIVAL_THE_HUNT
SURVIVAL_STRIKEOUT
SURVIVAL_SOLOS
SURVIVAL_QUADS
SURVIVAL_MYTHIC_S24
SURVIVAL_ROCKET_BR
SURVIVAL_UNHINGED
ARENAS_RANKED
FREEDM_TDM
FREEDM_GUNGAME
FREEDM_LOCKDOWN
FREEDM_SCROUNGE
_count
```

<a id="eGameModeVariants"></a>
### eGameModeVariants

```
enum eGameModeVariants
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`; differs between VMs

```
invalid = -1
SURVIVAL_FIRING_RANGE
SURVIVAL_TRAINING
SURVIVAL_RANKED
SURVIVAL_AIRDROPEXTRA
SURVIVAL_CAMPFIRE
SURVIVAL_EXPLORE
SURVIVAL_FRAGNCLEAR
SURVIVAL_GOLDEN_HORSE
SURVIVAL_RECRUIT
SURVIVAL_SHADOW_ROYALE
SURVIVAL_HARDCORE
SURVIVAL_HEATWAVE
SURVIVAL_BATTLE_RUSH
SURVIVAL_VALENTINES_S15
SURVIVAL_WINTEREXPRESS
SURVIVAL_THE_HUNT
SURVIVAL_STRIKEOUT
SURVIVAL_SOLOS
SURVIVAL_QUADS
SURVIVAL_MYTHIC_S24
SURVIVAL_ROCKET_BR
SURVIVAL_UNHINGED
ARENAS_RANKED
FREEDM_TDM
FREEDM_GUNGAME
FREEDM_LOCKDOWN
FREEDM_SCROUNGE
SURVIVAL_SHADOW_ARMY
SURVIVAL_HALLOWEEN_18_1
_count
```

<a id="eGunGameDemotion"></a>
### eGunGameDemotion

```
enum eGunGameDemotion
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

```
MELEE = 5
```

<a id="eLoadoutSelectionExclusivity"></a>
### eLoadoutSelectionExclusivity

```
enum eLoadoutSelectionExclusivity
```
- kind script; VM SERVER, CLIENT; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- This is set in the Loadouts_datatables and determines how weapons and equipment in loadouts affect loot in the world ( airdrops, lootbins, ground loot etc) None - World loot can contain the same items as loadouts Rarity - World loot can contain different rarities of items in loadouts but not the same ( if a loadout has blue armor only blue armor is blocked from spawning in loot ) All - World loot cannot contain any rarity of items in loadouts ( if a loadout has blue armor all rarities of armor are blocked from spawning in loot)

```
NONE
RARITY
ALL
_count
```

<a id="eLoadoutSelectionRotationStyle"></a>
### eLoadoutSelectionRotationStyle

```
enum eLoadoutSelectionRotationStyle
```
- kind script; VM SERVER, CLIENT; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- This is set in Rotations_datatables and determines how frequently loadout slots rotate ( an Assault Loadout can have multiple different variations, how often do we cycle between them) Game - Every 15 mins Hourly - Every 1 hour Daily - Every 24 hours Weekly - Every 7 days Permanent - Do not rotate

```
GAME
HOURLY
DAILY
WEEKLY
PERMANENT
MANUAL
_count
```

<a id="eLoadoutSelectionSlotType"></a>
### eLoadoutSelectionSlotType

```
enum eLoadoutSelectionSlotType
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- This is set in Rotations_datatables and determines what type of loadout slot this is. Regular - Applies to most loadout slots Featured - WIP a special slot Challenge - WIP a special slot

```
INVALID
REGULAR
_count
```

<a id="endLock1v1"></a>
### endLock1v1

```
bool endLock1v1( entity player, bool addmsg = true, bool revoke = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="endSpectate"></a>
### endSpectate

```
void endSpectate( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="EndThreadOn_PlayerChangedClass"></a>
### EndThreadOn_PlayerChangedClass

```
void EndThreadOn_PlayerChangedClass( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="EndThreadOn_PlayerCleanupPermanents"></a>
### EndThreadOn_PlayerCleanupPermanents

```
void EndThreadOn_PlayerCleanupPermanents( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="eNotify"></a>
### eNotify

```
enum eNotify
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`

```
ALL = -1
WAITING = 1
MATCHING
CHALLENGE
MATCHMAKING_COUNTDOWN
RESTING
MATCH_FOUND
```

<a id="ePodiumBackground"></a>
### ePodiumBackground

```
enum ePodiumBackground
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

```
MP_RR_DESERTLANDS_HU = 0
MP_RR_DIVIDED_MOON
MP_RR_CANYONLANDS_HU
MP_RR_OLYMPUS_MU2
MP_RR_TROPICS_ISLAND_MU1
MP_RR_ADQUEDUCT
MP_RR_ARENA_HABITAT
MP_RR_PARTY_CRASHER
MP_RR_ARENA_PHASE_RUNNER
MP_RR_FREEDM_SKULLTOWN
MP_RR_ARENA_SKYGARDER
MP_RR_OLYMPUS_MU1_NIGHT
MP_RR_DESERTLANDS_NIGHT
MP_RR_CANYONLANDS_MU1_NIGHT
SR_LEGENDS
SR_REV
MP_RR_TROPICS_ISLAND_MU2
MP_RR_THUNDERDOME
_COUNT
```

<a id="ePodiumBanner"></a>
### ePodiumBanner

```
enum ePodiumBanner
```
- kind script; VM CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`; differs between VMs

```
NORMAL = 0
ANNIVERSARY
FREEDM
CONTROL
LTM
MIXTAPE
TURBO
_COUNT
```

<a id="ePodiumBanner"></a>
### ePodiumBanner

```
enum ePodiumBanner
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`; differs between VMs

```
NORMAL = 0
ANNIVERSARY
FREEDM
CONTROL
LTM
MIXTAPE
TURBO
SR_LEGENDS
SR_REV
_COUNT
```

<a id="Equipment_GetDefaultShieldHP"></a>
### Equipment_GetDefaultShieldHP

```
float Equipment_GetDefaultShieldHP(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="EquipmentChanged"></a>
### EquipmentChanged

```
void EquipmentChanged( entity player, string equipSlot, int new )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="eScenariosHudPhase"></a>
### eScenariosHudPhase

```
enum eScenariosHudPhase
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

```
NONE
PICK
DROP
LIVE
WON
LOST
_count
```

<a id="eScenariosPhase"></a>
### eScenariosPhase

```
enum eScenariosPhase
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

```
FORMED
CHARSELECT
DROP
LIVE
ENDING
RETIRED
```

<a id="eShadowArmyMessageIndex"></a>
### eShadowArmyMessageIndex

```
enum eShadowArmyMessageIndex
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

```
LTM_DROP_ANNOUNCE_LEGEND
LTM_DROP_ANNOUNCE_SHADOW
RESPAWNING_AS_SHADOW_FIRST_TIME
RESPAWNING_AS_SHADOW
RESPAWNING_AS_SHADOW_FROM_LEGEND
RESPAWNING_AS_FULL_REV
RESPAWNING_AS_LEGEND
RESPAWNING_AS_LEGEND_EVAC
FULL_REV_SPAWNED_LEGEND
FULL_REV_SPAWNED_SHADOW
FULL_REV_KILLED
LEGEND_TEAM_SWITCHED_TO_REV
EVAC_CALLED_IN_RING_LEGEND
EVAC_CALLED_IN_RING_SHADOW
EVAC_CALLED_IN_EMERGENCY_LEGEND
EVAC_CALLED_IN_EMERGENCY_SHADOW
EVAC_ARRIVED_LEGEND
EVAC_ARRIVED_SHADOW
SAFE_ON_EVAC_SHIP
ALLIANCE_SWITCH_DISABLED_LEGEND
ALLIANCE_SWITCH_DISABLED_SHADOW
LEGENDS_RESPAWNED
LEGEND_ENTERED_EVAC_SHIP
EVAC_AREA_UPDATED
EVAC_LOCATION_REVEALED
BLANK
_count
```

<a id="eShadowArmyMessageType"></a>
### eShadowArmyMessageType

```
enum eShadowArmyMessageType
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

```
ANNOUNCE_ONLY
OBIT_ONLY
ANNOUNCE_AND_OBIT
_count
```

<a id="eShadowArmyRespawnBeaconState"></a>
### eShadowArmyRespawnBeaconState

```
enum eShadowArmyRespawnBeaconState
```
- kind script; VM SERVER; family gamemodes; enum; source `scripts/vscripts/gamemodes/shadow_army_respawn_beacon.nut`

```
IDLE
IN_USE
COOLDOWN
DISABLED_RING
TEMP_DISABLED
INVALID
_count
```

<a id="eSurvivalHints"></a>
### eSurvivalHints

```
enum eSurvivalHints
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

```
EQUIP
ORDNANCE
ORDNANCE_FUSE
ORDNANCE_FUSE_MULTI
CRYPTO_DRONE_ACCESS
```

<a id="eSurvivalSolosStat"></a>
### eSurvivalSolosStat

```
enum eSurvivalSolosStat
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_survival_solos.nut`
- Mode-specific table info for Game Summary Squad Data these should be specific to the final display location - e.g., 4 displays in "slot 4" -> 1 / 1a / 1b \| 2 \| 3 \| 4 \| 5 -- maps to --> [ 0, ... , 0 ] so 4 would be the 4th index - or 5th slot - *in the array* or position 3 on the UI.

```
EXTRA_LIVES_USED = 5
EXTRA_LIVES_PRESERVED = 6
```

<a id="eTDMState"></a>
### eTDMState

```
enum eTDMState
```
- kind script; VM SERVER, CLIENT; family gamemodes; enum; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

```
IN_PROGRESS = 0
NEXT_ROUND_NOW = 1
```

<a id="EvolvingArmor_SetEvolutionRuiAnimTime"></a>
### EvolvingArmor_SetEvolutionRuiAnimTime

```
void EvolvingArmor_SetEvolutionRuiAnimTime(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="eWinReason"></a>
### eWinReason

```
enum eWinReason
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`
- Taken from _gamestate.nut so that is would be available on all VMs

```
DEFAULT
SCORE_LIMIT
TIME_LIMIT
ELIMINATION
LOCKOUT
TEAM_FORFEIT
OBJECTIVE_COMPLETED
ADMIN_FORCED
_count
```

<a id="eWinterExpressObjectiveState"></a>
### eWinterExpressObjectiveState

```
enum eWinterExpressObjectiveState
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

```
UNCONTROLLED
CONTESTED
CONTROLLED
INACTIVE
```

<a id="eWinterExpressRoundEndCondition"></a>
### eWinterExpressRoundEndCondition

```
enum eWinterExpressRoundEndCondition
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

```
OBJECTIVE_CAPTURED
LAST_SQUAD_ALIVE
TIMER_EXPIRED
NO_SQUADS_ALIVE
OVERTIME_EXPIRED
```

<a id="eWinterExpressRoundState"></a>
### eWinterExpressRoundState

```
enum eWinterExpressRoundState
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

```
OBJECTIVE_ACTIVE
ABOUT_TO_CHANGE_STATIONS
CHANGING_STATIONS
ABOUT_TO_UNLOCK_STATION
```

<a id="EXPECTED_PARSED_CIRCLE_VALUE_COUNT"></a>
### EXPECTED_PARSED_CIRCLE_VALUE_COUNT

```
const int EXPECTED_PARSED_CIRCLE_VALUE_COUNT = 4
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="Fetch_IBMM_Timeout_For_Player"></a>
### Fetch_IBMM_Timeout_For_Player

```
bool Fetch_IBMM_Timeout_For_Player( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`

<a id="FIGHTER_GEAR_REF_COUNT_MAX"></a>
### FIGHTER_GEAR_REF_COUNT_MAX

```
const int FIGHTER_GEAR_REF_COUNT_MAX = 4
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="ForceAllRoundsToFinish_solomode"></a>
### ForceAllRoundsToFinish_solomode

```
void ForceAllRoundsToFinish_solomode(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="ForceHide1v1Scoreboard"></a>
### ForceHide1v1Scoreboard

```
void ForceHide1v1Scoreboard(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ForceScoreboardLoseFocus"></a>
### ForceScoreboardLoseFocus

```
void ForceScoreboardLoseFocus(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ForceShow1v1Scoreboard"></a>
### ForceShow1v1Scoreboard

```
void ForceShow1v1Scoreboard(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FreeDM_AddPlayerSecondaryScore"></a>
### FreeDM_AddPlayerSecondaryScore

```
void FreeDM_AddPlayerSecondaryScore( entity player, int newPoints )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_AddTeamScore"></a>
### FreeDM_AddTeamScore

```
void FreeDM_AddTeamScore( int team, int newPoints )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_CloseCharacterSelect"></a>
### FreeDM_CloseCharacterSelect

```
void FreeDM_CloseCharacterSelect(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FREEDM_DISABLED_BATTLE_CHATTER_EVENTS"></a>
### FREEDM_DISABLED_BATTLE_CHATTER_EVENTS

```
const array<string> FREEDM_DISABLED_BATTLE_CHATTER_EVENTS = [
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FREEDM_DISABLED_COMMS_ACTIONS"></a>
### FREEDM_DISABLED_COMMS_ACTIONS

```
const array<int> FREEDM_DISABLED_COMMS_ACTIONS = [
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_FFA_ApplyAbilities"></a>
### FreeDM_FFA_ApplyAbilities

```
void FreeDM_FFA_ApplyAbilities( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_loadout.nut`

<a id="FreeDM_FFA_ApplyArmor"></a>
### FreeDM_FFA_ApplyArmor

```
void FreeDM_FFA_ApplyArmor( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_loadout.nut`

<a id="FreeDM_FFA_GetLegacyPool"></a>
### FreeDM_FFA_GetLegacyPool

```
array<array<vector> > FreeDM_FFA_GetLegacyPool(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_legacy_spawns.nut`

<a id="FreeDM_FFA_GiveConsumables"></a>
### FreeDM_FFA_GiveConsumables

```
void FreeDM_FFA_GiveConsumables( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_loadout.nut`
- One of each is enough: PAS_INFINITE_HEAL keeps the stack from emptying.

<a id="FreeDM_FFA_GiveForcedWeapons"></a>
### FreeDM_FFA_GiveForcedWeapons

```
void FreeDM_FFA_GiveForcedWeapons( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_loadout.nut`

<a id="FreeDM_FFA_PrecacheForcedKit"></a>
### FreeDM_FFA_PrecacheForcedKit

```
void FreeDM_FFA_PrecacheForcedKit(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_loadout.nut`

<a id="FreeDM_FFA_RegisterLegacySpawns"></a>
### FreeDM_FFA_RegisterLegacySpawns

```
void FreeDM_FFA_RegisterLegacySpawns(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_legacy_spawns.nut`

<a id="FreeDM_FFA_ShouldGiveForcedWeapons"></a>
### FreeDM_FFA_ShouldGiveForcedWeapons

```
bool FreeDM_FFA_ShouldGiveForcedWeapons(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_loadout.nut`

<a id="FreeDM_GamemodeInitClient"></a>
### FreeDM_GamemodeInitClient

```
void FreeDM_GamemodeInitClient(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GamemodeInitServer"></a>
### FreeDM_GamemodeInitServer

```
void FreeDM_GamemodeInitServer(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GamemodeInitShared"></a>
### FreeDM_GamemodeInitShared

```
void FreeDM_GamemodeInitShared(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GetCurrentRank"></a>
### FreeDM_GetCurrentRank

```
int FreeDM_GetCurrentRank( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GetNumTeams"></a>
### FreeDM_GetNumTeams

```
int FreeDM_GetNumTeams(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GetOtherTeam"></a>
### FreeDM_GetOtherTeam

```
int FreeDM_GetOtherTeam( int team )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GetPlayerScores"></a>
### FreeDM_GetPlayerScores

```
array< TeamsScoreboardPlayerStats > FreeDM_GetPlayerScores( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GetScoreboardData"></a>
### FreeDM_GetScoreboardData

```
ScoreboardData FreeDM_GetScoreboardData(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GetSelectedLoadoutArmor"></a>
### FreeDM_GetSelectedLoadoutArmor

```
string FreeDM_GetSelectedLoadoutArmor( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_GivePlayerFullTactical"></a>
### FreeDM_GivePlayerFullTactical

```
void FreeDM_GivePlayerFullTactical( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_HasInfiniteAmmoOnAllWeapons"></a>
### FreeDM_HasInfiniteAmmoOnAllWeapons

```
bool FreeDM_HasInfiniteAmmoOnAllWeapons(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_IsFFA"></a>
### FreeDM_IsFFA

```
bool FreeDM_IsFFA(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_IsMatchWinnerDetermined"></a>
### FreeDM_IsMatchWinnerDetermined

```
bool FreeDM_IsMatchWinnerDetermined(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_Legacy_AddLocation"></a>
### FreeDM_Legacy_AddLocation

```
void FreeDM_Legacy_AddLocation( string mapName, string locName, array<array<vector> > spawns )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_ffa_legacy_spawns.nut`

<a id="FREEDM_MESSAGE_DURATION"></a>
### FREEDM_MESSAGE_DURATION

```
const float FREEDM_MESSAGE_DURATION = 5.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_ScoreboardSetup"></a>
### FreeDM_ScoreboardSetup

```
void FreeDM_ScoreboardSetup(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetAudioEvent"></a>
### FreeDM_SetAudioEvent

```
void FreeDM_SetAudioEvent( int event, string eventString )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetCallback_ArmorRefOverride"></a>
### FreeDM_SetCallback_ArmorRefOverride

```
void FreeDM_SetCallback_ArmorRefOverride( void functionref( entity player, string currentShieldRef ) func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetCallback_PostRespawnOverride"></a>
### FreeDM_SetCallback_PostRespawnOverride

```
void FreeDM_SetCallback_PostRespawnOverride( void functionref( entity player ) func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetCharacterInfo"></a>
### FreeDM_SetCharacterInfo

```
void FreeDM_SetCharacterInfo( var rui, int infoIndex, entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetCustomIndicatorCallBack"></a>
### FreeDM_SetCustomIndicatorCallBack

```
void FreeDM_SetCustomIndicatorCallBack( asset functionref( int team) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetDisplayScoreThread"></a>
### FreeDM_SetDisplayScoreThread

```
void FreeDM_SetDisplayScoreThread( void functionref() displayFunc )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetExcludedInfiniteAmmoWeaponTier"></a>
### FreeDM_SetExcludedInfiniteAmmoWeaponTier

```
void FreeDM_SetExcludedInfiniteAmmoWeaponTier( array<string> excludedInfiniteAmmoWeapons )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetGameplayMusicFunction"></a>
### FreeDM_SetGameplayMusicFunction

```
void FreeDM_SetGameplayMusicFunction( float functionref( int ) gameplayMusicFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetGameplayMusicStartKillsLeft"></a>
### FreeDM_SetGameplayMusicStartKillsLeft

```
void FreeDM_SetGameplayMusicStartKillsLeft( int scoreRemaining )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetIsScoreText"></a>
### FreeDM_SetIsScoreText

```
void FreeDM_SetIsScoreText( bool val )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetMatchWinner"></a>
### FreeDM_SetMatchWinner

```
void FreeDM_SetMatchWinner( int winningTeamOrAlliance, int victoryCondition )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`
- Because FreeDM can run with alliances or with teams, make sure you are passing in the winning team for non alliance modes and the winning alliance for alliance modes here.

<a id="FreeDM_SetScoreboardSetupFunc"></a>
### FreeDM_SetScoreboardSetupFunc

```
void FreeDM_SetScoreboardSetupFunc( void functionref() scoreBoardFunc )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="FreeDM_SetScoreEventRoundWinningKillReplayEnts"></a>
### FreeDM_SetScoreEventRoundWinningKillReplayEnts

```
void FreeDM_SetScoreEventRoundWinningKillReplayEnts( entity victim, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`
- Essentially identical to SetDefaultRoundWinningKillReplayEntities, but checks freedm-specific gamestate to ensure we always set the right ents see R5DEV-562427

<a id="FreeDM_SetVOEndScoreDelta"></a>
### FreeDM_SetVOEndScoreDelta

```
void FreeDM_SetVOEndScoreDelta( int endScoreDelta )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`
- Set how many points a team needs to be from the score limit when we trigger the team about to win VO

<a id="FREEROAM_WM_KIT_WALK"></a>
### FREEROAM_WM_KIT_WALK

```
const array<string> FREEROAM_WM_KIT_WALK = [
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`
- Gold-first walk for freeroam defaults.

<a id="FREEROAM_WM_SLOT_PRIMARY_0"></a>
### FREEROAM_WM_SLOT_PRIMARY_0

```
const int FREEROAM_WM_SLOT_PRIMARY_0 = 0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`
- Engine WEAPON_INVENTORY_SLOT_PRIMARY_* is not registered on UI VM. S21 primary mains are 0/1 (same values the engine uses on SERVER/CLIENT).

<a id="FREEROAM_WM_SLOT_PRIMARY_1"></a>
### FREEROAM_WM_SLOT_PRIMARY_1

```
const int FREEROAM_WM_SLOT_PRIMARY_1 = 1
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_SUFFIX_BLUE"></a>
### FREEROAM_WM_SUFFIX_BLUE

```
const string FREEROAM_WM_SUFFIX_BLUE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_SUFFIX_CRATE"></a>
### FREEROAM_WM_SUFFIX_CRATE

```
const string FREEROAM_WM_SUFFIX_CRATE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_SUFFIX_GOLD"></a>
### FREEROAM_WM_SUFFIX_GOLD

```
const string FREEROAM_WM_SUFFIX_GOLD = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`
- Match sh_survival_loot WEAPON_LOCKEDSET_SUFFIX_* (local for UI without loot headers).

<a id="FREEROAM_WM_SUFFIX_PURPLE"></a>
### FREEROAM_WM_SUFFIX_PURPLE

```
const string FREEROAM_WM_SUFFIX_PURPLE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_SUFFIX_WHITE"></a>
### FREEROAM_WM_SUFFIX_WHITE

```
const string FREEROAM_WM_SUFFIX_WHITE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_TIER_AUTO"></a>
### FREEROAM_WM_TIER_AUTO

```
const string FREEROAM_WM_TIER_AUTO = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_TIER_BARE"></a>
### FREEROAM_WM_TIER_BARE

```
const string FREEROAM_WM_TIER_BARE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_TIER_BLUE"></a>
### FREEROAM_WM_TIER_BLUE

```
const string FREEROAM_WM_TIER_BLUE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_TIER_GOLD"></a>
### FREEROAM_WM_TIER_GOLD

```
const string FREEROAM_WM_TIER_GOLD = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_TIER_PURPLE"></a>
### FREEROAM_WM_TIER_PURPLE

```
const string FREEROAM_WM_TIER_PURPLE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FREEROAM_WM_TIER_WHITE"></a>
### FREEROAM_WM_TIER_WHITE

```
const string FREEROAM_WM_TIER_WHITE = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FreeroamWeaponsMenu_ApplyLoadoutCosmetics"></a>
### FreeroamWeaponsMenu_ApplyLoadoutCosmetics

```
void FreeroamWeaponsMenu_ApplyLoadoutCosmetics( entity player, entity weapon )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`
- Same path as floor pickup when loot has no baked skin GUID: player loadout skin + charm.

<a id="FreeroamWeaponsMenu_ClassnameEndsWithCrate"></a>
### FreeroamWeaponsMenu_ClassnameEndsWithCrate

```
bool FreeroamWeaponsMenu_ClassnameEndsWithCrate( string classname )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FreeroamWeaponsMenu_DisplayNameForBase"></a>
### FreeroamWeaponsMenu_DisplayNameForBase

```
string FreeroamWeaponsMenu_DisplayNameForBase( string baseClass )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FreeroamWeaponsMenu_GetCategoryWeapons"></a>
### FreeroamWeaponsMenu_GetCategoryWeapons

```
array FreeroamWeaponsMenu_GetCategoryWeapons(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`
- Catalog for the selector panel. ItemFlavor_GetLongName is CLIENT\|\|UI only.

<a id="FreeroamWeaponsMenu_GiveAkimbo"></a>
### FreeroamWeaponsMenu_GiveAkimbo

```
entity FreeroamWeaponsMenu_GiveAkimbo( entity player, string baseWeapon, int slot, string tier = FREEROAM_WM_TIER_BARE )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`
- Same pair the loot path builds from a second pickup: main in <slot>, partner in the dual slot.

<a id="FreeroamWeaponsMenu_GiveFreeform"></a>
### FreeroamWeaponsMenu_GiveFreeform

```
entity FreeroamWeaponsMenu_GiveFreeform( entity player, string baseWeapon, int slot, array<string> mods )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`

<a id="FreeroamWeaponsMenu_GiveKit"></a>
### FreeroamWeaponsMenu_GiveKit

```
entity FreeroamWeaponsMenu_GiveKit( entity player, string baseWeapon, int slot, string tier = FREEROAM_WM_TIER_AUTO )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`

<a id="FreeroamWeaponsMenu_IsCarePackageRef"></a>
### FreeroamWeaponsMenu_IsCarePackageRef

```
bool FreeroamWeaponsMenu_IsCarePackageRef( string ref )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`
- A care-package weapon is already its own complete kit, so it must not be collapsed to its base weapon: the tier walk would then hand back the gold set instead. Most are identifiable by the _crate suffix, but not all -- the Cupid bow is a care-package ref named mp_weapon_bow_cupid, and collapsing it returned mp_weapon_bow_gold. The loot row is the authority, so use it where the loot tables are readable and fall back to the name on the UI VM.

<a id="FreeroamWeaponsMenu_IsExcludedBaseWeapon"></a>
### FreeroamWeaponsMenu_IsExcludedBaseWeapon

```
bool FreeroamWeaponsMenu_IsExcludedBaseWeapon( string baseClass )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FreeroamWeaponsMenu_OnCloseSelector"></a>
### FreeroamWeaponsMenu_OnCloseSelector

```
void FreeroamWeaponsMenu_OnCloseSelector( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`

<a id="FreeroamWeaponsMenu_OnGiveCommand"></a>
### FreeroamWeaponsMenu_OnGiveCommand

```
void FreeroamWeaponsMenu_OnGiveCommand( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`
- Args: kit <slot> <baseRef> [tier] free <slot> <baseRef> [mods...] refill strip <slot> ord <ordnanceRef> Also accepts legacy bare: <p\|s> <ref> [mods...] (tgive-shaped)

<a id="FreeroamWeaponsMenu_OnPlayerDisconnected"></a>
### FreeroamWeaponsMenu_OnPlayerDisconnected

```
void FreeroamWeaponsMenu_OnPlayerDisconnected( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`

<a id="FreeroamWeaponsMenu_OnSelectSlot"></a>
### FreeroamWeaponsMenu_OnSelectSlot

```
void FreeroamWeaponsMenu_OnSelectSlot( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`

<a id="FreeroamWeaponsMenu_Refill"></a>
### FreeroamWeaponsMenu_Refill

```
void FreeroamWeaponsMenu_Refill( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`

<a id="FreeroamWeaponsMenu_ResolveKitRef"></a>
### FreeroamWeaponsMenu_ResolveKitRef

```
string FreeroamWeaponsMenu_ResolveKitRef( string baseWeapon, string tier = FREEROAM_WM_TIER_AUTO )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`
- Best valid loot ref for base (may equal base when bare). SERVER uses loot tables.

<a id="FreeroamWeaponsMenu_ServerInit"></a>
### FreeroamWeaponsMenu_ServerInit

```
void FreeroamWeaponsMenu_ServerInit(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`

<a id="FreeroamWeaponsMenu_SlotFromArg"></a>
### FreeroamWeaponsMenu_SlotFromArg

```
int FreeroamWeaponsMenu_SlotFromArg( string arg )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="FreeroamWeaponsMenu_Strip"></a>
### FreeroamWeaponsMenu_Strip

```
void FreeroamWeaponsMenu_Strip( entity player, int slot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sv_freeroam_weapons_menu.nut`

<a id="FreeroamWeaponsMenu_TierFromArg"></a>
### FreeroamWeaponsMenu_TierFromArg

```
string FreeroamWeaponsMenu_TierFromArg( string arg )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/freeroam_weapons_menu/sh_freeroam_weapons_menu.gnut`

<a id="Frontline"></a>
### Frontline

```
struct Frontline
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/_frontline.gnut`

```
vector origin = <0,0,0>
vector combatDir = <0,0,0>
vector line = <0,0,0>
float width = 2048.0
vector friendlyCenter = <0,0,0>
vector enemyCenter = <0,0,0>
float lastCalcTime = -1.0
```

<a id="FS1v1_Elo_RecordKill"></a>
### FS1v1_Elo_RecordKill

```
void FS1v1_Elo_RecordKill( entity killer, entity victim, bool locked )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- One entry per duel kill, in order. The host weighs repeats and locked series, so the order and the locked flag both have to survive the trip.

<a id="FS1v1_Elo_ResetLog"></a>
### FS1v1_Elo_ResetLog

```
void FS1v1_Elo_ResetLog(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS1v1_OnEntitiesDidLoad"></a>
### FS1v1_OnEntitiesDidLoad

```
void FS1v1_OnEntitiesDidLoad(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS1v1_RemoteStats_RecordWeaponDamage"></a>
### FS1v1_RemoteStats_RecordWeaponDamage

```
void FS1v1_RemoteStats_RecordWeaponDamage( entity attacker, var damageInfo, float dmg )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS1v1_RemoteStats_ResetWeapon"></a>
### FS1v1_RemoteStats_ResetWeapon

```
void FS1v1_RemoteStats_ResetWeapon( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS1v1_RemoteStats_SubmitSession"></a>
### FS1v1_RemoteStats_SubmitSession

```
void FS1v1_RemoteStats_SubmitSession(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS1v1_Stats_Cleanup"></a>
### FS1v1_Stats_Cleanup

```
void FS1v1_Stats_Cleanup( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="FS1v1_Stats_Load"></a>
### FS1v1_Stats_Load

```
void FS1v1_Stats_Load( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="FS1v1_Stats_MarkDirty"></a>
### FS1v1_Stats_MarkDirty

```
void FS1v1_Stats_MarkDirty( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="FS_1v1_AbilitiesAllowed"></a>
### FS_1v1_AbilitiesAllowed

```
bool FS_1v1_AbilitiesAllowed( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="FS_1v1_ApplyCharacter"></a>
### FS_1v1_ApplyCharacter

```
void FS_1v1_ApplyCharacter( entity player, int index = -1 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- The only writer of a player's legend. The playlist force outranks every caller's index, and the loadout slot the UI reads and the setfile the world renders are written together -- writing one without the other is what makes the two disagree.

<a id="FS_1v1_ApplyForcedCharacter"></a>
### FS_1v1_ApplyForcedCharacter

```
void FS_1v1_ApplyForcedCharacter( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="FS_1v1_ApplyLobbyCinematicHudFlags"></a>
### FS_1v1_ApplyLobbyCinematicHudFlags

```
void FS_1v1_ApplyLobbyCinematicHudFlags( entity player, int state )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1v1_ApplyLobbyLoadout"></a>
### FS_1v1_ApplyLobbyLoadout

```
void FS_1v1_ApplyLobbyLoadout( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_1v1_ApplyPlayerCamo"></a>
### FS_1v1_ApplyPlayerCamo

```
void FS_1v1_ApplyPlayerCamo( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- Camo 0 wears the legend's own skin family; 1..8 pick a camo and 9 randomises. Skin family 2 only exists on the custom pilot models, so forcing it on a legend that never opted into a camo is what leaves the body untextured.

<a id="FS_1v1_ApplyWaitingRoomForMap"></a>
### FS_1v1_ApplyWaitingRoomForMap

```
void FS_1v1_ApplyWaitingRoomForMap(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1v1_AuditRealmSlots"></a>
### FS_1v1_AuditRealmSlots

```
void FS_1v1_AuditRealmSlots( string where )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- Occupancy must track the live group count exactly. Drift is a leak, and at 60 concurrent duels the pool is three slots from refusing every future pairing.

<a id="FS_1v1_BeginLeaderboardTransition"></a>
### FS_1v1_BeginLeaderboardTransition

```
void FS_1v1_BeginLeaderboardTransition(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1V1_CAMO_RANDOM"></a>
### FS_1V1_CAMO_RANDOM

```
const int FS_1V1_CAMO_RANDOM = 9
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_CareerStatsChanged"></a>
### FS_1v1_CareerStatsChanged

```
void FS_1v1_CareerStatsChanged( entity player, int newVal )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="FS_1v1_ChallengeLegendsActive"></a>
### FS_1v1_ChallengeLegendsActive

```
bool FS_1v1_ChallengeLegendsActive( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="FS_1v1_ChallengesOnDisconnect"></a>
### FS_1v1_ChallengesOnDisconnect

```
void FS_1v1_ChallengesOnDisconnect( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="FS_1v1_ChampionFX_Precache"></a>
### FS_1v1_ChampionFX_Precache

```
void FS_1v1_ChampionFX_Precache(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="FS_1v1_ChampionRoomIsRunning"></a>
### FS_1v1_ChampionRoomIsRunning

```
bool FS_1v1_ChampionRoomIsRunning(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="FS_1v1_CharacterResetOverride"></a>
### FS_1v1_CharacterResetOverride

```
ItemFlavor FS_1v1_CharacterResetOverride( EHI playerEHI )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- Loadout slot validation resets the character slot to a random legend whenever it judges the stored one invalid or locked -- which it always does here, because GRX never reports an entitlement on this server. That reset lands after the force.

<a id="FS_1v1_CountFreeRealmSlots"></a>
### FS_1v1_CountFreeRealmSlots

```
int FS_1v1_CountFreeRealmSlots(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- Slots free right now. The mask is an i64 with bit 0 as the lobby, so there are exactly MAX_REALM duel slots and 120 players run 60 of them at once.

<a id="FS_1V1_DEFAULT_LEGEND_INDEX"></a>
### FS_1V1_DEFAULT_LEGEND_INDEX

```
const int FS_1V1_DEFAULT_LEGEND_INDEX = 8
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`
- Indices into LEGEND_CHARACTER_REFS. Anything above the last entry is a custom pilot model, not a legend, and resolves through SetPlayerCustomModel instead.

<a id="FS_1V1_DEFAULT_LEGEND_REF"></a>
### FS_1V1_DEFAULT_LEGEND_REF

```
const string FS_1V1_DEFAULT_LEGEND_REF = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_DisplayHints"></a>
### FS_1v1_DisplayHints

```
void FS_1v1_DisplayHints( int state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_DumpLegendTable"></a>
### FS_1v1_DumpLegendTable

```
void FS_1v1_DumpLegendTable(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- The ref -> setfile table this build actually resolves. Setfiles carry ability codenames, not legend names -- character_wraith is pilot_survival_closer, character_gibraltar is pilot_survival_gunner -- so read the pairing, not the name.

<a id="FS_1v1_EnqueueFromRecap"></a>
### FS_1v1_EnqueueFromRecap

```
void FS_1v1_EnqueueFromRecap( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_1v1_EvictSpectatorsFromRealm"></a>
### FS_1v1_EvictSpectatorsFromRealm

```
void FS_1v1_EvictSpectatorsFromRealm( int realmIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_1v1_FindPlayerByName"></a>
### FS_1v1_FindPlayerByName

```
entity FS_1v1_FindPlayerByName( string name )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_ForceCloseVoluntaryLeaderboard"></a>
### FS_1v1_ForceCloseVoluntaryLeaderboard

```
void FS_1v1_ForceCloseVoluntaryLeaderboard(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_ForcedCharacterIndex"></a>
### FS_1v1_ForcedCharacterIndex

```
int FS_1v1_ForcedCharacterIndex( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="FS_1v1_ForgetSpectatorRealm"></a>
### FS_1v1_ForgetSpectatorRealm

```
void FS_1v1_ForgetSpectatorRealm( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_1v1_GatherPlayersToWaitingRoom"></a>
### FS_1v1_GatherPlayersToWaitingRoom

```
void FS_1v1_GatherPlayersToWaitingRoom(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_1v1_GetCharacterByIndex"></a>
### FS_1v1_GetCharacterByIndex

```
ItemFlavor FS_1v1_GetCharacterByIndex( int index )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="FS_1v1_GetCharacterFlavorByIndex"></a>
### FS_1v1_GetCharacterFlavorByIndex

```
ItemFlavor FS_1v1_GetCharacterFlavorByIndex( int index )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_GetForcedCharacter"></a>
### FS_1v1_GetForcedCharacter

```
ItemFlavor FS_1v1_GetForcedCharacter( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="FS_1v1_GetForcedCharacterFlavor"></a>
### FS_1v1_GetForcedCharacterFlavor

```
ItemFlavor FS_1v1_GetForcedCharacterFlavor(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`
- flowstateChosenCharacterRef names a legend the index table does not carry.

<a id="FS_1v1_GetPlayersResting"></a>
### FS_1v1_GetPlayersResting

```
table<int,bool> FS_1v1_GetPlayersResting(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_1v1_GetPlayersWaiting"></a>
### FS_1v1_GetPlayersWaiting

```
table<int, QueuedPlayer> FS_1v1_GetPlayersWaiting(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_1v1_GiveLockedWeapon"></a>
### FS_1v1_GiveLockedWeapon

```
entity FS_1v1_GiveLockedWeapon( entity player, string weaponclass, int slot, array<string> fallbackMods, string choiceOverride = "" )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="FS_1v1_GiveScenarioLoadout"></a>
### FS_1v1_GiveScenarioLoadout

```
void FS_1v1_GiveScenarioLoadout( entity player, bool giveWeapons )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`
- Scenarios fight kit: consumables and melee always, the host's weapon pool only when the fight does not start empty-handed.

<a id="FS_1v1_HasPanelLocation"></a>
### FS_1v1_HasPanelLocation

```
bool FS_1v1_HasPanelLocation(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`
- g_waitingRoomPanelLocation is only filled when a map's spawn data carries a panels row. Most do not, and an unset location puts the panel at the world origin instead of the waiting room -- which reads as "the panel is missing".

<a id="FS_1v1_HideFfaPlayHud"></a>
### FS_1v1_HideFfaPlayHud

```
void FS_1v1_HideFfaPlayHud(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_InitHelpers"></a>
### FS_1v1_InitHelpers

```
void FS_1v1_InitHelpers(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_InitPlaylistSettings"></a>
### FS_1v1_InitPlaylistSettings

```
void FS_1v1_InitPlaylistSettings(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_InstallWaitingRoomEngineSpawns"></a>
### FS_1v1_InstallWaitingRoomEngineSpawns

```
void FS_1v1_InstallWaitingRoomEngineSpawns(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- One shot. Never CreateEntity a spawnpoint, and never SetOrigin one onto the waiting-room coords -- those fail DispatchSpawn. Placement is the teleport.

<a id="FS_1v1_IsForceCharacter"></a>
### FS_1v1_IsForceCharacter

```
bool FS_1v1_IsForceCharacter(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`
- SharedInit runs before ShPlaylist_Init; the client never re-reads the cache. Missing var on fs_1v1 still forces -- that playlist's contract is one legend.

<a id="FS_1v1_IsLobbyState"></a>
### FS_1v1_IsLobbyState

```
bool FS_1v1_IsLobbyState( int state )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1V1_LAST_LEGEND_INDEX"></a>
### FS_1V1_LAST_LEGEND_INDEX

```
const int FS_1V1_LAST_LEGEND_INDEX = 10
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_LobbyHasGuns"></a>
### FS_1v1_LobbyHasGuns

```
bool FS_1v1_LobbyHasGuns( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_1v1_LockedSetSuffixForChoice"></a>
### FS_1v1_LockedSetSuffixForChoice

```
string FS_1v1_LockedSetSuffixForChoice( string choice )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="FS_1v1_OnCharacterSlotChanged"></a>
### FS_1v1_OnCharacterSlotChanged

```
void FS_1v1_OnCharacterSlotChanged( EHI playerEHI, ItemFlavor flavor )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- Names every writer of the character slot. The champion screen renders this networked value while the player wears whatever setfile was applied last, so when the two disagree this is the half that moved.

<a id="FS_1v1_OnFullScoreboardClosed"></a>
### FS_1v1_OnFullScoreboardClosed

```
void FS_1v1_OnFullScoreboardClosed(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`
- Called from UI OnLeaderboardClose so X/back/CloseAllMenus cannot leave fullScoreboardOpen stuck.

<a id="FS_1V1_PAIR_CREATED"></a>
### FS_1V1_PAIR_CREATED

```
const int FS_1V1_PAIR_CREATED = 1
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1V1_PAIR_FAILED"></a>
### FS_1V1_PAIR_FAILED

```
const int FS_1V1_PAIR_FAILED = 2
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1V1_PAIR_NONE"></a>
### FS_1V1_PAIR_NONE

```
const int FS_1V1_PAIR_NONE = 0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- TryCreateOneMatch outcome. FAILED means this one pair cannot be created right now, not that the queue is done -- the pass excludes the pair and keeps going.

<a id="FS_1V1_PANEL_FORWARD_DIST"></a>
### FS_1V1_PANEL_FORWARD_DIST

```
const float FS_1V1_PANEL_FORWARD_DIST = 250.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- Notification panel placement when a map ships no panels row: out in front of the waiting-room spawn, a little above eye level.

<a id="FS_1V1_PANEL_HEIGHT"></a>
### FS_1V1_PANEL_HEIGHT

```
const float FS_1V1_PANEL_HEIGHT = 80.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1v1_PickWaitingRoomLoc"></a>
### FS_1v1_PickWaitingRoomLoc

```
LocPair FS_1v1_PickWaitingRoomLoc(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1v1_PlayerHasClient"></a>
### FS_1v1_PlayerHasClient

```
bool FS_1v1_PlayerHasClient( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_PublishCareerStats"></a>
### FS_1v1_PublishCareerStats

```
void FS_1v1_PublishCareerStats( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="FS_1v1_PublishConnectedCount"></a>
### FS_1v1_PublishConnectedCount

```
void FS_1v1_PublishConnectedCount(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1v1_PublishInputState"></a>
### FS_1v1_PublishInputState

```
void FS_1v1_PublishInputState( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_input_detector.nut`
- p.input is what the matchmaker reads and FS_PlayerIsMnk is what every HUD reads. Publish one from the other so they can never disagree.

<a id="FS_1v1_PushChallengeState"></a>
### FS_1v1_PushChallengeState

```
void FS_1v1_PushChallengeState( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="FS_1v1_QueueChallengePick"></a>
### FS_1v1_QueueChallengePick

```
string FS_1v1_QueueChallengePick( entity player, bool onlyIfUnpicked = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- Returns a localization token describing why the pick was refused, or "" when queued.

<a id="FS_1v1_RateSpawnpoints"></a>
### FS_1v1_RateSpawnpoints

```
void FS_1v1_RateSpawnpoints( int checkClass, array<entity> spawnpoints, int team, entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- CalculateRating on a non-spawnpoint is a script error (host shutdown).

<a id="FS_1V1_REALM_LOW_WATERMARK"></a>
### FS_1V1_REALM_LOW_WATERMARK

```
const int FS_1V1_REALM_LOW_WATERMARK = 6
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- Warn while there is still room to act; 120 players run 60 of the 63 slots.

<a id="FS_1v1_RearmQueueForRound"></a>
### FS_1v1_RearmQueueForRound

```
void FS_1v1_RearmQueueForRound(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- Both queue deadlines burn through the whole round transition -- champion screen, mandatory leaderboard, round intro -- while nothing can be paired, so a player queued at round end reached live matchmaking already past both. Restart everyone from zero the moment pairing actually opens.

<a id="FS_1v1_RecordForfeit"></a>
### FS_1v1_RecordForfeit

```
void FS_1v1_RecordForfeit( MatchGroup group, entity leaver )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- Disconnect has no kill event. Deaths are written here because GamemodeUtility_OnPlayerKilled never runs for a disconnect.

<a id="FS_1v1_RefreshQueueGrace"></a>
### FS_1v1_RefreshQueueGrace

```
void FS_1v1_RefreshQueueGrace( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- Wait-time setting changed while the player sits in the queue. The new value starts now: charging it the time already served expires a longer wait the instant it is set, and the countdown bar never appears.

<a id="FS_1v1_RegisterMode"></a>
### FS_1v1_RegisterMode

```
void FS_1v1_RegisterMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_register.gnut`

<a id="FS_1v1_RegisterNetwork"></a>
### FS_1v1_RegisterNetwork

```
void FS_1v1_RegisterNetwork(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="FS_1v1_ReleaseChallengeSide"></a>
### FS_1v1_ReleaseChallengeSide

```
void FS_1v1_ReleaseChallengeSide( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`

<a id="FS_1v1_RequestRestingNotificationRefresh"></a>
### FS_1v1_RequestRestingNotificationRefresh

```
void FS_1v1_RequestRestingNotificationRefresh(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- Coalesce RESTING panel refreshes to one per frame -- a refresh is a reliable remote per character of the count text.

<a id="FS_1v1_ResolveCharacter"></a>
### FS_1v1_ResolveCharacter

```
ItemFlavor FS_1v1_ResolveCharacter( entity player, int index )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- Never blocks. LoadoutSlot_WaitForItemFlavor parks until the slot publishes, and on a forced-legend playlist the slot the caller is waiting for is the one the force is about to overwrite -- so the wait is what stalls match start.

<a id="FS_1v1_RestoreFfaPlayHud"></a>
### FS_1v1_RestoreFfaPlayHud

```
void FS_1v1_RestoreFfaPlayHud(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_RetireChallengeLegends"></a>
### FS_1v1_RetireChallengeLegends

```
void FS_1v1_RetireChallengeLegends( MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- Called with the group already invalid, so every resolve below lands on the playlist legend. Clears what the challenge legends left in the fight realm.

<a id="FS_1v1_RoundIntroTime"></a>
### FS_1v1_RoundIntroTime

```
float FS_1v1_RoundIntroTime(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Lead-in before a round's combat clock starts. Drives the TDM countdown RUI and holds matchmaking; 0 disables the intro.

<a id="FS_1v1_RunChallengePick"></a>
### FS_1v1_RunChallengePick

```
void FS_1v1_RunChallengePick( MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- Runs between a challenge round's respawn and its weapons. Both fighters are held still while either one picks, so a quick lock cannot shoot a player still in the menu.

<a id="FS_1v1_SampleQueueLatency"></a>
### FS_1v1_SampleQueueLatency

```
void FS_1v1_SampleQueueLatency(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- GetLatency is a native and the pairing scan is quadratic -- sample once per pass, not per pair.

<a id="FS_1v1_SetCombatHudVisible"></a>
### FS_1v1_SetCombatHudVisible

```
void FS_1v1_SetCombatHudVisible( bool show )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_SetMinimapVisible"></a>
### FS_1v1_SetMinimapVisible

```
void FS_1v1_SetMinimapVisible( bool show )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_SetupLeaderboardGladCard"></a>
### FS_1v1_SetupLeaderboardGladCard

```
void FS_1v1_SetupLeaderboardGladCard( var panel, string playerName, int charGuid, int skinGuid, int frameGuid, int careerKills, int careerDeaths )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_1v1_gladcard.nut`

<a id="FS_1v1_SharedInit"></a>
### FS_1v1_SharedInit

```
void FS_1v1_SharedInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="FS_1v1_ShouldBlockLobbyMelee"></a>
### FS_1v1_ShouldBlockLobbyMelee

```
bool FS_1v1_ShouldBlockLobbyMelee( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_ShouldShowCombatHud"></a>
### FS_1v1_ShouldShowCombatHud

```
bool FS_1v1_ShouldShowCombatHud( int state )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_1v1_SpawnPairDesc"></a>
### FS_1v1_SpawnPairDesc

```
string FS_1v1_SpawnPairDesc( int idx )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1V1_SPECTATE_COOLDOWN"></a>
### FS_1V1_SPECTATE_COOLDOWN

```
const float FS_1V1_SPECTATE_COOLDOWN = 2.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1v1_StripAbilities"></a>
### FS_1v1_StripAbilities

```
void FS_1v1_StripAbilities( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`
- Legend abilities off. The offhand-disabled flag is still cleared, or the round-transition Server_TurnOffhandWeaponsDisabledOn would also take melee and consumables with it.

<a id="FS_1v1_SweepStaleMatchmakingState"></a>
### FS_1v1_SweepStaleMatchmakingState

```
void FS_1v1_SweepStaleMatchmakingState(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- Sweep gone players, half-dead challenge locks, and waitingFor1v1 with no lock -- each starves pairing.

<a id="FS_1v1_TeardownLeaderboardGladCard"></a>
### FS_1v1_TeardownLeaderboardGladCard

```
void FS_1v1_TeardownLeaderboardGladCard(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_1v1_gladcard.nut`

<a id="FS_1v1_ToggleFullScoreboard"></a>
### FS_1v1_ToggleFullScoreboard

```
void FS_1v1_ToggleFullScoreboard( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`
- Map key (toggle_map / default M): Flowstate FSLeaderboard.

<a id="FS_1v1_ToggleMuteByName"></a>
### FS_1v1_ToggleMuteByName

```
void FS_1v1_ToggleMuteByName( string name )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_ToggleUIVisibility"></a>
### FS_1v1_ToggleUIVisibility

```
void FS_1v1_ToggleUIVisibility( bool toggle, entity newEnt )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FS_1v1_TrackSpectatorRealm"></a>
### FS_1v1_TrackSpectatorRealm

```
void FS_1v1_TrackSpectatorRealm( entity player, int realmIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- A spectator borrows the realm of the duel it is watching. That slot is reissued the moment the duel ends, so the borrow has to be tracked and revoked.

<a id="FS_1v1_WaitingRoomEngineSpawn"></a>
### FS_1v1_WaitingRoomEngineSpawn

```
entity FS_1v1_WaitingRoomEngineSpawn( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="FS_1v1_WorldBanner_GetOrigin"></a>
### FS_1v1_WorldBanner_GetOrigin

```
vector FS_1v1_WorldBanner_GetOrigin(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="FS_1v1_WorldBanner_IsReady"></a>
### FS_1v1_WorldBanner_IsReady

```
bool FS_1v1_WorldBanner_IsReady(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="FS_1v1_WorldBanner_PushToPlayer"></a>
### FS_1v1_WorldBanner_PushToPlayer

```
void FS_1v1_WorldBanner_PushToPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="FS_1v1_WorldBanner_StoreAndBroadcast"></a>
### FS_1v1_WorldBanner_StoreAndBroadcast

```
void FS_1v1_WorldBanner_StoreAndBroadcast( vector origin, vector angles, float width, float height )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`

<a id="FS_Arenas_RegisterMode"></a>
### FS_Arenas_RegisterMode

```
void FS_Arenas_RegisterMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_fs_arenas_register.gnut`

<a id="FS_ArenaWalls_ClearExclusiveRealm"></a>
### FS_ArenaWalls_ClearExclusiveRealm

```
void FS_ArenaWalls_ClearExclusiveRealm(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_Collect"></a>
### FS_ArenaWalls_Collect

```
void FS_ArenaWalls_Collect(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_Drop"></a>
### FS_ArenaWalls_Drop

```
void FS_ArenaWalls_Drop( entity ent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_DropAll"></a>
### FS_ArenaWalls_DropAll

```
void FS_ArenaWalls_DropAll(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_GetAll"></a>
### FS_ArenaWalls_GetAll

```
array<entity> FS_ArenaWalls_GetAll(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_GetEmitters"></a>
### FS_ArenaWalls_GetEmitters

```
array<entity> FS_ArenaWalls_GetEmitters(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_GetStartZone"></a>
### FS_ArenaWalls_GetStartZone

```
array<entity> FS_ArenaWalls_GetStartZone(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_Init"></a>
### FS_ArenaWalls_Init

```
void FS_ArenaWalls_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_IsOwned"></a>
### FS_ArenaWalls_IsOwned

```
bool FS_ArenaWalls_IsOwned( entity ent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_Raise"></a>
### FS_ArenaWalls_Raise

```
void FS_ArenaWalls_Raise( entity ent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_RaiseAll"></a>
### FS_ArenaWalls_RaiseAll

```
void FS_ArenaWalls_RaiseAll(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_SetAshHolosHidden"></a>
### FS_ArenaWalls_SetAshHolosHidden

```
void FS_ArenaWalls_SetAshHolosHidden( bool hidden )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_ArenaWalls_SetExclusiveRealm"></a>
### FS_ArenaWalls_SetExclusiveRealm

```
void FS_ArenaWalls_SetExclusiveRealm( int realm )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_arena_walls.nut`

<a id="FS_CAP_CUSTOM_SCOREBOARD"></a>
### FS_CAP_CUSTOM_SCOREBOARD

```
const int FS_CAP_CUSTOM_SCOREBOARD = 0x0040
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_DUEL_QUEUE"></a>
### FS_CAP_DUEL_QUEUE

```
const int FS_CAP_DUEL_QUEUE = 0x0002
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_DUEL_REALMS"></a>
### FS_CAP_DUEL_REALMS

```
const int FS_CAP_DUEL_REALMS = 0x0001
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`
- Capability bits (OR together)

<a id="FS_CAP_FORCE_PLAYING_SHELL"></a>
### FS_CAP_FORCE_PLAYING_SHELL

```
const int FS_CAP_FORCE_PLAYING_SHELL = 0x0400
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_IBMM"></a>
### FS_CAP_IBMM

```
const int FS_CAP_IBMM = 0x0200
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_NO_BR_DEATH_SCREEN"></a>
### FS_CAP_NO_BR_DEATH_SCREEN

```
const int FS_CAP_NO_BR_DEATH_SCREEN = 0x0004
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_NO_ELIMINATION"></a>
### FS_CAP_NO_ELIMINATION

```
const int FS_CAP_NO_ELIMINATION = 0x0008
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_NO_FLINCH"></a>
### FS_CAP_NO_FLINCH

```
const int FS_CAP_NO_FLINCH = 0x0080
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_NO_SPECTATOR_THREAD"></a>
### FS_CAP_NO_SPECTATOR_THREAD

```
const int FS_CAP_NO_SPECTATOR_THREAD = 0x0010
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_REST_ROOM"></a>
### FS_CAP_REST_ROOM

```
const int FS_CAP_REST_ROOM = 0x0100
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_CAP_SURVIVAL_INVENTORY_UI"></a>
### FS_CAP_SURVIVAL_INVENTORY_UI

```
const int FS_CAP_SURVIVAL_INVENTORY_UI = 0x0020
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_ClearRealmsAndAddPlayerToAllRealms"></a>
### FS_ClearRealmsAndAddPlayerToAllRealms

```
void FS_ClearRealmsAndAddPlayerToAllRealms( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_Coaching_GetAvailableMatchIdentifier"></a>
### FS_Coaching_GetAvailableMatchIdentifier

```
int FS_Coaching_GetAvailableMatchIdentifier(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_demo.nut`

<a id="FS_Coaching_OnDamage"></a>
### FS_Coaching_OnDamage

```
void FS_Coaching_OnDamage( MatchGroup group, entity attacker, entity victim, string weapon, float damage )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_demo.nut`
- One damage marker per attacker per 100 ms keeps the timeline readable.

<a id="FS_Coaching_StartRecording"></a>
### FS_Coaching_StartRecording

```
void FS_Coaching_StartRecording( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_demo.nut`
- Called by both duelists as they spawn into a round; the first call starts it.

<a id="FS_Coaching_StopForGroup"></a>
### FS_Coaching_StopForGroup

```
void FS_Coaching_StopForGroup( MatchGroup group, entity winner, string reason )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_demo.nut`

<a id="FS_Coaching_StopRecording"></a>
### FS_Coaching_StopRecording

```
void FS_Coaching_StopRecording( int matchIdentifier, entity victim, entity attacker )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_demo.nut`

<a id="FS_Core_SharedInit"></a>
### FS_Core_SharedInit

```
void FS_Core_SharedInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_FFA_UpdateChatMute"></a>
### FS_FFA_UpdateChatMute

```
void FS_FFA_UpdateChatMute( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`
- FFA has no cross-realm slot batches. A connection can reuse a muted sender's index.

<a id="FS_GetCaps"></a>
### FS_GetCaps

```
int FS_GetCaps(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_GetEntityPrimaryRealm"></a>
### FS_GetEntityPrimaryRealm

```
int FS_GetEntityPrimaryRealm( entity ent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_GiveRandomMelee"></a>
### FS_GiveRandomMelee

```
void FS_GiveRandomMelee( entity player, bool is1v1 = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- The player's mod heirloom when they picked one, else fists.

<a id="FS_HasCap"></a>
### FS_HasCap

```
bool FS_HasCap( int cap )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_Hud_ApplyModeChrome"></a>
### FS_Hud_ApplyModeChrome

```
void FS_Hud_ApplyModeChrome( var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_BindScoreBarRules"></a>
### FS_Hud_BindScoreBarRules

```
void FS_Hud_BindScoreBarRules(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_BindScoreboardKeys"></a>
### FS_Hud_BindScoreboardKeys

```
void FS_Hud_BindScoreboardKeys(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_CloseRoundEndLeaderboard"></a>
### FS_Hud_CloseRoundEndLeaderboard

```
void FS_Hud_CloseRoundEndLeaderboard(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_CombatHudInit"></a>
### FS_Hud_CombatHudInit

```
void FS_Hud_CombatHudInit(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_EnsureSurvivalHudSignals"></a>
### FS_Hud_EnsureSurvivalHudSignals

```
void FS_Hud_EnsureSurvivalHudSignals(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`
- The pilot HUD's weapon/ammo trackers signal these, but they are registered in ClGamemodeSurvival_Init -- a function no custom mode runs.

<a id="FS_Hud_GetCharacterFlavor"></a>
### FS_Hud_GetCharacterFlavor

```
ItemFlavor FS_Hud_GetCharacterFlavor( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_IsLeaderboardOpen"></a>
### FS_Hud_IsLeaderboardOpen

```
bool FS_Hud_IsLeaderboardOpen(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_LeaderboardClosedFromUI"></a>
### FS_Hud_LeaderboardClosedFromUI

```
void FS_Hud_LeaderboardClosedFromUI(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`
- Every UI close path (X, back, CloseAllMenus) lands here. The duel modes route to their own handler instead; this must not reach into them.

<a id="FS_Hud_LeaderboardFromMenu"></a>
### FS_Hud_LeaderboardFromMenu

```
void FS_Hud_LeaderboardFromMenu(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_OpenRoundEndLeaderboard"></a>
### FS_Hud_OpenRoundEndLeaderboard

```
void FS_Hud_OpenRoundEndLeaderboard(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_RefreshPlayerInfo"></a>
### FS_Hud_RefreshPlayerInfo

```
void FS_Hud_RefreshPlayerInfo(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_RegisterFreeDMScorebar"></a>
### FS_Hud_RegisterFreeDMScorebar

```
void FS_Hud_RegisterFreeDMScorebar( string leaderboardMode = " " )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`
- Must run before ClGameState_Init creates the score RUI.

<a id="FS_Hud_SetModeChromeVisible"></a>
### FS_Hud_SetModeChromeVisible

```
void FS_Hud_SetModeChromeVisible( bool show )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_SetScorebarClock"></a>
### FS_Hud_SetScorebarClock

```
void FS_Hud_SetScorebarClock( float endTime, float startTime = 0.0 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_StartEnemyMinimap"></a>
### FS_Hud_StartEnemyMinimap

```
void FS_Hud_StartEnemyMinimap(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_ToggleLeaderboard"></a>
### FS_Hud_ToggleLeaderboard

```
void FS_Hud_ToggleLeaderboard( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`

<a id="FS_Hud_TryGetCharacterFlavor"></a>
### FS_Hud_TryGetCharacterFlavor

```
ItemFlavor ornull FS_Hud_TryGetCharacterFlavor( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/global/cl_flowstate_hud.gnut`
- HUD character: the live setfile is the body, and outranks the playlist force (1v1 challenges play picked legends). The slot does not round-trip here, so it goes last.

<a id="FS_Instagib_ApplyMovement"></a>
### FS_Instagib_ApplyMovement

```
void FS_Instagib_ApplyMovement( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/sh_gamemode_instagib.nut`

<a id="FS_Instagib_GetSpawnsForMap"></a>
### FS_Instagib_GetSpawnsForMap

```
array<LocPair> FS_Instagib_GetSpawnsForMap(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/sh_gamemode_instagib.nut`

<a id="FS_Instagib_HasSpawns"></a>
### FS_Instagib_HasSpawns

```
bool FS_Instagib_HasSpawns(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/sh_gamemode_instagib.nut`

<a id="FS_Instagib_RegisterMode"></a>
### FS_Instagib_RegisterMode

```
void FS_Instagib_RegisterMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/sh_fs_instagib_register.gnut`

<a id="FS_Instagib_RegisterNetwork"></a>
### FS_Instagib_RegisterNetwork

```
void FS_Instagib_RegisterNetwork(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/sh_fs_instagib_net.gnut`

<a id="FS_Instagib_SharedInit"></a>
### FS_Instagib_SharedInit

```
void FS_Instagib_SharedInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/sh_fs_instagib_net.gnut`

<a id="FS_Is1v1GameMode"></a>
### FS_Is1v1GameMode

```
bool FS_Is1v1GameMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_Is1v1Playlist"></a>
### FS_Is1v1Playlist

```
bool FS_Is1v1Playlist(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_IsActiveMode"></a>
### FS_IsActiveMode

```
bool FS_IsActiveMode( string modeName )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_IsInstagib"></a>
### FS_IsInstagib

```
bool FS_IsInstagib(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/sh_fs_instagib_net.gnut`

<a id="FS_IsScenarios"></a>
### FS_IsScenarios

```
bool FS_IsScenarios(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`
- Scenarios runs on the fs_1v1 shell (waiting room, queue, realms, rounds) with team fights instead of duels.

<a id="FS_NeverEliminate"></a>
### FS_NeverEliminate

```
bool FS_NeverEliminate( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="FS_PRESET_DUEL"></a>
### FS_PRESET_DUEL

```
const int FS_PRESET_DUEL = 
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`
- Duel family preset: 1v1 / lgduels / vamp / headshots / coaching

<a id="FS_PRESET_FREEDM_FFA"></a>
### FS_PRESET_FREEDM_FFA

```
const int FS_PRESET_FREEDM_FFA = 
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`
- FreeDM FFA: Flowstate leaderboard, no fullmap, persist-on-empty / mid-join.

<a id="FS_PRESET_INSTAGIB"></a>
### FS_PRESET_INSTAGIB

```
const int FS_PRESET_INSTAGIB = 
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`
- Instagib FFA. Keeps the stock BR death screen: players respawn, so the recap and spectate tabs are the right post-death UI.

<a id="FS_PRESET_TRAINER"></a>
### FS_PRESET_TRAINER

```
const int FS_PRESET_TRAINER = 
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`
- Aim trainer / freeroam-like

<a id="FS_ReturnLegendaryModelMapForWeaponFlavor"></a>
### FS_ReturnLegendaryModelMapForWeaponFlavor

```
array<int> FS_ReturnLegendaryModelMapForWeaponFlavor( ItemFlavor weaponFlavor )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Legendary skin GUID map not ported -- empty => no random legendary skin.

<a id="FS_Scenarios_AddScore"></a>
### FS_Scenarios_AddScore

```
void FS_Scenarios_AddScore( entity player, int scoreType, entity victim = null, float value = -1.0 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_score.nut`
- Survival time scores once per two seconds survived; every other event once.

<a id="FS_Scenarios_ApplyLegend"></a>
### FS_Scenarios_ApplyLegend

```
void FS_Scenarios_ApplyLegend( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_charselect.nut`
- Full legend: setfile, tactical, ultimate and passives.

<a id="FS_Scenarios_AssignTeamUniqueLegends"></a>
### FS_Scenarios_AssignTeamUniqueLegends

```
void FS_Scenarios_AssignTeamUniqueLegends( ScenariosGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_charselect.nut`

<a id="FS_Scenarios_CharSelect_Duration"></a>
### FS_Scenarios_CharSelect_Duration

```
float FS_Scenarios_CharSelect_Duration( int pickCount )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_charselect.nut`

<a id="FS_Scenarios_CharSelect_Init"></a>
### FS_Scenarios_CharSelect_Init

```
void FS_Scenarios_CharSelect_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_charselect.nut`

<a id="FS_Scenarios_ClearPickLock"></a>
### FS_Scenarios_ClearPickLock

```
void FS_Scenarios_ClearPickLock( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_charselect.nut`
- The lock flag outlives the fight; left set, the next squad's menu shows this player's old legend as taken.

<a id="FS_Scenarios_CustomTeamAllowsRandomFill"></a>
### FS_Scenarios_CustomTeamAllowsRandomFill

```
bool FS_Scenarios_CustomTeamAllowsRandomFill( int teamID )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_teams.nut`

<a id="FS_Scenarios_ForceAllGroupsToFinish"></a>
### FS_Scenarios_ForceAllGroupsToFinish

```
void FS_Scenarios_ForceAllGroupsToFinish(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_ForceRest"></a>
### FS_Scenarios_ForceRest

```
void FS_Scenarios_ForceRest( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_FormGroups"></a>
### FS_Scenarios_FormGroups

```
void FS_Scenarios_FormGroups(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_GetAlivePlayersOfTeam"></a>
### FS_Scenarios_GetAlivePlayersOfTeam

```
array<entity> FS_Scenarios_GetAlivePlayersOfTeam( ScenariosTeam team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_GetCustomTeamID"></a>
### FS_Scenarios_GetCustomTeamID

```
int FS_Scenarios_GetCustomTeamID( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_teams.nut`

<a id="FS_Scenarios_GetEventScoreValue"></a>
### FS_Scenarios_GetEventScoreValue

```
int FS_Scenarios_GetEventScoreValue( int scoreEvent )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

<a id="FS_Scenarios_GetGroupCount"></a>
### FS_Scenarios_GetGroupCount

```
int FS_Scenarios_GetGroupCount(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_GetGroupForPlayer"></a>
### FS_Scenarios_GetGroupForPlayer

```
ScenariosGroup ornull FS_Scenarios_GetGroupForPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_GetGroupHandleOfPlayer"></a>
### FS_Scenarios_GetGroupHandleOfPlayer

```
int FS_Scenarios_GetGroupHandleOfPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`
- Group handles are never reused, so they identify a fight across its lifetime.

<a id="FS_Scenarios_GetGroupMembers"></a>
### FS_Scenarios_GetGroupMembers

```
array<entity> FS_Scenarios_GetGroupMembers( ScenariosGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_GetPlayerScore"></a>
### FS_Scenarios_GetPlayerScore

```
int FS_Scenarios_GetPlayerScore( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_score.nut`

<a id="FS_Scenarios_GetPlayersPerTeam"></a>
### FS_Scenarios_GetPlayersPerTeam

```
int FS_Scenarios_GetPlayersPerTeam(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_GetScenariosTeamCount"></a>
### FS_Scenarios_GetScenariosTeamCount

```
int FS_Scenarios_GetScenariosTeamCount(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_SCENARIOS_HUD_FRIEND_SLOTS"></a>
### FS_SCENARIOS_HUD_FRIEND_SLOTS

```
const int FS_SCENARIOS_HUD_FRIEND_SLOTS = 5
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`
- Roster slots: 0-4 the viewer's squad (viewer first), 5-12 every other squad in fight order.

<a id="FS_Scenarios_Hud_SendPhase"></a>
### FS_Scenarios_Hud_SendPhase

```
void FS_Scenarios_Hud_SendPhase( ScenariosGroup group, int phase, float t0, float t1, float t2 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_SCENARIOS_HUD_SLOTS"></a>
### FS_SCENARIOS_HUD_SLOTS

```
const int FS_SCENARIOS_HUD_SLOTS = 13
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

<a id="FS_Scenarios_Init"></a>
### FS_Scenarios_Init

```
void FS_Scenarios_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_IsCarriedByPlayer"></a>
### FS_Scenarios_IsCarriedByPlayer

```
bool FS_Scenarios_IsCarriedByPlayer( entity ent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_IsPlayerInGroup"></a>
### FS_Scenarios_IsPlayerInGroup

```
bool FS_Scenarios_IsPlayerInGroup( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_IsWaitingForTeammates"></a>
### FS_Scenarios_IsWaitingForTeammates

```
bool FS_Scenarios_IsWaitingForTeammates( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_teams.nut`
- A premade enters a fight together: nobody is formed while a teammate is still fighting, resting or inside the team's cooldown.

<a id="FS_Scenarios_LastScoreType"></a>
### FS_Scenarios_LastScoreType

```
int FS_Scenarios_LastScoreType(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

<a id="FS_Scenarios_Loot_DestroyForGroup"></a>
### FS_Scenarios_Loot_DestroyForGroup

```
void FS_Scenarios_Loot_DestroyForGroup( ScenariosGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_loot.nut`

<a id="FS_Scenarios_Loot_GiveFightKit"></a>
### FS_Scenarios_Loot_GiveFightKit

```
void FS_Scenarios_Loot_GiveFightKit( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_loot.nut`

<a id="FS_Scenarios_Loot_Init"></a>
### FS_Scenarios_Loot_Init

```
void FS_Scenarios_Loot_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_loot.nut`

<a id="FS_Scenarios_Loot_OnEntitiesDidLoad"></a>
### FS_Scenarios_Loot_OnEntitiesDidLoad

```
void FS_Scenarios_Loot_OnEntitiesDidLoad(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_loot.nut`

<a id="FS_Scenarios_Loot_OwnsLootBin"></a>
### FS_Scenarios_Loot_OwnsLootBin

```
bool FS_Scenarios_Loot_OwnsLootBin( entity bin )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_loot.nut`

<a id="FS_Scenarios_Loot_SpawnForGroup"></a>
### FS_Scenarios_Loot_SpawnForGroup

```
void FS_Scenarios_Loot_SpawnForGroup( ScenariosGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_loot.nut`

<a id="FS_Scenarios_Loot_SweepLeftovers"></a>
### FS_Scenarios_Loot_SweepLeftovers

```
void FS_Scenarios_Loot_SweepLeftovers( int realm, string reason )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_loot.nut`
- Loot, boxes, thrown-item carriers and ground weapons in this realm that no player holds. Anything in every realm is a leak and goes too.

<a id="FS_Scenarios_NavPointIsSane"></a>
### FS_Scenarios_NavPointIsSane

```
bool FS_Scenarios_NavPointIsSane( vector point, vector center, float radius )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_spawns.nut`
- The navmesh query natives can hand back unfilled entries (coordinates in the hundreds of millions); SetOrigin on one is a script error.

<a id="FS_Scenarios_OnEntitiesDidLoad"></a>
### FS_Scenarios_OnEntitiesDidLoad

```
void FS_Scenarios_OnEntitiesDidLoad(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_OnPlayerKilled"></a>
### FS_Scenarios_OnPlayerKilled

```
void FS_Scenarios_OnPlayerKilled( entity victim, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

<a id="FS_Scenarios_PrepareForLobby"></a>
### FS_Scenarios_PrepareForLobby

```
void FS_Scenarios_PrepareForLobby( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`
- Shell hook: runs before every enqueue and rest so a player never carries a fight into the lobby.

<a id="FS_Scenarios_RegisterNetwork"></a>
### FS_Scenarios_RegisterNetwork

```
void FS_Scenarios_RegisterNetwork(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`
- Appended after the shell's own registrations, so it never shifts their wire order.

<a id="FS_Scenarios_ResetLastFight"></a>
### FS_Scenarios_ResetLastFight

```
void FS_Scenarios_ResetLastFight( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_score.nut`

<a id="FS_Scenarios_Ring_Clear"></a>
### FS_Scenarios_Ring_Clear

```
void FS_Scenarios_Ring_Clear( ScenariosGroup group, array<entity> members )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_ring.nut`

<a id="FS_Scenarios_Ring_ClearPlayer"></a>
### FS_Scenarios_Ring_ClearPlayer

```
void FS_Scenarios_Ring_ClearPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_ring.nut`

<a id="FS_Scenarios_Ring_Damage_THREAD"></a>
### FS_Scenarios_Ring_Damage_THREAD

```
void FS_Scenarios_Ring_Damage_THREAD( ScenariosGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_ring.nut`

<a id="FS_Scenarios_Ring_Init"></a>
### FS_Scenarios_Ring_Init

```
void FS_Scenarios_Ring_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_ring.nut`

<a id="FS_Scenarios_Ring_MaxCloseTime"></a>
### FS_Scenarios_Ring_MaxCloseTime

```
float FS_Scenarios_Ring_MaxCloseTime(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_ring.nut`

<a id="FS_Scenarios_Ring_Publish"></a>
### FS_Scenarios_Ring_Publish

```
void FS_Scenarios_Ring_Publish( ScenariosGroup group, float liveStart )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_ring.nut`

<a id="FS_Scenarios_Ring_RadiusForLocation"></a>
### FS_Scenarios_Ring_RadiusForLocation

```
float FS_Scenarios_Ring_RadiusForLocation( LocationsData loc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_ring.nut`

<a id="FS_Scenarios_RunCharacterSelect"></a>
### FS_Scenarios_RunCharacterSelect

```
void FS_Scenarios_RunCharacterSelect( ScenariosGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_charselect.nut`

<a id="FS_Scenarios_Score_Init"></a>
### FS_Scenarios_Score_Init

```
void FS_Scenarios_Score_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_score.nut`

<a id="FS_Scenarios_SendStandings"></a>
### FS_Scenarios_SendStandings

```
void FS_Scenarios_SendStandings( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_score.nut`

<a id="FS_Scenarios_SharedInit"></a>
### FS_Scenarios_SharedInit

```
void FS_Scenarios_SharedInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

<a id="FS_Scenarios_ShouldBlockDamage"></a>
### FS_Scenarios_ShouldBlockDamage

```
bool FS_Scenarios_ShouldBlockDamage( entity victim, entity attacker )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`
- Only members of the same fight hurt each other; waiting and resting players are protected by the shell's lobby-state gate.

<a id="FS_Scenarios_Spawns_Init"></a>
### FS_Scenarios_Spawns_Init

```
void FS_Scenarios_Spawns_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_spawns.nut`

<a id="FS_Scenarios_Spawns_Validate"></a>
### FS_Scenarios_Spawns_Validate

```
void FS_Scenarios_Spawns_Validate(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_spawns.nut`

<a id="FS_SCENARIOS_STANDINGS_ROUND"></a>
### FS_SCENARIOS_STANDINGS_ROUND

```
const int FS_SCENARIOS_STANDINGS_ROUND = 2
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

<a id="FS_SCENARIOS_STANDINGS_TOTAL"></a>
### FS_SCENARIOS_STANDINGS_TOTAL

```
const int FS_SCENARIOS_STANDINGS_TOTAL = 1
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

<a id="FS_SCENARIOS_STAT_LIMIT"></a>
### FS_SCENARIOS_STAT_LIMIT

```
const int FS_SCENARIOS_STAT_LIMIT = 100000
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

<a id="FS_Scenarios_SweepRealm"></a>
### FS_Scenarios_SweepRealm

```
void FS_Scenarios_SweepRealm( int realm, string reason )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`
- Destroys everything whose realms are exactly this fight realm: deployables, traps, effects, loot and boxes. Players, their weapons and what they carry stay.

<a id="FS_Scenarios_Teams_Init"></a>
### FS_Scenarios_Teams_Init

```
void FS_Scenarios_Teams_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_teams.nut`

<a id="FS_Scenarios_Teams_OnDisconnect"></a>
### FS_Scenarios_Teams_OnDisconnect

```
void FS_Scenarios_Teams_OnDisconnect( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_teams.nut`

<a id="FS_Scenarios_Teams_OnFightEnded"></a>
### FS_Scenarios_Teams_OnFightEnded

```
void FS_Scenarios_Teams_OnFightEnded( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios_teams.nut`

<a id="FS_Scenarios_ToggleMapKey"></a>
### FS_Scenarios_ToggleMapKey

```
void FS_Scenarios_ToggleMapKey(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`
- Map key: the leaderboard while waiting in the lobby, the fullmap during a fight.

<a id="FS_ScoreType"></a>
### FS_ScoreType

```
enum FS_ScoreType
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; enum; source `scripts/vscripts/gamemodes/fs_scenarios/sh_fs_scenarios.gnut`

```
PLAYERSCORE = -1
SURVIVAL_TIME
DOWNED
KILL
BONUS_DOUBLE_DOWNED
BONUS_TRIPLE_DOWNED
BONUS_TEAM_WIPE
TEAM_WIN
SOLO_WIN
PENALTY_DEATH
PENALTY_RING
PENALTY_DESERTER
BONUS_BECOMES_SOLO_PLAYER
BONUS_KILLED_SOLO_PLAYER
```

<a id="FS_SetRealmForPlayer"></a>
### FS_SetRealmForPlayer

```
void FS_SetRealmForPlayer( entity player, int realmIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="FS_Show1v1Banner"></a>
### FS_Show1v1Banner

```
void FS_Show1v1Banner( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="FSDM_CustomWinnerScreen_Start"></a>
### FSDM_CustomWinnerScreen_Start

```
void FSDM_CustomWinnerScreen_Start( int a, int b )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="g_bIs1v1GameType"></a>
### g_bIs1v1GameType

```
bool g_bIs1v1GameType(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="GADGET_SLOT"></a>
### GADGET_SLOT

```
const string GADGET_SLOT = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GADGETSLOT_BIND_COMMAND"></a>
### GADGETSLOT_BIND_COMMAND

```
const string GADGETSLOT_BIND_COMMAND = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Gamemode1v1_AddPlayerToQueue"></a>
### Gamemode1v1_AddPlayerToQueue

```
void Gamemode1v1_AddPlayerToQueue( entity player, bool isWinner = false, bool fromResting = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_AddPlayerToQueueAfterDeath"></a>
### Gamemode1v1_AddPlayerToQueueAfterDeath

```
void Gamemode1v1_AddPlayerToQueueAfterDeath( entity player, bool isWinner = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_AddPlayerToRest"></a>
### Gamemode1v1_AddPlayerToRest

```
void Gamemode1v1_AddPlayerToRest( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_AreCustomWeaponsAllowedForPlayer"></a>
### Gamemode1v1_AreCustomWeaponsAllowedForPlayer

```
bool Gamemode1v1_AreCustomWeaponsAllowedForPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="Gamemode1v1_BroadcastObituary"></a>
### Gamemode1v1_BroadcastObituary

```
void Gamemode1v1_BroadcastObituary( entity victim, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_CreatePanels"></a>
### Gamemode1v1_CreatePanels

```
void Gamemode1v1_CreatePanels( vector origin, vector angles, table<string, entity> panels )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="Gamemode1v1_FetchNotificationPanelAngles"></a>
### Gamemode1v1_FetchNotificationPanelAngles

```
vector Gamemode1v1_FetchNotificationPanelAngles(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="Gamemode1v1_FetchNotificationPanelCoordinates"></a>
### Gamemode1v1_FetchNotificationPanelCoordinates

```
vector Gamemode1v1_FetchNotificationPanelCoordinates(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="Gamemode1v1_ForceLegendSelector_Deprecated"></a>
### Gamemode1v1_ForceLegendSelector_Deprecated

```
void Gamemode1v1_ForceLegendSelector_Deprecated(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="Gamemode1v1_ForcePilotRespawn"></a>
### Gamemode1v1_ForcePilotRespawn

```
bool Gamemode1v1_ForcePilotRespawn( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- S21 death path marks eliminated (IsPilotEliminationBased always true) then PostDeathThread stamps SPECTATOR_SETTINGS + ObserverThread. 1v1 always wants a pilot respawn into waiting/rest/match -- never BR spectator.

<a id="Gamemode1v1_ForceRest"></a>
### Gamemode1v1_ForceRest

```
void Gamemode1v1_ForceRest( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_GetFreeRealmSlot"></a>
### Gamemode1v1_GetFreeRealmSlot

```
int Gamemode1v1_GetFreeRealmSlot(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_GetNextAvailableGroupID"></a>
### Gamemode1v1_GetNextAvailableGroupID

```
int Gamemode1v1_GetNextAvailableGroupID(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_GetNotificationPanel_Angles"></a>
### Gamemode1v1_GetNotificationPanel_Angles

```
vector Gamemode1v1_GetNotificationPanel_Angles(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="Gamemode1v1_GetNotificationPanel_Coordinates"></a>
### Gamemode1v1_GetNotificationPanel_Coordinates

```
vector Gamemode1v1_GetNotificationPanel_Coordinates(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="Gamemode1v1_GetNumberOfGroupsInProgress"></a>
### Gamemode1v1_GetNumberOfGroupsInProgress

```
int Gamemode1v1_GetNumberOfGroupsInProgress(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_GetNumberOfPlayersInGroupMap"></a>
### Gamemode1v1_GetNumberOfPlayersInGroupMap

```
int Gamemode1v1_GetNumberOfPlayersInGroupMap(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_GetPlayerGamestate"></a>
### Gamemode1v1_GetPlayerGamestate

```
int Gamemode1v1_GetPlayerGamestate( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_GetPlayerSoloGroup"></a>
### Gamemode1v1_GetPlayerSoloGroup

```
MatchGroup Gamemode1v1_GetPlayerSoloGroup( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- Returns the group struct that corresponds to the given player and their opponent.

<a id="Gamemode1v1_GetWaitingRoomLocation"></a>
### Gamemode1v1_GetWaitingRoomLocation

```
LocPair Gamemode1v1_GetWaitingRoomLocation(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_GiveWeapon"></a>
### Gamemode1v1_GiveWeapon

```
void Gamemode1v1_GiveWeapon( entity player, string weapon, int slot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="Gamemode1v1_Init"></a>
### Gamemode1v1_Init

```
void Gamemode1v1_Init( string mapName )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_IsMatchValid"></a>
### Gamemode1v1_IsMatchValid

```
bool Gamemode1v1_IsMatchValid( MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_IsPlayerInChallenge"></a>
### Gamemode1v1_IsPlayerInChallenge

```
bool Gamemode1v1_IsPlayerInChallenge( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_IsPlayerInState"></a>
### Gamemode1v1_IsPlayerInState

```
bool Gamemode1v1_IsPlayerInState( entity player, int state )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_IsPlayerResting"></a>
### Gamemode1v1_IsPlayerResting

```
bool Gamemode1v1_IsPlayerResting( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_IsPlayerWaiting"></a>
### Gamemode1v1_IsPlayerWaiting

```
bool Gamemode1v1_IsPlayerWaiting( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_IsRestEnabled"></a>
### Gamemode1v1_IsRestEnabled

```
bool Gamemode1v1_IsRestEnabled(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="Gamemode1v1_NotifyPlayer"></a>
### Gamemode1v1_NotifyPlayer

```
void Gamemode1v1_NotifyPlayer( entity player = null, int panelID = -1, string subToken = "", string text = "" )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`

<a id="Gamemode1v1_NotifyPlayerOnce"></a>
### Gamemode1v1_NotifyPlayerOnce

```
void Gamemode1v1_NotifyPlayerOnce( entity player = null, int panelID = -1, string subToken = "", string text = "" )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`

<a id="Gamemode1v1_OnChallengeMatchCreated"></a>
### Gamemode1v1_OnChallengeMatchCreated

```
void Gamemode1v1_OnChallengeMatchCreated( MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="Gamemode1v1_RecordMatchHeadshot"></a>
### Gamemode1v1_RecordMatchHeadshot

```
void Gamemode1v1_RecordMatchHeadshot( entity player, MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_RecordMatchStats"></a>
### Gamemode1v1_RecordMatchStats

```
void Gamemode1v1_RecordMatchStats( entity player, MatchGroup group, float damage, int hits, int shots, bool bIsKill )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_RemovePlayerFromRestingList"></a>
### Gamemode1v1_RemovePlayerFromRestingList

```
void Gamemode1v1_RemovePlayerFromRestingList( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_RemovePlayerFromWaitingList"></a>
### Gamemode1v1_RemovePlayerFromWaitingList

```
void Gamemode1v1_RemovePlayerFromWaitingList( int handle )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_RespawnForMatch"></a>
### Gamemode1v1_RespawnForMatch

```
void Gamemode1v1_RespawnForMatch( entity player, int respawnSlotIndex = -1 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_SetPlayerGamestate"></a>
### Gamemode1v1_SetPlayerGamestate

```
void Gamemode1v1_SetPlayerGamestate( entity player, int state = 0 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Gamemode1v1_SetRestEnabled"></a>
### Gamemode1v1_SetRestEnabled

```
void Gamemode1v1_SetRestEnabled( bool value = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="Gamemode1v1_SetWaitingRoomRadius"></a>
### Gamemode1v1_SetWaitingRoomRadius

```
void Gamemode1v1_SetWaitingRoomRadius( float radius )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="Gamemode1v1_SetWeaponAmmoStackAmount"></a>
### Gamemode1v1_SetWeaponAmmoStackAmount

```
void Gamemode1v1_SetWeaponAmmoStackAmount( int amount )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="Gamemode1v1_StartVsHudSync"></a>
### Gamemode1v1_StartVsHudSync

```
void Gamemode1v1_StartVsHudSync( MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="Gamemode1v1_TakeAll"></a>
### Gamemode1v1_TakeAll

```
void Gamemode1v1_TakeAll( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="Gamemode1v1_TeleportPlayer"></a>
### Gamemode1v1_TeleportPlayer

```
void Gamemode1v1_TeleportPlayer( entity player, LocPair data )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="GameMode_AddClientInitByName"></a>
### GameMode_AddClientInitByName

```
void GameMode_AddClientInitByName( string gamemodeName, void functionref() func )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_AddScoreboardColumnData"></a>
### GameMode_AddScoreboardColumnData

```
void GameMode_AddScoreboardColumnData( string gameModeName, string title, int scoreType, int numDigits )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_AddServerInitByName"></a>
### GameMode_AddServerInitByName

```
void GameMode_AddServerInitByName( string gamemodeName, void functionref() func )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_AddSharedInitByName"></a>
### GameMode_AddSharedInitByName

```
void GameMode_AddSharedInitByName( string gamemodeName, void functionref() func )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_AreRoundsEnabled"></a>
### GameMode_AreRoundsEnabled

```
bool GameMode_AreRoundsEnabled(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`
- TODO: move out of this file

<a id="GameMode_DoesModeDisplayIconsForAllFriendlyTeams"></a>
### GameMode_DoesModeDisplayIconsForAllFriendlyTeams

```
bool GameMode_DoesModeDisplayIconsForAllFriendlyTeams( string mode )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_DoesModeDisplayIconsForAllNPCs"></a>
### GameMode_DoesModeDisplayIconsForAllNPCs

```
bool GameMode_DoesModeDisplayIconsForAllNPCs( string mode )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_DoesModeDisplayIconsForAllTeams"></a>
### GameMode_DoesModeDisplayIconsForAllTeams

```
bool GameMode_DoesModeDisplayIconsForAllTeams( string mode )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_FindByDevName"></a>
### GameMode_FindByDevName

```
int GameMode_FindByDevName( string gamemodeDevName )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_GetWinBy2MaxTies"></a>
### GameMode_GetWinBy2MaxTies

```
int GameMode_GetWinBy2MaxTies( string gameModeName )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_GetWinBy2MinScore"></a>
### GameMode_GetWinBy2MinScore

```
int GameMode_GetWinBy2MinScore( string gameModeName )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_IsActive"></a>
### GameMode_IsActive

```
bool GameMode_IsActive( int modeId )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_IsActiveForPlaylist"></a>
### GameMode_IsActiveForPlaylist

```
bool GameMode_IsActiveForPlaylist( string playlist, int modeId )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_IsDefined"></a>
### GameMode_IsDefined

```
bool GameMode_IsDefined( string gameModeName )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_NotifyUIOfModeChange"></a>
### GameMode_NotifyUIOfModeChange

```
void GameMode_NotifyUIOfModeChange( string gametypeStr, int gametypeID )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_Rounds_IsWinBy2"></a>
### GameMode_Rounds_IsWinBy2

```
bool GameMode_Rounds_IsWinBy2( string gameModeName )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_RunClientInits"></a>
### GameMode_RunClientInits

```
void GameMode_RunClientInits(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_RunServerInits"></a>
### GameMode_RunServerInits

```
void GameMode_RunServerInits(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_RunSharedInits"></a>
### GameMode_RunSharedInits

```
void GameMode_RunSharedInits(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameMode_VerifyActiveMode"></a>
### GameMode_VerifyActiveMode

```
void GameMode_VerifyActiveMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GAMEMODE_WINNER_DETERMINED_SIGNAL_NAME"></a>
### GAMEMODE_WINNER_DETERMINED_SIGNAL_NAME

```
const string GAMEMODE_WINNER_DETERMINED_SIGNAL_NAME = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GameModes_Init"></a>
### GameModes_Init

```
void GameModes_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="Gamemodes_Map_Cleanup"></a>
### Gamemodes_Map_Cleanup

```
void Gamemodes_Map_Cleanup(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_map_cleanup.nut`

<a id="GamemodeSettings"></a>
### GamemodeSettings

```
struct GamemodeSettings
```
- kind script; VM CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`; differs between VMs

```
string devName = ""
array<void functionref()> serverInits
array<void functionref()> clientInits
array<void functionref()> sharedInits
array<string> scoreboardColumnTitles
array<int> scoreboardColumnScoreTypes
array<int> scoreboardColumnNumDigits
```

<a id="GamemodeSettings"></a>
### GamemodeSettings

```
struct GamemodeSettings
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`; differs between VMs

```
string devName = ""
array<void functionref()> serverInits
array<void functionref()> clientInits
array<void functionref()> sharedInits
IntFromEntityCompare scoreCompareFunc
array<string> scoreboardColumnTitles
array<int> scoreboardColumnScoreTypes
array<int> scoreboardColumnNumDigits
string gameModeEndingConversation = ""
void functionref(entity) customIntroAnnouncementFunc
```

<a id="GamemodeSurvival_Init"></a>
### GamemodeSurvival_Init

```
void GamemodeSurvival_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="GamemodeSurvivalShared_Init"></a>
### GamemodeSurvivalShared_Init

```
void GamemodeSurvivalShared_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="GamemodeSurvivalShared_UI_Init"></a>
### GamemodeSurvivalShared_UI_Init

```
void GamemodeSurvivalShared_UI_Init(  )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="GamemodeUtility_AddCallback_OnPlayerJoinedMatchInProgress"></a>
### GamemodeUtility_AddCallback_OnPlayerJoinedMatchInProgress

```
void GamemodeUtility_AddCallback_OnPlayerJoinedMatchInProgress( void functionref( entity ) func )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Store an array of callback functions that will trigger when a player joins a match that is already in progress for the first time

<a id="GamemodeUtility_AddCallback_SetGamemodeWinnerFunction"></a>
### GamemodeUtility_AddCallback_SetGamemodeWinnerFunction

```
void GamemodeUtility_AddCallback_SetGamemodeWinnerFunction( void functionref( int, int ) func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Store a callback function for the mode to use to Set the Winner in the Match Time Limit function ( or any other game ending future functions)

<a id="GamemodeUtility_AnnouncementMessageWarning"></a>
### GamemodeUtility_AnnouncementMessageWarning

```
void GamemodeUtility_AnnouncementMessageWarning( entity player, string messageText, vector titleColor, string soundAlias, float duration )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_AreMultipleTeamsPopulated"></a>
### GamemodeUtility_AreMultipleTeamsPopulated

```
bool GamemodeUtility_AreMultipleTeamsPopulated(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_AreRoundsEnabled"></a>
### GamemodeUtility_AreRoundsEnabled

```
bool GamemodeUtility_AreRoundsEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_AreRoundsEnabledInPlaylist"></a>
### GamemodeUtility_AreRoundsEnabledInPlaylist

```
bool GamemodeUtility_AreRoundsEnabledInPlaylist(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_CanSkipDeathCam"></a>
### GamemodeUtility_CanSkipDeathCam

```
bool GamemodeUtility_CanSkipDeathCam(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_CheckForMidMatchLegendChange"></a>
### GamemodeUtility_CheckForMidMatchLegendChange

```
void GamemodeUtility_CheckForMidMatchLegendChange( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Check if the player changed legends; if they did update PIN data

<a id="GamemodeUtility_DestroyDeathboxOnDelay"></a>
### GamemodeUtility_DestroyDeathboxOnDelay

```
void GamemodeUtility_DestroyDeathboxOnDelay( entity box, entity attacker, int damageSourceID )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_DropLoot"></a>
### GamemodeUtility_DropLoot

```
void GamemodeUtility_DropLoot( entity player, int defaultEquipmentTier = 2, bool dropMainHand = true, bool dropSecondary = false, bool dropOrdance = true, bool dropGadget = false, bool dropEquipment = false, bool shouldResetArmorEvoLevelOnDrop = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GamemodeSetWinnerCommon"></a>
### GamemodeUtility_GamemodeSetWinnerCommon

```
void GamemodeUtility_GamemodeSetWinnerCommon( int winningTeamOrAlliance, int victoryCondition, void functionref( int ) modeSpecificSetWinnerFunctionality )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Shared Set Winner function to be used by Gamemodes. It handles Alliance Team reassignment for modes using Alliances and allows the gamemode to define an additional function to call that will take care of the mode specific game end logic

<a id="GamemodeUtility_GetAbandonPenaltyLength"></a>
### GamemodeUtility_GetAbandonPenaltyLength

```
int GamemodeUtility_GetAbandonPenaltyLength( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetAllianceScoreFromTeam"></a>
### GamemodeUtility_GetAllianceScoreFromTeam

```
int GamemodeUtility_GetAllianceScoreFromTeam( int team )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return the alliance score for the passed in team ( used sometimes when playing in Alliance Games but setting team data )

<a id="GamemodeUtility_GetAlliancesOrTeamsSortedByEliminationAndScore"></a>
### GamemodeUtility_GetAlliancesOrTeamsSortedByEliminationAndScore

```
array < int > GamemodeUtility_GetAlliancesOrTeamsSortedByEliminationAndScore(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return an array of teams or alliances ( depending on what the mode is using ) sorted by score with eliminated teams at the bottom

<a id="GamemodeUtility_GetAlliancesOrTeamsSortedByScore"></a>
### GamemodeUtility_GetAlliancesOrTeamsSortedByScore

```
array < int > GamemodeUtility_GetAlliancesOrTeamsSortedByScore( bool shouldExcludeEliminated )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return an array of teams or alliances ( depending on what the mode is using ) sorted by score if shouldExcludeEliminated is set to true, the sorted list of teams or alliances will not exclude teams or alliances that have been eliminated

<a id="GamemodeUtility_GetAllPlayerTeamsOrAlliances"></a>
### GamemodeUtility_GetAllPlayerTeamsOrAlliances

```
array < int > GamemodeUtility_GetAllPlayerTeamsOrAlliances(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetAllTeamsOrAlliances"></a>
### GamemodeUtility_GetAllTeamsOrAlliances

```
array < int > GamemodeUtility_GetAllTeamsOrAlliances(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetColorVectorForCaptureObjectiveState"></a>
### GamemodeUtility_GetColorVectorForCaptureObjectiveState

```
vector GamemodeUtility_GetColorVectorForCaptureObjectiveState( int objectiveState, bool isRuiUIColor = false )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetIsAutomaticLegendUpgrades"></a>
### GamemodeUtility_GetIsAutomaticLegendUpgrades

```
bool GamemodeUtility_GetIsAutomaticLegendUpgrades(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetIsAutomaticLegendUpgradesSkipLevelCheck"></a>
### GamemodeUtility_GetIsAutomaticLegendUpgradesSkipLevelCheck

```
bool GamemodeUtility_GetIsAutomaticLegendUpgradesSkipLevelCheck(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetIsTeamIndexValidPlayerTeam"></a>
### GamemodeUtility_GetIsTeamIndexValidPlayerTeam

```
bool GamemodeUtility_GetIsTeamIndexValidPlayerTeam( int teamIndex )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return whether the passed in team index is within the valid player team range for the mode

<a id="GamemodeUtility_GetIsUsingInfiniteHealItems"></a>
### GamemodeUtility_GetIsUsingInfiniteHealItems

```
bool GamemodeUtility_GetIsUsingInfiniteHealItems(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetKillReplayActive"></a>
### GamemodeUtility_GetKillReplayActive

```
bool GamemodeUtility_GetKillReplayActive(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetLoadoutBonusOrdinanceCount"></a>
### GamemodeUtility_GetLoadoutBonusOrdinanceCount

```
int GamemodeUtility_GetLoadoutBonusOrdinanceCount(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetLocalTeamPlayers"></a>
### GamemodeUtility_GetLocalTeamPlayers

```
array<entity> GamemodeUtility_GetLocalTeamPlayers( bool friendly )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetMatchTimeLimit"></a>
### GamemodeUtility_GetMatchTimeLimit

```
float GamemodeUtility_GetMatchTimeLimit(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- This function allows us to get a custom maximum match length through playlist vars.

<a id="GamemodeUtility_GetMatchTimeLimitWarning"></a>
### GamemodeUtility_GetMatchTimeLimitWarning

```
float GamemodeUtility_GetMatchTimeLimitWarning(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- This function allows us to get a custom match time remaining warning through playlist vars

<a id="GamemodeUtility_GetMaxPlayersToShowOnPodium"></a>
### GamemodeUtility_GetMaxPlayersToShowOnPodium

```
int GamemodeUtility_GetMaxPlayersToShowOnPodium(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetMaxRoundsToPlay"></a>
### GamemodeUtility_GetMaxRoundsToPlay

```
int GamemodeUtility_GetMaxRoundsToPlay(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetMinScoreToWin"></a>
### GamemodeUtility_GetMinScoreToWin

```
int GamemodeUtility_GetMinScoreToWin(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetMixtapeAbandonPenaltyActive"></a>
### GamemodeUtility_GetMixtapeAbandonPenaltyActive

```
bool GamemodeUtility_GetMixtapeAbandonPenaltyActive(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetObjectiveProgressPercentIntFromFloat"></a>
### GamemodeUtility_GetObjectiveProgressPercentIntFromFloat

```
int GamemodeUtility_GetObjectiveProgressPercentIntFromFloat( float progressPercent )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GameModeUtility_GetOrdnanceDefaultIsFinite"></a>
### GameModeUtility_GetOrdnanceDefaultIsFinite

```
bool GameModeUtility_GetOrdnanceDefaultIsFinite(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetPercentToSetHealthToOnFinisher"></a>
### GamemodeUtility_GetPercentToSetHealthToOnFinisher

```
float GamemodeUtility_GetPercentToSetHealthToOnFinisher(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Note this value is only respected if GamemodeUtility_ShouldOverrideHealingOnFinisher is true

<a id="GamemodeUtility_GetPercentToSetHealthToOnRevived"></a>
### GamemodeUtility_GetPercentToSetHealthToOnRevived

```
float GamemodeUtility_GetPercentToSetHealthToOnRevived(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Note this value is only respected if GamemodeUtility_ShouldOverrideHealingOnRevived is true

<a id="GamemodeUtility_GetPercentToSetShieldToOnFinisher"></a>
### GamemodeUtility_GetPercentToSetShieldToOnFinisher

```
float GamemodeUtility_GetPercentToSetShieldToOnFinisher(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Note this value is only respected if GamemodeUtility_ShouldOverrideHealingOnFinisher is true

<a id="GamemodeUtility_GetPercentToSetShieldToOnRevived"></a>
### GamemodeUtility_GetPercentToSetShieldToOnRevived

```
float GamemodeUtility_GetPercentToSetShieldToOnRevived(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Note this value is only respected if GamemodeUtility_ShouldOverrideHealingOnRevived is true

<a id="GamemodeUtility_GetPlayerArmorData"></a>
### GamemodeUtility_GetPlayerArmorData

```
LootData GamemodeUtility_GetPlayerArmorData( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetPlayerArrayOfTeamOrAlliance"></a>
### GamemodeUtility_GetPlayerArrayOfTeamOrAlliance

```
array < entity > GamemodeUtility_GetPlayerArrayOfTeamOrAlliance( int teamOrAlliance, bool shouldReturnLivingPlayersOnly )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetPlaylist"></a>
### GamemodeUtility_GetPlaylist

```
string GamemodeUtility_GetPlaylist(  )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetRoundBasedNumTies"></a>
### GamemodeUtility_GetRoundBasedNumTies

```
int GamemodeUtility_GetRoundBasedNumTies(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetScoreDifference"></a>
### GamemodeUtility_GetScoreDifference

```
int GamemodeUtility_GetScoreDifference(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return the score difference between the highest scoring team or alliance and the lowest scoring team or alliance

<a id="GamemodeUtility_GetScoreDifferenceBetweenTeams"></a>
### GamemodeUtility_GetScoreDifferenceBetweenTeams

```
int GamemodeUtility_GetScoreDifferenceBetweenTeams(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Get the score difference between the highest scoring team and the lowest scoring team in a game

<a id="GamemodeUtility_GetTeamOrAllianceFromEntity"></a>
### GamemodeUtility_GetTeamOrAllianceFromEntity

```
int GamemodeUtility_GetTeamOrAllianceFromEntity( entity queryEntity )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetTeamOrAllianceScore"></a>
### GamemodeUtility_GetTeamOrAllianceScore

```
int GamemodeUtility_GetTeamOrAllianceScore( int teamOrAlliance )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Get the score of a specific Team or Alliance

<a id="GamemodeUtility_GetWinBy2MaxTies"></a>
### GamemodeUtility_GetWinBy2MaxTies

```
int GamemodeUtility_GetWinBy2MaxTies(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_GetWinningAlliance"></a>
### GamemodeUtility_GetWinningAlliance

```
int GamemodeUtility_GetWinningAlliance( bool shouldReturnInvalidInCaseOfTie )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return the highest scoring alliance

<a id="GamemodeUtility_GetWinningTeamOrAlliance"></a>
### GamemodeUtility_GetWinningTeamOrAlliance

```
int GamemodeUtility_GetWinningTeamOrAlliance( bool shouldReturnInvalidInCaseOfTie )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return the highest scoring team or alliance

<a id="GamemodeUtility_GetWinningTeamOrAllianceScore"></a>
### GamemodeUtility_GetWinningTeamOrAllianceScore

```
int GamemodeUtility_GetWinningTeamOrAllianceScore(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return the highest score for a team or Alliance in the game

<a id="GamemodeUtility_HealPlayerByAmount"></a>
### GamemodeUtility_HealPlayerByAmount

```
bool GamemodeUtility_HealPlayerByAmount( entity player, int healingAmount, bool shouldPlayEffectsOnHeal )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Heal health and if it is full go on to heal shields by the specified amount and then play healing VFX if desired Return whether health values were affected

<a id="GamemodeUtility_HealPlayerHealthAndShieldsByPercentage"></a>
### GamemodeUtility_HealPlayerHealthAndShieldsByPercentage

```
bool GamemodeUtility_HealPlayerHealthAndShieldsByPercentage( entity player, float percentToSetHealth, float percentToSetShield, bool shouldAllowHealthLoss, bool shouldPlayEffectsOnHeal )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Heal health and shields and then play healing VFX if desired, support function for OnExecute and OnFinisher healing callbacks If shouldAllowHealthLoss is true we don't care what the current health values are and we just set to the passed in values, otherwise we only increase health\shield Return whether health values were affected

<a id="GamemodeUtility_IncrementRoundScore"></a>
### GamemodeUtility_IncrementRoundScore

```
void GamemodeUtility_IncrementRoundScore( int teamToIncrement, int roundsToIncrement )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_Init"></a>
### GamemodeUtility_Init

```
void GamemodeUtility_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsFinalRound"></a>
### GamemodeUtility_IsFinalRound

```
bool GamemodeUtility_IsFinalRound(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsJIPEnabled"></a>
### GamemodeUtility_IsJIPEnabled

```
bool GamemodeUtility_IsJIPEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsJIPEnabledInPlaylist"></a>
### GamemodeUtility_IsJIPEnabledInPlaylist

```
bool GamemodeUtility_IsJIPEnabledInPlaylist(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Is Join In Progress Enabled through playlist vars

<a id="GamemodeUtility_IsJIPPlayerSpawnBonusPending"></a>
### GamemodeUtility_IsJIPPlayerSpawnBonusPending

```
bool GamemodeUtility_IsJIPPlayerSpawnBonusPending( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return whether this join in progress player has yet to receive their first spawn bonus ( up to the mode to give bonuses or not )

<a id="GamemodeUtility_IsMatchPoint"></a>
### GamemodeUtility_IsMatchPoint

```
bool GamemodeUtility_IsMatchPoint(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsPlacementPopupEnabled"></a>
### GamemodeUtility_IsPlacementPopupEnabled

```
bool GamemodeUtility_IsPlacementPopupEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsPlayerAbandoning"></a>
### GamemodeUtility_IsPlayerAbandoning

```
bool GamemodeUtility_IsPlayerAbandoning( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsPlayerJIP"></a>
### GamemodeUtility_IsPlayerJIP

```
bool GamemodeUtility_IsPlayerJIP( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Get an array of players that have joined the match in progress

<a id="GamemodeUtility_IsPlayerJoiningAsJIP"></a>
### GamemodeUtility_IsPlayerJoiningAsJIP

```
bool GamemodeUtility_IsPlayerJoiningAsJIP( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Get whether the connecting player will be treated as a first time join in progress player

<a id="GamemodeUtility_IsPlayerOnTeamObserver"></a>
### GamemodeUtility_IsPlayerOnTeamObserver

```
bool GamemodeUtility_IsPlayerOnTeamObserver( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsSpectatorEnabled"></a>
### GamemodeUtility_IsSpectatorEnabled

```
bool GamemodeUtility_IsSpectatorEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsTeamOrAllianceEliminated"></a>
### GamemodeUtility_IsTeamOrAllianceEliminated

```
bool GamemodeUtility_IsTeamOrAllianceEliminated( int teamOrAlliance )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Return whether a team or alliance is eliminated based on the "respawnStatus" netvar

<a id="GamemodeUtility_IsTieBreaker"></a>
### GamemodeUtility_IsTieBreaker

```
bool GamemodeUtility_IsTieBreaker(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_IsWinnerBeingDetermined"></a>
### GamemodeUtility_IsWinnerBeingDetermined

```
bool GamemodeUtility_IsWinnerBeingDetermined(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ManageDVSTweakOnPlayer_OnRedeploy_Thread"></a>
### GamemodeUtility_ManageDVSTweakOnPlayer_OnRedeploy_Thread

```
void GamemodeUtility_ManageDVSTweakOnPlayer_OnRedeploy_Thread(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GAMEMODEUTILITY_NETVAR_NUM_TIES"></a>
### GAMEMODEUTILITY_NETVAR_NUM_TIES

```
const string GAMEMODEUTILITY_NETVAR_NUM_TIES = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ParseCircleString"></a>
### GamemodeUtility_ParseCircleString

```
array< float > GamemodeUtility_ParseCircleString( string circleString )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Support function for getting a parsed array of floats from the playlist vars for the culling circle in the GamemodeUtility_DebugDrawCullingCircle_Dev function

<a id="GamemodeUtility_ParseStringOfVectors"></a>
### GamemodeUtility_ParseStringOfVectors

```
array< vector > GamemodeUtility_ParseStringOfVectors( string positionsRawString )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ParseVectorString"></a>
### GamemodeUtility_ParseVectorString

```
vector GamemodeUtility_ParseVectorString( string vectorString )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_RegisterNetworking"></a>
### GamemodeUtility_RegisterNetworking

```
void GamemodeUtility_RegisterNetworking(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_RemovePlayerFromRevengeKillList"></a>
### GamemodeUtility_RemovePlayerFromRevengeKillList

```
void GamemodeUtility_RemovePlayerFromRevengeKillList( entity victim, entity killer )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Remove a player from the revenge list for the killer player

<a id="GamemodeUtility_ResetPlayer_Thread"></a>
### GamemodeUtility_ResetPlayer_Thread

```
void GamemodeUtility_ResetPlayer_Thread( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Used to reset player states, destroy Ult and Tacticals etc to prepare players for a reset or redeploy

<a id="GamemodeUtility_Rounds_IsWinBy2"></a>
### GamemodeUtility_Rounds_IsWinBy2

```
bool GamemodeUtility_Rounds_IsWinBy2(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ServerCallback_DisplayMatchTimeLimitWarning"></a>
### GamemodeUtility_ServerCallback_DisplayMatchTimeLimitWarning

```
void GamemodeUtility_ServerCallback_DisplayMatchTimeLimitWarning( bool isFinalWarning )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ServerCallback_PlayerJoinedMatchInProgress"></a>
### GamemodeUtility_ServerCallback_PlayerJoinedMatchInProgress

```
void GamemodeUtility_ServerCallback_PlayerJoinedMatchInProgress( entity jipPlayer )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ServerCallback_PlayMatchEndingCountdownAudio"></a>
### GamemodeUtility_ServerCallback_PlayMatchEndingCountdownAudio

```
void GamemodeUtility_ServerCallback_PlayMatchEndingCountdownAudio(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ServerCallback_TriggerScanOfVictimTeam"></a>
### GamemodeUtility_ServerCallback_TriggerScanOfVictimTeam

```
void GamemodeUtility_ServerCallback_TriggerScanOfVictimTeam( int victimTeam )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_SetJIPEnabled"></a>
### GamemodeUtility_SetJIPEnabled

```
void GamemodeUtility_SetJIPEnabled( bool enabled )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_SetJIPPlayerIsWaitingForSpawnBonus"></a>
### GamemodeUtility_SetJIPPlayerIsWaitingForSpawnBonus

```
void GamemodeUtility_SetJIPPlayerIsWaitingForSpawnBonus( entity player, bool hasJIPPlayerReceivedBonus )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Should only be used to turn off GamemodeUtility_HasJIPPlayerReceivedSpawnBonus since the timing of that event will be very different for each mode For example, Control Mode only sets this to false after using the bool to determine what extras to give these players which happens several frames after a player spawned callback Allow for this function to set it to true, mostly for debugging purposes

<a id="GamemodeUtility_ShouldOverrideHealingOnFinisher"></a>
### GamemodeUtility_ShouldOverrideHealingOnFinisher

```
bool GamemodeUtility_ShouldOverrideHealingOnFinisher(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ShouldOverrideHealingOnRevived"></a>
### GamemodeUtility_ShouldOverrideHealingOnRevived

```
bool GamemodeUtility_ShouldOverrideHealingOnRevived(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_ShouldOverrideHealingOnRevivedAllowHealthLoss"></a>
### GamemodeUtility_ShouldOverrideHealingOnRevivedAllowHealthLoss

```
bool GamemodeUtility_ShouldOverrideHealingOnRevivedAllowHealthLoss(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- When we override healing on revive do we only top up the health that was set by the other systems ( if false ) or do we set the health to the defined values even if it is lower ( if true )

<a id="GamemodeUtility_SpawnArmor"></a>
### GamemodeUtility_SpawnArmor

```
entity GamemodeUtility_SpawnArmor( entity armorSource, LootData armorData, float throwStrength = THROW_STRENGTH, int spawnSource = eSpawnSource.PLAYER_DEATH, bool spawnInSafeLocation = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_SpawnBonusLoot"></a>
### GamemodeUtility_SpawnBonusLoot

```
void GamemodeUtility_SpawnBonusLoot( entity player, entity lootBin, array<entity> regularLootEnts, array<entity> secretLootEnts, void functionref( bool, bool ) preventLootRevealFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_SpawnBonusLootOnPlayer"></a>
### GamemodeUtility_SpawnBonusLootOnPlayer

```
void GamemodeUtility_SpawnBonusLootOnPlayer( entity player, float throwStrength = THROW_STRENGTH, int spawnSource = eSpawnSource.PLAYER_DEATH, bool spawnInSafeLocation = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Spawn a list of loot items when a player is killed

<a id="GamemodeUtility_SpawnDroppedAmmo"></a>
### GamemodeUtility_SpawnDroppedAmmo

```
array< entity > GamemodeUtility_SpawnDroppedAmmo( entity victim, entity attacker, var attackerDamageInfo, int ammoCount, float throwStrength = THROW_STRENGTH )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GamemodeUtility_WasRevengeKill"></a>
### GamemodeUtility_WasRevengeKill

```
bool GamemodeUtility_WasRevengeKill( entity victim, entity killer )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`
- Did the victim previously kill the killer player?

<a id="GameModeVariant_GetActiveMode"></a>
### GameModeVariant_GetActiveMode

```
int GameModeVariant_GetActiveMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameModeVariant_GetByDevName"></a>
### GameModeVariant_GetByDevName

```
int GameModeVariant_GetByDevName( string variantDevName )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameModeVariant_GetIcon"></a>
### GameModeVariant_GetIcon

```
asset GameModeVariant_GetIcon( int variantId )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameModeVariant_GetName"></a>
### GameModeVariant_GetName

```
string GameModeVariant_GetName( int variantId )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameModeVariant_GetPlaylistFlag"></a>
### GameModeVariant_GetPlaylistFlag

```
string GameModeVariant_GetPlaylistFlag( int variantId )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameModeVariant_IsActive"></a>
### GameModeVariant_IsActive

```
bool GameModeVariant_IsActive( int variantId )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameModeVariant_IsActiveForPlaylist"></a>
### GameModeVariant_IsActiveForPlaylist

```
bool GameModeVariant_IsActiveForPlaylist( string playlist, int variantId )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GameModeVariant_IsDefined"></a>
### GameModeVariant_IsDefined

```
bool GameModeVariant_IsDefined( int variantId )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="GamemodeVariant_UH_Beamstick_Init"></a>
### GamemodeVariant_UH_Beamstick_Init

```
void GamemodeVariant_UH_Beamstick_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_beamstick.gnut`

<a id="GamemodeVariant_UH_ClockUp_Init"></a>
### GamemodeVariant_UH_ClockUp_Init

```
void GamemodeVariant_UH_ClockUp_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_clockup.gnut`

<a id="GamemodeVariant_UH_ClockUp_IsClockUpEnabled"></a>
### GamemodeVariant_UH_ClockUp_IsClockUpEnabled

```
bool GamemodeVariant_UH_ClockUp_IsClockUpEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_clockup.gnut`

<a id="GamemodeVariant_UH_HalloweenS30_Init"></a>
### GamemodeVariant_UH_HalloweenS30_Init

```
void GamemodeVariant_UH_HalloweenS30_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="GamemodeVariant_UH_HalloweenS30_IsEnabled"></a>
### GamemodeVariant_UH_HalloweenS30_IsEnabled

```
bool GamemodeVariant_UH_HalloweenS30_IsEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="GamemodeVariant_UH_Holiday_Init"></a>
### GamemodeVariant_UH_Holiday_Init

```
void GamemodeVariant_UH_Holiday_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_holiday.gnut`

<a id="GamemodeVariant_UH_SnapBack_Init"></a>
### GamemodeVariant_UH_SnapBack_Init

```
void GamemodeVariant_UH_SnapBack_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_snapback.gnut`

<a id="GamemodeVariant_UH_SnapBack_IsSnapBackEnabled"></a>
### GamemodeVariant_UH_SnapBack_IsSnapBackEnabled

```
bool GamemodeVariant_UH_SnapBack_IsSnapBackEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_snapback.gnut`

<a id="GameModeVariantSettings"></a>
### GameModeVariantSettings

```
struct GameModeVariantSettings
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

```
string devName = ""
string name_localized = ""
asset icon = $""
int baseMode
string playlist_flag = ""
array<void functionref()> serverInits
array<void functionref()> clientInits
array<void functionref()> sharedInits
```

<a id="GameSummary_FinalizeData"></a>
### GameSummary_FinalizeData

```
void GameSummary_FinalizeData( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="GameSummary_GetHighestSurvivalTime"></a>
### GameSummary_GetHighestSurvivalTime

```
int GameSummary_GetHighestSurvivalTime( int team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="GameSummary_GetPlayerData"></a>
### GameSummary_GetPlayerData

```
GameSummarySquadData GameSummary_GetPlayerData( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="GameSummary_GetTeamDataOrNull"></a>
### GameSummary_GetTeamDataOrNull

```
table< int, GameSummarySquadData > ornull GameSummary_GetTeamDataOrNull( int team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="GameSummarySquadData"></a>
### GameSummarySquadData

```
struct GameSummarySquadData
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

```
string playerName
ItemFlavor& character
int eHandle
int survivalTime
int kills
int assists
int knockdowns
int knockdownAssists
table<EncodedEHandle, int > playerKills
int damageDealt
int shots
int hits
int headshots
int revivesGiven
int respawnsGiven
int deaths
string platformUid
string hardware
string pid
string nucleus
bool optOutOfSendingSquadInfo
bool dealtDamageLateInTheGame
bool lootedLateInTheGame
bool isUsingSteam
table< int, int > modeMetaData
array< int > displayData = SUMMARY_DISPLAY_EMPTY_SET
bool displayData3IsTime
```

<a id="GetAllSpawnedDestructibleVehicles_Gameplay"></a>
### GetAllSpawnedDestructibleVehicles_Gameplay

```
array<entity> GetAllSpawnedDestructibleVehicles_Gameplay(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_destructible_vehicle.gnut`

<a id="GetAnnouncementSubtextString"></a>
### GetAnnouncementSubtextString

```
string GetAnnouncementSubtextString( int roundNumber )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetArenasBackgroundSkinIndex"></a>
### GetArenasBackgroundSkinIndex

```
int GetArenasBackgroundSkinIndex(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="GetArenasSmokeSkinIndex"></a>
### GetArenasSmokeSkinIndex

```
int GetArenasSmokeSkinIndex(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="GetBanWeaponOnUse"></a>
### GetBanWeaponOnUse

```
bool GetBanWeaponOnUse(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="GetBestPlayer"></a>
### GetBestPlayer

```
entity GetBestPlayer(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="GetBlackListedWeapons"></a>
### GetBlackListedWeapons

```
array<string> GetBlackListedWeapons(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="GetChampionShowingState"></a>
### GetChampionShowingState

```
bool GetChampionShowingState(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="GetClosestStation"></a>
### GetClosestStation

```
vector GetClosestStation( vector origin )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="GetCompassRui"></a>
### GetCompassRui

```
var GetCompassRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetCurrentRound"></a>
### GetCurrentRound

```
int GetCurrentRound(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- FSDM-compat round counter (file.currentRound driven by _Run1v1).

<a id="GetCustomGadgetRui"></a>
### GetCustomGadgetRui

```
var GetCustomGadgetRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetDpadMenuRui"></a>
### GetDpadMenuRui

```
var GetDpadMenuRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetExpectedSquadSize"></a>
### GetExpectedSquadSize

```
int GetExpectedSquadSize( entity player = null )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="GetFrontline"></a>
### GetFrontline

```
Frontline GetFrontline( int team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_frontline.gnut`

<a id="GetHalloweenS30Colors"></a>
### GetHalloweenS30Colors

```
array < vector > GetHalloweenS30Colors( string alliance )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="getkd"></a>
### getkd

```
float getkd( int kills, int deaths )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="GetLastValidTeamToScore"></a>
### GetLastValidTeamToScore

```
int GetLastValidTeamToScore(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="GetLobbySpawnedProps"></a>
### GetLobbySpawnedProps

```
array<entity> GetLobbySpawnedProps(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_oitc_room.nut`

<a id="getLock1v1OpponentOfPlayer"></a>
### getLock1v1OpponentOfPlayer

```
entity getLock1v1OpponentOfPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="GetMatchHighTeamSkillPercentile"></a>
### GetMatchHighTeamSkillPercentile

```
float GetMatchHighTeamSkillPercentile(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetMatchLowTeamSkillPercentile"></a>
### GetMatchLowTeamSkillPercentile

```
float GetMatchLowTeamSkillPercentile(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetMusicForJump"></a>
### GetMusicForJump

```
string GetMusicForJump( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="GetPilotRui"></a>
### GetPilotRui

```
var GetPilotRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetPlayer"></a>
### GetPlayer

```
entity GetPlayer( string str )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="GetPlayerEntityByUID"></a>
### GetPlayerEntityByUID

```
entity GetPlayerEntityByUID( string str )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Challenge / admin name-or-UID lookup (Flowstate GetPlayer).

<a id="GetPlayerInfoColor"></a>
### GetPlayerInfoColor

```
vector GetPlayerInfoColor( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetPodiumScreenCharacterModelForEHI"></a>
### GetPodiumScreenCharacterModelForEHI

```
entity GetPodiumScreenCharacterModelForEHI( int playerEHI )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetPodiumSequenceRui"></a>
### GetPodiumSequenceRui

```
var GetPodiumSequenceRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetReportReasons"></a>
### GetReportReasons

```
array<string> GetReportReasons( string platform )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="getSbmmSetting"></a>
### getSbmmSetting

```
float getSbmmSetting( string setting )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- usage intended for display only queries from scripts, not game logic

<a id="GetScore"></a>
### GetScore

```
string GetScore( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`
- used for information display

<a id="GetScoreboardShowingState"></a>
### GetScoreboardShowingState

```
bool GetScoreboardShowingState(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="GetSnapbackVictoryCameraPackage"></a>
### GetSnapbackVictoryCameraPackage

```
VictoryCameraPackage GetSnapbackVictoryCameraPackage(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_snapback.gnut`

<a id="GetSpawnPointArrayForTeamAroundStation"></a>
### GetSpawnPointArrayForTeamAroundStation

```
array<Point> GetSpawnPointArrayForTeamAroundStation( int team, vector stationOrigin )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="GetSquadSummaryData"></a>
### GetSquadSummaryData

```
SquadSummaryData GetSquadSummaryData(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetStartNewGameBool"></a>
### GetStartNewGameBool

```
bool GetStartNewGameBool(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Coaching admin "start new" flag. Default true so wait loops do not hang.

<a id="GetSurvivalSquadPINData"></a>
### GetSurvivalSquadPINData

```
SurvivalSquadPINData GetSurvivalSquadPINData( int teamIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="GetTDMState"></a>
### GetTDMState

```
int GetTDMState(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="GetTeamSkillPercentileForPlayer"></a>
### GetTeamSkillPercentileForPlayer

```
float GetTeamSkillPercentileForPlayer( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="getTimeOutPlayer"></a>
### getTimeOutPlayer

```
entity getTimeOutPlayer(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="getTimeOutPlayerAmount"></a>
### getTimeOutPlayerAmount

```
int getTimeOutPlayerAmount(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="GetVictorySequenceAngles"></a>
### GetVictorySequenceAngles

```
vector GetVictorySequenceAngles(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="GetVictorySequencePlatformModel"></a>
### GetVictorySequencePlatformModel

```
VictoryPlatformModelData GetVictorySequencePlatformModel(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="GetVictorySequencePosition"></a>
### GetVictorySequencePosition

```
vector GetVictorySequencePosition(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="GetVictorySquadFormationActivity"></a>
### GetVictorySquadFormationActivity

```
string GetVictorySquadFormationActivity( entity characterModel, int eHandle )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GetWinnerSquadSummaryData"></a>
### GetWinnerSquadSummaryData

```
SquadSummaryData GetWinnerSquadSummaryData(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="GiveRandomStartingLoot"></a>
### GiveRandomStartingLoot

```
void GiveRandomStartingLoot( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="GiveWeaponsToGroup"></a>
### GiveWeaponsToGroup

```
void GiveWeaponsToGroup( array<entity> players, MatchGroup groupRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="GOLDEN_HORSE_LOOT_TICK_SCRIPT_NAME"></a>
### GOLDEN_HORSE_LOOT_TICK_SCRIPT_NAME

```
const string GOLDEN_HORSE_LOOT_TICK_SCRIPT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`
- NAMES

<a id="GOLDEN_HORSE_SPECIAL_EVENT_LOOT_TIER"></a>
### GOLDEN_HORSE_SPECIAL_EVENT_LOOT_TIER

```
const int GOLDEN_HORSE_SPECIAL_EVENT_LOOT_TIER = 107
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="GoldenHorse_Init"></a>
### GoldenHorse_Init

```
void GoldenHorse_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="GoldenHorse_ModifyCarePackageSpawnDistance"></a>
### GoldenHorse_ModifyCarePackageSpawnDistance

```
bool GoldenHorse_ModifyCarePackageSpawnDistance(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="GoldenHorse_OnPlayerReconnected"></a>
### GoldenHorse_OnPlayerReconnected

```
void GoldenHorse_OnPlayerReconnected( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="GoldenHorse_SwordCarePackageEnabled"></a>
### GoldenHorse_SwordCarePackageEnabled

```
bool GoldenHorse_SwordCarePackageEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="GoldenHorse_TicksEnabled"></a>
### GoldenHorse_TicksEnabled

```
bool GoldenHorse_TicksEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="GoldenHorse_UpdateLootHighlight"></a>
### GoldenHorse_UpdateLootHighlight

```
string GoldenHorse_UpdateLootHighlight( entity prop, string ref, int tier, string highlight )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="GroupIsLockable"></a>
### GroupIsLockable

```
bool GroupIsLockable( MatchGroup newGroup )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="groupRecapStats"></a>
### groupRecapStats

```
void groupRecapStats( entity player, float damage, int hits, int shots, int kills, int deaths, string opponent, float opponentdamage, int opponenthits, int opponentshots, int opponentkills, int opponentdeaths, float startTime )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="groupStats"></a>
### groupStats

```
struct groupStats
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

```
entity player
string displayname
float damage = 0
int hits = 0
int shots = 0
int kills = 0
int deaths = 0
int headshots = 0
```

<a id="GunGame_GetHUDRui"></a>
### GunGame_GetHUDRui

```
var GunGame_GetHUDRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="GunGame_GetPlayerScore"></a>
### GunGame_GetPlayerScore

```
int GunGame_GetPlayerScore( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="GunGame_Init"></a>
### GunGame_Init

```
void GunGame_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="GunGame_IsPlayerAhead"></a>
### GunGame_IsPlayerAhead

```
bool GunGame_IsPlayerAhead( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="GunGame_IsTeamWinning"></a>
### GunGame_IsTeamWinning

```
bool GunGame_IsTeamWinning( int teamToCheck )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="GunGame_PopulateSummaryDataStrings"></a>
### GunGame_PopulateSummaryDataStrings

```
void GunGame_PopulateSummaryDataStrings( SquadSummaryPlayerData data )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="GUNGAME_SQUAD_WEAPON_INDEX"></a>
### GUNGAME_SQUAD_WEAPON_INDEX

```
const string GUNGAME_SQUAD_WEAPON_INDEX = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="GUNGAME_THROWING_KNIFE_WEAPON_NAME"></a>
### GUNGAME_THROWING_KNIFE_WEAPON_NAME

```
const string GUNGAME_THROWING_KNIFE_WEAPON_NAME = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="HalloweenS30_FactionSelection_PopulateRUI"></a>
### HalloweenS30_FactionSelection_PopulateRUI

```
void HalloweenS30_FactionSelection_PopulateRUI( var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="HalloweenS30_GetAllAlliances"></a>
### HalloweenS30_GetAllAlliances

```
array < string > HalloweenS30_GetAllAlliances(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="HalloweenS30_GetAllObjectiveTypes"></a>
### HalloweenS30_GetAllObjectiveTypes

```
array< int > HalloweenS30_GetAllObjectiveTypes(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="HalloweenS30_GetChosenRewardDisplayName"></a>
### HalloweenS30_GetChosenRewardDisplayName

```
string HalloweenS30_GetChosenRewardDisplayName(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="HalloweenS30_GetCurrentObjectiveIcon"></a>
### HalloweenS30_GetCurrentObjectiveIcon

```
asset HalloweenS30_GetCurrentObjectiveIcon(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="HalloweenS30_GetOrderedRewardGroups"></a>
### HalloweenS30_GetOrderedRewardGroups

```
array< string > HalloweenS30_GetOrderedRewardGroups(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="HandleChallengeMatchRespawn"></a>
### HandleChallengeMatchRespawn

```
void HandleChallengeMatchRespawn( MatchGroup group, entity victimPlayer, entity attacker = null )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- Replaces frame-by-frame polling in main loop (lines 4275-4313)

<a id="HandleGroupIsFinished"></a>
### HandleGroupIsFinished

```
void HandleGroupIsFinished( entity player, entity winner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="HandleOpponentInfo"></a>
### HandleOpponentInfo

```
void HandleOpponentInfo( MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="HandlePlayerDisconnectedDuringMatch"></a>
### HandlePlayerDisconnectedDuringMatch

```
void HandlePlayerDisconnectedDuringMatch( MatchGroup group, entity disconnectedPlayer )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- New function to handle mid-match disconnections immediately

<a id="HandleSquadElimination"></a>
### HandleSquadElimination

```
void HandleSquadElimination( int team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="HasFastIntro"></a>
### HasFastIntro

```
bool HasFastIntro(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="HEALTHKIT_BIND_COMMAND"></a>
### HEALTHKIT_BIND_COMMAND

```
const string HEALTHKIT_BIND_COMMAND = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="HealthkitUseOnHold"></a>
### HealthkitUseOnHold

```
bool HealthkitUseOnHold(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="HealthkitWheelToggleEnabled"></a>
### HealthkitWheelToggleEnabled

```
bool HealthkitWheelToggleEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="HealthkitWheelUseOnRelease"></a>
### HealthkitWheelUseOnRelease

```
bool HealthkitWheelUseOnRelease(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Heatwave_CreateRui"></a>
### Heatwave_CreateRui

```
void Heatwave_CreateRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Heatwave_getHeatStatusColor"></a>
### Heatwave_getHeatStatusColor

```
vector Heatwave_getHeatStatusColor(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Heatwave_getHeatStatusIcon"></a>
### Heatwave_getHeatStatusIcon

```
asset Heatwave_getHeatStatusIcon(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Heatwave_getHeatStatusIconColor"></a>
### Heatwave_getHeatStatusIconColor

```
vector Heatwave_getHeatStatusIconColor(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Heatwave_IsHeatwaveActive"></a>
### Heatwave_IsHeatwaveActive

```
bool Heatwave_IsHeatwaveActive(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Heatwave_OnSunglassesPickup"></a>
### Heatwave_OnSunglassesPickup

```
void Heatwave_OnSunglassesPickup( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Heatwave_ServerToClient_UpdateProtected"></a>
### Heatwave_ServerToClient_UpdateProtected

```
void Heatwave_ServerToClient_UpdateProtected( bool value )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Heatwave_TriggerHeatwave"></a>
### Heatwave_TriggerHeatwave

```
void Heatwave_TriggerHeatwave(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Heatwave_UpdatePlayerHeatStatus"></a>
### Heatwave_UpdatePlayerHeatStatus

```
void Heatwave_UpdatePlayerHeatStatus( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="HELMET_SLOT"></a>
### HELMET_SLOT

```
const string HELMET_SLOT = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="ICON_SELECTION_COLOR_BEASTS"></a>
### ICON_SELECTION_COLOR_BEASTS

```
const vector ICON_SELECTION_COLOR_BEASTS = <0.760, 1.0, 0.905>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ICON_SELECTION_COLOR_DEMONS"></a>
### ICON_SELECTION_COLOR_DEMONS

```
const vector ICON_SELECTION_COLOR_DEMONS = <1.0, 0.737, 0.657>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="INCAPSHIELD_SLOT"></a>
### INCAPSHIELD_SLOT

```
const string INCAPSHIELD_SLOT = " "
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="InformPlayerSquadEliminated"></a>
### InformPlayerSquadEliminated

```
void InformPlayerSquadEliminated( entity victim )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Init_IBMM"></a>
### Init_IBMM

```
void Init_IBMM( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`

<a id="INIT_playerChallengesStruct"></a>
### INIT_playerChallengesStruct

```
void INIT_playerChallengesStruct( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="INITIAL_GROUP_ID"></a>
### INITIAL_GROUP_ID

```
const int INITIAL_GROUP_ID = 112250000
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="InitSurvivalHealthBar"></a>
### InitSurvivalHealthBar

```
void InitSurvivalHealthBar(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="InputDetector_Init"></a>
### InputDetector_Init

```
void InputDetector_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_input_detector.nut`

<a id="InputWatchdog"></a>
### InputWatchdog

```
void InputWatchdog( entity player, entity opponent, MatchGroup group )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="INSTAGIB_TAC_CLASS"></a>
### INSTAGIB_TAC_CLASS

```
const string INSTAGIB_TAC_CLASS = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_instagib/sh_fs_instagib_net.gnut`

<a id="INSTAGIB_WEAPON_CLASS"></a>
### INSTAGIB_WEAPON_CLASS

```
const string INSTAGIB_WEAPON_CLASS = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_instagib/sh_fs_instagib_net.gnut`

<a id="Is2TeamPvPGame"></a>
### Is2TeamPvPGame

```
bool Is2TeamPvPGame(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsAdmin"></a>
### IsAdmin

```
bool IsAdmin( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="isChalValid"></a>
### isChalValid

```
bool isChalValid( ChallengesStruct chalStruct )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="IsChampionScreenRuiAssetExtraFuncSet"></a>
### IsChampionScreenRuiAssetExtraFuncSet

```
bool IsChampionScreenRuiAssetExtraFuncSet(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="IsCurrentModeMixtape"></a>
### IsCurrentModeMixtape

```
bool IsCurrentModeMixtape(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsDuoMode"></a>
### IsDuoMode

```
bool IsDuoMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsFFAGame"></a>
### IsFFAGame

```
bool IsFFAGame(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsGoldenHorse_FR"></a>
### IsGoldenHorse_FR

```
bool IsGoldenHorse_FR(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="IsLastPlaylistArenasMode"></a>
### IsLastPlaylistArenasMode

```
bool IsLastPlaylistArenasMode(  )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_common.nut`

<a id="IsLastPlaylistSolo"></a>
### IsLastPlaylistSolo

```
bool IsLastPlaylistSolo( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsMultiTeamMission"></a>
### IsMultiTeamMission

```
bool IsMultiTeamMission(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsMultiTeamPvPGame"></a>
### IsMultiTeamPvPGame

```
bool IsMultiTeamPvPGame(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsPlayerInProgress"></a>
### IsPlayerInProgress

```
bool IsPlayerInProgress( int handle )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="IsPlayerInSoloMode"></a>
### IsPlayerInSoloMode

```
bool IsPlayerInSoloMode( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="IsPlayerPendingChallenge"></a>
### IsPlayerPendingChallenge

```
bool IsPlayerPendingChallenge( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="IsPlayerPendingLockOpponent"></a>
### IsPlayerPendingLockOpponent

```
bool IsPlayerPendingLockOpponent( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="IsPVEMode"></a>
### IsPVEMode

```
bool IsPVEMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsRecruitMode"></a>
### IsRecruitMode

```
bool IsRecruitMode(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_recruit.nut`

<a id="isScenariosMode"></a>
### isScenariosMode

```
bool isScenariosMode(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_ui.nut`

<a id="IsShadowArmyGamemodeCineVersion"></a>
### IsShadowArmyGamemodeCineVersion

```
bool IsShadowArmyGamemodeCineVersion(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="IsShowingIntroPodiumSequence"></a>
### IsShowingIntroPodiumSequence

```
bool IsShowingIntroPodiumSequence(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="IsShowingVictorySequence"></a>
### IsShowingVictorySequence

```
bool IsShowingVictorySequence(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="IsSingleTeamMode"></a>
### IsSingleTeamMode

```
bool IsSingleTeamMode(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="IsSquadDataPersistenceEmpty"></a>
### IsSquadDataPersistenceEmpty

```
bool IsSquadDataPersistenceEmpty( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="IsSquadMuted"></a>
### IsSquadMuted

```
bool IsSquadMuted(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="IsSquadReallyEliminated"></a>
### IsSquadReallyEliminated

```
bool IsSquadReallyEliminated( int team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="IsUsingLoadoutSelectionSystem"></a>
### IsUsingLoadoutSelectionSystem

```
bool IsUsingLoadoutSelectionSystem(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="IsUsingReducedArmorValues"></a>
### IsUsingReducedArmorValues

```
bool IsUsingReducedArmorValues(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="IsWeaponValid"></a>
### IsWeaponValid

```
bool IsWeaponValid( string weaponref )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Tracker used a weapon-id table; S21 validates via survival loot refs.

<a id="LEGEND_REALM"></a>
### LEGEND_REALM

```
const int LEGEND_REALM = 1
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="LegendBot_ApplyArmor"></a>
### LegendBot_ApplyArmor

```
void LegendBot_ApplyArmor( entity bot, int shieldLevel )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_ApplyHighlightAll"></a>
### LegendBot_ApplyHighlightAll

```
void LegendBot_ApplyHighlightAll( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_Count"></a>
### LegendBot_Count

```
int LegendBot_Count( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_CrosshairSpot"></a>
### LegendBot_CrosshairSpot

```
vector LegendBot_CrosshairSpot( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- Where the player is looking, no farther than LEGENDBOT_AUTOSPAWN_DIST, dropped to the floor. Spawns still validate the spot.

<a id="LegendBot_DespawnAllWithFX"></a>
### LegendBot_DespawnAllWithFX

```
void LegendBot_DespawnAllWithFX( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- Challenge-end despawn: the same conduit pulse the NPC dummies get, then the bot leaves. Players cannot dissolve, so the kick stands in for the destroy.

<a id="LegendBot_DespawnWithFX"></a>
### LegendBot_DespawnWithFX

```
void LegendBot_DespawnWithFX( entity owner, entity bot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_GetBodyIsLegend"></a>
### LegendBot_GetBodyIsLegend

```
bool LegendBot_GetBodyIsLegend( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_GetLegendIdx"></a>
### LegendBot_GetLegendIdx

```
int LegendBot_GetLegendIdx( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_GetStoredCharRef"></a>
### LegendBot_GetStoredCharRef

```
string LegendBot_GetStoredCharRef( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_IsBot"></a>
### LegendBot_IsBot

```
bool LegendBot_IsBot( entity ent )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_IsPlaced"></a>
### LegendBot_IsPlaced

```
bool LegendBot_IsPlaced( entity bot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_Kick"></a>
### LegendBot_Kick

```
void LegendBot_Kick( entity bot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_KickAll"></a>
### LegendBot_KickAll

```
void LegendBot_KickAll( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_OnOwnerDisconnected"></a>
### LegendBot_OnOwnerDisconnected

```
void LegendBot_OnOwnerDisconnected( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_Place"></a>
### LegendBot_Place

```
void LegendBot_Place( entity bot, vector origin, vector yawAngles )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- The engine finishes a fresh fake player's spawn placement a tick after script sees it alive, which lands on top of a same-frame SetOrigin. Place, then hold the spot for a few frames.

<a id="LegendBot_RestorePrefs"></a>
### LegendBot_RestorePrefs

```
void LegendBot_RestorePrefs( entity player, bool legend, string charRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- Saved prefs at connect: no bots exist yet, so nothing to redress or sync.

<a id="LegendBot_SetAimAll"></a>
### LegendBot_SetAimAll

```
void LegendBot_SetAimAll( entity owner, int aim )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetArmorAll"></a>
### LegendBot_SetArmorAll

```
void LegendBot_SetArmorAll( entity owner, int shieldLevel )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetBody"></a>
### LegendBot_SetBody

```
void LegendBot_SetBody( entity player, string v )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetCrouchAll"></a>
### LegendBot_SetCrouchAll

```
void LegendBot_SetCrouchAll( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetFireAll"></a>
### LegendBot_SetFireAll

```
void LegendBot_SetFireAll( entity owner, bool on )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetFireFor"></a>
### LegendBot_SetFireFor

```
void LegendBot_SetFireFor( entity bot, bool on )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- One bot's own shoot-back choice; it survives later movement restarts until an owner-wide toggle.

<a id="LegendBot_SetGodAll"></a>
### LegendBot_SetGodAll

```
void LegendBot_SetGodAll( entity owner, bool on )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetHardAll"></a>
### LegendBot_SetHardAll

```
void LegendBot_SetHardAll( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- Brain changes restart each live bot's movement program with the owner's pick.

<a id="LegendBot_SetHeld"></a>
### LegendBot_SetHeld

```
void LegendBot_SetHeld( entity bot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- A held bot is driven by its caller: spawn places it and never starts the strafe program.

<a id="LegendBot_SetLegend"></a>
### LegendBot_SetLegend

```
void LegendBot_SetLegend( entity player, string v )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetStrafeSpeedAll"></a>
### LegendBot_SetStrafeSpeedAll

```
void LegendBot_SetStrafeSpeedAll( entity owner, float mult )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetStrafeTimingAll"></a>
### LegendBot_SetStrafeTimingAll

```
void LegendBot_SetStrafeTimingAll( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_SetStrafingAll"></a>
### LegendBot_SetStrafingAll

```
void LegendBot_SetStrafingAll( entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- Re-runs each live bot's movement program so the Strafing switch lands at once.

<a id="LegendBot_SortedVisibleRefs"></a>
### LegendBot_SortedVisibleRefs

```
array<string> LegendBot_SortedVisibleRefs(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_Spawn"></a>
### LegendBot_Spawn

```
entity LegendBot_Spawn( entity owner, string charRef, vector origin, vector yawAngles, int shieldLevel, bool needSight = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`
- needSight=false only for a spot the owner already proved visible when saving it.

<a id="LegendBot_StartStrafe"></a>
### LegendBot_StartStrafe

```
void LegendBot_StartStrafe( entity owner, entity bot, bool hard )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="LegendBot_StrafeHalfWidth"></a>
### LegendBot_StrafeHalfWidth

```
float LegendBot_StrafeHalfWidth( entity bot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_aimtrainer/_aimtrainer_legend_bots.nut`

<a id="Leviathan_ConsiderLookAtEnt"></a>
### Leviathan_ConsiderLookAtEnt

```
void Leviathan_ConsiderLookAtEnt( entity ent, float duration, float careChance )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="LoadCustomWeapon_1v1"></a>
### LoadCustomWeapon_1v1

```
void LoadCustomWeapon_1v1( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`
- Load custom weapons for 1v1 mode - called on respawn

<a id="LoadoutSelection_EnsureReadyForMenu"></a>
### LoadoutSelection_EnsureReadyForMenu

```
void LoadoutSelection_EnsureReadyForMenu(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Force enable + full init + populate loadout rows (safe if already done).

<a id="LoadoutSelection_FullInit"></a>
### LoadoutSelection_FullInit

```
void LoadoutSelection_FullInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Idempotent full init for playlist enable OR freeroam force-enable.

<a id="LoadoutSelection_GetAvailableLoadoutCount"></a>
### LoadoutSelection_GetAvailableLoadoutCount

```
int LoadoutSelection_GetAvailableLoadoutCount(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_GetAvailableWeaponUpgradesForWeaponRef"></a>
### LoadoutSelection_GetAvailableWeaponUpgradesForWeaponRef

```
array<string> LoadoutSelection_GetAvailableWeaponUpgradesForWeaponRef( string weaponRef )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Get an array of attachment strings that are available for this weapon ref

<a id="LoadoutSelection_GetEquipmentLoadoutByLoadoutSlotIndex"></a>
### LoadoutSelection_GetEquipmentLoadoutByLoadoutSlotIndex

```
array< string > LoadoutSelection_GetEquipmentLoadoutByLoadoutSlotIndex( int loadoutIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Get the equipment loadout by the slot index of the loadout

<a id="LoadoutSelection_GetItemIcon"></a>
### LoadoutSelection_GetItemIcon

```
asset LoadoutSelection_GetItemIcon( int loadoutIndex, int weaponIndex, int consumableIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_GetLoadoutContentsByLoadoutSlotIndex"></a>
### LoadoutSelection_GetLoadoutContentsByLoadoutSlotIndex

```
LoadoutSelectionLoadoutContents LoadoutSelection_GetLoadoutContentsByLoadoutSlotIndex( int loadoutSlotIndex )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Get Loadout struct using the slot index

<a id="LoadoutSelection_GetLoadoutCounts_UI"></a>
### LoadoutSelection_GetLoadoutCounts_UI

```
int LoadoutSelection_GetLoadoutCounts_UI( int loadoutType )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_GetLoadoutSlotTypeForLoadoutIndex"></a>
### LoadoutSelection_GetLoadoutSlotTypeForLoadoutIndex

```
int LoadoutSelection_GetLoadoutSlotTypeForLoadoutIndex( int loadoutSlotIndex )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_GetLocalizedLoadoutHeader"></a>
### LoadoutSelection_GetLocalizedLoadoutHeader

```
string LoadoutSelection_GetLocalizedLoadoutHeader( int loadoutSlotIndex )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_GetSelectedLoadoutSlotIndex_CL_UI"></a>
### LoadoutSelection_GetSelectedLoadoutSlotIndex_CL_UI

```
int LoadoutSelection_GetSelectedLoadoutSlotIndex_CL_UI(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_GetSelectedLoadoutSlotIndex_Server"></a>
### LoadoutSelection_GetSelectedLoadoutSlotIndex_Server

```
int LoadoutSelection_GetSelectedLoadoutSlotIndex_Server( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Get which loadout is selected for this player on the Server

<a id="LoadoutSelection_GetSelectedLoadoutSlotIndex_UI"></a>
### LoadoutSelection_GetSelectedLoadoutSlotIndex_UI

```
int LoadoutSelection_GetSelectedLoadoutSlotIndex_UI(  )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_GetWeaponCountByLoadoutIndex"></a>
### LoadoutSelection_GetWeaponCountByLoadoutIndex

```
int LoadoutSelection_GetWeaponCountByLoadoutIndex( int loadoutIndex )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Get a count of weapons in the loadout by its index

<a id="LoadoutSelection_GetWeaponLootTeir"></a>
### LoadoutSelection_GetWeaponLootTeir

```
int LoadoutSelection_GetWeaponLootTeir( int loadoutIndex, int weaponIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_GetWeaponLootTierForMenu"></a>
### LoadoutSelection_GetWeaponLootTierForMenu

```
int LoadoutSelection_GetWeaponLootTierForMenu( LootData data )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Get the loot tier of the weapon. Should match locked set, crate, or 0 for non locked set weapons

<a id="LoadoutSelection_GetWeaponSetStringForTier"></a>
### LoadoutSelection_GetWeaponSetStringForTier

```
string LoadoutSelection_GetWeaponSetStringForTier( int tier )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Get the appropriate weapon set for the tier ( used to define what loot is spawned)

<a id="LoadoutSelection_GivePlayerInventoryAndLoadout"></a>
### LoadoutSelection_GivePlayerInventoryAndLoadout

```
void LoadoutSelection_GivePlayerInventoryAndLoadout( entity player, bool giveEquipmentOnly = false, bool giveWeaponsOnly = false, bool shouldReplaceOldWeaponsIfPresent = true, bool giveWeaponsInReverseOrder = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Use the stored player data to give players back their inventory on respawn

<a id="LoadoutSelection_HasPlayerSelectedLoadout"></a>
### LoadoutSelection_HasPlayerSelectedLoadout

```
bool LoadoutSelection_HasPlayerSelectedLoadout( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_Init"></a>
### LoadoutSelection_Init

```
void LoadoutSelection_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_IsFreeroamForceEnabled"></a>
### LoadoutSelection_IsFreeroamForceEnabled

```
bool LoadoutSelection_IsFreeroamForceEnabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_IsMenuEnabled"></a>
### LoadoutSelection_IsMenuEnabled

```
bool LoadoutSelection_IsMenuEnabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LOADOUTSELECTION_MAX_CONSUMABLES_PER_LOADOUT"></a>
### LOADOUTSELECTION_MAX_CONSUMABLES_PER_LOADOUT

```
const int LOADOUTSELECTION_MAX_CONSUMABLES_PER_LOADOUT = 5
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LOADOUTSELECTION_MAX_LOADOUT_COUNT_REGULAR"></a>
### LOADOUTSELECTION_MAX_LOADOUT_COUNT_REGULAR

```
const int LOADOUTSELECTION_MAX_LOADOUT_COUNT_REGULAR = 6
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LOADOUTSELECTION_MAX_SCOPE_INDEX"></a>
### LOADOUTSELECTION_MAX_SCOPE_INDEX

```
const int LOADOUTSELECTION_MAX_SCOPE_INDEX = 9
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LOADOUTSELECTION_MAX_TOTAL_LOADOUT_SLOTS"></a>
### LOADOUTSELECTION_MAX_TOTAL_LOADOUT_SLOTS

```
const int LOADOUTSELECTION_MAX_TOTAL_LOADOUT_SLOTS = LOADOUTSELECTION_MAX_LOADOUT_COUNT_REGULAR
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LOADOUTSELECTION_MAX_WEAPONS_PER_LOADOUT"></a>
### LOADOUTSELECTION_MAX_WEAPONS_PER_LOADOUT

```
const int LOADOUTSELECTION_MAX_WEAPONS_PER_LOADOUT = 2
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_RefreshAllUILoadoutInfo"></a>
### LoadoutSelection_RefreshAllUILoadoutInfo

```
void LoadoutSelection_RefreshAllUILoadoutInfo(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_RegisterNetworking"></a>
### LoadoutSelection_RegisterNetworking

```
void LoadoutSelection_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Registered during _remote_functions_mp for every mode: freeroam enables the system later, and remotes and netvars cannot be registered once that window closes.

<a id="LoadoutSelection_RepopulateLoadouts"></a>
### LoadoutSelection_RepopulateLoadouts

```
void LoadoutSelection_RepopulateLoadouts(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_SetFreeroamForceEnable"></a>
### LoadoutSelection_SetFreeroamForceEnable

```
void LoadoutSelection_SetFreeroamForceEnable( bool enable )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Cafe freeroam / aim-trainer: turn on stock loadout selection system + menu.

<a id="LoadoutSelection_SetLoadoutCounts_UI"></a>
### LoadoutSelection_SetLoadoutCounts_UI

```
void LoadoutSelection_SetLoadoutCounts_UI( int loadoutType, int loadoutCount )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_SetSelectedLoadoutSlotIndex_UI"></a>
### LoadoutSelection_SetSelectedLoadoutSlotIndex_UI

```
void LoadoutSelection_SetSelectedLoadoutSlotIndex_UI( int loadoutIndex )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_ShuffleLoadoutRotation"></a>
### LoadoutSelection_ShuffleLoadoutRotation

```
void LoadoutSelection_ShuffleLoadoutRotation(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_UpdateLoadoutInfo_UI"></a>
### LoadoutSelection_UpdateLoadoutInfo_UI

```
void LoadoutSelection_UpdateLoadoutInfo_UI( int loadoutIndex, string loadoutHeaderText, int weaponCount, int loadoutType )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="LoadoutSelection_UpdateLoadoutInfoForMenus"></a>
### LoadoutSelection_UpdateLoadoutInfoForMenus

```
void LoadoutSelection_UpdateLoadoutInfoForMenus( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`
- Update the loadout info stored on the player UI for all loadouts and then refresh it on the menu

<a id="LocationsData"></a>
### LocationsData

```
struct LocationsData
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

```
array<LocPair> respawnLocations
vector Center
entity Panel
string info
string ids
```

<a id="LocPairData"></a>
### LocPairData

```
struct LocPairData
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

```
array<LocPair> spawns
LocPair ornull waitingRoom = null
LocPair ornull panels = null
bool bOverrideSpawns = false
array<table> metaData
```

<a id="LONG_OR_FLAVORFUL_LINES"></a>
### LONG_OR_FLAVORFUL_LINES

```
const array<string> LONG_OR_FLAVORFUL_LINES = [ " ",
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ManageDeathboxHighlights"></a>
### ManageDeathboxHighlights

```
void ManageDeathboxHighlights( entity box )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="MapNode_GetAirdropLocations"></a>
### MapNode_GetAirdropLocations

```
array<entity> MapNode_GetAirdropLocations(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_mapnode.nut`

<a id="MapNode_GetAvailableAirdropLocations"></a>
### MapNode_GetAvailableAirdropLocations

```
array<entity> MapNode_GetAvailableAirdropLocations(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_mapnode.nut`

<a id="MapNode_GetIntroCameraPoints"></a>
### MapNode_GetIntroCameraPoints

```
array<Point> MapNode_GetIntroCameraPoints(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_mapnode.nut`

<a id="MapNode_Init"></a>
### MapNode_Init

```
void MapNode_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_mapnode.nut`

<a id="MapNode_IsMapDataValid"></a>
### MapNode_IsMapDataValid

```
bool MapNode_IsMapDataValid(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_mapnode.nut`

<a id="MapNode_ResetAvailableAirDropLocations"></a>
### MapNode_ResetAvailableAirDropLocations

```
void MapNode_ResetAvailableAirDropLocations(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_mapnode.nut`

<a id="MapNode_TakeAvailableAirdropLocation"></a>
### MapNode_TakeAvailableAirdropLocation

```
entity MapNode_TakeAvailableAirdropLocation(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_mapnode.nut`

<a id="MarkDpadAsBlocked"></a>
### MarkDpadAsBlocked

```
void MarkDpadAsBlocked( bool isBlocked )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="MatchGroup"></a>
### MatchGroup

```
struct MatchGroup
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

```
int groupHandle
entity player1
entity player2
int player1_handle
int player2_handle
int p1LegendIndex = -1
int p2LegendIndex = -1
int p1ChallengeLegend = 0
int p2ChallengeLegend = 0
bool p1PickPending = false
bool p2PickPending = false
bool challengeLegendsGranted = false
entity ring
LocationsData &groupLocStruct
int slotIndex
bool inputLocked = false
bool boundaryMonitorRunning = false
bool inputWatchdogRunning = false
bool IsFinished = false
bool IsKeep = false
bool cycle = true
bool swap = true
bool isValid = false
float startTime
table <entity,groupStats> statsRecap
entity winner
bool vsHudThread = false
```

<a id="MAX_AMMO_CAPACITY"></a>
### MAX_AMMO_CAPACITY

```
const int MAX_AMMO_CAPACITY = 65535
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="MAX_CHALLENGERS"></a>
### MAX_CHALLENGERS

```
const int MAX_CHALLENGERS = 3
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="MAX_MAP_BOUNDS"></a>
### MAX_MAP_BOUNDS

```
const float MAX_MAP_BOUNDS = 61000.0
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="MAX_REALM"></a>
### MAX_REALM

```
const int MAX_REALM = 63
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="Message"></a>
### Message

```
void Message( entity player, string text, string subText = "", float duration = 7.0, string sound = "" )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Flowstate Message(player, title, sub, duration, sound) -- freeform banner.

<a id="Message_New"></a>
### Message_New

```
void Message_New( entity player, string msg, float duration = 5.0 )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Flowstate freeform single-line banner.

<a id="MessagePlayer_Disabled"></a>
### MessagePlayer_Disabled

```
void MessagePlayer_Disabled( entity player, array<string> args )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_client_commands.nut`

<a id="MG_ButtonImgs"></a>
### MG_ButtonImgs

```
void MG_ButtonImgs(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Checkpoint_Msg"></a>
### MG_Checkpoint_Msg

```
void MG_Checkpoint_Msg(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- +-++-+++++-+ +-+- -+-++-+-+-+-++-+-++++-+ +-++-++-++-++-++-++-+ +-++? ??? ?? ? +-?+? ? +-++-+? ????? ? ???+? +-++-++-?? -+? +-++-++++--+ +-+- -+-++-+- -- +-+-+++ - - -+-++-++-+- -+-++-+

<a id="MG_Convert_Sec_to_Time"></a>
### MG_Convert_Sec_to_Time

```
string MG_Convert_Sec_to_Time( int totalSeconds, bool showH = false )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_CoolCamera"></a>
### MG_CoolCamera

```
void MG_CoolCamera(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- - -+-+--+- - +-++-++-+- -++++-+--++-+ +-++-++-++-+--++-+ +++++? +-++-+ ? ? ?? ?? ???? ? +-+? ? ? +-????+? +-++-? ++ +-+-+- - +-++-++-+--+ -+++ - -+-+-+ +-+- -- -+-+-+-- -

<a id="MG_CoolCamera_Change_Setting"></a>
### MG_CoolCamera_Change_Setting

```
void MG_CoolCamera_Change_Setting( bool onoff )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_CoolCamera_destroy"></a>
### MG_CoolCamera_destroy

```
void MG_CoolCamera_destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_CoolCamera_Seq1"></a>
### MG_CoolCamera_Seq1

```
void MG_CoolCamera_Seq1(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_CoolCamera_Seq2"></a>
### MG_CoolCamera_Seq2

```
void MG_CoolCamera_Seq2(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_CoolCamera_Seq3"></a>
### MG_CoolCamera_Seq3

```
void MG_CoolCamera_Seq3(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_CoolCamera_Seq4"></a>
### MG_CoolCamera_Seq4

```
void MG_CoolCamera_Seq4(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_CoolCamera_Skip_Pressed"></a>
### MG_CoolCamera_Skip_Pressed

```
void MG_CoolCamera_Skip_Pressed( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_CreateTextInfoPanel"></a>
### MG_CreateTextInfoPanel

```
void MG_CreateTextInfoPanel( string text, string subText, vector origin, vector angles, float textScale, int ID, int type = 0 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Distance3D"></a>
### MG_Distance3D

```
float MG_Distance3D( v1, v2 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_ForceLighting"></a>
### MG_ForceLighting

```
void MG_ForceLighting(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- force s4 lighting

<a id="MG_FreeCam"></a>
### MG_FreeCam

```
void MG_FreeCam(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_FreeCam_Destroy"></a>
### MG_FreeCam_Destroy

```
void MG_FreeCam_Destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_FreeCam_init"></a>
### MG_FreeCam_init

```
void MG_FreeCam_init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_GetDateString"></a>
### MG_GetDateString

```
string MG_GetDateString(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_A_Pressed"></a>
### MG_MovementOverlay_A_Pressed

```
void MG_MovementOverlay_A_Pressed( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_A_Released"></a>
### MG_MovementOverlay_A_Released

```
void MG_MovementOverlay_A_Released( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_CTRL_Pressed"></a>
### MG_MovementOverlay_CTRL_Pressed

```
void MG_MovementOverlay_CTRL_Pressed( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_CTRL_Released"></a>
### MG_MovementOverlay_CTRL_Released

```
void MG_MovementOverlay_CTRL_Released( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_D_Pressed"></a>
### MG_MovementOverlay_D_Pressed

```
void MG_MovementOverlay_D_Pressed( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_D_Released"></a>
### MG_MovementOverlay_D_Released

```
void MG_MovementOverlay_D_Released( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_S_Pressed"></a>
### MG_MovementOverlay_S_Pressed

```
void MG_MovementOverlay_S_Pressed( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_S_Released"></a>
### MG_MovementOverlay_S_Released

```
void MG_MovementOverlay_S_Released( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_SPACE_Pressed"></a>
### MG_MovementOverlay_SPACE_Pressed

```
void MG_MovementOverlay_SPACE_Pressed( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_SPACE_Released"></a>
### MG_MovementOverlay_SPACE_Released

```
void MG_MovementOverlay_SPACE_Released( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_toggle"></a>
### MG_MovementOverlay_toggle

```
void MG_MovementOverlay_toggle( bool visible )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- +-++-+- -+-++-++-+++++-+ - -+-++-++-+ +-+- -+-+--+- +-+- - ???? ?+++++? ???+? ??? ? ????-?+-+ ?? ? ?+++++? +-+? +-?+-+ - -+-+ ++ +-+- -+-++++ - +-+- -+-+--+ +-+ ++ +-+-+---+- - -

<a id="MG_MovementOverlay_W_Pressed"></a>
### MG_MovementOverlay_W_Pressed

```
void MG_MovementOverlay_W_Pressed( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_MovementOverlay_W_Released"></a>
### MG_MovementOverlay_W_Released

```
void MG_MovementOverlay_W_Released( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Pet_Destroy"></a>
### MG_Pet_Destroy

```
void MG_Pet_Destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Pet_Follower"></a>
### MG_Pet_Follower

```
void MG_Pet_Follower(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Pet_setActive"></a>
### MG_Pet_setActive

```
void MG_Pet_setActive( string petname )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Pet_Summoner"></a>
### MG_Pet_Summoner

```
void MG_Pet_Summoner(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- pets

<a id="MG_SAVED_ISINTROON"></a>
### MG_SAVED_ISINTROON

```
const bool MG_SAVED_ISINTROON = true
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_ISKEYSON"></a>
### MG_SAVED_ISKEYSON

```
const bool MG_SAVED_ISKEYSON = true
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_ISSPEEDOON"></a>
### MG_SAVED_ISSPEEDOON

```
const bool MG_SAVED_ISSPEEDOON = true
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_ISSTYLEON"></a>
### MG_SAVED_ISSTYLEON

```
const bool MG_SAVED_ISSTYLEON = true
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_LT_M1"></a>
### MG_SAVED_LT_M1

```
const int MG_SAVED_LT_M1 = 0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_LT_M2"></a>
### MG_SAVED_LT_M2

```
const int MG_SAVED_LT_M2 = 0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_LT_M3"></a>
### MG_SAVED_LT_M3

```
const int MG_SAVED_LT_M3 = 0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_LT_M4"></a>
### MG_SAVED_LT_M4

```
const int MG_SAVED_LT_M4 = 0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_PB_M1"></a>
### MG_SAVED_PB_M1

```
const int MG_SAVED_PB_M1 = 0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_PB_M2"></a>
### MG_SAVED_PB_M2

```
const int MG_SAVED_PB_M2 = 0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_PB_M3"></a>
### MG_SAVED_PB_M3

```
const int MG_SAVED_PB_M3 = 0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_SAVED_PB_M4"></a>
### MG_SAVED_PB_M4

```
const int MG_SAVED_PB_M4 = 0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym_personalbest.nut`

<a id="MG_ServerCallback_Invis"></a>
### MG_ServerCallback_Invis

```
void MG_ServerCallback_Invis(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Settings_UI"></a>
### MG_Settings_UI

```
void MG_Settings_UI(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- server/ui callbacks

<a id="MG_Spawn_PB_Timers"></a>
### MG_Spawn_PB_Timers

```
void MG_Spawn_PB_Timers(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- +-++-++-+- -+++ +-+++ +-+-+-++-+--++-+ +-++-++-??????? ?-+?-+ ? ????+? +-++-+ +-+- - -+-++++ - +-+ - -- -+-+-+-+-+

<a id="MG_Spawn_World_Image"></a>
### MG_Spawn_World_Image

```
void MG_Spawn_World_Image( vector origin, vector angles, string imgpath, bool useImgpath, float width, float height, float opacity, vector rgb = < 0, 0, 0 > )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- util

<a id="MG_SpecCam"></a>
### MG_SpecCam

```
void MG_SpecCam( entity target )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_SpecCam_Destroy"></a>
### MG_SpecCam_Destroy

```
void MG_SpecCam_Destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_SpecCam_getTarget"></a>
### MG_SpecCam_getTarget

```
void MG_SpecCam_getTarget( string targetName )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Speedometer"></a>
### MG_Speedometer

```
void MG_Speedometer(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Speedometer_destroy"></a>
### MG_Speedometer_destroy

```
void MG_Speedometer_destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Speedometer_toggle"></a>
### MG_Speedometer_toggle

```
void MG_Speedometer_toggle( bool visible )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- +-++-++-++-++-++-++-++-++-++-+--+ +-++-++? +? ??? ????+? ? +? +-+ +-+- +-++-+--++-+- -+-+ - +-+-+-

<a id="MG_StopWatch"></a>
### MG_StopWatch

```
void MG_StopWatch(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_StopWatch_destroy"></a>
### MG_StopWatch_destroy

```
void MG_StopWatch_destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_StopWatch_Obituary"></a>
### MG_StopWatch_Obituary

```
void MG_StopWatch_Obituary( int seconds, entity name, int map )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_StopWatch_PersonalBest"></a>
### MG_StopWatch_PersonalBest

```
void MG_StopWatch_PersonalBest( int seconds, int map )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_StopWatch_toggle"></a>
### MG_StopWatch_toggle

```
void MG_StopWatch_toggle( bool visible )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- +-++-++-++-+- -+-++-++-+- - +-+ ? ? ?+-+???+-? ? ? +-? +-+ - +-+- +-+- - - +-+- -

<a id="MG_Ultrakill_styleemeter"></a>
### MG_Ultrakill_styleemeter

```
void MG_Ultrakill_styleemeter(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Ultrakill_styleemeter_destroy"></a>
### MG_Ultrakill_styleemeter_destroy

```
void MG_Ultrakill_styleemeter_destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`

<a id="MG_Ultrakill_styleemeter_toggle"></a>
### MG_Ultrakill_styleemeter_toggle

```
void MG_Ultrakill_styleemeter_toggle( bool visible )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/cl_movement_gym.nut`
- - -- +-+--++-+-+--- - +-++-+- -- +-++-++-++-++-+--+ ? ?? ? +-++-?+-+?? ? +-+ ? +-+? +? ???+? ? +? +-+ +-+--+- -+-- -- ----+--+ +-+ - - --++-+- -+-+ - +-+-+-

<a id="ModeUsesLoadoutWeapons"></a>
### ModeUsesLoadoutWeapons

```
bool ModeUsesLoadoutWeapons(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="MovementGym"></a>
### MovementGym

```
void MovementGym(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`
- Init Movement Gym

<a id="MOVEMENTGYM_HUB_ANGLES"></a>
### MOVEMENTGYM_HUB_ANGLES

```
const vector MOVEMENTGYM_HUB_ANGLES = < 0, -89.9998, 0 >
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

<a id="MOVEMENTGYM_HUB_ORIGIN"></a>
### MOVEMENTGYM_HUB_ORIGIN

```
const vector MOVEMENTGYM_HUB_ORIGIN = < 10726.9, 10287, -4283 >
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

<a id="MovementGym_ServerInit"></a>
### MovementGym_ServerInit

```
void MovementGym_ServerInit(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

<a id="MovementGymSaveTimesToFile"></a>
### MovementGymSaveTimesToFile

```
void MovementGymSaveTimesToFile(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`
- Save times to file

<a id="MovementGymSaveTimesToFile_thread"></a>
### MovementGymSaveTimesToFile_thread

```
void MovementGymSaveTimesToFile_thread(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`

<a id="MovementRecorder_CL_Init"></a>
### MovementRecorder_CL_Init

```
void MovementRecorder_CL_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MovementRecorder_HUD_Init"></a>
### MovementRecorder_HUD_Init

```
void MovementRecorder_HUD_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MovementRecorder_IsEnabled"></a>
### MovementRecorder_IsEnabled

```
bool MovementRecorder_IsEnabled(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MovementRecorder_OnPlayerDisconnected"></a>
### MovementRecorder_OnPlayerDisconnected

```
void MovementRecorder_OnPlayerDisconnected( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MovementRecorder_PlaylistAllows"></a>
### MovementRecorder_PlaylistAllows

```
bool MovementRecorder_PlaylistAllows(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MovementRecorder_ServerInit"></a>
### MovementRecorder_ServerInit

```
void MovementRecorder_ServerInit(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MovementRecorder_StopAllForPlayer"></a>
### MovementRecorder_StopAllForPlayer

```
void MovementRecorder_StopAllForPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MRB_SUPPLY_DROP_NAME"></a>
### MRB_SUPPLY_DROP_NAME

```
const string MRB_SUPPLY_DROP_NAME = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="MRB_WEAPON_REF_NAME"></a>
### MRB_WEAPON_REF_NAME

```
const string MRB_WEAPON_REF_NAME = " "
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="MRec_ApplyLegend"></a>
### MRec_ApplyLegend

```
void MRec_ApplyLegend( entity bot, string charRef, asset model, bool applyModel )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MRec_ApplySnapshot"></a>
### MRec_ApplySnapshot

```
void MRec_ApplySnapshot( entity bot, MRecSnapshot snap, bool fresh = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`
- fresh = a just-spawned bot: wipe and rebuild. A loop restart keeps the weapons it already holds (TakeWeaponNow + GiveWeapon in one frame leaves the slot empty) and only refills clips and adds what is missing.

<a id="MRec_BindBotRealms"></a>
### MRec_BindBotRealms

```
void MRec_BindBotRealms( entity bot, entity owner )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`
- A bot is a fake player on another team, and the staging area (firing range) puts every player into its TEAM's realm. Keep the bot in its owner's realms instead, and re-apply whenever either side gets moved.

<a id="MRec_CL_Bot"></a>
### MRec_CL_Bot

```
void MRec_CL_Bot( entity bot, int recIdx, int state, int loopCur, int loopMode, int rateTenth, int durTenth, float t )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRec_CL_BotTitles"></a>
### MRec_CL_BotTitles

```
bool MRec_CL_BotTitles(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_Enabled"></a>
### MRec_CL_Enabled

```
bool MRec_CL_Enabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_HintsShown"></a>
### MRec_CL_HintsShown

```
bool MRec_CL_HintsShown(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_KeyPlay"></a>
### MRec_CL_KeyPlay

```
string MRec_CL_KeyPlay(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_KeyPlayAll"></a>
### MRec_CL_KeyPlayAll

```
string MRec_CL_KeyPlayAll(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_KeyRecord"></a>
### MRec_CL_KeyRecord

```
string MRec_CL_KeyRecord(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_KeySlot"></a>
### MRec_CL_KeySlot

```
string MRec_CL_KeySlot( int idx )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_LegacyBinds"></a>
### MRec_CL_LegacyBinds

```
bool MRec_CL_LegacyBinds(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_Legend"></a>
### MRec_CL_Legend

```
string MRec_CL_Legend(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_LoopOn"></a>
### MRec_CL_LoopOn

```
bool MRec_CL_LoopOn(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_OnRecStateChanged"></a>
### MRec_CL_OnRecStateChanged

```
void MRec_CL_OnRecStateChanged( bool recording )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_RecDiscarded"></a>
### MRec_CL_RecDiscarded

```
void MRec_CL_RecDiscarded( int reason )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRec_CL_RecSaved"></a>
### MRec_CL_RecSaved

```
void MRec_CL_RecSaved( int idx, int durTenth, int inputs )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRec_CL_RecState"></a>
### MRec_CL_RecState

```
void MRec_CL_RecState( int state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRec_CL_SetHints"></a>
### MRec_CL_SetHints

```
void MRec_CL_SetHints( bool show )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_SlotCount"></a>
### MRec_CL_SlotCount

```
int MRec_CL_SlotCount(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_SlotDurationTenth"></a>
### MRec_CL_SlotDurationTenth

```
int MRec_CL_SlotDurationTenth( int idx )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_SlotName"></a>
### MRec_CL_SlotName

```
string MRec_CL_SlotName( int idx )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_SyncClear"></a>
### MRec_CL_SyncClear

```
void MRec_CL_SyncClear(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_SyncDone"></a>
### MRec_CL_SyncDone

```
void MRec_CL_SyncDone(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`
- The slot list lands as one burst; the UI redraws once the last piece is in.

<a id="MRec_CL_SyncLegend"></a>
### MRec_CL_SyncLegend

```
void MRec_CL_SyncLegend( int idx, int chunk, int packed )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_SyncSlot"></a>
### MRec_CL_SyncSlot

```
void MRec_CL_SyncSlot( int idx, int durationTenth )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_SyncSlotLoad"></a>
### MRec_CL_SyncSlotLoad

```
void MRec_CL_SyncSlotLoad( int idx, int chunk, int packed )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRec_CL_SyncSlotName"></a>
### MRec_CL_SyncSlotName

```
void MRec_CL_SyncSlotName( int idx, int chunk, int packed )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_SyncState"></a>
### MRec_CL_SyncState

```
void MRec_CL_SyncState( int count, int loopFlag, int rateTenth )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MRec_CL_ToggleHints"></a>
### MRec_CL_ToggleHints

```
void MRec_CL_ToggleHints(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder.gnut`

<a id="MREC_CMD_RATE_LIMIT"></a>
### MREC_CMD_RATE_LIMIT

```
const float MREC_CMD_RATE_LIMIT = 0.25
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MREC_COUNTDOWN_SECONDS"></a>
### MREC_COUNTDOWN_SECONDS

```
const float MREC_COUNTDOWN_SECONDS = 3.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MREC_GLOBAL_RECORDING_CAP"></a>
### MREC_GLOBAL_RECORDING_CAP

```
const int MREC_GLOBAL_RECORDING_CAP = 96
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MRec_GroundPoint"></a>
### MRec_GroundPoint

```
vector MRec_GroundPoint( vector pt )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MREC_MAX_PLAYBACK_DUMMIES_PER_PLAYER"></a>
### MREC_MAX_PLAYBACK_DUMMIES_PER_PLAYER

```
const int MREC_MAX_PLAYBACK_DUMMIES_PER_PLAYER = 8
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MREC_MAX_RECORDINGS_PER_PLAYER"></a>
### MREC_MAX_RECORDINGS_PER_PLAYER

```
const int MREC_MAX_RECORDINGS_PER_PLAYER = 8
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MREC_MAX_SECONDS"></a>
### MREC_MAX_SECONDS

```
const float MREC_MAX_SECONDS = 60.0
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MRec_PlayerBotCount"></a>
### MRec_PlayerBotCount

```
int MRec_PlayerBotCount( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MREC_RESPAWN_DELAY"></a>
### MREC_RESPAWN_DELAY

```
const float MREC_RESPAWN_DELAY = 1.5
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MRec_RunProgram"></a>
### MRec_RunProgram

```
void MRec_RunProgram( entity player, entity bot, vector spawn, string name )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MREC_SIGNAL_STOP_PLAYBACK"></a>
### MREC_SIGNAL_STOP_PLAYBACK

```
const string MREC_SIGNAL_STOP_PLAYBACK = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MREC_SIGNAL_STOP_RECORD"></a>
### MREC_SIGNAL_STOP_RECORD

```
const string MREC_SIGNAL_STOP_RECORD = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

<a id="MRec_TakeSnapshot"></a>
### MRec_TakeSnapshot

```
void MRec_TakeSnapshot( entity player, MRecSnapshot snap )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MRec_UnfreezeBot"></a>
### MRec_UnfreezeBot

```
void MRec_UnfreezeBot( entity bot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`
- Spawn and respawn flows can leave a late-joining bot with frozen controls.

<a id="MRec_WaitForBotReady"></a>
### MRec_WaitForBotReady

```
bool MRec_WaitForBotReady( entity bot )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/_movement_recorder.nut`

<a id="MRecHud_EditorActive"></a>
### MRecHud_EditorActive

```
bool MRecHud_EditorActive(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRecHud_EditorExtraRow"></a>
### MRecHud_EditorExtraRow

```
void MRecHud_EditorExtraRow( string glyph, string verb, string detail = "", string state = "" )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`
- Extra editor keys use the playback-row slots below the key rows. detail sits mid-row, state on the right edge in the editor's accent colour.

<a id="MRecHud_EditorHeader"></a>
### MRecHud_EditorHeader

```
void MRecHud_EditorHeader( string exitGlyph, string status )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`
- Starts a fresh editor layout: rows and extra rows are re-added after this.

<a id="MRecHud_EditorRow"></a>
### MRecHud_EditorRow

```
void MRecHud_EditorRow( string row, string glyph, string verb, string val = "", vector verbColor = <0.949, 0.949, 0.949> )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`
- Rows are the panel's own: rec, s0-s4, all; val is the right-hand text. The glyph is keycap text: a %bind% / %[pad\|KEY]% token or a plain key label.

<a id="MRecHud_EditorSet"></a>
### MRecHud_EditorSet

```
void MRecHud_EditorSet( bool active )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRecHud_EditorState"></a>
### MRecHud_EditorState

```
void MRecHud_EditorState( string text, vector color )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`
- Replaces the header's state label and accent colour until the next header.

<a id="MRecHud_EditorToast"></a>
### MRecHud_EditorToast

```
void MRecHud_EditorToast( string text, vector color )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`
- A few seconds of news on the editor's status line.

<a id="MRecHud_OnSlotsSynced"></a>
### MRecHud_OnSlotsSynced

```
void MRecHud_OnSlotsSynced( int count )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRecHud_RefreshKeys"></a>
### MRecHud_RefreshKeys

```
void MRecHud_RefreshKeys(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`
- F1 / the Lab switch hides the whole recorder HUD: panel and overhead tags.

<a id="MRecHud_SetSuppressed"></a>
### MRecHud_SetSuppressed

```
void MRecHud_SetSuppressed( bool suppressed )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRecHud_SlotLoadout"></a>
### MRecHud_SlotLoadout

```
string MRecHud_SlotLoadout( int idx )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_movement_recorder/cl_movement_recorder_hud.gnut`

<a id="MRecSnapshot"></a>
### MRecSnapshot

```
struct MRecSnapshot
```
- kind script; VM SERVER, CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

```
array<MRecWeaponSnap> weapons
int activeSlot
string tactical
string ultimate
array<string> equipment
table<string, int> inventory
int health
int shield
```

<a id="MRecWeaponSnap"></a>
### MRecWeaponSnap

```
struct MRecWeaponSnap
```
- kind script; VM SERVER, CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_movement_recorder/sh_movement_recorder.gnut`

```
string className
array<string> mods
int clip
int skin
int slot
```

<a id="NETVAR_LOADOUT_CURRENT_MANUAL_ROTATION_INDEX_NAME"></a>
### NETVAR_LOADOUT_CURRENT_MANUAL_ROTATION_INDEX_NAME

```
const string NETVAR_LOADOUT_CURRENT_MANUAL_ROTATION_INDEX_NAME = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="NETVAR_TIME_SINCE_EVENT_STARTED_NAME"></a>
### NETVAR_TIME_SINCE_EVENT_STARTED_NAME

```
const string NETVAR_TIME_SINCE_EVENT_STARTED_NAME = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="NewLocPair"></a>
### NewLocPair

```
LocPair NewLocPair( vector origin, vector angles )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="NextCircleClosingStatusChanged"></a>
### NextCircleClosingStatusChanged

```
void NextCircleClosingStatusChanged( string status )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="NextCircleDisplayCustomData"></a>
### NextCircleDisplayCustomData

```
struct NextCircleDisplayCustomData
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

```
float circleStartTime
float circleCloseTime
float countdownGoalTime
int roundNumber
string roundString
vector deathFieldOrigin
vector safeZoneOrigin
float deathfieldDistance
float deathfieldStartRadius
float deathfieldEndRadius
asset altIcon = $""
string altIconText
vector altColor = <1, 1, 1>
```

<a id="NotificationSystem_Init"></a>
### NotificationSystem_Init

```
void NotificationSystem_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`

<a id="NotificationThread"></a>
### NotificationThread

```
void NotificationThread( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_notifications.nut`

<a id="NUMBER_OF_SUMMARY_DISPLAY_VALUES"></a>
### NUMBER_OF_SUMMARY_DISPLAY_VALUES

```
const int NUMBER_OF_SUMMARY_DISPLAY_VALUES = 7
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`
- each mode should have enums that are specific to the final display location - e.g., 4 displays in "slot 4" -> 1 / 1a / 1b \| 2 \| 3 \| 4 \| 5 -- maps to --> [ 0, ... , 0 ] so 4 would be index 4 - or the 5th slot - *in the array* or position 3 on the UI.

<a id="OBJECTIVE_RACE_FAIL_COLOR"></a>
### OBJECTIVE_RACE_FAIL_COLOR

```
const vector OBJECTIVE_RACE_FAIL_COLOR = <0.667, 0.667, 0.667>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="OBJECTIVE_RACE_FAIL_ICON_COLOR"></a>
### OBJECTIVE_RACE_FAIL_ICON_COLOR

```
const vector OBJECTIVE_RACE_FAIL_ICON_COLOR = <0.411, 0.411, 0.411>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ObjectiveRace_GetMatchModifierRef"></a>
### ObjectiveRace_GetMatchModifierRef

```
string ObjectiveRace_GetMatchModifierRef( int objectiveType )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_GetObjectiveData"></a>
### ObjectiveRace_GetObjectiveData

```
ObjectiveSystem_CommonData ornull ObjectiveRace_GetObjectiveData( int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_GetObjectiveDisplayName"></a>
### ObjectiveRace_GetObjectiveDisplayName

```
string ObjectiveRace_GetObjectiveDisplayName( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_GetObjectiveGoal"></a>
### ObjectiveRace_GetObjectiveGoal

```
int ObjectiveRace_GetObjectiveGoal( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_GetObjectiveScore"></a>
### ObjectiveRace_GetObjectiveScore

```
int ObjectiveRace_GetObjectiveScore( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_GetObjectiveSpawnDelayTime"></a>
### ObjectiveRace_GetObjectiveSpawnDelayTime

```
float ObjectiveRace_GetObjectiveSpawnDelayTime( int objectiveType )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_GetObjectiveType"></a>
### ObjectiveRace_GetObjectiveType

```
int ObjectiveRace_GetObjectiveType( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_GetOtherLiteScoringAlliance"></a>
### ObjectiveRace_GetOtherLiteScoringAlliance

```
string ObjectiveRace_GetOtherLiteScoringAlliance( string allianceRef )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_IsObjectiveEnabled"></a>
### ObjectiveRace_IsObjectiveEnabled

```
bool ObjectiveRace_IsObjectiveEnabled( int objectiveType )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_IsValidLiteScoringAlliance"></a>
### ObjectiveRace_IsValidLiteScoringAlliance

```
bool ObjectiveRace_IsValidLiteScoringAlliance( string allianceRef )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_RegisterVariant"></a>
### ObjectiveRace_RegisterVariant

```
void ObjectiveRace_RegisterVariant( int objectiveType, ObjectiveRace_VariantConfig config )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ObjectiveRace_VariantConfig"></a>
### ObjectiveRace_VariantConfig

```
struct ObjectiveRace_VariantConfig
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

```
bool functionref() isEnabled = null
float functionref() getTimeIncoming = null
float functionref() getObjectiveDuration = null
int functionref() getScoreGoal = null
string matchModifierRef = ""
string displayName = ""
```

<a id="ObjectiveRaceBins_Init"></a>
### ObjectiveRaceBins_Init

```
void ObjectiveRaceBins_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_bins.nut`

<a id="ObjectiveRaceBins_IsObjectiveEnabled"></a>
### ObjectiveRaceBins_IsObjectiveEnabled

```
bool ObjectiveRaceBins_IsObjectiveEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_bins.nut`

<a id="ObjectiveRaceDamage_Init"></a>
### ObjectiveRaceDamage_Init

```
void ObjectiveRaceDamage_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_damage.nut`

<a id="ObjectiveRaceDamage_IsObjectiveEnabled"></a>
### ObjectiveRaceDamage_IsObjectiveEnabled

```
bool ObjectiveRaceDamage_IsObjectiveEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_damage.nut`

<a id="ObjectiveRaceDamage_IsObjectiveEnabled_Airborne"></a>
### ObjectiveRaceDamage_IsObjectiveEnabled_Airborne

```
bool ObjectiveRaceDamage_IsObjectiveEnabled_Airborne(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_damage.nut`

<a id="ObjectiveRaceDamage_IsObjectiveEnabled_Explosive"></a>
### ObjectiveRaceDamage_IsObjectiveEnabled_Explosive

```
bool ObjectiveRaceDamage_IsObjectiveEnabled_Explosive(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_damage.nut`

<a id="ObjectiveRaceDamage_IsObjectiveEnabled_Haunt"></a>
### ObjectiveRaceDamage_IsObjectiveEnabled_Haunt

```
bool ObjectiveRaceDamage_IsObjectiveEnabled_Haunt(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_damage.nut`

<a id="ObjectiveRaceEVO_Init"></a>
### ObjectiveRaceEVO_Init

```
void ObjectiveRaceEVO_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_evo.nut`

<a id="ObjectiveRaceEVO_IsObjectiveEnabled"></a>
### ObjectiveRaceEVO_IsObjectiveEnabled

```
bool ObjectiveRaceEVO_IsObjectiveEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_evo.nut`

<a id="ObjectiveRaceGunRun_Init"></a>
### ObjectiveRaceGunRun_Init

```
void ObjectiveRaceGunRun_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_gunrun.nut`

<a id="ObjectiveRaceGunRun_IsObjectiveEnabled"></a>
### ObjectiveRaceGunRun_IsObjectiveEnabled

```
bool ObjectiveRaceGunRun_IsObjectiveEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_gunrun.nut`

<a id="ObjectiveRaceKnocks_Init"></a>
### ObjectiveRaceKnocks_Init

```
void ObjectiveRaceKnocks_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_knocks.nut`

<a id="ObjectiveRaceKnocks_IsObjectiveEnabled"></a>
### ObjectiveRaceKnocks_IsObjectiveEnabled

```
bool ObjectiveRaceKnocks_IsObjectiveEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_knocks.nut`

<a id="OBSERVER_SURVEY_ZONE_ALPHA"></a>
### OBSERVER_SURVEY_ZONE_ALPHA

```
const float OBSERVER_SURVEY_ZONE_ALPHA = 0.6
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="OnHealthPickupTypeChanged"></a>
### OnHealthPickupTypeChanged

```
void OnHealthPickupTypeChanged( entity player, int kitType )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="OnlyUp_Init"></a>
### OnlyUp_Init

```
void OnlyUp_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup.nut`

<a id="OnlyUpGen_BandFloor"></a>
### OnlyUpGen_BandFloor

```
float OnlyUpGen_BandFloor(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_BandHeight"></a>
### OnlyUpGen_BandHeight

```
float OnlyUpGen_BandHeight(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_BuildCatalog"></a>
### OnlyUpGen_BuildCatalog

```
void OnlyUpGen_BuildCatalog(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`
- Walkable stand points per model, measured once with player-hull traces on a staging copy.

<a id="OnlyUpGen_Count"></a>
### OnlyUpGen_Count

```
int OnlyUpGen_Count(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_Generate"></a>
### OnlyUpGen_Generate

```
void OnlyUpGen_Generate( int count, int maxNew )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`
- Extends the tower so it has at least `count` records, creating at most `maxNew` per call.

<a id="OnlyUpGen_Get"></a>
### OnlyUpGen_Get

```
OnlyUpRecord OnlyUpGen_Get( int index )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_IndexAtTowerZ"></a>
### OnlyUpGen_IndexAtTowerZ

```
int OnlyUpGen_IndexAtTowerZ( float towerZ )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`
- Largest record index whose climb key is at or below the given tower height.

<a id="OnlyUpGen_Init"></a>
### OnlyUpGen_Init

```
void OnlyUpGen_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_IsReady"></a>
### OnlyUpGen_IsReady

```
bool OnlyUpGen_IsReady(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_Model"></a>
### OnlyUpGen_Model

```
asset OnlyUpGen_Model( int model )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_Reset"></a>
### OnlyUpGen_Reset

```
void OnlyUpGen_Reset( int seed )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_Seed"></a>
### OnlyUpGen_Seed

```
int OnlyUpGen_Seed(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpGen_StartButtonSpot"></a>
### OnlyUpGen_StartButtonSpot

```
vector OnlyUpGen_StartButtonSpot(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`
- A stand point on the start pad away from the spawn, behind the first jump.

<a id="OnlyUpGen_StartTowerZ"></a>
### OnlyUpGen_StartTowerZ

```
float OnlyUpGen_StartTowerZ(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

<a id="OnlyUpRecord"></a>
### OnlyUpRecord

```
struct OnlyUpRecord
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_onlyup/_onlyup_generator.nut`

```
int index
int model
int band
vector origin
vector angles
vector from
vector landing
float heading
float key
bool rest
```

<a id="OnPlayerMatchParticipationEnded"></a>
### OnPlayerMatchParticipationEnded

```
void OnPlayerMatchParticipationEnded( entity player, bool wasDisconnection )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="OnPlayerTookHeadshot"></a>
### OnPlayerTookHeadshot

```
void OnPlayerTookHeadshot( entity damagedEnt, var damageInfo )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`
- note that the damage has been scaled by the base crit scale already by the time we reach this callback

<a id="OnWeaponAttachmentChanged"></a>
### OnWeaponAttachmentChanged

```
void OnWeaponAttachmentChanged( entity player, entity weapon, string modToAdd, string modToRemove )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="OpenAndClosePlaneDoor"></a>
### OpenAndClosePlaneDoor

```
void OpenAndClosePlaneDoor( entity plane, float openDelay, float openDuration )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="OpenSurvivalMenu"></a>
### OpenSurvivalMenu

```
void OpenSurvivalMenu(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ORDNANCEMENU_BIND_COMMAND"></a>
### ORDNANCEMENU_BIND_COMMAND

```
const string ORDNANCEMENU_BIND_COMMAND = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="OrdnanceUseOnHold"></a>
### OrdnanceUseOnHold

```
bool OrdnanceUseOnHold(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="OrdnanceWheelToggleEnabled"></a>
### OrdnanceWheelToggleEnabled

```
bool OrdnanceWheelToggleEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="OrdnanceWheelUseOnRelease"></a>
### OrdnanceWheelUseOnRelease

```
bool OrdnanceWheelUseOnRelease(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="OverrideHUDHealthFractions"></a>
### OverrideHUDHealthFractions

```
void OverrideHUDHealthFractions( entity player, float targetHealthFrac = -1, float targetShieldFrac = -1 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="OverwriteWithCustomPlayerInfoTreatment"></a>
### OverwriteWithCustomPlayerInfoTreatment

```
void OverwriteWithCustomPlayerInfoTreatment( entity player, var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ParseWeapon"></a>
### ParseWeapon

```
string ParseWeapon( string weaponString )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- "mp_weapon_r97 optic_x mag_y" -> validated weapon+mods string, or "".

<a id="penaltyDuration"></a>
### penaltyDuration

```
const float penaltyDuration = 0.5
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- Post-fight queue: keep short so rematches start quickly (was 2.0 / magic +3.0).

<a id="PickCommentaryLineFromBucket_WinterExpressCustom"></a>
### PickCommentaryLineFromBucket_WinterExpressCustom

```
string PickCommentaryLineFromBucket_WinterExpressCustom( int commentaryBucket )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="PilotHUD_PlayerInfo_StatusEffectChanged"></a>
### PilotHUD_PlayerInfo_StatusEffectChanged

```
void PilotHUD_PlayerInfo_StatusEffectChanged( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="PlanePathData"></a>
### PlanePathData

```
struct PlanePathData
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

```
vector startPos
vector endPos
float totalFlyDuration
float flyOverMapDuration
vector clampedPlaneStart
vector clampedPlaneEnd
vector centerPos
vector angles
float jumpDelay
```

<a id="PlayCharacterSelectMusicToAllPlayersIfNeeded"></a>
### PlayCharacterSelectMusicToAllPlayersIfNeeded

```
void PlayCharacterSelectMusicToAllPlayersIfNeeded(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="PlayerGameSummary_GetAssists"></a>
### PlayerGameSummary_GetAssists

```
int PlayerGameSummary_GetAssists( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="PlayerGameSummary_GetDeaths"></a>
### PlayerGameSummary_GetDeaths

```
int PlayerGameSummary_GetDeaths( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="PlayerGameSummary_GetKills"></a>
### PlayerGameSummary_GetKills

```
int PlayerGameSummary_GetKills( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="PlayerHudSetWeaponInspect"></a>
### PlayerHudSetWeaponInspect

```
void PlayerHudSetWeaponInspect( bool inspect )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="PlayerInfo_UpdatePossibleHealTo"></a>
### PlayerInfo_UpdatePossibleHealTo

```
void PlayerInfo_UpdatePossibleHealTo( entity player, var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="PlayerIsMarkedAsCanBeRespawned"></a>
### PlayerIsMarkedAsCanBeRespawned

```
bool PlayerIsMarkedAsCanBeRespawned( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="PlayerRestoreHP_1v1"></a>
### PlayerRestoreHP_1v1

```
void PlayerRestoreHP_1v1( entity player, float health, float shields )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="PlayHalloweenKillCommentary"></a>
### PlayHalloweenKillCommentary

```
void PlayHalloweenKillCommentary( entity killer, entity victim )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_royale.nut`

<a id="PopulateGamestatePlayerData"></a>
### PopulateGamestatePlayerData

```
void PopulateGamestatePlayerData(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="PositionIsInMapBounds"></a>
### PositionIsInMapBounds

```
bool PositionIsInMapBounds( vector pos )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="PrecacheMovementGymProps"></a>
### PrecacheMovementGymProps

```
void PrecacheMovementGymProps(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_movementgym/_movement_gym.nut`
- Precache props

<a id="PrecacheOITCRoom"></a>
### PrecacheOITCRoom

```
void PrecacheOITCRoom(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_oitc_room.nut`

<a id="PredictHealthPackUse"></a>
### PredictHealthPackUse

```
TargetKitHealthAmounts PredictHealthPackUse( entity player, HealthPickup itemData )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="PreGame_GetWaitingForPlayersCountdown"></a>
### PreGame_GetWaitingForPlayersCountdown

```
float PreGame_GetWaitingForPlayersCountdown(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="PreGame_GetWaitingForPlayersDelayMax"></a>
### PreGame_GetWaitingForPlayersDelayMax

```
float PreGame_GetWaitingForPlayersDelayMax(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="PreGame_GetWaitingForPlayersDelayMin"></a>
### PreGame_GetWaitingForPlayersDelayMin

```
float PreGame_GetWaitingForPlayersDelayMin(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="PreGame_GetWaitingForPlayersHasBlackScreen"></a>
### PreGame_GetWaitingForPlayersHasBlackScreen

```
bool PreGame_GetWaitingForPlayersHasBlackScreen(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="PreGame_GetWaitingForPlayersSpawningEnabled"></a>
### PreGame_GetWaitingForPlayersSpawningEnabled

```
bool PreGame_GetWaitingForPlayersSpawningEnabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="print_string_array"></a>
### print_string_array

```
void print_string_array( array<string> args )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="ProjectX_DumpGameSummarySquadData"></a>
### ProjectX_DumpGameSummarySquadData

```
void ProjectX_DumpGameSummarySquadData(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="PROTO_OpenInventoryOrSpecifiedMenu"></a>
### PROTO_OpenInventoryOrSpecifiedMenu

```
void PROTO_OpenInventoryOrSpecifiedMenu( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="QUEUE_TIMEOUT_EXTRA"></a>
### QUEUE_TIMEOUT_EXTRA

```
const float QUEUE_TIMEOUT_EXTRA = 1.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="QueuedPlayer"></a>
### QueuedPlayer

```
struct QueuedPlayer
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

```
entity player
int handle
float queue_time = 0.0
bool ibmmTimeoutReached = false
bool showWaitingMsg = true
float waitingTime
float kd
entity lastOpponent
bool IsTimeOut = false
float victimPenaltyExpire
int latencyMs = 0
```

<a id="REALBIG_CIRCLE_GRID_RADIUS"></a>
### REALBIG_CIRCLE_GRID_RADIUS

```
const float REALBIG_CIRCLE_GRID_RADIUS = 52500
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="RechargePlayerAbilities"></a>
### RechargePlayerAbilities

```
void RechargePlayerAbilities( entity player, int index = -1, bool noUltimate = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="Recruit_OnPlayerTeamChanged"></a>
### Recruit_OnPlayerTeamChanged

```
void Recruit_OnPlayerTeamChanged( entity player, int oldTeam, int newTeam )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_recruit.nut`

<a id="RecruitMode_ChangeTeams"></a>
### RecruitMode_ChangeTeams

```
void RecruitMode_ChangeTeams( entity reviver, entity target )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_recruit.nut`

<a id="RecruitMode_Init"></a>
### RecruitMode_Init

```
void RecruitMode_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_recruit.nut`

<a id="RegisterGamemode"></a>
### RegisterGamemode

```
int RegisterGamemode( string gamemodeName )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="ReloadTactical"></a>
### ReloadTactical

```
void ReloadTactical( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="RemoveCallback_OnSquadEliminated"></a>
### RemoveCallback_OnSquadEliminated

```
void RemoveCallback_OnSquadEliminated( void functionref( int ) callbackFunc )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="RemoveCallback_OnSquadMuteChanged"></a>
### RemoveCallback_OnSquadMuteChanged

```
void RemoveCallback_OnSquadMuteChanged( void functionref() cb )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="RemoveEntityCallback_OnPlayerGamestateChange_1v1"></a>
### RemoveEntityCallback_OnPlayerGamestateChange_1v1

```
void RemoveEntityCallback_OnPlayerGamestateChange_1v1( entity player, void functionref( entity player, int state ) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="RemovePlayerFromGroup"></a>
### RemovePlayerFromGroup

```
void RemovePlayerFromGroup( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="resetChallenges"></a>
### resetChallenges

```
void resetChallenges(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="ResetIBMM"></a>
### ResetIBMM

```
void ResetIBMM( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`

<a id="ResetRate"></a>
### ResetRate

```
void ResetRate( entity player, string key = DEFAULT_RATE_KEY )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="ResetToDefaultGadgetRui"></a>
### ResetToDefaultGadgetRui

```
void ResetToDefaultGadgetRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="RESPAWN_DELAY_1V1"></a>
### RESPAWN_DELAY_1V1

```
const float RESPAWN_DELAY_1V1 = 0.1
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="RespawnAllDeadPlayers"></a>
### RespawnAllDeadPlayers

```
void RespawnAllDeadPlayers(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="RespawnBeacons_PLV_Enabled"></a>
### RespawnBeacons_PLV_Enabled

```
bool RespawnBeacons_PLV_Enabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemodes.gnut`

<a id="returnChallengedPlayer"></a>
### returnChallengedPlayer

```
entity returnChallengedPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_challenge.nut`

<a id="REUSE_ANIMATION_DURATION"></a>
### REUSE_ANIMATION_DURATION

```
const float REUSE_ANIMATION_DURATION = 3.0
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="RING_DISABLED_RADIUS"></a>
### RING_DISABLED_RADIUS

```
const int RING_DISABLED_RADIUS = 99999
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="RocketBR_IsActive"></a>
### RocketBR_IsActive

```
bool RocketBR_IsActive(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_rocket_br.gnut`

<a id="ROUND_END_GRACE_DEFAULT"></a>
### ROUND_END_GRACE_DEFAULT

```
const float ROUND_END_GRACE_DEFAULT = 10.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="SAFE_ZONE_ALPHA"></a>
### SAFE_ZONE_ALPHA

```
const float SAFE_ZONE_ALPHA = 0.05
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SAFE_ZONE_COLOR"></a>
### SAFE_ZONE_COLOR

```
const vector SAFE_ZONE_COLOR = <1, 1, 1>
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SavePlayerData"></a>
### SavePlayerData

```
void SavePlayerData( entity player, string key, var value )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="SCENARIOS_MAX_ALLOWED_TEAMSIZE"></a>
### SCENARIOS_MAX_ALLOWED_TEAMSIZE

```
const int SCENARIOS_MAX_ALLOWED_TEAMSIZE = 5
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="ScenariosGroup"></a>
### ScenariosGroup

```
struct ScenariosGroup
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

```
int groupHandle = -1
entity dummyEnt
array<ScenariosTeam> teams
int locIndex = -1
int slotIndex = -1
vector center
float ringRadius
int phase = eScenariosPhase.FORMED
float liveStartTime
float ringStartTime
float ringCloseTime
bool isValid = false
bool forced = false
bool lastOfRound = false
array<entity> spawnedEnts
```

<a id="ScenariosTeam"></a>
### ScenariosTeam

```
struct ScenariosTeam
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/fs_scenarios/_scenarios.nut`

```
array<entity> players
int team = TEAM_INVALID
int customTeamID = -1
```

<a id="ScorebarInitTracking"></a>
### ScorebarInitTracking

```
void ScorebarInitTracking( entity player, var statusRui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Scoreboard1v1_PackName"></a>
### Scoreboard1v1_PackName

```
array<int> Scoreboard1v1_PackName( string name )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`
- Pack a player name string into 4 integers (4 ASCII chars per int, little-endian). Supports names up to 16 characters. Shorter names are zero-padded.

<a id="Scoreboard1v1_WriteRanks"></a>
### Scoreboard1v1_WriteRanks

```
void Scoreboard1v1_WriteRanks(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_gamemode_1v1.nut`

<a id="SELECTION_BEAST_BG_COLOR"></a>
### SELECTION_BEAST_BG_COLOR

```
const vector SELECTION_BEAST_BG_COLOR = <0.102, 0.322, 0.235>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SELECTION_BEAST_BG_GRADIENT_COLOR"></a>
### SELECTION_BEAST_BG_GRADIENT_COLOR

```
const vector SELECTION_BEAST_BG_GRADIENT_COLOR = <0.188, 0.832, 0.329>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SELECTION_BEAST_BG_GRADIENT_SELECTION_COLOR"></a>
### SELECTION_BEAST_BG_GRADIENT_SELECTION_COLOR

```
const vector SELECTION_BEAST_BG_GRADIENT_SELECTION_COLOR = <0.137, 0.635, 0.247>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SELECTION_BG_COLOR"></a>
### SELECTION_BG_COLOR

```
const vector SELECTION_BG_COLOR = <0.106, 0.106, 0.106>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SELECTION_DEMON_BG_COLOR"></a>
### SELECTION_DEMON_BG_COLOR

```
const vector SELECTION_DEMON_BG_COLOR = <0.318, 0.114, 0.02>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SELECTION_DEMON_BG_GRADIENT_COLOR"></a>
### SELECTION_DEMON_BG_GRADIENT_COLOR

```
const vector SELECTION_DEMON_BG_GRADIENT_COLOR = <1.0, 0.2, 0.141>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SELECTION_DEMON_BG_GRADIENT_SELECTION_COLOR"></a>
### SELECTION_DEMON_BG_GRADIENT_SELECTION_COLOR

```
const vector SELECTION_DEMON_BG_GRADIENT_SELECTION_COLOR = <0.729, 0.180, 0.137>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SELECTION_FRAME_COLOR"></a>
### SELECTION_FRAME_COLOR

```
const vector SELECTION_FRAME_COLOR = <0.424, 0.424, 0.424>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SendScoreboardToClient"></a>
### SendScoreboardToClient

```
void SendScoreboardToClient(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="ServerCallback_1v1_ChallengeInbox"></a>
### ServerCallback_1v1_ChallengeInbox

```
void ServerCallback_1v1_ChallengeInbox( int count, int a0, int a1, int a2, int a3, int b0, int b1, int b2, int b3, int c0, int c1, int c2, int c3 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_ChallengeState"></a>
### ServerCallback_1v1_ChallengeState

```
void ServerCallback_1v1_ChallengeState( int extraCount, int p0, int p1, int p2, int p3, int o0, int o1, int o2, int o3 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_Obituary"></a>
### ServerCallback_1v1_Obituary

```
void ServerCallback_1v1_Obituary( int a1, int a2, int a3, int a4, int v1, int v2, int v3, int v4, int damageSourceId, int obitFlags )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_SbCard"></a>
### ServerCallback_1v1_SbCard

```
void ServerCallback_1v1_SbCard( int c, int h0, int ck0, int cd0, int ch0, int sk0, int fr0, int h1, int ck1, int cd1, int ch1, int sk1, int fr1 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_SbName"></a>
### ServerCallback_1v1_SbName

```
void ServerCallback_1v1_SbName( int c, int h0, int a0, int b0, int c0, int d0, int h1, int a1, int b1, int c1, int d1, int h2, int a2, int b2, int c2, int d2 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_SbSlot"></a>
### ServerCallback_1v1_SbSlot

```
void ServerCallback_1v1_SbSlot( int c, int h0, int s0, int h1, int s1, int h2, int s2, int h3, int s3, int h4, int s4, int h5, int s5 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_SbStats"></a>
### ServerCallback_1v1_SbStats

```
void ServerCallback_1v1_SbStats( int c, int h0, int p0, int d0, int h1, int p1, int d1, int h2, int p2, int d2, int h3, int p3, int d3, int h4, int p4, int d4 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_ScoreboardClear"></a>
### ServerCallback_1v1_ScoreboardClear

```
void ServerCallback_1v1_ScoreboardClear(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_ScoreboardRefresh"></a>
### ServerCallback_1v1_ScoreboardRefresh

```
void ServerCallback_1v1_ScoreboardRefresh(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_VsHudEnemy"></a>
### ServerCallback_1v1_VsHudEnemy

```
void ServerCallback_1v1_VsHudEnemy( int n1, int n2, int n3, int n4, int kills, int deaths, int damage, int latency, int enemyRank, int localRank )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_1v1_VsHudHide"></a>
### ServerCallback_1v1_VsHudHide

```
void ServerCallback_1v1_VsHudHide(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_AddWinningSquadData"></a>
### ServerCallback_AddWinningSquadData

```
void ServerCallback_AddWinningSquadData( int index, int eHandle, int kills, int assists, int knockdowns, int damageDealt, int survivalTime, int revivesGiven, int respawnsGiven, bool displayData3IsTime, int displayData3, int displayData4, int displayData5, int displayData6, int resultFlags, int scoreFlags )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_AnnounceCircleClosing"></a>
### ServerCallback_AnnounceCircleClosing

```
void ServerCallback_AnnounceCircleClosing(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_AnnounceLostPoint"></a>
### ServerCallback_AnnounceLostPoint

```
void ServerCallback_AnnounceLostPoint( entity attacker )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="ServerCallback_AnnounceScored"></a>
### ServerCallback_AnnounceScored

```
void ServerCallback_AnnounceScored( int lootIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="ServerCallback_AnnounceWeaponSkip"></a>
### ServerCallback_AnnounceWeaponSkip

```
void ServerCallback_AnnounceWeaponSkip( int lootIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="ServerCallback_Arenas_AnnounceResourcesCollected"></a>
### ServerCallback_Arenas_AnnounceResourcesCollected

```
void ServerCallback_Arenas_AnnounceResourcesCollected( int amount )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ServerCallback_Arenas_AnnounceRoundStart"></a>
### ServerCallback_Arenas_AnnounceRoundStart

```
void ServerCallback_Arenas_AnnounceRoundStart( int announceStyle )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ServerCallback_Arenas_EnableDeathRecap"></a>
### ServerCallback_Arenas_EnableDeathRecap

```
void ServerCallback_Arenas_EnableDeathRecap( bool showDeathRecap )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ServerCallback_Arenas_PlayMatchEndMusic"></a>
### ServerCallback_Arenas_PlayMatchEndMusic

```
void ServerCallback_Arenas_PlayMatchEndMusic(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ServerCallback_Arenas_UpdateAirdropPreview"></a>
### ServerCallback_Arenas_UpdateAirdropPreview

```
void ServerCallback_Arenas_UpdateAirdropPreview( int contentID0, int contentID1, int contentID2 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ServerCallback_AutoReloadComplete"></a>
### ServerCallback_AutoReloadComplete

```
void ServerCallback_AutoReloadComplete( entity weapon )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_CL_CameraLerpFromStationToHoverTank"></a>
### ServerCallback_CL_CameraLerpFromStationToHoverTank

```
void ServerCallback_CL_CameraLerpFromStationToHoverTank( entity player, entity stationNode, entity hoverTankMover, entity trainMover, bool isGameStartLerp )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_CameraLerpTrain"></a>
### ServerCallback_CL_CameraLerpTrain

```
void ServerCallback_CL_CameraLerpTrain( entity player, vector estimatedCameraStart, entity trainMover, bool isGameStartLerp )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_DeregisterModeButtonPressedCallbacks"></a>
### ServerCallback_CL_DeregisterModeButtonPressedCallbacks

```
void ServerCallback_CL_DeregisterModeButtonPressedCallbacks(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_GameStartAnnouncement"></a>
### ServerCallback_CL_GameStartAnnouncement

```
void ServerCallback_CL_GameStartAnnouncement(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_ObjectiveStateChanged"></a>
### ServerCallback_CL_ObjectiveStateChanged

```
void ServerCallback_CL_ObjectiveStateChanged( int newState, int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_ObserverModeSetToTrain"></a>
### ServerCallback_CL_ObserverModeSetToTrain

```
void ServerCallback_CL_ObserverModeSetToTrain(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_RespawnAnnouncement"></a>
### ServerCallback_CL_RespawnAnnouncement

```
void ServerCallback_CL_RespawnAnnouncement(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_RoundEnded"></a>
### ServerCallback_CL_RoundEnded

```
void ServerCallback_CL_RoundEnded( int endCondition, int winningTeam, int newScore )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_SquadEliminationStateChanged"></a>
### ServerCallback_CL_SquadEliminationStateChanged

```
void ServerCallback_CL_SquadEliminationStateChanged( int team, bool eliminationState )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_SquadOnObjectiveStateChanged"></a>
### ServerCallback_CL_SquadOnObjectiveStateChanged

```
void ServerCallback_CL_SquadOnObjectiveStateChanged( int team, bool isOnObjective )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_UpdateCurrentLoadoutHUD"></a>
### ServerCallback_CL_UpdateCurrentLoadoutHUD

```
void ServerCallback_CL_UpdateCurrentLoadoutHUD(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_UpdateOpenMenuButtonCallbacks_Gameplay"></a>
### ServerCallback_CL_UpdateOpenMenuButtonCallbacks_Gameplay

```
void ServerCallback_CL_UpdateOpenMenuButtonCallbacks_Gameplay( bool isLegendSelectAvailable )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_CL_WinnerDetermined"></a>
### ServerCallback_CL_WinnerDetermined

```
void ServerCallback_CL_WinnerDetermined( int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerCallback_ClearHints"></a>
### ServerCallback_ClearHints

```
void ServerCallback_ClearHints(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_ClearScoreboardOnClient"></a>
### ServerCallback_ClearScoreboardOnClient

```
void ServerCallback_ClearScoreboardOnClient(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_Control_AirdropNotification"></a>
### ServerCallback_Control_AirdropNotification

```
void ServerCallback_Control_AirdropNotification(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_BountyActiveAlert"></a>
### ServerCallback_Control_BountyActiveAlert

```
void ServerCallback_Control_BountyActiveAlert( entity wp )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_BountyClaimedAlert"></a>
### ServerCallback_Control_BountyClaimedAlert

```
void ServerCallback_Control_BountyClaimedAlert( entity wp, int bountyAmount, int capturingAlliance )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_DeregisterModeButtonPressedCallbacks"></a>
### ServerCallback_Control_DeregisterModeButtonPressedCallbacks

```
void ServerCallback_Control_DeregisterModeButtonPressedCallbacks(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_DisplayIconAtPosition"></a>
### ServerCallback_Control_DisplayIconAtPosition

```
void ServerCallback_Control_DisplayIconAtPosition( vector position, int iconIndex, int colorID, float duration )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_DisplayLockoutUnavailableWarning"></a>
### ServerCallback_Control_DisplayLockoutUnavailableWarning

```
void ServerCallback_Control_DisplayLockoutUnavailableWarning(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_DisplaySpawnAlertMessage"></a>
### ServerCallback_Control_DisplaySpawnAlertMessage

```
void ServerCallback_Control_DisplaySpawnAlertMessage( int spawnAlertMessageCode )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_DisplayWaveSpawnBarStatusMessage"></a>
### ServerCallback_Control_DisplayWaveSpawnBarStatusMessage

```
void ServerCallback_Control_DisplayWaveSpawnBarStatusMessage( bool isShowingMessage, int spawnType )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_EXPLeaderKilled"></a>
### ServerCallback_Control_EXPLeaderKilled

```
void ServerCallback_Control_EXPLeaderKilled( entity attacker, entity expLeader )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_MRBTimedEvent_OnMRBPickedUp"></a>
### ServerCallback_Control_MRBTimedEvent_OnMRBPickedUp

```
void ServerCallback_Control_MRBTimedEvent_OnMRBPickedUp(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_NewEXPLeader"></a>
### ServerCallback_Control_NewEXPLeader

```
void ServerCallback_Control_NewEXPLeader( entity expLeader, int exp )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_NoVehiclesAvailable"></a>
### ServerCallback_Control_NoVehiclesAvailable

```
void ServerCallback_Control_NoVehiclesAvailable(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_OnPlayerChoosingRespawnChoiceChanged"></a>
### ServerCallback_Control_OnPlayerChoosingRespawnChoiceChanged

```
void ServerCallback_Control_OnPlayerChoosingRespawnChoiceChanged( entity player, bool new )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_Play3PEXPLevelUpFX"></a>
### ServerCallback_Control_Play3PEXPLevelUpFX

```
void ServerCallback_Control_Play3PEXPLevelUpFX( entity player, int expTier )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_PlayAllWeaponEvoUpgradeFX"></a>
### ServerCallback_Control_PlayAllWeaponEvoUpgradeFX

```
void ServerCallback_Control_PlayAllWeaponEvoUpgradeFX( entity player, int expTier, bool didWeaponEvo )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_PlayCaptureZoneEnterExitSFX"></a>
### ServerCallback_Control_PlayCaptureZoneEnterExitSFX

```
void ServerCallback_Control_PlayCaptureZoneEnterExitSFX( bool isEnteringZone )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_ProcessImmediatelyOpenCharacterSelect"></a>
### ServerCallback_Control_ProcessImmediatelyOpenCharacterSelect

```
void ServerCallback_Control_ProcessImmediatelyOpenCharacterSelect(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_ProcessObjectiveStateChange"></a>
### ServerCallback_Control_ProcessObjectiveStateChange

```
void ServerCallback_Control_ProcessObjectiveStateChange( entity objective, int newState, int owner, int lastOwner, int capturer, int lastCapturer, bool didCapturingAllianceBreakLockout )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_SetControlGeoValidForAirdropsOnClient"></a>
### ServerCallback_Control_SetControlGeoValidForAirdropsOnClient

```
void ServerCallback_Control_SetControlGeoValidForAirdropsOnClient( entity geo )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_SetDeathScreenCallbacks"></a>
### ServerCallback_Control_SetDeathScreenCallbacks

```
void ServerCallback_Control_SetDeathScreenCallbacks(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_SetIsPlayerUsingLosingExpTiers"></a>
### ServerCallback_Control_SetIsPlayerUsingLosingExpTiers

```
void ServerCallback_Control_SetIsPlayerUsingLosingExpTiers( bool shouldUseLosingTeamTiers )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_ShowSpawnSelection"></a>
### ServerCallback_Control_ShowSpawnSelection

```
void ServerCallback_Control_ShowSpawnSelection(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_TransferCameraData"></a>
### ServerCallback_Control_TransferCameraData

```
void ServerCallback_Control_TransferCameraData( vector cameraPosition, vector cameraAngles )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_UpdateExtraScoreBoardInfo"></a>
### ServerCallback_Control_UpdateExtraScoreBoardInfo

```
void ServerCallback_Control_UpdateExtraScoreBoardInfo( int alliance, int scoreFromPoints, int scoreFromBonuses )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_UpdatePlayerExpHUDWeaponEvo"></a>
### ServerCallback_Control_UpdatePlayerExpHUDWeaponEvo

```
void ServerCallback_Control_UpdatePlayerExpHUDWeaponEvo( bool didGainNewExpTier )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_UpdateSpawnWaveTimerTime"></a>
### ServerCallback_Control_UpdateSpawnWaveTimerTime

```
void ServerCallback_Control_UpdateSpawnWaveTimerTime(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_Control_UpdateSpawnWaveTimerVisibility"></a>
### ServerCallback_Control_UpdateSpawnWaveTimerVisibility

```
void ServerCallback_Control_UpdateSpawnWaveTimerVisibility( bool isVisible )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_DisplayArenasPrematch"></a>
### ServerCallback_DisplayArenasPrematch

```
void ServerCallback_DisplayArenasPrematch( int leftTeam, int rightTeam, int savedCash, int kills, int canisters, int lossStreak )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ServerCallback_DisplayRoundLost"></a>
### ServerCallback_DisplayRoundLost

```
void ServerCallback_DisplayRoundLost(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ServerCallback_DisplayRoundWon"></a>
### ServerCallback_DisplayRoundWon

```
void ServerCallback_DisplayRoundWon( int roundWonDesc )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="ServerCallback_FinishedProcessingClickEvent"></a>
### ServerCallback_FinishedProcessingClickEvent

```
void ServerCallback_FinishedProcessingClickEvent(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="ServerCallback_FreeDM_AirdropNotification"></a>
### ServerCallback_FreeDM_AirdropNotification

```
void ServerCallback_FreeDM_AirdropNotification(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="ServerCallback_FreeDM_AnnounceRoundWonLost"></a>
### ServerCallback_FreeDM_AnnounceRoundWonLost

```
void ServerCallback_FreeDM_AnnounceRoundWonLost( int winningTeamOrAlliance )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="ServerCallback_FreeDM_ChampionSounds"></a>
### ServerCallback_FreeDM_ChampionSounds

```
void ServerCallback_FreeDM_ChampionSounds( int winningTeamOrAlliance )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="ServerCallback_FreeDM_DisplayScore"></a>
### ServerCallback_FreeDM_DisplayScore

```
void ServerCallback_FreeDM_DisplayScore(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="ServerCallback_FreeDM_FFA_RoundEnd"></a>
### ServerCallback_FreeDM_FFA_RoundEnd

```
void ServerCallback_FreeDM_FFA_RoundEnd(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="ServerCallback_FreeDM_FFA_RoundStart"></a>
### ServerCallback_FreeDM_FFA_RoundStart

```
void ServerCallback_FreeDM_FFA_RoundStart(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="ServerCallback_FS_1v1_PodiumEmote"></a>
### ServerCallback_FS_1v1_PodiumEmote

```
void ServerCallback_FS_1v1_PodiumEmote( int emoteGUID )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_FS_1v1_PodiumTbag"></a>
### ServerCallback_FS_1v1_PodiumTbag

```
void ServerCallback_FS_1v1_PodiumTbag(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_FS_1v1_WorldBanner"></a>
### ServerCallback_FS_1v1_WorldBanner

```
void ServerCallback_FS_1v1_WorldBanner( vector origin, vector angles, float width, float height )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_FS_MinimapDisableDraw"></a>
### ServerCallback_FS_MinimapDisableDraw

```
void ServerCallback_FS_MinimapDisableDraw(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_FS_MinimapEnableDraw"></a>
### ServerCallback_FS_MinimapEnableDraw

```
void ServerCallback_FS_MinimapEnableDraw(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_FS_Scenarios_HudOut"></a>
### ServerCallback_FS_Scenarios_HudOut

```
void ServerCallback_FS_Scenarios_HudOut( int ehandle )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`

<a id="ServerCallback_FS_Scenarios_HudPhase"></a>
### ServerCallback_FS_Scenarios_HudPhase

```
void ServerCallback_FS_Scenarios_HudPhase( int phase, int fight, float t0, float t1, float t2 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`

<a id="ServerCallback_FS_Scenarios_HudSlot"></a>
### ServerCallback_FS_Scenarios_HudSlot

```
void ServerCallback_FS_Scenarios_HudSlot( int slot, int ehandle, int squad )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`

<a id="ServerCallback_FS_Scenarios_SquadSize"></a>
### ServerCallback_FS_Scenarios_SquadSize

```
void ServerCallback_FS_Scenarios_SquadSize( int size )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`
- Fights can run smaller squads than the playlist's max_team_size (host setting, short-handed forced fight). The pick menu ends its lockstep at MAX_TEAM_PLAYERS and spaces the lineup by it, so it has to be this fight's squad size.

<a id="ServerCallback_FS_Scenarios_Standing"></a>
### ServerCallback_FS_Scenarios_Standing

```
void ServerCallback_FS_Scenarios_Standing( int standingType, int scoreType, int value, int count )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`

<a id="ServerCallback_FS_Scenarios_StandingsDone"></a>
### ServerCallback_FS_Scenarios_StandingsDone

```
void ServerCallback_FS_Scenarios_StandingsDone(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_scenarios/cl_gamemode_scenarios.nut`

<a id="ServerCallback_FSDM_ChampionScreenHandle"></a>
### ServerCallback_FSDM_ChampionScreenHandle

```
void ServerCallback_FSDM_ChampionScreenHandle( bool show, int teamWon, int durationSec, int careerKills, int careerDeaths, int champSkin, int champCamo )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_FSDM_CoolCamera"></a>
### ServerCallback_FSDM_CoolCamera

```
void ServerCallback_FSDM_CoolCamera(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_FSDM_OpenVotingPhase"></a>
### ServerCallback_FSDM_OpenVotingPhase

```
void ServerCallback_FSDM_OpenVotingPhase( bool open )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_FSDM_SetScreen"></a>
### ServerCallback_FSDM_SetScreen

```
void ServerCallback_FSDM_SetScreen( int screen, int teamWon, int mapid, int done )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ServerCallback_FSDM_UpdateMapVotesClient"></a>
### ServerCallback_FSDM_UpdateMapVotesClient

```
void ServerCallback_FSDM_UpdateMapVotesClient( int a, int b, int c, int d )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_FSDM_UpdateVotingMaps"></a>
### ServerCallback_FSDM_UpdateVotingMaps

```
void ServerCallback_FSDM_UpdateVotingMaps( int a, int b, int c, int d )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_GunGame_SetSummaryScreen"></a>
### ServerCallback_GunGame_SetSummaryScreen

```
void ServerCallback_GunGame_SetSummaryScreen(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="ServerCallback_HalloweenS30_ChallengeBegin"></a>
### ServerCallback_HalloweenS30_ChallengeBegin

```
void ServerCallback_HalloweenS30_ChallengeBegin(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ServerCallback_HalloweenS30_ChallengeComplete"></a>
### ServerCallback_HalloweenS30_ChallengeComplete

```
void ServerCallback_HalloweenS30_ChallengeComplete(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ServerCallback_HalloweenS30_ChallengeFailedAnnouncement"></a>
### ServerCallback_HalloweenS30_ChallengeFailedAnnouncement

```
void ServerCallback_HalloweenS30_ChallengeFailedAnnouncement(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ServerCallback_HalloweenS30_ChallengeIncoming"></a>
### ServerCallback_HalloweenS30_ChallengeIncoming

```
void ServerCallback_HalloweenS30_ChallengeIncoming(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ServerCallback_HalloweenS30_DropshipBanner"></a>
### ServerCallback_HalloweenS30_DropshipBanner

```
void ServerCallback_HalloweenS30_DropshipBanner(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ServerCallback_HalloweenS30_EndorsementAwarded"></a>
### ServerCallback_HalloweenS30_EndorsementAwarded

```
void ServerCallback_HalloweenS30_EndorsementAwarded( int endorsementID )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ServerCallback_Instagib_ClearDeathUI"></a>
### ServerCallback_Instagib_ClearDeathUI

```
void ServerCallback_Instagib_ClearDeathUI(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/cl_gamemode_instagib.nut`

<a id="ServerCallback_Instagib_RespawnUI"></a>
### ServerCallback_Instagib_RespawnUI

```
void ServerCallback_Instagib_RespawnUI( int seconds )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/cl_gamemode_instagib.nut`

<a id="ServerCallback_Instagib_Score"></a>
### ServerCallback_Instagib_Score

```
void ServerCallback_Instagib_Score( int kills, int deaths )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/cl_gamemode_instagib.nut`

<a id="ServerCallback_LoadoutSelection_FinishedProcessingClickEvent"></a>
### ServerCallback_LoadoutSelection_FinishedProcessingClickEvent

```
void ServerCallback_LoadoutSelection_FinishedProcessingClickEvent(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="ServerCallback_LoadoutSelection_RefreshUILoadoutInfo"></a>
### ServerCallback_LoadoutSelection_RefreshUILoadoutInfo

```
void ServerCallback_LoadoutSelection_RefreshUILoadoutInfo(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="ServerCallback_LoadoutSelection_RepopulateLoadouts"></a>
### ServerCallback_LoadoutSelection_RepopulateLoadouts

```
void ServerCallback_LoadoutSelection_RepopulateLoadouts(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="ServerCallback_LoadoutSelection_UpdateLoadoutInfo"></a>
### ServerCallback_LoadoutSelection_UpdateLoadoutInfo

```
void ServerCallback_LoadoutSelection_UpdateLoadoutInfo( int loadoutIndex, int weapon0ScopePref, int weapon1ScopePref )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="ServerCallback_LoadoutSelection_UpdateSelectedLoadoutInfo"></a>
### ServerCallback_LoadoutSelection_UpdateSelectedLoadoutInfo

```
void ServerCallback_LoadoutSelection_UpdateSelectedLoadoutInfo( int selectedLoadout )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="ServerCallback_MatchEndAnnouncement"></a>
### ServerCallback_MatchEndAnnouncement

```
void ServerCallback_MatchEndAnnouncement( int winningTeam, int placement )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_NessyMessage"></a>
### ServerCallback_NessyMessage

```
void ServerCallback_NessyMessage( int state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_ObjectiveRace_EndHUD"></a>
### ServerCallback_ObjectiveRace_EndHUD

```
void ServerCallback_ObjectiveRace_EndHUD( int objectiveType )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ServerCallback_ObjectiveRace_StartHUD"></a>
### ServerCallback_ObjectiveRace_StartHUD

```
void ServerCallback_ObjectiveRace_StartHUD( int objectiveType )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_objective_race_common.nut`

<a id="ServerCallback_OnlyUp_Event"></a>
### ServerCallback_OnlyUp_Event

```
void ServerCallback_OnlyUp_Event( int kind, int value )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/cl_onlyup.nut`

<a id="ServerCallback_OnlyUp_Panel"></a>
### ServerCallback_OnlyUp_Panel

```
void ServerCallback_OnlyUp_Panel( vector origin, bool show )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/cl_onlyup.nut`

<a id="ServerCallback_OnlyUp_Stats"></a>
### ServerCallback_OnlyUp_Stats

```
void ServerCallback_OnlyUp_Stats( int bestMeters, int falls, int seed )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_onlyup/cl_onlyup.nut`

<a id="ServerCallback_PlayerBootsOnGround"></a>
### ServerCallback_PlayerBootsOnGround

```
void ServerCallback_PlayerBootsOnGround(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_PlayMatchEndMusic_Control"></a>
### ServerCallback_PlayMatchEndMusic_Control

```
void ServerCallback_PlayMatchEndMusic_Control( int victoryCondition )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_PlayPodiumMusic"></a>
### ServerCallback_PlayPodiumMusic

```
void ServerCallback_PlayPodiumMusic(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="ServerCallback_PromptMarkMyLastDeathbox"></a>
### ServerCallback_PromptMarkMyLastDeathbox

```
void ServerCallback_PromptMarkMyLastDeathbox(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_PromptRespawnThanks"></a>
### ServerCallback_PromptRespawnThanks

```
void ServerCallback_PromptRespawnThanks(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_PromptSayGetOnTheDropship"></a>
### ServerCallback_PromptSayGetOnTheDropship

```
void ServerCallback_PromptSayGetOnTheDropship(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_PromptSayThanks"></a>
### ServerCallback_PromptSayThanks

```
void ServerCallback_PromptSayThanks( entity playerBeingAddressed )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_PromptSayThanksRevive"></a>
### ServerCallback_PromptSayThanksRevive

```
void ServerCallback_PromptSayThanksRevive( entity playerBeingAddressed )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_PromptTaunt"></a>
### ServerCallback_PromptTaunt

```
void ServerCallback_PromptTaunt(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_RefreshInventoryAndDpadInfo"></a>
### ServerCallback_RefreshInventoryAndDpadInfo

```
void ServerCallback_RefreshInventoryAndDpadInfo(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_RefreshInventoryAndWeaponInfo"></a>
### ServerCallback_RefreshInventoryAndWeaponInfo

```
void ServerCallback_RefreshInventoryAndWeaponInfo(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_RefreshMenu"></a>
### ServerCallback_RefreshMenu

```
void ServerCallback_RefreshMenu(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="ServerCallback_SendScoreboardToClient"></a>
### ServerCallback_SendScoreboardToClient

```
void ServerCallback_SendScoreboardToClient( int a, int b, int c, float d, int e, int f )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

<a id="ServerCallback_SetRespawnOverlay"></a>
### ServerCallback_SetRespawnOverlay

```
void ServerCallback_SetRespawnOverlay(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="ServerCallback_SpawnOrModifyClientSideDynamicLight"></a>
### ServerCallback_SpawnOrModifyClientSideDynamicLight

```
void ServerCallback_SpawnOrModifyClientSideDynamicLight( vector origin, vector angles, int colorIdx, int radius, float intensity, int lightId )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`
- Waiting-room fill lights. colorIdx: 0 white, 1 warm. lightId is a stable slot.

<a id="ServerCallback_Strikeout_SetDeathScreenCallbacks"></a>
### ServerCallback_Strikeout_SetDeathScreenCallbacks

```
void ServerCallback_Strikeout_SetDeathScreenCallbacks(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="ServerCallback_SUR_PingMinimap"></a>
### ServerCallback_SUR_PingMinimap

```
void ServerCallback_SUR_PingMinimap( vector origin, float duration, float spreadRadius, float ringRadius, int colorID, float frequency, float frequencyVariation, int ePingMapIcon )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_SurvivalHint"></a>
### ServerCallback_SurvivalHint

```
void ServerCallback_SurvivalHint( int hintType )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerCallback_TreasureHunt_DisplayMessageToClient"></a>
### ServerCallback_TreasureHunt_DisplayMessageToClient

```
void ServerCallback_TreasureHunt_DisplayMessageToClient( int messageID, int pointsValue )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_treasure_hunt.nut`

<a id="ServerCallback_UpdateWeaponPreviews"></a>
### ServerCallback_UpdateWeaponPreviews

```
void ServerCallback_UpdateWeaponPreviews( int currentWeaponNumber, int weapon0Index, int weapon0Number, int weapon1Index, int weapon1Number )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_gun_game.nut`

<a id="ServerToClient_ClockUp_Cyberform_OnPlayerConnectionRestored"></a>
### ServerToClient_ClockUp_Cyberform_OnPlayerConnectionRestored

```
void ServerToClient_ClockUp_Cyberform_OnPlayerConnectionRestored(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ServerToClient_ClockUp_Cyberform_SetCyberformActiveState"></a>
### ServerToClient_ClockUp_Cyberform_SetCyberformActiveState

```
void ServerToClient_ClockUp_Cyberform_SetCyberformActiveState( bool cyberformIsActive )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="ServerToClient_GoldenHorse_MarkAllLootTicks"></a>
### ServerToClient_GoldenHorse_MarkAllLootTicks

```
void ServerToClient_GoldenHorse_MarkAllLootTicks(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="ServerToClient_GoldenHorse_RegisterLootTick"></a>
### ServerToClient_GoldenHorse_RegisterLootTick

```
void ServerToClient_GoldenHorse_RegisterLootTick( entity tick )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_golden_horse.nut`

<a id="ServertoClient_HardcoreHideRui"></a>
### ServertoClient_HardcoreHideRui

```
void ServertoClient_HardcoreHideRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_hardcore.gnut`

<a id="ServertoClient_RespawnsDisabledAnnouncement"></a>
### ServertoClient_RespawnsDisabledAnnouncement

```
void ServertoClient_RespawnsDisabledAnnouncement(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="ServerToClient_SnapBack_Showdown_SetIsPerfectFinish"></a>
### ServerToClient_SnapBack_Showdown_SetIsPerfectFinish

```
void ServerToClient_SnapBack_Showdown_SetIsPerfectFinish(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="ServerToClient_SnapBack_Showdown_StartedAnnouncement"></a>
### ServerToClient_SnapBack_Showdown_StartedAnnouncement

```
void ServerToClient_SnapBack_Showdown_StartedAnnouncement(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="ServerToClient_SnapBack_Showdown_WarningAnnouncement"></a>
### ServerToClient_SnapBack_Showdown_WarningAnnouncement

```
void ServerToClient_SnapBack_Showdown_WarningAnnouncement(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="ServerToClient_SnapbackFighterPrematchSelect_Close"></a>
### ServerToClient_SnapbackFighterPrematchSelect_Close

```
void ServerToClient_SnapbackFighterPrematchSelect_Close(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="ServerToClient_SnapbackFighterPrematchSelect_Open"></a>
### ServerToClient_SnapbackFighterPrematchSelect_Open

```
void ServerToClient_SnapbackFighterPrematchSelect_Open( float selectEndTime )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="ServerToClient_SnapbackFighterPrematchSelect_TeammateHover"></a>
### ServerToClient_SnapbackFighterPrematchSelect_TeammateHover

```
void ServerToClient_SnapbackFighterPrematchSelect_TeammateHover( int playerSlotIndex, int fighterIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="ServerToClient_SnapbackFighterPrematchSelect_TeammatePicked"></a>
### ServerToClient_SnapbackFighterPrematchSelect_TeammatePicked

```
void ServerToClient_SnapbackFighterPrematchSelect_TeammatePicked( int playerSlotIndex, int fighterIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="ServertoClient_SquadElimationAnnouncement"></a>
### ServertoClient_SquadElimationAnnouncement

```
void ServertoClient_SquadElimationAnnouncement( int diceRoll )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="ServerToClient_SquadEliminated"></a>
### ServerToClient_SquadEliminated

```
void ServerToClient_SquadEliminated( int eliminatedTeam )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="ServerToClient_Unhinged_SetSummaryScreen"></a>
### ServerToClient_Unhinged_SetSummaryScreen

```
void ServerToClient_Unhinged_SetSummaryScreen(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="ServertoClient_UpdateStrikeoutRui"></a>
### ServertoClient_UpdateStrikeoutRui

```
void ServertoClient_UpdateStrikeoutRui( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="ServerToClient_Valentines_Stop1pVFX"></a>
### ServerToClient_Valentines_Stop1pVFX

```
void ServerToClient_Valentines_Stop1pVFX(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="ServerToClient_WinterExpress_CameraLerpFromStationToHoverTank"></a>
### ServerToClient_WinterExpress_CameraLerpFromStationToHoverTank

```
void ServerToClient_WinterExpress_CameraLerpFromStationToHoverTank( entity player, entity stationNode, entity hoverTankMover, entity trainMover )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_DeregisterModeButtonPressedCallbacks"></a>
### ServerToClient_WinterExpress_DeregisterModeButtonPressedCallbacks

```
void ServerToClient_WinterExpress_DeregisterModeButtonPressedCallbacks(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_GameStartAnnouncement"></a>
### ServerToClient_WinterExpress_GameStartAnnouncement

```
void ServerToClient_WinterExpress_GameStartAnnouncement(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_ObjectiveStateChanged"></a>
### ServerToClient_WinterExpress_ObjectiveStateChanged

```
void ServerToClient_WinterExpress_ObjectiveStateChanged( int newState, int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_ObserverModeSetToTrain"></a>
### ServerToClient_WinterExpress_ObserverModeSetToTrain

```
void ServerToClient_WinterExpress_ObserverModeSetToTrain(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_RespawnAnnouncement"></a>
### ServerToClient_WinterExpress_RespawnAnnouncement

```
void ServerToClient_WinterExpress_RespawnAnnouncement(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_RoundEnded"></a>
### ServerToClient_WinterExpress_RoundEnded

```
void ServerToClient_WinterExpress_RoundEnded( int endCondition, int winningTeam )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_SquadEliminationStateChanged"></a>
### ServerToClient_WinterExpress_SquadEliminationStateChanged

```
void ServerToClient_WinterExpress_SquadEliminationStateChanged( int team, bool eliminationState )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_SquadOnObjectiveStateChanged"></a>
### ServerToClient_WinterExpress_SquadOnObjectiveStateChanged

```
void ServerToClient_WinterExpress_SquadOnObjectiveStateChanged( int team, bool isOnObjective )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_UpdateCurrentLoadoutHUD"></a>
### ServerToClient_WinterExpress_UpdateCurrentLoadoutHUD

```
void ServerToClient_WinterExpress_UpdateCurrentLoadoutHUD(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_UpdateOpenMenuButtonCallbacks_Gameplay"></a>
### ServerToClient_WinterExpress_UpdateOpenMenuButtonCallbacks_Gameplay

```
void ServerToClient_WinterExpress_UpdateOpenMenuButtonCallbacks_Gameplay( bool isLegendSelectAvailable )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClient_WinterExpress_WinnerDetermined"></a>
### ServerToClient_WinterExpress_WinnerDetermined

```
void ServerToClient_WinterExpress_WinnerDetermined( int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="ServerToClientCallback_PlayMatchEndMusic"></a>
### ServerToClientCallback_PlayMatchEndMusic

```
void ServerToClientCallback_PlayMatchEndMusic( bool winningTeamPlayer )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_snapback.gnut`

<a id="SetAfkToRest"></a>
### SetAfkToRest

```
void SetAfkToRest( bool setting )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="SetBeingReusedAnimationThread"></a>
### SetBeingReusedAnimationThread

```
void SetBeingReusedAnimationThread( entity player, float animDuration )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetChampionScreenRuiAsset"></a>
### SetChampionScreenRuiAsset

```
void SetChampionScreenRuiAsset( asset ruiAsset )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetChampionScreenRuiAssetExtraFunc"></a>
### SetChampionScreenRuiAssetExtraFunc

```
void SetChampionScreenRuiAssetExtraFunc( void functionref( var ) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetChampionScreenSound"></a>
### SetChampionScreenSound

```
void SetChampionScreenSound( string alias )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetChampionShowingState"></a>
### SetChampionShowingState

```
void SetChampionShowingState( bool setting, float newTime = -1.0 )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="SetCustomGadgetUseDefaultUI"></a>
### SetCustomGadgetUseDefaultUI

```
void SetCustomGadgetUseDefaultUI( bool enable )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetCustomPlayerInfoCharacterIcon"></a>
### SetCustomPlayerInfoCharacterIcon

```
void SetCustomPlayerInfoCharacterIcon( entity player, asset customIcon )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetCustomPlayerInfoColor"></a>
### SetCustomPlayerInfoColor

```
void SetCustomPlayerInfoColor( entity player, vector characterColor )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetCustomPlayerInfoOvershieldChargingState"></a>
### SetCustomPlayerInfoOvershieldChargingState

```
void SetCustomPlayerInfoOvershieldChargingState( entity player, bool state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetCustomPlayerInfoShadowFormState"></a>
### SetCustomPlayerInfoShadowFormState

```
void SetCustomPlayerInfoShadowFormState( entity player, bool state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetCustomPlayerInfoTreatment"></a>
### SetCustomPlayerInfoTreatment

```
void SetCustomPlayerInfoTreatment( entity player, asset treatmentImage )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetEvoArmorModifier"></a>
### SetEvoArmorModifier

```
void SetEvoArmorModifier( float modifier, asset image )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetFrontline"></a>
### SetFrontline

```
void SetFrontline( vector origin, vector combatDir, float width = 2048.0 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_frontline.gnut`

<a id="SetGamestateCountdown"></a>
### SetGamestateCountdown

```
void SetGamestateCountdown( float goalTime, asset altIcon, string altIconText, vector altColor = <1, 1, 1> )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetGamestateCountdownClear"></a>
### SetGamestateCountdownClear

```
void SetGamestateCountdownClear(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetHostInventoryAttachments"></a>
### SetHostInventoryAttachments

```
void SetHostInventoryAttachments(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="SetIsUsedBoolForRealmSlot"></a>
### SetIsUsedBoolForRealmSlot

```
void SetIsUsedBoolForRealmSlot( int realmID, bool usedState )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="SetNextCircleDisplayCustomClear"></a>
### SetNextCircleDisplayCustomClear

```
void SetNextCircleDisplayCustomClear(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetNextCircleDisplayCustomClosing"></a>
### SetNextCircleDisplayCustomClosing

```
void SetNextCircleDisplayCustomClosing( float circleCloseTime, string prompt, vector altColor = <1, 1, 1> )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetNextCircleDisplayCustomStarting"></a>
### SetNextCircleDisplayCustomStarting

```
void SetNextCircleDisplayCustomStarting( float circleStartTime, asset altIcon, string altIconText, vector altColor = <1, 1, 1> )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetPlayerCustomModel"></a>
### SetPlayerCustomModel

```
void SetPlayerCustomModel( entity player, int index )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`
- Custom pilot models for legend indices past the stock roster (FSDM port).

<a id="SetPlayerIntroDropSettings"></a>
### SetPlayerIntroDropSettings

```
void SetPlayerIntroDropSettings( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SetPlayerTeleportFunctionOverride"></a>
### SetPlayerTeleportFunctionOverride

```
void SetPlayerTeleportFunctionOverride( void functionref( entity player, vector mapPos2D ) func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SetPreVictoryScreenCallback"></a>
### SetPreVictoryScreenCallback

```
void SetPreVictoryScreenCallback( void functionref(bool) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="setSbmmSetting"></a>
### setSbmmSetting

```
bool setSbmmSetting( string setting, float value )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`

<a id="SetScoreboardShowingState"></a>
### SetScoreboardShowingState

```
void SetScoreboardShowingState( bool showing )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="SetShow1v1Scoreboard"></a>
### SetShow1v1Scoreboard

```
void SetShow1v1Scoreboard( string show )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="SetShowWaitingMsg"></a>
### SetShowWaitingMsg

```
void SetShowWaitingMsg( entity player, bool value )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="SetSquadDataToLocalTeam"></a>
### SetSquadDataToLocalTeam

```
void SetSquadDataToLocalTeam(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetSquadMuteState"></a>
### SetSquadMuteState

```
void SetSquadMuteState( bool isSquadMuted )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetStartNewGameBool"></a>
### SetStartNewGameBool

```
void SetStartNewGameBool( bool value )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="SetSummaryDataDisplayStringsCallback"></a>
### SetSummaryDataDisplayStringsCallback

```
void SetSummaryDataDisplayStringsCallback( void functionref( SquadSummaryPlayerData ) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetTdmStateToInProgress"></a>
### SetTdmStateToInProgress

```
void SetTdmStateToInProgress(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="SetTdmStateToNextRound"></a>
### SetTdmStateToNextRound

```
void SetTdmStateToNextRound(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="SetupSurvivalLoot_HalloweenWildcards_UI"></a>
### SetupSurvivalLoot_HalloweenWildcards_UI

```
void SetupSurvivalLoot_HalloweenWildcards_UI(  )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SetupVictoryPodium"></a>
### SetupVictoryPodium

```
void SetupVictoryPodium(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="SetVictoryScreenTeamName"></a>
### SetVictoryScreenTeamName

```
void SetVictoryScreenTeamName( string teamName )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetVictorySequenceEffectPackage"></a>
### SetVictorySequenceEffectPackage

```
void SetVictorySequenceEffectPackage( vector position, vector angles, asset effect, string effectAudioEventName = "", string summaryAudioEventName = "", bool endMatchOnly = false )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetVictorySequenceLocation"></a>
### SetVictorySequenceLocation

```
void SetVictorySequenceLocation( vector position, vector angles )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetVictorySequenceLocationFromInfoNode"></a>
### SetVictorySequenceLocationFromInfoNode

```
void SetVictorySequenceLocationFromInfoNode(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SetVictorySequencePlatformModel"></a>
### SetVictorySequencePlatformModel

```
void SetVictorySequencePlatformModel( asset model, vector originOffset, vector modelAngles )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="SetVictorySequenceSunSkyIntensity"></a>
### SetVictorySequenceSunSkyIntensity

```
void SetVictorySequenceSunSkyIntensity( float sunIntensity, float skyIntensity )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Sh_Arenas_ItemRegistrationInit"></a>
### Sh_Arenas_ItemRegistrationInit

```
void Sh_Arenas_ItemRegistrationInit(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="Sh_Gamemode1v1_Init"></a>
### Sh_Gamemode1v1_Init

```
void Sh_Gamemode1v1_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_gamemode_1v1.nut`

<a id="Sh_GamemodeInstagib_Init"></a>
### Sh_GamemodeInstagib_Init

```
void Sh_GamemodeInstagib_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_instagib/sh_gamemode_instagib.nut`

<a id="Sh_GamemodeSurvivalUnhinged_Init"></a>
### Sh_GamemodeSurvivalUnhinged_Init

```
void Sh_GamemodeSurvivalUnhinged_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="Sh_Survival_BattleRush_Init"></a>
### Sh_Survival_BattleRush_Init

```
void Sh_Survival_BattleRush_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_turbo.gnut`

<a id="Sh_Survival_Hardcore_Init"></a>
### Sh_Survival_Hardcore_Init

```
void Sh_Survival_Hardcore_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_hardcore.gnut`

<a id="Sh_Survival_Heatwave_Init"></a>
### Sh_Survival_Heatwave_Init

```
void Sh_Survival_Heatwave_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Sh_Survival_RocketBR_Init"></a>
### Sh_Survival_RocketBR_Init

```
void Sh_Survival_RocketBR_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_rocket_br.gnut`

<a id="Sh_Survival_Solos_Init"></a>
### Sh_Survival_Solos_Init

```
void Sh_Survival_Solos_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_solos.nut`

<a id="Sh_Survival_Strikeout_Init"></a>
### Sh_Survival_Strikeout_Init

```
void Sh_Survival_Strikeout_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Sh_Survival_Strikeout_RegisterNetworking"></a>
### Sh_Survival_Strikeout_RegisterNetworking

```
void Sh_Survival_Strikeout_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="SHADOW_REALM"></a>
### SHADOW_REALM

```
const int SHADOW_REALM = 2
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="ShadowArmy_DisplayMessageForAllPlayers"></a>
### ShadowArmy_DisplayMessageForAllPlayers

```
void ShadowArmy_DisplayMessageForAllPlayers( int messageIndexLivingLegend, int messageIndexShadowLegend, int messageType )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Trigger splash messaging for all players

<a id="ShadowArmy_GenerateSingleRevArmyPlanePath"></a>
### ShadowArmy_GenerateSingleRevArmyPlanePath

```
array< PlanePathData > ShadowArmy_GenerateSingleRevArmyPlanePath( bool beQuick, int unusedInt = 0 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_GetAllianceToPlaneIndexAssignment"></a>
### ShadowArmy_GetAllianceToPlaneIndexAssignment

```
table < int, int > ShadowArmy_GetAllianceToPlaneIndexAssignment( int numPlanes, array < vector > centerPos )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_GetCurrentRank"></a>
### ShadowArmy_GetCurrentRank

```
int ShadowArmy_GetCurrentRank( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_GetEnemySquadPlayersForAllianceIntro"></a>
### ShadowArmy_GetEnemySquadPlayersForAllianceIntro

```
array < entity > ShadowArmy_GetEnemySquadPlayersForAllianceIntro( int alliance )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Get an enemy squad to display on the intro screen for this alliance The flow is character select -> your squad -> enemy squad ( this function gets the squad to display for the enemy squad by passing in the alliance number for the players squad, do NOT pass in the alliance of the enemy squad you want )

<a id="ShadowArmy_GetLegendMatchStartSpawnLocations"></a>
### ShadowArmy_GetLegendMatchStartSpawnLocations

```
array< vector > ShadowArmy_GetLegendMatchStartSpawnLocations( int numSpawnLocations = 1 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Get the location where we want to spawn Legends on match start

<a id="ShadowArmy_GetLegendMatchStartSpawnRadius"></a>
### ShadowArmy_GetLegendMatchStartSpawnRadius

```
float ShadowArmy_GetLegendMatchStartSpawnRadius(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_GetLegendSpawnGroupsNumber"></a>
### ShadowArmy_GetLegendSpawnGroupsNumber

```
int ShadowArmy_GetLegendSpawnGroupsNumber(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Get the number of different groups and spawn locations the legends should be split into

<a id="ShadowArmy_GetNumRevSquadsForMatchStart"></a>
### ShadowArmy_GetNumRevSquadsForMatchStart

```
int ShadowArmy_GetNumRevSquadsForMatchStart(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_GetShouldLegendsSpawnOnGround_MatchStart"></a>
### ShadowArmy_GetShouldLegendsSpawnOnGround_MatchStart

```
bool ShadowArmy_GetShouldLegendsSpawnOnGround_MatchStart(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Should players in the Legend Alliance spawn on the ground for match start

<a id="ShadowArmy_Init"></a>
### ShadowArmy_Init

```
void ShadowArmy_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_IsPlayerInShadowForm"></a>
### ShadowArmy_IsPlayerInShadowForm

```
bool ShadowArmy_IsPlayerInShadowForm( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Return whether the player's current form is a shadow form

<a id="ShadowArmy_IsPlayerOnShadowArmy"></a>
### ShadowArmy_IsPlayerOnShadowArmy

```
bool ShadowArmy_IsPlayerOnShadowArmy( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Return whether the player is on the Shadow Army alliance

<a id="ShadowArmy_IsSquadReallyEliminated"></a>
### ShadowArmy_IsSquadReallyEliminated

```
bool ShadowArmy_IsSquadReallyEliminated( int team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Prevent Survival Logic from ending the match

<a id="SHADOWARMY_LEGEND_ALLIANCE"></a>
### SHADOWARMY_LEGEND_ALLIANCE

```
const int SHADOWARMY_LEGEND_ALLIANCE = ALLIANCE_A
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="SHADOWARMY_LEGEND_SPAWN_FADE_FROM_BLACK_FADE_DURATION"></a>
### SHADOWARMY_LEGEND_SPAWN_FADE_FROM_BLACK_FADE_DURATION

```
const float SHADOWARMY_LEGEND_SPAWN_FADE_FROM_BLACK_FADE_DURATION = 2.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="SHADOWARMY_LEGEND_SPAWN_FADE_FROM_BLACK_HOLD_DURATION"></a>
### SHADOWARMY_LEGEND_SPAWN_FADE_FROM_BLACK_HOLD_DURATION

```
const float SHADOWARMY_LEGEND_SPAWN_FADE_FROM_BLACK_HOLD_DURATION = 1.0
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="SHADOWARMY_LEGEND_START_AREA"></a>
### SHADOWARMY_LEGEND_START_AREA

```
const string SHADOWARMY_LEGEND_START_AREA = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="SHADOWARMY_MAP_EVAC_AREA"></a>
### SHADOWARMY_MAP_EVAC_AREA

```
const string SHADOWARMY_MAP_EVAC_AREA = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_RespawnBeacon_CanBeaconBeUsed"></a>
### ShadowArmy_RespawnBeacon_CanBeaconBeUsed

```
bool ShadowArmy_RespawnBeacon_CanBeaconBeUsed( entity beacon )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/shadow_army_respawn_beacon.nut`
- Get whether the state of this beacon allows for an interaction

<a id="ShadowArmy_RespawnBeacon_CanBeaconBeUsedByPlayer"></a>
### ShadowArmy_RespawnBeacon_CanBeaconBeUsedByPlayer

```
bool ShadowArmy_RespawnBeacon_CanBeaconBeUsedByPlayer( entity player, entity beacon )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/shadow_army_respawn_beacon.nut`
- Can this beacon be used by this player

<a id="ShadowArmy_RespawnBeacon_GetLegendsWaitingToRespawnCount"></a>
### ShadowArmy_RespawnBeacon_GetLegendsWaitingToRespawnCount

```
int ShadowArmy_RespawnBeacon_GetLegendsWaitingToRespawnCount(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/shadow_army_respawn_beacon.nut`
- Return the number of Legends waiting to respawn

<a id="ShadowArmy_RespawnBeacon_Init"></a>
### ShadowArmy_RespawnBeacon_Init

```
void ShadowArmy_RespawnBeacon_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/shadow_army_respawn_beacon.nut`

<a id="ShadowArmy_RespawnBeacon_PingRespawnBeaconOnDelay_Thread"></a>
### ShadowArmy_RespawnBeacon_PingRespawnBeaconOnDelay_Thread

```
void ShadowArmy_RespawnBeacon_PingRespawnBeaconOnDelay_Thread( int victimTeam, bool isAlliancePing )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/shadow_army_respawn_beacon.nut`

<a id="SHADOWARMY_REVENANT_ALLIANCE"></a>
### SHADOWARMY_REVENANT_ALLIANCE

```
const int SHADOWARMY_REVENANT_ALLIANCE = ALLIANCE_B
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_SetupRevenantDropship"></a>
### ShadowArmy_SetupRevenantDropship

```
void ShadowArmy_SetupRevenantDropship( entity dropship )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShadowArmy_ShouldEnterBleedout"></a>
### ShadowArmy_ShouldEnterBleedout

```
bool ShadowArmy_ShouldEnterBleedout( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- Return whether the player should enter a bleedout state

<a id="ShadowArmy_StorePlayersOriginalCharacterSelection"></a>
### ShadowArmy_StorePlayersOriginalCharacterSelection

```
void ShadowArmy_StorePlayersOriginalCharacterSelection( entity player, ItemFlavor forcedCharacter )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`
- We force players to use Rev on the Rev Alliance. Try to store the players previously selected character so we can switch them back to it before going back to the lobby

<a id="SHADOWARMY_VICTORY_FLAGS_EVAC"></a>
### SHADOWARMY_VICTORY_FLAGS_EVAC

```
const int SHADOWARMY_VICTORY_FLAGS_EVAC = ( 1 << 2 )
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_army.nut`

<a id="ShArenas_RegisterNetworking"></a>
### ShArenas_RegisterNetworking

```
void ShArenas_RegisterNetworking(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ShArenasBuy_RegisterNetworkingV2"></a>
### ShArenasBuy_RegisterNetworkingV2

```
void ShArenasBuy_RegisterNetworkingV2(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="ShArenasPostRoundSummary_Init"></a>
### ShArenasPostRoundSummary_Init

```
void ShArenasPostRoundSummary_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_post_round_summary.nut`

<a id="SHEEN_SELECTION_COLOR_BEASTS"></a>
### SHEEN_SELECTION_COLOR_BEASTS

```
const vector SHEEN_SELECTION_COLOR_BEASTS = <0.26, 0.978, 0.692>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="SHEEN_SELECTION_COLOR_DEMONS"></a>
### SHEEN_SELECTION_COLOR_DEMONS

```
const vector SHEEN_SELECTION_COLOR_DEMONS = <1.0, 0.298, 0.141>
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_variant_uh_halloween_s30.gnut`

<a id="ShGamemodeArenas_Init"></a>
### ShGamemodeArenas_Init

```
void ShGamemodeArenas_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_gamemode_arenas.nut`

<a id="ShGamemodeArenasBuySystemV2_Init"></a>
### ShGamemodeArenasBuySystemV2_Init

```
void ShGamemodeArenasBuySystemV2_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/arenas/sh_arenas_buy_system.nut`

<a id="ShGameModeExplore_GetPlanePassNumber"></a>
### ShGameModeExplore_GetPlanePassNumber

```
int ShGameModeExplore_GetPlanePassNumber(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_explore.nut`

<a id="ShGameModeExplore_Init"></a>
### ShGameModeExplore_Init

```
void ShGameModeExplore_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_explore.nut`

<a id="ShGameModeExplore_ServerCallbackAnnouncementSplash"></a>
### ShGameModeExplore_ServerCallbackAnnouncementSplash

```
void ShGameModeExplore_ServerCallbackAnnouncementSplash( int messageIndex, int currentPass )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_explore.nut`

<a id="ShGameModeExplore_ServerCallbackClearAnnouncement"></a>
### ShGameModeExplore_ServerCallbackClearAnnouncement

```
void ShGameModeExplore_ServerCallbackClearAnnouncement(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_explore.nut`

<a id="ShGameModeExplore_SpawnExitPlane"></a>
### ShGameModeExplore_SpawnExitPlane

```
void ShGameModeExplore_SpawnExitPlane(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_explore.nut`

<a id="ShGameModeExplore_UpdateDeathfieldUI"></a>
### ShGameModeExplore_UpdateDeathfieldUI

```
void ShGameModeExplore_UpdateDeathfieldUI(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_explore.nut`

<a id="ShGameModeShadowRoyale_Init"></a>
### ShGameModeShadowRoyale_Init

```
void ShGameModeShadowRoyale_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_shadow_royale.nut`
- SHARED

<a id="ShouldDoBleedout"></a>
### ShouldDoBleedout

```
bool ShouldDoBleedout( entity damagedEnt )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="ShowChampionVictoryScreen"></a>
### ShowChampionVictoryScreen

```
void ShowChampionVictoryScreen( int winningTeam, int placement )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SIG_CLOCKUP_CYBERFORM_TRANSFORM"></a>
### SIG_CLOCKUP_CYBERFORM_TRANSFORM

```
const string SIG_CLOCKUP_CYBERFORM_TRANSFORM = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_clockup_cyberform.gnut`

<a id="SIGNAL_DVS_TRACKING_STOP"></a>
### SIGNAL_DVS_TRACKING_STOP

```
const string SIGNAL_DVS_TRACKING_STOP = " "
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_utility.gnut`

<a id="SnapBack_DestructibleVehicle_Init"></a>
### SnapBack_DestructibleVehicle_Init

```
void SnapBack_DestructibleVehicle_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_destructible_vehicle.gnut`

<a id="SnapBack_DestructibleVehicle_IsEnabled"></a>
### SnapBack_DestructibleVehicle_IsEnabled

```
bool SnapBack_DestructibleVehicle_IsEnabled(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_destructible_vehicle.gnut`

<a id="SnapBack_DestructibleVehiclePinged"></a>
### SnapBack_DestructibleVehiclePinged

```
void SnapBack_DestructibleVehiclePinged( entity prop, entity wp )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_destructible_vehicle.gnut`

<a id="SnapBack_Showdown_GetPerfectFinishSoundItem"></a>
### SnapBack_Showdown_GetPerfectFinishSoundItem

```
VictorySoundItem SnapBack_Showdown_GetPerfectFinishSoundItem(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="SnapBack_Showdown_Init"></a>
### SnapBack_Showdown_Init

```
void SnapBack_Showdown_Init(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="SnapBack_Showdown_IsEnabled"></a>
### SnapBack_Showdown_IsEnabled

```
bool SnapBack_Showdown_IsEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="SnapBack_Showdown_IsPerfectFinish"></a>
### SnapBack_Showdown_IsPerfectFinish

```
bool SnapBack_Showdown_IsPerfectFinish(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="SnapBack_Showdown_IsShowdownActive"></a>
### SnapBack_Showdown_IsShowdownActive

```
bool SnapBack_Showdown_IsShowdownActive(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

<a id="SnapbackFighterPrematchSelect_GetAutoSelectDuration"></a>
### SnapbackFighterPrematchSelect_GetAutoSelectDuration

```
float SnapbackFighterPrematchSelect_GetAutoSelectDuration(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="SnapbackFighterPrematchSelect_GetDuration"></a>
### SnapbackFighterPrematchSelect_GetDuration

```
float SnapbackFighterPrematchSelect_GetDuration(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="SnapbackFighterPrematchSelect_Init"></a>
### SnapbackFighterPrematchSelect_Init

```
void SnapbackFighterPrematchSelect_Init(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="SnapbackFighterPrematchSelect_IsEnabled"></a>
### SnapbackFighterPrematchSelect_IsEnabled

```
bool SnapbackFighterPrematchSelect_IsEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="SnapbackFighterPrematchSelect_IsScreenActive"></a>
### SnapbackFighterPrematchSelect_IsScreenActive

```
bool SnapbackFighterPrematchSelect_IsScreenActive(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="SnapBackShowdownData"></a>
### SnapBackShowdownData

```
struct SnapBackShowdownData
```
- kind script; VM CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/sh_snapback_showdown.gnut`

```
int playersRevived = 0
int playersRespawned = 0
```

<a id="SpawnData"></a>
### SpawnData

```
struct SpawnData
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

```
LocPair spawn
string info
int id = -1
```

<a id="SpawnOITCRoom"></a>
### SpawnOITCRoom

```
void SpawnOITCRoom( vector startingorg = <0,0,0> )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_oitc_room.nut`

<a id="SpawnSystem_CheckSpawn"></a>
### SpawnSystem_CheckSpawn

```
bool SpawnSystem_CheckSpawn( vector origin, vector mins = <0, 0, 0>, vector maxs = <0, 0, 0> )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`
- A generated spot is usable only if a standing player hull fits there AND there is floor under it. Without both tests a synthetic ring drops players into walls, props and open air on any map whose waiting room was never surveyed.

<a id="SpawnSystem_CreateLocPairObject"></a>
### SpawnSystem_CreateLocPairObject

```
LocPairData SpawnSystem_CreateLocPairObject( array<LocPair> spawns, bool bOverrideSpawns = false, LocPair ornull waitingRoom = null, LocPair ornull panels = null, array<table> ornull propertiesOrNull = null )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_CreateSpawnObject"></a>
### SpawnSystem_CreateSpawnObject

```
SpawnData SpawnSystem_CreateSpawnObject( LocPair spawn, string info, int id = -1 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_CreateSpawnObjectArray"></a>
### SpawnSystem_CreateSpawnObjectArray

```
array<SpawnData> SpawnSystem_CreateSpawnObjectArray( array<LocPair> spawns, array<table> ornull propertiesOrNull = null, int coreSpawnsLen = -1 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_FindBaseMapForPak"></a>
### SpawnSystem_FindBaseMapForPak

```
string SpawnSystem_FindBaseMapForPak( string mapName )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_GenerateRandomSpawns"></a>
### SpawnSystem_GenerateRandomSpawns

```
array<LocPair> SpawnSystem_GenerateRandomSpawns( vector origin, vector angles, float radius, float radiusScalar = 1.0, int amount = 10 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_GetCurrentSpawnAsset"></a>
### SpawnSystem_GetCurrentSpawnAsset

```
asset SpawnSystem_GetCurrentSpawnAsset(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_GetCurrentSpawnSet"></a>
### SpawnSystem_GetCurrentSpawnSet

```
string SpawnSystem_GetCurrentSpawnSet(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_GetPakInfoForKey"></a>
### SpawnSystem_GetPakInfoForKey

```
string SpawnSystem_GetPakInfoForKey( string key )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_Init"></a>
### SpawnSystem_Init

```
void SpawnSystem_Init(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_InitGamemodeOptions"></a>
### SpawnSystem_InitGamemodeOptions

```
void SpawnSystem_InitGamemodeOptions(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_ReturnAllSpawnLocations"></a>
### SpawnSystem_ReturnAllSpawnLocations

```
array<SpawnData> SpawnSystem_ReturnAllSpawnLocations( string mapName = "", table<string, bool> options = {} )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SetCustomPak"></a>
### SpawnSystem_SetCustomPak

```
bool SpawnSystem_SetCustomPak( string custom_rpak )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SetCustomPlaylist"></a>
### SpawnSystem_SetCustomPlaylist

```
void SpawnSystem_SetCustomPlaylist( string playlistref )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SetMetaDataHandler"></a>
### SpawnSystem_SetMetaDataHandler

```
void SpawnSystem_SetMetaDataHandler( void functionref( SpawnData ) processFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SetOffset"></a>
### SpawnSystem_SetOffset

```
void SpawnSystem_SetOffset( LocPair offset )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SetPanelLocation"></a>
### SpawnSystem_SetPanelLocation

```
void SpawnSystem_SetPanelLocation( vector origin, vector angles )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SetPreferredPak"></a>
### SpawnSystem_SetPreferredPak

```
void SpawnSystem_SetPreferredPak( int preference )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SetRunCallbacks"></a>
### SpawnSystem_SetRunCallbacks

```
void SpawnSystem_SetRunCallbacks( bool setting )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SetValidateSpawnsOnLoad"></a>
### SpawnSystem_SetValidateSpawnsOnLoad

```
void SpawnSystem_SetValidateSpawnsOnLoad( bool setting )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_SortSpawnsByMetaData"></a>
### SpawnSystem_SortSpawnsByMetaData

```
table<string, array<SpawnData> > SpawnSystem_SortSpawnsByMetaData( array<SpawnData> spawns )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="SpawnSystem_UseNavMeshCorrection"></a>
### SpawnSystem_UseNavMeshCorrection

```
void SpawnSystem_UseNavMeshCorrection( bool setting )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/global/_gamemode_spawn_system.nut`

<a id="sqerror"></a>
### sqerror

```
void sqerror( string msg )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="sqprint"></a>
### sqprint

```
void sqprint( string msg )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="SquadLeader_UpdateAllUnitFramesRui"></a>
### SquadLeader_UpdateAllUnitFramesRui

```
void SquadLeader_UpdateAllUnitFramesRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SquadLeader_UpdateUnitFrameRui"></a>
### SquadLeader_UpdateUnitFrameRui

```
void SquadLeader_UpdateUnitFrameRui( entity player, var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SquadSummaryData"></a>
### SquadSummaryData

```
struct SquadSummaryData
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

```
array<SquadSummaryPlayerData> playerData
int squadPlacement = -1
int gameResultFlags = 0
int gameScoreFlags = 0
```

<a id="SquadSummaryPlayerData"></a>
### SquadSummaryPlayerData

```
struct SquadSummaryPlayerData
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

```
int eHandle
int kills
int assists
int knockdowns
int damageDealt
int survivalTime
int revivesGiven
int respawnsGiven
entity victoryScreenCharacterModel
array< SummaryDisplayData > modeSpecificSummaryData
table <int, int > modeMetaDataKeys
bool summary3IsTime
```

<a id="SquadTag_Destroy"></a>
### SquadTag_Destroy

```
void SquadTag_Destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SquadTag_GetOrCreateRui"></a>
### SquadTag_GetOrCreateRui

```
var SquadTag_GetOrCreateRui(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SquadTag_SetRuiArgs"></a>
### SquadTag_SetRuiArgs

```
void SquadTag_SetRuiArgs(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SquadTag_SetVisibility"></a>
### SquadTag_SetVisibility

```
void SquadTag_SetVisibility( bool isVisible )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="sqwarning"></a>
### sqwarning

```
void sqwarning( string msg )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="StartIBMMGracePeriodTimer"></a>
### StartIBMMGracePeriodTimer

```
void StartIBMMGracePeriodTimer( entity player, float gracePeriod )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- Timer that triggers matchmaking when IBMM grace period expires Allows players to match with different input devices after waiting

<a id="StartInputDetectorForPlayer"></a>
### StartInputDetectorForPlayer

```
void StartInputDetectorForPlayer( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_input_detector.nut`

<a id="StartVictimPenaltyTimer"></a>
### StartVictimPenaltyTimer

```
void StartVictimPenaltyTimer( entity player, float penaltyDuration )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- Timer that triggers matchmaking when victim penalty expires Without this, players with penalties would never get matched after penalty expires

<a id="StartWaitingRoomBoundaryMonitor"></a>
### StartWaitingRoomBoundaryMonitor

```
void StartWaitingRoomBoundaryMonitor( LocPair waitingRoomLocation )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`
- Waiting room boundary monitor - checks all non-fighting players every 0.5s Teleports players back if they stray too far from waiting room

<a id="StartWaitingTimeoutTimer"></a>
### StartWaitingTimeoutTimer

```
void StartWaitingTimeoutTimer( entity player, float waitingTime )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- Timer that triggers matchmaking when waiting timeout expires Allows players to match with anyone (ignores SBMM/IBMM) after long wait

<a id="Status_UpdatePlayerUnitFrame"></a>
### Status_UpdatePlayerUnitFrame

```
void Status_UpdatePlayerUnitFrame(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Status_UpdatePlayerUnitFrameRui"></a>
### Status_UpdatePlayerUnitFrameRui

```
void Status_UpdatePlayerUnitFrameRui( entity player, var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Strikeout_DeathScreenUpdate"></a>
### Strikeout_DeathScreenUpdate

```
void Strikeout_DeathScreenUpdate( var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_GetLocalClientPlayerSquadStrikes"></a>
### Strikeout_GetLocalClientPlayerSquadStrikes

```
int Strikeout_GetLocalClientPlayerSquadStrikes(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_GetLocalViewPlayerSquadStrikes"></a>
### Strikeout_GetLocalViewPlayerSquadStrikes

```
int Strikeout_GetLocalViewPlayerSquadStrikes(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_GetMaxSquadStrikes"></a>
### Strikeout_GetMaxSquadStrikes

```
int Strikeout_GetMaxSquadStrikes(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_IsPlayerRespawnDisabled"></a>
### Strikeout_IsPlayerRespawnDisabled

```
bool Strikeout_IsPlayerRespawnDisabled( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_PopulateSummaryDataStrings"></a>
### Strikeout_PopulateSummaryDataStrings

```
void Strikeout_PopulateSummaryDataStrings( SquadSummaryPlayerData data )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_StrikesChanged"></a>
### Strikeout_StrikesChanged

```
void Strikeout_StrikesChanged( entity player, int value )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_UI_GetIsRespawnDisabled"></a>
### Strikeout_UI_GetIsRespawnDisabled

```
bool Strikeout_UI_GetIsRespawnDisabled(  )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_UI_GetLocalClientPlayerSquadStrikes"></a>
### Strikeout_UI_GetLocalClientPlayerSquadStrikes

```
int Strikeout_UI_GetLocalClientPlayerSquadStrikes(  )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_UI_SetIsRespawnDisabled"></a>
### Strikeout_UI_SetIsRespawnDisabled

```
void Strikeout_UI_SetIsRespawnDisabled( bool respawnDisabled )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="Strikeout_UI_SetLocalClientPlayerSquadStrikes"></a>
### Strikeout_UI_SetLocalClientPlayerSquadStrikes

```
void Strikeout_UI_SetLocalClientPlayerSquadStrikes( int strikes )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_strikeout.gnut`

<a id="SUMMARY_DISPLAY_EMPTY_SET"></a>
### SUMMARY_DISPLAY_EMPTY_SET

```
const array< int > SUMMARY_DISPLAY_EMPTY_SET = [ 0, 0, 0, 0, 0, 0, 0 ]
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="SummaryDisplayData"></a>
### SummaryDisplayData

```
struct SummaryDisplayData
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

```
string displayString
int displayValue
```

<a id="Sur_GetPlaneCenterEnt"></a>
### Sur_GetPlaneCenterEnt

```
entity Sur_GetPlaneCenterEnt(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Sur_GetPlaneEnt"></a>
### Sur_GetPlaneEnt

```
entity Sur_GetPlaneEnt( int teamNum = -1 )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Sur_SetPlaneCenterEnt"></a>
### Sur_SetPlaneCenterEnt

```
void Sur_SetPlaneCenterEnt( entity ent )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Sur_SetPlaneEnt"></a>
### Sur_SetPlaneEnt

```
void Sur_SetPlaneEnt( entity ent )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_AbilitiesEnabled"></a>
### Survival_AbilitiesEnabled

```
bool Survival_AbilitiesEnabled(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_AddCallback_IsSquadReallyEliminated"></a>
### Survival_AddCallback_IsSquadReallyEliminated

```
void Survival_AddCallback_IsSquadReallyEliminated( bool functionref(int) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnGameAutoSelectedCharacter"></a>
### Survival_AddCallback_OnGameAutoSelectedCharacter

```
void Survival_AddCallback_OnGameAutoSelectedCharacter( void functionref(entity, ItemFlavor) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerGameSummaryAssist"></a>
### Survival_AddCallback_OnPlayerGameSummaryAssist

```
void Survival_AddCallback_OnPlayerGameSummaryAssist( void functionref(entity, entity, int) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerGameSummaryKill"></a>
### Survival_AddCallback_OnPlayerGameSummaryKill

```
void Survival_AddCallback_OnPlayerGameSummaryKill( void functionref(entity, entity, int) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerGameSummaryKnockdown"></a>
### Survival_AddCallback_OnPlayerGameSummaryKnockdown

```
void Survival_AddCallback_OnPlayerGameSummaryKnockdown( void functionref(entity, entity, int, var) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerGameSummaryKnockdownAssist"></a>
### Survival_AddCallback_OnPlayerGameSummaryKnockdownAssist

```
void Survival_AddCallback_OnPlayerGameSummaryKnockdownAssist( void functionref(entity, entity, int) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerGameSummaryStatChanged"></a>
### Survival_AddCallback_OnPlayerGameSummaryStatChanged

```
void Survival_AddCallback_OnPlayerGameSummaryStatChanged( void functionref(entity, int, int, int) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerHealingEnded"></a>
### Survival_AddCallback_OnPlayerHealingEnded

```
void Survival_AddCallback_OnPlayerHealingEnded( void functionref(entity) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerHealingStarted"></a>
### Survival_AddCallback_OnPlayerHealingStarted

```
void Survival_AddCallback_OnPlayerHealingStarted( void functionref(entity) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerKillDamage"></a>
### Survival_AddCallback_OnPlayerKillDamage

```
void Survival_AddCallback_OnPlayerKillDamage( void functionref(entity, var, int) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerLandedFromDropshipFreefall"></a>
### Survival_AddCallback_OnPlayerLandedFromDropshipFreefall

```
void Survival_AddCallback_OnPlayerLandedFromDropshipFreefall( void functionref(entity) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerLockedInCharacter"></a>
### Survival_AddCallback_OnPlayerLockedInCharacter

```
void Survival_AddCallback_OnPlayerLockedInCharacter( void functionref(entity, ItemFlavor) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnPlayerSetupComplete"></a>
### Survival_AddCallback_OnPlayerSetupComplete

```
void Survival_AddCallback_OnPlayerSetupComplete( void functionref(entity) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AddCallback_OnSquadEliminated"></a>
### Survival_AddCallback_OnSquadEliminated

```
void Survival_AddCallback_OnSquadEliminated( void functionref(int) callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_AirdroppedCarePackagesEnabled"></a>
### Survival_AirdroppedCarePackagesEnabled

```
bool Survival_AirdroppedCarePackagesEnabled(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_CanUseHealthPack"></a>
### Survival_CanUseHealthPack

```
bool Survival_CanUseHealthPack( entity player, int itemType, bool checkInventory = false, bool printReason = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_CharacterSelectEnabled"></a>
### Survival_CharacterSelectEnabled

```
bool Survival_CharacterSelectEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_ClientCombatHudInit"></a>
### Survival_ClientCombatHudInit

```
void Survival_ClientCombatHudInit(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Survival_DamageShouldSlowDownPlayer"></a>
### Survival_DamageShouldSlowDownPlayer

```
bool Survival_DamageShouldSlowDownPlayer( entity player, var damageInfo )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_DEFAULT_TITAN_DEFENSE"></a>
### SURVIVAL_DEFAULT_TITAN_DEFENSE

```
const string SURVIVAL_DEFAULT_TITAN_DEFENSE = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_FiringRange_IsCharacterRespawning"></a>
### Survival_FiringRange_IsCharacterRespawning

```
bool Survival_FiringRange_IsCharacterRespawning(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GenerateSingleRandomPlanePath"></a>
### Survival_GenerateSingleRandomPlanePath

```
array< PlanePathData > Survival_GenerateSingleRandomPlanePath( bool beQuick, int unusedInt = 0 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_GetAirburstHeight"></a>
### SURVIVAL_GetAirburstHeight

```
float SURVIVAL_GetAirburstHeight(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetBodyshotDamageScale"></a>
### Survival_GetBodyshotDamageScale

```
float Survival_GetBodyshotDamageScale(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetCharacterSelectDuration"></a>
### Survival_GetCharacterSelectDuration

```
float Survival_GetCharacterSelectDuration( int pickIndex )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_GetCurrentRank"></a>
### Survival_GetCurrentRank

```
int Survival_GetCurrentRank( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_GetFinalRank"></a>
### Survival_GetFinalRank

```
int Survival_GetFinalRank( int teamIndex )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="SURVIVAL_GetFlightAngleAdjustment"></a>
### SURVIVAL_GetFlightAngleAdjustment

```
float SURVIVAL_GetFlightAngleAdjustment(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetGameResultFlags"></a>
### Survival_GetGameResultFlags

```
int Survival_GetGameResultFlags(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetGameScoreFlags"></a>
### Survival_GetGameScoreFlags

```
int Survival_GetGameScoreFlags(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetHeadshotDamageScale"></a>
### Survival_GetHeadshotDamageScale

```
float Survival_GetHeadshotDamageScale(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetLootTypeForStatString"></a>
### Survival_GetLootTypeForStatString

```
string Survival_GetLootTypeForStatString( LootData data )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_GetMapCenter"></a>
### SURVIVAL_GetMapCenter

```
vector SURVIVAL_GetMapCenter(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetMapFloorZ"></a>
### Survival_GetMapFloorZ

```
float Survival_GetMapFloorZ( vector position )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetMeleeWeaponName"></a>
### Survival_GetMeleeWeaponName

```
string Survival_GetMeleeWeaponName( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetOffhandMeleeWeaponName"></a>
### Survival_GetOffhandMeleeWeaponName

```
string Survival_GetOffhandMeleeWeaponName( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_GetPlaneHeight"></a>
### SURVIVAL_GetPlaneHeight

```
float SURVIVAL_GetPlaneHeight(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetPlaneJumpDelay"></a>
### Survival_GetPlaneJumpDelay

```
float Survival_GetPlaneJumpDelay(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="SURVIVAL_GetPlaneJumpDuration"></a>
### SURVIVAL_GetPlaneJumpDuration

```
float SURVIVAL_GetPlaneJumpDuration(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_GetPlaneJumpEndPos"></a>
### SURVIVAL_GetPlaneJumpEndPos

```
vector SURVIVAL_GetPlaneJumpEndPos(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetPlaneJumpPointOverMap"></a>
### Survival_GetPlaneJumpPointOverMap

```
vector Survival_GetPlaneJumpPointOverMap( vector pathStart, vector pathEnd )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_GetPlaneJumpStartPos"></a>
### SURVIVAL_GetPlaneJumpStartPos

```
vector SURVIVAL_GetPlaneJumpStartPos(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetPlaneLeaveMapDurationMultiplier"></a>
### Survival_GetPlaneLeaveMapDurationMultiplier

```
float Survival_GetPlaneLeaveMapDurationMultiplier(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_GetPlaneMoveSpeed"></a>
### Survival_GetPlaneMoveSpeed

```
float Survival_GetPlaneMoveSpeed(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_GetPlayerData"></a>
### Survival_GetPlayerData

```
SurvivalPlayerData Survival_GetPlayerData( EncodedEHandle playerEncodedEHandle )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetPlayerLastDamageSlowTime"></a>
### Survival_GetPlayerLastDamageSlowTime

```
table< entity, float > Survival_GetPlayerLastDamageSlowTime(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetPlayerRealm"></a>
### Survival_GetPlayerRealm

```
int Survival_GetPlayerRealm( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetPlayerTimeOnGround"></a>
### Survival_GetPlayerTimeOnGround

```
float Survival_GetPlayerTimeOnGround( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_GetSquadColorSrgb"></a>
### Survival_GetSquadColorSrgb

```
vector Survival_GetSquadColorSrgb( int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_HasInitialJumpmaster"></a>
### Survival_HasInitialJumpmaster

```
bool Survival_HasInitialJumpmaster(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_HasPlayerJumpedOutOfPlane"></a>
### Survival_HasPlayerJumpedOutOfPlane

```
bool Survival_HasPlayerJumpedOutOfPlane( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_IsCharacterClassLocked"></a>
### SURVIVAL_IsCharacterClassLocked

```
bool SURVIVAL_IsCharacterClassLocked( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_IsDropshipClampedToRing"></a>
### Survival_IsDropshipClampedToRing

```
bool Survival_IsDropshipClampedToRing(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_IsJumpFromPlaneEnabled"></a>
### Survival_IsJumpFromPlaneEnabled

```
bool Survival_IsJumpFromPlaneEnabled(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_IsPlaneEnabled"></a>
### Survival_IsPlaneEnabled

```
bool Survival_IsPlaneEnabled(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_IsPlayerHealing"></a>
### Survival_IsPlayerHealing

```
bool Survival_IsPlayerHealing( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_IsPlayerSquadEliminated"></a>
### Survival_IsPlayerSquadEliminated

```
bool Survival_IsPlayerSquadEliminated( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_IsUsingPrematchOverview"></a>
### Survival_IsUsingPrematchOverview

```
bool Survival_IsUsingPrematchOverview(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SURVIVAL_LOOT_POD_DOOR_MODEL"></a>
### SURVIVAL_LOOT_POD_DOOR_MODEL

```
const asset SURVIVAL_LOOT_POD_DOOR_MODEL = $" "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_LOOT_POD_MODEL"></a>
### SURVIVAL_LOOT_POD_MODEL

```
const asset SURVIVAL_LOOT_POD_MODEL = $" "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_MAP_GRIDSIZE"></a>
### SURVIVAL_MAP_GRIDSIZE

```
const int SURVIVAL_MAP_GRIDSIZE = 7
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="SURVIVAL_MINIMAP_RING_SCALE"></a>
### SURVIVAL_MINIMAP_RING_SCALE

```
const float SURVIVAL_MINIMAP_RING_SCALE = 65536
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_MinimapPackage_ObjectiveAreaInit"></a>
### Survival_MinimapPackage_ObjectiveAreaInit

```
void Survival_MinimapPackage_ObjectiveAreaInit( entity ent, var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Survival_OnClientConnected"></a>
### Survival_OnClientConnected

```
void Survival_OnClientConnected( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_OnPlayerChangedCharacterClass"></a>
### Survival_OnPlayerChangedCharacterClass

```
void Survival_OnPlayerChangedCharacterClass( EHI playerEHI, ItemFlavor character )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_OnReloadPressed"></a>
### Survival_OnReloadPressed

```
void Survival_OnReloadPressed( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_OnResolution"></a>
### Survival_OnResolution

```
void Survival_OnResolution(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_OverrideGetLivingPlayerCountFunction"></a>
### Survival_OverrideGetLivingPlayerCountFunction

```
void Survival_OverrideGetLivingPlayerCountFunction( int functionref() func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`
- Override the function that returns the number of remaining living players in the match Some modes use different functions for setting this data

<a id="Survival_OverrideGetRemainingSquadsFunction"></a>
### Survival_OverrideGetRemainingSquadsFunction

```
void Survival_OverrideGetRemainingSquadsFunction( int functionref() func )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`
- Override the function that returns the number of remaining squads in the match Some modes use different functions for setting this data

<a id="Survival_Plane"></a>
### Survival_Plane

```
struct Survival_Plane
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

```
entity baseEnt
entity mover
entity centerEnt
```

<a id="SURVIVAL_PLANE_NAME"></a>
### SURVIVAL_PLANE_NAME

```
const string SURVIVAL_PLANE_NAME = " "
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_PlayerCanDrop"></a>
### Survival_PlayerCanDrop

```
bool Survival_PlayerCanDrop( entity player )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_PlayerCharacterSetup"></a>
### Survival_PlayerCharacterSetup

```
void Survival_PlayerCharacterSetup( entity player, ItemFlavor character, bool giveDefaultMelee = true )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_PlayerDealtDamage"></a>
### Survival_PlayerDealtDamage

```
void Survival_PlayerDealtDamage( entity player, entity victim, entity weapon, int healthDamage, int shieldDamage, int absorbedDamage, int damageType = -1 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_PlayerRespawnedTeammate"></a>
### Survival_PlayerRespawnedTeammate

```
void Survival_PlayerRespawnedTeammate( entity respawnCaller, entity respawningPlayer )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_PlayerWasActive"></a>
### Survival_PlayerWasActive

```
bool Survival_PlayerWasActive( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_PopulatePlayerInfoRui"></a>
### SURVIVAL_PopulatePlayerInfoRui

```
void SURVIVAL_PopulatePlayerInfoRui( entity player, var rui )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Survival_RegisterPlayerDamageCallbacks"></a>
### Survival_RegisterPlayerDamageCallbacks

```
void Survival_RegisterPlayerDamageCallbacks(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`
- Character damage scale (Fortified), hit slow, armor flags and helmet headshot scaling. Modes with their own server init (arenas) call this instead of GamemodeSurvival_Init.

<a id="Survival_RequireJumpmasterInPlane"></a>
### Survival_RequireJumpmasterInPlane

```
bool Survival_RequireJumpmasterInPlane(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_ResetPlayerHighlights"></a>
### Survival_ResetPlayerHighlights

```
void Survival_ResetPlayerHighlights(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_RunCharacterSelectionNew_Thread"></a>
### Survival_RunCharacterSelectionNew_Thread

```
void Survival_RunCharacterSelectionNew_Thread(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_RunPlaneLogic_Thread"></a>
### Survival_RunPlaneLogic_Thread

```
void Survival_RunPlaneLogic_Thread( array< PlanePathData > functionref( bool, int = 0 ) generatePlanePathFunc, void functionref( array< PlanePathData >, int = 0 ) runPlanePathFunc, bool beQuick, int planeInt = 0 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_RunSinglePlanePath_Thread"></a>
### Survival_RunSinglePlanePath_Thread

```
void Survival_RunSinglePlanePath_Thread( array< PlanePathData > paths, int planeIndex = 0 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SendWinningSquadDataToPlayer"></a>
### SURVIVAL_SendWinningSquadDataToPlayer

```
void SURVIVAL_SendWinningSquadDataToPlayer( entity player, int winningTeam )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetAirburstHeight"></a>
### SURVIVAL_SetAirburstHeight

```
void SURVIVAL_SetAirburstHeight( float height )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetCallback_GetMusicForJump"></a>
### Survival_SetCallback_GetMusicForJump

```
void Survival_SetCallback_GetMusicForJump( string functionref( entity ) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_SetCallback_Leviathan_ConsiderLookAtEnt"></a>
### Survival_SetCallback_Leviathan_ConsiderLookAtEnt

```
void Survival_SetCallback_Leviathan_ConsiderLookAtEnt( CallbackType_Leviathan_ConsiderLookAtEnt callback )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetCallback_ModeShouldSpawnPlayersDuringCharacterSelect"></a>
### Survival_SetCallback_ModeShouldSpawnPlayersDuringCharacterSelect

```
void Survival_SetCallback_ModeShouldSpawnPlayersDuringCharacterSelect( bool functionref() callbackFunc )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetCustomRingAnnouncementCallback"></a>
### Survival_SetCustomRingAnnouncementCallback

```
void Survival_SetCustomRingAnnouncementCallback( void functionref( int, float ) customRingAnnouncementCallback )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Survival_SetCustomRingClosingAnnouncementCallback"></a>
### Survival_SetCustomRingClosingAnnouncementCallback

```
void Survival_SetCustomRingClosingAnnouncementCallback( void functionref( int ) customRingClosingAnnouncementCallback )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SURVIVAL_SetDefaultPlayerSettings"></a>
### SURVIVAL_SetDefaultPlayerSettings

```
void SURVIVAL_SetDefaultPlayerSettings( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetFlightAngleAdjustment"></a>
### SURVIVAL_SetFlightAngleAdjustment

```
void SURVIVAL_SetFlightAngleAdjustment( float angle )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetForceRandomOnSkippedCharacterSelecttion"></a>
### Survival_SetForceRandomOnSkippedCharacterSelecttion

```
void Survival_SetForceRandomOnSkippedCharacterSelecttion( bool shouldBeRandom )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetFreezeControlsOnPrematch"></a>
### Survival_SetFreezeControlsOnPrematch

```
void Survival_SetFreezeControlsOnPrematch( bool shouldFreeze )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetFriendlyHighlight"></a>
### Survival_SetFriendlyHighlight

```
void Survival_SetFriendlyHighlight( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetFriendlyOwnerHighlight"></a>
### Survival_SetFriendlyOwnerHighlight

```
void Survival_SetFriendlyOwnerHighlight( entity player, entity highlightEnt )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetGameResultFlags"></a>
### Survival_SetGameResultFlags

```
void Survival_SetGameResultFlags( int flags )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetGameScoreFlags"></a>
### Survival_SetGameScoreFlags

```
void Survival_SetGameScoreFlags( int flags )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetGameStateAssetOverrideCallback"></a>
### SURVIVAL_SetGameStateAssetOverrideCallback

```
void SURVIVAL_SetGameStateAssetOverrideCallback( void functionref() func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="SURVIVAL_SetGameStateRuiValueCallback"></a>
### SURVIVAL_SetGameStateRuiValueCallback

```
void SURVIVAL_SetGameStateRuiValueCallback( int functionref( int ) func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Survival_SetInventoryEnabled"></a>
### Survival_SetInventoryEnabled

```
void Survival_SetInventoryEnabled( entity player, bool enabled )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetMapCenter"></a>
### SURVIVAL_SetMapCenter

```
void SURVIVAL_SetMapCenter( vector c )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetMapFloorZ"></a>
### Survival_SetMapFloorZ

```
void Survival_SetMapFloorZ( float z )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetPlane"></a>
### SURVIVAL_SetPlane

```
void SURVIVAL_SetPlane( Survival_Plane plane )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetPlaneHeight"></a>
### SURVIVAL_SetPlaneHeight

```
void SURVIVAL_SetPlaneHeight( float height )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetPlaneJumpEndPos"></a>
### SURVIVAL_SetPlaneJumpEndPos

```
void SURVIVAL_SetPlaneJumpEndPos( vector endPos )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetPlaneJumpStartPos"></a>
### SURVIVAL_SetPlaneJumpStartPos

```
void SURVIVAL_SetPlaneJumpStartPos( vector startPos )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SURVIVAL_SetPlaneOverridePathRegion"></a>
### SURVIVAL_SetPlaneOverridePathRegion

```
void SURVIVAL_SetPlaneOverridePathRegion( vector center, float radius )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetPlayerHasJumpedOutOfPlane"></a>
### Survival_SetPlayerHasJumpedOutOfPlane

```
void Survival_SetPlayerHasJumpedOutOfPlane( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_SetVictorySoundPackageFunction"></a>
### Survival_SetVictorySoundPackageFunction

```
void Survival_SetVictorySoundPackageFunction( VictorySoundPackage functionref() func )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Survival_ShouldBypassCharacterDamageScale"></a>
### Survival_ShouldBypassCharacterDamageScale

```
bool Survival_ShouldBypassCharacterDamageScale( entity damagedEnt, var damageInfo )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_ShouldDisplayStatsOnRoundEnd"></a>
### Survival_ShouldDisplayStatsOnRoundEnd

```
bool Survival_ShouldDisplayStatsOnRoundEnd(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_ShouldProcessSurvivalEventForCurrentMode"></a>
### Survival_ShouldProcessSurvivalEventForCurrentMode

```
bool Survival_ShouldProcessSurvivalEventForCurrentMode( int eventType )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_ShouldResetInventoryOnRespawn"></a>
### Survival_ShouldResetInventoryOnRespawn

```
bool Survival_ShouldResetInventoryOnRespawn( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_Solos_Announcement_SquadElimination"></a>
### Survival_Solos_Announcement_SquadElimination

```
void Survival_Solos_Announcement_SquadElimination(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_solos.nut`

<a id="Survival_Solos_SetDeathScreenCallbacks"></a>
### Survival_Solos_SetDeathScreenCallbacks

```
void Survival_Solos_SetDeathScreenCallbacks(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_solos.nut`

<a id="Survival_SquadEliminationCleanup"></a>
### Survival_SquadEliminationCleanup

```
void Survival_SquadEliminationCleanup( int team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Survival_StoreVictorySequenceLocation"></a>
### Survival_StoreVictorySequenceLocation

```
void Survival_StoreVictorySequenceLocation( vector position, vector angles )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

<a id="Survival_WillSquadBeEliminatedIfPlayerLeaves"></a>
### Survival_WillSquadBeEliminatedIfPlayerLeaves

```
bool Survival_WillSquadBeEliminatedIfPlayerLeaves( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SurvivalPlayerData"></a>
### SurvivalPlayerData

```
struct SurvivalPlayerData
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

```
int savedHealth = 100
int savedMaxHealth = 100
int savedArmor = 0
bool hasJumpedOutOfPlane = false
int savedTacticalAmmo = 0
bool linkSoundPlaying = false
asset savedUltimate
entity swapOnUseItem
int squadRank
bool xpAwarded = false
int pickedUpLootCount = 0
vector landingOrigin = <0, 0, 0>
float landingTime = 0
```

<a id="SurvivalPlayerRespawnedInit"></a>
### SurvivalPlayerRespawnedInit

```
void SurvivalPlayerRespawnedInit( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="SurvivalSquadPINData"></a>
### SurvivalSquadPINData

```
struct SurvivalSquadPINData
```
- kind script; VM SERVER; family gamemodes; struct; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

```
int numMembers
table<int, int> memberScores
```

<a id="TakeUltimate"></a>
### TakeUltimate

```
void TakeUltimate( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_legends.nut`

<a id="TargetKitHealthAmounts"></a>
### TargetKitHealthAmounts

```
struct TargetKitHealthAmounts
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

```
float targetHealth
float targetShields
```

<a id="TDM_GetIsRoundTransition"></a>
### TDM_GetIsRoundTransition

```
bool TDM_GetIsRoundTransition(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_tdm.nut`

<a id="TDM_Init"></a>
### TDM_Init

```
void TDM_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_tdm.nut`

<a id="TDM_IsSWATLoadout"></a>
### TDM_IsSWATLoadout

```
bool TDM_IsSWATLoadout(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_tdm.nut`

<a id="TDM_SetIsRoundTransition"></a>
### TDM_SetIsRoundTransition

```
void TDM_SetIsRoundTransition( bool isRoundTransition = false )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_tdm.nut`

<a id="TEMP_PotentiallyAFK"></a>
### TEMP_PotentiallyAFK

```
bool TEMP_PotentiallyAFK( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="Thread_Heatwave_StartDmgFX"></a>
### Thread_Heatwave_StartDmgFX

```
void Thread_Heatwave_StartDmgFX( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_survival_heatwave.gnut`

<a id="Thread_UpdateHealthVisibility"></a>
### Thread_UpdateHealthVisibility

```
void Thread_UpdateHealthVisibility(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Toggle1v1Scoreboard"></a>
### Toggle1v1Scoreboard

```
void Toggle1v1Scoreboard(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/cl_gamemode_1v1.nut`

<a id="ToggleSquadMute"></a>
### ToggleSquadMute

```
void ToggleSquadMute(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Tracker_DetermineNextMap"></a>
### Tracker_DetermineNextMap

```
string Tracker_DetermineNextMap(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Tracker_GetCurrentEventForAttackerOnVictim"></a>
### Tracker_GetCurrentEventForAttackerOnVictim

```
DamageEvent Tracker_GetCurrentEventForAttackerOnVictim( int attackerHandle, int victimHandle )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`
- No damage-event tracker ported -- rest grace treats last hit as ancient.

<a id="Tracker_GotoNextMap"></a>
### Tracker_GotoNextMap

```
void Tracker_GotoNextMap(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Tracker_IsSafeMapName"></a>
### Tracker_IsSafeMapName

```
bool Tracker_IsSafeMapName( string mapName )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Tracker_RoundEnd"></a>
### Tracker_RoundEnd

```
void Tracker_RoundEnd( int round )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Tracker_SetPlayerAsChampion"></a>
### Tracker_SetPlayerAsChampion

```
void Tracker_SetPlayerAsChampion( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="TreasureHunt_GetStarterPingFromTraceBlockerPing"></a>
### TreasureHunt_GetStarterPingFromTraceBlockerPing

```
entity TreasureHunt_GetStarterPingFromTraceBlockerPing( entity pingedEnt, int playerTeam )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_treasure_hunt.nut`
- Players are allowed to ping the traceblocker volume around the in world representation of the objective. But, we want these pings to be treated the same as an objective ping. This function takes the pinged traceblocker volume and returns the ping that belongs to the objective so we can ping that instead or it returns a null if something else got pinged. ToDo: R5DEV-567005 : Complete refactor to support Capture Objective Pings using Alliances

<a id="TreasureHunt_Init"></a>
### TreasureHunt_Init

```
void TreasureHunt_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_treasure_hunt.nut`

<a id="TreasureHunt_InstanceObjectivePing"></a>
### TreasureHunt_InstanceObjectivePing

```
void TreasureHunt_InstanceObjectivePing( entity wp )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_freedm_treasure_hunt.nut`

<a id="TriggerHealthKitHudTraining"></a>
### TriggerHealthKitHudTraining

```
void TriggerHealthKitHudTraining( float duration )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="TriggerMatchmaking"></a>
### TriggerMatchmaking

```
void TriggerMatchmaking(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`
- Event-driven matchmaking with throttling Instead of running matchmaking every frame (60 Hz), we trigger it only when needed and throttle to max 2 Hz (every 0.5 seconds)

<a id="TryProcessRestRequest"></a>
### TryProcessRestRequest

```
bool TryProcessRestRequest( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="TryStartIntroPodiumSequence"></a>
### TryStartIntroPodiumSequence

```
void TryStartIntroPodiumSequence(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UI_UpdateOpenMenuButtonCallbacks_Spectate"></a>
### UI_UpdateOpenMenuButtonCallbacks_Spectate

```
void UI_UpdateOpenMenuButtonCallbacks_Spectate( int newLifeState, bool shouldCloseMenu )
```
- kind script; VM UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="UICallback_Arenas_BindBuyButton"></a>
### UICallback_Arenas_BindBuyButton

```
void UICallback_Arenas_BindBuyButton( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_BindEquipment"></a>
### UICallback_Arenas_BindEquipment

```
void UICallback_Arenas_BindEquipment( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_BindOpticSlotButton"></a>
### UICallback_Arenas_BindOpticSlotButton

```
void UICallback_Arenas_BindOpticSlotButton( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_BindUtilityTitle"></a>
### UICallback_Arenas_BindUtilityTitle

```
void UICallback_Arenas_BindUtilityTitle( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_BindWeaponButton"></a>
### UICallback_Arenas_BindWeaponButton

```
void UICallback_Arenas_BindWeaponButton( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_BindWeaponTab"></a>
### UICallback_Arenas_BindWeaponTab

```
void UICallback_Arenas_BindWeaponTab( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_OnBuyButtonClick"></a>
### UICallback_Arenas_OnBuyButtonClick

```
void UICallback_Arenas_OnBuyButtonClick( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_OnBuyButtonMiddleClick"></a>
### UICallback_Arenas_OnBuyButtonMiddleClick

```
void UICallback_Arenas_OnBuyButtonMiddleClick( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_OnBuyButtonRightClick"></a>
### UICallback_Arenas_OnBuyButtonRightClick

```
void UICallback_Arenas_OnBuyButtonRightClick( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_OnOpticSlotButtonClick"></a>
### UICallback_Arenas_OnOpticSlotButtonClick

```
void UICallback_Arenas_OnOpticSlotButtonClick( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_OnShowDeathRecap"></a>
### UICallback_Arenas_OnShowDeathRecap

```
void UICallback_Arenas_OnShowDeathRecap(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_OnWeaponTabClick"></a>
### UICallback_Arenas_OnWeaponTabClick

```
void UICallback_Arenas_OnWeaponTabClick( var button )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_OpticSelectDialogueClose"></a>
### UICallback_Arenas_OpticSelectDialogueClose

```
void UICallback_Arenas_OpticSelectDialogueClose(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_PingAirdropPreview"></a>
### UICallback_Arenas_PingAirdropPreview

```
void UICallback_Arenas_PingAirdropPreview( var element )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_buy_system.nut`

<a id="UICallback_Arenas_UpdateCash"></a>
### UICallback_Arenas_UpdateCash

```
void UICallback_Arenas_UpdateCash( var panel )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_arenas.nut`

<a id="UICallback_Arenas_UpdateMenuInfo"></a>
### UICallback_Arenas_UpdateMenuInfo

```
void UICallback_Arenas_UpdateMenuInfo( var playerLoadout, var squadmateLoadout0, var squadmateLoadout1 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_common.nut`

<a id="UICallback_Control_LaunchSpawnMenuProcessThread"></a>
### UICallback_Control_LaunchSpawnMenuProcessThread

```
void UICallback_Control_LaunchSpawnMenuProcessThread(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_Control_Loadouts_OnClosed"></a>
### UICallback_Control_Loadouts_OnClosed

```
void UICallback_Control_Loadouts_OnClosed(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_Control_OnMenuPreClosed"></a>
### UICallback_Control_OnMenuPreClosed

```
void UICallback_Control_OnMenuPreClosed(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_Control_OnResolutionChanged"></a>
### UICallback_Control_OnResolutionChanged

```
void UICallback_Control_OnResolutionChanged(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_Control_ReportMenu_OnClosed"></a>
### UICallback_Control_ReportMenu_OnClosed

```
void UICallback_Control_ReportMenu_OnClosed(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_Control_ReportMenu_OnOpened"></a>
### UICallback_Control_ReportMenu_OnOpened

```
void UICallback_Control_ReportMenu_OnOpened(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_Control_SpawnButtonClicked"></a>
### UICallback_Control_SpawnButtonClicked

```
void UICallback_Control_SpawnButtonClicked( int respawnChoice )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_Control_SpawnHeaderUpdated"></a>
### UICallback_Control_SpawnHeaderUpdated

```
void UICallback_Control_SpawnHeaderUpdated( var spawnHeader, float time )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_Control_UpdatePlayerInfo"></a>
### UICallback_Control_UpdatePlayerInfo

```
void UICallback_Control_UpdatePlayerInfo( var elem )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_ControlMenu_MouseWheelDown"></a>
### UICallback_ControlMenu_MouseWheelDown

```
void UICallback_ControlMenu_MouseWheelDown(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_ControlMenu_MouseWheelUp"></a>
### UICallback_ControlMenu_MouseWheelUp

```
void UICallback_ControlMenu_MouseWheelUp(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_control.nut`

<a id="UICallback_DieAndChangeCharacters"></a>
### UICallback_DieAndChangeCharacters

```
void UICallback_DieAndChangeCharacters(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UICallback_FreeDM_OpenCharacterSelect"></a>
### UICallback_FreeDM_OpenCharacterSelect

```
void UICallback_FreeDM_OpenCharacterSelect(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_freedm.nut`

<a id="UICallback_LoadoutSelection_BindItemIcon"></a>
### UICallback_LoadoutSelection_BindItemIcon

```
void UICallback_LoadoutSelection_BindItemIcon( var icon, int loadoutIndex, int weaponIndex, int consumableIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="UICallback_LoadoutSelection_BindOpticSlotButton"></a>
### UICallback_LoadoutSelection_BindOpticSlotButton

```
void UICallback_LoadoutSelection_BindOpticSlotButton( var button, int selectedWeapon = -1 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="UICallback_LoadoutSelection_BindWeaponElement"></a>
### UICallback_LoadoutSelection_BindWeaponElement

```
void UICallback_LoadoutSelection_BindWeaponElement( var element, int selectedWeapon = -1 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="UICallback_LoadoutSelection_BindWeaponRui"></a>
### UICallback_LoadoutSelection_BindWeaponRui

```
void UICallback_LoadoutSelection_BindWeaponRui( var element, int loadoutIndex, int weaponIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="UICallback_LoadoutSelection_OnOpticSlotButtonClick"></a>
### UICallback_LoadoutSelection_OnOpticSlotButtonClick

```
void UICallback_LoadoutSelection_OnOpticSlotButtonClick( var opticButton, var loadoutButton, int weaponIndex, var weaponButton )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="UICallback_LoadoutSelection_OnRequestOpenScopeSelection"></a>
### UICallback_LoadoutSelection_OnRequestOpenScopeSelection

```
void UICallback_LoadoutSelection_OnRequestOpenScopeSelection( var button, int loadoutIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="UICallback_LoadoutSelection_OpticSelectDialogueClose"></a>
### UICallback_LoadoutSelection_OpticSelectDialogueClose

```
void UICallback_LoadoutSelection_OpticSelectDialogueClose(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="UICallback_LoadoutSelection_SetConsumablesCountRui"></a>
### UICallback_LoadoutSelection_SetConsumablesCountRui

```
void UICallback_LoadoutSelection_SetConsumablesCountRui( var element, int loadoutIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_loadout_selection_system.nut`

<a id="UICallback_OpenCharacterSelectMenu"></a>
### UICallback_OpenCharacterSelectMenu

```
void UICallback_OpenCharacterSelectMenu(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UICallback_QueryPlayerCanBeRespawned"></a>
### UICallback_QueryPlayerCanBeRespawned

```
void UICallback_QueryPlayerCanBeRespawned(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UICallback_WinterExpress_OpenCharacterSelect"></a>
### UICallback_WinterExpress_OpenCharacterSelect

```
void UICallback_WinterExpress_OpenCharacterSelect(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="UIToClient_ArenasBuyMenuClose"></a>
### UIToClient_ArenasBuyMenuClose

```
void UIToClient_ArenasBuyMenuClose(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_common.nut`

<a id="UIToClient_ArenasBuyMenuHide"></a>
### UIToClient_ArenasBuyMenuHide

```
void UIToClient_ArenasBuyMenuHide(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_common.nut`

<a id="UIToClient_ArenasBuyMenuOpen"></a>
### UIToClient_ArenasBuyMenuOpen

```
void UIToClient_ArenasBuyMenuOpen(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_common.nut`

<a id="UIToClient_ArenasBuyMenuShow"></a>
### UIToClient_ArenasBuyMenuShow

```
void UIToClient_ArenasBuyMenuShow(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_arenas_common.nut`

<a id="UIToClient_SnapbackFighterPrematchSelect_LocalHover"></a>
### UIToClient_SnapbackFighterPrematchSelect_LocalHover

```
void UIToClient_SnapbackFighterPrematchSelect_LocalHover( int fighterIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="UIToClient_SnapbackFighterPrematchSelect_LocalPicked"></a>
### UIToClient_SnapbackFighterPrematchSelect_LocalPicked

```
void UIToClient_SnapbackFighterPrematchSelect_LocalPicked( int fighterIndex )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_snapback_prematch_fighter_select.nut`

<a id="UIToClient_ToggleMute"></a>
### UIToClient_ToggleMute

```
void UIToClient_ToggleMute(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UNHINGED_EVO_SCORE_MESSAGING_DELAY"></a>
### UNHINGED_EVO_SCORE_MESSAGING_DELAY

```
const float UNHINGED_EVO_SCORE_MESSAGING_DELAY = 1.0
```
- kind script; VM CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="Unhinged_GetRepeatRevivesShouldWarnUI"></a>
### Unhinged_GetRepeatRevivesShouldWarnUI

```
bool Unhinged_GetRepeatRevivesShouldWarnUI(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="Unhinged_GetRepeatRevivesWarnIsReviver"></a>
### Unhinged_GetRepeatRevivesWarnIsReviver

```
bool Unhinged_GetRepeatRevivesWarnIsReviver(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="Unhinged_IsModeActive"></a>
### Unhinged_IsModeActive

```
bool Unhinged_IsModeActive(  )
```
- kind script; VM CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="Unhinged_MatchModifiers_Init"></a>
### Unhinged_MatchModifiers_Init

```
void Unhinged_MatchModifiers_Init(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged_match_modifiers.nut`

<a id="Unhinged_MessageForRemovedMythicWeapons"></a>
### Unhinged_MessageForRemovedMythicWeapons

```
void Unhinged_MessageForRemovedMythicWeapons( int removedWeapon1, int removedWeapon2 )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="Unhinged_OnPlayerCreated"></a>
### Unhinged_OnPlayerCreated

```
void Unhinged_OnPlayerCreated( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="Unhinged_ServerToClient_SetRepeatRevivesShouldWarnUI"></a>
### Unhinged_ServerToClient_SetRepeatRevivesShouldWarnUI

```
void Unhinged_ServerToClient_SetRepeatRevivesShouldWarnUI( bool state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="Unhinged_ServerToClient_SetRepeatRevivesWarnIsReviver"></a>
### Unhinged_ServerToClient_SetRepeatRevivesWarnIsReviver

```
void Unhinged_ServerToClient_SetRepeatRevivesWarnIsReviver( bool state )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_unhinged.gnut`

<a id="UNITFRAME_SIZE"></a>
### UNITFRAME_SIZE

```
const vector UNITFRAME_SIZE = <260, 50, 0>
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UNITFRAME_SIZE_COMPACT_UI"></a>
### UNITFRAME_SIZE_COMPACT_UI

```
const vector UNITFRAME_SIZE_COMPACT_UI = <383, 80, 0>
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UNITFRAME_SPACING"></a>
### UNITFRAME_SPACING

```
const float UNITFRAME_SPACING = 16
```
- kind script; VM CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UpdateDpadHud"></a>
### UpdateDpadHud

```
void UpdateDpadHud( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UpdateFallbackMatchmaking"></a>
### UpdateFallbackMatchmaking

```
void UpdateFallbackMatchmaking( string fallbackPlaylistName, string fallbackStatusText )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UpdateInventoryCounter"></a>
### UpdateInventoryCounter

```
void UpdateInventoryCounter( entity player, string ref, bool isFull = false )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UpdateLocalPlayerEndorsementSlots"></a>
### UpdateLocalPlayerEndorsementSlots

```
void UpdateLocalPlayerEndorsementSlots( entity player )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UpdatePlayerCounts"></a>
### UpdatePlayerCounts

```
void UpdatePlayerCounts(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="UpdateRestingNotifications"></a>
### UpdateRestingNotifications

```
void UpdateRestingNotifications(  )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_matchmaking.nut`

<a id="UpdateSelfReviveState"></a>
### UpdateSelfReviveState

```
void UpdateSelfReviveState( entity player, bool isSelfReviving = false )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="UpdateSquadDataForTeamChange"></a>
### UpdateSquadDataForTeamChange

```
void UpdateSquadDataForTeamChange( entity player, int oldIndex, int newIndex, int oldTeam, int newTeam )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/_gamemode_survival.nut`

<a id="UseDynamicSquadTag"></a>
### UseDynamicSquadTag

```
bool UseDynamicSquadTag(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="Valentines_IsPairInRange"></a>
### Valentines_IsPairInRange

```
bool Valentines_IsPairInRange( entity player1, entity player2 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="VALENTINES_S15_HEAL_CANCELED_SIGNAL"></a>
### VALENTINES_S15_HEAL_CANCELED_SIGNAL

```
const string VALENTINES_S15_HEAL_CANCELED_SIGNAL = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="VALENTINES_S15_HEAL_SUCCESS_SIGNAL"></a>
### VALENTINES_S15_HEAL_SUCCESS_SIGNAL

```
const string VALENTINES_S15_HEAL_SUCCESS_SIGNAL = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="Valentines_S15_ILoveYouEasterEggEnabled"></a>
### Valentines_S15_ILoveYouEasterEggEnabled

```
bool Valentines_S15_ILoveYouEasterEggEnabled(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="Valentines_S15_Mode_Init"></a>
### Valentines_S15_Mode_Init

```
void Valentines_S15_Mode_Init(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="Valentines_S15_SpawnTicks"></a>
### Valentines_S15_SpawnTicks

```
bool Valentines_S15_SpawnTicks(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="VALENTINES_S15_STOP_1P_FX_SIGNAL"></a>
### VALENTINES_S15_STOP_1P_FX_SIGNAL

```
const string VALENTINES_S15_STOP_1P_FX_SIGNAL = " "
```
- kind script; VM SERVER; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="Valentines_ShowRangeFX"></a>
### Valentines_ShowRangeFX

```
void Valentines_ShowRangeFX( entity healingEnt )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="VALENTINES_SPECIAL_EVENT_LOOT_TIER"></a>
### VALENTINES_SPECIAL_EVENT_LOOT_TIER

```
const int VALENTINES_SPECIAL_EVENT_LOOT_TIER = 6
```
- kind script; VM SERVER, CLIENT; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="ValentinesGetPartner"></a>
### ValentinesGetPartner

```
entity ValentinesGetPartner( entity self )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="ValentinesHandleSharedHealingTells_Thread"></a>
### ValentinesHandleSharedHealingTells_Thread

```
void ValentinesHandleSharedHealingTells_Thread( entity healingEnt, ConsumableInfo info, float healTime )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="ValentinesIsPlayerInRangeForProximityBuff"></a>
### ValentinesIsPlayerInRangeForProximityBuff

```
bool ValentinesIsPlayerInRangeForProximityBuff( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_valentines_s15.nut`

<a id="ValidateBlacklistedWeapons"></a>
### ValidateBlacklistedWeapons

```
void ValidateBlacklistedWeapons( array<string> Weapons )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`

<a id="ValidateSpawns"></a>
### ValidateSpawns

```
bool ValidateSpawns( array<SpawnData> allSoloLocations )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_match.nut`

<a id="ValidateWeaponTgiveSettings_1v1"></a>
### ValidateWeaponTgiveSettings_1v1

```
bool ValidateWeaponTgiveSettings_1v1( entity player, string weaponRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/_1v1_weapons.nut`
- Validate weapon tgive settings for 1v1 mode

<a id="VictoryCameraPackage"></a>
### VictoryCameraPackage

```
struct VictoryCameraPackage
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

```
vector camera_offset_start
vector camera_offset_end
vector camera_focus_offset
float camera_fov
```

<a id="VictoryEffectPackage"></a>
### VictoryEffectPackage

```
struct VictoryEffectPackage
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

```
vector position
vector angles
asset effect = $""
bool endMatchOnly = false
string effectAudioEventName = ""
string summaryAudioEventName = ""
```

<a id="VictoryPlatformModelData"></a>
### VictoryPlatformModelData

```
struct VictoryPlatformModelData
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; struct; source `scripts/vscripts/gamemodes/sh_gamemode_survival.nut`

```
bool isSet = false
asset modelAsset = $" "
vector originOffset = < 0, 0, -10 >
vector modelAngles = < 0, 0, 0 >
```

<a id="VictorySoundItem"></a>
### VictorySoundItem

```
struct VictorySoundItem
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

```
string soundLine = ""
float delay = 0.0
```

<a id="VictorySoundPackage"></a>
### VictorySoundPackage

```
struct VictorySoundPackage
```
- kind script; VM CLIENT; family gamemodes; struct; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

```
string youAreChampPlural
string youAreChampSingular
string theyAreChampPlural
string theyAreChampSingular
```

<a id="WaitForChampionToFinish"></a>
### WaitForChampionToFinish

```
void WaitForChampionToFinish(  )
```
- kind script; VM SERVER, CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="WaitingForPlayersOverlay_Destroy"></a>
### WaitingForPlayersOverlay_Destroy

```
void WaitingForPlayersOverlay_Destroy(  )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/cl_gamemode_survival.nut`

<a id="WINTER_EXPRESS_DISABLED_BATTLE_CHATTER_EVENTS"></a>
### WINTER_EXPRESS_DISABLED_BATTLE_CHATTER_EVENTS

```
const array<string> WINTER_EXPRESS_DISABLED_BATTLE_CHATTER_EVENTS = [ " ",
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; const; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_CanSquadBeEliminated"></a>
### WinterExpress_CanSquadBeEliminated

```
bool WinterExpress_CanSquadBeEliminated( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_CanTeleportHere"></a>
### WinterExpress_CanTeleportHere

```
bool WinterExpress_CanTeleportHere( vector testOrg, vector mins, vector maxs, array<entity> ignoreEnts = [] )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_GetCurrentRank"></a>
### WinterExpress_GetCurrentRank

```
int WinterExpress_GetCurrentRank( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_GetTeamScore"></a>
### WinterExpress_GetTeamScore

```
int WinterExpress_GetTeamScore( int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_Init"></a>
### WinterExpress_Init

```
void WinterExpress_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_IsNarrowWin"></a>
### WinterExpress_IsNarrowWin

```
bool WinterExpress_IsNarrowWin(  )
```
- kind script; VM SERVER, CLIENT, UI; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_IsTeamWinning"></a>
### WinterExpress_IsTeamWinning

```
bool WinterExpress_IsTeamWinning( int team )
```
- kind script; VM CLIENT; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_RespawnAroundStation"></a>
### WinterExpress_RespawnAroundStation

```
bool WinterExpress_RespawnAroundStation( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_RespawnHoverTank"></a>
### WinterExpress_RespawnHoverTank

```
void WinterExpress_RespawnHoverTank( entity player, bool isGameStartLerp = false, int teamIndexOverride = -1, int playerIndexOverride = -1 )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_RespawnOnTeam"></a>
### WinterExpress_RespawnOnTeam

```
bool WinterExpress_RespawnOnTeam( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_RespawnOnTrain"></a>
### WinterExpress_RespawnOnTrain

```
bool WinterExpress_RespawnOnTrain( entity player, bool isGameStartLerp = false )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_RespawnSkydive"></a>
### WinterExpress_RespawnSkydive

```
void WinterExpress_RespawnSkydive( entity player )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`

<a id="WinterExpress_SpawnObjectiveFX"></a>
### WinterExpress_SpawnObjectiveFX

```
entity WinterExpress_SpawnObjectiveFX( entity obj, int radius, int team )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/sh_gamemode_winterexpress.nut`
- ownership state machine

<a id="WorldDrawAsset_AssetRefToID"></a>
### WorldDrawAsset_AssetRefToID

```
int WorldDrawAsset_AssetRefToID( string assetRef )
```
- kind script; VM SERVER; family gamemodes; source `scripts/vscripts/gamemodes/fs_1v1/sh_banner_asset.gnut`
- Stub: no WorldDraw asset registry on S21.
