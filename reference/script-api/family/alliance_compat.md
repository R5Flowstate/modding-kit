# S30 script API reference

## Family: alliance_compat (2 entries)

<a id="IsTeamInAlliance"></a>
### IsTeamInAlliance

```
bool IsTeamInAlliance( int team, int alliance )
```
- kind native; VM SERVER; family alliance_compat; source `src/game/shared/alliance_compat.cpp`
- True if team is in the given alliance (S21 native)

<a id="SetTeamIsInAlliance"></a>
### SetTeamIsInAlliance

```
void SetTeamIsInAlliance( int team, int alliance, bool inAlliance )
```
- kind native; VM SERVER; family alliance_compat; source `src/game/shared/alliance_compat.cpp`
- Put or remove a team (squad) from an alliance (S21 native)
