# S30 script API reference

## Family: encounters (5 entries)

<a id="EncounterRegistrationInfo"></a>
### EncounterRegistrationInfo

```
struct EncounterRegistrationInfo
```
- kind script; VM SERVER; family encounters; struct; source `scripts/vscripts/encounters/system/_encounters.gnut`

```
void functionref( SkitInstance, array<entity> ) func_runtime
```

<a id="Encounters_LaunchEncounter"></a>
### Encounters_LaunchEncounter

```
SkitInstance Encounters_LaunchEncounter( string encounterType, array<entity> targetPlayers )
```
- kind script; VM SERVER; family encounters; source `scripts/vscripts/encounters/system/_encounters.gnut`

<a id="EncounterSystem_Init"></a>
### EncounterSystem_Init

```
void EncounterSystem_Init(  )
```
- kind script; VM SERVER; family encounters; source `scripts/vscripts/encounters/system/_encounters.gnut`

<a id="EncounterSystem_RegisterType"></a>
### EncounterSystem_RegisterType

```
void EncounterSystem_RegisterType( string encounterType, EncounterRegistrationInfo info )
```
- kind script; VM SERVER; family encounters; source `scripts/vscripts/encounters/system/_encounters.gnut`

<a id="InitEncounterType_SpectreHitSquad"></a>
### InitEncounterType_SpectreHitSquad

```
void InitEncounterType_SpectreHitSquad(  )
```
- kind script; VM SERVER; family encounters; source `scripts/vscripts/encounters/enc_spectre_hit_squad.nut`
