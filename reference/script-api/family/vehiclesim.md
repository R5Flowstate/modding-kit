# S30 script API reference

## Family: vehiclesim (15 entries)

<a id="VehicleSim_Flip"></a>
### VehicleSim_Flip

```
bool VehicleSim_Flip( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Rolls a flipped vehicle back onto its wheels

<a id="VehicleSim_GetBarrelRate"></a>
### VehicleSim_GetBarrelRate

```
float VehicleSim_GetBarrelRate( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Turret barrel spin-up, 0 idle and 1 at full rate

<a id="VehicleSim_GetBoost"></a>
### VehicleSim_GetBoost

```
float VehicleSim_GetBoost( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Boost envelope, 0 when not boosting and 1 at full boost

<a id="VehicleSim_GetDriveInput"></a>
### VehicleSim_GetDriveInput

```
vector VehicleSim_GetDriveInput( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Driver's drive axes from the last usercmd (x forward, y left), zero without a driver

<a id="VehicleSim_GetPose"></a>
### VehicleSim_GetPose

```
array<float> VehicleSim_GetPose( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Overlay pose values: steering deg, wheel, wheel_rear, susp_lb, susp_lf, susp_rb, susp_rf, velocity

<a id="VehicleSim_GetSeatOf"></a>
### VehicleSim_GetSeatOf

```
int VehicleSim_GetSeatOf( entity player )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Seat the player occupies, -1 when not in a vehicle

<a id="VehicleSim_GetSpeed"></a>
### VehicleSim_GetSpeed

```
float VehicleSim_GetSpeed( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Vehicle speed in inches per second

<a id="VehicleSim_IsFlipped"></a>
### VehicleSim_IsFlipped

```
bool VehicleSim_IsFlipped( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- True when the vehicle is upside down

<a id="VehicleSim_IsVehicle"></a>
### VehicleSim_IsVehicle

```
bool VehicleSim_IsVehicle( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- True when the prop is a simulated vehicle

<a id="VehicleSim_Register"></a>
### VehicleSim_Register

```
bool VehicleSim_Register( entity prop, string def, vector origin, vector angles )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Starts simulating a vehicle prop from a mod definition: <ns>__<def> reads scripts/<ns>/<def>.json, a bare name scripts/cafefps_vehiclepack/<name>.json

<a id="VehicleSim_SetHold"></a>
### VehicleSim_SetHold

```
bool VehicleSim_SetHold( entity prop, bool hold )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- While held the vehicle brakes fully and ignores its driver's drive input

<a id="VehicleSim_SetPose"></a>
### VehicleSim_SetPose

```
bool VehicleSim_SetPose( entity prop, string pose, float value )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Sets a definition pose whose source is script (a lift, a door), clamped to its range

<a id="VehicleSim_SetSeat"></a>
### VehicleSim_SetSeat

```
bool VehicleSim_SetSeat( entity prop, int seat, entity player )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Puts a player in a vehicle seat (0 driver, 1 gunner, 2 passenger); null frees it

<a id="VehicleSim_SetTurret"></a>
### VehicleSim_SetTurret

```
bool VehicleSim_SetTurret( entity prop, entity turret )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Gives the vehicle a turret prop the gunner seat aims

<a id="VehicleSim_Unregister"></a>
### VehicleSim_Unregister

```
bool VehicleSim_Unregister( entity prop )
```
- kind native; VM SERVER; family vehiclesim; source `src/slop/vehicle_pack/vehicle_pack.cpp`
- Stops simulating the vehicle and frees its seats
