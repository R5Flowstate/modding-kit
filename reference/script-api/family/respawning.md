# S30 script API reference

## Family: respawning (63 entries)

<a id="AddCallback_OnGiveAggroReward"></a>
### AddCallback_OnGiveAggroReward

```
void AddCallback_OnGiveAggroReward( void functionref( entity actionPlayer, int aggroType, int count ) callback )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="AggroRewards_GetRewardByType"></a>
### AggroRewards_GetRewardByType

```
float AggroRewards_GetRewardByType( int aggroRewardType )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="DeathboxRespawnedRecently_Check"></a>
### DeathboxRespawnedRecently_Check

```
bool DeathboxRespawnedRecently_Check( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="FreeRespawns_CanLocalPlayerRespawn"></a>
### FreeRespawns_CanLocalPlayerRespawn

```
bool FreeRespawns_CanLocalPlayerRespawn(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FreeRespawns_Feature_Exists"></a>
### FreeRespawns_Feature_Exists

```
bool FreeRespawns_Feature_Exists(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FreeRespawns_Feature_IsInEffect"></a>
### FreeRespawns_Feature_IsInEffect

```
bool FreeRespawns_Feature_IsInEffect(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FreeRespawns_Init"></a>
### FreeRespawns_Init

```
void FreeRespawns_Init(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FreeRespawns_SV2CL_Announcement_RespawnsDisabled"></a>
### FreeRespawns_SV2CL_Announcement_RespawnsDisabled

```
void FreeRespawns_SV2CL_Announcement_RespawnsDisabled( bool hasLives )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FreeRespawns_SV2CL_Announcement_SquadElimination"></a>
### FreeRespawns_SV2CL_Announcement_SquadElimination

```
void FreeRespawns_SV2CL_Announcement_SquadElimination(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FreeRespawns_SV2CL_UpdateRui"></a>
### FreeRespawns_SV2CL_UpdateRui

```
void FreeRespawns_SV2CL_UpdateRui(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FREESPAWN_AGGROREWARD_PENALTY_COLOR"></a>
### FREESPAWN_AGGROREWARD_PENALTY_COLOR

```
const vector FREESPAWN_AGGROREWARD_PENALTY_COLOR = < 255.0, 0.0, 0.0 > / 255.0
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FREESPAWN_AGRROREWARD_COLOR"></a>
### FREESPAWN_AGRROREWARD_COLOR

```
const vector FREESPAWN_AGRROREWARD_COLOR = < 0.0, 255.0, 0.0 > / 255.0
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FREESPAWN_DELAY"></a>
### FREESPAWN_DELAY

```
const float FREESPAWN_DELAY = 30.0
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FREESPAWN_PROMPT_COLOR"></a>
### FREESPAWN_PROMPT_COLOR

```
const vector FREESPAWN_PROMPT_COLOR = < 128.0, 128.0, 128.0 > / 255.0
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FREESPAWN_SOUND_1P_USETOKEN"></a>
### FREESPAWN_SOUND_1P_USETOKEN

```
const string FREESPAWN_SOUND_1P_USETOKEN = " "
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_DisabledForPlayer_Get"></a>
### Freespawns_DisabledForPlayer_Get

```
bool Freespawns_DisabledForPlayer_Get( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_ManualBleedout_CanDo"></a>
### Freespawns_ManualBleedout_CanDo

```
bool Freespawns_ManualBleedout_CanDo(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_PLV_DeathCam_Time"></a>
### Freespawns_PLV_DeathCam_Time

```
float Freespawns_PLV_DeathCam_Time( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_PLV_LockoutTime_Progress_PastDisable"></a>
### Freespawns_PLV_LockoutTime_Progress_PastDisable

```
bool Freespawns_PLV_LockoutTime_Progress_PastDisable(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="Freespawns_PLV_RebuildWeaponSlots"></a>
### Freespawns_PLV_RebuildWeaponSlots

```
bool Freespawns_PLV_RebuildWeaponSlots(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_PLV_RestoreAttachments_OnFreespawn"></a>
### Freespawns_PLV_RestoreAttachments_OnFreespawn

```
bool Freespawns_PLV_RestoreAttachments_OnFreespawn(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_RespawnBeacons_Disabled"></a>
### Freespawns_RespawnBeacons_Disabled

```
bool Freespawns_RespawnBeacons_Disabled(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_RestorableAttachments_GetTypes"></a>
### Freespawns_RestorableAttachments_GetTypes

```
array< string > Freespawns_RestorableAttachments_GetTypes(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_SelfRevive_CanDo"></a>
### Freespawns_SelfRevive_CanDo

```
bool Freespawns_SelfRevive_CanDo( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="FREESPAWNS_SELFREVIVE_STATUSEFFECT_INDEX"></a>
### FREESPAWNS_SELFREVIVE_STATUSEFFECT_INDEX

```
const int FREESPAWNS_SELFREVIVE_STATUSEFFECT_INDEX = eStatusEffect.temporary_self_revive
```
- kind script; VM CLIENT; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_SV2CL_RespawnStatus_Announce"></a>
### Freespawns_SV2CL_RespawnStatus_Announce

```
void Freespawns_SV2CL_RespawnStatus_Announce( entity subjectPlayer, int respawnObitType )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="Freespawns_SV2CL_SelfRevives_Updated"></a>
### Freespawns_SV2CL_SelfRevives_Updated

```
void Freespawns_SV2CL_SelfRevives_Updated( entity player, int revives )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="KnockedRespawnStatusWidget_Init"></a>
### KnockedRespawnStatusWidget_Init

```
void KnockedRespawnStatusWidget_Init(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/cl_respawn_knocked_respawn_status_widget.gnut`

<a id="LockoutTime_GetBaseDurationAdjustments"></a>
### LockoutTime_GetBaseDurationAdjustments

```
float LockoutTime_GetBaseDurationAdjustments( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="LockoutTime_GetBaseLockoutDurationForCurrentRound"></a>
### LockoutTime_GetBaseLockoutDurationForCurrentRound

```
float LockoutTime_GetBaseLockoutDurationForCurrentRound( bool roundClosed = false )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="LockoutTime_GetPersonalLockoutEndTime"></a>
### LockoutTime_GetPersonalLockoutEndTime

```
float LockoutTime_GetPersonalLockoutEndTime( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="LockoutTime_GetPersonalLockoutStartTime"></a>
### LockoutTime_GetPersonalLockoutStartTime

```
float LockoutTime_GetPersonalLockoutStartTime( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="LockoutTime_ServerToClient_OnAggroRewardReceived"></a>
### LockoutTime_ServerToClient_OnAggroRewardReceived

```
void LockoutTime_ServerToClient_OnAggroRewardReceived( entity actionPlayer, int aggroType, int count )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="LockoutTimers_Init"></a>
### LockoutTimers_Init

```
void LockoutTimers_Init(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="LockoutTimeSynced_PLV_Enabled"></a>
### LockoutTimeSynced_PLV_Enabled

```
bool LockoutTimeSynced_PLV_Enabled(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="NETVAR_FREERESPAWNS_RESPAWN_END_TIME"></a>
### NETVAR_FREERESPAWNS_RESPAWN_END_TIME

```
const string NETVAR_FREERESPAWNS_RESPAWN_END_TIME = " "
```
- kind script; VM CLIENT; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="NETVAR_FREESPAWNS_PLAYER_ISFREESPAWNING"></a>
### NETVAR_FREESPAWNS_PLAYER_ISFREESPAWNING

```
const string NETVAR_FREESPAWNS_PLAYER_ISFREESPAWNING = " "
```
- kind script; VM CLIENT; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="NETVAR_PERSONAL_LOCKOUT_BASE_TIME_ADJUSTMENTS"></a>
### NETVAR_PERSONAL_LOCKOUT_BASE_TIME_ADJUSTMENTS

```
const string NETVAR_PERSONAL_LOCKOUT_BASE_TIME_ADJUSTMENTS = " "
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="NETVAR_PERSONAL_LOCKOUT_END_TIME"></a>
### NETVAR_PERSONAL_LOCKOUT_END_TIME

```
const string NETVAR_PERSONAL_LOCKOUT_END_TIME = " "
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="NETVAR_PERSONAL_LOCKOUT_START_TIME"></a>
### NETVAR_PERSONAL_LOCKOUT_START_TIME

```
const string NETVAR_PERSONAL_LOCKOUT_START_TIME = " "
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="NETVAR_RESPAWN_FROMDEATHBOX_ACTIVE"></a>
### NETVAR_RESPAWN_FROMDEATHBOX_ACTIVE

```
const string NETVAR_RESPAWN_FROMDEATHBOX_ACTIVE = " "
```
- kind script; VM CLIENT; family respawning; const; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="NETVAR_RESPAWN_FROMDEATHBOX_LOCKOUT_ENDTIME"></a>
### NETVAR_RESPAWN_FROMDEATHBOX_LOCKOUT_ENDTIME

```
const string NETVAR_RESPAWN_FROMDEATHBOX_LOCKOUT_ENDTIME = " "
```
- kind script; VM CLIENT; family respawning; const; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="PlayerDeathCount_Get"></a>
### PlayerDeathCount_Get

```
int PlayerDeathCount_Get( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="PlayerRecentlyFreespawned_Check"></a>
### PlayerRecentlyFreespawned_Check

```
bool PlayerRecentlyFreespawned_Check( entity player )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="RemoveCallback_OnGiveAggroReward"></a>
### RemoveCallback_OnGiveAggroReward

```
void RemoveCallback_OnGiveAggroReward( void functionref( entity actionPlayer, int aggroType, int count ) callback )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_lockout_timers.gnut`

<a id="Respawn_FromDeathbox_Active"></a>
### Respawn_FromDeathbox_Active

```
bool Respawn_FromDeathbox_Active(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_Enabled"></a>
### Respawn_FromDeathbox_Enabled

```
bool Respawn_FromDeathbox_Enabled(  )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_Get_UsePrompts"></a>
### Respawn_FromDeathbox_Get_UsePrompts

```
string Respawn_FromDeathbox_Get_UsePrompts( entity player, entity deathBox )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_Init"></a>
### Respawn_FromDeathbox_Init

```
void Respawn_FromDeathbox_Init(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="RESPAWN_FROMDEATHBOX_INPUT"></a>
### RESPAWN_FROMDEATHBOX_INPUT

```
const int RESPAWN_FROMDEATHBOX_INPUT = USE_INPUT_ALT
```
- kind script; VM CLIENT; family respawning; const; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_OnDeathboxHoloCreated"></a>
### Respawn_FromDeathbox_OnDeathboxHoloCreated

```
void Respawn_FromDeathbox_OnDeathboxHoloCreated( entity holo )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_OnUse"></a>
### Respawn_FromDeathbox_OnUse

```
void Respawn_FromDeathbox_OnUse( entity player, entity deathBox )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_PlayerInUseRange"></a>
### Respawn_FromDeathbox_PlayerInUseRange

```
bool Respawn_FromDeathbox_PlayerInUseRange( entity player, entity deathBox )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_SV2CL_DeathboxRecoveryOnDeathHint"></a>
### Respawn_FromDeathbox_SV2CL_DeathboxRecoveryOnDeathHint

```
void Respawn_FromDeathbox_SV2CL_DeathboxRecoveryOnDeathHint( entity deathboxOwner )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_SV2CL_LockoutTimerResetHint"></a>
### Respawn_FromDeathbox_SV2CL_LockoutTimerResetHint

```
void Respawn_FromDeathbox_SV2CL_LockoutTimerResetHint( entity lockoutOwner )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_SV2CL_RespawnDeathbox_Visuals"></a>
### Respawn_FromDeathbox_SV2CL_RespawnDeathbox_Visuals

```
void Respawn_FromDeathbox_SV2CL_RespawnDeathbox_Visuals( entity deathbox )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_SV2CL_Respawned1P_FX"></a>
### Respawn_FromDeathbox_SV2CL_Respawned1P_FX

```
void Respawn_FromDeathbox_SV2CL_Respawned1P_FX(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathbox_SV2CL_RespawnedPresentation"></a>
### Respawn_FromDeathbox_SV2CL_RespawnedPresentation

```
void Respawn_FromDeathbox_SV2CL_RespawnedPresentation(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="Respawn_FromDeathBox_Waypt_ForDeathBox_Remove"></a>
### Respawn_FromDeathBox_Waypt_ForDeathBox_Remove

```
void Respawn_FromDeathBox_Waypt_ForDeathBox_Remove( entity box )
```
- kind script; VM CLIENT, UI; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="RESPAWN_PLAYERWILLRESPAWN_SFX"></a>
### RESPAWN_PLAYERWILLRESPAWN_SFX

```
const string RESPAWN_PLAYERWILLRESPAWN_SFX = " "
```
- kind script; VM CLIENT, UI; family respawning; const; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

<a id="RespawnLockout_IsPlayerLockedOut"></a>
### RespawnLockout_IsPlayerLockedOut

```
bool RespawnLockout_IsPlayerLockedOut( entity playerToRespawn )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/sh_respawn_deathbox.gnut`

<a id="RespawnTimeReductionWidget_Init"></a>
### RespawnTimeReductionWidget_Init

```
void RespawnTimeReductionWidget_Init(  )
```
- kind script; VM CLIENT; family respawning; source `scripts/vscripts/respawning/cl_respawn_time_reduction_widget.gnut`

<a id="sAnnouncementFields"></a>
### sAnnouncementFields

```
struct sAnnouncementFields
```
- kind script; VM CLIENT; family respawning; struct; source `scripts/vscripts/respawning/sh_freerespawns.gnut`

```
string playerName = ""
string message = ""
string messageObit = ""
string messageLoc = ""
string messageObitLoc = ""
vector messageColor = COLOR_GRAY
float duration = 5.0
int announceStyle = ANNOUNCEMENT_STYLE_GENERIC_WARNING
int priority = FREESPAWN_ANNOUNCEMENT_PRIORITY_DEFAULT
string announcementSFX = RESPAWN_PLAYERWILLRESPAWN_SFX
```
