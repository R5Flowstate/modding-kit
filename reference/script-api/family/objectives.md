# S30 script API reference

## Family: objectives (56 entries)

<a id="BreachableRoomCleanupNew"></a>
### BreachableRoomCleanupNew

```
void BreachableRoomCleanupNew( BreachableRoomData room )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

<a id="BreachableRoomData"></a>
### BreachableRoomData

```
struct BreachableRoomData
```
- kind script; VM SERVER; family objectives; struct; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

```
bool isBreached
entity proximityTrigger
bool playersNearby
array <InfantrySpawn> infantrySpawns
array <entity> doors
array <entity> enemies
int numberOfEnemiesToSpawn
int roomSize
array <entity> breachEarlyOutTriggers
array<int> npcTypes
```

<a id="BreachableRoomInitNew"></a>
### BreachableRoomInitNew

```
BreachableRoomData BreachableRoomInitNew( ObjectiveInstance objInstance, SkitInstance skitInstance, ResourceGroup resourceGroup, array<int> npcTypes )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

<a id="DEV_ClearAllObjectives"></a>
### DEV_ClearAllObjectives

```
void DEV_ClearAllObjectives(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="DEV_GetObjective"></a>
### DEV_GetObjective

```
ObjectiveInstance DEV_GetObjective( int index )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="DEV_LaunchObjective"></a>
### DEV_LaunchObjective

```
ObjectiveInstance ornull DEV_LaunchObjective( string objectiveType )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="DEV_LaunchObjectiveCount"></a>
### DEV_LaunchObjectiveCount

```
void DEV_LaunchObjectiveCount( string objectiveType, int count )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="DEV_LaunchObjectiveFarAway"></a>
### DEV_LaunchObjectiveFarAway

```
ObjectiveInstance ornull DEV_LaunchObjectiveFarAway( string objectiveType )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="DoorClearBreachable"></a>
### DoorClearBreachable

```
void DoorClearBreachable( entity door, vector doorCenter = <0,0,0> )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

<a id="DoorMakeBreachable"></a>
### DoorMakeBreachable

```
void DoorMakeBreachable( entity door, vector lockOrigin, vector lockAngles )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

<a id="DoorRestoreNavAndDeleteHints"></a>
### DoorRestoreNavAndDeleteHints

```
void DoorRestoreNavAndDeleteHints( entity door )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

<a id="eAmbientOverrideType"></a>
### eAmbientOverrideType

```
enum eAmbientOverrideType
```
- kind script; VM SERVER; family objectives; enum; source `scripts/vscripts/objectives/system/_objectives.gnut`

```
NONE
RESTRICTED
BLOCKED
_count
```

<a id="eObjectiveState"></a>
### eObjectiveState

```
enum eObjectiveState
```
- kind script; VM SERVER; family objectives; enum; source `scripts/vscripts/objectives/system/_objectives.gnut`

```
UNDISCOVERED
REVEALED
COMPLETED
_count
```

<a id="GetObjectiveAsset_FX"></a>
### GetObjectiveAsset_FX

```
asset GetObjectiveAsset_FX( string name )
```
- kind script; VM SERVER, CLIENT; family objectives; source `scripts/vscripts/objectives/system/objective_assets.nut`

<a id="GetObjectiveAsset_Model"></a>
### GetObjectiveAsset_Model

```
asset GetObjectiveAsset_Model( string name )
```
- kind script; VM SERVER, CLIENT; family objectives; source `scripts/vscripts/objectives/system/objective_assets.nut`

<a id="InitObjectiveType_DropDownFight"></a>
### InitObjectiveType_DropDownFight

```
void InitObjectiveType_DropDownFight(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/ob_dropdown_fight.nut`

<a id="InitObjectiveType_NightrunExample"></a>
### InitObjectiveType_NightrunExample

```
void InitObjectiveType_NightrunExample(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/ob_nightrun_example.nut`

<a id="InitObjectiveType_ShackAttack"></a>
### InitObjectiveType_ShackAttack

```
void InitObjectiveType_ShackAttack(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/ob_shack_attack.nut`

<a id="IsDoorBreachable"></a>
### IsDoorBreachable

```
bool IsDoorBreachable( entity door )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

<a id="IsValidBreachDamage"></a>
### IsValidBreachDamage

```
bool IsValidBreachDamage( var damageInfo )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

