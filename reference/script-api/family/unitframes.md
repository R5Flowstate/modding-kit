# S30 script API reference

## Family: unitframes (29 entries)

<a id="AddCallback_OnGetUnitframeSizeForMode"></a>
### AddCallback_OnGetUnitframeSizeForMode

```
void AddCallback_OnGetUnitframeSizeForMode( vector functionref() onGetUnitframeSizeForMode )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="AddCallback_OnTeamUnitFrameCreated"></a>
### AddCallback_OnTeamUnitFrameCreated

```
void AddCallback_OnTeamUnitFrameCreated( void functionref(int) callbackFunc )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="AddCallback_OnTeamUnitFrameDestroyed"></a>
### AddCallback_OnTeamUnitFrameDestroyed

```
void AddCallback_OnTeamUnitFrameDestroyed( void functionref(int) callbackFunc )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="ClearUnitFrameCustomColor"></a>
### ClearUnitFrameCustomColor

```
void ClearUnitFrameCustomColor( entity player )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="ClientCodeCallback_OnMatchJipChanged"></a>
### ClientCodeCallback_OnMatchJipChanged

```
void ClientCodeCallback_OnMatchJipChanged(  )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="ClUnitFrames_Init"></a>
### ClUnitFrames_Init

```
void ClUnitFrames_Init(  )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="GetTeamJIPUnitFrames"></a>
### GetTeamJIPUnitFrames

```
table<int, UnitFrameDef> GetTeamJIPUnitFrames(  )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="GetTeamUnitFrames"></a>
### GetTeamUnitFrames

```
table<entity, UnitFrameDef> GetTeamUnitFrames(  )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="GetUnitFrame"></a>
### GetUnitFrame

```
UnitFrameDef GetUnitFrame( entity player )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="GetUnitframeSizeForMode"></a>
### GetUnitframeSizeForMode

```
vector GetUnitframeSizeForMode(  )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="OnInUseHealingKitTypeChanged"></a>
### OnInUseHealingKitTypeChanged

```
void OnInUseHealingKitTypeChanged( entity player, int kitType )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="OnPlayerEquippedWeaponChanged"></a>
### OnPlayerEquippedWeaponChanged

```
void OnPlayerEquippedWeaponChanged( entity player, int newWeaponRef )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="OverwriteWithCustomUnitFrameInfo"></a>
### OverwriteWithCustomUnitFrameInfo

```
void OverwriteWithCustomUnitFrameInfo( entity player, var rui )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="PlayerHasUnitFrame"></a>
### PlayerHasUnitFrame

```
bool PlayerHasUnitFrame( entity player )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="PlayerShouldHaveUnitFrame"></a>
### PlayerShouldHaveUnitFrame

```
bool PlayerShouldHaveUnitFrame( entity player )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="RefreshUnitframesForPlayer"></a>
### RefreshUnitframesForPlayer

```
void RefreshUnitframesForPlayer( entity player, int RASState = 0, bool RASMergeSuccessful = false )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SetUnitFrameConsumableData"></a>
### SetUnitFrameConsumableData

```
void SetUnitFrameConsumableData( var rui, entity ent, int ornull kitType = null )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SetUnitFrameCustomColor"></a>
### SetUnitFrameCustomColor

```
void SetUnitFrameCustomColor( entity player, vector color )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SetUnitFrameCustomIcon"></a>
### SetUnitFrameCustomIcon

```
void SetUnitFrameCustomIcon( entity player, asset icon )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SetUnitFrameCustomTreatment"></a>
### SetUnitFrameCustomTreatment

```
void SetUnitFrameCustomTreatment( entity player, asset treatment )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SetUnitFrameDataFromOwner"></a>
### SetUnitFrameDataFromOwner

```
void SetUnitFrameDataFromOwner( var rui, entity ent, entity localPlayer, bool forceUpdate = false )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SetUnitFrameOvershieldChargingState"></a>
### SetUnitFrameOvershieldChargingState

```
void SetUnitFrameOvershieldChargingState( entity player, bool state )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SetUnitFrameShadowFormState"></a>
### SetUnitFrameShadowFormState

```
void SetUnitFrameShadowFormState( entity player, bool state )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SetUnitFrameTrailblazerFollowingState"></a>
### SetUnitFrameTrailblazerFollowingState

```
void SetUnitFrameTrailblazerFollowingState( entity player, bool state )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="SquadMemberIndexSort"></a>
### SquadMemberIndexSort

```
int SquadMemberIndexSort( entity a, entity b )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="UnitFrame_GetOwnerByIndex"></a>
### UnitFrame_GetOwnerByIndex

```
entity UnitFrame_GetOwnerByIndex( int index )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="UnitFrame_OnPlayerInputDeviceChanged"></a>
### UnitFrame_OnPlayerInputDeviceChanged

```
void UnitFrame_OnPlayerInputDeviceChanged( entity player, bool isMnk )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="UnitFrame_SetConsumableIconForPlayer"></a>
### UnitFrame_SetConsumableIconForPlayer

```
void UnitFrame_SetConsumableIconForPlayer( entity player, asset hudIcon )
```
- kind script; VM CLIENT; family unitframes; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

<a id="UnitFrameDef"></a>
### UnitFrameDef

```
struct UnitFrameDef
```
- kind script; VM CLIENT; family unitframes; struct; source `scripts/vscripts/unitframes/cl_unitframes.gnut`

```
int index
var rui
bool disconnected
vector size
```
