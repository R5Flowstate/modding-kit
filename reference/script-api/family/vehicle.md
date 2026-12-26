# S30 script API reference

## Family: vehicle (19 entries)

<a id="CodeCallback_OnVehiclePass"></a>
### CodeCallback_OnVehiclePass

```
void CodeCallback_OnVehiclePass( table params )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_behavior.gnut`
- params: vehicle, nodePassed, nextNode, nextNextNode

<a id="CreateDropship"></a>
### CreateDropship

```
entity CreateDropship( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="CreateDropshipAnimTable"></a>
### CreateDropshipAnimTable

```
table CreateDropshipAnimTable( entity ship, string side, int seat )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="CreateNPCSForDropship"></a>
### CreateNPCSForDropship

```
array<entity> CreateNPCSForDropship( entity ship, array<entity functionref( int, vector, vector )> spawnFuncs, string side = " " )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="DefensiveFreePlayers"></a>
### DefensiveFreePlayers

```
void DefensiveFreePlayers( entity dropship )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="DelayDropshipDelete"></a>
### DelayDropshipDelete

```
void DelayDropshipDelete( entity dropship )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="GetDropshipRopeAttachments"></a>
### GetDropshipRopeAttachments

```
table<string, array<string> > GetDropshipRopeAttachments( string side = " " )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="GetDropshipSquadSize"></a>
### GetDropshipSquadSize

```
int GetDropshipSquadSize( string squadname )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="GuyDeploysOffShip"></a>
### GuyDeploysOffShip

```
void GuyDeploysOffShip( entity guy, table Table )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="InitDropShipFlightPaths"></a>
### InitDropShipFlightPaths

```
void InitDropShipFlightPaths( array<entity> spawnPoints )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="InitLeanDropship"></a>
### InitLeanDropship

```
void InitLeanDropship( entity dropship )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="PlayDropshipRampDoorOpenSound"></a>
### PlayDropshipRampDoorOpenSound

```
void PlayDropshipRampDoorOpenSound( entity dropship )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="PlayWarpFxOnPlayers"></a>
### PlayWarpFxOnPlayers

```
void PlayWarpFxOnPlayers( array<entity> guys )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="VehicleDropshipNew_Init"></a>
### VehicleDropshipNew_Init

```
void VehicleDropshipNew_Init(  )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="WaitForNPCsDeployed"></a>
### WaitForNPCsDeployed

```
void WaitForNPCsDeployed( array<entity> npcArray )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="WaittillPlayDeployAnims"></a>
### WaittillPlayDeployAnims

```
void WaittillPlayDeployAnims( entity ref )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="WarpinEffect"></a>
### WarpinEffect

```
void WarpinEffect( entity vehicle, asset model, string animation, vector origin, vector angles, string sfx = "" )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="WarpoutEffect"></a>
### WarpoutEffect

```
void WarpoutEffect( entity dropship )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`

<a id="WarpoutEffectFPS"></a>
### WarpoutEffectFPS

```
void WarpoutEffectFPS( entity dropship )
```
- kind script; VM SERVER; family vehicle; source `scripts/vscripts/vehicle/_vehicle_dropship_new.nut`
