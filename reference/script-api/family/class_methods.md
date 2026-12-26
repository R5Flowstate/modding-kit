# S30 script API reference

## Family: Class methods (393 entries)

<a id="AddGrenadeStatusFlag"></a>
### AddGrenadeStatusFlag

```
void projectile.AddGrenadeStatusFlag( int flag )
```
- kind method; VM SERVER; family Class methods; class projectile; source `src/game/server/translocation.cpp`
- Sets a grenade status flag bit (GSF_PLANTED=1, GSF_REDIRECTED=2)

<a id="AddPlayerClassMod"></a>
### AddPlayerClassMod

```
void player.AddPlayerClassMod( string mod )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/entity_script_ext.cpp`
- Adds one class mod to the player's current settings

<a id="AimT_RecAbort"></a>
### AimT_RecAbort

```
void player.AimT_RecAbort(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Drops the run record.

<a id="AimT_RecBegin"></a>
### AimT_RecBegin

```
bool player.AimT_RecBegin( string ticket, string seed, string canonical, vector roomMins, vector roomMaxs, vector roomCenter )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Starts a run record and the seeded target sim. Empty ticket = unranked.

<a id="AimT_RecDeath"></a>
### AimT_RecDeath

```
void player.AimT_RecDeath(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Records this player's death.

<a id="AimT_RecEnd"></a>
### AimT_RecEnd

```
string player.AimT_RecEnd( string claims )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Ends the record. Returns the ticket when a record file was written.

<a id="AimT_RecHit"></a>
### AimT_RecHit

```
void player.AimT_RecHit( int encodedVictim, var damageInfo )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Records damage this player dealt to a target.

<a id="AimT_RecMark"></a>
### AimT_RecMark

```
void player.AimT_RecMark( string key, string value )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Notes a run event.

<a id="AimT_RecPlayerHit"></a>
### AimT_RecPlayerHit

```
void player.AimT_RecPlayerHit( var damageInfo )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Records damage this player took.

<a id="AimT_RecTarget"></a>
### AimT_RecTarget

```
void player.AimT_RecTarget( int slot, int spawnIndex, int encodedHandle )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Registers a spawned target entity.

<a id="AimT_SimActive"></a>
### AimT_SimActive

```
bool player.AimT_SimActive(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- True while this player has a run record.

<a id="AimT_SimAdvance"></a>
### AimT_SimAdvance

```
vector player.AimT_SimAdvance( int slot )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Next position of a moving slot.

<a id="AimT_SimBegin"></a>
### AimT_SimBegin

```
vector player.AimT_SimBegin( int slot, vector start )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Starts a slot's motion from where it spawned.

<a id="AimT_SimLead"></a>
### AimT_SimLead

```
float player.AimT_SimLead( int slot )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Seconds the last advance looks ahead.

<a id="AimT_SimMoving"></a>
### AimT_SimMoving

```
bool player.AimT_SimMoving( int slot )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- True when the slot's last spawn moves.

<a id="AimT_SimSpawn"></a>
### AimT_SimSpawn

```
vector player.AimT_SimSpawn( int slot )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Next seeded spawn candidate for a target slot.

<a id="AimT_SimSpeedScale"></a>
### AimT_SimSpeedScale

```
void player.AimT_SimSpeedScale( float scale )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_record.cpp`
- Scales every slot's speed.

<a id="AimT_StrafeBegin"></a>
### AimT_StrafeBegin

```
bool player.AimT_StrafeBegin( int want )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_strafe.cpp`
- Starts strafe tracking: 0 stats only, 1 mirror, 2 anti-mirror. False when no tracker slot is free.

<a id="AimT_StrafeEnd"></a>
### AimT_StrafeEnd

```
void player.AimT_StrafeEnd(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_strafe.cpp`
- Stops strafe tracking.

<a id="AimT_StrafeStat"></a>
### AimT_StrafeStat

```
float player.AimT_StrafeStat( int id )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_strafe.cpp`
- One strafe stat of the running tracker.

<a id="AimT_StrafeState"></a>
### AimT_StrafeState

```
int player.AimT_StrafeState(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_strafe.cpp`
- Strafe state of the last usercmd: 0 none, 1 idle, 2 radial, 3 neutral, 4 mirror, 5 anti-mirror.

<a id="AimT_StrafeTarget"></a>
### AimT_StrafeTarget

```
void player.AimT_StrafeTarget( int encodedHandle, bool scored )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/aimtrainer_strafe.cpp`
- Registers a spawned target for strafe tracking.

<a id="Anim_EnableRelativeToGround"></a>
### Anim_EnableRelativeToGround

