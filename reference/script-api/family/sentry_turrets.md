# S30 script API reference

## Family: sentry_turrets (3 entries)

<a id="CalculateViewBasedTurretLocation_Shared"></a>
### CalculateViewBasedTurretLocation_Shared

```
SentryTurretPlacementInfo CalculateViewBasedTurretLocation_Shared( entity player, TraceResults hullResult, TraceResults lineResult )
```
- kind script; VM SERVER, CLIENT; family sentry_turrets; source `scripts/vscripts/sentry_turrets/sh_sentry_turrets.gnut`

<a id="SentryTurretPlacementInfo"></a>
### SentryTurretPlacementInfo

```
struct SentryTurretPlacementInfo
```
- kind script; VM SERVER, CLIENT; family sentry_turrets; struct; source `scripts/vscripts/sentry_turrets/sh_sentry_turrets.gnut`

```
vector origin
vector angles
bool success = false
float[4] poseParamOffsets
```

<a id="SentryTurretsExplodeOnDeath"></a>
### SentryTurretsExplodeOnDeath

```
bool SentryTurretsExplodeOnDeath(  )
```
- kind script; VM SERVER, CLIENT; family sentry_turrets; source `scripts/vscripts/sentry_turrets/sh_sentry_turrets.gnut`
