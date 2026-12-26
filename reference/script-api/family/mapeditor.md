# S30 script API reference

## Family: mapeditor (111 entries)

<a id="eMapEditKind"></a>
### eMapEditKind

```
enum eMapEditKind
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; enum; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

```
PROP
SPECIAL
ZIPLINE
```

<a id="ePackRefusal"></a>
### ePackRefusal

```
enum ePackRefusal
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; enum; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

```
FAILED
ADMIN_ONLY
REJECTED
```

<a id="MAPEDIT_ANGLE_LIMIT"></a>
### MAPEDIT_ANGLE_LIMIT

```
const float MAPEDIT_ANGLE_LIMIT = 1000000.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_ANGLE_STEP"></a>
### MAPEDIT_ANGLE_STEP

```
const int MAPEDIT_ANGLE_STEP = 15
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_AUTOSAVE_DELAY"></a>
### MAPEDIT_AUTOSAVE_DELAY

```
const float MAPEDIT_AUTOSAVE_DELAY = 3.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_DOOR_DOUBLE_GAP"></a>
### MAPEDIT_DOOR_DOUBLE_GAP

```
const float MAPEDIT_DOOR_DOUBLE_GAP = 64.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_DOOR_MODEL"></a>
### MAPEDIT_DOOR_MODEL

```
const asset MAPEDIT_DOOR_MODEL = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_GHOST_CUT_DIST"></a>
### MAPEDIT_GHOST_CUT_DIST

```
const float MAPEDIT_GHOST_CUT_DIST = 600.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Past this jump the preview cuts instead of sliding, so looking from a near wall to the skybox does not drag the model across the level.

<a id="MAPEDIT_GHOST_SMOOTH_TIME"></a>
### MAPEDIT_GHOST_SMOOTH_TIME

```
const float MAPEDIT_GHOST_SMOOTH_TIME = 0.05
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Seconds for the drawn preview to catch up to where the trace says it goes.

<a id="MapEdit_IsFiniteCoord"></a>
### MapEdit_IsFiniteCoord

```
bool MapEdit_IsFiniteCoord( float v )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEdit_IsFloatToken"></a>
### MapEdit_IsFloatToken

```
bool MapEdit_IsFloatToken( string s )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEdit_IsIntToken"></a>
### MapEdit_IsIntToken

```
bool MapEdit_IsIntToken( string s )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MAPEDIT_JUMP_PAD_BELOW"></a>
### MAPEDIT_JUMP_PAD_BELOW

```
const float MAPEDIT_JUMP_PAD_BELOW = 16.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_JUMP_PAD_HEIGHT"></a>
### MAPEDIT_JUMP_PAD_HEIGHT

```
const float MAPEDIT_JUMP_PAD_HEIGHT = 32.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_JUMP_PAD_MODEL"></a>
### MAPEDIT_JUMP_PAD_MODEL

```
const asset MAPEDIT_JUMP_PAD_MODEL = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Palette recipe models: the server spawns them, the client previews them.

<a id="MAPEDIT_JUMP_PAD_RADIUS"></a>
### MAPEDIT_JUMP_PAD_RADIUS

```
const float MAPEDIT_JUMP_PAD_RADIUS = 32.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_JUMP_PAD_VELOCITY"></a>
### MAPEDIT_JUMP_PAD_VELOCITY

```
const float MAPEDIT_JUMP_PAD_VELOCITY = 1150.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_JUMP_PAD_VERT"></a>
### MAPEDIT_JUMP_PAD_VERT

```
const float MAPEDIT_JUMP_PAD_VERT = 2.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_LAZY_PRECACHE_MAX"></a>
### MAPEDIT_LAZY_PRECACHE_MAX

```
const int MAPEDIT_LAZY_PRECACHE_MAX = 1536
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Everything else is precached one model at a time, when it is first picked (client) or first placed (server). Late precache is the proven path; this caps how far one level can push the model table that way.

<a id="MAPEDIT_LAZY_PRECACHE_PER_PLAYER"></a>
### MAPEDIT_LAZY_PRECACHE_PER_PLAYER

```
const int MAPEDIT_LAZY_PRECACHE_PER_PLAYER = 256
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_LOOT_BIN_MODEL"></a>
### MAPEDIT_LOOT_BIN_MODEL

```
const asset MAPEDIT_LOOT_BIN_MODEL = $" "
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_MAX_PLACE_DIST"></a>
### MAPEDIT_MAX_PLACE_DIST

```
const float MAPEDIT_MAX_PLACE_DIST = 4096.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_MODEL_REQUEST_RETRY"></a>
### MAPEDIT_MODEL_REQUEST_RETRY

