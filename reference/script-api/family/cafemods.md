# S30 script API reference

## Family: cafemods (60 entries)

<a id="CAFE_ITEM_KIND_JUMPPAD"></a>
### CAFE_ITEM_KIND_JUMPPAD

```
const int CAFE_ITEM_KIND_JUMPPAD = 2
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CAFE_ITEM_KIND_LOOT"></a>
### CAFE_ITEM_KIND_LOOT

```
const int CAFE_ITEM_KIND_LOOT = 1
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CAFE_ITEM_KIND_MAGGIE"></a>
### CAFE_ITEM_KIND_MAGGIE

```
const int CAFE_ITEM_KIND_MAGGIE = 3
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CAFE_ITEM_KIND_MODEL"></a>
### CAFE_ITEM_KIND_MODEL

```
const int CAFE_ITEM_KIND_MODEL = 0
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`
- Spawn kind

<a id="CAFE_ITEMS_DEFAULT_WEAPON"></a>
### CAFE_ITEMS_DEFAULT_WEAPON

```
const string CAFE_ITEMS_DEFAULT_WEAPON = " "
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`
- Default give-weapon (R-301)

<a id="CafeItems_FindIndex"></a>
### CafeItems_FindIndex

```
int CafeItems_FindIndex( string id )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CafeItems_GetCount"></a>
### CafeItems_GetCount

```
int CafeItems_GetCount(  )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CafeItems_GetDefaultWeapon"></a>
### CafeItems_GetDefaultWeapon

```
string CafeItems_GetDefaultWeapon(  )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CafeItems_GetId"></a>
### CafeItems_GetId

```
string CafeItems_GetId( int index )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CafeItems_GetKind"></a>
### CafeItems_GetKind

```
int CafeItems_GetKind( int index )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CafeItems_GetLootRef"></a>
### CafeItems_GetLootRef

```
string CafeItems_GetLootRef( int index )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`
- Loot refs for CAFE_ITEM_KIND_LOOT only.

<a id="CafeItems_GetName"></a>
### CafeItems_GetName

```
string CafeItems_GetName( int index )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_items.gnut`

<a id="CafeItems_OnWeaponGiven"></a>
### CafeItems_OnWeaponGiven

```
void CafeItems_OnWeaponGiven( entity player, entity weapon )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_items_weapon.nut`
- Called from freeroam GiveKit / GiveFreeform after a successful give.

<a id="CafeItems_Server_GetPhysics"></a>
### CafeItems_Server_GetPhysics

```
bool CafeItems_Server_GetPhysics(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_items_weapon.nut`

<a id="CafeItems_Server_GetProfileIndex"></a>
### CafeItems_Server_GetProfileIndex

```
int CafeItems_Server_GetProfileIndex(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_items_weapon.nut`

<a id="CafeMod_BangaloreGas_Init"></a>
### CafeMod_BangaloreGas_Init

```
void CafeMod_BangaloreGas_Init(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_bangalore_gas.nut`

<a id="CafeMod_BigBalls_Init"></a>
### CafeMod_BigBalls_Init

```
void CafeMod_BigBalls_Init(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_big_balls.nut`

<a id="CafeMod_BitForIndex"></a>
### CafeMod_BitForIndex

```
int CafeMod_BitForIndex( int index )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CafeMod_CanSpawnEntities"></a>
### CafeMod_CanSpawnEntities

```
bool CafeMod_CanSpawnEntities( int extra = 8 )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_CL_GetBitfield"></a>
### CafeMod_CL_GetBitfield

```
int CafeMod_CL_GetBitfield(  )
```
- kind script; VM CLIENT; family cafemods; source `scripts/vscripts/cafemods/cl_cafemod_sync.nut`

<a id="CafeMod_CL_IsEnabled"></a>
### CafeMod_CL_IsEnabled

```
bool CafeMod_CL_IsEnabled( string id )
```
- kind script; VM CLIENT; family cafemods; source `scripts/vscripts/cafemods/cl_cafemod_sync.nut`

