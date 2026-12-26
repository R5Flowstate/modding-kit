# S30 script API reference

## Family: registernetworkedvariablechangecallback (5 entries)

<a id="RegisterNetworkedVariableChangeCallback_bool"></a>
### RegisterNetworkedVariableChangeCallback_bool

```
void RegisterNetworkedVariableChangeCallback_bool( string varName, void functionref(entity, bool, bool, bool) callback )
```
- kind native; VM UI; family registernetworkedvariablechangecallback; source `src/game/client/scriptnetdata_client.cpp`
- Registers a callback for bool netvar changes

<a id="RegisterNetworkedVariableChangeCallback_ent"></a>
### RegisterNetworkedVariableChangeCallback_ent

```
void RegisterNetworkedVariableChangeCallback_ent( string varName, void functionref(entity, entity, entity, bool) callback )
```
- kind native; VM UI; family registernetworkedvariablechangecallback; source `src/game/client/scriptnetdata_client.cpp`
- Registers a callback for entity netvar changes

<a id="RegisterNetworkedVariableChangeCallback_float"></a>
### RegisterNetworkedVariableChangeCallback_float

```
void RegisterNetworkedVariableChangeCallback_float( string varName, void functionref(entity, float, float, bool) callback )
```
- kind native; VM UI; family registernetworkedvariablechangecallback; source `src/game/client/scriptnetdata_client.cpp`
- Registers a callback for float netvar changes

<a id="RegisterNetworkedVariableChangeCallback_int"></a>
### RegisterNetworkedVariableChangeCallback_int

```
void RegisterNetworkedVariableChangeCallback_int( string varName, void functionref(entity, int, int, bool) callback )
```
- kind native; VM UI; family registernetworkedvariablechangecallback; source `src/game/client/scriptnetdata_client.cpp`
- Registers a callback for int netvar changes

<a id="RegisterNetworkedVariableChangeCallback_time"></a>
### RegisterNetworkedVariableChangeCallback_time

```
void RegisterNetworkedVariableChangeCallback_time( string varName, void functionref(entity, float, float, bool) callback )
```
- kind native; VM UI; family registernetworkedvariablechangecallback; source `src/game/client/scriptnetdata_client.cpp`
- Registers a callback for time netvar changes