<a id="ObjectiveInstance"></a>
### ObjectiveInstance

```
struct ObjectiveInstance
```
- kind script; VM SERVER; family objectives; struct; source `scripts/vscripts/objectives/system/_objectives.gnut`

```
string objectiveType
ObjectiveLaunchData& launchData
int objectiveIndex
int objectiveState
float objectiveStateCompletedTime
SkitInstance& skitInstance
entity tasklist
array<int> currentZones
array<entity> latestPlayers
entity wpMain
entity beaconEffectHandle
```

<a id="ObjectiveLaunchData"></a>
### ObjectiveLaunchData

```
struct ObjectiveLaunchData
```
- kind script; VM SERVER; family objectives; struct; source `scripts/vscripts/objectives/system/_objectives.gnut`

```
string objectiveType
array<int> homeZones
array<string> zoneGroups
vector defaultOrigin
float objectiveActivateRadius
int ambientOverrideType
struct
} custom
```

<a id="ObjectiveRegistrationInfo"></a>
### ObjectiveRegistrationInfo

```
struct ObjectiveRegistrationInfo
```
- kind script; VM SERVER; family objectives; struct; source `scripts/vscripts/objectives/system/_objectives.gnut`

```
string title
asset icon = $" "
void functionref( array<ObjectiveLaunchData> ) func_onGatherPossibleLaunches = null
void functionref( SkitInstance ) func_runtime
void functionref( SkitInstance ) func_onRuntimeFinished
void functionref( ObjectiveInstance ) func_onObjectiveDelete
bool functionref( entity, ObjectiveInstance ) func_playerIsInsideOfObjective
```

<a id="Objectives_AnyObjectiveIsUsingZoneGroup"></a>
### Objectives_AnyObjectiveIsUsingZoneGroup

```
bool Objectives_AnyObjectiveIsUsingZoneGroup( string zoneGroup )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Objectives_AnyObjectiveIsUsingZoneId"></a>
### Objectives_AnyObjectiveIsUsingZoneId

```
bool Objectives_AnyObjectiveIsUsingZoneId( int zoneId )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Objectives_AnyObjectiveIsUsingZoneIds"></a>
### Objectives_AnyObjectiveIsUsingZoneIds

