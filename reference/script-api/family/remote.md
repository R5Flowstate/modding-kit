# S30 script API reference

## Family: remote (5 entries)

<a id="Remote_BeginRegisteringServerFunctions"></a>
### Remote_BeginRegisteringServerFunctions

```
void Remote_BeginRegisteringServerFunctions(  )
```
- kind native; VM SERVER; family remote; source `src/game/server/vscript_remotefunctions_sdk.cpp`
- Begin remote server function registration phase

<a id="Remote_EndRegisteringServerFunctions"></a>
### Remote_EndRegisteringServerFunctions

```
void Remote_EndRegisteringServerFunctions(  )
```
- kind native; VM SERVER; family remote; source `src/game/server/vscript_remotefunctions_sdk.cpp`
- End remote server function registration phase

<a id="Remote_RegisterServerFunction"></a>
### Remote_RegisterServerFunction

```
void Remote_RegisterServerFunction( string functionName, ... )
```
- kind native; VM SERVER; family remote; source `src/game/server/vscript_remotefunctions_sdk.cpp`
- Register a function the client can invoke on the server. Args: functionName, [type, min, max, ...]

<a id="Remote_ServerCallFunction"></a>
### Remote_ServerCallFunction

```
void Remote_ServerCallFunction( string functionName, ... )
```
- kind native; VM SERVER; family remote; source `src/game/server/vscript_remotefunctions_sdk.cpp`
- Call a registered server function with arguments

<a id="Remote_ServerCallFunctionAllowed"></a>
### Remote_ServerCallFunctionAllowed

```
bool Remote_ServerCallFunctionAllowed(  )
```
- kind native; VM SERVER; family remote; source `src/game/server/vscript_remotefunctions_sdk.cpp`
- Returns true if remote server function calls are allowed
