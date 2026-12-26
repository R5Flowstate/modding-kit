# S30 script API reference

## Family: sdkregisternetvarcallback (5 entries)

<a id="SDKRegisterNetVarCallback_bool"></a>
### SDKRegisterNetVarCallback_bool

```
void SDKRegisterNetVarCallback_bool( string varName, void functionref(entity, bool, bool, bool) callback )
```
- kind native; VM CLIENT, UI; family sdkregisternetvarcallback; source `src/game/client/scriptnetdata_client.cpp`
- Register overflow callback for bool var

<a id="SDKRegisterNetVarCallback_ent"></a>
### SDKRegisterNetVarCallback_ent

```
void SDKRegisterNetVarCallback_ent( string varName, void functionref(entity, entity, entity, bool) callback )
```
- kind native; VM CLIENT, UI; family sdkregisternetvarcallback; source `src/game/client/scriptnetdata_client.cpp`
- Register overflow callback for entity var

<a id="SDKRegisterNetVarCallback_float"></a>
### SDKRegisterNetVarCallback_float

```
void SDKRegisterNetVarCallback_float( string varName, void functionref(entity, float, float, bool) callback )
```
- kind native; VM CLIENT, UI; family sdkregisternetvarcallback; source `src/game/client/scriptnetdata_client.cpp`
- Register overflow callback for float var

<a id="SDKRegisterNetVarCallback_int"></a>
### SDKRegisterNetVarCallback_int

```
void SDKRegisterNetVarCallback_int( string varName, void functionref(entity, int, int, bool) callback )
```
- kind native; VM CLIENT, UI; family sdkregisternetvarcallback; source `src/game/client/scriptnetdata_client.cpp`
- Register overflow callback for int var

<a id="SDKRegisterNetVarCallback_time"></a>
### SDKRegisterNetVarCallback_time

```
void SDKRegisterNetVarCallback_time( string varName, void functionref(entity, float, float, bool) callback )
```
- kind native; VM CLIENT, UI; family sdkregisternetvarcallback; source `src/game/client/scriptnetdata_client.cpp`
- Register overflow callback for time var
