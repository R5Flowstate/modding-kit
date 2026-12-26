# S30 script API reference

## Family: precache (5 entries)

<a id="GetEntitiesInRealmExclusive"></a>
### GetEntitiesInRealmExclusive

```
array< entity > GetEntitiesInRealmExclusive( int realm )
```
- kind native; VM SERVER; family precache; source `src/engine/server/precache_natives.cpp`
- Get every entity whose realms are exactly the given realm.

<a id="GetTriggersByClassesInRealms"></a>
### GetTriggersByClassesInRealms

```
realms and content mask. GetTriggersByClassesInRealms( array< entity > )
```
- kind native; VM SERVER; family precache; source `src/engine/server/precache_natives.cpp`
- Get all triggers of classes hit from start to end in given

<a id="PrecacheOnDemandLoadModel"></a>
### PrecacheOnDemandLoadModel

```
(pool, pak, model, loading) tuple in the dedi-side ODL PrecacheOnDemandLoadModel( registry. (S21 bridge) )
```
- kind native; VM SERVER; family precache; source `src/engine/server/precache_natives.cpp`
- Register a model for on-demand loading. Auto-tracks the

<a id="PrecacheSkinName"></a>
### PrecacheSkinName

```
Idempotent. (S21 bridge: dedi-side implementation) PrecacheSkinName( void )
```
- kind native; VM SERVER; family precache; source `src/engine/server/precache_natives.cpp`
- Add a skin name to the replicated SkinNames stringtable.

<a id="RegisterModel"></a>
### RegisterModel

```
stringtable. Used by sh_weapon_cosmetics for charms / RegisterModel( weapon skins etc. Equivalent of S21 . )
```
- kind native; VM SERVER; family precache; source `src/engine/server/precache_natives.cpp`
- Add a non-ODL model to the replicated modelprecache
