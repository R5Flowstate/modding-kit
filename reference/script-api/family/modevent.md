# S30 script API reference

## Family: modevent (1 entries)

<a id="ModEvent_Dispatch"></a>
### ModEvent_Dispatch

```
bool ModEvent_Dispatch( int eventId, entity ent, entity ornull other, int value )
```
- kind native; VM SERVER; family modevent; source `src/vscript/plugin_natives.cpp`
- Report one observe-only plugin event (0 spawned, 1 killed, 2 damage)
