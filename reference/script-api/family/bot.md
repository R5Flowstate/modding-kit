# S30 script API reference

## Family: bot (74 entries)

<a id="Bot_AddInteractCandidate"></a>
### Bot_AddInteractCandidate

```
void Bot_AddInteractCandidate( int kind, entity ent, vector navPos, vector aimPos )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Adds one interactable with the spot a bot stands on and the spot it looks at.

<a id="Bot_AddLootCandidate"></a>
### Bot_AddLootCandidate

```
void Bot_AddLootCandidate( entity loot, bool isBin )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Adds a ground item or a loot bin to the autoplayer loot candidates.

<a id="Bot_AddPoiCandidate"></a>
### Bot_AddPoiCandidate

```
void Bot_AddPoiCandidate( entity poi )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Adds an entity to the points of interest autoplayers track.

<a id="Bot_BeaconTried"></a>
### Bot_BeaconTried

```
bool Bot_BeaconTried( entity bot, vector pos )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- True when this bot already tried that respawn beacon.

<a id="Bot_ClearGoal"></a>
### Bot_ClearGoal

```
void Bot_ClearGoal( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Clears this autoplayer's script goal.

<a id="Bot_ClearInteractPool"></a>
### Bot_ClearInteractPool

```
void Bot_ClearInteractPool( int kind )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Forgets one kind of interactable before a refresh of that kind.

<a id="Bot_ClearLootPool"></a>
### Bot_ClearLootPool

