# S30 script API reference

## Family: scriptnetdata (7 entries)

<a id="GetPlayerNetBool"></a>
### GetPlayerNetBool

```
bool GetPlayerNetBool( entity player, string varName )
```
- kind native; VM UI; family scriptnetdata; source `src/game/client/scriptnetdata_client.cpp`
- Gets a player bool net variable

<a id="GetPlayerNetEnt"></a>
### GetPlayerNetEnt

```
entity GetPlayerNetEnt( entity player, string varName )
```
- kind native; VM UI; family scriptnetdata; source `src/game/client/scriptnetdata_client.cpp`
- Gets a player entity net variable

<a id="GetPlayerNetFloat"></a>
### GetPlayerNetFloat

```
float GetPlayerNetFloat( entity player, string varName )
```
- kind native; VM UI; family scriptnetdata; source `src/game/client/scriptnetdata_client.cpp`
- Gets a player float net variable

<a id="GetPlayerNetInt"></a>
### GetPlayerNetInt

```
int GetPlayerNetInt( entity player, string varName )
```
- kind native; VM UI; family scriptnetdata; source `src/game/client/scriptnetdata_client.cpp`
- Gets a player int net variable

<a id="GetPlayerNetTime"></a>
### GetPlayerNetTime

```
float GetPlayerNetTime( entity player, string varName )
```
- kind native; VM UI; family scriptnetdata; source `src/game/client/scriptnetdata_client.cpp`
- Gets a player time net variable

<a id="TriggerGlobalChangeCallbacks"></a>
### TriggerGlobalChangeCallbacks

```
void TriggerGlobalChangeCallbacks(  )
```
- kind native; VM CLIENT, UI; family scriptnetdata; source `src/game/client/scriptnetdata_client.cpp`
- Fires all registered netvar change callbacks for the global entity with current values

<a id="TriggerNetVarCallbacks"></a>
### TriggerNetVarCallbacks

```
void TriggerNetVarCallbacks( string varName, entity ent, var oldValue, var newValue, bool actuallyChanged )
```
- kind native; VM CLIENT, UI; family scriptnetdata; source `src/game/client/scriptnetdata_client.cpp`
- Triggers registered callbacks for a netvar
