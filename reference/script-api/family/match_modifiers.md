# S30 script API reference

## Family: match_modifiers (96 entries)

<a id="DEV_GetAllMatchModifierDefinitions"></a>
### DEV_GetAllMatchModifierDefinitions

```
array< DEV_UI_MatchModifierDefinition > DEV_GetAllMatchModifierDefinitions(  )
```
- kind script; VM UI; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="DEV_LoadMatchModifierDefinitions"></a>
### DEV_LoadMatchModifierDefinitions

```
void DEV_LoadMatchModifierDefinitions( asset dataTableAsset = MATCH_MODIFIERS_ASSET_DEFINITIONS )
```
- kind script; VM UI; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="DEV_UI_MatchModifierDefinition"></a>
### DEV_UI_MatchModifierDefinition

```
struct DEV_UI_MatchModifierDefinition
```
- kind script; VM UI; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

```
string matchModRef = ""
string displayName = " "
```

<a id="eMatchModifier"></a>
### eMatchModifier

```
enum eMatchModifier
```
- kind script; VM CLIENT, UI; family match_modifiers; enum; source `scripts/vscripts/match_modifiers/sh_match_modifiers_common.nut`

```
NONE
COMBO
GIVE_PASSIVES
GIVE_EQUIPMENT
GIVE_PLAYER_MODS
GIVE_WEAPON_MODS
REPLACE_WEAPON
CROUCH_CLOAK
SHRINK_SERUM
UPGRADE_WEAPON
FEATHER_SERUM
HAUNT
```

<a id="eMatchModifierTrigger"></a>
### eMatchModifierTrigger

```
enum eMatchModifierTrigger
```
- kind script; VM CLIENT, UI; family match_modifiers; enum; source `scripts/vscripts/match_modifiers/sh_match_modifiers_common.nut`

```
ACTIVATE_IMMEDIATELY_ON_DIRECTOR_SELECT
ON_DIRECTOR_SELECT
ON_LOOT_FINALIZED
ON_PLAYER_RESPAWNED
ON_PLAYER_RESPAWNED_POST_LOADOUT
ON_PLAYER_KILLED
ON_PLAYER_START_BLEEDOUT
```

<a id="MATCH_MODIFIERS_NO_MODIFIER"></a>
### MATCH_MODIFIERS_NO_MODIFIER

```
const string MATCH_MODIFIERS_NO_MODIFIER = " "
```
- kind script; VM CLIENT, UI; family match_modifiers; const; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MATCHMOD_ACTIVE_STATE_NETVAR"></a>
### MATCHMOD_ACTIVE_STATE_NETVAR

```
const string MATCHMOD_ACTIVE_STATE_NETVAR = " "
```
- kind script; VM CLIENT, UI; family match_modifiers; const; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MATCHMOD_ACTIVE_STATE_NONE"></a>
### MATCHMOD_ACTIVE_STATE_NONE

```
const int MATCHMOD_ACTIVE_STATE_NONE = 255
```
- kind script; VM CLIENT, UI; family match_modifiers; const; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MATCHMOD_ACTIVE_STATE_REMOVAL_ROUND_BIAS"></a>
### MATCHMOD_ACTIVE_STATE_REMOVAL_ROUND_BIAS

```
const int MATCHMOD_ACTIVE_STATE_REMOVAL_ROUND_BIAS = 1
```
- kind script; VM CLIENT, UI; family match_modifiers; const; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifier_CrouchCloak_ShouldActivateCloak"></a>
### MatchModifier_CrouchCloak_ShouldActivateCloak

