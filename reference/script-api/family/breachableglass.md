# S30 script API reference

## Family: breachableglass (4 entries)

<a id="BreachableGlass_GetPaneHealth"></a>
### BreachableGlass_GetPaneHealth

```
int BreachableGlass_GetPaneHealth( int managedId )
```
- kind native; VM SERVER; family breachableglass; source `src/game/server/vscript_server.cpp`
- Returns a breachable glass pane health by managed_ent_id

<a id="BreachableGlass_RegisterPaneGeometry"></a>
### BreachableGlass_RegisterPaneGeometry

```
void BreachableGlass_RegisterPaneGeometry( entity pane, vector shape, vector origAngles, vector normal, vector center )
```
- kind native; VM SERVER; family breachableglass; source `src/game/server/vscript_server.cpp`
- Registers the shape, original angles, normal and center of a tracked breachable glass pane

<a id="BreachableGlass_SetDynamicState"></a>
### BreachableGlass_SetDynamicState

```
void BreachableGlass_SetDynamicState( entity glass, int health, vector shape, vector normal, float deathTime )
```
- kind native; VM SERVER; family breachableglass; source `src/game/server/vscript_server.cpp`
- Sets the health, shape, normal and death time of dynamic breachable glass

<a id="BreachableGlass_SetPaneHealth"></a>
### BreachableGlass_SetPaneHealth

```
void BreachableGlass_SetPaneHealth( int managedId, int health )
```
- kind native; VM SERVER; family breachableglass; source `src/game/server/vscript_server.cpp`
- Sets a breachable glass pane health by managed_ent_id
