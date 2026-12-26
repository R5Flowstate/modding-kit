# S30 script API reference

## Family: pilot (571 entries)

<a id="AddCallback_ZiplineMount"></a>
### AddCallback_ZiplineMount

```
void AddCallback_ZiplineMount( void functionref(entity,entity) callback )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="AddCallback_ZiplineStart"></a>
### AddCallback_ZiplineStart

```
void AddCallback_ZiplineStart( void functionref(entity,entity) callback )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="AddCallback_ZiplineStop"></a>
### AddCallback_ZiplineStop

```
void AddCallback_ZiplineStop( void functionref(entity) callback )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="AirboneRegen_MonitorInAirHeal"></a>
### AirboneRegen_MonitorInAirHeal

```
void AirboneRegen_MonitorInAirHeal( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_airborne_health_regen.gnut`

<a id="ALTER_VOICE"></a>
### ALTER_VOICE

```
const string ALTER_VOICE = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_alter.gnut`

<a id="AlterExtraScript_Init"></a>
### AlterExtraScript_Init

```
void AlterExtraScript_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_alter.gnut`

<a id="AnimDoneStuckInSolidFailSafe"></a>
### AnimDoneStuckInSolidFailSafe

```
void AnimDoneStuckInSolidFailSafe( entity guy )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="AttemptWeaponSlingSwap"></a>
### AttemptWeaponSlingSwap

```
void AttemptWeaponSlingSwap( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="Augment_ArmorOverflow_GetShieldMax"></a>
### Augment_ArmorOverflow_GetShieldMax

```
int Augment_ArmorOverflow_GetShieldMax( entity player, int shieldMax )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_armor_overflow.nut`
- Adds the amp's capacity on top of whatever the armor gives, never past the cap.

<a id="Augment_HealOverflow_GetHealOverflowToShieldAmount"></a>
### Augment_HealOverflow_GetHealOverflowToShieldAmount

```
float Augment_HealOverflow_GetHealOverflowToShieldAmount( ConsumableInfo info )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`

<a id="Augment_HealOverflow_GetPreviewBar"></a>
### Augment_HealOverflow_GetPreviewBar

```
int Augment_HealOverflow_GetPreviewBar( entity player, ConsumableInfo info )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`
- 0 = not an amp item, 1 = health bar (syringe), 2 = shield bar (cell)

<a id="Augment_HealOverflow_GetPreviewTargets"></a>
### Augment_HealOverflow_GetPreviewTargets

```
TargetKitHealthAmounts Augment_HealOverflow_GetPreviewTargets( entity player, ConsumableInfo kitInfo, TargetKitHealthAmounts targetValues )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`

<a id="Augment_HealOverflow_GetShieldOverflowToHealAmount"></a>
### Augment_HealOverflow_GetShieldOverflowToHealAmount

```
float Augment_HealOverflow_GetShieldOverflowToHealAmount( ConsumableInfo info )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`

<a id="Augment_HealOverflow_HealOverTime"></a>
### Augment_HealOverflow_HealOverTime

```
bool Augment_HealOverflow_HealOverTime(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`

<a id="Augment_HealOverflow_UpdateConsumableUse"></a>
### Augment_HealOverflow_UpdateConsumableUse

```
void Augment_HealOverflow_UpdateConsumableUse( entity player, ConsumableInfo info, float healthGainAmount, float shieldGainAmount )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`
- A cell refills shields and a syringe refills health, a pip at a time, until the player takes damage.

<a id="Augment_InfiniteAmmo_AllowCrateWeapons"></a>
### Augment_InfiniteAmmo_AllowCrateWeapons

```
bool Augment_InfiniteAmmo_AllowCrateWeapons(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_infinite_ammo.nut`

<a id="Augment_InfiniteAmmo_ShouldBlockDefaultPickup"></a>
### Augment_InfiniteAmmo_ShouldBlockDefaultPickup

```
bool Augment_InfiniteAmmo_ShouldBlockDefaultPickup( entity player, LootData lootData )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_infinite_ammo.nut`

<a id="Augment_InfiniteFrag_AmmoUsage"></a>
### Augment_InfiniteFrag_AmmoUsage

```
int Augment_InfiniteFrag_AmmoUsage( entity player, entity weapon )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_infinite_frags.nut`

<a id="Augment_LegendExpert_ShouldTacRefreshOnKnock"></a>
### Augment_LegendExpert_ShouldTacRefreshOnKnock

```
bool Augment_LegendExpert_ShouldTacRefreshOnKnock( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_legend_expert.nut`

<a id="AUGMENT_SLOT_REF"></a>
### AUGMENT_SLOT_REF

```
const string AUGMENT_SLOT_REF = " "
```
- kind script; VM SERVER, CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_BatteryPrinter_PlayerHasInfiniteConsumableUses"></a>
### Augments_BatteryPrinter_PlayerHasInfiniteConsumableUses

```
bool Augments_BatteryPrinter_PlayerHasInfiniteConsumableUses( entity player, string itemName )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_battery_printer.nut`

<a id="Augments_BatteryPrinter_RequireAltUseForUnneededAmmo"></a>
### Augments_BatteryPrinter_RequireAltUseForUnneededAmmo

```
bool Augments_BatteryPrinter_RequireAltUseForUnneededAmmo(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_battery_printer.nut`

<a id="Augments_Enabled"></a>
### Augments_Enabled

```
bool Augments_Enabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_GetFlyerDeathboxAugmentChance"></a>
### Augments_GetFlyerDeathboxAugmentChance

```
float Augments_GetFlyerDeathboxAugmentChance(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_GetHotZoneAugmentCount"></a>
### Augments_GetHotZoneAugmentCount

```
int Augments_GetHotZoneAugmentCount(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_GetHotZoneAugmentLootGroup"></a>
### Augments_GetHotZoneAugmentLootGroup

```
string Augments_GetHotZoneAugmentLootGroup(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_GetInfAmmoAugReworkEnabled"></a>
### Augments_GetInfAmmoAugReworkEnabled

```
bool Augments_GetInfAmmoAugReworkEnabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_GetPlayerAugmentIcon"></a>
### Augments_GetPlayerAugmentIcon

```
asset Augments_GetPlayerAugmentIcon( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_InfiniteAmmo_RequireAltUseForUnneededAmmo"></a>
### Augments_InfiniteAmmo_RequireAltUseForUnneededAmmo

```
bool Augments_InfiniteAmmo_RequireAltUseForUnneededAmmo(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_infinite_ammo.nut`

<a id="Augments_Init"></a>
### Augments_Init

```
void Augments_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_IsValidRef"></a>
### Augments_IsValidRef

```
bool Augments_IsValidRef( string lootRef )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`

<a id="Augments_RollSupportBinAugment"></a>
### Augments_RollSupportBinAugment

```
string Augments_RollSupportBinAugment(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_augments.nut`
- "" when the roll misses.

<a id="AutoWhiteRavens_Init"></a>
### AutoWhiteRavens_Init

```
void AutoWhiteRavens_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_auto_white_ravens.gnut`

<a id="BALLISTIC_SLING_WEAPON_EQIPPED_1P"></a>
### BALLISTIC_SLING_WEAPON_EQIPPED_1P

```
const string BALLISTIC_SLING_WEAPON_EQIPPED_1P = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="BatteryPowered_GetPassiveRegenDelay"></a>
### BatteryPowered_GetPassiveRegenDelay

```
float BatteryPowered_GetPassiveRegenDelay( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battery_powered.gnut`

<a id="BatteryPowered_GetPassiveRegenRate"></a>
### BatteryPowered_GetPassiveRegenRate

```
float BatteryPowered_GetPassiveRegenRate( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battery_powered.gnut`

<a id="BattleSense_ServerCallback_UpdateEnd"></a>
### BattleSense_ServerCallback_UpdateEnd

```
void BattleSense_ServerCallback_UpdateEnd(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="BattleSense_ServerCallback_UpdateStart"></a>
### BattleSense_ServerCallback_UpdateStart

```
void BattleSense_ServerCallback_UpdateStart(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="BattleSense_ShouldBeActivated"></a>
### BattleSense_ShouldBeActivated

```
bool BattleSense_ShouldBeActivated( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="BreakRebuiltDoor"></a>
### BreakRebuiltDoor

```
void BreakRebuiltDoor( entity door )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="CanPlayerEquipLootEntToSling"></a>
### CanPlayerEquipLootEntToSling

```
bool CanPlayerEquipLootEntToSling( entity player, entity lootEnt, bool doPlayerChecks = true )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`; differs between VMs

<a id="CanPlayerEquipLootEntToSling"></a>
### CanPlayerEquipLootEntToSling

```
bool CanPlayerEquipLootEntToSling( entity player, entity lootEnt, bool doUltCheck, bool doOverheatCheck )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`; differs between VMs

<a id="CanPlayerEquipWeaponRefToSling"></a>
### CanPlayerEquipWeaponRefToSling

```
bool CanPlayerEquipWeaponRefToSling( entity player, string ref, bool doPlayerChecks = true )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="CanPlayerRemoteInteractWithDeathbox"></a>
### CanPlayerRemoteInteractWithDeathbox

```
bool CanPlayerRemoteInteractWithDeathbox( entity player, entity deathbox )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="ClHealthHud_Init"></a>
### ClHealthHud_Init

```
void ClHealthHud_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="ClientCallback_CancelRevive"></a>
### ClientCallback_CancelRevive

```
void ClientCallback_CancelRevive( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="ClientCallback_Sur_SlingToMainWeaponSlot"></a>
### ClientCallback_Sur_SlingToMainWeaponSlot

```
void ClientCallback_Sur_SlingToMainWeaponSlot( entity player, int slot )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="ClientCallback_ToggleThrowPower"></a>
### ClientCallback_ToggleThrowPower

```
void ClientCallback_ToggleThrowPower( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_grenadier.gnut`

<a id="ClientCodeCallback_OnPlayerPOIWaypointCreated"></a>
### ClientCodeCallback_OnPlayerPOIWaypointCreated

```
void ClientCodeCallback_OnPlayerPOIWaypointCreated( entity waypoint, int poiType, vector pos, entity ent, int teamNum )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="ClientCodeCallback_PostWeaponCycle"></a>
### ClientCodeCallback_PostWeaponCycle

```
void ClientCodeCallback_PostWeaponCycle( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="ClientCodeCallback_WaypointPOIGetTraceDistScale"></a>
### ClientCodeCallback_WaypointPOIGetTraceDistScale

```
float ClientCodeCallback_WaypointPOIGetTraceDistScale(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="ClientCodeCallback_WaypointPOIVisibilityChanged"></a>
### ClientCodeCallback_WaypointPOIVisibilityChanged

```
void ClientCodeCallback_WaypointPOIVisibilityChanged( entity waypoint, bool isVisible )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="CLPassiveAdrenaline_Init"></a>
### CLPassiveAdrenaline_Init

```
void CLPassiveAdrenaline_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_passive_adrenaline.gnut`

<a id="CLTrackingVision_Init"></a>
### CLTrackingVision_Init

```
void CLTrackingVision_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="CodeCallback_IsLeechable"></a>
### CodeCallback_IsLeechable

```
bool CodeCallback_IsLeechable( entity player, entity target )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="CodeCallback_LeechStart"></a>
### CodeCallback_LeechStart

```
void CodeCallback_LeechStart( entity player, entity target )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_leeching.gnut`

<a id="CodeCallback_OnPlayerGlideStart"></a>
### CodeCallback_OnPlayerGlideStart

```
void CodeCallback_OnPlayerGlideStart( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="CodeCallback_OnPlayerGlideStop"></a>
### CodeCallback_OnPlayerGlideStop

```
void CodeCallback_OnPlayerGlideStop( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="CodeCallback_ZiplineMove"></a>
### CodeCallback_ZiplineMove

```
void CodeCallback_ZiplineMove( entity player, entity zipline )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="CodeCallback_ZiplineStart"></a>
### CodeCallback_ZiplineStart

```
void CodeCallback_ZiplineStart( entity player, entity zipline )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="CodeCallback_ZiplineStop"></a>
### CodeCallback_ZiplineStop

```
void CodeCallback_ZiplineStop( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="CONDUIT_PASSIVE_BEST_TARGET_NETVAR"></a>
### CONDUIT_PASSIVE_BEST_TARGET_NETVAR

```
const string CONDUIT_PASSIVE_BEST_TARGET_NETVAR = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_conduit.gnut`

<a id="CONDUIT_PASSIVE_CHARGE_END_NETVAR"></a>
### CONDUIT_PASSIVE_CHARGE_END_NETVAR

```
const string CONDUIT_PASSIVE_CHARGE_END_NETVAR = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_conduit.gnut`

<a id="Crafting_ClientToServer_PingConsoleFromMap"></a>
### Crafting_ClientToServer_PingConsoleFromMap

```
void Crafting_ClientToServer_PingConsoleFromMap( entity player, entity console )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="CreateGunAttachedShield_PropDynamic"></a>
### CreateGunAttachedShield_PropDynamic

```
entity CreateGunAttachedShield_PropDynamic( GunShieldSettings gs )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_gun_shield.gnut`
- This creates the 3P shield, 1P shield needs to get created separately Gibraltar's shield uses this function

<a id="CreateGunAttachedShield_PropShield"></a>
### CreateGunAttachedShield_PropShield

```
entity CreateGunAttachedShield_PropShield( GunShieldSettings gs )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_gun_shield.gnut`
- Incap shield and others uses this function (NOT Gibraltar)

<a id="CreateRopeEntities"></a>
### CreateRopeEntities

```
table CreateRopeEntities( table Table )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="CreateSlingPassiveRui_Internal"></a>
### CreateSlingPassiveRui_Internal

```
void CreateSlingPassiveRui_Internal( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="CRYPTO_TRAILBLAZER_BEST_TARGET_NETVAR"></a>
### CRYPTO_TRAILBLAZER_BEST_TARGET_NETVAR

```
const string CRYPTO_TRAILBLAZER_BEST_TARGET_NETVAR = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/_pilot_passive_crypto.gnut`

<a id="CRYPTO_TRAILBLAZER_CHARGE_END_NETVAR"></a>
### CRYPTO_TRAILBLAZER_CHARGE_END_NETVAR

```
const string CRYPTO_TRAILBLAZER_CHARGE_END_NETVAR = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/_pilot_passive_crypto.gnut`

<a id="DamageOverlayUpdate"></a>
### DamageOverlayUpdate

```
void DamageOverlayUpdate( entity player, float healthFrac, float lastHealthFrac )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="DataKnifeCanceledSounds"></a>
### DataKnifeCanceledSounds

```
void DataKnifeCanceledSounds( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="DataKnifeSuccessSounds"></a>
### DataKnifeSuccessSounds

```
void DataKnifeSuccessSounds( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="DeployMedicCover"></a>
### DeployMedicCover

```
void DeployMedicCover( entity medicPlayer, entity patientPlayer, float duration, vector animRefAngles, bool endCrouched )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="DestroySlingPassiveRui"></a>
### DestroySlingPassiveRui

```
void DestroySlingPassiveRui( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="DEV_BattleSense_ServerCallback_DebugEnd"></a>
### DEV_BattleSense_ServerCallback_DebugEnd

```
void DEV_BattleSense_ServerCallback_DebugEnd(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="DEV_BattleSense_ServerCallback_DebugStart"></a>
### DEV_BattleSense_ServerCallback_DebugStart

```
void DEV_BattleSense_ServerCallback_DebugStart(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="DisableLeeching"></a>
### DisableLeeching

```
void DisableLeeching( entity self )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="DoesPlayerHaveWeaponSling"></a>
### DoesPlayerHaveWeaponSling

```
bool DoesPlayerHaveWeaponSling( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="DoLeech"></a>
### DoLeech

```
void DoLeech( entity self, entity leecher )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="DoLeechAnimEvent"></a>
### DoLeechAnimEvent

```
void DoLeechAnimEvent( entity self )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`
- called when any entity gets leeched

<a id="DRONE_RIDER_WEAPON_NAME"></a>
### DRONE_RIDER_WEAPON_NAME

```
const string DRONE_RIDER_WEAPON_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="DroneRider_PassiveToggle"></a>
### DroneRider_PassiveToggle

```
void DroneRider_PassiveToggle( entity player, int pas, bool didHave, bool nowHas )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="DropSlingWeapon"></a>
### DropSlingWeapon

```
entity DropSlingWeapon( entity player, string equipSlot, vector dropOrigin, vector dropVel )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="EnableLeeching"></a>
### EnableLeeching

```
void EnableLeeching( entity self )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="EnemyAssistHighlight_Init"></a>
### EnemyAssistHighlight_Init

```
void EnemyAssistHighlight_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_enemy_assist_highlight.gnut`

<a id="EnemyAssistHighlight_SV2CL_ManageHighlightOtherPlayers"></a>
### EnemyAssistHighlight_SV2CL_ManageHighlightOtherPlayers

```
void EnemyAssistHighlight_SV2CL_ManageHighlightOtherPlayers(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_enemy_assist_highlight.gnut`

<a id="eOvershieldSourceIndex"></a>
### eOvershieldSourceIndex

```
enum eOvershieldSourceIndex
```
- kind script; VM SERVER, CLIENT; family pilot; enum; source `scripts/vscripts/pilot/sh_pilot_physical_overshield.gnut`

```
ZIPLINE_UPGRADE
PHASE_BREACH_UPGRADE
COUNT
```

<a id="eTrackingVisionNetworkedPOITypes"></a>
### eTrackingVisionNetworkedPOITypes

```
enum eTrackingVisionNetworkedPOITypes
```
- kind script; VM SERVER, CLIENT; family pilot; enum; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`
- Enum defining the various types of points of intrest for tracking vision. Tracking events must be added to the activeTrackingEvents table in _pilot_tracking_vision.gnut before they will be networked to client.

```
DROPPOD
TITANFALL
TITAN_EMBARK
TITAN_DISEMBARK
DOOR_USE
DOOR_DESTROYED
PLAYER_CLASS_DEPLOYABLE
PLAYER_DEATH
PLAYER_KILLER
PLAYER_HEAL
PLAYER_RELOAD
PLAYER_STARTBLEEDOUT
PLAYER_TOOK_DAMAGE
PLAYER_FIRE_WEAPON_BULLET
PLAYER_FIRE_WEAPON_GRENADE
PLAYER_OPENDROPPOD
PLAYER_LOOTBIN_USED
PLAYER_TRAVERSAL_ZIPLINE_START
PLAYER_TRAVERSAL_ZIPLINE_STOP
PLAYER_TRAVERSAL_FOOTPRINT
PLAYER_TRAVERSAL_SLIDE
PLAYER_TRAVERSAL_MANTLE
PLAYER_TRAVERSAL_JUMP_DOWN_START
PLAYER_TRAVERSAL_JUMP_DOWN_STOP
PLAYER_TRAVERSAL_LAUNCH_PAD
PLAYER_ABILITIES_PHASE_DASH_START
PLAYER_ABILITIES_PHASE_DASH_STOP
PLAYER_ABILITIES_SMOKE
PLAYER_ABILITIES_GAS
PLAYER_LOOT_PICKUP
PLAYER_LOOT_PICKUP_AMMO
PLAYER_LOOT_PICKUP_ARMOR
PLAYER_LOOT_PICKUP_ATTACHMENT
PLAYER_LOOT_PICKUP_WEAPON
PLAYER_LOOT_PICKUP_GRENADE
PLAYER_LOOT_PICKUP_JUMPKIT
PLAYER_LOOT_PICKUP_HEALTH
PLAYER_LOOT_PICKUP_HELMET
PLAYER_LOOT_PICKUP_BACKPACK
PLAYER_LOOT_PICKUP_INCAPSHIELD
PLAYER_LOOT_PICKUP_DATAKNIFE
PLAYER_LOOT_EXCHANGE_ARMOR
PLAYER_LOOT_EXCHANGE_WEAPON
PLAYER_LOOT_EXCHANGE_JUMPKIT
PLAYER_LOOT_EXCHANGE_HELMET
PLAYER_LOOT_EXCHANGE_BACKPACK
PLAYER_LOOT_EXCHANGE_INCAPSHIELD
PLAYER_LOOT_DROP
PLAYER_LOOT_DROP_AMMO
PLAYER_LOOT_DROP_ARMOR
PLAYER_LOOT_DROP_ATTACHMENT
PLAYER_LOOT_DROP_WEAPON
PLAYER_LOOT_DROP_GRENADE
PLAYER_LOOT_DROP_JUMPKIT
PLAYER_LOOT_DROP_HEALTH
PLAYER_LOOT_DROP_HELMET
PLAYER_LOOT_DROP_BACKPACK
PLAYER_LOOT_DROP_INCAPSHIELD
PLAYER_LOOT_DROP_DATAKNIFE
PLAYER_ABILITY_DIRTY_BOMB
PLAYER_ABILITY_DEPLOYABLE_MEDIC
PLAYER_ABILITY_JUMP_PAD
PLAYER_ABILITY_BUBBLE_BUNKER
PLAYER_ABILITY_TESLA_TRAP
PLAYER_ABILITY_TROPHY_SYSTEM
PLAYER_ABILITY_PHASE_GATE
PLAYER_ABILITY_TRANSLOCATION_TOSS
PLAYER_ABILITY_TRANSLOCATION_TELEPORT
PLAYER_ABILITY_BLACK_MARKET
PLAYER_ABILITY_COVER_WALL
PLAYER_ABILITY_TURRET
PLAYER_ABILITY_BLACK_HOLE
PLAYER_ABILITY_SPACE_ELEVATOR
PLAYER_TRAVERSAL_ELEVATOR_ENTER
PLAYER_TRAVERSAL_ELEVATOR_EXIT
PLAYER_LOOT_PICKUP_GADGET
PLAYER_LOOT_EXCHANGE_GADGET
PLAYER_LOOT_DROP_GADGET
PLAYER_LOOT_ABILITY_VOID_RING
PLAYER_ABILITY_MORTAR_RING_START
PLAYER_ABILITY_MORTAR_RING_END
PLAYER_ABILITY_KNUCKLE_CLUSTER
PLAYER_ABILITY_VALK_PASSIVE_START
PLAYER_ABILITY_VALK_PASSIVE_END
PLAYER_ABILITY_VALK_TACTICAL
PLAYER_ABILITY_VALK_ULTIMATE_START
PLAYER_ABILITY_VALK_ULTIMATE_END
PLAYER_ABILITY_FOCUS_OF_ATTENTION
PLAYER_ABILITY_ECHO_LOCATOR
PLAYER_ABILITY_MAGGIE_RIOT_DRILL_START
PLAYER_ABILITY_MAGGIE_RIOT_DRILL_END
PLAYER_ABILITY_MAGGIE_WRECKING_BALL_START
PLAYER_ABILITY_MAGGIE_WRECKING_BALL_PATH
PLAYER_ABILITY_MAGGIE_WRECKING_BALL_END
PLAYER_ABILITY_ASH_DATAKNIFE_USED
PLAYER_ABILITY_ASH_ENEMY_TETHERED
PLAYER_ABILITY_ASH_PORTAL_ENTER
PLAYER_ABILITY_ASH_PORTAL_EXIT
PLAYER_ABILITY_NEWCASTLE_ARMORED_LEAP_START
PLAYER_ABILITY_NEWCASTLE_ARMORED_LEAP_END
PLAYER_ABILITY_NEWCASTLE_MOBILE_SHIELD_START
PLAYER_ABILITY_NEWCASTLE_MOBILE_SHIELD_END
PLAYER_ABILITY_VANTAGE_JETDRIVE_START
PLAYER_ABILITY_VANTAGE_JETDRIVE_END
PLAYER_ABILITY_VANTAGE_ULTIMATE_FIRED
PLAYER_ABILITY_CATALYST_BARRICADE
PLAYER_ABILITY_CATALYST_SPIKES
PLAYER_ABILITY_CATALYST_DARK_VEIL_START
PLAYER_ABILITY_CATALYST_DARK_VEIL_END
PLAYER_ABILITY_REDEPLOY_BALLOON
PLAYER_ABILITY_BALLISTIC_DEBUFF_ZONE
PLAYER_ABILITY_BALLISTIC_PORTABLE_AUTO_LOADER
PLAYER_ABILITY_REVENANT_POUNCE_START
PLAYER_ABILITY_REVENANT_POUNCE_LAND
PLAYER_ABILITY_REVENANT_FORGED_SHADOWS
PLAYER_ABILITY_CONDUIT_TACTICAL
PLAYER_ABILITY_CONDUIT_ULTIMATE_DAMAGE
PLAYER_ABILITY_ALTER_ULTIMATE_PLACED
PLAYER_ABILITY_ALTER_ULTIMATE_USED
PLAYER_ABILITY_ALTER_TACTICAL_USED
PLAYER_ABILITY_ALTER_PASSIVE_USED
PLAYER_ABILITY_SPRROW_DOUBLE_JUMP
PLAYER_ABILITY_SPRROW_TRACKER_DART
PLAYER_ABILITY_SPRROW_STINGER_BOLT
BREACH_GLASS_BROKEN
BREACH_GLASS_REINFORCED
_count
```

<a id="eUpgradeXPActions"></a>
### eUpgradeXPActions

```
enum eUpgradeXPActions
```
- kind script; VM SERVER, CLIENT, UI; family pilot; enum; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

```
INVALID = -1
RESPAWN
REVIVE
KNOCK
ASSIST
SQUADWIPE
LOOTBIN
BEACONSCAN
RINGSCAN
PERKBIN
CRATEREVEAL
XPSTATION
EXPLORATION
RINGCLOSE
WILDLIFE
BANNERPICKUP
FINISHER
CRATELOOT
VAULT
BOUNTY
DAMAGE
EXPLOSIVEHOLD
FLYERKILL
XPCACHE
XPCACHE_SMALL
XPCACHE_LARGE
XPCACHE_DYNAMIC
XPCACHE_TINY
CACHESHARE
SHARED_CACHE
BLOODHOUNDTRIALS
MODESTARTXP
HUNTSUCCESS
HUNTSURVIVED
UNDERDOGBONUS
ARMORY
MINGUARANTEEDLOOT_RESPAWN
RESPAWN_TOKEN_PRESERVED
HOPUP_ULT_ACCEL
SET_EVO_LEVEL
FREESPAWNS_NO_DEATH_FEAT
MYTHIC_BIN_LOOTED
MAXLEVEL_SHARED
BECOME_KILL_LEADER
KILLED_KILL_LEADER
OTHER_SQUAD_ELIM
ZIPLINE_RIDER
COLLECTED_ENDORSEMENT
EVENT_MELEE_HEIRLOOM_BAT_01
EVENT_MELEE_HEIRLOOM_BAT_02
EVENT_MELEE_HEIRLOOM_BAT_03
EVENT_MYTHIC_WEAPON_S26_01
EVENT_MYTHIC_WEAPON_S26_02
EVENT_MYTHIC_WEAPON_S26_03
REVENGE_KILL
NEMESIS_KILL
COMEBACK_KILL
FIRST_STRIKE_KILL
IN_AIR_KNOCK
ON_ZIPLINE_KNOCK
KNOCK_ENEMY_IN_AIR
KNOCK_ENEMY_ON_ZIPLINE
INHERITED_EVO_FROM_PREVIOUS_OWNER
HOVERBOARD_TRICK_COMBO_1
HOVERBOARD_TRICK_COMBO_2
HOVERBOARD_TRICK_COMBO_3
HOVERBOARD_TRICK_COMBO_4
HOVERBOARD_RAM_KNOCK
CLASS_ACTION_BONUS
DEV_TESTING
COUNT
```

<a id="EVO_HARVESTER_CLOSE_IDLE_ANIM"></a>
### EVO_HARVESTER_CLOSE_IDLE_ANIM

```
const string EVO_HARVESTER_CLOSE_IDLE_ANIM = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="EVO_HARVESTER_CLOSE_TO_OPEN_ANIM"></a>
### EVO_HARVESTER_CLOSE_TO_OPEN_ANIM

```
const string EVO_HARVESTER_CLOSE_TO_OPEN_ANIM = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="EVO_HARVESTER_EMPTY_IDLE_ANIM"></a>
### EVO_HARVESTER_EMPTY_IDLE_ANIM

```
const string EVO_HARVESTER_EMPTY_IDLE_ANIM = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="EVO_HARVESTER_FULL_IDLE_ANIM"></a>
### EVO_HARVESTER_FULL_IDLE_ANIM

```
const string EVO_HARVESTER_FULL_IDLE_ANIM = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="EVO_HARVESTER_FULL_TO_EMPTY_ANIM"></a>
### EVO_HARVESTER_FULL_TO_EMPTY_ANIM

```
const string EVO_HARVESTER_FULL_TO_EMPTY_ANIM = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="EVO_HARVESTER_ICON_UP_OFFSET"></a>
### EVO_HARVESTER_ICON_UP_OFFSET

```
const float EVO_HARVESTER_ICON_UP_OFFSET = 50
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="EVO_HARVESTER_OPEN_TO_CLOSE_IDLE_ANIM"></a>
### EVO_HARVESTER_OPEN_TO_CLOSE_IDLE_ANIM

```
const string EVO_HARVESTER_OPEN_TO_CLOSE_IDLE_ANIM = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="eVoidVisionHighlightMode"></a>
### eVoidVisionHighlightMode

```
enum eVoidVisionHighlightMode
```
- kind script; VM SERVER, CLIENT; family pilot; enum; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

```
none
self
structure
```

<a id="eWhiteRavenTargetType"></a>
### eWhiteRavenTargetType

```
enum eWhiteRavenTargetType
```
- kind script; VM SERVER, CLIENT; family pilot; enum; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

```
POI
ENEMY
DEATHBOX
```

<a id="EXTRA_MELEE_KNOCKBACK_MOD"></a>
### EXTRA_MELEE_KNOCKBACK_MOD

```
const string EXTRA_MELEE_KNOCKBACK_MOD = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_extra_melee_knockback.nut`

<a id="FindLeechAction"></a>
### FindLeechAction

```
LeechActionInfo FindLeechAction( entity player, entity target )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="FUNCNAME_ServerToClient_AcknowledgeUpgradeSelection"></a>
### FUNCNAME_ServerToClient_AcknowledgeUpgradeSelection

```
const string FUNCNAME_ServerToClient_AcknowledgeUpgradeSelection = " "
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="FUNCNAME_ServerToClient_UpgradeCore_RefreshArmorHud"></a>
### FUNCNAME_ServerToClient_UpgradeCore_RefreshArmorHud

```
const string FUNCNAME_ServerToClient_UpgradeCore_RefreshArmorHud = " "
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="GetAbsMaxRemoteDeathboxInteractRange"></a>
### GetAbsMaxRemoteDeathboxInteractRange

```
float GetAbsMaxRemoteDeathboxInteractRange(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="GetAllTrackingPlayers"></a>
### GetAllTrackingPlayers

```
array<entity> GetAllTrackingPlayers(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_tracking_vision.gnut`

<a id="GetAlwaysOnHighlightRadius"></a>
### GetAlwaysOnHighlightRadius

```
float GetAlwaysOnHighlightRadius(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_enemy_assist_highlight.gnut`

<a id="GetBestShieldDeployAngles"></a>
### GetBestShieldDeployAngles

```
vector ornull GetBestShieldDeployAngles( vector origin, vector angles, bool debug = false )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="GetBloodhoundPingCommsAction"></a>
### GetBloodhoundPingCommsAction

```
int GetBloodhoundPingCommsAction( entity pingingPlayer, int pingType, entity pingedEnt )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="GetEnemyAssistHighlightFarFadeDistance"></a>
### GetEnemyAssistHighlightFarFadeDistance

```
float GetEnemyAssistHighlightFarFadeDistance(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_enemy_assist_highlight.gnut`

<a id="GetLeechedEnts"></a>
### GetLeechedEnts

```
array<entity> GetLeechedEnts( entity leecher = null )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="GetLootHighlightStringForItem"></a>
### GetLootHighlightStringForItem

```
string GetLootHighlightStringForItem( LootData lootData, entity highlightedEntity )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_loot_highlight.gnut`

<a id="GetPingTypeFromPOIType"></a>
### GetPingTypeFromPOIType

```
int GetPingTypeFromPOIType( entity waypoint )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="GetPlayerSlingWeapon"></a>
### GetPlayerSlingWeapon

```
entity GetPlayerSlingWeapon( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="GetRavenCloseEnemyDistance"></a>
### GetRavenCloseEnemyDistance

```
float GetRavenCloseEnemyDistance( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="GetRebuiltDoorArray"></a>
### GetRebuiltDoorArray

```
array< entity > GetRebuiltDoorArray(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="GetRemoteDeathboxHighlight"></a>
### GetRemoteDeathboxHighlight

```
string GetRemoteDeathboxHighlight( entity deathbox, int lootTier )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="GetRemoteDeathboxInteractRangeForAlter"></a>
### GetRemoteDeathboxInteractRangeForAlter

```
float GetRemoteDeathboxInteractRangeForAlter( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="GetRemoteDeathboxInteractSqrRangeForAlter"></a>
### GetRemoteDeathboxInteractSqrRangeForAlter

```
float GetRemoteDeathboxInteractSqrRangeForAlter( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="GetShieldCoreIconFromShieldAmount"></a>
### GetShieldCoreIconFromShieldAmount

```
asset GetShieldCoreIconFromShieldAmount( int amount )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="GetShieldTierFromShieldAmount"></a>
### GetShieldTierFromShieldAmount

```
int GetShieldTierFromShieldAmount( int amount )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="GetSlingPassiveRui"></a>
### GetSlingPassiveRui

```
var GetSlingPassiveRui(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="GetSlingWeaponRefForPlayerUpgradeLevel"></a>
### GetSlingWeaponRefForPlayerUpgradeLevel

```
string GetSlingWeaponRefForPlayerUpgradeLevel( entity player, string baseWeaponRef )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`; differs between VMs

<a id="GetSlingWeaponRefForPlayerUpgradeLevel"></a>
### GetSlingWeaponRefForPlayerUpgradeLevel

```
string GetSlingWeaponRefForPlayerUpgradeLevel( entity player, string baseWeaponRef, bool isAkimbo = false, bool isCrate = false )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`; differs between VMs

<a id="GetStoredPreSlingWeaponRefForPlayer"></a>
### GetStoredPreSlingWeaponRefForPlayer

```
string GetStoredPreSlingWeaponRefForPlayer( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="GetTagForDataknife"></a>
### GetTagForDataknife

```
string GetTagForDataknife( entity target )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="GetTeamLeechedEnts"></a>
### GetTeamLeechedEnts

```
array<entity> GetTeamLeechedEnts( int team )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="GetWattsonUltAccelDurationMod"></a>
### GetWattsonUltAccelDurationMod

```
float GetWattsonUltAccelDurationMod(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battery_powered.gnut`

<a id="GetWhiteRavenPingTarget"></a>
### GetWhiteRavenPingTarget

```
entity GetWhiteRavenPingTarget( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="GetZiplineLandingAnims"></a>
### GetZiplineLandingAnims

```
array<string> GetZiplineLandingAnims(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="GetZiplineSpawns"></a>
### GetZiplineSpawns

```
array<entity> GetZiplineSpawns(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="GivePlayerSlingWeaponByRef"></a>
### GivePlayerSlingWeaponByRef

```
void GivePlayerSlingWeaponByRef( entity player, string ref, bool shouldSwitchToSling = true, int ammoToGive = -1, bool hasAltAmmoMod = false, bool stopAmmoFill = false )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="GLIDE_ENGAGE_FAILED_OTHER"></a>
### GLIDE_ENGAGE_FAILED_OTHER

```
const int GLIDE_ENGAGE_FAILED_OTHER = 2
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="GLIDE_ENGAGE_OUT_OF_METER"></a>
### GLIDE_ENGAGE_OUT_OF_METER

```
const int GLIDE_ENGAGE_OUT_OF_METER = 1
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="GLIDE_ENGAGE_SUCCEED"></a>
### GLIDE_ENGAGE_SUCCEED

```
const int GLIDE_ENGAGE_SUCCEED = 0
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`
- The client VM gets these from code.

<a id="GRENADIER_PASSIVE_WEAPON_MOD"></a>
### GRENADIER_PASSIVE_WEAPON_MOD

```
const string GRENADIER_PASSIVE_WEAPON_MOD = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/_pilot_passive_grenadier.gnut`

<a id="GUARDIAN_ANGEL_SOUND"></a>
### GUARDIAN_ANGEL_SOUND

```
const string GUARDIAN_ANGEL_SOUND = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_guardian_angel.nut`

<a id="GUARDIAN_ANGEL_SUCCESS_SOUND"></a>
### GUARDIAN_ANGEL_SUCCESS_SOUND

```
const string GUARDIAN_ANGEL_SUCCESS_SOUND = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_guardian_angel.nut`

<a id="GUNNER_MOD_NAME"></a>
### GUNNER_MOD_NAME

```
const string GUNNER_MOD_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_gunner.gnut`

<a id="GunShieldSettings"></a>
### GunShieldSettings

```
struct GunShieldSettings
```
- kind script; VM SERVER; family pilot; struct; source `scripts/vscripts/pilot/sh_pilot_gun_shield.gnut`

```
bool invulnerable = false
bool useFriendlyEnemyFx = false
bool useFxColorOverride = false
vector fxColorOverride = <255,255,255>
float maxHealth = 100
int spawnflags = SF_ABSORB_BULLETS
float bulletFOV = 30
float sphereRadius = 20
float sphereHeight = 20
entity ownerWeapon
entity owner
asset shieldFX
entity parentEnt
string parentAttachment = ""
string gunVortexAttachment = ""
void functionref( entity, var ) bulletHitRules
bool functionref( entity, entity, bool ) projectileHitRules
vector localVortexAngles
vector fxOverrideAngles
int impacteffectcolorID = 0
asset model
float shieldModelScaleOverride = 1.0
vector modelOverrideAngles
vector modelOverrideOrigin
bool modelHide = false
bool modelBlockRadiusDamage = false
```

<a id="GuyZiplinesToGround"></a>
### GuyZiplinesToGround

```
void GuyZiplinesToGround( entity guy, table Table )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="HEAL_OVERFLOW_CELL_REF"></a>
### HEAL_OVERFLOW_CELL_REF

```
const string HEAL_OVERFLOW_CELL_REF = " "
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`

<a id="HEAL_OVERFLOW_SYRINGE_REF"></a>
### HEAL_OVERFLOW_SYRINGE_REF

```
const string HEAL_OVERFLOW_SYRINGE_REF = " "
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`

<a id="HealthHUD_ClearFX"></a>
### HealthHUD_ClearFX

```
void HealthHUD_ClearFX( entity player, bool destroyEffect = false )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="HealthHUD_StopUpdate"></a>
### HealthHUD_StopUpdate

```
void HealthHUD_StopUpdate( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="HealthHUD_Update"></a>
### HealthHUD_Update

```
void HealthHUD_Update( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="HealthHUD_ViewPlayerChanged"></a>
### HealthHUD_ViewPlayerChanged

```
void HealthHUD_ViewPlayerChanged( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="HORIZON_GLIDE_MOD"></a>
### HORIZON_GLIDE_MOD

```
const string HORIZON_GLIDE_MOD = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_soft_landings.nut`

<a id="HUNT_UPGRADE_BEST_TARGET_NETVAR"></a>
### HUNT_UPGRADE_BEST_TARGET_NETVAR

```
const string HUNT_UPGRADE_BEST_TARGET_NETVAR = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sparrow.gnut`

<a id="HUNT_UPGRADE_CHARGE_END_NETVAR"></a>
### HUNT_UPGRADE_CHARGE_END_NETVAR

```
const string HUNT_UPGRADE_CHARGE_END_NETVAR = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sparrow.gnut`

<a id="InfAmmoAug_ClampDropCount"></a>
### InfAmmoAug_ClampDropCount

```
int InfAmmoAug_ClampDropCount( entity player, LootData data, int requested )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_inf_ammo_aug_rework.nut`
- Locked stacks stay with the player while the amp is equipped.

<a id="InfAmmoAug_ClearAltAmmoMagOnDrop"></a>
### InfAmmoAug_ClearAltAmmoMagOnDrop

```
bool InfAmmoAug_ClearAltAmmoMagOnDrop(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_inf_ammo_aug_rework.nut`

<a id="InfAmmoAug_RefreshLockedSlots"></a>
### InfAmmoAug_RefreshLockedSlots

```
void InfAmmoAug_RefreshLockedSlots( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_inf_ammo_aug_rework.nut`

<a id="InfAmmoAug_RemoveDummyItems"></a>
### InfAmmoAug_RemoveDummyItems

```
array<ConsumableInventoryItem> InfAmmoAug_RemoveDummyItems( array<ConsumableInventoryItem> inventory )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_inf_ammo_aug_rework.nut`
- Placeholder stacks are not real ammo: they never leave the player.

<a id="InfAmmoAug_ShouldConsolidateAmmoPickupWithLockedAmmo"></a>
### InfAmmoAug_ShouldConsolidateAmmoPickupWithLockedAmmo

```
bool InfAmmoAug_ShouldConsolidateAmmoPickupWithLockedAmmo( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_inf_ammo_aug_rework.nut`

<a id="InfAmmoAug_ShouldReplaceDummyAmmoWithPickup"></a>
### InfAmmoAug_ShouldReplaceDummyAmmoWithPickup

```
bool InfAmmoAug_ShouldReplaceDummyAmmoWithPickup( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_inf_ammo_aug_rework.nut`

<a id="InfAmmoAugRework_AllowCrateWeapons"></a>
### InfAmmoAugRework_AllowCrateWeapons

```
bool InfAmmoAugRework_AllowCrateWeapons(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_inf_ammo_aug_rework.nut`

<a id="InfAmmoAugRework_Init"></a>
### InfAmmoAugRework_Init

```
void InfAmmoAugRework_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_inf_ammo_aug_rework.nut`

<a id="IsBattleSenseEnabled"></a>
### IsBattleSenseEnabled

```
bool IsBattleSenseEnabled(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="IsBeingLeeched"></a>
### IsBeingLeeched

```
bool IsBeingLeeched( entity npc )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_leeching.gnut`

<a id="IsDeathboxAccessedByEnemyAlter"></a>
### IsDeathboxAccessedByEnemyAlter

```
bool IsDeathboxAccessedByEnemyAlter( entity deathbox )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="IsEnemyAssistHighlightEnabled"></a>
### IsEnemyAssistHighlightEnabled

```
bool IsEnemyAssistHighlightEnabled(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_enemy_assist_highlight.gnut`

<a id="IsLeechable"></a>
### IsLeechable

```
bool IsLeechable( entity ent )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="IsPlayerHoldingSlingWeapon"></a>
### IsPlayerHoldingSlingWeapon

```
bool IsPlayerHoldingSlingWeapon( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="IsPlayerLifelineRevived"></a>
### IsPlayerLifelineRevived

```
bool IsPlayerLifelineRevived( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="IsPlayerSwitchingToSlingWeapon"></a>
### IsPlayerSwitchingToSlingWeapon

```
bool IsPlayerSwitchingToSlingWeapon( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="IsPlayerWeaponSlingEmpty"></a>
### IsPlayerWeaponSlingEmpty

```
bool IsPlayerWeaponSlingEmpty( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="IsRebuildableDoor"></a>
### IsRebuildableDoor

```
bool IsRebuildableDoor( entity door )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="IsRebuiltDoor"></a>
### IsRebuiltDoor

```
bool IsRebuiltDoor( entity door )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="IsReinforceable"></a>
### IsReinforceable

```
bool IsReinforceable( entity ent )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`; differs between VMs

<a id="IsReinforceable"></a>
### IsReinforceable

```
bool IsReinforceable( entity ent, bool doTimeRemainingCheck = true )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`; differs between VMs

<a id="IsReinforced"></a>
### IsReinforced

```
bool IsReinforced( entity ent )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="IsRemoteDeathboxInteractEnabled"></a>
### IsRemoteDeathboxInteractEnabled

```
bool IsRemoteDeathboxInteractEnabled(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="IsVantageBuffsEnabled"></a>
### IsVantageBuffsEnabled

```
bool IsVantageBuffsEnabled(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sniper.gnut`

<a id="IsVoidVisionEnabled"></a>
### IsVoidVisionEnabled

```
bool IsVoidVisionEnabled(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="IsVoidVisionEnabled_PhaseBreach"></a>
### IsVoidVisionEnabled_PhaseBreach

```
bool IsVoidVisionEnabled_PhaseBreach(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="IsVoidVisionEnabled_PhaseTunnel"></a>
### IsVoidVisionEnabled_PhaseTunnel

```
bool IsVoidVisionEnabled_PhaseTunnel(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="IsWattsonBuffsEnabled"></a>
### IsWattsonBuffsEnabled

```
bool IsWattsonBuffsEnabled(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battery_powered.gnut`

<a id="Leech_Allow"></a>
### Leech_Allow

```
void Leech_Allow( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="Leech_CanLeech"></a>
### Leech_CanLeech

```
bool Leech_CanLeech( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="Leech_Disallow"></a>
### Leech_Disallow

```
void Leech_Disallow( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="LeechActionInfo"></a>
### LeechActionInfo

```
struct LeechActionInfo
```
- kind script; VM SERVER, CLIENT; family pilot; struct; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

```
string playerAnimation1pStart
string playerAnimation1pIdle
string playerAnimation1pEnd
string playerAnimation3pStart
string playerAnimation3pIdle
string playerAnimation3pEnd
string targetAnimation3pStart
string targetAnimation3pIdle
string targetAnimation3pEnd
vector direction
string leechAnimSet
bool isValid = false
```

<a id="LeechData"></a>
### LeechData

```
struct LeechData
```
- kind script; VM SERVER, CLIENT; family pilot; struct; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

```
entity ref
vector playerStartOrg
bool success = false
array<entity> knives = []
vector targetStartPos
float leechTime
float leechStartTime
```

<a id="Leeching_Init"></a>
### Leeching_Init

```
void Leeching_Init(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="LeechPropagate"></a>
### LeechPropagate

```
void LeechPropagate( entity spectre, entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_leeching.gnut`

<a id="LeechSurroundingSpectres"></a>
### LeechSurroundingSpectres

```
void LeechSurroundingSpectres( vector origin, entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_leeching.gnut`

<a id="LINEAR_UPGRADE_CORE_MAX_EXPECTED_LEVEL"></a>
### LINEAR_UPGRADE_CORE_MAX_EXPECTED_LEVEL

```
const int LINEAR_UPGRADE_CORE_MAX_EXPECTED_LEVEL = 4
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LINEAR_UPGRADE_CORE_NUM_EXPECTED_UPGRADES"></a>
### LINEAR_UPGRADE_CORE_NUM_EXPECTED_UPGRADES

```
const int LINEAR_UPGRADE_CORE_NUM_EXPECTED_UPGRADES = 4
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LINEAR_UPGRADE_CORE_NUM_EXPECTED_UPGRADES_PER_LEVEL"></a>
### LINEAR_UPGRADE_CORE_NUM_EXPECTED_UPGRADES_PER_LEVEL

```
const int LINEAR_UPGRADE_CORE_NUM_EXPECTED_UPGRADES_PER_LEVEL = 2
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LINEAR_UPGRADE_CORE_SELECTED_UPGRADES"></a>
### LINEAR_UPGRADE_CORE_SELECTED_UPGRADES

```
const string LINEAR_UPGRADE_CORE_SELECTED_UPGRADES = SELECTED_UPGRADE_SHARED_NETVAR
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgardeCore_Init_DelayedUIUpgradeParse"></a>
### LinearUpgardeCore_Init_DelayedUIUpgradeParse

```
void LinearUpgardeCore_Init_DelayedUIUpgradeParse(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_ArmorTiedToUpgrades"></a>
### LinearUpgradeCore_ArmorTiedToUpgrades

```
bool LinearUpgradeCore_ArmorTiedToUpgrades(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_DelayedParseUpgradeOverrides"></a>
### LinearUpgradeCore_DelayedParseUpgradeOverrides

```
void LinearUpgradeCore_DelayedParseUpgradeOverrides(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetPassiveIndexChoicesForLevel"></a>
### LinearUpgradeCore_GetPassiveIndexChoicesForLevel

```
array<int> LinearUpgradeCore_GetPassiveIndexChoicesForLevel( entity player, int level )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetPotentialClassPerkUpgradesForPlayer"></a>
### LinearUpgradeCore_GetPotentialClassPerkUpgradesForPlayer

```
array< int > LinearUpgradeCore_GetPotentialClassPerkUpgradesForPlayer( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetSelectedUpgrades"></a>
### LinearUpgradeCore_GetSelectedUpgrades

```
array<UpgradeChoice> LinearUpgradeCore_GetSelectedUpgrades( entity player )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetUpgradeChoiceStructByIndex"></a>
### LinearUpgradeCore_GetUpgradeChoiceStructByIndex

```
UpgradeChoice LinearUpgradeCore_GetUpgradeChoiceStructByIndex( entity player, int upgradeIndex )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetUpgradeDescString"></a>
### LinearUpgradeCore_GetUpgradeDescString

```
string LinearUpgradeCore_GetUpgradeDescString( entity player, int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetUpgradeIcon"></a>
### LinearUpgradeCore_GetUpgradeIcon

```
asset LinearUpgradeCore_GetUpgradeIcon( entity player, int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetUpgradeNamesForPlayer"></a>
### LinearUpgradeCore_GetUpgradeNamesForPlayer

```
array< string > LinearUpgradeCore_GetUpgradeNamesForPlayer( entity player )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetUpgradesForCharacter"></a>
### LinearUpgradeCore_GetUpgradesForCharacter

```
array< UpgradeChoice > LinearUpgradeCore_GetUpgradesForCharacter( ItemFlavor characterItemFlavor )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetUpgradesForPlayer"></a>
### LinearUpgradeCore_GetUpgradesForPlayer

```
array< UpgradeChoice > LinearUpgradeCore_GetUpgradesForPlayer( entity player )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetUpgradeTitleString"></a>
### LinearUpgradeCore_GetUpgradeTitleString

```
string LinearUpgradeCore_GetUpgradeTitleString( entity player, int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_GetUpgradeTypeString"></a>
### LinearUpgradeCore_GetUpgradeTypeString

```
string LinearUpgradeCore_GetUpgradeTypeString( entity player, int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_Init"></a>
### LinearUpgradeCore_Init

```
void LinearUpgradeCore_Init(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_InitTuningValues"></a>
### LinearUpgradeCore_InitTuningValues

```
void LinearUpgradeCore_InitTuningValues(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_IsEnabled"></a>
### LinearUpgradeCore_IsEnabled

```
bool LinearUpgradeCore_IsEnabled(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_IsUpgradeSelectable"></a>
### LinearUpgradeCore_IsUpgradeSelectable

```
bool LinearUpgradeCore_IsUpgradeSelectable( entity player, int index, bool checkLevel = true )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_IsUpgradeSelected"></a>
### LinearUpgradeCore_IsUpgradeSelected

```
bool LinearUpgradeCore_IsUpgradeSelected( entity player, int index )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_ParseUpgradeOverrides"></a>
### LinearUpgradeCore_ParseUpgradeOverrides

```
void LinearUpgradeCore_ParseUpgradeOverrides(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_RegisterUpgradesForCharacter"></a>
### LinearUpgradeCore_RegisterUpgradesForCharacter

```
void LinearUpgradeCore_RegisterUpgradesForCharacter( ItemFlavor character, array<ItemFlavor> upgrades )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_RuiThread"></a>
### LinearUpgradeCore_RuiThread

```
void LinearUpgradeCore_RuiThread( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_SelectOption"></a>
### LinearUpgradeCore_SelectOption

```
void LinearUpgradeCore_SelectOption( int selection, bool fromQuickSelect = false )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_SetupEvoLevelSystem"></a>
### LinearUpgradeCore_SetupEvoLevelSystem

```
void LinearUpgradeCore_SetupEvoLevelSystem(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_ShowHudUpgradeSelection"></a>
### LinearUpgradeCore_ShowHudUpgradeSelection

```
bool LinearUpgradeCore_ShowHudUpgradeSelection(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_ShowUpgradesUnitframe"></a>
### LinearUpgradeCore_ShowUpgradesUnitframe

```
bool LinearUpgradeCore_ShowUpgradesUnitframe(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_ShowUpgradeTree_CharacterSelect"></a>
### LinearUpgradeCore_ShowUpgradeTree_CharacterSelect

```
bool LinearUpgradeCore_ShowUpgradeTree_CharacterSelect(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_ShowUpgradeTree_LobbyMenu"></a>
### LinearUpgradeCore_ShowUpgradeTree_LobbyMenu

```
bool LinearUpgradeCore_ShowUpgradeTree_LobbyMenu(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_ShowUpgradeTree_SkillsMenu"></a>
### LinearUpgradeCore_ShowUpgradeTree_SkillsMenu

```
bool LinearUpgradeCore_ShowUpgradeTree_SkillsMenu(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_ShowUpgradeTreeInventory"></a>
### LinearUpgradeCore_ShowUpgradeTreeInventory

```
bool LinearUpgradeCore_ShowUpgradeTreeInventory(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_UpdateMeterRuiVisibility"></a>
### LinearUpgradeCore_UpdateMeterRuiVisibility

```
void LinearUpgradeCore_UpdateMeterRuiVisibility( entity player, bool override = true )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_UpdateSelectedUpgradeRui"></a>
### LinearUpgradeCore_UpdateSelectedUpgradeRui

```
void LinearUpgradeCore_UpdateSelectedUpgradeRui( var rui, entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="LinearUpgradeCore_UseLegendUpgrades"></a>
### LinearUpgradeCore_UseLegendUpgrades

```
bool LinearUpgradeCore_UseLegendUpgrades(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="ManageHighlightOtherPlayers"></a>
### ManageHighlightOtherPlayers

```
void ManageHighlightOtherPlayers( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_enemy_assist_highlight.gnut`

<a id="MarvinWeaponsFree"></a>
### MarvinWeaponsFree

```
void MarvinWeaponsFree( entity self )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="MIRAGE_DECOY_DROP_SCRIPTNAME"></a>
### MIRAGE_DECOY_DROP_SCRIPTNAME

```
const string MIRAGE_DECOY_DROP_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_mirage.gnut`

<a id="MoveToTargetParams"></a>
### MoveToTargetParams

```
struct MoveToTargetParams
```
- kind script; VM CLIENT; family pilot; struct; source `scripts/vscripts/pilot/sh_pilot_passive_move_to_target.gnut`

```
string netVarTarget
string netVerTime
float minRange
float minDot
int sourceType
array< entity > targetArray
void functionref( entity ) beginMoveToTargetEffects
```

<a id="Octane_GetPassiveRegenDelay"></a>
### Octane_GetPassiveRegenDelay

```
float Octane_GetPassiveRegenDelay(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_octane.gnut`

<a id="Octane_GetPassiveRegenRate"></a>
### Octane_GetPassiveRegenRate

```
float Octane_GetPassiveRegenRate( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_octane.gnut`
- Swift Mend heals faster the lower Octane's health is.

<a id="OnActivateGlideAnimEvent_drone_rider"></a>
### OnActivateGlideAnimEvent_drone_rider

```
void OnActivateGlideAnimEvent_drone_rider( entity weapon, entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="OnNPCLeeched"></a>
### OnNPCLeeched

```
void OnNPCLeeched( entity npc, entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="OnWeaponActivate_ability_drone_rider"></a>
### OnWeaponActivate_ability_drone_rider

```
void OnWeaponActivate_ability_drone_rider( entity weapon )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="OnWeaponAttemptOffhandSwitch_ability_drone_rider"></a>
### OnWeaponAttemptOffhandSwitch_ability_drone_rider

```
bool OnWeaponAttemptOffhandSwitch_ability_drone_rider( entity weapon )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="OnWeaponDeactivate_ability_drone_rider"></a>
### OnWeaponDeactivate_ability_drone_rider

```
void OnWeaponDeactivate_ability_drone_rider( entity weapon )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="OnWeaponPrimaryAttack_ability_drone_rider"></a>
### OnWeaponPrimaryAttack_ability_drone_rider

```
var OnWeaponPrimaryAttack_ability_drone_rider( entity weapon, WeaponPrimaryAttackParams attackParams )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="OVERDRIVE_SLIDE_CONTROL_PASSIVE"></a>
### OVERDRIVE_SLIDE_CONTROL_PASSIVE

```
const string OVERDRIVE_SLIDE_CONTROL_PASSIVE = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_ability_overdrive_passive.gnut`

<a id="PasReinforce_OnDoorDestroyed"></a>
### PasReinforce_OnDoorDestroyed

```
entity PasReinforce_OnDoorDestroyed( entity ent )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="Passive_ExplosiveDamage_GetValidDamageSources"></a>
### Passive_ExplosiveDamage_GetValidDamageSources

```
array< int > Passive_ExplosiveDamage_GetValidDamageSources(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_damage.nut`

<a id="Passive_ExplosiveDamage_Init"></a>
### Passive_ExplosiveDamage_Init

```
void Passive_ExplosiveDamage_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_damage.nut`

<a id="Passive_ExplosiveKnockback_GetEPGForceOthers"></a>
### Passive_ExplosiveKnockback_GetEPGForceOthers

```
float Passive_ExplosiveKnockback_GetEPGForceOthers(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_knockback.nut`

<a id="Passive_ExplosiveKnockback_GetEPGForceSelf"></a>
### Passive_ExplosiveKnockback_GetEPGForceSelf

```
float Passive_ExplosiveKnockback_GetEPGForceSelf(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_knockback.nut`

<a id="Passive_ExplosiveKnockback_Init"></a>
### Passive_ExplosiveKnockback_Init

```
void Passive_ExplosiveKnockback_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_knockback.nut`

<a id="Passive_ExplosiveKnockback_IsUsingWeapons"></a>
### Passive_ExplosiveKnockback_IsUsingWeapons

```
bool Passive_ExplosiveKnockback_IsUsingWeapons(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_knockback.nut`

<a id="Passive_ExplosiveScan_Init"></a>
### Passive_ExplosiveScan_Init

```
void Passive_ExplosiveScan_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_scan.nut`

<a id="Passive_ExtraGrenades_Count"></a>
### Passive_ExtraGrenades_Count

```
int Passive_ExtraGrenades_Count(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_extra_grenades.nut`

<a id="Passive_ExtraGrenades_Init"></a>
### Passive_ExtraGrenades_Init

```
void Passive_ExtraGrenades_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_extra_grenades.nut`

<a id="Passive_ExtraMeleeDamage_Init"></a>
### Passive_ExtraMeleeDamage_Init

```
void Passive_ExtraMeleeDamage_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_extra_melee_damage.nut`

<a id="Passive_ExtraMeleeDamage_PlayDamageSounds"></a>
### Passive_ExtraMeleeDamage_PlayDamageSounds

```
void Passive_ExtraMeleeDamage_PlayDamageSounds( entity target, vector startPosition, vector endPosition, vector hitNormal, int surfaceProp, int staticPropID, int codeDamageType, int meleeAttackWeaponImpactTableIndex, entity attacker, int impactEffectFlags )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_extra_melee_damage.nut`

<a id="Passive_ExtraMeleeKnockback_Init"></a>
### Passive_ExtraMeleeKnockback_Init

```
void Passive_ExtraMeleeKnockback_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_extra_melee_knockback.nut`

<a id="Passive_GasCover_Init"></a>
### Passive_GasCover_Init

```
void Passive_GasCover_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_gas_cover.nut`

<a id="Passive_MeleeRunspeed_Init"></a>
### Passive_MeleeRunspeed_Init

```
void Passive_MeleeRunspeed_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_melee_runspeed.nut`

<a id="Passive_MoveShieldRegen_Init"></a>
### Passive_MoveShieldRegen_Init

```
void Passive_MoveShieldRegen_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_move_shield_regen.nut`

<a id="PASSIVE_MOVETOTARGET_SIGNAL_STOP"></a>
### PASSIVE_MOVETOTARGET_SIGNAL_STOP

```
const string PASSIVE_MOVETOTARGET_SIGNAL_STOP = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_move_to_target.gnut`

<a id="PASSIVE_RANGED_TRACKING_MELEE_MOD_NAME"></a>
### PASSIVE_RANGED_TRACKING_MELEE_MOD_NAME

```
const string PASSIVE_RANGED_TRACKING_MELEE_MOD_NAME = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sniper.gnut`

<a id="PASSIVE_REINFORCE_DESTROY_REINFORCEMENT_SFX"></a>
### PASSIVE_REINFORCE_DESTROY_REINFORCEMENT_SFX

```
const string PASSIVE_REINFORCE_DESTROY_REINFORCEMENT_SFX = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="PASSIVE_REINFORCE_DOOR_KICK_MULTIPLIER"></a>
### PASSIVE_REINFORCE_DOOR_KICK_MULTIPLIER

```
const int PASSIVE_REINFORCE_DOOR_KICK_MULTIPLIER = 2
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="PASSIVE_REINFORCE_KILL_CLIENT_THREAD"></a>
### PASSIVE_REINFORCE_KILL_CLIENT_THREAD

```
const string PASSIVE_REINFORCE_KILL_CLIENT_THREAD = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="PASSIVE_REINFORCE_REBUILT_DOOR_SCRIPT_NAME"></a>
### PASSIVE_REINFORCE_REBUILT_DOOR_SCRIPT_NAME

```
const string PASSIVE_REINFORCE_REBUILT_DOOR_SCRIPT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="PASSIVE_REINFORCE_REINFORCED_IMPACT_SFX"></a>
### PASSIVE_REINFORCE_REINFORCED_IMPACT_SFX

```
const string PASSIVE_REINFORCE_REINFORCED_IMPACT_SFX = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="PASSIVE_REINFORCE_WEAPON_NAME"></a>
### PASSIVE_REINFORCE_WEAPON_NAME

```
const string PASSIVE_REINFORCE_WEAPON_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="Passive_SmokeCover_Init"></a>
### Passive_SmokeCover_Init

```
void Passive_SmokeCover_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_smoke_cover.nut`

<a id="Passive_UpgradeArmor_Init"></a>
### Passive_UpgradeArmor_Init

```
void Passive_UpgradeArmor_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_armor.nut`

<a id="PassiveAdrenaline_HasFastRevive"></a>
### PassiveAdrenaline_HasFastRevive

```
bool PassiveAdrenaline_HasFastRevive( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_passive_adrenaline.gnut`

<a id="PassiveAdrenaline_Init"></a>
### PassiveAdrenaline_Init

```
void PassiveAdrenaline_Init(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_adrenaline.gnut`
- Passive detects when player is getting shot at and gives player a slight speed boost, passive healing, and reload speed boost.

<a id="PassiveAdrenaline_InstanceWP"></a>
### PassiveAdrenaline_InstanceWP

```
void PassiveAdrenaline_InstanceWP( entity wp )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_passive_adrenaline.gnut`

<a id="PassiveAdrenaline_Start"></a>
### PassiveAdrenaline_Start

```
void PassiveAdrenaline_Start( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_adrenaline.gnut`

<a id="PassiveBatteryPowered_Init"></a>
### PassiveBatteryPowered_Init

```
void PassiveBatteryPowered_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_battery_powered.gnut`

<a id="PassiveConduit_ExtendPassiveObjectArray"></a>
### PassiveConduit_ExtendPassiveObjectArray

```
void PassiveConduit_ExtendPassiveObjectArray( entity player, array<entity> arrayToExtend )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_conduit.gnut`

<a id="PassiveConduit_GetAttachmentIDForObject"></a>
### PassiveConduit_GetAttachmentIDForObject

```
int PassiveConduit_GetAttachmentIDForObject( entity targetObject )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_conduit.gnut`

<a id="PassiveCrypto_Init"></a>
### PassiveCrypto_Init

```
void PassiveCrypto_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_crypto.gnut`

<a id="PassiveExtraMedInv_Init"></a>
### PassiveExtraMedInv_Init

```
void PassiveExtraMedInv_Init(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_extra_med_inv.gnut`

<a id="PassiveGasGear_Init"></a>
### PassiveGasGear_Init

```
void PassiveGasGear_Init(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_gas_gear.gnut`

<a id="PassiveGrenadier_Init"></a>
### PassiveGrenadier_Init

```
void PassiveGrenadier_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_grenadier.gnut`

<a id="PassiveGuardianAngel_GetHealthBonus"></a>
### PassiveGuardianAngel_GetHealthBonus

```
int PassiveGuardianAngel_GetHealthBonus(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_guardian_angel.nut`

<a id="PassiveGuardianAngel_GetShieldBonus"></a>
### PassiveGuardianAngel_GetShieldBonus

```
int PassiveGuardianAngel_GetShieldBonus(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_guardian_angel.nut`

<a id="PassiveGunner_Init"></a>
### PassiveGunner_Init

```
void PassiveGunner_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_gunner.gnut`

<a id="PassiveMedic_Init"></a>
### PassiveMedic_Init

```
void PassiveMedic_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="PassiveMedic_ShouldDoCombatRevive"></a>
### PassiveMedic_ShouldDoCombatRevive

```
bool PassiveMedic_ShouldDoCombatRevive( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="PassiveMedic_ShouldDoHandsFreeCombatRevive"></a>
### PassiveMedic_ShouldDoHandsFreeCombatRevive

```
bool PassiveMedic_ShouldDoHandsFreeCombatRevive(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="PassiveMirage_Init"></a>
### PassiveMirage_Init

```
void PassiveMirage_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_mirage.gnut`

<a id="PassiveNewcastle_Init"></a>
### PassiveNewcastle_Init

```
void PassiveNewcastle_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_newcastle.gnut`

<a id="PassiveNewcastle_StartShieldRepel"></a>
### PassiveNewcastle_StartShieldRepel

```
void PassiveNewcastle_StartShieldRepel( entity anchor, entity owner, bool isReviveShield )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_newcastle.gnut`
- anchor: the entity the shield hangs from (the tactical drone, or the revive shield prop). Its origin and angles place the effects and its center is the range origin.

<a id="PassiveOctane_Init"></a>
### PassiveOctane_Init

```
void PassiveOctane_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_octane.gnut`

<a id="PassiveReinforce_BlockControllerHolster"></a>
### PassiveReinforce_BlockControllerHolster

```
bool PassiveReinforce_BlockControllerHolster( entity player, entity usePromptEnt )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="PassiveReinforce_Init"></a>
### PassiveReinforce_Init

```
void PassiveReinforce_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="PassiveRemoteDeathboxInteract_Init"></a>
### PassiveRemoteDeathboxInteract_Init

```
void PassiveRemoteDeathboxInteract_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="PassiveSoftLandings_Init"></a>
### PassiveSoftLandings_Init

```
void PassiveSoftLandings_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_soft_landings.gnut`

<a id="PassiveSoftLandingsPathfinder_Init"></a>
### PassiveSoftLandingsPathfinder_Init

```
void PassiveSoftLandingsPathfinder_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_soft_landings_pathfinder.nut`

<a id="PassiveVantage_Init"></a>
### PassiveVantage_Init

```
void PassiveVantage_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_sniper.gnut`

<a id="PassiveVantage_IsInCompatibleWeaponConfig"></a>
### PassiveVantage_IsInCompatibleWeaponConfig

```
bool PassiveVantage_IsInCompatibleWeaponConfig( entity weapon )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_sniper.gnut`

<a id="PassiveVoidVision_Init"></a>
### PassiveVoidVision_Init

```
void PassiveVoidVision_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="PassiveWarlordsIre_EntityShouldBeHighlighted"></a>
### PassiveWarlordsIre_EntityShouldBeHighlighted

```
bool PassiveWarlordsIre_EntityShouldBeHighlighted( entity target )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_warlords_ire.gnut`

<a id="PathfinderBeaconSuccessSounds"></a>
### PathfinderBeaconSuccessSounds

```
void PathfinderBeaconSuccessSounds( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="PhysicalOvershield_Init"></a>
### PhysicalOvershield_Init

```
void PhysicalOvershield_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_physical_overshield.gnut`

<a id="PhysicalOvershield_PopulateRui"></a>
### PhysicalOvershield_PopulateRui

```
void PhysicalOvershield_PopulateRui( entity player, var bottomRui, var mainRui )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_physical_overshield.gnut`

<a id="PhysicalOvershield_Start"></a>
### PhysicalOvershield_Start

```
void PhysicalOvershield_Start( entity player, int shieldHealth, int shieldSource )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_physical_overshield.gnut`

<a id="PhysicalOvershield_Stop"></a>
### PhysicalOvershield_Stop

```
bool PhysicalOvershield_Stop( entity player, int source )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_physical_overshield.gnut`

<a id="PilotEMP_Internal"></a>
### PilotEMP_Internal

```
void PilotEMP_Internal( maxValue, float duration, float fadeTime, bool doSound = true )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="PlayerLeeching_Init"></a>
### PlayerLeeching_Init

```
void PlayerLeeching_Init(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_leeching.gnut`

<a id="PlayerLeechingShared_Init"></a>
### PlayerLeechingShared_Init

```
void PlayerLeechingShared_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_leeching.gnut`

<a id="PlayerXpChanged_NetvarCallback"></a>
### PlayerXpChanged_NetvarCallback

```
void PlayerXpChanged_NetvarCallback( entity player, int newXp )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="PlayShieldOverlayFX"></a>
### PlayShieldOverlayFX

```
void PlayShieldOverlayFX( entity player, int particleSystemIdx )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="POSITIONAL_GROUPING_THRESHOLD_SQR"></a>
### POSITIONAL_GROUPING_THRESHOLD_SQR

```
const float POSITIONAL_GROUPING_THRESHOLD_SQR = 500 * 500
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="PreSlingWeaponData"></a>
### PreSlingWeaponData

```
struct PreSlingWeaponData
```
- kind script; VM CLIENT; family pilot; struct; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

```
string ref = ""
bool wasAkimbo = false
int evoXp = -1
int hopupPoints = 0
bool hopupUnlocked = false
```

<a id="RAMPART_VOICE"></a>
### RAMPART_VOICE

```
const string RAMPART_VOICE = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_gunner.gnut`

<a id="ReleaseLeechOverflow"></a>
### ReleaseLeechOverflow

```
void ReleaseLeechOverflow( entity player, entity lastLeeched )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_leeching.gnut`

<a id="REMOTE_DEATHBOX_ALTER_ACCESS_NETVAR"></a>
### REMOTE_DEATHBOX_ALTER_ACCESS_NETVAR

```
const string REMOTE_DEATHBOX_ALTER_ACCESS_NETVAR = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="RemoteDeathboxInteractAllowGrabbingBanners"></a>
### RemoteDeathboxInteractAllowGrabbingBanners

```
bool RemoteDeathboxInteractAllowGrabbingBanners(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="RemoteDeathboxInteractAllowTakingArmor"></a>
### RemoteDeathboxInteractAllowTakingArmor

```
bool RemoteDeathboxInteractAllowTakingArmor(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="RemoteDeathboxInteractAllowTakingGuns"></a>
### RemoteDeathboxInteractAllowTakingGuns

```
bool RemoteDeathboxInteractAllowTakingGuns(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="RemoteDeathboxInteractOnOpenDeathbox"></a>
### RemoteDeathboxInteractOnOpenDeathbox

```
void RemoteDeathboxInteractOnOpenDeathbox( entity deathbox )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="RemoveCallback_ZiplineMount"></a>
### RemoveCallback_ZiplineMount

```
void RemoveCallback_ZiplineMount( void functionref(entity,entity) callback )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="RemoveCallback_ZiplineStart"></a>
### RemoveCallback_ZiplineStart

```
void RemoveCallback_ZiplineStart( void functionref(entity,entity) callback )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="RemoveCallback_ZiplineStop"></a>
### RemoveCallback_ZiplineStop

```
void RemoveCallback_ZiplineStop( void functionref(entity) callback )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="RestoreSlingOnRespawnEnabled"></a>
### RestoreSlingOnRespawnEnabled

```
bool RestoreSlingOnRespawnEnabled(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="SE_INVALID_HANDLE"></a>
### SE_INVALID_HANDLE

```
const int SE_INVALID_HANDLE = -1
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/_pilot_passive_adrenaline.gnut`

<a id="Server_UpgradeCore_HandleSelection"></a>
### Server_UpgradeCore_HandleSelection

```
void Server_UpgradeCore_HandleSelection( entity player, int upgradeIndex, bool fromQuickSelect )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="ServerCallback_PlayPassiveVoice"></a>
### ServerCallback_PlayPassiveVoice

```
void ServerCallback_PlayPassiveVoice( int catId )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_voices.gnut`

<a id="ServerCallback_UpdateSlingWeaponIcon"></a>
### ServerCallback_UpdateSlingWeaponIcon

```
void ServerCallback_UpdateSlingWeaponIcon(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="ServerCallback_WarlordsIre_HighlightTargetRemote"></a>
### ServerCallback_WarlordsIre_HighlightTargetRemote

```
void ServerCallback_WarlordsIre_HighlightTargetRemote( entity attacker, entity target, int damageType )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_warlords_ire.gnut`

<a id="ServerToClient_AcknowledgeUpgradeSelection"></a>
### ServerToClient_AcknowledgeUpgradeSelection

```
void ServerToClient_AcknowledgeUpgradeSelection( int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="ServerToClient_ActivateWhiteRavenIconRUI"></a>
### ServerToClient_ActivateWhiteRavenIconRUI

```
void ServerToClient_ActivateWhiteRavenIconRUI( entity player, entity bird )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="ServerToClient_ActivateWhiteRavenPerchedFX"></a>
### ServerToClient_ActivateWhiteRavenPerchedFX

```
void ServerToClient_ActivateWhiteRavenPerchedFX( entity player, entity bird )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="ServerToClient_BatteryPrinter_MessageGotBattery"></a>
### ServerToClient_BatteryPrinter_MessageGotBattery

```
void ServerToClient_BatteryPrinter_MessageGotBattery(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_battery_printer.nut`

<a id="ServerToClient_DeactivateWhiteRavenPerchedFX"></a>
### ServerToClient_DeactivateWhiteRavenPerchedFX

```
void ServerToClient_DeactivateWhiteRavenPerchedFX( entity player, entity bird )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="ServerToClient_DisplayCancelReviveHintForPlayer"></a>
### ServerToClient_DisplayCancelReviveHintForPlayer

```
void ServerToClient_DisplayCancelReviveHintForPlayer(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="ServerToClient_DisplayCloakFailureHintForClient"></a>
### ServerToClient_DisplayCloakFailureHintForClient

```
void ServerToClient_DisplayCloakFailureHintForClient( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_mirage.gnut`

<a id="ServerToClient_DisplaySelfResRuiForPlayer"></a>
### ServerToClient_DisplaySelfResRuiForPlayer

```
void ServerToClient_DisplaySelfResRuiForPlayer( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="ServerToClient_DisplaySlideReloadRui"></a>
### ServerToClient_DisplaySlideReloadRui

```
void ServerToClient_DisplaySlideReloadRui( entity weapon )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_ability_overdrive_passive.gnut`

<a id="ServerToClient_DisplayToggleThrowPowerHintForPlayer"></a>
### ServerToClient_DisplayToggleThrowPowerHintForPlayer

```
void ServerToClient_DisplayToggleThrowPowerHintForPlayer(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_grenadier.gnut`

<a id="ServerToClient_EndSchmovement"></a>
### ServerToClient_EndSchmovement

```
void ServerToClient_EndSchmovement(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_schmovement.nut`

<a id="ServerToClient_InfiniteFrag_MessageGotFrag"></a>
### ServerToClient_InfiniteFrag_MessageGotFrag

```
void ServerToClient_InfiniteFrag_MessageGotFrag( int ordnanceType )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_infinite_frags.nut`

<a id="ServerToClient_NearbySquads_Obit"></a>
### ServerToClient_NearbySquads_Obit

```
void ServerToClient_NearbySquads_Obit( entity player, int squadCount )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_squadwipe_squad_count.gnut`

<a id="ServerToClient_NumSelfRevivesUsed"></a>
### ServerToClient_NumSelfRevivesUsed

```
void ServerToClient_NumSelfRevivesUsed( entity medic, int numSelfRevives )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="ServertoClient_PassiveNewCastle_PlayBoop1pFx"></a>
### ServertoClient_PassiveNewCastle_PlayBoop1pFx

```
void ServertoClient_PassiveNewCastle_PlayBoop1pFx(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_newcastle.gnut`

<a id="ServerToClient_PhysicalOvershield_UpdateDamageRUI"></a>
### ServerToClient_PhysicalOvershield_UpdateDamageRUI

```
void ServerToClient_PhysicalOvershield_UpdateDamageRUI( float curHealth, float maxHealth, int shieldType )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_physical_overshield.gnut`

<a id="ServerToClient_RemoteDeathbox_ConsumeUse"></a>
### ServerToClient_RemoteDeathbox_ConsumeUse

```
void ServerToClient_RemoteDeathbox_ConsumeUse( entity deathbox )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_remote_deathbox_interact.gnut`

<a id="ServerToClient_RemoveCancelReviveHintForPlayer"></a>
### ServerToClient_RemoveCancelReviveHintForPlayer

```
void ServerToClient_RemoveCancelReviveHintForPlayer(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="ServerToClient_RemoveDisplaySelfResRuiForlayer"></a>
### ServerToClient_RemoveDisplaySelfResRuiForlayer

```
void ServerToClient_RemoveDisplaySelfResRuiForlayer( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/_pilot_passive_medic.gnut`

<a id="ServerToClient_ScanInfo_MessageRingScanned"></a>
### ServerToClient_ScanInfo_MessageRingScanned

```
void ServerToClient_ScanInfo_MessageRingScanned(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_omniscience.nut`

<a id="ServerToClient_SetCloakCooldownStateForClient"></a>
### ServerToClient_SetCloakCooldownStateForClient

```
void ServerToClient_SetCloakCooldownStateForClient( entity player, bool onCooldown )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_mirage.gnut`

<a id="ServerToClient_ShowCloakHintText"></a>
### ServerToClient_ShowCloakHintText

```
void ServerToClient_ShowCloakHintText(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_mirage.gnut`

<a id="ServerToClient_StartSchmovement"></a>
### ServerToClient_StartSchmovement

```
void ServerToClient_StartSchmovement(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_schmovement.nut`

<a id="ServerToClient_UpgradeCore_RefreshArmorHud"></a>
### ServerToClient_UpgradeCore_RefreshArmorHud

```
void ServerToClient_UpgradeCore_RefreshArmorHud( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="ServertoClient_UpgradeCore_XPAwarded"></a>
### ServertoClient_UpgradeCore_XPAwarded

```
void ServertoClient_UpgradeCore_XPAwarded( int actionID, int amount, entity player, bool teamAward )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="ServerToClient_VoidVisionChanged"></a>
### ServerToClient_VoidVisionChanged

```
void ServerToClient_VoidVisionChanged(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="SetEnemyAssistHighlightFarFadeDistance"></a>
### SetEnemyAssistHighlightFarFadeDistance

```
void SetEnemyAssistHighlightFarFadeDistance( float distance )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_enemy_assist_highlight.gnut`

<a id="SetEnemyHighLightOnOff"></a>
### SetEnemyHighLightOnOff

```
void SetEnemyHighLightOnOff( string OnOff )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_enemy_assist_highlight.gnut`

<a id="SetHealthDisplayRange"></a>
### SetHealthDisplayRange

```
void SetHealthDisplayRange( float minValue, float maxValue )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="SetReinforced"></a>
### SetReinforced

```
void SetReinforced( entity ent )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reinforce.gnut`

<a id="SetStoredPreSlingWeaponRefForPlayer"></a>
### SetStoredPreSlingWeaponRefForPlayer

```
void SetStoredPreSlingWeaponRefForPlayer( entity player, string ref )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="SetWeaponLockedSetForSlingWeapon"></a>
### SetWeaponLockedSetForSlingWeapon

```
void SetWeaponLockedSetForSlingWeapon( entity player, entity weapon )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="Sh_PassiveVoices_Init"></a>
### Sh_PassiveVoices_Init

```
void Sh_PassiveVoices_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_voices.gnut`

<a id="Sh_TrackingVision_Init"></a>
### Sh_TrackingVision_Init

```
void Sh_TrackingVision_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="SHIELD_CORE_PARTICLE_SYSTEM"></a>
### SHIELD_CORE_PARTICLE_SYSTEM

```
const asset SHIELD_CORE_PARTICLE_SYSTEM = $" "
```
- kind script; VM SERVER, CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="ShieldBatteryAugmentActive"></a>
### ShieldBatteryAugmentActive

```
bool ShieldBatteryAugmentActive( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_battery_printer.nut`

<a id="ShieldOverlayUpdate"></a>
### ShieldOverlayUpdate

```
void ShieldOverlayUpdate( entity player, float shieldFrac, float lastShieldFrac, int shieldDisplayMax )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_health_hud.gnut`

<a id="ShPassive_ExplosiveSpeedBoostStart"></a>
### ShPassive_ExplosiveSpeedBoostStart

```
void ShPassive_ExplosiveSpeedBoostStart( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_speed_boost.gnut`

<a id="ShPassiveAirborneHealthRegen_Init"></a>
### ShPassiveAirborneHealthRegen_Init

```
void ShPassiveAirborneHealthRegen_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_airborne_health_regen.gnut`

<a id="ShPassiveAugmentArmorOverflow_Init"></a>
### ShPassiveAugmentArmorOverflow_Init

```
void ShPassiveAugmentArmorOverflow_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_armor_overflow.nut`

<a id="ShPassiveAugmentBatteryPrinter_Init"></a>
### ShPassiveAugmentBatteryPrinter_Init

```
void ShPassiveAugmentBatteryPrinter_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_battery_printer.nut`

<a id="ShPassiveAugmentCombatAwareness_Init"></a>
### ShPassiveAugmentCombatAwareness_Init

```
void ShPassiveAugmentCombatAwareness_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_combat_awareness.nut`

<a id="ShPassiveAugmentHealOverflow_Init"></a>
### ShPassiveAugmentHealOverflow_Init

```
void ShPassiveAugmentHealOverflow_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_heal_overflow.nut`

<a id="ShPassiveAugmentInfiniteAmmo_Init"></a>
### ShPassiveAugmentInfiniteAmmo_Init

```
void ShPassiveAugmentInfiniteAmmo_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_infinite_ammo.nut`

<a id="ShPassiveAugmentInfiniteFrag_Init"></a>
### ShPassiveAugmentInfiniteFrag_Init

```
void ShPassiveAugmentInfiniteFrag_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_infinite_frags.nut`

<a id="ShPassiveAugmentLegendExpert_Init"></a>
### ShPassiveAugmentLegendExpert_Init

```
void ShPassiveAugmentLegendExpert_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_legend_expert.nut`

<a id="ShPassiveAugmentReloadExpert_Init"></a>
### ShPassiveAugmentReloadExpert_Init

```
void ShPassiveAugmentReloadExpert_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_reload_expert.nut`

<a id="ShPassiveAugmentScans_Init"></a>
### ShPassiveAugmentScans_Init

```
void ShPassiveAugmentScans_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_omniscience.nut`

<a id="ShPassiveAugmentSchmovement_Init"></a>
### ShPassiveAugmentSchmovement_Init

```
void ShPassiveAugmentSchmovement_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_augment_schmovement.nut`

<a id="ShPassiveBattleSense_Init"></a>
### ShPassiveBattleSense_Init

```
void ShPassiveBattleSense_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="ShPassiveBattleSense_RegisterNetworking"></a>
### ShPassiveBattleSense_RegisterNetworking

```
void ShPassiveBattleSense_RegisterNetworking(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="ShPassiveBattleSense_RemoveFromAll"></a>
### ShPassiveBattleSense_RemoveFromAll

```
void ShPassiveBattleSense_RemoveFromAll(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_battle_sense.gnut`

<a id="ShPassiveBoostedHealthRegen_Init"></a>
### ShPassiveBoostedHealthRegen_Init

```
void ShPassiveBoostedHealthRegen_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_boosted_health_regen.gnut`

<a id="ShPassiveConduit_Init"></a>
### ShPassiveConduit_Init

```
void ShPassiveConduit_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_conduit.gnut`
- Passive detects when player is getting shot at and gives player a slight speed boost, passive healing, and reload speed boost.

<a id="ShPassiveDroneRider_Init"></a>
### ShPassiveDroneRider_Init

```
void ShPassiveDroneRider_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_drone_rider.gnut`

<a id="ShPassiveExplosiveSpeedBoost_Init"></a>
### ShPassiveExplosiveSpeedBoost_Init

```
void ShPassiveExplosiveSpeedBoost_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_explosive_speed_boost.gnut`

<a id="ShPassiveFasterTacWindup_Init"></a>
### ShPassiveFasterTacWindup_Init

```
void ShPassiveFasterTacWindup_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_faster_tac_windup.gnut`

<a id="ShPassiveGuardianAngel_Init"></a>
### ShPassiveGuardianAngel_Init

```
void ShPassiveGuardianAngel_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_guardian_angel.nut`

<a id="ShPassiveJumpJetsRefueled_Init"></a>
### ShPassiveJumpJetsRefueled_Init

```
void ShPassiveJumpJetsRefueled_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_jump_jets_refueled.gnut`

<a id="ShPassiveKnockAdrenaline_Init"></a>
### ShPassiveKnockAdrenaline_Init

```
void ShPassiveKnockAdrenaline_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_knock_adrenaline.gnut`

<a id="ShPassiveKnockShotgunAutoReload_Init"></a>
### ShPassiveKnockShotgunAutoReload_Init

```
void ShPassiveKnockShotgunAutoReload_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_knock_shotgun_auto_reload.gnut`

<a id="ShPassiveKnockTacReset_Init"></a>
### ShPassiveKnockTacReset_Init

```
void ShPassiveKnockTacReset_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_knock_tac_reset.gnut`

<a id="ShPassiveLinearUpgradeCore_LobbyInit"></a>
### ShPassiveLinearUpgradeCore_LobbyInit

```
void ShPassiveLinearUpgradeCore_LobbyInit(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="ShPassiveLinearUpgradeCore_NetvarsInit"></a>
### ShPassiveLinearUpgradeCore_NetvarsInit

```
void ShPassiveLinearUpgradeCore_NetvarsInit(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_linear_upgrade_core.gnut`

<a id="ShPassiveLootHighlight_Init"></a>
### ShPassiveLootHighlight_Init

```
void ShPassiveLootHighlight_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_loot_highlight.gnut`

<a id="ShPassiveMantleBoost_Init"></a>
### ShPassiveMantleBoost_Init

```
void ShPassiveMantleBoost_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_mantle_boost.gnut`

<a id="ShPassiveMoveToTarget_Init"></a>
### ShPassiveMoveToTarget_Init

```
void ShPassiveMoveToTarget_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_move_to_target.gnut`

<a id="ShPassiveOverdrive_Init"></a>
### ShPassiveOverdrive_Init

```
void ShPassiveOverdrive_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_ability_overdrive_passive.gnut`

<a id="ShPassiveReducedCooldown_Init"></a>
### ShPassiveReducedCooldown_Init

```
void ShPassiveReducedCooldown_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_reduced_cooldowns.nut`

<a id="ShPassiveSling_Init"></a>
### ShPassiveSling_Init

```
void ShPassiveSling_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="ShPassiveSparrow_GetDoubleJumpCooldownScalar"></a>
### ShPassiveSparrow_GetDoubleJumpCooldownScalar

```
float ShPassiveSparrow_GetDoubleJumpCooldownScalar(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sparrow.gnut`

<a id="ShPassiveSparrow_Init"></a>
### ShPassiveSparrow_Init

```
void ShPassiveSparrow_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sparrow.gnut`

<a id="ShPassiveSquadwipeBoost_Init"></a>
### ShPassiveSquadwipeBoost_Init

```
void ShPassiveSquadwipeBoost_Init(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_squadwipe_bonus.gnut`

<a id="ShPassiveSquadwipeSquadCount_Init"></a>
### ShPassiveSquadwipeSquadCount_Init

```
void ShPassiveSquadwipeSquadCount_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_squadwipe_squad_count.gnut`

<a id="ShPassiveTacCooldownExtra_Init"></a>
### ShPassiveTacCooldownExtra_Init

```
void ShPassiveTacCooldownExtra_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_tac_cooldown_extra.gnut`

<a id="ShPassiveUpgradeCore_Init"></a>
### ShPassiveUpgradeCore_Init

```
void ShPassiveUpgradeCore_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="ShPassiveUpgradeCore_LobbyInit"></a>
### ShPassiveUpgradeCore_LobbyInit

```
void ShPassiveUpgradeCore_LobbyInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="ShPassiveUpgradeCore_NetvarsInit"></a>
### ShPassiveUpgradeCore_NetvarsInit

```
void ShPassiveUpgradeCore_NetvarsInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="ShPassiveWarlordsIre_Init"></a>
### ShPassiveWarlordsIre_Init

```
void ShPassiveWarlordsIre_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_warlords_ire.gnut`

<a id="ShPassiveZiplineShield_Init"></a>
### ShPassiveZiplineShield_Init

```
void ShPassiveZiplineShield_Init(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_zipline_shield.gnut`

<a id="ShUpgradeRenaissanceMan_Init"></a>
### ShUpgradeRenaissanceMan_Init

```
void ShUpgradeRenaissanceMan_Init(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_renaissance_man.gnut`

<a id="SLING_AKIMBO_WEAPON_SLOT"></a>
### SLING_AKIMBO_WEAPON_SLOT

```
const int SLING_AKIMBO_WEAPON_SLOT = SLING_WEAPON_SLOT + WEAPON_INVENTORY_SLOT_AKIMBO_START
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="SLING_EQUIPMENT_SLOT_NAME"></a>
### SLING_EQUIPMENT_SLOT_NAME

```
const string SLING_EQUIPMENT_SLOT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="SLING_WEAPON_SLOT"></a>
### SLING_WEAPON_SLOT

```
const int SLING_WEAPON_SLOT = WEAPON_INVENTORY_SLOT_PRIMARY_4
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="SlingSetIsGroundListMenuOpen"></a>
### SlingSetIsGroundListMenuOpen

```
void SlingSetIsGroundListMenuOpen(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="SOFTLANDING_PATHFINDER_SOUND_START"></a>
### SOFTLANDING_PATHFINDER_SOUND_START

```
const string SOFTLANDING_PATHFINDER_SOUND_START = " "
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_soft_landings_pathfinder.nut`

<a id="SPARROW_DOUBLE_JUMP_ENABLE_MOD"></a>
### SPARROW_DOUBLE_JUMP_ENABLE_MOD

```
const string SPARROW_DOUBLE_JUMP_ENABLE_MOD = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sparrow.gnut`

<a id="SPARROW_SUPPLIED_MOD_NAME"></a>
### SPARROW_SUPPLIED_MOD_NAME

```
const string SPARROW_SUPPLIED_MOD_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_sparrow.gnut`

<a id="SpawnZiplineEntities"></a>
### SpawnZiplineEntities

```
table SpawnZiplineEntities( table Table )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="StartGunAttachedShieldFX"></a>
### StartGunAttachedShieldFX

```
void StartGunAttachedShieldFX( GunShieldSettings gs, entity shieldModel )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_gun_shield.gnut`

<a id="StartLeechingProgress"></a>
### StartLeechingProgress

```
void StartLeechingProgress( entity self, entity leecher )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="StopLeechingProgress"></a>
### StopLeechingProgress

```
void StopLeechingProgress( entity self )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="TAC_COOLDOWN_REDUCTION_MOD"></a>
### TAC_COOLDOWN_REDUCTION_MOD

```
const string TAC_COOLDOWN_REDUCTION_MOD = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_tac_cooldown_extra.gnut`

<a id="TrackFirstPersonGunShield"></a>
### TrackFirstPersonGunShield

```
void TrackFirstPersonGunShield( entity vortexWeapon, asset shieldEffect, string attachment )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_gun_shield.gnut`

<a id="TRACKING_VISION_BIRD_PING_SCRIPTNAME"></a>
### TRACKING_VISION_BIRD_PING_SCRIPTNAME

```
const string TRACKING_VISION_BIRD_PING_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TRACKING_VISION_BIRD_SCRIPTNAME"></a>
### TRACKING_VISION_BIRD_SCRIPTNAME

```
const string TRACKING_VISION_BIRD_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TRACKING_VISION_HUNT_MODE_DRAW_DIST_MULT"></a>
### TRACKING_VISION_HUNT_MODE_DRAW_DIST_MULT

```
const int TRACKING_VISION_HUNT_MODE_DRAW_DIST_MULT = 2
```
- kind script; VM CLIENT; family pilot; const; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="TrackingVision_CreatePOI"></a>
### TrackingVision_CreatePOI

```
void TrackingVision_CreatePOI( int type, entity ent, vector origin, int teamOwner, entity realmsEntity )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_tracking_vision.gnut`

<a id="TrackingVision_CreatePOIForDroppedLoot"></a>
### TrackingVision_CreatePOIForDroppedLoot

```
void TrackingVision_CreatePOIForDroppedLoot( entity lootEnt, int lootType, string ref, vector origin, int teamOwner, entity realmsEntity )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_tracking_vision.gnut`

<a id="TrackingVision_CreatePOIForPickedUpLoot"></a>
### TrackingVision_CreatePOIForPickedUpLoot

```
void TrackingVision_CreatePOIForPickedUpLoot( entity ent, int lootType, string ref, vector origin, int teamOwner, entity realmsEntity )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_tracking_vision.gnut`

<a id="TrackingVision_CreateSonarPulseArea"></a>
### TrackingVision_CreateSonarPulseArea

```
void TrackingVision_CreateSonarPulseArea( vector origin, float radius, vector dir, float fov )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="TrackingVision_CreateWhiteRavenInFlight"></a>
### TrackingVision_CreateWhiteRavenInFlight

```
void TrackingVision_CreateWhiteRavenInFlight( entity player, int targetType, bool fromUlt = false )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TrackingVision_DisplayEnemyDirection_ServerCallback"></a>
### TrackingVision_DisplayEnemyDirection_ServerCallback

```
void TrackingVision_DisplayEnemyDirection_ServerCallback( vector enemyPos, vector pingPos, vector angles )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TrackingVision_GetAllValidTrackingPOIs"></a>
### TrackingVision_GetAllValidTrackingPOIs

```
array< entity > TrackingVision_GetAllValidTrackingPOIs(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_tracking_vision.gnut`

<a id="TrackingVision_GetOffsetForPOI"></a>
### TrackingVision_GetOffsetForPOI

```
vector TrackingVision_GetOffsetForPOI( int poiEventID )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TrackingVision_GetPriorityForPOIType"></a>
### TrackingVision_GetPriorityForPOIType

```
int TrackingVision_GetPriorityForPOIType( int poiEventID )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TrackingVision_HasActiveWhiteRaven"></a>
### TrackingVision_HasActiveWhiteRaven

```
bool TrackingVision_HasActiveWhiteRaven( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TrackingVision_Init"></a>
### TrackingVision_Init

```
void TrackingVision_Init(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_tracking_vision.gnut`

<a id="TrackingVision_IsEntWhiteRaven"></a>
### TrackingVision_IsEntWhiteRaven

```
bool TrackingVision_IsEntWhiteRaven( entity owner, entity ent )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TrackingVision_OnBirdPointerUsed"></a>
### TrackingVision_OnBirdPointerUsed

```
void TrackingVision_OnBirdPointerUsed( entity bird, entity player, int useFlags )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TrackingVision_PlayerUsedLaunchPad"></a>
### TrackingVision_PlayerUsedLaunchPad

```
void TrackingVision_PlayerUsedLaunchPad( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_tracking_vision.gnut`

<a id="TrackingVision_TriggerBirdFromScan"></a>
### TrackingVision_TriggerBirdFromScan

```
void TrackingVision_TriggerBirdFromScan( entity owner, entity bird, bool shouldRefundTac )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="TrackingVisionUpdatePlayerConnected"></a>
### TrackingVisionUpdatePlayerConnected

```
void TrackingVisionUpdatePlayerConnected( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/cl_pilot_tracking_vision.gnut`

<a id="TrackMoverDirection"></a>
### TrackMoverDirection

```
void TrackMoverDirection( entity mover, table e )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="TryLeechAbortCallback"></a>
### TryLeechAbortCallback

```
void TryLeechAbortCallback( entity self, entity leecher )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_leeching.gnut`

<a id="UpdateLockedSlingPrimaryCallbacks"></a>
### UpdateLockedSlingPrimaryCallbacks

```
void UpdateLockedSlingPrimaryCallbacks( entity player, bool isActivationEvent = false )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="UpdateSlingPassiveRui"></a>
### UpdateSlingPassiveRui

```
void UpdateSlingPassiveRui( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="UpdateWeaponSlingEquipmentSlot"></a>
### UpdateWeaponSlingEquipmentSlot

```
void UpdateWeaponSlingEquipmentSlot( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_sling.gnut`

<a id="UpgardeCore_Init_DelayedUIUpgradeParse"></a>
### UpgardeCore_Init_DelayedUIUpgradeParse

```
void UpgardeCore_Init_DelayedUIUpgradeParse(  )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_CONSOLE_SCRIPT_NAME"></a>
### UPGRADE_CORE_CONSOLE_SCRIPT_NAME

```
const string UPGRADE_CORE_CONSOLE_SCRIPT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_GOLD_UPGRADE_REF"></a>
### UPGRADE_CORE_GOLD_UPGRADE_REF

```
const string UPGRADE_CORE_GOLD_UPGRADE_REF = " "
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_HARVESTER_ACTIVATION_TIME"></a>
### UPGRADE_CORE_HARVESTER_ACTIVATION_TIME

```
const string UPGRADE_CORE_HARVESTER_ACTIVATION_TIME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_ICON"></a>
### UPGRADE_CORE_ICON

```
const asset UPGRADE_CORE_ICON = $" "
```
- kind script; VM SERVER, CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`
- assets

<a id="UPGRADE_CORE_LOOT_BIN_SCRIPT_NAME"></a>
### UPGRADE_CORE_LOOT_BIN_SCRIPT_NAME

```
const string UPGRADE_CORE_LOOT_BIN_SCRIPT_NAME = " "
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`
- default consts

<a id="UPGRADE_CORE_MAX_EXPECTED_LEVEL"></a>
### UPGRADE_CORE_MAX_EXPECTED_LEVEL

```
const int UPGRADE_CORE_MAX_EXPECTED_LEVEL = 4
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_MAX_EXPECTED_UPGRADES"></a>
### UPGRADE_CORE_MAX_EXPECTED_UPGRADES

```
const int UPGRADE_CORE_MAX_EXPECTED_UPGRADES = UPGRADE_CORE_TOTAL_LEVELS * UPGRADE_CORE_NUM_EXPECTED_UPGRADES_PER_LEVEL
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_MYTHIC_UPGRADE_REF"></a>
### UPGRADE_CORE_MYTHIC_UPGRADE_REF

```
const string UPGRADE_CORE_MYTHIC_UPGRADE_REF = " "
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_NUM_EXPECTED_UPGRADES"></a>
### UPGRADE_CORE_NUM_EXPECTED_UPGRADES

```
const int UPGRADE_CORE_NUM_EXPECTED_UPGRADES = 4
```
- kind script; VM SERVER, CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_NUM_EXPECTED_UPGRADES_PER_LEVEL"></a>
### UPGRADE_CORE_NUM_EXPECTED_UPGRADES_PER_LEVEL

```
const int UPGRADE_CORE_NUM_EXPECTED_UPGRADES_PER_LEVEL = 2
```
- kind script; VM SERVER, CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_SELECTED_UPGRADES"></a>
### UPGRADE_CORE_SELECTED_UPGRADES

```
const string UPGRADE_CORE_SELECTED_UPGRADES = " "
```
- kind script; VM SERVER; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs
- netvars

<a id="UPGRADE_CORE_SELECTED_UPGRADES"></a>
### UPGRADE_CORE_SELECTED_UPGRADES

```
const string UPGRADE_CORE_SELECTED_UPGRADES = SELECTED_UPGRADE_SHARED_NETVAR
```
- kind script; VM CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UPGRADE_CORE_TOTAL_LEVELS"></a>
### UPGRADE_CORE_TOTAL_LEVELS

```
const int UPGRADE_CORE_TOTAL_LEVELS = 3
```
- kind script; VM SERVER, CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UPGRADE_CORE_XP_NETINT"></a>
### UPGRADE_CORE_XP_NETINT

```
const string UPGRADE_CORE_XP_NETINT = " "
```
- kind script; VM SERVER, CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`
- Shared by the dedi and client halves. The S30 client's HUD and level read evo_xp (sh_evo_xp), and its evo tuning default is "450 1700" (increments, cumulative 450 / 2150). Keep both above the half split so a parity sweep cannot drift them apart.

<a id="UPGRADE_SELECTED_SOUND"></a>
### UPGRADE_SELECTED_SOUND

```
const string UPGRADE_SELECTED_SOUND = " "
```
- kind script; VM SERVER, CLIENT, UI; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_AddCallback_OnHandleSelection"></a>
### UpgradeCore_AddCallback_OnHandleSelection

```
void UpgradeCore_AddCallback_OnHandleSelection( void functionref( entity, int ) callbackFunc )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_AddCallback_OnPlayerIncrementXP"></a>
### UpgradeCore_AddCallback_OnPlayerIncrementXP

```
void UpgradeCore_AddCallback_OnPlayerIncrementXP( void functionref( entity player, int xpGained, bool teamAward ) callbackFunc )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_AddCallback_OnPlayerLevelUp"></a>
### UpgradeCore_AddCallback_OnPlayerLevelUp

```
void UpgradeCore_AddCallback_OnPlayerLevelUp( void functionref( entity player, int newLevel ) callbackFunc )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_AppliesTo"></a>
### UpgradeCore_AppliesTo

```
bool UpgradeCore_AppliesTo( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_AreUpgradesLocked"></a>
### UpgradeCore_AreUpgradesLocked

```
bool UpgradeCore_AreUpgradesLocked(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ArmorTiedToUpgrades"></a>
### UpgradeCore_ArmorTiedToUpgrades

```
bool UpgradeCore_ArmorTiedToUpgrades(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ArmorUpdates_MythicArmorUpgrade_Enabled"></a>
### UpgradeCore_ArmorUpdates_MythicArmorUpgrade_Enabled

```
bool UpgradeCore_ArmorUpdates_MythicArmorUpgrade_Enabled(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ArmorUpdates_S24_EVOTuning_Enabled"></a>
### UpgradeCore_ArmorUpdates_S24_EVOTuning_Enabled

```
bool UpgradeCore_ArmorUpdates_S24_EVOTuning_Enabled(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_CanUseConsole"></a>
### UpgradeCore_CanUseConsole

```
bool UpgradeCore_CanUseConsole( entity player, entity console, bool checkTime = true )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_DelayedParseUpgradeOverrides"></a>
### UpgradeCore_DelayedParseUpgradeOverrides

```
void UpgradeCore_DelayedParseUpgradeOverrides(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_EvoHarvesters_Enabled"></a>
### UpgradeCore_EvoHarvesters_Enabled

```
bool UpgradeCore_EvoHarvesters_Enabled(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_Get_EvoHarvester_Ents"></a>
### UpgradeCore_Get_EvoHarvester_Ents

```
array< entity > UpgradeCore_Get_EvoHarvester_Ents(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetArmorTierForLevel"></a>
### UpgradeCore_GetArmorTierForLevel

```
int UpgradeCore_GetArmorTierForLevel( int level, bool skipGold = true )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetChoicesForLevel"></a>
### UpgradeCore_GetChoicesForLevel

```
array<int> UpgradeCore_GetChoicesForLevel( entity player, int level )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetCurrentLevelChoices"></a>
### UpgradeCore_GetCurrentLevelChoices

```
array<int> UpgradeCore_GetCurrentLevelChoices( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetLevelForUpgrade"></a>
### UpgradeCore_GetLevelForUpgrade

```
int UpgradeCore_GetLevelForUpgrade( int index )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetPassiveIndexChoicesForLevel"></a>
### UpgradeCore_GetPassiveIndexChoicesForLevel

```
array<int> UpgradeCore_GetPassiveIndexChoicesForLevel( entity player, int level )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetPlayerArmorTier"></a>
### UpgradeCore_GetPlayerArmorTier

```
int UpgradeCore_GetPlayerArmorTier( entity player, bool skipGold = true )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetPlayerArmorTier"></a>
### UpgradeCore_GetPlayerArmorTier

```
int UpgradeCore_GetPlayerArmorTier( entity player, bool skipGold = true, bool skipHelmet = false )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetPlayerLevel"></a>
### UpgradeCore_GetPlayerLevel

```
int UpgradeCore_GetPlayerLevel( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetPlayerShieldCoreRef"></a>
### UpgradeCore_GetPlayerShieldCoreRef

```
string UpgradeCore_GetPlayerShieldCoreRef( entity player, int defaultTier = 1 )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetPlayerShieldCoreRefFromAmount"></a>
### UpgradeCore_GetPlayerShieldCoreRefFromAmount

```
string UpgradeCore_GetPlayerShieldCoreRefFromAmount( entity player, int defaultTier = 1 )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetPotentialClassPerkUpgradesForPlayer"></a>
### UpgradeCore_GetPotentialClassPerkUpgradesForPlayer

```
array< int > UpgradeCore_GetPotentialClassPerkUpgradesForPlayer( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetPreviousDropLocations"></a>
### UpgradeCore_GetPreviousDropLocations

```
array<vector> UpgradeCore_GetPreviousDropLocations(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetSelectedUpgrades"></a>
### UpgradeCore_GetSelectedUpgrades

```
array<UpgradeChoice> UpgradeCore_GetSelectedUpgrades( entity player )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetSelectedUpgrades"></a>
### UpgradeCore_GetSelectedUpgrades

```
array<UpgradeCoreChoice> UpgradeCore_GetSelectedUpgrades( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetShieldCoreRefForTier"></a>
### UpgradeCore_GetShieldCoreRefForTier

```
string UpgradeCore_GetShieldCoreRefForTier( int tier, int defaultTier = 1 )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetUnspentUpgradePoints"></a>
### UpgradeCore_GetUnspentUpgradePoints

```
int UpgradeCore_GetUnspentUpgradePoints( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetUpgradeChoiceStructByIndex"></a>
### UpgradeCore_GetUpgradeChoiceStructByIndex

```
UpgradeChoice UpgradeCore_GetUpgradeChoiceStructByIndex( entity player, int upgradeIndex )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetUpgradeChoiceStructByIndex"></a>
### UpgradeCore_GetUpgradeChoiceStructByIndex

```
UpgradeCoreChoice UpgradeCore_GetUpgradeChoiceStructByIndex( entity player, int upgradeIndex )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetUpgradeDescString"></a>
### UpgradeCore_GetUpgradeDescString

```
string UpgradeCore_GetUpgradeDescString( entity player, int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetUpgradeIcon"></a>
### UpgradeCore_GetUpgradeIcon

```
asset UpgradeCore_GetUpgradeIcon( entity player, int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetUpgradeNamesForPlayer"></a>
### UpgradeCore_GetUpgradeNamesForPlayer

```
array< string > UpgradeCore_GetUpgradeNamesForPlayer( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetUpgradesForCharacter"></a>
### UpgradeCore_GetUpgradesForCharacter

```
array< UpgradeChoice > UpgradeCore_GetUpgradesForCharacter( ItemFlavor characterItemFlavor )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetUpgradesForCharacter"></a>
### UpgradeCore_GetUpgradesForCharacter

```
array< UpgradeCoreChoice > UpgradeCore_GetUpgradesForCharacter( ItemFlavor characterItemFlavor )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetUpgradesForPlayer"></a>
### UpgradeCore_GetUpgradesForPlayer

```
array< UpgradeChoice > UpgradeCore_GetUpgradesForPlayer( entity player )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetUpgradesForPlayer"></a>
### UpgradeCore_GetUpgradesForPlayer

```
array< UpgradeCoreChoice > UpgradeCore_GetUpgradesForPlayer( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`; differs between VMs

<a id="UpgradeCore_GetUpgradeTitleString"></a>
### UpgradeCore_GetUpgradeTitleString

```
string UpgradeCore_GetUpgradeTitleString( entity player, int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetUpgradeTypeString"></a>
### UpgradeCore_GetUpgradeTypeString

```
string UpgradeCore_GetUpgradeTypeString( entity player, int upgradeIndex )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetXPAmountToEvoPlayerToLevel"></a>
### UpgradeCore_GetXPAmountToEvoPlayerToLevel

```
int UpgradeCore_GetXPAmountToEvoPlayerToLevel( entity player, bool shouldIgnorePlayersXPProgress = false, int level = CALCULATE_NEXT_LEVEL_INT )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetXpRequiredForNextLevel"></a>
### UpgradeCore_GetXpRequiredForNextLevel

```
array<int> UpgradeCore_GetXpRequiredForNextLevel( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GetXpSourcesForLevel"></a>
### UpgradeCore_GetXpSourcesForLevel

```
table<string, int> UpgradeCore_GetXpSourcesForLevel( entity player, int level )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GladCardShowUpgrades"></a>
### UpgradeCore_GladCardShowUpgrades

```
bool UpgradeCore_GladCardShowUpgrades(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantCarePackageScanXp"></a>
### UpgradeCore_GrantCarePackageScanXp

```
void UpgradeCore_GrantCarePackageScanXp( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantTeamXp"></a>
### UpgradeCore_GrantTeamXp

```
void UpgradeCore_GrantTeamXp( entity player, int xpAmount, int actionID )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantXp_ArmoryComplete"></a>
### UpgradeCore_GrantXp_ArmoryComplete

```
void UpgradeCore_GrantXp_ArmoryComplete( int team )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantXp_BloodHoundTTComplete"></a>
### UpgradeCore_GrantXp_BloodHoundTTComplete

```
void UpgradeCore_GrantXp_BloodHoundTTComplete( int team )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantXp_ExplosiveHoldOpened"></a>
### UpgradeCore_GrantXp_ExplosiveHoldOpened

```
void UpgradeCore_GrantXp_ExplosiveHoldOpened( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantXp_FlyerKilled"></a>
### UpgradeCore_GrantXp_FlyerKilled

```
void UpgradeCore_GrantXp_FlyerKilled( entity flyer, entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantXp_SurveyScan"></a>
### UpgradeCore_GrantXp_SurveyScan

```
void UpgradeCore_GrantXp_SurveyScan( entity player, entity beacon )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantXp_VaultOpened"></a>
### UpgradeCore_GrantXp_VaultOpened

```
void UpgradeCore_GrantXp_VaultOpened( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_GrantXp_WildlifeClear"></a>
### UpgradeCore_GrantXp_WildlifeClear

```
void UpgradeCore_GrantXp_WildlifeClear( array<entity> playersToReward )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_IncrementXP"></a>
### UpgradeCore_IncrementXP

```
void UpgradeCore_IncrementXP( entity player, int xpToAdd, bool teamAward = false, int actionID = -1, bool notifyPlayerWithPrompt = true, entity targetEntity = null )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_InitTuningValues"></a>
### UpgradeCore_InitTuningValues

```
void UpgradeCore_InitTuningValues(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_IsArmorRefTierValidForPlayerLevel"></a>
### UpgradeCore_IsArmorRefTierValidForPlayerLevel

```
bool UpgradeCore_IsArmorRefTierValidForPlayerLevel( int armorTier, entity player )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_IsEnabled"></a>
### UpgradeCore_IsEnabled

```
bool UpgradeCore_IsEnabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_IsEquipmentArmorCore"></a>
### UpgradeCore_IsEquipmentArmorCore

```
bool UpgradeCore_IsEquipmentArmorCore( string ref )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_IsLevelMaxLevel"></a>
### UpgradeCore_IsLevelMaxLevel

```
bool UpgradeCore_IsLevelMaxLevel( int curLevel )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_IsPlayerAtMaxLevel"></a>
### UpgradeCore_IsPlayerAtMaxLevel

```
bool UpgradeCore_IsPlayerAtMaxLevel( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_IsUpgradeSelectable"></a>
### UpgradeCore_IsUpgradeSelectable

```
bool UpgradeCore_IsUpgradeSelectable( entity player, int index, bool checkLevel = true )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_IsUpgradeSelected"></a>
### UpgradeCore_IsUpgradeSelected

```
bool UpgradeCore_IsUpgradeSelected( entity player, int index )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_OnBannerPickup"></a>
### UpgradeCore_OnBannerPickup

```
void UpgradeCore_OnBannerPickup( entity collectingPlayer, entity playerBeingCollected )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_OnLocalPlayerSpawned"></a>
### UpgradeCore_OnLocalPlayerSpawned

```
void UpgradeCore_OnLocalPlayerSpawned( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_OnPlayerConnected_UpdateHarvester"></a>
### UpgradeCore_OnPlayerConnected_UpdateHarvester

```
void UpgradeCore_OnPlayerConnected_UpdateHarvester( entity connectingPlayer )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ParseUpgradeOverrides"></a>
### UpgradeCore_ParseUpgradeOverrides

```
void UpgradeCore_ParseUpgradeOverrides(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_PlayerHasUpgradesDefined"></a>
### UpgradeCore_PlayerHasUpgradesDefined

```
bool UpgradeCore_PlayerHasUpgradesDefined( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ProgressionLocked_ForPlayer_Get"></a>
### UpgradeCore_ProgressionLocked_ForPlayer_Get

```
bool UpgradeCore_ProgressionLocked_ForPlayer_Get( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ProgressionLocked_ForPlayer_Set"></a>
### UpgradeCore_ProgressionLocked_ForPlayer_Set

```
void UpgradeCore_ProgressionLocked_ForPlayer_Set( entity player, bool val )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ReapplySelectedUpgrades"></a>
### UpgradeCore_ReapplySelectedUpgrades

```
void UpgradeCore_ReapplySelectedUpgrades( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`
- Character setup strips every passive, upgrade picks included; this puts the picks back.

<a id="UpgradeCore_Redeem_XP_Cache"></a>
### UpgradeCore_Redeem_XP_Cache

```
void UpgradeCore_Redeem_XP_Cache( entity player, entity cacheEnt, int evoCacheType )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_RegenNewHealth"></a>
### UpgradeCore_RegenNewHealth

```
void UpgradeCore_RegenNewHealth( entity player, int amountToRegen, bool cancelOnDamage = true, float healRateOverride = -1 )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_RegisterUpgradesForCharacter"></a>
### UpgradeCore_RegisterUpgradesForCharacter

```
void UpgradeCore_RegisterUpgradesForCharacter( ItemFlavor character, array<ItemFlavor> upgrades )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ReKnockRewardEvo"></a>
### UpgradeCore_ReKnockRewardEvo

```
bool UpgradeCore_ReKnockRewardEvo(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_RuiThread"></a>
### UpgradeCore_RuiThread

```
void UpgradeCore_RuiThread( entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_RunCallbacks_OnPlayerIncrementXP"></a>
### UpgradeCore_RunCallbacks_OnPlayerIncrementXP

```
void UpgradeCore_RunCallbacks_OnPlayerIncrementXP( entity player, int xpGained, bool teamAward )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_SelectOption"></a>
### UpgradeCore_SelectOption

```
void UpgradeCore_SelectOption( int selection, bool fromQuickSelect = false )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_Set_Level"></a>
### UpgradeCore_Set_Level

```
void UpgradeCore_Set_Level( entity player, int level )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_SetProgressionLocked"></a>
### UpgradeCore_SetProgressionLocked

```
void UpgradeCore_SetProgressionLocked( bool val )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_SetupEvoLevelSystem"></a>
### UpgradeCore_SetupEvoLevelSystem

```
void UpgradeCore_SetupEvoLevelSystem(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_SetUpgradesLocked"></a>
### UpgradeCore_SetUpgradesLocked

```
void UpgradeCore_SetUpgradesLocked( bool val )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_SetXP"></a>
### UpgradeCore_SetXP

```
void UpgradeCore_SetXP( entity player, int newXp )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ShiftInventoryRight"></a>
### UpgradeCore_ShiftInventoryRight

```
bool UpgradeCore_ShiftInventoryRight(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ShouldArmorMatchPlayerLevel"></a>
### UpgradeCore_ShouldArmorMatchPlayerLevel

```
bool UpgradeCore_ShouldArmorMatchPlayerLevel(  )
```
- kind script; VM CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ShowHudUpgradeSelection"></a>
### UpgradeCore_ShowHudUpgradeSelection

```
bool UpgradeCore_ShowHudUpgradeSelection(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ShowUpgradesUnitframe"></a>
### UpgradeCore_ShowUpgradesUnitframe

```
bool UpgradeCore_ShowUpgradesUnitframe(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ShowUpgradeTree_CharacterSelect"></a>
### UpgradeCore_ShowUpgradeTree_CharacterSelect

```
bool UpgradeCore_ShowUpgradeTree_CharacterSelect(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ShowUpgradeTree_LobbyMenu"></a>
### UpgradeCore_ShowUpgradeTree_LobbyMenu

```
bool UpgradeCore_ShowUpgradeTree_LobbyMenu(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ShowUpgradeTree_SkillsMenu"></a>
### UpgradeCore_ShowUpgradeTree_SkillsMenu

```
bool UpgradeCore_ShowUpgradeTree_SkillsMenu(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_ShowUpgradeTreeInventory"></a>
### UpgradeCore_ShowUpgradeTreeInventory

```
bool UpgradeCore_ShowUpgradeTreeInventory(  )
```
- kind script; VM SERVER, CLIENT, UI; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_UpdateMeterRuiVisibility"></a>
### UpgradeCore_UpdateMeterRuiVisibility

```
void UpgradeCore_UpdateMeterRuiVisibility( entity player, bool override = true )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_UpdateSelectedUpgradeRui"></a>
### UpgradeCore_UpdateSelectedUpgradeRui

```
void UpgradeCore_UpdateSelectedUpgradeRui( var rui, entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_UpdateTeammatesXp"></a>
### UpgradeCore_UpdateTeammatesXp

```
void UpgradeCore_UpdateTeammatesXp( entity player, int newXp )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_UpdateXp"></a>
### UpgradeCore_UpdateXp

```
void UpgradeCore_UpdateXp( entity player, int newXp )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_UpdateXpLevelRui"></a>
### UpgradeCore_UpdateXpLevelRui

```
void UpgradeCore_UpdateXpLevelRui( var rui, entity player )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_UsePersonalObituaryNotifications"></a>
### UpgradeCore_UsePersonalObituaryNotifications

```
bool UpgradeCore_UsePersonalObituaryNotifications(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCore_UseUpdatedHarvesterModel"></a>
### UpgradeCore_UseUpdatedHarvesterModel

```
bool UpgradeCore_UseUpdatedHarvesterModel(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

<a id="UpgradeCoreChoice"></a>
### UpgradeCoreChoice

```
struct UpgradeCoreChoice
```
- kind script; VM SERVER; family pilot; struct; source `scripts/vscripts/pilot/sh_pilot_passive_upgrade_core.gnut`

```
int passiveIndex
string passiveWeaponMod
```

<a id="Vantage_EnableUnarmedADS"></a>
### Vantage_EnableUnarmedADS

```
void Vantage_EnableUnarmedADS( entity player, bool enable )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_pilot_passive_sniper.gnut`

<a id="VoidVision_GetHighlightModeForPlayer"></a>
### VoidVision_GetHighlightModeForPlayer

```
int VoidVision_GetHighlightModeForPlayer( entity player, entity otherPlayer )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVision_GetPlayersToHighlight"></a>
### VoidVision_GetPlayersToHighlight

```
void VoidVision_GetPlayersToHighlight( entity player, entity exitPortal, int highlightMode, array<entity> outPlayersToHighlight, array<entity> outPlayersToNotHighlight )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVision_GetPlayersToHighlightFromPoint"></a>
### VoidVision_GetPlayersToHighlightFromPoint

```
void VoidVision_GetPlayersToHighlightFromPoint( entity player, vector visibilityCheckPoint, int highlightMode, array<entity> outPlayersToHighlight, array<entity> outPlayersToNotHighlight )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVision_GetPlayersToHighlightFromPoint_WithSettings"></a>
### VoidVision_GetPlayersToHighlightFromPoint_WithSettings

```
void VoidVision_GetPlayersToHighlightFromPoint_WithSettings( entity player, vector visibilityCheckPoint, float maxSqrDist, array<entity> outPlayersToHighlight, array<entity> outPlayersToNotHighlight )
```
- kind script; VM CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVision_GetPostPhaseVisionTime"></a>
### VoidVision_GetPostPhaseVisionTime

```
float VoidVision_GetPostPhaseVisionTime(  )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVision_GrantVoidVision"></a>
### VoidVision_GrantVoidVision

```
void VoidVision_GrantVoidVision( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVision_ShowHealthbarsForPlayer"></a>
### VoidVision_ShowHealthbarsForPlayer

```
bool VoidVision_ShowHealthbarsForPlayer( entity player )
```
- kind script; VM SERVER, CLIENT; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVision_TakeVoidVision"></a>
### VoidVision_TakeVoidVision

```
void VoidVision_TakeVoidVision( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVisionSetExitEnt"></a>
### VoidVisionSetExitEnt

```
void VoidVisionSetExitEnt( PhaseTunnelPathData pathData, entity exitEnt )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVisionStartPhaseShift"></a>
### VoidVisionStartPhaseShift

```
void VoidVisionStartPhaseShift( entity player, entity exitPortal )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="VoidVisionStartPhaseShiftPathData"></a>
### VoidVisionStartPhaseShiftPathData

```
void VoidVisionStartPhaseShiftPathData( entity player, PhaseTunnelPathData pathData )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_void_vision.gnut`

<a id="WARLORDS_IRE_MOD_NAME"></a>
### WARLORDS_IRE_MOD_NAME

```
const string WARLORDS_IRE_MOD_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_warlords_ire.gnut`

<a id="WARLORDS_IRE_SPECIAL_MOD_NAME"></a>
### WARLORDS_IRE_SPECIAL_MOD_NAME

```
const string WARLORDS_IRE_SPECIAL_MOD_NAME = " "
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_passive_warlords_ire.gnut`

<a id="WHITE_RAVEN_MAX_ENEMY_DETECTION_RANGE"></a>
### WHITE_RAVEN_MAX_ENEMY_DETECTION_RANGE

```
const float WHITE_RAVEN_MAX_ENEMY_DETECTION_RANGE = 40000
```
- kind script; VM SERVER, CLIENT; family pilot; const; source `scripts/vscripts/pilot/sh_pilot_tracking_vision.gnut`

<a id="Zipline_Init"></a>
### Zipline_Init

```
void Zipline_Init(  )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="ZiplineInit"></a>
### ZiplineInit

```
void ZiplineInit( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="ZiplineMover"></a>
### ZiplineMover

```
void ZiplineMover( entity ent, vector end, float timeTotal, float blendIn = 0, float blendOut = 0 )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="ZiplineRetracts"></a>
### ZiplineRetracts

```
void ZiplineRetracts( table zipline )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/_zipline.gnut`

<a id="ZiplineShield_GetDamageMultiplier"></a>
### ZiplineShield_GetDamageMultiplier

```
float ZiplineShield_GetDamageMultiplier( entity player )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_zipline_shield.gnut`

<a id="ZiplineShield_TryStart"></a>
### ZiplineShield_TryStart

```
void ZiplineShield_TryStart( entity player, entity zipline, vector startPos, vector endPos )
```
- kind script; VM SERVER; family pilot; source `scripts/vscripts/pilot/sh_pilot_passive_zipline_shield.gnut`
