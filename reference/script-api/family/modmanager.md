# S30 script API reference

## Family: modmanager (24 entries)

<a id="ModManager_CancelJob"></a>
### ModManager_CancelJob

```
void ModManager_CancelJob(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_ClearJob"></a>
### ModManager_ClearJob

```
void ModManager_ClearJob(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_DiscardStaged"></a>
### ModManager_DiscardStaged

```
void ModManager_DiscardStaged(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_EngineState"></a>
### ModManager_EngineState

```
string ModManager_EngineState( string id )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetCatalog"></a>
### ModManager_GetCatalog

```
array< string > ModManager_GetCatalog(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetError"></a>
### ModManager_GetError

```
string ModManager_GetError(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetErrorCode"></a>
### ModManager_GetErrorCode

```
string ModManager_GetErrorCode(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetErrorKind"></a>
### ModManager_GetErrorKind

```
string ModManager_GetErrorKind(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetInstalled"></a>
### ModManager_GetInstalled

```
array< string > ModManager_GetInstalled(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetJob"></a>
### ModManager_GetJob

```
array< string > ModManager_GetJob(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetPending"></a>
### ModManager_GetPending

```
string ModManager_GetPending(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetPendingOps"></a>
### ModManager_GetPendingOps

```
array< string > ModManager_GetPendingOps(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetProgress"></a>
### ModManager_GetProgress

```
string ModManager_GetProgress(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetStaged"></a>
### ModManager_GetStaged

```
string ModManager_GetStaged(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_GetState"></a>
### ModManager_GetState

```
string ModManager_GetState(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_IsCatalogLoaded"></a>
### ModManager_IsCatalogLoaded

```
bool ModManager_IsCatalogLoaded(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_IsConfirmOpen"></a>
### ModManager_IsConfirmOpen

```
bool ModManager_IsConfirmOpen(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_RefreshCatalog"></a>
### ModManager_RefreshCatalog

```
void ModManager_RefreshCatalog( bool force )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_RefreshInstalled"></a>
### ModManager_RefreshInstalled

```
void ModManager_RefreshInstalled(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_RequestApply"></a>
### ModManager_RequestApply

```
void ModManager_RequestApply(  )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_RequestPlan"></a>
### ModManager_RequestPlan

```
void ModManager_RequestPlan( array< string > roots )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_RequestUninstall"></a>
### ModManager_RequestUninstall

```
void ModManager_RequestUninstall( string id )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_StageEnabled"></a>
### ModManager_StageEnabled

```
void ModManager_StageEnabled( string id, bool enabled )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`

<a id="ModManager_StageOrder"></a>
### ModManager_StageOrder

```
void ModManager_StageOrder( array< string > ids )
```
- kind native; VM UI; family modmanager; source `src/core_s30/mods/mod_manager.cpp`