```
const float MAPEDIT_MODEL_REQUEST_RETRY = 2.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_MODEL_REQUESTS_PER_SEC"></a>
### MAPEDIT_MODEL_REQUESTS_PER_SEC

```
const int MAPEDIT_MODEL_REQUESTS_PER_SEC = 12
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MapEdit_NormalizeAngle360"></a>
### MapEdit_NormalizeAngle360

```
float MapEdit_NormalizeAngle360( float a )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEdit_PackFromConsole"></a>
### MapEdit_PackFromConsole

```
void MapEdit_PackFromConsole( string mapName )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEdit_ParsePlacementArgs"></a>
### MapEdit_ParsePlacementArgs

```
bool MapEdit_ParsePlacementArgs( entity player, array< string > args, MapEditPlacement desc )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MAPEDIT_PLACE_RATE_MAX"></a>
### MAPEDIT_PLACE_RATE_MAX

```
const int MAPEDIT_PLACE_RATE_MAX = 10
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_PLACE_RATE_WINDOW"></a>
### MAPEDIT_PLACE_RATE_WINDOW

```
const float MAPEDIT_PLACE_RATE_WINDOW = 1.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_PRECACHE_MAX"></a>
### MAPEDIT_PRECACHE_MAX

```
const int MAPEDIT_PRECACHE_MAX = 256
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Models precached for the editor, on top of everything the map already precaches. Kept small on purpose: model indices past 8192 leave the client's inline precache array and land in a shadow buffer, and a big map plus a big editor list is enough to cross that line and take the client down during signon. Raising this needs the resulting index range measured first.

<a id="MAPEDIT_PROP_CAP_GLOBAL"></a>
### MAPEDIT_PROP_CAP_GLOBAL

```
const int MAPEDIT_PROP_CAP_GLOBAL = 1500
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_PROP_CAP_PLAYER"></a>
### MAPEDIT_PROP_CAP_PLAYER

```
const int MAPEDIT_PROP_CAP_PLAYER = 300
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MapEdit_Reject"></a>
### MapEdit_Reject

```
void MapEdit_Reject( entity player, string reason )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEdit_Report"></a>
### MapEdit_Report

```
void MapEdit_Report( entity player, string msg )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MAPEDIT_RESTORE_PER_FRAME"></a>
### MAPEDIT_RESTORE_PER_FRAME

```
const int MAPEDIT_RESTORE_PER_FRAME = 16
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_SAVE_CMD_COOLDOWN"></a>
### MAPEDIT_SAVE_CMD_COOLDOWN

```
const float MAPEDIT_SAVE_CMD_COOLDOWN = 2.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_SAVE_SLOTS"></a>
### MAPEDIT_SAVE_SLOTS

```
const int MAPEDIT_SAVE_SLOTS = 5
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Saved layouts: one auto slot per map plus numbered slots.

<a id="MapEdit_SetHudSuppressed"></a>
### MapEdit_SetHudSuppressed

```
void MapEdit_SetHudSuppressed( bool suppressed )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`
- A full-screen editor menu owns the screen while it is open.

<a id="MapEdit_SV_PackReady"></a>
### MapEdit_SV_PackReady

```
void MapEdit_SV_PackReady( entity player, int bit )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`
- The client's pack-loaded acknowledgement; nothing on the server depends on it.

<a id="MapEdit_SV_RequestModel"></a>
### MapEdit_SV_RequestModel

```
void MapEdit_SV_RequestModel( entity player, int catalogId )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`
- A browser pick of a model nobody has placed yet: precache it and tell the player.

<a id="MAPEDIT_TOOL_SLOT"></a>
### MAPEDIT_TOOL_SLOT

```
const int MAPEDIT_TOOL_SLOT = 3
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- WEAPON_INVENTORY_SLOT_PRIMARY_3; the UI VM has no weapon slot constants.

<a id="MAPEDIT_TOOL_WEAPON"></a>
### MAPEDIT_TOOL_WEAPON

```
const string MAPEDIT_TOOL_WEAPON = " "
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Holding the editor tool is build mode. Slot 3 is the utility slot on both engines; the sling slot 4 is the anti-titan slot on the S3 server.

<a id="MAPEDIT_TRACE_DIST"></a>
### MAPEDIT_TRACE_DIST

```
const float MAPEDIT_TRACE_DIST = 4000.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Client tool

