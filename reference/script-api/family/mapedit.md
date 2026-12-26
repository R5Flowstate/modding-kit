# S30 script API reference

## Family: mapedit (7 entries)

<a id="MapEdit_ActivePakCount"></a>
### MapEdit_ActivePakCount

```
int MapEdit_ActivePakCount(  )
```
- kind native; VM SERVER, CLIENT; family mapedit; source `src/core_s30/platform/natives_mapedit.cpp`
- Number of extra map paks tracked this level.

<a id="MapEdit_MapPakStatus"></a>
### MapEdit_MapPakStatus

```
int MapEdit_MapPakStatus( string mapName )
```
- kind native; VM SERVER, CLIENT; family mapedit; source `src/core_s30/platform/natives_mapedit.cpp`
- Extra map pak state: -1 unknown/failed, 0 pending, 1 loaded.

<a id="MapEdit_ModelCenter"></a>
### MapEdit_ModelCenter

```
vector MapEdit_ModelCenter( asset model )
```
- kind native; VM SERVER; family mapedit; source `src/slop/mapedit/server/mapedit_models.cpp`
- Studio model bounds centre in model space, zero when unknown.

<a id="MapEdit_ModelCollision"></a>
### MapEdit_ModelCollision

```
int MapEdit_ModelCollision( asset model )
```
- kind native; VM SERVER; family mapedit; source `src/slop/mapedit/server/mapedit_models.cpp`
- 1 when the model's studio data has collision, 0 when it has none, -1 when unknown.

<a id="MapEdit_ModelSize"></a>
### MapEdit_ModelSize

```
vector MapEdit_ModelSize( asset model )
```
- kind native; VM SERVER; family mapedit; source `src/slop/mapedit/server/mapedit_models.cpp`
- Studio model bounds size, zero when unknown.

<a id="MapEdit_PrecacheModel"></a>
### MapEdit_PrecacheModel

```
bool MapEdit_PrecacheModel( asset model )
```
- kind native; VM SERVER; family mapedit; source `src/slop/mapedit/server/mapedit_paks.cpp`
- Precache a model after level load (extra map packs).

<a id="MapEdit_RequestMapPak"></a>
### MapEdit_RequestMapPak

```
bool MapEdit_RequestMapPak( string mapName )
```
- kind native; VM SERVER, CLIENT; family mapedit; source `src/core_s30/platform/natives_mapedit.cpp`
- Load another map's server pak for the map editor. Returns false when rejected.