```
void Bot_ClearLootPool(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Forgets the loot candidates autoplayers choose from.

<a id="Bot_ClearPoiPool"></a>
### Bot_ClearPoiPool

```
void Bot_ClearPoiPool(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Forgets the points of interest autoplayers track.

<a id="Bot_ClearTargetLoot"></a>
### Bot_ClearTargetLoot

```
void Bot_ClearTargetLoot( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Stops this autoplayer's current loot pickup.

<a id="Bot_ClearTasks"></a>
### Bot_ClearTasks

```
void Bot_ClearTasks( entity bot, bool triggerDone )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Drops the current objective and everything queued behind it.

<a id="Bot_DeleteTask"></a>
### Bot_DeleteTask

```
void Bot_DeleteTask( entity bot, int type )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Drops the running objective when it has this type.

<a id="Bot_EntitiesDidLoad"></a>
### Bot_EntitiesDidLoad

```
void Bot_EntitiesDidLoad(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- The level's entities exist: fill the item and point-of-interest caches.

<a id="Bot_FinishTaskKind"></a>
### Bot_FinishTaskKind

```
void Bot_FinishTaskKind( entity bot, string kind, bool success )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Ends the objective of this kind: the running one as done or failed, a queued one is cancelled.

<a id="Bot_GameStatePostmatch"></a>
### Bot_GameStatePostmatch

```
void Bot_GameStatePostmatch(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- The match went to postmatch: drop the cached entities.

<a id="Bot_GameStateWinnerDetermined"></a>
### Bot_GameStateWinnerDetermined

```
void Bot_GameStateWinnerDetermined(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- The match has a winner: stop generating objectives.

<a id="Bot_GetAgentDifficulty"></a>
### Bot_GetAgentDifficulty

```
float Bot_GetAgentDifficulty( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- This bot's own difficulty; -1 when the slot holds no autoplayer.

<a id="Bot_GetCurrentTaskType"></a>
### Bot_GetCurrentTaskType

```
int Bot_GetCurrentTaskType( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Type of the running secondary objective, -1 when none.

<a id="Bot_GetDifficulty"></a>
### Bot_GetDifficulty

```
float Bot_GetDifficulty(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Difficulty every autoplayer scales from.

<a id="Bot_GetGoalState"></a>
### Bot_GetGoalState

```
int Bot_GetGoalState( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- 0 none, 1 moving, 2 arrived, 3 failed.

<a id="Bot_GetMMRProfileName"></a>
### Bot_GetMMRProfileName

```
string Bot_GetMMRProfileName(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Name of the behaviour profile in use, "None" before one is picked.

<a id="Bot_GetMoveMode"></a>
### Bot_GetMoveMode

```
int Bot_GetMoveMode( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Move mode of the running objective, -1 when there is none.

<a id="Bot_GetPendingBannerPlayers"></a>
### Bot_GetPendingBannerPlayers

```
array<entity> Bot_GetPendingBannerPlayers(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Players whose banner death box spawned since the last call (AutoPlayer_RespawnDeathboxSpawned).

<a id="Bot_GetPendingJumpmasters"></a>
### Bot_GetPendingJumpmasters

```
array<entity> Bot_GetPendingJumpmasters(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Jumpmasters put in the drop ship since the last call (AutoPlayer_JumpmasterPutInPlane).

<a id="Bot_GetProfileSettings"></a>
### Bot_GetProfileSettings

```
table Bot_GetProfileSettings( string profileName )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- The setting keys a named profile writes, by the name the document uses; null when unknown.

<a id="Bot_GetSkillProfile"></a>
### Bot_GetSkillProfile

```
string Bot_GetSkillProfile( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Difficulty profile name of this autoplayer (bot, gamer, gfuel-enjoyer, ...); empty for other players.

<a id="Bot_GetTargetPos"></a>
### Bot_GetTargetPos

```
vector Bot_GetTargetPos( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Current target origin, or the zero vector if there is none.

<a id="Bot_GetTaskEventKind"></a>
### Bot_GetTaskEventKind

```
string Bot_GetTaskEventKind( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Kind of the objective that fired the last event.

<a id="Bot_GetTaskId"></a>
### Bot_GetTaskId

```
int Bot_GetTaskId( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Id of the objective that runs now (primary or secondary), 0 when none.

<a id="Bot_GetTaskKind"></a>
### Bot_GetTaskKind

```
string Bot_GetTaskKind( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Kind of the objective that runs now (primary or secondary), empty when none.

<a id="Bot_GetTaskPos"></a>
### Bot_GetTaskPos

```
vector Bot_GetTaskPos( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Position the running objective was pushed with.

<a id="Bot_GetTaskTypeCount"></a>
### Bot_GetTaskTypeCount

```
int Bot_GetTaskTypeCount( entity bot, int type )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Objectives of this type waiting in the queue.

<a id="Bot_GoTo"></a>
### Bot_GoTo

```
bool Bot_GoTo( entity bot, vector pos )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Sends an autoplayer to a world position; false if it cannot.

<a id="Bot_HoldButtons"></a>
### Bot_HoldButtons

```
void Bot_HoldButtons( entity bot, int buttons, float seconds )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Hold IN_ buttons for this many seconds (0 to 10). 0 cancels.

<a id="Bot_HoldCover"></a>
### Bot_HoldCover

```
void Bot_HoldCover( entity bot, float seconds )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Keep this autoplayer in its current cover at least this many seconds (0 to 10).

<a id="Bot_Interact_Confirm"></a>
### Bot_Interact_Confirm

```
void Bot_Interact_Confirm( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- The use landed: the game's own state for this entity says the bot got what it went for.

<a id="Bot_Interact_SetEligible"></a>
### Bot_Interact_SetEligible

```
void Bot_Interact_SetEligible( entity bot, int kind, bool eligible )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Whether the game lets this bot use an interactable of that kind: the script's veto.

<a id="Bot_Interact_SetNextRing"></a>
### Bot_Interact_SetNextRing

```
void Bot_Interact_SetNextRing( vector center, float radius )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- The ring the map closes toward; interactables outside it are not picked.

<a id="Bot_IsInCombat"></a>
### Bot_IsInCombat

```
bool Bot_IsInCombat( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- True while this autoplayer is engaged, reacting, or pursuing.

<a id="Bot_IsInCover"></a>
### Bot_IsInCover

```
bool Bot_IsInCover( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- True while this autoplayer holds a cover spot out of its target's sight.

<a id="Bot_LookAt"></a>
### Bot_LookAt

```
void Bot_LookAt( entity bot, vector pos, float seconds )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Look at a world point for this many seconds when not fighting. 0 cancels.

<a id="Bot_MarkBeacon"></a>
### Bot_MarkBeacon

```
void Bot_MarkBeacon( entity bot, vector pos )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Records a respawn beacon as tried by this bot, for the rest of the match.

<a id="Bot_NotifyDamaged"></a>
### Bot_NotifyDamaged

```
void Bot_NotifyDamaged( entity victim, entity attacker )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Tells the bot system this autoplayer was hurt by a player.

<a id="Bot_PopTask"></a>
### Bot_PopTask

```
int Bot_PopTask( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Resolves the task queue and returns the objective type that runs now, or -1.

<a id="Bot_PressButtons"></a>
### Bot_PressButtons

```
void Bot_PressButtons( entity bot, int buttons )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Press IN_ buttons on the next command.

<a id="Bot_PushInteractTask"></a>
### Bot_PushInteractTask

```
bool Bot_PushInteractTask( entity bot, string kind, int priority, int type, vector pos, float radius )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Pushes an interact objective (priority 1 to 2); false when the queue refused it.

<a id="Bot_PushTask"></a>
### Bot_PushTask

```
bool Bot_PushTask( entity bot, string kind, int priority, int type, vector pos, float radius, float timeThreshold )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Pushes an objective at this priority and type; false when it was refused.

<a id="Bot_ReloadDifficultyProfiles"></a>
### Bot_ReloadDifficultyProfiles

```
bool Bot_ReloadDifficultyProfiles(  )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Reads the profile document from disk again; false when it falls back to the built-in profiles.

<a id="Bot_SelectDifficultyProfile"></a>
### Bot_SelectDifficultyProfile

```
bool Bot_SelectDifficultyProfile( int index )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Applies the profile at this index of the valid profiles sorted by difficulty; false when out of range.

<a id="Bot_SetAbilitiesEnabled"></a>
### Bot_SetAbilitiesEnabled

```
void Bot_SetAbilitiesEnabled( entity bot, bool on )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- When false this autoplayer does not use its tactical or ultimate.

<a id="Bot_SetAbilityState"></a>
### Bot_SetAbilityState

```
void Bot_SetAbilityState( entity bot, string setFile, bool tacReady, bool ultReady, float shieldFrac, float healthFrac, bool safeZone, bool humanMateHurt )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Ability facts for an autoplayer: player setfile, tactical and ultimate charged, shield and health fractions, inside the safe zone, a human squadmate is hurt.

<a id="Bot_SetAgentDifficulty"></a>
### Bot_SetAgentDifficulty

```
bool Bot_SetAgentDifficulty( entity bot, float difficulty )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Gives one autoplayer its own difficulty and turns the other controllers off; false when it cannot.

<a id="Bot_SetArmed"></a>
### Bot_SetArmed

```
void Bot_SetArmed( entity bot, bool armed )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Whether this autoplayer holds a main weapon; unarmed it picks no target and does not fight.

<a id="Bot_SetAutoPlayer"></a>
### Bot_SetAutoPlayer

```
bool Bot_SetAutoPlayer( entity bot, bool on )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Marks a fake client as an autoplayer the server brain drives.

<a id="Bot_SetAverageMMR"></a>
### Bot_SetAverageMMR

```
void Bot_SetAverageMMR( float averageMMR )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Picks a behaviour profile for this average MMR from the document.

<a id="Bot_SetBehaviourProfiles"></a>
### Bot_SetBehaviourProfiles

```
bool Bot_SetBehaviourProfiles( string document )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Replaces the behaviour profile list with this document; false when it does not parse.

<a id="Bot_SetCombatEnabled"></a>
### Bot_SetCombatEnabled

```
void Bot_SetCombatEnabled( entity bot, bool on )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- When false this autoplayer does not pick or fight targets.

<a id="Bot_SetDifficulty"></a>
### Bot_SetDifficulty

```
void Bot_SetDifficulty( float difficulty )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Sets the difficulty every autoplayer scales from, 0.001 to 1.

<a id="Bot_SetGoal"></a>
### Bot_SetGoal

```
bool Bot_SetGoal( entity bot, vector pos, float arriveRadius, int flags )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Sends an autoplayer to a world position. flags: 1 sprint, 2 keep during combat, 4 direct, 8 crouch.

<a id="Bot_SetMoveMode"></a>
### Bot_SetMoveMode

```
void Bot_SetMoveMode( entity bot, int mode )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Move mode of the running objective: 0 aggressive, 1 defensive, 2 passive, 3 survival.

<a id="Bot_SetPlayerHealth"></a>
### Bot_SetPlayerHealth

```
void Bot_SetPlayerHealth( entity player, float healthFrac )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- A player's health fraction, for the autoplayer human pity timer.

<a id="Bot_SetPrimaryTask"></a>
### Bot_SetPrimaryTask

```
void Bot_SetPrimaryTask( entity bot, string kind, vector pos, float timeThreshold, bool allowSecondaries )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Installs the bot's own objective (empty kind removes it); a primary that refuses secondaries clears them.

<a id="Bot_SetRing"></a>
### Bot_SetRing

```
void Bot_SetRing( vector center, float radius )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- The current ring (center, radius): autoplayer squads without a goal rotate toward it.

<a id="Bot_SetRoam"></a>
### Bot_SetRoam

```
void Bot_SetRoam( entity bot, bool roam )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Whether this autoplayer roams when it has no goal (default true); false makes it stand still.

<a id="Bot_SetSkill"></a>
### Bot_SetSkill

```
void Bot_SetSkill( entity bot, float skill )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Sets an autoplayer's difficulty from 0 to 1 (aim spread, strafe and crouch profile).

<a id="Bot_SetSquadDifficulty"></a>
### Bot_SetSquadDifficulty

```
void Bot_SetSquadDifficulty( int teamId, float difficulty )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Gives every autoplayer on a team the same difficulty.

<a id="Bot_SetTaskDone"></a>
### Bot_SetTaskDone

```
void Bot_SetTaskDone( entity bot, bool success )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Completes the running objective, success or failure.

<a id="Bot_SetTaskLeader"></a>
### Bot_SetTaskLeader

```
void Bot_SetTaskLeader( entity bot, entity leader )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Squad leader of this autoplayer: the objective drop radius exempts a bot that leads.

<a id="Bot_SetWeaponCharge"></a>
### Bot_SetWeaponCharge

```
void Bot_SetWeaponCharge( entity bot, float chargeTime )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Charge time of the autoplayer's active weapon (0 = not a charge weapon): the trigger is held through it.

<a id="Bot_SetWeaponInfo"></a>
### Bot_SetWeaponInfo

```
void Bot_SetWeaponInfo( entity bot, string subClass, float veryFarDist, float nearDist, float optimalRange, float maxEngageRange, bool canZoom )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Active weapon facts for an autoplayer: weaponSubClass, damage_very_far_distance, damage_near_distance, optimal and max engage range in meters (-1 = unset), may ADS.

<a id="Bot_TakeTaskEvent"></a>
### Bot_TakeTaskEvent

```
int Bot_TakeTaskEvent( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- Objective event since the last call: 0 time threshold, 1 success, 2 failure, -1 none.

<a id="Bot_TaskGenerateReady"></a>
### Bot_TaskGenerateReady

```
bool Bot_TaskGenerateReady( entity bot )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- True once per rolled 2 to 5 seconds: the window for a generic objective.

<a id="Bot_TaskInFlight"></a>
### Bot_TaskInFlight

```
bool Bot_TaskInFlight( entity bot, int type )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- True when an objective of this type is running or queued.

<a id="Bot_TaskKindInFlight"></a>
### Bot_TaskKindInFlight

```
bool Bot_TaskKindInFlight( entity bot, string kind )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- True when an objective of this kind is running or queued.

<a id="Bot_TraceClear"></a>
### Bot_TraceClear

```
bool Bot_TraceClear( vector start, vector end )
```
- kind native; VM SERVER; family bot; source `src/game/server/bots/bot_natives.cpp`
- True when nothing solid lies on the line between the two points.
