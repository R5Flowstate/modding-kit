# S30 script API reference

## Family: endorsements (205 entries)

<a id="Beamstick_Endorsements_Init"></a>
### Beamstick_Endorsements_Init

```
void Beamstick_Endorsements_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_beamstick_endorsements.gnut`

<a id="Beamstick_Endorsements_IsEnabled"></a>
### Beamstick_Endorsements_IsEnabled

```
bool Beamstick_Endorsements_IsEnabled(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_beamstick_endorsements.gnut`

<a id="ClientToServer_ClockUp_Endorsements_EquipClockUpWildCard"></a>
### ClientToServer_ClockUp_Endorsements_EquipClockUpWildCard

```
void ClientToServer_ClockUp_Endorsements_EquipClockUpWildCard( entity player, int endorsementID, int sponsorType )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClientToServer_Endorsements_Delivery_FullmapPing_PingCrafterFromMap"></a>
### ClientToServer_Endorsements_Delivery_FullmapPing_PingCrafterFromMap

```
void ClientToServer_Endorsements_Delivery_FullmapPing_PingCrafterFromMap( entity player, entity crafter )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="ClientToServer_Endorsements_PlayerCraftsEndorsement"></a>
### ClientToServer_Endorsements_PlayerCraftsEndorsement

```
void ClientToServer_Endorsements_PlayerCraftsEndorsement( entity player, int itemId, int sponsorType )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="ClientToServer_Endorsements_RoundBased_SelectionEndorsement"></a>
### ClientToServer_Endorsements_RoundBased_SelectionEndorsement

```
void ClientToServer_Endorsements_RoundBased_SelectionEndorsement( entity player, int itemId, int sponsorType )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_round_based.gnut`

<a id="ClientToServer_Endorsements_ShutdownReplicatorMenu"></a>
### ClientToServer_Endorsements_ShutdownReplicatorMenu

```
void ClientToServer_Endorsements_ShutdownReplicatorMenu( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="ClockUp_Endorsements_Crafted_Announcement"></a>
### ClockUp_Endorsements_Crafted_Announcement

```
void ClockUp_Endorsements_Crafted_Announcement( entity player, EndorsementDefinition endorsementDef )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_Endorsements_DismissAnnouncement"></a>
### ClockUp_Endorsements_DismissAnnouncement

```
void ClockUp_Endorsements_DismissAnnouncement(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_Endorsements_GetClockUpGadgetOptions"></a>
### ClockUp_Endorsements_GetClockUpGadgetOptions

```
EndorsementChoiceData ClockUp_Endorsements_GetClockUpGadgetOptions(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_Endorsements_Init"></a>
### ClockUp_Endorsements_Init

```
void ClockUp_Endorsements_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_Endorsements_IsEnabled"></a>
### ClockUp_Endorsements_IsEnabled

```
bool ClockUp_Endorsements_IsEnabled(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_Endorsements_IsPingNagVisible"></a>
### ClockUp_Endorsements_IsPingNagVisible

```
bool ClockUp_Endorsements_IsPingNagVisible(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_Endorsements_SelectClockUpGadgetOption"></a>
### ClockUp_Endorsements_SelectClockUpGadgetOption

```
void ClockUp_Endorsements_SelectClockUpGadgetOption( entity player, EndorsementDefinition selectedEndorsementDefinition )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_HandleEndorsementSlotPositioning"></a>
### ClockUp_HandleEndorsementSlotPositioning

```
void ClockUp_HandleEndorsementSlotPositioning( var button, int buttonScriptId, entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_HideEndorsementFirstUseHint"></a>
### ClockUp_HideEndorsementFirstUseHint

```
void ClockUp_HideEndorsementFirstUseHint(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_PlayerHasClockUpEndorsement"></a>
### ClockUp_PlayerHasClockUpEndorsement

```
bool ClockUp_PlayerHasClockUpEndorsement( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ClockUp_ShowEndorsementFirstUseHint"></a>
### ClockUp_ShowEndorsementFirstUseHint

```
void ClockUp_ShowEndorsementFirstUseHint( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="DEV_GetAllEndorsementDefinitions"></a>
### DEV_GetAllEndorsementDefinitions

```
array< DEV_UI_EndorsementDefinition > DEV_GetAllEndorsementDefinitions(  )
```
- kind script; VM UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="DEV_LoadEndorsementDefinitions"></a>
### DEV_LoadEndorsementDefinitions

```
void DEV_LoadEndorsementDefinitions( asset dataTableAsset = ENDORSEMENTS_ASSET_ENDORSEMENT_DEFINITIONS )
```
- kind script; VM UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="DEV_UI_EndorsementDefinition"></a>
### DEV_UI_EndorsementDefinition

```
struct DEV_UI_EndorsementDefinition
```
- kind script; VM UI; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
string endorsementRef = ""
string displayName = " "
int endorsementType = eEndorsementType.INVALID
```

<a id="eEndorsementConveyanceFlags"></a>
### eEndorsementConveyanceFlags

```
enum eEndorsementConveyanceFlags
```
- kind script; VM CLIENT, UI; family endorsements; enum; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
UNIT_FRAME = (1 << 1)
UNIT_FRAME_TEAM = (1 << 2)
TOAST = (1 << 3)
TOAST_TEAM = (1 << 4)
ANNOUNCEMENT = (1 << 5)
ANNOUNCEMENT_TEAM = (1 << 6)
WEAPON_STATUS = (1 << 7)
```

<a id="eEndorsementDeliveryType"></a>
### eEndorsementDeliveryType

```
enum eEndorsementDeliveryType
```
- kind script; VM CLIENT, UI; family endorsements; enum; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
GROUNDED_CRAFTERS
__DISABLED
```

<a id="eEndorsementSponsor"></a>
### eEndorsementSponsor

```
enum eEndorsementSponsor
```
- kind script; VM CLIENT; family endorsements; enum; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
ENDORSEMENT_SPONSOR_INVALID
ENDORSEMENT_SPONSOR_DEMON
ENDORSEMENT_SPONSOR_REAPER
ENDORSEMENT_SPONSOR_WILD_CARD
ENDORSEMENT_SPONSOR_CLOCKUP
_COUNT
```

<a id="eEndorsementType"></a>
### eEndorsementType

```
enum eEndorsementType
```
- kind script; VM CLIENT, UI; family endorsements; enum; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
INVALID = -1
PASSIVE
ITEM
GADGET
DUMMY
PROGRESSIVE_WEAPON_MOD
PROGRESSIVE_PLAYER_MOD
PROGRESSIVE_SCRIPTED
PROGRESSIVE_STATUS_EFFECT
_count
```

<a id="Endorsement_AirborneScan_Init"></a>
### Endorsement_AirborneScan_Init

```
void Endorsement_AirborneScan_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_airborne_scan.nut`

<a id="ENDORSEMENT_ANNOUNCEMENT_SOUND_ALIAS"></a>
### ENDORSEMENT_ANNOUNCEMENT_SOUND_ALIAS

```
const string ENDORSEMENT_ANNOUNCEMENT_SOUND_ALIAS = " "
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="Endorsement_ArcRounds_Init"></a>
### Endorsement_ArcRounds_Init

```
void Endorsement_ArcRounds_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_arcrounds.nut`

<a id="Endorsement_BrainFreeze_GetDuration"></a>
### Endorsement_BrainFreeze_GetDuration

```
float Endorsement_BrainFreeze_GetDuration(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_brainfreeze.nut`

<a id="Endorsement_BrainFreeze_GetIcon"></a>
### Endorsement_BrainFreeze_GetIcon

```
asset Endorsement_BrainFreeze_GetIcon(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_brainfreeze.nut`

<a id="Endorsement_BrainFreeze_Init"></a>
### Endorsement_BrainFreeze_Init

```
void Endorsement_BrainFreeze_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_brainfreeze.nut`

<a id="ENDORSEMENT_CRAFTER_ZONE_ID_KEY"></a>
### ENDORSEMENT_CRAFTER_ZONE_ID_KEY

```
const string ENDORSEMENT_CRAFTER_ZONE_ID_KEY = " "
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="ENDORSEMENT_CRAFTER_ZONE_ID_NONE"></a>
### ENDORSEMENT_CRAFTER_ZONE_ID_NONE

```
const string ENDORSEMENT_CRAFTER_ZONE_ID_NONE = ""
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsement_CritChance_Init"></a>
### Endorsement_CritChance_Init

```
void Endorsement_CritChance_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_critchance.nut`

<a id="Endorsement_DamageBoost_Init"></a>
### Endorsement_DamageBoost_Init

```
void Endorsement_DamageBoost_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_damageboost.nut`

<a id="Endorsement_ExplosionOnKnock_Init"></a>
### Endorsement_ExplosionOnKnock_Init

```
void Endorsement_ExplosionOnKnock_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_knockexplode.nut`

<a id="Endorsement_ExtraStave_Init"></a>
### Endorsement_ExtraStave_Init

```
void Endorsement_ExtraStave_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_extra_stave.nut`

<a id="Endorsement_FastReloadFastHeals_Init"></a>
### Endorsement_FastReloadFastHeals_Init

```
void Endorsement_FastReloadFastHeals_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_fast_reload_fast_heals.nut`

<a id="Endorsement_FastSlide_Init"></a>
### Endorsement_FastSlide_Init

```
void Endorsement_FastSlide_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_fast_slide.nut`

<a id="Endorsement_FastZiplineAndShields_Init"></a>
### Endorsement_FastZiplineAndShields_Init

```
void Endorsement_FastZiplineAndShields_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_fast_zipline_and_shield_regen.nut`

<a id="Endorsement_HotSlide_GetIcon"></a>
### Endorsement_HotSlide_GetIcon

```
asset Endorsement_HotSlide_GetIcon(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_hotslide.nut`

<a id="Endorsement_HotSlide_Init"></a>
### Endorsement_HotSlide_Init

```
void Endorsement_HotSlide_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_hotslide.nut`

<a id="Endorsement_InfiniteSelfRes_Init"></a>
### Endorsement_InfiniteSelfRes_Init

```
void Endorsement_InfiniteSelfRes_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_infinite_self_res.nut`

<a id="ENDORSEMENT_INVALID"></a>
### ENDORSEMENT_INVALID

```
const int ENDORSEMENT_INVALID = -1
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsement_IsValidRef"></a>
### Endorsement_IsValidRef

```
bool Endorsement_IsValidRef( string endorsementRef )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsement_JumpCannonShieldRegen_Init"></a>
### Endorsement_JumpCannonShieldRegen_Init

```
void Endorsement_JumpCannonShieldRegen_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_jump_cannon_shield_regen.nut`

<a id="Endorsement_OrbitalSupport_Init"></a>
### Endorsement_OrbitalSupport_Init

```
void Endorsement_OrbitalSupport_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_orbital_support.nut`

<a id="Endorsement_PhasePull_CheckCanUse"></a>
### Endorsement_PhasePull_CheckCanUse

```
bool Endorsement_PhasePull_CheckCanUse( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_phase_pull.nut`

<a id="Endorsement_PhasePull_Init"></a>
### Endorsement_PhasePull_Init

```
void Endorsement_PhasePull_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_phase_pull.nut`

<a id="Endorsement_Pilot_Init"></a>
### Endorsement_Pilot_Init

```
void Endorsement_Pilot_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_pilot.nut`

<a id="Endorsement_PilotHover_AddWeaponRefToExclusionList"></a>
### Endorsement_PilotHover_AddWeaponRefToExclusionList

```
void Endorsement_PilotHover_AddWeaponRefToExclusionList( string weaponRef )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_pilot_hover.nut`

<a id="Endorsement_PilotHover_Init"></a>
### Endorsement_PilotHover_Init

```
void Endorsement_PilotHover_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_pilot_hover.nut`

<a id="Endorsement_PilotHover_RemoveWeaponRefToExclusionList"></a>
### Endorsement_PilotHover_RemoveWeaponRefToExclusionList

```
void Endorsement_PilotHover_RemoveWeaponRefToExclusionList( string weaponRef )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_pilot_hover.nut`

<a id="ENDORSEMENT_PROGRESSIVE_LEVEL_MAX"></a>
### ENDORSEMENT_PROGRESSIVE_LEVEL_MAX

```
const int ENDORSEMENT_PROGRESSIVE_LEVEL_MAX = 1
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="ENDORSEMENT_PROGRESSIVE_LEVEL_MIN"></a>
### ENDORSEMENT_PROGRESSIVE_LEVEL_MIN

```
const int ENDORSEMENT_PROGRESSIVE_LEVEL_MIN = 1
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="ENDORSEMENT_PROGRESSIVE_PROGRESS_INVALID"></a>
### ENDORSEMENT_PROGRESSIVE_PROGRESS_INVALID

```
const int ENDORSEMENT_PROGRESSIVE_PROGRESS_INVALID = -1
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="Endorsement_ProgressiveCrits_Init"></a>
### Endorsement_ProgressiveCrits_Init

```
void Endorsement_ProgressiveCrits_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_progressive_crits.nut`

<a id="Endorsement_ProgressiveHipfire_Init"></a>
### Endorsement_ProgressiveHipfire_Init

```
void Endorsement_ProgressiveHipfire_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_progressive_hipfire.nut`

<a id="Endorsement_ProgressiveMantleBoost_Init"></a>
### Endorsement_ProgressiveMantleBoost_Init

```
void Endorsement_ProgressiveMantleBoost_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_progressive_mantle_boost.nut`

<a id="Endorsement_ProgressiveShields_Init"></a>
### Endorsement_ProgressiveShields_Init

```
void Endorsement_ProgressiveShields_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_progressive_shields.nut`

<a id="Endorsement_ProgressiveSlide_Init"></a>
### Endorsement_ProgressiveSlide_Init

```
void Endorsement_ProgressiveSlide_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_progressive_slide.nut`

<a id="Endorsement_ProgressiveVampirism_Init"></a>
### Endorsement_ProgressiveVampirism_Init

```
void Endorsement_ProgressiveVampirism_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_progressive_vampirism.nut`

<a id="Endorsement_ReloadOnKnock_Init"></a>
### Endorsement_ReloadOnKnock_Init

```
void Endorsement_ReloadOnKnock_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_knockreload.nut`

<a id="Endorsement_Revive_SpeedBoost_GetIcon"></a>
### Endorsement_Revive_SpeedBoost_GetIcon

```
asset Endorsement_Revive_SpeedBoost_GetIcon(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_revive_speed_boost.nut`

<a id="Endorsement_Revive_SpeedBoost_Init"></a>
### Endorsement_Revive_SpeedBoost_Init

```
void Endorsement_Revive_SpeedBoost_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_revive_speed_boost.nut`

<a id="Endorsement_ReviveOnKnock_Init"></a>
### Endorsement_ReviveOnKnock_Init

```
void Endorsement_ReviveOnKnock_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_knockrevive.nut`

<a id="Endorsement_SelfDestruct_Init"></a>
### Endorsement_SelfDestruct_Init

```
void Endorsement_SelfDestruct_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_self_destruct.nut`

<a id="Endorsement_SelfDestruct_OnKnocked"></a>
### Endorsement_SelfDestruct_OnKnocked

```
void Endorsement_SelfDestruct_OnKnocked( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_self_destruct.nut`

<a id="Endorsement_SelfResByKnock_GetIcon"></a>
### Endorsement_SelfResByKnock_GetIcon

```
asset Endorsement_SelfResByKnock_GetIcon(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_selfresbyknock.nut`

<a id="Endorsement_SelfResByKnock_Init"></a>
### Endorsement_SelfResByKnock_Init

```
void Endorsement_SelfResByKnock_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_selfresbyknock.nut`

<a id="Endorsement_SilenceOnShieldBreak_GetIcon"></a>
### Endorsement_SilenceOnShieldBreak_GetIcon

```
asset Endorsement_SilenceOnShieldBreak_GetIcon(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_silenceonshieldbreak.nut`

<a id="Endorsement_SilenceOnShieldBreak_GetSilenceDuration"></a>
### Endorsement_SilenceOnShieldBreak_GetSilenceDuration

```
float Endorsement_SilenceOnShieldBreak_GetSilenceDuration(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_silenceonshieldbreak.nut`

<a id="Endorsement_SilenceOnShieldBreak_Init"></a>
### Endorsement_SilenceOnShieldBreak_Init

```
void Endorsement_SilenceOnShieldBreak_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_silenceonshieldbreak.nut`

<a id="ENDORSEMENT_SLOT_INVALID"></a>
### ENDORSEMENT_SLOT_INVALID

```
const int ENDORSEMENT_SLOT_INVALID = -1
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsement_SpeedBoost_Init"></a>
### Endorsement_SpeedBoost_Init

```
void Endorsement_SpeedBoost_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_speedboost.nut`

<a id="Endorsement_SpeedScan_GetHudHighlightDuration"></a>
### Endorsement_SpeedScan_GetHudHighlightDuration

```
float Endorsement_SpeedScan_GetHudHighlightDuration(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_speed_scan.nut`

<a id="Endorsement_SpeedScan_GetIcon"></a>
### Endorsement_SpeedScan_GetIcon

```
asset Endorsement_SpeedScan_GetIcon(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_speed_scan.nut`

<a id="Endorsement_SpeedScan_Init"></a>
### Endorsement_SpeedScan_Init

```
void Endorsement_SpeedScan_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_speed_scan.nut`

<a id="Endorsement_SquadHeal_Init"></a>
### Endorsement_SquadHeal_Init

```
void Endorsement_SquadHeal_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_squadheal.nut`

<a id="Endorsement_Vampirism_Init"></a>
### Endorsement_Vampirism_Init

```
void Endorsement_Vampirism_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_vampirism.nut`

<a id="EndorsementChoiceData"></a>
### EndorsementChoiceData

```
struct EndorsementChoiceData
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
int choiceId = 0
string choiceString = ""
array< string > endorsementExclusionList = []
array< EndorsementOptionData > endorsementOptions = []
```

<a id="EndorsementCrafterUISkin"></a>
### EndorsementCrafterUISkin

```
struct EndorsementCrafterUISkin
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
RGBA& primaryThemeColor =
RGBA& themeColorForMultipleSponsors =
RGBA& backgroundColor =
asset backgroundTexture = $""
float backgroundTextureTileCount = 1
RGBA& backgroundTextureColor =
bool scanlinesEnabled = true
asset decal1 = $""
vector decal1Size = <0, 0, 0>
RuiPin& decal1Pin
RGBA& decal1Color =
asset decal2 = $""
vector decal2Size = <0, 0, 0>
RuiPin& decal2Pin
RGBA& decal2Color =
asset decal3 = $""
vector decal3Size = <0, 0, 0>
RuiPin& decal3Pin
RGBA& decal3Color =
asset itemBackgroundTexture = $" "
RGBA& itemBackgroundTextureColor =
asset itemBackgroundMask = $" "
asset itemFrameImage = $" "
RGBA& itemFrameColor =
```

<a id="EndorsementDefinition"></a>
### EndorsementDefinition

```
struct EndorsementDefinition
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
string endorsementRef = ""
int endorsementID = -1
int endorsementType = eEndorsementType.INVALID
int passiveID = ePassives.INVALID
string gadgetRef = ""
string modRef = ""
string displayName = " "
string displayDescription = " "
array< string > excludedCharacterRefs = []
array< int > excludedCharacterRoles = []
asset endorsementIcon = $""
string notifSound_1p = ""
float duration = 0.0
float cooldown = 0.0
bool hasEndorsementStationLockout = false
asset boxIcon = $""
bool isFailedObjective = false
```

<a id="EndorsementGroupDefinition"></a>
### EndorsementGroupDefinition

```
struct EndorsementGroupDefinition
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
string endorsementGroupRef = ""
array< EndorsementGroupEntry > endorsementGroupEntries = []
```

<a id="EndorsementGroupEntry"></a>
### EndorsementGroupEntry

```
struct EndorsementGroupEntry
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
string endorsementRef = ""
string endorsementGroupRef = ""
int weight = 0
```

<a id="EndorsementOptionData"></a>
### EndorsementOptionData

```
struct EndorsementOptionData
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
string endorsementRef = ""
int endorsementSponsorEnum = eEndorsementSponsor.ENDORSEMENT_SPONSOR_INVALID
```

<a id="EndorsementProgressive_DidPlayerAchieveMilestone"></a>
### EndorsementProgressive_DidPlayerAchieveMilestone

```
bool EndorsementProgressive_DidPlayerAchieveMilestone( int endorsementId )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressive_GetEndorsementProgressForClientPlayer"></a>
### EndorsementProgressive_GetEndorsementProgressForClientPlayer

```
int EndorsementProgressive_GetEndorsementProgressForClientPlayer( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressive_GetLevelForProgress"></a>
### EndorsementProgressive_GetLevelForProgress

```
int EndorsementProgressive_GetLevelForProgress( int endorsementID, int progress )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressive_GetLevelGoalByIndex"></a>
### EndorsementProgressive_GetLevelGoalByIndex

```
float EndorsementProgressive_GetLevelGoalByIndex( int endorsementId, int index )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressive_GetNextLevelMilestone"></a>
### EndorsementProgressive_GetNextLevelMilestone

```
float EndorsementProgressive_GetNextLevelMilestone( int endorsementId )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressive_Init"></a>
### EndorsementProgressive_Init

```
void EndorsementProgressive_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressive_IsEnabled"></a>
### EndorsementProgressive_IsEnabled

```
bool EndorsementProgressive_IsEnabled(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressive_IsProgressFromXP"></a>
### EndorsementProgressive_IsProgressFromXP

```
bool EndorsementProgressive_IsProgressFromXP(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressive_RegisterEndorsementSetting"></a>
### EndorsementProgressive_RegisterEndorsementSetting

```
void EndorsementProgressive_RegisterEndorsementSetting( int endorsementID, EndorsementProgressiveSetting endorsementSetting )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="EndorsementProgressiveSetting"></a>
### EndorsementProgressiveSetting

```
struct EndorsementProgressiveSetting
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

```
array< int > progressRequiredForLevel
string controlledValue
array< string > playerModOverrides
array< float > statusEffectSeverityPerLevel
string progressiveLevelsDesc
string progressiveType
string standardPower
string enhancedPower
string taskDescription
string subDescription
```

<a id="Endorsements_AddCallback_OnEndorsementsChanged"></a>
### Endorsements_AddCallback_OnEndorsementsChanged

```
void Endorsements_AddCallback_OnEndorsementsChanged( void functionref( entity ) callback )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_AdditionalHeightForPOINameEndorsementStationIconFade"></a>
### Endorsements_AdditionalHeightForPOINameEndorsementStationIconFade

```
float Endorsements_AdditionalHeightForPOINameEndorsementStationIconFade(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_AnimateUnitframeRuiForPlayer"></a>
### Endorsements_AnimateUnitframeRuiForPlayer

```
void Endorsements_AnimateUnitframeRuiForPlayer( entity player, int endorsementID, EndorsementDefinition endorsementDefinition )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_AreChoicesDifferentSponsors"></a>
### Endorsements_AreChoicesDifferentSponsors

```
bool Endorsements_AreChoicesDifferentSponsors( EndorsementChoiceData choiceData )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_AreEndorsementStationsEnabled"></a>
### Endorsements_AreEndorsementStationsEnabled

```
bool Endorsements_AreEndorsementStationsEnabled(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_Crafting_Client_IsCraftingMenuOpen"></a>
### Endorsements_Crafting_Client_IsCraftingMenuOpen

```
bool Endorsements_Crafting_Client_IsCraftingMenuOpen(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="Endorsements_Crafting_GetChoiceData"></a>
### Endorsements_Crafting_GetChoiceData

```
EndorsementChoiceData Endorsements_Crafting_GetChoiceData( entity viewPlayer )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="Endorsements_Crafting_HandleEscapeInput"></a>
### Endorsements_Crafting_HandleEscapeInput

```
void Endorsements_Crafting_HandleEscapeInput(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="Endorsements_Crafting_Init"></a>
### Endorsements_Crafting_Init

```
void Endorsements_Crafting_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="Endorsements_Crafting_SetCallback_GetChoiceDataOverride"></a>
### Endorsements_Crafting_SetCallback_GetChoiceDataOverride

```
void Endorsements_Crafting_SetCallback_GetChoiceDataOverride( EndorsementChoiceData functionref( entity, EndorsementChoiceData ) callbackFunction )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="Endorsements_Crafting_SetCallback_OnSelectEndorsementForCrafting"></a>
### Endorsements_Crafting_SetCallback_OnSelectEndorsementForCrafting

```
void Endorsements_Crafting_SetCallback_OnSelectEndorsementForCrafting( EndorsementSelectionProcessingResults functionref( entity, EndorsementDefinition ) callbackFunction )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="Endorsements_Crafting_UpdateTicketCount"></a>
### Endorsements_Crafting_UpdateTicketCount

```
void Endorsements_Crafting_UpdateTicketCount( int newVal )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="Endorsements_Delivery_GetCraftersInZone"></a>
### Endorsements_Delivery_GetCraftersInZone

```
array< entity > Endorsements_Delivery_GetCraftersInZone( int zoneID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsements_Delivery_GetPlayerTicketCount"></a>
### Endorsements_Delivery_GetPlayerTicketCount

```
int Endorsements_Delivery_GetPlayerTicketCount( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsements_Delivery_GroundedInit"></a>
### Endorsements_Delivery_GroundedInit

```
void Endorsements_Delivery_GroundedInit(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsements_Delivery_PingClosestCrafter"></a>
### Endorsements_Delivery_PingClosestCrafter

```
void Endorsements_Delivery_PingClosestCrafter(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsements_Delivery_RoundBased_AnnounceIntro_ShowPingNag"></a>
### Endorsements_Delivery_RoundBased_AnnounceIntro_ShowPingNag

```
void Endorsements_Delivery_RoundBased_AnnounceIntro_ShowPingNag( HudNotificationQueueItem queueItem )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_round_based.gnut`

<a id="Endorsements_Delivery_RoundBased_EnabledForMode"></a>
### Endorsements_Delivery_RoundBased_EnabledForMode

```
bool Endorsements_Delivery_RoundBased_EnabledForMode(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_round_based.gnut`

<a id="Endorsements_Delivery_RoundBased_Init"></a>
### Endorsements_Delivery_RoundBased_Init

```
void Endorsements_Delivery_RoundBased_Init(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_round_based.gnut`

<a id="Endorsements_Delivery_RoundBased_IsPingNagVisible"></a>
### Endorsements_Delivery_RoundBased_IsPingNagVisible

```
bool Endorsements_Delivery_RoundBased_IsPingNagVisible(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_round_based.gnut`

<a id="Endorsements_Delivery_RoundBased_SlotUnlocked"></a>
### Endorsements_Delivery_RoundBased_SlotUnlocked

```
void Endorsements_Delivery_RoundBased_SlotUnlocked( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_round_based.gnut`

<a id="Endorsements_Delivery_SetCrafterModel"></a>
### Endorsements_Delivery_SetCrafterModel

```
void Endorsements_Delivery_SetCrafterModel( asset crafterModel )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsements_DisplayEndorsementUsedPopup"></a>
### Endorsements_DisplayEndorsementUsedPopup

```
void Endorsements_DisplayEndorsementUsedPopup( entity player, int endorsementID, int conveyanceType, float overrideDuration = 0.0, float overrideCooldown = 0.0 )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_DisplayEndorsemenUsedPopupByPassiveID"></a>
### Endorsements_DisplayEndorsemenUsedPopupByPassiveID

```
void Endorsements_DisplayEndorsemenUsedPopupByPassiveID( entity player, int passiveID, int conveyanceType, float overrideDuration = 0.0, float overrideCooldown = 0.0 )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_FadePOINameEndorsementStationIconAtDifferentHeight"></a>
### Endorsements_FadePOINameEndorsementStationIconAtDifferentHeight

```
bool Endorsements_FadePOINameEndorsementStationIconAtDifferentHeight(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetCraftingStationUISkin"></a>
### Endorsements_GetCraftingStationUISkin

```
EndorsementCrafterUISkin Endorsements_GetCraftingStationUISkin(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetCurrentBackgroundIconForReplicatorFromSponsorChoices"></a>
### Endorsements_GetCurrentBackgroundIconForReplicatorFromSponsorChoices

```
asset Endorsements_GetCurrentBackgroundIconForReplicatorFromSponsorChoices( EndorsementChoiceData choiceData )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetCurrentLeadingChoiceForReplicatorFromSponsorChoices"></a>
### Endorsements_GetCurrentLeadingChoiceForReplicatorFromSponsorChoices

```
bool Endorsements_GetCurrentLeadingChoiceForReplicatorFromSponsorChoices( EndorsementChoiceData choiceData )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetCurrentTrackIconForReplicatorFromSponsorChoices"></a>
### Endorsements_GetCurrentTrackIconForReplicatorFromSponsorChoices

```
asset Endorsements_GetCurrentTrackIconForReplicatorFromSponsorChoices( EndorsementChoiceData choiceData )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetDeliveryType"></a>
### Endorsements_GetDeliveryType

```
int Endorsements_GetDeliveryType(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetEndorsementDefinitionFromID"></a>
### Endorsements_GetEndorsementDefinitionFromID

```
EndorsementDefinition Endorsements_GetEndorsementDefinitionFromID( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetEndorsementDefinitionFromRef"></a>
### Endorsements_GetEndorsementDefinitionFromRef

```
EndorsementDefinition Endorsements_GetEndorsementDefinitionFromRef( string endorsementRef )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetEndorsementGroupDefinitionFromRef"></a>
### Endorsements_GetEndorsementGroupDefinitionFromRef

```
EndorsementGroupDefinition Endorsements_GetEndorsementGroupDefinitionFromRef( string endorsementGroupRef )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetEndorsementSponsorDefinitionFromSponsor"></a>
### Endorsements_GetEndorsementSponsorDefinitionFromSponsor

```
EndorsementSponsorDefinition Endorsements_GetEndorsementSponsorDefinitionFromSponsor( int endorsementSponsor )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetEndorsementStationBackgroundIcon"></a>
### Endorsements_GetEndorsementStationBackgroundIcon

```
asset Endorsements_GetEndorsementStationBackgroundIcon(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetEndorsementStationIcon"></a>
### Endorsements_GetEndorsementStationIcon

```
asset Endorsements_GetEndorsementStationIcon(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetEnhancedPower"></a>
### Endorsements_GetEnhancedPower

```
string Endorsements_GetEnhancedPower( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="Endorsements_GetHoverSoundForSponsor"></a>
### Endorsements_GetHoverSoundForSponsor

```
string Endorsements_GetHoverSoundForSponsor( int sponsor )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetMaxEndorsementCount"></a>
### Endorsements_GetMaxEndorsementCount

```
int Endorsements_GetMaxEndorsementCount(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetMaxEndorsementID"></a>
### Endorsements_GetMaxEndorsementID

```
int Endorsements_GetMaxEndorsementID(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetMaxEndorsementsPerRound"></a>
### Endorsements_GetMaxEndorsementsPerRound

```
int Endorsements_GetMaxEndorsementsPerRound(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetNormalEndorsementsPerRound"></a>
### Endorsements_GetNormalEndorsementsPerRound

```
int Endorsements_GetNormalEndorsementsPerRound(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetPerPlayerEndorsementData"></a>
### Endorsements_GetPerPlayerEndorsementData

```
table<EHI, PerPlayerEndorsementCraftingData> Endorsements_GetPerPlayerEndorsementData(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetPlayerEndorsementArray"></a>
### Endorsements_GetPlayerEndorsementArray

```
array<int> Endorsements_GetPlayerEndorsementArray( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetPlayerEndorsementChoiceString"></a>
### Endorsements_GetPlayerEndorsementChoiceString

```
string Endorsements_GetPlayerEndorsementChoiceString( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetPlayerEndorsementCount"></a>
### Endorsements_GetPlayerEndorsementCount

```
int Endorsements_GetPlayerEndorsementCount( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetPlayerEndorsementSlot"></a>
### Endorsements_GetPlayerEndorsementSlot

```
int Endorsements_GetPlayerEndorsementSlot( entity player, int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetPrimaryReplicatorUIColorFromSponsorChoices"></a>
### Endorsements_GetPrimaryReplicatorUIColorFromSponsorChoices

```
RGBA Endorsements_GetPrimaryReplicatorUIColorFromSponsorChoices( EndorsementChoiceData choiceData )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetProgressionType"></a>
### Endorsements_GetProgressionType

```
string Endorsements_GetProgressionType( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="Endorsements_GetSelectionSoundForSponsor"></a>
### Endorsements_GetSelectionSoundForSponsor

```
string Endorsements_GetSelectionSoundForSponsor( int sponsor, bool isLast )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetSponsorEnumFromRef"></a>
### Endorsements_GetSponsorEnumFromRef

```
int Endorsements_GetSponsorEnumFromRef( string ref )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_GetStandardPower"></a>
### Endorsements_GetStandardPower

```
string Endorsements_GetStandardPower( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="Endorsements_GetSubDescription"></a>
### Endorsements_GetSubDescription

```
string Endorsements_GetSubDescription( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="Endorsements_GetTaskDescription"></a>
### Endorsements_GetTaskDescription

```
string Endorsements_GetTaskDescription( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="Endorsements_GetTooltipDesc"></a>
### Endorsements_GetTooltipDesc

```
string Endorsements_GetTooltipDesc( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="Endorsements_HidePingNagWithoutPinging"></a>
### Endorsements_HidePingNagWithoutPinging

```
void Endorsements_HidePingNagWithoutPinging(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsements_Init"></a>
### Endorsements_Init

```
void Endorsements_Init(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_IsActive"></a>
### Endorsements_IsActive

```
bool Endorsements_IsActive(  )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_IsEndorsementProgressiveByID"></a>
### Endorsements_IsEndorsementProgressiveByID

```
bool Endorsements_IsEndorsementProgressiveByID( int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_IsEndorsementProgressiveByType"></a>
### Endorsements_IsEndorsementProgressiveByType

```
bool Endorsements_IsEndorsementProgressiveByType( int endorsementType )
```
- kind script; VM CLIENT, UI; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_IsPingNagVisible"></a>
### Endorsements_IsPingNagVisible

```
bool Endorsements_IsPingNagVisible(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsements_IsPlayerLockedOutFromCrafter"></a>
### Endorsements_IsPlayerLockedOutFromCrafter

```
bool Endorsements_IsPlayerLockedOutFromCrafter( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_IsValidEndorsementForPurchase"></a>
### Endorsements_IsValidEndorsementForPurchase

```
bool Endorsements_IsValidEndorsementForPurchase( entity player, int round, int endorsementID )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_OverrideUnitframeRuiProgressForPlayer"></a>
### Endorsements_OverrideUnitframeRuiProgressForPlayer

```
void Endorsements_OverrideUnitframeRuiProgressForPlayer( entity player, int endorsementID, float overrideProgress = 0.0 )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_PingClosestCrafterAndHidePingNag"></a>
### Endorsements_PingClosestCrafterAndHidePingNag

```
void Endorsements_PingClosestCrafterAndHidePingNag(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="Endorsements_PlayerHasEndorsement"></a>
### Endorsements_PlayerHasEndorsement

```
bool Endorsements_PlayerHasEndorsement( entity player, int endorsement )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_PlayerHasEndorsementByPassive"></a>
### Endorsements_PlayerHasEndorsementByPassive

```
bool Endorsements_PlayerHasEndorsementByPassive( entity player, int passiveId )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_PlayVFXForEndorsementGranted"></a>
### Endorsements_PlayVFXForEndorsementGranted

```
void Endorsements_PlayVFXForEndorsementGranted(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_RegisterCommonEndorsements"></a>
### Endorsements_RegisterCommonEndorsements

```
void Endorsements_RegisterCommonEndorsements(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsements_common.gnut`

<a id="Endorsements_SetCraftingStationUISkin"></a>
### Endorsements_SetCraftingStationUISkin

```
void Endorsements_SetCraftingStationUISkin( EndorsementCrafterUISkin crafterSkin )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_SetDefaultCraftingStationUISkin"></a>
### Endorsements_SetDefaultCraftingStationUISkin

```
void Endorsements_SetDefaultCraftingStationUISkin(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_SetLevelUpHUDNotifFalse"></a>
### Endorsements_SetLevelUpHUDNotifFalse

```
void Endorsements_SetLevelUpHUDNotifFalse(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="Endorsements_SetLevelUpHUDNotifTrue"></a>
### Endorsements_SetLevelUpHUDNotifTrue

```
void Endorsements_SetLevelUpHUDNotifTrue(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_progressive.gnut`

<a id="ENDORSEMENTS_UNITFRAME_SIZE"></a>
### ENDORSEMENTS_UNITFRAME_SIZE

```
const vector ENDORSEMENTS_UNITFRAME_SIZE = <260, 70, 0>
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="ENDORSEMENTS_UNITFRAME_SIZE_COMPACT_UI"></a>
### ENDORSEMENTS_UNITFRAME_SIZE_COMPACT_UI

```
const vector ENDORSEMENTS_UNITFRAME_SIZE_COMPACT_UI = <383, 90, 0>
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_UpdateEndorsementSlotsForRui"></a>
### Endorsements_UpdateEndorsementSlotsForRui

```
void Endorsements_UpdateEndorsementSlotsForRui( var rui, entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_UpdateLocalPlayerEndorsementProgressByPassiveID"></a>
### Endorsements_UpdateLocalPlayerEndorsementProgressByPassiveID

```
void Endorsements_UpdateLocalPlayerEndorsementProgressByPassiveID( entity player, int passiveID, int conveyanceType, float overrideProgress = 0.0 )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_UpdateTicketCountUI"></a>
### Endorsements_UpdateTicketCountUI

```
void Endorsements_UpdateTicketCountUI( int newVal )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="Endorsements_UpdateUnitframeRuiForPlayer"></a>
### Endorsements_UpdateUnitframeRuiForPlayer

```
void Endorsements_UpdateUnitframeRuiForPlayer( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="EndorsementSelectionProcessingResults"></a>
### EndorsementSelectionProcessingResults

```
struct EndorsementSelectionProcessingResults
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

```
bool broadcastSelectionToServer = true
bool updateEndorsementCount = true
```

<a id="EndorsementSponsorDefinition"></a>
### EndorsementSponsorDefinition

```
struct EndorsementSponsorDefinition
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
int endorsementSponsorEnum = eEndorsementSponsor.ENDORSEMENT_SPONSOR_INVALID
string displayName = ""
string displayDescription = ""
vector color = UNHINGED_COLOR
asset icon = $""
string hoverSound_1p = " "
string selectSound_1p = " "
string selectLastSound_1p = " "
asset background = $""
bool leadingChoice = false
```

<a id="EndorsementTrackDefinition"></a>
### EndorsementTrackDefinition

```
struct EndorsementTrackDefinition
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
array< EndorsementGroupDefinition > endorsementLevelToGroup
int weight = 0
int endorsementSponsorEnum = eEndorsementSponsor.ENDORSEMENT_SPONSOR_INVALID
```

<a id="IsOrbtialFiring"></a>
### IsOrbtialFiring

```
bool IsOrbtialFiring(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_orbital_support.nut`

<a id="MAX_ENDORSEMENTS_PER_ROUND_BASE"></a>
### MAX_ENDORSEMENTS_PER_ROUND_BASE

```
const int MAX_ENDORSEMENTS_PER_ROUND_BASE = 2
```
- kind script; VM CLIENT, UI; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="OnProjectileCollision_WeaponOrbitalSupportExplosion"></a>
### OnProjectileCollision_WeaponOrbitalSupportExplosion

```
void OnProjectileCollision_WeaponOrbitalSupportExplosion( entity projectile, vector pos, vector normal, entity hitEnt, int hitbox, bool isCritical, bool isPassthrough )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_orbital_support.nut`; differs between VMs

<a id="OrbitalSupport_EnemyHasTag"></a>
### OrbitalSupport_EnemyHasTag

```
bool OrbitalSupport_EnemyHasTag(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_orbital_support.nut`

<a id="PerPlayerEndorsementCraftingData"></a>
### PerPlayerEndorsementCraftingData

```
struct PerPlayerEndorsementCraftingData
```
- kind script; VM CLIENT; family endorsements; struct; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

```
table<int, array<int> > roundToUpgradeID
table<string, EndorsementChoiceData> choiceStringToChoiceData
```

<a id="PROGRESSIVE_SHIELDS_REF"></a>
### PROGRESSIVE_SHIELDS_REF

```
const string PROGRESSIVE_SHIELDS_REF = " "
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_progressive_shields.nut`

<a id="PROGRESSIVE_VAMPIRISM_REF"></a>
### PROGRESSIVE_VAMPIRISM_REF

```
const string PROGRESSIVE_VAMPIRISM_REF = " "
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_progressive_vampirism.nut`

<a id="SELF_DESTRUCT_FINAL_WARNING_1P"></a>
### SELF_DESTRUCT_FINAL_WARNING_1P

```
const string SELF_DESTRUCT_FINAL_WARNING_1P = " "
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_self_destruct.nut`

<a id="ServerToClient_ClockUp_Endorsements_ShowClockUpLandingUI"></a>
### ServerToClient_ClockUp_Endorsements_ShowClockUpLandingUI

```
void ServerToClient_ClockUp_Endorsements_ShowClockUpLandingUI(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="ServerToClient_Endorsement_AirborneScan_End"></a>
### ServerToClient_Endorsement_AirborneScan_End

```
void ServerToClient_Endorsement_AirborneScan_End(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_airborne_scan.nut`

<a id="ServerToClient_Endorsement_AirborneScan_Start"></a>
### ServerToClient_Endorsement_AirborneScan_Start

```
void ServerToClient_Endorsement_AirborneScan_Start(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_airborne_scan.nut`

<a id="ServerToClient_Endorsement_PilotHover_StartHoverHintThread"></a>
### ServerToClient_Endorsement_PilotHover_StartHoverHintThread

```
void ServerToClient_Endorsement_PilotHover_StartHoverHintThread( entity player )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_pilot_hover.nut`

<a id="ServerToClient_Endorsements_Crafting_CloseCraftingMenu"></a>
### ServerToClient_Endorsements_Crafting_CloseCraftingMenu

```
void ServerToClient_Endorsements_Crafting_CloseCraftingMenu(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="ServerToClient_Endorsements_Crafting_OpenCraftingMenu"></a>
### ServerToClient_Endorsements_Crafting_OpenCraftingMenu

```
void ServerToClient_Endorsements_Crafting_OpenCraftingMenu( entity crafter )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="ServerToClient_Endorsements_Delivery_MidMatchCraftersDropped"></a>
### ServerToClient_Endorsements_Delivery_MidMatchCraftersDropped

```
void ServerToClient_Endorsements_Delivery_MidMatchCraftersDropped(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="ServerToClient_Endorsements_Delivery_MidMatchCraftersIncoming"></a>
### ServerToClient_Endorsements_Delivery_MidMatchCraftersIncoming

```
void ServerToClient_Endorsements_Delivery_MidMatchCraftersIncoming(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="ServerToClient_Endorsements_Delivery_ReceivedTicket"></a>
### ServerToClient_Endorsements_Delivery_ReceivedTicket

```
void ServerToClient_Endorsements_Delivery_ReceivedTicket(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_grounded.gnut`

<a id="ServerToClient_Endorsements_DisplayEndorsementUsedPopup"></a>
### ServerToClient_Endorsements_DisplayEndorsementUsedPopup

```
void ServerToClient_Endorsements_DisplayEndorsementUsedPopup( entity player, int endorsementID, int conveyanceType, float overrideDuration, float overrideCooldown )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="ServerToClient_Endorsements_ShowPickerUI"></a>
### ServerToClient_Endorsements_ShowPickerUI

```
void ServerToClient_Endorsements_ShowPickerUI( bool onPlayerRespawn )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_delivery_round_based.gnut`

<a id="ServerToClient_Endorsements_Skydive_Announcement"></a>
### ServerToClient_Endorsements_Skydive_Announcement

```
void ServerToClient_Endorsements_Skydive_Announcement(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/sh_endorsements_crafting.gnut`

<a id="ServerToClient_ResetOrbitalStikeTimer"></a>
### ServerToClient_ResetOrbitalStikeTimer

```
void ServerToClient_ResetOrbitalStikeTimer(  )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_orbital_support.nut`

<a id="ServerToClient_UpdateOrbitalCharge"></a>
### ServerToClient_UpdateOrbitalCharge

```
void ServerToClient_UpdateOrbitalCharge( float value )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_orbital_support.nut`

<a id="ServerToClient_UpdateOrbitalIsFiring"></a>
### ServerToClient_UpdateOrbitalIsFiring

```
void ServerToClient_UpdateOrbitalIsFiring( bool value )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_orbital_support.nut`

<a id="ServerToClient_UpdateOrbitalIsFiring_Target"></a>
### ServerToClient_UpdateOrbitalIsFiring_Target

```
void ServerToClient_UpdateOrbitalIsFiring_Target( bool value )
```
- kind script; VM CLIENT; family endorsements; source `scripts/vscripts/endorsements/endorsements_common/sh_endorsement_orbital_support.nut`

<a id="SIG_CLOCKUP_ENDORSEMENTS_DISENGAGE_GADGET"></a>
### SIG_CLOCKUP_ENDORSEMENTS_DISENGAGE_GADGET

```
const string SIG_CLOCKUP_ENDORSEMENTS_DISENGAGE_GADGET = " "
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_clockup_endorsements.gnut`

<a id="SIG_ENDORSEMENTS_NETVAR_UPDATE"></a>
### SIG_ENDORSEMENTS_NETVAR_UPDATE

```
const string SIG_ENDORSEMENTS_NETVAR_UPDATE = " "
```
- kind script; VM CLIENT, UI; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements.gnut`

<a id="UNHINGED_RGBA_UI"></a>
### UNHINGED_RGBA_UI

```
const RGBA UNHINGED_RGBA_UI = {
```
- kind script; VM CLIENT; family endorsements; const; source `scripts/vscripts/endorsements/sh_endorsements.gnut`
