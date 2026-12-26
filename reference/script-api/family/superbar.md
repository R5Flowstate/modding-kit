# S30 script API reference

## Family: superbar (7 entries)

<a id="GetFXCenterFromSmokescreen"></a>
### GetFXCenterFromSmokescreen

```
vector GetFXCenterFromSmokescreen( SmokescreenStruct smokescreen )
```
- kind script; VM SERVER; family superbar; source `scripts/vscripts/superbar/smokescreen.nut`

<a id="IsOriginTouchingSmokescreen"></a>
### IsOriginTouchingSmokescreen

```
bool IsOriginTouchingSmokescreen( vector origin, int teamToIgnore = TEAM_UNASSIGNED )
```
- kind script; VM SERVER; family superbar; source `scripts/vscripts/superbar/smokescreen.nut`

<a id="IsRayTouchingSmokescreen"></a>
### IsRayTouchingSmokescreen

```
bool IsRayTouchingSmokescreen( vector rayStart, vector rayEnd, int teamToIgnore = TEAM_UNASSIGNED )
```
- kind script; VM SERVER; family superbar; source `scripts/vscripts/superbar/smokescreen.nut`

<a id="SmokeBlockThreatVision_IsEnabled"></a>
### SmokeBlockThreatVision_IsEnabled

```
bool SmokeBlockThreatVision_IsEnabled(  )
```
- kind script; VM SERVER; family superbar; source `scripts/vscripts/superbar/smokescreen.nut`

<a id="Smokescreen"></a>
### Smokescreen

```
void Smokescreen( SmokescreenStruct smokescreen, entity ownerEnt )
```
- kind script; VM SERVER; family superbar; source `scripts/vscripts/superbar/smokescreen.nut`

<a id="Smokescreen_Init"></a>
### Smokescreen_Init

```
void Smokescreen_Init(  )
```
- kind script; VM SERVER; family superbar; source `scripts/vscripts/superbar/smokescreen.nut`

<a id="SmokescreenStruct"></a>
### SmokescreenStruct

```
struct SmokescreenStruct
```
- kind script; VM SERVER; family superbar; struct; source `scripts/vscripts/superbar/smokescreen.nut`

```
vector origin
vector angles
bool fxUseWeaponOrProjectileAngles = false
bool fxPointCP1toCenter = false
float lifetime = 5.0
int ownerTeam = TEAM_ANY
asset smokescreenFX = FX_ELECTRIC_SMOKESCREEN
float fxXYRadius = 230.0
float fxZRadius = 170.0
string deploySound1p = SFX_SMOKE_DEPLOY_1P
string deploySound3p = SFX_SMOKE_DEPLOY_3P
string stopSound1p = ""
string stopSound3p = ""
int damageSource = eDamageSourceId.damagedef_grenade_gas
int damageFlags = DF_ELECTRICAL | DF_NO_HITBEEP
float damageTickRate = 0.1
bool blockLOS = true
bool shouldHibernate = true
bool isElectric = true
entity attacker
entity inflictor
entity weaponOrProjectile
entity smokeSource
float damageDelay = 2.0
float damageInnerRadius = 320.0
float damageOuterRadius = 350.0
float dangerousAreaRadius = -1.0
int dpsPilot = 30
int dpsTitan = 2200
int traceBlockerTeam = TEAM_ANY
string traceBlockerScriptName
entity smokeTrigger
array<vector> fxOffsets
```
