# S30 script API reference

## Family: demo (64 entries)

<a id="Demo_AddBookmark"></a>
### Demo_AddBookmark

```
bool Demo_AddBookmark(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_CamKeyAdd"></a>
### Demo_CamKeyAdd

```
bool Demo_CamKeyAdd(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_CamKeyClear"></a>
### Demo_CamKeyClear

```
void Demo_CamKeyClear(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_CamKeyGoto"></a>
### Demo_CamKeyGoto

```
bool Demo_CamKeyGoto( int index )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_CamKeyRemove"></a>
### Demo_CamKeyRemove

```
bool Demo_CamKeyRemove( int index )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_CamKeyStep"></a>
### Demo_CamKeyStep

```
bool Demo_CamKeyStep( int dir )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_DeleteFile"></a>
### Demo_DeleteFile

```
bool Demo_DeleteFile( string name )
```
- kind native; VM UI; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetCamDof"></a>
### Demo_GetCamDof

```
float Demo_GetCamDof(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetCamDofRange"></a>
### Demo_GetCamDofRange

```
float Demo_GetCamDofRange(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetCamera"></a>
### Demo_GetCamera

```
int Demo_GetCamera(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetCamFov"></a>
### Demo_GetCamFov

```
float Demo_GetCamFov(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetCamKeyAtNow"></a>
### Demo_GetCamKeyAtNow

```
int Demo_GetCamKeyAtNow(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetCamKeyData"></a>
### Demo_GetCamKeyData

```
array< float > Demo_GetCamKeyData(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetCamKeyTimes"></a>
### Demo_GetCamKeyTimes

```
array< float > Demo_GetCamKeyTimes(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetCamRoll"></a>
### Demo_GetCamRoll

```
float Demo_GetCamRoll(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetDuration"></a>
### Demo_GetDuration

```
float Demo_GetDuration(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetEventRecords"></a>
### Demo_GetEventRecords

```
array< string > Demo_GetEventRecords(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetEventsJson"></a>
### Demo_GetEventsJson

```
array< string > Demo_GetEventsJson(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetFileMetaJson"></a>
### Demo_GetFileMetaJson

```
string Demo_GetFileMetaJson( string name )
```
- kind native; VM UI; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetFileSummary"></a>
### Demo_GetFileSummary

```
string Demo_GetFileSummary( string name )
```
- kind native; VM UI; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetHud"></a>
### Demo_GetHud

```
int Demo_GetHud(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetInputsAt"></a>
### Demo_GetInputsAt

```
string Demo_GetInputsAt( int povId, float seconds )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetMetaJson"></a>
### Demo_GetMetaJson

```
string Demo_GetMetaJson(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetPov"></a>
### Demo_GetPov

```
int Demo_GetPov(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetPovCount"></a>
### Demo_GetPovCount

```
int Demo_GetPovCount(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetPovName"></a>
### Demo_GetPovName

```
string Demo_GetPovName( int povId )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetTime"></a>
### Demo_GetTime

```
float Demo_GetTime(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetTimescale"></a>
### Demo_GetTimescale

```
float Demo_GetTimescale(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_GetView"></a>
### Demo_GetView

```
int Demo_GetView(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_InputDiag"></a>
### Demo_InputDiag

```
bool Demo_InputDiag(  )
```
- kind native; VM CLIENT, UI; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_IsCamFollow"></a>
### Demo_IsCamFollow

```
bool Demo_IsCamFollow(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_IsCamPathPlaying"></a>
### Demo_IsCamPathPlaying

```
bool Demo_IsCamPathPlaying(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_IsFreecam"></a>
### Demo_IsFreecam

```
bool Demo_IsFreecam(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_IsPaused"></a>
### Demo_IsPaused

```
bool Demo_IsPaused(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_IsPlaying"></a>
### Demo_IsPlaying

```
bool Demo_IsPlaying(  )
```
- kind native; VM CLIENT, UI; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_IsRecording"></a>
### Demo_IsRecording

```
bool Demo_IsRecording(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_IsSeeking"></a>
### Demo_IsSeeking

```
bool Demo_IsSeeking(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_ListFiles"></a>
### Demo_ListFiles

```
array< string > Demo_ListFiles(  )
```
- kind native; VM UI; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_OverlayStarted"></a>
### Demo_OverlayStarted

```
void Demo_OverlayStarted(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_Pause"></a>
### Demo_Pause

```
void Demo_Pause( bool paused )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_Play"></a>
### Demo_Play

```
void Demo_Play( string name )
```
- kind native; VM UI; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_PlayPov"></a>
### Demo_PlayPov

```
void Demo_PlayPov( string name, int povId )
```
- kind native; VM UI; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_RecordEvent"></a>
### Demo_RecordEvent

```
bool Demo_RecordEvent( string type, string attacker, string victim, string weapon, float damage )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SaveClip"></a>
### Demo_SaveClip

```
string Demo_SaveClip( float startSeconds, float endSeconds )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_Seek"></a>
### Demo_Seek

```
void Demo_Seek( float seconds )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_ServerEnabled"></a>
### Demo_ServerEnabled

```
bool Demo_ServerEnabled(  )
```
- kind native; VM SERVER; family demo; source `src/game/server/demo_natives_sv.cpp`
- True when sv_demo_record allows match recordings

<a id="Demo_ServerEvent"></a>
### Demo_ServerEvent

```
bool Demo_ServerEvent( string matchId, string type, entity ornull attacker, entity ornull victim, string weapon, float damage )
```
- kind native; VM SERVER; family demo; source `src/game/server/demo_natives_sv.cpp`
- Add a timeline event (kill, knock, damage, round_start, round_end) to a match recording

<a id="Demo_ServerIsRecording"></a>
### Demo_ServerIsRecording

```
bool Demo_ServerIsRecording( string matchId )
```
- kind native; VM SERVER; family demo; source `src/game/server/demo_natives_sv.cpp`
- True while the match is being recorded

<a id="Demo_ServerStart"></a>
### Demo_ServerStart

```
bool Demo_ServerStart( string matchId, array<entity> povPlayers )
```
- kind native; VM SERVER; family demo; source `src/game/server/demo_natives_sv.cpp`
- Start recording a match; one pov per player. False when sv_demo_record is 0 or a pov cannot be recorded

<a id="Demo_ServerStop"></a>
### Demo_ServerStop

```
bool Demo_ServerStop( string matchId, entity ornull winner, string reason )
```
- kind native; VM SERVER; family demo; source `src/game/server/demo_natives_sv.cpp`
- Finish a match recording with its winner and a reason token

<a id="Demo_SetCamDof"></a>
### Demo_SetCamDof

```
void Demo_SetCamDof( float focus, float range )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetCamera"></a>
### Demo_SetCamera

```
bool Demo_SetCamera( int mode )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetCamFov"></a>
### Demo_SetCamFov

```
void Demo_SetCamFov( float degrees )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetCamPathPlaying"></a>
### Demo_SetCamPathPlaying

```
bool Demo_SetCamPathPlaying( bool on )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetCamRoll"></a>
### Demo_SetCamRoll

```
void Demo_SetCamRoll( float degrees )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetFreecam"></a>
### Demo_SetFreecam

```
void Demo_SetFreecam( bool on )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetHud"></a>
### Demo_SetHud

```
void Demo_SetHud( int mode )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetMeta"></a>
### Demo_SetMeta

```
void Demo_SetMeta( string json )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetMouseLayer"></a>
### Demo_SetMouseLayer

```
void Demo_SetMouseLayer( bool on )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetPov"></a>
### Demo_SetPov

```
void Demo_SetPov( int povId )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetTimescale"></a>
### Demo_SetTimescale

```
void Demo_SetTimescale( float scale )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_SetView"></a>
### Demo_SetView

```
void Demo_SetView( int povId )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_Step"></a>
### Demo_Step

```
void Demo_Step(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`

<a id="Demo_Stop"></a>
### Demo_Stop

```
void Demo_Stop(  )
```
- kind native; VM CLIENT; family demo; source `src/core_s30/practice/demo_natives.cpp`