```
bool Objectives_AnyObjectiveIsUsingZoneIds( array<int> zoneIds )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Objectives_GetCountComplete"></a>
### Objectives_GetCountComplete

```
int Objectives_GetCountComplete(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Objectives_GetCountTotal"></a>
### Objectives_GetCountTotal

```
int Objectives_GetCountTotal(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Objectives_GetPlayersInObjective"></a>
### Objectives_GetPlayersInObjective

```
array<entity> Objectives_GetPlayersInObjective( ObjectiveInstance oi )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Objectives_GetPlayersInOrNearObjective"></a>
### Objectives_GetPlayersInOrNearObjective

```
array<entity> Objectives_GetPlayersInOrNearObjective( ObjectiveInstance oi )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Objectives_LaunchObjective"></a>
### Objectives_LaunchObjective

```
ObjectiveInstance ornull Objectives_LaunchObjective( string objectiveType, array<string> zoneGroupsToAvoid )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Objectives_MarkObjectiveAsComplete"></a>
### Objectives_MarkObjectiveAsComplete

```
void Objectives_MarkObjectiveAsComplete( ObjectiveInstance oi )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="ObjectiveSplashMessage"></a>
### ObjectiveSplashMessage

```
void ObjectiveSplashMessage( ObjectiveInstance oi, string messageText, string subText )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="ObjectiveSystem_GetAllTypes"></a>
### ObjectiveSystem_GetAllTypes

```
array<string> ObjectiveSystem_GetAllTypes(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="ObjectiveSystem_GetLaunchOptionsForType"></a>
### ObjectiveSystem_GetLaunchOptionsForType

```
array<ObjectiveLaunchData> ObjectiveSystem_GetLaunchOptionsForType( string objectiveType )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="ObjectiveSystem_GetObjectiveForSkit"></a>
### ObjectiveSystem_GetObjectiveForSkit

```
ObjectiveInstance ObjectiveSystem_GetObjectiveForSkit( SkitInstance si )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="ObjectiveSystem_Init"></a>
### ObjectiveSystem_Init

```
void ObjectiveSystem_Init(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="ObjectiveSystem_LaunchInstance"></a>
### ObjectiveSystem_LaunchInstance

```
ObjectiveInstance ObjectiveSystem_LaunchInstance( ObjectiveLaunchData ld )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="ObjectiveSystem_RegisterNetworking"></a>
### ObjectiveSystem_RegisterNetworking

```
void ObjectiveSystem_RegisterNetworking(  )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="ObjectiveSystem_RegisterType"></a>
### ObjectiveSystem_RegisterType

```
void ObjectiveSystem_RegisterType( string objectiveType, ObjectiveRegistrationInfo info )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="PlayCharacterDialogueToEveryone"></a>
### PlayCharacterDialogueToEveryone

```
void PlayCharacterDialogueToEveryone( string alias )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="PlayCharacterDialogueToObjective"></a>
### PlayCharacterDialogueToObjective

```
void PlayCharacterDialogueToObjective( string alias, ObjectiveInstance oi )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="PlayCharacterDialogueToPlayer"></a>
### PlayCharacterDialogueToPlayer

```
void PlayCharacterDialogueToPlayer( string alias, entity player )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="PlayerIsMarkedAsInsideObjectiveIndex"></a>
### PlayerIsMarkedAsInsideObjectiveIndex

```
bool PlayerIsMarkedAsInsideObjectiveIndex( entity player, int index )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="PlayRadioDialogueToObjective"></a>
### PlayRadioDialogueToObjective

```
void PlayRadioDialogueToObjective( string alias, ObjectiveInstance oi )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="PlayRadioDialogueToObjectiveAndWait"></a>
### PlayRadioDialogueToObjectiveAndWait

```
void PlayRadioDialogueToObjectiveAndWait( string alias, ObjectiveInstance oi, array<entity> ornull players = null )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="PrecacheObjectiveAsset_FX"></a>
### PrecacheObjectiveAsset_FX

```
void PrecacheObjectiveAsset_FX( string name, asset fx )
```
- kind script; VM SERVER, CLIENT; family objectives; source `scripts/vscripts/objectives/system/objective_assets.nut`

<a id="PrecacheObjectiveAsset_Model"></a>
### PrecacheObjectiveAsset_Model

```
void PrecacheObjectiveAsset_Model( string name, asset model )
```
- kind script; VM SERVER, CLIENT; family objectives; source `scripts/vscripts/objectives/system/objective_assets.nut`

<a id="RoomGetsBreachedNew"></a>
### RoomGetsBreachedNew

```
void RoomGetsBreachedNew( BreachableRoomData room, int breachType, ObjectiveInstance objInstance, SkitInstance skitInstance )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/sh_breach_and_clear.nut`

<a id="RunObjectiveType_DropdownFight"></a>
### RunObjectiveType_DropdownFight

```
ObjectiveInstance RunObjectiveType_DropdownFight( vector playareaCenter, vector evacOrigin )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/ob_dropdown_fight.nut`

<a id="RunObjectiveType_NightrunExample"></a>
### RunObjectiveType_NightrunExample

```
ObjectiveInstance RunObjectiveType_NightrunExample( vector targetPos )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/ob_nightrun_example.nut`

<a id="Waypoint_Objectives_BindToObjective"></a>
### Waypoint_Objectives_BindToObjective

```
void Waypoint_Objectives_BindToObjective( entity wp, ObjectiveInstance oi )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Waypoint_Objectives_SetFadeWhenInside"></a>
### Waypoint_Objectives_SetFadeWhenInside

```
void Waypoint_Objectives_SetFadeWhenInside( entity wp )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Waypoint_Objectives_SetFadeWhenOutside"></a>
### Waypoint_Objectives_SetFadeWhenOutside

```
void Waypoint_Objectives_SetFadeWhenOutside( entity wp )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Waypoint_Objectives_SetHideWhenInside"></a>
### Waypoint_Objectives_SetHideWhenInside

```
void Waypoint_Objectives_SetHideWhenInside( entity wp )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`

<a id="Waypoint_Objectives_SetHideWhenOutside"></a>
### Waypoint_Objectives_SetHideWhenOutside

```
void Waypoint_Objectives_SetHideWhenOutside( entity wp )
```
- kind script; VM SERVER; family objectives; source `scripts/vscripts/objectives/system/_objectives.gnut`
