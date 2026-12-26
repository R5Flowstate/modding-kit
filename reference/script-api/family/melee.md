# S30 script API reference

## Family: melee (122 entries)

<a id="AddCallback_OnSuccessfulSyncedMelee"></a>
### AddCallback_OnSuccessfulSyncedMelee

```
void AddCallback_OnSuccessfulSyncedMelee( void functionref( entity attacker, entity victim ) callback )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="ARTIFACT_EQUIPPED_MOD"></a>
### ARTIFACT_EQUIPPED_MOD

```
const string ARTIFACT_EQUIPPED_MOD = " "
```
- kind script; VM SERVER; family melee; const; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="ArtifactsCallback_AddArtifactDeathboxesToCharacterLoadouts"></a>
### ArtifactsCallback_AddArtifactDeathboxesToCharacterLoadouts

```
void ArtifactsCallback_AddArtifactDeathboxesToCharacterLoadouts( array< ItemFlavor > deathboxList )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="AttackerCanStartMelee"></a>
### AttackerCanStartMelee

```
bool AttackerCanStartMelee( entity attacker, entity inputWeaponOrNull )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="AttackerCanStartSyncedMelee"></a>
### AttackerCanStartSyncedMelee

```
bool AttackerCanStartSyncedMelee( entity attacker, entity meleeInputWeapon, entity meleeAttackWeapon )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="ClientCallback_Loadouts_ToggleDeathboxEquipForMeleeSkin"></a>
### ClientCallback_Loadouts_ToggleDeathboxEquipForMeleeSkin

```
void ClientCallback_Loadouts_ToggleDeathboxEquipForMeleeSkin( entity player, int characterGUID, int meleeSkinGUID, int deathboxGUID )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="ClientCodeCallback_ShowMeleePrompt"></a>
### ClientCodeCallback_ShowMeleePrompt

```
bool ClientCodeCallback_ShowMeleePrompt( entity player )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="CodeCallback_IsValidMeleeAttackTarget"></a>
### CodeCallback_IsValidMeleeAttackTarget

```
bool CodeCallback_IsValidMeleeAttackTarget( entity attacker, entity target )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="CodeCallback_IsValidMeleeExecutionTarget"></a>
### CodeCallback_IsValidMeleeExecutionTarget

```
bool CodeCallback_IsValidMeleeExecutionTarget( entity attacker, entity target )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="CodeCallback_NPCMeleeChargedPlayerOrNPC"></a>
### CodeCallback_NPCMeleeChargedPlayerOrNPC

```
void CodeCallback_NPCMeleeChargedPlayerOrNPC( entity ent, var damageInfo )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="CodeCallback_OnMeleeAttackAnimEvent"></a>
### CodeCallback_OnMeleeAttackAnimEvent

```
void CodeCallback_OnMeleeAttackAnimEvent( entity attacker, entity meleeAttackWeapon )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="CodeCallback_OnMeleeAttackAnimEvent"></a>
### CodeCallback_OnMeleeAttackAnimEvent

```
void CodeCallback_OnMeleeAttackAnimEvent( entity attacker, entity meleeAttackWeapon, int impactTableOverride )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="CodeCallback_OnMeleeHeld"></a>
### CodeCallback_OnMeleeHeld

```
void CodeCallback_OnMeleeHeld( entity player, entity weapon )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="CodeCallback_OnMeleeKilled"></a>
### CodeCallback_OnMeleeKilled

```
void CodeCallback_OnMeleeKilled( entity target )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="CodeCallback_OnMeleePressed"></a>
### CodeCallback_OnMeleePressed

```
void CodeCallback_OnMeleePressed( entity attacker, entity meleeInputWeapon )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="CodeCallback_OnMeleePressed"></a>
### CodeCallback_OnMeleePressed

```
void CodeCallback_OnMeleePressed( entity attacker, entity meleeInputWeapon, int input )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="CodeCallback_OnMeleeReleased"></a>
### CodeCallback_OnMeleeReleased

```
void CodeCallback_OnMeleeReleased( entity player, entity weapon )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="CodeCallback_OnMeleeStartActivity"></a>
### CodeCallback_OnMeleeStartActivity

```
void CodeCallback_OnMeleeStartActivity( entity attacker, entity meleeAttackWeapon )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Deathbox_GetDefaultItemFlavor"></a>
### Deathbox_GetDefaultItemFlavor

```
ItemFlavor Deathbox_GetDefaultItemFlavor(  )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Deathbox_GetEquipped"></a>
### Deathbox_GetEquipped

