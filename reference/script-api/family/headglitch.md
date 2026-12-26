# S30 script API reference

## Family: headglitch (12 entries)

<a id="HeadGlitch_GetEpisodeCount"></a>
### HeadGlitch_GetEpisodeCount

```
int HeadGlitch_GetEpisodeCount( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Number of scoring head-glitch episodes a player has completed

<a id="HeadGlitch_GetExposure"></a>
### HeadGlitch_GetExposure

```
float HeadGlitch_GetExposure( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Fraction of a player's silhouette their current target can see; 1.0 when not glitching

<a id="HeadGlitch_GetFlagCount"></a>
### HeadGlitch_GetFlagCount

```
int HeadGlitch_GetFlagCount( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Number of times a player has crossed the flag threshold this session

<a id="HeadGlitch_GetHoldTime"></a>
### HeadGlitch_GetHoldTime

```
float HeadGlitch_GetHoldTime( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Seconds a player has held the current head-glitch pose, 0 when not in one

<a id="HeadGlitch_GetPeakScore"></a>
### HeadGlitch_GetPeakScore

```
float HeadGlitch_GetPeakScore( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Highest head-glitch score a player has reached since their last reset

<a id="HeadGlitch_GetScore"></a>
### HeadGlitch_GetScore

```
float HeadGlitch_GetScore( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Accumulated head-glitch abuse score for a player

<a id="HeadGlitch_GetTotalTime"></a>
### HeadGlitch_GetTotalTime

```
float HeadGlitch_GetTotalTime( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Total seconds a player has spent in scoring head-glitch episodes

<a id="HeadGlitch_IsActive"></a>
### HeadGlitch_IsActive

```
bool HeadGlitch_IsActive( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- True while a player is standing in head-glitch geometry right now

<a id="HeadGlitch_IsEnabled"></a>
### HeadGlitch_IsEnabled

```
bool HeadGlitch_IsEnabled(  )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- True when head-glitch detection is armed for this gamemode

<a id="HeadGlitch_IsFlagged"></a>
### HeadGlitch_IsFlagged

```
bool HeadGlitch_IsFlagged( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- True once a player's score crossed bridge_headglitch_flag

<a id="HeadGlitch_Reset"></a>
### HeadGlitch_Reset

```
void HeadGlitch_Reset( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Clears a player's head-glitch score, flag and session tally

<a id="HeadGlitch_ResetScore"></a>
### HeadGlitch_ResetScore

```
void HeadGlitch_ResetScore( entity player )
```
- kind native; VM SERVER; family headglitch; source `src/game/server/vscript_server_natives.cpp`
- Ends the live pose and clears the score and flag, keeping the session tally
