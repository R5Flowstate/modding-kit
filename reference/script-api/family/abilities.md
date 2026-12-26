# S30 script API reference

## Family: abilities (49 entries)

<a id="BLACK_MARKET_CLOSE_CMD"></a>
### BLACK_MARKET_CLOSE_CMD

```
const string BLACK_MARKET_CLOSE_CMD = " "
```
- kind script; VM SERVER, CLIENT; family abilities; const; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="BLACK_MARKET_HIGHLIGHT_PROXY_SCRIPTNAME"></a>
### BLACK_MARKET_HIGHLIGHT_PROXY_SCRIPTNAME

```
const string BLACK_MARKET_HIGHLIGHT_PROXY_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family abilities; const; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="BLACK_MARKET_MOVER_SCRIPTNAME"></a>
### BLACK_MARKET_MOVER_SCRIPTNAME

```
const string BLACK_MARKET_MOVER_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family abilities; const; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="BLACK_MARKET_SCRIPTNAME"></a>
### BLACK_MARKET_SCRIPTNAME

```
const string BLACK_MARKET_SCRIPTNAME = " "
```
- kind script; VM SERVER, CLIENT; family abilities; const; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="BlackMarket_OnDeathBoxMenuOpened"></a>
### BlackMarket_OnDeathBoxMenuOpened

```
void BlackMarket_OnDeathBoxMenuOpened( entity device )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="BlackMarket_Tuning_SmallMedsFree"></a>
### BlackMarket_Tuning_SmallMedsFree

```
bool BlackMarket_Tuning_SmallMedsFree(  )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="CanStealExplosiveHoldLoot"></a>
### CanStealExplosiveHoldLoot

```
bool CanStealExplosiveHoldLoot(  )
```
- kind script; VM CLIENT, UI; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="ClientCallback_CloseBlackMarket"></a>
### ClientCallback_CloseBlackMarket

```
void ClientCallback_CloseBlackMarket( entity player, entity grabber )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="ClientCallback_OpenBlackMarket"></a>
### ClientCallback_OpenBlackMarket

```
void ClientCallback_OpenBlackMarket( entity player, entity grabber )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="ClientCallback_TryPickupBlackMarket"></a>
### ClientCallback_TryPickupBlackMarket

```
void ClientCallback_TryPickupBlackMarket( entity player, entity device )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="ClientToServer_Translocation_Cancel"></a>
### ClientToServer_Translocation_Cancel

```
void ClientToServer_Translocation_Cancel( entity player )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="DoBlackMarketPostPickupLogic"></a>
### DoBlackMarketPostPickupLogic

```
void DoBlackMarketPostPickupLogic( entity player, entity blackMarket, entity lootEnt, LootData lootFlav, int unitsPickedUp, int pickupFlags )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="DoBlackMarketPrePickupLogic"></a>
### DoBlackMarketPrePickupLogic

```
int DoBlackMarketPrePickupLogic( entity player, entity blackMarket, entity lootEnt, int pickupFlags )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="EyeForQualityAllowLongRangeItems"></a>
### EyeForQualityAllowLongRangeItems

```
bool EyeForQualityAllowLongRangeItems( entity player )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="ForceKillBlackMarket"></a>
### ForceKillBlackMarket

```
void ForceKillBlackMarket( entity device )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="GetBlackMarketInUseByPlayer"></a>
### GetBlackMarketInUseByPlayer

```
entity GetBlackMarketInUseByPlayer( entity player )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="GetBlackMarketLastUseTime"></a>
### GetBlackMarketLastUseTime

```
float GetBlackMarketLastUseTime( entity blackMarket, entity user )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="GetBlackMarketNearbyLootRadius"></a>
### GetBlackMarketNearbyLootRadius

```
float GetBlackMarketNearbyLootRadius( entity owner = null )
```
- kind script; VM SERVER, CLIENT, UI; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="GetBlackMarketUseCount"></a>
### GetBlackMarketUseCount

```
int GetBlackMarketUseCount( entity blackMarket, entity user )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="GetBlackMarketUseItemRefs"></a>
### GetBlackMarketUseItemRefs

```
array<LootRef> GetBlackMarketUseItemRefs( entity blackMarket, entity user )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="GetBlackMarketUseLimit"></a>
### GetBlackMarketUseLimit

```
int GetBlackMarketUseLimit( entity blackMarket, entity player )
```
- kind script; VM SERVER, CLIENT, UI; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="GetCanLobaHackVaults"></a>
### GetCanLobaHackVaults

```
bool GetCanLobaHackVaults(  )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="GetEyeForQualityCanSee"></a>
### GetEyeForQualityCanSee

```
bool GetEyeForQualityCanSee( LootData data )
```
- kind script; VM SERVER, CLIENT, UI; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="GetEyeForQualityLoot"></a>
### GetEyeForQualityLoot

```
array<entity> GetEyeForQualityLoot(  )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="GetEyeForQualityRadius"></a>
### GetEyeForQualityRadius

```
float GetEyeForQualityRadius(  )
```
- kind script; VM SERVER, CLIENT, UI; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="GetGoldBagUpgradeIndex"></a>
### GetGoldBagUpgradeIndex

