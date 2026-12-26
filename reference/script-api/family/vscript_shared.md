# S30 script API reference

## Family: vscript_shared (12 entries)

<a id="CreateRandomSeed"></a>
### CreateRandomSeed

```
var CreateRandomSeed( int seed )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Generate a random seed by a given integer

<a id="GetAvailableMaps"></a>
### GetAvailableMaps

```
array< string > GetAvailableMaps(  )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Gets an array of all available maps

<a id="GetAvailablePlaylists"></a>
### GetAvailablePlaylists

```
array< string > GetAvailablePlaylists(  )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Gets an array of all available playlists

<a id="GetDataTableRowCount"></a>
### GetDataTableRowCount

```
int GetDataTableRowCount( var datatable )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Returns the number of rows in the datatable

<a id="GetSDKDisplayVersion"></a>
### GetSDKDisplayVersion

```
string GetSDKDisplayVersion(  )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Gets the player-facing product version

<a id="GetSDKVersion"></a>
### GetSDKVersion

```
string GetSDKVersion(  )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Gets the SDK version as a string

<a id="RandomFloatRangeSeeded"></a>
### RandomFloatRangeSeeded

```
float RandomFloatRangeSeeded( var seed, float min, float max )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Generate a random floating point number within a range from a seed

<a id="RandomFloatSeeded"></a>
### RandomFloatSeeded

```
float RandomFloatSeeded( var seed, float max )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Generate a random floating point number from a seed

<a id="RandomIntRangeInclusiveSeeded"></a>
### RandomIntRangeInclusiveSeeded

```
int RandomIntRangeInclusiveSeeded( var seed, int min, int max )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Generate a random integer within an inclusive range from a seed

<a id="RandomIntRangeSeeded"></a>
### RandomIntRangeSeeded

```
int RandomIntRangeSeeded( var seed, int min, int max )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Generate a random integer within a range from a seed

<a id="RandomIntSeeded"></a>
### RandomIntSeeded

```
int RandomIntSeeded( var seed, int max )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Generate a random integer from a seed

<a id="ScriptError"></a>
### ScriptError

```
void ScriptError( string format, ... )
```
- kind native; VM SERVER, CLIENT, UI; family vscript_shared; source `src/game/shared/vscript_shared.cpp`
- Throws a script error