<a id="MapEdit_TryPlaceFromClient"></a>
### MapEdit_TryPlaceFromClient

```
bool MapEdit_TryPlaceFromClient( entity player, MapEditPlacement desc, bool clearRedo = true )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`
- Client-driven placement: reach, rate, freeze, validation, budget.

<a id="MAPEDIT_UNDO_DEPTH"></a>
### MAPEDIT_UNDO_DEPTH

```
const int MAPEDIT_UNDO_DEPTH = 64
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_WORLD_LIMIT"></a>
### MAPEDIT_WORLD_LIMIT

```
const float MAPEDIT_WORLD_LIMIT = 262144.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_Z_LIMIT"></a>
### MAPEDIT_Z_LIMIT

```
const float MAPEDIT_Z_LIMIT = 2048.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_Z_STEP"></a>
### MAPEDIT_Z_STEP

```
const float MAPEDIT_Z_STEP = 16.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MAPEDIT_ZIPLINE_MAX_DIST"></a>
### MAPEDIT_ZIPLINE_MAX_DIST

```
const float MAPEDIT_ZIPLINE_MAX_DIST = 8192.0
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; const; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- Extended palette / zipline

<a id="MapEditInfo_Add"></a>
### MapEditInfo_Add

```
void MapEditInfo_Add( array< int > ids )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor_modelinfo.nut`

<a id="MapEditInfo_OnDisconnect"></a>
### MapEditInfo_OnDisconnect

```
void MapEditInfo_OnDisconnect( entity player )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor_modelinfo.nut`

<a id="MapEditInfo_Send"></a>
### MapEditInfo_Send

```
void MapEditInfo_Send( entity player )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor_modelinfo.nut`

<a id="MapEditor_ClientInit"></a>
### MapEditor_ClientInit

```
void MapEditor_ClientInit(  )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="MapEditor_GetPlayerPropCount"></a>
### MapEditor_GetPlayerPropCount

```
int MapEditor_GetPlayerPropCount( entity player )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEditor_GetPropCount"></a>
### MapEditor_GetPropCount

```
int MapEditor_GetPropCount(  )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEditor_IsEnabled"></a>
### MapEditor_IsEnabled

```
bool MapEditor_IsEnabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MapEditor_IsFrozenFor"></a>
### MapEditor_IsFrozenFor

```
bool MapEditor_IsFrozenFor( entity player )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEditor_IsModelOffered"></a>
### MapEditor_IsModelOffered

```
bool MapEditor_IsModelOffered( int catalogId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`
- Offered = in the networked model table, so it may reach CreateClientSidePropDynamic. The client cannot add to that table: a model the map or a loaded pack provides is asked of the server, and becomes offered once the server's precache has arrived.

<a id="MapEditor_ModelBounds"></a>
### MapEditor_ModelBounds

```
array< vector > MapEditor_ModelBounds( int catalogId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`
- [ mins, maxs ] in model space, or empty until the server has sent them.

<a id="MapEditor_Palette_ServerInit"></a>
### MapEditor_Palette_ServerInit

```
void MapEditor_Palette_ServerInit(  )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor_palette.nut`

<a id="MapEditor_PreviewModelFor"></a>
### MapEditor_PreviewModelFor

