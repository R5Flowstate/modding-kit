# S30 script API reference

## Family: ModJson (24 entries)

<a id="ModJson_AppendArray"></a>
### ModJson_AppendArray

```
bool ModJson_AppendArray( string id, int handle, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Appends an empty array to the array at a path (creating it as an array when absent); false on failure.

```squirrel
ModJson_AppendArray( FLOWSTATE_MOD_ID, doc, "grid" )
```

<a id="ModJson_AppendBool"></a>
### ModJson_AppendBool

```
bool ModJson_AppendBool( string id, int handle, string path, bool value )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Appends a bool to the array at a path (creating it as an array when absent); false on a bad handle/path or non-array.

```squirrel
ModJson_AppendBool( FLOWSTATE_MOD_ID, doc, "flags", true )
```

<a id="ModJson_AppendFloat"></a>
### ModJson_AppendFloat

```
bool ModJson_AppendFloat( string id, int handle, string path, float value )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Appends a float to the array at a path (creating it as an array when absent); false on a bad handle/path or non-array.

```squirrel
ModJson_AppendFloat( FLOWSTATE_MOD_ID, doc, "values", 1.5 )
```

<a id="ModJson_AppendInt"></a>
### ModJson_AppendInt

```
bool ModJson_AppendInt( string id, int handle, string path, int value )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Appends an int to the array at a path (creating it as an array when absent); false on a bad handle/path or non-array.

```squirrel
ModJson_AppendInt( FLOWSTATE_MOD_ID, doc, "items", 3 )
```

<a id="ModJson_AppendObject"></a>
### ModJson_AppendObject

```
bool ModJson_AppendObject( string id, int handle, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Appends an empty object to the array at a path (creating it as an array when absent); false on failure.

```squirrel
ModJson_AppendObject( FLOWSTATE_MOD_ID, doc, "list" )
```

<a id="ModJson_AppendString"></a>
### ModJson_AppendString

```
bool ModJson_AppendString( string id, int handle, string path, string value )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Appends a string to the array at a path (creating it as an array when absent); false on a bad handle/path or non-array.

```squirrel
ModJson_AppendString( FLOWSTATE_MOD_ID, doc, "names", "ace" )
```

<a id="ModJson_Free"></a>
### ModJson_Free

```
void ModJson_Free( string id, int handle )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Releases one JSON document handle for a mod. Handles also free when the VM ends.

```squirrel
ModJson_Free( FLOWSTATE_MOD_ID, doc )
```

<a id="ModJson_GetBool"></a>
### ModJson_GetBool

```
bool ModJson_GetBool( string id, int handle, string path, bool defaultValue )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Reads a bool at a path, or defaultValue when the path is missing or holds another type.

```squirrel
bool ok = ModJson_GetBool( FLOWSTATE_MOD_ID, doc, "ok", false )
```

<a id="ModJson_GetFloat"></a>
### ModJson_GetFloat

```
float ModJson_GetFloat( string id, int handle, string path, float defaultValue )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Reads a float at a path, or defaultValue when the path is missing or holds another type.

```squirrel
float ratio = ModJson_GetFloat( FLOWSTATE_MOD_ID, doc, "ratio", 0.0 )
```

<a id="ModJson_GetInt"></a>
### ModJson_GetInt

```
int ModJson_GetInt( string id, int handle, string path, int defaultValue )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Reads an int at a path, or defaultValue when the path is missing or holds another type.

```squirrel
int score = ModJson_GetInt( FLOWSTATE_MOD_ID, doc, "score", 0 )
```

<a id="ModJson_GetString"></a>
### ModJson_GetString