```
bool MatchModifier_CrouchCloak_ShouldActivateCloak( entity player )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="MatchModifier_Register_Combo"></a>
### MatchModifier_Register_Combo

```
void MatchModifier_Register_Combo(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_combo.nut`

<a id="MatchModifier_Register_CrouchCloak"></a>
### MatchModifier_Register_CrouchCloak

```
void MatchModifier_Register_CrouchCloak(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="MatchModifier_Register_FeatherSerum"></a>
### MatchModifier_Register_FeatherSerum

```
void MatchModifier_Register_FeatherSerum(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_feather_serum.nut`

<a id="MatchModifier_Register_GiveEquipment"></a>
### MatchModifier_Register_GiveEquipment

```
void MatchModifier_Register_GiveEquipment(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_give_equipment.nut`

<a id="MatchModifier_Register_GivePassives"></a>
### MatchModifier_Register_GivePassives

```
void MatchModifier_Register_GivePassives(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_give_passives.nut`

<a id="MatchModifier_Register_GivePlayerMods"></a>
### MatchModifier_Register_GivePlayerMods

```
void MatchModifier_Register_GivePlayerMods(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_give_player_mods.nut`

<a id="MatchModifier_Register_GiveWeaponMods"></a>
### MatchModifier_Register_GiveWeaponMods

```
void MatchModifier_Register_GiveWeaponMods(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_give_weapon_mods.nut`

<a id="MatchModifier_Register_Haunt"></a>
### MatchModifier_Register_Haunt

```
void MatchModifier_Register_Haunt(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_haunt.nut`

<a id="MatchModifier_Register_ReplaceWeapon"></a>
### MatchModifier_Register_ReplaceWeapon

```
void MatchModifier_Register_ReplaceWeapon(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_replace_weapon.nut`

<a id="MatchModifier_Register_ShrinkSerum"></a>
### MatchModifier_Register_ShrinkSerum

```
void MatchModifier_Register_ShrinkSerum(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_shrink_serum.nut`

<a id="MatchModifier_Register_Template"></a>
### MatchModifier_Register_Template

```
void MatchModifier_Register_Template(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/_sh_match_modifier_template.nut`

<a id="MatchModifier_Register_UpgradeWeapon"></a>
### MatchModifier_Register_UpgradeWeapon

```
void MatchModifier_Register_UpgradeWeapon(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_upgrade_weapon.nut`

<a id="MatchModifier_ReplaceWeapon_AreWeaponsLockedForAnyPlayer"></a>
### MatchModifier_ReplaceWeapon_AreWeaponsLockedForAnyPlayer

```
bool MatchModifier_ReplaceWeapon_AreWeaponsLockedForAnyPlayer( entity player )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_replace_weapon.nut`

<a id="MatchModifier_ReplaceWeapon_IsSlingRestricted"></a>
### MatchModifier_ReplaceWeapon_IsSlingRestricted

```
bool MatchModifier_ReplaceWeapon_IsSlingRestricted(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_replace_weapon.nut`

<a id="MatchModifier_UpgradeWeapon_HighlightWeapon"></a>
### MatchModifier_UpgradeWeapon_HighlightWeapon

```
void MatchModifier_UpgradeWeapon_HighlightWeapon( int tier )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_upgrade_weapon.nut`

<a id="MatchModifierActionData"></a>
### MatchModifierActionData

```
struct MatchModifierActionData
```
- kind script; VM CLIENT, UI; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

```
int modifier
string params
```

<a id="MatchModifierActivationParams"></a>
### MatchModifierActivationParams

```
struct MatchModifierActivationParams
```
- kind script; VM CLIENT, UI; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers_common.nut`

```
int trigger
entity sourceEnt
entity targetEnt
```

<a id="MatchModifierData"></a>
### MatchModifierData

```
struct MatchModifierData
```
- kind script; VM CLIENT, UI; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

```
string ref
int index
MatchModifierActionData & action
string name
string description
string author
string flavor
asset image = $""
asset background = $""
string activationSound
string deactivationSound
```

<a id="MatchModifierDirectorPackage"></a>
### MatchModifierDirectorPackage

```
struct MatchModifierDirectorPackage
```
- kind script; VM CLIENT; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers_director.gnut`

```
string groupRef
int selectionCount
bool uniqueFromGroup
bool uniqueFromGlobal
bool removeActiveModifiers
void functionref( array<MatchModifierData> ) onModifiersSelected
```

<a id="MatchModifierRound"></a>
### MatchModifierRound

```
struct MatchModifierRound
```
- kind script; VM CLIENT; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

```
string groupRef
int roundStart
int selectionCount
bool uniqueFromGroup
bool uniqueFromGlobal
bool removeActive
```

<a id="MatchModifiers_AddRefToRemovalTable"></a>
### MatchModifiers_AddRefToRemovalTable

```
void MatchModifiers_AddRefToRemovalTable( string ref, table<string, float> removalTable )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_Common_Init"></a>
### MatchModifiers_Common_Init

```
void MatchModifiers_Common_Init(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_common.nut`

<a id="MatchModifiers_CreateParamElementsTable"></a>
### MatchModifiers_CreateParamElementsTable

```
table <string, array<string> > MatchModifiers_CreateParamElementsTable( array<string> params )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_CreateRemovalTableForRefs"></a>
### MatchModifiers_CreateRemovalTableForRefs

```
table<string, float> MatchModifiers_CreateRemovalTableForRefs( array<string> refs )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_DoesActiveModifierLockWeapons"></a>
### MatchModifiers_DoesActiveModifierLockWeapons

```
bool MatchModifiers_DoesActiveModifierLockWeapons(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_DoesActiveModifierRestrictSling"></a>
### MatchModifiers_DoesActiveModifierRestrictSling

```
bool MatchModifiers_DoesActiveModifierRestrictSling(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_Enabled"></a>
### MatchModifiers_Enabled

```
bool MatchModifiers_Enabled(  )
```
- kind script; VM CLIENT, UI; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetActiveModifierIndexFromPackedState"></a>
### MatchModifiers_GetActiveModifierIndexFromPackedState

```
int MatchModifiers_GetActiveModifierIndexFromPackedState( int packed )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetActiveModifierRefs"></a>
### MatchModifiers_GetActiveModifierRefs

```
array<string> MatchModifiers_GetActiveModifierRefs(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetActiveModifiers"></a>
### MatchModifiers_GetActiveModifiers

```
array<MatchModifierData> MatchModifiers_GetActiveModifiers(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetActiveTopLevelModifiers"></a>
### MatchModifiers_GetActiveTopLevelModifiers

```
array<MatchModifierData> MatchModifiers_GetActiveTopLevelModifiers(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetAllGroups"></a>
### MatchModifiers_GetAllGroups

```
array<string> MatchModifiers_GetAllGroups(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_GetAllModifiersInGroup"></a>
### MatchModifiers_GetAllModifiersInGroup

```
array<string> MatchModifiers_GetAllModifiersInGroup( string groupRef )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_GetDataFromIndex"></a>
### MatchModifiers_GetDataFromIndex

```
MatchModifierData MatchModifiers_GetDataFromIndex( int index )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetDataFromRef"></a>
### MatchModifiers_GetDataFromRef

```
MatchModifierData MatchModifiers_GetDataFromRef( string ref )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetEnumString"></a>
### MatchModifiers_GetEnumString

```
string MatchModifiers_GetEnumString( int modifier )
```
- kind script; VM CLIENT, UI; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetLastRoundWithModifiersFromPackedState"></a>
### MatchModifiers_GetLastRoundWithModifiersFromPackedState

```
bool MatchModifiers_GetLastRoundWithModifiersFromPackedState( int packed )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetModifierIndexForStage"></a>
### MatchModifiers_GetModifierIndexForStage

```
int MatchModifiers_GetModifierIndexForStage( int stage )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetModifierSettings"></a>
### MatchModifiers_GetModifierSettings

```
MatchModifierSettings MatchModifiers_GetModifierSettings( int modifier )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetNextModifierRemovalRoundFromPackedState"></a>
### MatchModifiers_GetNextModifierRemovalRoundFromPackedState

```
int MatchModifiers_GetNextModifierRemovalRoundFromPackedState( int packed )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetParams"></a>
### MatchModifiers_GetParams

```
array<string> MatchModifiers_GetParams( MatchModifierActionData actionData )
```
- kind script; VM CLIENT, UI; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_GetSchedule"></a>
### MatchModifiers_GetSchedule

```
MatchModifierSchedule MatchModifiers_GetSchedule( string scheduleRef )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_IsModifierActive"></a>
### MatchModifiers_IsModifierActive

```
bool MatchModifiers_IsModifierActive( string modifierRef )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_IsModifierOfTypeActive"></a>
### MatchModifiers_IsModifierOfTypeActive

```
bool MatchModifiers_IsModifierOfTypeActive( int type )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_IsNestedModifier"></a>
### MatchModifiers_IsNestedModifier

```
bool MatchModifiers_IsNestedModifier( string nestedRef )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_IsValidGroup"></a>
### MatchModifiers_IsValidGroup

```
bool MatchModifiers_IsValidGroup( string groupRef )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_IsValidIndex"></a>
### MatchModifiers_IsValidIndex

```
bool MatchModifiers_IsValidIndex( int index )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_IsValidRef"></a>
### MatchModifiers_IsValidRef

```
bool MatchModifiers_IsValidRef( string ref )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_IsValidSchedule"></a>
### MatchModifiers_IsValidSchedule

```
bool MatchModifiers_IsValidSchedule( string scheduleRef )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_RefreshClientNestedModifiersFromNetvars"></a>
### MatchModifiers_RefreshClientNestedModifiersFromNetvars

```
void MatchModifiers_RefreshClientNestedModifiersFromNetvars( bool shouldNotifyView = true )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_RegisterGroupData"></a>
### MatchModifiers_RegisterGroupData

```
void MatchModifiers_RegisterGroupData( asset dataTableAsset )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_RegisterModifierData"></a>
### MatchModifiers_RegisterModifierData

```
void MatchModifiers_RegisterModifierData( asset dataTableAsset )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_RegisterNestedModifier"></a>
### MatchModifiers_RegisterNestedModifier

```
void MatchModifiers_RegisterNestedModifier( int modifier, string nestedRef )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_RegisterScheduleData"></a>
### MatchModifiers_RegisterScheduleData

```
void MatchModifiers_RegisterScheduleData( asset dataTableAsset )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

<a id="MatchModifiers_RegisterSettings"></a>
### MatchModifiers_RegisterSettings

```
void MatchModifiers_RegisterSettings( int modifier, MatchModifierSettings settings )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`

<a id="MatchModifiers_Schedule_Enabled"></a>
### MatchModifiers_Schedule_Enabled

```
bool MatchModifiers_Schedule_Enabled(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_director.gnut`

<a id="MatchModifiers_ShrinkSerum_PreventPlacables"></a>
### MatchModifiers_ShrinkSerum_PreventPlacables

```
bool MatchModifiers_ShrinkSerum_PreventPlacables(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_shrink_serum.nut`

<a id="MatchModifiers_View_Init"></a>
### MatchModifiers_View_Init

```
void MatchModifiers_View_Init(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_OnModifierActivated"></a>
### MatchModifiers_View_OnModifierActivated

```
void MatchModifiers_View_OnModifierActivated( MatchModifierData data, bool isNested )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_OnModifierAnnouncementUpdate"></a>
### MatchModifiers_View_OnModifierAnnouncementUpdate

```
void MatchModifiers_View_OnModifierAnnouncementUpdate( bool isItemVisible, HudNotificationQueueItem oldItem, HudNotificationQueueItem ornull newItem )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_OnModifierDeactivated"></a>
### MatchModifiers_View_OnModifierDeactivated

```
void MatchModifiers_View_OnModifierDeactivated( MatchModifierData data, bool isNested )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_OnModifierUpdated"></a>
### MatchModifiers_View_OnModifierUpdated

```
void MatchModifiers_View_OnModifierUpdated( MatchModifierData data, int nextModifierRemovalRound, bool lastRoundWithModifiers, float nextCircleStartTime, bool showForClient )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_RefreshPersistentHud"></a>
### MatchModifiers_View_RefreshPersistentHud

```
void MatchModifiers_View_RefreshPersistentHud(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_SetAnnounceFilter"></a>
### MatchModifiers_View_SetAnnounceFilter

```
void MatchModifiers_View_SetAnnounceFilter( bool functionref() filter )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_SetPersistentHudVisualOverride"></a>
### MatchModifiers_View_SetPersistentHudVisualOverride

```
void MatchModifiers_View_SetPersistentHudVisualOverride( int modifierIndex, bool useBar, float barFrac, bool fillUseScanlines, float fillFrac )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_SetWeaponInspect"></a>
### MatchModifiers_View_SetWeaponInspect

```
void MatchModifiers_View_SetWeaponInspect( bool inspect )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifiers_View_UpdatePersistentHudPosition"></a>
### MatchModifiers_View_UpdatePersistentHudPosition

```
vector MatchModifiers_View_UpdatePersistentHudPosition(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers_view.gnut`

<a id="MatchModifierSchedule"></a>
### MatchModifierSchedule

```
struct MatchModifierSchedule
```
- kind script; VM CLIENT; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers_groups.gnut`

```
string ref = ""
table<string, MatchModifierRound> rounds
int maxModifiers = -1
int minModifiers = -1
```

<a id="MatchModifierSettings"></a>
### MatchModifierSettings

```
struct MatchModifierSettings
```
- kind script; VM CLIENT; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`; differs between VMs

```
void functionref (MatchModifierData) Init
void functionref ( MatchModifierData ) viewOnUpdated
void functionref ( MatchModifierData ) viewOnActivated
void functionref ( MatchModifierData ) viewOnDeactivated
```

<a id="MatchModifierSettings"></a>
### MatchModifierSettings

```
struct MatchModifierSettings
```
- kind script; VM UI; family match_modifiers; struct; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`; differs between VMs

```
void functionref (MatchModifierData) Init
```

<a id="ServerToClient_MatchModifier_ActivateCrouchCloak"></a>
### ServerToClient_MatchModifier_ActivateCrouchCloak

```
void ServerToClient_MatchModifier_ActivateCrouchCloak(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="ServerToClient_MatchModifier_CrouchCloakFlicker_Activate"></a>
### ServerToClient_MatchModifier_CrouchCloakFlicker_Activate

```
void ServerToClient_MatchModifier_CrouchCloakFlicker_Activate( entity player )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="ServerToClient_MatchModifier_DeactivateCrouchCloak"></a>
### ServerToClient_MatchModifier_DeactivateCrouchCloak

```
void ServerToClient_MatchModifier_DeactivateCrouchCloak( bool wasForced )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="ServerToClient_MatchModifier_Haunt_EndFog"></a>
### ServerToClient_MatchModifier_Haunt_EndFog

```
void ServerToClient_MatchModifier_Haunt_EndFog(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_haunt.nut`

<a id="ServerToClient_MatchModifier_Haunt_RestoreHighlightDistance"></a>
### ServerToClient_MatchModifier_Haunt_RestoreHighlightDistance

```
void ServerToClient_MatchModifier_Haunt_RestoreHighlightDistance(  )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_haunt.nut`

<a id="ServerToClient_MatchModifier_Haunt_SetHighlightDistance"></a>
### ServerToClient_MatchModifier_Haunt_SetHighlightDistance

```
void ServerToClient_MatchModifier_Haunt_SetHighlightDistance( float distance )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_haunt.nut`

<a id="ServerToClient_MatchModifier_Haunt_StartFog"></a>
### ServerToClient_MatchModifier_Haunt_StartFog

```
void ServerToClient_MatchModifier_Haunt_StartFog( float startTime, float fadeTime )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_haunt.nut`

<a id="ServerToClient_MatchModifier_Haunt_StartFog_Skydive"></a>
### ServerToClient_MatchModifier_Haunt_StartFog_Skydive

```
void ServerToClient_MatchModifier_Haunt_StartFog_Skydive( float startTime, float fadeTime )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_haunt.nut`

<a id="ServerToClient_MatchModifier_UpdateCurrentWeaponHud"></a>
### ServerToClient_MatchModifier_UpdateCurrentWeaponHud

```
void ServerToClient_MatchModifier_UpdateCurrentWeaponHud( entity player, entity weapon )
```
- kind script; VM CLIENT; family match_modifiers; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_replace_weapon.nut`

<a id="SFX_MATCH_MODIFIER_CLOAK_ACTIVATE_1P"></a>
### SFX_MATCH_MODIFIER_CLOAK_ACTIVATE_1P

```
const string SFX_MATCH_MODIFIER_CLOAK_ACTIVATE_1P = " "
```
- kind script; VM CLIENT; family match_modifiers; const; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="SFX_MATCH_MODIFIER_CLOAK_ACTIVATE_3P"></a>
### SFX_MATCH_MODIFIER_CLOAK_ACTIVATE_3P

```
const string SFX_MATCH_MODIFIER_CLOAK_ACTIVATE_3P = " "
```
- kind script; VM CLIENT; family match_modifiers; const; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="SFX_MATCH_MODIFIER_CLOAK_DEACTIVATE_1P"></a>
### SFX_MATCH_MODIFIER_CLOAK_DEACTIVATE_1P

```
const string SFX_MATCH_MODIFIER_CLOAK_DEACTIVATE_1P = " "
```
- kind script; VM CLIENT; family match_modifiers; const; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="SFX_MATCH_MODIFIER_CLOAK_DEACTIVATE_3P"></a>
### SFX_MATCH_MODIFIER_CLOAK_DEACTIVATE_3P

```
const string SFX_MATCH_MODIFIER_CLOAK_DEACTIVATE_3P = " "
```
- kind script; VM CLIENT; family match_modifiers; const; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="SFX_MATCH_MODIFIER_CLOAK_ENDING_SOON_1P"></a>
### SFX_MATCH_MODIFIER_CLOAK_ENDING_SOON_1P

```
const string SFX_MATCH_MODIFIER_CLOAK_ENDING_SOON_1P = " "
```
- kind script; VM CLIENT; family match_modifiers; const; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="SFX_MATCH_MODIFIER_CLOAK_ENDING_SOON_3P"></a>
### SFX_MATCH_MODIFIER_CLOAK_ENDING_SOON_3P

```
const string SFX_MATCH_MODIFIER_CLOAK_ENDING_SOON_3P = " "
```
- kind script; VM CLIENT; family match_modifiers; const; source `scripts/vscripts/match_modifiers/modifiers/sh_match_modifier_crouch_cloak.nut`

<a id="ShMatchModifiers_Init"></a>
### ShMatchModifiers_Init

```
void ShMatchModifiers_Init(  )
```
- kind script; VM CLIENT, UI; family match_modifiers; source `scripts/vscripts/match_modifiers/sh_match_modifiers.gnut`