```
ItemFlavor Deathbox_GetEquipped( ItemFlavor character, ItemFlavor meleeSkin )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Deathbox_GetGoldenHorseDeathbox"></a>
### Deathbox_GetGoldenHorseDeathbox

```
ItemFlavor ornull Deathbox_GetGoldenHorseDeathbox(  )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Deathbox_GetSkinName"></a>
### Deathbox_GetSkinName

```
asset Deathbox_GetSkinName( ItemFlavor deathbox )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Deathbox_GetVideo"></a>
### Deathbox_GetVideo

```
asset Deathbox_GetVideo( ItemFlavor deathbox )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="DEFAULT_MELEE_WEAPON_SKIN_GUID"></a>
### DEFAULT_MELEE_WEAPON_SKIN_GUID

```
const int DEFAULT_MELEE_WEAPON_SKIN_GUID = 519356259
```
- kind script; VM SERVER, CLIENT, UI; family melee; const; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="DoesWeaponClassTriggerMeleeAttack"></a>
### DoesWeaponClassTriggerMeleeAttack

```
bool DoesWeaponClassTriggerMeleeAttack( string weaponName )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="DoesWeaponTriggerMeleeAttack"></a>
### DoesWeaponTriggerMeleeAttack

```
bool DoesWeaponTriggerMeleeAttack( entity weapon )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="DoSyncedMelee"></a>
### DoSyncedMelee

```
void DoSyncedMelee( entity attacker, entity target )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="eMeleeWeaponType"></a>
### eMeleeWeaponType

```
enum eMeleeWeaponType
```
- kind script; VM SERVER, CLIENT, UI; family melee; enum; source `scripts/vscripts/melee/sh_melee.gnut`

```
HEIRLOOM
ARTIFACT
UNIVERSAL
COUNT
```

<a id="GetPlayerMeleeOffhandWeapon"></a>
### GetPlayerMeleeOffhandWeapon

```
entity GetPlayerMeleeOffhandWeapon( entity player )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="GetSyncedMeleeAllowedCancelTime"></a>
### GetSyncedMeleeAllowedCancelTime

```
float GetSyncedMeleeAllowedCancelTime(  )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="IsValidMeleeAttackTarget"></a>
### IsValidMeleeAttackTarget

```
bool IsValidMeleeAttackTarget( entity attacker, entity inputWeaponOrNull, entity attackWeapon, entity target )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="IsValidSyncedMeleeTarget"></a>
### IsValidSyncedMeleeTarget

```
bool IsValidSyncedMeleeTarget( entity attacker, entity meleeInputWeapon, entity meleeAttackWeapon, entity target )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="IsWeaponClassMelee"></a>
### IsWeaponClassMelee

```
bool IsWeaponClassMelee( string weaponName )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="LOADOUT_CLIENT_CALLBACK_TOGGLE_DEATHBOX"></a>
### LOADOUT_CLIENT_CALLBACK_TOGGLE_DEATHBOX

```
const string LOADOUT_CLIENT_CALLBACK_TOGGLE_DEATHBOX = " "
```
- kind script; VM SERVER, CLIENT, UI; family melee; const; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Loadout_Deathbox"></a>
### Loadout_Deathbox

```
LoadoutEntry Loadout_Deathbox( ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Loadout_DoesMeleeAddOnAutoEquip"></a>
### Loadout_DoesMeleeAddOnAutoEquip

```
bool Loadout_DoesMeleeAddOnAutoEquip( ItemFlavor addOn )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Loadout_EquipSavedMeleeSkinAndDeathboxPair"></a>
### Loadout_EquipSavedMeleeSkinAndDeathboxPair

