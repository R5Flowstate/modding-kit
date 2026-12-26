# S30 script API reference

## Family: statuseffect (1 entries)

<a id="StatusEffect_GetTotalSeverity"></a>
### StatusEffect_GetTotalSeverity

```
float StatusEffect_GetTotalSeverity( entity ent, int statusEffectType )
```
- kind native; VM SERVER, CLIENT, UI; family statuseffect; source `src/game/shared/status_effects_sdk.cpp`
- Gets the total (summed) severity of all status effects of the given type on an entity
