# S30 script API reference

## Family: server (65 entries)

<a id="ArsenalData"></a>
### ArsenalData

```
struct ArsenalData
```
- kind script; VM SERVER, CLIENT; family server; struct; source `scripts/vscripts/server/sv_arsenals.nut`

```
EHI arsenalEHI
array< string > weaponRefs
```

<a id="BreachableGlass_AddCallback_OnBreak"></a>
### BreachableGlass_AddCallback_OnBreak

```
void BreachableGlass_AddCallback_OnBreak( void functionref( entity, entity ) callback )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_AddCallback_OnRestore"></a>
### BreachableGlass_AddCallback_OnRestore

```
void BreachableGlass_AddCallback_OnRestore( void functionref( entity ) callback )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_ApplyDamage"></a>
### BreachableGlass_ApplyDamage

```
void BreachableGlass_ApplyDamage( entity pane, float damage, int damageClass = eGlassDamageClass.DEFAULT, entity attacker = null, vector pos = <0, 0, 0> )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_Break"></a>
### BreachableGlass_Break

```
void BreachableGlass_Break( entity pane, entity attacker, bool wasReinforced = false )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_CreateDynamic"></a>
### BreachableGlass_CreateDynamic

```
entity ornull BreachableGlass_CreateDynamic( asset model, vector origin, vector angles, vector shape )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`
- shape is (width, thickness, height); thickness runs along the normal.

<a id="BreachableGlass_GetAllPanes"></a>
### BreachableGlass_GetAllPanes

