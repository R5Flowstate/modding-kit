# S30 script API reference

## Family: odl (10 entries)

<a id="ODL_AddRef"></a>
### ODL_AddRef

```
(S21 bridge) ODL_AddRef( void )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Add a reference to an ODL asset. Pair with ODL_RemoveRef.

<a id="ODL_AllocAsset"></a>
### ODL_AllocAsset

```
(pool, pak, model, loading) tuple. (S21 bridge) ODL_AllocAsset( int )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Allocate (or look up) an ODL asset slot for the given

<a id="ODL_FindAsset"></a>
### ODL_FindAsset

```
registered. (S21 bridge: dedi-side ODL registry) ODL_FindAsset( int )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Find a registered asset's ODL handle. Returns -1 if not

<a id="ODL_FreeAsset"></a>
### ODL_FreeAsset

```
void ODL_FreeAsset( int handle )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Free an ODL asset slot if its refCount is zero. (S21 bridge)

<a id="ODL_HintNeeded"></a>
### ODL_HintNeeded

```
(S21 bridge) ODL_HintNeeded( void )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Hint to ODL that a specific asset is needed. Server no-op.

<a id="ODL_HintNeededPak"></a>
### ODL_HintNeededPak

```
(paks load client-side). (S21 bridge) ODL_HintNeededPak( void )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Hint to ODL that a pak will be needed soon. Server no-op

<a id="ODL_IsLoaded"></a>
### ODL_IsLoaded

```
true for any registered handle; the client tracks real load ODL_IsLoaded( state. (S21 bridge) )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Check whether an ODL asset is loaded. On the dedi this is

<a id="ODL_RemoveRef"></a>
### ODL_RemoveRef

```
void ODL_RemoveRef( int handle )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Remove a reference from an ODL asset. (S21 bridge)

<a id="ODL_SetPoolGoal"></a>
### ODL_SetPoolGoal

```
the dedi side. (S21 bridge) ODL_SetPoolGoal( void )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Set the per-pool goal value. Recorded but not enforced on

<a id="ODL_UnloadAllUnused"></a>
### ODL_UnloadAllUnused

```
(S21 bridge) ODL_UnloadAllUnused( void )
```
- kind native; VM SERVER; family odl; source `src/engine/server/precache_natives.cpp`
- Unload every ODL asset in the pool whose refCount is zero.