```
string ModJson_GetString( string id, int handle, string path, string defaultValue )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Reads a string at a path, or defaultValue when the path is missing or holds another type.

```squirrel
string name = ModJson_GetString( FLOWSTATE_MOD_ID, doc, "name", "" )
```

<a id="ModJson_Keys"></a>
### ModJson_Keys

```
array< string > ModJson_Keys( string id, int handle, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Returns the keys of the object at a path as an array of strings, empty for a missing path or non-object.

```squirrel
array<string> keys = ModJson_Keys( FLOWSTATE_MOD_ID, doc, "" )
```

<a id="ModJson_New"></a>
### ModJson_New

```
int ModJson_New( string id )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Creates an empty JSON object handle for one mod; 0 when the mod has too many handles open.

```squirrel
int doc = ModJson_New( FLOWSTATE_MOD_ID )
ModJson_SetInt( FLOWSTATE_MOD_ID, doc, "count", 1 )
```

<a id="ModJson_Parse"></a>
### ModJson_Parse

```
int ModJson_Parse( string id, string text )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Parses JSON text into a handle for one mod, 0 on failure. Limits: 1 MiB text, depth 32, 64 open handles per mod, freed at VM end.

```squirrel
int doc = ModJson_Parse( FLOWSTATE_MOD_ID, "{\"a\":1}" )
if ( doc != 0 )
{
	printt( string( ModJson_GetInt( FLOWSTATE_MOD_ID, doc, "a", 0 ) ) )
	ModJson_Free( FLOWSTATE_MOD_ID, doc )
}
```

<a id="ModJson_Remove"></a>
### ModJson_Remove

```
bool ModJson_Remove( string id, int handle, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Removes the object key or array item at a path; false when the path is missing or the parent is not a container.

```squirrel
ModJson_Remove( FLOWSTATE_MOD_ID, doc, "score" )
```

<a id="ModJson_SetArray"></a>
### ModJson_SetArray

```
bool ModJson_SetArray( string id, int handle, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Makes the value at a path an empty array, creating intermediates; false on failure.

```squirrel
ModJson_SetArray( FLOWSTATE_MOD_ID, doc, "items" )
```

<a id="ModJson_SetBool"></a>
### ModJson_SetBool

```
bool ModJson_SetBool( string id, int handle, string path, bool value )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Writes a bool at a path, creating intermediate objects; false on a bad handle/path or type conflict.

```squirrel
ModJson_SetBool( FLOWSTATE_MOD_ID, doc, "ok", true )
```

<a id="ModJson_SetFloat"></a>
### ModJson_SetFloat

```
bool ModJson_SetFloat( string id, int handle, string path, float value )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Writes a float at a path, creating intermediate objects; false on a bad handle/path or type conflict.

```squirrel
ModJson_SetFloat( FLOWSTATE_MOD_ID, doc, "ratio", 0.5 )
```

<a id="ModJson_SetInt"></a>
### ModJson_SetInt

```
bool ModJson_SetInt( string id, int handle, string path, int value )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Writes an int at a path, creating intermediate objects; false on a bad handle/path or type conflict.

```squirrel
ModJson_SetInt( FLOWSTATE_MOD_ID, doc, "score", 7 )
```

<a id="ModJson_SetObject"></a>
### ModJson_SetObject

```
bool ModJson_SetObject( string id, int handle, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Makes the value at a path an empty object, creating intermediates; false on failure.

```squirrel
ModJson_SetObject( FLOWSTATE_MOD_ID, doc, "meta" )
```

<a id="ModJson_SetString"></a>
### ModJson_SetString

```
bool ModJson_SetString( string id, int handle, string path, string value )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Writes a string at a path, creating intermediate objects; false on a bad handle/path or type conflict.

```squirrel
ModJson_SetString( FLOWSTATE_MOD_ID, doc, "name", "ace" )
```

<a id="ModJson_Size"></a>
### ModJson_Size

```
int ModJson_Size( string id, int handle, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Number of entries at a path (object keys or array items), 0 for a missing path or scalar.

```squirrel
int n = ModJson_Size( FLOWSTATE_MOD_ID, doc, "items" )
```

<a id="ModJson_Stringify"></a>
### ModJson_Stringify

```
string ModJson_Stringify( string id, int handle )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Serialises a handle back to JSON text; empty string on a bad handle or when the text would exceed 1 MiB.

```squirrel
string text = ModJson_Stringify( FLOWSTATE_MOD_ID, doc )
```

<a id="ModJson_Type"></a>
### ModJson_Type

```
string ModJson_Type( string id, int handle, string path )
```
- kind native; VM SERVER, CLIENT, UI; family ModJson; source `src/core_s30/mods/mod_script_natives.cpp`

Returns the type of the value at a /-separated path: object, array, string, int, float, bool or null; wrong type or missing path gives null as text.

```squirrel
string kind = ModJson_Type( FLOWSTATE_MOD_ID, doc, "a" )
```