```
int GetGoldBagUpgradeIndex(  )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="GetLobaVaultHackTime"></a>
### GetLobaVaultHackTime

```
float GetLobaVaultHackTime(  )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="IsItemFreeInBlackMarket"></a>
### IsItemFreeInBlackMarket

```
bool IsItemFreeInBlackMarket( LootData lootData )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="LobaTacticalTranslocation_LevelInit"></a>
### LobaTacticalTranslocation_LevelInit

```
void LobaTacticalTranslocation_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="LobaUltimateBlackMarket_LevelInit"></a>
### LobaUltimateBlackMarket_LevelInit

```
void LobaUltimateBlackMarket_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="MOD_LOBA_ADS_MELEE"></a>
### MOD_LOBA_ADS_MELEE

```
const string MOD_LOBA_ADS_MELEE = " "
```
- kind script; VM CLIENT, UI; family abilities; const; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="OnWeaponActivate_ability_black_market"></a>
### OnWeaponActivate_ability_black_market

```
void OnWeaponActivate_ability_black_market( entity weapon )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="OnWeaponActivate_ability_translocation"></a>
### OnWeaponActivate_ability_translocation

```
void OnWeaponActivate_ability_translocation( entity weapon )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="OnWeaponAttemptOffhandSwitch_ability_black_market"></a>
### OnWeaponAttemptOffhandSwitch_ability_black_market

```
bool OnWeaponAttemptOffhandSwitch_ability_black_market( entity weapon )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="OnWeaponAttemptOffhandSwitch_ability_translocation"></a>
### OnWeaponAttemptOffhandSwitch_ability_translocation

```
bool OnWeaponAttemptOffhandSwitch_ability_translocation( entity weapon )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="OnWeaponDeactivate_ability_black_market"></a>
### OnWeaponDeactivate_ability_black_market

```
void OnWeaponDeactivate_ability_black_market( entity weapon )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="OnWeaponDeactivate_ability_translocation"></a>
### OnWeaponDeactivate_ability_translocation

```
void OnWeaponDeactivate_ability_translocation( entity weapon )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="OnWeaponPrimaryAttack_ability_black_market"></a>
### OnWeaponPrimaryAttack_ability_black_market

```
var OnWeaponPrimaryAttack_ability_black_market( entity weapon, WeaponPrimaryAttackParams attackParams )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="OnWeaponRedirectProjectile_ability_translocation"></a>
### OnWeaponRedirectProjectile_ability_translocation

```
bool OnWeaponRedirectProjectile_ability_translocation( entity weapon, WeaponRedirectParams params )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`; differs between VMs

<a id="OnWeaponRedirectProjectile_ability_translocation"></a>
### OnWeaponRedirectProjectile_ability_translocation

```
bool OnWeaponRedirectProjectile_ability_translocation( entity weapon, table params )
```
- kind script; VM SERVER; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`; differs between VMs

<a id="OnWeaponRegenEnd_ability_black_market"></a>
### OnWeaponRegenEnd_ability_black_market

```
void OnWeaponRegenEnd_ability_black_market( entity weapon )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="OnWeaponToss_ability_translocation"></a>
### OnWeaponToss_ability_translocation

```
var OnWeaponToss_ability_translocation( entity weapon, WeaponPrimaryAttackParams attackParams )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="OnWeaponTossPrep_ability_translocation"></a>
### OnWeaponTossPrep_ability_translocation

```
void OnWeaponTossPrep_ability_translocation( entity weapon, WeaponTossPrepParams prepParams )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="OnWeaponTossReleaseAnimEvent_ability_translocation"></a>
### OnWeaponTossReleaseAnimEvent_ability_translocation

```
var OnWeaponTossReleaseAnimEvent_ability_translocation( entity weapon, WeaponPrimaryAttackParams attackParams )
```
- kind script; VM SERVER, CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="ServerToClient_OnGoldBagReceived"></a>
### ServerToClient_OnGoldBagReceived

```
void ServerToClient_OnGoldBagReceived(  )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`

<a id="ServerToClient_Translocation_ClientProjectilePlantedHandler"></a>
### ServerToClient_Translocation_ClientProjectilePlantedHandler

```
void ServerToClient_Translocation_ClientProjectilePlantedHandler( entity weapon, entity projectile )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="ServerToClient_Translocation_TeleportFailed"></a>
### ServerToClient_Translocation_TeleportFailed

```
void ServerToClient_Translocation_TeleportFailed( entity weapon )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_tactical_translocation.nut`

<a id="ServerToClient_UpdateBlackMarketUseCount"></a>
### ServerToClient_UpdateBlackMarketUseCount

```
void ServerToClient_UpdateBlackMarketUseCount( EncodedEHandle blackMarketEEH, EncodedEHandle userEEH, int useCount, int lootRefIdx, int lootRefCount, int maxUseCount )
```
- kind script; VM CLIENT; family abilities; source `scripts/vscripts/abilities/loba_ultimate_black_market.nut`

<a id="ShLobaPassiveEyeForQuality_LevelInit"></a>
### ShLobaPassiveEyeForQuality_LevelInit

```
void ShLobaPassiveEyeForQuality_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family abilities; source `scripts/vscripts/abilities/loba_passive_eye_for_quality.nut`
