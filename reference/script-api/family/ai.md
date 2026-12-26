# S30 script API reference

## Family: ai (313 entries)

<a id="__GetWeaponModel"></a>
### __GetWeaponModel

```
asset __GetWeaponModel( weapon )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="AddCallback_OnSpiderEggDamaged"></a>
### AddCallback_OnSpiderEggDamaged

```
void AddCallback_OnSpiderEggDamaged( SpiderEggData eggData, void functionref( entity, var ) callbackFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="AddCallback_OnSpiderEggKilled"></a>
### AddCallback_OnSpiderEggKilled

```
void AddCallback_OnSpiderEggKilled( SpiderEggData eggData, void functionref( entity, var ) callbackFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="AddNPCCallback_OnGarbageCollected"></a>
### AddNPCCallback_OnGarbageCollected

```
void AddNPCCallback_OnGarbageCollected( entity ent, void functionref( entity ent ) func )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_garbage_collection.gnut`

<a id="AI_Loot_SpawnReward"></a>
### AI_Loot_SpawnReward

```
array<string> AI_Loot_SpawnReward( entity npc, AILootSpawnParams params, var damageInfo )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_loot.gnut`

<a id="AiDrone_Init"></a>
### AiDrone_Init

```
void AiDrone_Init(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`

<a id="AILootSpawnParams"></a>
### AILootSpawnParams

```
struct AILootSpawnParams
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_ai_loot.gnut`

```
string playlistVarPrefix
bool ammoDropEnabled
float ordnanceChance
float helmetChance
float consumableChance
float epicConsumableChance
float ammoRatio
float attachmentDropChance
float ammoRadius
vector center
float lootRadius
bool functionref( vector, vector, AILootSpawnParams ) InRangeForLootFunc
table<int, TeamLootTracker> lootTrackers
```

<a id="AimFreeroam_AttachJetTrails"></a>
### AimFreeroam_AttachJetTrails

```
void AimFreeroam_AttachJetTrails( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_CreateScriptMover"></a>
### AimFreeroam_CreateScriptMover

```
entity AimFreeroam_CreateScriptMover( vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Shared freeroam helpers (Floating / Skydiving / Smoothbot)

<a id="AimFreeroam_FloatingTargetLoop"></a>
### AimFreeroam_FloatingTargetLoop

```
void AimFreeroam_FloatingTargetLoop( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Floating Target -- immortal dummy in front of player; damage kicks it around

<a id="AimFreeroam_OnFloatingDummyDamaged"></a>
### AimFreeroam_OnFloatingDummyDamaged

```
void AimFreeroam_OnFloatingDummyDamaged( entity dummy, var damageInfo )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Immortal + random lateral/forward kick (Flowstate OnFloatingDummyDamaged). Entity-scoped only. Pad HP before the hit can kill (same idea as ImmortalDummy_OnDamaged), then refill.

<a id="AimFreeroam_PickPopcornOpenPos"></a>
### AimFreeroam_PickPopcornOpenPos

```
AimTrainerSpawnSpot AimFreeroam_PickPopcornOpenPos( entity player, array<entity> live )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Prefer clear ring slots around the player (sep from live, flat ground, free hull).

<a id="AimFreeroam_PickRingPos"></a>
### AimFreeroam_PickRingPos

```
vector AimFreeroam_PickRingPos( entity player, array<entity> live, float radius )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_PickTargetSwitchFovPos"></a>
### AimFreeroam_PickTargetSwitchFovPos

```
AimTrainerSpawnSpot AimFreeroam_PickTargetSwitchFovPos( entity player, array<entity> live )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Ground points inside the player's view cone (same primitives as Smoothbot / PlayerCanSeePos). Spreads across FOV sectors by live count so the pack is not clustered on one side.

<a id="AimFreeroam_PlaySkyDiveAnims"></a>
### AimFreeroam_PlaySkyDiveAnims

```
void AimFreeroam_PlaySkyDiveAnims( entity dummy, vector locationEnd )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Training dummy model has no freefall activities -- sounds only (no Anim_ScriptedPlay*).

<a id="AimFreeroam_PopcornBounceThink"></a>
### AimFreeroam_PopcornBounceThink

```
void AimFreeroam_PopcornBounceThink( entity ai, entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- WaitFrame near-ground check, then SetVelocity hop (Flowstate CreateDummyPopcornChallenge). Cooldown + stuck cull stop permanent JumpPad_LaunchPlayer_3p spam when velocity cannot free the dummy.

<a id="AimFreeroam_PopcornLoop"></a>
### AimFreeroam_PopcornLoop

```
void AimFreeroam_PopcornLoop( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Radial bounce dummies -- Flowstate CreateDummyPopcornChallenge: SetVelocity on ground only. Engine gravity owns the arc. Stuck hops are culled; loop respawns into open space.

<a id="AimFreeroam_RegisterOwnedDummy"></a>
### AimFreeroam_RegisterOwnedDummy

```
bool AimFreeroam_RegisterOwnedDummy( entity player, entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_RestartScenario"></a>
### AimFreeroam_RestartScenario

```
void AimFreeroam_RestartScenario( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Kill this player's freeroam threads + dummies, then re-enter the remembered scenario. Does NOT touch challenge timer / client HUD (caller owns that).

<a id="AimFreeroam_SkydivingDive"></a>
### AimFreeroam_SkydivingDive

```
void AimFreeroam_SkydivingDive( entity dummy, entity player, array<entity> live )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SkydivingLoop"></a>
### AimFreeroam_SkydivingLoop

```
void AimFreeroam_SkydivingLoop( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Skydiving Targets -- high spawn, script_mover dive to ground ring, land = destroy

<a id="AimFreeroam_SmoothbotApproachAngle"></a>
### AimFreeroam_SmoothbotApproachAngle

```
float AimFreeroam_SmoothbotApproachAngle( float current, float target, float maxDelta )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SmoothbotLocalToWorld"></a>
### AimFreeroam_SmoothbotLocalToWorld

```
vector AimFreeroam_SmoothbotLocalToWorld( vector eye, float yawDeg, float pitchDeg, vector localPos )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SmoothbotLoop"></a>
### AimFreeroam_SmoothbotLoop

```
void AimFreeroam_SmoothbotLoop( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Smoothbot -- curved motion inside a front box (soft walls + mild steer). Hard wall flips = straight lines + sharp corners. Soft fields + steering = curves. Subtle speed sine. Overlapping NonPhysicsMoveTo keeps glide clean.

<a id="AimFreeroam_SmoothbotMovement"></a>
### AimFreeroam_SmoothbotMovement

```
void AimFreeroam_SmoothbotMovement( entity dummy, entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SmoothbotOnDamaged"></a>
### AimFreeroam_SmoothbotOnDamaged

```
void AimFreeroam_SmoothbotOnDamaged( entity dummy, var damageInfo )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SmoothbotRandomSteer"></a>
### AimFreeroam_SmoothbotRandomSteer

```
vector AimFreeroam_SmoothbotRandomSteer(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SmoothbotStep"></a>
### AimFreeroam_SmoothbotStep

```
array<vector> AimFreeroam_SmoothbotStep( vector pos, vector vel, vector steer, float dt, float speed )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Curved step: soft walls + steer + subtle speed. Returns [pos, vel].

<a id="AimFreeroam_SmoothbotWallPush"></a>
### AimFreeroam_SmoothbotWallPush

```
float AimFreeroam_SmoothbotWallPush( float p, float half, float margin, float force )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Soft force from one axis when inside the wall margin (smooth turn, not a flip).

<a id="AimFreeroam_SpawnFloatingDummy"></a>
### AimFreeroam_SpawnFloatingDummy

```
entity AimFreeroam_SpawnFloatingDummy( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SpawnPopcornDummy"></a>
### AimFreeroam_SpawnPopcornDummy

```
entity AimFreeroam_SpawnPopcornDummy( entity player, array<entity> live )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SpawnSkydivingDummy"></a>
### AimFreeroam_SpawnSkydivingDummy

```
entity AimFreeroam_SpawnSkydivingDummy( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_SpawnSmoothbotDummy"></a>
### AimFreeroam_SpawnSmoothbotDummy

```
entity AimFreeroam_SpawnSmoothbotDummy( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_StopGroundPlant"></a>
### AimFreeroam_StopGroundPlant

```
void AimFreeroam_StopGroundPlant( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_TargetSwitchLoop"></a>
### AimFreeroam_TargetSwitchLoop

```
void AimFreeroam_TargetSwitchLoop( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Up to 4 standing strafers in the player's FOV cone; refill on kill (SwapFocus shape). Spawns use EyeAngles + PlayerCanSeePos so damage/kills score on-screen.

<a id="AimFreeroam_TargetSwitchWatcher"></a>
### AimFreeroam_TargetSwitchWatcher

```
void AimFreeroam_TargetSwitchWatcher( entity ai, entity player, array<entity> live )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimFreeroam_TrackEnt"></a>
### AimFreeroam_TrackEnt

```
void AimFreeroam_TrackEnt( entity ent )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Legacy name kept for call sites that still untrack; ownership is AimTrainer_RegisterDummy.

<a id="AimFreeroam_UntrackEnt"></a>
### AimFreeroam_UntrackEnt

```
void AimFreeroam_UntrackEnt( entity ent )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AIMTRAINER_BODY_MASK"></a>
### AIMTRAINER_BODY_MASK

```
const int AIMTRAINER_BODY_MASK = TRACE_MASK_PLAYERSOLID | TRACE_MASK_NPCSOLID | TRACE_MASK_SOLID
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimTrainer_CheckSpawnSpot"></a>
### AimTrainer_CheckSpawnSpot

```
AimTrainerSpawnSpot AimTrainer_CheckSpawnSpot( entity owner, vector pos, bool needSight )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- A standing hull rests on walkable floor at pos, the owner can see its chest, and it is clear of the owner. Collision meshes are hollow, so a hull can fit inside a rock; only the sight line proves the spot is on the owner's side.

<a id="AIMTRAINER_CROSSHAIR_RANGE"></a>
### AIMTRAINER_CROSSHAIR_RANGE

```
const float AIMTRAINER_CROSSHAIR_RANGE = 8000.0
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimTrainer_FindSpawnSpot"></a>
### AimTrainer_FindSpawnSpot

```
AimTrainerSpawnSpot AimTrainer_FindSpawnSpot( entity owner, vector want, bool needSight = true )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- The wanted point first, then rings around it, nearest first, each ring starting on the side facing the owner.

<a id="AimTrainer_FindViewSpawnOrigin"></a>
### AimTrainer_FindViewSpawnOrigin

```
vector ornull AimTrainer_FindViewSpawnOrigin( entity owner )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Clear standing spot where the owner is looking, or null. For scripts that compile before this file and cannot name AimTrainerSpawnSpot.

<a id="AimTrainer_HullPathClear"></a>
### AimTrainer_HullPathClear

```
bool AimTrainer_HullPathClear( vector from, vector to )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Airborne targets: the hull sweeps from `from` to `to` without touching the world.

<a id="AimTrainer_TargetsStatic"></a>
### AimTrainer_TargetsStatic

```
bool AimTrainer_TargetsStatic( entity owner )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Strafing switched off by the owner: targets hold still and keep facing them.

<a id="AimTrainer_TraceFloor"></a>
### AimTrainer_TraceFloor

```
TraceResults AimTrainer_TraceFloor( vector pos, float up, float down, array<entity> ignore )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Floor under pos. The probe starts under the first ceiling above pos, never inside it: a trace that starts in solid ends where it started.

<a id="AimTrainer_ViewSpot"></a>
### AimTrainer_ViewSpot

```
vector AimTrainer_ViewSpot( entity owner, float maxDist, bool flat )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Point along the owner's view (flat = yaw only), pulled back off whatever the view hits so the search starts on the owner's side of it.

<a id="AIMTRAINER_WORLD_MASK"></a>
### AIMTRAINER_WORLD_MASK

```
const int AIMTRAINER_WORLD_MASK = TRACE_MASK_PLAYERSOLID_BRUSHONLY | TRACE_MASK_NPCSOLID_BRUSHONLY | TRACE_MASK_SOLID_BRUSHONLY
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_utility.gnut`
- Map contents split into player-clip, npc-clip and plain-solid classes, so no single TRACE_MASK_* covers everything a target must stay out of.

<a id="AimTrainerSpawnSpot"></a>
### AimTrainerSpawnSpot

```
struct AimTrainerSpawnSpot
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_ai_utility.gnut`

```
vector origin
bool ok
```

<a id="AimTrainerStrafer_AbsorbLethal"></a>
### AimTrainerStrafer_AbsorbLethal

```
void AimTrainerStrafer_AbsorbLethal( entity ent, var damageInfo )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Runs before the hit lands. A lethal hit refills the target and is then capped to leave 1 HP, so damage numbers stay real for nearly every hit.

<a id="AimTrainerStrafer_OnDamaged"></a>
### AimTrainerStrafer_OnDamaged

```
void AimTrainerStrafer_OnDamaged( entity npc, var damageInfo )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimTrainerStrafer_OnPostDamaged"></a>
### AimTrainerStrafer_OnPostDamaged

```
void AimTrainerStrafer_OnPostDamaged( entity npc, var damageInfo )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimTrainerStrafer_RegenThink"></a>
### AimTrainerStrafer_RegenThink

```
void AimTrainerStrafer_RegenThink( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AimTrainerStrafer_SetGod"></a>
### AimTrainerStrafer_SetGod

```
void AimTrainerStrafer_SetGod( entity npc, bool on )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Infinite health for strafing bots: real damage path (client hit callbacks still fire), lethal hits land at 1 HP, idle refills to the spawn-time pool. AddEntityCallback asserts on a duplicate and that shuts the host down.

<a id="AiSoldiers_Init"></a>
### AiSoldiers_Init

```
void AiSoldiers_Init(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="AiSpawn_Init"></a>
### AiSpawn_Init

```
void AiSpawn_Init(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="AiSpectre_Init"></a>
### AiSpectre_Init

```
void AiSpectre_Init(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spectre.gnut`

<a id="AiUtility_Init"></a>
### AiUtility_Init

```
void AiUtility_Init(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="AnimateAirdropPod"></a>
### AnimateAirdropPod

```
void AnimateAirdropPod( entity dropPod, vector origin, vector angles, string animationName )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="AssaultOrigin"></a>
### AssaultOrigin

```
void AssaultOrigin( entity guy, vector origin, float radius = STANDARDGOALRADIUS )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="AutoSquadnameAssignment"></a>
### AutoSquadnameAssignment

```
void AutoSquadnameAssignment( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="BotHardStrafeMovementPatternThread"></a>
### BotHardStrafeMovementPatternThread

```
void BotHardStrafeMovementPatternThread( entity bot, entity target )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Human-like hard strafe brain: mix sides, stutters, holds, depth steps, crouch, tempo spikes + unstuck. Anti-oscillation: consecutive short L<->R with low net travel forces depth/long-commit breakout.

<a id="BotStrafeMovementPatternThread"></a>
### BotStrafeMovementPatternThread

```
void BotStrafeMovementPatternThread( entity bot, float forwardMove, entity target, float waitMin, float waitMax )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Purpose: Thread -- continuous right/left strafe pattern (Flowstate StrafeMovement)

<a id="CleanupDroppod"></a>
### CleanupDroppod

```
void CleanupDroppod( entity pod, float delay )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="ClearFollowBehavior"></a>
### ClearFollowBehavior

```
void ClearFollowBehavior( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="ClientCommand_SpawnViewGrunt"></a>
### ClientCommand_SpawnViewGrunt

```
void ClientCommand_SpawnViewGrunt( entity player, array<string> args )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="CodeCallback_OnScriptedNPCTouchPropDynamic"></a>
### CodeCallback_OnScriptedNPCTouchPropDynamic

```
void CodeCallback_OnScriptedNPCTouchPropDynamic( entity npc, entity prop )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="CombatTracker"></a>
### CombatTracker

```
void CombatTracker( entity guy, table master )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="CommonMinionInit"></a>
### CommonMinionInit

```
void CommonMinionInit( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`
- common init for grunts and spectres

<a id="CommonNPCOnSpawned"></a>
### CommonNPCOnSpawned

```
void CommonNPCOnSpawned( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn_content.gnut`

<a id="CreateArcTitan"></a>
### CreateArcTitan

```
entity CreateArcTitan( int team, vector origin, vector angles, array<string> settingsMods = [] )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateAtlas"></a>
### CreateAtlas

```
entity CreateAtlas( int team, vector origin, vector angles, array<string> settingsMods = [] )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateBT"></a>
### CreateBT

```
entity CreateBT( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateDroneSquadString"></a>
### CreateDroneSquadString

```
string CreateDroneSquadString( entity owner )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`

<a id="CreateDropPod"></a>
### CreateDropPod

```
entity CreateDropPod( vector origin = <0,0,0>, vector angles = <0,0,0> )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="CreateDummy"></a>
### CreateDummy

```
entity CreateDummy( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateElitePilot"></a>
### CreateElitePilot

```
entity CreateElitePilot( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateElitePilotAssassin"></a>
### CreateElitePilotAssassin

```
entity CreateElitePilotAssassin( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateFragDrone"></a>
### CreateFragDrone

```
entity CreateFragDrone( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateFragDroneCan"></a>
### CreateFragDroneCan

```
entity CreateFragDroneCan( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateGenericDrone"></a>
### CreateGenericDrone

```
entity CreateGenericDrone( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateGunship"></a>
### CreateGunship

```
entity CreateGunship( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateHenchTitan"></a>
### CreateHenchTitan

```
entity CreateHenchTitan( string titanType, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateInfected"></a>
### CreateInfected

```
entity CreateInfected( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateJungleSpider"></a>
### CreateJungleSpider

```
entity CreateJungleSpider( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateMarvin"></a>
### CreateMarvin

```
entity CreateMarvin( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateNPC"></a>
### CreateNPC

```
entity CreateNPC( string baseClass, int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateNPCFromAISettings"></a>
### CreateNPCFromAISettings

```
entity CreateNPCFromAISettings( string aiSettings, int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateNPCTitan"></a>
### CreateNPCTitan

```
entity CreateNPCTitan( string settings, int team, vector origin, vector angles, array<string> settingsMods = [] )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateOgre"></a>
### CreateOgre

```
entity CreateOgre( int team, vector origin, vector angles, array<string> settingsMods = [] )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreatePlasmaDrone"></a>
### CreatePlasmaDrone

```
entity CreatePlasmaDrone( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateProwler"></a>
### CreateProwler

```
entity CreateProwler( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateRocketDrone"></a>
### CreateRocketDrone

```
entity CreateRocketDrone( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateRocketDroneGrunt"></a>
### CreateRocketDroneGrunt

```
entity CreateRocketDroneGrunt( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateShieldDrone"></a>
### CreateShieldDrone

```
entity CreateShieldDrone( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateShieldDroneGrunt"></a>
### CreateShieldDroneGrunt

```
entity CreateShieldDroneGrunt( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateSingleDroneRope"></a>
### CreateSingleDroneRope

```
entity CreateSingleDroneRope( entity drone, string attachTag, bool dangling = true )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`

<a id="CreateSoldier"></a>
### CreateSoldier

```
entity CreateSoldier( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateSpectre"></a>
### CreateSpectre

```
entity CreateSpectre( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateSpider"></a>
### CreateSpider

```
entity CreateSpider( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateStalker"></a>
### CreateStalker

```
entity CreateStalker( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateStryder"></a>
### CreateStryder

```
entity CreateStryder( int team, vector origin, vector angles, array<string> settingsMods = [] )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateSuperSpectre"></a>
### CreateSuperSpectre

```
entity CreateSuperSpectre( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateSupSpectre"></a>
### CreateSupSpectre

```
entity CreateSupSpectre( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateWorkerDrone"></a>
### CreateWorkerDrone

```
entity CreateWorkerDrone( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateZombieStalker"></a>
### CreateZombieStalker

```
entity CreateZombieStalker( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="CreateZombieStalkerMossy"></a>
### CreateZombieStalkerMossy

```
entity CreateZombieStalkerMossy( int team, vector origin, vector angles )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="DEN_MODEL"></a>
### DEN_MODEL

```
const asset DEN_MODEL = $" "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="DEV_AimFreeroam_FloatingTarget"></a>
### DEV_AimFreeroam_FloatingTarget

```
void DEV_AimFreeroam_FloatingTarget( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DEV_AimFreeroam_Popcorn"></a>
### DEV_AimFreeroam_Popcorn

```
void DEV_AimFreeroam_Popcorn( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DEV_AimFreeroam_Skydiving"></a>
### DEV_AimFreeroam_Skydiving

```
void DEV_AimFreeroam_Skydiving( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DEV_AimFreeroam_Smoothbot"></a>
### DEV_AimFreeroam_Smoothbot

```
void DEV_AimFreeroam_Smoothbot( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DEV_AimFreeroam_StopAll"></a>
### DEV_AimFreeroam_StopAll

```
void DEV_AimFreeroam_StopAll( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Stops only THIS player's freeroam/challenge/dummies (multiplayer-safe).

<a id="DEV_AimFreeroam_TargetSwitch"></a>
### DEV_AimFreeroam_TargetSwitch

```
void DEV_AimFreeroam_TargetSwitch( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DEV_SpawnImmortalDummieAtCrosshair"></a>
### DEV_SpawnImmortalDummieAtCrosshair

```
entity DEV_SpawnImmortalDummieAtCrosshair( entity player, int shieldLevel = 0 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DEV_SpawnTrainingDummieAtCrosshair"></a>
### DEV_SpawnTrainingDummieAtCrosshair

```
entity DEV_SpawnTrainingDummieAtCrosshair( entity player, int shieldLevel = 0 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DEV_SpawnWeaponAtCrosshair"></a>
### DEV_SpawnWeaponAtCrosshair

```
void DEV_SpawnWeaponAtCrosshair( string weaponName, array<string> mods = [] )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DEV_TeleportAllBotsToCrosshair"></a>
### DEV_TeleportAllBotsToCrosshair

```
void DEV_TeleportAllBotsToCrosshair( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DEV_TeleportAllPlayersTo"></a>
### DEV_TeleportAllPlayersTo

```
void DEV_TeleportAllPlayersTo( vector pos )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DEV_TeleportAllPlayersToCrosshair"></a>
### DEV_TeleportAllPlayersToCrosshair

```
void DEV_TeleportAllPlayersToCrosshair( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="Disable_IMC"></a>
### Disable_IMC

```
void Disable_IMC(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="Disable_MILITIA"></a>
### Disable_MILITIA

```
void Disable_MILITIA(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="disable_new_npcs"></a>
### disable_new_npcs

```
void disable_new_npcs(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`
- //hack - we want to toggle new AI on and off through the dev menu even though playlist defaults to use them all the time

<a id="disable_npcs"></a>
### disable_npcs

```
void disable_npcs(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="DisableAutoPopulate"></a>
### DisableAutoPopulate

```
void DisableAutoPopulate( int team )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="DisableMinionUsesHeavyWeapons"></a>
### DisableMinionUsesHeavyWeapons

```
void DisableMinionUsesHeavyWeapons( entity soldier )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="DisconnectAllBots"></a>
### DisconnectAllBots

```
void DisconnectAllBots(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="DroneDialogue"></a>
### DroneDialogue

```
void DroneDialogue( entity drone, string event, entity player = null )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`

<a id="DroneGruntThink"></a>
### DroneGruntThink

```
void DroneGruntThink( entity npc, string aiSettings )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`
- DroneGrunt deploys drone after cooldown when drone is destroyed

<a id="DroneOnLeeched"></a>
### DroneOnLeeched

```
void DroneOnLeeched( entity drone, entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`

<a id="DropPod_ClearLandingZone"></a>
### DropPod_ClearLandingZone

```
void DropPod_ClearLandingZone( vector pos, entity inflictor, float innerRadius, float outerRadius, bool debugDraw = false )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="DropPod_Init"></a>
### DropPod_Init

```
void DropPod_Init(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="DroppodActivate"></a>
### DroppodActivate

```
void DroppodActivate( entity pod )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="DropPodOnImpactFXAndShake"></a>
### DropPodOnImpactFXAndShake

```
void DropPodOnImpactFXAndShake( entity droppod )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="DroppodStruct"></a>
### DroppodStruct

```
struct DroppodStruct
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_droppod.gnut`

```
entity door
bool openDoor = false
int numGuys = 0
int flags = 0
```

<a id="Dummie_Behavior_StayInPlace_Thread"></a>
### Dummie_Behavior_StayInPlace_Thread

```
void Dummie_Behavior_StayInPlace_Thread( entity dummie, vector homePos, vector homeAngles, bool canStandParm, bool canCrouchParm, float intervalMin, float intervalMax )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="Dummie_Behavior_Strafe_Thread"></a>
### Dummie_Behavior_Strafe_Thread

```
void Dummie_Behavior_Strafe_Thread( entity dummie, vector homePos, vector homeAngles, bool canStandParm, bool canCrouchParm, float intervalMin, float intervalMax )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="Dummie_Choose_And_Perform_Behavior"></a>
### Dummie_Choose_And_Perform_Behavior

```
void Dummie_Choose_And_Perform_Behavior( entity dummie, table< int, bool > behaviorBools )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="Dummie_Choose_And_Perform_Behavior_BySpawnPoint"></a>
### Dummie_Choose_And_Perform_Behavior_BySpawnPoint

```
void Dummie_Choose_And_Perform_Behavior_BySpawnPoint( entity dummie, entity spawnPt, table< int, bool > behaviorSettings )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="Dummie_Init"></a>
### Dummie_Init

```
void Dummie_Init(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="Dummie_SetModifierAndUpdate"></a>
### Dummie_SetModifierAndUpdate

```
void Dummie_SetModifierAndUpdate( entity dummie, int mod, bool value )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DUMMIE_SOUND_DESPAWN"></a>
### DUMMIE_SOUND_DESPAWN

```
const string DUMMIE_SOUND_DESPAWN = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DUMMIE_SOUND_SPAWN"></a>
### DUMMIE_SOUND_SPAWN

```
const string DUMMIE_SOUND_SPAWN = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DUMMIE_SOUND_SPAWNNEW"></a>
### DUMMIE_SOUND_SPAWNNEW

```
const string DUMMIE_SOUND_SPAWNNEW = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DummieDespawn"></a>
### DummieDespawn

```
void DummieDespawn( entity dummie )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DummieFX_Despawn"></a>
### DummieFX_Despawn

```
void DummieFX_Despawn( entity dummie )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DummieFX_Spawn_Thread"></a>
### DummieFX_Spawn_Thread

```
void DummieFX_Spawn_Thread( entity dummie, bool doSpawnFX = true, bool doDummieHighlight = true )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DummieTargeting_RegisterPlayer"></a>
### DummieTargeting_RegisterPlayer

```
void DummieTargeting_RegisterPlayer( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="DummieTargeting_UnregisterPlayer"></a>
### DummieTargeting_UnregisterPlayer

```
void DummieTargeting_UnregisterPlayer( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="eDropPodFlag"></a>
### eDropPodFlag

```
enum eDropPodFlag
```
- kind script; VM SERVER; family ai; enum; source `scripts/vscripts/ai/_droppod.gnut`

```
NONE = 0
DISSOLVE_AFTER_DISEMBARKS = (1<<0)
SHOULD_PUSH_PLAYERS = (1<<1)
SHOULD_DAMAGE_PLAYERS = (1<<2)
SHOULD_ALWAYS_EXPLODE_DOOR = (1<<3)
TAKES_DAMAGE = (1<<4)
```

<a id="eEggSpawnMode"></a>
### eEggSpawnMode

```
enum eEggSpawnMode
```
- kind script; VM SERVER; family ai; enum; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

```
CEILING
WALL
GROUND
```

<a id="eEggState"></a>
### eEggState

```
enum eEggState
```
- kind script; VM SERVER; family ai; enum; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

```
WHOLE
HATCHED
```

<a id="EGG_HATCHED_MODEL"></a>
### EGG_HATCHED_MODEL

```
const asset EGG_HATCHED_MODEL = $" "
```
- kind script; VM SERVER, CLIENT; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="EGG_WHOLE_MODEL"></a>
### EGG_WHOLE_MODEL

```
const asset EGG_WHOLE_MODEL = $" "
```
- kind script; VM SERVER, CLIENT; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="EnableAutoPopulate"></a>
### EnableAutoPopulate

```
void EnableAutoPopulate( int team )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="FindSpawnPointForNpcCallin"></a>
### FindSpawnPointForNpcCallin

```
SpawnPointFP FindSpawnPointForNpcCallin( entity npc, asset model, string anim )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FRDummie_ApplyInvincible"></a>
### FRDummie_ApplyInvincible

```
void FRDummie_ApplyInvincible( entity npc, bool on )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="FRDummie_ApplyInvincibleInRealm"></a>
### FRDummie_ApplyInvincibleInRealm

```
void FRDummie_ApplyInvincibleInRealm( int realm )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="FX_DEN_EXIT_TELL"></a>
### FX_DEN_EXIT_TELL

```
const asset FX_DEN_EXIT_TELL = $" "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="FX_EGG_CEILING_SPAWN"></a>
### FX_EGG_CEILING_SPAWN

```
const asset FX_EGG_CEILING_SPAWN = $" "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="FX_EGG_EXPLOSION"></a>
### FX_EGG_EXPLOSION

```
const asset FX_EGG_EXPLOSION = $" "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="FX_PROWLER_SPAWN_TELL"></a>
### FX_PROWLER_SPAWN_TELL

```
const asset FX_PROWLER_SPAWN_TELL = $" "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="FX_SPIDER_WEB_CONE"></a>
### FX_SPIDER_WEB_CONE

```
const asset FX_SPIDER_WEB_CONE = $" "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="GarbageCollection_ClearMarkFromNPC"></a>
### GarbageCollection_ClearMarkFromNPC

```
void GarbageCollection_ClearMarkFromNPC( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_garbage_collection.gnut`

<a id="GarbageCollection_GetMarkedNPCs"></a>
### GarbageCollection_GetMarkedNPCs

```
array<entity> GarbageCollection_GetMarkedNPCs(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_garbage_collection.gnut`

<a id="GarbageCollection_IsNPCMarked"></a>
### GarbageCollection_IsNPCMarked

```
bool GarbageCollection_IsNPCMarked( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_garbage_collection.gnut`

<a id="GarbageCollection_MarkNPC"></a>
### GarbageCollection_MarkNPC

```
void GarbageCollection_MarkNPC( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_garbage_collection.gnut`

<a id="GetAllProwlerDenData"></a>
### GetAllProwlerDenData

```
array<ProwlerDenData> GetAllProwlerDenData(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="GetAllProwlerDens"></a>
### GetAllProwlerDens

```
array<entity> GetAllProwlerDens(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="GetAllSpiderEggData"></a>
### GetAllSpiderEggData

```
array<SpiderEggData> GetAllSpiderEggData(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="GetAllSpiderEggs"></a>
### GetAllSpiderEggs

```
array<entity> GetAllSpiderEggs(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="GetDeathForce"></a>
### GetDeathForce

```
vector GetDeathForce(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_suicide_spectres.gnut`

<a id="GetDefaultNPCFollowBehavior"></a>
### GetDefaultNPCFollowBehavior

```
int GetDefaultNPCFollowBehavior( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="GetDropPodAnimDuration"></a>
### GetDropPodAnimDuration

```
float GetDropPodAnimDuration(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="GetMilitiaTitle"></a>
### GetMilitiaTitle

```
string GetMilitiaTitle(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="GetNPCAttackerEnt"></a>
### GetNPCAttackerEnt

```
entity GetNPCAttackerEnt( entity npc, entity attacker )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_suicide_spectres.gnut`

<a id="GetNpcHullType"></a>
### GetNpcHullType

```
int GetNpcHullType( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="GetPlayerCrosshairOrigin"></a>
### GetPlayerCrosshairOrigin

```
vector GetPlayerCrosshairOrigin( entity player )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="GetPlayerCrosshairOriginRaw"></a>
### GetPlayerCrosshairOriginRaw

```
vector GetPlayerCrosshairOriginRaw( entity player )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="GetPlayerSpectreSquadName"></a>
### GetPlayerSpectreSquadName

```
string GetPlayerSpectreSquadName( entity player )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="GetProwlerDenData"></a>
### GetProwlerDenData

```
ProwlerDenData GetProwlerDenData( entity denEntity )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="GetShieldFlagsForTrainingDummyDamage"></a>
### GetShieldFlagsForTrainingDummyDamage

```
int GetShieldFlagsForTrainingDummyDamage( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="GetSpiderEggData"></a>
### GetSpiderEggData

```
SpiderEggData GetSpiderEggData( entity eggEntity )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="HasEnemyWithinDist"></a>
### HasEnemyWithinDist

```
bool HasEnemyWithinDist( entity npc, float dist )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="InitFireteamDropPod"></a>
### InitFireteamDropPod

```
DroppodStruct InitFireteamDropPod( entity pod, int flags = 0, int team = TEAM_NPC_HOSTILE_TO_ALL )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="IsDroneRebooting"></a>
### IsDroneRebooting

```
bool IsDroneRebooting( entity drone )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`

<a id="IsDroppodSpawner"></a>
### IsDroppodSpawner

```
bool IsDroppodSpawner( entity ent )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="IsSpiderEgg"></a>
### IsSpiderEgg

```
bool IsSpiderEgg( entity ent )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="IsValidRocketTarget"></a>
### IsValidRocketTarget

```
bool IsValidRocketTarget( entity enemy )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="JetwashFX"></a>
### JetwashFX

```
void JetwashFX( entity vehicle )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="LaunchAnimDropPod"></a>
### LaunchAnimDropPod

```
void LaunchAnimDropPod( entity dropPod, vector targetOrigin, vector targetAngles, entity animRef = null )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="MakeSuicideSpectre"></a>
### MakeSuicideSpectre

```
void MakeSuicideSpectre( entity spectre )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_suicide_spectres.gnut`

<a id="MDL_NESSIE_SWAP"></a>
### MDL_NESSIE_SWAP

```
const asset MDL_NESSIE_SWAP = $" "
```
- kind script; VM SERVER, CLIENT; family ai; const; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="Nessie_GetHighlightDist"></a>
### Nessie_GetHighlightDist

```
float Nessie_GetHighlightDist(  )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="Nessie_Init"></a>
### Nessie_Init

```
void Nessie_Init(  )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="Nessie_IsNessieSwappable"></a>
### Nessie_IsNessieSwappable

```
bool Nessie_IsNessieSwappable(  )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="Nessie_IsProwlerSwappable"></a>
### Nessie_IsProwlerSwappable

```
bool Nessie_IsProwlerSwappable(  )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="Nessie_IsSpiderSwappable"></a>
### Nessie_IsSpiderSwappable

```
bool Nessie_IsSpiderSwappable(  )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="Nessie_SpawnNPC"></a>
### Nessie_SpawnNPC

```
entity Nessie_SpawnNPC( int team, entity owner = null, vector origin = <0, 0, 0>, vector angles = <0, 0, 0> )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="NESSIE_SPIDER_SCALE"></a>
### NESSIE_SPIDER_SCALE

```
const float NESSIE_SPIDER_SCALE = 2.4
```
- kind script; VM SERVER, CLIENT; family ai; const; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="NESSIE_SPIDER_SCRIPT_NAME"></a>
### NESSIE_SPIDER_SCRIPT_NAME

```
const string NESSIE_SPIDER_SCRIPT_NAME = " "
```
- kind script; VM SERVER, CLIENT; family ai; const; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="NPC_IsInFlight"></a>
### NPC_IsInFlight

```
bool NPC_IsInFlight( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- ---- Ground plant (Z only) -------------------------------------------------- Scripted activities drive lateral root-motion with no gravity. Conform feet to the floor under the CURRENT XY each slice -- never rewrite X/Y so anim locomotion stays authoritative. Soft-drops tall ledges instead of teleporting. true = ground found in range (planted or mid-drop toward it) Airborne with real velocity = launched (jump pad, knockback) or falling under gravity. Only a dummy hanging in the air with no velocity needs a ground plant.

<a id="NpcCloakOff"></a>
### NpcCloakOff

```
void NpcCloakOff( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- De-cloaks npc

<a id="NpcCloakOn"></a>
### NpcCloakOn

```
void NpcCloakOn( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Cloaks npc forever (to be used by anim events)

<a id="NpcFollowsEntity"></a>
### NpcFollowsEntity

```
void NpcFollowsEntity( entity npc, entity leader, float followTargetMoveTolerance = -1, float followGoalCombatTolerance = -1, float followGoalTolerance = -1 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="NPCFollowsNPC"></a>
### NPCFollowsNPC

```
void NPCFollowsNPC( entity npc, entity leader, float followTargetMoveTolerance = -1, float followGoalCombatTolerance = -1, float followGoalTolerance = -1 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="NPCFollowsPlayer"></a>
### NPCFollowsPlayer

```
void NPCFollowsPlayer( entity npc, entity leader, float followTargetMoveTolerance = -1, float followGoalCombatTolerance = -1, float followGoalTolerance = -1 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="NPCGarbageCollection_InitForGameMode"></a>
### NPCGarbageCollection_InitForGameMode

```
void NPCGarbageCollection_InitForGameMode(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_garbage_collection.gnut`

<a id="NPCsDeployFromDroppod"></a>
### NPCsDeployFromDroppod

```
void NPCsDeployFromDroppod( entity pod, array<entity> guys )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="OnEnemyChanged_MinionSwitchToHeavyArmorWeapon"></a>
### OnEnemyChanged_MinionSwitchToHeavyArmorWeapon

```
void OnEnemyChanged_MinionSwitchToHeavyArmorWeapon( entity soldier )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="OnEnemyChanged_MinionUpdateAimSettingsForEnemy"></a>
### OnEnemyChanged_MinionUpdateAimSettingsForEnemy

```
void OnEnemyChanged_MinionUpdateAimSettingsForEnemy( entity soldier )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="OnEnemyChanged_TryHeavyArmorWeapon"></a>
### OnEnemyChanged_TryHeavyArmorWeapon

```
void OnEnemyChanged_TryHeavyArmorWeapon( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="onlyimc"></a>
### onlyimc

```
void onlyimc(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`
- debug commands

<a id="onlymilitia"></a>
### onlymilitia

```
void onlymilitia(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`
- debug commands

<a id="OnSoldierSeeEnemy"></a>
### OnSoldierSeeEnemy

```
void OnSoldierSeeEnemy( entity guy )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="OnSpectreSeeEnemy"></a>
### OnSpectreSeeEnemy

```
void OnSpectreSeeEnemy( entity guy )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="PlayWarningFXOnMPFragDrone"></a>
### PlayWarningFXOnMPFragDrone

```
void PlayWarningFXOnMPFragDrone( entity drone )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_suicide_spectres.gnut`

<a id="PlayWarningFXOnSPTick"></a>
### PlayWarningFXOnSPTick

```
void PlayWarningFXOnSPTick( entity tick )
```
- kind script; VM CLIENT; family ai; source `scripts/vscripts/ai/_ai_suicide_spectres.gnut`

<a id="PROWLER_DEN_EDITOR_CLASS_KEYWORD"></a>
### PROWLER_DEN_EDITOR_CLASS_KEYWORD

```
const string PROWLER_DEN_EDITOR_CLASS_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_MULTI_SPAWN_RANGE_THRESHOLD_FRAC"></a>
### PROWLER_DEN_MULTI_SPAWN_RANGE_THRESHOLD_FRAC

```
const float PROWLER_DEN_MULTI_SPAWN_RANGE_THRESHOLD_FRAC = 0.5
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_PLAYLIST_VAR_ENABLE_KEYWORD"></a>
### PROWLER_DEN_PLAYLIST_VAR_ENABLE_KEYWORD

```
const string PROWLER_DEN_PLAYLIST_VAR_ENABLE_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_ANIM_KEYWORD"></a>
### PROWLER_DEN_SPAWN_ANIM_KEYWORD

```
const string PROWLER_DEN_SPAWN_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_BTM_FOUR_ANIM_KEYWORD"></a>
### PROWLER_DEN_SPAWN_BTM_FOUR_ANIM_KEYWORD

```
const string PROWLER_DEN_SPAWN_BTM_FOUR_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_BTM_SIX_ANIM_KEYWORD"></a>
### PROWLER_DEN_SPAWN_BTM_SIX_ANIM_KEYWORD

```
const string PROWLER_DEN_SPAWN_BTM_SIX_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_BTM_THREE_ANIM_KEYWORD"></a>
### PROWLER_DEN_SPAWN_BTM_THREE_ANIM_KEYWORD

```
const string PROWLER_DEN_SPAWN_BTM_THREE_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_MID_FIVE_ANIM_KEYWORD"></a>
### PROWLER_DEN_SPAWN_MID_FIVE_ANIM_KEYWORD

```
const string PROWLER_DEN_SPAWN_MID_FIVE_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_MID_TWO_ANIM_KEYWORD"></a>
### PROWLER_DEN_SPAWN_MID_TWO_ANIM_KEYWORD

```
const string PROWLER_DEN_SPAWN_MID_TWO_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_TIGGER_RADIUS"></a>
### PROWLER_DEN_SPAWN_TIGGER_RADIUS

```
const int PROWLER_DEN_SPAWN_TIGGER_RADIUS = 1972
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_TOP_ONE_ANIM_KEYWORD"></a>
### PROWLER_DEN_SPAWN_TOP_ONE_ANIM_KEYWORD

```
const string PROWLER_DEN_SPAWN_TOP_ONE_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="PROWLER_DEN_SPAWN_TOP_SEVEN_ANIM_KEYWORD"></a>
### PROWLER_DEN_SPAWN_TOP_SEVEN_ANIM_KEYWORD

```
const string PROWLER_DEN_SPAWN_TOP_SEVEN_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="ProwlerDen_Create"></a>
### ProwlerDen_Create

```
ProwlerDenData ProwlerDen_Create( vector origin, vector angles, int team = PROWLER_TEAM, int numOfProwlers = -1 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="ProwlerDen_Destroy"></a>
### ProwlerDen_Destroy

```
void ProwlerDen_Destroy( ProwlerDenData denData )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="ProwlerDen_ForceSpawnProwlers"></a>
### ProwlerDen_ForceSpawnProwlers

```
void ProwlerDen_ForceSpawnProwlers( ProwlerDenData denData )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="ProwlerDen_Init"></a>
### ProwlerDen_Init

```
void ProwlerDen_Init(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="ProwlerDen_Reset"></a>
### ProwlerDen_Reset

```
void ProwlerDen_Reset( ProwlerDenData denData )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="ProwlerDen_SetActive"></a>
### ProwlerDen_SetActive

```
void ProwlerDen_SetActive( ProwlerDenData denData, bool isActive )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="ProwlerDen_SetLockSpawns"></a>
### ProwlerDen_SetLockSpawns

```
void ProwlerDen_SetLockSpawns( ProwlerDenData denData, bool lockSpawns )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="ProwlerDenData"></a>
### ProwlerDenData

```
struct ProwlerDenData
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

```
entity denEntity
entity trigger
array<entity> playersInTrigger
int life
int lifeMax
int queuedSpawnCount = 0
float lastSpawnTime = 0
float lastIdleSpawnTime = 0
bool isActive = false
bool lockSpawning = false
bool monitorThreadActive = false
```

<a id="ReinforceAI_CreateNewInstance"></a>
### ReinforceAI_CreateNewInstance

```
ReinforceAIData ReinforceAI_CreateNewInstance( vector focusOrigin )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAI_Frame"></a>
### ReinforceAI_Frame

```
void ReinforceAI_Frame( ReinforceAIData data )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAI_ResetInitialSpawnGoals"></a>
### ReinforceAI_ResetInitialSpawnGoals

```
void ReinforceAI_ResetInitialSpawnGoals( ReinforceAIData data )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAI_SetDropPodSpawnPoints"></a>
### ReinforceAI_SetDropPodSpawnPoints

```
void ReinforceAI_SetDropPodSpawnPoints( ReinforceAIData data, array<entity> droppodSpawns )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAI_SetOnNewEntFunc"></a>
### ReinforceAI_SetOnNewEntFunc

```
void ReinforceAI_SetOnNewEntFunc( ReinforceAIData data, void functionref( entity npc, ReinforceAIData data ) onNewEntFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAI_SetSpawnGoalsClearAll"></a>
### ReinforceAI_SetSpawnGoalsClearAll

```
void ReinforceAI_SetSpawnGoalsClearAll( ReinforceAIData data )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAI_SetSpawnGoalsForType"></a>
### ReinforceAI_SetSpawnGoalsForType

```
void ReinforceAI_SetSpawnGoalsForType( ReinforceAIData data, int npcType, int initial, int minimum, int countPerSpawn, int lifetimeLimit, array<entity> functionref( array<entity functionref( int, vector, vector, table )>,array<table>,table ) customMethodFunc = null, table customMethodParams = {} )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAI_ShutDownInstance"></a>
### ReinforceAI_ShutDownInstance

```
void ReinforceAI_ShutDownInstance( ReinforceAIData data )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAI_SpawnOneOrMore"></a>
### ReinforceAI_SpawnOneOrMore

```
void ReinforceAI_SpawnOneOrMore( int npcType, int waveSize, ReinforceAIData data )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

<a id="ReinforceAIData"></a>
### ReinforceAIData

```
struct ReinforceAIData
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_ai_reinforcements.gnut`

```
struct
} params
int[eNPC._count] spawnsCurrent
int[eNPC._count] spawnsPending
int[eNPC._count] spawnsEver
array<entity> ents = []
float latestDropPodSpawnTime = -60.0
bool finishedInitialSpawns = false
ShuffleData droppodSpawnsShuffleData
bool isShutDown = false
```

<a id="RemoveCallback_OnSpiderEggDamaged"></a>
### RemoveCallback_OnSpiderEggDamaged

```
void RemoveCallback_OnSpiderEggDamaged( SpiderEggData eggData, void functionref( entity, var ) callbackFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="RemoveCallback_OnSpiderEggKilled"></a>
### RemoveCallback_OnSpiderEggKilled

```
void RemoveCallback_OnSpiderEggKilled( SpiderEggData eggData, void functionref( entity, var ) callbackFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="ResetNPCs"></a>
### ResetNPCs

```
void ResetNPCs(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="RunDroneTypeThink"></a>
### RunDroneTypeThink

```
void RunDroneTypeThink( entity drone )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`
- Change drone type on spawn or during gameplay (may transform from one to the other eventually)

<a id="ServerToClient_OnEnterNessieTrigger"></a>
### ServerToClient_OnEnterNessieTrigger

```
void ServerToClient_OnEnterNessieTrigger( entity npc )
```
- kind script; VM CLIENT; family ai; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="ServerToClient_OnLeaveNessieTrigger"></a>
### ServerToClient_OnLeaveNessieTrigger

```
void ServerToClient_OnLeaveNessieTrigger( entity npc )
```
- kind script; VM CLIENT; family ai; source `scripts/vscripts/ai/_ai_nessie.gnut`

<a id="SetAISettingsWrapper"></a>
### SetAISettingsWrapper

```
void SetAISettingsWrapper( entity npc, string settings )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SetCallback_ProwlerDen_OnAdditionalSpawnCheck"></a>
### SetCallback_ProwlerDen_OnAdditionalSpawnCheck

```
void SetCallback_ProwlerDen_OnAdditionalSpawnCheck( int functionref( ProwlerDenData, bool ) callbackFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="SetCallback_ProwlerDen_OnProwlerSpawn"></a>
### SetCallback_ProwlerDen_OnProwlerSpawn

```
void SetCallback_ProwlerDen_OnProwlerSpawn( entity functionref( ProwlerDenData, vector, vector ) callbackFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_prowler_den.gnut`

<a id="SetCallback_SpiderEgg_OnAdditionalSpawnCheck"></a>
### SetCallback_SpiderEgg_OnAdditionalSpawnCheck

```
void SetCallback_SpiderEgg_OnAdditionalSpawnCheck( int functionref( SpiderEggData ) callbackFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SetCallback_SpiderEgg_OnSpiderSpawn"></a>
### SetCallback_SpiderEgg_OnSpiderSpawn

```
void SetCallback_SpiderEgg_OnSpiderSpawn( entity functionref( SpiderEggData ) callbackFunc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SetGlobalNPCHealth"></a>
### SetGlobalNPCHealth

```
void SetGlobalNPCHealth( int healthValue )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="SetNPCShieldLevel"></a>
### SetNPCShieldLevel

```
void SetNPCShieldLevel( entity npc, int shieldLevel )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="SetRandomFireForAnimatedNPC"></a>
### SetRandomFireForAnimatedNPC

```
void SetRandomFireForAnimatedNPC( entity npc, bool enabled )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`

<a id="SetRepairDroneTarget"></a>
### SetRepairDroneTarget

```
void SetRepairDroneTarget( entity drone, entity repairTitan )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_drone.gnut`

<a id="SetupChangeSurvivalCharacterClass"></a>
### SetupChangeSurvivalCharacterClass

```
void SetupChangeSurvivalCharacterClass(  )
```
- kind script; VM UI; family ai; source `scripts/vscripts/ai/sh_dev_npc_settings.gnut`

<a id="SetupMinionForRPGs"></a>
### SetupMinionForRPGs

```
void SetupMinionForRPGs( entity soldier )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="SetupOverrideSpawnSurvivalCharacter"></a>
### SetupOverrideSpawnSurvivalCharacter

```
void SetupOverrideSpawnSurvivalCharacter(  )
```
- kind script; VM UI; family ai; source `scripts/vscripts/ai/sh_dev_npc_settings.gnut`

<a id="SetupSurvival"></a>
### SetupSurvival

```
void SetupSurvival(  )
```
- kind script; VM UI; family ai; source `scripts/vscripts/ai/sh_dev_npc_settings.gnut`

<a id="SetupSurvivalIncapShieldBot"></a>
### SetupSurvivalIncapShieldBot

```
void SetupSurvivalIncapShieldBot(  )
```
- kind script; VM UI; family ai; source `scripts/vscripts/ai/sh_dev_npc_settings.gnut`

<a id="SetupSurvivalLoot"></a>
### SetupSurvivalLoot

```
void SetupSurvivalLoot( var categories )
```
- kind script; VM UI; family ai; source `scripts/vscripts/ai/sh_dev_npc_settings.gnut`; differs between VMs

<a id="Spawn_DropPodSquadCustom"></a>
### Spawn_DropPodSquadCustom

```
void Spawn_DropPodSquadCustom( array<entity functionref( int, vector, vector, table )> spawnfuncs, array<table> customData, array<entity> npcsToReturn, int team, entity spawnPoint, int dropPodFlags, float doorOpenDelay )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="SpawnAllyBots"></a>
### SpawnAllyBots

```
void SpawnAllyBots( int amount = 1 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SpawnAndThrowItemFromNPC"></a>
### SpawnAndThrowItemFromNPC

```
void SpawnAndThrowItemFromNPC( entity npc, array<string> lootToSpawn )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_loot.gnut`

<a id="SpawnAutoPlayers"></a>
### SpawnAutoPlayers

```
void SpawnAutoPlayers( int amount = 1, int squadSize = 0 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SpawnBots"></a>
### SpawnBots

```
void SpawnBots( int amount = 1 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SpawnBots_FindEmptyTeam"></a>
### SpawnBots_FindEmptyTeam

```
int SpawnBots_FindEmptyTeam( int skipTeam )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SpawnBots_GetHostPlayer"></a>
### SpawnBots_GetHostPlayer

```
entity SpawnBots_GetHostPlayer(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SpawnBots_ResolveTeam"></a>
### SpawnBots_ResolveTeam

```
int SpawnBots_ResolveTeam( bool asAlly, bool fillHostSquad = false )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SpawnBots_TeamSize"></a>
### SpawnBots_TeamSize

```
int SpawnBots_TeamSize(  )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SpawnBotsInternal"></a>
### SpawnBotsInternal

```
void SpawnBotsInternal( int amount, bool asAlly, bool asAutoPlayer = false )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="SpawnDroppodSpawner"></a>
### SpawnDroppodSpawner

```
void SpawnDroppodSpawner( entity dropPodSpawner )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="SpawnNPCCombatDummie"></a>
### SpawnNPCCombatDummie

```
entity SpawnNPCCombatDummie( vector spawnOrigin, vector spawnAngles, int shieldLevel )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`
- TODO: Fix shield for this function.

<a id="SpawnNPCTrainingDummy"></a>
### SpawnNPCTrainingDummy

```
entity SpawnNPCTrainingDummy( vector spawnOrigin, vector spawnAngles, int shieldLevel = 1, bool detatchChildren = false, bool autoPlantGround = true )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_dummie.gnut`
- autoPlantGround: 10Hz SetOrigin plant. Off for popcorn (native SetVelocity hops).

<a id="SpectreSuicideOnDamaged"></a>
### SpectreSuicideOnDamaged

```
void SpectreSuicideOnDamaged( entity npc, var damageInfo )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_suicide_spectres.gnut`

<a id="SPIDER_EGG_CEILING_SPAWN_A_ANIM_KEYWORD"></a>
### SPIDER_EGG_CEILING_SPAWN_A_ANIM_KEYWORD

```
const string SPIDER_EGG_CEILING_SPAWN_A_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_CEILING_SPAWN_B_ANIM_KEYWORD"></a>
### SPIDER_EGG_CEILING_SPAWN_B_ANIM_KEYWORD

```
const string SPIDER_EGG_CEILING_SPAWN_B_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_CEILING_SPAWN_C_ANIM_KEYWORD"></a>
### SPIDER_EGG_CEILING_SPAWN_C_ANIM_KEYWORD

```
const string SPIDER_EGG_CEILING_SPAWN_C_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_EDITOR_CLASS_KEYWORD"></a>
### SPIDER_EGG_EDITOR_CLASS_KEYWORD

```
const string SPIDER_EGG_EDITOR_CLASS_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_NUM_OF_SPIDERS_TO_SPAWN_MAX"></a>
### SPIDER_EGG_NUM_OF_SPIDERS_TO_SPAWN_MAX

```
const int SPIDER_EGG_NUM_OF_SPIDERS_TO_SPAWN_MAX = 3
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_NUM_OF_SPIDERS_TO_SPAWN_MIN"></a>
### SPIDER_EGG_NUM_OF_SPIDERS_TO_SPAWN_MIN

```
const int SPIDER_EGG_NUM_OF_SPIDERS_TO_SPAWN_MIN = 2
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_PLAYLIST_VAR_ENABLE_KEYWORD"></a>
### SPIDER_EGG_PLAYLIST_VAR_ENABLE_KEYWORD

```
const string SPIDER_EGG_PLAYLIST_VAR_ENABLE_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_SIDEWALL_SPAWN_A_ANIM_KEYWORD"></a>
### SPIDER_EGG_SIDEWALL_SPAWN_A_ANIM_KEYWORD

```
const string SPIDER_EGG_SIDEWALL_SPAWN_A_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_SIDEWALL_SPAWN_B_ANIM_KEYWORD"></a>
### SPIDER_EGG_SIDEWALL_SPAWN_B_ANIM_KEYWORD

```
const string SPIDER_EGG_SIDEWALL_SPAWN_B_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_SIDEWALL_SPAWN_C_ANIM_KEYWORD"></a>
### SPIDER_EGG_SIDEWALL_SPAWN_C_ANIM_KEYWORD

```
const string SPIDER_EGG_SIDEWALL_SPAWN_C_ANIM_KEYWORD = " "
```
- kind script; VM SERVER; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SPIDER_EGG_WEB_ROPE_MATERIAL"></a>
### SPIDER_EGG_WEB_ROPE_MATERIAL

```
const asset SPIDER_EGG_WEB_ROPE_MATERIAL = $" "
```
- kind script; VM SERVER, CLIENT; family ai; const; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SpiderAnimSetup"></a>
### SpiderAnimSetup

```
struct SpiderAnimSetup
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

```
Point spawnPoint
string anim
```

<a id="SpiderEgg_Create"></a>
### SpiderEgg_Create

```
SpiderEggData SpiderEgg_Create( vector origin, vector angles, int team = SPIDER_TEAM, int numOfSpiders = -1 )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SpiderEgg_Destroy"></a>
### SpiderEgg_Destroy

```
void SpiderEgg_Destroy( SpiderEggData eggData )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SpiderEgg_Init"></a>
### SpiderEgg_Init

```
void SpiderEgg_Init(  )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SpiderEgg_Reset"></a>
### SpiderEgg_Reset

```
void SpiderEgg_Reset( SpiderEggData eggData )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SpiderEgg_SetActive"></a>
### SpiderEgg_SetActive

```
void SpiderEgg_SetActive( SpiderEggData eggData, bool isActive )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SpiderEgg_ToggleHatchedState"></a>
### SpiderEgg_ToggleHatchedState

```
void SpiderEgg_ToggleHatchedState( SpiderEggData eggData )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

<a id="SpiderEggData"></a>
### SpiderEggData

```
struct SpiderEggData
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_ai_spider_egg.gnut`

```
entity eggEntity
int eggState
int eggSpawnMode
float lastDamagedTime
int spidersSpawned = 0
int spidersInside = -1
bool isActive = false
array<SpiderAnimSetup> spiderAnimSetups
array<int> spiderSpawnAttachIds
```

<a id="SquadAssaultOrigin"></a>
### SquadAssaultOrigin

```
void SquadAssaultOrigin( array<entity> group, vector origin, float radius = STANDARDGOALRADIUS )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="StartBotStrafeMovementPattern"></a>
### StartBotStrafeMovementPattern

```
void StartBotStrafeMovementPattern( entity bot, float forwardMove = 0.0, entity target = null, float waitMin = FLOWSTATE_STRAFE_WAIT_MIN, float waitMax = FLOWSTATE_STRAFE_WAIT_MAX, bool smartHard = false )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Pattern strafe (right then left). Faces target yaw-only. smartHard mixes ADAD / hold / depth / crouch.

<a id="StopAssaultMoveTarget"></a>
### StopAssaultMoveTarget

```
void StopAssaultMoveTarget( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_spawn.gnut`

<a id="StopBotStrafe"></a>
### StopBotStrafe

```
void StopBotStrafe( entity bot )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
- Purpose: Stops bot/NPC strafing started by StartBotStrafeMovementPattern

<a id="sTrainingDummie"></a>
### sTrainingDummie

```
struct sTrainingDummie
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_ai_dummie.gnut`

```
entity theDummy
vector homePos
vector homeAngles
string currentActivity = ""
```

<a id="SuicideSpectres_Init"></a>
### SuicideSpectres_Init

```
void SuicideSpectres_Init(  )
```
- kind script; VM SERVER, CLIENT; family ai; source `scripts/vscripts/ai/_ai_suicide_spectres.gnut`

<a id="TeamLootTracker"></a>
### TeamLootTracker

```
struct TeamLootTracker
```
- kind script; VM SERVER; family ai; struct; source `scripts/vscripts/ai/_ai_loot.gnut`

```
float epicLootChance = 0.0
array<string> droppedLoot
```

<a id="TryFriendlyPassingNearby"></a>
### TryFriendlyPassingNearby

```
void TryFriendlyPassingNearby( entity grunt )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_soldiers.gnut`

<a id="TryOpenDroppodDoor"></a>
### TryOpenDroppodDoor

```
void TryOpenDroppodDoor( entity pod )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_droppod.gnut`

<a id="WaitForNpcInCombat"></a>
### WaitForNpcInCombat

```
void WaitForNpcInCombat( entity npc )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="WaitForSquadInCombat"></a>
### WaitForSquadInCombat

```
void WaitForSquadInCombat( array<entity> squad )
```
- kind script; VM SERVER; family ai; source `scripts/vscripts/ai/_ai_utility.gnut`
