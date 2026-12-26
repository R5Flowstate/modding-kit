# S30 script API reference

## Family: sourcepush (2 entries)

<a id="SourcePush_AddVolume"></a>
### SourcePush_AddVolume

```
bool SourcePush_AddVolume( vector mins, vector maxs, vector push )
```
- kind native; VM SERVER, CLIENT; family sourcepush; source `src/core_s30/gameplay/move_twins.cpp`
- Adds a world-aligned box that pushes players touching it, as a Source trigger_push. Register the same volumes on the client

<a id="SourcePush_ClearVolumes"></a>
### SourcePush_ClearVolumes

```
void SourcePush_ClearVolumes(  )
```
- kind native; VM SERVER, CLIENT; family sourcepush; source `src/core_s30/gameplay/move_twins.cpp`
- Removes every Source push volume
