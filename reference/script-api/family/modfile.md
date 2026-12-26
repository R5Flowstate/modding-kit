# S30 script API reference

## Family: ModFile (5 entries)

<a id="ModFile_Delete"></a>
### ModFile_Delete

```
bool ModFile_Delete( string id, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModFile; source `src/core_s30/mods/mod_script_natives.cpp`

Deletes one file under the mod file area; false when missing or refused. Empty parent folders are removed up to the mod root.

```squirrel
ModFile_Delete( FLOWSTATE_MOD_ID, "notes.txt" )
```

<a id="ModFile_Exists"></a>
### ModFile_Exists

```
bool ModFile_Exists( string id, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModFile; source `src/core_s30/mods/mod_script_natives.cpp`

True when the file exists under the mod file area.

```squirrel
if ( ModFile_Exists( FLOWSTATE_MOD_ID, "notes.txt" ) )
	printt( "present" )
```

<a id="ModFile_List"></a>
### ModFile_List

```
array< string > ModFile_List( string id, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModFile; source `src/core_s30/mods/mod_script_natives.cpp`

Lists file and folder names directly under a folder path in the mod file area; empty on a missing or bad path.

```squirrel
array<string> names = ModFile_List( FLOWSTATE_MOD_ID, "" )
```

<a id="ModFile_Read"></a>
### ModFile_Read

```
string ModFile_Read( string id, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModFile; source `src/core_s30/mods/mod_script_natives.cpp`

Reads a file under platform/mod_data/<namespace>/ as text; empty string when missing, refused or over 4 MiB. Paths are validated and NUL is refused.

```squirrel
string text = ModFile_Read( FLOWSTATE_MOD_ID, "notes.txt" )
```

<a id="ModFile_Write"></a>
### ModFile_Write

```
bool ModFile_Write( string id, string path, string data )
```
- kind native; VM SERVER, CLIENT, UI; family ModFile; source `src/core_s30/mods/mod_script_natives.cpp`

Writes text to a file under platform/mod_data/<namespace>/. Limits: 4 MiB per file, 256 files and 32 MiB per mod, and a 4 MiB burst budget refilling at 1 MiB/s.

```squirrel
bool ok = ModFile_Write( FLOWSTATE_MOD_ID, "notes.txt", "hello" )
```
