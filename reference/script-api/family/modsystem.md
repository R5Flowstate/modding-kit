# S30 script API reference

## Family: modsystem (2 entries)

<a id="ModSystem_RunCallbacks"></a>
### ModSystem_RunCallbacks

```
void ModSystem_RunCallbacks(  )
```
- kind native; VM SERVER, CLIENT, UI; family modsystem; source `src/core_s30/mods/mods.cpp`
- Initiates the code callbacks for all mods registered by the modsystem

<a id="ModSystem_RunPostInitCallbacks"></a>
### ModSystem_RunPostInitCallbacks

```
void ModSystem_RunPostInitCallbacks(  )
```
- kind native; VM SERVER, CLIENT, UI; family modsystem; source `src/core_s30/mods/mods.cpp`
- Runs each enabled mod's <prefix>_<id>_ModPostInit after the stock inits
