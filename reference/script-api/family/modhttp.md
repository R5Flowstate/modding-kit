# S30 script API reference

## Family: ModHttp (6 entries)

<a id="ModHttp_Body"></a>
### ModHttp_Body

```
string ModHttp_Body( string id, int requestId )
```
- kind native; VM SERVER, CLIENT, UI; family ModHttp; source `src/core_s30/mods/mod_script_natives.cpp`

Returns the response body for a finished request; empty when pending or failed.

```squirrel
string body = ModHttp_Body( FLOWSTATE_MOD_ID, req )
```

<a id="ModHttp_Free"></a>
### ModHttp_Free

```
void ModHttp_Free( string id, int requestId )
```
- kind native; VM SERVER, CLIENT, UI; family ModHttp; source `src/core_s30/mods/mod_script_natives.cpp`

Releases a request result; results are also dropped when the VM ends.

```squirrel
ModHttp_Free( FLOWSTATE_MOD_ID, req )
```

<a id="ModHttp_Get"></a>
### ModHttp_Get

```
int ModHttp_Get( string id, string url, void functionref( int, string ) callback, float timeout = 15.0 )
```
- kind script; VM SERVER, CLIENT, UI; family ModHttp; source `scripts/vscripts/sh_mod_api.gnut`

Threaded GET helper: calls callback( status, body ) with 0 and empty on failure or timeout, and returns the request id or 0 on refused arguments. Never raises a server script error.

```squirrel
void function OnBody( int status, string body )
{
	printt( "status=" + string( status ) )
}

ModHttp_Get( FLOWSTATE_MOD_ID, "https://api.example.com/score", OnBody, 10.0 )
```

<a id="ModHttp_Post"></a>
### ModHttp_Post

```
int ModHttp_Post( string id, string url, string body, void functionref( int, string ) callback, float timeout = 15.0 )
```
- kind script; VM SERVER, CLIENT, UI; family ModHttp; source `scripts/vscripts/sh_mod_api.gnut`

Threaded POST helper with the same timeout and failure rules as ModHttp_Get; body is the request body, callback receives status and response text.

```squirrel
void function OnBody( int status, string body )
{
	printt( string( status ) )
}

ModHttp_Post( FLOWSTATE_MOD_ID, "https://api.example.com/score", "{\"v\":1}", OnBody )
```

<a id="ModHttp_Request"></a>
### ModHttp_Request

```
int ModHttp_Request( string id, string method, string url, string body, string headers )
```
- kind native; VM SERVER, CLIENT, UI; family ModHttp; source `src/core_s30/mods/mod_script_natives.cpp`

Starts an outbound HTTPS request to a host listed in mod.vdf HttpHosts. Returns a request id, or 0 when refused. Headers are one Name: value per line. Limits: 8 in flight and 30 per minute per mod.

```squirrel
int req = ModHttp_Request( FLOWSTATE_MOD_ID, "GET", "https://api.example.com/score", "", "" )
```

<a id="ModHttp_Status"></a>
### ModHttp_Status

```
int ModHttp_Status( string id, int requestId )
```
- kind native; VM SERVER, CLIENT, UI; family ModHttp; source `src/core_s30/mods/mod_script_natives.cpp`

Returns -1 while the request is pending, 0 on transport failure, else the HTTP status code.

```squirrel
int status = ModHttp_Status( FLOWSTATE_MOD_ID, req )
```
