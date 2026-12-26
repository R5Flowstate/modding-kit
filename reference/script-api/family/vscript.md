# S30 script API reference

## Family: vscript (32 entries)

<a id="BanPlayerById"></a>
### BanPlayerById

```
void BanPlayerById( string id, string reason )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Bans a player from the server by handle or user id

<a id="BanPlayerByName"></a>
### BanPlayerByName

```
void BanPlayerByName( string name, string reason )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Bans a player from the server by name

<a id="BroadcastChatBuilder"></a>
### BroadcastChatBuilder

```
void BroadcastChatBuilder( array segments )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Broadcasts a styled chat message to all clients. Optional trailing bool adminMsg (default false) bypasses the recipient's chat filters.

<a id="BroadcastServerTextMessage"></a>
### BroadcastServerTextMessage

```
void BroadcastServerTextMessage( string prefix, string message, bool adminMsg )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Broadcasts a chatmessage to all clients

<a id="ClearBoxes"></a>
### ClearBoxes

```
void ClearBoxes(  )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Clear all debug overlays and boxes

<a id="CreateBox"></a>
### CreateBox

```
void CreateBox( vector origin, vector angles, vector mins, vector maxs, vector color, float alpha )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Create a permanent box for map making

<a id="CreateFakePlayer"></a>
### CreateFakePlayer

```
int CreateFakePlayer( string name, int team )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Creates a fake player and returns the edict index (-1 on failure). Use GetPlayerArray() to get entity.

<a id="DebugDrawCapsule"></a>
### DebugDrawCapsule

```
void DebugDrawCapsule( vector start, vector end, float radius, vector color, float alpha, bool drawThroughWorld, float duration )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Draw a debug overlay capsule

<a id="DebugDrawSolidBox"></a>
### DebugDrawSolidBox

```
void DebugDrawSolidBox( vector origin, vector mins, vector maxs, vector color, float alpha, bool drawThroughWorld, float duration )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Draw a debug overlay solid box

<a id="DebugDrawSolidSphere"></a>
### DebugDrawSolidSphere

```
void DebugDrawSolidSphere( vector origin, float radius, int theta, int phi, vector color, float alpha, bool drawThroughWorld, float duration )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Draw a debug overlay solid sphere

<a id="DebugDrawSweptBox"></a>
### DebugDrawSweptBox

```
void DebugDrawSweptBox( vector start, vector end, vector mins, vector maxs, vector angles, vector color, float alpha, bool drawThroughWorld, float duration )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Draw a debug overlay swept box

<a id="DebugDrawTriangle"></a>
### DebugDrawTriangle

```
void DebugDrawTriangle( vector p1, vector p2, vector p3, vector color, float alpha, bool drawThroughWorld, float duration )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Draw a debug overlay triangle

<a id="FS_StatsIngest"></a>
### FS_StatsIngest

```
bool FS_StatsIngest( string body )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Queue a 1v1 stats ingest POST. URL and host key come from convars. Returns true if queued

<a id="GetBreachGlassInSphere"></a>
### GetBreachGlassInSphere

```
array<entity> GetBreachGlassInSphere( vector pos, float radius, int realm = -1 )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Returns breachable glass panes and dynamic breachable glass whose center is within radius of pos, nearest first (max 64); realm -1 = any

<a id="GetGlobalNonRewindNetBool"></a>
### GetGlobalNonRewindNetBool

```
bool GetGlobalNonRewindNetBool( string name )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Gets a global non-rewind bool

<a id="GetGlobalNonRewindNetEnt"></a>
### GetGlobalNonRewindNetEnt

```
entity ornull GetGlobalNonRewindNetEnt( string name )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Gets a global non-rewind entity

<a id="GetGlobalNonRewindNetFloat"></a>
### GetGlobalNonRewindNetFloat

```
float GetGlobalNonRewindNetFloat( string name )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Gets a global non-rewind float

<a id="GetGlobalNonRewindNetInt"></a>
### GetGlobalNonRewindNetInt

```
int GetGlobalNonRewindNetInt( string name )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Gets a global non-rewind int

<a id="GetGlobalNonRewindNetTime"></a>
### GetGlobalNonRewindNetTime

```
float GetGlobalNonRewindNetTime( string name )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Gets a global non-rewind time

<a id="GetNumFakeClients"></a>
### GetNumFakeClients

```
int GetNumFakeClients(  )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Gets the number of bot players on the server

<a id="GetNumHumanPlayers"></a>
### GetNumHumanPlayers

```
int GetNumHumanPlayers(  )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Gets the number of human players on the server

<a id="GetSessionID"></a>
### GetSessionID

```
string GetSessionID(  )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Gets our current session ID

<a id="KickPlayerById"></a>
### KickPlayerById

```
void KickPlayerById( string id, string reason )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Kicks a player from the server by handle or user id

<a id="KickPlayerByName"></a>
### KickPlayerByName

```
void KickPlayerByName( string name, string reason )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Kicks a player from the server by name

<a id="SaveRecordedAnimation"></a>
### SaveRecordedAnimation

```
void SaveRecordedAnimation( var recordedAnim, string fileName )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Saves an anim_recording asset to be used by bakery. (dev only)

<a id="SetAutoReloadState"></a>
### SetAutoReloadState

```
void SetAutoReloadState( bool canAutoReload )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Set whether we can auto-reload the server

<a id="SetGlobalNonRewindNetBool"></a>
### SetGlobalNonRewindNetBool

```
void SetGlobalNonRewindNetBool( string name, bool value )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Sets a global non-rewind bool

<a id="SetGlobalNonRewindNetEnt"></a>
### SetGlobalNonRewindNetEnt

```
void SetGlobalNonRewindNetEnt( string name, entity ent )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Sets a global non-rewind entity

<a id="SetGlobalNonRewindNetFloat"></a>
### SetGlobalNonRewindNetFloat

```
void SetGlobalNonRewindNetFloat( string name, float value )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Sets a global non-rewind float

<a id="SetGlobalNonRewindNetInt"></a>
### SetGlobalNonRewindNetInt

```
void SetGlobalNonRewindNetInt( string name, int value )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Sets a global non-rewind int

<a id="SetGlobalNonRewindNetTime"></a>
### SetGlobalNonRewindNetTime

```
void SetGlobalNonRewindNetTime( string name, float value )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Sets a global non-rewind time

<a id="UnbanPlayer"></a>
### UnbanPlayer

```
void UnbanPlayer( string handle )
```
- kind native; VM SERVER; family vscript; source `src/game/server/vscript_server.cpp`
- Unbans a player from the server by user id or ip address
