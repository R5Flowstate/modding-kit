# S30 script API reference

## Family: natives_core (8 entries)

<a id="ClearChatMutes"></a>
### ClearChatMutes

```
void ClearChatMutes(  )
```
- kind native; VM CLIENT; family natives_core; source `src/core_s30/platform/natives_core.cpp`

<a id="GetConnectionPingMs"></a>
### GetConnectionPingMs

```
int GetConnectionPingMs(  )
```
- kind native; VM UI; family natives_core; source `src/core_s30/platform/natives_core.cpp`

<a id="GetInstalledMods"></a>
### GetInstalledMods

```
array< string > GetInstalledMods(  )
```
- kind native; VM SERVER, CLIENT, UI; family natives_core; source `src/core_s30/platform/natives_core.cpp`
- Returns each installed mod as one '\|' delimited record: id\|name\|version\|author\|realm\|state\|enabled\|hasScripts\|order

<a id="GetModItemFlavors"></a>
### GetModItemFlavors

```
array< string > GetModItemFlavors( string root )
```
- kind native; VM SERVER, CLIENT, UI; family natives_core; source `src/core_s30/platform/natives_core.cpp`
- '<settings asset path>\|<unique id>' for each item flavor enabled mods add to a base_itemflavors root, in mod load order

<a id="GetPlatformIdentityState"></a>
### GetPlatformIdentityState

```
int GetPlatformIdentityState(  )
```
- kind native; VM UI; family natives_core; source `src/core_s30/platform/natives_core.cpp`

<a id="IsChatMutedSlot"></a>
### IsChatMutedSlot

```
bool IsChatMutedSlot( int slot )
```
- kind native; VM CLIENT; family natives_core; source `src/core_s30/platform/natives_core.cpp`

<a id="SdkLog"></a>
### SdkLog

```
void SdkLog( string text )
```
- kind native; VM CLIENT, UI; family natives_core; source `src/core_s30/platform/natives_core.cpp`

<a id="SetChatMutedSlot"></a>
### SetChatMutedSlot

```
void SetChatMutedSlot( int slot, bool muted )
```
- kind native; VM CLIENT; family natives_core; source `src/core_s30/platform/natives_core.cpp`