```
void entity.Anim_EnableRelativeToGround(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Projects this entity's scripted-anim movement onto the ground (networked).

<a id="ApplySlideGateLaunch"></a>
### ApplySlideGateLaunch

```
bool player.ApplySlideGateLaunch( float launchPower )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/slide_gate_launch_s21.cpp`
- Launches the player along their travel direction and begins a slide on the next movement pass; false while debounced

<a id="BalanceAkimboClipAmmo"></a>
### BalanceAkimboClipAmmo

```
void player.BalanceAkimboClipAmmo( entity weapon )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/akimbo.cpp`
- Split clip ammo evenly between an akimbo pair

<a id="BeginJetDrive"></a>
### BeginJetDrive

```
void player.BeginJetDrive( float speed, float accel, vector targetPos, entity targetEnt, vector targetEntOffset, float timeOut )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/jetdrive.cpp`
- JetDrive: begins a recall-launch drive toward a target position

<a id="BotCmd_ClearProgram"></a>
### BotCmd_ClearProgram

```
void player.BotCmd_ClearProgram(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: stop moving and tracking, keep the current look.

<a id="BotCmd_Face"></a>
### BotCmd_Face

```
void player.BotCmd_Face( entity target )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: keep looking at a player.

<a id="BotCmd_GetLoopCount"></a>
### BotCmd_GetLoopCount

```
int player.BotCmd_GetLoopCount(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Completed loops of the current replay.

<a id="BotCmd_GetPlaybackTime"></a>
### BotCmd_GetPlaybackTime

```
float player.BotCmd_GetPlaybackTime(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Seconds of the recording replayed so far in the current loop.

<a id="BotCmd_IsPlaying"></a>
### BotCmd_IsPlaying

```
bool player.BotCmd_IsPlaying(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- True while a recording is replaying on this bot.

<a id="BotCmd_Kick"></a>
### BotCmd_Kick

```
bool player.BotCmd_Kick(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Disconnect this fake client. Returns false for a human or an unknown slot.

<a id="BotCmd_MoveTo"></a>
### BotCmd_MoveTo

```
void player.BotCmd_MoveTo( vector pos, float speedFrac, bool sprint )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: walk to a world position.

<a id="BotCmd_PlayRecording"></a>
### BotCmd_PlayRecording

```
bool player.BotCmd_PlayRecording( int recordingId, bool loop, float rate )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Replay a recorded input stream on this bot.

<a id="BotCmd_PressButtons"></a>
### BotCmd_PressButtons

```
void player.BotCmd_PressButtons( int buttons )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: hold these IN_ buttons for the next frame only.

<a id="BotCmd_SetFireProfile"></a>
### BotCmd_SetFireProfile

```
void player.BotCmd_SetFireProfile( int mode, float shotInterval, float aimErrorDeg )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: trigger cadence for the held weapon (0 hold, 1 tap per shot, 2 pull per burst), seconds between pulls, aim error cone in degrees.

<a id="BotCmd_SetLook"></a>
### BotCmd_SetLook

```
void player.BotCmd_SetLook( vector angles )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: hold these view angles.

<a id="BotCmd_SetMove"></a>
### BotCmd_SetMove

```
void player.BotCmd_SetMove( float forward, float side, int buttons )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: constant input, forward/side in -1..1 plus IN_ buttons.

<a id="BotCmd_SetStrafeCrouch"></a>
### BotCmd_SetStrafeCrouch

```
void player.BotCmd_SetStrafeCrouch( int mode )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: crouched strafe legs, 0 the brain's own mix, 1 never, 2 mixed into either brain.

<a id="BotCmd_SetStrafeSpeed"></a>
### BotCmd_SetStrafeSpeed

```
void player.BotCmd_SetStrafeSpeed( float speedMult )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: change the strafe tempo multiplier on a live strafer.

<a id="BotCmd_SetStrafeTiming"></a>
### BotCmd_SetStrafeTiming

```
void player.BotCmd_SetStrafeTiming( float minSec, float maxSec )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: seconds one strafe direction is held, random between min and max per leg.

<a id="BotCmd_SetTrigger"></a>
### BotCmd_SetTrigger

```
void player.BotCmd_SetTrigger( bool on )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: fire at the faced player while true; script decides on sight, ammo and target.

<a id="BotCmd_Stop"></a>
### BotCmd_Stop

```
void player.BotCmd_Stop(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Stop replay or program; the bot idles.

<a id="BotCmd_Strafe"></a>
### BotCmd_Strafe

```
void player.BotCmd_Strafe( float halfWidth, bool hard, float speedMult )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/bot_cmd.cpp`
- Program: strafe like the training strafer; hard adds holds, depth steps and bursts.

<a id="Cafe_IsIdentityVerified"></a>
### Cafe_IsIdentityVerified

```
bool player.Cafe_IsIdentityVerified(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server_natives.cpp`
- True when this player's uid and name are proven (verified join token, or the loopback host)

<a id="Cafe_IsLocalHostAdmin"></a>
### Cafe_IsLocalHostAdmin

```
bool player.Cafe_IsLocalHostAdmin(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server_natives.cpp`
- True for the player playing on the machine that runs the server (sv_local_host_admin)

<a id="Cafe_PlayerPrefs_Read"></a>
### Cafe_PlayerPrefs_Read

```
string player.Cafe_PlayerPrefs_Read( string key )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server_natives.cpp`
- Read this player's preferences blob from disk. Returns an empty string when absent

<a id="Cafe_PlayerPrefs_Write"></a>
### Cafe_PlayerPrefs_Write

```
bool player.Cafe_PlayerPrefs_Write( string key, string payload )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server_natives.cpp`
- Write this player's preferences blob to disk. Returns true on success

<a id="CanBeMeleedByOwner"></a>
### CanBeMeleedByOwner

```
bool entity.CanBeMeleedByOwner(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- True when this entity can be meleed by its own owner.

<a id="CancelOffhandWeapon"></a>
### CancelOffhandWeapon

```
void player.CancelOffhandWeapon( int offhandIndex )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/shared/weapon_script_vars.cpp`
- Cancel the offhand weapon at the given index: fast-holster it and clear any

<a id="CanSlideGateLaunch"></a>
### CanSlideGateLaunch

```
bool player.CanSlideGateLaunch(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/slide_gate_launch.cpp`
- False while the previous Nitro Gate launch is inside its debounce window

<a id="CanUseGlide"></a>
### CanUseGlide

```
int player.CanUseGlide( vector velocity )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/glide.cpp`
- Returns GLIDE_ENGAGE_SUCCEED, GLIDE_ENGAGE_OUT_OF_METER or GLIDE_ENGAGE_FAILED_OTHER

<a id="ChatBuilder"></a>
### ChatBuilder

```
bool player.ChatBuilder( array segments )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server.cpp`
- Sends a styled chat message. Pass an array of tables: { text = "hi", r = 255, g = 0, b = 0, rainbow = false, newline = true, sustain = 10.0, fade = 1.0 }. Only text is required. Optional trailing bool adminMsg (default false) bypasses the recipient's chat filters.

<a id="ChatBuilderRainbow"></a>
### ChatBuilderRainbow

```
bool player.ChatBuilderRainbow( string text, float sustain, float fadeTime )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server.cpp`
- Sends a rainbow-colored line (cycles through colors per character). Text over 64 characters is truncated. Optional trailing bool adminMsg (default false) bypasses the recipient's chat filters.

<a id="ClearConnectionQualityOverride"></a>
### ClearConnectionQualityOverride

```
void player.ClearConnectionQualityOverride(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Drops a SetConnectionQualityIndex override and resumes netchan tracking

<a id="ClearDesiredYaw"></a>
### ClearDesiredYaw

```
void CScriptMover.ClearDesiredYaw(  )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Clears the desired yaw

<a id="ClearDriver"></a>
### ClearDriver

```
void entity.ClearDriver(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Dismounts the current driver of this turret

<a id="ClearSpecialItems"></a>
### ClearSpecialItems

```
void entity.ClearSpecialItems(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Clears the arsenal per-slot respawn durations.

<a id="ClearTargetingCapacityOverride"></a>
### ClearTargetingCapacityOverride

```
void player.ClearTargetingCapacityOverride(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/entity_script_ext.cpp`
- Clears OverrideTargetingCapacity

<a id="CmdRec_IsRecording"></a>
### CmdRec_IsRecording

```
bool player.CmdRec_IsRecording(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/cmd_recorder.cpp`
- True while this player's input is being recorded.

<a id="CmdRec_Start"></a>
### CmdRec_Start

```
int player.CmdRec_Start(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/cmd_recorder.cpp`
- Start recording this player's executed input. Returns recording id or -1.

<a id="CmdRec_Stop"></a>
### CmdRec_Stop

```
int player.CmdRec_Stop(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/cmd_recorder.cpp`
- Stop recording. Returns recording id, or -1 when nothing usable was captured.

<a id="ConsumableInventory_GetSlotFlags"></a>
### ConsumableInventory_GetSlotFlags

```
int player.ConsumableInventory_GetSlotFlags( int slot )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/consumable_inv.cpp`
- Gets the item flags of one consumable inventory slot (0-31)

<a id="ConsumableInventory_SetSlotFlags"></a>
### ConsumableInventory_SetSlotFlags

```
void player.ConsumableInventory_SetSlotFlags( int slot, int flags )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/consumable_inv.cpp`
- Sets the item flags of one consumable inventory slot (0-31)

<a id="ContextAction_ClearEmoting"></a>
### ContextAction_ClearEmoting

```
void combatCharacter.ContextAction_ClearEmoting(  )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/server/context_action.cpp`
- Clears the emote context action if this combat character is emoting.

<a id="ContextAction_IsEmoting"></a>
### ContextAction_IsEmoting

```
bool combatCharacter.ContextAction_IsEmoting(  )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/server/context_action.cpp`
- Returns true if this combat character is in the emote context action.

<a id="ContextAction_SetEmoting"></a>
### ContextAction_SetEmoting

```
void combatCharacter.ContextAction_SetEmoting(  )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/server/context_action.cpp`
- Marks this combat character as performing an emote context action.

<a id="DeathFieldIndex"></a>
### DeathFieldIndex

```
int player.DeathFieldIndex(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Gets the deathfield index for this player

<a id="DecrementPlayersGrabbingLoot"></a>
### DecrementPlayersGrabbingLoot

```
void entity.DecrementPlayersGrabbingLoot(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Removes one from the count of players with this grabber's ground list open (networked).

<a id="DisableWeaponTypes"></a>
### DisableWeaponTypes

```
void entity.DisableWeaponTypes( int weaponTypeFlags )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Disables one or more weapon types (bitmask) with refcounted semantics

<a id="DisallowObjectPlacement"></a>
### DisallowObjectPlacement

```
void entity.DisallowObjectPlacement(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Blocks players placing deployables on or against this entity (networked).

<a id="Dissolve"></a>
### Dissolve

```
void CBaseAnimating.Dissolve( int dissolveType, vector dissolveOrigin = null, int magnitude = 500 )
```
- kind method; VM SERVER; family Class methods; class CBaseAnimating; source `src/game/server/entity_script_ext.cpp`
- Dissolve this entity

<a id="DoesWeaponPlayerOverheat"></a>
### DoesWeaponPlayerOverheat

```
bool weapon.DoesWeaponPlayerOverheat(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/player_overheat.cpp`
- Returns whether this weapon can put the player into overheat

<a id="EnableDeaccelerationApproachingDest"></a>
### EnableDeaccelerationApproachingDest

```
void CScriptMover.EnableDeaccelerationApproachingDest( float dist, float minSpeed )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Inside dist of the goal, speed eases down to minSpeed

<a id="EnableGravityAboveMinHeight"></a>
### EnableGravityAboveMinHeight

```
void CScriptMover.EnableGravityAboveMinHeight( float scale )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Settles to the hover height under scaled gravity

<a id="EnableJetDriveDoubleJump"></a>
### EnableJetDriveDoubleJump

```
void player.EnableJetDriveDoubleJump( vector launchVelocity, float jumpBackVelFrac, string sound1p, string sound3p )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/jetdrive.cpp`
- JetDrive: registers a mid-flight double-jump exit for the current drive

<a id="EnableLedgeChecking"></a>
### EnableLedgeChecking

```
void CScriptMover.EnableLedgeChecking( float ignoreResetDelay, float stepDist, float maxDrop )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Stops the traversal at drops deeper than maxDrop

<a id="EnableNonPhysicsTraversal"></a>
### EnableNonPhysicsTraversal

```
void CScriptMover.EnableNonPhysicsTraversal( float checkDist, float lookaheadDist, float sideVelocity, float maxWidthCorrectionVelocity, float traceOffset, )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Drives this non-physics mover over ground toward its goal

<a id="EnableSliding"></a>
### EnableSliding

```
void CScriptMover.EnableSliding( float maxSlideDistance, int edgeDetectAttempts, float slideTargetGoalDistance, float maxDot, float slideTestDepth )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Slides along blocking geometry toward the goal

<a id="EnableStepOver"></a>
### EnableStepOver

```
void CScriptMover.EnableStepOver( float maxHeight, float checkRange, float targetGoalDistance )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Steps over obstacles up to maxHeight

<a id="EnableTouchAutoUse"></a>
### EnableTouchAutoUse

```
void entity.EnableTouchAutoUse( float distance )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Enables touch-based auto-use within a distance

<a id="EnableWeaponTypes"></a>
### EnableWeaponTypes

```
void entity.EnableWeaponTypes( int weaponTypeFlags )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Re-enables one or more weapon types (bitmask) by decrementing refcount

<a id="EndArmoredLeap"></a>
### EndArmoredLeap

```
void player.EndArmoredLeap(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Ends the armored leap immediately

<a id="EndJetDrive"></a>
### EndJetDrive

```
void player.EndJetDrive(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/jetdrive.cpp`
- JetDrive: force-ends the current drive immediately

<a id="EndSlideGateLaunch"></a>
### EndSlideGateLaunch

```
void player.EndSlideGateLaunch(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/slide_gate_launch_s21.cpp`
- Releases the slide a Nitro Gate launch forced, so the player can stand again

<a id="EndTeleport"></a>
### EndTeleport

```
void player.EndTeleport(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Clears the player's teleporting state for dedicated scripts

<a id="EnterShadowFormFortified"></a>
### EnterShadowFormFortified

```
void player.EnterShadowFormFortified(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server_natives.cpp`
- Marks this player as being in the fortified shadow form state.

<a id="FastHolster"></a>
### FastHolster

```
bool weapon.FastHolster(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Fast-holsters this weapon (S3 native CWeaponX::HolsterInternal(true)); S21's optional fastHolsterScale arg is accepted and ignored (S3 native predates it)

<a id="ForceEndJetDrive"></a>
### ForceEndJetDrive

```
void player.ForceEndJetDrive(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/jetdrive.cpp`
- JetDrive: force-ends the current drive immediately (script-visible alias, see reference .nut usage)

<a id="ForceEnergizedEndTime"></a>
### ForceEnergizedEndTime

```
void weapon.ForceEnergizedEndTime( float newEnergizedEndTime )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- Force-sets the energized end time (debug/override)

<a id="ForceEnergizeState"></a>
### ForceEnergizeState

```
void weapon.ForceEnergizeState( int newEnergizeState )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- Force-sets the energize state (debug/override -- does not fire callbacks or mod-swap)

<a id="FreezeHudControlsOnServer"></a>
### FreezeHudControlsOnServer

```
void player.FreezeHudControlsOnServer(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server.cpp`
- Stops the player's look input (camera) until UnfreezeHudControlsOnServer

<a id="GetAbsVelocityAtPoint"></a>
### GetAbsVelocityAtPoint

```
vector entity.GetAbsVelocityAtPoint( vector point )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/entity_script_ext.cpp`
- Velocity of this entity (including its move parents' rotation) at a world point

<a id="GetAkimboSharedClipCount"></a>
### GetAkimboSharedClipCount

```
int weapon.GetAkimboSharedClipCount(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/akimbo.cpp`
- Returns clip ammo of this weapon plus its partner

<a id="GetAkimboState"></a>
### GetAkimboState

```
int player.GetAkimboState(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/akimbo.cpp`
- Returns the player's akimbo state (0=none, 1=single, 2=offhand, 3=active)

<a id="GetAmmoType"></a>
### GetAmmoType

```
int entity.GetAmmoType(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Arsenal ammo type.

<a id="GetAreContentsTaken"></a>
### GetAreContentsTaken

```
bool entity.GetAreContentsTaken(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this care package marker's best item has been looted.

<a id="GetArePlayersInStrip"></a>
### GetArePlayersInStrip

```
bool entity.GetArePlayersInStrip(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: enemies inside the strip.

<a id="GetArmoredLeapState"></a>
### GetArmoredLeapState

```
int player.GetArmoredLeapState(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Gets the armored leap animation state

<a id="GetArmoredLeapState_Depricated"></a>
### GetArmoredLeapState_Depricated

```
int player.GetArmoredLeapState_Depricated(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Gets the script-driven armored leap state

<a id="GetBreachGlassNormal"></a>
### GetBreachGlassNormal

```
vector entity.GetBreachGlassNormal(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns the face normal of this pane; zero vector when unset.

<a id="GetBreachGlassOriginalAngles"></a>
### GetBreachGlassOriginalAngles

```
vector entity.GetBreachGlassOriginalAngles(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns the map angles of this pane; zero vector when unset.

<a id="GetBreachGlassShape"></a>
### GetBreachGlassShape

```
vector entity.GetBreachGlassShape(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns the breach glass dimensions of this pane; zero vector when unset.

<a id="GetChargeFracByIndex"></a>
### GetChargeFracByIndex

```
float entity.GetChargeFracByIndex( int index )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/cover_wall_charge_tracker.cpp`
- Amped wall charge of a squad slot (0-5), 0 to 1.

<a id="GetChildren"></a>
### GetChildren

```
array< entity > entity.GetChildren(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Returns an array of all child entities parented to this entity

<a id="GetClosestConsolePosition"></a>
### GetClosestConsolePosition

```
vector entity.GetClosestConsolePosition( vector position )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Closest arsenal console to a position.

<a id="GetConnectionLatencyMS"></a>
### GetConnectionLatencyMS

```
float player.GetConnectionLatencyMS(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns this player's average outgoing netchan latency in milliseconds

<a id="GetConnectionPacketLoss"></a>
### GetConnectionPacketLoss

```
float player.GetConnectionPacketLoss(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns this player's average incoming netchan packet loss as a percentage

<a id="GetConnectionQualityIndex"></a>
### GetConnectionQualityIndex

```
int player.GetConnectionQualityIndex(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns this player's connection quality, 0 (best) to 5 (worst)

<a id="GetCooldownTimeByIndex"></a>
### GetCooldownTimeByIndex

```
float entity.GetCooldownTimeByIndex( int index )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns a prop_void_nexus cooldown end time for a squad slot.

<a id="GetDefaultFOV"></a>
### GetDefaultFOV

```
int player.GetDefaultFOV(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/player_fov.cpp`
- Get FOV of the player

<a id="GetDragReviveState"></a>
### GetDragReviveState

```
int player.GetDragReviveState(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/drag_revive.cpp`
- Drag revive state (0 none, 1 dragging)

<a id="GetDriver"></a>
### GetDriver

```
entity entity.GetDriver(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Returns the player driving this turret, or null

<a id="GetDynamicBreachGlassNormal"></a>
### GetDynamicBreachGlassNormal

```
vector entity.GetDynamicBreachGlassNormal(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns the face normal of this dynamic breachable glass; zero vector when unset.

<a id="GetDynamicBreachGlassShape"></a>
### GetDynamicBreachGlassShape

```
vector entity.GetDynamicBreachGlassShape(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns the breach shape of this dynamic breachable glass; zero vector when unset.

<a id="GetEnergizedEndTime"></a>
### GetEnergizedEndTime

```
float weapon.GetEnergizedEndTime(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- Returns the time the current energized window ends

<a id="GetEnergizeFrac"></a>
### GetEnergizeFrac

```
float weapon.GetEnergizeFrac(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- get remaining energe for the energized weapon

<a id="GetEnergizeState"></a>
### GetEnergizeState

```
int weapon.GetEnergizeState(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- Returns the current energize state (0=none, 1=energizing, 2=energized)

<a id="GetExtraShieldHealth"></a>
### GetExtraShieldHealth

```
int player.GetExtraShieldHealth(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Gets the player's extra shield health

<a id="GetExtraShieldTier"></a>
### GetExtraShieldTier

```
int player.GetExtraShieldTier(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Gets the player's extra shield tier

<a id="GetGroupNumber"></a>
### GetGroupNumber

```
int entity.GetGroupNumber(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Arsenal group number.

<a id="GetHeatValue"></a>
### GetHeatValue

```
float weapon.GetHeatValue(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Returns the current heat value (0.0 - 1.0)

<a id="GetHeatValueOnLastFire"></a>
### GetHeatValueOnLastFire

```
float weapon.GetHeatValueOnLastFire(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Returns the heat value at the time of the last fire

<a id="GetInfiniteAmmoState"></a>
### GetInfiniteAmmoState

```
int weapon.GetInfiniteAmmoState(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Gets the infinite ammo state of the weapon

<a id="GetInternalModBitField"></a>
### GetInternalModBitField

```
int weapon.GetInternalModBitField(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Returns this weapon's internal mod bitfield -- the value SetModBitField takes.

<a id="GetItemCount"></a>
### GetItemCount

```
int entity.GetItemCount(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Arsenal item slots.

<a id="GetItemFlavorGUID"></a>
### GetItemFlavorGUID

```
int entity.GetItemFlavorGUID(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Returns the cosmetic item flavor GUID replicated for this entity

<a id="GetItemRespawnDuration"></a>
### GetItemRespawnDuration

```
float entity.GetItemRespawnDuration( int index )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Respawn duration of an arsenal slot.

<a id="GetItemRespawnEndTime"></a>
### GetItemRespawnEndTime

```
float entity.GetItemRespawnEndTime( int index )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Respawn end time of an arsenal slot.

<a id="GetLastEnergizeState"></a>
### GetLastEnergizeState

```
int weapon.GetLastEnergizeState(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- Returns the energize state as of the previous transition

<a id="GetLastTimeDamaged"></a>
### GetLastTimeDamaged

```
float player.GetLastTimeDamaged(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns the last time the player was damaged by any source

<a id="GetLaunchDir"></a>
### GetLaunchDir

```
vector entity.GetLaunchDir(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Returns this trigger's m_launchDir

<a id="GetLocalGravityStrength"></a>
### GetLocalGravityStrength

```
float player.GetLocalGravityStrength(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/entity_script_ext.cpp`
- Gravity scale for this player

<a id="GetLootGrabDist"></a>
### GetLootGrabDist

```
float entity.GetLootGrabDist(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Gets the radius this loot grabber pulls nearby loot from.

<a id="GetLootIndex"></a>
### GetLootIndex

```
int entity.GetLootIndex(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Gets the survival loot index this care package marker reveals.

<a id="GetMainSpike"></a>
### GetMainSpike

```
entity entity.GetMainSpike(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: the core spike.

<a id="GetMainSpikeCreationTime"></a>
### GetMainSpikeCreationTime

```
float entity.GetMainSpikeCreationTime(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: core spike creation time.

<a id="GetMoveToPositionWorld"></a>
### GetMoveToPositionWorld

```
vector CScriptMover.GetMoveToPositionWorld(  )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Current move goal in world space

<a id="GetNonRewindMusicPack"></a>
### GetNonRewindMusicPack

```
int player.GetNonRewindMusicPack(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Gets the non-rewind music pack for this player

<a id="GetNonRewindRespawnTime"></a>
### GetNonRewindRespawnTime

```
float player.GetNonRewindRespawnTime(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Gets the non-rewind respawn time for this player

<a id="GetOffhandActiveSlot"></a>
### GetOffhandActiveSlot

```
int weapon.GetOffhandActiveSlot(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Returns this weapon's offhand_active_slot (eActiveInventorySlot).

<a id="GetOffhandSlotExtEHandle"></a>
### GetOffhandSlotExtEHandle

```
int player.GetOffhandSlotExtEHandle( int slot )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/shared/offhand_slots_ext.cpp`
- Returns the raw EHandle stored in SDK-extended offhand slot 6 or 7,

<a id="GetOffhandWeapon"></a>
### GetOffhandWeapon

```
entity combatCharacter.GetOffhandWeapon( int offhandIndex )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/shared/weapon_script_vars.cpp`
- Returns the offhand weapon entity installed at the given slot, or

<a id="GetOffhandWeapons"></a>
### GetOffhandWeapons

```
array< entity > combatCharacter.GetOffhandWeapons(  )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/shared/weapon_script_vars.cpp`
- Returns offhand weapons across all slots including SDK-extended slots

<a id="GetOtherAkimboWeapon"></a>
### GetOtherAkimboWeapon

```
entity weapon.GetOtherAkimboWeapon(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/akimbo.cpp`
- Returns the akimbo partner weapon, or null

<a id="GetPhaseShiftType"></a>
### GetPhaseShiftType

```
int entity.GetPhaseShiftType(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Returns the phase shift type enum value

<a id="GetPlayerOverheatValue"></a>
### GetPlayerOverheatValue

```
float combatCharacter.GetPlayerOverheatValue(  )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/server/player_overheat.cpp`
- Returns the current player overheat value

<a id="GetScriptFloat0"></a>
### GetScriptFloat0

```
float weapon.GetScriptFloat0(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Gets extended script float 0 from this weapon

<a id="GetScriptInt1"></a>
### GetScriptInt1

```
int weapon.GetScriptInt1(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Gets extended script int 1 from this weapon

<a id="GetScriptTime1"></a>
### GetScriptTime1

```
float weapon.GetScriptTime1(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Gets extended script time 1 from this weapon

<a id="GetSelectedOffhand"></a>
### GetSelectedOffhand

```
entity combatCharacter.GetSelectedOffhand( int activeSlot )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/shared/weapon_script_vars.cpp`
- Returns the offhand weapon currently selected in the given active inventory

<a id="GetSkywardLaunchState"></a>
### GetSkywardLaunchState

```
int player.GetSkywardLaunchState(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- Returns PLAYER_SKYWARD_LAUNCH_STATE_*

<a id="GetSpikeAbsPosition"></a>
### GetSpikeAbsPosition

```
vector entity.GetSpikeAbsPosition( int x, int y )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: world position of a grid cell.

<a id="GetSpikeEnabled"></a>
### GetSpikeEnabled

```
bool entity.GetSpikeEnabled( int x, int y )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: true if the grid cell has a spike.

<a id="GetSpikeParent"></a>
### GetSpikeParent

```
entity entity.GetSpikeParent( int x, int y )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: the grid cell's parent, or null.

<a id="GetTargetingLaserEnabled"></a>
### GetTargetingLaserEnabled

```
bool weapon.GetTargetingLaserEnabled(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Returns this weapon's script-controlled targeting laser gate (m_targetingLaserEnabledScript)

<a id="GetTempshieldHealth"></a>
### GetTempshieldHealth

```
int player.GetTempshieldHealth(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Gets the player's temp shield health

<a id="GetTrackEntityOffsetRight"></a>
### GetTrackEntityOffsetRight

```
float player.GetTrackEntityOffsetRight(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Gets third-person track-entity camera right offset.

<a id="GetTurret"></a>
### GetTurret

```
entity player.GetTurret(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/shared/weapon_script_vars.cpp`
- Returns the turret this player is driving, or null

<a id="GetUsableValue"></a>
### GetUsableValue

```
int entity.GetUsableValue(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Returns the usable flags bitmask for this entity

<a id="GetUseStateByIndex"></a>
### GetUseStateByIndex

```
bool entity.GetUseStateByIndex( int index )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns the material harvester collected-state bit for a player index.

<a id="GetWeaponAkimboSharedAmmoCount"></a>
### GetWeaponAkimboSharedAmmoCount

```
int weapon.GetWeaponAkimboSharedAmmoCount( int ammoSource )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/akimbo.cpp`
- Returns stockpile ammo of this weapon plus its partner

<a id="GetWeaponBaseClassName"></a>
### GetWeaponBaseClassName

```
string weapon.GetWeaponBaseClassName(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Gets the base class name, or the weapon's own classname if none

<a id="GetWeaponBaseClassNameOrEmpty"></a>
### GetWeaponBaseClassNameOrEmpty

```
string weapon.GetWeaponBaseClassNameOrEmpty(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Gets the base class name, or empty string if none

<a id="GetWeaponChargeFractionCurved"></a>
### GetWeaponChargeFractionCurved

```
float weapon.GetWeaponChargeFractionCurved(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Returns charge fraction with curve applied (0.0 - 1.0)

<a id="GetWeaponLockedSet"></a>
### GetWeaponLockedSet

```
int weapon.GetWeaponLockedSet(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Get the weapon's locked set

<a id="GetWeaponMissileMultipleTargets"></a>
### GetWeaponMissileMultipleTargets

```
array< WeaponMissileMultipleTargetData > weapon.GetWeaponMissileMultipleTargets( vector attackPos, vector attackDir, entity owner, int forwardSteps, int sideSteps, )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/missile_expand_contract.cpp`
- Ground targets for a forward grid of missiles, with per-missile launch delays

<a id="GiveOffhandWeapon"></a>
### GiveOffhandWeapon

```
void combatCharacter.GiveOffhandWeapon( string weaponName, int slotIndex, array< string > mods = null )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/shared/weapon_script_vars.cpp`
- Give the offhand weapon in the specified slot and optionally apply

<a id="GravityCannonIsPreparingLaunch"></a>
### GravityCannonIsPreparingLaunch

```
bool entity.GravityCannonIsPreparingLaunch(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- True while this gravity cannon's charge window is open

<a id="HasBaseClass"></a>
### HasBaseClass

```
bool weapon.HasBaseClass(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Returns true if this weapon has a base class defined

<a id="HasHeatDecay"></a>
### HasHeatDecay

```
bool weapon.HasHeatDecay(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Returns true if this weapon has the heat decay mechanic

<a id="HasUsedWallLaunch"></a>
### HasUsedWallLaunch

```
bool player.HasUsedWallLaunch(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/wall_launch.cpp`
- True once this player has wall launched since last touching the ground

<a id="Highlight_ClearOverrideParam"></a>
### Highlight_ClearOverrideParam

```
void entity.Highlight_ClearOverrideParam( int paramId )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Clears an overridden highlight param

<a id="Highlight_GetCurrentContext"></a>
### Highlight_GetCurrentContext

```
int entity.Highlight_GetCurrentContext(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/highlight_context.cpp`
- Gets highlight context with virtual ID reverse mapping (SDK)

<a id="Highlight_GetGenericHighlightContext"></a>
### Highlight_GetGenericHighlightContext

```
int entity.Highlight_GetGenericHighlightContext( int genericType )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/highlight_context.cpp`
- Read back the ctxId bound to a generic-type slot (SDK)

<a id="Highlight_OverrideParam"></a>
### Highlight_OverrideParam

```
void entity.Highlight_OverrideParam( int paramId, vector value )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`; differs between VMs
- Overrides a highlight param with a vector value

<a id="Highlight_OverrideParam"></a>
### Highlight_OverrideParam

```
void entity.Highlight_OverrideParam( int paramIdx, vector value )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/highlight_context.cpp`; differs between VMs
- Override a param on the entity's current active slot (SDK)

<a id="Highlight_SetCurrentContext"></a>
### Highlight_SetCurrentContext

```
void entity.Highlight_SetCurrentContext( int contextId )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/highlight_context.cpp`
- Sets highlight context with virtual ID remapping (SDK)

<a id="Highlight_SetGenericHighlightContext"></a>
### Highlight_SetGenericHighlightContext

```
void entity.Highlight_SetGenericHighlightContext( int genericType, int contextId, bool focused )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`; differs between VMs
- Sets a generic highlight context by type

<a id="Highlight_SetGenericHighlightContext"></a>
### Highlight_SetGenericHighlightContext

```
void entity.Highlight_SetGenericHighlightContext( int genericType, int contextId, bool isFocused )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/highlight_context.cpp`; differs between VMs
- Bind a named context to a generic-type slot

<a id="Highlight_SetParam"></a>
### Highlight_SetParam

```
void entity.Highlight_SetParam( int contextId, int paramIdx, vector value )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/highlight_context.cpp`
- Sets highlight param with virtual ID remapping (SDK)

<a id="HighlightDisableForTeam"></a>
### HighlightDisableForTeam

```
void entity.HighlightDisableForTeam( int contextId, int team )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Disables highlight for a team by context ID

<a id="HighlightEnableForTeam"></a>
### HighlightEnableForTeam

```
void entity.HighlightEnableForTeam( int contextId, int team )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Enables highlight for a team by context ID

<a id="Holster"></a>
### Holster

```
bool weapon.Holster(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Holsters this weapon (S3 native CWeaponX::HolsterInternal(false)); returns whether the holster started

<a id="HoverVehicle_AddBoostEffect"></a>
### HoverVehicle_AddBoostEffect

```
void entity.HoverVehicle_AddBoostEffect( asset effect, string attachment )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Effect played at an attachment when the vehicle boosts.

<a id="HoverVehicle_AddJumpEffect"></a>
### HoverVehicle_AddJumpEffect

```
void entity.HoverVehicle_AddJumpEffect( asset effect, string attachment )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Effect played at an attachment while the vehicle jumps.

<a id="HoverVehicle_AddPlayerImmediate"></a>
### HoverVehicle_AddPlayerImmediate

```
void entity.HoverVehicle_AddPlayerImmediate( entity player, bool preferDriver )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Seat a player immediately.

<a id="HoverVehicle_GetAbilityAttachmentEntity"></a>
### HoverVehicle_GetAbilityAttachmentEntity

```
entity entity.HoverVehicle_GetAbilityAttachmentEntity( int slot )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Ability attachment slot 0..1 or null.

<a id="HoverVehicle_GetBoostRemaining"></a>
### HoverVehicle_GetBoostRemaining

```
float entity.HoverVehicle_GetBoostRemaining(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Seconds of boost budget left.

<a id="HoverVehicle_GetOccupantForSeat"></a>
### HoverVehicle_GetOccupantForSeat

```
entity entity.HoverVehicle_GetOccupantForSeat( int seat )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Occupant in seat 0..2 or null.

<a id="HoverVehicle_IsBoosting"></a>
### HoverVehicle_IsBoosting

```
bool entity.HoverVehicle_IsBoosting(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- True while the driver boosts.

<a id="HoverVehicle_RemovePlayerImmediate"></a>
### HoverVehicle_RemovePlayerImmediate

```
void entity.HoverVehicle_RemovePlayerImmediate( entity player )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Remove a seated player.

<a id="HoverVehicle_SeatAddDisembarkAnim"></a>
### HoverVehicle_SeatAddDisembarkAnim

```
void entity.HoverVehicle_SeatAddDisembarkAnim( int seat, string anim1p, string anim3p )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Store disembark sequence names for a seat.

<a id="HoverVehicle_SeatAddEmbarkAnim"></a>
### HoverVehicle_SeatAddEmbarkAnim

```
void entity.HoverVehicle_SeatAddEmbarkAnim( int seat, float yaw, string anim1p, string anim3p )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Store embark sequence names for a seat.

<a id="HoverVehicle_SetAbilityAttachmentEntity"></a>
### HoverVehicle_SetAbilityAttachmentEntity

```
void entity.HoverVehicle_SetAbilityAttachmentEntity( int slot, entity ent )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Set ability attachment slot 0..1.

<a id="HoverVehicle_SetAirbrakeSound"></a>
### HoverVehicle_SetAirbrakeSound

```
void entity.HoverVehicle_SetAirbrakeSound( string sound )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Sound played when the air brake engages.

<a id="HoverVehicle_SetBoostCollisionTime"></a>
### HoverVehicle_SetBoostCollisionTime

```
void entity.HoverVehicle_SetBoostCollisionTime(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Mark a boost collision now; boost pauses for hover_vehicle_boost_collision_delay.

<a id="HoverVehicle_SetBoostSound"></a>
### HoverVehicle_SetBoostSound

```
void entity.HoverVehicle_SetBoostSound( string sound )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Sound played when the vehicle boosts.

<a id="HoverVehicle_SetBoostTunings"></a>
### HoverVehicle_SetBoostTunings

```
void entity.HoverVehicle_SetBoostTunings( float minSpeed, float maxSpeed, float cooldown, float duration, float partialCooldown, float regenRate )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Boost min/max speed, cooldown, duration (budget), partial cooldown, regen rate.

<a id="HoverVehicle_SetForwardAccelerationStartSound"></a>
### HoverVehicle_SetForwardAccelerationStartSound

```
void entity.HoverVehicle_SetForwardAccelerationStartSound( string sound )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Sound played when the driver starts accelerating forward.

<a id="HoverVehicle_SetGlideSound"></a>
### HoverVehicle_SetGlideSound

```
void entity.HoverVehicle_SetGlideSound( string sound )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Sound looped while the vehicle glides.

<a id="HoverVehicle_SetHornSound"></a>
### HoverVehicle_SetHornSound

```
void entity.HoverVehicle_SetHornSound( string sound )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Horn sound.

<a id="HoverVehicle_SetJumpTunings"></a>
### HoverVehicle_SetJumpTunings

```
void entity.HoverVehicle_SetJumpTunings( float speed, float debounce, float boostCost, bool jumpToExit )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Jump speed, debounce, boost cost, and whether jump exits the vehicle.

<a id="HoverVehicle_SetMovementTunings"></a>
### HoverVehicle_SetMovementTunings

```
void entity.HoverVehicle_SetMovementTunings( float maxSpeed, vector accel, vector decel, float decelPowerBrake, float accelAir )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Max speed, accel <strafe, forward, reverse>, decel <strafe, forward, reverse>, power-brake decel, air accel.

<a id="HoverVehicle_SetStunTunings"></a>
### HoverVehicle_SetStunTunings

```
void entity.HoverVehicle_SetStunTunings( float duration, float debounce )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Stun duration and debounce.

<a id="HoverVehicle_StunBegin"></a>
### HoverVehicle_StunBegin

```
void entity.HoverVehicle_StunBegin( float duration )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Begin a stun window the sim honors; 0 uses the tuned duration.

<a id="HoverVehicle_StunTimeRemaining"></a>
### HoverVehicle_StunTimeRemaining

```
float entity.HoverVehicle_StunTimeRemaining(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Seconds of stun remaining.

<a id="IncrementPlayersGrabbingLoot"></a>
### IncrementPlayersGrabbingLoot

```
void entity.IncrementPlayersGrabbingLoot(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Adds one to the count of players with this grabber's ground list open (networked).

<a id="InitMissileExpandContract"></a>
### InitMissileExpandContract

```
void CBaseMissile.InitMissileExpandContract( float speed, vector phase1Vector, vector phase2Vector, vector phase3Vector, float phase1Time, )
```
- kind method; VM SERVER; family Class methods; class CBaseMissile; source `src/game/server/missile_expand_contract.cpp`
- Three-phase expand-contract path that blends into the target

<a id="InitMissileWiggleSettings"></a>
### InitMissileWiggleSettings

```
void CBaseMissile.InitMissileWiggleSettings( float horizontalVelocityMax, float horizontalVelocityMin, float horizontalTimeMax, )
```
- kind method; VM SERVER; family Class methods; class CBaseMissile; source `src/game/server/missile_expand_contract.cpp`
- Randomised sideways and vertical wiggle along the missile path

<a id="IsAkimboAlthand"></a>
### IsAkimboAlthand

```
bool weapon.IsAkimboAlthand(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/akimbo.cpp`
- Returns true if this weapon is the akimbo althand

<a id="IsAkimboAvailable"></a>
### IsAkimboAvailable

```
bool weapon.IsAkimboAvailable(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/akimbo.cpp`
- Returns true if this weapon has an akimbo partner

<a id="IsAkimboDisabled"></a>
### IsAkimboDisabled

```
bool weapon.IsAkimboDisabled(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/akimbo.cpp`
- Returns true if akimbo is currently disabled on this weapon

<a id="IsAkimboWeapon"></a>
### IsAkimboWeapon

```
bool weapon.IsAkimboWeapon(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/akimbo.cpp`
- Returns true if this weapon is marked is_akimbo_weapon

<a id="IsArmoredLeapActive"></a>
### IsArmoredLeapActive

```
bool player.IsArmoredLeapActive(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Is an armored leap in progress

<a id="IsBreachableGlass"></a>
### IsBreachableGlass

```
bool entity.IsBreachableGlass(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this entity is a breachable glass pane or dynamic breachable glass.

<a id="IsBreachableGlassPane"></a>
### IsBreachableGlassPane

```
bool entity.IsBreachableGlassPane(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this entity is a map breachable glass pane.

<a id="IsConnectionActive"></a>
### IsConnectionActive

```
bool player.IsConnectionActive(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns true if the player's network connection is active

<a id="IsConsoleBusy"></a>
### IsConsoleBusy

```
bool entity.IsConsoleBusy( int console )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- True if an arsenal console is in use.

<a id="IsDynamicBreachableGlass"></a>
### IsDynamicBreachableGlass

```
bool entity.IsDynamicBreachableGlass(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this entity is dynamic breachable glass.

<a id="IsEnergizeWeapon"></a>
### IsEnergizeWeapon

```
bool weapon.IsEnergizeWeapon(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- Returns true if this is a weapon that can be energized

<a id="IsGrenadeStatusFlagSet"></a>
### IsGrenadeStatusFlagSet

```
bool projectile.IsGrenadeStatusFlagSet( int flag )
```
- kind method; VM SERVER; family Class methods; class projectile; source `src/game/server/translocation.cpp`
- Returns whether a grenade status flag bit is set

<a id="IsHighlightEnabledForTeam"></a>
### IsHighlightEnabledForTeam

```
bool entity.IsHighlightEnabledForTeam( int contextId, int team )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Checks if highlight is enabled for a team by context ID

<a id="IsHoverVehicle"></a>
### IsHoverVehicle

```
bool entity.IsHoverVehicle(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- True if this player_vehicle is type 4.

<a id="IsInJetDriveDecelWindow"></a>
### IsInJetDriveDecelWindow

```
bool player.IsInJetDriveDecelWindow(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/jetdrive.cpp`
- JetDrive: has the current drive entered its decel/double-jump window

<a id="IsInputCommandHeld"></a>
### IsInputCommandHeld

```
bool player.IsInputCommandHeld( int command )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/translocation.cpp`
- Returns true if the input command is currently held

<a id="IsInputCommandPressed"></a>
### IsInputCommandPressed

```
bool player.IsInputCommandPressed( int command )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/translocation.cpp`
- Returns true if the input command was pressed this command

<a id="IsJetDriveActive"></a>
### IsJetDriveActive

```
bool player.IsJetDriveActive(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/jetdrive.cpp`
- JetDrive: is a drive currently active

<a id="IsLinkedBox"></a>
### IsLinkedBox

```
bool entity.IsLinkedBox(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this loot grabber sources its loot from a linked box.

<a id="IsMostRecentShieldChangeFromSingleSource"></a>
### IsMostRecentShieldChangeFromSingleSource

```
bool player.IsMostRecentShieldChangeFromSingleSource( int sourceType, int currentShieldHealth, float timeDelta )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Checks if most recent shield change matching the amount came from a single source

<a id="IsMoverOrChildOfMover"></a>
### IsMoverOrChildOfMover

```
bool entity.IsMoverOrChildOfMover(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this entity, or an ancestor in its move-parent chain, is a MOVETYPE_PUSH mover.

<a id="IsPlayerInAnyVehicle"></a>
### IsPlayerInAnyVehicle

```
bool player.IsPlayerInAnyVehicle(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns true if the player is in or parented to a vehicle

<a id="IsPlayerOverheating"></a>
### IsPlayerOverheating

```
bool combatCharacter.IsPlayerOverheating(  )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/server/player_overheat.cpp`
- Returns whether this combat character is currently overheating

<a id="IsPlayerVehicle"></a>
### IsPlayerVehicle

```
bool entity.IsPlayerVehicle(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- True if this entity is a player_vehicle.

<a id="IsSlipping"></a>
### IsSlipping

```
bool player.IsSlipping(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this player is currently inside a slip trigger.

<a id="IsTeleporting"></a>
### IsTeleporting

```
bool player.IsTeleporting(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns true while the player is marked as teleporting

<a id="IsTurretEnt"></a>
### IsTurretEnt

```
bool entity.IsTurretEnt(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- True after SetDriver has been called on this entity this match

<a id="IsVendingMachine"></a>
### IsVendingMachine

```
bool entity.IsVendingMachine(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this loot grabber is the firing range vending machine.

<a id="IsWeaponActivated"></a>
### IsWeaponActivated

```
bool weapon.IsWeaponActivated(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/vscript_server_placement.cpp`
- S3 native gap-fill: returns whether this weapon is currently activated,

<a id="IsWeaponActivelyFiring"></a>
### IsWeaponActivelyFiring

```
bool weapon.IsWeaponActivelyFiring(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- Returns whether the weapon is actively firing

<a id="IsWeaponOffhandMelee"></a>
### IsWeaponOffhandMelee

```
bool weapon.IsWeaponOffhandMelee(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Returns true if this weapon's fire mode is offhandMelee

<a id="IsWeaponTypeEnabled"></a>
### IsWeaponTypeEnabled

```
bool entity.IsWeaponTypeEnabled( int weaponTypeFlags )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Returns true if none of the specified weapon-type bits are currently disabled

<a id="IsWeaponX"></a>
### IsWeaponX

```
bool entity.IsWeaponX(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Returns true if this entity is a CWeaponX

<a id="MissilePath_GetExpandContractPositionAtTime"></a>
### MissilePath_GetExpandContractPositionAtTime

```
vector CBaseMissile.MissilePath_GetExpandContractPositionAtTime( float speed, vector startPos, vector phase1Vector, vector phase2Vector, vector phase3Vector, )
```
- kind method; VM SERVER; family Class methods; class CBaseMissile; source `src/game/server/missile_expand_contract.cpp`
- Position along a three-phase expand-contract path at a time

<a id="NeedsRechambering"></a>
### NeedsRechambering

```
bool weapon.NeedsRechambering(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/energize.cpp`
- Returns true if the weapon needs to be rechambered

<a id="OnStartBleedout"></a>
### OnStartBleedout

```
void player.OnStartBleedout( entity weapon )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/entity_script_ext.cpp`
- Notifies code that this player started bleeding out

<a id="OverrideTargetingCapacity"></a>
### OverrideTargetingCapacity

```
void player.OverrideTargetingCapacity( int capacity )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/entity_script_ext.cpp`
- Overrides how many AI may target this player

<a id="PhaseShiftBegin"></a>
### PhaseShiftBegin

```
void combatCharacter.PhaseShiftBegin( float warmupDuration, float duration, int phaseShiftType )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/shared/weapon_script_vars.cpp`
- Begins phase shift with warmup, duration, and type

<a id="PlantOnGround"></a>
### PlantOnGround

```
void player.PlantOnGround(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/translocation.cpp`
- Standing plant at the current origin after a floor teleport

<a id="Player_BeginSkydive"></a>
### Player_BeginSkydive

```
void player.Player_BeginSkydive( vector initialVelocity )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skydive.cpp`
- Begin freefall / skydive with the given seed velocity

<a id="Player_BeginSkywardLaunch"></a>
### Player_BeginSkywardLaunch

```
void player.Player_BeginSkywardLaunch( float slowSpeed, float slowTime, float fastSpeed, float fastTime )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- Begin the skyward climb envelope

<a id="Player_DeploySkywardLaunch"></a>
### Player_DeploySkywardLaunch

```
void player.Player_DeploySkywardLaunch( float upSpeed, float upTime )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- Begin skyward deploy with upward speed and duration

<a id="Player_EndSkywardLaunch"></a>
### Player_EndSkywardLaunch

```
void player.Player_EndSkywardLaunch(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- End skyward launch (interrupt)

<a id="Player_EnterUpdraft"></a>
### Player_EnterUpdraft

```
void player.Player_EnterUpdraft( float minShakeActivationHeight, float maxShakeActivationHeight, )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/trigger_updraft.cpp`
- Enter an updraft: six lift parameters from script (first trigger only)

<a id="Player_FinishArmoredLeap_Depricated"></a>
### Player_FinishArmoredLeap_Depricated

```
void player.Player_FinishArmoredLeap_Depricated(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Clears the script-driven armored leap state

<a id="Player_FinishDragRevive"></a>
### Player_FinishDragRevive

```
void player.Player_FinishDragRevive( entity reviveTarget )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/drag_revive.cpp`
- Ends the drag revive

<a id="Player_GetSkydiveStartTime"></a>
### Player_GetSkydiveStartTime

```
float player.Player_GetSkydiveStartTime(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns the time skydive started

<a id="Player_IsInsideUpdraftTrigger"></a>
### Player_IsInsideUpdraftTrigger

```
bool player.Player_IsInsideUpdraftTrigger(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/trigger_updraft.cpp`
- True while the player is inside one or more updraft triggers

<a id="Player_IsSkydiveAnticipating"></a>
### Player_IsSkydiveAnticipating

```
bool player.Player_IsSkydiveAnticipating(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns true if the player is about to land from skydive

<a id="Player_IsSkydiving"></a>
### Player_IsSkydiving

```
bool player.Player_IsSkydiving(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns true if the player is skydiving

<a id="Player_IsSkywardDiving"></a>
### Player_IsSkywardDiving

```
bool player.Player_IsSkywardDiving(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- True while freefalling from a skyward launch

<a id="Player_IsSkywardFollowing"></a>
### Player_IsSkywardFollowing

```
bool player.Player_IsSkywardFollowing(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- True while following a skyward leader

<a id="Player_IsSkywardLaunching"></a>
### Player_IsSkywardLaunching

```
bool player.Player_IsSkywardLaunching(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- True while skyward state is not idle

<a id="Player_JoinSkywardLaunch"></a>
### Player_JoinSkywardLaunch

```
void player.Player_JoinSkywardLaunch( entity leader, vector offset, float offsetSpeed )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- Follow a leader's skyward launch

<a id="Player_LeaveUpdraft"></a>
### Player_LeaveUpdraft

```
void player.Player_LeaveUpdraft(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/trigger_updraft.cpp`
- Leave an updraft trigger (refcount; last leave may hand off to skydive)

<a id="Player_SetArmoredLeapState_Depricated"></a>
### Player_SetArmoredLeapState_Depricated

```
void player.Player_SetArmoredLeapState_Depricated( int state )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Sets the script-driven armored leap state

<a id="Player_StartDragRevive"></a>
### Player_StartDragRevive

```
void player.Player_StartDragRevive( float outroDelayTime, entity reviveTarget )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/drag_revive.cpp`
- Starts dragging a downed ally while reviving them

<a id="Player_StopFollowSkywardLaunch"></a>
### Player_StopFollowSkywardLaunch

```
void player.Player_StopFollowSkywardLaunch( bool interrupt )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- Stop following a skyward launch

<a id="PlayerLaunch"></a>
### PlayerLaunch

```
void player.PlayerLaunch( vector launchVelocity, bool lock3pRotation )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Launches the player with the supplied velocity

<a id="PlayWeaponEffectNoCullReturnViewEffectHandle"></a>
### PlayWeaponEffectNoCullReturnViewEffectHandle

```
int weapon.PlayWeaponEffectNoCullReturnViewEffectHandle( asset effect1p, asset effect3p, string attachPoint, bool usePrimaryAttachPoint, int attachType )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Plays a weapon effect and returns the view effect handle

<a id="PortalGun_ClosePortals"></a>
### PortalGun_ClosePortals

```
void weapon.PortalGun_ClosePortals(  )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/slop/portal/server/weapon_portalgun.cpp`
- Closes this weapon owner's portal pair

<a id="PortalGun_Fire"></a>
### PortalGun_Fire

```
int weapon.PortalGun_Fire( int portalIndex, vector origin, vector dir )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/slop/portal/server/weapon_portalgun.cpp`
- Runs portal placement for this weapon's pair slot from a shot origin near the owner and a unit direction, returns ePortalPlaceResult

<a id="PushForcedStance"></a>
### PushForcedStance

```
int player.PushForcedStance( int stanceType )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Forces player into a stance, returns handle for removal

<a id="RecoilPractice_GetSessionStat"></a>
### RecoilPractice_GetSessionStat

```
float player.RecoilPractice_GetSessionStat( int stat )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/recoil_practice.cpp`
- Recoil practice session: 0 sprays, 1 mean control, 2 mean on target, 3 scored shots, 4 pooled control,

<a id="RecoilPractice_GetSpray"></a>
### RecoilPractice_GetSpray

```
float player.RecoilPractice_GetSpray( int index, int field )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/recoil_practice.cpp`
- One field of a recent scored spray, 0 the newest: 0 pattern, 1 shots, 2 control, 3/4 control pitch/yaw,

<a id="RecoilPractice_SetEnabled"></a>
### RecoilPractice_SetEnabled

```
void player.RecoilPractice_SetEnabled( bool enabled )
```
- kind method; VM SERVER; family Class methods; class player; source `src/slop/aimtrainer/server/recoil_practice.cpp`
- Scores this player's sprays for recoil practice; enabling starts a fresh session

<a id="RegisterBreachableGlassManager"></a>
### RegisterBreachableGlassManager

```
void entity.RegisterBreachableGlassManager( int idx )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Registers this breachable_glass_manager as manager idx (0..7); it then networks 100 pane healths.

<a id="RemoveForcedStance"></a>
### RemoveForcedStance

```
void player.RemoveForcedStance( int handle )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Removes a previously pushed forced stance by handle

<a id="RemoveGrenadeStatusFlag"></a>
### RemoveGrenadeStatusFlag

```
void projectile.RemoveGrenadeStatusFlag( int flag )
```
- kind method; VM SERVER; family Class methods; class projectile; source `src/game/server/translocation.cpp`
- Clears a grenade status flag bit

<a id="RemovePlayerClassMod"></a>
### RemovePlayerClassMod

```
void player.RemovePlayerClassMod( string mod )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/entity_script_ext.cpp`
- Removes one class mod from the player's current settings

<a id="SendScriptText"></a>
### SendScriptText

```
bool player.SendScriptText( int header, string text )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/scriptremotefunctions.cpp`
- Sends one printable line (<= 255 chars) to the client's CodeCallback_ServerScriptText

<a id="SendServerTextMessage"></a>
### SendServerTextMessage

```
bool player.SendServerTextMessage( string prefix, string message, bool adminMsg )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server.cpp`
- Sends a chat message to a player

<a id="SetActivateGlide"></a>
### SetActivateGlide

```
void player.SetActivateGlide( bool activate )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/glide.cpp`
- Starts (true) or ends (false) this player's script-activated glide

<a id="SetAimAssistAllowed"></a>
### SetAimAssistAllowed

```
void entity.SetAimAssistAllowed( bool allowed )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Allows or excludes this entity from controller aim assist (networked).

<a id="SetAmmoType"></a>
### SetAmmoType

```
void entity.SetAmmoType( int ammoType )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Sets the arsenal ammo type.

<a id="SetAreContentsTaken"></a>
### SetAreContentsTaken

```
void entity.SetAreContentsTaken( bool contentsTaken )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Flags this care package marker's best item as looted (networked; greys the map icon).

<a id="SetArePlayersInStrip"></a>
### SetArePlayersInStrip

```
void entity.SetArePlayersInStrip( bool inStrip )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: enemies inside the strip.

<a id="SetArmoredLeapState"></a>
### SetArmoredLeapState

```
void player.SetArmoredLeapState( int state )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Sets the armored leap animation state

<a id="SetBasePush"></a>
### SetBasePush

```
void player.SetBasePush( vector push )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/base_push.cpp`
- Sets the base velocity and keeps it moving the player on the ground; zero ends it

<a id="SetBlackholeIsStrongPulling"></a>
### SetBlackholeIsStrongPulling

```
void entity.SetBlackholeIsStrongPulling( bool isStrong )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Sets whether this blackhole applies the strong-pull bonus

<a id="SetBlackholeParams"></a>
### SetBlackholeParams

```
void entity.SetBlackholeParams( var strongPullAddlSpeed, var pullOuterSpeed, var pullInnerSpeed, )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Sets blackhole pull/move speeds and inner radius on a Heavy trigger

<a id="SetCanBeMeleedByOwner"></a>
### SetCanBeMeleedByOwner

```
void entity.SetCanBeMeleedByOwner( bool canBeMeleed )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Allows or blocks this entity being meleed by its own owner (networked).

<a id="SetChargeFracByIndex"></a>
### SetChargeFracByIndex

```
void entity.SetChargeFracByIndex( int index, float frac )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/cover_wall_charge_tracker.cpp`
- Sets the amped wall charge of a squad slot (0-5), clamped to 0 to 1.

<a id="SetClassVar"></a>
### SetClassVar

```
bool player.SetClassVar( string key, string value )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server.cpp`
- Change a variable in the player's class settings

<a id="SetConnectionQualityIndex"></a>
### SetConnectionQualityIndex

```
void player.SetConnectionQualityIndex( int index )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Overrides this player's replicated connection quality index (0-5)

<a id="SetConsoleBusy"></a>
### SetConsoleBusy

```
void entity.SetConsoleBusy( int console, bool busy )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Marks an arsenal console in use.

<a id="SetConsoleGeometry"></a>
### SetConsoleGeometry

```
void entity.SetConsoleGeometry( vector pos0, vector pos1, vector mins, vector maxs, float maxInteractAngle, vector angles )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Sets the arsenal consoles: world positions, box, max interact angle, entity angles.

<a id="SetCooldownTimeByIndex"></a>
### SetCooldownTimeByIndex

```
void entity.SetCooldownTimeByIndex( int index, float endTime )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Sets a prop_void_nexus cooldown end time for a squad slot.

<a id="SetCylinderRadius"></a>
### SetCylinderRadius

```
void entity.SetCylinderRadius( var radius )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Sets the entity's collision cylinder radius

<a id="SetDeathFieldIndex"></a>
### SetDeathFieldIndex

```
void player.SetDeathFieldIndex( int deathFieldIndex )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Sets the deathfield index for this player

<a id="SetDesiredYawDir"></a>
### SetDesiredYawDir

```
void CScriptMover.SetDesiredYawDir( vector dir )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Holds the mover facing dir until ClearDesiredYaw

<a id="SetDoubleJumpPowerEnabled"></a>
### SetDoubleJumpPowerEnabled

```
void player.SetDoubleJumpPowerEnabled( bool enabled )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/double_jump_power.cpp`
- Double jumps drain a full meter; landing or the recharge refills it

<a id="SetDriver"></a>
### SetDriver

```
void entity.SetDriver( entity player )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Mounts a player on this turret so dedi fire aims through the turret camera

<a id="SetEnableDoubleJump"></a>
### SetEnableDoubleJump

```
void entity.SetEnableDoubleJump( bool enable )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Sets whether this Heavy trigger grants a double jump on launch

<a id="SetEnableScriptAnimModifier"></a>
### SetEnableScriptAnimModifier

```
void entity.SetEnableScriptAnimModifier( bool enable )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Flags this entity's animation as script-driven (networked via m_animNetworkFlags).

<a id="SetExtraShieldHealth"></a>
### SetExtraShieldHealth

```
void player.SetExtraShieldHealth( int value )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Sets the player's extra shield health

<a id="SetExtraShieldTier"></a>
### SetExtraShieldTier

```
void player.SetExtraShieldTier( int value )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Sets the player's extra shield tier

<a id="SetGlideMeter"></a>
### SetGlideMeter

```
void player.SetGlideMeter( float meter )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/jetpack.cpp`
- Sets this player's jetpack / glide fuel meter

<a id="SetGracePeriod"></a>
### SetGracePeriod

```
void CBaseMissile.SetGracePeriod( float gracePeriod )
```
- kind method; VM SERVER; family Class methods; class CBaseMissile; source `src/game/server/missile_expand_contract.cpp`
- Missile passes through characters until the grace period ends

<a id="SetGravityLiftParams"></a>
### SetGravityLiftParams

```
void entity.SetGravityLiftParams( var upSpeed, var upAccel, var horizontalSpeed, var horizontalAccel, )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Sets gravity-lift speeds/accels/eject/hover parameters on a Heavy trigger

<a id="SetGroupNumber"></a>
### SetGroupNumber

```
void entity.SetGroupNumber( int group )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Sets the arsenal group number.

<a id="SetHasVaultKey"></a>
### SetHasVaultKey

```
void entity.SetHasVaultKey( bool hasVaultKey )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Flags this loot roller as carrying a vault key (networked; drives the red eye FX hints).

<a id="SetHeatValue"></a>
### SetHeatValue

```
void weapon.SetHeatValue( float value )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_heat.cpp`
- Sets the heat value (also sets heat value on last fire)

<a id="SetIgnoreMoveParentRotation"></a>
### SetIgnoreMoveParentRotation

```
void entity.SetIgnoreMoveParentRotation(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Stops this entity inheriting its move-parent's rotation (networked).

<a id="SetImpactEffectColorID"></a>
### SetImpactEffectColorID

```
void entity.SetImpactEffectColorID( int colorID )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Sets the palette colour ID this loot grabber tints its bullet impact FX with (networked).

<a id="SetInfiniteAmmoState"></a>
### SetInfiniteAmmoState

```
void weapon.SetInfiniteAmmoState( int state )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Sets the infinite ammo state of the weapon

<a id="SetInitialSpeed"></a>
### SetInitialSpeed

```
void CScriptMover.SetInitialSpeed( float speed, float decayTime )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Start speed, easing to the max speed over decayTime

<a id="SetIsVendingMachine"></a>
### SetIsVendingMachine

```
void entity.SetIsVendingMachine(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Marks this loot grabber as the firing range vending machine (networked).

<a id="SetItemCount"></a>
### SetItemCount

```
void entity.SetItemCount( int count )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Sets the arsenal item slots, 4 to 10.

<a id="SetItemFlavorGUID"></a>
### SetItemFlavorGUID

```
void entity.SetItemFlavorGUID( int guid )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Sets the cosmetic item flavor GUID replicated for this entity

<a id="SetItemRespawnDuration"></a>
### SetItemRespawnDuration

```
void entity.SetItemRespawnDuration( float duration )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Default respawn duration of the arsenal slots.

<a id="SetItemRespawnEndTime"></a>
### SetItemRespawnEndTime

```
void entity.SetItemRespawnEndTime( int index, float endTime )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Sets the respawn end time of an arsenal slot.

<a id="SetLaunchAirControlParams"></a>
### SetLaunchAirControlParams

```
void entity.SetLaunchAirControlParams( float speed, float accel )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Sets post-launch air-control speed and accel on a Heavy trigger

<a id="SetLaunchDelay"></a>
### SetLaunchDelay

```
void entity.SetLaunchDelay( float delay )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Sets the gravity-cannon charge window in seconds

<a id="SetLaunchTargetLocation"></a>
### SetLaunchTargetLocation

```
void entity.SetLaunchTargetLocation( vector target )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Solves launchDir/power from a landing location

<a id="SetLimitedAirControl"></a>
### SetLimitedAirControl

```
void entity.SetLimitedAirControl( bool limited )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/shared/weapon_script_vars.cpp`
- Restricts air control for the duration of this trigger's launch

<a id="SetLocalGravityStrength"></a>
### SetLocalGravityStrength

```
void player.SetLocalGravityStrength( float strength )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/entity_script_ext.cpp`
- Scales gravity for this player

<a id="SetLootGrabDist"></a>
### SetLootGrabDist

```
void entity.SetLootGrabDist( float dist )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Sets the radius this loot grabber pulls nearby loot from (networked).

<a id="SetLootIndex"></a>
### SetLootIndex

```
void entity.SetLootIndex( int lootIndex )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Sets the survival loot index this care package marker reveals (networked).

<a id="SetMainSpike"></a>
### SetMainSpike

```
void entity.SetMainSpike( entity mainSpike, float creationTime )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: core spike and its creation time.

<a id="SetMantleBoostProfile"></a>
### SetMantleBoostProfile

```
void player.SetMantleBoostProfile( float heightScale, float sprintScale )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/mantle_boost.cpp`
- Scales this player's full mantle boost jump height and exit sprint multiplier

<a id="SetMaxSpeed"></a>
### SetMaxSpeed

```
void CScriptMover.SetMaxSpeed( float speed )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Sets the max speed

<a id="SetMinimalHeightGround"></a>
### SetMinimalHeightGround

```
void CScriptMover.SetMinimalHeightGround( float height, float groundCheckDist, int traceMask = 0, int collisionGroup = 0 )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Hover height above ground

<a id="SetMoveToPositionGroundNonPhysics"></a>
### SetMoveToPositionGroundNonPhysics

```
void CScriptMover.SetMoveToPositionGroundNonPhysics( vector pos, entity groundEnt )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Sets the traversal goal, relative to groundEnt when it is a mover

<a id="SetNeverCrush"></a>
### SetNeverCrush

```
void entity.SetNeverCrush( bool neverCrush )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/entity_script_ext.cpp`
- When true, pushes involving this entity never crush

<a id="SetNonRewindMusicPack"></a>
### SetNonRewindMusicPack

```
void player.SetNonRewindMusicPack( int pack )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Sets the non-rewind music pack for this player

<a id="SetNonRewindRespawnTime"></a>
### SetNonRewindRespawnTime

```
void player.SetNonRewindRespawnTime( float time )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Sets the non-rewind respawn time for this player

<a id="SetOffhandSlotExtEHandle"></a>
### SetOffhandSlotExtEHandle

```
void player.SetOffhandSlotExtEHandle( int slot, int ehandle )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/shared/offhand_slots_ext.cpp`
- Writes the raw EHandle for SDK-extended offhand slot 6 or 7 into the

<a id="SetPlayerOverheatState"></a>
### SetPlayerOverheatState

```
void combatCharacter.SetPlayerOverheatState( bool state )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/server/player_overheat.cpp`
- Sets whether this combat character is currently overheating

<a id="SetProjectileTouchesOwnerTriggers"></a>
### SetProjectileTouchesOwnerTriggers

```
void projectile.SetProjectileTouchesOwnerTriggers( bool touch )
```
- kind method; VM SERVER; family Class methods; class projectile; source `src/game/server/translocation.cpp`
- Allows this projectile to touch triggers owned by its thrower

<a id="SetScriptFloat0"></a>
### SetScriptFloat0

```
void weapon.SetScriptFloat0( float value )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Sets extended script float 0 on this weapon

<a id="SetScriptInt1"></a>
### SetScriptInt1

```
void weapon.SetScriptInt1( int value )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Sets extended script int 1 on this weapon (range: -65536 to 65535)

<a id="SetScriptTime1"></a>
### SetScriptTime1

```
void weapon.SetScriptTime1( float value )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Sets extended script time 1 on this weapon

<a id="SetShadowShieldIsActive"></a>
### SetShadowShieldIsActive

```
void player.SetShadowShieldIsActive( bool isActive )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server_natives.cpp`
- Publishes whether this player currently has an active shadow shield (networked).

<a id="SetShieldHealthFromSource"></a>
### SetShieldHealthFromSource

```
void player.SetShieldHealthFromSource( int newHealth, int source )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Sets shield health and records the change source

<a id="SetSpecialItem"></a>
### SetSpecialItem

```
void entity.SetSpecialItem( int index, float duration )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/arsenal_prop.cpp`
- Gives an arsenal slot its own respawn duration, up to 4.

<a id="SetSpike"></a>
### SetSpike

```
void entity.SetSpike( int x, int y, entity ornull spikeParent, vector localOffset, vector localAngles )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: enables grid cell x (0-8), y (0-4) at parent origin + offset, angles in the parent frame.

<a id="SetSpikeEnabled"></a>
### SetSpikeEnabled

```
void entity.SetSpikeEnabled( int x, int y, bool enabled )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/spike_strip_info.cpp`
- spike_strip_info: toggles a grid cell.

<a id="SetStockpileMaxBonus"></a>
### SetStockpileMaxBonus

```
void weapon.SetStockpileMaxBonus( int bonus )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/weapon_stockpile_bonus.cpp`
- Raises this weapon's ammo_stockpile_max by bonus until set back to 0

<a id="SetTargetingLaserEnabled"></a>
### SetTargetingLaserEnabled

```
void weapon.SetTargetingLaserEnabled( bool enabled )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Sets this weapon's script-controlled targeting laser gate (m_targetingLaserEnabledScript)

<a id="SetTempshieldHealth"></a>
### SetTempshieldHealth

```
void player.SetTempshieldHealth( int value )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Sets the player's temp shield health

<a id="SetTier"></a>
### SetTier

```
void entity.SetTier( int tier )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Sets this loot roller's loot tier (networked; drives the client eye FX colour).

<a id="SettleStance"></a>
### SettleStance

```
void player.SettleStance(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/translocation.cpp`
- Puts the player in a settled standing stance without moving them

<a id="SetTrackEntityBlendInTimes"></a>
### SetTrackEntityBlendInTimes

```
void player.SetTrackEntityBlendInTimes( float totalDuration, float easeIn, float easeOut )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Sets third-person track-entity blend-in times (total, ease-in, ease-out).

<a id="SetTrackEntityBlendOutTime"></a>
### SetTrackEntityBlendOutTime

```
void player.SetTrackEntityBlendOutTime( float duration )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Sets third-person track-entity blend-out duration.

<a id="SetTrackEntityOffsetDistanceOverTime"></a>
### SetTrackEntityOffsetDistanceOverTime

```
void player.SetTrackEntityOffsetDistanceOverTime( float startDistance, float endDistance, float changeTime, int lerpType )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Lerps third-person track-entity camera distance.

<a id="SetTrackEntityOffsetDistanceOverTimeLogLerpGrowthFactor"></a>
### SetTrackEntityOffsetDistanceOverTimeLogLerpGrowthFactor

```
void player.SetTrackEntityOffsetDistanceOverTimeLogLerpGrowthFactor( int growthFactor )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Sets log-lerp growth factor for track-entity camera distance.

<a id="SetTrackEntityOffsetHeightOverTime"></a>
### SetTrackEntityOffsetHeightOverTime

```
void player.SetTrackEntityOffsetHeightOverTime( float startHeight, float endHeight, float changeTime, int lerpType )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Lerps third-person track-entity camera height.

<a id="SetTrackEntityOffsetHeightOverTimeLogLerpGrowthFactor"></a>
### SetTrackEntityOffsetHeightOverTimeLogLerpGrowthFactor

```
void player.SetTrackEntityOffsetHeightOverTimeLogLerpGrowthFactor( int growthFactor )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Sets log-lerp growth factor for track-entity camera height.

<a id="SetTrackEntityOffsetRight"></a>
### SetTrackEntityOffsetRight

```
void player.SetTrackEntityOffsetRight( float right )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Sets third-person track-entity camera right offset.

<a id="SetTrackEntityOffsetRightOverTime"></a>
### SetTrackEntityOffsetRightOverTime

```
void player.SetTrackEntityOffsetRightOverTime( float startRight, float endRight, float changeTime, int lerpType )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Lerps third-person track-entity camera right offset.

<a id="SetTrackEntityOffsetRightOverTimeLogLerpGrowthFactor"></a>
### SetTrackEntityOffsetRightOverTimeLogLerpGrowthFactor

```
void player.SetTrackEntityOffsetRightOverTimeLogLerpGrowthFactor( int growthFactor )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/track_entity.cpp`
- Sets log-lerp growth factor for track-entity camera right offset.

<a id="SetTranslocationFlightHold"></a>
### SetTranslocationFlightHold

```
void weapon.SetTranslocationFlightHold( bool hold )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/translocation.cpp`
- Keeps this toss weapon deployed while its projectile is in flight

<a id="SetupArtifact"></a>
### SetupArtifact

```
void weapon.SetupArtifact( int tier, string bladeSkinName, string powerSourceModifier, int componentChanged )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Sets up artifact visuals on the weapon

<a id="SetUseStateByIndex"></a>
### SetUseStateByIndex

```
void entity.SetUseStateByIndex( int index, bool used )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Sets the material harvester collected-state bit for a player index.

<a id="SetWallLaunchEnabled"></a>
### SetWallLaunchEnabled

```
void player.SetWallLaunchEnabled( bool enabled )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/wall_launch.cpp`
- Lets this player launch up a wall by jumping while climbing into it

<a id="SetWeaponCharmOrArtifactBladeGUID"></a>
### SetWeaponCharmOrArtifactBladeGUID

```
void weapon.SetWeaponCharmOrArtifactBladeGUID( int guid )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Sets the weapon charm or artifact blade GUID on this weapon

<a id="SetWeaponLockedSet"></a>
### SetWeaponLockedSet

```
void weapon.SetWeaponLockedSet( int lockedSet )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`
- Set the weapon's locked set

<a id="SetYawAccelerationScale"></a>
### SetYawAccelerationScale

```
void CScriptMover.SetYawAccelerationScale( float scale )
```
- kind method; VM SERVER; family Class methods; class CScriptMover; source `src/game/server/script_mover_traversal.cpp`
- Yaw turn rate in degrees per second

<a id="SimulateGrenadeImpactPos"></a>
### SimulateGrenadeImpactPos

```
vector weapon.SimulateGrenadeImpactPos( vector initialPositionOverride, vector velocityOverride, float durationOverride, int bounceCountOverride )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/vscript_server_placement.cpp`
- S3 native gap-fill: engine-backed ballistic step simulation returning the

<a id="Skydive_GetPlayerYaw"></a>
### Skydive_GetPlayerYaw

```
float player.Skydive_GetPlayerYaw(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns the skydive yaw the engine is holding for this player

<a id="Skydive_GetSpeed"></a>
### Skydive_GetSpeed

```
float player.Skydive_GetSpeed(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Returns the skydive speed the engine is holding for this player

<a id="Skydive_IsFromSkywardLaunch"></a>
### Skydive_IsFromSkywardLaunch

```
bool player.Skydive_IsFromSkywardLaunch(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- True if the current dive originated from skyward

<a id="Skydive_IsFromUpdraft"></a>
### Skydive_IsFromUpdraft

```
bool player.Skydive_IsFromUpdraft(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/trigger_updraft.cpp`
- True when the current skydive was handed off from an updraft

<a id="SkyDive_SetIsFromSkywardLaunch"></a>
### SkyDive_SetIsFromSkywardLaunch

```
void player.SkyDive_SetIsFromSkywardLaunch( bool fromSkyward )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/skyward.cpp`
- Mark the next freefall as originating from skyward

<a id="StartArmoredLeapAirDive"></a>
### StartArmoredLeapAirDive

```
void player.StartArmoredLeapAirDive( array< entity > ignoreEnts, float prepSpeed, float prepAccel, float diveSpeed, float diveAccel, )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Starts an armored leap that dives from the air to endPos

<a id="StartArmoredLeapDash"></a>
### StartArmoredLeapDash

```
void player.StartArmoredLeapDash( array< entity > ignoreEnts, float diveSpeed, float diveAccel, float prepDuration, float arrivalDuration, )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Starts an armored leap that dashes along the ground to endPos

<a id="StartArmoredLeapJump"></a>
### StartArmoredLeapJump

```
void player.StartArmoredLeapJump( array< entity > ignoreEnts, float jumpSpeed, float jumpAccel, float transitionSpeed, float transitionAccel, )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Starts an armored leap that climbs to airPos and dives to endPos

<a id="StartCustomActivityDetailed"></a>
### StartCustomActivityDetailed

```
bool weapon.StartCustomActivityDetailed( string activity, int flags, float forceDuration, string gestureActivity )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/server/weapon_custom_activity.cpp`; differs between VMs
- Starts a custom activity with a forced duration and an optional 3p gesture activity

<a id="StartCustomActivityDetailed"></a>
### StartCustomActivityDetailed

```
void weapon.StartCustomActivityDetailed( string activity, int flags, float duration, string thirdPersonActivity )
```
- kind method; VM SERVER; family Class methods; class weapon; source `src/game/shared/weapon_script_vars.cpp`; differs between VMs
- Starts a custom activity with detailed parameters

<a id="StartTeleport"></a>
### StartTeleport

```
void player.StartTeleport(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Marks the player as teleporting for dedicated scripts

<a id="SwapPrimaryWeaponsInSlots"></a>
### SwapPrimaryWeaponsInSlots

```
void player.SwapPrimaryWeaponsInSlots( int slotA, int slotB )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/entity_script_ext.cpp`
- Swaps the main weapons in two backpack slots; the weapon in hand stays raised

<a id="TakeOffhandWeapon"></a>
### TakeOffhandWeapon

```
void combatCharacter.TakeOffhandWeapon( int offhandIndex )
```
- kind method; VM SERVER; family Class methods; class combatCharacter; source `src/game/shared/weapon_script_vars.cpp`
- Take the offhand weapon in the specified slot.

<a id="TriggerAndTouchOwnerTouchedTriggers"></a>
### TriggerAndTouchOwnerTouchedTriggers

```
void projectile.TriggerAndTouchOwnerTouchedTriggers(  )
```
- kind method; VM SERVER; family Class methods; class projectile; source `src/game/server/translocation.cpp`
- Replays trigger touches the projectile accumulated onto the owner

<a id="TrySelectOffhand"></a>
### TrySelectOffhand

```
void player.TrySelectOffhand( int offhandIndex )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Requests the engine to select an offhand weapon by index

<a id="UnfreezeHudControlsOnServer"></a>
### UnfreezeHudControlsOnServer

```
void player.UnfreezeHudControlsOnServer(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/vscript_server.cpp`
- Restores the player's look input

<a id="UpdateArmoredLeapEndPos"></a>
### UpdateArmoredLeapEndPos

```
void player.UpdateArmoredLeapEndPos( vector endPos )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/server/armored_leap.cpp`
- Moves the destination of the armored leap

<a id="UpdateLaserSightColor"></a>
### UpdateLaserSightColor

```
void player.UpdateLaserSightColor(  )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/shared/weapon_script_vars.cpp`
- Applies this player's laserSightColor/laserSightColorCustomized userinfo ConVars to the networked entity fields

<a id="UpdateLastTimeDamaged"></a>
### UpdateLastTimeDamaged

```
void player.UpdateLastTimeDamaged( entity attacker )
```
- kind method; VM SERVER; family Class methods; class player; source `src/game/client/vscript_player.cpp`
- Updates the player damage timestamp buckets from a damage attacker

<a id="Vehicle_GetForwardSpeed"></a>
### Vehicle_GetForwardSpeed

```
float entity.Vehicle_GetForwardSpeed(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/hover_vehicle.cpp`
- Forward-axis speed.

<a id="Zipline_GetRopeColorModulation"></a>
### Zipline_GetRopeColorModulation

```
vector entity.Zipline_GetRopeColorModulation(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns the zipline rope colour modulation.

<a id="Zipline_IsCurvedZipline"></a>
### Zipline_IsCurvedZipline

```
bool entity.Zipline_IsCurvedZipline(  )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Returns true if this zipline uses the S21 curved zipline path.

<a id="Zipline_SetRopeColorModulation"></a>
### Zipline_SetRopeColorModulation

```
void entity.Zipline_SetRopeColorModulation( vector color )
```
- kind method; VM SERVER; family Class methods; class entity; source `src/game/server/vscript_server_natives.cpp`
- Sets the zipline rope colour modulation.