```
array<entity> BreachableGlass_GetAllPanes(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetBlockEndTime"></a>
### BreachableGlass_GetBlockEndTime

```
float BreachableGlass_GetBlockEndTime( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetCenter"></a>
### BreachableGlass_GetCenter

```
vector BreachableGlass_GetCenter( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetHealthForEnt"></a>
### BreachableGlass_GetHealthForEnt

```
int BreachableGlass_GetHealthForEnt( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetMeleeDamage"></a>
### BreachableGlass_GetMeleeDamage

```
float BreachableGlass_GetMeleeDamage(  )
```
- kind script; VM SERVER, CLIENT; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetOriginalAngles"></a>
### BreachableGlass_GetOriginalAngles

```
vector BreachableGlass_GetOriginalAngles( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetShape"></a>
### BreachableGlass_GetShape

```
vector BreachableGlass_GetShape( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningBaseHealth"></a>
### BreachableGlass_GetTuningBaseHealth

```
int BreachableGlass_GetTuningBaseHealth(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningBlackholeDestroysBreachGlass"></a>
### BreachableGlass_GetTuningBlackholeDestroysBreachGlass

```
bool BreachableGlass_GetTuningBlackholeDestroysBreachGlass(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningControllerOnlyReinforce"></a>
### BreachableGlass_GetTuningControllerOnlyReinforce

```
bool BreachableGlass_GetTuningControllerOnlyReinforce(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningEmpDestroysBreachGlass"></a>
### BreachableGlass_GetTuningEmpDestroysBreachGlass

```
bool BreachableGlass_GetTuningEmpDestroysBreachGlass(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningGlobalHealthDecay"></a>
### BreachableGlass_GetTuningGlobalHealthDecay

```
float BreachableGlass_GetTuningGlobalHealthDecay(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningMaxReinforcedHealth"></a>
### BreachableGlass_GetTuningMaxReinforcedHealth

```
int BreachableGlass_GetTuningMaxReinforcedHealth(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningOnlyCatalystMaxReinforce"></a>
### BreachableGlass_GetTuningOnlyCatalystMaxReinforce

```
bool BreachableGlass_GetTuningOnlyCatalystMaxReinforce(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningPlayerReinforceCooldown"></a>
### BreachableGlass_GetTuningPlayerReinforceCooldown

```
float BreachableGlass_GetTuningPlayerReinforceCooldown(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningReinforcedGlassDecayDistanceSqr"></a>
### BreachableGlass_GetTuningReinforcedGlassDecayDistanceSqr

```
float BreachableGlass_GetTuningReinforcedGlassDecayDistanceSqr(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningReinforcedGlassDecayEnabled"></a>
### BreachableGlass_GetTuningReinforcedGlassDecayEnabled

```
bool BreachableGlass_GetTuningReinforcedGlassDecayEnabled(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningReinforcedGlassMaxPerPlayer"></a>
### BreachableGlass_GetTuningReinforcedGlassMaxPerPlayer

```
int BreachableGlass_GetTuningReinforcedGlassMaxPerPlayer(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningReinforcedHealth"></a>
### BreachableGlass_GetTuningReinforcedHealth

```
int BreachableGlass_GetTuningReinforcedHealth(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningReinforceEnabled"></a>
### BreachableGlass_GetTuningReinforceEnabled

```
bool BreachableGlass_GetTuningReinforceEnabled(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningReinforceUseDuration"></a>
### BreachableGlass_GetTuningReinforceUseDuration

```
float BreachableGlass_GetTuningReinforceUseDuration(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningShieldBoysCanReinforce"></a>
### BreachableGlass_GetTuningShieldBoysCanReinforce

```
bool BreachableGlass_GetTuningShieldBoysCanReinforce(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningUseDistance"></a>
### BreachableGlass_GetTuningUseDistance

```
float BreachableGlass_GetTuningUseDistance(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningWattsonHardlightRegenDebounceDuration"></a>
### BreachableGlass_GetTuningWattsonHardlightRegenDebounceDuration

```
float BreachableGlass_GetTuningWattsonHardlightRegenDebounceDuration(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningWattsonHardlightRegenEnabled"></a>
### BreachableGlass_GetTuningWattsonHardlightRegenEnabled

```
bool BreachableGlass_GetTuningWattsonHardlightRegenEnabled(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetTuningWattsonHardlightRegenRadius"></a>
### BreachableGlass_GetTuningWattsonHardlightRegenRadius

```
float BreachableGlass_GetTuningWattsonHardlightRegenRadius(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_GetVFXIdx"></a>
### BreachableGlass_GetVFXIdx

```
int BreachableGlass_GetVFXIdx( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_IsBlocked"></a>
### BreachableGlass_IsBlocked

```
bool BreachableGlass_IsBlocked( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_IsInsideRing"></a>
### BreachableGlass_IsInsideRing

```
bool BreachableGlass_IsInsideRing( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_IsIntact"></a>
### BreachableGlass_IsIntact

```
bool BreachableGlass_IsIntact( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_IsPane"></a>
### BreachableGlass_IsPane

```
bool BreachableGlass_IsPane( entity ent )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_IsReinforced"></a>
### BreachableGlass_IsReinforced

```
bool BreachableGlass_IsReinforced( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`; differs between VMs

<a id="BreachableGlass_IsRingLocked"></a>
### BreachableGlass_IsRingLocked

```
bool BreachableGlass_IsRingLocked( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_OnAreaBlast"></a>
### BreachableGlass_OnAreaBlast

```
void BreachableGlass_OnAreaBlast( vector origin, float radius, entity attacker, string source )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_OnPylonThink"></a>
### BreachableGlass_OnPylonThink

```
void BreachableGlass_OnPylonThink( entity pylon, entity owner )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_Rebuild"></a>
### BreachableGlass_Rebuild

```
bool BreachableGlass_Rebuild( entity pane, entity player, int health )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_SetHealth"></a>
### BreachableGlass_SetHealth

```
void BreachableGlass_SetHealth( entity pane, int health )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlass_SetRingLocked"></a>
### BreachableGlass_SetRingLocked

```
void BreachableGlass_SetRingLocked( entity pane, bool locked )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="BreachableGlassReinforce_CanPlayerBarricade"></a>
### BreachableGlassReinforce_CanPlayerBarricade

```
bool BreachableGlassReinforce_CanPlayerBarricade( entity player )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass_reinforce.nut`

<a id="BreachableGlassReinforce_GetHealthForPlayer"></a>
### BreachableGlassReinforce_GetHealthForPlayer

```
int BreachableGlassReinforce_GetHealthForPlayer( entity player )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass_reinforce.nut`

<a id="BreachableGlassReinforce_GetOwner"></a>
### BreachableGlassReinforce_GetOwner

```
entity ornull BreachableGlassReinforce_GetOwner( entity pane )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass_reinforce.nut`

<a id="CodeCallback_OnPlayerMantleBoosted"></a>
### CodeCallback_OnPlayerMantleBoosted

```
void CodeCallback_OnPlayerMantleBoosted( entity player )
```
- kind script; VM SERVER, CLIENT; family server; source `scripts/vscripts/server/sv_bridge_mantle_boost.gnut`

<a id="eGlassDamageClass"></a>
### eGlassDamageClass

```
enum eGlassDamageClass
```
- kind script; VM SERVER; family server; enum; source `scripts/vscripts/server/sv_breachable_glass.nut`

```
MELEE
ABILITY
EXPLOSIVE
SNIPER
SHOTGUN
DEFAULT
```

<a id="eGlassShape"></a>
### eGlassShape

```
enum eGlassShape
```
- kind script; VM SERVER, CLIENT; family server; enum; source `scripts/vscripts/server/sv_breachable_glass.nut`

```
NARROW
SQUARE
WIDE
_COUNT
```

<a id="eGlassSize"></a>
### eGlassSize

```
enum eGlassSize
```
- kind script; VM SERVER, CLIENT; family server; enum; source `scripts/vscripts/server/sv_breachable_glass.nut`

```
SMALL
MEDIUM
LARGE
_COUNT
```

<a id="SIG_BREACH_GLASS_USE_FAIL"></a>
### SIG_BREACH_GLASS_USE_FAIL

```
const string SIG_BREACH_GLASS_USE_FAIL = " "
```
- kind script; VM SERVER; family server; const; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="SIG_BREACHABLE_GLASS_BREAK"></a>
### SIG_BREACHABLE_GLASS_BREAK

```
const string SIG_BREACHABLE_GLASS_BREAK = " "
```
- kind script; VM SERVER, CLIENT; family server; const; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="SIG_BREACHABLE_GLASS_DECAY"></a>
### SIG_BREACHABLE_GLASS_DECAY

```
const string SIG_BREACHABLE_GLASS_DECAY = " "
```
- kind script; VM SERVER; family server; const; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="SIG_BREACHABLE_GLASS_REBUILT"></a>
### SIG_BREACHABLE_GLASS_REBUILT

```
const string SIG_BREACHABLE_GLASS_REBUILT = " "
```
- kind script; VM SERVER; family server; const; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="SIG_BREACHABLE_GLASS_SELF_HEAL"></a>
### SIG_BREACHABLE_GLASS_SELF_HEAL

```
const string SIG_BREACHABLE_GLASS_SELF_HEAL = " "
```
- kind script; VM SERVER; family server; const; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="SvArsenals_Init"></a>
### SvArsenals_Init

```
void SvArsenals_Init(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_arsenals.nut`

<a id="SvArsenals_PingAfterQuickchat"></a>
### SvArsenals_PingAfterQuickchat

```
void SvArsenals_PingAfterQuickchat( entity player, entity arsenal )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_arsenals.nut`

<a id="SvArsenals_PingFromMap"></a>
### SvArsenals_PingFromMap

```
void SvArsenals_PingFromMap( entity player, entity arsenal )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_arsenals.nut`

<a id="SvArsenals_PingFromWorldIcon"></a>
### SvArsenals_PingFromWorldIcon

```
void SvArsenals_PingFromWorldIcon( entity player, int pingType, float distance, entity arsenal )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_arsenals.nut`

<a id="SvBreachableGlass_Init"></a>
### SvBreachableGlass_Init

```
void SvBreachableGlass_Init(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass.nut`

<a id="SvBreachableGlassReinforce_Init"></a>
### SvBreachableGlassReinforce_Init

```
void SvBreachableGlassReinforce_Init(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_breachable_glass_reinforce.nut`

<a id="SvBridgeMantleBoost_Init"></a>
### SvBridgeMantleBoost_Init

```
void SvBridgeMantleBoost_Init(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_bridge_mantle_boost.gnut`

<a id="SvHopupUltimateAccelerator_GetEvoMultiplier"></a>
### SvHopupUltimateAccelerator_GetEvoMultiplier

```
float SvHopupUltimateAccelerator_GetEvoMultiplier( entity weapon )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_hopup_ultimate_accelerator.nut`

<a id="SvHopupUltimateAccelerator_Init"></a>
### SvHopupUltimateAccelerator_Init

```
void SvHopupUltimateAccelerator_Init(  )
```
- kind script; VM SERVER; family server; source `scripts/vscripts/server/sv_hopup_ultimate_accelerator.nut`