```
void Loadout_EquipSavedMeleeSkinAndDeathboxPair( EHI playerEHI, LoadoutEntry skinSlot, ItemFlavor meleeSkin )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Loadout_GetEquippedMeleeAddOnsForWeapon"></a>
### Loadout_GetEquippedMeleeAddOnsForWeapon

```
array< ItemFlavor > Loadout_GetEquippedMeleeAddOnsForWeapon( EHI playerEHI, ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Loadout_MeleeAddOns"></a>
### Loadout_MeleeAddOns

```
array< LoadoutEntry > Loadout_MeleeAddOns(  )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Loadout_MeleeSkin"></a>
### Loadout_MeleeSkin

```
LoadoutEntry Loadout_MeleeSkin( ItemFlavor character )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="LOADOUT_SERVER_CALLBACK_DEATHBOX_TOGGLED"></a>
### LOADOUT_SERVER_CALLBACK_DEATHBOX_TOGGLED

```
const string LOADOUT_SERVER_CALLBACK_DEATHBOX_TOGGLED = " "
```
- kind script; VM SERVER, CLIENT, UI; family melee; const; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_AddCallback_CheckCanPlayActivationEmoteWithWeaponAddOn"></a>
### Melee_AddCallback_CheckCanPlayActivationEmoteWithWeaponAddOn

```
void Melee_AddCallback_CheckCanPlayActivationEmoteWithWeaponAddOn( int weaponGuid, bool functionref( ItemFlavor ) callback )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_AddCallback_MeleeEmoteCompletedWithWeaponSkin"></a>
### Melee_AddCallback_MeleeEmoteCompletedWithWeaponSkin

```
void Melee_AddCallback_MeleeEmoteCompletedWithWeaponSkin( int weaponGuid, void functionref( entity, ItemFlavor ) callback )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_AddCallback_OnMeleeAttackAnimEvent"></a>
### Melee_AddCallback_OnMeleeAttackAnimEvent

```
void Melee_AddCallback_OnMeleeAttackAnimEvent( bool functionref( entity, entity, int ) callbackFunction )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_AddCallback_OnMeleeAttackPlayImpactEffects"></a>
### Melee_AddCallback_OnMeleeAttackPlayImpactEffects

```
void Melee_AddCallback_OnMeleeAttackPlayImpactEffects( void functionref( entity, vector, vector, vector, int, int, int, int, entity, int ) callbackFunction )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_AddCallback_OnMeleeHeld"></a>
### Melee_AddCallback_OnMeleeHeld

```
void Melee_AddCallback_OnMeleeHeld( void functionref( entity, entity ) callbackFunction )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_AddCallback_OnMeleeHit"></a>
### Melee_AddCallback_OnMeleeHit

```
void Melee_AddCallback_OnMeleeHit( void functionref( entity, entity, entity ) callbackFunction )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MELEE_ADDONS_KILL_COUNTER_IS_OWNED"></a>
### MELEE_ADDONS_KILL_COUNTER_IS_OWNED

```
const int MELEE_ADDONS_KILL_COUNTER_IS_OWNED = 1 << 0
```
- kind script; VM CLIENT, UI; family melee; const; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_Attack"></a>
### Melee_Attack

```
void Melee_Attack( entity attacker, entity meleeAttackWeapon, int impactTableOverride, table legacyTraceResults )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_GetWeaponForSkin"></a>
### Melee_GetWeaponForSkin

```
ItemFlavor Melee_GetWeaponForSkin( ItemFlavor meleeSkin )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MELEE_KNOCKED_MOD"></a>
### MELEE_KNOCKED_MOD

```
const string MELEE_KNOCKED_MOD = " "
```
- kind script; VM CLIENT, UI; family melee; const; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_RegisterMeleeWeaponInterface"></a>
### Melee_RegisterMeleeWeaponInterface

```
void Melee_RegisterMeleeWeaponInterface( string weaponClassName, MeleeWeaponInterface meleeWeaponInterface )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_RemoveCallback_OnMeleeHit"></a>
### Melee_RemoveCallback_OnMeleeHit

```
void Melee_RemoveCallback_OnMeleeHit( void functionref( entity, entity, entity ) callbackFunction )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_RemoveModsForLegendAbilities"></a>
### Melee_RemoveModsForLegendAbilities

```
void Melee_RemoveModsForLegendAbilities( entity player )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_SetModsForLegendAbilities"></a>
### Melee_SetModsForLegendAbilities

```
void Melee_SetModsForLegendAbilities( entity player )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="Melee_StoreBleedoutAttackerForVictim"></a>
### Melee_StoreBleedoutAttackerForVictim

```
void Melee_StoreBleedoutAttackerForVictim( entity victim, entity bleedoutAttacker )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeAddon_GetStoreImage"></a>
### MeleeAddon_GetStoreImage

```
asset MeleeAddon_GetStoreImage( ItemFlavor meleeAddon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeAddOns_ActivationEmoteComplete"></a>
### MeleeAddOns_ActivationEmoteComplete

```
void MeleeAddOns_ActivationEmoteComplete( entity weapon, ItemFlavor meleeSkin )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeAddOns_CheckCanPlayActivationEmoteWithMeleeAddOn"></a>
### MeleeAddOns_CheckCanPlayActivationEmoteWithMeleeAddOn

```
bool MeleeAddOns_CheckCanPlayActivationEmoteWithMeleeAddOn( ItemFlavor meleeAddOn )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeAddOns_IsActivationEmoteAddOn"></a>
### MeleeAddOns_IsActivationEmoteAddOn

```
bool MeleeAddOns_IsActivationEmoteAddOn( ItemFlavor addOn )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeAddons_SetIsKillLeader"></a>
### MeleeAddons_SetIsKillLeader

```
void MeleeAddons_SetIsKillLeader( entity weapon, entity player )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeAddons_SetIsMixtapeLeader"></a>
### MeleeAddons_SetIsMixtapeLeader

```
void MeleeAddons_SetIsMixtapeLeader( entity weapon, bool isLeader )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeCustomization_ShouldHideIfLocked"></a>
### MeleeCustomization_ShouldHideIfLocked

```
bool MeleeCustomization_ShouldHideIfLocked( ItemFlavor component )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeShared_Init"></a>
### MeleeShared_Init

```
void MeleeShared_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetAllActivationAddOns"></a>
### MeleeSkin_GetAllActivationAddOns

```
array< ItemFlavor > MeleeSkin_GetAllActivationAddOns( ItemFlavor meleeSkin )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetCamoIndex"></a>
### MeleeSkin_GetCamoIndex

```
int MeleeSkin_GetCamoIndex( ItemFlavor meleeSkin )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetCharacterFlavor"></a>
### MeleeSkin_GetCharacterFlavor

```
ItemFlavor MeleeSkin_GetCharacterFlavor( ItemFlavor meleeSkin )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetEquipImage"></a>
### MeleeSkin_GetEquipImage

```
asset MeleeSkin_GetEquipImage( ItemFlavor flavor )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="MeleeSkin_GetEquipImage"></a>
### MeleeSkin_GetEquipImage

```
asset MeleeSkin_GetEquipImage( ItemFlavor rawMeleeSkin )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="MeleeSkin_GetItemInspectOffset"></a>
### MeleeSkin_GetItemInspectOffset

```
vector MeleeSkin_GetItemInspectOffset( ItemFlavor flavor )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetItemInspectScale"></a>
### MeleeSkin_GetItemInspectScale

```
float MeleeSkin_GetItemInspectScale( ItemFlavor flavor )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetKOSound"></a>
### MeleeSkin_GetKOSound

```
string MeleeSkin_GetKOSound( ItemFlavor meleeSkin )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetMeleeSkinFromPlayer"></a>
### MeleeSkin_GetMeleeSkinFromPlayer

```
ItemFlavor MeleeSkin_GetMeleeSkinFromPlayer( entity player )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetMenuAnimSeq"></a>
### MeleeSkin_GetMenuAnimSeq

```
asset MeleeSkin_GetMenuAnimSeq( ItemFlavor meleeSkin )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="MeleeSkin_GetMenuAnimSeq"></a>
### MeleeSkin_GetMenuAnimSeq

```
asset MeleeSkin_GetMenuAnimSeq( ItemFlavor rawMeleeSkin )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="MeleeSkin_GetMenuInspectAnimSeq"></a>
### MeleeSkin_GetMenuInspectAnimSeq

```
asset MeleeSkin_GetMenuInspectAnimSeq( ItemFlavor rawMeleeSkin )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetMenuModel"></a>
### MeleeSkin_GetMenuModel

```
asset MeleeSkin_GetMenuModel( ItemFlavor meleeSkin )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetMenuModelRotation"></a>
### MeleeSkin_GetMenuModelRotation

```
vector MeleeSkin_GetMenuModelRotation( ItemFlavor meleeSkin )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetSkinName"></a>
### MeleeSkin_GetSkinName

```
string MeleeSkin_GetSkinName( ItemFlavor meleeSkin )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetSkinNameFromPlayer"></a>
### MeleeSkin_GetSkinNameFromPlayer

```
string MeleeSkin_GetSkinNameFromPlayer( entity player )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetSortOrdinal"></a>
### MeleeSkin_GetSortOrdinal

```
int MeleeSkin_GetSortOrdinal( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_GetStoreImage"></a>
### MeleeSkin_GetStoreImage

```
asset MeleeSkin_GetStoreImage( ItemFlavor flavor )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="MeleeSkin_GetStoreImage"></a>
### MeleeSkin_GetStoreImage

```
asset MeleeSkin_GetStoreImage( ItemFlavor rawMeleeSkin )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="MeleeSkin_HasActivationAddOn"></a>
### MeleeSkin_HasActivationAddOn

```
bool MeleeSkin_HasActivationAddOn( ItemFlavor meleeSkin )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_HasLoadoutSlot"></a>
### MeleeSkin_HasLoadoutSlot

```
bool MeleeSkin_HasLoadoutSlot( ItemFlavor character )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_HasSpecificCharacterFlavor"></a>
### MeleeSkin_HasSpecificCharacterFlavor

```
bool MeleeSkin_HasSpecificCharacterFlavor( ItemFlavor meleeSkin )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_IsItemFlavorUnlocked"></a>
### MeleeSkin_IsItemFlavorUnlocked

```
bool MeleeSkin_IsItemFlavorUnlocked( EHI playerEHI, ItemFlavor meleeSkin, bool shouldIgnoreGRX = false, bool shouldIgnoreOtherSlots = false )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_IsRewardForActiveCollectionEvent"></a>
### MeleeSkin_IsRewardForActiveCollectionEvent

```
bool MeleeSkin_IsRewardForActiveCollectionEvent( ItemFlavor itemFlav )
```
- kind script; VM UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_IsRewardForActiveEvent"></a>
### MeleeSkin_IsRewardForActiveEvent

```
bool MeleeSkin_IsRewardForActiveEvent( ItemFlavor itemFlav )
```
- kind script; VM UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_IsRewardForActiveStoreEvent"></a>
### MeleeSkin_IsRewardForActiveStoreEvent

```
bool MeleeSkin_IsRewardForActiveStoreEvent( ItemFlavor itemFlav )
```
- kind script; VM UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_RemapSkinToDamageSourceId"></a>
### MeleeSkin_RemapSkinToDamageSourceId

```
void MeleeSkin_RemapSkinToDamageSourceId( var damageInfo, table<string, table< int, int > > heirloomSkinRemap )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_ShouldHideIfLocked"></a>
### MeleeSkin_ShouldHideIfLocked

```
bool MeleeSkin_ShouldHideIfLocked( ItemFlavor meleeSkin )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSkin_ShouldPlayAnimSeqInLootCeremony"></a>
### MeleeSkin_ShouldPlayAnimSeqInLootCeremony

```
bool MeleeSkin_ShouldPlayAnimSeqInLootCeremony( ItemFlavor meleeSkin )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeSyncedShared_Init"></a>
### MeleeSyncedShared_Init

```
void MeleeSyncedShared_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="MeleeWeapon_GetBattlePassScale"></a>
### MeleeWeapon_GetBattlePassScale

```
float MeleeWeapon_GetBattlePassScale( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetBattlePassVectorScale"></a>
### MeleeWeapon_GetBattlePassVectorScale

```
float MeleeWeapon_GetBattlePassVectorScale( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetInspectVectorScale"></a>
### MeleeWeapon_GetInspectVectorScale

```
float MeleeWeapon_GetInspectVectorScale( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetItemInspectOffset"></a>
### MeleeWeapon_GetItemInspectOffset

```
vector MeleeWeapon_GetItemInspectOffset( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetItemInspectScale"></a>
### MeleeWeapon_GetItemInspectScale

```
float MeleeWeapon_GetItemInspectScale( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetKOSound"></a>
### MeleeWeapon_GetKOSound

```
string MeleeWeapon_GetKOSound( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetLootCeremonyOriginOffset"></a>
### MeleeWeapon_GetLootCeremonyOriginOffset

```
vector MeleeWeapon_GetLootCeremonyOriginOffset( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetLootCeremonyScale"></a>
### MeleeWeapon_GetLootCeremonyScale

```
float MeleeWeapon_GetLootCeremonyScale( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetLootCeremonyVectorScale"></a>
### MeleeWeapon_GetLootCeremonyVectorScale

```
float MeleeWeapon_GetLootCeremonyVectorScale( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetMainWeaponClassname"></a>
### MeleeWeapon_GetMainWeaponClassname

```
string MeleeWeapon_GetMainWeaponClassname( ItemFlavor meleeWeapon )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetMenuModelRotation"></a>
### MeleeWeapon_GetMenuModelRotation

```
vector MeleeWeapon_GetMenuModelRotation( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetMilestoneEventOffset"></a>
### MeleeWeapon_GetMilestoneEventOffset

```
vector MeleeWeapon_GetMilestoneEventOffset( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetOffhandWeaponClassname"></a>
### MeleeWeapon_GetOffhandWeaponClassname

```
string MeleeWeapon_GetOffhandWeaponClassname( ItemFlavor meleeWeapon )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetStoreVectorScale"></a>
### MeleeWeapon_GetStoreVectorScale

```
float MeleeWeapon_GetStoreVectorScale( ItemFlavor meleeWeapon )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_GetWeaponType"></a>
### MeleeWeapon_GetWeaponType

```
int MeleeWeapon_GetWeaponType( ItemFlavor flavor )
```
- kind script; VM SERVER, CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeapon_OnGenericMeleeWeaponPrimaryAttack"></a>
### MeleeWeapon_OnGenericMeleeWeaponPrimaryAttack

```
int MeleeWeapon_OnGenericMeleeWeaponPrimaryAttack( entity weapon, entity player )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeaponCosmetics_Apply"></a>
### MeleeWeaponCosmetics_Apply

```
void MeleeWeaponCosmetics_Apply( entity player )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="MeleeWeaponCosmetics_Apply"></a>
### MeleeWeaponCosmetics_Apply

```
void MeleeWeaponCosmetics_Apply( entity player, bool skipOffhand = false )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`; differs between VMs

<a id="MeleeWeaponCosmetics_ApplyForWeapon"></a>
### MeleeWeaponCosmetics_ApplyForWeapon

```
void MeleeWeaponCosmetics_ApplyForWeapon( entity player, entity weapon )
```
- kind script; VM SERVER, CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="MeleeWeaponInterface"></a>
### MeleeWeaponInterface

```
struct MeleeWeaponInterface
```
- kind script; VM CLIENT, UI; family melee; struct; source `scripts/vscripts/melee/sh_melee.gnut`

```
void functionref ( entity, entity, entity ) callback_OnMeleeHit = null
vector functionref ( entity, entity, entity, vector ) callback_GetCustomKnockbackForce = null
bool functionref ( entity, entity, entity, vector ) callback_PerformCustomVictimKnockback = null
```

<a id="OnSuccessfulSyncedMelee"></a>
### OnSuccessfulSyncedMelee

```
void OnSuccessfulSyncedMelee( entity victim, entity attacker, var damageInfo )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="PrecacheAllParticleSystemsOfMeleeSkinVfxAliases"></a>
### PrecacheAllParticleSystemsOfMeleeSkinVfxAliases

```
void PrecacheAllParticleSystemsOfMeleeSkinVfxAliases( ItemFlavor meleeSkin )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="RequestSetDeathboxEquipForMeleeSkin"></a>
### RequestSetDeathboxEquipForMeleeSkin

```
void RequestSetDeathboxEquipForMeleeSkin( EHI playerEHI, LoadoutEntry entry, ItemFlavor meleeSkin, ItemFlavor deathbox )
```
- kind script; VM CLIENT, UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="ServerCallback_Loadouts_DeathboxEquipForMeleeSkinToggled"></a>
### ServerCallback_Loadouts_DeathboxEquipForMeleeSkinToggled

```
void ServerCallback_Loadouts_DeathboxEquipForMeleeSkinToggled( int characterGUID, int skinGUID, int deathboxGUID )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee.gnut`

<a id="ServerCallback_SyncedMeleeDone"></a>
### ServerCallback_SyncedMeleeDone

```
void ServerCallback_SyncedMeleeDone(  )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="ServerCallback_WatchForSyncedMeleeCancelPeriod"></a>
### ServerCallback_WatchForSyncedMeleeCancelPeriod

```
void ServerCallback_WatchForSyncedMeleeCancelPeriod( float allowedCancelTime )
```
- kind script; VM CLIENT; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="TryStartSyncedMelee"></a>
### TryStartSyncedMelee

```
bool TryStartSyncedMelee( entity attacker, entity target )
```
- kind script; VM SERVER; family melee; source `scripts/vscripts/melee/sh_melee_synced.gnut`

<a id="UniversalMelee_IsItemFlavorUniversalMelee"></a>
### UniversalMelee_IsItemFlavorUniversalMelee

```
bool UniversalMelee_IsItemFlavorUniversalMelee( ItemFlavor meleeSetItem )
```
- kind script; VM UI; family melee; source `scripts/vscripts/melee/sh_melee.gnut`
