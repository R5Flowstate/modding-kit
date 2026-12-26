# S30 script API reference

## Family: cmdrec (6 entries)

<a id="CmdRec_Free"></a>
### CmdRec_Free

```
void CmdRec_Free( int recordingId )
```
- kind native; VM SERVER; family cmdrec; source `src/game/server/cmd_recorder.cpp`
- Free a recorded input stream and stop any bot playing it.

<a id="CmdRec_GetCount"></a>
### CmdRec_GetCount

```
int CmdRec_GetCount( int recordingId )
```
- kind native; VM SERVER; family cmdrec; source `src/game/server/cmd_recorder.cpp`
- Number of commands in a recorded input stream.

<a id="CmdRec_GetDuration"></a>
### CmdRec_GetDuration

```
float CmdRec_GetDuration( int recordingId )
```
- kind native; VM SERVER; family cmdrec; source `src/game/server/cmd_recorder.cpp`
- Duration in seconds of a recorded input stream.

<a id="CmdRec_GetStartAngles"></a>
### CmdRec_GetStartAngles

```
vector CmdRec_GetStartAngles( int recordingId )
```
- kind native; VM SERVER; family cmdrec; source `src/game/server/cmd_recorder.cpp`
- Eye angles the recording started at.

<a id="CmdRec_GetStartOrigin"></a>
### CmdRec_GetStartOrigin

```
vector CmdRec_GetStartOrigin( int recordingId )
```
- kind native; VM SERVER; family cmdrec; source `src/game/server/cmd_recorder.cpp`
- World origin the recording started at.

<a id="CmdRec_LoadDemo"></a>
### CmdRec_LoadDemo

```
int CmdRec_LoadDemo( string demoName, int povId, float startSeconds, float endSeconds )
```
- kind native; VM SERVER; family cmdrec; source `src/game/server/cmd_recorder.cpp`
- Load one pov's recorded input from a server demo between two times (end <= start = to the end). Returns recording id or -1.
