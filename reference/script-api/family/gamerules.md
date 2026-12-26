# S30 script API reference

## Family: gamerules (2 entries)

<a id="GameRules_OnPlayerGotDowned"></a>
### GameRules_OnPlayerGotDowned

```
void GameRules_OnPlayerGotDowned( entity player, entity attacker )
```
- kind native; VM SERVER; family gamerules; source `src/game/server/entity_script_ext.cpp`
- Match bookkeeping when a player is downed

<a id="GameRules_OnPlayerGotRevived"></a>
### GameRules_OnPlayerGotRevived

```
void GameRules_OnPlayerGotRevived( entity player, entity reviver )
```
- kind native; VM SERVER; family gamerules; source `src/game/server/entity_script_ext.cpp`
- Match bookkeeping when a player is revived
