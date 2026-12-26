# S30 script API reference

## Family: highlightcontext (15 entries)

<a id="HighlightContext_GetDrawFunc"></a>
### HighlightContext_GetDrawFunc

```
int HighlightContext_GetDrawFunc( int contextId )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Get draw function

<a id="HighlightContext_GetId"></a>
### HighlightContext_GetId

```
int HighlightContext_GetId( string name )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Get highlight context id by name

<a id="HighlightContext_GetInsideFunction"></a>
### HighlightContext_GetInsideFunction

```
int HighlightContext_GetInsideFunction( int contextId )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Get inside function

<a id="HighlightContext_GetOutlineFunction"></a>
### HighlightContext_GetOutlineFunction

```
int HighlightContext_GetOutlineFunction( int contextId )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Get outline function

<a id="HighlightContext_GetOutlineRadius"></a>
### HighlightContext_GetOutlineRadius

```
float HighlightContext_GetOutlineRadius( int contextId )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Get outline radius

<a id="HighlightContext_GetParam"></a>
### HighlightContext_GetParam

```
vector HighlightContext_GetParam( int contextId, int paramIndex )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Get highlight param

<a id="HighlightContext_IsAfterPostProcess"></a>
### HighlightContext_IsAfterPostProcess

```
bool HighlightContext_IsAfterPostProcess( int contextId )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Is after post process

<a id="HighlightContext_IsEntityVisible"></a>
### HighlightContext_IsEntityVisible

```
bool HighlightContext_IsEntityVisible( int contextId )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Is entity visible

<a id="HighlightContext_SetDrawFunc"></a>
### HighlightContext_SetDrawFunc

```
void HighlightContext_SetDrawFunc( int contextId, int drawFuncId )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Set draw function

<a id="HighlightContext_SetFarFadeDistance"></a>
### HighlightContext_SetFarFadeDistance

```
void HighlightContext_SetFarFadeDistance( int contextId, float distance )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Set far fade distance

<a id="HighlightContext_SetFlags"></a>
### HighlightContext_SetFlags

```
void HighlightContext_SetFlags( int contextId, int flags )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Set flags

<a id="HighlightContext_SetFocusedColor"></a>
### HighlightContext_SetFocusedColor

```
void HighlightContext_SetFocusedColor( int contextId, vector color )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Set focused color

<a id="HighlightContext_SetNearFadeDistance"></a>
### HighlightContext_SetNearFadeDistance

```
void HighlightContext_SetNearFadeDistance( int contextId, float distance )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Set near fade distance

<a id="HighlightContext_SetParam"></a>
### HighlightContext_SetParam

```
void HighlightContext_SetParam( int contextId, int paramIndex, vector value )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Set highlight param

<a id="HighlightContext_SetRadius"></a>
### HighlightContext_SetRadius

```
void HighlightContext_SetRadius( int contextId, float radius )
```
- kind native; VM SERVER; family highlightcontext; source `src/game/server/vscript_server.cpp`
- Set outline radius
