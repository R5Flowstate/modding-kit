# S30 script API reference

## Family: client (1141 entries)

<a id="__DelayDropshipDelete"></a>
### __DelayDropshipDelete

```
void __DelayDropshipDelete( entity dropship )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="__Dev_CreateTextInfoPanel"></a>
### __Dev_CreateTextInfoPanel

```
void __Dev_CreateTextInfoPanel( vector origin, vector angles, bool showPin, float textScale, int panelID = -1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="__GetWarpinPosition"></a>
### __GetWarpinPosition

```
Point __GetWarpinPosition( asset model, string animation, vector origin, vector angles )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="__OnDeathCallbackEnable"></a>
### __OnDeathCallbackEnable

```
void __OnDeathCallbackEnable( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="__PlayAnim"></a>
### __PlayAnim

```
void __PlayAnim( entity guy, string animation_name, reference = null, optionalTag = null, float blendTime = DEFAULT_SCRIPTED_ANIMATION_BLEND_TIME )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_anim.gnut`

<a id="_CharacterReadyUpCycleMovement"></a>
### _CharacterReadyUpCycleMovement

```
void _CharacterReadyUpCycleMovement( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="_Dev_UpdateTextInfoPanelVisibility"></a>
### _Dev_UpdateTextInfoPanelVisibility

```
void _Dev_UpdateTextInfoPanelVisibility( var rui, vector origin, int panelID )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_ClientOnPlayerConnectionStateChanged"></a>
### AddCallback_ClientOnPlayerConnectionStateChanged

```
void AddCallback_ClientOnPlayerConnectionStateChanged( void functionref( entity ) ref )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="AddCallback_CreatePlayerPassiveRui"></a>
### AddCallback_CreatePlayerPassiveRui

```
void AddCallback_CreatePlayerPassiveRui( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_passives.gnut`

<a id="AddCallback_DestroyPlayerPassiveRui"></a>
### AddCallback_DestroyPlayerPassiveRui

```
void AddCallback_DestroyPlayerPassiveRui( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_passives.gnut`

<a id="AddCallback_FakeMenuStateChanged"></a>
### AddCallback_FakeMenuStateChanged

```
void AddCallback_FakeMenuStateChanged( void functionref( string ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="AddCallback_FullUpdate"></a>
### AddCallback_FullUpdate

```
void AddCallback_FullUpdate( void functionref() callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_KillReplayEnded"></a>
### AddCallback_KillReplayEnded

```
void AddCallback_KillReplayEnded( void functionref() callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_KillReplayStarted"></a>
### AddCallback_KillReplayStarted

```
void AddCallback_KillReplayStarted( void functionref() callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_LocalClientPlayerSpawned"></a>
### AddCallback_LocalClientPlayerSpawned

```
void AddCallback_LocalClientPlayerSpawned( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_LocalViewPlayerSpawned"></a>
### AddCallback_LocalViewPlayerSpawned

```
void AddCallback_LocalViewPlayerSpawned( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_MenuStateChanged"></a>
### AddCallback_MenuStateChanged

```
void AddCallback_MenuStateChanged( void functionref( string ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="AddCallback_MinimapEntShouldCreateCheck"></a>
### AddCallback_MinimapEntShouldCreateCheck

```
void AddCallback_MinimapEntShouldCreateCheck( bool functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_MinimapEntShouldCreateCheck_Scriptname"></a>
### AddCallback_MinimapEntShouldCreateCheck_Scriptname

```
void AddCallback_MinimapEntShouldCreateCheck_Scriptname( string scriptname, bool functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_MinimapEntShouldCreateCheck_Targetname"></a>
### AddCallback_MinimapEntShouldCreateCheck_Targetname

```
void AddCallback_MinimapEntShouldCreateCheck_Targetname( string targetname, bool functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_MinimapEntSpawned"></a>
### AddCallback_MinimapEntSpawned

```
void AddCallback_MinimapEntSpawned( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_OnBleedoutEnded"></a>
### AddCallback_OnBleedoutEnded

```
void AddCallback_OnBleedoutEnded( void functionref(entity) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="AddCallback_OnBleedoutStarted"></a>
### AddCallback_OnBleedoutStarted

```
void AddCallback_OnBleedoutStarted( void functionref(entity,float) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="AddCallback_OnClientScriptInit"></a>
### AddCallback_OnClientScriptInit

```
void AddCallback_OnClientScriptInit( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_OnControllerModeChanged"></a>
### AddCallback_OnControllerModeChanged

```
void AddCallback_OnControllerModeChanged( void functionref( bool ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_OnEnumStaticPropRui"></a>
### AddCallback_OnEnumStaticPropRui

```
void AddCallback_OnEnumStaticPropRui( bool functionref( StaticPropRui staticPropRuiInfo ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_OnFindFullMapAimEntity"></a>
### AddCallback_OnFindFullMapAimEntity

```
void AddCallback_OnFindFullMapAimEntity( entity functionref( vector, float ) targetCallback, bool functionref( entity ) actionCallback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="AddCallback_OnGameStateChanged"></a>
### AddCallback_OnGameStateChanged

```
void AddCallback_OnGameStateChanged( void functionref( int ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="AddCallback_OnInitWeaponStatusRuis"></a>
### AddCallback_OnInitWeaponStatusRuis

```
void AddCallback_OnInitWeaponStatusRuis( void functionref( entity ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="AddCallback_OnPlayerChangedTeam"></a>
### AddCallback_OnPlayerChangedTeam

```
void AddCallback_OnPlayerChangedTeam( void functionref( entity player, int oldTeam, int newTeam ) func )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="AddCallback_OnPlayerConsumableInventoryChanged"></a>
### AddCallback_OnPlayerConsumableInventoryChanged

```
void AddCallback_OnPlayerConsumableInventoryChanged( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="AddCallback_OnPlayerDisconnected"></a>
### AddCallback_OnPlayerDisconnected

```
void AddCallback_OnPlayerDisconnected( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="AddCallback_OnPlayerLifeStateChanged"></a>
### AddCallback_OnPlayerLifeStateChanged

```
void AddCallback_OnPlayerLifeStateChanged( void functionref( entity, int, int ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="AddCallback_OnPrimaryWeaponStatusUpdate"></a>
### AddCallback_OnPrimaryWeaponStatusUpdate

```
void AddCallback_OnPrimaryWeaponStatusUpdate( void functionref( entity, var ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="AddCallback_OnScoreboardCreated"></a>
### AddCallback_OnScoreboardCreated

```
void AddCallback_OnScoreboardCreated( void functionref() func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="AddCallback_OnSelectedWeaponChanged"></a>
### AddCallback_OnSelectedWeaponChanged

```
void AddCallback_OnSelectedWeaponChanged( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_OnSettingsUpdated"></a>
### AddCallback_OnSettingsUpdated

```
void AddCallback_OnSettingsUpdated( void functionref() callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="AddCallback_OnStaticPropRUICreated"></a>
### AddCallback_OnStaticPropRUICreated

```
void AddCallback_OnStaticPropRUICreated( void functionref( StaticPropRui, var ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_OnViewPlayerChanged"></a>
### AddCallback_OnViewPlayerChanged

```
void AddCallback_OnViewPlayerChanged( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_OnWeaponStatusUpdate"></a>
### AddCallback_OnWeaponStatusUpdate

```
void AddCallback_OnWeaponStatusUpdate( void functionref( entity, var, int ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="AddCallback_OnYouDied"></a>
### AddCallback_OnYouDied

```
void AddCallback_OnYouDied( void functionref( entity attacker, float healthFrac, int damageSourceId, float recentHealthDamage ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="AddCallback_OnYouRespawned"></a>
### AddCallback_OnYouRespawned

```
void AddCallback_OnYouRespawned( void functionref() func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="AddCallback_ShouldShowChargeBar"></a>
### AddCallback_ShouldShowChargeBar

```
void AddCallback_ShouldShowChargeBar( bool functionref( entity, var ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="AddCallback_ShouldShowDeathScreen"></a>
### AddCallback_ShouldShowDeathScreen

```
void AddCallback_ShouldShowDeathScreen( bool functionref() func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="AddCallback_Targetname_AddToFullMapAndInWorldMapCustom"></a>
### AddCallback_Targetname_AddToFullMapAndInWorldMapCustom

```
void AddCallback_Targetname_AddToFullMapAndInWorldMapCustom( string targetname, GenericFullmapSetupStruct data )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="AddCallback_Targetname_AddToFullMapAndInWorldMapGeneric"></a>
### AddCallback_Targetname_AddToFullMapAndInWorldMapGeneric

```
void AddCallback_Targetname_AddToFullMapAndInWorldMapGeneric( string targetname, GenericFullmapSetupStruct data )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="AddCallback_UIScriptReset"></a>
### AddCallback_UIScriptReset

```
void AddCallback_UIScriptReset( void functionref() callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_UseEntGainFocus"></a>
### AddCallback_UseEntGainFocus

```
void AddCallback_UseEntGainFocus( void functionref( entity objectOfFocus) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCallback_UseEntLoseFocus"></a>
### AddCallback_UseEntLoseFocus

```
void AddCallback_UseEntLoseFocus( void functionref( entity objectOfFocus) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCinematicEventFlagChangedCallback"></a>
### AddCinematicEventFlagChangedCallback

```
void AddCinematicEventFlagChangedCallback( int flag, void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddClientCallback_OnResolutionChanged"></a>
### AddClientCallback_OnResolutionChanged

```
void AddClientCallback_OnResolutionChanged( void functionref() callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCreateCallback"></a>
### AddCreateCallback

```
void AddCreateCallback( string className, void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddCreatePilotCockpitCallback"></a>
### AddCreatePilotCockpitCallback

```
void AddCreatePilotCockpitCallback( void functionref (entity, entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddDestroyCallback"></a>
### AddDestroyCallback

```
void AddDestroyCallback( string className, void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddEntityCallback_GetUseEntOverrideText"></a>
### AddEntityCallback_GetUseEntOverrideText

```
void AddEntityCallback_GetUseEntOverrideText( entity ent, string functionref( entity ) callback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="AddEntityDestroyedCallback"></a>
### AddEntityDestroyedCallback

```
void AddEntityDestroyedCallback( entity ent, void functionref( entity ) callbackFunc )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="AddEventNotificationCallback"></a>
### AddEventNotificationCallback

```
void AddEventNotificationCallback( int eventNotificationID, void functionref( entity, entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_event_notification.gnut`

<a id="AddFirstPersonSpectateEndedCallback"></a>
### AddFirstPersonSpectateEndedCallback

```
void AddFirstPersonSpectateEndedCallback( void functionref( entity spectatingPlayer, entity spectatorTarget ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddFirstPersonSpectateStartedCallback"></a>
### AddFirstPersonSpectateStartedCallback

```
void AddFirstPersonSpectateStartedCallback( void functionref( entity spectatingPlayer, entity spectatorTarget ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddFreeCamSpectateEndedCallback"></a>
### AddFreeCamSpectateEndedCallback

```
void AddFreeCamSpectateEndedCallback( void functionref( entity spectatingPlayer ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddFreeCamSpectateStartedCallback"></a>
### AddFreeCamSpectateStartedCallback

```
void AddFreeCamSpectateStartedCallback( void functionref( entity spectatingPlayer ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddGenericQueueMessage"></a>
### AddGenericQueueMessage

```
void AddGenericQueueMessage( string messageText, float duration = 4.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="AddImageQueueMessage"></a>
### AddImageQueueMessage

```
void AddImageQueueMessage( string messageText, asset image, float duration = 4.0, int messageType = eScoreEventMessageType.DEFAULT, string scoreText = "" )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="AddLocalPlayerDidDamageCallback"></a>
### AddLocalPlayerDidDamageCallback

```
void AddLocalPlayerDidDamageCallback( void functionref( entity, entity, vector, int, float ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddLocalPlayerFunc"></a>
### AddLocalPlayerFunc

```
void AddLocalPlayerFunc( void functionref(entity player) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddLocalPlayerTookDamageCallback"></a>
### AddLocalPlayerTookDamageCallback

```
void AddLocalPlayerTookDamageCallback( void functionref( float, vector, int, int, entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddLocalPlayerTookDamageTypeCallback"></a>
### AddLocalPlayerTookDamageTypeCallback

```
void AddLocalPlayerTookDamageTypeCallback( int damageSourceId, void functionref( float, vector, int, int, entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddMinimapLabel"></a>
### AddMinimapLabel

```
void AddMinimapLabel( string title, float xPos, float yPos, float width = 200, float scale = 1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="AddModToTableOfPassiveWeaponBonuses"></a>
### AddModToTableOfPassiveWeaponBonuses

```
void AddModToTableOfPassiveWeaponBonuses( string modName, string nameText, string descText, asset icon, string altDescText = "", bool functionref( entity ) func = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="AddOnDeathCallback"></a>
### AddOnDeathCallback

```
void AddOnDeathCallback( string className, void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddOnDeathOrDestroyCallback"></a>
### AddOnDeathOrDestroyCallback

```
void AddOnDeathOrDestroyCallback( string className, void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddOnSpectatorTagModeChangedCallback"></a>
### AddOnSpectatorTagModeChangedCallback

```
void AddOnSpectatorTagModeChangedCallback( void functionref( entity spectatingPlayer, int newMode ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddOnSpectatorTargetChangedCallback"></a>
### AddOnSpectatorTargetChangedCallback

```
void AddOnSpectatorTargetChangedCallback( void functionref( entity spectatingPlayer, entity prevSpectatorTarget, entity newSpectatorTarget ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddOnSpectatorUiStateChanged"></a>
### AddOnSpectatorUiStateChanged

```
void AddOnSpectatorUiStateChanged( void functionref( int newState ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddOnSpectatorVisibleEnemiesChanged"></a>
### AddOnSpectatorVisibleEnemiesChanged

```
void AddOnSpectatorVisibleEnemiesChanged( void functionref( bool enemiesVisible ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddOverheadIcon"></a>
### AddOverheadIcon

```
var AddOverheadIcon( entity prop, asset icon, bool pinToEdge = true, asset ruiFile = $" " )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddOverheadIconThread"></a>
### AddOverheadIconThread

```
void AddOverheadIconThread( entity prop, var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddPanelUpdateCallback"></a>
### AddPanelUpdateCallback

```
void AddPanelUpdateCallback( panel, func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_control_panel.nut`

<a id="AddPlayerDebugStateDynamicField"></a>
### AddPlayerDebugStateDynamicField

```
void AddPlayerDebugStateDynamicField( string fieldName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="AddScoreboardCallback_OnHiding"></a>
### AddScoreboardCallback_OnHiding

```
void AddScoreboardCallback_OnHiding( void functionref() func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="AddScoreboardCallback_OnShowing"></a>
### AddScoreboardCallback_OnShowing

```
void AddScoreboardCallback_OnShowing( void functionref() func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="AddScoreEventMessage"></a>
### AddScoreEventMessage

```
void AddScoreEventMessage( ScoreEvent scoreEvent, entity associatedEntity, int displayType, int pointValue, float earnedValue, float ownedValue )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="AddScoreEventMessageForEvoOrbs"></a>
### AddScoreEventMessageForEvoOrbs

```
void AddScoreEventMessageForEvoOrbs( ScoreEvent scoreEvent, int displayType, int totalPointValue, float totalEarnedValue, float totalOwnedValue )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="AddScoreStyleQueueMessage"></a>
### AddScoreStyleQueueMessage

```
void AddScoreStyleQueueMessage( string messageText, float duration = 4.0, asset image = $"" )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="AddScriptNameCreateCallback"></a>
### AddScriptNameCreateCallback

```
void AddScriptNameCreateCallback( string scriptName, void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddSkinnedQueueMessage"></a>
### AddSkinnedQueueMessage

```
void AddSkinnedQueueMessage( string messageText, asset ruiAsset, float duration = 4.0, bool bigText = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="AddTargetNameCreateCallback"></a>
### AddTargetNameCreateCallback

```
void AddTargetNameCreateCallback( string targetName, void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddThirdPersonSpectateEndedCallback"></a>
### AddThirdPersonSpectateEndedCallback

```
void AddThirdPersonSpectateEndedCallback( void functionref( entity spectatingPlayer, entity spectatorTarget ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AddThirdPersonSpectateStartedCallback"></a>
### AddThirdPersonSpectateStartedCallback

```
void AddThirdPersonSpectateStartedCallback( void functionref( entity spectatingPlayer, entity spectatorTarget ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="AllocateStillPIPSlot"></a>
### AllocateStillPIPSlot

```
PIPSlotState ornull AllocateStillPIPSlot( bool allowWaitForFreeSlot )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="AmmoStatusHint_SetForceHidden"></a>
### AmmoStatusHint_SetForceHidden

```
void AmmoStatusHint_SetForceHidden( bool forceHidden )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="Announcement_Create"></a>
### Announcement_Create

```
AnnouncementData Announcement_Create( string messageText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_DURATION"></a>
### ANNOUNCEMENT_DURATION

```
const float ANNOUNCEMENT_DURATION = 16.0
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_GetActivePositionZone"></a>
### Announcement_GetActivePositionZone

```
int Announcement_GetActivePositionZone(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_GetPriority"></a>
### Announcement_GetPriority

```
int Announcement_GetPriority( AnnouncementData announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_GetPurge"></a>
### Announcement_GetPurge

```
bool Announcement_GetPurge( AnnouncementData announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_POSITION_ZONE_CENTER"></a>
### ANNOUNCEMENT_POSITION_ZONE_CENTER

```
const int ANNOUNCEMENT_POSITION_ZONE_CENTER = 2
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_POSITION_ZONE_NONE"></a>
### ANNOUNCEMENT_POSITION_ZONE_NONE

```
const int ANNOUNCEMENT_POSITION_ZONE_NONE = 0
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_POSITION_ZONE_TAKEOVER"></a>
### ANNOUNCEMENT_POSITION_ZONE_TAKEOVER

```
const int ANNOUNCEMENT_POSITION_ZONE_TAKEOVER = 3
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_POSITION_ZONE_TOP_CENTER"></a>
### ANNOUNCEMENT_POSITION_ZONE_TOP_CENTER

```
const int ANNOUNCEMENT_POSITION_ZONE_TOP_CENTER = 1
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetAdditionalText"></a>
### Announcement_SetAdditionalText

```
void Announcement_SetAdditionalText( AnnouncementData announcement, string additionalText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetCustomHopupBorderInt"></a>
### Announcement_SetCustomHopupBorderInt

```
void Announcement_SetCustomHopupBorderInt( AnnouncementData announcement, int hopupInt )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetDisplayEndTime"></a>
### Announcement_SetDisplayEndTime

```
void Announcement_SetDisplayEndTime( AnnouncementData announcement, float endTime )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetDuration"></a>
### Announcement_SetDuration

```
void Announcement_SetDuration( AnnouncementData announcement, float duration )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetFrameColor"></a>
### Announcement_SetFrameColor

```
void Announcement_SetFrameColor( AnnouncementData announcement, vector frameColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetHeaderText"></a>
### Announcement_SetHeaderText

```
void Announcement_SetHeaderText( AnnouncementData announcement, string headerText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetHideOnDeath"></a>
### Announcement_SetHideOnDeath

```
void Announcement_SetHideOnDeath( AnnouncementData announcement, bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetIcon"></a>
### Announcement_SetIcon

```
void Announcement_SetIcon( AnnouncementData announcement, asset image )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetIconAspect"></a>
### Announcement_SetIconAspect

```
void Announcement_SetIconAspect( AnnouncementData announcement, vector aspect )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetLeftIcon"></a>
### Announcement_SetLeftIcon

```
void Announcement_SetLeftIcon( AnnouncementData announcement, asset image )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetLeftText"></a>
### Announcement_SetLeftText

```
void Announcement_SetLeftText( AnnouncementData announcement, ... )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetOptionalSubTextArgsArray"></a>
### Announcement_SetOptionalSubTextArgsArray

```
void Announcement_SetOptionalSubTextArgsArray( AnnouncementData announcement, array<string> args )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetOptionalTextArgsArray"></a>
### Announcement_SetOptionalTextArgsArray

```
void Announcement_SetOptionalTextArgsArray( AnnouncementData announcement, array<string> args )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetPriority"></a>
### Announcement_SetPriority

```
void Announcement_SetPriority( AnnouncementData announcement, int priority )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetPurge"></a>
### Announcement_SetPurge

```
void Announcement_SetPurge( AnnouncementData announcement, bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetRightIcon"></a>
### Announcement_SetRightIcon

```
void Announcement_SetRightIcon( AnnouncementData announcement, asset image )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetRightText"></a>
### Announcement_SetRightText

```
void Announcement_SetRightText( AnnouncementData announcement, ... )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetSoundAlias"></a>
### Announcement_SetSoundAlias

```
void Announcement_SetSoundAlias( AnnouncementData announcement, string alias )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetStyle"></a>
### Announcement_SetStyle

```
void Announcement_SetStyle( AnnouncementData announcement, int style )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetSubText"></a>
### Announcement_SetSubText

```
void Announcement_SetSubText( AnnouncementData announcement, string subText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetTitleColor"></a>
### Announcement_SetTitleColor

```
void Announcement_SetTitleColor( AnnouncementData announcement, vector titleColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetUseColorOnAnnouncementText"></a>
### Announcement_SetUseColorOnAnnouncementText

```
void Announcement_SetUseColorOnAnnouncementText( AnnouncementData announcement, bool shouldUse )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetUseColorOnSubtext"></a>
### Announcement_SetUseColorOnSubtext

```
void Announcement_SetUseColorOnSubtext( AnnouncementData announcement, bool shouldUse )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcement_SetVerticalOffset"></a>
### Announcement_SetVerticalOffset

```
void Announcement_SetVerticalOffset( AnnouncementData announcement, int offset )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_BIG"></a>
### ANNOUNCEMENT_STYLE_BIG

```
const int ANNOUNCEMENT_STYLE_BIG = 0
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_CIRCLE_WARNING"></a>
### ANNOUNCEMENT_STYLE_CIRCLE_WARNING

```
const int ANNOUNCEMENT_STYLE_CIRCLE_WARNING = 8
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_ELITE"></a>
### ANNOUNCEMENT_STYLE_ELITE

```
const int ANNOUNCEMENT_STYLE_ELITE = 9
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_EVO_STATIONS_SPAWNED"></a>
### ANNOUNCEMENT_STYLE_EVO_STATIONS_SPAWNED

```
const int ANNOUNCEMENT_STYLE_EVO_STATIONS_SPAWNED = 20
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_FINAL_RING_NO_RESPAWNS"></a>
### ANNOUNCEMENT_STYLE_FINAL_RING_NO_RESPAWNS

```
const int ANNOUNCEMENT_STYLE_FINAL_RING_NO_RESPAWNS = 18
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_GENERIC_ROUND_WON"></a>
### ANNOUNCEMENT_STYLE_GENERIC_ROUND_WON

```
const int ANNOUNCEMENT_STYLE_GENERIC_ROUND_WON = 29
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_GENERIC_WARNING"></a>
### ANNOUNCEMENT_STYLE_GENERIC_WARNING

```
const int ANNOUNCEMENT_STYLE_GENERIC_WARNING = 12
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_GOLD_ARMOR_BOOSTKIT"></a>
### ANNOUNCEMENT_STYLE_GOLD_ARMOR_BOOSTKIT

```
const int ANNOUNCEMENT_STYLE_GOLD_ARMOR_BOOSTKIT = 25
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_GOT_TREASURE_PACK"></a>
### ANNOUNCEMENT_STYLE_GOT_TREASURE_PACK

```
const int ANNOUNCEMENT_STYLE_GOT_TREASURE_PACK = 11
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_HUNT"></a>
### ANNOUNCEMENT_STYLE_HUNT

```
const int ANNOUNCEMENT_STYLE_HUNT = 21
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_KILL_LEADER"></a>
### ANNOUNCEMENT_STYLE_KILL_LEADER

```
const int ANNOUNCEMENT_STYLE_KILL_LEADER = 10
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_LEVEL_UP"></a>
### ANNOUNCEMENT_STYLE_LEVEL_UP

```
const int ANNOUNCEMENT_STYLE_LEVEL_UP = 19
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_LOOT_REFRESHED"></a>
### ANNOUNCEMENT_STYLE_LOOT_REFRESHED

```
const int ANNOUNCEMENT_STYLE_LOOT_REFRESHED = 26
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_MILESTONE_SMALL"></a>
### ANNOUNCEMENT_STYLE_MILESTONE_SMALL

```
const int ANNOUNCEMENT_STYLE_MILESTONE_SMALL = 17
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_MYTHIC_S24_INCOMING"></a>
### ANNOUNCEMENT_STYLE_MYTHIC_S24_INCOMING

```
const int ANNOUNCEMENT_STYLE_MYTHIC_S24_INCOMING = 28
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_OBJECTIVE"></a>
### ANNOUNCEMENT_STYLE_OBJECTIVE

```
const int ANNOUNCEMENT_STYLE_OBJECTIVE = 7
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_PLAYER_LEVEL"></a>
### ANNOUNCEMENT_STYLE_PLAYER_LEVEL

```
const int ANNOUNCEMENT_STYLE_PLAYER_LEVEL = 2
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_PREGAME_PREVIEW"></a>
### ANNOUNCEMENT_STYLE_PREGAME_PREVIEW

```
const int ANNOUNCEMENT_STYLE_PREGAME_PREVIEW = 30
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_QUICK"></a>
### ANNOUNCEMENT_STYLE_QUICK

```
const int ANNOUNCEMENT_STYLE_QUICK = 1
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_RATING_LEADER"></a>
### ANNOUNCEMENT_STYLE_RATING_LEADER

```
const int ANNOUNCEMENT_STYLE_RATING_LEADER = 14
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_REMAINING_RESPAWNS"></a>
### ANNOUNCEMENT_STYLE_REMAINING_RESPAWNS

```
const int ANNOUNCEMENT_STYLE_REMAINING_RESPAWNS = 22
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_RESULTS"></a>
### ANNOUNCEMENT_STYLE_RESULTS

```
const int ANNOUNCEMENT_STYLE_RESULTS = 6
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_ROUND_WON"></a>
### ANNOUNCEMENT_STYLE_ROUND_WON

```
const int ANNOUNCEMENT_STYLE_ROUND_WON = 13
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_STRIKE"></a>
### ANNOUNCEMENT_STYLE_STRIKE

```
const int ANNOUNCEMENT_STYLE_STRIKE = 16
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_SWEEP"></a>
### ANNOUNCEMENT_STYLE_SWEEP

```
const int ANNOUNCEMENT_STYLE_SWEEP = 5
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_TDM_ROUND_WON"></a>
### ANNOUNCEMENT_STYLE_TDM_ROUND_WON

```
const int ANNOUNCEMENT_STYLE_TDM_ROUND_WON = 15
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_WEAPON_LEVEL"></a>
### ANNOUNCEMENT_STYLE_WEAPON_LEVEL

```
const int ANNOUNCEMENT_STYLE_WEAPON_LEVEL = 3
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ANNOUNCEMENT_STYLE_WEAPON_UPGRADED"></a>
### ANNOUNCEMENT_STYLE_WEAPON_UPGRADED

```
const int ANNOUNCEMENT_STYLE_WEAPON_UPGRADED = 27
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementBuilder"></a>
### AnnouncementBuilder

```
struct AnnouncementBuilder
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

```
string id = ""
int persistenceContext = ePersistenceContext.INVALID
asset ruiAsset = $""
vector ruiSize = <0, 0, 0>
vector offset = <0, 0, 0>
float duration = DEFAULT_ANNOUNCEMENT_DURATION
float outroDuration = DEFAULT_ANNOUNCEMENT_OUTRO_DURATION
array< string > soundAliases = [ SFX_CENTER_ANNOUNCEMENT_STANDARD ]
array< string > speakerDialogueLines = []
float stuckInQueueTimeOutDuration = 30.0
bool notifyOnSilentEviction = false
bool functionref( HudNotificationQueueItem ) onPreIntro
var functionref( HudNotificationQueueItem ) onCreateVisualOverride
void functionref( HudNotificationQueueItem ) onIntro
bool functionref( HudNotificationQueueItem ) onPreOutro
void functionref( HudNotificationQueueItem ) onDestroyVisualOverride
void functionref( HudNotificationQueueItem ) onComplete
void functionref( bool, HudNotificationQueueItem, HudNotificationQueueItem ornull ) onUpdateOverride
array< CenterAnnouncementItem > announcementItems
int uiDrawStage = eUIDrawStage.POSTEFFECTS
int priority = eHudNotificationQueuePriority.LOW
bool drawOverScreenFade = false
bool allowIndirectUpdates = false
```

<a id="AnnouncementData"></a>
### AnnouncementData

```
struct AnnouncementData
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_announcement.gnut`

```
string messageText = " "
string subText = " "
string headerText = ""
string additionalText = ""
array<string> leftText = ["", "", "", "", "", ""]
array<string> rightText = ["", "", "", "", "", ""]
vector titleColor = <0.5, 0.5, 0.5>
vector frameColor = <0.5, 0.5, 0.5>
vector additionalTextColor = <1.0, 0.05, 0.0>
bool hideOnDeath = true
float duration = 4.0
bool purge = false
array<string> optionalTextArgs = ["", "", "", "", ""]
array<string> optionalSubTextArgs = ["", "", "", "", ""]
array<asset> optionalImageAssetArgs = [ $"", $"", $"", $"" ]
array<vector> optionalImageAspectRatioArgs = [ <1, 1, 0>, <1, 1, 0>, <1, 1, 0>, <1, 1, 0> ]
array<int> optionalImageTierArgs = [ 0, 0, 0, 0 ]
int priority = 0
asset icon = $""
vector iconAspect = DEFAULT_ANNOUNCEMENT_ICON_ASPECT
asset leftIcon = $""
asset rightIcon = $""
float displayEndTime = RUI_BADGAMETIME
string soundAlias = SFX_HUD_ANNOUNCE_STANDARD
int announcementStyle = ANNOUNCEMENT_STYLE_DEFAULT
int sortKey = MINIMAP_Z_BASE + 200
bool drawOverScreenFade = false
int verticalOffset = 0
bool useColorOnAnnouncementText = false
bool useColorOnSubtext = false
vector altStyle3OverrideColor = <-1, -1, -1>
float scaleFactor = 1.0
LevelUpData & levelUpData
int hopupMessageIdx = 0
```

<a id="AnnouncementFromClass"></a>
### AnnouncementFromClass

```
void AnnouncementFromClass( entity player, AnnouncementData announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementMessage"></a>
### AnnouncementMessage

```
void AnnouncementMessage( entity player, string messageText, string subText = "", vector titleColor = <1, 1, 1>, int annoucementStyle = -1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementMessage_CreateStyleRUI"></a>
### AnnouncementMessage_CreateStyleRUI

```
var AnnouncementMessage_CreateStyleRUI( entity player, AnnouncementData announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementMessage_Display"></a>
### AnnouncementMessage_Display

```
void AnnouncementMessage_Display( entity player, AnnouncementData announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementMessage_DisplayOnHud"></a>
### AnnouncementMessage_DisplayOnHud

```
void AnnouncementMessage_DisplayOnHud( AnnouncementData announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementMessagePVEObjective"></a>
### AnnouncementMessagePVEObjective

```
void AnnouncementMessagePVEObjective( entity player, string messageText, string subText = "", vector titleColor = <1, 1, 1>, asset icon = $"", string soundAlias = "" )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementMessageQuick"></a>
### AnnouncementMessageQuick

```
void AnnouncementMessageQuick( entity player, string messageText, string subText = "", vector titleColor = <1, 1, 1>, asset icon = $"", float customDuration = 0.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementMessageRight"></a>
### AnnouncementMessageRight

```
void AnnouncementMessageRight( entity player, string messageText, string subText = "", vector titleColor = <1, 1, 1>, asset icon = $"", float customDuration = 0.0, string soundAlias = "", vector altStyle3OverrideColor = <-1, -1, -1>, float scaleFactor = 1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementMessageSweep"></a>
### AnnouncementMessageSweep

```
void AnnouncementMessageSweep( entity player, string messageText, string subText = "", vector titleColor = <1, 1, 1>, asset icon = $"", string soundAlias = SFX_HUD_ANNOUNCE_QUICK, float duration = 2.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="AnnouncementProcessQueue"></a>
### AnnouncementProcessQueue

```
void AnnouncementProcessQueue( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcements_CurrentlyDisplaying"></a>
### Announcements_CurrentlyDisplaying

```
bool Announcements_CurrentlyDisplaying(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcements_RequestPause"></a>
### Announcements_RequestPause

```
void Announcements_RequestPause(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcements_SetEnabled"></a>
### Announcements_SetEnabled

```
void Announcements_SetEnabled( bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcements_SetOnSetupAnnouncement_RemainingRespawns"></a>
### Announcements_SetOnSetupAnnouncement_RemainingRespawns

```
void Announcements_SetOnSetupAnnouncement_RemainingRespawns( var functionref( AnnouncementData announcement ) setupAnnouncementCallback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcements_SetVisible"></a>
### Announcements_SetVisible

```
void Announcements_SetVisible( bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcements_Unpause"></a>
### Announcements_Unpause

```
void Announcements_Unpause(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcment_SetOptionalImageAspectRatioArgsArray"></a>
### Announcment_SetOptionalImageAspectRatioArgsArray

```
void Announcment_SetOptionalImageAspectRatioArgsArray( AnnouncementData announcement, array<vector> args )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcment_SetOptionalImageAssetArgsArray"></a>
### Announcment_SetOptionalImageAssetArgsArray

```
void Announcment_SetOptionalImageAssetArgsArray( AnnouncementData announcement, array<asset> args )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Announcment_SetOptionalImageTierArgsArray"></a>
### Announcment_SetOptionalImageTierArgsArray

```
void Announcment_SetOptionalImageTierArgsArray( AnnouncementData announcement, array<int> args )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="Arenas_ScoreboardSetup"></a>
### Arenas_ScoreboardSetup

```
void Arenas_ScoreboardSetup(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_arenas_scoreboard.nut`

<a id="AttackerDisplayNameStruct"></a>
### AttackerDisplayNameStruct

```
struct AttackerDisplayNameStruct
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_utility.gnut`

```
string attackerName
string attackerPetName
float healthFrac
int damageSourceId
```

<a id="BeginMovingPIP"></a>
### BeginMovingPIP

```
PIPSlotState ornull BeginMovingPIP( entity camera, bool allowWaitForFreeSlot, int colorCorrectionLayer = -1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="Bleedout_DisplayFirstAidProgressBar"></a>
### Bleedout_DisplayFirstAidProgressBar

```
void Bleedout_DisplayFirstAidProgressBar( entity playerToRes, float endTime, float progressTime, string text, bool hasGuardianAngel = false, bool healerIsSupport = false, entity playerHealer = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="Bleedout_DisplayTrainingFirstAidProgressBar"></a>
### Bleedout_DisplayTrainingFirstAidProgressBar

```
void Bleedout_DisplayTrainingFirstAidProgressBar( entity dummy, float endTime, float progressTime )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="Bleedout_SetFirstAidStrings"></a>
### Bleedout_SetFirstAidStrings

```
void Bleedout_SetFirstAidStrings( string applyString, string receiveString )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="Bleedout_StopTrainingFirstAidProgressBar"></a>
### Bleedout_StopTrainingFirstAidProgressBar

```
void Bleedout_StopTrainingFirstAidProgressBar(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="BleedoutClient_Init"></a>
### BleedoutClient_Init

```
void BleedoutClient_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="CaptureMovingPIPtoStillPIP"></a>
### CaptureMovingPIPtoStillPIP

```
void CaptureMovingPIPtoStillPIP( PIPSlotState movingSlotState, PIPSlotState stillSlotState )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="CenterAnnouncementItem"></a>
### CenterAnnouncementItem

```
struct CenterAnnouncementItem
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

```
string id = ""
int persistenceContext = ePersistenceContext.INVALID
asset bannerRuiAsset = $""
vector ruiSize = <0, 0, 0>
string superText = ""
vector superTextColor = COLOR_DARK_GRAY / 255.0
bool superTextIsUpper = false
string mainText = ""
vector mainTextColor = COLOR_WHITE / 255.0
bool mainTextIsUpper = true
asset mainTextFontFace = TITLE_BOLD_FONT
float mainTextMinWidth = 0.0
string subText = ""
vector subTextColor = <0.8, 0.8, 0.8>
bool subTextIsUpper = false
asset subTextFontFace = HEADER_FONT
asset mainIcon1 = $""
vector mainIcon1Color = COLOR_WHITE / 255.0
float mainIcon1Alpha = 1.0
vector mainIcon1Size = <0, 0, 0>
asset mainIcon2 = $""
vector mainIcon2Color = COLOR_WHITE / 255.0
float mainIcon2Alpha = 1.0
vector mainIcon2Size = <0, 0, 0>
asset mainIcon3 = $""
vector mainIcon3Color = COLOR_WHITE / 255.0
float mainIcon3Alpha = 1.0
vector mainIcon3Size = <0, 0, 0>
asset leftIcon = $""
vector leftIconColor = COLOR_WHITE / 255.0
vector leftIconSize = <0, 0, 0>
asset rightIcon = $""
vector rightIconColor = COLOR_WHITE / 255.0
vector rightIconSize = <0, 0, 0>
vector frameColor = COLOR_WHITE / 255.0
vector backgroundColor = <0, 0, 0>
float backgroundAlpha = 0.6
vector textureColor = COLOR_WHITE / 255.0
float textureAlpha = 0.9
float duration = DEFAULT_ANNOUNCEMENT_DURATION
float outroDuration = DEFAULT_ANNOUNCEMENT_OUTRO_DURATION
float stuckInQueueTimeOutDuration = 30.0
array< string > soundAliases = [ SFX_CENTER_ANNOUNCEMENT_STANDARD ]
array< string > speakerDialogueLines = []
vector offset = <0, 0, 0>
float announcementHeight = DEFAULT_ANNOUNCEMENT_HEIGHT
float scalar = 1.0
float leftEndPadding = DEFAULT_CONTENT_TO_OUTER_EDGE_PADDING
float rightEndPadding = DEFAULT_CONTENT_TO_OUTER_EDGE_PADDING
float horizontalImagePadding = DEFAULT_HORIZONTAL_IMAGE_PADDING
float contentVerticalPaddingTop = DEFAULT_CONTENT_VERTICAL_PADDING
float contentVerticalPaddingBottom = DEFAULT_CONTENT_VERTICAL_PADDING
vector contentPivot = <0.5, 0.0, 0>
float paddingTop = 0.0
float paddingBottom = 0.0
bool allowIndirectUpdates = false
bool functionref( HudNotificationQueueItem ) onPreIntro
var functionref( HudNotificationQueueItem ) onCreateVisualOverride
void functionref( HudNotificationQueueItem ) onIntro
bool functionref( HudNotificationQueueItem ) onPreOutro
void functionref( HudNotificationQueueItem ) onDestroyVisualOverride
void functionref( HudNotificationQueueItem ) onComplete
void functionref( bool, HudNotificationQueueItem, HudNotificationQueueItem ornull ) onUpdateOverride
asset leftEndMask = $""
vector leftEndMaskSize = <0, 0, 0>
bool leftEndMaskFlip = false
asset leftEndFrame = $""
vector leftEndFrameSize = <0, 0, 0>
bool leftEndFrameFlip = false
asset rightEndMask = $""
vector rightEndMaskSize = <0, 0, 0>
bool rightEndMaskFlip = true
asset rightEndFrame = $""
vector rightEndFrameSize = <0, 0, 0>
bool rightEndFrameFlip = true
asset leftCenterMask = $""
vector leftCenterMaskSize = <0, 0, 0>
asset rightCenterMask = $""
vector rightCenterMaskSize = <0, 0, 0>
asset leftCenterFrame = $""
vector leftCenterFrameSize = <0, 0, 0>
asset rightCenterFrame = $""
vector rightCenterFrameSize = <0, 0, 0>
asset leftTexture = $""
vector leftTextureSize = <0, 0, 0>
bool leftTextureFlip = true
asset rightTexture = $""
vector rightTextureSize = <0, 0, 0>
bool rightTextureFlip = true
asset leftIntensityTexture = $" "
vector leftIntensityTextureSize = <0, 0, 0>
bool leftIntensityTextureFlip = false
int leftIntensityTextureCount = 0
float leftIntensityTexturePadding = 0.0
float leftIntensityTextureSpacing = 0.0
asset rightIntensityTexture = $" "
vector rightIntensityTextureSize = <0, 0, 0>
bool rightIntensityTextureFlip = true
int rightIntensityTextureCount = 0
float rightIntensityTexturePadding = 0.0
float rightIntensityTextureSpacing = 0.0
float spaceBetweenContainerAndBody = DEFAULT_SPACE_BETWEEN_IMAGE_CONTAINER_AND_BODY
float imageContainerHeight = DEFAULT_IMAGE_CONTAINER_HEIGHT
float imageContainerSpacing = DEFAULT_IMAGE_CONTAINER_SPACING
float imageContainerLeftPadding = DEFAULT_IMAGE_CONTAINER_CONTENT_TO_OUTER_EDGE_PADDING
float imageContainerRightPadding = DEFAULT_IMAGE_CONTAINER_CONTENT_TO_OUTER_EDGE_PADDING
float imageContainerVerticalPadding = DEFAULT_IMAGE_CONTAINER_VERTICAL_PADDING
asset leftImageContainerMask = $""
vector leftImageContainerMaskSize = <0, 0, 0>
bool leftImageContainerMaskFlip = false
asset rightImageContainerMask = $""
vector rightImageContainerMaskSize = <0, 0, 0>
bool rightImageContainerMaskFlip = true
asset centerImageContainerMask = $""
vector centerImageContainerMaskSize = <0, 0, 0>
asset leftImageContainerFrame = $""
vector leftImageContainerFrameSize = <0, 0, 0>
bool leftImageContainerFrameFlip = false
asset rightImageContainerFrame = $""
vector rightImageContainerFrameSize = <0, 0, 0>
bool rightImageContainerFrameFlip = true
asset centerImageContainerFrame = $""
vector centerImageContainerFrameSize = <0, 0, 0>
asset centerImageContainerSingleFrame = $""
vector imageContainerFrameColor = COLOR_WHITE / 255.0
vector imageContainerMaskColor = <0, 0, 0>
float imageContainerBackgroundAlpha = 0.6
asset imageContainerImageBacker = $""
vector imageContainerImageBackerColor1 = COLOR_WHITE / 255.0
float imageContainerImageBackerAlpha1 = 0.8
vector imageContainerImageBackerColor2 = COLOR_WHITE / 255.0
float imageContainerImageBackerAlpha2 = 0.8
vector imageContainerImageBackerColor3 = COLOR_WHITE / 255.0
float imageContainerImageBackerAlpha3 = 0.8
vector centerImageContainerSingleFrameSize = <0, 0, 0>
bool useNotchedImageContainer = false
bool useSingleImageContainer = false
int uiDrawStage = eUIDrawStage.POSTEFFECTS
int priority = eHudNotificationQueuePriority.LOW
bool drawOverScreenFade = false
bool isDeprecatedStyle = false
AnnouncementData& deprecatedAnnouncementData
bool notifyOnSilentEviction = false
```

<a id="CenterAnnouncements_CreateBoxStyle"></a>
### CenterAnnouncements_CreateBoxStyle

```
CenterAnnouncementItem CenterAnnouncements_CreateBoxStyle(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_CreateBuilder"></a>
### CenterAnnouncements_CreateBuilder

```
AnnouncementBuilder CenterAnnouncements_CreateBuilder(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_CreateBuilderFromAnnouncementItems"></a>
### CenterAnnouncements_CreateBuilderFromAnnouncementItems

```
AnnouncementBuilder CenterAnnouncements_CreateBuilderFromAnnouncementItems( array< CenterAnnouncementItem > announcementItems )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_CreateDeprecatedStyle"></a>
### CenterAnnouncements_CreateDeprecatedStyle

```
CenterAnnouncementItem CenterAnnouncements_CreateDeprecatedStyle( AnnouncementData deprecatedAnnouncement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_CreateEmptyStyle"></a>
### CenterAnnouncements_CreateEmptyStyle

```
CenterAnnouncementItem CenterAnnouncements_CreateEmptyStyle(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_CreateGradientStyle"></a>
### CenterAnnouncements_CreateGradientStyle

```
CenterAnnouncementItem CenterAnnouncements_CreateGradientStyle(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_CreateNotchedStyle"></a>
### CenterAnnouncements_CreateNotchedStyle

```
CenterAnnouncementItem CenterAnnouncements_CreateNotchedStyle(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_CreateTerracedStyle"></a>
### CenterAnnouncements_CreateTerracedStyle

```
CenterAnnouncementItem CenterAnnouncements_CreateTerracedStyle(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_ImageContainer_SetEmptyStyle"></a>
### CenterAnnouncements_ImageContainer_SetEmptyStyle

```
void CenterAnnouncements_ImageContainer_SetEmptyStyle( CenterAnnouncementItem announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_ImageContainer_SetNotchedStyle"></a>
### CenterAnnouncements_ImageContainer_SetNotchedStyle

```
void CenterAnnouncements_ImageContainer_SetNotchedStyle( CenterAnnouncementItem announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_ImageContainer_SetSingleFrameStyle"></a>
### CenterAnnouncements_ImageContainer_SetSingleFrameStyle

```
void CenterAnnouncements_ImageContainer_SetSingleFrameStyle( CenterAnnouncementItem announcement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_IsActivelyDisplaying"></a>
### CenterAnnouncements_IsActivelyDisplaying

```
bool CenterAnnouncements_IsActivelyDisplaying(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_QueueBuilder"></a>
### CenterAnnouncements_QueueBuilder

```
HudNotificationQueueItem CenterAnnouncements_QueueBuilder( AnnouncementBuilder announcementBuilder, int persistenceContext )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CenterAnnouncements_QueueItem"></a>
### CenterAnnouncements_QueueItem

```
HudNotificationQueueItem CenterAnnouncements_QueueItem( CenterAnnouncementItem announcement, int persistenceContext )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CharacterReadyUpCycle_Stop"></a>
### CharacterReadyUpCycle_Stop

```
void CharacterReadyUpCycle_Stop(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="Chroma_BeginBannerTransition"></a>
### Chroma_BeginBannerTransition

```
void Chroma_BeginBannerTransition(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_BeginCharacterSelect"></a>
### Chroma_BeginCharacterSelect

```
void Chroma_BeginCharacterSelect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_BeginRevive"></a>
### Chroma_BeginRevive

```
void Chroma_BeginRevive( float duration )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_ConsumableBegin"></a>
### Chroma_ConsumableBegin

```
void Chroma_ConsumableBegin( entity weapon, ConsumableInfo info )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_ConsumableEnd"></a>
### Chroma_ConsumableEnd

```
void Chroma_ConsumableEnd(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_ConsumableSucceeded"></a>
### Chroma_ConsumableSucceeded

```
void Chroma_ConsumableSucceeded( ConsumableInfo info )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EMPEffect"></a>
### Chroma_EMPEffect

```
void Chroma_EMPEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EndBannerTransition"></a>
### Chroma_EndBannerTransition

```
void Chroma_EndBannerTransition(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EndCharacterSelect"></a>
### Chroma_EndCharacterSelect

```
void Chroma_EndCharacterSelect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EndGasCloudEffect"></a>
### Chroma_EndGasCloudEffect

```
void Chroma_EndGasCloudEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EndHealingDroneEffect"></a>
### Chroma_EndHealingDroneEffect

```
void Chroma_EndHealingDroneEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EndHuntMode"></a>
### Chroma_EndHuntMode

```
void Chroma_EndHuntMode(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EndRevive"></a>
### Chroma_EndRevive

```
void Chroma_EndRevive(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EndSmokescreenEffect"></a>
### Chroma_EndSmokescreenEffect

```
void Chroma_EndSmokescreenEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EndStimEffect"></a>
### Chroma_EndStimEffect

```
void Chroma_EndStimEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_EnteredRing"></a>
### Chroma_EnteredRing

```
void Chroma_EnteredRing(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_FiredWeapon"></a>
### Chroma_FiredWeapon

```
void Chroma_FiredWeapon( entity weapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_HealthChanged"></a>
### Chroma_HealthChanged

```
void Chroma_HealthChanged(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_LeftRing"></a>
### Chroma_LeftRing

```
void Chroma_LeftRing(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_Lobby"></a>
### Chroma_Lobby

```
void Chroma_Lobby(  )
```
- kind script; VM CLIENT, UI; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_LootCeremonyBeam"></a>
### Chroma_LootCeremonyBeam

```
void Chroma_LootCeremonyBeam( int rarity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_LootCeremonyFlash"></a>
### Chroma_LootCeremonyFlash

```
void Chroma_LootCeremonyFlash( int rarity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_LootCeremonyReward"></a>
### Chroma_LootCeremonyReward

```
void Chroma_LootCeremonyReward( int index, int rarity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_LootCeremonyStart"></a>
### Chroma_LootCeremonyStart

```
void Chroma_LootCeremonyStart(  )
```
- kind script; VM CLIENT, UI; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_MainMenu"></a>
### Chroma_MainMenu

```
void Chroma_MainMenu(  )
```
- kind script; VM CLIENT, UI; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_OnBubbleShieldCreated"></a>
### Chroma_OnBubbleShieldCreated

```
void Chroma_OnBubbleShieldCreated( entity bubbleShield )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_PhaseShiftEnding"></a>
### Chroma_PhaseShiftEnding

```
void Chroma_PhaseShiftEnding(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_PhaseShiftStarting"></a>
### Chroma_PhaseShiftStarting

```
void Chroma_PhaseShiftStarting(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_PlayerUsedAbility"></a>
### Chroma_PlayerUsedAbility

```
void Chroma_PlayerUsedAbility( entity player, entity offhandWeapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_PredictedLootPickup"></a>
### Chroma_PredictedLootPickup

```
void Chroma_PredictedLootPickup( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_RespawnComplete"></a>
### Chroma_RespawnComplete

```
void Chroma_RespawnComplete(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_RespawningInDropship"></a>
### Chroma_RespawningInDropship

```
void Chroma_RespawningInDropship(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_SetPlayerZone"></a>
### Chroma_SetPlayerZone

```
void Chroma_SetPlayerZone( int zoneId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_StartGasCloudEffect"></a>
### Chroma_StartGasCloudEffect

```
void Chroma_StartGasCloudEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_StartHealingDroneEffect"></a>
### Chroma_StartHealingDroneEffect

```
void Chroma_StartHealingDroneEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_StartHuntMode"></a>
### Chroma_StartHuntMode

```
void Chroma_StartHuntMode(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_StartMatchmaking"></a>
### Chroma_StartMatchmaking

```
void Chroma_StartMatchmaking(  )
```
- kind script; VM CLIENT, UI; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_StartSmokescreenEffect"></a>
### Chroma_StartSmokescreenEffect

```
void Chroma_StartSmokescreenEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_StartStimEffect"></a>
### Chroma_StartStimEffect

```
void Chroma_StartStimEffect(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_UltimateReady"></a>
### Chroma_UltimateReady

```
void Chroma_UltimateReady(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_UpdateBackground"></a>
### Chroma_UpdateBackground

```
void Chroma_UpdateBackground(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_UsedJumpPad"></a>
### Chroma_UsedJumpPad

```
void Chroma_UsedJumpPad(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_VictoryScreen"></a>
### Chroma_VictoryScreen

```
void Chroma_VictoryScreen(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Chroma_ZiplineThread"></a>
### Chroma_ZiplineThread

```
void Chroma_ZiplineThread(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="CL_AutoPlayer_Output_Init"></a>
### CL_AutoPlayer_Output_Init

```
void CL_AutoPlayer_Output_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_autoplayer_output.nut`

<a id="Cl_DeathScreen_Init"></a>
### Cl_DeathScreen_Init

```
void Cl_DeathScreen_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="Cl_FullmapInit"></a>
### Cl_FullmapInit

```
void Cl_FullmapInit(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Cl_Passives_Init"></a>
### Cl_Passives_Init

```
void Cl_Passives_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_passives.gnut`

<a id="CL_Squad_GetPlayerInfo"></a>
### CL_Squad_GetPlayerInfo

```
PlayerInfo CL_Squad_GetPlayerInfo( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="Cl_Squad_GetTeammates"></a>
### Cl_Squad_GetTeammates

```
array< PlayerInfo > Cl_Squad_GetTeammates( bool includeLocalPlayer = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="Cl_SquadDisplay_Init"></a>
### Cl_SquadDisplay_Init

```
void Cl_SquadDisplay_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="ClAnim_Init"></a>
### ClAnim_Init

```
void ClAnim_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_anim.gnut`

<a id="CLAnnouncement_Init"></a>
### CLAnnouncement_Init

```
void CLAnnouncement_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ClArenasScoreboard_Init"></a>
### ClArenasScoreboard_Init

```
void ClArenasScoreboard_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_arenas_scoreboard.nut`

<a id="CLCenterAnnouncements_Init"></a>
### CLCenterAnnouncements_Init

```
void CLCenterAnnouncements_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_center_announcement_queue.nut`

<a id="CLChroma_Init"></a>
### CLChroma_Init

```
void CLChroma_Init(  )
```
- kind script; VM CLIENT, UI; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="ClControlPanel_Init"></a>
### ClControlPanel_Init

```
void ClControlPanel_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_control_panel.nut`

<a id="ClCustomUsePrompt_Init"></a>
### ClCustomUsePrompt_Init

```
void ClCustomUsePrompt_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="ClDamageHealthBar_ForceHideAll"></a>
### ClDamageHealthBar_ForceHideAll

```
void ClDamageHealthBar_ForceHideAll(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_healthbar.gnut`

<a id="ClDamageHealthBar_Init"></a>
### ClDamageHealthBar_Init

```
void ClDamageHealthBar_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_healthbar.gnut`

<a id="ClDamageHealthBar_SetEnabled"></a>
### ClDamageHealthBar_SetEnabled

```
void ClDamageHealthBar_SetEnabled( bool enabled )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_healthbar.gnut`
- DevMenu "Recon Health Bars" -- dummies only, players keep theirs.

<a id="ClDamageIndicator_Init"></a>
### ClDamageIndicator_Init

```
void ClDamageIndicator_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="ClDataKnife_Init"></a>
### ClDataKnife_Init

```
void ClDataKnife_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_data_knife.gnut`

<a id="ClDraconisFlyin_Init"></a>
### ClDraconisFlyin_Init

```
void ClDraconisFlyin_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_draconis_flyin.nut`

<a id="ClDroneCrypto_Init"></a>
### ClDroneCrypto_Init

```
void ClDroneCrypto_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_drone_crypto.nut`

<a id="ClDroneMedic_Init"></a>
### ClDroneMedic_Init

```
void ClDroneMedic_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_drone_medic.nut`

<a id="ClearAnnouncements"></a>
### ClearAnnouncements

```
void ClearAnnouncements(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ClearCrosshairPriority"></a>
### ClearCrosshairPriority

```
void ClearCrosshairPriority( int priority )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="ClearHeaderBannerOverrideFunc"></a>
### ClearHeaderBannerOverrideFunc

```
void ClearHeaderBannerOverrideFunc(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="ClearPlayerStatsRui"></a>
### ClearPlayerStatsRui

```
void ClearPlayerStatsRui( var gladCardRui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="CLEndorsementAnnouncementQueue_Init"></a>
### CLEndorsementAnnouncementQueue_Init

```
void CLEndorsementAnnouncementQueue_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_endorsement_announcement_queue.nut`

<a id="ClEntityCreationFunctions_Init"></a>
### ClEntityCreationFunctions_Init

```
void ClEntityCreationFunctions_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_entity_creation_functions.gnut`

<a id="CLEventNotification_Init"></a>
### CLEventNotification_Init

```
void CLEventNotification_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_event_notification.gnut`

<a id="CLGameState_GetNetGraphRui"></a>
### CLGameState_GetNetGraphRui

```
var CLGameState_GetNetGraphRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_GetRui"></a>
### ClGameState_GetRui

```
var ClGameState_GetRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_HasRegisteredGameStateAsset"></a>
### ClGameState_HasRegisteredGameStateAsset

```
bool ClGameState_HasRegisteredGameStateAsset(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_Init"></a>
### ClGameState_Init

```
void ClGameState_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_RegisterGameStateAsset"></a>
### ClGameState_RegisterGameStateAsset

```
void ClGameState_RegisterGameStateAsset( asset gameStateAsset )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_RegisterGameStateFullmapAsset"></a>
### ClGameState_RegisterGameStateFullmapAsset

```
void ClGameState_RegisterGameStateFullmapAsset( asset gameStateFullmapAsset )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_SetHasScreenBorder"></a>
### ClGameState_SetHasScreenBorder

```
void ClGameState_SetHasScreenBorder( bool value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_SetInfoStatusText"></a>
### ClGameState_SetInfoStatusText

```
void ClGameState_SetInfoStatusText( string statusText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_SetPilotTitanStatusCallback"></a>
### ClGameState_SetPilotTitanStatusCallback

```
void ClGameState_SetPilotTitanStatusCallback( int functionref( entity, int ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_SetResolutionCleanupFunc"></a>
### ClGameState_SetResolutionCleanupFunc

```
void ClGameState_SetResolutionCleanupFunc( void functionref() func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_SetSwitchingSidesSubText"></a>
### ClGameState_SetSwitchingSidesSubText

```
void ClGameState_SetSwitchingSidesSubText( string value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClGameState_Think"></a>
### ClGameState_Think

```
void ClGameState_Think(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="CLGoblinDropship_Init"></a>
### CLGoblinDropship_Init

```
void CLGoblinDropship_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_goblin_dropship.gnut`

<a id="ClGoblinDropship_ModelFX_Init"></a>
### ClGoblinDropship_ModelFX_Init

```
void ClGoblinDropship_ModelFX_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_goblin_dropship.nut`

<a id="CLHud_Init"></a>
### CLHud_Init

```
void CLHud_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="CLHudBuffQueue_Init"></a>
### CLHudBuffQueue_Init

```
void CLHudBuffQueue_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_buff_queue.nut`

<a id="ClHudTheming_Init"></a>
### ClHudTheming_Init

```
void ClHudTheming_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="Client_GetPanelElementsByClassname"></a>
### Client_GetPanelElementsByClassname

```
array<var> Client_GetPanelElementsByClassname( var panel, string className )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ClientCodeCallback_AudioThreat"></a>
### ClientCodeCallback_AudioThreat

```
void ClientCodeCallback_AudioThreat( int audioThreat, entity ent, float importance, float occlusion, float volume, float radius )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="ClientCodeCallback_AutoPlayer_Output"></a>
### ClientCodeCallback_AutoPlayer_Output

```
void ClientCodeCallback_AutoPlayer_Output( string output )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_autoplayer_output.nut`

<a id="ClientCodeCallback_BodyGroupChanged"></a>
### ClientCodeCallback_BodyGroupChanged

```
void ClientCodeCallback_BodyGroupChanged( entity ent, int bodyGroupIndex, int oldState, int newState )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_ControllerModeChanged"></a>
### ClientCodeCallback_ControllerModeChanged

```
void ClientCodeCallback_ControllerModeChanged( bool controllerModeEnabled )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ClientCodeCallback_CreateGrenadeIndicator"></a>
### ClientCodeCallback_CreateGrenadeIndicator

```
void ClientCodeCallback_CreateGrenadeIndicator( entity missileEnt, string weaponName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="ClientCodeCallback_DropShipJetWakeFxEnabledChanged"></a>
### ClientCodeCallback_DropShipJetWakeFxEnabledChanged

```
void ClientCodeCallback_DropShipJetWakeFxEnabledChanged( entity dropship )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_FormatLegendBanStatus"></a>
### ClientCodeCallback_FormatLegendBanStatus

```
array<var> ClientCodeCallback_FormatLegendBanStatus( string bannedLegends )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ClientCodeCallback_GameTimescaleChanged"></a>
### ClientCodeCallback_GameTimescaleChanged

```
void ClientCodeCallback_GameTimescaleChanged( float newTimescale )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_killreplay_fx.nut`

<a id="ClientCodeCallback_GetContentScaleFactor"></a>
### ClientCodeCallback_GetContentScaleFactor

```
table<int, float> ClientCodeCallback_GetContentScaleFactor(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="ClientCodeCallback_GetPlayerDebugStateDynamicFields"></a>
### ClientCodeCallback_GetPlayerDebugStateDynamicFields

```
array< string > ClientCodeCallback_GetPlayerDebugStateDynamicFields(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_GetPlayerDebugStateInfo"></a>
### ClientCodeCallback_GetPlayerDebugStateInfo

```
string ClientCodeCallback_GetPlayerDebugStateInfo( entity player, string fieldName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_GetPresenceState"></a>
### ClientCodeCallback_GetPresenceState

```
PresenceState ClientCodeCallback_GetPresenceState( string mapName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_richpresence.gnut`

<a id="ClientCodeCallback_GetUseEntOverrideText"></a>
### ClientCodeCallback_GetUseEntOverrideText

```
string ClientCodeCallback_GetUseEntOverrideText( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_GladiatorCardCached"></a>
### ClientCodeCallback_GladiatorCardCached

```
void ClientCodeCallback_GladiatorCardCached( int stillSlotIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="ClientCodeCallback_GladiatorCardCacheLoaded"></a>
### ClientCodeCallback_GladiatorCardCacheLoaded

```
void ClientCodeCallback_GladiatorCardCacheLoaded( int stillSlotIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="ClientCodeCallback_HotDropImpactTimeChanged"></a>
### ClientCodeCallback_HotDropImpactTimeChanged

```
void ClientCodeCallback_HotDropImpactTimeChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_HUDThink"></a>
### ClientCodeCallback_HUDThink

```
void ClientCodeCallback_HUDThink(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_InputMouseScrolled"></a>
### ClientCodeCallback_InputMouseScrolled

```
void ClientCodeCallback_InputMouseScrolled( bool up )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_KillReplayEnded"></a>
### ClientCodeCallback_KillReplayEnded

```
void ClientCodeCallback_KillReplayEnded(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_KillReplayStarted"></a>
### ClientCodeCallback_KillReplayStarted

```
void ClientCodeCallback_KillReplayStarted(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_LockCameraToBone"></a>
### ClientCodeCallback_LockCameraToBone

```
void ClientCodeCallback_LockCameraToBone( bool locked, string boneName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_MinimapEntitySpawned"></a>
### ClientCodeCallback_MinimapEntitySpawned

```
void ClientCodeCallback_MinimapEntitySpawned( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="ClientCodeCallback_MonitorSnapshotDone"></a>
### ClientCodeCallback_MonitorSnapshotDone

```
void ClientCodeCallback_MonitorSnapshotDone( int stillSlotIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="ClientCodeCallback_Observer_PrintObituaryMessage"></a>
### ClientCodeCallback_Observer_PrintObituaryMessage

```
void ClientCodeCallback_Observer_PrintObituaryMessage( string message )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="ClientCodeCallback_Observer_SetObituaryFilter"></a>
### ClientCodeCallback_Observer_SetObituaryFilter

```
void ClientCodeCallback_Observer_SetObituaryFilter( int obitFlags, string message )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="ClientCodeCallback_OnCinematicEventFlagsChanged"></a>
### ClientCodeCallback_OnCinematicEventFlagsChanged

```
void ClientCodeCallback_OnCinematicEventFlagsChanged( entity player, int oldFlags )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnCoreChargeExpireTimeChanged"></a>
### ClientCodeCallback_OnCoreChargeExpireTimeChanged

```
void ClientCodeCallback_OnCoreChargeExpireTimeChanged( entity titansoul )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnCrosshairCurrentTargetChanged"></a>
### ClientCodeCallback_OnCrosshairCurrentTargetChanged

```
void ClientCodeCallback_OnCrosshairCurrentTargetChanged( entity player, entity newTarget )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_OnDeath"></a>
### ClientCodeCallback_OnDeath

```
void ClientCodeCallback_OnDeath( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnDeathRecapData"></a>
### ClientCodeCallback_OnDeathRecapData

```
void ClientCodeCallback_OnDeathRecapData( int attackerEHandle, int victimEHandle, int damageSourceID, int damageType, int totalDamage, int hitCount, int headShotBits, float healthFrac, float shieldFrac, float blockTime )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="ClientCodeCallback_OnDeathRecapUpdated"></a>
### ClientCodeCallback_OnDeathRecapUpdated

```
void ClientCodeCallback_OnDeathRecapUpdated( int killerEHandle )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="ClientCodeCallback_OnDevnetBugScreenshot"></a>
### ClientCodeCallback_OnDevnetBugScreenshot

```
void ClientCodeCallback_OnDevnetBugScreenshot(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ClientCodeCallback_OnEntityCreation"></a>
### ClientCodeCallback_OnEntityCreation

```
void ClientCodeCallback_OnEntityCreation( entity ent, bool allowDeferredHighlight )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnEntityDestroy"></a>
### ClientCodeCallback_OnEntityDestroy

```
void ClientCodeCallback_OnEntityDestroy( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnEnumStaticPropRui"></a>
### ClientCodeCallback_OnEnumStaticPropRui

```
void ClientCodeCallback_OnEnumStaticPropRui( StaticPropRui propRui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ClientCodeCallback_OnGib"></a>
### ClientCodeCallback_OnGib

```
bool ClientCodeCallback_OnGib( entity victim, vector attackDir )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_OnHardpointChanged"></a>
### ClientCodeCallback_OnHardpointChanged

```
void ClientCodeCallback_OnHardpointChanged( entity hardpoint )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnHardpointEntityChanged"></a>
### ClientCodeCallback_OnHardpointEntityChanged

```
void ClientCodeCallback_OnHardpointEntityChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnHardpointIDChanged"></a>
### ClientCodeCallback_OnHardpointIDChanged

```
void ClientCodeCallback_OnHardpointIDChanged( entity hp )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnHardpointTerminalChanged"></a>
### ClientCodeCallback_OnHardpointTerminalChanged

```
void ClientCodeCallback_OnHardpointTerminalChanged( entity hp )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnHealthChanged"></a>
### ClientCodeCallback_OnHealthChanged

```
void ClientCodeCallback_OnHealthChanged( entity ent, int oldHealth, int newHealth )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_OnLinkedButtonPairPressed"></a>
### ClientCodeCallback_OnLinkedButtonPairPressed

```
void ClientCodeCallback_OnLinkedButtonPairPressed( int binding )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnModelChanged"></a>
### ClientCodeCallback_OnModelChanged

```
void ClientCodeCallback_OnModelChanged( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_OnNextCoreChargeAvailableChanged"></a>
### ClientCodeCallback_OnNextCoreChargeAvailableChanged

```
void ClientCodeCallback_OnNextCoreChargeAvailableChanged( entity titansoul )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnNextTitanRespawnAvailableChanged"></a>
### ClientCodeCallback_OnNextTitanRespawnAvailableChanged

```
void ClientCodeCallback_OnNextTitanRespawnAvailableChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnPetTitanChanged"></a>
### ClientCodeCallback_OnPetTitanChanged

```
void ClientCodeCallback_OnPetTitanChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_OnPetTitanModeChanged"></a>
### ClientCodeCallback_OnPetTitanModeChanged

```
void ClientCodeCallback_OnPetTitanModeChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_OnPlayerChangedTeam"></a>
### ClientCodeCallback_OnPlayerChangedTeam

```
void ClientCodeCallback_OnPlayerChangedTeam( entity player, int oldTeam )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnPlayerConnectionStateChanged"></a>
### ClientCodeCallback_OnPlayerConnectionStateChanged

```
void ClientCodeCallback_OnPlayerConnectionStateChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_OnPlayerConsumableInventoryChanged"></a>
### ClientCodeCallback_OnPlayerConsumableInventoryChanged

```
void ClientCodeCallback_OnPlayerConsumableInventoryChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_OnPlayerLifeStateChanged"></a>
### ClientCodeCallback_OnPlayerLifeStateChanged

```
void ClientCodeCallback_OnPlayerLifeStateChanged( entity player, int oldLifeState )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnPlayerRepeatedTapStrafe"></a>
### ClientCodeCallback_OnPlayerRepeatedTapStrafe

```
void ClientCodeCallback_OnPlayerRepeatedTapStrafe( entity player, bool wasSuccess, bool sendPin )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_OnSelectedWeaponChanged"></a>
### ClientCodeCallback_OnSelectedWeaponChanged

```
void ClientCodeCallback_OnSelectedWeaponChanged( entity selectedWeapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnShieldHealthChanged"></a>
### ClientCodeCallback_OnShieldHealthChanged

```
void ClientCodeCallback_OnShieldHealthChanged( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_OnStaticPropRuiVisibilityChange"></a>
### ClientCodeCallback_OnStaticPropRuiVisibilityChange

```
void ClientCodeCallback_OnStaticPropRuiVisibilityChange( array<int> newlyVisible, array<int> newlyHidden )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ClientCodeCallback_OutOfBoundsDeadTimeChanged"></a>
### ClientCodeCallback_OutOfBoundsDeadTimeChanged

```
void ClientCodeCallback_OutOfBoundsDeadTimeChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_PerformSelfReport"></a>
### ClientCodeCallback_PerformSelfReport

```
void ClientCodeCallback_PerformSelfReport(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_PingSpecificType"></a>
### ClientCodeCallback_PingSpecificType

```
void ClientCodeCallback_PingSpecificType( entity player, string pingType )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_PlayerDidDamage"></a>
### ClientCodeCallback_PlayerDidDamage

```
void ClientCodeCallback_PlayerDidDamage( PlayerDidDamageParams params )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_PlayerDisconnected"></a>
### ClientCodeCallback_PlayerDisconnected

```
void ClientCodeCallback_PlayerDisconnected( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_PlayerSpawned"></a>
### ClientCodeCallback_PlayerSpawned

```
void ClientCodeCallback_PlayerSpawned( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClientCodeCallback_PostMapInit"></a>
### ClientCodeCallback_PostMapInit

```
void ClientCodeCallback_PostMapInit(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_ProjectileCollision"></a>
### ClientCodeCallback_ProjectileCollision

```
void ClientCodeCallback_ProjectileCollision( entity projectile, vector pos, entity hitEnt, int hitbox, bool isPassthrough )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hit_markers.nut`

<a id="ClientCodeCallback_ResetCamera"></a>
### ClientCodeCallback_ResetCamera

```
void ClientCodeCallback_ResetCamera(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_ResetModel"></a>
### ClientCodeCallback_ResetModel

```
void ClientCodeCallback_ResetModel(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_SaveResumed"></a>
### ClientCodeCallback_SaveResumed

```
void ClientCodeCallback_SaveResumed(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SetAxisLockedFlags"></a>
### ClientCodeCallback_SetAxisLockedFlags

```
void ClientCodeCallback_SetAxisLockedFlags( int flags )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_SetupRumble"></a>
### ClientCodeCallback_SetupRumble

```
void ClientCodeCallback_SetupRumble(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_rumble.gnut`

<a id="ClientCodeCallback_SpecReplayEnded"></a>
### ClientCodeCallback_SpecReplayEnded

```
void ClientCodeCallback_SpecReplayEnded(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SpecReplayStarted"></a>
### ClientCodeCallback_SpecReplayStarted

```
void ClientCodeCallback_SpecReplayStarted(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SpectatorInsertAnnotation"></a>
### ClientCodeCallback_SpectatorInsertAnnotation

```
void ClientCodeCallback_SpectatorInsertAnnotation( int annotationSerial )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ClientCodeCallback_SpectatorModeEnded"></a>
### ClientCodeCallback_SpectatorModeEnded

```
void ClientCodeCallback_SpectatorModeEnded( entity player, int oldObsMode, entity oldTarget )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SpectatorModeStarted"></a>
### ClientCodeCallback_SpectatorModeStarted

```
void ClientCodeCallback_SpectatorModeStarted( entity player, int observerMode )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SpectatorPlayerTagModeChanged"></a>
### ClientCodeCallback_SpectatorPlayerTagModeChanged

```
void ClientCodeCallback_SpectatorPlayerTagModeChanged( entity player, int newMode )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SpectatorTargetChanged"></a>
### ClientCodeCallback_SpectatorTargetChanged

```
void ClientCodeCallback_SpectatorTargetChanged( entity player, entity prevTarget, entity currTarget )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SpectatorUiStateChanged"></a>
### ClientCodeCallback_SpectatorUiStateChanged

```
void ClientCodeCallback_SpectatorUiStateChanged( int newState )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SpectatorVisibleEnemiesChanged"></a>
### ClientCodeCallback_SpectatorVisibleEnemiesChanged

```
void ClientCodeCallback_SpectatorVisibleEnemiesChanged( bool enemiesVisible )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_SwitchOutsourceEnv"></a>
### ClientCodeCallback_SwitchOutsourceEnv

```
void ClientCodeCallback_SwitchOutsourceEnv( int envNum )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_ToggleCharacterSelectMenu"></a>
### ClientCodeCallback_ToggleCharacterSelectMenu

```
void ClientCodeCallback_ToggleCharacterSelectMenu( bool enableCharacterSelectMenu )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_ToggleFullMapNames"></a>
### ClientCodeCallback_ToggleFullMapNames

```
void ClientCodeCallback_ToggleFullMapNames(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="ClientCodeCallback_ToggleGamePaused"></a>
### ClientCodeCallback_ToggleGamePaused

```
void ClientCodeCallback_ToggleGamePaused( bool isPaused )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ClientCodeCallback_ToggleModelInShadow"></a>
### ClientCodeCallback_ToggleModelInShadow

```
void ClientCodeCallback_ToggleModelInShadow( bool inShadow )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_ToggleOutsourceCubemapSpheres"></a>
### ClientCodeCallback_ToggleOutsourceCubemapSpheres

```
void ClientCodeCallback_ToggleOutsourceCubemapSpheres( bool enableCubemapSpheres )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_ToggleOutsourceGladCard"></a>
### ClientCodeCallback_ToggleOutsourceGladCard

```
void ClientCodeCallback_ToggleOutsourceGladCard( bool showGladCard )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_TurretPanelChanged"></a>
### ClientCodeCallback_TurretPanelChanged

```
void ClientCodeCallback_TurretPanelChanged( entity turret )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_UIScriptResetComplete"></a>
### ClientCodeCallback_UIScriptResetComplete

```
void ClientCodeCallback_UIScriptResetComplete(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_UpdateMousePos"></a>
### ClientCodeCallback_UpdateMousePos

```
void ClientCodeCallback_UpdateMousePos( float posX, float posY, bool imGuiFocused )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_UpdateOutsourceBaseModel"></a>
### ClientCodeCallback_UpdateOutsourceBaseModel

```
void ClientCodeCallback_UpdateOutsourceBaseModel( bool enableBaseModel, bool sideBySide )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_UpdateOutsourceModel"></a>
### ClientCodeCallback_UpdateOutsourceModel

```
void ClientCodeCallback_UpdateOutsourceModel( int pickerProperty, int updatedValue )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ClientCodeCallback_UseConsumable"></a>
### ClientCodeCallback_UseConsumable

```
void ClientCodeCallback_UseConsumable( entity player, string consumableType )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_UseEntGainedFocus"></a>
### ClientCodeCallback_UseEntGainedFocus

```
void ClientCodeCallback_UseEntGainedFocus( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_UseEntLostFocus"></a>
### ClientCodeCallback_UseEntLostFocus

```
void ClientCodeCallback_UseEntLostFocus( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="ClientCodeCallback_VoicePackChanged"></a>
### ClientCodeCallback_VoicePackChanged

```
void ClientCodeCallback_VoicePackChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientCodeCallback_XPChanged"></a>
### ClientCodeCallback_XPChanged

```
void ClientCodeCallback_XPChanged( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ClientCodeCallbacks_Init"></a>
### ClientCodeCallbacks_Init

```
void ClientCodeCallbacks_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ClientPlayerClassChanged"></a>
### ClientPlayerClassChanged

```
void ClientPlayerClassChanged( entity player, newClass )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClIndicatorsHud_Init"></a>
### ClIndicatorsHud_Init

```
void ClIndicatorsHud_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_indicators_hud.gnut`

<a id="ClKillReplayFX_Init"></a>
### ClKillReplayFX_Init

```
void ClKillReplayFX_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_killreplay_fx.nut`

<a id="ClKillReplayFX_StopPreRespawnDuck"></a>
### ClKillReplayFX_StopPreRespawnDuck

```
void ClKillReplayFX_StopPreRespawnDuck(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_killreplay_fx.nut`

<a id="ClLiveAPI_Init"></a>
### ClLiveAPI_Init

```
void ClLiveAPI_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="CLLootFeed_Init"></a>
### CLLootFeed_Init

```
void CLLootFeed_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lootfeed_queue.nut`

<a id="ClMainHud_Init"></a>
### ClMainHud_Init

```
void ClMainHud_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="ClMainHud_PermanentRUIHidden"></a>
### ClMainHud_PermanentRUIHidden

```
bool ClMainHud_PermanentRUIHidden(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="ClMinimap_Init"></a>
### ClMinimap_Init

```
void ClMinimap_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="ClMinimap_Pre_Init"></a>
### ClMinimap_Pre_Init

```
void ClMinimap_Pre_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="CLMinimapAnnouncementQueue_Init"></a>
### CLMinimapAnnouncementQueue_Init

```
void CLMinimapAnnouncementQueue_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap_announcement_queue.nut`

<a id="ClObituary_Init"></a>
### ClObituary_Init

```
void ClObituary_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="ClPip_GetMaxConcurrentCaptures"></a>
### ClPip_GetMaxConcurrentCaptures

```
int ClPip_GetMaxConcurrentCaptures(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="ClPip_LevelInit"></a>
### ClPip_LevelInit

```
void ClPip_LevelInit(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="ClPip_SetMaxConcurrentCaptures"></a>
### ClPip_SetMaxConcurrentCaptures

```
void ClPip_SetMaxConcurrentCaptures( int newValue = 1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="ClPlayer_Init"></a>
### ClPlayer_Init

```
void ClPlayer_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ClRadialMenu_Init"></a>
### ClRadialMenu_Init

```
void ClRadialMenu_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_radial_menu.gnut`

<a id="ClRespawnselect_MP_Init"></a>
### ClRespawnselect_MP_Init

```
void ClRespawnselect_MP_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_respawnselect.gnut`

<a id="ClRingWarning_GetRui"></a>
### ClRingWarning_GetRui

```
var ClRingWarning_GetRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_ring_warning.gnut`

<a id="ClRingWarning_Init"></a>
### ClRingWarning_Init

```
void ClRingWarning_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_ring_warning.gnut`

<a id="ClRingWarning_RegisterRingWarningAsset"></a>
### ClRingWarning_RegisterRingWarningAsset

```
void ClRingWarning_RegisterRingWarningAsset( asset ringWarningAsset )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_ring_warning.gnut`

<a id="ClRingWarning_Update"></a>
### ClRingWarning_Update

```
void ClRingWarning_Update(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_ring_warning.gnut`

<a id="CLRuiBrowser_Disable"></a>
### CLRuiBrowser_Disable

```
void CLRuiBrowser_Disable(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_rui_browser.gnut`

<a id="CLRuiBrowser_Enable"></a>
### CLRuiBrowser_Enable

```
void CLRuiBrowser_Enable(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_rui_browser.gnut`

<a id="CLRuiBrowser_Init"></a>
### CLRuiBrowser_Init

```
void CLRuiBrowser_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_rui_browser.gnut`

<a id="CLRuiBrowser_Toggle"></a>
### CLRuiBrowser_Toggle

```
void CLRuiBrowser_Toggle(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_rui_browser.gnut`
- Entered from the client console as: script_client CLRuiBrowser_Toggle()

<a id="ClScoreboardMp_Init"></a>
### ClScoreboardMp_Init

```
void ClScoreboardMp_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="ClScreenfade_Init"></a>
### ClScreenfade_Init

```
void ClScreenfade_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="ClSpectatorModeAudio_Init"></a>
### ClSpectatorModeAudio_Init

```
void ClSpectatorModeAudio_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_spectator_mode_audio.gnut`

<a id="CLUtilityMenu_Init"></a>
### CLUtilityMenu_Init

```
void CLUtilityMenu_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="ClWaittillGameStateOrHigher"></a>
### ClWaittillGameStateOrHigher

```
void ClWaittillGameStateOrHigher( int state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="CLWarpinEffect"></a>
### CLWarpinEffect

```
void CLWarpinEffect( asset model, string animation, vector origin, vector angles, string sfx = "" )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CLWarpoutEffect"></a>
### CLWarpoutEffect

```
void CLWarpoutEffect( entity dropship )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ClWeaponStatus_GetWeaponHudRui"></a>
### ClWeaponStatus_GetWeaponHudRui

```
var ClWeaponStatus_GetWeaponHudRui( entity player, entity weapon = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ClWeaponStatus_Init"></a>
### ClWeaponStatus_Init

```
void ClWeaponStatus_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ClWeaponStatus_OverrideReloadHintText"></a>
### ClWeaponStatus_OverrideReloadHintText

```
void ClWeaponStatus_OverrideReloadHintText( string reloadText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ClWeaponStatus_RefreshWeaponInfo"></a>
### ClWeaponStatus_RefreshWeaponInfo

```
void ClWeaponStatus_RefreshWeaponInfo(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ClWeaponStatus_RefreshWeaponStatus"></a>
### ClWeaponStatus_RefreshWeaponStatus

```
void ClWeaponStatus_RefreshWeaponStatus( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ClWeaponStatus_ShouldShowAmmoSegments"></a>
### ClWeaponStatus_ShouldShowAmmoSegments

```
bool ClWeaponStatus_ShouldShowAmmoSegments( entity weapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ClWeaponStatus_UpdateAmmoSegmentsRui"></a>
### ClWeaponStatus_UpdateAmmoSegmentsRui

```
void ClWeaponStatus_UpdateAmmoSegmentsRui( var rui, entity weapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ClWeaponStatus_UpdateShowButtonHint"></a>
### ClWeaponStatus_UpdateShowButtonHint

```
void ClWeaponStatus_UpdateShowButtonHint(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="CodeCallback_ZiplineMount"></a>
### CodeCallback_ZiplineMount

```
void CodeCallback_ZiplineMount( entity player, entity zipline )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_zipline.gnut`

<a id="ColorCorrection_LerpWeight"></a>
### ColorCorrection_LerpWeight

```
void ColorCorrection_LerpWeight( int colorCorrection, float startWeight, float endWeight, float lerpTime = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="Create_DamageIndicatorHUD"></a>
### Create_DamageIndicatorHUD

```
void Create_DamageIndicatorHUD(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="Create_Display"></a>
### Create_Display

```
void Create_Display( entity panel )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_control_panel.nut`

<a id="CreateAnnouncementMessage"></a>
### CreateAnnouncementMessage

```
AnnouncementData CreateAnnouncementMessage( entity player, string messageText, string subText = "", vector titleColor = <1, 1, 1> )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="CreateAnnouncementMessageQuick"></a>
### CreateAnnouncementMessageQuick

```
AnnouncementData CreateAnnouncementMessageQuick( entity player, string messageText, string subText = "", vector titleColor = <1, 1, 1>, asset icon = $"" )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="CreateCallback_Dropship"></a>
### CreateCallback_Dropship

```
void CreateCallback_Dropship( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_goblin_dropship.gnut`

<a id="CreateCallback_Panel"></a>
### CreateCallback_Panel

```
void CreateCallback_Panel( entity panel )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_control_panel.nut`

<a id="CreateCockpitPostFXRui"></a>
### CreateCockpitPostFXRui

```
var CreateCockpitPostFXRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreateCockpitRui"></a>
### CreateCockpitRui

```
var CreateCockpitRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreateFirstPersonDataKnife"></a>
### CreateFirstPersonDataKnife

```
void CreateFirstPersonDataKnife( entity panel )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_data_knife.gnut`

<a id="CreateFullscreenPostFXRui"></a>
### CreateFullscreenPostFXRui

```
var CreateFullscreenPostFXRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreateFullscreenRui"></a>
### CreateFullscreenRui

```
var CreateFullscreenRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreateMinimapRui"></a>
### CreateMinimapRui

```
var CreateMinimapRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="CreateOrientedTopology"></a>
### CreateOrientedTopology

```
var CreateOrientedTopology( vector org, vector ang, float width, float height )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreatePermanentCockpitPostFXRui"></a>
### CreatePermanentCockpitPostFXRui

```
var CreatePermanentCockpitPostFXRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreatePermanentCockpitRui"></a>
### CreatePermanentCockpitRui

```
var CreatePermanentCockpitRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreatePropDynamic"></a>
### CreatePropDynamic

```
entity CreatePropDynamic( asset model, vector origin = <0,0,0>, vector angles = <0,0,0> )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`; differs between VMs

<a id="CreateRUITopology_Worldspace"></a>
### CreateRUITopology_Worldspace

```
var CreateRUITopology_Worldspace( vector org, vector ang, float width, float height )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreateScoreRUI"></a>
### CreateScoreRUI

```
void CreateScoreRUI(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="CreateScriptRef"></a>
### CreateScriptRef

```
entity CreateScriptRef( vector origin = <0,0,0>, vector angles = <0,0,0> )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`; differs between VMs

<a id="CreateThirdPersonDataKnife"></a>
### CreateThirdPersonDataKnife

```
void CreateThirdPersonDataKnife( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_data_knife.gnut`

<a id="CreateTrainingHitDot"></a>
### CreateTrainingHitDot

```
void CreateTrainingHitDot( vector pos, entity hitEnt, bool isCritical, bool isMiss )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hit_markers.nut`

<a id="CreateTransientCockpitRui"></a>
### CreateTransientCockpitRui

```
var CreateTransientCockpitRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreateTransientFullscreenRui"></a>
### CreateTransientFullscreenRui

```
var CreateTransientFullscreenRui( asset ruiAsset, int sortKey = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="CreateWorldCrawlerCamera"></a>
### CreateWorldCrawlerCamera

```
void CreateWorldCrawlerCamera(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_camera.nut`

<a id="CustomUsePrompt_ClearForAny"></a>
### CustomUsePrompt_ClearForAny

```
void CustomUsePrompt_ClearForAny(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_ClearForEntity"></a>
### CustomUsePrompt_ClearForEntity

```
void CustomUsePrompt_ClearForEntity( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_Hide"></a>
### CustomUsePrompt_Hide

```
void CustomUsePrompt_Hide(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_SetAdditionalText"></a>
### CustomUsePrompt_SetAdditionalText

```
void CustomUsePrompt_SetAdditionalText( string text )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_SetHintImage"></a>
### CustomUsePrompt_SetHintImage

```
void CustomUsePrompt_SetHintImage( asset image )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_SetLastUsedTime"></a>
### CustomUsePrompt_SetLastUsedTime

```
void CustomUsePrompt_SetLastUsedTime( float time )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_SetLineColor"></a>
### CustomUsePrompt_SetLineColor

```
void CustomUsePrompt_SetLineColor( vector color )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_SetPinOffsets"></a>
### CustomUsePrompt_SetPinOffsets

```
void CustomUsePrompt_SetPinOffsets( float offsetX, float offsetY, float compactOffsetX, float compactOffsetY )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_SetShouldCenterImage"></a>
### CustomUsePrompt_SetShouldCenterImage

```
void CustomUsePrompt_SetShouldCenterImage( bool val )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_SetSourcePos"></a>
### CustomUsePrompt_SetSourcePos

```
void CustomUsePrompt_SetSourcePos( vector pos )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_SetText"></a>
### CustomUsePrompt_SetText

```
void CustomUsePrompt_SetText( string text )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_Show"></a>
### CustomUsePrompt_Show

```
void CustomUsePrompt_Show( entity focusedEnt )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="CustomUsePrompt_ShowSourcePos"></a>
### CustomUsePrompt_ShowSourcePos

```
void CustomUsePrompt_ShowSourcePos( bool shouldShow )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_custom_use_prompt.gnut`

<a id="DamageFlyout"></a>
### DamageFlyout

```
void DamageFlyout( float damageAmount, vector damagePosition, entity victim, int hitType, int damageFlags = 0, int damageType = 0, entity weapon = null, string extraText = "" )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="DamageHealthBar_GetLosHideDelay"></a>
### DamageHealthBar_GetLosHideDelay

```
float DamageHealthBar_GetLosHideDelay(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_healthbar.gnut`

<a id="DamageHealthBar_IsTargetInSight"></a>
### DamageHealthBar_IsTargetInSight

```
bool DamageHealthBar_IsTargetInSight( entity looker, entity target )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_healthbar.gnut`

<a id="DataKnifePopsOpen"></a>
### DataKnifePopsOpen

```
void DataKnifePopsOpen( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_data_knife.gnut`

<a id="DeathScreen_ClearIsPlayerWaitingForRespawnFunc"></a>
### DeathScreen_ClearIsPlayerWaitingForRespawnFunc

```
void DeathScreen_ClearIsPlayerWaitingForRespawnFunc(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_GetCurrentTabIndex"></a>
### DeathScreen_GetCurrentTabIndex

```
int DeathScreen_GetCurrentTabIndex(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_IsDataUpdated"></a>
### DeathScreen_IsDataUpdated

```
bool DeathScreen_IsDataUpdated(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_OnKillReplayShow"></a>
### DeathScreen_OnKillReplayShow

```
void DeathScreen_OnKillReplayShow( var headerElem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_OnSquadShow"></a>
### DeathScreen_OnSquadShow

```
void DeathScreen_OnSquadShow( var headerElem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_RespawnStatusChanged"></a>
### DeathScreen_RespawnStatusChanged

```
void DeathScreen_RespawnStatusChanged( entity player, int new )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_SetDataRuiAssetForGamemode"></a>
### DeathScreen_SetDataRuiAssetForGamemode

```
void DeathScreen_SetDataRuiAssetForGamemode( asset rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_SetIsPlayerWaitingForRespawnFunc"></a>
### DeathScreen_SetIsPlayerWaitingForRespawnFunc

```
void DeathScreen_SetIsPlayerWaitingForRespawnFunc( bool functionref( entity ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_SetModeSpecificRuiUpdateFunc"></a>
### DeathScreen_SetModeSpecificRuiUpdateFunc

```
void DeathScreen_SetModeSpecificRuiUpdateFunc( void functionref( var ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_SetSkipDeathRecapAnimation"></a>
### DeathScreen_SetSkipDeathRecapAnimation

```
void DeathScreen_SetSkipDeathRecapAnimation( bool skip )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_SpectatorTargetChanged"></a>
### DeathScreen_SpectatorTargetChanged

```
void DeathScreen_SpectatorTargetChanged( entity player, entity previousTarget, entity currentTarget )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_StartPlayerIsAlivePulse"></a>
### DeathScreen_StartPlayerIsAlivePulse

```
void DeathScreen_StartPlayerIsAlivePulse(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreen_UpdateRespawnTime"></a>
### DeathScreen_UpdateRespawnTime

```
void DeathScreen_UpdateRespawnTime( float startTime = -1, float endTime = -1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreenCreateNonMenuBlackBars"></a>
### DeathScreenCreateNonMenuBlackBars

```
void DeathScreenCreateNonMenuBlackBars(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreenSetBannerEnabled"></a>
### DeathScreenSetBannerEnabled

```
void DeathScreenSetBannerEnabled( bool isEnabled )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreenSummaryShouldFadeIn"></a>
### DeathScreenSummaryShouldFadeIn

```
bool DeathScreenSummaryShouldFadeIn(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DeathScreenUpdate"></a>
### DeathScreenUpdate

```
void DeathScreenUpdate(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DEFAULT_TEXTCHAT_VERTICAL_OFFSET"></a>
### DEFAULT_TEXTCHAT_VERTICAL_OFFSET

```
const int DEFAULT_TEXTCHAT_VERTICAL_OFFSET = -512
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="DemoMoments_OnDeath"></a>
### DemoMoments_OnDeath

```
void DemoMoments_OnDeath( string attackerName, string victimName, int damageSourceId, int obitFlags )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_moments.gnut`

<a id="DemoOverlay_Back"></a>
### DemoOverlay_Back

```
void DemoOverlay_Back(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_overlay.gnut`

<a id="DemoOverlay_Click"></a>
### DemoOverlay_Click

```
void DemoOverlay_Click( float x, float y )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_overlay.gnut`
- Presses from the mouse layer, in 1920x1080 space.

<a id="DemoOverlay_Drag"></a>
### DemoOverlay_Drag

```
void DemoOverlay_Drag( float x, float y )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_overlay.gnut`
- The held pointer moved: sliders and the timeline follow it.

<a id="DemoOverlay_Init"></a>
### DemoOverlay_Init

```
void DemoOverlay_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_overlay.gnut`

<a id="DemoOverlay_Key"></a>
### DemoOverlay_Key

```
void DemoOverlay_Key( int key, bool shift )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_overlay.gnut`
- Keys forwarded by the mouse layer, which owns input while it is open.

<a id="DemoOverlay_Release"></a>
### DemoOverlay_Release

```
void DemoOverlay_Release( float x, float y )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_overlay.gnut`

<a id="DemoOverlay_Start"></a>
### DemoOverlay_Start

```
void DemoOverlay_Start(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_overlay.gnut`

<a id="DestroyCallback_PanelTarget"></a>
### DestroyCallback_PanelTarget

```
void DestroyCallback_PanelTarget( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_control_panel.nut`

<a id="Dev_BuildTextInfoPanel"></a>
### Dev_BuildTextInfoPanel

```
void Dev_BuildTextInfoPanel( bool isTitleString, int char )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="DEV_Chroma_ForceBackground"></a>
### DEV_Chroma_ForceBackground

```
void DEV_Chroma_ForceBackground( string bg )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_chroma.gnut`

<a id="Dev_CreateTextInfoPanel"></a>
### Dev_CreateTextInfoPanel

```
void Dev_CreateTextInfoPanel( vector org, vector ang, bool showPin, float textScale )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="Dev_CreateTextInfoPanelWithID"></a>
### Dev_CreateTextInfoPanelWithID

```
void Dev_CreateTextInfoPanelWithID( vector org, vector ang, bool showPin, float textScale, int panelID )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="DEV_DamageFlyout"></a>
### DEV_DamageFlyout

```
void DEV_DamageFlyout( entity victim )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="DEV_DebugHudStatusThread"></a>
### DEV_DebugHudStatusThread

```
void DEV_DebugHudStatusThread(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="Dev_DestroyTextInfoPanelWithID"></a>
### Dev_DestroyTextInfoPanelWithID

```
void Dev_DestroyTextInfoPanelWithID( int panelID )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="DEV_HidePermanentHud"></a>
### DEV_HidePermanentHud

```
void DEV_HidePermanentHud(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="DEV_SendCheatsStateToUI"></a>
### DEV_SendCheatsStateToUI

```
void DEV_SendCheatsStateToUI(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_devmenu_cheats.nut`
- Legacy alias name (scripts_old menu_dev).

<a id="DEV_SendDevMenuStateToUI"></a>
### DEV_SendDevMenuStateToUI

```
void DEV_SendDevMenuStateToUI(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_devmenu_cheats.nut`

<a id="DEV_ShowAutoPlayer_Output"></a>
### DEV_ShowAutoPlayer_Output

```
void DEV_ShowAutoPlayer_Output( int autoplayerId = -1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_autoplayer_output.nut`

<a id="DEV_ShowPermanentHud"></a>
### DEV_ShowPermanentHud

```
void DEV_ShowPermanentHud(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="DevHud_ClientSet"></a>
### DevHud_ClientSet

```
void DevHud_ClientSet( bool hidden )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_devmenu_cheats.nut`

<a id="DisplaySpectatorCardSidePane"></a>
### DisplaySpectatorCardSidePane

```
void DisplaySpectatorCardSidePane( int situation, int playerEHI, asset icon = $"", string titleText = "", vector offset = < 0, 0, 0 >, bool showUpgradesToggle = true, float scale = 1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="DONOTUSE_HudNotificationQueue_AllowClearItemsOnQueue"></a>
### DONOTUSE_HudNotificationQueue_AllowClearItemsOnQueue

```
void DONOTUSE_HudNotificationQueue_AllowClearItemsOnQueue( int queueId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="eHopupPopupSlot"></a>
### eHopupPopupSlot

```
enum eHopupPopupSlot
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

```
HOPUP_PRIMARY
HOPUP_SECONDARY
PASSIVE
```

<a id="eHudBuffQueuePriority"></a>
### eHudBuffQueuePriority

```
enum eHudBuffQueuePriority
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_hud_buff_queue.nut`

```
TRIVIAL = 0
LOW = 10
MEDIUM = 25
HIGH = 50
CRITICAL = 100
MAX = 150
```

<a id="eHudNotificationQueueBacklogPreservationStyle"></a>
### eHudNotificationQueueBacklogPreservationStyle

```
enum eHudNotificationQueueBacklogPreservationStyle
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

```
FIRST_IN
LAST_IN
PRIORITY
```

<a id="eHudNotificationQueuePriority"></a>
### eHudNotificationQueuePriority

```
enum eHudNotificationQueuePriority
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

```
TRIVIAL = 0
LOW = 10
MEDIUM = 25
HIGH = 50
CRITICAL = 100
MAX = 150
```

<a id="eHudNotificationQueueStackDirection"></a>
### eHudNotificationQueueStackDirection

```
enum eHudNotificationQueueStackDirection
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

```
NONE
TOP_TO_BOTTOM
BOTTOM_TO_TOP
LEFT_TO_RIGHT
RIGHT_TO_LEFT
```

<a id="eMapState"></a>
### eMapState

```
enum eMapState
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_minimap.gnut`

```
Default
Default_16by10
PregamePOIPreview
_count_
```

<a id="EmpScreenFXRefreshAndMangage_Thread"></a>
### EmpScreenFXRefreshAndMangage_Thread

```
void EmpScreenFXRefreshAndMangage_Thread( entity player, int drivingStatusEffect, int secondaryStatusEffect, asset imageToUse, string signalToForceEnd )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="EnableDeathScreenTab"></a>
### EnableDeathScreenTab

```
void EnableDeathScreenTab( int tabIndex, bool enable )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="EndorsementAnnouncement_OnLevelUp"></a>
### EndorsementAnnouncement_OnLevelUp

```
void EndorsementAnnouncement_OnLevelUp(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_endorsement_announcement_queue.nut`

<a id="EndorsementAnnouncement_QueueItem"></a>
### EndorsementAnnouncement_QueueItem

```
void EndorsementAnnouncement_QueueItem( entity player, int endorsementID, bool isLocalPlayer = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_endorsement_announcement_queue.nut`

<a id="EntityInPlayerFOV"></a>
### EntityInPlayerFOV

```
bool EntityInPlayerFOV( entity player, entity target, float fovScale = 1.3 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ePersistenceContext"></a>
### ePersistenceContext

```
enum ePersistenceContext
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

```
INVALID = -1
PLAYER
GLOBAL = 100
```

<a id="ePlayerStatusType"></a>
### ePlayerStatusType

```
enum ePlayerStatusType
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_gamestate.gnut`

```
PTS_TYPE_NONE
PTS_TYPE_DEAD
PTS_TYPE_DEAD_PILOT_TITAN
PTS_TYPE_DEAD_READY
PTS_TYPE_PILOT
PTS_TYPE_READY
PTS_TYPE_PILOT_TITAN
PTS_TYPE_EVAC
PTS_TYPE_ION
PTS_TYPE_SCORCH
PTS_TYPE_RONIN
PTS_TYPE_TONE
PTS_TYPE_LEGION
PTS_TYPE_NORTHSTAR
PTS_TYPE_VANGUARD
PTS_TYPE_WAVE_READY
PTS_TYPE_WAVE_NOT_READY
PTS_TYPE_COUNT
```

<a id="ePopupType"></a>
### ePopupType

```
enum ePopupType
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

```
HOPUP
PASSIVE
```

<a id="eRuiBrowserKind"></a>
### eRuiBrowserKind

```
enum eRuiBrowserKind
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_rui_browser.gnut`

```
ANNOUNCEMENT
QUEUE
DIRECT
```

<a id="eScoreEventMessageType"></a>
### eScoreEventMessageType

```
enum eScoreEventMessageType
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/rui/cl_hud.gnut`

```
DEFAULT
SPECIAL
```

<a id="eUltimateState"></a>
### eUltimateState

```
enum eUltimateState
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

```
CHARGING
READY
ACTIVE
```

<a id="FS_HealthBar_Init"></a>
### FS_HealthBar_Init

```
void FS_HealthBar_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fs_healthbar.gnut`

<a id="FS_HealthBar_SetEnabled"></a>
### FS_HealthBar_SetEnabled

```
void FS_HealthBar_SetEnabled( bool enabled )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fs_healthbar.gnut`

<a id="Fullmap_AddCallback_OnFullmapCreated"></a>
### Fullmap_AddCallback_OnFullmapCreated

```
void Fullmap_AddCallback_OnFullmapCreated( void functionref( var ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Fullmap_AddCallback_OnMapLegendCreated"></a>
### Fullmap_AddCallback_OnMapLegendCreated

```
void Fullmap_AddCallback_OnMapLegendCreated( void functionref( var ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Fullmap_AddCallback_UpdateTracking"></a>
### Fullmap_AddCallback_UpdateTracking

```
void Fullmap_AddCallback_UpdateTracking( void functionref( var ) func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="FullMap_AddCarePackageInsightIconAtPos"></a>
### FullMap_AddCarePackageInsightIconAtPos

```
var FullMap_AddCarePackageInsightIconAtPos( vector position, vector angles, asset icon, float scale, vector iconColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="FullMap_AddEnemyLocation"></a>
### FullMap_AddEnemyLocation

```
var FullMap_AddEnemyLocation( entity enemy, asset enemyIconOverride = $"", float sizeOverride = -1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_AddHuntPreyLocation"></a>
### FullMap_AddHuntPreyLocation

```
var FullMap_AddHuntPreyLocation( entity enemy )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_AddIconAtPos"></a>
### FullMap_AddIconAtPos

```
var FullMap_AddIconAtPos( vector position, vector angles, asset icon, float scale, vector iconColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_AddRui"></a>
### Fullmap_AddRui

```
void Fullmap_AddRui( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="FullMap_AddRuiAtPos"></a>
### FullMap_AddRuiAtPos

```
var FullMap_AddRuiAtPos( vector position, vector angles, asset ruiAsset, float scale, vector iconColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_AddTintableRui"></a>
### Fullmap_AddTintableRui

```
void Fullmap_AddTintableRui( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Fullmap_ClearInputContext"></a>
### Fullmap_ClearInputContext

```
void Fullmap_ClearInputContext(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_ClearInWorldMinimaps"></a>
### Fullmap_ClearInWorldMinimaps

```
void Fullmap_ClearInWorldMinimaps(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_CommonAdd"></a>
### FullMap_CommonAdd

```
var FullMap_CommonAdd( asset ruiAsset, int zOrder = 50 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_CommonTrackEntOrigin"></a>
### FullMap_CommonTrackEntOrigin

```
void FullMap_CommonTrackEntOrigin( var rui, entity ent, bool doTrackAngles )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_ConvertNormalizedPosToWorldPos"></a>
### FullMap_ConvertNormalizedPosToWorldPos

```
vector FullMap_ConvertNormalizedPosToWorldPos( vector normalizedPos, float zoomFactor = 1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_GetMapNormalizedAimCoordinate"></a>
### FullMap_GetMapNormalizedAimCoordinate

```
vector FullMap_GetMapNormalizedAimCoordinate(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_GetMapTopo"></a>
### Fullmap_GetMapTopo

```
var Fullmap_GetMapTopo(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_GetNormalizeWorldPos"></a>
### FullMap_GetNormalizeWorldPos

```
vector FullMap_GetNormalizeWorldPos( vector pos, float zoomFactor = 1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_GetZoomFactor"></a>
### Fullmap_GetZoomFactor

```
float Fullmap_GetZoomFactor(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_GetZoomPos"></a>
### Fullmap_GetZoomPos

```
vector Fullmap_GetZoomPos(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_HandleKeyInput"></a>
### Fullmap_HandleKeyInput

```
bool Fullmap_HandleKeyInput( int key )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_HandleMoveInput"></a>
### Fullmap_HandleMoveInput

```
bool Fullmap_HandleMoveInput( float x, float y )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_HandleViewInput"></a>
### Fullmap_HandleViewInput

```
bool Fullmap_HandleViewInput( float x, float y )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_HideMapRui"></a>
### FullMap_HideMapRui

```
void FullMap_HideMapRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_IsVisible"></a>
### Fullmap_IsVisible

```
bool Fullmap_IsVisible(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="FullMap_PingEntity"></a>
### FullMap_PingEntity

```
var FullMap_PingEntity( entity ent, float radius, vector color, float pulseDuration, float lifeTime = -1, bool reverse = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_PingLocation"></a>
### FullMap_PingLocation

```
var FullMap_PingLocation( asset icon, vector origin, float radius, vector color, float pulseDuration, float lifeTime = -1, bool reverse = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_PlayCryptoPulseSequence"></a>
### FullMap_PlayCryptoPulseSequence

```
void FullMap_PlayCryptoPulseSequence( vector pulseOrigin, bool tintMap, float tintDuration, float rangeOverride = -1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_RemoveRui"></a>
### Fullmap_RemoveRui

```
void Fullmap_RemoveRui( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="FullMap_ResetZoomState"></a>
### FullMap_ResetZoomState

```
void FullMap_ResetZoomState(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_SetDeathFieldRadius"></a>
### FullMap_SetDeathFieldRadius

```
void FullMap_SetDeathFieldRadius( float radius )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_SetPlayerColorOverride"></a>
### FullMap_SetPlayerColorOverride

```
void FullMap_SetPlayerColorOverride( entity player, vector color )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_SetTintParams"></a>
### Fullmap_SetTintParams

```
void Fullmap_SetTintParams( float startTime, float tintDuration, vector tintColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Fullmap_SetupScoreboard"></a>
### Fullmap_SetupScoreboard

```
void Fullmap_SetupScoreboard(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_SetVisible"></a>
### Fullmap_SetVisible

```
void Fullmap_SetVisible( bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Fullmap_SetVisible_MapOnly"></a>
### Fullmap_SetVisible_MapOnly

```
void Fullmap_SetVisible_MapOnly( bool state, int mapState = eMapState.Default )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="FullMap_ShowMapRui"></a>
### FullMap_ShowMapRui

```
void FullMap_ShowMapRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Fullmap_ToggleChallengeRuis"></a>
### Fullmap_ToggleChallengeRuis

```
void Fullmap_ToggleChallengeRuis( bool isVisible )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Fullmap_ToggleInteractivity"></a>
### Fullmap_ToggleInteractivity

```
void Fullmap_ToggleInteractivity( bool toogle = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_UpdateAimPos"></a>
### FullMap_UpdateAimPos

```
void FullMap_UpdateAimPos(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullMap_UpdateTopologies"></a>
### FullMap_UpdateTopologies

```
void FullMap_UpdateTopologies( int mapState = eMapState.Default )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="FullmapChallengeCategoryLeft"></a>
### FullmapChallengeCategoryLeft

```
void FullmapChallengeCategoryLeft( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="FullmapChallengeCategoryRight"></a>
### FullmapChallengeCategoryRight

```
void FullmapChallengeCategoryRight( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GameState_UpdateRuiRoundEndGameTime"></a>
### GameState_UpdateRuiRoundEndGameTime

```
void GameState_UpdateRuiRoundEndGameTime( var rui, string argName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="GenericFullmapSetupStruct"></a>
### GenericFullmapSetupStruct

```
struct GenericFullmapSetupStruct
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_fullmap.gnut`

```
asset ruiAsset = FULLMAP_OBJECT_RUI
asset defaultIcon
asset clampedIcon
vector iconScale = <1,1,0>
vector iconColor = <1,1,1>
bool friendlyOnly = true
bool hudMapOnly = false
void functionref( var, entity ) setupFunc
```

<a id="GetAmmoStatusHintRui"></a>
### GetAmmoStatusHintRui

```
var GetAmmoStatusHintRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="GetAttackerDisplayNamesDamageSourceId"></a>
### GetAttackerDisplayNamesDamageSourceId

```
string GetAttackerDisplayNamesDamageSourceId( int damageSourceId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GetAttackerDisplayNamesFromClassname"></a>
### GetAttackerDisplayNamesFromClassname

```
AttackerDisplayNameStruct GetAttackerDisplayNamesFromClassname( entity ent, bool isAttacker = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GetBleedoutEndTime"></a>
### GetBleedoutEndTime

```
float GetBleedoutEndTime( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="GetClientEntArray"></a>
### GetClientEntArray

```
array<entity> GetClientEntArray( string classname, string nameMask )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_deprecated.gnut`

<a id="GetComputerName"></a>
### GetComputerName

```
string GetComputerName( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GetConsoleName"></a>
### GetConsoleName

```
string GetConsoleName(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GetCurrentScreenFadeAsset"></a>
### GetCurrentScreenFadeAsset

```
asset GetCurrentScreenFadeAsset(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="GetExtraAbility0Rui"></a>
### GetExtraAbility0Rui

```
var GetExtraAbility0Rui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="GetFovScalar"></a>
### GetFovScalar

```
float GetFovScalar( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GetFullmapGameStateAsset"></a>
### GetFullmapGameStateAsset

```
asset GetFullmapGameStateAsset(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="GetFullmapGamestateRui"></a>
### GetFullmapGamestateRui

```
var GetFullmapGamestateRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GetFullmapLegendRui"></a>
### GetFullmapLegendRui

```
var GetFullmapLegendRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GetFullmapMaxZoomScale"></a>
### GetFullmapMaxZoomScale

```
float GetFullmapMaxZoomScale(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="GetHackStartTime"></a>
### GetHackStartTime

```
float GetHackStartTime( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="GetHideCrosshairHitIndicatorOverride"></a>
### GetHideCrosshairHitIndicatorOverride

```
bool GetHideCrosshairHitIndicatorOverride(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="GetHudDefaultVisibility"></a>
### GetHudDefaultVisibility

```
bool GetHudDefaultVisibility(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="GetHudStatus"></a>
### GetHudStatus

```
HudVisibilityStatus GetHudStatus( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="GetLastSelectedPrimaryWeapon"></a>
### GetLastSelectedPrimaryWeapon

```
entity GetLastSelectedPrimaryWeapon(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="GetLocalPlayerFromSoul"></a>
### GetLocalPlayerFromSoul

```
entity GetLocalPlayerFromSoul( entity soul )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_deprecated.gnut`

<a id="GetMinimapBackgroundTileImage"></a>
### GetMinimapBackgroundTileImage

```
asset GetMinimapBackgroundTileImage(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GetMinimapBaseRui"></a>
### GetMinimapBaseRui

```
var GetMinimapBaseRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GetMinimapCoordsRui"></a>
### GetMinimapCoordsRui

```
var GetMinimapCoordsRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GetMinimapFrameRui"></a>
### GetMinimapFrameRui

```
var GetMinimapFrameRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GetMinimapYouRui"></a>
### GetMinimapYouRui

```
var GetMinimapYouRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GetNextRespawnTime"></a>
### GetNextRespawnTime

```
float GetNextRespawnTime( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GetPlayerProfileInfo"></a>
### GetPlayerProfileInfo

```
PlayerInfo GetPlayerProfileInfo( EHI playerEHI )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="GetRecapPlayerEHIArray"></a>
### GetRecapPlayerEHIArray

```
array<int> GetRecapPlayerEHIArray( EncodedEHandle playerEHandle )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="GetRefPosition"></a>
### GetRefPosition

```
table GetRefPosition( entity reference )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_anim.gnut`

<a id="GetReviveEndTime"></a>
### GetReviveEndTime

```
float GetReviveEndTime( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="GetRingWarningAsset"></a>
### GetRingWarningAsset

```
asset GetRingWarningAsset(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_ring_warning.gnut`

<a id="GetScreenSpace"></a>
### GetScreenSpace

```
float[2] GetScreenSpace( vector origin )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="GetScreenSpaceData"></a>
### GetScreenSpaceData

```
ScreenSpaceData GetScreenSpaceData( entity player, vector position )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GetScriptTime"></a>
### GetScriptTime

```
float GetScriptTime(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="GetShieldEffectCurrentColor"></a>
### GetShieldEffectCurrentColor

```
vector GetShieldEffectCurrentColor( float shieldHealthFrac )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="GetSpecialSummaryTab"></a>
### GetSpecialSummaryTab

```
int GetSpecialSummaryTab(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="GetSquadmateEHIFromUID"></a>
### GetSquadmateEHIFromUID

```
EHI GetSquadmateEHIFromUID( string uid )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="GetTacticalRui"></a>
### GetTacticalRui

```
var GetTacticalRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="GetTeammateAtIndex"></a>
### GetTeammateAtIndex

```
PlayerInfo ornull GetTeammateAtIndex( int teamMemberIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="GetTopCompetitor"></a>
### GetTopCompetitor

```
entity GetTopCompetitor( int team )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="GetTopCompetitorName"></a>
### GetTopCompetitorName

```
string GetTopCompetitorName( int team )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="GetTopCompetitorTeam"></a>
### GetTopCompetitorTeam

```
int GetTopCompetitorTeam( int team )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="GetUltimateRui"></a>
### GetUltimateRui

```
var GetUltimateRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="GetUltimateWeaponState"></a>
### GetUltimateWeaponState

```
int GetUltimateWeaponState(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="GetUnitFramesRui"></a>
### GetUnitFramesRui

```
array<var> GetUnitFramesRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="GetWeaponRui"></a>
### GetWeaponRui

```
var GetWeaponRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="GfxDesaturateOff"></a>
### GfxDesaturateOff

```
void GfxDesaturateOff(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GfxDesaturateOn"></a>
### GfxDesaturateOn

```
void GfxDesaturateOn(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="GrenadeArrowThink"></a>
### GrenadeArrowThink

```
void GrenadeArrowThink( entity player, entity grenade, float damageRadius, float startDelay, bool requireLos, int visibilityType = eThreatIndicatorVisibility.INDICATOR_SHOW_TO_ALL, vector visualOffset = <0,0,0>, bool grenadeControlsVisibility = false, int requiredPlayerState = eThreatIndicatorPlayerState.INDICATOR_PLAYER_ANY, bool functionref( entity attacker, entity victim ) visibilityCheck = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="HasCallback_AddOnSpectatorTargetChanged"></a>
### HasCallback_AddOnSpectatorTargetChanged

```
bool HasCallback_AddOnSpectatorTargetChanged( void functionref( entity spectatingPlayer, entity prevSpectatorTarget, entity newSpectatorTarget ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="HasCallback_GameStateEnter"></a>
### HasCallback_GameStateEnter

```
bool HasCallback_GameStateEnter( int gameState, void functionref() callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="HasCallback_OnFindFullMapAimEntity"></a>
### HasCallback_OnFindFullMapAimEntity

```
bool HasCallback_OnFindFullMapAimEntity( entity functionref( vector, float ) targetCallback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="HasWaitingGameStateArtHud"></a>
### HasWaitingGameStateArtHud

```
bool HasWaitingGameStateArtHud(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="HideEventNotification"></a>
### HideEventNotification

```
void HideEventNotification(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_event_notification.gnut`

<a id="HideFriendlyIndicatorAndCrosshairNames"></a>
### HideFriendlyIndicatorAndCrosshairNames

```
void HideFriendlyIndicatorAndCrosshairNames(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="HideFullmap"></a>
### HideFullmap

```
void HideFullmap(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="HideNotificationInABit"></a>
### HideNotificationInABit

```
void HideNotificationInABit( var notificationBox, float delay )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="HideScoreboardOrMap_Teams"></a>
### HideScoreboardOrMap_Teams

```
void HideScoreboardOrMap_Teams(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="HideScriptHUD"></a>
### HideScriptHUD

```
void HideScriptHUD( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="HITBEEP_HEADSHOT_ALIENFLESH"></a>
### HITBEEP_HEADSHOT_ALIENFLESH

```
const string HITBEEP_HEADSHOT_ALIENFLESH = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_HEADSHOT_ANDROID"></a>
### HITBEEP_HEADSHOT_ANDROID

```
const string HITBEEP_HEADSHOT_ANDROID = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_HEADSHOT_HUMAN"></a>
### HITBEEP_HEADSHOT_HUMAN

```
const string HITBEEP_HEADSHOT_HUMAN = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_HEADSHOT_KILL_ALIENFLESH"></a>
### HITBEEP_HEADSHOT_KILL_ALIENFLESH

```
const string HITBEEP_HEADSHOT_KILL_ALIENFLESH = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_HEADSHOT_KILL_ANDROID"></a>
### HITBEEP_HEADSHOT_KILL_ANDROID

```
const string HITBEEP_HEADSHOT_KILL_ANDROID = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_HEADSHOT_KILL_HUMAN"></a>
### HITBEEP_HEADSHOT_KILL_HUMAN

```
const string HITBEEP_HEADSHOT_KILL_HUMAN = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_OVERSHIELD"></a>
### HITBEEP_OVERSHIELD

```
const string HITBEEP_OVERSHIELD = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_RAPID_HEADSHOT_ALIENFLESH"></a>
### HITBEEP_RAPID_HEADSHOT_ALIENFLESH

```
const string HITBEEP_RAPID_HEADSHOT_ALIENFLESH = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_RAPID_HEADSHOT_ANDROID"></a>
### HITBEEP_RAPID_HEADSHOT_ANDROID

```
const string HITBEEP_RAPID_HEADSHOT_ANDROID = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HITBEEP_RAPID_HEADSHOT_HUMAN"></a>
### HITBEEP_RAPID_HEADSHOT_HUMAN

```
const string HITBEEP_RAPID_HEADSHOT_HUMAN = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_player.gnut`

<a id="HOPUP_POPUP_HOLD_TIME"></a>
### HOPUP_POPUP_HOLD_TIME

```
const float HOPUP_POPUP_HOLD_TIME = 3.0
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HOPUP_POPUP_OUTRO_TIME"></a>
### HOPUP_POPUP_OUTRO_TIME

```
const float HOPUP_POPUP_OUTRO_TIME = 0.45
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HopupPopupQueue_Init"></a>
### HopupPopupQueue_Init

```
void HopupPopupQueue_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HopupPopupQueue_SetDormantHopupNotif"></a>
### HopupPopupQueue_SetDormantHopupNotif

```
void HopupPopupQueue_SetDormantHopupNotif( bool value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HopupPopupQueue_SetDormantHopupProgress"></a>
### HopupPopupQueue_SetDormantHopupProgress

```
void HopupPopupQueue_SetDormantHopupProgress( bool value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HopupPopupQueue_SetShowChargeBar"></a>
### HopupPopupQueue_SetShowChargeBar

```
void HopupPopupQueue_SetShowChargeBar( bool value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HopupPopupQueue_SetSlingVerticalOffset"></a>
### HopupPopupQueue_SetSlingVerticalOffset

```
void HopupPopupQueue_SetSlingVerticalOffset( bool value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HopupPopupQueue_SetSpectating"></a>
### HopupPopupQueue_SetSpectating

```
void HopupPopupQueue_SetSpectating( bool value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HopupPopupQueue_ShowPopup"></a>
### HopupPopupQueue_ShowPopup

```
void HopupPopupQueue_ShowPopup( PopupData data )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

<a id="HudBuffQueue_QueueBuff"></a>
### HudBuffQueue_QueueBuff

```
void HudBuffQueue_QueueBuff( string id, var rui, int priority )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_buff_queue.nut`

<a id="HudBuffQueue_RemoveBuff"></a>
### HudBuffQueue_RemoveBuff

```
void HudBuffQueue_RemoveBuff( string id )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_buff_queue.nut`

<a id="HudElem_SetRuiArg"></a>
### HudElem_SetRuiArg

```
void HudElem_SetRuiArg( var elem, string argName, var argVal, int ruiArgType = -1 )
```
- kind script; VM CLIENT, UI; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="HudNotificationQueue_AddQueueBlocker"></a>
### HudNotificationQueue_AddQueueBlocker

```
void HudNotificationQueue_AddQueueBlocker( int queueId, QueueBlockerFunc queueBlocker )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_Configure"></a>
### HudNotificationQueue_Configure

```
void HudNotificationQueue_Configure( int queueId, HudNotificationQueueConfiguration configuration )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_CreateAndRegisterQueue"></a>
### HudNotificationQueue_CreateAndRegisterQueue

```
int HudNotificationQueue_CreateAndRegisterQueue( string notificationQueueKey )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_CreateEmptyItem"></a>
### HudNotificationQueue_CreateEmptyItem

```
HudNotificationQueueItem HudNotificationQueue_CreateEmptyItem(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_CreateRuiArg"></a>
### HudNotificationQueue_CreateRuiArg

```
HudNotificationQueueRuiArg HudNotificationQueue_CreateRuiArg( string argName, var argValue, int argType = -1, array<var> addlArgValues = [] )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_GetConfigure"></a>
### HudNotificationQueue_GetConfigure

```
HudNotificationQueueConfiguration HudNotificationQueue_GetConfigure( int queueId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_GetQueueItemCount"></a>
### HudNotificationQueue_GetQueueItemCount

```
int HudNotificationQueue_GetQueueItemCount( int queueId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_GetVisibleItems"></a>
### HudNotificationQueue_GetVisibleItems

```
array<HudNotificationQueueItem> HudNotificationQueue_GetVisibleItems( int queueId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_GetVisibleQueueItemCount"></a>
### HudNotificationQueue_GetVisibleQueueItemCount

```
int HudNotificationQueue_GetVisibleQueueItemCount( int queueId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_Init"></a>
### HudNotificationQueue_Init

```
void HudNotificationQueue_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_ItemPositionEntry"></a>
### HudNotificationQueue_ItemPositionEntry

```
struct HudNotificationQueue_ItemPositionEntry
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

```
int index
vector startPosition
vector endPosition
vector currentPosition
```

<a id="HudNotificationQueue_OnCreateRuiShell_Base"></a>
### HudNotificationQueue_OnCreateRuiShell_Base

```
void HudNotificationQueue_OnCreateRuiShell_Base( HudNotificationQueueItem queueItem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_OnCreateVisual_Base"></a>
### HudNotificationQueue_OnCreateVisual_Base

```
void HudNotificationQueue_OnCreateVisual_Base( HudNotificationQueueItem queueItem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_OnDestroyVisual_Base"></a>
### HudNotificationQueue_OnDestroyVisual_Base

```
void HudNotificationQueue_OnDestroyVisual_Base( HudNotificationQueueItem queueItem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_OnIntro_Base"></a>
### HudNotificationQueue_OnIntro_Base

```
void HudNotificationQueue_OnIntro_Base( HudNotificationQueueItem queueItem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_OnOutro_Base"></a>
### HudNotificationQueue_OnOutro_Base

```
void HudNotificationQueue_OnOutro_Base( HudNotificationQueueItem queueItem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_OnUpdate_Base"></a>
### HudNotificationQueue_OnUpdate_Base

```
void HudNotificationQueue_OnUpdate_Base( bool isItemVisible, HudNotificationQueueItem oldItem, HudNotificationQueueItem ornull newItem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_QueueItem"></a>
### HudNotificationQueue_QueueItem

```
void HudNotificationQueue_QueueItem( int queueId, HudNotificationQueueItem incomingQueueItem, int persistenceContext )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_SetRuiArgs"></a>
### HudNotificationQueue_SetRuiArgs

```
void HudNotificationQueue_SetRuiArgs( var rui, table< string, HudNotificationQueueRuiArg > ruiArgsTable )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueue_UpdateItem"></a>
### HudNotificationQueue_UpdateItem

```
void HudNotificationQueue_UpdateItem( HudNotificationQueueItem updatedItem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

<a id="HudNotificationQueueConfiguration"></a>
### HudNotificationQueueConfiguration

```
struct HudNotificationQueueConfiguration
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

```
bool allowDirectUpdates
bool allowIndirectUpdates
bool allowDuplicates
bool itemUpdatesRefreshDuration
int backlogMaxCount
int backlogMaxCountWhenBlocked
int backlogPreservationStyle
int maxVisibleItems
UISize maxTotalSize
bool pauseOnLocalPlayerDeath
int sortKey
bool itemPositioningEnabled
int stackDirection
float moveDuration
float padding
vector screenSpacePin
vector itemAnchorPin
vector startPosition
```

<a id="HudNotificationQueueItem"></a>
### HudNotificationQueueItem

```
struct HudNotificationQueueItem
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

```
string key
bool isValid = true
bool allowIndirectUpdates = false
int persistenceContext = ePersistenceContext.INVALID
int priority = eHudNotificationQueuePriority.LOW
float stuckInQueueTimeOutDuration = 30.0
float duration = 4.0
float outroDuration = 0.5
vector size = <1920, 1080, 0>
asset ruiAsset = $""
table< string, HudNotificationQueueRuiArg > ruiArgs
array< asset > nestedRuiAssets
array< table< string, HudNotificationQueueRuiArg > > nestedRuiArgs
bool drawOverScreenFade = false
vector offset = <0, 0, 0>
var ruiShell
var ruiInstance
array< var > nestedRuiInstances
int uiDrawStage = eUIDrawStage.POSTEFFECTS
array< string > soundAliases
array< string > speakerDialogueLines
vector scenePosition = <0, 0, 0>
vector sceneAngles = <0, 0, 0>
table miscArgs
array<bool functionref( HudNotificationQueueItem )> onPreIntro
void functionref( HudNotificationQueueItem ) onCreateVisual
var functionref( HudNotificationQueueItem ) onCreateVisualOverride
void functionref( HudNotificationQueueItem ) onIntro
void functionref( HudNotificationQueueItem ) onIntroOverride
bool functionref( HudNotificationQueueItem ) onPreOutro
void functionref( HudNotificationQueueItem ) onOutro
void functionref( HudNotificationQueueItem ) onOutroOverride
void functionref( HudNotificationQueueItem ) onDestroyVisual
void functionref( HudNotificationQueueItem ) onDestroyVisualOverride
void functionref( HudNotificationQueueItem ) onComplete
void functionref( bool, HudNotificationQueueItem ) onUpdate
void functionref( bool, HudNotificationQueueItem, HudNotificationQueueItem ornull ) onUpdateOverride
int queueId
float enteredQueueTime = -1
table signalDummy = {}
float timeToStartOutro = -1
AnnouncementData& deprecatedAnnouncementData
bool notifyOnSilentEviction = false
```

<a id="HudNotificationQueueRuiArg"></a>
### HudNotificationQueueRuiArg

```
struct HudNotificationQueueRuiArg
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_hud_notification_queue.nut`

```
string argName
var argValue
array<var> addlArgValues
int argType = -1
```

<a id="HudOverrideSettings"></a>
### HudOverrideSettings

```
struct HudOverrideSettings
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_main_hud.nut`

```
bool isVisible = true
bool ornull pilotVisible = null
bool ornull weaponVisible = null
bool ornull dpadMenuVisible = null
bool ornull customGadgetVisible = null
bool ornull tacticalVisible = null
bool ornull ultimateVisible = null
bool ornull slingPassiveVisible = null
bool ornull cryptoTacVisible = null
bool ornull vantageTacVisible = null
bool ornull octaneTacVisible = null
bool ornull evoWeaponXpMeterVisible = null
bool ornull compassVisible = null
bool ornull minimapVisible = null
bool ornull unitFramesVisible = null
bool ornull netgrpahVisible = null
bool weapon = true
bool dpadMenu = true
bool slingPassive = true
bool shouldCollapseTac = false
bool showButtonHints = true
float alphaOverride = 1.0
float ordnanceAlphaOverride = 1.0
float gadgetAlphaOverride = 1.0
float gadgetHintAlpha = 1.0
float healthUIAlphaOverride = 1.0
float evoWeaponXpMeterAlphaOverride = 1.0
```

<a id="HudTheming_ActivateState"></a>
### HudTheming_ActivateState

```
void HudTheming_ActivateState( int stateIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_ActivateStateOnWidget"></a>
### HudTheming_ActivateStateOnWidget

```
void HudTheming_ActivateStateOnWidget( int stateIndex, string widgetId, var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_DeactivateState"></a>
### HudTheming_DeactivateState

```
void HudTheming_DeactivateState( int stateIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_DeactivateStateOnWidget"></a>
### HudTheming_DeactivateStateOnWidget

```
void HudTheming_DeactivateStateOnWidget( int stateIndex, string widgetId, var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_GetTopEffectRui"></a>
### HudTheming_GetTopEffectRui

```
var HudTheming_GetTopEffectRui( string widgetId, var rui = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_IsStateActive"></a>
### HudTheming_IsStateActive

```
bool HudTheming_IsStateActive( int stateIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_Reapply"></a>
### HudTheming_Reapply

```
void HudTheming_Reapply(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_RegisterState"></a>
### HudTheming_RegisterState

```
void HudTheming_RegisterState( ThemeState state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_RegisterWidget"></a>
### HudTheming_RegisterWidget

```
void HudTheming_RegisterWidget( string id, var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudTheming_UnregisterWidget"></a>
### HudTheming_UnregisterWidget

```
void HudTheming_UnregisterWidget( string id, var rui = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="HudVisibilityStatus"></a>
### HudVisibilityStatus

```
struct HudVisibilityStatus
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_main_hud.nut`

```
bool mainHud
bool permanentHud
bool targetInfoHud
```

<a id="InfiniteAmmo_UpdateWeaponHUDForCAR"></a>
### InfiniteAmmo_UpdateWeaponHUDForCAR

```
void InfiniteAmmo_UpdateWeaponHUDForCAR( bool hasInfiniteAmmoAmp )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="InGameMessage_Show"></a>
### InGameMessage_Show

```
void InGameMessage_Show( sInGameMessage inGameMessage, bool devPrint = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_ingamemessage.gnut`

<a id="InitButtonRCP"></a>
### InitButtonRCP

```
void InitButtonRCP( var button )
```
- kind script; VM CLIENT, UI; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="InitChatHUD"></a>
### InitChatHUD

```
void InitChatHUD(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="InitCrosshair"></a>
### InitCrosshair

```
void InitCrosshair(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="InitHUDRui"></a>
### InitHUDRui

```
void InitHUDRui( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="InitializeAnnouncement_ShouldDisplayNow"></a>
### InitializeAnnouncement_ShouldDisplayNow

```
bool InitializeAnnouncement_ShouldDisplayNow( AnnouncementData announcement, string messageText, string subText = "", vector titleColor = <1, 1, 1> )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="InitWeaponStatusRuis"></a>
### InitWeaponStatusRuis

```
void InitWeaponStatusRuis( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="InputOverlay_Init"></a>
### InputOverlay_Init

```
void InputOverlay_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_input_overlay.gnut`

<a id="InputOverlay_SetSuppressed"></a>
### InputOverlay_SetSuppressed

```
void InputOverlay_SetSuppressed( string reason, bool suppressed )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_input_overlay.gnut`
- For full-screen client UI that covers the game without turning the HUD off.

<a id="INVALID_COLOR_CORRECTION_INDEX"></a>
### INVALID_COLOR_CORRECTION_INDEX

```
const int INVALID_COLOR_CORRECTION_INDEX = -1
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="IsCurrentlyFocusedUseEnt"></a>
### IsCurrentlyFocusedUseEnt

```
bool IsCurrentlyFocusedUseEnt( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="IsDeathScreenBypassingAnonymization"></a>
### IsDeathScreenBypassingAnonymization

```
bool IsDeathScreenBypassingAnonymization(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="IsLocalPlayerAlive_NonReplay"></a>
### IsLocalPlayerAlive_NonReplay

```
bool IsLocalPlayerAlive_NonReplay(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="IsMenuOpen"></a>
### IsMenuOpen

```
bool IsMenuOpen(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="IsPlayerEliminated"></a>
### IsPlayerEliminated

```
bool IsPlayerEliminated( entity player )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="IsRespawnAvailable"></a>
### IsRespawnAvailable

```
bool IsRespawnAvailable( entity player )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="IsRespawnAvailableBits"></a>
### IsRespawnAvailableBits

```
bool IsRespawnAvailableBits( int index, int mask )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="IssueReloadCommand"></a>
### IssueReloadCommand

```
void IssueReloadCommand( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="IsViewingDeathRecap"></a>
### IsViewingDeathRecap

```
bool IsViewingDeathRecap(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="IsViewingDeathScreen"></a>
### IsViewingDeathScreen

```
bool IsViewingDeathScreen(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="IsViewingSquadSummary"></a>
### IsViewingSquadSummary

```
bool IsViewingSquadSummary(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="IsWatchingReplay"></a>
### IsWatchingReplay

```
bool IsWatchingReplay(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="JetwakeFXChanged"></a>
### JetwakeFXChanged

```
void JetwakeFXChanged( entity dropship )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_goblin_dropship.gnut`

<a id="KillContextIconData"></a>
### KillContextIconData

```
struct KillContextIconData
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_obituary.gnut`

```
asset icon = $""
float width = 0.0
```

<a id="KillLeaderChangeCallback"></a>
### KillLeaderChangeCallback

```
void KillLeaderChangeCallback( entity player, entity new )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="Lab_RequestCatalog"></a>
### Lab_RequestCatalog

```
void Lab_RequestCatalog( string categoryKey )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab.nut`

<a id="Lab_RequestCategories"></a>
### Lab_RequestCategories

```
void Lab_RequestCategories(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab.nut`

<a id="Lab_SetTileIcon"></a>
### Lab_SetTileIcon

```
void Lab_SetTileIcon( var tile, string kind, string ref, int tier, bool isAkimbo = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab.nut`
- The UI owns the tile; only this VM can resolve the icon asset behind a ref.

<a id="LastMenuToggleTime"></a>
### LastMenuToggleTime

```
float LastMenuToggleTime(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="LevelUpData"></a>
### LevelUpData

```
struct LevelUpData
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_announcement.gnut`

```
int gen
int level
int itemIndex
```

<a id="LevelUpMessage"></a>
### LevelUpMessage

```
void LevelUpMessage( int announcementStyle, LevelUpData levelUpData, float duration = 3.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="LiveAPI_GetWeaponNameFromDamageSourceID"></a>
### LiveAPI_GetWeaponNameFromDamageSourceID

```
string LiveAPI_GetWeaponNameFromDamageSourceID( int damageSourceID )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="LiveAPI_OnLocalPlayerSpawned"></a>
### LiveAPI_OnLocalPlayerSpawned

```
void LiveAPI_OnLocalPlayerSpawned( entity localPlayer )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="LiveAPI_OnPlayerDowned"></a>
### LiveAPI_OnPlayerDowned

```
void LiveAPI_OnPlayerDowned( entity attacker, entity victim, int damageSourceId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="LiveAPI_WriteLog"></a>
### LiveAPI_WriteLog

```
void LiveAPI_WriteLog( int category, table<string, var> data )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="LiveAPI_WriteLogUsingCustomFieldNames"></a>
### LiveAPI_WriteLogUsingCustomFieldNames

```
void LiveAPI_WriteLogUsingCustomFieldNames( int eventEnum, array< var > data, array< string > defaultFieldNames = [] )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="LootFeed_CreateAndQueueItem"></a>
### LootFeed_CreateAndQueueItem

```
HudNotificationQueueItem LootFeed_CreateAndQueueItem( entity player, LootData data, int amountAdded = 1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lootfeed_queue.nut`

<a id="LootFeed_CreateItem"></a>
### LootFeed_CreateItem

```
LootFeedItem LootFeed_CreateItem( entity player, LootData data, int amountPickedUp = 1 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lootfeed_queue.nut`

<a id="LootFeed_QueueItem"></a>
### LootFeed_QueueItem

```
HudNotificationQueueItem LootFeed_QueueItem( LootFeedItem item )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lootfeed_queue.nut`

<a id="LootFeedItem"></a>
### LootFeedItem

```
struct LootFeedItem
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_lootfeed_queue.nut`

```
LootData& lootData
int amountAdded
int hasCount
int maxCount
bool isCompatible = true
bool isItemAtMax = false
bool updateExistingItemTotalsCumulatively = true
string amountPickedUpText = ""
string amountInInventoryText = ""
string itemNameText
vector itemNameTextColor = <1, 1, 1>
asset itemIconOverride = $""
asset itemIconShadow = $""
vector itemIconSize = <0, 0, 0>
vector itemIconColorOverride = <-1, -1, -1>
asset icon2Override = $""
vector icon2Size = <0, 0, 0>
vector icon2ColorOverride = <-1, -1, -1>
bool backgroundEnabled = false
vector backgroundColor = <0, 0, 0>
int persistenceContext = ePersistenceContext.PLAYER
bool notifyOnSilentEviction = false
```

<a id="MainHud_AddClient"></a>
### MainHud_AddClient

```
void MainHud_AddClient( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="MainHud_TurnOff_RUI"></a>
### MainHud_TurnOff_RUI

```
void MainHud_TurnOff_RUI( entity cockpit, bool instant = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="MapAnnouncementItem"></a>
### MapAnnouncementItem

```
struct MapAnnouncementItem
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_minimap_announcement_queue.nut`

```
string message = ""
vector colorIn = < 1.0, 1.0, 1.0 >
asset icon = $""
asset iconShadow = $""
int priority = eHudNotificationQueuePriority.LOW
array< string > speakerDialogueLines = []
bool notifyOnSilentEviction = false
```

<a id="MapFeature"></a>
### MapFeature

```
struct MapFeature
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_minimap.gnut`

```
string titleText
string descDesc
asset icon
vector iconColor = < 1.0, 1.0, 1.0>
int priority
```

<a id="Minimap_AddAssetCountLimit"></a>
### Minimap_AddAssetCountLimit

```
void Minimap_AddAssetCountLimit( asset countAsset, int countLimit )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_AddCarePackageInsightIconAtPosition"></a>
### Minimap_AddCarePackageInsightIconAtPosition

```
var Minimap_AddCarePackageInsightIconAtPosition( vector position, vector angles, asset icon, float scale, vector iconColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_AddCryptoPulseToMinimap"></a>
### Minimap_AddCryptoPulseToMinimap

```
var Minimap_AddCryptoPulseToMinimap( vector pulseOrigin )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_AddCustomLayer"></a>
### Minimap_AddCustomLayer

```
var Minimap_AddCustomLayer( asset ruiAsset, int sortKey = MINIMAP_Z_LAYER )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_AddEnemyToMinimap"></a>
### Minimap_AddEnemyToMinimap

```
var Minimap_AddEnemyToMinimap( entity enemy, asset enemyIconOverride = $"", float scaleOverride = -1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_AddIconAtPosition"></a>
### Minimap_AddIconAtPosition

```
var Minimap_AddIconAtPosition( vector position, vector angles, asset icon, float scale, vector iconColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_AddLayoutChangedCallback"></a>
### Minimap_AddLayoutChangedCallback

```
void Minimap_AddLayoutChangedCallback( void functionref() callback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_AddRuitPosition"></a>
### Minimap_AddRuitPosition

```
var Minimap_AddRuitPosition( vector position, vector angles, asset ruiAsset, float scale, vector iconColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_ClearDisableDrawStack"></a>
### Minimap_ClearDisableDrawStack

```
void Minimap_ClearDisableDrawStack(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_CommonAdd"></a>
### Minimap_CommonAdd

```
var Minimap_CommonAdd( asset ruiAsset, int zOrder, vector objPos = < 0, 0, 0 >, vector objAng = < 0, 0, 0 > )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_CommonCleanup"></a>
### Minimap_CommonCleanup

```
void Minimap_CommonCleanup( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_CommonTrackEntOrigin"></a>
### Minimap_CommonTrackEntOrigin

```
void Minimap_CommonTrackEntOrigin( var rui, entity ent, bool doTrackAngles )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_DeathFieldDisableDraw"></a>
### Minimap_DeathFieldDisableDraw

```
void Minimap_DeathFieldDisableDraw(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_DeathFieldEnableDraw"></a>
### Minimap_DeathFieldEnableDraw

```
void Minimap_DeathFieldEnableDraw(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_DisableDraw"></a>
### Minimap_DisableDraw

```
void Minimap_DisableDraw(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_DontCreateRuisForEnemies"></a>
### Minimap_DontCreateRuisForEnemies

```
bool Minimap_DontCreateRuisForEnemies( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_EnableDraw"></a>
### Minimap_EnableDraw

```
void Minimap_EnableDraw(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_ForceDisableDraw"></a>
### Minimap_ForceDisableDraw

```
void Minimap_ForceDisableDraw(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_ForceEnableDraw"></a>
### Minimap_ForceEnableDraw

```
void Minimap_ForceEnableDraw(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_GetPredictedScreenPosByPin"></a>
### Minimap_GetPredictedScreenPosByPin

```
vector Minimap_GetPredictedScreenPosByPin( float pinX, float pinY )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_GetScreenPosByPin"></a>
### Minimap_GetScreenPosByPin

```
vector Minimap_GetScreenPosByPin( float pinX, float pinY )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_IsForceDisabled"></a>
### Minimap_IsForceDisabled

```
bool Minimap_IsForceDisabled(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_IsUsingLargeMinimap"></a>
### Minimap_IsUsingLargeMinimap

```
bool Minimap_IsUsingLargeMinimap(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_RingPulseAtLocation"></a>
### Minimap_RingPulseAtLocation

```
var Minimap_RingPulseAtLocation( asset icon, vector origin, float radius, vector color, float pulseDuration, float lifeTime = -1, bool reverse = false, int pingSource = 0, bool keepLooping = false, float loopDelay = -1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetBlankBackground"></a>
### Minimap_SetBlankBackground

```
void Minimap_SetBlankBackground( bool doBlank )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetDeathFieldRadius"></a>
### Minimap_SetDeathFieldRadius

```
void Minimap_SetDeathFieldRadius( float radius )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetJammed"></a>
### Minimap_SetJammed

```
void Minimap_SetJammed( entity player, int statusEffect, bool useJammerSounds, bool isEnabled )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetMasterTint"></a>
### Minimap_SetMasterTint

```
void Minimap_SetMasterTint( vector tintColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetNorthFacing"></a>
### Minimap_SetNorthFacing

```
void Minimap_SetNorthFacing( bool northFacing )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetOffset"></a>
### Minimap_SetOffset

```
void Minimap_SetOffset( float offsetX, float offsetY )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetPlayerColorOverride"></a>
### Minimap_SetPlayerColorOverride

```
void Minimap_SetPlayerColorOverride( entity player, vector color )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetSizeScale"></a>
### Minimap_SetSizeScale

```
void Minimap_SetSizeScale( float scale )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetTintParams"></a>
### Minimap_SetTintParams

```
void Minimap_SetTintParams( float startTime, float tintDuration, vector tintColor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetVisiblityCone"></a>
### Minimap_SetVisiblityCone

```
void Minimap_SetVisiblityCone( bool visibility, float range = 2800, asset image = $"", vector color = <0,0,0>, float alpha = 0.1, float lerpTime = 0.2 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_SetVisiblityConeColor"></a>
### Minimap_SetVisiblityConeColor

```
void Minimap_SetVisiblityConeColor( vector color = <0,0,0>, float alpha = 0.1, float lerpTime = 0.2 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_StartTrackVehicleData"></a>
### Minimap_StartTrackVehicleData

```
void Minimap_StartTrackVehicleData( entity vehicle )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_StopTrackVehicleData"></a>
### Minimap_StopTrackVehicleData

```
void Minimap_StopTrackVehicleData(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_TryGetPropDynamicMinimapData"></a>
### Minimap_TryGetPropDynamicMinimapData

```
PropDynamicMinimapData ornull Minimap_TryGetPropDynamicMinimapData( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_UpdateMinimapVisibility"></a>
### Minimap_UpdateMinimapVisibility

```
void Minimap_UpdateMinimapVisibility( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_UpdateNorthFacingOnSettingChange"></a>
### Minimap_UpdateNorthFacingOnSettingChange

```
void Minimap_UpdateNorthFacingOnSettingChange(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="Minimap_UpdateShowButtonHint"></a>
### Minimap_UpdateShowButtonHint

```
void Minimap_UpdateShowButtonHint(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="MinimapAnnouncement_QueueItem"></a>
### MinimapAnnouncement_QueueItem

```
void MinimapAnnouncement_QueueItem( MapAnnouncementItem mapAnnouncementItem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap_announcement_queue.nut`

<a id="MinimapAnnouncement_QueueItem_MapZone"></a>
### MinimapAnnouncement_QueueItem_MapZone

```
void MinimapAnnouncement_QueueItem_MapZone( string zoneDisplayName, int zoneTier, string zoneDisplaySubText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap_announcement_queue.nut`

<a id="MinimapAnnouncements_IsEnabled"></a>
### MinimapAnnouncements_IsEnabled

```
bool MinimapAnnouncements_IsEnabled(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap_announcement_queue.nut`

<a id="MinimapJammed_Disabled_Global"></a>
### MinimapJammed_Disabled_Global

```
void MinimapJammed_Disabled_Global( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="MinimapJammed_Enabled_Global"></a>
### MinimapJammed_Enabled_Global

```
void MinimapJammed_Enabled_Global( entity ent, int statusEffect )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="MinimapObjectThread"></a>
### MinimapObjectThread

```
void MinimapObjectThread( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="MinimapPackage_NPCHumanSizedInit"></a>
### MinimapPackage_NPCHumanSizedInit

```
void MinimapPackage_NPCHumanSizedInit( entity ent, var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="NormalizeColorVector"></a>
### NormalizeColorVector

```
vector NormalizeColorVector( vector colorVector )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="NotifyReloadAttemptButNoReserveAmmo"></a>
### NotifyReloadAttemptButNoReserveAmmo

```
void NotifyReloadAttemptButNoReserveAmmo(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ObitRankBadgeInfo"></a>
### ObitRankBadgeInfo

```
struct ObitRankBadgeInfo
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_obituary.gnut`

```
bool shouldShowRank = false
asset attackerRankBadge = $""
asset victimRankBadge = $""
```

<a id="ObitStringData"></a>
### ObitStringData

```
struct ObitStringData
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_obituary.gnut`

```
string attackerName = ""
string attackerPetName = ""
string victimName = ""
string victimPetName = ""
string weaponLocalizedName = ""
string attackerLocalizedString = " "
string victimLocalizedString = " "
string weaponLocalizedString = " "
```

<a id="Obituary"></a>
### Obituary

```
void Obituary( entity attacker, string attackerClass, entity victim, int scriptDamageType, int damageSourceId, int obitFlags, bool victimIsOwnedTitan = false, bool forceDisplay = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_AddCallback_GetKillContextIcon"></a>
### Obituary_AddCallback_GetKillContextIcon

```
void Obituary_AddCallback_GetKillContextIcon( KillContextIconData functionref( entity, entity, int ) callback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_ClearObituary"></a>
### Obituary_ClearObituary

```
void Obituary_ClearObituary(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_GetEntityInfo"></a>
### Obituary_GetEntityInfo

```
ObitEntityInfo Obituary_GetEntityInfo( entity ent, int damageSourceId, bool isAttacker )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_Print_AntiCheat"></a>
### Obituary_Print_AntiCheat

```
void Obituary_Print_AntiCheat( string localizedPrint, vector altColor1 = <255,255,255>, vector altColor2 = <255,255,255>, vector altColor3 = <255,255,255>, vector backgroundColor = <255,255,255> )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_Print_Control_ObjectivePing"></a>
### Obituary_Print_Control_ObjectivePing

```
void Obituary_Print_Control_ObjectivePing( entity subjectEnt, string localizedPrint, vector altColor1 = <255,255,255>, vector altColor2 = <255,255,255>, vector altColor3 = <255,255,255>, vector backgroundColor = <255,255,255>, float backgroundAlpha = 0.0, int obitFlags = 0 )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_Print_Control_Ping"></a>
### Obituary_Print_Control_Ping

```
void Obituary_Print_Control_Ping( string localizedPrint, bool isAlliancePing = false, vector altColor1 = <255,255,255>, vector altColor2 = <255,255,255>, vector altColor3 = <255,255,255>, vector backgroundColor = <255,255,255>, float backgroundAlpha = 0.0, int obitFlags = 0 )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_Print_Localized"></a>
### Obituary_Print_Localized

```
void Obituary_Print_Localized( string localizedPrint, vector altColor1 = <255,255,255>, vector altColor2 = <255,255,255>, vector altColor3 = <255,255,255>, vector backgroundColor = <255,255,255>, float backgroundAlpha = 0.0, bool bCheckForDuplicateEntry = false, int obitFlags = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_Print_PlayerDeath"></a>
### Obituary_Print_PlayerDeath

```
void Obituary_Print_PlayerDeath( string attackerString, asset weaponIcon, string weaponDisplayName, asset modifierIcon, string victimString, ObitRankBadgeInfo badgeInfo, vector attackerColor = <255,255,255>, vector victimColor = <255,255,255>, vector weaponColor = <255,255,255>, bool tempIsMainWeapon = false, int obitFlags = 0, asset killContextIcon = $"", float killContextIconWidth = 0.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_Print_SquadEliminated"></a>
### Obituary_Print_SquadEliminated

```
void Obituary_Print_SquadEliminated( string localizedPrint, vector altColor1 = <255,255,255>, vector altColor2 = <255,255,255>, vector altColor3 = <255,255,255>, vector backgroundColor = <255,255,255>, float backgroundAlpha = 0.0, bool bCheckForDuplicateEntry = false, int obitFlags = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_Print_Training_Ping"></a>
### Obituary_Print_Training_Ping

```
void Obituary_Print_Training_Ping( string localizedPrint, vector altColor1 = <255,255,255>, vector altColor2 = <255,255,255>, vector altColor3 = <255,255,255>, vector backgroundColor = <255,255,255>, float backgroundAlpha = 0.0, bool bCheckForDuplicateEntry = false, int obitFlags = 0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_SetAlwaysShow"></a>
### Obituary_SetAlwaysShow

```
void Obituary_SetAlwaysShow( bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_SetEnabled"></a>
### Obituary_SetEnabled

```
void Obituary_SetEnabled( bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_SetHorizontalOffset"></a>
### Obituary_SetHorizontalOffset

```
void Obituary_SetHorizontalOffset( int offset )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_SetIndexOffset"></a>
### Obituary_SetIndexOffset

```
void Obituary_SetIndexOffset( int offset )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_SetMaxEntries"></a>
### Obituary_SetMaxEntries

```
void Obituary_SetMaxEntries( int count )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="Obituary_SetVerticalOffset"></a>
### Obituary_SetVerticalOffset

```
void Obituary_SetVerticalOffset( int offset )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="ObserverAutoZoom_Init"></a>
### ObserverAutoZoom_Init

```
void ObserverAutoZoom_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_IsActive"></a>
### ObserverAutoZoom_IsActive

```
bool ObserverAutoZoom_IsActive(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_OnFullmapHidden"></a>
### ObserverAutoZoom_OnFullmapHidden

```
void ObserverAutoZoom_OnFullmapHidden(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_OnFullmapShown"></a>
### ObserverAutoZoom_OnFullmapShown

```
void ObserverAutoZoom_OnFullmapShown(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_OnToggleCommand"></a>
### ObserverAutoZoom_OnToggleCommand

```
void ObserverAutoZoom_OnToggleCommand( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_PlaylistVar_IsEnabled"></a>
### ObserverAutoZoom_PlaylistVar_IsEnabled

```
bool ObserverAutoZoom_PlaylistVar_IsEnabled(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_RefreshButtonHint"></a>
### ObserverAutoZoom_RefreshButtonHint

```
void ObserverAutoZoom_RefreshButtonHint(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_Reset"></a>
### ObserverAutoZoom_Reset

```
void ObserverAutoZoom_Reset(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_Tick"></a>
### ObserverAutoZoom_Tick

```
void ObserverAutoZoom_Tick(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="ObserverAutoZoom_ToggleEnabled"></a>
### ObserverAutoZoom_ToggleEnabled

```
void ObserverAutoZoom_ToggleEnabled(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap_observer_autozoom.gnut`

<a id="OnClientPlayerDying"></a>
### OnClientPlayerDying

```
void OnClientPlayerDying( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="OnPrimaryWeaponStatusUpdate_Akimbo"></a>
### OnPrimaryWeaponStatusUpdate_Akimbo

```
void OnPrimaryWeaponStatusUpdate_Akimbo( entity selectedWeapon, var weaponRui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="OnPrimaryWeaponStatusUpdate_Energize"></a>
### OnPrimaryWeaponStatusUpdate_Energize

```
void OnPrimaryWeaponStatusUpdate_Energize( entity selectedWeapon, var weaponRui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="OnSelectedWeaponChanged"></a>
### OnSelectedWeaponChanged

```
void OnSelectedWeaponChanged( entity selectedWeapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ORIGINAL_EMP_SCREEN_FX_MATERIAL"></a>
### ORIGINAL_EMP_SCREEN_FX_MATERIAL

```
const asset ORIGINAL_EMP_SCREEN_FX_MATERIAL = $" "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="OutOfBoundsDeadTime_Changed"></a>
### OutOfBoundsDeadTime_Changed

```
void OutOfBoundsDeadTime_Changed( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_indicators_hud.gnut`

<a id="OutOfBoundsOverlayHUD_AddPlayer"></a>
### OutOfBoundsOverlayHUD_AddPlayer

```
void OutOfBoundsOverlayHUD_AddPlayer( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_indicators_hud.gnut`

<a id="PIPSlotState"></a>
### PIPSlotState

```
struct PIPSlotState
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_pip.gnut`

```
int slotIndex = -1
bool isUsableForMoving
int status = ePIPSlotStatus.AVAILABLE
PIPSlotState ornull associatedProcessingSlotStateOrNull = null
entity camera
bool hasColorCorrectionAssigned = false
```

<a id="PIPSlotState_GetSlotID"></a>
### PIPSlotState_GetSlotID

```
int PIPSlotState_GetSlotID( PIPSlotState slotState )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="PlayAnimAnd"></a>
### PlayAnimAnd

```
void PlayAnimAnd( entity guy, string animation_name, reference, void functionref() beforeWaitPredicate )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_anim.gnut`

<a id="PlayAnimTeleport"></a>
### PlayAnimTeleport

```
void PlayAnimTeleport( entity guy, string animation_name, reference = null, optionalTag = null, float initialTime = -1.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_anim.gnut`; differs between VMs

<a id="PlayDropship_Flyer_Attack_Vertical_Successful_FlyInSounds"></a>
### PlayDropship_Flyer_Attack_Vertical_Successful_FlyInSounds

```
void PlayDropship_Flyer_Attack_Vertical_Successful_FlyInSounds( entity ship )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_goblin_dropship.gnut`

<a id="PlayDropship_Flyer_Attack_Vertical_Successful_FlyOutSounds"></a>
### PlayDropship_Flyer_Attack_Vertical_Successful_FlyOutSounds

```
void PlayDropship_Flyer_Attack_Vertical_Successful_FlyOutSounds( entity ship )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_goblin_dropship.gnut`

<a id="Player_AddClient"></a>
### Player_AddClient

```
void Player_AddClient( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="Player_AddPlayer"></a>
### Player_AddPlayer

```
void Player_AddPlayer( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="PLAYER_CLASSNAME"></a>
### PLAYER_CLASSNAME

```
const string PLAYER_CLASSNAME = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="PlayerInfo"></a>
### PlayerInfo

```
struct PlayerInfo
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_squad_display.gnut`

```
EHI ehi
string uid
string eaid
string hardware
entity player
int team
float lastTimeActive
bool isBot
string unspoofedUid
```

<a id="PlayFXOnTag"></a>
### PlayFXOnTag

```
int PlayFXOnTag( entity ent, int playFxID, int tagID )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="PlayGD_Goblin_Zipline_StrafeSounds"></a>
### PlayGD_Goblin_Zipline_StrafeSounds

```
void PlayGD_Goblin_Zipline_StrafeSounds( entity ship )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_goblin_dropship.gnut`

<a id="PlayLocal1PDeathSound"></a>
### PlayLocal1PDeathSound

```
void PlayLocal1PDeathSound(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="PlayRoundWonConversationWithAnnouncementDelay"></a>
### PlayRoundWonConversationWithAnnouncementDelay

```
void PlayRoundWonConversationWithAnnouncementDelay( float conversationDelay )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="PlayShieldActivateEffect"></a>
### PlayShieldActivateEffect

```
void PlayShieldActivateEffect( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="PlayShieldBreakEffect"></a>
### PlayShieldBreakEffect

```
void PlayShieldBreakEffect( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="PopulatePlayerStatsRui"></a>
### PopulatePlayerStatsRui

```
void PopulatePlayerStatsRui( var gladCardRui, int index, bool connected = true )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="PopupData"></a>
### PopupData

```
struct PopupData
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_hopup_popup_queue.gnut`

```
int popupType = ePopupType.HOPUP
int popupSlot = eHopupPopupSlot.HOPUP_PRIMARY
string slotKey = ""
float holdTime = HOPUP_POPUP_HOLD_TIME
int hopupLootIdx = -1
int hopupTier = 0
asset hopupIcon = $""
string hopupName = ""
string hopupDesc = ""
bool hasBrand = false
bool hasBrandTierColor = false
asset brandTexture = $""
bool isEventWeapon = false
bool isLegendCollab = false
int passiveTier = 0
int passiveAltTier = 0
asset passiveWeaponIcon = $""
string endorsementName = ""
asset endorsementIcon = $""
string passiveDesc = ""
asset passiveMagIcon = $""
asset passiveAmmoIcon = $""
bool displayMagDetails = false
bool notifyOnSilentEviction = false
```

<a id="PrimaryWeapon_UpdateFireSelectHUD"></a>
### PrimaryWeapon_UpdateFireSelectHUD

```
void PrimaryWeapon_UpdateFireSelectHUD( entity weapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="PrintAspectRatioInfo"></a>
### PrintAspectRatioInfo

```
void PrintAspectRatioInfo( float desiredWidth, float width, float height )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="PropDynamicMinimapData"></a>
### PropDynamicMinimapData

```
struct PropDynamicMinimapData
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_minimap.gnut`

```
int minimapCustomState
int minimapFlags
float minimapScale = 1.0
int minimapZOrder
```

<a id="RadialMenu_Create"></a>
### RadialMenu_Create

```
void RadialMenu_Create( string menuName, asset ruiAsset, int functionref( var ) onShow, bool functionref( var, int ) onSelect, void functionref( var, int ) onViewUpdate )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_radial_menu.gnut`

<a id="RadialMenu_Destroy"></a>
### RadialMenu_Destroy

```
void RadialMenu_Destroy(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_radial_menu.gnut`

<a id="RadialMenu_GetFocus"></a>
### RadialMenu_GetFocus

```
int RadialMenu_GetFocus(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_radial_menu.gnut`

<a id="RadialMenu_HandleSelectInput"></a>
### RadialMenu_HandleSelectInput

```
void RadialMenu_HandleSelectInput(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_radial_menu.gnut`

<a id="RadialMenu_IsShowing"></a>
### RadialMenu_IsShowing

```
bool RadialMenu_IsShowing(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_radial_menu.gnut`

<a id="RadialMenu_Open"></a>
### RadialMenu_Open

```
void RadialMenu_Open( string menuName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_radial_menu.gnut`

<a id="RecoilPractice_Init"></a>
### RecoilPractice_Init

```
void RecoilPractice_Init(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_recoil_practice.gnut`

<a id="RecoilPractice_SetCoach"></a>
### RecoilPractice_SetCoach

```
void RecoilPractice_SetCoach( bool on )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_recoil_practice.gnut`
- A scenario can switch the HUD on for its run without touching the player's setting.

<a id="ReducedCooldowns_Augments_UpdateHUDAnimationForTac"></a>
### ReducedCooldowns_Augments_UpdateHUDAnimationForTac

```
void ReducedCooldowns_Augments_UpdateHUDAnimationForTac( bool playAnim, var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ReducedCooldowns_Augments_UpdateHUDAnimationForUlt"></a>
### ReducedCooldowns_Augments_UpdateHUDAnimationForUlt

```
void ReducedCooldowns_Augments_UpdateHUDAnimationForUlt( bool playAnim )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="RegisterDefaultMinimapPackage"></a>
### RegisterDefaultMinimapPackage

```
void RegisterDefaultMinimapPackage( string entityClassname, asset minimapAsset, void functionref( entity, var ) initFunction, asset fullmapAsset = $"", void functionref( entity, var ) fullmapInitFunction = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="RegisterDoomProtectionHintDamage"></a>
### RegisterDoomProtectionHintDamage

```
void RegisterDoomProtectionHintDamage( float newAmount )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="RegisterMinimapPackage"></a>
### RegisterMinimapPackage

```
void RegisterMinimapPackage( string entityClassname, int customStateIndex, asset minimapAsset, void functionref( entity, var ) initFunction, asset fullmapAsset = $"", void functionref( entity, var ) fullmapInitFunction = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="RegisterMinimapPackage_PropDynamic"></a>
### RegisterMinimapPackage_PropDynamic

```
void RegisterMinimapPackage_PropDynamic( string entityClassname, string scriptName, PropDynamicMinimapData data, asset minimapAsset, void functionref( entity, var ) initFunction, asset fullmapAsset = $"", void functionref( entity, var ) fullmapInitFunction = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="RegisterScriptNameToUseDamagePositionForDamageFlyouts"></a>
### RegisterScriptNameToUseDamagePositionForDamageFlyouts

```
void RegisterScriptNameToUseDamagePositionForDamageFlyouts( string scriptName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="RegisterWithPanel"></a>
### RegisterWithPanel

```
void RegisterWithPanel( entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_control_panel.nut`

<a id="ReleasePIPSlot"></a>
### ReleasePIPSlot

```
void ReleasePIPSlot( PIPSlotState slotState )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_pip.gnut`

<a id="RemoveCallback_LocalClientPlayerSpawned"></a>
### RemoveCallback_LocalClientPlayerSpawned

```
void RemoveCallback_LocalClientPlayerSpawned( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RemoveCallback_OnControllerModeChanged"></a>
### RemoveCallback_OnControllerModeChanged

```
void RemoveCallback_OnControllerModeChanged( void functionref( bool ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RemoveCallback_OnFindFullMapAimEntity"></a>
### RemoveCallback_OnFindFullMapAimEntity

```
void RemoveCallback_OnFindFullMapAimEntity( entity functionref( vector, float ) targetCallback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="RemoveCallback_OnPlayerDisconnected"></a>
### RemoveCallback_OnPlayerDisconnected

```
void RemoveCallback_OnPlayerDisconnected( void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="RemoveCallback_PingSpecificType"></a>
### RemoveCallback_PingSpecificType

```
void RemoveCallback_PingSpecificType(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="RemoveCallback_UseConsumable"></a>
### RemoveCallback_UseConsumable

```
void RemoveCallback_UseConsumable(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="RemoveDestroyCallback"></a>
### RemoveDestroyCallback

```
void RemoveDestroyCallback( string className, void functionref( entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RemoveEntityDestroyedCallback"></a>
### RemoveEntityDestroyedCallback

```
void RemoveEntityDestroyedCallback( entity ent, void functionref( entity ) callbackFunc )
```
- kind script; VM SERVER, CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="RemoveLocalPlayerTookDamageCallback"></a>
### RemoveLocalPlayerTookDamageCallback

```
void RemoveLocalPlayerTookDamageCallback( void functionref( float, vector, int, int, entity ) callbackFunc )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RemoveMapFeatureItemByName"></a>
### RemoveMapFeatureItemByName

```
void RemoveMapFeatureItemByName( string titleText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="RemoveQueueMessagesWithText"></a>
### RemoveQueueMessagesWithText

```
void RemoveQueueMessagesWithText( string messageText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`
- Drops pending and on-screen queue messages whose text matches, e.g. a status splash whose state just ended.

<a id="ReportPlayer"></a>
### ReportPlayer

```
void ReportPlayer( EHI reportedPlayerEHI )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="RequestUpdateMiniMapChallengeRuiArray"></a>
### RequestUpdateMiniMapChallengeRuiArray

```
void RequestUpdateMiniMapChallengeRuiArray(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="RUI_BLOCKED_ATTACK_ICON"></a>
### RUI_BLOCKED_ATTACK_ICON

```
const string RUI_BLOCKED_ATTACK_ICON = $" "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="RUI_EVO_ICON"></a>
### RUI_EVO_ICON

```
const string RUI_EVO_ICON = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="RUI_SQUAD_SOLOS_ICON"></a>
### RUI_SQUAD_SOLOS_ICON

```
const string RUI_SQUAD_SOLOS_ICON = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="RUI_SQUAD_TRIOS_ICON"></a>
### RUI_SQUAD_TRIOS_ICON

```
const string RUI_SQUAD_TRIOS_ICON = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="RuiSetResolutionToScreenSize"></a>
### RuiSetResolutionToScreenSize

```
void RuiSetResolutionToScreenSize( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RUIWorldCoordinates"></a>
### RUIWorldCoordinates

```
struct RUIWorldCoordinates
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_utility.gnut`

```
vector org
vector right
vector down
```

<a id="RUMBLE_FLAG_INITIAL_SCALE"></a>
### RUMBLE_FLAG_INITIAL_SCALE

```
const int RUMBLE_FLAG_INITIAL_SCALE = 0x0040
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RUMBLE_FLAG_LOOP"></a>
### RUMBLE_FLAG_LOOP

```
const int RUMBLE_FLAG_LOOP = 0x0002
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RUMBLE_FLAG_ONLYONE"></a>
### RUMBLE_FLAG_ONLYONE

```
const int RUMBLE_FLAG_ONLYONE = 0x0010
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RUMBLE_FLAG_RANDOM_AMPLITUDE"></a>
### RUMBLE_FLAG_RANDOM_AMPLITUDE

```
const int RUMBLE_FLAG_RANDOM_AMPLITUDE = 0x0020
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RUMBLE_FLAG_RESTART"></a>
### RUMBLE_FLAG_RESTART

```
const int RUMBLE_FLAG_RESTART = 0x0004
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RUMBLE_FLAG_STOP"></a>
### RUMBLE_FLAG_STOP

```
const int RUMBLE_FLAG_STOP = 0x0001
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RUMBLE_FLAG_UPDATE_SCALE"></a>
### RUMBLE_FLAG_UPDATE_SCALE

```
const int RUMBLE_FLAG_UPDATE_SCALE = 0x0008
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RUMBLE_FLAGS_NONE"></a>
### RUMBLE_FLAGS_NONE

```
const int RUMBLE_FLAGS_NONE = 0x0000
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_utility.gnut`

<a id="RumbleForTitanDamage"></a>
### RumbleForTitanDamage

```
void RumbleForTitanDamage( float damageAmount )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="RunLocalViewPlayerChangedCallbacks"></a>
### RunLocalViewPlayerChangedCallbacks

```
void RunLocalViewPlayerChangedCallbacks( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="sbflag"></a>
### sbflag

```
enum sbflag
```
- kind script; VM CLIENT; family client; enum; source `scripts/vscripts/client/cl_gamestate.gnut`

```
SKIP_STANDARD_UPDATE = (1 << 0)
_count = 1
```

<a id="SCB_ShowHitMarks_Set_ByNetvar"></a>
### SCB_ShowHitMarks_Set_ByNetvar

```
void SCB_ShowHitMarks_Set_ByNetvar(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="Scoreboard_AddRui"></a>
### Scoreboard_AddRui

```
void Scoreboard_AddRui( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="Scoreboard_IsVisible"></a>
### Scoreboard_IsVisible

```
bool Scoreboard_IsVisible(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="Scoreboard_SetVisible"></a>
### Scoreboard_SetVisible

```
void Scoreboard_SetVisible( bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="ScoreboardFocus"></a>
### ScoreboardFocus

```
void ScoreboardFocus( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="ScoreboardLoseFocus"></a>
### ScoreboardLoseFocus

```
void ScoreboardLoseFocus( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="ScoreboardSelectNextPlayer"></a>
### ScoreboardSelectNextPlayer

```
void ScoreboardSelectNextPlayer( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="ScoreboardSelectPrevPlayer"></a>
### ScoreboardSelectPrevPlayer

```
void ScoreboardSelectPrevPlayer( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="ScoreEvents_SetEnabled"></a>
### ScoreEvents_SetEnabled

```
void ScoreEvents_SetEnabled( bool state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ScoreObit_SetMessageScaleForMessageType"></a>
### ScoreObit_SetMessageScaleForMessageType

```
void ScoreObit_SetMessageScaleForMessageType( int messageType, float messageScale )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ScoreObit_SetRuiAssetForMessageType"></a>
### ScoreObit_SetRuiAssetForMessageType

```
void ScoreObit_SetRuiAssetForMessageType( int messageType, asset ruiAsset )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="SCREEN_COVER_TRANSITION_IN_DURATION"></a>
### SCREEN_COVER_TRANSITION_IN_DURATION

```
const float SCREEN_COVER_TRANSITION_IN_DURATION = 0.7
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="SCREEN_COVER_TRANSITION_OUT_DURATION"></a>
### SCREEN_COVER_TRANSITION_OUT_DURATION

```
const float SCREEN_COVER_TRANSITION_OUT_DURATION = 0.9
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="SCREEN_COVER_TRANSITION_STAGE_HIDDEN"></a>
### SCREEN_COVER_TRANSITION_STAGE_HIDDEN

```
const int SCREEN_COVER_TRANSITION_STAGE_HIDDEN = 0
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="ScreenCoverEndTransition"></a>
### ScreenCoverEndTransition

```
void ScreenCoverEndTransition( float screenTransitionOutDuration = 1.6 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="ScreenCoverTransition"></a>
### ScreenCoverTransition

```
void ScreenCoverTransition( float endTime, bool continueHoldOver = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="ScreenSpaceData"></a>
### ScreenSpaceData

```
struct ScreenSpaceData
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_utility.gnut`

```
int deltaCenterX
int deltaCenterY
float degsFromCenter
```

<a id="ServerCallback_ControlPanelRefresh"></a>
### ServerCallback_ControlPanelRefresh

```
void ServerCallback_ControlPanelRefresh( entity panel )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/objects/cl_control_panel.nut`

<a id="ServerCallback_ControlScoreEvent"></a>
### ServerCallback_ControlScoreEvent

```
void ServerCallback_ControlScoreEvent( int scoreEventId, bool isExpEvent, int pointsValue, int associatedEntityHandle )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_CreateDropShipIntLighting"></a>
### ServerCallback_CreateDropShipIntLighting

```
void ServerCallback_CreateDropShipIntLighting( int eHandle, int team )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_goblin_dropship.gnut`

<a id="ServerCallback_DataKnifeCancelLeech"></a>
### ServerCallback_DataKnifeCancelLeech

```
void ServerCallback_DataKnifeCancelLeech(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_data_knife.gnut`

<a id="ServerCallback_DataKnifeStartLeech"></a>
### ServerCallback_DataKnifeStartLeech

```
void ServerCallback_DataKnifeStartLeech( float time )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_data_knife.gnut`

<a id="ServerCallback_DeathScreenSwitchTab"></a>
### ServerCallback_DeathScreenSwitchTab

```
void ServerCallback_DeathScreenSwitchTab(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="ServerCallback_Demo_Moment"></a>
### ServerCallback_Demo_Moment

```
void ServerCallback_Demo_Moment( int kind )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_demo_moments.gnut`

<a id="ServerCallback_DevAutoRespawnOverlay"></a>
### ServerCallback_DevAutoRespawnOverlay

```
void ServerCallback_DevAutoRespawnOverlay( float endTime )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_devmenu_cheats.nut`
- freeDM-style death-screen countdown: "RESPAWNING IN" + timer to endTime.

<a id="ServerCallback_DevInfiniteAbilities"></a>
### ServerCallback_DevInfiniteAbilities

```
void ServerCallback_DevInfiniteAbilities( int enableInt )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_devmenu_cheats.nut`

<a id="ServerCallback_EventNotification"></a>
### ServerCallback_EventNotification

```
void ServerCallback_EventNotification( int eventID )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_event_notification.gnut`

<a id="ServerCallback_EventNotification_Entity"></a>
### ServerCallback_EventNotification_Entity

```
void ServerCallback_EventNotification_Entity( int eventID, entity ent )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_event_notification.gnut`

<a id="ServerCallback_EventNotification_Entity_EventEntity"></a>
### ServerCallback_EventNotification_Entity_EventEntity

```
void ServerCallback_EventNotification_Entity_EventEntity( int eventID, entity ent, entity eventEntity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_event_notification.gnut`

<a id="ServerCallback_EventNotification_EventEntity"></a>
### ServerCallback_EventNotification_EventEntity

```
void ServerCallback_EventNotification_EventEntity( int eventID, entity eventEntity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_event_notification.gnut`

<a id="ServerCallback_FreeDMScoreEvent"></a>
### ServerCallback_FreeDMScoreEvent

```
void ServerCallback_FreeDMScoreEvent( int scoreEventId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_GiveMatchLossProtection"></a>
### ServerCallback_GiveMatchLossProtection

```
void ServerCallback_GiveMatchLossProtection(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_AmmoChanged"></a>
### ServerCallback_LiveAPI_LogNetwork_AmmoChanged

```
void ServerCallback_LiveAPI_LogNetwork_AmmoChanged( entity player, int type, int newCount, int oldCount )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_ArenasBuyMenu"></a>
### ServerCallback_LiveAPI_LogNetwork_ArenasBuyMenu

```
void ServerCallback_LiveAPI_LogNetwork_ArenasBuyMenu( int eventIndex, entity player, int itemIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_CarePackageLanded"></a>
### ServerCallback_LiveAPI_LogNetwork_CarePackageLanded

```
void ServerCallback_LiveAPI_LogNetwork_CarePackageLanded( int dropId, vector position )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_CarePackageLaunch"></a>
### ServerCallback_LiveAPI_LogNetwork_CarePackageLaunch

```
void ServerCallback_LiveAPI_LogNetwork_CarePackageLaunch( int dropId, vector origin, int contentitemIndex0, int contentitemIndex1, int contentitemIndex2 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_CarePackageOpened"></a>
### ServerCallback_LiveAPI_LogNetwork_CarePackageOpened

```
void ServerCallback_LiveAPI_LogNetwork_CarePackageOpened( int dropId, vector position, entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_CombatInstance"></a>
### ServerCallback_LiveAPI_LogNetwork_CombatInstance

```
void ServerCallback_LiveAPI_LogNetwork_CombatInstance( int eventIndex, entity attacker, entity victim, entity awardedTo, int damageSourceId, int damageInflicted )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_CombatInstanceUnawarded"></a>
### ServerCallback_LiveAPI_LogNetwork_CombatInstanceUnawarded

```
void ServerCallback_LiveAPI_LogNetwork_CombatInstanceUnawarded( int eventIndex, entity attacker, entity victim, int damageSourceId, int damageInflicted )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_InventoryAction"></a>
### ServerCallback_LiveAPI_LogNetwork_InventoryAction

```
void ServerCallback_LiveAPI_LogNetwork_InventoryAction( int eventIndex, entity player, int itemIndex, entity itemEntity, int quantity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_InventoryActionNoEnt"></a>
### ServerCallback_LiveAPI_LogNetwork_InventoryActionNoEnt

```
void ServerCallback_LiveAPI_LogNetwork_InventoryActionNoEnt( int eventIndex, entity player, int itemIndex, int quantity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_MatchSetup"></a>
### ServerCallback_LiveAPI_LogNetwork_MatchSetup

```
void ServerCallback_LiveAPI_LogNetwork_MatchSetup(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_OnePlayer"></a>
### ServerCallback_LiveAPI_LogNetwork_OnePlayer

```
void ServerCallback_LiveAPI_LogNetwork_OnePlayer( int eventIndex, entity playerOne )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_OnePlayerAndEnt"></a>
### ServerCallback_LiveAPI_LogNetwork_OnePlayerAndEnt

```
void ServerCallback_LiveAPI_LogNetwork_OnePlayerAndEnt( int eventIndex, entity playerOne, entity linkedEntity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_OnePlayerItem"></a>
### ServerCallback_LiveAPI_LogNetwork_OnePlayerItem

```
void ServerCallback_LiveAPI_LogNetwork_OnePlayerItem( int eventIndex, entity player, int itemIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_PlayerIntStatChanged"></a>
### ServerCallback_LiveAPI_LogNetwork_PlayerIntStatChanged

```
void ServerCallback_LiveAPI_LogNetwork_PlayerIntStatChanged( entity player, int statIndex, int newVal )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_RespawnFromDeathbox"></a>
### ServerCallback_LiveAPI_LogNetwork_RespawnFromDeathbox

```
void ServerCallback_LiveAPI_LogNetwork_RespawnFromDeathbox( entity reviver, entity respawnedPlayer, entity dropbox )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_RespawnTeam"></a>
### ServerCallback_LiveAPI_LogNetwork_RespawnTeam

```
void ServerCallback_LiveAPI_LogNetwork_RespawnTeam( entity player, int playerListBitMask )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_SquadEliminated"></a>
### ServerCallback_LiveAPI_LogNetwork_SquadEliminated

```
void ServerCallback_LiveAPI_LogNetwork_SquadEliminated( int teamIndex, int placement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_TwoPlayer"></a>
### ServerCallback_LiveAPI_LogNetwork_TwoPlayer

```
void ServerCallback_LiveAPI_LogNetwork_TwoPlayer( int eventIndex, entity playerOne, entity playerTwo )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_LiveAPI_LogNetwork_UpgradeCoreEvent"></a>
### ServerCallback_LiveAPI_LogNetwork_UpgradeCoreEvent

```
void ServerCallback_LiveAPI_LogNetwork_UpgradeCoreEvent( entity player, int type, int index )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_live_api.gnut`

<a id="ServerCallback_MVDisable"></a>
### ServerCallback_MVDisable

```
void ServerCallback_MVDisable(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_model_viewer.nut`

<a id="ServerCallback_MVEnable"></a>
### ServerCallback_MVEnable

```
void ServerCallback_MVEnable(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_model_viewer.nut`

<a id="ServerCallback_MVUpdateModelBounds"></a>
### ServerCallback_MVUpdateModelBounds

```
void ServerCallback_MVUpdateModelBounds( int index, vector min, vector max )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_model_viewer.nut`

<a id="ServerCallback_NotifyPlayerLastRank"></a>
### ServerCallback_NotifyPlayerLastRank

```
void ServerCallback_NotifyPlayerLastRank( int placement )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="ServerCallback_OnEnemyDowned"></a>
### ServerCallback_OnEnemyDowned

```
void ServerCallback_OnEnemyDowned( entity attacker, entity victim, int scriptDamageType, int damageSourceId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ServerCallback_OnEnemyDownedWithMeleeSkin"></a>
### ServerCallback_OnEnemyDownedWithMeleeSkin

```
void ServerCallback_OnEnemyDownedWithMeleeSkin( entity attacker, entity victim, int scriptDamageType, int damageSourceId, int weaponSkinItemFlavorGUID )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ServerCallback_OnEnemyDownedWithWeaponAddon"></a>
### ServerCallback_OnEnemyDownedWithWeaponAddon

```
void ServerCallback_OnEnemyDownedWithWeaponAddon( entity attacker, entity victim, int scriptDamageType, int damageSourceId, int weaponAddOnItemFlavorGUID )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ServerCallback_OnPlayerOrNpcKilled"></a>
### ServerCallback_OnPlayerOrNpcKilled

```
void ServerCallback_OnPlayerOrNpcKilled( entity attacker, entity victim, int scriptDamageType, int damageSourceId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ServerCallback_OVToggle"></a>
### ServerCallback_OVToggle

```
void ServerCallback_OVToggle(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ServerCallback_OVUpdateModelBounds"></a>
### ServerCallback_OVUpdateModelBounds

```
void ServerCallback_OVUpdateModelBounds( vector min, vector max )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/_cl_outsource_tool.nut`

<a id="ServerCallback_PlayerTookDamage"></a>
### ServerCallback_PlayerTookDamage

```
void ServerCallback_PlayerTookDamage( float damage, vector damageOrigin, int damageType, int damageSourceId, entity attacker )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="ServerCallback_PlayerTookDamage_NoAttacker"></a>
### ServerCallback_PlayerTookDamage_NoAttacker

```
void ServerCallback_PlayerTookDamage_NoAttacker( float damage, vector damageOrigin, int damageType, int damageSourceId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="ServerCallback_PlayScreenFXWarpJump"></a>
### ServerCallback_PlayScreenFXWarpJump

```
void ServerCallback_PlayScreenFXWarpJump(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ServerCallback_PreKillReplaySounds"></a>
### ServerCallback_PreKillReplaySounds

```
void ServerCallback_PreKillReplaySounds(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_killreplay_fx.nut`

<a id="ServerCallback_ResetReconnectParametersAsync"></a>
### ServerCallback_ResetReconnectParametersAsync

```
void ServerCallback_ResetReconnectParametersAsync(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ServerCallback_RingPulseMinimap"></a>
### ServerCallback_RingPulseMinimap

```
void ServerCallback_RingPulseMinimap( vector origin, float radius, float duration, int pulseCount, vector color, bool reverse, int pingSource )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="ServerCallback_ScoreEvent"></a>
### ServerCallback_ScoreEvent

```
void ServerCallback_ScoreEvent( int scoreEventId, int displayType, entity ent, float valueA )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_ScoreEventForEvoOrbs"></a>
### ServerCallback_ScoreEventForEvoOrbs

```
void ServerCallback_ScoreEventForEvoOrbs( int scoreEventId, int displayType, float valueA, int xpOverride, bool isTeam, int valueB, bool supplementalBool )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_ScoreEventMythicWeapon"></a>
### ServerCallback_ScoreEventMythicWeapon

```
void ServerCallback_ScoreEventMythicWeapon( int scoreEventID, int displayType, entity associatedEntity, float valueA, int overrideXP )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_ScoreEventNoEnt"></a>
### ServerCallback_ScoreEventNoEnt

```
void ServerCallback_ScoreEventNoEnt( int scoreEventId, int displayType, float valueA )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_ScoreEventSquadWipe"></a>
### ServerCallback_ScoreEventSquadWipe

```
void ServerCallback_ScoreEventSquadWipe( int scoreEventId, int displayType, entity associatedEntity, int killAssistBitFlag )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_ScoreEventWithXpOverride"></a>
### ServerCallback_ScoreEventWithXpOverride

```
void ServerCallback_ScoreEventWithXpOverride( int scoreEventId, int displayType, float valueA, int xpOverride, bool isTeam )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_ScoreEventWithXpOverrideAndEntity"></a>
### ServerCallback_ScoreEventWithXpOverrideAndEntity

```
void ServerCallback_ScoreEventWithXpOverrideAndEntity( int scoreEventId, int displayType, float valueA, int xpOverride, bool isTeam, entity associatedEntity )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ServerCallback_SetAssistInformation"></a>
### ServerCallback_SetAssistInformation

```
void ServerCallback_SetAssistInformation( int damageSourceId, entity latestAssistPlayer, entity ent, float assistTime )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="ServerCallback_SetDpadMenuVis"></a>
### ServerCallback_SetDpadMenuVis

```
void ServerCallback_SetDpadMenuVis( int flags )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="ServerCallback_SetTacticalHudVis"></a>
### ServerCallback_SetTacticalHudVis

```
void ServerCallback_SetTacticalHudVis( bool toggle )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="ServerCallback_SetUltimateHudVis"></a>
### ServerCallback_SetUltimateHudVis

```
void ServerCallback_SetUltimateHudVis( bool toggle )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="ServerCallback_ShowDeathScreen"></a>
### ServerCallback_ShowDeathScreen

```
void ServerCallback_ShowDeathScreen(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="ServerCallback_UpdateHudWeaponData"></a>
### ServerCallback_UpdateHudWeaponData

```
void ServerCallback_UpdateHudWeaponData( entity weaponFromServer )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ServerCallback_UpdateHudWeaponDataNoEntity"></a>
### ServerCallback_UpdateHudWeaponDataNoEntity

```
void ServerCallback_UpdateHudWeaponDataNoEntity(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ServerCallback_UpdateOffhandRuis"></a>
### ServerCallback_UpdateOffhandRuis

```
void ServerCallback_UpdateOffhandRuis(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ServerCallback_UpdateOverheadIconForNPC"></a>
### ServerCallback_UpdateOverheadIconForNPC

```
void ServerCallback_UpdateOverheadIconForNPC( entity guy )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_indicators_hud.gnut`

<a id="ServerCallback_YouDied"></a>
### ServerCallback_YouDied

```
void ServerCallback_YouDied( entity attacker, float healthFrac, int damageSourceId, float recentHealthDamage )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ServerCallback_YouDiedNoAttacker"></a>
### ServerCallback_YouDiedNoAttacker

```
void ServerCallback_YouDiedNoAttacker( float healthFrac, int damageSourceId, float recentHealthDamage )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ServerCallback_YouRespawned"></a>
### ServerCallback_YouRespawned

```
void ServerCallback_YouRespawned(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks_mp.gnut`

<a id="ServerToClient_KnockTacReset_UpdateHUD"></a>
### ServerToClient_KnockTacReset_UpdateHUD

```
void ServerToClient_KnockTacReset_UpdateHUD(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ServertoClient_LTM_AnnouncementSplash"></a>
### ServertoClient_LTM_AnnouncementSplash

```
void ServertoClient_LTM_AnnouncementSplash(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ServerToClient_ScreenCoverTransition"></a>
### ServerToClient_ScreenCoverTransition

```
void ServerToClient_ScreenCoverTransition( float endTime, bool holdCover )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="ServerToClient_ScreenCoverTransitionSuddenDeath"></a>
### ServerToClient_ScreenCoverTransitionSuddenDeath

```
void ServerToClient_ScreenCoverTransitionSuddenDeath( float startTime )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="SetAllHudVisExceptMinimap"></a>
### SetAllHudVisExceptMinimap

```
void SetAllHudVisExceptMinimap( bool toggle )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="SetAllowGladCard"></a>
### SetAllowGladCard

```
void SetAllowGladCard( bool allowGladCard )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="SetCallback_PingSpecificType"></a>
### SetCallback_PingSpecificType

```
void SetCallback_PingSpecificType( void functionref( entity, string ) callback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="SetCallback_UseConsumable"></a>
### SetCallback_UseConsumable

```
void SetCallback_UseConsumable( void functionref( entity, string ) callback )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_codecallbacks.gnut`

<a id="SetChatHUDPosition"></a>
### SetChatHUDPosition

```
void SetChatHUDPosition( int yPosition )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="SetClearDeathRecapOnClose"></a>
### SetClearDeathRecapOnClose

```
void SetClearDeathRecapOnClose( bool shouldClear )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="SetCommonScoreRUIVars"></a>
### SetCommonScoreRUIVars

```
void SetCommonScoreRUIVars( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="SetCrosshairPriorityState"></a>
### SetCrosshairPriorityState

```
void SetCrosshairPriorityState( int priority, int state )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="SetCurrentZoom"></a>
### SetCurrentZoom

```
void SetCurrentZoom( float zoomFactor, vector zoomPos, bool adjustValues = true )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="SetCustomScreenFadeAsset"></a>
### SetCustomScreenFadeAsset

```
void SetCustomScreenFadeAsset( asset fade )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="SetDeathScreenTabTitle"></a>
### SetDeathScreenTabTitle

```
void SetDeathScreenTabTitle( int tabIndex, string title )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="SetFakeMenuOpenState"></a>
### SetFakeMenuOpenState

```
void SetFakeMenuOpenState( int fakeMenuState, string menuName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="SetFiringModeIndicatorColorOverrides"></a>
### SetFiringModeIndicatorColorOverrides

```
void SetFiringModeIndicatorColorOverrides( array<vector> colorOverrides )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="SetFullmapRuiResolutionsToScreenSize"></a>
### SetFullmapRuiResolutionsToScreenSize

```
void SetFullmapRuiResolutionsToScreenSize(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="SetGameModeScoreBarUpdateRules"></a>
### SetGameModeScoreBarUpdateRules

```
void SetGameModeScoreBarUpdateRules( void functionref( var ) rules )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="SetGameModeScoreBarUpdateRulesWithFlags"></a>
### SetGameModeScoreBarUpdateRulesWithFlags

```
void SetGameModeScoreBarUpdateRulesWithFlags( void functionref( var ) rules, int sbflags )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="SetGameModeSuddenDeathAnnouncementSubtext"></a>
### SetGameModeSuddenDeathAnnouncementSubtext

```
void SetGameModeSuddenDeathAnnouncementSubtext( string text )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="SetHeaderBannerOverrideFunc"></a>
### SetHeaderBannerOverrideFunc

```
void SetHeaderBannerOverrideFunc( string functionref() func )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="SetHideCrosshairHitIndicatorOverride"></a>
### SetHideCrosshairHitIndicatorOverride

```
void SetHideCrosshairHitIndicatorOverride( bool value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="SetHudOverrides"></a>
### SetHudOverrides

```
void SetHudOverrides( HudOverrideSettings ornull settings )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="SetMapFeatureItem"></a>
### SetMapFeatureItem

```
MapFeature SetMapFeatureItem( int priority, string titleText, string descText, asset icon, vector iconColor = < 1.0, 1.0, 1.0> )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="SetMenuOpenState"></a>
### SetMenuOpenState

```
void SetMenuOpenState( int state, string menuName )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="SetMinimapBackgroundTileImage"></a>
### SetMinimapBackgroundTileImage

```
void SetMinimapBackgroundTileImage( asset image )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="SetShouldShowFriendIcon"></a>
### SetShouldShowFriendIcon

```
void SetShouldShowFriendIcon( bool value )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_indicators_hud.gnut`

<a id="SetTimedEventNotification"></a>
### SetTimedEventNotification

```
void SetTimedEventNotification( float duration, string eventText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_event_notification.gnut`

<a id="SetWorldCrawlerCameraAngles"></a>
### SetWorldCrawlerCameraAngles

```
void SetWorldCrawlerCameraAngles( vector angles )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_camera.nut`

<a id="SetWorldCrawlerCameraPosition"></a>
### SetWorldCrawlerCameraPosition

```
void SetWorldCrawlerCameraPosition( vector position )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_camera.nut`

<a id="SetWorldCrawlerCameraPositionAndAngles"></a>
### SetWorldCrawlerCameraPositionAndAngles

```
void SetWorldCrawlerCameraPositionAndAngles( vector position, vector angles )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_camera.nut`

<a id="SFX_HUD_ANNOUNCE_LTM"></a>
### SFX_HUD_ANNOUNCE_LTM

```
const string SFX_HUD_ANNOUNCE_LTM = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="SFX_HUD_ANNOUNCE_QUICK"></a>
### SFX_HUD_ANNOUNCE_QUICK

```
const string SFX_HUD_ANNOUNCE_QUICK = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="SFX_HUD_ANNOUNCE_STANDARD"></a>
### SFX_HUD_ANNOUNCE_STANDARD

```
const string SFX_HUD_ANNOUNCE_STANDARD = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="ShortenServerDebugId"></a>
### ShortenServerDebugId

```
string ShortenServerDebugId( string serverDebugId )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ShouldDrawHUD"></a>
### ShouldDrawHUD

```
bool ShouldDrawHUD( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ShouldOnlyShowMinimap"></a>
### ShouldOnlyShowMinimap

```
bool ShouldOnlyShowMinimap(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="ShouldShowButtonHints"></a>
### ShouldShowButtonHints

```
bool ShouldShowButtonHints(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ShouldShowChargeBar_Energize"></a>
### ShouldShowChargeBar_Energize

```
bool ShouldShowChargeBar_Energize( entity selectedWeapon, var weaponRui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ShouldShowObituaryLineForPlayer"></a>
### ShouldShowObituaryLineForPlayer

```
bool ShouldShowObituaryLineForPlayer( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="ShouldShowTrainingHitIndicators"></a>
### ShouldShowTrainingHitIndicators

```
bool ShouldShowTrainingHitIndicators(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="ShouldUseLockedWeaponSlingLayout"></a>
### ShouldUseLockedWeaponSlingLayout

```
bool ShouldUseLockedWeaponSlingLayout( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ShowDamageArrow"></a>
### ShowDamageArrow

```
void ShowDamageArrow( entity player, vector damageOrigin, int arrowType, entity attacker, float volume = 0.0, bool isDamageToVehicle = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="ShowDeathScreen"></a>
### ShowDeathScreen

```
void ShowDeathScreen( int tabIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="ShowFriendlyIndicatorAndCrosshairNames"></a>
### ShowFriendlyIndicatorAndCrosshairNames

```
void ShowFriendlyIndicatorAndCrosshairNames(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="ShowFullmap"></a>
### ShowFullmap

```
void ShowFullmap(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="ShowGrenadeArrow"></a>
### ShowGrenadeArrow

```
void ShowGrenadeArrow( entity player, entity grenade, float damageRadius, float startDelay, bool requireLos = true, int threatIndicatorVisbilityType = eThreatIndicatorVisibility.INDICATOR_SHOW_TO_ALL, vector offset = <0,0,0>, bool grenadeControlsVisiblity = false, bool functionref( entity attacker, entity victim ) visibilityCheck = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="ShowRoundScoresInAnnouncement"></a>
### ShowRoundScoresInAnnouncement

```
void ShowRoundScoresInAnnouncement( AnnouncementData announcement, float subtext2IconDelay, int ornull imcTeamScore2 = null, int ornull militiaTeamScore2 = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="ShowScoreboardOrMap_Teams"></a>
### ShowScoreboardOrMap_Teams

```
void ShowScoreboardOrMap_Teams(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_scoreboard_mp.nut`

<a id="ShowScriptHUD"></a>
### ShowScriptHUD

```
void ShowScriptHUD( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="SIGNAL_BLEEDOUT_STATE_CHANGED"></a>
### SIGNAL_BLEEDOUT_STATE_CHANGED

```
const string SIGNAL_BLEEDOUT_STATE_CHANGED = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_bleedout.gnut`

<a id="SignalShowRoundEndSquadResults"></a>
### SignalShowRoundEndSquadResults

```
void SignalShowRoundEndSquadResults(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="sInGameMessage"></a>
### sInGameMessage

```
struct sInGameMessage
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_ingamemessage.gnut`

```
string playerName = ""
string message = ""
string messageObit = ""
string messageLoc = ""
vector messageColor = COLOR_GRAY
string messageObitLoc = ""
vector obitColor1 = COLOR_GRAY
vector obitColor2 = COLOR_GRAY
vector obitColor3 = COLOR_GRAY
vector obitColor_BG = COLOR_GRAY
float obitAlpha = 0.0
bool obitCheckForDuplicateEntry = false
int obitFlags = 0
float duration = 5.0
int announceStyle = ANNOUNCEMENT_STYLE_QUICK
int priority = 100
string announcementSFX = ""
asset messageIcon = $""
int verticalOffset = 0
bool purge = false
```

<a id="STOP_EMP_SCREEN_FX_THREAD_SIGNAL"></a>
### STOP_EMP_SCREEN_FX_THREAD_SIGNAL

```
const string STOP_EMP_SCREEN_FX_THREAD_SIGNAL = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="StopLocal1PDeathSound"></a>
### StopLocal1PDeathSound

```
void StopLocal1PDeathSound(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_player.gnut`

<a id="SURVIVAL_AddMinimapLevelLabel"></a>
### SURVIVAL_AddMinimapLevelLabel

```
void SURVIVAL_AddMinimapLevelLabel( string name, float x, float y, float scale = 1.0, float width = 200, bool overrideLabelDisable = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Survival_GetAllianceColor"></a>
### Survival_GetAllianceColor

```
vector Survival_GetAllianceColor( int team )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Survival_GetPlayerScores"></a>
### Survival_GetPlayerScores

```
array< TeamsScoreboardPlayerStats > Survival_GetPlayerScores( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Survival_GetScoreboardData"></a>
### Survival_GetScoreboardData

```
ScoreboardData Survival_GetScoreboardData(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Survival_GetTeamIcon"></a>
### Survival_GetTeamIcon

```
asset Survival_GetTeamIcon( int team )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Survival_GetTeamName"></a>
### Survival_GetTeamName

```
string Survival_GetTeamName( int team )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Survival_ScoreboardUpdateHeader"></a>
### Survival_ScoreboardUpdateHeader

```
void Survival_ScoreboardUpdateHeader( var headerRui, var frameRui, int team )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="Survival_ShouldChangeTeamUI"></a>
### Survival_ShouldChangeTeamUI

```
bool Survival_ShouldChangeTeamUI(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_fullmap.gnut`

<a id="SwitchDeathScreenTab"></a>
### SwitchDeathScreenTab

```
void SwitchDeathScreenTab( int tabIndex, bool force = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="TeleportToAnimStart"></a>
### TeleportToAnimStart

```
void TeleportToAnimStart( entity guy, string animation_name, reference, optionalTag = null )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_anim.gnut`

<a id="THEME_WIDGET_FULLMAP_PLAYER_INFO"></a>
### THEME_WIDGET_FULLMAP_PLAYER_INFO

```
const string THEME_WIDGET_FULLMAP_PLAYER_INFO = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="THEME_WIDGET_FULLMAP_UNITFRAME"></a>
### THEME_WIDGET_FULLMAP_UNITFRAME

```
const string THEME_WIDGET_FULLMAP_UNITFRAME = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="THEME_WIDGET_GADGET"></a>
### THEME_WIDGET_GADGET

```
const string THEME_WIDGET_GADGET = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="THEME_WIDGET_INVENTORY_PLAYER_INFO"></a>
### THEME_WIDGET_INVENTORY_PLAYER_INFO

```
const string THEME_WIDGET_INVENTORY_PLAYER_INFO = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="THEME_WIDGET_INVENTORY_UNITFRAME"></a>
### THEME_WIDGET_INVENTORY_UNITFRAME

```
const string THEME_WIDGET_INVENTORY_UNITFRAME = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="THEME_WIDGET_PLAYER_INFO"></a>
### THEME_WIDGET_PLAYER_INFO

```
const string THEME_WIDGET_PLAYER_INFO = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="THEME_WIDGET_TACTICAL_ABILITY"></a>
### THEME_WIDGET_TACTICAL_ABILITY

```
const string THEME_WIDGET_TACTICAL_ABILITY = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="THEME_WIDGET_UNITFRAME"></a>
### THEME_WIDGET_UNITFRAME

```
const string THEME_WIDGET_UNITFRAME = " "
```
- kind script; VM CLIENT; family client; const; source `scripts/vscripts/client/cl_hud_theming.nut`

<a id="ThemeFrameArgs"></a>
### ThemeFrameArgs

```
struct ThemeFrameArgs
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_hud_theming.nut`

```
asset frameImage = $""
asset topImage = $""
asset bottomImage = $""
asset endorsementsFrameImage = $""
asset tacticalAbilityFrame = $""
vector color = <1.0, 1.0, 1.0>
float alpha = 1.0
vector bgColor = <0.0, 0.0, 0.0>
float bgAlpha = 0.0
vector topImageSize = <0.0, 0.0, 0.0>
vector bottomImageSize = <0.0, 0.0, 0.0>
bool healthBarOverride = false
vector healthBarFillColor = <1.0, 1.0, 1.0>
vector healthBarBgColor = <0.0, 0.0, 0.0>
asset effectRui = $""
asset topEffectRui = $""
vector topEffectSize = <0.0, 0.0, 0.0>
```

<a id="ThemeState"></a>
### ThemeState

```
struct ThemeState
```
- kind script; VM CLIENT; family client; struct; source `scripts/vscripts/client/cl_hud_theming.nut`

```
int stateIndex = -1
table<string, ThemeFrameArgs> widgetArgs
```

<a id="TimeToString"></a>
### TimeToString

```
string TimeToString( float time, bool msec = false, bool msecExpanded = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="TrackPrimaryWeaponEnabled"></a>
### TrackPrimaryWeaponEnabled

```
void TrackPrimaryWeaponEnabled( entity player, var rui, string endString )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="TriggerAbilityHudTraining"></a>
### TriggerAbilityHudTraining

```
void TriggerAbilityHudTraining( float duration )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="TriggerObituaryInvisible"></a>
### TriggerObituaryInvisible

```
void TriggerObituaryInvisible(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="TriggerResetOffset"></a>
### TriggerResetOffset

```
void TriggerResetOffset(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_obituary.gnut`

<a id="TriggerTacticalHudTraining"></a>
### TriggerTacticalHudTraining

```
void TriggerTacticalHudTraining( float duration )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="TryEnableDeathScreenRequeue"></a>
### TryEnableDeathScreenRequeue

```
void TryEnableDeathScreenRequeue(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="TurnOffAllFriendIcons"></a>
### TurnOffAllFriendIcons

```
void TurnOffAllFriendIcons(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_indicators_hud.gnut`

<a id="UICallback_BlockPlayer"></a>
### UICallback_BlockPlayer

```
void UICallback_BlockPlayer(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_BlockSquadMate"></a>
### UICallback_BlockSquadMate

```
void UICallback_BlockSquadMate( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_CloseDeathRecap"></a>
### UICallback_CloseDeathRecap

```
void UICallback_CloseDeathRecap(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_CloseDeathScreenMenu"></a>
### UICallback_CloseDeathScreenMenu

```
void UICallback_CloseDeathScreenMenu( bool clearRecap = true )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_DestroyAllClientGladCardData"></a>
### UICallback_DestroyAllClientGladCardData

```
void UICallback_DestroyAllClientGladCardData(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_DestroyClientGladCardData"></a>
### UICallback_DestroyClientGladCardData

```
void UICallback_DestroyClientGladCardData( var elem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_HideSquadSummary"></a>
### UICallback_HideSquadSummary

```
void UICallback_HideSquadSummary(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_InviteSquadMate"></a>
### UICallback_InviteSquadMate

```
void UICallback_InviteSquadMate( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_LeaveMatch_StartLeaveMatch"></a>
### UICallback_LeaveMatch_StartLeaveMatch

```
void UICallback_LeaveMatch_StartLeaveMatch(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_LeaveMatchInitiated"></a>
### UICallback_LeaveMatchInitiated

```
void UICallback_LeaveMatchInitiated(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_OnResolutionChange"></a>
### UICallback_OnResolutionChange

```
void UICallback_OnResolutionChange(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_PlayerStatusUpdateThread"></a>
### UICallback_PlayerStatusUpdateThread

```
void UICallback_PlayerStatusUpdateThread( var panel, var elem, var muteButton, var mutePingButton, var reportButton, var inviteButton, var overlayButton, var disconnectedElem, int teamMemberIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_PopulateClientGladCard"></a>
### UICallback_PopulateClientGladCard

```
void UICallback_PopulateClientGladCard( var panel, var elem, var muteButton, var mutePingButton, var reportButton, var blockButton, var inviteButton, var overlayButton, var disconnectedElem, var obfuscatedID, int teamMemberIndex, float startTime, int displayType )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_PopulatePlayerStatsRui"></a>
### UICallback_PopulatePlayerStatsRui

```
void UICallback_PopulatePlayerStatsRui( var panel, int index )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_ReportPlayer"></a>
### UICallback_ReportPlayer

```
void UICallback_ReportPlayer(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ReportSquadMate"></a>
### UICallback_ReportSquadMate

```
void UICallback_ReportSquadMate( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_SelectRecapBlock"></a>
### UICallback_SelectRecapBlock

```
void UICallback_SelectRecapBlock( int blockIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_SetChangeLegendButton"></a>
### UICallback_SetChangeLegendButton

```
void UICallback_SetChangeLegendButton( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_SetChangeLoadoutButton"></a>
### UICallback_SetChangeLoadoutButton

```
void UICallback_SetChangeLoadoutButton( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_SetCurrentTabIndex"></a>
### UICallback_SetCurrentTabIndex

```
void UICallback_SetCurrentTabIndex( int tabIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ShowCup"></a>
### UICallback_ShowCup

```
void UICallback_ShowCup( var headerElem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ShowDeathRecap"></a>
### UICallback_ShowDeathRecap

```
void UICallback_ShowDeathRecap( var headerElem, var recapElem, var b0, var b1, var b2, var b3, var b4, var b5, var b6, var b7, var b8, var b9 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ShowRank"></a>
### UICallback_ShowRank

```
void UICallback_ShowRank( var headerElem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ShowScoreboard"></a>
### UICallback_ShowScoreboard

```
void UICallback_ShowScoreboard( var headerElem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ShowSpectateTab"></a>
### UICallback_ShowSpectateTab

```
void UICallback_ShowSpectateTab( var headerElem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ShowSquadSummary"></a>
### UICallback_ShowSquadSummary

```
void UICallback_ShowSquadSummary( var headerElem, var headerDataElem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_SquadSummaryDisplayed"></a>
### UICallback_SquadSummaryDisplayed

```
void UICallback_SquadSummaryDisplayed(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ToggleGladCard"></a>
### UICallback_ToggleGladCard

```
void UICallback_ToggleGladCard( bool show )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ToggleMute"></a>
### UICallback_ToggleMute

```
void UICallback_ToggleMute( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_ToggleMutePing"></a>
### UICallback_ToggleMutePing

```
void UICallback_ToggleMutePing( var button )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_ToggleTrainingHitIndicators"></a>
### UICallback_ToggleTrainingHitIndicators

```
void UICallback_ToggleTrainingHitIndicators(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_hud.gnut`

<a id="UICallback_ToggleUpgradesGladCard"></a>
### UICallback_ToggleUpgradesGladCard

```
void UICallback_ToggleUpgradesGladCard( bool show )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ToggleUpgradesGladCardDeathRecap"></a>
### UICallback_ToggleUpgradesGladCardDeathRecap

```
void UICallback_ToggleUpgradesGladCardDeathRecap( bool show )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_TryPingReplicator"></a>
### UICallback_TryPingReplicator

```
void UICallback_TryPingReplicator(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_TryPingRespawn"></a>
### UICallback_TryPingRespawn

```
void UICallback_TryPingRespawn(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_UpdateGladCardVisibility"></a>
### UICallback_UpdateGladCardVisibility

```
void UICallback_UpdateGladCardVisibility( var panel, var elem, int teamMemberIndex )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_squad_display.gnut`

<a id="UICallback_UpdateHeader"></a>
### UICallback_UpdateHeader

```
void UICallback_UpdateHeader( var headerElem )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UICallback_ViewedRankedSummary"></a>
### UICallback_ViewedRankedSummary

```
void UICallback_ViewedRankedSummary(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UIToClient_LabPreview_Close"></a>
### UIToClient_LabPreview_Close

```
void UIToClient_LabPreview_Close(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab_preview.nut`

<a id="UIToClient_LabPreview_Keep"></a>
### UIToClient_LabPreview_Keep

```
void UIToClient_LabPreview_Keep(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab_preview.nut`

<a id="UIToClient_LabPreview_Open"></a>
### UIToClient_LabPreview_Open

```
void UIToClient_LabPreview_Open( float x, float y, float w, float h )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab_preview.nut`

<a id="UIToClient_LabPreview_Orbit"></a>
### UIToClient_LabPreview_Orbit

```
void UIToClient_LabPreview_Orbit( float dYaw, float dPitch )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab_preview.nut`

<a id="UIToClient_LabPreview_SetModel"></a>
### UIToClient_LabPreview_SetModel

```
void UIToClient_LabPreview_SetModel( string path, int skin, bool animate, float facing, bool spin, float minX, float minY, float minZ, float maxX, float maxY, float maxZ )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab_preview.nut`
- path: "mdl/....rmdl", "weapon:<class>" for that weapon's world model, or "player:skin" for the local player's legend and skin; "" shows nothing. facing: start yaw relative to the camera (180 = model front toward it); spin: turn on its own.

<a id="UIToClient_LabPreview_SetTint"></a>
### UIToClient_LabPreview_SetTint

```
void UIToClient_LabPreview_SetTint( string tint )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab_preview.nut`

<a id="UIToClient_LabPreview_Zoom"></a>
### UIToClient_LabPreview_Zoom

```
void UIToClient_LabPreview_Zoom( float factor )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_lab_preview.nut`

<a id="UIToClient_Notification"></a>
### UIToClient_Notification

```
void UIToClient_Notification( string titleText, string messageText )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_announcement.gnut`

<a id="UIToClient_SettingsUpdated"></a>
### UIToClient_SettingsUpdated

```
void UIToClient_SettingsUpdated(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility_menu.gnut`

<a id="UltimateWeaponStateSet"></a>
### UltimateWeaponStateSet

```
void UltimateWeaponStateSet( int ultimateWeaponState )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="UpdateAbilityToggleOrHoldBasedOnInput"></a>
### UpdateAbilityToggleOrHoldBasedOnInput

```
void UpdateAbilityToggleOrHoldBasedOnInput(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="UpdateAmmoMinToFireForTacRui"></a>
### UpdateAmmoMinToFireForTacRui

```
void UpdateAmmoMinToFireForTacRui( entity weapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="UpdateBlackBarRui"></a>
### UpdateBlackBarRui

```
void UpdateBlackBarRui(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UpdateChatHUDPosition"></a>
### UpdateChatHUDPosition

```
void UpdateChatHUDPosition(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="UpdateChatHUDVisibility"></a>
### UpdateChatHUDVisibility

```
void UpdateChatHUDVisibility(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="UpdateCommonScoreRuiTracking"></a>
### UpdateCommonScoreRuiTracking

```
void UpdateCommonScoreRuiTracking( var rui, entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="UpdateCoreFX"></a>
### UpdateCoreFX

```
void UpdateCoreFX( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="UpdateDamageIndicators"></a>
### UpdateDamageIndicators

```
void UpdateDamageIndicators( vector origin, entity attacker, int damageSourceId, vector color = <1,0,0>, bool isDamageToVehicle = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_damage_indicator.gnut`

<a id="UpdateDataForLowHealthPrompts"></a>
### UpdateDataForLowHealthPrompts

```
void UpdateDataForLowHealthPrompts(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="UpdateEquipmentSlot"></a>
### UpdateEquipmentSlot

```
void UpdateEquipmentSlot( entity player, var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="UpdateFullmapRuiTracks"></a>
### UpdateFullmapRuiTracks

```
void UpdateFullmapRuiTracks(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_minimap.gnut`

<a id="UpdateGamestateRuiTracking"></a>
### UpdateGamestateRuiTracking

```
void UpdateGamestateRuiTracking( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="UpdateGladCardVisibility"></a>
### UpdateGladCardVisibility

```
void UpdateGladCardVisibility(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UpdateHighlightOnStatusEffectChange"></a>
### UpdateHighlightOnStatusEffectChange

```
void UpdateHighlightOnStatusEffectChange( entity ent, int statusEffect, bool actuallyChanged )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="UpdateHudDataForBoostKit"></a>
### UpdateHudDataForBoostKit

```
void UpdateHudDataForBoostKit( entity weapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="UpdateHudDataForCurrentActiveWeapon"></a>
### UpdateHudDataForCurrentActiveWeapon

```
void UpdateHudDataForCurrentActiveWeapon(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="UpdateHudDataForMainWeapons"></a>
### UpdateHudDataForMainWeapons

```
void UpdateHudDataForMainWeapons( entity player, entity selectedWeapon, bool isTetheredStationWeapon = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="UpdateIsSonyMP"></a>
### UpdateIsSonyMP

```
void UpdateIsSonyMP(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="UpdateKillLeaderOnGameStateRui"></a>
### UpdateKillLeaderOnGameStateRui

```
void UpdateKillLeaderOnGameStateRui( var rui )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_gamestate.gnut`

<a id="UpdateMainHudFromCEFlags"></a>
### UpdateMainHudFromCEFlags

```
void UpdateMainHudFromCEFlags( entity player )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="UpdateMainHudVisibility"></a>
### UpdateMainHudVisibility

```
void UpdateMainHudVisibility( entity player, float duration = 0.0 )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_main_hud.nut`

<a id="UpdateOffhandRuiCommon"></a>
### UpdateOffhandRuiCommon

```
void UpdateOffhandRuiCommon( var rui, entity player, entity weapon, int slot, bool isTracking = true )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="UpdateRespawnStatus"></a>
### UpdateRespawnStatus

```
void UpdateRespawnStatus( int respawnStatus )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="UpdateRUITopologyPos_Worldspace"></a>
### UpdateRUITopologyPos_Worldspace

```
void UpdateRUITopologyPos_Worldspace( var topo, vector org, vector ang, float width, float height )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="UpdateScreenFade"></a>
### UpdateScreenFade

```
void UpdateScreenFade(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_screenfade.gnut`

<a id="UpdateShowButtonHintsConvarCache"></a>
### UpdateShowButtonHintsConvarCache

```
void UpdateShowButtonHintsConvarCache(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_utility.gnut`

<a id="UpdateWeaponEnergizeRui"></a>
### UpdateWeaponEnergizeRui

```
void UpdateWeaponEnergizeRui( entity player, entity weapon, asset consumableIcon, asset crosshairRuiAsset = $"", asset ammoIconOverride = $"", bool showHipfire = false )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="UpdateWeaponStatusOnBindingChange"></a>
### UpdateWeaponStatusOnBindingChange

```
void UpdateWeaponStatusOnBindingChange(  )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="ViewPlayerProfileByPlayerInfo"></a>
### ViewPlayerProfileByPlayerInfo

```
void ViewPlayerProfileByPlayerInfo( EHI playerToInspectEHI )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/cl_death_screen.gnut`

<a id="Weapon_UpdateAltAmmoRui"></a>
### Weapon_UpdateAltAmmoRui

```
void Weapon_UpdateAltAmmoRui( var rui, entity player, entity weapon, bool useRuiTrack = true, bool useDefaultAmmoIcons = true )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="WeaponHasFireModeSelect"></a>
### WeaponHasFireModeSelect

```
bool WeaponHasFireModeSelect( entity weapon )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="WeaponRuiUpdateMastery"></a>
### WeaponRuiUpdateMastery

```
void WeaponRuiUpdateMastery( var rui, entity weapon, string ruiHudIconMastered = " ", string ruiIsMastered = " ", string ruiHasMoreSparks = " " )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="WeaponStatusSetDeathBoxMenuOpen"></a>
### WeaponStatusSetDeathBoxMenuOpen

```
void WeaponStatusSetDeathBoxMenuOpen( bool isOpen )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`

<a id="WeaponStatusSetWeaponInspect"></a>
### WeaponStatusSetWeaponInspect

```
void WeaponStatusSetWeaponInspect( bool inspect )
```
- kind script; VM CLIENT; family client; source `scripts/vscripts/client/rui/cl_weapon_status.gnut`
