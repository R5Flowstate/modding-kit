# S30 script API reference

## Family: aimt (11 entries)

<a id="AimT_AppendLine"></a>
### AimT_AppendLine

```
bool AimT_AppendLine( string kind, string id, string line )
```
- kind native; VM SERVER; family aimt; source `src/slop/aimtrainer/server/aimtrainer_store.cpp`
- Appends one line to an aim trainer file. The file rotates past 1 MB.

<a id="AimT_GetUnixTimeUTC"></a>
### AimT_GetUnixTimeUTC

```
int AimT_GetUnixTimeUTC(  )
```
- kind native; VM SERVER; family aimt; source `src/slop/aimtrainer/server/aimtrainer_store.cpp`
- Seconds since 2026-01-01 00:00:00 UTC.

<a id="AimT_ListFiles"></a>
### AimT_ListFiles

```
array< string > AimT_ListFiles( string kind )
```
- kind native; VM SERVER; family aimt; source `src/slop/aimtrainer/server/aimtrainer_store.cpp`
- Lists entries of a kind (scenarios, playlists, history, stats) without extension. Mod entries are named mod.<folder>.<name>.

<a id="AimT_OnlineAccount"></a>
### AimT_OnlineAccount

```
string AimT_OnlineAccount(  )
```
- kind native; VM UI; family aimt; source `src/core_s30/platform/natives_aimt_online.cpp`

<a id="AimT_OnlineFetch"></a>
### AimT_OnlineFetch

```
int AimT_OnlineFetch( string path )
```
- kind native; VM UI; family aimt; source `src/core_s30/platform/natives_aimt_online.cpp`

<a id="AimT_OnlinePoll"></a>
### AimT_OnlinePoll

```
string AimT_OnlinePoll(  )
```
- kind native; VM UI; family aimt; source `src/core_s30/platform/natives_aimt_online.cpp`

<a id="AimT_OnlineSubmit"></a>
### AimT_OnlineSubmit

```
int AimT_OnlineSubmit( string fields, string scenarioId, string scenario )
```
- kind native; VM UI; family aimt; source `src/core_s30/platform/natives_aimt_online.cpp`

<a id="AimT_OnlineTicket"></a>
### AimT_OnlineTicket

```
int AimT_OnlineTicket( string hash )
```
- kind native; VM UI; family aimt; source `src/core_s30/platform/natives_aimt_online.cpp`

<a id="AimT_ReadFile"></a>
### AimT_ReadFile

```
string AimT_ReadFile( string kind, string id )
```
- kind native; VM SERVER; family aimt; source `src/slop/aimtrainer/server/aimtrainer_store.cpp`
- Reads an aim trainer file. Empty string when missing or refused.

<a id="AimT_ReadLines"></a>
### AimT_ReadLines

```
array< string > AimT_ReadLines( string kind, string id, int maxTail )
```
- kind native; VM SERVER; family aimt; source `src/slop/aimtrainer/server/aimtrainer_store.cpp`
- Returns the last lines of an aim trainer file, oldest first, at most 200.

<a id="AimT_WriteFile"></a>
### AimT_WriteFile

```
bool AimT_WriteFile( string kind, string id, string text )
```
- kind native; VM SERVER; family aimt; source `src/slop/aimtrainer/server/aimtrainer_store.cpp`
- Atomically writes an aim trainer file. Mod entries are refused.
