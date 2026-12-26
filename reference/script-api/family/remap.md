# S30 script API reference

## Family: remap (53 entries)

<a id="Cl_ReMap_LoadMap"></a>
### Cl_ReMap_LoadMap

```
void Cl_ReMap_LoadMap(  )
```
- kind script; VM CLIENT; family remap; source `scripts/vscripts/remap/cl_remap_map.nut`

<a id="ReMap_AddButtonTeleport"></a>
### ReMap_AddButtonTeleport

```
void ReMap_AddButtonTeleport( entity panel, vector destination, vector direction, bool playSound = true )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_ClearClientProps"></a>
### ReMap_ClearClientProps

```
void ReMap_ClearClientProps(  )
```
- kind script; VM CLIENT; family remap; source `scripts/vscripts/remap/cl_remap_objects.nut`

<a id="ReMap_ClearProps"></a>
### ReMap_ClearProps

```
void ReMap_ClearProps(  )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_ClearZiplines"></a>
### ReMap_ClearZiplines

```
void ReMap_ClearZiplines(  )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_ziplines.nut`

<a id="ReMap_ConfigureEntProps"></a>
### ReMap_ConfigureEntProps

```
void ReMap_ConfigureEntProps(  )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateAnimatedCamera"></a>
### ReMap_CreateAnimatedCamera

```
entity ReMap_CreateAnimatedCamera( vector origin, vector angles, float angleOffset = 20.0, float maxLeft = 20.0, float maxRight = 40.0, float rotationTime = 4.0, float transitionTime = 2.0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateBubbleShield"></a>
### ReMap_CreateBubbleShield

```
entity ReMap_CreateBubbleShield( vector origin, vector angles, float scale = 1.0, vector color = < 128, 255, 128 > )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateButton"></a>
### ReMap_CreateButton

```
entity ReMap_CreateButton( vector origin, vector angles, bool visible = true, bool up = true, string useText = "", asset model = REMAP_BUTTON_PANEL_MODEL )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateCameraPath"></a>
### ReMap_CreateCameraPath

```
void ReMap_CreateCameraPath( array<vector> points, array<vector> angles, float fov = 120.0, float transitionTime = 8.0, bool trackTarget = false, vector target = ZERO_VECTOR )
```
- kind script; VM CLIENT; family remap; source `scripts/vscripts/remap/cl_remap_objects.nut`

<a id="ReMap_CreateClientProp"></a>
### ReMap_CreateClientProp

```
entity ReMap_CreateClientProp( asset model, vector origin, vector angles, float scale = 1.0 )
```
- kind script; VM CLIENT; family remap; source `scripts/vscripts/remap/cl_remap_objects.nut`

<a id="ReMap_CreateDoor"></a>
### ReMap_CreateDoor

```
void ReMap_CreateDoor( vector origin, vector angles, int type = REMAP_DOOR_SINGLE, bool gold = false, bool spawnOpen = false )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateJumpPad"></a>
### ReMap_CreateJumpPad

```
entity ReMap_CreateJumpPad( vector origin, vector angles, bool allowMantle = true, float fadeDistance = 50000.0, int realmId = -1, float scale = 1.0, float launchVelocity = 1000.0, float forwardScale = 1.7, float radius = 45.0, bool doubleJump = true )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateJumpTower"></a>
### ReMap_CreateJumpTower

```
void ReMap_CreateJumpTower( vector origin, vector angles, float height = 2000.0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateJumpTowerGameplay"></a>
### ReMap_CreateJumpTowerGameplay

```
void ReMap_CreateJumpTowerGameplay( vector origin, vector angles, float height = 2000.0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateLootBin"></a>
### ReMap_CreateLootBin

```
entity ReMap_CreateLootBin( vector origin, vector angles, int skin = 0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateProp"></a>
### ReMap_CreateProp

```
entity ReMap_CreateProp( asset model, vector origin, vector angles, bool allowMantle = true, float fadeDistance = 50000.0, int realmId = -1, float scale = 1.0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateRespawnHeal"></a>
### ReMap_CreateRespawnHeal

```
void ReMap_CreateRespawnHeal( vector origin, int healType = REMAP_HEAL_MEDKIT, float respawnTime = 6.0, float healDuration = 5.0, int healAmount = 25, bool progressive = true )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateSound"></a>
### ReMap_CreateSound

```
entity ReMap_CreateSound( vector origin, string soundName, float radius = 0.0, bool isWaveAmbient = false, bool enabled = true, array<vector> polylinePoints = [] )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateSpawnPoint"></a>
### ReMap_CreateSpawnPoint

```
entity ReMap_CreateSpawnPoint( vector origin, vector angles, int teamNumber = 0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateSpeedBoost"></a>
### ReMap_CreateSpeedBoost

```
void ReMap_CreateSpeedBoost( vector origin, vector color = < 255, 255, 255 >, float respawnTime = 5.0, float strength = 0.35, float duration = 3.0, float fadeTime = 0.0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateTeleportButton"></a>
### ReMap_CreateTeleportButton

```
void ReMap_CreateTeleportButton( vector origin, vector angles, bool up, vector destination, vector direction, string message = "", string subMessage = "", int messageType = 4, float duration = 5.0, string token = " ", bool playSound = true )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateTextInfoPanel"></a>
### ReMap_CreateTextInfoPanel

```
void ReMap_CreateTextInfoPanel( string title, string description, vector origin, vector angles, bool showPin = true, float textScale = 1.0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateTrigger"></a>
### ReMap_CreateTrigger

```
entity ReMap_CreateTrigger( vector origin, vector angles, float radius, float halfHeight, bool debugDraw = false, int realmId = -1 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateWeaponRack"></a>
### ReMap_CreateWeaponRack

```
entity ReMap_CreateWeaponRack( vector origin, vector angles, string weaponName, float respawnTime = 0.5 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateWindowHint"></a>
### ReMap_CreateWindowHint

```
entity ReMap_CreateWindowHint( vector origin, float halfHeight, float halfWidth, vector right )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_CreateZipline"></a>
### ReMap_CreateZipline

```
void ReMap_CreateZipline( vector startOrigin, vector startAngles, vector endOrigin, vector endAngles, int startProfile = REMAP_ZIPLINE_END_ARM, int endProfile = REMAP_ZIPLINE_END_ARM, bool vertical = false, float width = 2.0, float speedScale = 1.0, float startArmHeight = 180.0, float endArmHeight = 180.0, bool pushOffInDirectionX = false, float lengthScale = 1.0, float pushOffAngle = 0.0, float fadeDistance = -1.0, float ziplineScale = 1.0, bool preserveVelocity = false, bool dropToBottom = true, float startAutoDetachDistance = 100.0, float endAutoDetachDistance = 100.0, bool restPoint = false, bool detachEndOnSpawn = false, bool detachEndOnUse = false )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_ziplines.nut`

<a id="REMAP_DOOR_DOUBLE"></a>
### REMAP_DOOR_DOUBLE

```
const int REMAP_DOOR_DOUBLE = 1
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_DOOR_HORIZONTAL"></a>
### REMAP_DOOR_HORIZONTAL

```
const int REMAP_DOOR_HORIZONTAL = 3
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_DOOR_SINGLE"></a>
### REMAP_DOOR_SINGLE

```
const int REMAP_DOOR_SINGLE = 0
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_DOOR_VERTICAL"></a>
### REMAP_DOOR_VERTICAL

```
const int REMAP_DOOR_VERTICAL = 2
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_HEAL_BATTERY"></a>
### REMAP_HEAL_BATTERY

```
const int REMAP_HEAL_BATTERY = 1
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_HEAL_CELL"></a>
### REMAP_HEAL_CELL

```
const int REMAP_HEAL_CELL = 3
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_HEAL_MEDKIT"></a>
### REMAP_HEAL_MEDKIT

```
const int REMAP_HEAL_MEDKIT = 0
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_HEAL_PHOENIX"></a>
### REMAP_HEAL_PHOENIX

```
const int REMAP_HEAL_PHOENIX = 4
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_HEAL_SYRINGE"></a>
### REMAP_HEAL_SYRINGE

```
const int REMAP_HEAL_SYRINGE = 2
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_LiveDelete"></a>
### ReMap_LiveDelete

```
void ReMap_LiveDelete( string liveId )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_LiveMove"></a>
### ReMap_LiveMove

```
void ReMap_LiveMove( string liveId, vector origin, vector angles )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_LiveProp"></a>
### ReMap_LiveProp

```
entity ReMap_LiveProp( string liveId, asset model, vector origin, vector angles, bool allowMantle = true, float scale = 1.0 )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_LOAD_MAP"></a>
### REMAP_LOAD_MAP

```
const bool REMAP_LOAD_MAP = false
```
- kind script; VM SERVER, CLIENT; family remap; const; source `scripts/vscripts/remap/sh_remap.nut`

<a id="ReMap_NewLocPair"></a>
### ReMap_NewLocPair

```
LocPair ReMap_NewLocPair( vector origin, vector angles )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_OpenEntDoorAtSpawn"></a>
### ReMap_OpenEntDoorAtSpawn

```
void ReMap_OpenEntDoorAtSpawn( string scriptName )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_PrecacheZiplines"></a>
### ReMap_PrecacheZiplines

```
void ReMap_PrecacheZiplines(  )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_ziplines.nut`

<a id="ReMap_RegisterTextInfoPanelCallbacks"></a>
### ReMap_RegisterTextInfoPanelCallbacks

```
void ReMap_RegisterTextInfoPanelCallbacks(  )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_TeleportPlayer"></a>
### ReMap_TeleportPlayer

```
void ReMap_TeleportPlayer( entity player, vector destination, vector direction, bool playSound )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="ReMap_UpdatePlayerStart"></a>
### ReMap_UpdatePlayerStart

```
entity ReMap_UpdatePlayerStart( vector origin, vector angles )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_objects.nut`

<a id="REMAP_ZIPLINE_END_ARM"></a>
### REMAP_ZIPLINE_END_ARM

```
const int REMAP_ZIPLINE_END_ARM = 1
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_ziplines.nut`

<a id="REMAP_ZIPLINE_END_NONE"></a>
### REMAP_ZIPLINE_END_NONE

```
const int REMAP_ZIPLINE_END_NONE = 0
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_ziplines.nut`

<a id="REMAP_ZIPLINE_END_SUPPORT"></a>
### REMAP_ZIPLINE_END_SUPPORT

```
const int REMAP_ZIPLINE_END_SUPPORT = 2
```
- kind script; VM SERVER; family remap; const; source `scripts/vscripts/remap/sv_remap_ziplines.nut`

<a id="Sh_ReMap_Clear"></a>
### Sh_ReMap_Clear

```
void Sh_ReMap_Clear(  )
```
- kind script; VM SERVER, CLIENT; family remap; source `scripts/vscripts/remap/sh_remap.nut`

<a id="Sh_ReMap_Init"></a>
### Sh_ReMap_Init

```
void Sh_ReMap_Init(  )
```
- kind script; VM SERVER, CLIENT; family remap; source `scripts/vscripts/remap/sh_remap.nut`

<a id="Sh_ReMap_PrecacheMap"></a>
### Sh_ReMap_PrecacheMap

```
void Sh_ReMap_PrecacheMap(  )
```
- kind script; VM SERVER, CLIENT; family remap; source `scripts/vscripts/remap/sh_remap.nut`

<a id="Sv_ReMap_LoadMap"></a>
### Sv_ReMap_LoadMap

```
void Sv_ReMap_LoadMap(  )
```
- kind script; VM SERVER; family remap; source `scripts/vscripts/remap/sv_remap_map.nut`
