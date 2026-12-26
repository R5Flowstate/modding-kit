# S30 script API reference

## Family: navmesh (9 entries)

<a id="NavMesh_FindUnboundPath"></a>
### NavMesh_FindUnboundPath

```
array<vector> NavMesh_FindUnboundPath( vector startPos, vector endPos )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Finds a NavMesh waypoint path between two positions; empty when unreachable

<a id="NavMesh_GetClosestPoint"></a>
### NavMesh_GetClosestPoint

```
vector NavMesh_GetClosestPoint( vector point )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Finds the closest NavMesh position to a point, or returns the point if none is found

<a id="NavMesh_GetClosestPoints"></a>
### NavMesh_GetClosestPoints

```
array<vector> NavMesh_GetClosestPoints( vector origin, int numPoints )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Gets the closest NavMesh positions near a point

<a id="NavMesh_GetNearestPos"></a>
### NavMesh_GetNearestPos

```
vector ornull NavMesh_GetNearestPos( vector searchPoint, int hullType )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Finds the nearest position to the provided point on the hull's NavMesh using the hull's bounds as extents

<a id="NavMesh_GetNearestPosInBounds"></a>
### NavMesh_GetNearestPosInBounds

```
vector ornull NavMesh_GetNearestPosInBounds( vector searchPoint, vector halfExtents, int hullType )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Finds the nearest position to the provided point on the hull's NavMesh using provided bounds as extents

<a id="NavMesh_GetPointsInDifferentElevations"></a>
### NavMesh_GetPointsInDifferentElevations

```
array<vector> NavMesh_GetPointsInDifferentElevations( vector point )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Gets one NavMesh point per distinct elevation under a point

<a id="NavMesh_HasHarmfulAreaWithinDistance"></a>
### NavMesh_HasHarmfulAreaWithinDistance

```
bool NavMesh_HasHarmfulAreaWithinDistance( vector point, float distance )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Returns whether a harmful NavMesh area is within distance of a point

<a id="NavMesh_SearchForOpenAreas"></a>
### NavMesh_SearchForOpenAreas

```
array<vector> NavMesh_SearchForOpenAreas( int hullType, float idealTileArea, float minTileSize, float minSurroundingArea, float maxSurroundingArea, float maxPathCost, int minNumAdjacentTiles )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Finds open NavMesh positions matching area and adjacency criteria

<a id="NavMesh_TraceVerticalLine_PolyCount"></a>
### NavMesh_TraceVerticalLine_PolyCount

```
int NavMesh_TraceVerticalLine_PolyCount( vector point )
```
- kind native; VM SERVER; family navmesh; source `src/game/server/vscript_server.cpp`
- Counts NavMesh polygons stacked under a point
