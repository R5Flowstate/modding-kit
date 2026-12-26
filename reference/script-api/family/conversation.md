# S30 script API reference

## Family: conversation (192 entries)

<a id="AbortConversationDueToPriority"></a>
### AbortConversationDueToPriority

```
bool AbortConversationDueToPriority( int priority )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="AddBossAIEvent"></a>
### AddBossAIEvent

```
void AddBossAIEvent( convRef, speaker, event )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation_schedule.gnut`

<a id="AddNeutralTeamConversations"></a>
### AddNeutralTeamConversations

```
void AddNeutralTeamConversations(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation_schedule.gnut`

<a id="AddRadio"></a>
### AddRadio

```
void AddRadio( ... )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation_schedule.gnut`

<a id="AddRadioArray"></a>
### AddRadioArray

```
void AddRadioArray( convRef, array<string> aliases, delay )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation_schedule.gnut`

<a id="AddSpeakerToBlacklist"></a>
### AddSpeakerToBlacklist

```
void AddSpeakerToBlacklist( character )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="AddSurvivalCommentaryEvent"></a>
### AddSurvivalCommentaryEvent

```
void AddSurvivalCommentaryEvent( int eventType, entity pilot_1 = null, entity pilot_2 = null, var damageInfo = null )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="AddWaveform"></a>
### AddWaveform

```
void AddWaveform( convRef )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation_schedule.gnut`

<a id="AddWaveformHide"></a>
### AddWaveformHide

```
void AddWaveformHide( convRef, float delay = 0.0 )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation_schedule.gnut`

<a id="AmbientConversationData"></a>
### AmbientConversationData

```
struct AmbientConversationData
```
- kind script; VM SERVER, CLIENT, UI; family conversation; struct; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`

```
string convoName
string triggerScriptName
array<AmbientDialogueData> convoSequence
array<int> spokenBySquads
table<int, int> numDiceRollAttemptsMadeByTeam
array<ItemFlavor> requiredLegendFlavs
array<ItemFlavor> forbiddenLegendFlavs
int repeatType
float rarity
bool allLegendsRequired
array<string> exclusiveConversations
float activationTime
```

<a id="AmbientDialogueData"></a>
### AmbientDialogueData

```
struct AmbientDialogueData
```
- kind script; VM SERVER, CLIENT, UI; family conversation; struct; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`

```
string eventName
ItemFlavor& speakingLegendFlav
bool npc = false
```

<a id="AreWeSquadMembers"></a>
### AreWeSquadMembers

```
bool AreWeSquadMembers( entity player1, entity player2 )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CancelConversation"></a>
### CancelConversation

```
void CancelConversation( entity speakingEnt )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="CanPlayerSpeak"></a>
### CanPlayerSpeak

```
bool CanPlayerSpeak( entity player )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CHANCE_FOR_ADDITIONAL_HOST_COMMENT"></a>
### CHANCE_FOR_ADDITIONAL_HOST_COMMENT

```
const int CHANCE_FOR_ADDITIONAL_HOST_COMMENT = 0
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CHANCE_FOR_CHANTING"></a>
### CHANCE_FOR_CHANTING

```
const float CHANCE_FOR_CHANTING = 25
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CHANCE_FOR_CHARACTER_COMMENT"></a>
### CHANCE_FOR_CHARACTER_COMMENT

```
const int CHANCE_FOR_CHARACTER_COMMENT = 100
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CHANCE_FOR_CIRCLE_TIMER_CHANT"></a>
### CHANCE_FOR_CIRCLE_TIMER_CHANT

```
const float CHANCE_FOR_CIRCLE_TIMER_CHANT = 40
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CHANCE_FOR_CROWD_ON_PILOT_WOUNDED"></a>
### CHANCE_FOR_CROWD_ON_PILOT_WOUNDED

```
const int CHANCE_FOR_CROWD_ON_PILOT_WOUNDED = 50
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CHANCE_FOR_END_CIRCLE_CHANTING"></a>
### CHANCE_FOR_END_CIRCLE_CHANTING

```
const float CHANCE_FOR_END_CIRCLE_CHANTING = 75
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CHANCE_FOR_PILOT_KILLED_CHEER"></a>
### CHANCE_FOR_PILOT_KILLED_CHEER

```
const int CHANCE_FOR_PILOT_KILLED_CHEER = 0
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="ClDebugPlayConversation"></a>
### ClDebugPlayConversation

```
void ClDebugPlayConversation( string conversationType )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="ClDialogue_Init"></a>
### ClDialogue_Init

```
void ClDialogue_Init(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="ClSurvivalCommentary_Init"></a>
### ClSurvivalCommentary_Init

```
void ClSurvivalCommentary_Init(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="CodeCallback_OnNPCLookAtHint"></a>
### CodeCallback_OnNPCLookAtHint

```
void CodeCallback_OnNPCLookAtHint( entity npc, entity hint )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="CodeCallback_ScriptedDialogue"></a>
### CodeCallback_ScriptedDialogue

```
void CodeCallback_ScriptedDialogue( entity guy, int dialogueID )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="COMMENTARY_ANNOUNCER_DIALOGUE_FLAGS"></a>
### COMMENTARY_ANNOUNCER_DIALOGUE_FLAGS

```
const int COMMENTARY_ANNOUNCER_DIALOGUE_FLAGS = eDialogueFlags.SURVIVAL_HOST_ALL_SPEAKERS
```
- kind script; VM SERVER; family conversation; const; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="COMMENTARY_BRIDGE_CHANCE"></a>
### COMMENTARY_BRIDGE_CHANCE

```
const int COMMENTARY_BRIDGE_CHANCE = 0
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CommentaryDebugSphere"></a>
### CommentaryDebugSphere

```
void CommentaryDebugSphere( vector origin, int r, int g, int b, float time, float size = 16 )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CommentaryDebugText"></a>
### CommentaryDebugText

```
void CommentaryDebugText( vector origin, string text, float time )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CONDITIONAL_ALT_CHANCE_TO_PLAY"></a>
### CONDITIONAL_ALT_CHANCE_TO_PLAY

```
const float CONDITIONAL_ALT_CHANCE_TO_PLAY = 0.25
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CONDITIONAL_ALT_CONSIDERED_NEAR_DIST"></a>
### CONDITIONAL_ALT_CONSIDERED_NEAR_DIST

```
const float CONDITIONAL_ALT_CONSIDERED_NEAR_DIST = 2048.0
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CONDITIONAL_ALT_WILD_CARD"></a>
### CONDITIONAL_ALT_WILD_CARD

```
const string CONDITIONAL_ALT_WILD_CARD = " "
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="CreateDialogPopup"></a>
### CreateDialogPopup

```
var CreateDialogPopup( string title, float duration, asset portraitImage, string displayText )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="CreateWaveform"></a>
### CreateWaveform

```
var CreateWaveform( string title, float duration, asset specificImage = $"", entity speaker = null, bool radioIntercept = false )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="CreateWaveformVideo"></a>
### CreateWaveformVideo

```
var CreateWaveformVideo( string title, int team, float duration, entity speaker = null, bool radioIntercept = false )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="CROSSHAIR_TARGET_HOLD_TIME_BEFORE_COMMENT"></a>
### CROSSHAIR_TARGET_HOLD_TIME_BEFORE_COMMENT

```
const float CROSSHAIR_TARGET_HOLD_TIME_BEFORE_COMMENT = 0.5
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="Delayed_PlayConversationToPlayer"></a>
### Delayed_PlayConversationToPlayer

```
void Delayed_PlayConversationToPlayer( string conversation, entity player, float delay )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="DestroyWaveform"></a>
### DestroyWaveform

```
void DestroyWaveform( var rui, bool doWait = true )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="DestroyWaveform_Immediate"></a>
### DestroyWaveform_Immediate

```
void DestroyWaveform_Immediate( var rui )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="DEV_ListHighlightedPlayers"></a>
### DEV_ListHighlightedPlayers

```
void DEV_ListHighlightedPlayers(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="DEV_PlayFinalCircleAnnouncerLine"></a>
### DEV_PlayFinalCircleAnnouncerLine

```
void DEV_PlayFinalCircleAnnouncerLine(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="DEV_SetCharacterForAmbientDialogue"></a>
### DEV_SetCharacterForAmbientDialogue

```
void DEV_SetCharacterForAmbientDialogue( SettingsAssetGUID characterItemFlavorGuid, bool spawnBot )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`

<a id="DEV_ShowAllSpeakerLocations"></a>
### DEV_ShowAllSpeakerLocations

```
void DEV_ShowAllSpeakerLocations( float time = 7, float size = 256 )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="Dev_Survival_InfoMessageAndCrash"></a>
### Dev_Survival_InfoMessageAndCrash

```
void Dev_Survival_InfoMessageAndCrash( string msg_title, string msg_body )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="DialogueScheduleClient_Init"></a>
### DialogueScheduleClient_Init

```
void DialogueScheduleClient_Init(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation_schedule.gnut`

<a id="DialogueScheduleServer_Init"></a>
### DialogueScheduleServer_Init

```
void DialogueScheduleServer_Init(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="DoesConditionalAltRequireAddressee"></a>
### DoesConditionalAltRequireAddressee

```
bool DoesConditionalAltRequireAddressee( string conAltAlias )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="eSurvivalCommentary_SringtoPrint"></a>
### eSurvivalCommentary_SringtoPrint

```
enum eSurvivalCommentary_SringtoPrint
```
- kind script; VM CLIENT; family conversation; enum; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

```
NEWKILLLEADER_OBIT
YOUAREKILLLEADER
CHAMPION_OBIT
YOUKILLED_CHAMPION
KILLLEADER_OBIT
KILLLEADER_KILLS
YOUKILLED_KILLLEADER
BROKE_SHIELD
```

<a id="eSurvivalCommentaryBucket"></a>
### eSurvivalCommentaryBucket

```
enum eSurvivalCommentaryBucket
```
- kind script; VM CLIENT; family conversation; enum; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`; differs between VMs

```
CIRCLE_MOVING
FINAL_CIRCLE_MOVING
CIRCLE_CLOSING_TO_NOTHING
CARE_PACKAGE_DROPPING
HOVER_TANK_INBOUND
WINNER
CHAMPION_ELIMINATED
KILL_LEADER_ELIMINATED
NEW_KILL_LEADER
FIRST_BLOOD
INTRO_CHAMPION_CARD
BEGIN_ROUND1
BEGIN_ROUND2
BEGIN_ROUND3
BEGIN_ROUND4
BEGIN_ROUND5
BEGIN_ROUND6
BEGIN_ROUND7
BEGIN_ROUND8
BEGIN_ROUND9
BEGIN_ROUND_FINAL
CHAR_SELECT_TAUNT
GAMECHANGER_ACTIVATE
VICTORY_APEX_CHAMP_SOLO
VICTORY_APEX_CHAMP_SQUAD
MATCH_INTRO
HUNT_AVAIABLE
ENEMY_CAP_TRAIN
SEASONS_GREETINGS
ROUND_WIN_BY_ELIM
TIME_EXPIRED
TRAIN_MOVING
TRAIN_STOP
WINNER_CLOSE_POINTS
TIME_ALMOST_EXPIRED
NARROW_WINNER
WIDE_WINNER
YOU_WINNER
PHONE_LOST
DROPPING_REPLICATOR
ROUND1
ROUND2
ROUND3
ROUND4
ROUND5
ROUND6
ROUND7
ROUND8
ROUND9
ROUND_FINAL
ROUND_PREPARE
ONE_TEAM_WINNING
MATCH_POINT
MATCH_POINT_TIED
MATCH_POINT_SQUAD
MATCH_POINT_ENEMY
SUDDEN_DEATH
SCORE_CLOSE
WINNER_HAS_HORIZON
ROUND_WON
ROUND_LOST
ROUND_PERFECT
ROUND_FLAWLESS
ROUND_CLUTCH
MATCH_STOMP
MATCH_COMEBACK
MATCH_SHUTOUT
DOUBLE_KILL
TRIPLE_KILL
VICTORY_APEX_CHAMP_SOLO_YOU
VICTORY_APEX_CHAMP_SQUAD_YOU
FIRST_BLOOD_HAS_REV
ARMORY_ACCESS_REQUESTED
ARMORY_THREAT_DETECTED
ARMORY_WAVE_ACTIVATED
ARMORY_30_SECONDS
ARMORY_10_SECONDS
ARMORY_PANIC_BUTTON
ARMORY_SUCCESS
ARMORY_REDEPLOY
ARMORY_OPENING
CONTROL_CAPTURE_BONUS_GENERIC
CONTROL_CAPTURE_BONUS_A
CONTROL_CAPTURE_BONUS_B
CONTROL_CAPTURE_BONUS_C
CONTROL_CAPTURE_BONUS_ENDING
CONTROL_ALL_ZONES_OWNED
CONTROL_NEW_RATINGS_LEADER
CONTROL_RATINGS_LEADER_ELIMINATED
CONTROL_BASE_CAMPER_DETECTED
CONTROL_A_CAPTURED
CONTROL_A_NEUTRALIZED
CONTROL_B_CAPTURED
CONTROL_B_NEUTRALIZED
CONTROL_C_CAPTURED
CONTROL_C_NEUTRALIZED
CONTROL_LOCKOUT_BEGIN
CONTROL_LOCKOUT_COMPLETE
CONTROL_LOCKOUT_BROKEN
CONTROL_MRB_TIMEDEVENT_START
CONTROL_MRB_TIMEDEVENT_MRB_SECURED
CONTROL_MRB_TIMEDEVENT_MRB_CALLED_IN
CONTROL_MRB_TIMEDEVENT_MRB_DEPLOYED
CONTROL_MRB_TIMEDEVENT_MRB_EXPIRED
SPONSORED_CARE_PACKAGE_DROPPING
FREEDM_TEAM_HALFWAY
FREEDM_TEAM_NEAR_WINNING
FREEDM_ROUND_1
FREEDM_ROUND_2
FREEDM_ROUND_3
FREEDM_ROUND_COMPLETE
FREEDM_NEXT_ROUND
FREEDM_FINAL_ROUND
FREEDM_WOLF_HALFWAY
FREEDM_BEAR_HALFWAY
FREEDM_EAGLE_HALFWAY
FREEDM_TIGER_HALFWAY
FREEDM_NESSIE_HALFWAY
FREEDM_WOLF_WINNING
FREEDM_BEAR_WINNING
FREEDM_EAGLE_WINNING
FREEDM_TIGER_WINNING
FREEDM_NESSIE_WINNING
TH_TD_FIRST_OBJECTIVE_INCOMING
TH_TD_TEAM_WINNING
TH_OBJECTIVE_INCOMING
TH_OBJECTIVE_CAPTURED
FREEDM_VO_OVERIDE_TEAM_NEAR_WINNING
ENDORSEMENTS_ACTIVATED
FINAL_ENDORSEMENTS_ACTIVATED
ENDORSEMENT_REPLICATOR_DROPPING
ENDORSEMENTS_UNLOCKED
FINAL_ENDORSEMENTS_UNLOCKED
RESPAWNS_DISABLED
LOOTBIN_RESET
EVO_HARVESTERS_ACTIVATE
BEAMSTICK_STAVES_SHIELD_ACTIVATED
BEAMSTICK_STAVES_SHIELD_EXPIRED
MATCH_MODIFIERS_MODIFIER_ENABLED
MATCH_MODIFIERS_MODIFIER_UPDATED
MATCH_MODIFIERS_MODIFIER_DISABLED
MATCH_MODIFIERS_MODIFIER_REROLL
MATCH_MODIFIERS_ENDING_SOON
MATCH_MODIFIERS_ENDING_VERY_SOON
SNBK_ROUND_1
SNBK_ROUND_2
SNBK_ROUND_3
SNBK_ROUND_4
SNBK_ROUND_5
SNBK_ROUND_FINAL
SNAPBACK_EVENT_FIGHT
_count
```

<a id="eSurvivalCommentaryBucket"></a>
### eSurvivalCommentaryBucket

```
enum eSurvivalCommentaryBucket
```
- kind script; VM SERVER; family conversation; enum; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`; differs between VMs

```
CIRCLE_MOVING
FINAL_CIRCLE_MOVING
CIRCLE_CLOSING_TO_NOTHING
CARE_PACKAGE_DROPPING
HOVER_TANK_INBOUND
WINNER
CHAMPION_ELIMINATED
KILL_LEADER_ELIMINATED
NEW_KILL_LEADER
FIRST_BLOOD
INTRO_CHAMPION_CARD
BEGIN_ROUND1
BEGIN_ROUND2
BEGIN_ROUND3
BEGIN_ROUND4
BEGIN_ROUND5
BEGIN_ROUND6
BEGIN_ROUND7
BEGIN_ROUND8
BEGIN_ROUND9
BEGIN_ROUND_FINAL
CHAR_SELECT_TAUNT
GAMECHANGER_ACTIVATE
VICTORY_APEX_CHAMP_SOLO
VICTORY_APEX_CHAMP_SQUAD
MATCH_INTRO
HUNT_AVAIABLE
ENEMY_CAP_TRAIN
SEASONS_GREETINGS
ROUND_WIN_BY_ELIM
TIME_EXPIRED
TRAIN_MOVING
TRAIN_STOP
WINNER_CLOSE_POINTS
TIME_ALMOST_EXPIRED
NARROW_WINNER
WIDE_WINNER
YOU_WINNER
PHONE_LOST
DROPPING_REPLICATOR
ROUND1
ROUND2
ROUND3
ROUND4
ROUND5
ROUND6
ROUND7
ROUND8
ROUND9
ROUND_FINAL
ROUND_PREPARE
ONE_TEAM_WINNING
MATCH_POINT
MATCH_POINT_TIED
MATCH_POINT_SQUAD
MATCH_POINT_ENEMY
SUDDEN_DEATH
SCORE_CLOSE
WINNER_HAS_HORIZON
ROUND_WON
ROUND_LOST
ROUND_PERFECT
ROUND_FLAWLESS
ROUND_CLUTCH
MATCH_STOMP
MATCH_COMEBACK
MATCH_SHUTOUT
DOUBLE_KILL
TRIPLE_KILL
VICTORY_APEX_CHAMP_SOLO_YOU
VICTORY_APEX_CHAMP_SQUAD_YOU
FIRST_BLOOD_HAS_REV
ARMORY_ACCESS_REQUESTED
ARMORY_THREAT_DETECTED
ARMORY_WAVE_ACTIVATED
ARMORY_30_SECONDS
ARMORY_10_SECONDS
ARMORY_PANIC_BUTTON
ARMORY_SUCCESS
ARMORY_REDEPLOY
ARMORY_OPENING
CONTROL_CAPTURE_BONUS_GENERIC
CONTROL_CAPTURE_BONUS_A
CONTROL_CAPTURE_BONUS_B
CONTROL_CAPTURE_BONUS_C
CONTROL_CAPTURE_BONUS_ENDING
CONTROL_ALL_ZONES_OWNED
CONTROL_NEW_RATINGS_LEADER
CONTROL_RATINGS_LEADER_ELIMINATED
CONTROL_BASE_CAMPER_DETECTED
CONTROL_A_CAPTURED
CONTROL_A_NEUTRALIZED
CONTROL_B_CAPTURED
CONTROL_B_NEUTRALIZED
CONTROL_C_CAPTURED
CONTROL_C_NEUTRALIZED
CONTROL_LOCKOUT_BEGIN
CONTROL_LOCKOUT_COMPLETE
CONTROL_LOCKOUT_BROKEN
CONTROL_MRB_TIMEDEVENT_START
CONTROL_MRB_TIMEDEVENT_MRB_SECURED
CONTROL_MRB_TIMEDEVENT_MRB_CALLED_IN
CONTROL_MRB_TIMEDEVENT_MRB_DEPLOYED
CONTROL_MRB_TIMEDEVENT_MRB_EXPIRED
SPONSORED_CARE_PACKAGE_DROPPING
FREEDM_TEAM_HALFWAY
FREEDM_TEAM_NEAR_WINNING
FREEDM_ROUND_1
FREEDM_ROUND_2
FREEDM_ROUND_3
FREEDM_ROUND_COMPLETE
FREEDM_NEXT_ROUND
FREEDM_FINAL_ROUND
FREEDM_WOLF_HALFWAY
FREEDM_BEAR_HALFWAY
FREEDM_EAGLE_HALFWAY
FREEDM_TIGER_HALFWAY
FREEDM_NESSIE_HALFWAY
FREEDM_WOLF_WINNING
FREEDM_BEAR_WINNING
FREEDM_EAGLE_WINNING
FREEDM_TIGER_WINNING
FREEDM_NESSIE_WINNING
TH_TD_FIRST_OBJECTIVE_INCOMING
TH_TD_TEAM_WINNING
TH_OBJECTIVE_INCOMING
TH_OBJECTIVE_CAPTURED
FREEDM_VO_OVERIDE_TEAM_NEAR_WINNING
ENDORSEMENTS_ACTIVATED
FINAL_ENDORSEMENTS_ACTIVATED
ENDORSEMENT_REPLICATOR_DROPPING
ENDORSEMENTS_UNLOCKED
FINAL_ENDORSEMENTS_UNLOCKED
RESPAWNS_DISABLED
LOOTBIN_RESET
EVO_HARVESTERS_ACTIVATE
BEAMSTICK_STAVES_SHIELD_ACTIVATED
BEAMSTICK_STAVES_SHIELD_EXPIRED
MATCH_MODIFIERS_MODIFIER_ENABLED
MATCH_MODIFIERS_MODIFIER_UPDATED
MATCH_MODIFIERS_MODIFIER_DISABLED
MATCH_MODIFIERS_MODIFIER_REROLL
MATCH_MODIFIERS_ENDING_SOON
MATCH_MODIFIERS_ENDING_VERY_SOON
SNBK_ROUND_1
SNBK_ROUND_2
SNBK_ROUND_3
SNBK_ROUND_4
SNBK_ROUND_5
SNBK_ROUND_FINAL
SNAPBACK_EVENT_FIGHT
VICTORY_LEGEND_SOLO
VICTORY_SHADOWSQUAD
SHADOW_PLAYER_RESPAWN
SHADOW_PLAYER_DEATH_FINAL
SHADOW_PLAYER_DEATH_FINAL_REV
SHADOWS_PLAYER_JOIN
SHADOWSQUAD_GROW
SHADOWSQUAD_SPAWNS
CHAR_SELECT_TAUNT_ALT_MAP
STREAK_NEW_KILL_LEADER
CHAMP_DIED_NO_TOP5_STREAK
STREAK_LOST_CHAMP
STREAK_LOST_APEX_PRED
GAMECHANGER_ACTIVATE_SHADOWS
EVAC_SHIP_INCOMING
EVAC_SHIP_INCOMING_SHADOWS
PRE_VICTORY_LEGENDS_SINGLE
PRE_VICTORY_LEGENDS_MULTIPLE
PRE_VICTORY_SHADOWS
SHADOW_REVENGE_KILL
SHADOWARMY_MATCH_START
SHADOWARMY_BEGIN_ROUND
SHADOWARMY_EVAC_SUCCESS
SHADOWARMY_EVAC_FAILED
SHADOWARMY_EVAC_SHIP_BOARDED
SHADOWARMY_EVAC_SHIP_INCOMING
SHADOW_ARMY_NEW_KILL_LEADER_REV
SHADOW_ARMY_NEW_KILL_LEADER_LEGEND
SHADOW_ARMY_BEACON_SABOTAGED
SHADOW_ARMY_BEACON_USING
SHADOW_ARMY_BEACON_COMPLETE
SHADOW_ARMY_LAST_SQUAD
SHADOW_ARMY_FEW_SQUADS
SHADOW_ARMY_FEW_SQUADS_REV
SHADOW_ARMY_HALF_SQUADS
SHADOW_ARMY_HALF_SQUADS_REV
SHADOW_ARMY_LOBA_RESPAWNED
SHADOW_ARMY_CRYPTO_INTRO
SHADOW_ARMY_LOBA_CRYPTO_RESPONSE
SHADOW_ARMY_LOBA_EVAC_INCOMING
SHADOW_ARMY_LOBA_EVAC_ARRIVED
SHADOW_ARMY_LOBA_EVAC_COMPLETE
SHADOW_ARMY_LOBA_EVAC_NEARMISS
_count
```

<a id="eSurvivalCommentaryPlayerType"></a>
### eSurvivalCommentaryPlayerType

```
enum eSurvivalCommentaryPlayerType
```
- kind script; VM SERVER, CLIENT; family conversation; enum; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

```
NONE
CHAMPION
KILLLEADER
SQUADMATE
KILLER
KILLED
CHAMPSQUADMATE
CHAMP_KILLLEADER
_count
```

<a id="eSurvivalCrowdEventState"></a>
### eSurvivalCrowdEventState

```
enum eSurvivalCrowdEventState
```
- kind script; VM SERVER, CLIENT; family conversation; enum; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

```
INVALID
DRONE
CHEER
SHOCK
ROAR
CHANT
```

<a id="eSurvivalEventType"></a>
### eSurvivalEventType

```
enum eSurvivalEventType
```
- kind script; VM CLIENT; family conversation; enum; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`; differs between VMs

```
INVALID
FIRST_CIRCLE_MOVING
CIRCLE_MOVING
FINAL_CIRCLE_MOVING
CIRCLE_CLOSING_TO_NOTHING
CARE_PACKAGE_DROPPING
HOVER_TANK_INBOUND
ONE_VS_ONE
WINNER_WINNER
CIRCLE_MOVES_1MIN
CIRCLE_MOVES_45SEC
CIRCLE_MOVES_30SEC
CIRCLE_MOVES_10SEC
ROUND_TIMER_STARTED
HALF_PLAYERS_ALIVE
PLAYERS_ALIVE_10
PLAYERS_ALIVE_5
HALF_SQUADS_ALIVE
SQUADS_ALIVE_6
SQUADS_ALIVE_3
FIRST_BLOOD
PILOT_KILL
PILOT_DOWNED
PILOT_WOUNDED
PILOT_REVIVED
SQUAD_ELIMINATED
NO_KILLS_FOR_TIME
REPLICATOR_AIRDROP_INCOMING
EVO_HARVESTERS_ACTIVATE
_count
```

<a id="eSurvivalEventType"></a>
### eSurvivalEventType

```
enum eSurvivalEventType
```
- kind script; VM SERVER; family conversation; enum; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`; differs between VMs

```
INVALID
FIRST_CIRCLE_MOVING
CIRCLE_MOVING
FINAL_CIRCLE_MOVING
CIRCLE_CLOSING_TO_NOTHING
CARE_PACKAGE_DROPPING
HOVER_TANK_INBOUND
ONE_VS_ONE
WINNER_WINNER
CIRCLE_MOVES_1MIN
CIRCLE_MOVES_45SEC
CIRCLE_MOVES_30SEC
CIRCLE_MOVES_10SEC
ROUND_TIMER_STARTED
HALF_PLAYERS_ALIVE
PLAYERS_ALIVE_10
PLAYERS_ALIVE_5
HALF_SQUADS_ALIVE
SQUADS_ALIVE_6
SQUADS_ALIVE_3
FIRST_BLOOD
PILOT_KILL
PILOT_DOWNED
PILOT_WOUNDED
PILOT_REVIVED
SQUAD_ELIMINATED
NO_KILLS_FOR_TIME
REPLICATOR_AIRDROP_INCOMING
EVO_HARVESTERS_ACTIVATE
TITANS_DROPPING
_count
```

<a id="eSurvivalHostType"></a>
### eSurvivalHostType

```
enum eSurvivalHostType
```
- kind script; VM CLIENT; family conversation; enum; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`; differs between VMs

```
INVALID
AI
BLISK
MIRAGE
ARENAS
MAGGIE
OCTANE
LOBA
CRYPTO
_count
```

<a id="eSurvivalHostType"></a>
### eSurvivalHostType

```
enum eSurvivalHostType
```
- kind script; VM SERVER; family conversation; enum; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`; differs between VMs

```
INVALID
AI
BLISK
MIRAGE
ARENAS
MAGGIE
OCTANE
LOBA
CRYPTO
NOC
REV_ARMY
_count
```

<a id="FAR_FROM_CIRCLE_DISTANCE"></a>
### FAR_FROM_CIRCLE_DISTANCE

```
const float FAR_FROM_CIRCLE_DISTANCE = 2
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="ForcePlayConversationToAll"></a>
### ForcePlayConversationToAll

```
void ForcePlayConversationToAll( string conversationType )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="ForcePlayConversationToPlayer"></a>
### ForcePlayConversationToPlayer

```
void ForcePlayConversationToPlayer( string conversationType, entity player )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`
- Like PlayConversation, but no checking for flags

<a id="ForcePlayConversationToTeam"></a>
### ForcePlayConversationToTeam

```
void ForcePlayConversationToTeam( string conversationType, int team )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="GetAllAmbientDialogue"></a>
### GetAllAmbientDialogue

```
array<AmbientConversationData> GetAllAmbientDialogue(  )
```
- kind script; VM SERVER, CLIENT, UI; family conversation; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`

<a id="GetConditionalAltCondPlayerCharacterFromAlias"></a>
### GetConditionalAltCondPlayerCharacterFromAlias

```
ItemFlavor GetConditionalAltCondPlayerCharacterFromAlias( string conAltAlias )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="GetConditionalAltDialogue"></a>
### GetConditionalAltDialogue

```
string GetConditionalAltDialogue( string dialogueEventName, entity speakingPlayer, entity condPlayer, bool existenceCheck = false )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="GetConditionalAltMapOnlyDialogue"></a>
### GetConditionalAltMapOnlyDialogue

```
string GetConditionalAltMapOnlyDialogue( string dialogueEventName, entity speakingPlayer )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="GetConditionalAltPingExtension"></a>
### GetConditionalAltPingExtension

```
string GetConditionalAltPingExtension( entity speakingPlayer, entity subjectEnt, string pingEventName, string currentExt, bool forceConAlt, bool stompConAlt )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="GetConversationIndex"></a>
### GetConversationIndex

```
int GetConversationIndex( string conversation )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="GetDialogueDebugLevel"></a>
### GetDialogueDebugLevel

```
int GetDialogueDebugLevel(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="GetNearbyEnemyGrunts"></a>
### GetNearbyEnemyGrunts

```
array<entity> GetNearbyEnemyGrunts( vector origin, int team, float range = AI_CONVERSATION_RANGE )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="GetNearbyFriendlyGrunts"></a>
### GetNearbyFriendlyGrunts

```
array<entity> GetNearbyFriendlyGrunts( vector origin, int team, float range = AI_CONVERSATION_RANGE )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="IsBattleChatterAllowedBasedOnGameState"></a>
### IsBattleChatterAllowedBasedOnGameState

```
bool IsBattleChatterAllowedBasedOnGameState( string conversationType )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="IsBattleChatterEnabled"></a>
### IsBattleChatterEnabled

```
bool IsBattleChatterEnabled(  )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="IsBattleChatterLineEnabled"></a>
### IsBattleChatterLineEnabled

```
bool IsBattleChatterLineEnabled( string conversationType )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="IsCommentaryEventEnabled"></a>
### IsCommentaryEventEnabled

```
bool IsCommentaryEventEnabled( int eventType )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="KILL_LEADER_MIN_KILL_REQUIREMENT"></a>
### KILL_LEADER_MIN_KILL_REQUIREMENT

```
const int KILL_LEADER_MIN_KILL_REQUIREMENT = 3
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="MAX_SPEAKER_DISTANCE_FROM_EVENT_FOR_CROWD"></a>
### MAX_SPEAKER_DISTANCE_FROM_EVENT_FOR_CROWD

```
const float MAX_SPEAKER_DISTANCE_FROM_EVENT_FOR_CROWD = 6000
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="NOTEWORTHY_KILL_DISTANCE"></a>
### NOTEWORTHY_KILL_DISTANCE

```
const float NOTEWORTHY_KILL_DISTANCE = 300 * 12
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="NUM_NEARBY_SPEAKERS_TO_PLAY_FROM"></a>
### NUM_NEARBY_SPEAKERS_TO_PLAY_FROM

```
const int NUM_NEARBY_SPEAKERS_TO_PLAY_FROM = 2
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="PickCommentaryLineFromBucket"></a>
### PickCommentaryLineFromBucket

```
string PickCommentaryLineFromBucket( int bucket )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="PickCommentaryLineFromBucketAndHost"></a>
### PickCommentaryLineFromBucketAndHost

```
string PickCommentaryLineFromBucketAndHost( int bucket, int host )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="PlayAmbientDialogueLineToSpeakerAndTeamThatBlocksLowerPriorityLines"></a>
### PlayAmbientDialogueLineToSpeakerAndTeamThatBlocksLowerPriorityLines

```
void PlayAmbientDialogueLineToSpeakerAndTeamThatBlocksLowerPriorityLines( entity speakingPlayer, string name )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayAnnouncerLineThroughDeathWithPriority"></a>
### PlayAnnouncerLineThroughDeathWithPriority

```
void PlayAnnouncerLineThroughDeathWithPriority( string conversationName, string soundAlias, int priority, string waveformName = "" )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="PlayBattleChatterAliasIdToSpeakerAndPlayers"></a>
### PlayBattleChatterAliasIdToSpeakerAndPlayers

```
void PlayBattleChatterAliasIdToSpeakerAndPlayers( entity speakingPlayer, int aliasID, array<entity> players, int dialogueFlags = 0 )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineDelayedToPlayer"></a>
### PlayBattleChatterLineDelayedToPlayer

```
void PlayBattleChatterLineDelayedToPlayer( entity speakingPlayer, string chatterLine, float delay )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineDelayedToSpeakerAndTeam"></a>
### PlayBattleChatterLineDelayedToSpeakerAndTeam

```
void PlayBattleChatterLineDelayedToSpeakerAndTeam( entity speakingPlayer, string chatterLine, float delay )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineDelayedToSpeakerAndTeamWithDebounceTime_Thread"></a>
### PlayBattleChatterLineDelayedToSpeakerAndTeamWithDebounceTime_Thread

```
void PlayBattleChatterLineDelayedToSpeakerAndTeamWithDebounceTime_Thread( entity speakingPlayer, string chatterLine, float delay, float debounceMin, float debounceMax, entity addressee = null, bool isDebounceForAllTeamSpeakers = false )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineDelayedToSpeakerWithDebounceTime_Thread"></a>
### PlayBattleChatterLineDelayedToSpeakerWithDebounceTime_Thread

```
void PlayBattleChatterLineDelayedToSpeakerWithDebounceTime_Thread( string conversationType, entity listeningPlayer, entity speakingPlayer, float delay, float debounceMin, float debounceMax, entity addressee = null )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineToPlayer"></a>
### PlayBattleChatterLineToPlayer

```
void PlayBattleChatterLineToPlayer( string conversationType, entity listeningPlayer, entity speakingPlayer, entity addressee = null )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineToPlayerThatBlocksLowerPriorityLines"></a>
### PlayBattleChatterLineToPlayerThatBlocksLowerPriorityLines

```
void PlayBattleChatterLineToPlayerThatBlocksLowerPriorityLines( string conversationType, entity listeningPlayer, entity speakingPlayer )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineToSpeakerAndOtherPlayer"></a>
### PlayBattleChatterLineToSpeakerAndOtherPlayer

```
void PlayBattleChatterLineToSpeakerAndOtherPlayer( entity speakingPlayer, entity otherPlayer, string chatterLine )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineToSpeakerAndTeam"></a>
### PlayBattleChatterLineToSpeakerAndTeam

```
void PlayBattleChatterLineToSpeakerAndTeam( entity speakingPlayer, string chatterLine, entity addressee = null )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineToSpeakerAndTeamThatBlocksLowerPriorityLines"></a>
### PlayBattleChatterLineToSpeakerAndTeamThatBlocksLowerPriorityLines

```
void PlayBattleChatterLineToSpeakerAndTeamThatBlocksLowerPriorityLines( entity speakingPlayer, string chatterLine )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineToSpeakerAndTeamWithDebounceTime"></a>
### PlayBattleChatterLineToSpeakerAndTeamWithDebounceTime

```
void PlayBattleChatterLineToSpeakerAndTeamWithDebounceTime( entity speakingPlayer, string chatterLine, float debounceMin, float debounceMax, entity addressee = null, bool isDebounceForAllTeamSpeakers = false )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineToSpeakerWithDebounceTime"></a>
### PlayBattleChatterLineToSpeakerWithDebounceTime

```
void PlayBattleChatterLineToSpeakerWithDebounceTime( string conversationType, entity listeningPlayer, entity speakingPlayer, float debounceMin, float debounceMax, entity addressee = null )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterLineToTeamButNotSpeaker"></a>
### PlayBattleChatterLineToTeamButNotSpeaker

```
void PlayBattleChatterLineToTeamButNotSpeaker( entity speakingPlayer, string chatterLine )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayBattleChatterToSelfOnClient"></a>
### PlayBattleChatterToSelfOnClient

```
void PlayBattleChatterToSelfOnClient( entity self, string chatterLine )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="PlayBattleChatterToSelfOnClientAndTeamOnServer"></a>
### PlayBattleChatterToSelfOnClientAndTeamOnServer

```
void PlayBattleChatterToSelfOnClientAndTeamOnServer( entity speaker, string chatterLine )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="PlayCommentaryLineToAllPlayers"></a>
### PlayCommentaryLineToAllPlayers

```
void PlayCommentaryLineToAllPlayers( string dialogueRef, string dialogueResponseRef = "" )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayCommentaryLineToAllPlayersDelayed"></a>
### PlayCommentaryLineToAllPlayersDelayed

```
void PlayCommentaryLineToAllPlayersDelayed( string dialogueRef, float delay, string dialogueResponseRef = "" )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayCommentaryLineToPlayerArray"></a>
### PlayCommentaryLineToPlayerArray

```
void PlayCommentaryLineToPlayerArray( string dialogueRef, array<entity> players, string dialogueResponseRef = "" )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayCommentaryLineToPlayerArrayDelayed"></a>
### PlayCommentaryLineToPlayerArrayDelayed

```
void PlayCommentaryLineToPlayerArrayDelayed( string dialogueRef, float delay, array<entity> players, string dialogueResponseRef = "" )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayCommentaryLineWithSquadBasedResponse"></a>
### PlayCommentaryLineWithSquadBasedResponse

```
void PlayCommentaryLineWithSquadBasedResponse( string commentaryDialogueRef, string mySquadResponseRef, string notMySquadResponseRef, entity eventInstigator, string eventInstigatorResponse = "", int excludedTeam = -1, bool passAddressee = false )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="PlayConversationToAll"></a>
### PlayConversationToAll

```
void PlayConversationToAll( string conversationType )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlayConversationToAllExcept"></a>
### PlayConversationToAllExcept

```
void PlayConversationToAllExcept( string conversationType, array<entity> exceptions )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlayConversationToLocalClient"></a>
### PlayConversationToLocalClient

```
void PlayConversationToLocalClient( string convAlias )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="PlayConversationToPlayer"></a>
### PlayConversationToPlayer

```
void PlayConversationToPlayer( string conversationType, entity player )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlayConversationToTeam"></a>
### PlayConversationToTeam

```
void PlayConversationToTeam( string conversationType, int team )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlayConversationToTeamExceptPlayer"></a>
### PlayConversationToTeamExceptPlayer

```
void PlayConversationToTeamExceptPlayer( string conversationType, int team, entity excludePlayer )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlayerHasFlavorDibsLineForItem"></a>
### PlayerHasFlavorDibsLineForItem

```
bool PlayerHasFlavorDibsLineForItem( entity player, string itemName )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="PlayOneLinerConversationOnEntWithPriority"></a>
### PlayOneLinerConversationOnEntWithPriority

```
void PlayOneLinerConversationOnEntWithPriority( string conversationName, string soundAlias, entity ent, int priority )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="PlaySpectreChatterMPLine"></a>
### PlaySpectreChatterMPLine

```
void PlaySpectreChatterMPLine( entity spectre, string chatterLine )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_spectre_chatter_mp.gnut`

<a id="PlaySpectreChatterMPLineAfterDelay"></a>
### PlaySpectreChatterMPLineAfterDelay

```
void PlaySpectreChatterMPLineAfterDelay( entity spectre, string chatterLine, float delay = 0.3 )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_spectre_chatter_mp.gnut`

<a id="PlaySpectreChatterToAll"></a>
### PlaySpectreChatterToAll

```
void PlaySpectreChatterToAll( string conversationType, entity spectre, float rangeSqr = AI_CONVERSATION_RANGE_SQR )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlaySpectreChatterToPlayer"></a>
### PlaySpectreChatterToPlayer

```
void PlaySpectreChatterToPlayer( string conversationType, entity player, entity spectre, float rangeSqr = AI_CONVERSATION_RANGE_SQR )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlaySpectreChatterToTeam"></a>
### PlaySpectreChatterToTeam

```
void PlaySpectreChatterToTeam( string conversationType, team, entity spectre, float rangeSqr = AI_CONVERSATION_RANGE_SQR )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlaySquadConversation"></a>
### PlaySquadConversation

```
void PlaySquadConversation( string conversationType, entity ai )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlaySquadConversationToAll"></a>
### PlaySquadConversationToAll

```
void PlaySquadConversationToAll( string conversationType, entity ai, float rangeSqr = AI_CONVERSATION_RANGE_SQR )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlaySquadConversationToPlayer"></a>
### PlaySquadConversationToPlayer

```
void PlaySquadConversationToPlayer( string conversationType, entity player, entity ai, float rangeSqr = AI_CONVERSATION_RANGE_SQR )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="PlaySquadConversationToTeam"></a>
### PlaySquadConversationToTeam

```
void PlaySquadConversationToTeam( string conversationType, int team, entity ai, float rangeSqr = AI_CONVERSATION_RANGE_SQR )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="RegisterCommentaryBuckets"></a>
### RegisterCommentaryBuckets

```
void RegisterCommentaryBuckets( asset dt )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="RegisterDisabledBattleChatterEvents"></a>
### RegisterDisabledBattleChatterEvents

```
void RegisterDisabledBattleChatterEvents( array<string> disabledEvents )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="RegisterTriggerByNameForAmbientConversation"></a>
### RegisterTriggerByNameForAmbientConversation

```
void RegisterTriggerByNameForAmbientConversation( string trigName, string conversationName, bool randomizeCallbacks = true )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`

<a id="RegisterTriggerByNameForAmbientConversationArray"></a>
### RegisterTriggerByNameForAmbientConversationArray

```
void RegisterTriggerByNameForAmbientConversationArray( string trigName, array<string> conversationNames, bool randomizeCallbacks = true )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`

<a id="RemoveSpeakerFromBlacklist"></a>
### RemoveSpeakerFromBlacklist

```
void RemoveSpeakerFromBlacklist( character )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="ResetSquadConversationDebounceTimers"></a>
### ResetSquadConversationDebounceTimers

```
void ResetSquadConversationDebounceTimers(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="ScriptDialog_PilotCloaked"></a>
### ScriptDialog_PilotCloaked

```
void ScriptDialog_PilotCloaked( entity guy, entity enemy )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="ServerCallback_AnnouncePlayerBreaksEnemyShield"></a>
### ServerCallback_AnnouncePlayerBreaksEnemyShield

```
void ServerCallback_AnnouncePlayerBreaksEnemyShield( entity playerBroken )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="ServerCallback_PlayConversation"></a>
### ServerCallback_PlayConversation

```
void ServerCallback_PlayConversation( int conversationIndex )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="ServerCallback_PlaySpectreChatterMP"></a>
### ServerCallback_PlaySpectreChatterMP

```
void ServerCallback_PlaySpectreChatterMP( int conversationIndex, entity spectre )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/sh_spectre_chatter_mp.gnut`

<a id="ServerCallback_PlaySquadConversation"></a>
### ServerCallback_PlaySquadConversation

```
void ServerCallback_PlaySquadConversation( int conversationIndex, int eHandle1, int eHandle2, int eHandle3, int eHandle4 )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="ServerCallback_Survival_HighlightedPlayerKilled"></a>
### ServerCallback_Survival_HighlightedPlayerKilled

```
void ServerCallback_Survival_HighlightedPlayerKilled( entity killedPlayer, entity killer, int playerType )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="ServerCallback_Survival_NewKillLeader"></a>
### ServerCallback_Survival_NewKillLeader

```
void ServerCallback_Survival_NewKillLeader( entity killLeader, int numKills )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="ServerCallback_Survival_PlayCrowdEvent"></a>
### ServerCallback_Survival_PlayCrowdEvent

```
void ServerCallback_Survival_PlayCrowdEvent( vector eventOrigin, int eventType )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="SetCanDoDamageCallout"></a>
### SetCanDoDamageCallout

```
void SetCanDoDamageCallout( entity player, bool canDo )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SetCommentaryEnabled"></a>
### SetCommentaryEnabled

```
void SetCommentaryEnabled( bool value )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SetDialogueDebugLevel"></a>
### SetDialogueDebugLevel

```
void SetDialogueDebugLevel( int level )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="SetGlobalForcedDialogueOnly"></a>
### SetGlobalForcedDialogueOnly

```
void SetGlobalForcedDialogueOnly( bool value )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="SetPlayerForcedDialogueOnly"></a>
### SetPlayerForcedDialogueOnly

```
void SetPlayerForcedDialogueOnly( entity player, bool value )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_conversation_schedule.gnut`

<a id="ShAmbientDialogue_Init"></a>
### ShAmbientDialogue_Init

```
void ShAmbientDialogue_Init(  )
```
- kind script; VM SERVER, CLIENT, UI; family conversation; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`

<a id="ShouldForcePlayConditionalAlt"></a>
### ShouldForcePlayConditionalAlt

```
bool ShouldForcePlayConditionalAlt( string conAltAlias )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="ShouldPlayBattleChatter"></a>
### ShouldPlayBattleChatter

```
bool ShouldPlayBattleChatter( string conversationType, entity listeningPlayer, entity speakingPlayer )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="ShouldPlaySpectreChatterMPLine"></a>
### ShouldPlaySpectreChatterMPLine

```
bool ShouldPlaySpectreChatterMPLine( string conversationType, entity player, entity spectre )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_spectre_chatter_mp.gnut`

<a id="ShouldStopBattleChatter"></a>
### ShouldStopBattleChatter

```
bool ShouldStopBattleChatter( entity listeningPlayer )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="ShSpectreChatter_MP_Init"></a>
### ShSpectreChatter_MP_Init

```
void ShSpectreChatter_MP_Init(  )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_spectre_chatter_mp.gnut`

<a id="ShSurvivalCommentary_Init"></a>
### ShSurvivalCommentary_Init

```
void ShSurvivalCommentary_Init(  )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="SOUND_NEW_KILL_LEADER"></a>
### SOUND_NEW_KILL_LEADER

```
const string SOUND_NEW_KILL_LEADER = " "
```
- kind script; VM CLIENT; family conversation; const; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="SpectreChatter_MP_Init"></a>
### SpectreChatter_MP_Init

```
void SpectreChatter_MP_Init(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_spectre_chatter_mp.gnut`

<a id="STANDARD_CROWD_ACTIVE_TIME"></a>
### STANDARD_CROWD_ACTIVE_TIME

```
const float STANDARD_CROWD_ACTIVE_TIME = 10
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="STANDARD_CROWD_CHANT_BEFORE_CIRCLE_CLOSE_TIME"></a>
### STANDARD_CROWD_CHANT_BEFORE_CIRCLE_CLOSE_TIME

```
const float STANDARD_CROWD_CHANT_BEFORE_CIRCLE_CLOSE_TIME = 60
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="STANDARD_CROWD_CHEER_TIME"></a>
### STANDARD_CROWD_CHEER_TIME

```
const float STANDARD_CROWD_CHEER_TIME = 8
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="STANDARD_CROWD_OVATION_TIME"></a>
### STANDARD_CROWD_OVATION_TIME

```
const float STANDARD_CROWD_OVATION_TIME = 4
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="STANDARD_CROWD_QUIET_TIME"></a>
### STANDARD_CROWD_QUIET_TIME

```
const float STANDARD_CROWD_QUIET_TIME = 12
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="STANDARD_DELAY_BETWEEN_SPEAKER_ONESHOTS"></a>
### STANDARD_DELAY_BETWEEN_SPEAKER_ONESHOTS

```
const float STANDARD_DELAY_BETWEEN_SPEAKER_ONESHOTS = 4
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="STANDARD_DELAY_BETWEEN_SPEAKER_OVATIONS"></a>
### STANDARD_DELAY_BETWEEN_SPEAKER_OVATIONS

```
const float STANDARD_DELAY_BETWEEN_SPEAKER_OVATIONS = 1
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="StopBattleChatterLinesForPlayer"></a>
### StopBattleChatterLinesForPlayer

```
void StopBattleChatterLinesForPlayer( entity listeningPlayer, int dialogueFlags = 0 )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="StopBattleChatterLinesForSpeakerAndTeam"></a>
### StopBattleChatterLinesForSpeakerAndTeam

```
void StopBattleChatterLinesForSpeakerAndTeam( entity speakingPlayer )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_AddWeaponPickupChatterVoice"></a>
### SurvivalCommentary_AddWeaponPickupChatterVoice

```
void SurvivalCommentary_AddWeaponPickupChatterVoice( string voice )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_AllowLinePastPlayingState"></a>
### SurvivalCommentary_AllowLinePastPlayingState

```
void SurvivalCommentary_AllowLinePastPlayingState( string conversation )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="SurvivalCommentary_ClearCurrentSpeakerPrefix"></a>
### SurvivalCommentary_ClearCurrentSpeakerPrefix

```
void SurvivalCommentary_ClearCurrentSpeakerPrefix(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="SurvivalCommentary_GetChampionEEH"></a>
### SurvivalCommentary_GetChampionEEH

```
EncodedEHandle SurvivalCommentary_GetChampionEEH(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_GetChampionTeam"></a>
### SurvivalCommentary_GetChampionTeam

```
int SurvivalCommentary_GetChampionTeam(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_GetCommentaryString"></a>
### SurvivalCommentary_GetCommentaryString

```
string SurvivalCommentary_GetCommentaryString( int infoId )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="SurvivalCommentary_GetCurrentSpeakerPrefix"></a>
### SurvivalCommentary_GetCurrentSpeakerPrefix

```
string SurvivalCommentary_GetCurrentSpeakerPrefix(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="SurvivalCommentary_GetHost"></a>
### SurvivalCommentary_GetHost

```
int SurvivalCommentary_GetHost(  )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="SurvivalCommentary_GetKillLeaderEEH"></a>
### SurvivalCommentary_GetKillLeaderEEH

```
EncodedEHandle SurvivalCommentary_GetKillLeaderEEH(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_Init"></a>
### SurvivalCommentary_Init

```
void SurvivalCommentary_Init(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_InitThreatChatterForPlayer"></a>
### SurvivalCommentary_InitThreatChatterForPlayer

```
void SurvivalCommentary_InitThreatChatterForPlayer( entity player )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_IsEnabled"></a>
### SurvivalCommentary_IsEnabled

```
bool SurvivalCommentary_IsEnabled(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="SurvivalCommentary_KillLeaderUpdate"></a>
### SurvivalCommentary_KillLeaderUpdate

```
void SurvivalCommentary_KillLeaderUpdate( entity pilot )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_OnSuccessfulReload"></a>
### SurvivalCommentary_OnSuccessfulReload

```
void SurvivalCommentary_OnSuccessfulReload( entity player )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_OnThreatActivationBombardment"></a>
### SurvivalCommentary_OnThreatActivationBombardment

```
void SurvivalCommentary_OnThreatActivationBombardment( entity player, ThreatEventCallbackData data )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_OnThreatActivationGrenade"></a>
### SurvivalCommentary_OnThreatActivationGrenade

```
void SurvivalCommentary_OnThreatActivationGrenade( entity player, ThreatEventCallbackData data )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_PickChampion"></a>
### SurvivalCommentary_PickChampion

```
void SurvivalCommentary_PickChampion(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_SetBattleChatterEnabled"></a>
### SurvivalCommentary_SetBattleChatterEnabled

```
void SurvivalCommentary_SetBattleChatterEnabled( bool value )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="SurvivalCommentary_SetEventEnabled"></a>
### SurvivalCommentary_SetEventEnabled

```
void SurvivalCommentary_SetEventEnabled( int eventType, bool value )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="SurvivalCommentary_SetHost"></a>
### SurvivalCommentary_SetHost

```
void SurvivalCommentary_SetHost( int mainHost )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="SurvivalCommentary_SetStringCallback"></a>
### SurvivalCommentary_SetStringCallback

```
void SurvivalCommentary_SetStringCallback( string functionref ( int ) stringCallback )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_survival_commentary.gnut`

<a id="SurvivalCommentaryEvent"></a>
### SurvivalCommentaryEvent

```
struct SurvivalCommentaryEvent
```
- kind script; VM SERVER, CLIENT; family conversation; struct; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

```
vector origin
int eventType = -1
float eventTimeStamp
entity victim
entity attacker
bool markedDirty = false
int damageType
int damageSourceID
float distanceBetweenPlayers = -1
int commentaryUseType = -1
```

<a id="SurvivalCrowdEvent"></a>
### SurvivalCrowdEvent

```
struct SurvivalCrowdEvent
```
- kind script; VM SERVER, CLIENT; family conversation; struct; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

```
vector origin
float eventStartTime
float timeSinceLastEvent
int crowdState
int eventType
float influenceDistance = 2048
array<entity> controlledSpeakers
```

<a id="TIME_BETWEEN_KILLS_TO_TRIGGER_COMMENT"></a>
### TIME_BETWEEN_KILLS_TO_TRIGGER_COMMENT

```
const int TIME_BETWEEN_KILLS_TO_TRIGGER_COMMENT = 60 * 3
```
- kind script; VM SERVER, CLIENT; family conversation; const; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="ToggleCommentaryDebug"></a>
### ToggleCommentaryDebug

```
void ToggleCommentaryDebug(  )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="ToggleCrowdSystem"></a>
### ToggleCrowdSystem

```
void ToggleCrowdSystem(  )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="TryFindSpeakingPlayerOnTeam"></a>
### TryFindSpeakingPlayerOnTeam

```
entity TryFindSpeakingPlayerOnTeam( int team )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="TryFindSpeakingPlayerOnTeam_OnlyAllowSpecificCharacters"></a>
### TryFindSpeakingPlayerOnTeam_OnlyAllowSpecificCharacters

```
entity TryFindSpeakingPlayerOnTeam_OnlyAllowSpecificCharacters( int team, array<string> allowedCharactersStringArray )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`
- Find a valid speaking player on the passed in team, but only if there is someone on the team that matches the character in the passed in array. This is used when we only want specific Legends playing lines.

<a id="TryFindSpeakingPlayerOnTeamDisallowSelf"></a>
### TryFindSpeakingPlayerOnTeamDisallowSelf

```
entity TryFindSpeakingPlayerOnTeamDisallowSelf( int team, entity forbiddenPlayer, bool chooseSelfIfSolo = false )
```
- kind script; VM SERVER, CLIENT; family conversation; source `scripts/vscripts/conversation/sh_survival_commentary.gnut`

<a id="TryPlayAmbientConversation"></a>
### TryPlayAmbientConversation

```
void TryPlayAmbientConversation( string conversationName, int team, entity touchingEnt, entity trig )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`
- This function is called from an anonymous function callback, created in RegisterTriggerByNameForAmbientConversations_Internal Safety checks for whether this should be called or not happen in there.

<a id="TryPlayNonTriggerAmbientConversation"></a>
### TryPlayNonTriggerAmbientConversation

```
bool TryPlayNonTriggerAmbientConversation( string conversationName, int team, array<entity> squad )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/sh_ambient_dialogue.gnut`
- This is manually called for ambients without triggers.

<a id="TryPlayWeaponBattleChatterLine"></a>
### TryPlayWeaponBattleChatterLine

```
void TryPlayWeaponBattleChatterLine( entity weaponOwner, entity weapon )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="TryPlayWeaponPickupBattleChatter"></a>
### TryPlayWeaponPickupBattleChatter

```
void TryPlayWeaponPickupBattleChatter( entity player, entity weapon )
```
- kind script; VM SERVER; family conversation; source `scripts/vscripts/conversation/_survival_commentary.gnut`

<a id="VerifyConversationAliases"></a>
### VerifyConversationAliases

```
void VerifyConversationAliases(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="WaveformVideoSwitchTest"></a>
### WaveformVideoSwitchTest

```
var WaveformVideoSwitchTest(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`

<a id="WaveformVideoTest"></a>
### WaveformVideoTest

```
var WaveformVideoTest(  )
```
- kind script; VM CLIENT; family conversation; source `scripts/vscripts/conversation/cl_conversation.gnut`
