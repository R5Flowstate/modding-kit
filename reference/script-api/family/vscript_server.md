# S30 script API reference

## Family: vscript_server (11 entries)

<a id="BreachTrace"></a>
### BreachTrace

```
BreachTraceResults BreachTrace( vector startPos, vector direction, vector hullMin, vector hullMax, float maxDist )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Trace through geo along direction to find a valid breach exit

<a id="CanPutPlayerInSafeSpot"></a>
### CanPutPlayerInSafeSpot

```
vector ornull CanPutPlayerInSafeSpot( entity player, entity ornull referenceEnt, entity ornull groundEnt, bool testHighCollision, bool allowNavNodesAsBackup, vector safeStartOrigin, vector endOrigin )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Solves a safe position for a player without moving them; null if none exists

<a id="EmitSoundOnEntityExceptToPlayers"></a>
### EmitSoundOnEntityExceptToPlayers

```
void EmitSoundOnEntityExceptToPlayers( entity soundEnt, array<entity> excludePlayers, string soundName )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Emits a sound on an entity for everyone except the given players

<a id="EmitWhizbySoundExceptToPlayer"></a>
### EmitWhizbySoundExceptToPlayer

```
void EmitWhizbySoundExceptToPlayer( int team, entity exceptPlayer, vector ep0, vector ep1, string sound )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Emits a positional whizby sound at the mid-point of two positions, excluding a player

<a id="GetEdictMax"></a>
### GetEdictMax

```
int GetEdictMax(  )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Maximum edict slots on this server

<a id="GetEdictUsed"></a>
### GetEdictUsed

```
int GetEdictUsed(  )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Count of live edicts currently occupying the server entity table

<a id="GetObjectPlacementSpecialOrientationFromAngles"></a>
### GetObjectPlacementSpecialOrientationFromAngles

```
int GetObjectPlacementSpecialOrientationFromAngles( vector surfaceNormal )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Converts a placement surface normal to a placement orientation

<a id="PutEntityInSomewhatSafeSpot"></a>
### PutEntityInSomewhatSafeSpot

```
void PutEntityInSomewhatSafeSpot( entity ent, entity ornull referenceEnt, entity ornull groundEnt, vector safeStartOrigin, vector endOrigin )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Puts an entity in a position that is not in solid, without the tomb check

<a id="SetIsPermanentEntity"></a>
### SetIsPermanentEntity

```
void SetIsPermanentEntity( entity ent, bool isPermanent )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Marks an entity as permanent so it is flagged as such to clients

<a id="StartParticleEffectInWorldForRealms"></a>
### StartParticleEffectInWorldForRealms

```
entity ornull StartParticleEffectInWorldForRealms( int particleIndex, vector origin, vector angles, entity viewer )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Starts a world particle effect for realm-filtered viewers

<a id="TraceHullHighDetail"></a>
### TraceHullHighDetail

```
TraceResults TraceHullHighDetail( vector startPos, vector endPos, vector hullMins, vector hullMaxs, var ignoreEntOrArrayOfEnts = null, int traceMask = 0, int collisionGroup = 0, vector upDir = null, entity tracingEntity = null )
```
- kind native; VM SERVER; family vscript_server; source `src/game/server/vscript_server_natives.cpp`
- Hull sweep with TRACEDETAILLEVEL_HIGH (per-triangle statics; S21 native parity)