```
asset MapEditor_PreviewModelFor( int catalogId, int specialId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="MapEditor_ServerInit"></a>
### MapEditor_ServerInit

```
void MapEditor_ServerInit(  )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor.nut`

<a id="MapEditor_SetSelectedModel"></a>
### MapEditor_SetSelectedModel

```
void MapEditor_SetSelectedModel( int catalogId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="MapEditor_SharedInit"></a>
### MapEditor_SharedInit

```
void MapEditor_SharedInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`

<a id="MapEditorCatalog_Count"></a>
### MapEditorCatalog_Count

```
int MapEditorCatalog_Count(  )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetActivePackMask"></a>
### MapEditorCatalog_GetActivePackMask

```
int MapEditorCatalog_GetActivePackMask(  )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetAvailableCategoryEntries"></a>
### MapEditorCatalog_GetAvailableCategoryEntries

```
array< MapEditorCatalogEntry > MapEditorCatalog_GetAvailableCategoryEntries( string category, string mapName )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetCategories"></a>
### MapEditorCatalog_GetCategories

```
array< string > MapEditorCatalog_GetCategories(  )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetCategoriesByTier"></a>
### MapEditorCatalog_GetCategoriesByTier

```
array< string > MapEditorCatalog_GetCategoriesByTier( string tier )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetCategoryEntries"></a>
### MapEditorCatalog_GetCategoryEntries

```
array< MapEditorCatalogEntry > MapEditorCatalog_GetCategoryEntries( string category )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetEntry"></a>
### MapEditorCatalog_GetEntry

```
MapEditorCatalogEntry ornull MapEditorCatalog_GetEntry( int id )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetFirstAvailable"></a>
### MapEditorCatalog_GetFirstAvailable

```
MapEditorCatalogEntry ornull MapEditorCatalog_GetFirstAvailable( string mapName, string tier )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetMapBit"></a>
### MapEditorCatalog_GetMapBit

```
int MapEditorCatalog_GetMapBit( string mapName )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_GetMapNameForBit"></a>
### MapEditorCatalog_GetMapNameForBit

```
string MapEditorCatalog_GetMapNameForBit( int bit )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_Init"></a>
### MapEditorCatalog_Init

```
void MapEditorCatalog_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_IsAvailableOnMap"></a>
### MapEditorCatalog_IsAvailableOnMap

```
bool MapEditorCatalog_IsAvailableOnMap( MapEditorCatalogEntry entry, string mapName )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_IsModelAvailableOnMap"></a>
### MapEditorCatalog_IsModelAvailableOnMap

```
bool MapEditorCatalog_IsModelAvailableOnMap( asset model, string mapName )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalog_SetActivePackMask"></a>
### MapEditorCatalog_SetActivePackMask

```
void MapEditorCatalog_SetActivePackMask( int mask )
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

<a id="MapEditorCatalogEntry"></a>
### MapEditorCatalogEntry

```
struct MapEditorCatalogEntry
```
- kind script; VM SERVER, CLIENT, UI; family mapeditor; struct; source `scripts/vscripts/mapeditor/sh_mapeditor_catalog.gnut`

```
int id
string category
string tier
int mapMask
asset model
```

<a id="MapEditPalette_SpawnSpecial"></a>
### MapEditPalette_SpawnSpecial

```
bool MapEditPalette_SpawnSpecial( int recipeId, vector origin, vector angles, array< entity > ents )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor_palette.nut`
- Recipe 6 (light) has no light entity spawn path in this tree.

<a id="MapEditPalette_SpawnZipline"></a>
### MapEditPalette_SpawnZipline

```
bool MapEditPalette_SpawnZipline( vector start, vector end, array< entity > ents )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor_palette.nut`
- The S21 client only knows ziplines as zipline + zipline_end. A move_rope with Zipline=1 reaches it as a plain rope, which its zipline code then calls through a zipline vtable slot the rope class does not have.

<a id="MapEditPlacement"></a>
### MapEditPlacement

```
struct MapEditPlacement
```
- kind script; VM SERVER; family mapeditor; struct; source `scripts/vscripts/mapeditor/sh_mapeditor.gnut`
- One user action; every entity it spawned shares the placement's group.

```
int kind
int id
vector origin
vector angles
vector endOrigin
```

<a id="MapEditPrefs_OnDisconnect"></a>
### MapEditPrefs_OnDisconnect

```
void MapEditPrefs_OnDisconnect( entity player )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor_prefs.nut`

<a id="MapEditPrefs_ServerInit"></a>
### MapEditPrefs_ServerInit

```
void MapEditPrefs_ServerInit(  )
```
- kind script; VM SERVER; family mapeditor; source `scripts/vscripts/mapeditor/_mapeditor_prefs.nut`

<a id="MapEditPreview_Debug"></a>
### MapEditPreview_Debug

```
string MapEditPreview_Debug(  )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`
- One line of live state for the agent link / console.

<a id="MapEditPreview_Init"></a>
### MapEditPreview_Init

```
void MapEditPreview_Init(  )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`

<a id="ServerCallback_MapEdit_Fav"></a>
### ServerCallback_MapEdit_Fav

```
void ServerCallback_MapEdit_Fav( int id )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="ServerCallback_MapEdit_FavClear"></a>
### ServerCallback_MapEdit_FavClear

```
void ServerCallback_MapEdit_FavClear(  )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="ServerCallback_MapEdit_Hotbar"></a>
### ServerCallback_MapEdit_Hotbar

```
void ServerCallback_MapEdit_Hotbar( int slot, int kind, int id, vector angles )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="ServerCallback_MapEdit_ModelInfo"></a>
### ServerCallback_MapEdit_ModelInfo

```
void ServerCallback_MapEdit_ModelInfo( int id, int collision, vector size, vector center )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="ServerCallback_MapEdit_ModelReady"></a>
### ServerCallback_MapEdit_ModelReady

```
void ServerCallback_MapEdit_ModelReady( int catalogId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="ServerCallback_MapEdit_Opts"></a>
### ServerCallback_MapEdit_Opts

```
void ServerCallback_MapEdit_Opts( int opts )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="ServerCallback_MapEdit_PackLoad"></a>
### ServerCallback_MapEdit_PackLoad

```
void ServerCallback_MapEdit_PackLoad( int bit )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="ServerCallback_MapEdit_PackRefused"></a>
### ServerCallback_MapEdit_PackRefused

```
void ServerCallback_MapEdit_PackRefused( int bit, int reason )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="ServerCallback_MapEdit_Restored"></a>
### ServerCallback_MapEdit_Restored

```
void ServerCallback_MapEdit_Restored( int placed, int kept, int slot )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`
- slot 0 is the autosave, 1-5 the numbered save slots.

<a id="UIToClient_MapEditor_AssignSlot"></a>
### UIToClient_MapEditor_AssignSlot

```
void UIToClient_MapEditor_AssignSlot( int slot, int catalogId, int specialId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="UIToClient_MapEditor_ClearSlot"></a>
### UIToClient_MapEditor_ClearSlot

```
void UIToClient_MapEditor_ClearSlot( int slot )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="UIToClient_MapEditor_SetFav"></a>
### UIToClient_MapEditor_SetFav

```
void UIToClient_MapEditor_SetFav( int catalogId, bool on )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="UIToClient_MapEditor_SetModel"></a>
### UIToClient_MapEditor_SetModel

```
void UIToClient_MapEditor_SetModel( int catalogId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="UIToClient_MapEditor_SetOpts"></a>
### UIToClient_MapEditor_SetOpts

```
void UIToClient_MapEditor_SetOpts( int opts )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`

<a id="UIToClient_MapEditor_SetSpecial"></a>
### UIToClient_MapEditor_SetSpecial

```
void UIToClient_MapEditor_SetSpecial( int recipeId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`
- Recipe ids match the server palette: 1 jump pad, 2 door, 3 double door, 4 loot bin, 5 launch effect.

<a id="UIToClient_MapEditor_SyncUI"></a>
### UIToClient_MapEditor_SyncUI

```
void UIToClient_MapEditor_SyncUI(  )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor.nut`
- Menu open: the UI VM asks for everything the client owns.

<a id="UIToClient_MapEditPreview_Close"></a>
### UIToClient_MapEditPreview_Close

```
void UIToClient_MapEditPreview_Close(  )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`

<a id="UIToClient_MapEditPreview_Open"></a>
### UIToClient_MapEditPreview_Open

```
void UIToClient_MapEditPreview_Open(  )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`

<a id="UIToClient_MapEditPreview_Orbit"></a>
### UIToClient_MapEditPreview_Orbit

```
void UIToClient_MapEditPreview_Orbit( float dYaw, float dPitch )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`

<a id="UIToClient_MapEditPreview_Pan"></a>
### UIToClient_MapEditPreview_Pan

```
void UIToClient_MapEditPreview_Pan( float dx, float dy )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`
- dx/dy are fractions of the preview height, so a drag feels the same at any zoom.

<a id="UIToClient_MapEditPreview_Reset"></a>
### UIToClient_MapEditPreview_Reset

```
void UIToClient_MapEditPreview_Reset(  )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`

<a id="UIToClient_MapEditPreview_SetModel"></a>
### UIToClient_MapEditPreview_SetModel

```
void UIToClient_MapEditPreview_SetModel( int catalogId, int specialId )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`

<a id="UIToClient_MapEditPreview_SetOptions"></a>
### UIToClient_MapEditPreview_SetOptions

```
void UIToClient_MapEditPreview_SetOptions( bool spin, bool autoFit, int lightPreset )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`

<a id="UIToClient_MapEditPreview_SetRect"></a>
### UIToClient_MapEditPreview_SetRect

```
void UIToClient_MapEditPreview_SetRect( float x, float y, float w, float h )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`

<a id="UIToClient_MapEditPreview_Zoom"></a>
### UIToClient_MapEditPreview_Zoom

```
void UIToClient_MapEditPreview_Zoom( float factor )
```
- kind script; VM CLIENT; family mapeditor; source `scripts/vscripts/mapeditor/cl_mapeditor_preview.nut`