<a id="CafeMod_CL_ItemsState"></a>
### CafeMod_CL_ItemsState

```
void CafeMod_CL_ItemsState( int profileIndex, int physicsOn )
```
- kind script; VM CLIENT; family cafemods; source `scripts/vscripts/cafemods/cl_cafemod_sync.nut`
- Items Weapon profile + physics mirror for DevMenu labels.

<a id="CafeMod_CL_SyncState"></a>
### CafeMod_CL_SyncState

```
void CafeMod_CL_SyncState( int bitfield )
```
- kind script; VM CLIENT; family cafemods; source `scripts/vscripts/cafemods/cl_cafemod_sync.nut`

<a id="CafeMod_CountByScriptName"></a>
### CafeMod_CountByScriptName

```
int CafeMod_CountByScriptName( string scriptName )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_DefineDynamic"></a>
### CafeMod_DefineDynamic

```
void CafeMod_DefineDynamic( int idx, string id, string name )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CafeMod_DisableAll"></a>
### CafeMod_DisableAll

```
void CafeMod_DisableAll( entity issuer = null )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_FakeObits_Init"></a>
### CafeMod_FakeObits_Init

```
void CafeMod_FakeObits_Init(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_fake_obits.nut`

<a id="CafeMod_FakeObits_OnBitsChanged"></a>
### CafeMod_FakeObits_OnBitsChanged

```
void CafeMod_FakeObits_OnBitsChanged( int prevBits, int newBits )
```
- kind script; VM CLIENT; family cafemods; source `scripts/vscripts/cafemods/cl_mod_fake_obits.nut`
- Called from CafeMod_CL_SyncState when bits change.

<a id="CafeMod_FallDmg_Init"></a>
### CafeMod_FallDmg_Init

```
void CafeMod_FallDmg_Init(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_fall_dmg.nut`

<a id="CafeMod_FindIndex"></a>
### CafeMod_FindIndex

```
int CafeMod_FindIndex( string id )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CafeMod_GetBitfield"></a>
### CafeMod_GetBitfield

```
int CafeMod_GetBitfield(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_GetCount"></a>
### CafeMod_GetCount

```
int CafeMod_GetCount(  )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CafeMod_GetId"></a>
### CafeMod_GetId

```
string CafeMod_GetId( int index )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CafeMod_GetName"></a>
### CafeMod_GetName

```
string CafeMod_GetName( int index )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CafeMod_GetTotalCount"></a>
### CafeMod_GetTotalCount

```
int CafeMod_GetTotalCount(  )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CAFEMOD_IDX_BANGALORE_GAS"></a>
### CAFEMOD_IDX_BANGALORE_GAS

```
const int CAFEMOD_IDX_BANGALORE_GAS = 4
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
- Slot 4 = bangalore_gas (smoke -> gas cloud)

<a id="CAFEMOD_IDX_BIG_BALLS"></a>
### CAFEMOD_IDX_BIG_BALLS

```
const int CAFEMOD_IDX_BIG_BALLS = 2
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
- Slot 2 = big_balls (Wrecking Ball 5x model scale)

<a id="CAFEMOD_IDX_FAKE_OBITS"></a>
### CAFEMOD_IDX_FAKE_OBITS

```
const int CAFEMOD_IDX_FAKE_OBITS = 5
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
- Slot 5 = fake_obits (fake kill feed spam, CLIENT)

<a id="CAFEMOD_IDX_FALL_DMG"></a>
### CAFEMOD_IDX_FALL_DMG

```
const int CAFEMOD_IDX_FALL_DMG = 3
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
- Slot 3 = fall_dmg (custom fall damage)

<a id="CAFEMOD_IDX_ITEMS_WEAPON"></a>
### CAFEMOD_IDX_ITEMS_WEAPON

```
const int CAFEMOD_IDX_ITEMS_WEAPON = 6
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
- Slot 6 = items_weapon (spawn model/loot/jumppad/maggie from gun fire)

<a id="CAFEMOD_IDX_MAGGIE_MITOSIS"></a>
### CAFEMOD_IDX_MAGGIE_MITOSIS

```
const int CAFEMOD_IDX_MAGGIE_MITOSIS = 1
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
- Slot 1 = maggie_mitosis (Wrecking Ball spawns child ball every bounce)

<a id="CAFEMOD_IDX_MITOSIS"></a>
### CAFEMOD_IDX_MITOSIS

```
const int CAFEMOD_IDX_MITOSIS = 0
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
- Slot 0 = mitosis (Caustic barrel infinite replicate)

<a id="CafeMod_IsBitSet"></a>
### CafeMod_IsBitSet

```
bool CafeMod_IsBitSet( int bitfield, int index )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CafeMod_IsEnabled"></a>
### CafeMod_IsEnabled

```
bool CafeMod_IsEnabled( string id )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_ItemsWeapon_Init"></a>
### CafeMod_ItemsWeapon_Init

```
void CafeMod_ItemsWeapon_Init(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_items_weapon.nut`

<a id="CafeMod_MaggieMitosis_Init"></a>
### CafeMod_MaggieMitosis_Init

```
void CafeMod_MaggieMitosis_Init(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_maggie_mitosis.nut`

<a id="CAFEMOD_MAX"></a>
### CAFEMOD_MAX

```
const int CAFEMOD_MAX = 32
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; const; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`

<a id="CafeMod_Mitosis_Init"></a>
### CafeMod_Mitosis_Init

```
void CafeMod_Mitosis_Init(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_mitosis.nut`

<a id="CafeMod_PlayerModels_Init"></a>
### CafeMod_PlayerModels_Init

```
void CafeMod_PlayerModels_Init(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_player_models.nut`

<a id="CafeMod_Register"></a>
### CafeMod_Register

```
void CafeMod_Register( string id, void functionref() onEnable, void functionref() onDisable, bool defaultEnabled = false )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`
- Mods call this from their Init after CafeMod_ServerInit.

<a id="CafeMod_RegisterPackage"></a>
### CafeMod_RegisterPackage

```
void CafeMod_RegisterPackage( string id, string name, void functionref() onEnable, void functionref() onDisable, bool defaultEnabled )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_ServerInit"></a>
### CafeMod_ServerInit

```
void CafeMod_ServerInit(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_SetEnabled"></a>
### CafeMod_SetEnabled

```
bool CafeMod_SetEnabled( string id, bool on, entity issuer = null )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_SyncToAll"></a>
### CafeMod_SyncToAll

```
void CafeMod_SyncToAll(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_SyncToPlayer"></a>
### CafeMod_SyncToPlayer

```
void CafeMod_SyncToPlayer( entity player )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafeMod_SystemsInit"></a>
### CafeMod_SystemsInit

```
void CafeMod_SystemsInit(  )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_init.nut`

<a id="CafeMod_Toggle"></a>
### CafeMod_Toggle

```
bool CafeMod_Toggle( string id, entity issuer = null )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_cafemod_core.nut`

<a id="CafePlayerModel_OnSkinApplied"></a>
### CafePlayerModel_OnSkinApplied

```
void CafePlayerModel_OnSkinApplied( entity player )
```
- kind script; VM SERVER; family cafemods; source `scripts/vscripts/cafemods/sv_mod_player_models.nut`
- The legend's own skin is re-applied on spawn and loadout changes; the picked body goes back on top.

<a id="InstalledMod"></a>
### InstalledMod

```
struct InstalledMod
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; struct; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
- GetInstalledMods returns one "\|" delimited record per mod. A container returned through a table or var type reaches script as an int, so the fields travel as text and are rebuilt by ModList_Get.

```
string id
string name
string version
string author
string realm
string state
bool enabled
bool hasScripts
int order
```

<a id="ModList_Get"></a>
### ModList_Get

```
array<InstalledMod> ModList_Get(  )
```
- kind script; VM SERVER, CLIENT, UI; family cafemods; source `scripts/vscripts/cafemods/sh_cafemod_defs.gnut`
