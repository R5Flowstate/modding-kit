# S30 script API reference

## Family: custom_maps (33 entries)

<a id="Create_Invis_Button"></a>
### Create_Invis_Button

```
entity Create_Invis_Button( vector pos, vector ang, bool up )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="CreateEditorProp"></a>
### CreateEditorProp

```
entity ornull CreateEditorProp( asset a, vector pos, vector ang, bool mantle = false, float fade = 2000, float unused = -1 )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="CreatePanelText"></a>
### CreatePanelText

```
void CreatePanelText( entity player, string title, string text, vector origin, vector angles, bool showPin, float textScale, int id = 0 )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="eMapEditorDoorType"></a>
### eMapEditorDoorType

```
enum eMapEditorDoorType
```
- kind script; VM SERVER; family custom_maps; enum; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

```
Single
Double
Vertical
Horizontal
```

<a id="FIRINGRANGE_BUTTON_SOUND"></a>
### FIRINGRANGE_BUTTON_SOUND

```
const string FIRINGRANGE_BUTTON_SOUND = " "
```
- kind script; VM SERVER; family custom_maps; const; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_AssignCharacter"></a>
### FSMM_AssignCharacter

```
void FSMM_AssignCharacter( entity player, string characterRef )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_AssignCharacterFlavor"></a>
### FSMM_AssignCharacterFlavor

```
void FSMM_AssignCharacterFlavor( entity player, ItemFlavor character )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_GetGen"></a>
### FSMM_GetGen

```
int FSMM_GetGen( entity player )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_GetRunTime"></a>
### FSMM_GetRunTime

```
int FSMM_GetRunTime( entity player )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_GivePilotMovement"></a>
### FSMM_GivePilotMovement

```
void FSMM_GivePilotMovement( entity player )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_HasPilotMovement"></a>
### FSMM_HasPilotMovement

```
bool FSMM_HasPilotMovement( entity player )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`
- Wallrun and double jump for the Titanfall-style segments, granted as player settings mods.

<a id="FSMM_IsMovementMapPlaylist"></a>
### FSMM_IsMovementMapPlaylist

```
bool FSMM_IsMovementMapPlaylist( string playlist )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_ServerInit"></a>
### FSMM_ServerInit

```
void FSMM_ServerInit(  )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_SetGen"></a>
### FSMM_SetGen

```
void FSMM_SetGen( entity player, var value )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_SetRunTime"></a>
### FSMM_SetRunTime

```
void FSMM_SetRunTime( entity player, var value )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="FSMM_TakePilotMovement"></a>
### FSMM_TakePilotMovement

```
void FSMM_TakePilotMovement( entity player )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="InitFallingForever"></a>
### InitFallingForever

```
void InitFallingForever(  )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_custom_falling_forever.nut`

<a id="Invis_Button"></a>
### Invis_Button

```
void Invis_Button( vector pos, vector ang, bool up, vector destination, vector direction, string message = "", string submessage = "", int type = 4, float duration = 5.0, string token = " ", bool addToArray = false )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="MapEditor_CreateFuncWindowHint"></a>
### MapEditor_CreateFuncWindowHint

```
entity MapEditor_CreateFuncWindowHint( vector origin, float halfheight, float halfwidth, vector right, bool addToArray = false )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="MapEditor_CreateJumpPad"></a>
### MapEditor_CreateJumpPad

```
entity MapEditor_CreateJumpPad( entity jumpPad, bool addToArray = false )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`
- The map builds a jump pad as a plain prop; swap it for a live neutral pad on the same spot.

<a id="MapEditor_CreateLinkedZipline"></a>
### MapEditor_CreateLinkedZipline

```
void MapEditor_CreateLinkedZipline( array< vector > nodes, bool addToArray = false )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`
- A linked zipline is one two-point zipline per straight run of its nodes. A rope with the zipline keys is not used: the client faults in its zipline search on one.

<a id="MapEditor_CreateLootBin"></a>
### MapEditor_CreateLootBin

```
entity MapEditor_CreateLootBin( vector origin, vector angles, int skin = 0, bool addToArray = false )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="MapEditor_CreateProp"></a>
### MapEditor_CreateProp

```
entity MapEditor_CreateProp( asset a, vector pos, vector ang, bool mantle = false, float fade = 5000, int realm = -1, float scale = 1, bool addToArray = false )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="MapEditor_CreateTextInfoPanel"></a>
### MapEditor_CreateTextInfoPanel

```
void MapEditor_CreateTextInfoPanel( string title, string text, vector origin, vector angles, bool showPin, float textScale )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="MapEditor_CreateTrigger"></a>
### MapEditor_CreateTrigger

```
entity MapEditor_CreateTrigger( vector origin, vector angles, float radius, float totalheight, bool debugdraw = false, bool addToArray = false, int realm = -1 )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="MapEditor_CreateZiplineFromUnity"></a>
### MapEditor_CreateZiplineFromUnity

```
array< entity > MapEditor_CreateZiplineFromUnity( vector originStart, vector anglesStart, vector originEnd, vector anglesEnd, bool isVertical, float fadeDistance, float scale, float width, float speedScale, float lengthScale, int preserveVelocity, int dropToBottom, float startAutoDetachDistance, float endAutoDetachDistance, bool restPoint, int pushOffInDirectionX, bool isMoving, int detachEndOnSpawn, int detachEndOnUse, array< vector > optionalPanelsOrigin = [], array< vector > optionalPanelsAngles = [], array< asset > optionalPanelsSkin = [], float panelTimerMin = 32.0, float panelTimerMax = 60, int panelMaxUse = 0, bool addToArray = false )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`
- Panel arguments are accepted for call compatibility; these maps never pass panels.

<a id="MapEditor_SpawnDoor"></a>
### MapEditor_SpawnDoor

```
array< entity > MapEditor_SpawnDoor( vector org, vector ang, int type, bool gold = false, bool spawnOpen = false, bool addToArray = false )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`

<a id="rankupmap_init"></a>
### rankupmap_init

```
void rankupmap_init(  )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_custom_rankupmap.nut`

<a id="RecordingData"></a>
### RecordingData

```
struct RecordingData
```
- kind script; VM SERVER; family custom_maps; struct; source `scripts/vscripts/custom_maps/_custom_falling_forever.nut`

```
vector startPos
vector startAng
float restoreHeight = 999999
SimpleState& restoreState
var anim
```

<a id="ServerCallback_SetTimer"></a>
### ServerCallback_SetTimer

```
void ServerCallback_SetTimer( int currentTime )
```
- kind script; VM CLIENT; family custom_maps; source `scripts/vscripts/custom_maps/cl_custom_falling_forever.nut`

<a id="SimpleState"></a>
### SimpleState

```
struct SimpleState
```
- kind script; VM SERVER; family custom_maps; struct; source `scripts/vscripts/custom_maps/_custom_falling_forever.nut`

```
vector pos
vector ang
vector vel
```

<a id="strafeitmap_init"></a>
### strafeitmap_init

```
void strafeitmap_init(  )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_custom_strafeitmap.nut`

<a id="TeleportFRPlayer"></a>
### TeleportFRPlayer

```
void TeleportFRPlayer( entity player, vector pos, vector ang )
```
- kind script; VM SERVER; family custom_maps; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`
